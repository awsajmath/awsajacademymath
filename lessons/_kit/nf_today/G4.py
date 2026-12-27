"""Grade 4: today's skill first (see README.md). Own cards and pictures: lessons/player/nftoday-G4.js."""
import re
from math import gcd

from kit import R, one, rng


# ---- small helpers
def c(n): return f'{n:,}'
def neg(n): return ('−' if n < 0 else '') + c(abs(n))
def sm(L, k): return R.sample(list(L), k)
def pick(L): return R.choice(list(L))


def D(i, k):
    """a decimal from a whole number: D(235, 2) is 2.35, D(230, 2) is 2.3"""
    s = f'{i // 10 ** k:,}.{i % 10 ** k:0{k}d}'
    return s.rstrip('0').rstrip('.')


def D0(i, k):
    """the same with its last zeros: D0(230, 2) is 2.30"""
    return f'{i // 10 ** k:,}.{i % 10 ** k:0{k}d}'


def plus(a, b): return [f'{c(a)} + {c(b)}', c(a + b)]
def minus(a, b): return [f'{c(a)} − {c(b)}', c(a - b)]
def times(a, b): return [f'{c(a)} × {c(b)}', c(a * b)]


def div(a, b):
    assert a % b == 0
    return [f'{c(a)} ÷ {c(b)}', c(a // b)]


def sign(l, r, x, y): return [f'{l} □ {r}', '<' if x < y else '>' if x > y else '=']


def az(n): return chr(97 + n // 26) + chr(97 + n % 26)


def width(t, a):
    """about how wide a problem is, in letter heights (ems)"""
    w = 0
    for x in re.findall(r'□/\d+|\d+/□|\d+/\d+|□| [+−=×÷] |.', t):
        if '/' in x:
            p, q = x.split('/')
            w += 1.6 if '□' in x else .5 + .385 * max(len(p), len(q))
        else:
            w += max(1.4, .88 * len(a) + .3) if x == '□' else 1.07 if x[0] == ' ' and len(x) == 3 else .3 if x in ' ,.' else .57
    return w


def wide(f, exits):
    """empty space on both sides, so that tall fractions and boxes stay clear of the problem number"""
    def g():
        out = []
        for x in until(f, lambda s: not any(x[0] in exits for x in s)):
            w = width(x[0], str(x[1])) + (.6 if '□/' in x[0] and len(x[1]) > 1 else 0)
            n = 0
            if len(x) < 3 and '/' in x[0] and 5.9 < w < 8.6:
                n = 2 if w < 7.8 else 1
            elif re.fullmatch(r'−?\d+[²³]? □ −?\d+[²³]?', x[0]) and re.search('[−²³]', x[0]):
                n = 1
            out.append(['\u2002' * n + x[0] + '\u2002' * n, *x[1:]])
        return out
    return g


def pic(t, a, n, v, how=None, say=None):
    q, rest = t.split('?', 1)
    rest = rest.strip()
    u = (.78 if rest else 0) + sum(.88 * max(map(len, str(a).split('/'))) if x == '□' else .3 if x in ' (),.°' else .9 if x == 'm' else .72 if x == '%' else .56 for x in rest)
    q = sum(.6 if x in 'iltfrj ,.:°' else 1.5 if x in 'mwWM' else 1 for x in q) + .6
    g = {'k': 'pic', 'n': 'g4P', 'v': [az(round(u * 20)) + az(round(q)) + ('t' if '/' in rest or '/' in str(a) else ''), n, *v]}
    if how:
        g['how'] = how
    if say:
        g['say'] = say
    return [t, str(a), {'g': g}]


def big(t, rows, a, how=None, say=None):
    """a question in small words over big words or numbers"""
    return pic(t, a, 'g4Big', rows if isinstance(rows, list) else [rows], how, say)


def until(f, ok):
    while True:
        x = f()
        if ok(x):
            return x


def digits(n): return [int(x) for x in str(n)]


ONES = ('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen '
        'sixteen seventeen eighteen nineteen').split()
TENS = '- - twenty thirty forty fifty sixty seventy eighty ninety'.split()


def words(n):
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ('-' + ONES[n % 10] if n % 10 else '')
    if n < 1000:
        return ONES[n // 100] + ' hundred' + (' ' + words(n % 100) if n % 100 else '')
    return words(n // 1000) + ' thousand' + (', ' + words(n % 1000) if n % 1000 else '')


# ---- whole numbers
def more_less():
    def p(k, lo, hi):
        n, w = rng(lo, hi), one('more', 'less')
        d = n // k % 10
        n += k if d == 0 else -k if d == 9 else 0
        return [f'{c(k)} {w} than {c(n)}', c(n + (k if w == 'more' else -k))]
    k = one((10, 1000, 10000, 100000), (100, 1000, 10000, 100000), (10, 100, 1000, 100000))
    return [p(k[0], 2000, 9900), p(k[1], 20000, 90000), p(k[2], 120000, 890000), p(k[3], 210000, 790000)]


def trades(a, b):
    """how many places need an exchange in a + b"""
    r = k = 0
    x, y = digits(a)[::-1], digits(b)[::-1]
    for i in range(max(len(x), len(y))):
        r = ((x[i] if i < len(x) else 0) + (y[i] if i < len(y) else 0) + r) // 10
        k += r
    return k


def borrows(a, b):
    x, y = digits(a)[::-1], digits(b)[::-1] + [0] * 9
    r = k = 0
    for i, v in enumerate(x):
        r = v - r < y[i]
        k += r
    return k


def add_long():
    a = until(lambda: (rng(24, 86) * 100, rng(12, 40) * 100), lambda x: trades(*x) == 0)
    b = until(lambda: (rng(1200, 5800), rng(1100, 3900)), lambda x: trades(*x) == 1)
    d = until(lambda: (rng(12000, 60000), rng(11000, 38000)), lambda x: trades(*x) == 0)
    e = until(lambda: (rng(1200, 6900) * 10, rng(110, 290) * 10), lambda x: trades(*x) == 1)
    return [plus(*a), plus(*b), plus(*d), plus(*e)]


def sub_long():
    a = until(lambda: (rng(30, 98) * 100, rng(11, 60) * 100), lambda x: x[0] - x[1] > 1000 and borrows(*x) == 0)
    b = until(lambda: (rng(3000, 9800), rng(1100, 5000)), lambda x: x[0] - x[1] > 1000 and borrows(*x) == 1)
    d = until(lambda: (rng(32000, 88000), rng(11000, 52000)), lambda x: x[0] - x[1] > 10000 and borrows(*x) == 0)
    return [minus(*a), minus(*b), minus(*d), minus(one(10000, 20000), rng(12, 78) * 100)]


def cmp_pair(lo, hi):
    def near():
        n = rng(lo, hi)
        d = digits(n)
        i = rng(1, len(d) - 2)
        d[i], d[i + 1] = d[i + 1], d[i]
        return n, int(''.join(map(str, d)))
    a, b = until(near, lambda x: x[0] != x[1])
    return sign(c(a), c(b), a, b)


def greatest(lo, hi):
    w = one('Greatest', 'Smallest')
    n = rng(lo // 1000, hi // 1000)
    x, y = sm(range(1, 10), 2)
    L = [n * 1000 + x * 100 + y, n * 1000 + y * 100 + x, (n - one(1, 2)) * 1000 + 990 - x]
    R.shuffle(L)
    return [f'{w}: ' + '; '.join(map(c, L)), c(max(L) if w == 'Greatest' else min(L))]


def shorter(lo):
    """one number has fewer digits, but a big first digit"""
    x = [rng(71, 99) * lo // 100 + rng(1, 99), rng(11, 49) * lo // 10 + rng(1, 9)]
    R.shuffle(x)
    return sign(c(x[0]), c(x[1]), *x)


def cmp_calc():
    a, b = rng(400, 950), rng(110, 380)
    p = one(1, -1)
    x = sign(f'{a} + {b}', f'{a} + {b + 100 * p}', 0, p)
    a, b = rng(500, 990), rng(210, 390)
    p = one(rng(2, 9), -rng(2, 9))
    y = sign(f'{a} − {b}', f'{a} − {b + p}', p, 0)
    a, b = until(lambda: (rng(31, 89), rng(21, 79)), lambda z: z[0] != z[1])
    z = [f'{a} + {b} □ {b} + {a}', '=']
    a, b = rng(210, 690), rng(210, 690)
    q = one(0, 1)
    return [x, z, y, sign(f'{a} + {b}', f'{a - 1} + {b + 1 + q}', 0, q)]


def digit_worth(n):
    d = digits(n)
    i = pick([j for j, x in enumerate(d) if x and d.count(x) == 1 and j < len(d) - 1])
    return [f'The {d[i]} in {c(n)} is worth □', c(d[i] * 10 ** (len(d) - 1 - i))]


def uniq(lo, hi): return until(lambda: rng(lo, hi), lambda n: len(set(str(n))) == len(str(n)))


def gap_part(n, p):
    v, hi, lo = n // p % 10 * p, n // (p * 10) * p * 10, n % p
    return [f'{c(n)} = {c(hi)} + □' + (f' + {c(lo)}' if lo else ''), c(v)]


def wnum(n):
    w = words(n)
    return big('What is the number? □', w.replace(', ', ',|').split('|') if len(w) > 22 else w, c(n),
               'Write the thousands. Then write the ones, with a 0 in an empty place.')


def full(lo, hi, *p):
    """a number with no 0 in these places"""
    return until(lambda: uniq(lo, hi), lambda n: all(n // q % 10 for q in p))


def to_million():
    return [digit_worth(uniq(110000, 990000)), gap_part(full(110000, 990000, 10000), 10000),
            digit_worth(uniq(11000, 99000)), wnum(rng(1, 9) * 100000 + rng(11, 99))]


def to_ten_thousand():
    e = until(lambda: rng(1100, 9800), lambda x: x // 100 % 10 not in (0, 9))
    return [digit_worth(uniq(1100, 9900)), gap_part(full(1100, 9900, 100), 100), plus(e, 100),
            minus(rng(11, 98) * 100 + rng(1, 8) * 10, 10)]


def to_hundred_thousand():
    e, f = rng(2, 9) * 10000, rng(1, 9) * 10
    return [digit_worth(uniq(11000, 99000)), gap_part(full(11000, 99000, 1000), 1000), [f'{c(e + f)} = {c(e)} + □', c(f)],
            wnum(rng(21, 98) * 1000 + rng(11, 98))]


def partition():
    a = [rng(1, 9) * 10000, rng(1, 9) * 1000, rng(1, 9) * 100, rng(11, 99)]
    b = [rng(2, 9) * 100000, rng(1, 9) * 1000, rng(11, 99)]
    m, h, t = rng(3, 8) * 1000, rng(1, 6) * 100, rng(11, 98)
    return [[' + '.join(map(c, a)), c(sum(a))], gap_part(full(110000, 990000, 1000), 1000),
            [' + '.join(map(c, b)), c(sum(b))], [f'{c(m + h + t)} = {c(m - 1000)} + □ + {t}', c(1000 + h)]]


def read_write():
    b = [rng(2, 9) * 10000, rng(2, 9) * 1000, rng(110, 990)]
    return [wnum(rng(12, 98) * 1000), [' + '.join(map(c, b)), c(sum(b))], gap_part(full(110000, 990000, 10000), 10000),
            wnum(rng(1, 9) * 100000 + rng(12, 90))]


def rnd_to(n, p): return (n + p // 2) // p * p


def rounding(*L):
    """L: (low, high, place) for each problem"""
    out = []
    for lo, hi, p in L:
        n = until(lambda: rng(lo, hi), lambda x: x % p and (x * 10 // p % 10 not in (4, 5) or R.random() < .3))
        out.append([f'Round {c(n)} to the nearest {c(p)}', c(rnd_to(n, p))])
    return out


def round_10000():
    L = [until(lambda: rng(11, 94) * 1000, lambda x: x % 10000 and x % 10000 != 5000), rng(11, 94) * 1000 + rng(1, 9) * 100,
         rng(11200, 94900), until(lambda: rng(11200, 94900), lambda x: x // 1000 % 10 in (4, 5))]
    return [[f'Round {c(n)} to the nearest 10,000', c(rnd_to(n, 10000))] for n in L]


def number_line():
    def at(lo, hi, n):
        i, st = rng(1, n - 1), (hi - lo) // n
        return pic('What number is at the arrow? □', c(lo + st * i), 'g4Arrow', [lo, hi, n, i], f'{n} steps. Each step is {c(st)}. Count on.')
    s, a, b = one(1, 2, 5, 10) * 100000, rng(1, 8) * 100000, rng(1, 8) * 10000
    hi, n = one((1000000, 10), (500000, 10), (1000000, 5), (100000, 10), (100000, 5), (50000, 10), (60000, 3), (400000, 4))
    return [pic('What is each step worth? □', c(hi // n), 'g4Arrow', [0, hi, n, None, {'gap': 0}], f'{c(hi)} ÷ {n} steps.'),
            at(0, s, 10), at(b, b + 10000, one(5, 10)), [f'Halfway from {c(a)} to {c(a + 100000)} is □', c(a + 50000)]]


def ten_times():
    a, b, d, e = sm(range(2, 9), 4)
    p, q = one(10, 100), one(100, 1000)
    return [[f'{c(a * p * 10)} is □ times {c(a * p)}', '10'], times(10, b * 100), div(d * 1000, 10), [f'One tenth of {c(e * q)}', c(e * q // 10)]]


def powers10():
    a, b, d, e = rng(12, 98) * 10, rng(112, 890), rng(3, 9), rng(12, 48) * 100
    return [times(b, 10), [f'One tenth of {c(a)}', c(a // 10)], [f'{c(e)} is □ tens', c(e // 10)], one([f'{d} × 10 × 10', c(d * 100)], times(b, 100))]


def by_ten(up):
    a, b, d, e = rng(12, 98), rng(112, 890), rng(2, 9), rng(12, 98)
    if up:
        return [times(d, 100), times(b, 10), times(a, 100), times(e, 1000)]
    return [div(b * 10, 10), div(a * 100, 100), div(d * 1000, 100), div(e * 1000, 1000)]


def mental():
    a, b = sorted(sm(range(2, 10), 2), reverse=True)
    x, y, p, q = rng(1, 6), rng(1, 3), rng(1, 5), rng(1, 4)
    return [minus(a * 100, b * 100), plus(x * 100 + p, y * 100 + q), plus(rng(21, 88) * 100 + rng(1, 9) * 10, 99), minus(rng(3101, 8890), 999)]


def missing_same():
    a, b, k = rng(35, 88), rng(26, 88), one(-1, -2, -5, 1, 2)
    x, y, p, q = rng(61, 98), rng(32, 58), one(98, 99), rng(31, 88)
    n, m = one(4, 5, 6, 7, 8) * 1000, rng(212, 689)
    return [[f'{a} + {b} = {a + k} + □', str(b - k)], [f'{x} − {y} = {x - 1} − □', str(y - 1)],
            [f'{p} + {q} = 100 + □', str(q - (100 - p))], [f'{c(n)} − {m} = {c(n - 1)} − □', str(m - 1)]]


def inverse():
    a, b = rng(21, 69) * 10, rng(12, 39) * 10
    x, y = until(lambda: (rng(11, 49) * 100, rng(11, 39) * 100), lambda z: z[0] != z[1])
    p, q, k = rng(51, 89) * 100, rng(12, 39) * 100, rng(12, 48) * 100
    return [[f'{a} + {b} = {c(a + b)}, so {c(a + b)} − {b} = □', c(a)], [f'{c(x)} + {c(y)} = {c(x + y)}, so {c(x + y)} − {c(x)} = □', c(y)],
            [f'{c(p)} − {c(q)} = {c(p - q)}, so {c(p - q)} + □ = {c(p)}', c(q)], [f'□ − 2,000 = {c(k)}', c(k + 2000)]]


def multi_add():
    a, m, p, q = rng(21, 48), rng(4, 9), rng(31, 59), rng(5, 9)
    t, x = rng(21, 48) * 100, rng(6, 9) * 100
    u, v = rng(31, 59) * 100, rng(11, 14) * 100
    return [big('How many on Tuesday? □', [f'Monday: {a}', f'Tuesday: {m} more'], a + m, 'Add the extra to Monday.'),
            big('How many in all? □', [f'Monday: {p}', f'Tuesday: {q} more'], 2 * p + q, f'Tuesday is {p} + {q}. Then add both days.'),
            big('What is the other number? □', [f'Total: {c(t)}', f'1 number: {c(x)}'], c(t - x), 'Take the number from the total.'),
            big('What is the difference? □', [f'{c(u)} and {c(v)}'], c(u - v), 'Take the small number from the big number.')]


def est_check():
    def pr(): return until(lambda: (rng(1600, 7900), rng(1600, 7900)), lambda x: all(abs(v % 1000 - 500) > 80 and v % 1000 for v in x) and x[0] + x[1] < 13000)
    a, b, d = pr(), pr(), pr()
    f = lambda n: rnd_to(n, 1000)
    bad = R.random() < .55
    s = sum(d) + ((-3000 if sum(d) > 7000 else 3000) if bad else 0)
    n = until(lambda: rng(1600, 8900), lambda x: x % 1000 not in (0, 500))
    return [[f'Round {c(n)} to the nearest 1,000', c(f(n))], [f'{c(a[0])} + {c(a[1])} is about {c(f(a[0]))} + □', c(f(a[1]))],
            [f'{c(b[0])} + {c(b[1])} is about □', c(f(b[0]) + f(b[1]))],
            big('Is it reasonable? Yes or no?', [f'{c(d[0])} + {c(d[1])}', f'= {c(s)}'], 'no' if bad else 'yes',
                f'{c(f(d[0]))} + {c(f(d[1]))} = {c(f(d[0]) + f(d[1]))}. Is it close?')]


ROM = [(900, 'CM'), (500, 'D'), (400, 'CD'), (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')]


def rom(n):
    s = ''
    for v, w in ROM:
        while n >= v:
            s, n = s + w, n - v
    return s


def roman():
    a, b = one(60, 70, 110, 120, 150, 160, 600, 700, 550), one(40, 90, 400, 900)
    d = one(240, 290, 190, 140, 440, 490, 540, 640, 460, 960)
    e = until(lambda: rng(2, 9) * 10 + rng(1, 9), lambda x: len(rom(x)) < 6)
    return [[f'{rom(a)} = □', str(a)], [f'{rom(b)} = □', str(b)], [f'{rom(d)} = □', str(d)], [f'{e} in Roman numerals = □', rom(e)]]


def thousands():
    a, b = rng(1, 5) * 1000, one(6, 7, 9, 10) * 1000
    d, e = until(lambda: sm(range(2, 10), 2), lambda x: x[1] != 7)
    r = lambda s, k, h: big('What number is missing? □', ', '.join('__' if i == h else c(s + i * k) for i in range(4)), c(s + h * k), 'Count in 1,000s.')
    return [r(a, 1000, rng(1, 3)), big('What is the number? □', f'{words(d)} thousand', c(d * 1000), 'Thousands: 3 zeros.'),
            r(b, -1000, rng(1, 3)), one([f'{e * 10} hundreds = □ thousands', str(e)], [f'{c(e * 1000)} = □ hundreds', str(e * 10)])]


# ---- multiply and divide
def patterns_rule():
    a, k, b, m = rng(3, 28), rng(3, 9), rng(45, 88), rng(3, 9)
    s, t = one(2, 3, 5, 6, 7), one(2, 2, 3)
    x, y = rng(100, 160), one(10, 20)
    r = lambda s, k: [f'{s}, {s + k}, {s + 2 * k}, □', str(s + 3 * k)]
    return [r(a, k), r(b, -m), [f'{s}, {s * t}, {s * t * t}, □', str(s * t ** 3)], r(x, -y)]


def facts(n): return [i for i in range(1, n + 1) if n % i == 0]


def factor_gap(n):
    f = facts(n)
    i = rng(1, len(f) - 2)
    return [f'Factors of {n}: ' + ', '.join('□' if j == i else str(x) for j, x in enumerate(f)), str(f[i])]


def factors():
    a, b, k = pick([14, 15, 21, 22, 10, 26, 33, 35]), rng(3, 9), rng(4, 9)
    n = pick([16, 18, 20, 28, 32, 45, 12, 44, 50])
    f = rng(3, 9)
    m = f * rng(4, 9) + one(0, 0, 1, 2)
    return [factor_gap(a), [f'{b} × □ = {b * k}', str(k)], factor_gap(n),
            big('Yes or no?', f'Is {f} a factor of {m}?', 'no' if m % f else 'yes', f'Count by {f}s. Do you say {m}?')]


def common_factors():
    two = sm([(10, 15), (6, 9), (14, 35), (15, 25), (4, 10), (22, 33), (6, 15), (10, 25), (14, 49)], 2)
    m = sm([(16, 24), (12, 20), (18, 27), (12, 30), (8, 20), (16, 40), (24, 36), (18, 30), (30, 40)], 2)
    return [[f'Common factors of {a} and {b}: 1 and □', str(gcd(a, b))] for a, b in two] + [[f'Greatest common factor of {a} and {b}', str(gcd(a, b))] for a, b in m]


def common_multiples():
    a, b = sm([(3, 5), (2, 7), (3, 4), (2, 9), (4, 5), (3, 7), (2, 5), (5, 6), (3, 8)], 2)
    d, e = sm([(4, 10), (6, 9), (4, 6), (6, 8), (6, 15), (10, 15), (9, 12), (10, 25)], 2)
    q = lambda p: [f'First common multiple of {p[0]} and {p[1]}', str(p[0] * p[1] // gcd(*p))]
    m = e[0] * e[1] // gcd(*e)
    return [q(a), q(b), q(d), [f'Common multiples of {e[0]} and {e[1]}: {m}, □', str(2 * m)]]


def multiples():
    a, b = sm([3, 4, 7, 8, 9], 2)
    k, n = rng(2, 4), pick([3, 4, 5, 8, 9])
    x = n * rng(5, 9)
    L = [x] + sm([v for v in range(x - 12, x + 13) if v % n], 2)
    R.shuffle(L)
    d = rng(3, 9)
    y = d * rng(5, 9) + one(0, 1, 2)
    y += y == 57
    return [[f'Multiples of {a}: {a}, {2 * a}, {3 * a}, □', str(4 * a)], [f'Multiples of {b}: {b * k}, □, {b * (k + 2)}', str(b * (k + 1))],
            big(f'Which is a multiple of {n}? □', ', '.join(map(str, L)), x, f'Count by {n}s.'),
            big('Yes or no?', f'Is {y} a multiple of {d}?', 'no' if y % d else 'yes', f'Count by {d}s. Do you say {y}?')]


PR = [2, 3, 5, 7, 11, 13, 17, 19, 23]


def primes():
    P = 'Prime: only 2 factors, 1 and the number.'
    g = pick([11, 13, 17, 19, 7])
    L = [g] + sm([6, 9, 12, 14, 16, 18, 20, 21], 2)
    R.shuffle(L)
    yn = lambda n: big('Prime: yes or no?', f'Is {n} a prime number?', 'yes' if n in PR else 'no', P)
    two = [yn(pick([x for x in PR if x != g])), yn(pick([4, 9, 12, 16, 18, 21, 25, 27]))]
    R.shuffle(two)
    return [factor_gap(pick([6, 8, 10, 14, 21, 9, 22]))] + two + [big('Which number is prime? □', ', '.join(map(str, L)), g, P)]


def cycle():
    a, e = rng(1, 9), one(2, 4, 6, 8)
    s, k = rng(1, 8), one(3, 5, 7)
    s += (s, k) == (2, 3)
    x = ['O', 'E'] if s % 2 else ['E', 'O']
    b, p, q = rng(1, 9), rng(1, 9), one(2, 4, 6, 8)
    u, v = [b, (b + 5) % 10], [(p + i * q) % 10 for i in range(5)]
    return [big('All odd or all even?', f'Start at {a}. Add {e}.', 'all odd' if a % 2 else 'all even', 'Write the first numbers. Look at the ones digits.'),
            big('Odd (O) or even (E): what is next? □', [f'Start at {s}. Add {k}.', f'{x[0]}, {x[1]}, {x[0]}, {x[1]}, …'], x[0], 'Odd and even take turns.'),
            big('What is the next ones digit? □', [f'Start at {b}. Add 5.', f'{u[0]}, {u[1]}, {u[0]}, {u[1]}, …'], u[0], 'Look for the digits that come again.'),
            big('What is the next ones digit? □', [f'Start at {p}. Add {q}.', ', '.join(map(str, v[:4])) + ', …'], v[4], f'Add {q} to {v[3]}. Write only the ones digit.')]


def tens_basic():
    f = lambda: until(lambda: (rng(3, 9), rng(3, 9)), lambda x: x[0] * x[1] != 42)
    a, b, d, e = f(), f(), f(), f()
    return [times(a[0], a[1] * 10), times(b[0] * 10, b[1] * 10), div(d[0] * d[1] * 100, d[0]), div(e[0] * e[1] * 10, e[0] * 10)]


def by_multiples():
    a, m = until(lambda: (one(12, 14, 21, 23, 31, 32, 34, 42), one(2, 3)), lambda x: x[0] * x[1] < 100)
    b, k = one(11, 12, 21, 22, 14), one(2, 3, 4)
    p, q = one(3, 4, 6, 7, 8, 9), one(4, 5, 7, 8)
    x, y = one(2, 3, 4), rng(12, 32)
    return [times(a, m * 10), times(b, k * 100), div(p * q * 100, p * 10), div(x * y * 100, x * 100)]


def two_col(lo, hi, tens, est=False):
    """the steps of the long method: times the ones, times the tens, add the rows"""
    a = until(lambda: rng(lo, hi), lambda x: 0 not in digits(x) and max(digits(x)[1:]) < 6)
    o, t = rng(2, 4) if hi < 1000 else rng(2, 3), pick(tens)
    if est:
        r = 10 ** (len(str(a)) - 1)
        e = rnd_to(a, r)
        return [[f'{c(a)} × {t + o} is about {c(e)} × □', str(t)], times(a, o), times(a, t), plus(a * o, a * t)]
    x, y = until(lambda: (rng(11, 24), rng(11, 15)), lambda z: z[0] % 10 in (1, 2, 3, 4) and z[1] < 15 and z not in ((23, 14), (14, 23)))
    return [times(a, o), times(a, t), plus(a * o, a * t), times(x, y)]


def area_2x2():
    a, b, p, q = rng(2, 4) * 10 + rng(2, 6), rng(2, 4) * 10 + rng(2, 6), rng(2, 4) * 10 + rng(2, 7), rng(1, 3) * 10 + rng(2, 6)
    P = lambda a, b: [a // 10 * 10 * (b // 10 * 10), a % 10 * (b // 10 * 10), a // 10 * 10 * (b % 10), a % 10 * (b % 10)]
    i, j = one(0, 1), one(2, 3)
    w = 'Look at the number on top and the number on the left. Multiply them.'
    x, y = until(lambda: (rng(12, 24), rng(11, 14)), lambda z: z[0] % 10)
    s = P(p, q)
    return [pic('What number is missing? □', c(P(a, b)[i]), 'g4Am', [a, b, 1, i], w), pic('What number is missing? □', c(s[j]), 'g4Am', [p, q, 1, j], w),
            [' + '.join(map(c, s)), c(sum(s))], times(x, y)]


def mul_trades(a, m):
    r = k = 0
    for v in digits(a)[::-1][:-1]:
        r = (v * m + r) // 10
        k += r > 0
    return k


def by_one(n, need):
    """n digits times 1 digit, with this many exchanges in each problem"""
    lo, out = 10 ** (n - 1), []
    for k in need:
        out.append(times(*until(lambda: (rng(lo, lo * (10 if n < 4 else 5) - 1), rng(2, 4) if k == 0 else rng(3, 6)),
                                lambda x: mul_trades(*x) == k and len(set(digits(x[0]))) > 1 and x[0] % 10 and (n < 4 or 0 in digits(x[0])))))
    return out


def carries(n, d):
    r = k = 0
    for v in digits(n)[:-1]:
        r = (r * 10 + v) % d
        k += r > 0
    return k


def short_div(lo, hi, lead):
    """no exchange, 1 exchange, 1 or 2 exchanges, then a first digit that is too small"""
    def f(ds, ok): return until(lambda: (lambda d: (d * rng(lo // d + 1, hi // d), d))(pick(ds)), lambda x: ok(*x))
    big_ = lambda n, d: digits(n)[0] >= d
    return [div(*f([2, 3, 4], lambda n, d: carries(n, d) == 0 and big_(n, d) and len(set(digits(n))) > 1)),
            div(*f([2, 3, 4, 5], lambda n, d: carries(n, d) == 1 and big_(n, d))),
            div(*f([3, 4, 5, 6], lambda n, d: 0 < carries(n, d) < 3 and big_(n, d))),
            div(*f(lead, lambda n, d: 0 < carries(n, d) < 3 and not big_(n, d) and (hi < 1000 or n % 10 == 0)))]


def rem(n, d): return [f'{c(n)} ÷ {d} = {c(n // d)} r □', str(n % d)]


def remainders():
    a = until(lambda: (rng(13, 38), rng(3, 6)), lambda x: x[0] % x[1] and x[0] // x[1] < 10)
    k = rng(3, 9)
    b = until(lambda: (rng(210, 890), rng(2, 4)), lambda x: x[0] % x[1] and carries(*x) < 2 and digits(x[0])[0] >= x[1])
    d = until(lambda: (rng(2010, 8890), rng(2, 4)), lambda x: x[0] % x[1] and carries(*x) == 0 and digits(x[0])[0] >= x[1])
    return [rem(*a), [f'÷ {k}: the greatest remainder is □', str(k - 1)], rem(*b), rem(*d)]


def remainders2():
    p = lambda d, lo, hi: until(lambda: (rng(lo, hi), d), lambda x: x[0] % x[1] and x not in ((26, 4), (23, 5)))
    w, x, y = p(rng(2, 4), 7, 19), p(rng(3, 5), 14, 38), p(rng(3, 5), 14, 38)
    k = one(2, 3, 4)
    z = until(lambda: (rng(21, 49), k), lambda v: v[0] % k and digits(v[0])[0] % k == 0)
    return [rem(*w), rem(*x), [f'{y[0]} ÷ {y[1]} = □ r {y[0] % y[1]}', str(y[0] // y[1])], rem(*z)]


def eff_div():
    a, k, x = rng(3, 9), rng(3, 9), rng(6, 24)
    f, g = sm([(6, 2, 3), (9, 3, 3), (8, 2, 4), (4, 2, 2), (6, 3, 2), (8, 4, 2)], 2)
    g = g if g[0] != 4 else (6, 2, 3)
    n = g[0] * rng(11, 32)
    return [[f'{a * k} ÷ {k} = {a}, so {c(a * k * 100)} ÷ {k} = □', c(a * 100)], [f'{4 * x} ÷ 2 = {2 * x}, so {4 * x} ÷ 4 = □', str(x)],
            [f'÷ {f[0]} is the same as ÷ {f[1]} ÷ □', str(f[2])], [f'{n} ÷ {g[1]} = {n // g[1]}, so {n} ÷ {g[0]} = □', str(n // g[0])]]


def solve_mult():
    a, b, d = sm(range(12, 49), 3)
    f = one((12, 3, 4), (18, 6, 3), (15, 5, 3), (14, 7, 2), (24, 6, 4), (16, 4, 4))
    k = rng(111, 160)
    return [[f'{a} × 99 = {c(a * 100)} − □', str(a)], [f'{b} × 101 = {c(b * 100)} + □', str(b)], [f'{k} × {f[0]} = {k} × {f[1]} × □', str(f[2])], times(d, 99)]


THINGS = [('people', 'van', [6, 8]), ('students', 'table', [6, 8]), ('people', 'boat', [4, 6])]
PACKS = [('muffins', 'box', [6, 4]), ('dates', 'bag', [5, 8]), ('pencils', 'box', [6, 8]), ('cards', 'page', [6, 9])]
PL = {'van': 'vans', 'table': 'tables', 'boat': 'boats', 'box': 'boxes', 'bag': 'bags', 'page': 'pages'}


def leftover(lo, hi, kind):
    u, v, ds = pick(THINGS if kind == 'up' else PACKS)
    d = pick(ds)
    n = until(lambda: rng(lo, hi), lambda x: x % d)
    q = {'up': f'How many {PL[v]} for all? □', 'full': f'How many full {PL[v]}? □', 'left': f'How many {u} are left over? □'}[kind]
    a = {'up': n // d + 1, 'full': n // d, 'left': n % d}[kind]
    h = {'up': 'Everyone needs a place. Round up.', 'full': 'Only the full ones. Drop the remainder.', 'left': 'The remainder is the answer.'}[kind]
    return big(q, [f'{n} {u}', f'{d} {dict(table="at", page="on").get(v, "in")} 1 {v}'], a, h)


def interpret(): return [leftover(20, 55, 'full'), leftover(20, 55, 'left'), leftover(20, 55, 'up'), leftover(40, 75, 'up')]


def mult_div():
    k, n, u = rng(3, 9), one(11, 12, 13, 14, 15), one('crayons', 'pencils', 'bottles')
    return [big('How many in all? □', [f'{n} packs', f'{k} {u} in 1 pack'], n * k, 'Equal groups: multiply.'),
            leftover(80, 190, 'full'), leftover(80, 190, 'left'), leftover(80, 190, 'up')]


def times_as_many():
    f = lambda: until(lambda: (rng(3, 9), rng(2, 9)), lambda x: x[0] * x[1] not in (30, 36) and x[0] != x[1])
    a, b, d, e = until(lambda: [f() for _ in range(4)], lambda L: len(set(L)) == 4)
    return [[f'{a[0] * a[1]} = □ × {a[1]}', str(a[0])], [f'{b[0] * b[1]} is {b[0]} times as many as □', str(b[1])],
            [f'{d[0]} times as many as {d[1]} is □', str(d[0] * d[1])], [f'{e[0] * e[1]} is □ times as many as {e[1]}', str(e[0])]]


def times_long():
    f = lambda: until(lambda: (rng(2, 9), rng(3, 9)), lambda x: x[0] * x[1] not in (45, 28))
    a, b, d, e = f(), f(), f(), f()
    return [[f'{a[0] * a[1]} = □ × {a[1]}', str(a[0])],
            big('How many times as long is blue? □', [f'Red: {b[1]} inches', f'Blue: {b[0] * b[1]} inches'], b[0], 'How many times? Divide.'),
            big('How many more does Sara have? □', [f'Ali: {d[1]}', f'Sara: {d[0] * d[1]}'], d[0] * d[1] - d[1], 'How many more? Take away.'),
            big('How much is the ball? QR □', [f'Bat: QR {e[0] * e[1]}', f'{e[0]} times as much as the ball'], e[1], f'Divide by {e[0]}.')]


def squares():
    a, b, d, e = until(lambda: sm([1, 2, 3, 4, 5, 7, 8, 10, 11, 12], 4), lambda x: x[2] > 1)
    return [times(a, a), [f'{b}²', str(b * b)], [f'{d * d} = {d} × □', str(d)], [f'{e}²', str(e * e)]]


def cubes():
    a, b = sm([1, 2, 3, 5, 10], 2)
    n, m = one(6, 8, 9), one(2, 3, 5, 10)
    return [[f'{a} × {a} × {a}', c(a ** 3)], [f'{b}³', c(b ** 3)], [f'{m}³ = {m * m} × □', str(m)],
            one([f'{n} × {n} = {n * n}, so {n}³ = {n * n} × □', str(n)], sign(f'{n}²', f'{b}³', n * n, b ** 3))]


def div_area():
    a = until(lambda: (rng(3, 6), rng(12, 19)), lambda x: x[0] * x[1] < 100)
    b = until(lambda: (rng(3, 6), rng(21, 48)), lambda x: 100 < x[0] * x[1] < 200 and x[1] % 10)
    d, t, o = rng(3, 6), rng(2, 4) * 10, rng(2, 8)
    e = rng(112, 148)
    return [[f'{d * t} ÷ {d} = {t}, {d * o} ÷ {d} = {o}. {d * (t + o)} ÷ {d} = □', str(t + o)], div(a[0] * a[1], a[0]), div(b[0] * b[1], b[0]), div(e * 2, 2)]


def div_break():
    d, q = one((2, 314), (2, 243), (3, 232), (3, 123), (4, 212), (2, 421), (3, 312))
    e, k, b = one(2, 3, 4, 5), rng(3, 6), one(3, 4)
    p, r = one((1, 4), (1, 6), (2, 3), (1, 7), (2, 6), (1, 8), (2, 4))
    n = until(lambda: rng(310, 690), lambda x: x % 3 and x // 100 % 3 == 0 and x // 10 % 10 % 3 == 0)
    return [div(d * q, d), [f'{c(e * (100 + k * 10))} ÷ {e} = 100 + □', str(k * 10)], div(b * (100 + p * 10 + r), b), rem(n, 3)]


# ---- fractions
def F(n, d): return f'{n}/{d}'
def mx(w, n, d): return (f'{w} ' if w else '') + F(n, d)


def fam(ok, bs=(2, 5), ks=(2, 4), top=12):
    """a/b and c/d where d is a multiple of b. ok gets a in d-ths, c, d, b"""
    def f():
        b, k = rng(*bs), rng(*ks)
        return rng(1, b - 1), b, rng(1, b * k - 1), b * k
    return until(f, lambda x: x[3] <= top and gcd(x[2], x[3]) == 1 and ok(x[0] * x[3] // x[1], x[2], x[3], x[1]))


def many(f, n): return until(lambda: [f() for _ in range(n)], lambda L: len({tuple(x) for x in L}) == n)
def up(x): return x[0] * x[3] // x[1]


def same_ops():
    def ad(): return until(lambda: (lambda d: (rng(2, d - 1), rng(2, d - 1), d))(rng(4, 9)), lambda x: x[0] + x[1] > x[2] and x != (7, 8, 9))
    a, t = many(ad, 2)
    d, j = rng(4, 10), rng(4, 9)
    k, i = rng(2, d - 1), rng(2, j - 1)
    return [[f'{F(a[0], a[2])} + {F(a[1], a[2])} = □/{a[2]}', str(a[0] + a[1])], [f'1 − {F(k, d)} = □/{d}', str(d - k)],
            [f'{F(t[0], t[2])} + {F(t[1], t[2])} = 1 □/{t[2]}', str(t[0] + t[1] - t[2])], [f'2 − {F(i, j)} = 1 □/{j}', str(j - i)]]


def add_same():
    d, e, f, g = rng(6, 10), rng(7, 10), rng(4, 9), rng(4, 9)
    a, b = until(lambda: (rng(1, d - 2), rng(1, d - 2)), lambda x: sum(x) < d)
    x = until(lambda: [rng(1, 4) for _ in range(3)], lambda v: sum(v) < e)
    p, q = [until(lambda: (rng(2, k - 1), rng(2, k - 1)), lambda v: sum(v) > k) for k in (f, g)]
    return [[f'{F(a, d)} + {F(b, d)} = □/{d}', str(a + b)], [' + '.join(F(v, e) for v in x) + f' = □/{e}', str(sum(x))],
            [f'{F(p[0], f)} + {F(p[1], f)} = □/{f}', str(sum(p))], [f'{F(q[0], g)} + {F(q[1], g)} = 1 □/{g}', str(sum(q) - g)]]


def sub_same():
    d, e, h, g = [rng(5, 10) for _ in range(4)]
    f = lambda d: until(lambda: (rng(3, d - 1), rng(1, d - 2)), lambda x: x[0] > x[1])
    a, b, x, y = f(d), f(e), rng(1, 4), rng(1, g - 2)
    return [[f'{F(a[0], d)} − {F(a[1], d)} = □/{d}', str(a[0] - a[1])], [f'{F(b[0], e)} − {F(b[1], e)} = □/{e}', str(b[0] - b[1])],
            [f'{F(h + x, h)} − {F(x, h)} = □', '1'], [f'{F(g + y, g)} − {F(y + 1, g)} = □/{g}', str(g - 1)]]


def fsum(x): return [f'{F(x[0], x[1])} + {F(x[2], x[3])} = □/{x[3]}', str(up(x) + x[2])]
def as_ds(x): return [f'{F(x[0], x[1])} = □/{x[3]}', str(up(x))]


def add_over():
    a, b, e, g = many(lambda: fam(lambda t, n, d, b: t + n > d), 4)
    return [as_ds(a), fsum(b), fsum(e), [f'{F(g[0], g[1])} + {F(g[2], g[3])} = 1 □/{g[3]}', str(up(g) + g[2] - g[3])]]


def add_within():
    a, b, e, g = many(lambda: fam(lambda t, n, d, b: t + n < d), 4)
    return [as_ds(a), fsum(b), fsum(e), fsum(g)]


def sub_diff():
    a, b, e = many(lambda: fam(lambda t, n, d, b: t > n), 3)
    g = fam(lambda t, n, d, b: n > t)
    s = lambda x: [f'{F(x[0], x[1])} − {F(x[2], x[3])} = □/{x[3]}', str(up(x) - x[2])]
    return [as_ds(a), s(b), s(e), [f'{F(g[2], g[3])} − {F(g[0], g[1])} = □/{g[3]}', str(g[2] - up(g))]]


def tenth_hund():
    a, b, d, e = [one(1, 2, 3, 4, 7, 8) for _ in range(4)]
    x, z = rng(1, 9), rng(1, 9)
    y = rng(11, 99 - d * 10)
    return [[f'{F(a, 10)} = □/100', str(a * 10)], [f'{F(b, 10)} + {F(x, 100)} = □/100', str(b * 10 + x)],
            [f'{F(d, 10)} + {F(y, 100)} = □/100', str(d * 10 + y)], [f'{F(z, 100)} + {F(e, 10)} = □/100', str(e * 10 + z)]]


def add_mixed():
    w, d, k, v, e = rng(2, 5), rng(3, 8), rng(2, 5), rng(1, 5), rng(5, 9)
    n, a = rng(1, d - 1), rng(1, e - 3)
    b = rng(2, e - a - 1)
    x, y = many(lambda: fam(lambda t, n, d, b: t + n < d), 2)
    f = lambda w, x: [f'{mx(w, x[0], x[1])} + {F(x[2], x[3])} = {w} □/{x[3]}', str(up(x) + x[2])]
    return [[f'{mx(w, n, d)} + {k} = □ {F(n, d)}', str(w + k)], [f'{mx(v, a, e)} + {F(b, e)} = {v} □/{e}', str(a + b)], f(rng(2, 5), x), f(rng(2, 5), y)]


def add_two_mixed():
    a, b, d, e = rng(1, 4), rng(1, 4), rng(4, 9), rng(4, 8)
    n = rng(1, d - 2)
    m = rng(1, d - n - 1)
    x, y = fam(lambda t, n, d, b: t + n < d), fam(lambda t, n, d, b: t + n > d)
    u, v, s, t = [rng(1, 3) for _ in range(4)]
    p = rng(2, e - 1)
    q = rng(e - p + 1, e - 1)
    return [[f'{mx(a, n, d)} + {mx(b, m, d)} = □ {F(n + m, d)}', str(a + b)],
            [f'{mx(u, x[0], x[1])} + {mx(v, x[2], x[3])} = {u + v} □/{x[3]}', str(up(x) + x[2])],
            [f'{mx(s, p, e)} + {mx(t, q, e)} = {s + t + 1} □/{e}', str(p + q - e)],
            [f'{mx(v, y[0], y[1])} + {mx(s, y[2], y[3])} = {v + s + 1} □/{y[3]}', str(up(y) + y[2] - y[3])]]


def sub_mixed():
    w, d, v, e = rng(3, 6), rng(3, 9), rng(2, 5), rng(4, 9)
    n, k, a = rng(1, d - 1), rng(1, w - 1), rng(2, e - 1)
    b = rng(1, a - 1)
    x, y = many(lambda: fam(lambda t, n, d, b: t > n, (2, 4)), 2)
    f = lambda w, x: [f'{mx(w, x[0], x[1])} − {F(x[2], x[3])} = {w} □/{x[3]}', str(up(x) - x[2])]
    return [[f'{mx(w, n, d)} − {k} = □ {F(n, d)}', str(w - k)], [f'{mx(v, a, e)} − {F(b, e)} = {v} □/{e}', str(a - b)], f(rng(1, 4), x), f(rng(1, 4), y)]


def break_whole():
    def s():
        e = rng(4, 9)
        a = rng(1, e - 2)
        return rng(2, 4), a, rng(a + 1, e - 1), e
    w, d = rng(2, 4), rng(3, 9)
    n = rng(1, d - 2)
    p, q = many(s, 2)
    x, y = fam(lambda t, n, d, b: t < n, (2, 4), (2, 3)), rng(2, 4)
    return [[f'{mx(w, n, d)} = {w - 1} □/{d}', str(n + d)]] + [[f'{mx(z[0], z[1], z[3])} − {F(z[2], z[3])} = {z[0] - 1} □/{z[3]}', str(z[1] + z[3] - z[2])] for z in (p, q)] + [
        [f'{mx(y, x[0], x[1])} − {F(x[2], x[3])} = {y - 1} □/{x[3]}', str(up(x) + x[3] - x[2])]]


def sub_two_mixed():
    w, v, d, u, e, k, p = rng(4, 6), rng(1, 3), rng(4, 9), rng(1, 2), rng(3, 9), rng(1, 2), rng(3, 5)
    a = rng(2, d - 1)
    b = rng(1, a - 1)
    g = fam(lambda t, n, d, b: t > n, (2, 4))
    m = rng(1, e - 2)
    n = rng(m + 1, e - 1)
    return [[f'{mx(w, a, d)} − {mx(v, b, d)} = □ {F(a - b, d)}', str(w - v)], [f'{mx(u + 2, g[0], g[1])} − {mx(u, g[2], g[3])} = 2 □/{g[3]}', str(up(g) - g[2])],
            [f'{mx(p, m, e)} = {p - 1} □/{e}', str(m + e)], [f'{mx(p + 1, m, e)} − {mx(k, n, e)} = {p - k} □/{e}', str(m + e - n)]]


def part_of(lo, hi, ds=(3, 6)):
    """n/d of a whole: (n, d, whole)"""
    return until(lambda: (lambda d: (rng(2, d - 1), d, d * rng(lo, hi)))(rng(*ds)), lambda x: gcd(x[0], x[1]) == 1)


def fr_quantity():
    a, b, d = rng(2, 5), rng(3, 9), one(3, 4)
    x, y = many(lambda: part_of(2, 9), 2)
    q = one(21, 22, 12, 23, 31)
    return [[f'{F(1, a)} of {a * b}', str(b)], [f'{F(x[0], x[1])} of {x[2]}', str(x[2] // x[1] * x[0])], [f'{F(1, d)} of {d * q}', str(q)],
            [f'{F(y[0], y[1])} of {y[2]}', str(y[2] // y[1] * y[0])]]


def fr_amount():
    a, b = rng(3, 8), rng(4, 9)
    return [[f'{F(1, a)} of {a * b}', str(b)]] + [[f'{F(n, d)} of {w}', str(w // d * n)] for n, d, w in many(lambda: part_of(5, 12), 3)]


def fr_operator():
    d, p = rng(3, 6), rng(2, 6)
    x, y = many(lambda: part_of(2, 6), 2)
    return [[f'{F(1, d)} of {d * p}', str(p)], [f'{F(1, d)} × {d * p}', str(p)], [f'{F(x[0], x[1])} of {x[2]}', str(x[2] // x[1] * x[0])],
            [f'{F(y[0], y[1])} × {y[2]}', str(y[2] // y[1] * y[0])]]


def find_whole():
    a, b = until(lambda: ((1, rng(3, 8), rng(3, 9)), (1, rng(2, 6), rng(4, 10))), lambda q: q[0] != q[1] and (1, 5, 9) not in q)
    x, y = many(lambda: until(lambda: (lambda d: (rng(2, min(4, d - 1)), d, rng(3, 10)))(rng(3, 8)), lambda x: gcd(x[0], x[1]) == 1 and x != (2, 7, 4)), 2)
    return [big('What is the whole? □', f'{F(n, d)} of the whole is {n * p}', d * p, f'1 part is {p}. The whole has {d} parts.') for n, d, p in (a, b, x, y)]


def cmp_f(a, b, x, y): return sign(F(a, b), F(x, y), a * y, x * b)


def cmp_frac():
    d = rng(5, 10)
    a, b = sm(range(1, d), 2)
    n = rng(1, 4)
    p, q = sm(range(n + 1, 12), 2)
    x, y = many(lambda: fam(lambda t, n, d, b: t != n, top=15), 2)
    return [cmp_f(a, d, b, d), cmp_f(n, p, n, q), cmp_f(*x), cmp_f(y[2], y[3], y[0], y[1])]


def cmp_big():
    d = rng(3, 9)
    a, b = sm(range(d + 1, 2 * d + 2), 2)
    f = until(lambda: (lambda b, k: (rng(b + 1, 2 * b), b, rng(b * k + 1, 2 * b * k), b * k))(rng(2, 5), rng(2, 3)), lambda x: x[3] < 13 and gcd(x[0], x[1]) == 1)
    w, p, q, u = sm(range(1, 5), 2), rng(4, 9), rng(4, 9), rng(1, 4)
    g = fam(lambda t, n, d, b: t != n, (2, 4))
    return [cmp_f(a, d, b, d), sign(mx(w[0], rng(1, p - 1), p), mx(w[1], rng(1, q - 1), q), *w), cmp_f(*f), sign(mx(u, g[0], g[1]), mx(u, g[2], g[3]), g[0] * g[3], g[2] * g[1])]


def order_frac():
    d, j = sm(range(5, 13), 2)
    n = rng(1, 4)
    f = until(lambda: [(rng(1, e - 1), e) for e in one((4, 2, 8), (5, 2, 10), (3, 6, 12), (4, 8, 2), (6, 3, 12))], lambda L: len({x / y for x, y in L}) == 3)
    t = [('Smallest', [(x, d) for x in sm(range(1, d), 3)]), ('Greatest', [(x, j) for x in sm(range(1, j), 3)]),
         ('Greatest', [(n, x) for x in sm(range(n + 1, 13), 3)]), (one('Smallest', 'Greatest'), f)]
    g = {'Smallest': min, 'Greatest': max}
    return [[f'{w}: ' + ', '.join(F(*x) for x in L), F(*g[w](L, key=lambda x: x[0] / x[1]))] for w, L in t]


def wnd(lo, hi, a, b):
    d = rng(lo, hi)
    return rng(a, b), rng(1, d - 1), d


def to_mixed():
    a, b, d, e = wnd(2, 4, 1, 3), wnd(5, 7, 2, 3), wnd(3, 8, 3, 5), wnd(5, 9, 4, 6)
    t = lambda x: F(x[0] * x[2] + x[1], x[2])
    f = lambda x: [f'{t(x)} = {x[0]} □/{x[2]}', str(x[1])]
    return [f(a), [f'{t(b)} = □ {F(b[1], b[2])}', str(b[0])], f(d), f(e)]


def to_improper():
    a, k = rng(2, 6), rng(2, 5)
    return [[f'{a} = □/{k}', str(a * k)]] + [[f'{mx(*x)} = □/{x[2]}', str(x[0] * x[2] + x[1])] for x in (wnd(2, 5, 1, 3), wnd(5, 8, 3, 5), wnd(3, 8, 6, 9))]


def decompose():
    def f():
        d = rng(5, 10)
        s = rng(3, d - 1)
        return s, rng(1, s - 1), d
    x, y = until(lambda: (f(), f()), lambda q: q[0] != q[1] and all((z[0], z[2]) != (4, 6) for z in q))
    d, e, a, b = rng(7, 10), rng(3, 8), rng(1, 3), rng(1, 2)
    s, n = rng(a + b + 1, d - 1), rng(1, e - 1)
    return [[f'{F(x[0], x[2])} = {F(x[1], x[2])} + □/{x[2]}', str(x[0] - x[1])], [f'{F(y[0], y[2])} = □/{y[2]} + {F(y[1], y[2])}', str(y[0] - y[1])],
            [f'{F(s, d)} = {F(a, d)} + □/{d} + {F(b, d)}', str(s - a - b)], [f'{mx(1, n, e)} = □/{e} + {F(n, e)}', str(e)]]


def eq_non():
    f = lambda: until(lambda: (lambda d: (rng(2, d - 1), d, rng(2, 5)))(rng(3, 9)), lambda x: x[2] * x[1] < 50 and gcd(x[0], x[1]) == 1 and x not in ((3, 4, 2), (4, 9, 5)))
    a, b, d, e = many(f, 4)
    return [[f'{F(x[0], x[1])} = □/{x[1] * x[2]}', str(x[0] * x[2])] for x in (a, b)] + [[f'{F(d[0], d[1])} = {d[0] * d[2]}/□', str(d[1] * d[2])],
                                                                                           [f'{F(e[0] * e[2], e[1] * e[2])} = {e[0]}/□', str(e[1])]]


def eq_unit():
    a, b, d, e = many(lambda: until(lambda: (rng(2, 8), rng(2, 6)), lambda x: x != (4, 3) and x[0] * x[1] < 41), 4)
    return [[f'{F(1, x)} = □/{x * k}', str(k)] for x, k in (a, b)] + [[f'{F(1, d[0])} = {d[1]}/□', str(d[0] * d[1])], [f'{F(e[1], e[0] * e[1])} = 1/□', str(e[0])]]


def eq_rec():
    f = lambda: until(lambda: (lambda d: (rng(1, d - 1), d, rng(2, 5)))(rng(2, 6)), lambda x: gcd(x[0], x[1]) == 1 and x != (3, 4, 4))
    a, b, d, e = many(f, 4)
    yn = lambda x, bad: big('Equivalent: yes or no?', f'{F(x[0], x[1])} and {F(x[0] * x[2] + bad, x[1] * x[2])}', 'no' if bad else 'yes', 'Is it the same × on the top and the bottom?')
    k = one(0, 1)
    return [[f'{F(a[0], a[1])} = □/{a[1] * a[2]}', str(a[0] * a[2])], [f'{F(b[0], b[1])} = {b[0] * b[2]}/□', str(b[1] * b[2])], yn(d, k), yn(e, 1 - k)]


def fx_int(unit):
    ex = ((2, 9, 4), (4, 5, 3), (1, 3, 5), (3, 4, 3))
    def f(ok, lo, hi, un=unit): return until(lambda: (lambda d: (1 if un else rng(2, d - 1), d, rng(2, 9 if un else 5)))(rng(lo, hi)), lambda x: gcd(x[0], x[1]) == 1 and x not in ex and ok(x[0] * x[2], x[1]))
    less, more = lambda n, d: n < d, lambda n, d: n > d and n % d
    t = lambda x: f'{x[2]} × {F(x[0], x[1])}' if unit else f'{F(x[0], x[1])} × {x[2]}'
    a, a2 = many(lambda: f(less, 4, 11), 2)
    b, b2 = many(lambda: f(more, 2 if unit else 3, 7), 2)
    m = lambda x: [f'{t(x)} = {x[0] * x[2] // x[1]} □/{x[1]}', str(x[0] * x[2] % x[1])]
    q = lambda x: [f'{t(x)} = □/{x[1]}', str(x[0] * x[2])]
    if unit:
        e = f(more, 3, 8, False)
        return [q(a), q(a2), m(b), m(e)]
    e = f(lambda n, d: n % d == 0, 3, 6)
    return [q(a), q(b2), m(b), [t(e), str(e[0] * e[2] // e[1])]]


def mixed_int():
    f = lambda ok: until(lambda: (lambda d: (rng(1, 3), rng(1, d - 1), d, rng(2, 4)))(rng(3, 9)), lambda x: gcd(x[1], x[2]) == 1 and ok(x[1] * x[3], x[2]) and x != (1, 1, 7, 3))
    a, b, d = many(lambda: f(lambda n, d: n < d), 3)
    e = f(lambda n, d: d < n < 2 * d)
    t = lambda x: f'{mx(x[0], x[1], x[2])} × {x[3]}'
    return [[f'{t(a)} = □ {F(a[1] * a[3], a[2])}', str(a[0] * a[3])]] + [[f'{t(x)} = {x[0] * x[3]} □/{x[2]}', str(x[1] * x[3])] for x in (b, d)] + [
        [f'{t(e)} = {e[0] * e[3] + 1} □/{e[2]}', str(e[1] * e[3] - e[2])]]


def fr_dec():
    a, e = sm([(1, 2), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5)], 2)
    b = one((11, 20), (3, 20), (9, 20), (13, 20), (17, 20), (1, 20), (19, 20))
    d = one((1, 25), (3, 25), (6, 25), (7, 25), (9, 25), (7, 50), (11, 50), (21, 50))
    v = lambda x: x[0] * 100 // x[1]
    return [[f'{F(*a)} = □/100', str(v(a))], [f'{F(*e)} = □', D(v(e), 2)], [f'{F(*b)} = □/100', str(v(b))], [f'{F(*d)} = □', D(v(d), 2)]]


GR = 'Count the columns of 10. Then count the small squares.'
BAR = 'Each part is 1 tenth, 0.1. Count the shaded parts.'


def fr_dec_h():
    a, b, e = sm([x for x in range(11, 98) if x % 10], 3)
    d, w = one(1, 2, 4, 5, 7, 8, 9), rng(1, 3)
    return [pic('What decimal is shaded? □', D0(a, 2), 'grid', [a], GR), [f'{F(b, 100)} = □', D0(b, 2)], [f'{D0(d, 2)} = □/100', str(d)], [f'{mx(w, e, 100)} = □', D0(w * 100 + e, 2)]]


def fr_dec_t():
    a, b, d = sm([1, 2, 4, 5, 6, 7, 8, 9], 3)
    w, e = until(lambda: (rng(1, 4), rng(1, 9)), lambda x: x != (2, 7))
    return [pic('What decimal is shaded? □', D(a, 1), 'bar', [10, a], BAR), [f'{F(b, 10)} = □', D(b, 1)], [f'{D(d, 1)} = □/10', str(d)], [f'{mx(w, e, 10)} = □', D(w * 10 + e, 1)]]


def fdp():
    a, d = rng(11, 98), rng(1, 8)
    b, e = sm([(1, 2), (3, 4), (1, 5), (2, 5), (3, 5), (4, 5), (3, 10), (7, 10)], 2)
    v = lambda x: x[0] * 100 // x[1]
    return [[f'{F(a, 100)} = □%', str(a)], [f'{F(*b)} = □%', str(v(b))], [f'{D(d, 1)} = □%', str(d * 10)], [f'{F(*e)} = □', D(v(e), 2)]]


def halves_quarters():
    A = '4 steps from 0 to 1. Each step is 0.25.'
    at = lambda i, a: pic('What decimal is at the arrow? □', a, 'g4Arrow', [0, 1, 4, i], A)
    sh = lambda d, n, a, h: pic('What decimal is shaded? □', a, 'bar', [d, n], h)
    a, b = sm([['1/2 = □/100', '50'], ['1/4 = □/100', '25'], ['3/4 = □/100', '75']], 2)
    x, y = until(lambda: sm([['0.5 = 1/□', '2'], ['0.75 = 3/□', '4'], at(1, '0.25'), at(2, '0.5'), at(3, '0.75'), sh(4, 3, '0.75', '3 quarters is 75 hundredths.'),
                             sh(4, 1, '0.25', '1 quarter is 25 hundredths.'), sh(2, 1, '0.5', '1 half is 50 hundredths.')], 2), lambda q: q[0][1] != q[1][1])
    return [a, x, b, y]


def plot8():
    n = [0] * 9
    for i in sm(range(1, 9), rng(3, 4)):
        n[i] = rng(1, 3)
    return n


def line_plot():
    a, b, k = many(plot8, 3)
    cut = rng(3, 5)
    k = until(plot8, lambda x: sum(x[cut + 1:]) and x not in (a, b))
    on = [i for i, x in enumerate(b) if x]
    p, q = until(lambda: (rng(5, 8), rng(1, 4)), lambda x: x != (6, 1))
    w = pick([i for i, x in enumerate(a) if x and i < 8])
    return [pic(f'How many X are at {w}/8? □', a[w], 'g4X', [8, a], f'Find {w}/8 on the line. Count the X above it.'),
            pic(f'How many are longer than {cut}/8 inch? □', sum(k[cut + 1:]), 'g4X', [8, k], f'Count every X to the right of {cut}/8.'),
            pic('Longest take away shortest? □/8', on[-1] - on[0], 'g4X', [8, b], 'Find the last X and the first X. Take away.'),
            [f'{F(p, 8)} − {F(q, 8)} = □/8', str(p - q)]]


def tenths_f():
    a, b = sm([1, 2, 3, 4, 5, 6, 8, 9], 2)
    d = one(1, 2, 4, 5, 6, 7)
    x = one(1, 2, 4, 5, 6, 7, 8, 9)
    return [pic('What fraction is shaded? □', F(a, 10), 'bar', [10, a], 'Count the blue parts. There are 10 parts.'),
            pic('What fraction is not shaded? □', F(10 - b, 10), 'bar', [10, b], 'Count the white parts. There are 10 parts.'),
            [f'{F(d, 10)}, {F(d + 1, 10)}, □/10', str(d + 2)], big('What fraction is left? □', f'10 straws. Give away {x}.', F(10 - x, 10), f'{10 - x} of the 10 straws are left.')]


def hund_f():
    a, b = sm([x for x in range(11, 89) if x % 10], 2)
    p, q, d = rng(2, 9), rng(2, 9), rng(1, 9)
    return [pic('What fraction is shaded? □/100', a, 'grid', [a], GR), [f'{F(d, 10)} = □/100', str(d * 10)],
            big('What is the fraction? □/100', [f'{p} tenths and', f'{q} hundredths'], p * 10 + q, '1 tenth is 10 hundredths.'),
            pic('What fraction is not shaded? □/100', 100 - b, 'grid', [b], f'100 take away {b}.')]


def thou_frac():
    f = lambda: until(lambda: sm(range(1, 10), 3), lambda x: x != [2, 4, 3])
    (p, q, r), (x, y, z) = f(), f()
    a, b = rng(2, 9), rng(1, 9)
    return [big('What is the fraction? □/1000', f'{a} thousandths', a, 'Each part is 1 thousandth.'), [f'{F(b, 100)} = □/1000', str(b * 10)],
            [f'{p}{q}{r}/1000 = {F(p, 10)} + □/100 + {F(r, 1000)}', str(q)], [f'{F(x, 10)} + {F(y, 100)} + {F(z, 1000)} = □/1000', f'{x}{y}{z}']]


# ---- decimals
def dsum(a, i, b, j, op='+'):
    """a with i decimal places + or − b with j decimal places"""
    k = max(i, j)
    x, y = a * 10 ** (k - i), b * 10 ** (k - j)
    return [f'{D0(a, i) if i else c(a)} {op} {D0(b, j)}', D(x + y if op == '+' else x - y, k)]


def dec_across():
    a, b = until(lambda: many(lambda: (rng(5, 9), rng(3, 9)), 2), lambda L: all(sum(x) > 10 and x != (8, 5) for x in L) and set(L[0]) != set(L[1]))
    p, q = until(lambda: many(lambda: (rng(11, 16), rng(4, 9)), 2), lambda L: all(0 < x[0] - x[1] < 10 and x != (14, 9) for x in L))
    return [dsum(a[0], 1, a[1], 1), dsum(b[0], 1, b[1], 1), dsum(p[0], 1, p[1], 1, '−'), dsum(q[0], 1, q[1], 1, '−')]


def add_dec_diff():
    f = lambda lo, hi, k: until(lambda: (rng(lo * 10, hi * 10 + 9), rng(110, 590)), lambda x: x[0] % 10 and x[1] % 10 and trades(x[0] * 10, x[1]) == k)
    a, b, d, e = f(1, 4, 0), f(1, 4, 0), f(2, 5, 1), f(11, 14, 0)
    return [dsum(a[0], 1, a[1], 2), dsum(b[1], 2, b[0], 1), dsum(d[0], 1, d[1], 2), dsum(e[0], 1, e[1], 2)]


def add_dec_same():
    f = lambda lo, hi, k: until(lambda: (rng(lo, hi), rng(110, 480)), lambda x: trades(*x) == k and x[0] % 10 and x[1] % 10 and sum(x) % 10)
    return [dsum(x[0], 2, x[1], 2) for x in (f(110, 480, 0), f(110, 480, 1), f(210, 580, 1), f(1110, 1480, 0))]


def sub_dec_diff():
    f = lambda k: until(lambda: (rng(410, 890), rng(11, 38)), lambda x: borrows(x[0], x[1] * 10) == k and x[0] % 10 and x[1] % 10)
    a, b = f(0), f(1)
    d = until(lambda: (rng(41, 89), rng(110, 380)), lambda x: borrows(x[0] * 10, x[1]) == 1 and x[1] % 10 and x != (84, 215))
    return [dsum(a[0], 2, a[1], 1, '−'), dsum(b[0], 2, b[1], 1, '−'), dsum(d[0], 1, d[1], 2, '−'), dsum(10, 0, rng(21, 79) * 10 + 5, 2, '−')]


def sub_dec_same():
    f = lambda k: until(lambda: (rng(410, 890), rng(110, 380)), lambda x: borrows(*x) == k and x[0] % 10 and x[1] % 10 and x != (743, 218) and (x[0] - x[1]) % 10)
    a, d = f(0), f(1)
    b = until(lambda: (rng(41, 89), rng(12, 38)), lambda x: borrows(*x) == 1 and x[0] % 10)
    e = rng(5, 9) * 100, until(lambda: rng(24, 76) * 5, lambda v: v % 100)
    return [dsum(a[0], 2, a[1], 2, '−'), dsum(b[0], 1, b[1], 1, '−'), dsum(d[0], 2, d[1], 2, '−'), dsum(e[0], 2, e[1], 2, '−')]


def ntz(lo, hi): return until(lambda: rng(lo, hi), lambda v: v % 10)


def dec_eff():
    a, b, w, x, y, z = ntz(11, 49), rng(5, 9), rng(2, 6), ntz(111, 290), rng(7, 12), ntz(21, 48)
    n, m = rng(2, 5) * 100 - 1, ntz(12, 38)
    return [[f'{D(a, 1)} + {b}', D(a + b * 10, 1)], [f'{w} + {D(x, 2)}', D(w * 100 + x, 2)], [f'{y} − {D(z, 1)}', D(y * 10 - z, 1)], [f'{D(n, 2)} + {D(m, 1)}', D(n + m * 10, 2)]]


def known():
    (a, b), (d, e) = until(lambda: many(lambda: (rng(2, 7), rng(2, 7)), 2), lambda L: all(sum(x) < 10 for x in L) and set(L[0]) != set(L[1]))
    p, q = until(lambda: (ntz(21, 58), ntz(11, 38)), lambda x: trades(*x) == 0)
    r, s = until(lambda: (ntz(41, 98), ntz(11, 48)), lambda x: x[0] % 10 > x[1] % 10 and x[0] - x[1] > 10)
    return [[f'{a} + {b} = {a + b}, so {D(a, 1)} + {D(b, 1)} = □', D(a + b, 1)], [f'{d} + {e} = {d + e}, so {D(d, 2)} + {D(e, 2)} = □', D(d + e, 2)],
            [f'{D(p, 2)} + {D(q, 2)}', D(p + q, 2)], [f'{D(r, 2)} − {D(s, 2)}', D(r - s, 2)]]


def dec_seq():
    def f(p, lo, hi, ks, ok=lambda s, k: True):
        s, k = until(lambda: (rng(lo, hi), one(*ks)), lambda x: all((x[0] + i * x[1]) % 10 for i in range(4)) and ok(*x))
        return [', '.join(D0(s + i * k, p) for i in range(3)) + ', □', D(s + 3 * k, p)]
    return [f(1, 11, 48, (1, 2, 3), lambda s, k: s % 10 + 3 * k < 10), f(1, 41, 98, (-2, -3, -4, -5)), f(2, 211, 489, (2, 3, 4)), f(1, 11, 38, (3, 4, 6), lambda s, k: s % 10 + 3 * k > 10)]


NM = ['ones', 'tenths', 'hundredths', 'thousandths']


def say_dec(v):
    """a number in place words: write it as a decimal"""
    w = [f'{d} {NM[i][:-1] if d == 1 else NM[i]}' for i, d in enumerate(v) if d]
    rows = w if len(w) < 2 else [', '.join(w[:-1]), 'and ' + w[-1]]
    return big('What is the decimal? □', rows, f'{v[0]}.' + ''.join(map(str, v[1:])), 'One digit in each place. Write 0 in an empty place.')


def dec_two():
    a, b = sm([x for x in range(21, 98) if x % 10 and x != 56], 2)
    p, q = until(lambda: sm(range(1, 10), 2), lambda x: x != [5, 6])
    w, h = until(lambda: sm(range(1, 10), 2), lambda x: x[1] != 7)
    return [pic('What decimal is shaded? □', D0(a, 2), 'grid', [a], GR), say_dec([one(0, rng(1, 6)), p, q]), [f'The {h} in {w}.0{h} is worth □', f'0.0{h}'],
            [f'{D0(b, 2)} = {b // 10} tenths and □ hundredths', str(b % 10)]]


def thou_dec():
    d = lambda: rng(1, 9)
    a, b, y = [d(), d(), d()], one([d(), d(), 0, d()], [d(), 0, d(), d()]), rng(2, 8)
    p, q, r, x, z = d(), d(), d(), d(), d()
    return [[f'{F(a[0], 10)} + {F(a[1], 100)} + {F(a[2], 1000)} = □', '0.' + ''.join(map(str, a))], [f'0.{p}{q}{r} = 0.{p} + 0.0{q} + □', f'0.00{r}'],
            say_dec(b), [f'0.{x}{y}{z} = 0.{x} + 0.0{y - 1} + □', f'0.01{z}']]


def chart(v): return pic('What number is shown? □', f'{v[0]}.' + ''.join(map(str, v[1:])), 'g4Count', [v], 'Count the counters in each place. Write 0 for an empty place.')


def thou_chart():
    d = lambda: rng(1, 8)
    w = until(lambda: one([rng(0, 2), d(), 0, d()], [rng(1, 3), 0, d(), d()]), lambda x: x != [0, 6, 0, 3])
    p, q, r = until(lambda: sm(range(1, 10), 3), lambda x: x != [3, 4, 8])
    n = rng(12, 89)
    return [chart([rng(0, 3), d(), d(), d()]), [f'0.0{n} = □ thousandths', str(n)], chart(w), [f'0.{p}{q}{r} = 0.{p} + 0.0{q} + □', f'0.00{r}']]


def tenths_d():
    a, b, d, e = sm([1, 2, 3, 4, 5, 6, 8, 9], 4)
    return [pic('What decimal is shaded? □', D(a, 1), 'bar', [10, a], BAR), big('What is the decimal? □', f'{b} tenth{"s" if b > 1 else ""}', D(b, 1), 'Tenths go after the point.'),
            [f'{F(d, 10)} = □', D(d, 1)], pic('What decimal is at the arrow? □', D(e, 1), 'g4Arrow', [0, 1, 10, e], 'Each step is 0.1. Count from 0.')]


def count_tenths():
    s = one(7, 17, 18, 27, 28, 37, rng(11, 48))
    L = [D(s + i, 1) for i in range(4)]
    return [f'{L[0]}, {L[1]}, □, {L[3]}', L[2]]


def tenths_chart():
    a, b, d = many(lambda: until(lambda: [rng(1, 6), rng(1, 9)], lambda x: x != [3, 5]), 3)
    return [chart(a), say_dec(b), chart(d), count_tenths()]


def tenths_line():
    q = 'What number is at the arrow? □'
    e, w, i, v, k = rng(1, 9), rng(2, 8), rng(1, 9), rng(0, 3), rng(1, 4)
    return [pic(q, D(e, 1), 'g4Arrow', [0, 1, 10, e], 'Each step is 0.1. Count from 0.'), pic(q, D(w * 10 + i, 1), 'g4Arrow', [w, w + 1, 10, i], f'Each step is 0.1. Count on from {w}.'),
            count_tenths(), pic(q, D(v * 10 + 2 * k, 1), 'g4Arrow', [v, v + 1, 5, k], '5 equal steps in 1 whole. Each step is 0.2.')]


def hund_d():
    a, e = sm([x for x in range(11, 98) if x % 10 and x != 82], 2)
    d = rng(2, 9)
    p, q = until(lambda: sm(range(1, 10), 2), lambda x: x != [3, 6])
    return [big('What is the decimal? □', f'{d} hundredths', D0(d, 2), 'Hundredths: 2 places after the point.'), pic('What decimal is shaded? □', D0(a, 2), 'grid', [a], GR),
            [f'{F(e, 100)} = □', D0(e, 2)], [f'0.{p}{q} = 0.{p} + □', f'0.0{q}']]


def hund_chart():
    b = until(lambda: [rng(1, 5), 0, rng(1, 9)], lambda x: x != [3, 0, 8])
    e = rng(2, 9)
    p, q = until(lambda: sm(range(1, 10), 2), lambda x: x != [7, 4])
    return [chart([rng(1, 5), rng(1, 9), rng(1, 9)]), big('How many hundredths? □', f'{e} tenths', e * 10, '1 tenth is 10 hundredths.'), chart(b), [f'0.{p}{q} = 0.{p} + □', f'0.0{q}']]


def cmp_dec():
    a = until(lambda: sm(range(110, 590), 2), lambda x: x[0] // 100 != x[1] // 100 and x[0] % 10 and x[1] % 10)
    d, w, t, e = rng(1, 6), rng(2, 6), rng(1, 9), one(2, 3, 5, 6, 7, 8, 9)
    p, q = d * 10 + rng(1, 9), d + rng(1, 3)
    x, y = sm(range(1, 10), 2)
    return [sign(D0(a[0], 2), D0(a[1], 2), *a), one(sign(D0(p, 2), f'0.{q}', p, q * 10), sign(f'0.{q}', D0(p, 2), q * 10, p)), sign(f'{w}.{t}{x}', f'{w}.{t}{y}', x, y), sign(f'0.{e}', f'0.{e}0', 1, 1)]


def pick_one(w, L, k, f=D):
    R.shuffle(L)
    return [f'{w}: ' + ', '.join(f(x, k) for x in L), f(max(L) if w == 'Greatest' else min(L), k)]


def order_dec():
    a = until(lambda: sm(range(111, 199), 3), lambda x: all(v % 10 for v in x))
    f = until(lambda: sm(range(11, 99), 3), lambda x: all(v % 10 for v in x))
    p, q = sm(range(1, 9), 2)
    d = rng(2, 8)
    return [pick_one('Smallest', a, 2), pick_one('Greatest', f, 2), pick_one('Smallest', [p * 100 + q * 10, q * 100 + p * 10, p * 100 + p * 10 + q], 2),
            pick_one('Greatest', [d * 10, (d - 1) * 10 + rng(1, 9), d], 2)]


def near3(same): return until(lambda: sm(range(111, 989), 2), lambda x: (x[0] // 100 == x[1] // 100) == (same > 0) and all(v % 10 for v in x))


def cmp_dec3():
    a, d, e, x = near3(1), rng(1, 6), rng(1, 9), rng(2, 8)
    p, q = d + rng(1, 3), d * 10 + rng(1, 9)
    return [sign(D0(a[0], 3), D0(a[1], 3), *a), sign(D(p, 1), D0(q, 2), p * 10, q), sign(f'0.{e}', f'0.{e}00', 1, 1),
            pick_one(one('Smallest', 'Greatest'), [x * 100, x * 100 + rng(1, 9), (x - 1) * 100 + rng(1, 9) * 10], 3)]


def cmp_dec_same():
    a, b, e = near3(0), near3(1), one(2, 3, 5, 6, 7, 8, 9)
    d = until(lambda: sm(range(111, 989), 3), lambda x: all(v % 10 for v in x) and x[0] // 100 == x[1] // 100)
    return [sign(D0(a[0], 3), D0(a[1], 3), *a), sign(D0(b[0], 3), D0(b[1], 3), *b), sign(f'0.{e}', f'0.{e}' + one('0', '00'), 1, 1), pick_one(one('Smallest', 'Greatest'), d, 3, D0)]


def comp_one():
    a = rng(1, 9)
    b, d = sm([x for x in range(11, 98) if x % 10 and x != 58], 2)
    e = until(lambda: ntz(211, 890), lambda x: x != 385)
    return [[f'{D(a, 1)} + □ = 1', D(10 - a, 1)], [f'{b} + □ = 100', str(100 - b)], [f'{D(d, 2)} + □ = 1', D(100 - d, 2)], [f'{D(e, 3)} + □ = 1', D(1000 - e, 3)]]


def dec_missing():
    a, b, d, e = until(lambda: ntz(11, 98), lambda x: x != 77), ntz(11, 98), ntz(112, 890), ntz(112, 890)
    p, q = one(1, 2, 3), one(1, 2)
    return [[f'{D(a, 1)} × □ = {c(a * 10 ** (p - 1))}', c(10 ** p)], [f'{b} ÷ □ = {D(b, q)}', c(10 ** q)], [f'□ ÷ 10 = {D(d, 2)}', D(d, 1)], [f'□ ÷ 100 = {D(e, 3)}', D(e, 1)]]


def rd_dec(n, k, p, w):
    """n has k decimal places. Round it to p places."""
    m = (n + 5 * 10 ** (k - p - 1)) // 10 ** (k - p)
    return [f'Round {D0(n, k)} to {w}', D0(m, p) if p else c(m)]


def rnd_tenth():
    f = lambda lo, hi, ds: until(lambda: rng(lo, hi), lambda x: x % 10 in ds and x // 10 % 10 not in (0, 9))
    return [rd_dec(x, 2, 1, '1 decimal place') for x in (f(111, 989, (1, 2, 3)), f(111, 989, (6, 7, 8, 9)), f(111, 989, (5,)), f(1011, 2989, (1, 2, 4, 6, 8)))]


def rnd_whole():
    f = lambda ds: until(lambda: rng(11, 98), lambda x: x % 10 in ds)
    w = 'the nearest whole number'
    return [rd_dec(x, 1, 0, w) for x in (f((1, 2, 3)), f((6, 7, 8, 9)), f((5, 5, 4)))] + [rd_dec(ntz(111, 989), 2, 0, w)]


def pct_dec():
    a, d = one(1, 2, 3, 4, 5, 7, 8, 9), one(1, 2, 3, 4, 6, 8, 9)
    b, x, y = sm([v for v in range(11, 98) if v % 10], 3)
    return [[f'{D(a, 1)} = □%', str(a * 10)], [f'{D(b, 2)} = □%', str(b)], [f'{d}% = □', D0(d, 2)], sign(D0(x, 2), f'{y}%', x, y)]


def pct_frac():
    a, e = sm([v for v in range(11, 98) if v != 67], 2)
    b, d = one(1, 2, 4, 5, 6, 7, 8, 9), one((1, 5), (2, 5), (3, 5), (4, 5), (1, 2), (1, 4), (3, 4))
    return [[f'{a}% = □/100', str(a)], [f'{F(b, 10)} = □%', str(b * 10)], [f'{F(e, 100)} = □%', str(e)], [f'{F(*d)} = □%', str(d[0] * 100 // d[1])]]


def pct_under():
    a, b = sm([x for x in range(12, 97) if x != 24], 2)
    d, e = one(1, 2, 4, 5, 6, 7, 8, 9), rng(11, 89)
    return [pic('What percent is shaded? □%', a, 'grid', [a], GR), pic('What percent is shaded? □%', d * 10, 'bar', [10, d], 'Each part is 10%.'),
            pic('What percent is not shaded? □%', 100 - b, 'grid', [b], f'100 take away {b}.'), [f'100% − {e}% = □%', str(100 - e)]]


def money():
    r, s = one([5, 1, 1], [1, 1, 1], [10, 5], [10, 1, 1], [5, 1], [5, 5, 1], [10, 1]), one([25, 10, 10], [50, 25], [50, 10], [25, 10], [50, 25, 10], [50, 10, 10], [25, 25, 10])
    a, b = until(lambda: (rng(1, 9), rng(1, 9) * 10 + one(0, 5)), lambda x: x != (6, 30))
    d, e = until(lambda: (rng(1, 9), rng(1, 9)), lambda x: x != (9, 4))
    f = rng(11, 98)
    return [[f'QR {a} and {b} dh = QR □', D0(a * 100 + b, 2)], ['How much money? QR □', D0(sum(r) * 100 + sum(s), 2), {'g': {'k': 'money', 'v': r, 'c': s}}],
            [f'QR {d} and {e} dh = QR □', D0(d * 100 + e, 2)], [f'{f} dh = QR □', D0(f, 2)]]


# ---- negative numbers
def seq(s, k, n, h):
    L = [s + i * k for i in range(n)]
    return [', '.join('□' if i == h else neg(x) for i, x in enumerate(L)), neg(L[h])]


def zero_ones():
    a, b = rng(1, 2), rng(2, 5)
    t, d = until(lambda: (rng(1, 5), rng(3, 9)), lambda x: x[1] > x[0])
    return [seq(a, -1, 5, rng(a + 1, 4)), seq(-b - 1, 1, 4, rng(1, 2)), seq(-3 + rng(0, 1), 1, 5, one(3, 4)),
            big('What is the temperature now? □ °C', [f'It is {t} °C.', f'It gets {d} degrees colder.'], neg(t - d), f'Count back {d} from {t}.')]


def zero_mult():
    a, k, b, m, e = rng(1, 2), one(2, 3, 5, 10), rng(2, 4), one(2, 3, 5), rng(5, 9)
    s, j = one((2, 5), (1, 3), (3, 5), (1, 2), (3, 4), (2, 3), (1, 5))
    q = one(2, 3, 5, 10)
    return [seq(a * k, -k, 5, one(3, 4)), seq(-b * m, m, 4, 3), seq(s + j, -j, 4, 3), seq(-e * q, -q, 4, 3)]


def neg_cmp():
    a, b = sm(range(-9, 0), 2)
    p = [-rng(2, 9), rng(1, 6)]
    L, M = sm(range(-9, 0), 2) + [0, rng(1, 6)], sm(range(-10, 0), 3)
    R.shuffle(p), R.shuffle(L)
    f = lambda w, L, g: [f'{w}: ' + ', '.join(map(neg, L)), neg(g(L))]
    return [sign(neg(p[0]), neg(p[1]), *p), sign(neg(a), neg(b), a, b), f('Smallest', L, min), f('Greatest', M, max)]


def neg_diff():
    a, b = until(lambda: ((rng(1, 4), rng(1, 3)), (rng(2, 9), rng(2, 9))), lambda L: L[0] != L[1] and L[1] != (5, 4))
    d, e = rng(11, 18), rng(2, 9)
    x, y = until(lambda: sorted(sm(range(2, 13), 2)), lambda v: v != [7, 11])
    t = lambda p, q: [f'Difference between {neg(p)} and {neg(q)}', str(abs(p - q))]
    return [t(a[0], -a[1]), t(b[0], -b[1]), big('How many degrees warmer is Doha? □', [f'Doha: {d} °C', f'Moscow: −{e} °C'], d + e, 'Jump to 0. Then jump on.'), t(-y, -x)]


def negatives():
    s, h = one(2, 5), rng(1, 3)
    a, b = until(lambda: sm(range(1, 10), 2), lambda x: set(x) != {1, 6})
    v, w = rng(-4, -1), rng(-9, -3)
    L = [neg((i - 4) * s) for i in range(5)]
    return [pic('What is the temperature? □ °C', neg(v), 'g4Therm', [-6, 6, 2, v], 'Count down from 0.'), seq(rng(1, 2), -1, 5, rng(3, 4)),
            big('Which is colder? □ °C', f'−{a} °C or −{b} °C', neg(-max(a, b)), 'Colder is further below 0.'),
            one(pic('What is the temperature? □ °C', neg(w), 'g4Therm', [-10, 4, 2, w], 'Count down from 0.'), [', '.join('□' if i == h else x for i, x in enumerate(L)), L[h]])]


# ---- measures
def conv(*L):
    """each: (n, big unit, small unit, how many small in 1 big, 1 = from small to big)"""
    return [[f'{c(n * f)} {b} = □ {a}', c(n)] if back else [f'{c(n)} {a} = □ {b}', c(n * f)] for n, a, b, f, back in L]


def both(n, a, x, b, f): return [f'{n} {a} {x} {b} = □ {b}', c(n * f + x)]


def length():
    n, h, m = rng(3, 9), one(*range(11, 16), *range(17, 48)), rng(3, 9)
    return conv((rng(4, 12), 'cm', 'mm', 10, 0), (n, 'm', 'cm', 100, 0), (rng(2, 9), 'm', 'mm', 1000, 1)) + [
        one(both(rng(3, 9), 'cm', rng(2, 9), 'mm', 10), [f'{h}.5 m = □ cm', c(h * 100 + 50)], [f'{m * 100 + 50} cm = {m} m □ cm', '50'])]


def kg_km():
    a, b = sm([2, 3, 4, 6, 7, 8, 9], 2)
    p, q = one(('kg', 'g'), ('km', 'm')), one(('kg', 'g'), ('km', 'm'))
    return conv((a, 'kg', 'g', 1000, 0), (b, 'km', 'm', 1000, 0), (rng(4, 12), *p, 1000, 1)) + [both(rng(1, 4), q[0], rng(1, 9) * 100, q[1], 1000)]


def mm_ml():
    a, b = sm([2, 3, 4, 5, 6, 7, 8, 9], 2)
    h = rng(11, 38)
    return conv((a, 'L', 'mL', 1000, 0), (b, 'm', 'mm', 1000, 0), (rng(3, 12), 'L', 'mL', 1000, 1)) + [one(both(rng(1, 4), 'L', rng(1, 9) * 100, 'mL', 1000), [f'{h},500 mm = □ m', f'{h}.5'])]


def time_units():
    a = one((rng(2, 6), 'minutes', 'seconds', 60, 0), (rng(2, 6), 'hours', 'minutes', 60, 0))
    b = one((rng(3, 9), 'weeks', 'days', 7, 0), (rng(2, 4), 'years', 'months', 12, 0), (rng(2, 3), 'days', 'hours', 24, 0))
    d = one((rng(3, 8), 'weeks', 'days', 7, 1), (rng(2, 6), 'hours', 'minutes', 60, 1), (rng(2, 5), 'years', 'months', 12, 1))
    w, r = until(lambda: (rng(3, 8), rng(2, 6)), lambda x: x != (6, 3))
    return conv(b, a, d) + [[f'{w * 7 + r} days = {w} weeks and □ days', str(r)]]


def customary_cap():
    x = one((rng(2, 5), 'gallons', 'quarts', 4, 1), (rng(2, 7), 'quarts', 'pints', 2, 1), (rng(2, 7), 'pints', 'cups', 2, 1))
    return conv((rng(2, 9), 'pints', 'cups', 2, 0), (one(2, 3, 4, 5, 7, 8, 9), 'quarts', 'pints', 2, 0), (rng(4, 9), 'gallons', 'quarts', 4, 0), x)


def customary_len():
    k = rng(2, 4)
    n = 12 * k + one(-3, -2, 2, 3, 4)
    return conv((rng(2, 9), 'yards', 'feet', 3, 0), (one(2, 3, 4, 6), 'feet', 'inches', 12, 0), (one(2, 4, 5), 'pounds', 'ounces', 16, 0)) + [sign(f'{k} feet', f'{n} inches', 12 * k, n)]


def about(n, a, b, f, u):
    return big(f'About how many {b}? □', [f'1 {u} ≈ {D(f, 1)} {b}', f'{n} {a} ≈ ? {b}'], D(f * n, 1), f'Multiply {n} × {D(f, 1)}.')


def metric_customary():
    a, b = sm([2, 4, 6, 10, 12], 2)
    x = one(2, 3, 4, 5)
    return [about(a, 'inches', 'cm', 25, 'inch'), about(one(3, 4, 5, 10), 'kg', 'lb', 22, 'kg'), about(one(2, 3, 5, 10), 'miles', 'km', 16, 'mile'),
            one(big('How many inches? □', ['1 foot = 12 inches', f'{x} feet = ? inches'], 12 * x, f'Multiply {x} × 12.'),
                big('About how many inches? □', ['1 inch ≈ 2.5 cm', f'{b * 5 // 2} cm ≈ ? inches'], b, 'Go the other way. How many 2.5s?'))]


def words_measure():
    a, b, x, q = one(1, 2, 3, 5, 7, 8, 9) * 100, rng(2, 3), rng(1, 9) * 50, until(lambda: rng(5, 39) * 25, lambda v: v % 100)
    m, k, d = one(15, 20, 30, 45), rng(3, 6), rng(11, 48) * 10
    return [[f'1 L − {a} mL = □ mL', str(1000 - a)], [f'{b} kg − {x} g = □ g', c(b * 1000 - x)], [f'QR 10 − QR {D0(q, 2)} = QR □', D0(1000 - q, 2)],
            one([f'{m} minutes × {k} = □ minutes', str(m * k)], [f'{d} m + {d} m = □ m', c(2 * d)])]


UNIT = [('the mass of a car', 'g, kg or t', 't'), ('the mass of an apple', 'g, kg or t', 'g'), ('the mass of a bag of rice', 'mL, kg or km', 'kg'), ('the mass of a pencil', 'g, kg or t', 'g'),
        ('the length of a pencil', 'cm, m or km', 'cm'), ('the length of a road', 'mm, cm or km', 'km'), ('the height of a tree', 'mm, m or km', 'm'), ('the length of an ant', 'mm, m or km', 'mm'),
        ('water in a bathtub', 'mL, L or g', 'L'), ('medicine on a spoon', 'mL, L or m', 'mL'), ('the mass of a chair', 'g, kg or t', 'kg'), ('the length of a bus', 'mm, m or km', 'm')]
KIND = [('km', 'length'), ('mL', 'capacity'), ('kg', 'mass'), ('mm', 'length'), ('g', 'mass'), ('L', 'capacity'), ('t', 'mass'), ('cm', 'length')]
ESTM = [('the height of a door', '2 cm, 2 m or 2 km', '2 m'), ('the mass of a banana', '120 g, 120 kg or 120 t', '120 g'), ('water in a glass', '200 mL, 20 L or 200 L', '200 mL'),
        ('the length of a pen', '15 mm, 15 cm or 15 m', '15 cm'), ('the mass of a cat', '4 g, 4 kg or 4 t', '4 kg')]


def best_unit():
    a, b = sm(UNIT, 2)
    k, e = pick(KIND), pick(ESTM)
    f = lambda x: big(f'Best unit: {x[1]}?', x[0], x[2], 'Think: is it small or big?')
    return [big('Length, mass or capacity?', f'We measure it in {k[0]}.', k[1], 'Length: how long. Mass: how heavy. Capacity: how much it holds.'), f(a), f(b), big(f'Best estimate: {e[1]}?', e[0], e[2], 'Think of the real thing.')]


def hm(t): return f'{t // 60:02d}:{t % 60:02d}'


def durations():
    h = rng(7, 10) * 60
    a, b, x, d, e = h + rng(46, 57), h + rng(3, 15), rng(12, 35), h + 60 + rng(48, 58), rng(12, 30)
    g, m = rng(7, 9) * 60 + rng(50, 57), rng(5, 20)
    end = (g // 60 + 2) * 60 + m
    f = lambda s, t: [f'{hm(s)} to {hm(t)} is □ minutes', str(t - s)]
    return [f(a, h + 60), f(b, b + x), f(d, h + 120 + e), [f'{hm(g)} to {hm(end)} is 1 hour □ minutes', str(end - g - 60)]]


def timetable():
    P = ['Station', 'School', 'Pool', 'Library']
    s = rng(8, 10) * 60 + rng(1, 5) * 5
    g = [0, rng(6, 9), rng(20, 33), rng(41, 53)]
    r = [['Place', 'Bus A', 'Bus B']] + [[P[i]] + [hm(s + 60 * j + g[i]) for j in range(2)] for i in range(4)]
    (j, i), (k, u) = many(lambda: (rng(1, 2), rng(2, 4)), 2)
    p = rng(2, 4)
    now = s + 60 + g[p - 1] - rng(5, 25)
    t = lambda q, a, h: pic(q, a, 'g4Tab', [r], h)
    H = 'Find the bus at the top. Find the place on the left.'
    return [t(f'Bus {"ABC"[j - 1]}: when is it at the {r[i][0]}? □', r[i][j], H), t(f'Bus {"ABC"[k - 1]}: when is it at the {r[u][0]}? □', r[u][k], H),
            t(f'It is {hm(now)}. Next bus at the {r[p][0]}? □', r[p][2], 'Look across the row. Find the first time after now.'),
            t(f'School to Pool: how long? □ min', g[2] - g[1], 'Count from the first time to the second time.')]


# ---- area, perimeter, volume
def rect_pic(q, a, w, h, u, how): return pic(q, a, 'g4Rect', [w, h, u], how)


def area_rect():
    r, k = rng(3, 5), rng(6, 9)
    a, b = many(lambda: until(lambda: (rng(5, 9), rng(3, 8)), lambda x: x[0] > x[1] and x != (7, 6)), 2)
    d = rng(11, 12), rng(3, 5)
    return [pic('What is the area? □ square cm', r * k, 'dots', [r, k, '#8FC3F2', 1], f'{r} rows of {k} squares.')] + [
        rect_pic(f'What is the area? □ square {u}', x[0] * x[1], x[0], x[1], u, 'Area of a rectangle: length × width.') for x, u in ((a, 'cm'), (b, 'm'), (d, 'cm'))]


def ell(): return until(lambda: (rng(6, 9), rng(5, 8), rng(2, 4), rng(2, 4)), lambda x: x[1] - x[3] > 2 and x[0] >= x[1] and x[0] - x[2] >= 3)


def area_compound():
    a, b, d = many(ell, 3)
    w, h, p, q = rng(7, 9), rng(5, 7), rng(2, 4), rng(2, 3)
    e = lambda t, z, x, o, how: pic(t, z, 'g4Ell', [*x, 'cm', None, {'ab': o}], how)
    all_ = lambda x: x[2] * x[1] + (x[0] - x[2]) * x[3]
    return [e('What is the area of part A? □ cm²', a[2] * a[1], a, 1, f'Part A is {a[2]} by {a[1]}.'), e('What is the area of the whole shape? □ cm²', all_(b), b, 2, 'Add part A and part B.'),
            e('What is the area of the whole shape? □ cm²', all_(d), d, 1, 'Find part A. Find part B. Add.'),
            big('What area is left? □ m²', [f'Rectangle: {w} m by {h} m', f'Cut out: {p} m by {q} m'], w * h - p * q, f'{w * h} take away {p * q}.')]


def per_rect():
    a, b = many(lambda: until(lambda: (rng(5, 10), rng(2, 6)), lambda x: x[0] > x[1] and x != (7, 4)), 2)
    s, k = one(3, 4, 5, 6, 8, 10), one(3, 4, 5, 6, 7, 10, 11, 12)
    A = 'Add all 4 sides.'
    return [rect_pic('What is the perimeter? □ cm', 2 * sum(a), *a, 'cm', A), rect_pic('It is a square. What is the perimeter? □ m', 4 * s, s, s, 'm', '4 equal sides: multiply by 4.'),
            rect_pic('What is the perimeter? □ m', 2 * sum(b), *b, 'm', A), big('How long is 1 side? □ cm', ['A square', f'perimeter {4 * k} cm'], k, '4 equal sides: divide by 4.')]


POLY = [(3, 'triangle'), (5, 'pentagon'), (6, 'hexagon'), (8, 'octagon')]


def per_poly():
    x, y = until(lambda: [(*pick(POLY), rng(3, 9)) for _ in range(2)], lambda q: q[0][0] != q[1][0] and (5, 'pentagon', 5) not in q)
    p = until(lambda: sorted(rng(4, 9) for _ in range(3)), lambda q: q[0] + q[1] > q[2] and len(set(q)) == 3)
    (n, w), s = pick(POLY), rng(4, 12)
    t = lambda x: pic(f'Each side is {x[2]} cm. Perimeter? □ cm', x[0] * x[2], 'g4Shape', [x[1]], f'{x[0]} equal sides: {x[0]} × {x[2]}.')
    return [big('What is the perimeter? □ cm', ['Triangle with sides', f'{p[0]} cm, {p[1]} cm, {p[2]} cm'], sum(p), 'Add all the sides.'), t(x), t(y),
            big('How long is 1 side? □ cm', ['Equilateral triangle' if w == 'triangle' else f'Regular {w}', f'perimeter {n * s} cm'], s, f'{n} equal sides: divide by {n}.')]


def side_a(x): return pic('How long is side a? □ cm', x[0] - x[2], 'g4Ell', [*x, 'cm', [x[2], None, 'a', None, x[0], None]], 'Take the short part from the long side.')
def side_b(x): return pic('How long is side b? □ cm', x[1] - x[3], 'g4Ell', [*x, 'cm', [None, 'b', None, x[3], None, x[1]]], 'Take the short part from the long side.')


def per_ell():
    a, b, d, e = many(ell, 4)
    return [side_a(a), side_b(b)] + [pic('What is the perimeter? □ cm', 2 * (v[0] + v[1]), 'g4Ell', [*v, 'cm'], 'Add all 6 sides.') for v in (d, e)]


V = '1 cube = 1 cm³. The volume? □ cm³'
LY = 'Cubes in 1 layer × layers.'


def tower(): return until(lambda: tuple(rng(1, 3) for _ in range(rng(3, 4))), lambda x: len(set(x)) > 1 and sum(x) not in (4, 10))
def count_cubes(h): return pic(V, sum(h), 'g4Cube1', [[list(h)]], 'Each cube is 1 cm³. Count the cubes.')
def box(w, d, h): return pic(V, w * d * h, 'g4Cube1', [[[h] * w for _ in range(d)]], f'1 layer has {w * d} cubes. Count the layers.')


def cubes_cm():
    a, b = many(tower, 2)
    return [count_cubes(a), count_cubes(b), box(rng(3, 5), 2, 1), box(rng(2, 4), 2, rng(2, 3))]


def cmp_volume():
    p, q, r = until(lambda: many(tower, 3), lambda L: sum(L[1]) != sum(L[2]))
    s = until(lambda: many(tower, 2), lambda L: L != [q, r])
    n, k = one(5, 6, 8, 9, 10), rng(2, 5)
    m = 'Count the cubes in A. Count the cubes in B.'
    two = lambda t, a, x: pic(t, a, 'g4Cube2', [[list(x[0])], [list(x[1])]], m)
    return [count_cubes(p), two('Greater volume: A or B?', 'A' if sum(q) > sum(r) else 'B', (q, r)),
            two('A: smaller, bigger or equal?', (lambda a, b: 'smaller' if a < b else 'bigger' if a > b else 'equal')(*map(sum, s)), s),
            big(V, [f'1 layer: {n} cubes', f'{k} layers'], n * k, LY)]


def est_volume():
    a, b, e = many(lambda: until(lambda: (rng(6, 12), rng(3, 8)), lambda x: x != (6, 4)), 3)
    g = lambda x: big('1 cube = 1 cm³. About what volume? □ cm³', [f'1 layer: about {x[0]} cubes', f'about {x[1]} layers'], x[0] * x[1], LY)
    return [box(rng(3, 5), 2, rng(2, 3)), g(a), g(b), g(e)]


def est_area():
    ar = lambda x: sum(x[0] + i * x[2] for i in range(x[1])) + x[1] * x[2] // 2
    a, b, d = many(lambda: until(lambda: (rng(2, 5), rng(1, 4), rng(1, 2)), lambda x: x[1] * x[2] % 2 == 0 and ar(x) != 11 and x[0] + x[1] * x[2] < 10), 3)
    w, h = rng(4, 12), one(4, 6, 8, 10)
    t = lambda x: pic('1 square = 1 cm². The area? □ cm²', ar(x), 'g4Half', list(x), 'Count the whole squares. 2 halves make 1 whole.')
    return [t(a), t(b), big('1 square = 1 cm². The area? □ cm²', [f'{w} whole squares', f'{h} half squares'], w + h // 2, f'{h} halves make {h // 2} wholes.'), t(d)]


def est_capacity():
    a, d = sm([100, 150, 200, 250, 300, 400], 2)
    b, e = one(50, 100, 200, 250, 500), one(1000, 2000, 300)
    t = lambda q, w, m: pic(f'{w} full. How much when full? □ mL', c(q * m), 'g4Glass', [q, f'{c(m)} mL'], f'{q} equal parts: {q} × {c(m)}.')
    s = lambda q, w, m: big('What is the capacity? □ mL', [f'{w} full', f'{c(m)} mL inside'], c(q * m), f'{q} equal parts: {q} × {c(m)}.')
    return [t(2, 'Half', a), t(4, 'A quarter', b), s(2, 'Half', d), s(4, 'A quarter', e)]


def grow_():
    a, b = sm([('col', k) for k in (2, 3, 4)] + [('row', k) for k in (1, 2, 3)] + [('corner', 1), ('plus', 1)], 2)
    f = lambda k, m, i: {'col': i * m, 'row': i + m, 'corner': 2 * i + 1, 'plus': 4 * i + 1}[k]
    s, d = until(lambda: (rng(2, 7), rng(2, 6)), lambda x: x != (2, 3))
    p, q = until(lambda: (rng(2, 6), rng(2, 5)), lambda x: x != (2, 3))
    t = lambda k, m: pic('How many squares in step 4? □', f(k, m, 4), 'g4Grow', [k, m, 3], f'Each step adds {f(k, m, 2) - f(k, m, 1)}.')
    return [t(*a), big('How many squares in step 4? □', ['Steps 1, 2 and 3:', f'{s}, {s + d}, {s + 2 * d} squares'], s + 3 * d, f'Each step adds {d}.'), t(*b),
            big('How many squares in step 5? □', [f'Step 1: {p} squares', f'Each step: {q} more'], p + 4 * q, f'Add {q} four times.')]


# ---- angles
def fan(q, a, v, w, how, whole=None): return pic(q, a, 'g4Fan', [v, w] + ([whole] if whole else []), how)


def ang_add():
    a, b = until(lambda: many(lambda: (rng(5, 14) * 5, rng(5, 14) * 5), 2), lambda L: all(sum(x) < 150 and x[0] != x[1] and x != (45, 25) for x in L))
    p, s = sm([25, 35, 40, 45, 50, 55, 65], 2)
    q, t = until(lambda: (rng(6, 18) * 5, rng(20, 32) * 5), lambda x: x[1] - x[0] > 29 and x[1] - x[0] != 90)
    d = lambda n: f'{n}°'
    m = 'Take the part you know from the whole angle.'
    return [fan('How big is the whole angle? □°', sum(a), a, [d(a[0]), d(a[1])], 'Add the two parts.', '?'), fan('How big is the missing angle? □°', 90 - p, [p, 90 - p], [d(p), '?'], m, '90°'),
            fan('How big is the missing angle? □°', t - q, [q, t - q], [d(q), '?'], m, d(t)), [f'90° − {s}° = □°', str(90 - s)]]


def straight():
    a, b = sm([x for x in range(40, 145, 5) if x not in (65, 90)], 2)
    d = until(lambda: rng(28, 62), lambda x: x not in (42, 45, 48))
    e = until(lambda: rng(31, 149), lambda x: x % 5)
    m = 'A straight line is 180°.'
    return [[f'180° − {a}° = □°', str(180 - a)], fan('How big is angle a? □°', 180 - b, [b, 180 - b], [f'{b}°', 'a'], m), fan('How big is angle a? □°', 90 - d, [90, d, 90 - d], ['', f'{d}°', 'a'], m + ' The square corner is 90°.'),
            fan('How big is angle a? □°', 180 - e, [180 - e, e], ['a', f'{e}°'], m)]


def around():
    a, b = sm([x for x in range(60, 165, 5) if x != 90], 2)
    p, q = until(lambda: (rng(16, 30) * 5, rng(16, 30) * 5), lambda x: 60 < 360 - sum(x) < 200 and sum(x) != 270 and x[0] != x[1] and x != (115, 95))
    x, y = until(lambda: (rng(10, 28) * 5, rng(16, 28) * 5), lambda x: 60 < 270 - sum(x) and sum(x) != 180 and x[0] != x[1])
    m = 'All the way around is 360°.'
    return [[f'360° − {a}° = □°', str(360 - a)], fan('How big is angle x? □°', 360 - b, [b, 360 - b], [f'{b}°', 'x'], m), fan('How big is angle x? □°', 360 - p - q, [p, q, 360 - p - q], [f'{p}°', f'{q}°', 'x'], m),
            fan('How big is angle x? □°', 270 - x - y, [90, x, y, 270 - x - y], ['', f'{x}°', f'{y}°', 'x'], m + ' The square corner is 90°.')]


def angle_name(d): return 'right' if d == 90 else 'acute' if d < 90 else 'obtuse' if d < 180 else 'reflex'


HN = 'Compare it with a right angle: 90°.'


def ang_pic(d, q): return pic(q, angle_name(d), 'g4Ang', [d, rng(0, 11) * 15], HN)


def classify():
    a, b = sm([rng(4, 13) * 5, 90, rng(21, 32) * 5, rng(42, 62) * 5], 2)
    x, y = sm([rng(12, 88), rng(92, 178), rng(185, 340)], 2)
    q = 'Acute, right, obtuse or reflex?'
    t = lambda n: big(q, f'{n}°', angle_name(n), 'Acute: less than 90°. Obtuse: 90° to 180°. Reflex: more than 180°.')
    return [ang_pic(a, q), t(x), ang_pic(b, q), t(y)]


def identify():
    p = [rng(5, 13) * 5, 90, rng(21, 31) * 5, one(rng(5, 13) * 5, rng(21, 31) * 5)]
    R.shuffle(p)
    return [ang_pic(x, 'Acute, right or obtuse?') for x in p]


def estimate_ang():
    O = {20: (70, 110), 45: (90, 150), 70: (20, 120), 100: (10, 170), 120: (60, 170), 135: (45, 90), 160: (50, 90), 30: (90, 120), 60: (10, 130), 150: (30, 90)}

    def f(d):
        L = sorted((d, *O[d]))
        return pic(f'How big: {L[0]}°, {L[1]}° or {L[2]}°?', f'{d}°', 'g4Ang', [d, one(0, 0, 30, 90), {'plain': 1}], 'Is it more or less than 90°?')
    return [f(x) for x in sm(O, 4)]


PH = 'Find the 0 on the line. Count up from 0 on that scale.'


def measure_ang():
    a, b, d = sm([20, 30, 40, 50, 60, 80, 100, 110, 120, 130, 140, 150], 3)
    e = one(25, 35, 65, 75, 115, 125, 135, 145)
    t = lambda d, l=0: pic('How big is the angle? □°', d, 'g4Prot', [d, l], PH)
    return [t(a), t(b), t(d, 1), t(e)]


def draw_ang():
    p, q = sm([30, 40, 50, 60, 120, 130, 140, 150, 20, 160], 2)
    x, y = sm([25, 35, 48, 65, 80, 95, 100, 125, 145, 155], 2)

    def f(d):
        w = one('A', 'B')
        m = sorted([[d, w], [180 - d, 'B' if w == 'A' else 'A']], key=lambda z: z[1])
        return pic(f'Which mark is {d}°: A or B?', w, 'g4Prot', [d, 0, m], PH)
    t = lambda d: big('Acute or obtuse?', f'You draw a {d}° angle.', angle_name(d), HN)
    return [t(x), f(p), t(y), f(q)]


CP = 'north east south west'.split()


def degrees():
    a = one(('quarter', 90), ('half', 180), ('full', 360))
    h, k = many(lambda: until(lambda: (rng(1, 12), one(3, 6, 9)), lambda x: x != (12, 6)), 2)
    d, n = pick(CP), one(90, 180, 270)
    t = lambda x: pic(f'Degrees from {x[0]} to {(x[0] + x[1] - 1) % 12 + 1}? □°', x[1] * 30, 'g4TurnPic', [x[0] * 30, x[1] * 30, 1, 'clock'], 'A quarter turn is 90°.')
    return [[f'A {a[0]} turn = □°', str(a[1])], t(h), t(k), big('Which way do you face now?', [f'You face {d}.', f'Turn {n}° clockwise.'], CP[(CP.index(d) + n // 90) % 4], 'A quarter turn is 90°. North, east, south, west.')]


TW = {90: 'quarter', 180: 'half', 270: 'three-quarter'}


def turns():
    a, b = until(lambda: many(lambda: (one(0, 90, 180, 270), one(90, 180, 270), one(0, 1)), 2), lambda L: (0, 90, 0) not in L and L[0][1] != L[1][1])
    x = until(lambda: (one(0, 90, 180, 270), one(90, 270), one(0, 1)), lambda q: q != (0, 90, 0))
    d, n = until(lambda: (pick(CP), one(90, 180)), lambda q: q != ('north', 180))
    t = lambda q: pic('Quarter, half or three-quarter?', TW[q[1]], 'g4TurnPic', list(q), 'Follow the arrow. Count the quarter turns.')
    return [t(a), t(b), pic('Clockwise or counterclockwise?', 'clockwise' if x[2] else 'counterclockwise', 'g4TurnPic', list(x), 'Clockwise: the way a clock goes.'),
            big('Which way do you face now?', [f'You face {d}.', 'Quarter turn clockwise.' if n == 90 else 'Make a half turn.'], CP[(CP.index(d) + n // 90) % 4], 'North, east, south, west goes clockwise.')]


def shape_ang():
    a, b = sm([x for x in range(22, 69) if x not in (28, 45)], 2)
    s = one(3, 4, 5, 6, 7, 8, 10, 11, 12)
    x = until(ell, lambda v: v[:2] != (9, 6))
    return [[f'90° − {a}° = □°', str(90 - a)], fan('How big is angle a? □°', 90 - b, [b, 90 - b], [f'{b}°', 'a'], 'The corner is 90°. Take away the part you know.', '90°'),
            big('How long is 1 side? □ cm', ['A square', f'perimeter {4 * s} cm'], s, '4 equal sides: divide by 4.'), one(side_a, side_b)(x)]


# ---- shapes
SOL = {'cube': (6, 12, 8), 'square-based pyramid': (5, 8, 5)}


def solids():
    a, b = sm(['cone', 'cylinder', 'sphere', 'cube', 'triangular prism', 'square-based pyramid'], 2)
    (s, i), (t, j) = many(lambda: (pick(SOL), rng(0, 2)), 2)
    W = [('faces', 'Faces are the flat sides. Count the hidden ones too.'), ('edges', 'Edges are the lines. Count the dashed lines too.'), ('vertices', 'Vertices are the corners. Count the hidden ones too.')]
    q = lambda s, i: pic(f'How many {W[i][0]}? □', SOL[s][i], 'g4Solid', [s], W[i][1])
    n = lambda s: pic('What is this shape called?', s, 'g4Solid', [s], 'Look at the faces.')
    return [n(a), q(s, i), n(b), q(t, j)]


NS = {'square': 4, 'triangle': 3, 'hexagon': 6, 'pentagon': 5, 'isosceles': 1, 'rhombus': 2, 'kite': 1, 'arrow': 1}
YES = {'square': [[0, -76, 0, 76], [-74, -74, 74, 74]], 'isosceles': [[0, -88, 0, 74]], 'rhombus': [[0, -84, 0, 84], [-62, 0, 62, 0]], 'kite': [[0, -86, 0, 88]], 'arrow': [[0, -86, 0, 80]],
       'triangle': [[0, -90, 0, 52]], 'hexagon': [[-82, 0, 82, 0], [0, -72, 0, 72]], 'trapezoid': [[0, -60, 0, 60]]}
NO = {'parallelogram': [[-110, 52, 110, -52], [0, -60, 0, 60]], 'scalene': [[35, -64, 35, 68]], 'isosceles': [[-62, 0, 62, 0]], 'kite': [[-62, -25, 62, -25]], 'arrow': [[-76, 0, 76, 0]],
      'trapezoid': [[-88, 0, 88, 0]], 'righttriangle': [[-84, 0, 60, 0]]}


def symmetry():
    y, n = until(lambda: (pick(YES), pick(NO)), lambda x: x[0] != x[1])
    q = lambda s, d, a: pic('Is it a line of symmetry? Yes or no?', a, 'g4Shape', [s, {'dash': [d]}], 'Fold on the line. Do both sides match?')
    m = lambda s: pic('How many lines of symmetry? □', NS[s], 'g4Shape', [s], 'Count the folds where both sides match.')
    L = [q(y, pick(YES[y]), 'yes'), q(n, pick(NO[n]), 'no')]
    R.shuffle(L)
    a, b = sm([k for k in NS if k not in (y, n)], 2)
    return [L[0], m(a), L[1], m(b)]


REG = ['square', 'triangle', 'pentagon', 'hexagon', 'octagon']
IRR = ['rectangle', 'righttriangle', 'parallelogram', 'trapezoid', 'longpentagon', 'longhexagon', 'kite', 'ell', 'isosceles']


def regular():
    L = sm(REG, 2) + sm(IRR, 2)
    R.shuffle(L)
    return [pic('Regular or irregular?', 'regular' if s in REG else 'irregular', 'g4Shape', [s], 'Regular: all sides equal and all angles equal.') for s in L]


PAR = {'square': 2, 'rectangle': 2, 'parallelogram': 2, 'hexagon': 3, 'trapezoid': 1, 'rhombus': 2}


def sort_shapes():
    a, b = sm(PAR, 2)
    r, n = one(('square', 4), ('rectangle', 4), ('righttriangle', 1))
    t = one('righttriangle', 'righttriangle', 'isosceles', 'triangle', 'scalene') if r != 'righttriangle' else one('isosceles', 'triangle', 'scalene')
    p = lambda s: pic('Pairs of parallel sides? □', PAR[s], 'g4Shape', [s], 'Parallel sides never meet.')
    return [p(a), pic('How many right angles? □', n, 'g4Shape', [r, {'right': 1}], 'A right angle is a square corner.'), p(b),
            pic('Is this a right triangle? Yes or no?', 'yes' if t == 'righttriangle' else 'no', 'g4Shape', [t, {'right': 1}], 'A right triangle has 1 right angle.')]


def line_names():
    K = {'line segment': 'segment', 'ray': 'ray', 'line': 'line'}
    p, n, d = sm(['AB', 'CD', 'EF', 'GH', 'JK', 'LM', 'PQ', 'ST'], 4), sm(K, 3), pick(K)
    k = lambda s, z, q, v: pic(q, v, 'g4Lin', [K[s], one(0, 20, 30, 150, 160), z[0], z[1]], 'Endpoint: it stops. Arrow: it goes on and on.')
    w = 'Line, ray or line segment?'
    return [k(n[0], p[0], w, n[0]), k(n[1], p[1], w, n[1]), k(d, p[2], 'How many endpoints? □', {'line segment': 2, 'ray': 1, 'line': 0}[d]), k(n[2], p[3], w, n[2])]


def par_perp():
    g = sm(range(0, 180, 15), 4)
    N = {'par': 'parallel', 'perp': 'perpendicular'}
    a, b = sm(N, 2)
    x, y = one('par', 'not'), one('perp', 'not')
    f = lambda t, v, k, g: pic(t, v, 'g4Pair', [k, g], 'Parallel: always the same distance. Perpendicular: they make a right angle.')
    q = 'Parallel or perpendicular?'
    return [f(q, N[a], a, g[0]), f(q, N[b], b, g[1]), f('Parallel? Yes or no?', 'yes' if x == 'par' else 'no', x, g[2]), f('Perpendicular? Yes or no?', 'yes' if y == 'perp' else 'no', y, g[3])]


# ---- coordinates, graphs, tables
def coords():
    a, b, d = many(lambda: until(lambda: (rng(1, 7), rng(1, 6)), lambda x: x[0] != x[1] and x != (6, 3)), 3)
    G = 'Go across first. Then go up.'
    w, e = one('A', 'B'), one((0, rng(1, 6)), (rng(1, 7), 0))
    t = d if w == 'A' else d[::-1]
    f = lambda p, i: pic('What is point A? ' + (f'(□, {p[1]})' if i == 0 else f'({p[0]}, □)'), p[i], 'g4XY', [8, 7, {'p': [[*p, 'A']]}], G)
    return [f(a, 0), f(b, 1), pic(f'Which point is ({t[0]}, {t[1]})? □', w, 'g4XY', [7, 7, {'p': [[*d, 'A'], [d[1], d[0], 'B']]}], G), f(e, 0 if e[0] == 0 else 1)]


def rect3():
    a, b = many(lambda: until(lambda: (rng(1, 3), rng(1, 3), rng(5, 7), rng(4, 6)), lambda x: x != (1, 2, 6, 5)), 2)

    def f(v, i, ax):
        x1, y1, x2, y2 = v
        p = [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]
        d = p.pop(i)
        return pic('Make a rectangle. What is D? ' + (f'(□, {d[1]})' if ax == 0 else f'({d[0]}, □)'), d[ax], 'g4XY', [8, 7, {'p': [[*q, '', '#C62828'] for q in p]}], 'D is level with one corner and in line with another.')
    x, h, m, k = rng(1, 6), rng(2, 8), rng(2, 5), rng(1, 9)
    y, n = x + rng(3, 6), m + rng(3, 5)
    return [f(a, 3, 1), f(b, 1, 0), big('How long is the line? □', f'({x}, {h}) to ({y}, {h})', y - x, 'Same second number. Take away the first numbers.'),
            big('How long is the line? □', f'({k}, {m}) to ({k}, {n})', n - m, 'Same first number. Take away the second numbers.')]


def reflect():
    H = 'Same distance from the red line, on the other side.'
    (d, s, y), (e, t, z) = many(lambda: (rng(1, 3), one(1, -1), rng(1, 5)), 2)
    f = lambda d, s, y: pic(f'Reflect A. Where is it now? (□, {y})', 4 + s * d, 'g4XY', [8, 6, {'mx': 4, 'p': [[4 - s * d, y, 'A'] + (['', 'l'] if s > 0 else [])]}], H)
    k, u, x, n = rng(1, 3), one(1, -1), rng(1, 7), rng(2, 7)
    return [f(d, s, y), big('How many squares on the other side? □', [f'A point is {n} squares', 'from the red line. Reflect it.'], n, H), f(e, t, z),
            pic(f'Reflect A. Where is it now? ({x}, □)', 3 + u * k, 'g4XY', [8, 6, {'my': 3, 'p': [[x, 3 - u * k, 'A']]}], H)]


def translate():
    S = [[(0, 0), (2, 0), (0, 2)], [(0, 0), (2, 0), (2, 1), (0, 1)], [(0, 0), (1, 0), (1, 2), (0, 2)], [(0, 0), (2, 0), (2, 2)]]
    H = 'Pick one corner of A. Count the squares to the same corner of B.'

    def f(q, a, dx, dy):
        sh = pick(S)
        ox, oy = max(0, -dx), max(0, -dy)
        A = [[x + ox, y + oy] for x, y in sh]
        return pic(q, a, 'g4XY', [9, 6, {'no': 1, 'poly': [[A, '#8FC3F2', 'A'], [[[x + dx, y + dy] for x, y in A], '#FBD08A', 'B']]}], H)
    m = lambda: until(lambda: (one(3, 4, 5, 6), one(-3, -2, 1, 2, 3)), lambda x: x != (5, -3))
    a, b, d, e = m(), m(), m(), m()
    w = lambda n: 'up' if n > 0 else 'down'
    return [f('A to B: how many squares right? □', a[0], *a), f(f'A to B: how many squares {w(b[1])}? □', abs(b[1]), *b),
            f('A to B: how many squares left? □', d[0], -d[0], d[1]), f(f'A to B: how many squares {w(e[1])}? □', abs(e[1]), -e[0], e[1])]


def translate_xy():
    m = 'Right or left: the first number. Up or down: the second number.'
    x, y, dx, u, v, dy = rng(1, 5), rng(1, 6), rng(2, 6), rng(1, 8), rng(4, 9), rng(1, 3)
    a, b, d, e = until(lambda: (rng(1, 6), rng(1, 6), rng(2, 6), rng(2, 5)), lambda z: z[:2] != (5, 3))
    f, g, p, q = until(lambda: (rng(5, 10), rng(5, 9), rng(1, 4), rng(1, 4)), lambda z: z[:2] != (8, 6))
    Q = 'Where is the point now? '
    return [big(Q + f'(□, {y})', f'({x}, {y}) moves {dx} right', x + dx, m), big(Q + f'({u}, □)', f'({u}, {v}) moves {dy} down', v - dy, m),
            big(Q + f'({a + d}, □)', [f'({a}, {b}) moves', f'{d} right, {e} up'], b + e, m), big(Q + f'(□, {g - q})', [f'({f}, {g}) moves', f'{p} left, {q} down'], f - p, m)]


def plot_graph():
    S = [('1s', range(2, 13), '10'), ('10s', range(25, 100, 5), '100'), ('100s', range(250, 1000, 50), '1,000')]
    a, b = sm(S, 2)
    q = lambda s: big('Best scale: 1s, 10s or 100s?', ', '.join(map(str, sorted(sm(s[1], 3)))), s[0], f'The numbers go up to about {s[2]}.')

    def f():
        x, y = until(lambda: (rng(1, 6), rng(2, 6)), lambda z: abs(z[0] - z[1]) > 1)
        w = one('A', 'B')
        P = sorted([[x, y, w], [y, x, 'B' if w == 'A' else 'A']], key=lambda z: z[2])
        return pic(f'Which is hour {x}, {y} cars? □', w, 'g4XY', [7, 7, {'p': P, 'ax': ['Hour', 'Cars']}], f'Go across to {x}. Then go up to {y}.')
    g, h = until(lambda: (f(), f()), lambda x: x[0][0] != x[1][0])
    return [q(a), g, q(b), h]


MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May']


def line_graph():
    def g():
        st, top, t = one((500, 3000, 'cars sold'), (10, 60, 'height (cm)'), (5, 30, 'temperature (°C)'), (100, 600, 'books sold'))
        return until(lambda: [rng(1, top // st) * st for _ in range(5)], lambda v: len(set(v)) > 3), st, top, t
    a, b, d = many(lambda: tuple(tuple(x) if isinstance(x, list) else x for x in g()), 3)
    H = 'Go up from the month to the line. Then go across to the number.'
    P = lambda x: [MON, list(x[0]), x[1], x[2], None, x[3]]
    i, k = rng(0, 4), rng(0, 4)
    p, q = until(lambda: sm(range(5), 2), lambda z: d[0][z[0]] > d[0][z[1]])
    u, w = until(lambda: sorted(sm(range(40, 121, 5), 2)), lambda z: z != [95, 100])
    return [pic(f'What is the number for {MON[i]}? □', c(a[0][i]), 'g4Graph', P(a), H), pic(f'What is the number for {MON[k]}? □', c(b[0][k]), 'g4Graph', P(b), H),
            pic(f'How much more for {MON[p]} than {MON[q]}? □', c(d[0][p] - d[0][q]), 'g4Graph', P(d), 'Read both numbers. Take away.'),
            big('How much does it go up? □', [f'Minute 1: {u}', f'Minute 2: {w}'], w - u, 'Take the small number from the big number.')]


def read_tab():
    r = [['Day', 'Swimmers']] + [[x, n] for x, n in zip(['Sun', 'Mon', 'Tue', 'Wed'], sm(range(12, 45), 4))]
    s = [['Sport', 'Children']] + [[x, n] for x, n in zip(['Football', 'Tennis', 'Running', 'Swimming'], sm(range(3, 30), 4))]
    i, w = rng(1, 4), one('most', 'fewest')
    j, k = until(lambda: sm(range(1, 5), 2), lambda x: x[0] < x[1])
    p, q = until(lambda: sm(range(1, 5), 2), lambda x: s[x[0]][1] > s[x[1]][1])
    g = (max if w == 'most' else min)(s[1:], key=lambda x: x[1])[0]
    return [pic(f'How many swim on {r[i][0]}? □', r[i][1], 'g4Tab', [r], 'Find the row. Read across.'), pic(f'Which sport has the {w} children?', g, 'g4Tab', [s], 'Compare the numbers.'),
            pic(f'How many swim on {r[j][0]} and {r[k][0]} in all? □', r[j][1] + r[k][1], 'g4Tab', [r], 'Find both rows. Add.'),
            pic(f'How many more for {s[p][0]} than {s[q][0]}? □', s[p][1] - s[q][1], 'g4Tab', [s], 'Find both rows. Take away.')]


def two_way():
    def t(rows, cols):
        a, b, x, y = until(lambda: sm(range(4, 20), 4), lambda v: v[:2] not in ([18, 7], [13, 7]) and v[2:] != [13, 12])
        return [['', *cols, 'Total'], [rows[0], a, b, a + b], [rows[1], x, y, x + y], ['Total', a + x, b + y, a + b + x + y]]

    def hide(T, i, j, m):
        U = [r[:] for r in T]
        U[i][j] = 'a'
        return pic(f'What is the missing {m} a? □', T[i][j], 'g4Tab', [U], 'The parts add to the total.' + ('' if m == 'total' else ' Take away.'))
    A, B, C_ = t(['Football', 'Art'], ['Boys', 'Girls']), t(['Class 4A', 'Class 4B'], ['Rice', 'Pasta']), t(['Boys', 'Girls'], ['Walk', 'Car'])
    (i, j), g = many(lambda: (rng(1, 2), rng(1, 2)), 2)
    return [pic(f'How many {A[0][j].lower()} do {A[i][0].lower()}? □', A[i][j], 'g4Tab', [A], 'Find the row. Find the column. See where they meet.'), hide(B, rng(1, 2), rng(1, 2), 'number'),
            hide(C_, *one((3, rng(1, 2)), (rng(1, 2), 3)), 'total'), hide(A, *g, 'number')]


# lesson: (today's skill as the class reads it, card, a set, the exit ticket's own problems)
SPEC = {
    'g4-10-100-1000-10000-100000-more-or-less': ('More or less', ['pv', [243526, 10000, 1], [361248, 1000, 1], [452317, 100000, 1]], more_less, ['1,000 less than 20,417']),
    'g4-3d-shapes': ('3D shapes', ['g4SolidW', []], solids, []),
    'g4-add-and-subtract-decimals-across-1': ('Add and subtract across 1', ['g4Make1', [7, 5], [9, 4], [8, 6], [6, 7], [9, 7]], dec_across, ['0.8 + 0.5', '1.4 − 0.9']),
    'g4-add-and-subtract-fractions-with-the-same-denominator': ('Add and subtract fractions', ['g4FAdd', [4, 3, 5], [3, 5, 6], [5, 6, 8]], same_ops, ['7/9 + 8/9 = □/9', '7/9 + 8/9 = 1 □/9']),
    'g4-add-decimals-with-different-numbers-of-decimal-places': ('Add decimals', ['g4Col', ['2.6', '1.53', '+'], ['3.4', '2.85', '+']], add_dec_diff, ['2.36 + 1.9', '0.59 + 11.9']),
    'g4-add-decimals-with-the-same-number-of-decimal-places': ('Add decimals', ['g4Col', ['3.46', '2.37', '+'], ['2.74', '1.53', '+']], add_dec_same, ['4.45 + 3.78']),
    'g4-add-fractions-with-total-greater-than-1': ('Add: more than 1 whole', ['g4FAdd', [2, 5, 3, 0, 6], [3, 3, 4, 0, 8], [2, 7, 3, 0, 9]], add_over, ['3/4 + 5/12 = □/12', '3/4 + 5/12 = 1 □/12']),
    'g4-add-fractions-within-1': ('Add fractions', ['g4FAdd', [1, 3, 3, 0, 6], [1, 3, 2, 0, 8], [2, 1, 5, 0, 10]], add_within, ['1/4 + 1/8 = □/8', '2/3 + 2/9 = □/9']),
    'g4-add-tenths-and-hundredths-rename-tenths-as-hundredths': ('Add tenths and hundredths', ['tadd', [3, 25], [4, 17], [2, 36]], tenth_hund, ['5/10 + 9/100 = □/100', '2/100 + 6/10 = □/100']),
    'g4-add-to-a-mixed-number': ('Add to a mixed number', ['g4MixAdd', [2, 1, 4, 0, 3, 8], [3, 1, 2, 0, 2, 6], [1, 2, 5, 0, 3, 10]], add_mixed, ['3 4/7 + 2/7 = 3 □/7', '2 1/3 + 4/9 = 2 □/9']),
    'g4-add-two-mixed-numbers': ('Add two mixed numbers', ['g4MixAdd', [1, 2, 3, 1, 5, 6], [2, 1, 2, 1, 3, 4], [1, 3, 4, 2, 5, 8]], add_two_mixed, ['2 2/5 + 2 3/10 = 4 □/10', '3 2/3 + 2 7/12 = 6 □/12']),
    'g4-add-whole-numbers-with-more-than-four-digits': ('Add big numbers', ['g4Col', ['24,316', '13,528', '+'], ['35,142', '21,639', '+']], add_long, ['32,461 + 4,352', '54,937 + 23,592']),
    'g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle': ('Find the missing angle', ['g4Angles', [130, 50], [110, 40], [120, 70]], ang_add, []),
    'g4-area-of-compound-shapes': ('Area of compound shapes', ['g4EllA', [10, 6, 4, 2], [10, 7, 3, 3]], area_compound, []),
    'g4-area-of-rectangles': ('Area of rectangles', ['g4AreaR', [8, 4, 'cm'], [9, 5, 'cm'], [6, 4, 'cm']], area_rect, []),
    'g4-calculate-a-fraction-of-a-quantity': ('Fraction of a quantity', ['g4Of', [3, 4, 20], [2, 3, 18], [3, 5, 15], [2, 5, 30]], fr_quantity, ['2/5 of 15', '1/5 of 15']),
    'g4-calculate-angles-around-a-point': ('Angles around a point', ['g4Angles', [360, 140, 120], [360, 110, 130], [360, 150, 100]], around, []),
    'g4-calculate-angles-on-a-straight-line': ('Angles on a straight line', ['g4Angles', [180, 60], [180, 110], [180, 75], [180, 130]], straight, []),
    'g4-calculate-with-timetables': ('How many minutes?', ['g4Dur', [9, 50, 10, 25], [8, 40, 9, 15], [10, 45, 11, 20]], durations, []),
    'g4-classify-angles': ('Name the angle', ['g4Kind', [130], [120], [60]], classify, []),
    'g4-common-factors': ('Common factors', ['g4Gcf', [12, 18], [18, 24], [16, 20]], common_factors, ['Greatest common factor of 28 and 42']),
    'g4-common-multiples': ('Common multiples', ['g4Lcm', [8, 12], [6, 10], [3, 10]], common_multiples, ['First common multiple of 8 and 10']),
    'g4-compare-and-order-fractions-greater-than-1': ('Compare: more than 1', ['g4FCmp', [5, 3, 11, 6], [7, 4, 11, 8], [3, 2, 7, 4]], cmp_big, ['5/2 □ 9/4']),
    'g4-compare-and-order-negative-numbers': ('Compare negative numbers', ['g4NegCmp', [-5, -2], [-3, -6], [-4, 1], [-7, -4]], neg_cmp, ['−6 □ −2']),
    'g4-compare-and-order-numbers-to-1000000': ('Compare numbers to 1,000,000', ['cmp', [352418, 354218], [617320, 613720]], lambda: [shorter(100000), cmp_pair(110000, 990000), cmp_pair(110000, 990000), greatest(21000, 980000)], ['538,204 □ 538,402', '87,650 □ 87,560']),
    'g4-compare-and-order-numbers-to-100000': ('Compare numbers to 100,000', ['cmp', [42518, 42158], [73264, 73624]], lambda: [shorter(10000), cmp_pair(11000, 99000), cmp_pair(11000, 99000), greatest(21000, 98000)], ['418,532 □ 418,352']),
    'g4-compare-calculations': ('Compare calculations', ['g4CmpCalc', [350, 170, 160, '−'], [420, 150, 130, '−'], [360, 140, 180, '−']], cmp_calc, ['872 + 316 □ 872 + 416']),
    'g4-compare-fractions-less-than-1': ('Compare fractions', ['g4FCmp', [2, 3, 5, 6], [1, 2, 3, 8], [3, 4, 7, 8]], cmp_frac, ['3/4 □ 5/8', '3/10 □ 3/23']),
    'g4-compare-volume': ('Compare volume', ['g4Vol', [3, 2, 2], [4, 2, 3], [3, 3, 2]], cmp_volume, []),
    'g4-complements-to-1': ('Make 1', ['bond', [0.64, 1, 0.1], [0.37, 1, 0.1], [0.45, 1, 0.1]], comp_one, ['0.58 + □ = 1', '58 + □ = 100', '0.385 + □ = 1']),
    'g4-convert-between-metric-and-imperial-units': ('Metric and customary units', ['g4Conv', [3, 'inches', 'cm', 2.5, 0, 1], [5, 'inches', 'cm', 2.5, 0, 1], [3, 'kg', 'lb', 2.2, 0, 1], [2, 'miles', 'km', 1.6, 0, 1]], metric_customary, []),
    'g4-convert-improper-fractions-to-mixed-numbers': ('Write mixed numbers', ['g4Mixed', [2, 3, 4], [3, 1, 3], [2, 4, 5]], to_mixed, ['8/5 = 1 □/5', '8/5 = □ 3/5']),
    'g4-convert-mixed-numbers-to-improper-fractions': ('Write improper fractions', ['g4Improper', [2, 2, 3], [3, 1, 4], [2, 3, 5]], to_improper, ['2 1/4 = □/4']),
    'g4-convert-units-of-length': ('Convert units of length', ['g4Conv', [4, 'm', 'cm', 100], [3, 'm', 'cm', 100], [6, 'm', 'cm', 100]], length, ['16.5 m = □ cm']),
    'g4-convert-units-of-time': ('Convert units of time', ['g4Conv', [4, 'weeks', 'days', 7], [3, 'hours', 'minutes', 60], [2, 'weeks', 'days', 7]], time_units, ['7 minutes = □ seconds']),
    'g4-count-through-zero-in-1s': ('Count through zero', ['g4Zero', [2, -1], [1, -1], [-2, 1]], zero_ones, ['1, 0, −1, −2, □']),
    'g4-count-through-zero-in-multiples': ('Count in steps through zero', ['g4Zero', [6, -3], [4, -2], [10, -5], [8, -4]], zero_mult, ['−20, −15, −10, □']),
    'g4-cube-numbers': ('Cube numbers', ['g4CubeN', [4]], cubes, []),
    'g4-cubic-centimetres': ('Cubic centimeters', ['g4CubeCount', [[[2, 1, 2, 1]]]], cubes_cm, []),
    'g4-customary-capacity-cups-pints-quarts-and-gallons': ('Cups, pints, quarts, gallons', ['g4Conv', [3, 'gallons', 'quarts', 4], [2, 'gallons', 'quarts', 4]], customary_cap, ['6 quarts = □ pints']),
    'g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds': ('Feet, inches, yards, pounds', ['g4Conv', [3, 'feet', 'inches', 12], [4, 'feet', 'inches', 12], [2, 'feet', 'inches', 12]], customary_len, ['5 feet = □ inches', '3 pounds = □ ounces']),
    'g4-decimal-sequences': ('Decimal patterns', ['next', [1.4, 0.2], [2.5, 0.3], [5.1, 0.2]], dec_seq, ['2.36, 2.39, 2.42, □']),
    'g4-decimals-up-to-2-decimal-places': ('Decimals to 2 places', ['g4Say', [[2, 4, 6]], [[1, 3, 8]]], dec_two, []),
    'g4-decompose-a-fraction-into-a-sum-of-fractions-equations-and-drawings': ('Break a fraction apart', ['g4Decomp', [2, 3, 6], [3, 2, 8], [2, 2, 5]], decompose, []),
    'g4-divide-a-4-digit-number-by-a-1-digit-number': ('Divide 4 digits by 1 digit', ['g4Bus', [5372, 4], [7254, 6], [6525, 5]], lambda: short_div(2000, 9800, [5, 6, 7, 8]), ['6,115 ÷ 5']),
    'g4-divide-by-10-100-and-1000': ('Divide by 10, 100, 1,000', ['shift', [3600, 2, 0], [5400, 2, 0], [2900, 2, 0]], lambda: by_ten(0), ['4,700 ÷ 100']),
    'g4-divide-with-remainders': ('Divide with remainders', ['g4Rem', [14, 4], [17, 5], [19, 6]], remainders, ['8,407 ÷ 4 = 2,101 r □']),
    'g4-draw-line-graphs': ('Plot a line graph', ['g4PlotW', [4, 6], [5, 3], [2, 5]], plot_graph, []),
    'g4-draw-lines-and-angles-accurately': ('Draw angles', ['g4DrawAng', [70], [110], [55]], draw_ang, []),
    'g4-efficient-division': ('Quick ways to divide', ['g4Eff', [72, 2, 3], [120, 2, 4], [84, 2, 2]], eff_div, ['12 ÷ 4 = 3, so 1,200 ÷ 4 = □']),
    'g4-efficient-strategies-for-adding-and-subtracting-decimals': ('Quick ways with decimals', ['g4SubJump', [9, 3, 6], [12, 5, 4], [8, 2, 3]], dec_eff, ['15 − 4.25']),
    'g4-equivalent-fractions-and-decimals': ('Fractions and decimals', ['g4FracDec', [4, 5], [7, 20], [7, 10]], fr_dec, []),
    'g4-equivalent-fractions-and-decimals-hundredths': ('Hundredths as decimals', ['dec', [35, 100], [42, 100], [64, 100]], fr_dec_h, ['3/100 = □', '0.06 = □/100']),
    'g4-equivalent-fractions-and-decimals-tenths': ('Tenths as decimals', ['dec', [3, 10], [4, 10]], fr_dec_t, ['3/10 = □', '2 7/10 = □']),
    'g4-equivalent-fractions-decimals-and-percentages': ('Fractions, decimals, percents', ['pct', [9, 10], [1, 4], [3, 10]], fdp, ['1/4 = □%', '9/10 = □%']),
    'g4-estimate-angles': ('Estimate angles', ['g4Est', [80], [110]], estimate_ang, []),
    'g4-estimate-area': ('Estimate area', ['g4HalfA', [5, 2, 1], [5, 2, 2]], est_area, []),
    'g4-estimate-capacity': ('Estimate capacity', ['g4GlassW', [4, 350], [4, 600]], est_capacity, []),
    'g4-estimate-volume': ('Estimate volume', ['g4Vol', [4, 3, 2], [5, 2, 2]], est_volume, []),
    'g4-extend-growing-shape-patterns': ('Growing patterns', ['g4GrowW', ['col', 5]], grow_, []),
    'g4-factors': ('Factors', ['g4Fact', [24], [30], [40]], factors, []),
    'g4-find-emergent-features-e-g-units-digit-cycle': ('What comes back?', ['g4Cyc', [2, 5], [3, 4], [1, 3]], cycle, []),
    'g4-find-fractions-equivalent-to-a-non-unit-fraction': ('Equivalent fractions', ['equiv', [2, 3, 4], [3, 5, 2], [2, 5, 3]], eq_non, ['3/4 = □/8', '4/9 = 20/□']),
    'g4-find-fractions-equivalent-to-a-unit-fraction': ('Equivalent fractions', ['equiv', [1, 3, 4], [1, 2, 5], [1, 4, 2]], eq_unit, ['1/4 = □/12']),
    'g4-find-missing-numbers': ('Find the missing number', ['g4Same', [57, 34, 60, '+'], [48, 36, 50, '+'], [29, 45, 30, '+']], missing_same, ['536 + 275 = 540 + □', '3,000 − 513 = 2,999 − □']),
    'g4-find-the-difference': ('Difference through zero', ['g4Diff', [6, -3], [4, -5], [7, -2]], neg_diff, ['Difference between 5 and −4']),
    'g4-find-the-whole': ('Find the whole', ['g4Whole', [2, 5, 6], [3, 4, 5], [2, 3, 8]], find_whole, []),
    'g4-follow-a-given-rule-to-extend-a-number-pattern': ('Follow the rule', ['next', [14, 6], [22, 7], [35, 5]], patterns_rule, ['50, 46, 42, □']),
    'g4-fraction-of-an-amount': ('Fraction of an amount', ['g4Of', [3, 4, 32], [2, 5, 30], [2, 3, 24]], fr_amount, ['4/5 of 40', '2/3 of 60', '1/3 of 120']),
    'g4-inverse-operations-addition-and-subtraction': ('Check with the inverse', ['g4Inv', [450, 230], [1200, 300]], inverse, []),
    'g4-kilograms-and-kilometres': ('Kilograms and kilometers', ['g4Conv', [4, 'kg', 'g', 1000], [3, 'km', 'm', 1000], [2, 'kg', 'g', 1000]], kg_km, ['5 kg = □ g', '3,000 m = □ km']),
    'g4-lengths-and-angles-in-shapes': ('Missing sides and angles', ['g4Angles', [90, 35], [90, 75]], shape_ang, []),
    'g4-line-plots-with-fractions': ('Read a line plot', ['g4XPlot', [8, [0, 0, 1, 2, 0, 1, 0, 2, 0]]], line_plot, []),
    'g4-lines-of-symmetry': ('Lines of symmetry', ['g4SymW', []], symmetry, []),
    'g4-measure-angles-up-to-180': ('Measure angles', ['g4Protr', [70], [90]], measure_ang, []),
    'g4-measurement-word-problems-distance-time-mass-money-and-capacity': ('Measurement problems', ['g4Less', [2, 'L', 'mL', 1000, 350], [3, 'L', 'mL', 1000, 450]], words_measure, []),
    'g4-mental-strategies': ('Mental strategies', ['g4Adj', [4250, 99, '−'], [3540, 99, '−']], mental, ['3,724 − 999']),
    'g4-millimetres-and-millilitres': ('Millimeters and milliliters', ['g4Conv', [3, 'L', 'mL', 1000], [4, 'm', 'mm', 1000], [2, 'L', 'mL', 1000]], mm_ml, ['15 L = □ mL', '47,500 mm = □ m']),
    'g4-multi-step-addition-and-subtraction-problems': ('Two-step problems', ['g4Two', [50, 12], [26, 3]], multi_add, []),
    'g4-multi-step-word-problems-divide-and-interpret-the-remainder': ('Use the remainder', ['g4RoundUp', [19, 5, 'people', 'car'], [18, 4, 'people', 'car']], interpret, []),
    'g4-multiples': ('Multiples', ['g4Mult', [6, 34], [12, 40]], multiples, []),
    'g4-multiples-of-10-100-and-1000': ('Multiply in 2 steps', ['g4TwoStep', [13, 2, 100, '×'], [24, 2, 10, '×'], [11, 5, 100, '×']], by_multiples, ['13 × 300', '4,200 ÷ 70']),
    'g4-multiplicative-comparison-word-problems-how-many-times-as-many-unknown-multiplier': ('How many times as many?', ['g4Times', [4, 5], [3, 7], [5, 3]], times_long, []),
    'g4-multiplicative-comparison-times-as-many': ('Times as many', ['g4TimesAs', [4, 5], [3, 7], [5, 3]], times_as_many, ['30 = □ × 5']),
    'g4-multiply-a-2-digit-number-by-a-2-digit-number': ('Multiply two 2-digit numbers', ['g4Long', [32, 21], [43, 12], [52, 13]], lambda: two_col(21, 65, [10, 20, 30]), ['23 × 14', '23 × 4', '23 × 10', '92 + 230']),
    'g4-multiply-a-2-digit-number-by-a-2-digit-number-area-model': ('Multiply with an area model', ['g4AM', [23, 14], [35, 12], [26, 13]], area_2x2, []),
    'g4-multiply-a-3-digit-number-by-a-2-digit-number': ('Multiply by a 2-digit number', ['g4Long', [213, 12], [124, 21]], lambda: two_col(112, 435, [20, 30], 1), ['231 × 3', '231 × 10']),
    'g4-multiply-a-4-digit-number-by-a-2-digit-number': ('Multiply by a 2-digit number', ['g4Long', [2314, 12], [1213, 23]], lambda: two_col(1112, 4344, [20, 30], 1), ['1,234 × 20']),
    'g4-multiply-a-mixed-number-by-an-integer': ('Multiply a mixed number', ['g4MixX', [1, 2, 5, 2], [2, 1, 4, 3], [2, 1, 6, 2]], mixed_int, ['1 1/7 × 3 = 3 □/7']),
    'g4-multiply-a-non-unit-fraction-by-an-integer': ('Multiply a fraction', ['g4FxN', [2, 5, 3, 1], [3, 7, 2, 1], [2, 3, 4, 1]], lambda: fx_int(0), []),
    'g4-multiply-a-unit-fraction-by-an-integer': ('Multiply a unit fraction', ['g4FxN', [1, 6, 4], [1, 9, 3], [1, 5, 4]], lambda: fx_int(1), []),
    'g4-multiply-and-divide-decimals-missing-values': ('× or ÷ by 10, 100, 1,000', ['g4Miss10', [3.4, 2, 1], [5.7, 2, 1]], dec_missing, ['7.7 × □ = 770', '□ ÷ 10 = 0.95']),
    'g4-multiply-and-divide-multiples-of-10-using-basic-facts-e-g-90-x-50-300-30': ('Multiply and divide tens', ['use2', [3, 10, 8, 10], [4, 10, 7, 10], [5, 10, 6, 10]], tens_basic, ['70 × 60', '60 × 70']),
    'g4-multiply-by-10-100-and-1000': ('Multiply by 10, 100, 1,000', ['shift', [36, 2, 1], [52, 2, 1], [27, 2, 1]], lambda: by_ten(1), ['45 × 100']),
    'g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number': ('Multiply 4 digits by 1 digit', ['g4Col', ['2,316', 3, '×'], ['1,425', 3, '×']], lambda: by_one(4, [1, 1, 1, 2]), ['1,430 × 6', '2,607 × 4']),
    'g4-number-line-to-1000000': ('Number line to 1,000,000', ['g4ArrowW', [200000, 300000, 10, 4], [500000, 600000, 5, 3]], number_line, []),
    'g4-numbers-to-1000000': ('Numbers to 1,000,000', ['digit', [352814, 10000], [274936, 1000]], to_million, ['The 4 in 245,812 is worth □']),
    'g4-numbers-to-10000': ('Numbers to 10,000', ['digit', [3682, 100], [5724, 100]], to_ten_thousand, []),
    'g4-numbers-to-100000': ('Numbers to 100,000', ['digit', [42815, 1000], [63572, 1000]], to_hundred_thousand, ['The 5 in 58,036 is worth □']),
    'g4-order-and-compare-any-decimals-with-up-to-3-decimal-places': ('Compare decimals', ['cmp', [0.462, 0.417], [0.538, 0.583]], cmp_dec3, []),
    'g4-order-and-compare-decimals-same-number-of-decimal-places': ('Compare decimals', ['cmp', [0.462, 0.417], [0.538, 0.583]], cmp_dec_same, ['0.756 □ 0.719']),
    'g4-order-fractions-less-than-1': ('Order fractions', ['g4FOrder', [[[4, 7], [2, 7], [6, 7]], 0], [[[3, 8], [1, 8], [5, 8]], 0]], order_frac, []),
    'g4-partition-numbers-to-1000000': ('Break numbers apart', ['g4Exp', [352814, 10000], [274936, 10000]], partition, []),
    'g4-percentages-as-decimals': ('Percents as decimals', ['g4PctDec', [45], [36], [72]], pct_dec, ['7% = □']),
    'g4-percentages-as-fractions': ('Percents as fractions', ['pct', [3, 10], [2, 5], [7, 10]], pct_frac, ['67% = □/100', '3/10 = □%']),
    'g4-perimeter-of-polygons': ('Perimeter of polygons', ['g4Reg', [6, 'hexagon', 10, 'cm'], [6, 'hexagon', 11, 'cm']], per_poly, []),
    'g4-perimeter-of-rectangles': ('Perimeter of rectangles', ['g4PerR', [6, 3, 'cm'], [9, 4, 'cm'], [8, 3, 'cm']], per_rect, []),
    'g4-perimeter-of-rectilinear-shapes': ('Perimeter: add all the sides', ['g4EllP', [10, 6, 4, 2], [10, 7, 3, 3]], per_ell, []),
    'g4-place-value-10-times-and-one-tenth-of-a-digit-s-value': ('10 times and one tenth', ['g4Ten', [6, 10], [3, 10], [4, 100]], ten_times, ['900 is □ times 90', '500 ÷ 10']),
    'g4-points-lines-line-segments-and-rays': ('Lines, segments and rays', ['g4LinW', []], line_names, []),
    'g4-powers-of-10': ('Powers of 10', ['shift', [247, 1, 1], [325, 1, 1]], powers10, ['2,000 is □ tens', 'One tenth of 830']),
    'g4-prime-numbers': ('Prime numbers', ['g4Prime', [10, 29], [26, 31]], primes, []),
    'g4-problem-solving-with-coordinates': ('Coordinates of rectangles', ['g4Fourth', [2, 1, 7, 5], [1, 2, 5, 6]], rect3, []),
    'g4-read-and-interpret-line-graphs': ('Read a line graph', ['g4GraphW', [['Jan', 'Feb', 'Mar', 'Apr', 'May'], [10, 25, 20, 35, 30], 5, 40, 1, 3, 'temperature (°C)']], line_graph, []),
    'g4-read-and-interpret-tables': ('Read a table', ['g4TabW', [[['Day', 'Books'], ['Sun', 25], ['Mon', 38], ['Tue', 14], ['Wed', 21]], 2, 3]], read_tab, []),
    'g4-read-and-interpret-timetables': ('Read a bus schedule', ['g4TimeT', [[['Place', 'Bus A', 'Bus B'], ['Station', '14:10', '15:10'], ['School', '14:18', '15:18'], ['Pool', '14:35', '15:35']], 3, 2]], timetable, []),
    'g4-read-and-plot-coordinates': ('Read coordinates', ['g4ReadP', [5, 5]], coords, []),
    'g4-read-and-write-numbers-to-1000000': ('Read and write big numbers', ['words', ['four hundred twenty-five thousand, sixteen', ['four hundred twenty-five thousand', 425000], ['sixteen', 16]], ['two hundred sixty thousand, seventy-four', ['two hundred sixty thousand', 260000], ['seventy-four', 74]]], read_write, []),
    'g4-recognise-equivalent-fractions': ('Are they equivalent?', ['equiv', [2, 5, 3], [3, 4, 3], [2, 3, 5]], eq_rec, []),
    'g4-reflection-in-horizontal-and-vertical-lines': ('Reflect in a line', ['g4Mirror', [3, 4, 5], [2, 4, 5]], reflect, []),
    'g4-regular-and-irregular-polygons': ('Regular or irregular?', ['g4RegW', []], regular, []),
    'g4-roman-numerals-to-1000': ('Roman numerals', ['g4Rom', ['XCVI', ['XC', 90, '100 − 10 = 90'], ['VI', 6]], ['CDLX', ['CD', 400, '500 − 100 = 400'], ['LX', 60]]], roman, []),
    'g4-round-to-1-decimal-place': ('Round to 1 decimal place', ['g4Rd', [4.72, 0.1, '1 decimal place'], [5.38, 0.1, '1 decimal place'], [2.63, 0.1, '1 decimal place']], rnd_tenth, ['Round 6.51 to 1 decimal place', 'Round 8.45 to 1 decimal place']),
    'g4-round-to-check-answers': ('Round to check', ['g4EstAdd', [3850, 4120], [2930, 5140]], est_check, []),
    'g4-round-to-the-nearest-10-100-or-1000': ('Round to 10, 100 or 1,000', ['round', [3680, 1000], [4290, 1000]], lambda: rounding((21, 98, 10), (112, 890, 100), (1120, 8890, 100), (1120, 8890, 1000)), ['Round 4,368 to the nearest 100', 'Round 4,368 to the nearest 1,000']),
    'g4-round-to-the-nearest-whole-number': ('Round to a whole number', ['g4Rd', [4.7, 1, 'the nearest whole number'], [6.2, 1, 'the nearest whole number'], [8.3, 1, 'the nearest whole number']], rnd_whole, ['Round 6.4 to the nearest whole number', 'Round 6.85 to the nearest whole number', 'Round 5.38 to the nearest whole number']),
    'g4-round-within-1000000': ('Round big numbers', ['round', [372000, 100000], [628000, 100000]], lambda: rounding((110000, 890000, 100000), (110000, 890000, 10000), (110000, 890000, 1000), (21000, 98000, 1000)), ['Round 362,815 to the nearest 100,000', 'Round 362,815 to the nearest 10,000', 'Round 765,210 to the nearest 1,000']),
    'g4-round-within-100000': ('Round to the nearest 10,000', ['round', [36820, 10000], [72310, 10000]], round_10000, ['Round 46,830 to the nearest 10,000']),
    'g4-short-division': ('Short division', ['g4Bus', [752, 4], [645, 5], [768, 6]], lambda: short_div(210, 980, [4, 5, 6, 7, 8]), ['236 ÷ 4']),
    'g4-solve-problems-with-multiplication': ('Quick ways to multiply', ['g4x99', [23, 101], [34, 101]], solve_mult, ['51 × 99']),
    'g4-solve-problems-with-multiplication-and-division': ('Multiply or divide?', ['g4RoundUp', [65, 8, 'people', 'van'], [75, 8, 'people', 'van']], mult_div, []),
    'g4-square-numbers': ('Square numbers', ['g4Square', [9]], squares, []),
    'g4-subtract-decimals-with-different-numbers-of-decimal-places': ('Subtract decimals', ['g4Col', ['5.4', '2.16', '−'], ['7.6', '3.24', '−']], sub_dec_diff, ['8.4 − 2.15']),
    'g4-subtract-decimals-with-the-same-number-of-decimal-places': ('Subtract decimals', ['g4Col', ['6.52', '2.38', '−'], ['5.81', '1.46', '−']], sub_dec_same, ['7.43 − 2.18', '4.50 − 1.75']),
    'g4-subtract-fractions': ('Subtract fractions', ['g4FSub', [3, 4, 5, 8], [2, 3, 1, 6], [4, 5, 3, 10]], sub_diff, []),
    'g4-subtract-from-a-mixed-number': ('Subtract from a mixed number', ['g4MixSub', [2, 3, 4, 0, 3, 8], [2, 1, 2, 0, 1, 6], [3, 2, 3, 0, 1, 9]], sub_mixed, ['5 3/8 − 3 = □ 3/8', '2 2/3 − 1/6 = 2 □/6']),
    'g4-subtract-from-a-mixed-number-breaking-the-whole': ('Break a whole to subtract', ['g4MixSub', [2, 1, 4, 0, 3, 4], [3, 1, 3, 0, 2, 3], [2, 2, 6, 0, 5, 6]], break_whole, ['3 1/5 − 4/5 = 2 □/5', '3 1/4 − 7/8 = 2 □/8']),
    'g4-subtract-two-mixed-numbers': ('Subtract two mixed numbers', ['g4MixSub', [3, 2, 3, 1, 1, 6], [3, 3, 4, 1, 3, 8], [4, 1, 2, 2, 1, 8]], sub_two_mixed, ['3 1/4 = 2 □/4']),
    'g4-subtract-whole-numbers-with-more-than-four-digits': ('Subtract big numbers', ['g4Col', ['36,582', '13,247', '−'], ['47,653', '21,328', '−']], sub_long, ['52,413 − 18,265', '10,000 − 3,456']),
    'g4-thousandths-as-decimals': ('Thousandths as decimals', ['g4Say', [[1, 2, 3, 5]], [[2, 4, 1, 6]]], thou_dec, ['6/10 + 2/100 + 5/1000 = □']),
    'g4-thousandths-as-fractions': ('Thousandths as fractions', ['g4Th', [352], [416], [527]], thou_frac, []),
    'g4-thousandths-on-a-place-value-chart': ('Thousandths on a chart', ['g4Say', [[1, 2, 3, 5]], [[2, 4, 1, 6]]], thou_chart, []),
    'g4-translation': ('Slide a shape', ['g4Slide', [5, 2], [4, 3]], translate, []),
    'g4-translation-with-coordinates': ('Move a point', ['g4Move', [2, 1, 4, 3], [1, 2, 5, 3]], translate_xy, []),
    'g4-two-way-tables': ('Two-way tables', ['g4TwoWay', [21, 9, 6, 14]], two_way, []),
    'g4-understand-and-use-degrees': ('Degrees in a turn', ['g4Turn', [270, 'three-quarter']], degrees, []),
    'g4-understand-negative-numbers': ('Numbers below zero', ['g4Temp', [-5]], negatives, []),
    'g4-understand-percentages': ('Percent: out of 100', ['g4Pct', [35], [43], [62]], pct_under, []),
    'g4-use-fractions-as-operators': ('Fraction of, fraction times', ['g4Of', [2, 3, 21, 1], [3, 4, 28, 1]], fr_operator, ['3/5 of 10', '3/5 × 10']),
    'g4-use-known-facts-to-add-and-subtract-decimals-within-1': ('Use facts with decimals', ['g4Known', [5, 3, 10, '+'], [2, 7, 10, '+'], [6, 3, 10, '+']], known, ['0.56 + 0.12']),
    'g4-divide-with-an-area-model': ('Divide with an area model', ['g4DivAM', [6, [120, 24]], [4, [80, 32]]], div_area, ['72 ÷ 3', '345 ÷ 5']),
    'g4-sort-shapes-by-lines-and-angles': ('Parallel sides, right angles', ['g4SortW', []], sort_shapes, []),
    'g3-thousands': ('Thousands', ['g4Hund', [3], [4]], thousands, ['70 hundreds = □ thousands']),
    'g3-multiply-a-2-digit-number-by-a-1-digit-number': ('Multiply 2 digits by 1 digit', ['x21', [43, 6], [27, 3], [38, 4]], lambda: by_one(2, [0, 1, 1, 1]), ['34 × 6', '71 × 3']),
    'g3-multiply-a-3-digit-number-by-a-1-digit-number': ('Multiply 3 digits by 1 digit', ['g4Col', ['126', 3, '×'], ['253', 3, '×']], lambda: by_one(3, [0, 1, 1, 2]), ['214 × 4', '198 × 3']),
    'g3-divide-a-3-digit-number-by-a-1-digit-number': ('Divide 3 digits by 1 digit', ['g4DivAM', [3, [300, 120, 15]], [4, [400, 80, 16]]], div_break, ['636 ÷ 6', '848 ÷ 4']),
    'g2-divide-a-2-digit-number-by-a-1-digit-number-with-remainders': ('Divide with remainders', ['g4Rem', [13, 4], [17, 5], [20, 6]], remainders2, []),
    'g3-add-two-or-more-fractions': ('Add fractions', ['g4FAdd', [3, 2, 7], [2, 3, 6], [2, 5, 9]], add_same, ['3/8 + 1/8 = □/8', '3/5 + 4/5 = 1 □/5', '3/5 + 4/5 = □/5']),
    'g3-subtract-two-fractions': ('Subtract fractions', ['g4FSub', [5, 7, 2, 7], [5, 6, 1, 6], [7, 9, 3, 9]], sub_same, ['7/9 − 5/9 = □/9', '11/6 − 5/6 = □']),
    'g3-tenths-as-fractions': ('Tenths as fractions', ['shaded', [7, 10], [3, 10]], tenths_f, []),
    'g3-tenths-as-decimals': ('Tenths as decimals', ['dec', [7, 10]], tenths_d, []),
    'g3-tenths-on-a-place-value-chart': ('Ones and tenths', ['g4Say', [[2, 4]], [[1, 6]], [[4, 3]]], tenths_chart, []),
    'g3-tenths-on-a-number-line': ('Tenths on a number line', ['g4ArrowW', [1, 2, 10, 4], [1, 2, 10, 7]], tenths_line, []),
    'g3-hundredths-as-fractions': ('Hundredths as fractions', ['t2h', [6], [4], [7]], hund_f, []),
    'g3-hundredths-as-decimals': ('Hundredths as decimals', ['dec', [47, 100], [35, 100]], hund_d, []),
    'g3-hundredths-on-a-place-value-chart': ('Ones, tenths, hundredths', ['g4Say', [[2, 3, 6]], [[1, 4, 7]]], hund_chart, []),
    'g3-halves-and-quarters-as-decimals': ('Halves, quarters as decimals', ['g4FracDec', [1, 4], [3, 4], [1, 2]], halves_quarters, []),
    'g3-compare-decimals': ('Compare decimals', ['cmp', [2.47, 2.43], [3.52, 3.58]], cmp_dec, ['0.43 □ 0.6', '7.04 □ 7.09']),
    'g3-order-decimals': ('Order decimals', ['order', [[2.46, 2.64, 2.6]], [[3.15, 3.51, 3.5]]], order_dec, []),
    'g2-parallel-and-perpendicular': ('Parallel or perpendicular?', ['g4PairW', []], par_perp, []),
    'g3-lines-of-symmetry': ('Lines of symmetry', ['g4SymW', []], symmetry, []),
    'g3-write-money-using-decimals': ('Write money as decimals', ['g4Money', [4, 5], [7, 5], [2, 8]], money, ['QR 6 and 30 dh = QR □', 'QR 9 and 4 dh = QR □']),
    'g3-understand-angles-as-turns': ('Turns', ['g4TurnW', []], turns, []),
    'g3-identify-angles': ('Acute, right or obtuse?', ['g4Kinds3', []], identify, []),
    'g5-metric-measures': ('Choose the best unit', ['g4Best', []], best_unit, []),
}

SPEC = {k: (n, c_, wide(f, e), e) for k, (n, c_, f, e) in SPEC.items()}
SKIP = {}
