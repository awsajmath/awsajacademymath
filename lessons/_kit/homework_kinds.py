"""The kinds of homework question, each with its reason and its Class echo (used by homework_why.py).

A kind is a function (item) -> (why, idea, answer line) or None. It reads the question, works the numbers out, and gives nothing when its own
answer is not the key: so a wrong reading can never print. Sums speak of the smallest place first (Ana, 28 Dec 2026).
House words: STUDENTS_SAY_GUIDE.md (exchange, take away, 3 groups of 4, equal parts, fourth). [x] marks the answer, *x* the key word."""
import html, json, os, re
from fractions import Fraction as F

B = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(B)
UNI = {'½': '1/2', '¼': '1/4', '¾': '3/4', '⅓': '1/3', '⅔': '2/3', '⅕': '1/5', '⅖': '2/5', '⅗': '3/5', '⅘': '4/5', '⅙': '1/6', '⅚': '5/6', '⅛': '1/8', '⅜': '3/8', '⅝': '5/8', '⅞': '7/8'}
N = r'(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)'
FR = r'((?:\d+ )?\d+/\d+)'
PLACES = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands', 'hundred thousands', 'millions', 'ten millions']
PART = {2: 'half', 3: 'third', 4: 'fourth', 5: 'fifth', 6: 'sixth', 7: 'seventh', 8: 'eighth', 9: 'ninth', 10: 'tenth', 11: 'eleventh', 12: 'twelfth', 20: 'twentieth', 100: 'hundredth', 1000: 'thousandth'}


def plain(s):
    s = re.sub(r'(?s)<svg.*?</svg>', ' ', str(s if s is not None else ''))
    s = re.sub(r'<(?:span|div)[^>]*data-(?:fr|v)="([^"]+)"[^>]*>', r' \1 ', s) if '<' in s else s
    s = re.sub(r'<span class="(?:box|ibox)[^>]*>\s*</span>', ' _ ', s); s = html.unescape(re.sub(r'</?[a-zA-Z][^>]*>', ' ', s))
    s = s.replace('\u00a0', ' ').replace('\u202f', ' ').replace('\u2009', ' ').replace('⁄', '/').replace('–', '−')
    for a, b in UNI.items(): s = re.sub(rf'(\d) ?{a}', rf'\1 {b}', s).replace(a, b)
    return re.sub(r'\s+', ' ', s).strip()


def num(s):
    s = str(s).replace(',', '').strip()
    try:
        if ' ' in s: w, f = s.split(' '); return int(w) + F(f)
        return F(s)
    except (ValueError, ZeroDivisionError): return None


def f(v):
    """a number as the papers write it"""
    v = F(v)
    if v.denominator == 1: return f'{int(v):,}'.replace('-', '−')
    d = v.denominator
    while d % 2 == 0: d //= 2
    while d % 5 == 0: d //= 5
    if d != 1: return mixed(v)
    s = f'{float(abs(v)):.6f}'.rstrip('0'); w, p = s.split('.'); return ('−' if v < 0 else '') + f'{int(w):,}.{p}'


def mixed(v, d=None):
    v = F(v); d = d or v.denominator; n = v * d
    if n.denominator != 1: return f(v)
    w, r = divmod(int(n), d); return str(w) if not r else f'{w} {r}/{d}' if w else f'{r}/{d}'


def ones(n, p): return f'{f(n)} {p if n != 1 else p[:-1] if p != "sixths" else "sixth"}'
def grp(n, x, w='group'): return f'{f(n)} {w}{"" if n == 1 else "s"} of {f(x)}'
def part(d, n=1): p = PART.get(d); return None if not p else (p if n == 1 else 'halves' if d == 2 else p + 's')


def answer(it): return re.sub(r'^((?:\d+ )?(\d+)/(\d+)) (?:\d+ )?\2 \3$|^(\S+) \4$', lambda m: m[1] or m[4], answer1(it))


def answer1(it):
    a = plain(it.get('answer')); ch = it.get('choices') or []
    if isinstance(it.get('answer'), int) and not isinstance(it.get('answer'), bool) and ch and 0 <= it['answer'] < len(ch): return plain(ch[it['answer']]) or plain(it.get('paper_answer'))
    return a


def line(it):
    """the question as 1 line, its box as _"""
    p, al, w = plain(it.get('prompt')), plain(it.get('answer_line')), plain(it.get('work'))
    if re.search(r'_{2,}|^(?:cm|mm)$', al) and (re.match(r'(Fill in|Complete|Write <|Count)', p) or not re.search(r'[=?]', p)): p = al if not re.fullmatch(r'_{2,} ?[A-Za-z²³°]*|QR _+', al) else p + ' ' + al
    p = re.sub(r'_{2,}|□|◯', '_', p); p = re.sub(r'(?<=[=+−×÷<>/ (])\?|^\?|(?<![A-Za-z\d.)])\?', '_', p)
    if re.search(r'=$', p): p += ' _'
    return re.sub(r'\s+', ' ', p).strip()


# ---------------------------------------------------------------------------------------------------- the 4 operations, as reasons
def digits(a): return [int(c) for c in reversed(str(int(a)))]
def tens(n): return ones(n, 'tens')
def cap(s): return s[:1].upper() + s[1:]


def add(a, b, g=0):
    """why a + b is c: (reason, idea)"""
    a, b = F(a), F(b); c = a + b; A, Bb, C = f(a), f(b), f(c)
    if a.denominator > 1 or b.denominator > 1: return dec(a, b, '+')
    if 0 in (a, b): return f'Adding 0 adds nothing, so the number stays {C}.', 'Adding *0* adds nothing.'
    lo, hi = min(a, b), max(a, b); L, H = f(lo), f(hi)
    if c <= 10:
        if c == 10: return f'{A} and {Bb} make 10. That is 1 full ten.', f'{A} and {Bb} *make 10*.'
        if lo == 1: return f'1 more than {H} is the next number: {C}.', '*1 more* is the next number.'
        if a == b: return f'{A} and {A} is a double. Double {A} is {C}.', f'It is a *double*: / {A} and {A}.'
        return f'Add puts the 2 parts together. {A} and {Bb} make {C} in all.', '*Add* puts the parts together.'
    if hi < 10:                                                                                   # through 10
        x = 10 - hi; r = lo - x
        if a == b: return f'{A} and {A} is a double. Double {A} is {C}.', f'It is a *double*: / {A} and {A}.'
        return f'{H} needs {f(x)} to make 10. Then {f(r)} more makes {C}.', f'{H} and {f(x)} *make 10*. / Then {f(r)} more.'
    if hi == 10 and lo < 10: return f'{C} is 1 ten and {ones(lo, "ones")}. The ten stays.', f'1 ten and {ones(lo, "ones")}.'
    for i, p in ((10 ** 6, 'millions'), (10 ** 5, 'hundred thousands'), (10 ** 4, 'ten thousands'), (1000, 'thousands'), (100, 'hundreds'), (10, 'tens')):
        if a % i == 0 and b % i == 0:
            x, y, z = a / i, b / i, c / i
            if z >= 1000: continue
            if z == 10 and i < 10 ** 6: q = {'tens': '1 hundred', 'hundreds': '1 thousand', 'thousands': '1 ten thousand', 'ten thousands': '1 hundred thousand', 'hundred thousands': '1 million'}[p]; return f'{ones(x, p)} and {ones(y, p)} make 10 {p}. That is {q}.', f'{ones(x, p)} and {ones(y, p)} / make *10 {p}*.'
            return f'{ones(x, p)} and {ones(y, p)} make {ones(z, p)}. {ones(z, p)} is {C}.', f'Add the *{p}*: / {f(x)} + {f(y)} = {f(z)}.'
    if lo < 10 and hi < 10 ** 7:
        o = hi % 10
        if o == 0: return f'{H} has 0 ones. Now it has {ones(lo, "ones")}, so it is {C}.', 'Only the *ones* change.'
        if o + lo < 10: return f'Only the ones change: {f(o)} + {L} = {f(o + lo)}. The tens stay the same.', f'Only the *ones* change: / {f(o)} + {L} = {f(o + lo)}.'
        x = 10 - o; nx = hi + x
        if x == lo: return f'{f(o)} ones and {ones(lo, "ones")} make a new ten, so {H} goes up to {C}.', f'{f(o)} and {L} *make 10*.'
        return f'{H} needs {f(x)} to make {f(nx)}. Then {f(lo - x)} more makes {C}.', f'{H} and {f(x)} *make {f(nx)}*. / Then {f(lo - x)} more.'
    da, db = digits(a), digits(b); nz = [i for i, x in enumerate(digits(lo)) if x]
    if len(nz) == 1 and nz[0] < 7:                                                                # one place changes
        i = nz[0]; p = PLACES[i]; x = digits(hi)[i] if i < len(digits(hi)) else 0; y = digits(lo)[i]
        if x + y < 10: return f'Only the {p} change: {x} + {y} = {x + y}. The other digits stay the same.', f'Only the *{p}* change: / {x} + {y} = {x + y}.'
        if i + 1 < len(PLACES): return f'{x} {p} and {ones(y, p)} make {x + y} {p}. 10 {p} make 1 {PLACES[i + 1][:-1]}.', f'{x} {p} and {y} more / make *{x + y} {p}*.'
    m = max(len(da), len(db)); da += [0] * (m - len(da)); db += [0] * (m - len(db)); k = 0; ex = None
    for i in range(m):
        k = da[i] + db[i] + k
        if k >= 10 and ex is None: ex = i, k
        k = 1 if k >= 10 else 0
    if ex is None:
        if c < 100: return f'Ones: {da[0]} + {db[0]} = {da[0] + db[0]}. Tens: {da[1]} + {db[1]} = {da[1] + db[1]}. That is {C}.', f'Ones: {da[0]} + {db[0]} = {da[0] + db[0]}. / Tens: {da[1]} + {db[1]} = {da[1] + db[1]}.'
        return 'We add ones to ones and tens to tens, because only the same places go together.', '*Ones* with ones, / *tens* with tens.'
    i, k = ex; p, q = PLACES[i], PLACES[i + 1]
    return f'The {p} make {k}. 10 {p} make 1 {q[:-1]}, so we exchange.', f'I exchange *10 {p}* / for *1 {q[:-1]}*.'


def sub(a, b, g=0):
    a, b = F(a), F(b); c = a - b; A, Bb, C = f(a), f(b), f(c)
    if a.denominator > 1 or b.denominator > 1: return dec(a, b, '−')
    if b == 0: return f'Taking away 0 takes nothing, so the number stays {C}.', 'Take away *0* takes nothing.'
    if c == 0: return f'We take away all {A}, so nothing is left.', 'Take away *all* leaves 0.'
    if a > 0 > c: return f'{A} back takes us to 0. Then {f(-c)} more takes us below 0, to {C}.', f'Back *{A}* to 0. / Then {f(-c)} more.'
    if b == 1 and a % 10: return f'1 less than {A} is the number just before it: {C}.', '*1 less* is the number before.'
    if a <= 10:
        if a == 10: return f'{C} and {Bb} make 10. Take away {Bb} and {C} is left.', f'{C} and {Bb} *make 10*.'
        return f'{A} is {Bb} and {C}. Take away the part {Bb}, and the part {C} is left.', f'{A} is *{Bb} and {C}*. / Take away {Bb}.'
    for i, p in ((10 ** 6, 'millions'), (10 ** 5, 'hundred thousands'), (10 ** 4, 'ten thousands'), (1000, 'thousands'), (100, 'hundreds'), (10, 'tens')):
        if a % i == 0 and b % i == 0 and a / i < 1000:
            x, y, z = a / i, b / i, c / i; return f'{ones(x, p)} take away {ones(y, p)} leaves {ones(z, p)}. {ones(z, p)} is {C}.', f'Take away the *{p}*: / {f(x)} − {f(y)} = {f(z)}.'
    o = a % 10
    if b < 10:
        if o == b: return f'We take away all the ones. The tens stay, so {C} is left.', 'Take away *all the ones*. / The tens stay.'
        if o > b: return f'Only the ones change: {f(o)} − {Bb} = {f(o - b)}. The ' + ('ten stays' if a < 20 else 'tens stay the same') + '.', f'Only the *ones* change: / {f(o)} − {Bb} = {f(o - b)}.'
        if o == 0: return f'1 ten is 10 ones. 10 − {Bb} = {f(10 - b)}, and the other tens stay.', f'Open *1 ten*: / 10 − {Bb} = {f(10 - b)}.'
        return f'It is easy to stop at {f(a - o)}, so we split {f(b)} into {f(o)} and {f(b - o)}.', f'Take {f(o)} to *get to {f(a - o)}*. / Then take {f(b - o)} more.'
    if a <= 20: return f'{C} and {Bb} make {A}, so {A} take away {Bb} is {C}.', f'Think add: / {Bb} and {C} make {A}.'
    if a - b < 10 and a < 1000: return f'From {Bb} to {A} is only {ones(c, "steps")}, so the difference is {C}.', f'Count up / from {Bb} to {A}.'
    db = digits(b); nz = [i for i, x in enumerate(db) if x]; da = digits(a)
    if len(nz) == 1 and nz[0] < 7:
        i = nz[0]; p = PLACES[i]
        if da[i] >= db[i]: return f'Only the {p} change: {da[i]} − {db[i]} = {da[i] - db[i]}. The other digits stay the same.', f'Only the *{p}* change: / {da[i]} − {db[i]} = {da[i] - db[i]}.'
        return f'{da[i]} {p} are not enough, so 1 {PLACES[i + 1][:-1]} is exchanged for 10 {p}.' if da[i] != 1 else f'1 {p[:-1]} is not enough, so 1 {PLACES[i + 1][:-1]} is exchanged for 10 {p}.', f'I exchange *1 {PLACES[i + 1][:-1]}* / for *10 {p}*.'
    db += [0] * (len(da) - len(db))
    for i in range(len(da)):
        if da[i] < db[i]:
            p, q = PLACES[i], PLACES[i + 1][:-1]
            return f'{ones(da[i], p)} is less than {ones(db[i], p)}, so we exchange 1 {q} for 10 {p}.', f'I exchange *1 {q}* / for *10 {p}*.'
    if a < 100: return f'Ones: {da[0]} − {db[0]} = {da[0] - db[0]}. Tens: {da[1]} − {db[1]} = {da[1] - db[1]}. That is {C}.', f'Ones: {da[0]} − {db[0]} = {da[0] - db[0]}. / Tens: {da[1]} − {db[1]} = {da[1] - db[1]}.'
    return 'We take ones from ones and tens from tens, because only the same places go together.', '*Ones* from ones, / *tens* from tens.'


def places(v):
    s = f(v); return len(s.split('.')[1]) if '.' in s else 0


def dec(a, b, op):
    c = a + b if op == '+' else a - b; k = max(places(a), places(b)); u = {1: 'tenths', 2: 'hundredths', 3: 'thousandths'}.get(k)
    if not u or re.search('/', f(a) + f(b)): return None
    m = 10 ** k; x, y, z = a * m, b * m, c * m; A, Bb, C = f(a), f(b), f(c)
    if c == 1: return f'{f(x)} {u} and {f(y)} {u} make {f(m)} {u}. That is 1 whole.', f'*{f(m)} {u}* make 1 whole.'
    if a == 1 and op == '−': return f'1 whole is {f(m)} {u}. {f(m)} − {f(y)} = {f(z)} {u}.', f'1 whole is *{f(m)} {u}*.'
    if max(x, y) <= 200: return f'{ones(x, u)} {"and" if op == "+" else "take away"} {ones(y, u)} {"make" if op == "+" else "leaves"} {ones(z, u)}. That is {C}.', f'Think in *{u}*: / {f(x)} {op} {f(y)} = {f(z)}.'
    if len([1 for ch in f(b).replace('.', '').replace(',', '') if ch != '0']) == 1:
        p = {1: 'tenths', 2: 'hundredths', 3: 'thousandths'}.get(places(b)) or PLACES[len(str(int(b))) - 1]
        return f'The points line up, so {p} go with {p}. {"Add" if op == "+" else "Take away"} {ones(b * 10 ** places(b) if places(b) else F(str(int(b))[0]), p)}.', f'Line up the points: / *{p}* with {p}.'
    return f'The points line up, so tenths go with tenths and ones go with ones.', 'Line up the *points*: / tenths with tenths.'


def mul(a, b, g=0):
    a, b = F(a), F(b); c = a * b; A, Bb, C = f(a), f(b), f(c)
    if a.denominator > 1 or b.denominator > 1: return muldec(a, b)
    if 0 in (a, b): return '0 groups, or groups of 0, have nothing in them. The answer is 0.', 'Groups of *0* have nothing.'
    if 1 in (a, b): n = max(a, b); return f'1 group of {f(n)} is just {f(n)}. Multiplying by 1 changes nothing.', f'*1 group* of {f(n)} is {f(n)}.'
    for p, w in ((1000, 'thousands'), (100, 'hundreds'), (10, 'tens')):
        if p in (a, b):
            n = b if a == p else a
            return f'{A} × {Bb} is the same as {f(n)} {w}. {f(n)} {w} is {C}.', f'{A} × {Bb} / is *{f(n)} {w}*.'
    if a <= 12 and b <= 12:
        if a == 2: return f'2 groups of {Bb} is double {Bb}: {Bb} + {Bb} = {C}.', f'2 groups is a *double*: / {Bb} + {Bb}.'
        if b == 2: return f'{A} groups of 2 is the same as double {A}: {A} + {A} = {C}.', f'{A} × 2 is *double {A}*.'
        if 5 in (a, b):
            n = b if a == 5 else a
            if n % 2 == 0: return f'5 is half of 10. 10 × {f(n)} = {f(10 * n)}, and half of {f(10 * n)} is {C}.', f'5 is *half of 10*. / Half of {f(10 * n)}.'
            return f'{grp(n, 5)}: count in 5s, {f(n)} times, and we land on {C}.', f'{f(n)} *groups of 5*. / Count in 5s.'
        if 9 in (a, b):
            n = b if a == 9 else a; return f'9 groups is 1 group less than 10 groups. {f(10 * n)} − {f(n)} = {C}.', f'*1 group less* / than 10 × {f(n)}.'
        if 4 in (a, b): n = b if a == 4 else a; return f'4 groups is double, then double again: {f(n)}, {f(2 * n)}, {C}.', f'4 times is *double, double*: / {f(n)}, {f(2 * n)}, [{C}].'
        if 3 in (a, b): n = b if a == 3 else a; return f'3 groups is 2 groups and 1 more: {f(2 * n)} + {f(n)} = {C}.', f'*Double* {f(n)} is {f(2 * n)}. / Then 1 more {f(n)}.'
        if 11 in (a, b) or 12 in (a, b):
            t = 11 if 11 in (a, b) else 12; n = b if a == t else a; k = t - 10
            return f'{t} groups is 10 groups and {grp(k, n).split(" of")[0]} more: {f(k * n)} + {f(10 * n)} = {C}.', f'{t} is *10 and {k}*: / {f(k * n)} + {f(10 * n)}.'
        if a == b: return f'{A} rows of {A} make a square. {f(a * (a - 1))} + {A} = {C}.', f'{A} *equal groups* of {A}.'
        if 6 in (a, b): n = b if a == 6 else a; return f'6 groups is 5 groups and 1 more: {f(5 * n)} + {f(n)} = {C}.', f'5 × {f(n)} = {f(5 * n)}. / Then *1 more group*.'
        n, m = (b, a) if a in (7, 8) else (a, b)
        if m == 7: return f'7 groups is 5 groups and 2 groups: {f(2 * n)} + {f(5 * n)} = {C}.', f'7 is *5 and 2*: / {f(2 * n)} + {f(5 * n)}.'
        return f'8 groups is double 4 groups. 4 × {f(n)} = {f(4 * n)}, and double {f(4 * n)} is {C}.', f'*Double* 4 × {f(n)}: / {f(4 * n)} + {f(4 * n)}.'
    za, zb = tz(a), tz(b); x, y = a / 10 ** za, b / 10 ** zb; z = za + zb
    if z and (x < 13 and y < 13) and z <= 6:
        w = {1: 'tens', 2: 'hundreds', 3: 'thousands', 4: 'ten thousands', 5: 'hundred thousands', 6: 'millions'}[z]
        if za and zb: return f'{f(x)} × {f(y)} = {f(x * y)}. {["", "Tens", "Hundreds", "Thousands", "Ten thousands", "Hundred thousands"][za]} times {["", "tens", "hundreds", "thousands", "ten thousands", "hundred thousands"][zb]} make {w}, so it is {ones(x * y, w)}.', f'{f(x)} × {f(y)} = {f(x * y)}. / The answer is in *{w}*.'
        n, t = (a, b) if zb else (b, a); m = y if zb else x
        return f'{f(t)} is {ones(m, w)}. {f(n)} × {ones(m, w)} = {ones(x * y, w)}, and that is {C}.', f'{f(t)} is *{ones(m, w)}*. / {f(n)} × {f(m)} = {f(x * y)}.'
    s, l = min(a, b), max(a, b)
    if s <= 12 and l < 100 and l % 10:
        o = l % 10; t = l - o; return f'{f(l)} is {f(o)} and {f(t)}. {f(s * o)} + {f(s * t)} = {C}.', f'Split {f(l)}: / {f(s)} × {f(o)} = {f(s * o)}, / {f(s)} × {f(t)} = {f(s * t)}.'
    if s < 10: return f'We multiply each place by {f(s)}, ones first, and then put the parts together.', f'Multiply *each place* by {f(s)}. / Ones first.'
    o = s % 10; t = s - o
    if s < 100 and o: return f'{f(s)} is {f(o)} and {f(t)}. {f(l * o)} + {f(l * t)} = {C}.', f'I multiply by the *ones*, / then by the *tens*.'
    return f'{A} × {Bb} means {A} equal groups of {Bb}. The parts add up to {C}.', f'*Multiply* is equal groups.'


def tz(n):
    n = int(n); k = 0
    while n and n % 10 == 0: n //= 10; k += 1
    return k


def muldec(a, b):
    c = a * b; A, Bb, C = f(a), f(b), f(c)
    if '/' in A + Bb: return None
    if a.denominator == 1 and b.denominator > 1: a, b = b, a
    for p, w in ((10, 1), (100, 2), (1000, 3)):
        if b == p: return f'Each digit is worth {f(p)} times as much, so it moves {w} place{"s" if w > 1 else ""} to the left.', f'*{f(p)} times* as much: / digits move {w} left.'
    k = places(a) + places(b); x, y = a * 10 ** places(a), b * 10 ** places(b); u = {1: 'tenths', 2: 'hundredths', 3: 'thousandths'}.get(k)
    if not u: return None
    if b.denominator == 1: return f'{f(a)} is {ones(x, u)}. {f(x)} × {f(y)} = {f(x * y)}, so the answer is {f(x * y)} {u}.', f'{f(a)} is *{ones(x, u)}*. / {f(x)} × {f(y)} = {f(x * y)}.'
    return f'{f(x)} × {f(y)} = {f(x * y)}. The answer is in {u}, so it is {C}.', f'{f(x)} × {f(y)} = {f(x * y)}. / The answer is in *{u}*.'


def div(a, b, g=0):
    a, b = F(a), F(b)
    if not b: return None
    c = a / b; A, Bb, C = f(a), f(b), f(c)
    if '/' in A + Bb + C: return None
    if a.denominator > 1 or b.denominator > 1 or c.denominator > 1:
        for p, w in ((10, 1), (100, 2), (1000, 3)):
            if b == p: return f'Each digit is worth 1/{f(p)} as much, so it moves {w} place{"s" if w > 1 else ""} to the right.', f'Share by *{f(p)}*: / digits move {w} right.'
        return f'Divide undoes multiply. {C} × {Bb} = {A}, so {A} ÷ {Bb} = {C}.', f'Think *multiply*: / {C} × {Bb} = {A}.'
    if a == 0: return f'There is nothing to share, so each group gets 0.', '*0* shared is still 0.'
    if b == 1: return f'All {A} go in 1 group, so there are {C} in it.', f'*1 group* gets all {A}.'
    if a == b: return f'{A} shared into {A} groups is 1 in each group.', f'{A} shared by {A} / is *1 each*.'
    if b == 2 and a <= 40: return f'Dividing by 2 is finding half. {C} + {C} = {A}, so half of {A} is {C}.', f'*Half* means 2 equal parts. / {C} + {C} = {A}.'
    for p, w in ((1000, 'thousands'), (100, 'hundreds'), (10, 'tens')):
        if b == p: return f'{A} is {ones(c, w)}, so there are {C} groups of {Bb} in it.' if c != 1 else f'{A} is 1 {w[:-1]}.', f'{A} is *{ones(c, w)}*.'
    if b <= 12 and c <= 12: return f'Divide undoes multiply. {C} × {Bb} = {A}, so {A} ÷ {Bb} = {C}.', f'Divide *undoes* multiply. / {C} × {Bb} = {A}.'
    z = min(tz(a), tz(c)) if b < 13 else 0
    if z and a / 10 ** z % b == 0 and z <= 6:
        w = {1: 'tens', 2: 'hundreds', 3: 'thousands', 4: 'ten thousands', 5: 'hundred thousands', 6: 'millions'}[z]
        return f'{A} is {ones(a / 10 ** z, w)}. {f(a / 10 ** z)} ÷ {Bb} = {f(c / 10 ** z)}, so each group gets {ones(c / 10 ** z, w)}.', f'Think in *{w}*: / {f(a / 10 ** z)} ÷ {Bb} = {f(c / 10 ** z)}.'
    if tz(b) and tz(a) >= tz(b): k = 10 ** tz(b); return f'Divide both numbers by {f(k)} and the answer stays the same: {f(a / k)} ÷ {f(b / k)} = {C}.', f'Think *{f(a / k)} ÷ {f(b / k)}*: / the same answer.'
    return f'Divide undoes multiply. {C} × {Bb} = {A}, so {A} ÷ {Bb} = {C}.', f'Divide *undoes* multiply. / {C} × {Bb} = {A}.'


OPS = {'+': (add, lambda a, b: a + b), '−': (sub, lambda a, b: a - b), '×': (mul, lambda a, b: a * b), '÷': (div, lambda a, b: a / b if b else None)}
KINDS = []


def kind(fn): KINDS.append(fn); return fn


def ok(v, it, w=None):
    """the value worked out here is the key"""
    k = num(re.sub(r'^QR |[^\d,./ −-]+$', '', answer(it)).replace('−', '-').strip()); return v is not None and k is not None and k == v


# "7 + 5 = _"  "_ = 2 + 1"
@kind
def bare(it):
    t = line(it); t = re.sub(r'^(Add|Subtract|Multiply|Divide|Work it out|Find|Work out)\b(?: the \w+)?[.:]? ', '', t); t = re.sub(r'\.$', '', t)
    m = re.fullmatch(rf'{N} ?([+−×÷]) ?{N}(?: ?= ?_)?', t) or re.fullmatch(rf'_ ?= ?{N} ?([+−×÷]) ?{N}', t)
    if not m: return None
    a, op, b = num(m[1]), m[2], num(m[3]); fn, w = OPS[op]; c = w(a, b)
    if not ok(c, it): return None
    r = fn(a, b)
    return r and (r[0], r[1], f'{f(a)} {op} {f(b)} = [{f(c)}].')


# "8 + _ = 10"  "_ − 3 = 4"  "10 = 6 + _"  "6 × _ = 24"  "_ ÷ 5 = 4"
@kind
def missing(it):
    t = re.sub(r'^(Find the missing (?:number|part)|What is missing|Fill in the box(?:es)?|Complete(?: the number sentence)?)[.?:]? ', '', line(it)); m = re.fullmatch(rf'({N}|_) ?([+−×÷]) ?({N}|_) ?= ?({N}|_)', t)
    if m: a, op, b, c = m[1], m[3], m[4], m[6]
    else:
        m = re.fullmatch(rf'({N}|_) ?= ?({N}|_) ?([+−×÷]) ?({N}|_)', t)
        if not m: return None
        c, a, op, b = m[1], m[3], m[5], m[6]
    if (a, b, c).count('_') != 1 or c == '_': return None
    C = num(c); A, Bb = (None if x == '_' else num(x) for x in (a, b))
    if op == '+':
        k = A if A is not None else Bb; x = C - k; s = f'{f(k)} + [{f(x)}] = {f(C)}.' if A is not None else f'[{f(x)}] + {f(k)} = {f(C)}.'
        if x.denominator > 1 or k.denominator > 1: r = dec(k, x, '+') if C != 1 else dec(k, x, '+')
        elif C in (10, 100, 1000): r = f'{f(k)} and {f(x)} make {f(C)}, so the missing part is {f(x)}.', f'{f(k)} and [{f(x)}] / *make {f(C)}*.'
        elif C > 10 and k < 10 and x % 10 == 0 or C > 10 and x < 10 and k % 10 == 0: r = f'{f(C)} is {pv(C)}. We have {f(k)}, so {f(x)} is missing.', f'{f(C)} is *{pv(C)}*.'
        else: r = f'The 2 parts make the whole. The whole is {f(C)}, so the other part is {f(C)} − {f(k)} = {f(x)}.', f'The *parts* make the whole. / The whole is {f(C)}.'
    elif op == '−':
        if A is None: x = C + Bb; r = f'Add undoes take away. {f(C)} + {f(Bb)} = {f(x)}, so we start at {f(x)}.', 'Add *undoes* take away.'; s = f'[{f(x)}] − {f(Bb)} = {f(C)}.'
        else: x = A - C; r = f'{f(A)} is {f(C)} and {f(x)}. {f(C)} is left, so {f(x)} is the part we took away.', f'{f(A)} is *{f(C)}* and [{f(x)}].'; s = f'{f(A)} − [{f(x)}] = {f(C)}.'
    elif op == '×':
        k = A if A is not None else Bb
        if not k: return None
        x = C / k; s = f'{f(k)} × [{f(x)}] = {f(C)}.' if A is not None else f'[{f(x)}] × {f(k)} = {f(C)}.'
        r = f'Divide undoes multiply. {f(C)} ÷ {f(k)} = {f(x)}, so the missing number is {f(x)}.', 'Divide *undoes* multiply.'
    else:
        if A is None: x = C * Bb; r = f'Multiply undoes divide. {f(C)} × {f(Bb)} = {f(x)}, so we start with {f(x)}.', 'Multiply *undoes* divide.'; s = f'[{f(x)}] ÷ {f(Bb)} = {f(C)}.'
        else:
            if not C: return None
            x = A / C; r = f'{f(x)} groups of {f(C)} make {f(A)}, so {f(A)} is divided by {f(x)}.', f'Think *multiply*: / [{f(x)}] × {f(C)} = {f(A)}.'; s = f'{f(A)} ÷ [{f(x)}] = {f(C)}.'
    return (r[0], r[1], s) if r and ok(x, it) else None


def pv(n, sep=' and '):
    """34 -> 3 tens and 4 ones"""
    L = [ones(d, PLACES[i]) for i, d in reversed(list(enumerate(digits(n)))) if d]
    return sep.join(L) if len(L) < 3 else ', '.join(L[:-1]) + ' and ' + L[-1]


# a number split into its places: "9 + 600 + 90 = _", "272 = 200 + _ + 2", "3 tens and 4 ones = _"
@kind
def split(it):
    t = line(it)
    m = re.fullmatch(rf'{N} = ((?:{N}|_)(?: \+ (?:{N}|_)){{2,}})', t)
    if m:
        w = num(m[1]); P = m[2].split(' + ')
        if P.count('_') != 1: return None
        x = w - sum(num(p) for p in P if p != '_')
        if not ok(x, it) or w.denominator > 1 or digits(x).count(0) != len(digits(x)) - 1: return None
        p = PLACES[len(digits(x)) - 1]; k = ones(digits(x)[-1], p)
        return f'{m[1]} has {k}, and {k} is {f(x)}.', f'{m[1]} has *{k}*.', f'{k} is [{f(x)}].'
    m = re.fullmatch(rf'({N}(?: \+ {N}){{2,}}) = _', t)
    if m:
        P = [num(p) for p in m[1].split(' + ')]; v = sum(P)
        if not ok(v, it): return None
        whole = all(p.denominator == 1 and p and digits(p).count(0) == len(digits(p)) - 1 for p in P) and len({len(digits(p)) for p in P}) == len(P)
        if whole: return f'Each part has its own place, so {f(v)} is {pv(v)}.' if len(P) < 4 else 'Each part goes in its own place, so no digits mix.', 'Each part has *its own place*.', f'{m[1]} / = [{f(v)}].' if len(P) < 5 else f'The number is [{f(v)}].'
        if any(p.denominator > 1 for p in P): return 'Each digit goes in its own place: ones, tenths, hundredths, thousandths.', 'Each digit has *its own place*.', f'The number is [{f(v)}].'
        if len(P) == 3:
            for i, j, k in ((0, 1, 2), (1, 2, 0), (0, 2, 1)):
                if (P[i] + P[j]) % 10 == 0: return f'We can add in any order. {f(P[i])} and {f(P[j])} make {f(P[i] + P[j])}. Then {f(P[k])} more makes {f(v)}.', f'{f(P[i])} and {f(P[j])} *make {f(P[i] + P[j])}*. / Then {f(P[k])} more.', f'{m[1]} / = [{f(v)}].'
            for i, j, k in ((0, 1, 2), (1, 2, 0), (0, 2, 1)):
                if P[i] == P[j]: return f'We can add in any order. Double {f(P[i])} is {f(2 * P[i])}, and {f(P[k])} more makes {f(v)}.', f'*Double* {f(P[i])} is {f(2 * P[i])}. / Then {f(P[k])} more.', f'{m[1]} / = [{f(v)}].'
        if len(set(P)) == 1: return f'There are {len(P)} equal groups of {f(P[0])}, so it is {len(P)} × {f(P[0])}.', f'{len(P)} *equal groups* of {f(P[0])}.', f'{len(P)} × {f(P[0])} = [{f(v)}].'
        return f'We can add in any order. {f(P[0] + P[1])} and {f(sum(P[2:]))} make {f(v)}.', f'{f(P[0])} + {f(P[1])} = {f(P[0] + P[1])}. / Then the *other part*.', f'The total is [{f(v)}].'
    m = re.fullmatch(r'(\d+) (hundreds?|tens?)(?:(?:,? and|,) (\d+) (tens?|ones?))?(?:(?:,? and|,) (\d+) ones?)? = _', t)
    if m:
        U = {'h': 100, 't': 10, 'o': 1}; v = int(m[1]) * U[m[2][0]] + (int(m[3]) * U[m[4][0]] if m[3] else 0) + (int(m[5]) if m[5] else 0)
        if ok(F(v), it): u = m[2].rstrip('s'); return f'1 {u} is {U[u[0]]}, so {ones(int(m[1]), u + "s")} is {f(int(m[1]) * U[u[0]])}. The digits show the places.', f'1 {u} is *{U[u[0]]}*.', f'{plain(it.get("prompt")).rstrip("= ")} / = [{f(v)}].'


WORDS = dict(zip('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(), range(20)), **dict(zip('twenty thirty forty fifty sixty seventy eighty ninety'.split(), range(20, 100, 10))))


def worded(s):
    v = t = 0
    for w in re.findall(r'[a-z]+', s.lower()):
        if w == 'and': continue
        if w in WORDS: v += WORDS[w]
        elif w == 'hundred': v *= 100
        elif w == 'thousand': t += v * 1000; v = 0
        else: return None
    return t + v


@kind
def words(it):
    m = re.fullmatch(r'([a-z][a-z -]+?)(?: = _)?', line(it))
    if not m: return None
    v = worded(m[1])
    if v and ok(F(v), it): return (f'The words tell each place: {pv(v)}.' if v > 19 and len([d for d in digits(v) if d]) < 5 else f'{cap(m[1])} is the word for {f(v)}.'), 'The words tell / *each place*.' if v > 19 else 'I read the *word*.', f'The number is [{f(v)}].'


# "10 more than 43"  "1 less than 7 = _"  "Find 250 less than 600."
@kind
def more(it):
    m = re.fullmatch(rf'(?:Find |What is )?{N} (more|less|fewer) than {N}(?: = _|\.|\?| _)*', line(it))
    if not m: return None
    d, up, a = num(m[1]), m[2] == 'more', num(m[3]); v = a + d if up else a - d
    if not ok(v, it): return None
    r = add(a, d) if up else sub(a, d); r = r and list(r)
    if d == 1: r = [f'1 {"more" if up else "less"} is the {"next number" if up else "number just before"} when we count.', f'*1 {"more" if up else "less"}* is / the {"next number" if up else "number before"}.']
    return r and (r[0], r[1], f'{m[1]} {m[2]} than {m[3]} / is [{f(v)}].')


# counting on or back: "0, 2, 4, _"  "150, _, 250, 300"
@kind
def count(it):
    t = re.sub(r'^(?:Count (?:on|back|up|down)?(?: ?in [\d,]+s)?|Fill in the box(?:es)?|What comes next|What is the missing number|Write the missing numbers?|Write the next number|Complete|Find the missing number|Keep counting)[.:?]? ', '', line(it)); P = [x.strip() for x in re.split(r', (?!\d{3}\b(?!,? ))|,(?= )', t.rstrip('.'))]
    if len(P) < 3 or not all(p == '_' or num(p) is not None for p in P) or not 1 <= P.count('_') <= 2 or P.count('_') > len(P) - 2: return None
    I = [i for i, p in enumerate(P) if p != '_']; d = (num(P[I[-1]]) - num(P[I[0]])) / (I[-1] - I[0])
    if not d: return None
    V = [num(P[I[0]]) + d * (i - I[0]) for i in range(len(P))]
    if any(p != '_' and num(p) != v for p, v in zip(P, V)): return None
    X = [v for p, v in zip(P, V) if p == '_']; k = [num(x) for x in re.findall(N, answer(it))]
    if k != X: return None
    if '/' in f(d): return None
    w = f'{f(abs(d))} {"more" if d > 0 else "less"}'; i = P.index('_'); L = (', '.join(f'[{f(v)}]' if p == '_' else f(v) for p, v in zip(P, V))).split(', ')
    b = f'{f(V[i - 1])} {"+" if d > 0 else "−"} {f(abs(d))} = {f(V[i])}' if i else f'{f(V[1])} {"−" if d > 0 else "+"} {f(abs(d))} = {f(V[0])}'
    say = ', '.join(L[:7]) if len(L) < 8 else ', '.join(L[max(0, i - 3):i + 3])
    return f'Each number is {w} than the one before. {b}.', f'Each number is *{w}*.', say + '.'


# "55 _ 39"  Write <, > or =.   (each side can be a sum)
SIGN = {'<': 'less than', '>': 'greater than', '=': 'equal to'}


def side(s):
    s = s.strip()
    if num(s) is not None: return num(s)
    m = re.fullmatch(rf'{N} ([+−×÷]) {N}', s)
    if m: return OPS[m[2]][1](num(m[1]), num(m[3]))
    if re.fullmatch(rf'{N}(?: \+ {N})+', s): return sum(num(x) for x in s.split(' + '))
    m = re.fullmatch(r'(\d+) tens?(?: and| ,)? (\d+) ones?', s)
    return F(int(m[1]) * 10 + int(m[2])) if m else None


def compare(x, y, X, Y):
    """why x is less than, greater than or the same as y: X and Y as shown"""
    w = 'less' if x < y else 'greater'
    if x == y: return f'Both sides are {f(x)}, and equal means the same amount.' if '/' not in X + Y else f'{X} and {Y} are the same amount.', '*Equal* means / the same amount.'
    sx = '' if num(X) is not None else f'{X} is {f(x)}. '; sy = '' if num(Y) is not None else f'{Y} is {f(y)}. '
    if sx or sy: return f'{sx}{sy}{f(x)} is {w} than {f(y)}.', (f'{X} / is *{f(x)}*.' if sx else f'{Y} / is *{f(y)}*.')
    if '/' in X + Y: return fcmp(x, y, X, Y)
    if x.denominator > 1 or y.denominator > 1:
        k = max(places(x), places(y)); a, b = (f'{float(v):.{k}f}' for v in (x, y)); A, Bb = a.split('.'), b.split('.')
        if int(x) != int(y): return f'The ones are worth more than the parts after the point: {int(x)} is {w} than {int(y)}.', 'Look at the *ones* first.'
        for i, (p, q) in enumerate(zip(A[1], Bb[1])):
            if p != q: u = ('tenths', 'hundredths', 'thousandths', 'ten-thousandths')[i]; return f'{"The ones are the same" if i == 0 else "The first places are the same"}. {ones(int(p), u)} is {w} than {ones(int(q), u)}.', f'Look at the *{u}*: / {p} is {w} than {q}.'
    a, b = digits(x), digits(y)
    if len(a) == len(b) == 1 or max(x, y) <= 10: lo, hi = min(x, y), max(x, y); return f'{f(lo)} comes before {f(hi)} when we count, so {f(x)} is {w}.', f'{f(lo)} comes *before* {f(hi)}.'
    if len(a) != len(b): i = max(len(a), len(b)) - 1; p = PLACES[i]; l = f(min(x, y)); return f'{f(max(x, y))} has {p}. {l} has no {p}, so {l} is less.', f'{l} has *no {p}*.'
    i = max(i for i in range(len(a)) if a[i] != b[i]); p = PLACES[i]
    return f'{"The first digits are the same. " if i < len(a) - 1 else ""}{cap(ones(a[i], p))} is {w} than {ones(b[i], p)}.', f'Look at the *{p}*: / {a[i]} is {w} than {b[i]}.'


def fcmp(x, y, X, Y):
    w = 'less' if x < y else 'greater'; m, n = (re.fullmatch(r'(\d+)/(\d+)', z) for z in (X, Y))
    if m and n:
        if m[2] == n[2]: return f'The parts are the same size, and {m[1]} parts is {w} than {n[1]} parts.'.replace(' 1 parts', ' 1 part'), f'The parts are the *same size*. / {m[1]} is {w} than {n[1]}.'
        if m[1] == n[1]: return f'More equal parts means smaller parts, so 1/{max(int(m[2]), int(n[2]))} is smaller than 1/{min(int(m[2]), int(n[2]))}.', 'More equal parts means / *smaller parts*.'
        d = __import__('math').lcm(int(m[2]), int(n[2])); a, b = int(x * d), int(y * d)
        sx = '' if int(m[2]) == d else f'{X} = {a}/{d}'; sy = '' if int(n[2]) == d else f'{Y} = {b}/{d}'
        return f'Make the parts the same size: {" and ".join(z for z in (sx, sy) if z)}. {a} is {w} than {b}.', f'Make the parts / the *same size*: / {a}/{d} and {b}/{d}.'
    return f'{X} is {w} than {Y}, because the wholes come first and then the parts.', 'Look at the *wholes* first.'


@kind
def sign(it):
    t = re.sub(r'^.*?(?:<, >,? or =|< or >|<, = or >|greater than, less than or equal to|Circle the sign|Write the sign)[.:?]? ?', '', line(it)); t = re.sub(r'( < > =| < = >)$', '', t)
    m = re.fullmatch(r'([^_=<>]+) _ ([^_=<>]+?)\.?', t); a = answer(it)[:1]
    if not m or a not in SIGN: return None
    x, y = side(m[1]), side(m[2])
    if x is None or y is None or a != ('<' if x < y else '>' if x > y else '='): return None
    r = compare(x, y, m[1].strip(), m[2].strip())
    X, Y = m[1].strip(), m[2].strip(); s = f'{X} [is {SIGN[a]}] {Y}.' if a != '=' else f'{X} [is equal to] {Y}.'
    if spoken(s) > 7: s = f'{X} / [is {SIGN[a]}] / {Y}.'
    return r[0], r[1], s


def spoken(c):
    c = re.sub(r'[*\[\]]', '', c); return len(re.findall(r'\d[\d,.]*(?:/\d+)?|[+−×÷=<>°%]|[A-Za-z][\w’\'²³-]*', c))


# "Which is more: 10 or 3?"  "Circle the greater number."
BIG = r'(more|greater|bigger|larger|greatest|biggest|largest|less|smaller|fewer|smallest|least)'


@kind
def which(it):
    p = plain(it.get('prompt')); m = re.fullmatch(rf'Which (?:number )?is {BIG}(?: number)?[:,]? {N} or {N}\?', p); V = None
    if m: V, w = [m[2], m[3]], m[1]
    else:
        m = re.fullmatch(rf'(?:Circle|Tap|Write|Find) the {BIG}(?: number| decimal| fraction| one)?\.?', p)
        if not m: return None
        w = m[1]; ch = [plain(c) for c in it.get('choices') or []] or [x for x in plain(it.get('work')).split(' ')]
        V = [c for c in ch if num(c) is not None]
        if len(V) < 2 or len(V) != len(ch): return None
    v = [num(x) for x in V]; up = w[0] in 'mgbl' and not w.startswith('le'); best = max(v) if up else min(v)
    if num(answer(it)) != best or v.count(best) > 1: return None
    o = (max if not up else min)([x for x in v if x != best], key=lambda x: abs(x - best)) if len(v) == 2 else None
    if o is None: o = (max if up else min)([x for x in v if x != best])
    X, Y = V[v.index(best)], V[v.index(o)]; r = compare(best, o, X, Y)
    return r and (r[0], r[1], f'[{X}] is {w}.' if w[-2:] != 'st' else f'[{X}] is the {w}.')


# "Round 1,530 to the nearest 100"
RP = {'ten': 10, 'hundred': 100, 'thousand': 1000, 'ten thousand': 10000, 'whole number': 1, 'one': 1, 'tenth': F(1, 10), 'hundredth': F(1, 100), 'thousandth': F(1, 1000), 'dollar': 1, 'riyal': 1}


@kind
def rounding(it):
    m = re.search(rf'[Rr]ound (?:QR )?{N} (?:cm |kg |m )?to (?:the nearest )?(?:{N}|([a-z ]+?)|(\d) decimal places?)[.?]?(?: _)*$', line(it))
    if not m: return None
    v = num(m[1]); p = num(m[2]) if m[2] else F(RP.get(m[3], 0)) if m[3] else F(1, 10 ** int(m[4]))
    if not p: return None
    lo = v // p * p; hi = lo + p; r = v - lo; ans = hi if r * 2 >= p else lo
    if not ok(ans, it): return None
    A = f(ans) if not (p < 1) else f'{float(ans):,.{places(p)}f}'
    if r == 0: return f'{m[1]} is already on the count, so it stays.', f'{m[1]} is *already there*.', f'It stays [{A}].'
    g = lambda z: f(z) if p >= 1 else f'{float(z):,.{places(p)}f}'
    if r * 2 == p: return f'{m[1]} is halfway between {g(lo)} and {g(hi)}. Halfway rounds up.', '*Halfway* rounds up.', f'{m[1]} rounds to [{A}].'
    return f'{m[1]} is between {g(lo)} and {g(hi)}. It is closer to {g(ans)}.', f'{m[1]} is *closer* / to {g(ans)}.', f'{m[1]} rounds to [{A}].'


# "Half of 8"  "Double 6 = _"  "Find a quarter of 20."
@kind
def halves(it):
    t = re.sub(r'^(Find|What is|Work out) ', '', line(it)); t = re.sub(r'( = _|[.?]| _)+$', '', t)
    m = re.fullmatch(rf'(?i)double {N}', t)
    if m:
        a = num(m[1])
        if ok(2 * a, it):
            if a > 10 and a % 10 and a.denominator == 1 and a < 100: o, k = a % 10, a - a % 10; return f'Double means 2 of the same. Ones: {f(o)} + {f(o)} = {f(2 * o)}. Tens: {f(k)} + {f(k)} = {f(2 * k)}.', f'*Double* means 2 of the same. / {f(2 * o)} + {f(2 * k)}.', f'Double {f(a)} is [{f(2 * a)}].'
            return f'Double means 2 of the same: {f(a)} + {f(a)} = {f(2 * a)}.', '*Double* means / 2 of the same.', f'{f(a)} + {f(a)} = [{f(2 * a)}].'
    t = t.lower(); t = re.sub(r'^(?:a |an |one |1 )?half of', '1/2 of', t); t = re.sub(r'^(?:a |one |1 )?(?:quarter|fourth) of', '1/4 of', t); t = re.sub(r'^(?:a |one |1 )?third of', '1/3 of', t)
    m = re.fullmatch(rf'(\d+)/(\d+) (?:of|×) {N}(?: (cm|m|kg|g|ml|l|km|mm|mins?|minutes|hours))?', t) or None
    if not m:
        m = re.fullmatch(rf'{N} × (\d+)/(\d+)', t)
        if m and num(m[1]) % int(m[3]) == 0: n, d, a = int(m[2]), int(m[3]), num(m[1])
        else: return None
    else: n, d, a = int(m[1]), int(m[2]), num(m[3])
    v = a * n / d
    if not ok(v, it) or v.denominator > 1 or (a / d).denominator > 1: return None
    p = part(d); x = a / d
    if n == 1: return (f'Half means 2 equal parts. {f(x)} + {f(x)} = {f(a)}, so each half is {f(x)}.' if d == 2 else f'1/{d} means 1 of {d} equal parts. {f(a)} ÷ {d} = {f(x)}, so 1 part is {f(x)}.'), f'*{cap(p or f"1/{d}")}* means / {d} equal parts.', f'{f(a)} ÷ {d} = [{f(x)}].'
    return f'The {d} equal parts are {f(x)} each, because {f(a)} ÷ {d} = {f(x)}. {n} parts make {f(n * x)}.', f'1 part is {f(x)}. / We take *{n} parts*.', f'{n} × {f(x)} = [{f(v)}].'


# "How many?" dots
@kind
def howmany(it):
    p = plain(it.get('prompt')); m = re.fullmatch(r'(?:How many|Count)(?: the)?(?: (counters|dots|apples|cubes|stars|balls|birds|fish|cars|dates|camels|objects|squares|hearts|cookies|books|shells|flowers|red counters))?(?: are there| do you see| are here)?[.?]?', p); a = num(answer(it))
    if not m or a is None or a.denominator > 1: return None
    w = m[1] or ''
    if a > 20: return None
    w1 = {'dates': 'date', 'fish': 'fish'}.get(w, w[:-1])
    if a == 0: return 'There is nothing to count, so there are 0.', '*Nothing* there is 0.', 'There are [0].'
    if a == 1: return 'We count 1 and there are no more.', 'I count *1*.', 'There is [1].'
    return f'We count each one once. The last number we say, {f(a)}, tells how many.', 'The *last number* / tells how many.', f'There are [{f(a)}]{" " + w if w else ""}.'

def steps(it): return [plain(s if isinstance(s, str) else (s.get('text') or '') + ' (' + (s.get('change') or '') + ')') for s in it.get('steps_detail') or it.get('steps') or []]


# ---------------------------------------------------------------------------------------------------- fractions and decimals
def fr(s):
    m = re.fullmatch(r'(?:(\d+) )?(\d+)/(\d+)', s.strip())
    return (int(m[1] or 0), int(m[2]), int(m[3])) if m and int(m[3]) else (int(s), 0, 1) if s.strip().isdigit() else None


FN = r'((?:\d+ )?\d+/\d+|\d+)'


def whole_sum(it, t=None):
    """a sum of fractions told in "Add." is in the drawn work; the steps name it."""
    t = t or line(it); m = re.search(rf'(?<![\d/.,]){FN} ?([+−×÷]) ?{FN}(?: ?= ?_|\.|$)', t)
    if m: return m
    w = plain(it.get('work')) + ' ' + ' '.join(steps(it)[::-1]); return re.search(rf'(?<![\d/.,]){FN} ?([+−×÷]) ?{FN} ?= ?', w)


@kind
def fractions(it):
    p = line(it)
    if not re.match(r'(Add|Subtract|Multiply|Divide|Work it out|Find)?\b[^A-Za-z]*$|(Add|Subtract|Multiply|Divide)\b', p): return None
    m = whole_sum(it)
    if not m or '/' not in m[0]: return None
    x, op, y = fr(m[1]), m[2], fr(m[3]); k = answer(it); v = num(k)
    if not x or not y or v is None: return None
    X, Y = x[0] + F(x[1], x[2]), y[0] + F(y[1], y[2])
    if OPS[op][1](X, Y) != v: return None
    s = f'{m[1]} {op} {m[3]} = [{k}].'; dx, dy = x[2], y[2]
    if op in '+−':
        w = 'Add' if op == '+' else 'Subtract'
        if 1 in (dx, dy) and max(dx, dy) > 1:
            d = max(dx, dy)
            if op == '+': return f'The wholes go together, and there is only 1 fraction, so it stays.', 'The *fraction* stays.', s
            if dy == 1: return 'We take away only wholes, so the fraction stays.', 'The *fraction* stays.', s
            return f'1 whole is {d}/{d}, so we open 1 whole and take {f(y[1])}/{d} from it.', f'1 whole is *{d}/{d}*.', s
        if dx == dy:
            n = x[1] + y[1] if op == '+' else x[1] - y[1]; pn = part(dx, 2)
            if n < 0: return f'{x[1]}/{dx} is less than {y[1]}/{dx}, so we open 1 whole into {dx}/{dx}.', f'Open *1 whole*. / It is {dx}/{dx}.', s
            if op == '+' and n >= dx: return f'{x[1]} + {y[1]} = {n} parts of the same size. {dx}/{dx} make 1 whole.', f'The parts are the *same size*. / {dx}/{dx} make 1 whole.', s
            return f'The parts are the same size, so we {w.lower()} how many parts: {x[1]} {op} {y[1]} = {n}.', f'The parts are the *same size*. / {x[1]} {op} {y[1]} = {n}.', s
        d = __import__('math').lcm(dx, dy); a, b = x[1] * d // dx, y[1] * d // dy
        L = ' and '.join(f'{q[1]}/{q[2]} = {r}/{d}' for q, r in ((x, a), (y, b)) if q[2] != d)
        return f'Only parts of the same size go together. {L}.', f'Make the parts / the *same size*: / {a}/{d} and {b}/{d}.', s
    if op == '×':
        if 1 in (dx, dy):
            q, n = (x, Y) if dy == 1 else (y, X); n = int(n)
            if q[0]: return f'Multiply the whole and the fraction, then put them together: {f(q[0] * n)} and {q[1] * n}/{q[2]}.', f'{n} × {q[0]} = {f(q[0] * n)}. / {n} × {q[1]}/{q[2]} = {q[1] * n}/{q[2]}.', s
            u = f'{f(n)} group{"s" if n > 1 else ""} of {q[1]} part{"s" if q[1] > 1 else ""} is {f(n * q[1])} parts. Each part is 1/{q[2]}.'
            return u, f'{f(n)} *groups* of {q[1]}/{q[2]}. / That is {f(n * q[1])}/{q[2]}.', s
        if x[0] or y[0]: a, b = x[0] * dx + x[1], y[0] * dy + y[1]; return f'Write the mixed numbers as fractions: {a}/{dx} × {b}/{dy}. Then multiply.', f'{a}/{dx} *times* {b}/{dy}.', s
        return f'The whole is cut {dx} ways and {dy} ways: {dx * dy} small parts. We take {x[1]} × {y[1]} = {x[1] * y[1]} of them.', f'{dx} × {dy} = {dx * dy} *small parts*. / We take {x[1]} × {y[1]} = {x[1] * y[1]}.', s
    if dx == 1 and x[0] and dy > 1 and y[1] == 1 and not y[0]: return f'There are {dy} parts of 1/{dy} in 1 whole. In {x[0]} there are {x[0]} × {dy} = {x[0] * dy}.', f'*{dy} parts* are in 1 whole. / {x[0]} × {dy} = {x[0] * dy}.', s
    if dy == 1 and not x[0] and dx > 1:
        n = y[0]
        if x[1] % n == 0: return f'Share {x[1]} parts into {n} groups: {x[1]} ÷ {n} = {x[1] // n}. The parts stay {part(dx, 2) or f"1/{dx}"}.', f'Share the *parts*: / {x[1]} ÷ {n} = {x[1] // n}.', s
        return f'Each 1/{dx} is cut into {n} smaller parts, so the parts are 1/{dx * n}.', f'Cut each part into {n}. / The parts are *1/{dx * n}*.', s
    if dx == dy == 1 and x[0] < y[0] or dx == dy == 1: return None
    return f'Divide asks how many {m[3]} are in {m[1]}.', f'How many {m[3]} / are *in* {m[1]}.', s


@kind
def same_amount(it):
    """1/2 = _/6, 70/100 = _/10, 0.27 = _/100, 2/10 + 49/100 = _/100, 3/4 × 1/3 = _/12, 6/10 = 0._"""
    t = re.sub(r'^Fill in the box\. ', '', line(it)); k = answer(it)
    m = re.fullmatch(r'(\d+)/(\d+) = (?:_/(\d+)|(\d+)/_)', t) or None; g = re.fullmatch(r'(?:_/(\d+)|(\d+)/_) = (\d+)/(\d+)', t)
    if g: m = [None, g[3], g[4], g[1], g[2]]
    if m and k.isdigit():
        n, d = int(m[1]), int(m[2]); N2, D2 = (int(k), int(m[3])) if m[3] else (int(m[4]), int(k))
        if F(n, d) != F(N2, D2) or n == N2: return None
        s = f'{n}/{d} = [{N2}/{D2}].'; q = F(D2, d)
        if q > 1 and q.denominator == 1: return f'Cut each part into {q}. There are {q} times as many parts, and the amount stays the same.', f'*{q} times* as many parts. / The amount is the same.', s
        if q.denominator != 1 and q.numerator == 1: q = q.denominator; return f'Join the parts in groups of {q}. {n} ÷ {q} = {N2} and {d} ÷ {q} = {D2}, the same amount.', f'Join *{q} parts* into 1. / The amount is the same.', s
    m = re.fullmatch(r'(\d+)/(\d+) \+ (\d+)/(\d+) = _/(\d+)', t)
    if m:
        a, b, c, d, e = map(int, m.groups()[0:5]); v = (F(a, b) + F(c, d)) * e
        if ok(v, it): x, y = f(F(a, b) * e), f(F(c, d) * e); z = f'{a}/{b} = {x}/{e}' if b != e else f'{c}/{d} = {y}/{e}' if d != e else 'They are the same size'; return f'Only parts of the same size go together. {z}. Then {x} + {y} = {f(v)}.', f'Make the parts the *same size*: / {x}/{e} and {y}/{e}.', f'{x} + {y} = [{f(v)}] {part(e, 2)}.' if part(e) else f'The number is [{f(v)}].'
    m = re.fullmatch(r'(\d+)/(\d+) × (\d+)/(\d+) = _/(\d+)', t)
    if m:
        a, b, c, d, e = map(int, m.groups())
        if b * d == e and ok(F(a * c), it): return f'The whole is cut {b} ways and {d} ways: {e} small parts. We take {a} × {c} = {a * c} of them.', f'{b} × {d} = {e} *small parts*. / We take {a} × {c} = {a * c}.', f'{a}/{b} × {c}/{d} / = [{a * c}/{e}].'
    m = re.fullmatch(r'(\d+)/(\d+) = (?:(_) ÷ (\d+)|(\d+) ÷ (_))', t)
    if m and ok(F(int(m[1] if m[3] else m[2])), it): return f'A fraction is a division: {m[1]} shared into {m[2]} equal parts.', 'A fraction *is a division*.', f'{m[1]}/{m[2]} = ' + (f'[{m[1]}] ÷ {m[2]}.' if m[3] else f'{m[1]} ÷ [{m[2]}].')
    m = re.fullmatch(r'(\d+) ÷ (\d+) = (\d+) _/(\d+)', t)
    if m:
        a, b, w, d = map(int, m.groups())
        if b == d and ok(F(a - w * b), it): return f'{a} ÷ {b} is {a}/{b}. {b}/{b} make 1 whole, so {a}/{b} is {w} and {a - w * b}/{b}.', f'{b}/{b} make *1 whole*.', f'{a} ÷ {b} = {w} [{a - w * b}/{b}].'


UD = {10: 'tenths', 100: 'hundredths', 1000: 'thousandths'}


def as_dec(v): s = f'{float(v):.6f}'.rstrip('0'); return s if not s.endswith('.') else s[:-1]


@kind
def decimals(it):
    t = re.sub(r'^(Fill in the box|Complete|Write the decimal|Decimal)[.:] ', '', line(it)); t = re.sub(r'[.?]?( = _| _)*$', '', t); k = answer(it)
    m = re.fullmatch(rf'(?:Write )?(\d+)(?:/(10|100|1,?000)| (tenths?|hundredths?|thousandths?))(?: as a decimal)?|(\d+)/(10|100|1,?000) = 0\._', t)
    if m and (m[2] or m[3] or m[5]):
        n = int(m[1] or m[4]); d = int((m[2] or m[5] or '').replace(',', '') or {'te': 10, 'hu': 100, 'th': 1000}[m[3][:2]]); v = F(n, d)
        if num(k) != v and not (m[5] and re.fullmatch(r'\d+', k) and F(int(k), 10 ** len(k)) == v): return None
        u = UD[d]; q = {10: '1 digit', 100: '2 digits', 1000: '3 digits'}[d]
        return f'{u.capitalize()} have {q} after the point, so {ones(n, u)} is {as_dec(v)}.' if v < 1 and as_dec(v).split('.')[-1] == str(n).zfill(len(str(d)) - 1) else f'{f(n)} {u} is {as_dec(v)}, because {d} {u} make 1 whole.', f'*{u.capitalize()}* have / {q} after the point.', f'{n}/{d} is [{as_dec(v)}].'
    m = re.fullmatch(rf'(0\.\d+|\d+\.\d+) = _(?:/(10|100|1,?000)| (tenths|hundredths|thousandths))', re.sub(r' = _$', '', line(it).replace('Fill in the box. ', ''))) or re.fullmatch(rf'(\d*\.\d+) = _/(10|100|1000)', line(it).replace('Fill in the box. ', ''))
    if m:
        d = int((m[2] or '').replace(',', '') or {'t': 10, 'h': 100}.get((m[3] if m.re.groups > 2 and m[3] else 'x')[0], 1000)); v = num(m[1]) * d
        if ok(v, it): return f'{m[1]} is {ones(v, UD[d])}. Each {UD[d][:-1]} is 1/{d}.', f'{m[1]} is / *{ones(v, UD[d])}*.', f'{m[1]} = [{f(v)}]/{d}.'
    m = re.fullmatch(r'(?:Write )?(\d+)/(\d+) (?:as a decimal|= )', t) or re.fullmatch(r'(?:Write )(\d+) ÷ (\d+) as a decimal', t)
    if m and num(k) == F(int(m[1]), int(m[2])) and '/' not in k and '.' in k:
        a, b = int(m[1]), int(m[2]); d = 10 if 10 % b == 0 else 100 if 100 % b == 0 else 1000
        if d % b == 0: return f'{a}/{b} is the same amount as {a * d // b}/{d}. That is {a * d // b} {UD[d]}.', f'{a}/{b} = {a * d // b}/{d}. / That is *{UD[d]}*.', f'{a}/{b} = [{k}].'


# 2 kg = _ g
UNIT = {('km', 'm'): 1000, ('m', 'cm'): 100, ('m', 'mm'): 1000, ('cm', 'mm'): 10, ('kg', 'g'): 1000, ('L', 'mL'): 1000, ('QR', 'dh'): 100, ('minute', 'second'): 60, ('hour', 'minute'): 60, ('day', 'hour'): 24, ('week', 'day'): 7,
        ('year', 'month'): 12, ('foot', 'inch'): 12, ('yard', 'foot'): 3, ('yard', 'inch'): 36, ('lb', 'oz'): 16, ('pound', 'ounce'): 16, ('gallon', 'quart'): 4, ('quart', 'pint'): 2, ('pint', 'cup'): 2, ('quart', 'cup'): 4, ('gallon', 'cup'): 16, ('gallon', 'pint'): 8, ('mile', 'foot'): 5280, ('mile', 'yard'): 1760, ('ton', 'pound'): 2000, ('ton', 'lb'): 2000, ('L', 'cL'): 100, ('km', 'cm'): 100000}
UNAME = {'feet': 'foot', 'inches': 'inch', 'ft': 'foot', 'in': 'inch', 'yd': 'yard', 'min': 'minute', 'mins': 'minute', 'h': 'hour', 'kilometers': 'km', 'meters': 'm', 'centimeters': 'cm', 'millimeters': 'mm', 'kilograms': 'kg', 'grams': 'g', 'liters': 'L', 'milliliters': 'mL', 'l': 'L', 'ml': 'mL', 'meter': 'm', 'liter': 'L', 'kilogram': 'kg', 'kilometer': 'km', 'centimeter': 'cm', 'riyal': 'QR', 'riyals': 'QR'}


def unit(u): u = UNAME.get(u, u); return u if any(u in k for k in UNIT) else u[:-1] if any(u[:-1] in k for k in UNIT) else None


@kind
def convert(it):
    t = re.sub(r'^(Fill in the box|Complete|Convert|Change)[.:]? ', '', line(it)); t = re.sub(r'(= _ ?[A-Za-z]*)(?: _.*)$', r'\1', t); t = re.sub(rf'QR {N}', r'\1 QR', t); t = re.sub(r'= QR _', '= _ QR', t)
    m = re.fullmatch(rf'{N} ([A-Za-z]+)(?: (?:and )?{N} ([A-Za-z]+))? ?= ?_ ([A-Za-z]+)\.?', t) or re.fullmatch(rf'How many ()([a-z]+) (?:are )?in 1 ()()([a-z]+)\?.*', t)
    if not m: return None
    if t.startswith('How'): n, a, b = F(1), unit(m[5]), unit(m[2])
    else: n, a, b = num(m[1]), unit(m[2]), unit(m[5])
    if not a or not b: return None
    A = answer(it); A = re.sub(r'^QR ', '', A); k = num(re.sub(r' ?[A-Za-z]+$', '', A)); nm = lambda v, u: f'QR {v}' if u == 'QR' else f'{v} {u if u in ("km", "m", "cm", "mm", "kg", "g", "L", "mL", "dh", "oz", "lb", "cL") or v == "1" else {"foot": "feet", "inch": "inches"}.get(u, u + "s")}'
    if (a, b) in UNIT:
        r = UNIT[a, b]; v = n * r; x = f'{nm("1", a)} = {nm(f(r), b)}'
        if len(m.groups()) >= 5 and m[3] and unit(m[4]) == b:
            v += num(m[3])
            if k == v: return f'{x}. So it is {f(n * r)} and {m[3]} more.', f'*{x}*.', f'{f(n * r)} + {m[3]} = [{f(v)}] {nm("2", b)[2:] if b != "QR" else "QR"}.'
            return None
        if k != v: return None
        return (f'{x}. {f(n)} of them is {f(n)} × {f(r)} = {f(v)}.' if n != 1 else f'1 {a} is the bigger unit. It is the same as {nm(f(r), b)}.'), f'*{x}*.' if n != 1 else f'The same amount / in a *smaller unit*.', f'{nm(f(n), a)} = [{f(v)}] {nm("2", b)[2:] if b != "QR" else ""}.'.replace(' .', '.')
    if (b, a) in UNIT and not m[3]:
        r = UNIT[b, a]; v = n / r; x = f'{nm("1", b)} = {nm(f(r), a)}'
        if k != v or '/' in f(v): return None
        return f'{x}. {f(n)} ÷ {f(r)} = {A}, so it makes {nm(A, b)}.' if v > 1 else f'{x}. {f(n)} ÷ {f(r)} = {A}.', f'*{x}*.', f'{nm(f(n), a)} = ' + (f'QR [{A}].' if b == 'QR' else f'[{A}] {nm(A, b).split(" ", 1)[1]}.')


# ( ) first, × before +, powers, remainders, three factors
def ev(s):
    s = s.replace(',', '').replace('[', '(').replace(']', ')').replace('{', '(').replace('}', ')').replace('−', '-').replace('×', '*').replace('÷', '/').replace('²', '**2').replace('³', '**3')
    if not re.fullmatch(r'[\d.()+*/ -]+', s): return None
    try: return eval(re.sub(r'(?<![\d.*])(\d+(?:\.\d+)?)', r"F('\1')", s).replace("**F('", "**(").replace("**2", "**2"), {'F': F})
    except Exception: return None


@kind
def order(it):
    t = re.sub(r'^(?:Work it out|Find|Work out|Multiply|Add|Subtract|Calculate)\b[.:]? ', '', line(it)); t = re.sub(r'( = _|\.)$', '', t); k = answer(it)
    m = re.fullmatch(rf'{N} ÷ {N}', t); r = re.fullmatch(r'(\d[\d,]*) (?:r|R|remainder) (\d+)', k)
    if m and r:
        a, b, q, z = num(m[1]), num(m[2]), num(r[1]), num(r[2])
        if q * b + z == a: return f'{f(q)} groups of {f(b)} is {f(q * b)}. {f(z)} {"is" if z == 1 else "are"} left over, too few for 1 more group.', f'{f(q)} × {f(b)} = {f(q * b)}. / {f(z)} {"is" if z == 1 else "are"} *left over*.', f'{f(a)} ÷ {f(b)} = [{f(q)} r {f(z)}].'
    if not re.search(r'[+−×÷²³]', t) or not ok(ev(t), it): return None
    v = f(num(k)); s = f'{t} = [{v}].' if spoken(t) <= 5 else f'The answer is [{v}].' if spoken(t) > 7 else f'{t} / = [{v}].'
    m = re.fullmatch(r'(\d+)([²³])', t)
    if m: n = int(m[1]); return (f'{n}² means {n} × {n}, a square with {n} rows of {n}.' if m[2] == '²' else f'{n}³ means {n} × {n} × {n}, a cube with {n} layers of {n * n}.'), f'*{"Squared" if m[2] == "²" else "Cubed"}* means / {" × ".join([m[1]] * (2 if m[2] == "²" else 3))}.', s
    m = re.fullmatch(rf'{N} × {N} × {N}', t)
    if m: a, b, c = (num(m[i]) for i in (1, 2, 3)); return f'We can multiply in any order. {f(a)} × {f(b)} = {f(a * b)}, and {f(a * b)} × {f(c)} = {v}.', f'{f(a)} × {f(b)} = {f(a * b)}. / Then *times {f(c)}*.', s
    br = re.search(r'\(([^()\[\]]+)\)', t)
    if br: return f'Parentheses come first: {br[1]} = {f(ev(br[1]))}. Then we work out the rest.', f'*Parentheses* first: / {br[1]} = {f(ev(br[1]))}.', s
    m = re.search(rf'{N} ([×÷]) {N}', t)
    if m and re.search(r'[+−]', t): w = {'×': 'Multiply', '÷': 'Divide'}[m[2]]; return f'{w} comes before {"add" if "+" in t else "subtract"}: {m[0]} = {f(ev(m[0]))}. Then we work out the rest.', f'*{w}* first: / {m[0]} = {f(ev(m[0]))}.', s


@kind
def powers(it):
    t = re.sub(r'( = _|\.)$', '', line(it)); m = re.fullmatch(rf'(?:{N} ([×÷]) )?10([¹²³⁴⁵⁶])', t)
    if not m: return None
    e = '¹²³⁴⁵⁶'.index(m[3]) + 1; p = 10 ** e; v = F(p) if not m[1] else num(m[1]) * p if m[2] == '×' else num(m[1]) / p
    if ok(v, it): return f'10{m[3]} {"means " + " × ".join(["10"] * e) + " =" if e > 1 else "is just"} {f(p)}, so each digit moves {e} place{"s" if e > 1 else ""}.' if m[1] else f'10{m[3]} means {" × ".join(["10"] * e)} = {f(p)}.', f'10{m[3]} is *{f(p)}*.', f'{t} = [{f(v)}].'


# a fact we know helps: "Use 9 − 2 = 7. 59 − 2 = _"   "10 × 7 = 70, so 11 × 7 = _"   "4 + 5 = 9. 9 − 4 = _"
@kind
def related(it):
    t = line(it); E = rf'{N} ([+−×÷]) {N}'
    m = re.fullmatch(rf'(?:Use )?{E} = {N}[.,]? (?:[Ss]o )?(?:{E} = _|_ = {E})\.?', t) or re.fullmatch(rf'(){E} = _ Use {E} = {N}\.', t)
    if not m: return None
    g = m.groups()
    if t.endswith('.') and ' Use ' in t: a, o, b, a1, o1, b1, c1 = g[1:]
    else: a1, o1, b1, c1 = g[:4]; a, o, b = g[4:7] if g[4] else g[7:10]
    x, y = num(a), num(b); v = OPS[o][1](x, y); A1, B1, C1 = num(a1), num(b1), num(c1)
    if not ok(v, it): return None
    s = f'{a} {o} {b} = [{f(v)}].'; fact = f'{a1} {o1} {b1} = {c1}'
    if {o, o1} == {'+', '−'}: return f'It is 1 fact family. The parts {a1} and {b1} make {c1}, so {s.replace("[", "").replace("]", "")}' if o1 == '+' else f'Add undoes take away. {fact}, so {s.replace("[", "").replace("]", "")}', f'The same 3 numbers: / *a fact family*.', s
    if {o, o1} == {'×', '÷'}: return f'Divide undoes multiply. {fact}, so {s.replace("[", "").replace("]", "")}' if o == '÷' else f'Multiply undoes divide. {fact}, so {s.replace("[", "").replace("]", "")}', f'{"Divide" if o == "÷" else "Multiply"} *undoes* {"multiply" if o == "÷" else "divide"}.', s
    if o == o1 == '×':
        for p, q, P1, Q1 in ((x, y, A1, B1), (y, x, B1, A1), (x, y, B1, A1), (y, x, A1, B1)):
            if q == Q1 and p != P1:
                r = p / P1
                if r in (10, 100, 1000): return f'{f(p)} is {f(r)} times {f(P1)}, so the answer is {f(r)} times {c1}.', f'*{f(r)} times* as much.', s
                if 1 / r in (10, 100, 1000): return f'{f(p)} is {f(P1)} ÷ {f(1 / r)}, so the answer is {c1} ÷ {f(1 / r)}.', f'{f(P1)} *÷ {f(1 / r)}* is {f(p)}.', s
                if r == 2: return f'{f(p)} is double {f(P1)}, so the answer is double {c1}: {c1} + {c1} = {f(v)}.', f'*Double* the groups, / double the answer.', s
                k = p - P1
                if k.denominator == 1 and 0 < abs(k) < 11: return f'{f(p)} groups is {f(abs(k))} group{"s" if abs(k) > 1 else ""} {"more" if k > 0 else "less"} than {f(P1)} groups. {c1} {"+" if k > 0 else "−"} {f(abs(k) * q)} = {f(v)}.', f'*{f(abs(k))} group{"s" if abs(k) > 1 else ""} {"more" if k > 0 else "less"}*: / {c1} {"+" if k > 0 else "−"} {f(abs(k) * q)}.', s
        if {x, y} == {A1, B1}: return 'We can turn the numbers round. The groups change, and the total stays the same.', '*Turn it round*. / The total is the same.', s
        r = v / C1
        if r in (10, 100, 1000, 10000) or 1 / r in (10, 100, 1000): return f'Use {fact}. ' + (f'The new numbers are {f(r)} times as much, so the answer is too.' if r > 1 else f'The new answer is {c1} ÷ {f(1 / r)}.'), f'Use the *fact*: / {fact}.', s
    if o == o1 and o in '+−':
        for z, w in ((10, 'tens'), (100, 'hundreds'), (1000, 'thousands')):
            if x == A1 * z and y == B1 * z: return f'{fact}, so {f(A1)} {w} {o} {f(B1)} {w} = {f(C1)} {w}.', f'Use the *fact* / with {w}.', s
        if (x % 10, y % 10) == (A1 % 10, B1 % 10) and x > A1: return f'The ones are the same as in {fact}. Only the {"ones" if x % 10 + y % 10 < 10 and y < 10 else "tens"} are new.' if False else f'The ones make the same sum: {fact}. The tens stay.' if (o == '+' and A1 + B1 < 10 or o == '−' and A1 >= B1) and y < 10 else f'The ones make the same sum: {fact}. Then we count the tens.', f'The *ones* / make the same sum.', s
        if {x, y} == {A1, B1}: return 'We can add in any order. The total stays the same.', '*Any order*, / the same total.', s
    if o == o1 == '÷' and B1 == y: r = x / A1; return f'{f(x)} is {f(r)} times {a1}, so the answer is {f(r)} times {c1}.' if r > 1 else None, f'*{f(r)} times* as much.', s
    return f'{fact} helps, because it uses the same numbers.' if False else None


# ---------------------------------------------------------------------------------------------------- a problem of the lesson's own Check
HANDS = {}


def key(L): return tuple(re.sub(r'\W+', ' ', plain(x)).strip().lower() for x in L)


def mark(t, a):
    """the answer in [ ] in a sentence, or None when the sentence does not say it"""
    if '[' in t: return t
    a = re.sub(r'\s*\(.*?\)$', '', a).strip(); a = re.sub(r'^(?:the|a|an) ', '', a)
    for x in dict.fromkeys([a, a.lower()]):
        if not x: continue
        L = list(re.finditer(rf'(?<![\w.,/]){re.escape(x)}(?![\w/]|[.,]\d)', t, 0 if x == a else re.I))
        if L: m = L[-1]; return t[:m.start()] + '[' + t[m.start():m.end()] + ']' + t[m.end():]


@kind
def hand(it):
    """its steps are the ones written by hand for the lesson's problem (homework_steps.py copied them): so are its reason and echo"""
    if not HANDS:
        for n in sorted(os.listdir(os.path.join(SITE, 'steps-write'))):
            if n.endswith('.json'):
                for w in json.load(open(os.path.join(SITE, 'steps-write', n), encoding='utf-8')).values():
                    if isinstance(w, dict) and w.get('steps') and w.get('why') and w.get('say'): HANDS.setdefault((key(w['steps']), key([w.get('answer', '')])), w); HANDS.setdefault(key(w['steps']), w)
    k = key([x.get('text') or '' if isinstance(x, dict) else x for x in it.get('steps_detail') or it.get('steps') or []]); w = HANDS.get(k)
    if not w: return None
    say = w['say'] if isinstance(w['say'], list) else re.split(r'(?<=[.!?]) ', w['say']); say = [plain(x).replace(' ...', '...') for x in say]; a = re.sub(r'^[a-d]\) ', '', answer(it)); e = mark(say[-1], a); why = plain(w['why'])
    if len(why) > 110: why = re.split(r'(?<=[.!?]) (?=[A-Z0-9])', why)[0]
    idea = say[:-1]
    if not e: e = mark(plain(w.get('answer')), a); idea = say if e and len(say) < 4 else idea
    if not e and re.match(r'[(−]?\d', a) and not re.match(ORDP, a) and spoken(a) < 6: idea, e = say[-3:], f'The answer is [{re.sub(chr(32) + chr(92) + chr(40) + ".*", "", a)}].'
    if not e: e = '[' + re.sub(r'\.$', '', say[-1]) + '].'
    if not idea: idea = [why] if spoken(why) < 15 else []
    if spoken(e) > 6 and e.count(',') > 4: x = a.split(', '); h = len(x) // 2; e = '[' + cap(', '.join(x[:h])) + ', / ' + ', '.join(x[h:]) + '].'
    return (why, ' / '.join(idea[-3:]), e) if idea and '?' not in why else None


# ---------------------------------------------------------------------------------------------------- shapes, pictures and words
SHAPE = {'triangle': 'A triangle has 3 straight sides and 3 corners.', 'square': 'A square has 4 equal sides and 4 square corners.', 'rectangle': 'A rectangle has 4 sides and 4 square corners.', 'circle': 'A circle is round. It has no straight sides and no corners.', 'oval': 'An oval is a long round shape with no corners.',
         'pentagon': 'A pentagon has 5 straight sides.', 'hexagon': 'A hexagon has 6 straight sides.', 'heptagon': 'A heptagon has 7 straight sides.', 'octagon': 'An octagon has 8 straight sides.', 'quadrilateral': 'A quadrilateral has 4 straight sides.', 'rhombus': 'A rhombus has 4 equal sides.', 'trapezoid': 'A trapezoid has 4 sides, and 2 of them are parallel.', 'parallelogram': 'A parallelogram has 2 pairs of parallel sides.', 'kite': 'A kite has 2 pairs of equal sides that touch.',
         'cube': 'A cube has 6 square faces, all the same size.', 'sphere': 'A sphere is round like a ball. It has no flat faces.', 'cone': 'A cone has 1 circle face and a point.', 'cylinder': 'A cylinder has 2 circle faces and a curved side.', 'pyramid': 'A pyramid has triangle faces that meet at a point.', 'square pyramid': 'A square pyramid has a square base and 4 triangle faces.', 'triangular prism': 'A triangular prism has 2 triangle ends that match.', 'rectangular prism': 'A rectangular prism has 6 faces, and they are rectangles.', 'cuboid': 'A cuboid has 6 faces, and they are rectangles.', 'prism': 'A prism has 2 ends that match, and flat sides.'}
SHORT = {'triangle': '3 straight sides', 'square': '4 equal sides', 'rectangle': '4 square corners', 'circle': 'round, no corners', 'oval': 'long and round', 'pentagon': '5 straight sides', 'hexagon': '6 straight sides', 'heptagon': '7 straight sides', 'octagon': '8 straight sides', 'quadrilateral': '4 straight sides', 'rhombus': '4 equal sides', 'trapezoid': '4 sides, 2 of them parallel', 'parallelogram': '2 pairs of parallel sides', 'kite': '2 pairs of equal sides',
         'cube': '6 square faces', 'sphere': 'round like a ball', 'cone': '1 circle face and a point', 'cylinder': '2 circle faces', 'pyramid': 'triangles that meet at a point', 'square pyramid': '1 square and 4 triangles', 'triangular prism': '2 triangle ends', 'rectangular prism': '6 faces', 'cuboid': '6 faces', 'prism': '2 ends that match'}
ORDP = r'^(?:the )?(?:\d(?:st|nd|rd|th)|left|middle|right|top|bottom)\b.*'
AN = lambda w: ('an ' if w[0] in 'aeiou' else 'a ') + w


def label(it):
    """what the circled answer is called"""
    a = answer(it); L = it.get('steps_detail') or []; c = plain(L[-1].get('change')) if L and isinstance(L[-1], dict) else ''
    if re.match(ORDP, a) or not a: return c or ''
    return a


def facts(it): return ' / '.join(steps(it))


# (question, reason, idea of the echo, answer of the echo); {1} a word of the question, {a} the answer, {n} its number
T = [
    (r'Circle the group with (more|fewer)\.', 'We match them 1 to 1. The group with some left over has more.', 'Match them *1 to 1*.', 'This group has [{1}].'),
    (r'Which (?:group )?(?:has|is) (more|fewer)\?.*', 'We match them 1 to 1. The group with some left over has more.', 'Match them *1 to 1*.', 'This group has [{1}].'),
    (r'(?:Circle|Which is) the (shorter|longer) ((?!length|one)\w+)[.?]', 'They start at the same line, so the end that goes further is the longer one.', 'They *start* at the same line.', 'This {2} is [{1}].'),
    (r'Circle the (shorter|taller) (\w+)\.', 'They stand on the same ground, so the one with the higher top is taller.', 'They stand / on the *same ground*.', 'This {2} is [{1}].'),
    (r'Circle the (longer|shorter) one\.', 'They start at the same line, so the one that goes further is longer.', 'They *start* at the same line.', 'This one is [{1}].'),
    (r'(?:Circle the one that holds|Circle the one with the|Which holds) (?:the )?(more|less|greater capacity|smaller capacity)[.?]', 'Capacity is how much it can hold. A bigger inside holds more.', '*Capacity* is / how much it holds.', 'This one has [{1}].'),
    (r'Circle the (full|empty|half full|nearly full|nearly empty) (\w+)\.', 'Full is up to the top. Empty has nothing in it. Half full is up to the middle.', 'I look / *how high* the water is.', 'This {2} is [{1}].'),
    (r'Which is (heavier|lighter)\?', 'The heavier side of a balance goes down, and the lighter side goes up.', '*Heavy* goes down. / Light goes up.', '{A} is [{1}].'),
    (r'Circle the (heavier|lighter) (\w+)\.', 'The heavier one has the greater mass, because we compare in the same unit.', '*More mass* is heavier.', 'This one is [{1}].'),
    (r'Circle the row that is right\.', 'A pattern repeats the same part again and again, so the next one must follow it.', 'The *same part* repeats.', 'This row is [right].'),
    (r'(?:What comes next\??|Circle what comes next)\.?.*', 'A pattern repeats the same part again and again, so we know what comes next.', 'The *same part* repeats.', '[{a}] comes next.'),
    (r'Circle the part that repeats\.', 'The part that repeats is the shortest piece that comes again and again.', 'It comes *again and again*.', 'The repeat is [{a}].'),
    (r'Circle the pattern\.', 'A pattern repeats the same part again and again. The other row does not.', 'The *same part* repeats.', 'This row is a [pattern].'),
    (r'How many faces\?', 'A face is a flat surface. We count the ones we see and the ones at the back.', 'A *face* is a flat surface.', 'It has [{a}] faces.'),
    (r'How many flat faces\?', 'A flat face can lie still on the table. A curved side is not a flat face.', 'A *flat* face can lie still.', 'It has [{a}] flat faces.'),
    (r'How many edges\?', 'An edge is the line where 2 faces meet. We count the hidden ones too.', 'An *edge* is / where 2 faces meet.', 'It has [{a}] edges.'),
    (r'How many (?:vertices|corners)\?.*', 'A vertex is a corner, the point where the sides or edges meet.', 'A *vertex* is a corner.', 'There are [{a}] vertices.'),
    (r'(?:How many|Count the) sides[.?]', 'We count each straight side once. We start at a mark, so we know where to stop.', 'Count each side *once*.', 'There are [{a}] sides.'),
    (r'Circle the shape cut into (halves|quarters|fourths|thirds)\.', '{1:C} means {q} equal parts. The parts must be the same size.', '*{1:C}* means / {q} equal parts.', 'This shape is cut / into [{1}].'),
    (r'Circle the (?:shape|bar|circle) with (\d+)/(\d+) shaded\.', 'The bottom number says {2} equal parts. The top number says {1} shaded.', '{2} *equal parts*. / {1} shaded.', '[{1}/{2}] is shaded.'),
    (r'(?:What fraction is shaded|How much is shaded|Write the fraction (?:that is )?shaded|What fraction of .* is shaded|Write the fraction that is shaded)[.?]', 'The bottom number is how many equal parts. The top number is how many are shaded.', 'Bottom: all the *equal parts*. / Top: the shaded parts.', '[{f}] is shaded.'),
    (r'The shaded part is \? of the area\.', 'The bottom number is how many equal parts. The top number is how many are shaded.', 'Bottom: all the *equal parts*. / Top: the shaded parts.', '[{f}] is shaded.'),
    (r'Write the bottom fraction\.|Write the fraction in the box\.', 'The 2 fractions reach the same place, so they are the same amount.', 'Same place, / the *same amount*.', 'The fraction is [{a}].'),
    (r'What fraction is the arrow on\?.*', 'From 0 to 1 is 1 whole, cut into equal parts. We count the jumps from 0.', 'Count the *jumps* from 0.', 'The arrow is on [{a}].'),
    (r'What (?:number|decimal) is the arrow on\?.*|Write the number (?:the arrow points to|at the arrow)\.', 'Every jump on a number line is the same size, so we count the jumps to the arrow.', 'Each jump is the *same size*.', 'The arrow is on [{a}].'),
    (r'Circle the line of symmetry\.|Circle the shape with a line of symmetry\.', 'When we fold on a line of symmetry, the 2 halves match exactly.', 'Fold it. / The 2 halves *match*.', 'This is a line of [symmetry].'),
    (r'Is the dashed line a line of symmetry\?', 'When we fold on a line of symmetry, the 2 halves match exactly.', 'Fold it. / Do the halves *match*:', 'The answer is [{a}].'),
    (r'Circle the pattern that is symmetric\.', 'Each square has a partner the same number of squares on the other side of the line.', 'Each square / has a *partner*.', 'This pattern is [symmetric].'),
    (r'Circle the (\w+) (on|under|next to|above|below|behind|in front of|between|in|inside|outside|beside) the (\w+)\.', '{POS}', 'Where is it: / *{2}* the {3}.', 'This {1} is [{2}] / the {3}.'),
    (r'(?:Circle|Tap) the 2 that match\.', 'They match when they are the same thing and the same color.', '*Same* thing, same color.', 'These 2 [match].'),
    (r'How many (\w+) altogether\?', 'The groups are equal, so we count 1 group at a time. {MUL}', '*Equal groups*: / {MU}.', 'There are [{a}] {1}.'),
    (r'How many (?:counters|dots|squares|cubes)\?', 'The rows are equal, so we count 1 row at a time. {MUL}', '*Equal rows*: / {MU}.', 'There are [{a}] in all.'),
    (r'How many cubes long\?.*', 'The cubes are the same size and there are no gaps, so the number of cubes is the length.', '*No gaps* / between the cubes.', 'It is [{a}] cubes long.'),
    (r'How many cubes balance the (\w+)\?', 'The balance is level, so both sides have the same mass.', 'Level means / the *same mass*.', 'The {1} balances [{a}] cubes.'),
    (r'How many cups fill the (\w+)\?', 'Each cup holds the same amount, so we count the cups that fill it.', 'Each cup is the *same size*.', '[{a}] cups fill the {1}.'),
    (r'Sort them\. How many (\w+)\?', 'We put the same things together first. Then we count only the {1}.', '*Same* with same.', 'There are [{a}] {1}.'),
    (r'Count only the (\w+) counters\.', 'We count only the {1} ones. Each one gets 1 number.', 'Count only *{1}*.', 'There are [{a}] {1}.'),
    (r'Circle the ten frame with (\d+)\.', '{TF}', 'The top row is *5*.', 'This frame shows [{1}].'),
    (r'Circle the double\.', 'A double has the same number on both sides.', 'The *same* on both sides.', 'This is a [double].'),
    (r'(?:Circle|Find) the (?:equal groups|fair plates)\.', 'Equal means every group has the same number.', '*Equal* means / the same in each group.', 'These groups are [equal].'),
    (r'Are the groups equal\?.*', 'Equal means every group has the same number.', '*Equal* means / the same in each group.', 'The groups are [{a}].'),
    (r'(?:Are the parts equal\?|Are the parts the same size\?).*', 'Equal parts are all the same size.', '*Equal* parts / are the same size.', 'The answer is [{a}].'),
    (r'(?:How many equal parts\?|Count the equal parts\.)', 'The parts are the same size, and we count each part once.', 'Count each part *once*.', 'There are [{a}] equal parts.'),
    (r'Circle the shape with equal parts\.', 'Equal parts are all the same size.', '*Equal* parts / are the same size.', 'This shape has [equal parts].'),
    (r'How many (halves|thirds|quarters|fourths|\w+ths) make 1 whole\?', '{1:C} are {a} equal parts, so all {a} parts make the whole.', '*{1:C}* are / {a} equal parts.', '[{a}] {1} make 1 whole.'),
    (r'How much more makes 1 whole\?', 'The whole is all the parts. The parts that are not shaded are what is missing.', 'All the parts / make *1 whole*.', '[{a}] more makes 1 whole.'),
    (r'(?:What is the (?:perimeter|distance around)|Perimeter = \?|Find the perimeter|How far around).*', 'Perimeter is the distance all the way around, so we add every side.', '*Perimeter* is / all the way around.', 'The perimeter is [{a}].'),
    (r'.*(?:[Ff]ind the area|Area = \?|What is the area).*', 'Area is how many squares cover the inside, so we count rows of squares.', '*Area* is / the squares inside.', 'The area is [{a}].'),
    (r'(?:Find the volume|What is the volume|Volume = \?).*', 'Volume is how many cubes fill the shape, with the hidden cubes too.', '*Volume* is / the cubes that fill it.', 'The volume is [{a}].'),
    (r'(?:Find|What is) (?:the )?(?:missing )?angle ?\w?\.?.*', '{ANG}', '{ANGI}', 'The angle is [{a}°].'),
    (r'How many degrees is the turn\?', 'A quarter turn is 90°, so we count the quarter turns in 90s.', '1 quarter turn is *90°*.', 'The turn is [{a}°].'),
    (r'.*a (quarter|half|three-quarter|full) turn (clockwise|counterclockwise)\. Circle the end\.', '{TURN}', '*{2:C}* is / {CW}.', 'We face [{a}] now.'),
    (r'The arrow points (\w+)\. Circle it after a (quarter|half|full|three-quarter) turn.*', '{ARW}', '{ARWI}', 'Now it points [{a}].'),
    (r'Circle the (?:name of the |name of the marked )(?:marked )?angle\.', '{ANGN}', '*90°* is a square corner.', 'The angle is [{a}].'),
    (r'Circle the (acute|right|obtuse|straight|reflex) angle\.', '{ANGK}', '*90°* is a square corner.', 'This angle is [{1}].'),
    (r'Circle the (vertical|horizontal) line\.?.*', 'Vertical goes straight up and down. Horizontal goes straight across.', '*Vertical*: up and down. / *Horizontal*: straight across.', 'This line is [{1}].'),
    (r'Circle the (parallel|perpendicular) lines\.', 'Parallel lines never meet. Perpendicular lines meet at a square corner.', '*Parallel*: never meet. / *Perpendicular*: a square corner.', 'These lines are [{1}].'),
    (r'How many pairs of parallel sides\?', 'Parallel sides go the same way and never meet.', '*Parallel* sides never meet.', 'There are [{a}] pairs.'),
    (r'Circle the (ray|line segment|line|point)\.', 'A line goes on both ways. A ray goes on 1 way. A segment has 2 ends.', 'Look at the *ends*.', 'This is a [{1}].'),
    (r'Circle the regular polygon\.', 'A regular polygon has all sides equal and all angles equal.', '*Regular* means / all sides and angles equal.', 'This one is [regular].'),
    (r'Circle the polygon\.', 'A polygon is closed, and all its sides are straight.', '*Closed*, / with straight sides.', 'This is a [polygon].'),
    (r'(?:Count the sides\. )?Circle the (?:name(?: of the shape)?|best name for the shape)\.', '{SHP}', '{SHPI}', 'It is [{a}].'),
    (r'Circle the shape with a (\w+) face\.', 'A face is a flat side of a solid. One face of this shape is a {1}.', 'A *face* is a flat side.', 'One face is a [{1}].'),
    (r'Circle the shape that fits its hole\.', 'A shape fits when its sides and corners match the hole, even when it is turned.', 'Sides and corners *match*.', 'This shape [fits].'),
    (r'Circle the (?:label for this group)\.', 'Every shape in the group has the same thing: that gives the group its name.', 'They are *the same* kind.', 'They are all [{a}].'),
    (r'Circle the (?:one that is different|odd one out)\.', 'The others are the same kind. This one is not.', 'The others are *the same*.', 'This one is [different].'),
    (r'What time is it\?.*|What time does the clock show\?.*|Write the time\..*', 'The short hand tells the hour. The long hand tells the minutes.', 'Short hand: *hour*. / Long hand: *minutes*.', 'It is [{a}].'),
    (r'How many hours from (.+) to (.+)\?', 'We count to 12 first, and then on to the end time.', 'Count to *12* first.', 'It is [{a}] hours.'),
    (r'(\d+:\d\d) \+ (\d+) minutes = \?', '60 minutes make 1 hour, so we count on to the next hour first.', 'Go to the *next hour* first.', 'It ends at [{a}].'),
    (r'How many (?:is|are) (?:left|not \w+)\?.*|.*How many (?:\w+ )?are (?:left|not \w+)\?', '{TAKE}', '*Take away* makes it less.', '[{a}] are left.'),
    (r'(\d+) (?:bags|boxes|plates|groups) of (\d+)\. (\d+) (?:are|is) .*', 'The groups make {1} × {2} first. Then we take away {3}.', 'First {1} × {2}. / Then *take away {3}*.', '[{a}] are left.'),
    (r'.*(?:[Hh]ow many in all|How many now|How many altogether).*', '{ADD}', '*Add* puts the parts together.', '[{a}] in all.'),
    (r'How many more in row (\w)\?', 'We match the rows 1 to 1. The extra ones are how many more.', 'Match them *1 to 1*.', 'Row {1} has [{a}] more.'),
    (r'How much money\?.*', 'We start with the biggest coin and count on, because each coin has its own value.', 'Start with the *biggest* coin.', 'It is [{a}].'),
    (r'.*(?:How much change|Change from|What is the change).*', 'Change is the money left, so we count on from the price to what we paid.', '*Count on* / from the price.', 'The change is [{a}].'),
    (r'(?:Find the missing (?:part|number)|What is the missing part\?|Complete the part-whole model|Find the whole|Find the missing part)\.?', 'The parts make the whole. {PW}', 'The *parts* make the whole.', 'The missing number is [{a}].'),
    (r'(?:What is the total\?).*', 'The total is all the parts together. {PW}', 'The *total* is / all the parts.', 'The total is [{a}].'),
    (r'(?:What (?:is|decimal is|number is|fraction is) (?:shown|this)|What number is this|What number is shown)\?', '{SHOWN}', '{SHOWNI}', 'It shows [{a}].'),
    (r'(?:What is|Write|Circle) the value of the (\d) in ([\d,.]+)[.?].*|What is the (\d) worth in ([\d,.]+)\?.*', '{VAL}', '{VALI}', 'It is worth [{a}].'),
    (r'(?:Write|Count) the (?:shaded part|number) as a decimal\.|Write the shaded part as a decimal\.', '{DEC}', '{DECI}', 'The {DECR} is [{a}].'),
    (r'Write the shaded part as a percent.*', 'Percent means out of 100, so we count how many of 100 are shaded.', '*Percent* means / out of 100.', 'It is [{a}].'),
    (r'(?:How long is the .*|Find the length\.|What is the length.*)', 'Length is from one end to the other. We start at 0, so the end shows the length.', 'Start at *0*.', 'It is [{a}] long.'),
    (r'(?:What is the (?:mass|temperature|weight).*|How many liters\?|How much water\?|How much is in .*|What does the scale show.*)', 'Each mark on the scale is the same step, so we count the steps from 0.', 'Each mark / is the *same step*.', 'It shows [{a}].'),
    (r'List all the factors of (\d+)\.', 'Factors come in pairs that multiply to make {1}, so we try 1, 2, 3 in order.', 'Factors *multiply* to make {1}.', 'The factors are / [{a}].'),
    (r'(?:Circle|Which is) (?:the|a) (?:multiples?|multiple) of (\d+)[.?].*', 'The multiples of {1} are the numbers we say when we count in {1}s.', 'Count in *{1}s*.', '[{a}] is a multiple.'),
    (r'(?:Circle|Which is) (?:the|a) factors? of (\d+)[.?].*', 'A factor of {1} divides {1} with nothing left over.', '*Nothing left over*.', '[{a}] is a factor.'),
    (r'(\d+) children share (\d+) (\w+?)s?\. How much does each get\?', 'We cut each {3} into {1} equal parts. Each child gets 1 part of each, so {2} parts.', '{2} shared by {1} / is *{2}/{1}*.', 'Each child gets [{a}].'),
    (r'Share (\d+) .* into (\d+) .*', 'Sharing is making equal groups. {a} × {2} = {1}, so each gets {a}.', '*Share* means / the same in each.', '{1} ÷ {2} = [{n}].'),
    (r'How many on each plate\?', 'We share 1 at a time, so every plate gets the same number.', '*Share* means / the same in each.', 'Each plate gets [{a}].'),
    (r'.*[Hh]ow many (?:groups|plates)\.?.*|Count the groups of (\d+)\.', 'Each group has the same number, so we count the groups and not the things.', 'Count the *groups*.', 'There are [{a}] groups.'),
    (r'Look at the dots\. Circle the number\.|How many dots\? Do not count\.|Count the .*Circle the number\.|Count the (\w+)\.|Count\. Write the (?:answer|number)\.', 'Each one gets 1 number. The last number we say tells how many.', 'The *last number* / tells how many.', 'There are [{n}].'),
    (r'.*[Cc]ircle how many in all\.', '{ADD}', '*Add* puts the parts together.', '[{a}] in all.'),
    (r'(?:What|Circle what) (?:number )?comes (after|before) (\d+)(?!\.\d)[.?].*', 'The number {1} {2} is 1 {ML} than {2}.', '1 *{ML}* than {2}.', '[{a}] comes {1} {2}.'),
    (r'(\d+)/(\d+) of a number is ([\d,]+)\. Find the (?:number|whole)\.', '{1} parts are {3}, so 1 part is {3} ÷ {1}. The whole is {2} parts.', 'Find *1 part* first. / The whole is {2} parts.', 'The number is [{a}].'),
    (r'([\d.]+)% of ([\d,]+) .*|Find ([\d.]+)% of ([\d,]+)\.?', 'Percent means out of 100, so 10% is 1/10 and 1% is 1/100. We build the rest.', '*Percent* means / out of 100.', 'It is [{a}].'),
    (r'(\d+) is (\d+) times as many as \?', 'Divide undoes multiply. {1} ÷ {2} = {a}, because {2} × {a} = {1}.', 'Divide *undoes* multiply.', '{1} is {2} times [{a}].'),
    (r'Estimate (.+)\. Round to the nearest ([\d,]+)\.', 'Round numbers are easy to work with, and the answer is close to the exact one.', '*Estimate* means / a close answer.', 'It is about [{a}].'),
    (r'Which way finds (.+) ÷ (\d+)\?', '{2} is the 2 factors multiplied, so we can divide by one and then by the other.', 'Divide by *one factor*, / then the other.', 'The way is / [{a}].'),
    (r'Circle the (cube|sphere|cone|cylinder|pyramid|triangle|square|rectangle|circle|pentagon|hexagon|octagon|cuboid|rhombus|oval|trapezoid|parallelogram|quadrilateral|rectangular prism|triangular prism|square pyramid) ?\.?.*', '{SH1}', '{SH2}', 'This is a [{1}].'),
    (r'Circle the coordinates of .*|What are the coordinates .*|Write the coordinates .*', 'We go across first and then up, so the across number is written first.', '*Across* first, / then up.', 'It is at [{a}].'),
    (r'Describe the translation .*', 'A translation slides every point the same way, so we follow 1 point.', 'Follow *1 point*.', 'It moves [{a}].'),
    (r'Find the output\.|What is the output\?', 'A function machine does the same thing to every number that goes in.', 'The *same rule* / every time.', 'The output is [{a}].'),
    (r'(?:Write as|Write [\d /]+ as) an improper fraction\.|Write the shaded part as an improper fraction\.', 'We change each whole into equal parts and count all the parts.', 'Cut the *wholes* into parts.', 'It is [{a}].'),
    (r'(?:Write as|Write [\d /]+ as) a mixed number\.|Write the shaded part as a mixed number\.', 'We make as many full wholes as we can. The parts left over are the fraction.', 'Make *full wholes* first.', 'It is [{a}].'),
    (r'(.+) is on the', 'We use left and right to say which side it is on.', '*Left* or *right*:', 'It is on the [{a}].'),
]
T = [(re.compile(q), w, i, a) for q, w, i, a in T]
POSW = {'on': 'On means on top of it and touching it.', 'under': 'Under means lower down, with the {3} over it.', 'next to': 'Next to means at the side of it.', 'beside': 'Beside means at the side of it.', 'above': 'Above means higher than the {3}.', 'below': 'Below means lower than the {3}.', 'behind': 'Behind means at the back of it.', 'in front of': 'In front of means it comes first, before the {3}.',
        'between': 'Between means in the middle, with 1 on each side.', 'in': 'In means inside it.', 'inside': 'Inside means it is in it.', 'outside': 'Outside means it is not in it.'}
UNITW = {'cm', 'm', 'mm', 'km', 'kg', 'g', 'L', 'mL', 'dh', 'in', 'inches', 'cm²', 'm²', 'cm³', '°C', 'square units', 'hours', 'minutes', 'square m', 'square cm'}


@kind
def table(it):
    p = plain(it.get('prompt')).replace(' .', '.'); al = plain(it.get('answer_line')); a = label(it); S = facts(it)
    for q, w, i, r in T:
        m = q.fullmatch(p)
        if not m: continue
        g = [m[0]] + [x or '' for x in m.groups()]; n = re.search(N, a); u = re.search(r'_{2,} ?(.+)$', al); full = a
        if num(a) is not None and u and u[1].strip() in UNITW: full = f'{a} {u[1].strip()}'
        elif num(a) is not None and re.search(r'square units', p): full = f'{a} square units'
        x = {'a': full, 'A': cap(a), 'n': n[1] if n else a, 'f': a.split(' ')[0] if re.match(r'\d+/\d+ ', a) else a}
        if '{a}' in r + w + i and not a: return None
        if '{POS}' in w: x['POS'] = POSW[g[2]].replace('{3}', g[3])
        if '{q}' in w: x['q'] = {'halves': 2, 'thirds': 3}.get(g[1], 4)
        if '{MU' in w + i:
            k = re.search(r'(\d+) (?:groups|rows) of (\d+) (?:is|make) (\d+)', S) or re.search(r'(\d+) × (\d+) = (\d+)', S)
            if not k or int(k[1]) * int(k[2]) != int(k[3]) or f(int(k[3])) != x['n']: return None
            x['MU'] = f'{k[1]} groups of {k[2]}'; x['MUL'] = f'{k[1]} × {k[2]} = {k[3]}.'
            if 'rows' in w: x['MU'] = f'{k[1]} rows of {k[2]}'
        if '{TF}' in w: k = int(g[1]); x['TF'] = f'The top row is 5, and {k - 5} more make {k}.' if k > 5 else f'A full top row is 5, and {k} is {5 - k} less than 5.' if k < 5 else 'A full top row is 5.'
        if '{ARW}' in w: x['ARW'], x['ARWI'] = {'quarter': ('A quarter turn is 1 of the 4 equal parts of a full turn.', '*Quarter turn*: / 1 part of 4.'), 'half': ('A half turn is 2 quarter turns, so it points the opposite way.', '*Half turn*: / the opposite way.'), 'three-quarter': ('A three-quarter turn is 3 quarter turns, so we turn 3 times.', '*Three-quarter turn*: / 3 quarter turns.'), 'full': ('A full turn goes all the way around, so it points the same way again.', '*Full turn*: / the same way again.')}[g[2]]
        if '{DEC}' in w:
            k = len(a.split('.')[-1]) if '.' in a else 0; tn = 'tenth' in S and 'hundredth' not in S
            x['DEC'], x['DECI'], x['DECR'] = ('The whole is 10 equal parts, so each part is 1 tenth.', '1 part is *1 tenth*.', 'shaded part') if tn and k < 2 else ('The digits after the point are tenths, hundredths and thousandths.', '*3 places* / after the point.', 'number') if k == 3 else ('The whole square is 100 parts, so each part is 1 hundredth.', '1 square is *1 hundredth*.', 'shaded part')
        if '{ANG' in w: 
            k = re.search(r'add to \((\d+)°\)', S) or re.search(r'add (?:up )?to (180|360|90)', S)
            t = {'180': ('Angles on a straight line make 180°', 'A straight line is *180°*.'), '360': ('Angles around a point make 360°', 'All the way around is *360°*.'), '90': ('The parts make a right angle of 90°', 'A right angle is *90°*.')}.get(k[1] if k else '')
            if 'riangle' in S and k and k[1] == '180': t = 'The 3 angles of a triangle make 180°', '3 angles make *180°*.'
            if 'uadrilateral' in S and k and k[1] == '360': t = 'The 4 angles of a quadrilateral make 360°', '4 angles make *360°*.'
            if '{ANG}' in w:
                if not t: return None
                x['ANG'] = t[0] + ', so we take away the angles we know.'; x['ANGI'] = t[1]
            z = {'acute': 'An acute angle is smaller than a square corner of 90°.', 'right': 'A right angle is a square corner: 90°.', 'obtuse': 'An obtuse angle is bigger than 90° and smaller than 180°.', 'straight': 'A straight angle is a straight line: 180°.', 'reflex': 'A reflex angle is bigger than 180°.'}
            x['ANGN'] = z.get(a.split(' ')[0].lower()); x['ANGK'] = z.get(g[1] if len(g) > 1 else '')
            if '{ANGN}' in w and not x['ANGN'] or '{ANGK}' in w and not x['ANGK']: return None
        if '{TURN}' in w: x['TURN'] = f'{cap(g[2])} is {"the way" if g[2] == "clockwise" else "the opposite way to how"} clock hands go. A quarter turn goes to the next corner of the compass.'.replace('next corner of the compass', 'next direction'); x['CW'] = 'like clock hands' if g[2] == 'clockwise' else 'the other way'
        if '{TAKE}' in w or '{ADD}' in w:
            k = re.search(r'(\d+) ([−+]) (\d+)(?: = (\d+))?', S) or re.search(r'\b(\d+)( )and (\d+) make', S); c = num(x['n'])
            if not k:
                L = [int(z) for z in re.findall(r'\((\d+)\)', S)[:2]]; k = [0, str(L[0]), '+', str(L[1])] if len(L) == 2 and L[0] + L[1] == c else None
                k = k or (lambda z: [0, z[1], '+', z[2]] if z and int(z[1]) + int(z[2]) == c else None)(re.search(r'(\d+) red and (\d+) yellow', p))
                k = k or (lambda z: [0, str(z), '+', str(int(c) - z)] if c is not None and 0 < z < c else None)(L[0] if L else 0)
            if not k or c is None: return None
            b = num(k[1]), num(k[3])
            if '{TAKE}' in w:
                if b[0] - b[1] != c: return None
                x['TAKE'] = f'We start with {k[1]} and take away {k[3]}. {k[1]} − {k[3]} = {f(c)}.'
            else:
                if b[0] + b[1] != c: return None
                x['ADD'] = f'We put the 2 parts together. {k[1]} and {k[3]} make {f(c)}.'
        if '{PW}' in w:
            k = [z for z in re.findall(rf'{N} ([+−]) {N}(?: = {N})?', S)]; c = num(x['n']); x['PW'] = None
            for z in k:
                v = OPS[z[1]][1](num(z[0]), num(z[2]))
                if v == c: x['PW'] = f'{z[0]} {z[1]} {z[2]} = {x["n"]}.'
            if not x['PW']: return None
        if '{SHOWN' in w:
            v = num(x['n'])
            if v is None: return None
            if v.denominator > 1: x['SHOWN'], x['SHOWNI'] = 'Each column has its own value: ones, tenths, hundredths.', 'Each *column* has its value.'
            elif v < 10: x['SHOWN'], x['SHOWNI'] = f'We know the shape of each number. This one is {["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"][int(v)]}.', 'I know its *shape*.'
            else: x['SHOWN'], x['SHOWNI'] = f'{f(v)} is {pv(v)}.', 'Count each *place*.'
            if len(x['SHOWN']) > 105: x['SHOWN'] = 'Each column has its own value, and the digits show how many.'
        if '{VAL}' in w:
            d, W = (g[1], g[2]) if g[1] else (g[3], g[4]); wn = num(W); v = num(x['n'])
            uw = re.fullmatch(r'\d ([a-z ]+s?)', a)
            if uw: v = num(d) * {'tenth': F(1, 10), 'hundredth': F(1, 100), 'thousandth': F(1, 1000), 'one': 1, 'ten': 10, 'hundred': 100, 'thousand': 1000, 'ten thousand': 10000, 'hundred thousand': 100000}.get(uw[1].rstrip('s'), 0)
            if v is None or not v: return None
            if v < 1: u = {F(1, 10): 'tenths', F(1, 100): 'hundredths', F(1, 1000): 'thousandths'}.get(v / int(d))
            else: k = v / int(d); u = PLACES[len(str(int(k))) - 1] if k.denominator == 1 and str(int(k)).strip('0') == '1' else None
            if not u: return None
            x['VAL'] = f'The {d} is in the {u} place, so it is worth {ones(int(d), u)}.'; x['VALI'] = f'The {d} is / in the *{u}* place.'
        if '{SHP}' in w:
            k = re.sub(r'^(?:the|a|an) ', '', a.lower()).split(' (')[0]
            if k not in SHAPE: return None
            x['SHP'], x['SHPI'], x['a'] = SHAPE[k], f'It has / *{SHORT[k]}*.' if SHORT[k][0].isdigit() else f'It is / *{SHORT[k]}*.', k; r = f'It is {AN("[" + k + "]").replace("a [", ("an [" if k[0] in "aeiou" else "a ["))}.'
        if '{SH1}' in w: x['SH1'], x['SH2'] = SHAPE[g[1]], (f'It has / *{SHORT[g[1]]}*.' if SHORT[g[1]][0].isdigit() else f'It is / *{SHORT[g[1]]}*.'); r = r.replace('a [', 'an [') if g[1][0] in 'aeiou' else r
        if '{ML}' in w: x['ML'] = 'more' if g[1] == 'after' else 'less'

        if 'parts are {3}' in w and g[1] == '1': w = '1 part is {3}, and the whole is {2} parts, so we multiply.'
        if 'start at the same line' in w and re.match(r'\d', answer(it)) and not re.match(ORDP, answer(it)): return None
        if 'hours from' in p: x['a'] = a
        if 'next hour first' in w and int(g[1].split(':')[1]) + int(g[2]) < 60: w, i = f'{int(g[1].split(":")[1])} and {g[2]} minutes are less than 60 minutes, so the hour stays the same.', 'Add the *minutes*. / The hour stays the same.'
        if 'We put the 2 parts' in str(x.get('ADD')) and re.search(r', \w+ and ', p): x['ADD'] = 'We put all the parts together, so we count every one.'
        if 'not ' in p and 'are left' in r: r = '[{a}] are ' + re.search(r'not \w+', p)[0] + '.'
        if re.match(r'How long is .* in (?:cm|m|mm)\?', p): w, i = 'We change to the smaller unit, so we need more of them.', 'Change to the *same unit*.'

        def fill(t):
            t = re.sub(r'\{(\d)(:C)?\}', lambda z: cap(g[int(z[1])]) if z[2] else g[int(z[1])], t); return re.sub(r'\{(\w+)\}', lambda z: str(x[z[1]]), t)
        return fill(w), fill(i), fill(r)



# ---------------------------------------------------------------------------------------------------- the rare ones: the reason by the question, the answer line from its own last step
# (words to find in the question, reason, idea of the echo); {1} a word found, {E} its own number sentence
W = [
    (r'scale factor', 'Every side of a similar shape grows by the same number of times.', '*Every side* / grows the same.'),
    (r'comes after 0\.9', '10 tenths make 1 whole, so 1 tenth more than 0.9 is 1.', '*10 tenths* make 1.'),
    (r'longer one|shorter one|longer time|shorter time', 'We can compare only the same unit, so we change to 1 unit first.', 'Change to the *same unit*.'),
    (r'best estimate for the', 'We think of a real one that we know, and we pick the size that fits.', 'Think of *a real one*.'),
    (r'greatest answer|Which is greater', 'We work out each one first, and then we compare.', 'Work out *each one* first.'),
    (r'digital time\.$', 'The hour comes first, and then the minutes.', '*Hour* first, then minutes.'),
    (r'subtraction checks', 'Subtract undoes add, so the whole take away 1 part gives the other part.', 'Subtract *undoes* add.'),
    (r'temperature in', 'The table or the graph tells it, so we find the name and read across.', 'Find the name, / *read across*.'),
    (r'Find \w when', 'The letter stands for the number, so we put the number in its place.', 'Put the *number* in.'),
    (r'\d[²³]', 'The small number tells how many times we write the big number and multiply.', 'The *small number* / tells how many.'),
    (r'best\?$|Which scale', 'The scale must reach the greatest number, so everything fits on the graph.', 'It goes up / to the *greatest* number.'),
    (r'equal to \d+ × \d+ × ', 'We can multiply any 2 of the factors first. The total stays the same.', 'Any order: / the *total* is the same.'),
    (r'^Circle the greater\.|^Circle the smaller\.', 'We work out each one first, and then we compare the 2 totals.', 'Work out *both* first.'),
    (r'(\d+) × (\d+) = \d+\. (\d+) × \2 = \d+\. (\d+) × \2 =', '{4} groups of {2} are {1} groups and {3} groups, so we add the 2 parts.', '*{1} groups* / and {3} groups.'),
    (r'^Multiply\.$', 'Multiply by 1/2 finds one half, and multiply by 1/5 finds one fifth, so we divide.', 'Find *1 part*.'),
    (r'Find the \? length', 'The bars show the parts. {E}', 'Read *the bars*.'),
    (r'^Fill in the box\. \| [\d,.]+ = .*\+', 'Each digit has its own value. The box is the value that is not written yet.', 'Each *digit* has its value.'),
    (r'Double \d+ =', 'Double means 2 of the same number, so we add it to itself.', '*Double* is / 2 of the same.'),
    (r'= _+ tenths|= _ tenths', 'The first digit after the point tells the tenths.', 'After the point: / *tenths*.'),
    (r'\d \+ _+ = \d+', 'The parts make the whole, so we count on from the part we know.', '*Count on* / to the whole.'),
    (r'(\d+) squares are (\w+)\. How many are white', 'All 100 squares are the whole. The white part is what is left: 100 − {1}.', 'The whole is *100*.'),
    (r'^Write the number\.', 'Each column has its own place, so the digits go in order from the largest place.', 'Each *column* has its digit.'),
    (r'unit fraction\.$', 'A unit fraction is 1 equal part of the whole, so the top number is 1.', '*Unit fraction*: / 1 on top.'),
    (r'(?:greate[rs]t?|small?er|smallest) fraction|^Order .*/', 'Same denominator: more parts is more. Same numerator: more parts in the whole are smaller parts.', 'Look at the *size* / of the parts.'),
    (r'ow many (?:are )?left over|Make groups of', 'We make as many full groups as we can. The ones that do not fill a group are left over.', 'Make *full groups* first.'),
    (r'^What number goes in the box|^What goes in the \? box', 'The box and the other numbers in the picture go together. {E}', 'Use the numbers / *we know*.'),
    (r'^(?:Double \d+|.*Double \d+ = )', 'Double means 2 of the same number, so we add it to itself.', '*Double* is / 2 of the same.'),
    (r'= 1 ten and|^How many\? \||^How many\?$|^How many counters\?|Count in tens\. How many cubes', 'Each ten is 10 ones, so we count the tens in 10s and then the ones.', 'Each *ten* is 10 ones.'),
    (r'^10 more than', '10 more is 1 more ten. The ones stay the same.', '*1 more ten*. / The ones stay.'),
    (r'^(?:Circle|Which is) (?:one|two|three|four|five|six|seven|eight|nine|ten)\.', 'The word and the digit are 2 names for the same number.', 'Say the word, / find the *digit*.'),
    (r'^Circle [a-z]+(?:-[a-z]+| hundred.*)?\.$(?<!half\.)(?<!halves\.)(?<!quarters\.)', 'The words say the value of each digit: hundreds, tens and ones.', 'Hear *each place*.'),
    (r'\b(cm|mm|m|km|g|kg|mL|L|dh) (?:[+−]) [\d,]+ \1\b', 'Both numbers have the same unit, {1}, so we can work with the numbers.', 'Same unit: *{1}*.'),
    (r'Divide by 10|one tenth of', 'Divide by 10 makes each digit 10 times smaller, so it moves 1 place right.', '*÷ 10*: / 1 place right.'),
    (r'10 times the size|^\S+ × 10 =', '10 times makes each digit worth 10 times more, so it moves 1 place left.', '*× 10*: / 1 place left.'),
    (r'as a decimal', 'A decimal is a way to write tenths and hundredths: 1/10 is 0.1 and 1/100 is 0.01.', '*Tenths* and *hundredths* / after the point.'),
    (r'[Pp]ercent|\d%', 'Percent means out of 100, so we think of the whole as 100 parts.', '*Percent* means / out of 100.'),
    (r'1 (circle|star|symbol)(?: stands for| =) (\d+)', 'The key says 1 {1} is worth {2}, so we count in {2}s and not in 1s.', '1 {1} is *{2}*.'),
    (r'How many more chose', 'How many more is a difference, so we take away the smaller number.', 'Find the *difference*.'),
    (r'How many (?:\w+ )?chose .* in all', 'In all means together, so we read each number and add them.', '*In all* means add.'),
    (r'How many chose', 'The chart tells how many for each name, so we read only that one.', 'Read *that row* only.'),
    (r'How many (?:boys|girls) ', 'We look where the row and the column meet, because that box is about both.', 'Where the row / and column *meet*.'),
    (r'[Aa]dd the money|^A \w+ is QR .*Total|QR .* \+ |dh \+ ', '100 dirhams make 1 riyal, so we add dirhams first and then riyals.', '100 dh is *QR 1*.'),
    (r'(?:Khalid|Mariam|\w+) pays QR|[Cc]hange\?|the change', 'Change is what is left of the money we paid, so it is paid take away cost.', '*Change* is / paid take away cost.'),
    (r'QR .* = QR \?|dh = QR|QR .* nearest riyal|Circle the small\w+ amount|QR 5 note|QR \d+ and \d+ dh', '100 dirhams make 1 riyal, so we look at the riyals and then the dirhams.', '100 dh is *QR 1*.'),
    (r'outfits|ways to pick', 'Every one of the first kind can go with every one of the second kind, so we multiply.', 'Each one goes / with *every* other.'),
    (r'\d × \d+ = \d+ × \?|= \? × \d+', 'The 2 sides must show the same amount, and we can turn the rows around.', 'Both sides / are the *same amount*.'),
    (r'(?:the one equal to|same as) .*×|\) \+ \(|× .*Which is the same', 'We can break a factor into 2 parts and multiply each part. The total stays the same.', 'Break it apart. / The *total* is the same.'),
    (r'When had the|Circle the right point|After \d+ minutes the tank', 'Each point on the graph tells 2 things: one from the bottom and one from the side.', 'Go *across*, then up.'),
    (r'makes 1 whole|\+ \? = 1$|= 1 \||^Complete\.', 'The whole is all the equal parts, so we find the parts that are missing.', 'All the parts / make *1 whole*.'),
    (r'Add the 2 rows', 'We break the bottom number into tens and ones, multiply by each, and add the 2 parts.', 'Ones row + *tens row*.'),
    (r'step \d+|next term|^Start at .*(?:number|odd)|^Rule:|missing number\?|^Count (?:on|back|in)\b.*|What comes next', 'Every jump in the pattern is the same size, so we can keep going.', 'Each *jump* is the same.'),
    (r'[Aa]ngle x|3rd angle|triangle.*[Ff]ind a\b', 'The 3 angles of a triangle always make 180°.', '3 angles make *180°*.'),
    (r'[Ff]ind angle a|whole angle', 'We use the angles we know. {ANGLE}', 'Use the *angles we know*.'),
    (r'(?:Which dot makes|Measure the angle|best estimate\.|smalle\w+ angle)', 'An angle is how far 1 line turns from the other. We start at 0.', 'An angle is / *how far it turns*.'),
    (r'right angles|obtuse angles|acute angles', 'A right angle is a square corner. Smaller is acute, and bigger is obtuse.', '*Right angle*: / a square corner.'),
    (r'(?:size of the|Circle the) turn', 'A full turn goes all the way around. A half turn faces the opposite way.', 'Look at the *start* / and the *end*.'),
    (r'\bturn\b|next arrow|To the dot', 'A turn changes the way we face. We start from the way we face now.', '*Start* where we face now.'),
    (r'tower with more|most marbles|with (?:more|less) water|holds the most', 'We compare 2 amounts, and the greater number is more.', 'Compare *how many*.'),
    (r'tall tower', 'They stand on the same floor, so the highest top is the tallest.', 'Look at the *tops*.'),
    (r'even or odd|odd or even|[Oo]dd or [Ee]ven|\beven\b|\bodd\b|have a partner', 'Even means every one has a partner. Odd means 1 is left with no partner.', '*Even*: all have a partner. / *Odd*: 1 is left.'),
    (r'Follow the path', 'The path is 1 line, so we stay on it from the start to the end.', 'Stay *on the path*.'),
    (r'zero', 'Zero means none, so there is nothing there.', '*Zero* means none.'),
    (r'copy|model that matches', 'They match when the same things are in the same places.', '*Same* things, same places.'),
    (r'Circle the whole', 'The parts together make the whole, so the whole is the total.', 'The *whole* is / both parts.'),
    (r'(?:more|longer|smaller|shorter) (?:amount|length)|05:15|km .*= \?|meters\?|How many cm|^\S+ (?:cm|g|dh|seconds|m) = ', 'We can compare or join only the same unit, so we change to 1 unit first.', 'Change to the *same unit*.'),
    (r'in line with|^Write \d/\d+ in|equal\?|Count (?:on )?in (?:halves|thirds|\w+ths)|steps of \d/\d', 'The bottom number names the size of the part. The top number counts the parts.', 'Count the *equal parts*.'),
    (r'^How many are in|dates are in|cookies are in|How many \w+ in \d+ (?:boxes|weeks)|days are in|groups of|holds? \d+ \w+\. How many|Each (?:pack|bag)|rows of|as many\. How', 'The groups are equal, so we can multiply: the number of groups × how many in each.', '*Equal groups*: / we multiply.'),
    (r'How much (?:longer|shorter)|How many more \w+ than|how many more|How many more \w+ does|How much longer', 'How much more is a difference, so we take away the smaller number.', 'Find the *difference*.'),
    (r'equal parts\.|cut in half|the halves|the quarters|half shaded|quarter shaded|one half|quarters are shaded', 'Equal parts are all the same size. 2 of them are halves, and 4 are quarters.', '*Equal* parts / are the same size.'),
    (r'improper|as a mixed number', 'The top number counts all the parts. A full set of parts is 1 whole.', 'A full set / is *1 whole*.'),
    (r'point is at|x-coordinate|y-coordinate|Circle D|Translate|Plot|Join A', 'The first number goes across, and the second number goes up.', '*Across* first, / then up.'),
    (r'inch ≈|for 2 teachers|recipe|column \d|missing y|the rule|Circle the rule', 'The 2 numbers go together by 1 rule, and the rule is the same for every pair.', 'The *same rule* / for every pair.'),
    (r'common factor', 'A common factor divides both numbers with nothing left over.', '*Common* means / in both lists.'),
    (r'common multiple', 'A common multiple is in the count of both numbers.', '*Common* means / in both lists.'),
    (r'multiple', 'A multiple is a number we say when we count in equal jumps from 0.', '*Multiple*: / we say it when we count.'),
    (r'factor', 'Factors are whole numbers that multiply to make the number.', 'Factors *multiply* to make it.'),
    (r'prime', 'A prime number has only 2 factors: 1 and itself.', '*Prime*: / only 1 and itself.'),
    (r'^Use the grid|^1/\d × \d+/', 'We take a part of a part, so we multiply the tops and multiply the bottoms.', 'Top × top. / *Bottom × bottom*.'),
    (r'1/\d+ of the whole|quarters? of \d+|has walked', 'The bottom number says how many equal parts, so we find 1 part first.', 'Find *1 part* first.'),
    (r'volume', 'Volume is how many cubes fill the shape: length × width × height.', '*Volume* is / the cubes inside.'),
    (r'under the cup|How many did \w+ get', 'The parts make the whole, so we count on from the part we know.', '*Count on* / to the whole.'),
    (r'Can each', 'We match them 1 to 1. If none is left without a match, each one has one.', 'Match them *1 to 1*.'),
    (r'goes away|taken away|are eaten|\d eaten', 'Some go away, so the number gets less.', '*Take away* makes it less.'),
    (r'and 1 more', '1 more is the next number when we count.', '*1 more* is / the next number.'),
    (r'were added', 'We start with the first part and count on. The ones we count are the ones that were added.', '*Count on* / from the first part.'),
    (r'next to the', 'Next to means right at the side of it.', '*Next to*: / at the side.'),
    (r'wheels that roll|cannot roll|can roll', 'Round shapes roll. Flat faces and corners stop a shape from rolling.', '*Round* shapes roll.'),
    (r'hoop with only', 'A group belongs together when every one in it is the same kind.', 'All the *same kind*.'),
    (r'shaped like a (\w+)', 'It has the same shape as a {1}, even when it is a real thing.', 'The *same shape*.'),
    (r'in the gap|next bead', 'The same part repeats, so the pattern tells us what is missing.', 'The *same part* repeats.'),
    (r'Share \d+ on', 'We give 1 to each plate, again and again, so the plates are equal.', '*Share* means / the same in each.'),
    (r'what comes first', 'A story has an order: first, then, finally.', '*First*, then, finally.'),
    (r'small cup|light one', 'We compare the things with each other to see which one it is.', '*Compare* them.'),
    (r'Count (?:all|them all)|How many shapes|squares make it', 'Each one gets 1 number. The last number we say tells how many.', 'The *last number* / tells how many.'),
    (r'\d+:\d\d .*(?:24-hour|p\.m\.)|hour clock|24-hour', 'The 24-hour clock keeps counting after noon, so 1 p.m. is 13:00.', 'After noon / we *add 12*.'),
    (r'\b\d+:\d\d\. Circle', 'Before noon is a.m. After noon is p.m.', '*a.m.* before noon. / *p.m.* after noon.'),
    (r'earliest', 'All the a.m. times come before the p.m. times on the same day.', '*a.m.* comes first.'),
    (r'digital time|Circle \d+:\d\d|clock that shows', 'The short hand tells the hour. The long hand tells the minutes, 5 for each number.', 'Short hand: *hour*. / Long hand: *minutes*.'),
    (r'From \d+:\d\d|minutes long', '60 minutes make 1 hour, so we count on from the start to the end.', '*Count on* / from the start.'),
    (r'Which scale|Read the scale|arrow (?:on|pointing)|number at the arrow|halfway|nearest cm|mL of water|water is in', 'The marks are the same distance apart, so each jump is worth the same.', 'Each jump is / the *same size*.'),
    (r'(?:Estimate|[Bb]est estimate|Round)', 'A round number is close and easy to work with.', 'Use a *close* number.'),
    (r'full bags', 'Only a full bag counts, so we do not count what is left over.', 'Count only *full* bags.'),
    (r'are needed', 'Everyone needs a place, so the ones left over need 1 more.', 'The ones left / need *1 more*.'),
    (r'True or false\?.*(?:squares|rhombus|rectangle|quadrilateral|parallelogram|trapezoid)', 'A shape belongs to a group only when it has everything the group must have.', 'Check *every rule* / of the group.'),
    (r'polygon regular|Regular (?:square|triangle|\w+)|regular \w+ has sides', 'Regular means all the sides are equal and all the angles are equal.', '*Regular*: / all sides equal.'),
    (r'name of the triangle', 'Triangles get their name from their equal sides: 3, 2 or none.', 'Count the *equal sides*.'),
    (r'vertices|clay balls|straws', 'An edge is a line where faces meet. A vertex is a corner point.', '*Edge*: a line. / *Vertex*: a corner.'),
    (r'(?:True or false|correct|Check|checks it)', 'We work it out again another way. The 2 answers must be the same.', 'Work it out / to *check*.'),
    (r'(?:inch(?:es)? long|are \d+ inch|longer than|longest)|ribbons in all', 'On a line plot, each X is 1 thing, so we count the Xs above the number.', '1 X is *1 thing*.'),
    (r'left\?”|Circle \+ or −', 'Together means add. Some go away, or some are left, means take away.', '*Take away* / when some go.'),
    (r'[Ii]nput|What comes out', 'The machine does the same rule each time. To go back, we do the opposite.', 'Use the *rule*.'),
    (r'10 = \| |Use 10 ×|÷ \d+0', 'We can divide in 2 easy steps: first by 10, then by the other factor.', 'First *÷ 10*. / Then the rest.'),
    (r'°C', 'We go to 0 first and then to the other side, so we add the 2 jumps.', 'Stop at *0*.'),
    (r'So 0\.\d+ − ', 'The digits are the same. Only the unit changes from ones to hundredths.', 'Same digits, / *smaller unit*.'),
    (r'Do the parentheses|\(\d+ [+−×] \d+\)', 'The parentheses say what to do first.', '*Parentheses* first.'),
    (r'between \d thousands', 'The thousands digit tells the thousand we have passed. The next one is 1,000 more.', 'Look at the *thousands*.'),
    (r'value of the|worth|in words|as a fraction', 'The place of a digit tells its value.', 'The *place* / tells the value.'),
    (r'scale factor', 'Every side of a similar shape grows by the same number of times.', '*Every side* / grows the same.'),
    (r'[Aa]rea|squares\. How many more', 'Area is how many squares cover the inside.', '*Area* is / the squares inside.'),
    (r'[Pp]erimeter|missing side|\? length', 'The sides go all the way around, and opposite sides of a rectangle match.', '*Match* the sides / that go the same way.'),
    (r'[Uu]nit (?:is|to)|minutes / |20 ___', 'A small unit fits a small thing, and a big unit fits a big thing.', 'The unit *fits* the size.'),
    (r'greate|smalle|the (?:more|less)', 'We compare the largest place first, because it is worth the most.', 'Compare the *largest place*.'),
    (r'share .*(?:equal|dates)|shares \d+', 'Share equally means every one gets the same number, so we divide.', '*Share equally*: / we divide.'),
    (r'counters\. |tens = \? tens', 'We work with the same unit all the time, and the unit does not change.', 'The *unit* / stays the same.'),
]
W += [
    (r'^(?:Subtract|Add)\.|^\d+/\d+ [+−] .*=', 'The parts are the same size, so we count only the parts on top.', 'Same *denominator*. / Count the tops.'),
    (r'^\d+ ÷ \d+ = *$', 'Each one is cut into equal parts and shared, so the first number goes on top.', 'Divide / makes a *fraction*.'),
    (r'missing part\.|Complete the number sentence|= .* \+ \?$|= .* \+ \? \+', 'The parts make the whole. The missing part is what is left when we take away the parts we know.', 'The *parts* make the whole.'),
    (r'^Fill in the box\. \| .*/', 'The parts must be the same size, so we change to the same denominator first.', 'Same *denominator* first.'),
    (r'Double', 'Double means 2 of the same number, so we add it to itself.', '*Double* is / 2 of the same.'),
    (r'\? box|What number goes in the box|Which rule fits', 'The rule or the jump is the same every time, so it tells us the box.', 'The *same rule* / every time.'),
    (r'Use \d+ × \d+ = \d+', 'We can divide by one factor and then by the other. The answer is the same.', 'One factor, / then *the other*.'),
    (r'missing number', 'Multiply and divide are opposites, so we use one to undo the other.', '*Undo* it.'),
    (r'^[\d,]+ [+−] [\d,]+ = [\d,]+ [+−] \?|^\d+ − \? = |Circle the one equal to', 'The equals sign means both sides have the same value.', 'Both sides / have the *same value*.'),
    (r'100s', 'Each one is 1 hundred, so we count in 100s.', 'Count in *100s*.'),
    (r'○|<, > or =', 'We compare the largest place first, because it is worth the most.', 'Compare the *largest place*.'),
    (r'Add the 4 numbers', 'We can add in any order, so we make 10s first.', 'Make *10s* first.'),
    (r'times as (?:many|long)|\? times|times as many|true for', 'How many times means how many equal groups fit, so we divide.', 'How many *equal groups* fit.'),
    (r'Full groups', 'We make as many full groups as we can. What is left does not fill a group.', 'Make *full groups*.'),
    (r'^Take away\.', 'Take away makes the number less, so we count what is left.', '*Take away* makes it less.'),
    (r'^Row A has', 'We match the rows 1 to 1. The row with some left over has more.', 'Match them *1 to 1*.'),
    (r'lines of symmetry|Reflect', 'A line of symmetry is a mirror: both sides match and are the same distance from it.', 'Both sides *match*.'),
    (r'rectangle\. Find', 'Opposite sides of a rectangle are the same length.', '*Opposite sides* are equal.'),
    (r'difference between', 'We go to 0 first and then to the other side, so we add the 2 jumps.', 'Stop at *0*.'),
    (r'Take away 100', '99 is 1 less than 100, so we take away 100 and give 1 back.', '99 is / *1 less than 100*.'),
    (r'Which part of', 'Each part of one number multiplies each part of the other number.', '*Part × part*.'),
    (r'one tenth', 'One tenth means divide by 10, so each digit moves 1 place right.', '*÷ 10*: / 1 place right.'),
    (r'Best unit', 'A small unit fits a small thing, and a big unit fits a big thing.', 'The unit *fits* the size.'),
    (r'on day', 'Each point tells 2 things: the day from the bottom and the height from the side.', 'Go up, / then *across*.'),
    (r'\bbus\b', 'A timetable goes down 1 column for each bus, so we stay in the same column.', 'Stay in *1 column*.'),
    (r'fraction equal', 'We multiply the top and bottom by the same number, so the amount stays the same.', 'Same × on *top and bottom*.'),
    (r'\d+ × \d+ = [\d,]+\. Find', '1 more group is 1 more of the same number.', '*1 more group*.'),
    (r'²', 'A square number is a number times itself.', '*Squared*: / times itself.'),
    (r'\d (?:ones|tenths|hundredths)\b', 'Each digit goes in its own place. A place with nothing gets a 0.', 'An empty place / gets a *0*.'),
    (r'^[\d,.]+ [+−] [\d,.]+ =', 'We line up the same places, because only the same units go together.', 'Line up the *same places*.'),
    (r'find a\?', 'The whole angle is a right angle, and a right angle is 90°.', 'A right angle is *90°*.'),
    (r'radius|diameter', 'A radius goes from the center to the edge. A diameter goes all the way across.', '*Radius*: / center to edge.'),
    (r'÷ 1/|coins make', 'Divide asks how many of these fit in it, so we count how many fit.', 'How many *fit*.'),
]
W += [
    (r'equals 0', 'Any number of groups of 0 is still 0.', 'Groups of *0* make 0.'),
    (r'^\d+ × \d+ = \d+ × \d+', 'We can break a factor apart and group the parts another way. The total is the same.', 'The *total* is the same.'),
    (r'How many hundreds', '10 hundreds make 1 thousand, so we count all the hundreds in the number.', '10 hundreds / make *1 thousand*.'),
    (r'10 times \d', '10 times makes each digit worth 10 times more, so it moves 1 place left.', '*× 10*: / 1 place left.'),
    (r'flat face|net make|What am I', 'The faces tell the name: how many there are and what shape they are.', 'Look at the *faces*.'),
    (r'^Bus B', 'We count on from the time it leaves to the time it gets there.', '*Count on* / from the start.'),
    (r'both lists', 'A number in both lists is a common multiple.', 'Find it in *both lists*.'),
    (r'Divide by 2, then by 4', '8 is 2 × 4, so we can divide by 2 and then by 4.', '8 is *2 × 4*.'),
    (r'^Link \d+ and \d+\. .*\+', 'We know the whole and 1 part, so we take away to find the other part.', 'Whole *take away* part.'),
    (r'0\.5s are', '2 halves make 1 whole, and 0.5 is one half.', '0.5 is *one half*.'),
    (r'cubes make the box', 'Every layer has the same number of cubes, so we find 1 layer and count the layers.', '*1 layer* first.'),
    (r'\d [+−] \d+ × \d+', 'Multiply comes before add, because the × makes 1 group that stays together.', '*Multiply* before add.'),
    (r'Simplify [\d /]+\.', 'We divide the top and bottom by the same number, so the amount stays the same.', 'Same ÷ on *top and bottom*.'),
    (r'Simplify .*[a-z] \+', 'Only terms with the same letter go together.', 'Add the *same letter*.'),
    (r'Which pair makes', 'A pair is right when it makes both sides the same.', 'Both sides / are *the same*.'),
    (r'Which equation|Which expression|\dx \+ \?|Each cube is x', 'A letter stands for a number. A number next to a letter means times.', '*3x* means 3 times x.'),
    (r'Find .* when|a = \d', 'The letter stands for the number, so we put the number in its place.', 'Put the *number* in.'),
    (r'green : blue|squares = \?|For every|teachers', 'A ratio compares 2 amounts in the order of the words.', 'Keep the *same order*.'),
    (r'unit for the mass|Circle the unit', 'A small unit fits a small thing, and a big unit fits a big thing.', 'The unit *fits* the size.'),
    (r'miles', '1 mile is about 1.6 km, so 5 miles are about 8 km.', '*5 miles* / is about 8 km.'),
    (r'net that folds', 'A cube has 6 square faces, and no 2 faces can land on the same place.', '*6 squares*, / no overlap.'),
    (r'a day\. How many', '1 week is 7 days, so we change the weeks to days first.', '1 week is *7 days*.'),
    (r'cost QR', 'Each one costs the same, so we find the cost of 1 first.', 'Find *1* first.'),
    (r'What fraction', 'The bottom number is all the equal parts. The top number is the parts we count.', 'Bottom: *all the parts*.'),
    (r'quadrant', 'The signs of x and y tell which quadrant the point is in.', 'Look at the *signs*.'),
    (r'thousandths', 'Thousandths is the 3rd place after the point, so we need 3 digits there.', '*3 places* / after the point.'),
    (r'rope is cut', 'The pieces are in centimeters, so we change meters to centimeters first.', '1 m is *100 cm*.'),
    (r'divisible by 10', 'Numbers in the count of 10 end in 0.', 'It ends in *0*.'),
    (r'divisible by 6', '6 is 2 × 3, so the number must pass the rule for 2 and the rule for 3.', '6 is *2 × 3*.'),
    (r'divisible', 'Divisible means we can divide with nothing left over.', '*Nothing left over*.'),
    (r'Each square is \d+ m', 'Each square shows the same length, so we divide to find how many squares.', 'How many *fit*.'),
    (r'boxes are full', 'Only a full box counts, so we do not count what is left over.', 'Count only *full* boxes.'),
    (r'vertical line|horizontal line', 'Points on a vertical line have the same x. Points on a horizontal line have the same y.', 'Same line, / *same number*.'),
    (r'what you do', 'Our day has an order: wake up, breakfast, school, play, bed.', 'Say the day / *in order*.'),
    (r'Glass A', 'We compare how high the water is in each glass.', 'Look *how high* it is.'),
    (r'Circle the word', 'We count first, and then we find the word that says the number.', 'Count, / then find *the word*.'),
    (r'yesterday|tomorrow|[Dd]ay (?:before|after)|today', 'The days always come in the same order. Yesterday is the day before today.', 'Say the days / *in order*.'),
    (r'month', 'The 12 months always come in the same order, from January to December.', 'Say the months / *in order*.'),
    (r'^The \w+ is ___ the', 'Above means higher. Below means lower.', 'Is it *higher* or lower:'),
    (r'How many (?:triangles|rows)|How many jumps', 'We count each one once. The last number tells how many.', 'Count each one *once*.'),
    (r'^The \w+ is$', 'We start to count at the front, so the front one is 1st.', 'Start at *the front*.'),
    (r'dh coin|QR \d+ note', 'The number on the money tells its value.', 'Read *the number* on it.'),
    (r'half past|o.clock', 'The long hand on 12 is o\'clock. The long hand on 6 is half past.', 'Look at the *long hand*.'),
    (r'more make 10', 'A full ten frame is 10, so the empty boxes tell how many more.', 'Count the *empty boxes*.'),
]
W += [
    (r'Double', 'Double means 2 of the same number, so we add it to itself.', '*Double* is / 2 of the same.'),
    (r'go in boxes of', 'Every box holds the same number, so we divide to find how many boxes.', 'How many *equal groups*.'),
    (r'be in the pattern', 'We start at an even number and add 2, so every number in the pattern is even.', 'Every number is *even*.'),
    (r'How much is left', 'Some is used, so we take away to find what is left.', '*Take away* makes it less.'),
    (r'Each box has', 'The boxes all hold the same number, so we multiply.', '*Equal groups*: / we multiply.'),
    (r'^Link .*×', 'The missing number tells how many equal groups fit in the whole.', 'How many *equal groups* fit.'),
    (r'ten frame full', 'A ten frame is full when every box has a counter.', '*Full*: no empty box.'),
    (r'\d (?:more|\w+\. \d more)', 'More come, so the number gets bigger. We count on.', '*Count on* / from the first number.'),
    (r'Take away \d', 'Some go away, so the number gets less.', '*Take away* makes it less.'),
    (r'the short(?:est)? tower', 'They stand on the same floor, so the lowest top is the shortest.', 'Look at the *tops*.'),
    (r'(?:shortest|short|long|longest) one', 'They start at the same line, so the other ends show which is longer.', 'They *start* at the same line.'),
    (r'heavier|lighter', 'On a scale, the heavier side goes down and the lighter side goes up.', '*Heavy* goes down. / Light goes up.'),
    (r'balanced', 'Balanced means both sides are level, because they have the same mass.', '*Balanced*: / both sides are level.'),
    (r'big|small', 'We compare the sizes with each other.', '*Compare* the sizes.'),
    (r'path passes', 'The path is 1 line, so the first thing we meet on it is first.', 'Stay *on the path*.'),
    (r'Circle the pattern:', 'A pattern repeats the same part again and again.', 'The *same part* repeats.'),
    (r'shadow', 'A shadow has the same outline as the thing.', 'The *same outline*.'),
    (r'My rule is', 'It belongs when it follows the rule. If not, it does not belong.', 'Check *the rule*.'),
    (r'(\w+) button', 'We look only at the color, not at the size or the shape.', 'Look at *the color*.'),
    (r'on the plate', 'When there is nothing, the number is zero.', '*Zero* means none.'),
    (r'at the bottom|on top', 'The top is the highest place. The bottom is the lowest place.', '*Top* is high. / *Bottom* is low.'),
    (r'not belong|goes together|is not a', 'Things go together when they are the same kind.', 'The *same kind* / goes together.'),
    (r'group of 10|with \d dots', 'We count each group. The last number tells how many.', 'The *last number* / tells how many.'),
    (r'in the day|night', 'In the day we see the sun. At night it is dark and we see the moon.', '*Day*: the sun. / *Night*: the moon.'),
    (r'timer', 'The sand falls down. When it is all at the bottom, the time is finished.', 'All the sand / is *at the bottom*.'),
]
W = [(re.compile(q), w, i) for q, w, i in W]
EQ = re.compile(rf'(?<![×÷+−/] )(?<![\d,./]){N} ([+−×÷]) {N} = {N}(?![\d/]|[,.]\d| [×÷+−])')
OPWHY = {'+': ('We put the parts together, so we add: {E}', '*Add* the parts.'), '−': ('We know the whole and 1 part, so we take away: {E}', 'Whole *take away* part.'), '×': ('The groups are equal, so we multiply: {E}', '*Equal groups*: / we multiply.'), '÷': ('We make equal groups, so we divide: {E}', '*Equal groups*: / we divide.')}


def own(it):
    """a question whose words look like another kind: its reason goes by what its steps do (small check, 30 Dec 2026)"""
    p = plain(it.get('prompt')); S = ' '.join(steps(it)); al = plain(it.get('answer_line')); C = [plain(c) for c in it.get('choices') or []]; a = label(it); frac = r'\d/\d|sfrac|<text'
    if re.search(r'missing number', p) and re.search(r'The count goes up by 1', S): return 'Each number is 1 more than the one before, also below 0.', 'Count up *1* / each time.'
    if re.search(r'missing number', p) and re.search(r'The whole is on top', S): return 'The 2 parts together make the whole, so we add the parts.', 'The *parts* / make the whole.'
    m = re.search(r'(\d+) × \1 × \1 = ([\d,]+)', S)
    if re.search(r'cube number', p) and m: return f'A cube number is a number × itself × itself: {m[0]}.', '*Cube number*: / a number × itself × itself.'
    if re.search(r'[Aa]ngle|Find [a-z]\b', p) and re.search(r'from 360', S) and not re.search(r'point|turn|circle', p + S): return 'The 4 angles of a quadrilateral always make 360°.', '4 angles make *360°*.'
    if re.search(r'(?<![\d ])[−-]\d', al + '|' + '|'.join(C)) and re.search(r'<, > or =|(?:great|small)\w* number', p):
        return ('On a number line, a number further right is greater.', '*Further right* / is greater.') if re.search(r'great', p) or a == '>' else ('On a number line, a number further left is less.', '*Further left* / is less.')
    if re.search(r'as (?:a )?percents?\b', S) and re.match(r'Circle the (?:great|small)\w* amount', p): return 'We write them all as percents first, because it is easy to compare the same form.', '*Same form* first, / then compare.'
    if re.search(r'Give both numbers 2 decimal places', S): return 'We give both numbers 2 decimal places first, so we compare hundredths with hundredths.', '*Same places* first, / then compare.'
    m = re.match(r'Divide by (100|1,?000)\b', p)
    if m: k = len(re.sub(r'\D', '', m[1])) - 1; return f'Divide by {m[1]} makes each digit {m[1]} times smaller, so it moves {k} places right.', f'*÷ {m[1]}*: / {k} places right.'
    if re.search(r'coin (?:is )?worth the (?:most|least)', p): return 'The number on a coin tells its value, so we compare the numbers.', 'Read *the number* / on each coin.'
    if re.search(r'\bkm\?', p) and re.search(r'm to km', S): return '1,000 m make 1 km, so we divide the meters by 1,000: {E}', '1,000 m is *1 km*. / Divide by 1,000.'
    if re.match(r'(\d+) \+ (\d+) = (\d+)\. \3 − \? = \d+', p): return 'Take away one part from the whole, and the other part is left.', 'The *whole* / take away one part.'
    if re.search(r'Make (?:the )?(?:10|ten) first', p): return 'We make 10 first, because it is easy to add to 10.', '*Make 10* first. / Then add the rest.'
    m = re.search(r'(\d+/\d+|[\d.]+) × (\d+)', p + ' ' + al)
    if m and re.search(r'greater or less|Do not multiply', p):
        v = F(m[1]); k = 'more' if v > 1 else 'less' if v < 1 else ''
        return (f'{m[1]} is {k} than 1, so {m[1]} of {m[2]} is {k} than {m[2]}.', f'*{cap(k)} than 1* time / is {k} than {m[2]}.') if k else (f'{m[1]} is 1 whole, so the number stays the same.', '1 time / *stays the same*.')
    if re.search(r'each interval worth|value of each interval', p) and re.search(r'÷', S): return 'The intervals are equal, so we divide the whole length by how many intervals.', '*Equal intervals*: / we divide.'
    if re.match(r'Circle the (?:great|small)\w* group', p): return 'We count each group first, and then we compare the numbers.', '*Count* each group. / Then compare.'
    if re.match(r'Circle the (?:great|small)\w* number', p) and re.match(r'\d+ \d+/\d+', a): return 'We compare the wholes first. When they are the same, we compare the fractions.', '*Wholes* first, / then fractions.'


@kind
def owned(it):
    o = own(it); return rare(it, o) if o else None


def rare(it, own_=None):
    p = plain(it.get('prompt')).replace(' .', '.'); al = plain(it.get('answer_line')); al = al or plain(it.get('work')) if p.startswith('Fill in') else al; q = p + (' | ' + al if al else ''); L = steps(it); S = ' ; '.join(L); a = re.sub(r'^([<>=]) \(.*', r'\1', re.sub(r'^[a-d]\) ', '', answer(it))); v = num(re.sub(r'[^\d.,/ −]', '', a).strip() or 'x') if not re.match(ORDP, a) else None
    E = None
    for m in EQ.finditer(S):
        try: ok = OPS[m[2]][1](num(m[1]), num(m[3])) == num(m[4])
        except Exception: ok = False
        if ok and num(m[4]) == v and '(' not in a: E = m
    got = None; big = re.search(r'\b(?:How many|Total|now)\b', p) and re.search(r'\bmore\b|\bsells?\b|takes down|altogether|in all\?|eaten', p) and not re.search(r'chose|circles|Circle|each time|How many more', p)
    if E and own_: got = tuple(x.replace('{E}', E[0] + '.') for x in own_)
    elif own_ and '{E}' not in own_[0]: got = own_
    elif E and big: got = tuple(x.replace('{E}', E[0] + '.') for x in OPWHY[E[2]])
    for r, w, i in W:
        if got: break
        m = r.search(q)
        if not m: continue
        if '{E}' in w and not E: continue
        if '{ANGLE}' in w: w = w.replace('{ANGLE}', 'Opposite angles are equal.' if 'pposite' in S else 'The parts add to make the whole angle.' if '+' in S else 'They add to make a full line or turn.')
        fill = lambda t: re.sub(r'\{(\d)\}', lambda z: m[int(z[1])] or '', t).replace('{E}', E[0] + '.' if E else '')
        got = fill(w), fill(i); break
    if E and not got: got = tuple(x.replace('{E}', E[0] + '.') for x in OPWHY[E[2]])
    if not got: return None
    lab = label(it); lab = a if re.search(rf'\b{re.escape(lab)}\b', p) and re.match(ORDP, a) else lab; c = lab if re.match(ORDP, a) and not (num(lab) is not None and len(lab) < 3) else a; end = None
    T = [plain(x.get('text')) for x in it.get('steps_detail') or [] if isinstance(x, dict)]
    if c and not re.match(ORDP, c):
        for t in reversed(T[-2:]):
            t = re.sub(r'^(?:So,? )', '', t); t = re.split(r'(?<=[.!?]) (?=[A-Z])', t)[0]
            if spoken(t) <= 7 and '?' not in t and not re.match(r'(?:Circle|Add|Write|Find|Count|Take|Pick|Look|Work|Subtract|Each|Join|Choose|Both|Use|Put|[^ ]+: only)', t, re.I) and spoken(t) > spoken(c): end = mark(cap(t), c)
            if end: break
        if not end and E and num(E[4]) == v: end = E[0][:-len(E[4])] + '[' + f(v) + '].'
        if not end and spoken(c) > 5: end = 'It is / [' + re.sub(r'(,| or| \+) ', lambda z: z[0].strip() + ' / ' if z[1] != ' +' else ' / + ', c) + '].'
        if not end: end = f'It is [{c}].' if v is None else f'The answer is [{c}].'
        if re.match(r'(?:yes|no|true|false)$', c, re.I): end = f'The answer is [{c.lower()}].'
        if re.fullmatch('[<>=]', c) and re.search(r'\w ?_+ ?\w', al): end = re.sub('_+', f'[{c}]', al) + '.'
        end = end if end.endswith('.') else end + '.'
        if c in SHAPE and end.startswith('It is ['): end = f'It is {AN(c)[:-len(c)]}[{c}].'
        if c is lab and lab != a and re.fullmatch('[a-z]+', c): end = end.replace('It is [', 'It is [the ')
    else:
        m = re.match(r'Circle (?:the |a )?(.+?)\.$', p)
        if not m or spoken(m[1]) > 5: m = [0, 'right one']
        m = [0, 'clock for ' + m[1]] if re.match(r'\d+:', m[1]) else m
        end = 'This is [the ' + re.sub(r'^(?:one|1) ', 'one ', m[1]) + '].'
    return got[0], got[1], end.replace(' ...', '...')


def tidy(s):
    s = re.sub(r'\bThere (?:is|are) \[1\] ([a-z]+)s\b(?<!ss)', lambda m: 'There is [1] ' + (m[1][:-1] if re.search(r'(?:x|ch|sh|ss)e$', m[1]) else m[1][:-2] + 'y' if m[1].endswith('ie') and m[1] != 'cookie' else m[1]), s)
    s = re.sub(r'\bThere are \[1\]', 'There is [1]', s); s = re.sub(r'^\[1\] are\b|(?<=[|/] )\[1\] are\b', '[1] is', s)
    s = re.sub(r'\[1\] (flat faces|faces|sides|edges|triangles|cubes|jumps|rows|groups|pencils|cookies|cakes|children|counters|shapes|stars|dots|equal parts|cups|pairs|ribbons|hours)\b', lambda m: '[1] ' + ('child' if m[1] == 'children' else m[1][:-1]), s)
    return re.sub(r'(?<![\d,./] )(?<![\d,./])\b1 (tens|ones|hundreds|thousands|tenths|hundredths|groups|parts|jumps|squares|sides|times)\b(?! (?:table|as))', lambda m: '1 ' + ('time' if m[1] == 'times' else m[1][:-1]), s)


def fit(c):
    """a chunk that is too long to say in 1 breath: a cut before its =, or after a comma"""
    c = c.strip()
    if spoken(c) <= 7: return c
    for r in (r' (?== )', r'(?<=,) ', r' (?=and )', r' (?=is )', r' (?=(?:in|on|of|than|to|the|has|have|for|with|from) )'):
        L = re.split(r, c)
        for i in range(len(L) - 1, 0, -1):
            a, b = ' '.join(L[:i]), ' '.join(L[i:])
            if spoken(a) <= 7 and spoken(b) and a.count('*') % 2 == 0 and a.count('[') == a.count(']'): return a + ' / ' + fit(b)
    return c


KINDS.insert(0, KINDS.pop(KINDS.index(owned))); KINDS.append(rare)


def reason(it, slug):
    for k in KINDS:
        r = k(it)
        if r and r[0]: return tidy(r[0]), ' | '.join(' / '.join(fit(c) for c in tidy(x).split(' / ')) for x in r[1:3]), k.__name__
    return None
