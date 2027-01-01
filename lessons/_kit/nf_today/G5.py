"""Grade 5: today's skill first (see README.md). Cards and pictures of its own: lessons/player/nftoday-G5.js."""
from fractions import Fraction as Q
from math import gcd

from kit import R, one, rng


# ---- numbers as text
def N(x):
    """1250 -> 1,250   0.50 -> 0.5   -3 -> −3"""
    x = round(float(x), 6)
    s = f'{abs(x):,.6f}'.rstrip('0').rstrip('.')
    return ('−' if x < 0 else '') + s


def M(q):
    """a fraction as a mixed number in simplest form"""
    q = Q(q)
    w, r = divmod(q.numerator, q.denominator)
    return str(w) if not r else (f'{w} ' if w else '') + f'{r}/{q.denominator}'


def calc(a, o, b): return a + b if o == '+' else a - b if o == '−' else a * b if o == '×' else a / b
def ex(a, o, b): return [f'{N(a)} {o} {N(b)}', N(calc(a, o, b))]
def ask(t, a): return [t, N(a) if not isinstance(a, str) else a]
def dec(n, k): return round(n / 10 ** k, 6)
def lcm(a, b): return a * b // gcd(a, b)
def pick(L, n=4): return R.sample(list(L), n)
def no10(a, b): return R.choice([x for x in range(a, b + 1) if x % 10])


def pic(t, a, n, *v, say=None, how=None):
    a = a if isinstance(a, str) else N(a)
    q, _, rest = t.partition('?')
    b = rest.strip()
    w = .87 * len(a) + .25 if '□' in b else 0
    w += sum(.3 if x in ' (),:' else 0.85 if x == '°' else .72 for x in b if x != '□')   # how wide the answer is, in em
    v = list(v) + ([{'a': round(1.2 if '/' in a and '□' in b else w, 2), 'q': round(.187 * len(q), 2), **({'tall': 1} if '/' in a and '□' in b else {})}] if n.startswith('g5') else [])
    g = {'k': 'pic', 'n': n, 'v': v}
    if say:
        g['say'] = say
    if how:
        g['how'] = how
    return [t, a, {'g': g}]


def until(f, ok):
    while True:
        x = f()
        if ok(x):
            return x


def digits(n, zero=0):
    """a whole number of n digits, each digit another one"""
    while True:
        d = R.sample(range(0 if zero else 1, 10), n)
        if d[0]:
            return int(''.join(map(str, d)))


# ---- machines, letters, expressions
def mach1():
    a, b = rng(4, 12), rng(3, 9)
    c, d = rng(21, 58), rng(6, 9)
    e, f = rng(21, 48), rng(4, 9)
    g, h = rng(3, 9), rng(3, 9)
    out, inn = 'The output is / □.', 'The input is / □.'
    return [pic('What is the output?', a * b, 'g5Mach', str(a), [f'× {b}'], '?', say=out, how='Do the rule to the input.'),
            pic('What is the output?', c + d, 'g5Mach', str(c), [f'+ {d}'], '?', say=out, how='Do the rule to the input.'),
            pic('What is the input?', e + f, 'g5Mach', '?', [f'− {f}'], str(e), say=inn, how='Work backward: do the inverse.'),
            pic('What is the input?', g, 'g5Mach', '?', [f'× {h}'], str(g * h), say=inn, how='Work backward: do the inverse.')]


def mach2():
    out, inn = 'The output is / □.', 'The input is / □.'
    a, b, c = rng(2, 9), rng(2, 5), rng(1, 9)
    d, e, f = rng(2, 9), rng(2, 8), rng(2, 5)
    g, h, i = rng(3, 9), rng(3, 6), rng(1, 5)
    j, m, n = rng(2, 9), rng(2, 5), rng(1, 6)
    w = 'First box. Then the next box.'
    return [pic('What is the output?', a * b + c, 'g5Mach', str(a), [f'× {b}', f'+ {c}'], '?', say=out, how=w),
            pic('What is the output?', (d + e) * f, 'g5Mach', str(d), [f'+ {e}', f'× {f}'], '?', say=out, how=w),
            pic('What is the output?', g * h - i, 'g5Mach', str(g), [f'× {h}', f'− {i}'], '?', say=out, how=w),
            pic('What is the input?', j, 'g5Mach', '?', [f'× {m}', f'+ {n}'], str(j * m + n), say=inn, how='Undo the last box first.')]


def add_mult():
    a, m = rng(3, 9), rng(3, 6)
    b, n = rng(4, 9), rng(3, 8)
    c, d = rng(2, 9), rng(3, 9)
    e, k = rng(2, 7), rng(2, 4)
    return [ask(f'{a * m} is □ more than {a}', a * m - a), ask(f'{b * n} is □ times the size of {b}', n),
            ask(f'Add {d}: {c}, {c + d}, □', c + 2 * d), ask(f'Multiply by {k}: {e}, {e * k}, □', e * k * k)]


def pairs():
    s, t = rng(7, 12), rng(12, 20)
    a = rng(2, s - 2)
    p = one((3, 4), (3, 5), (4, 5), (3, 7), (4, 7), (5, 6), (3, 10), (4, 8))
    f = rng(2, 6)
    e = rng(f + 1, 10)
    x = rng(2, 4)
    y = rng(1, 6)
    return [ask(f'a + b = {s}. a = {a}, b = □', s - a), ask(f'ab = {p[0] * p[1]}. a = {p[0]}, b = □', p[1]),
            ask(f'e − f = {e - f}. e = {e}, f = □', f), ask(f'2a + b = {2 * x + y}. a = {x}, b = □', y)]


def form_eq():
    a, b = pick(range(2, 6), 2)
    w = a * rng(4, 9)
    v, c = rng(4, 9), rng(2, 7)
    m, n = rng(2, 5), rng(3, 9)
    p, x, q = rng(2, 5), rng(3, 8), rng(2, 9)
    how = 'Count the equal parts. Then write the total.'
    return [pic(f'What is the equation? □a = {w}', a, 'g5BM', str(w), [['a', 1, 1]] * a, say=f'The equation is / □a = {w}.', how=how),
            pic(f'What is the equation? {b}y + □ = {b * v + c}', c, 'g5BM', str(b * v + c), [['y', 1, 1]] * b + [[str(c), .7, 2]], say=f'The missing number / is □.', how='Find the part that is not y.'),
            ask(f'n times {m} is {m * n}. □n = {m * n}', m), ask(f'n times {p}, add {q}: {p}n + □ = {p * x + q}', q)]


def form_expr():
    L = pick('ykmpt', 4)
    a, b = rng(2, 9), rng(2, 4)
    c, d = rng(2, 4), rng(1, 4)
    e, f = rng(2, 4), rng(3, 9)
    k = rng(2, 5)
    g, h = pick(['+', '−'], 2)
    return [ask(f'{a} {"more" if g == "+" else "less"} than {L[0]}', f'{L[0]} {g} {a}'), ask(f'{k} times {L[1]}' if k > 2 else f'Double {L[1]}', f'{k}{L[1]}'),
            pic(f'What is the expression? □x + {d}', c, 'g5Cubes', c, d, say=f'The expression is / □x + {d}.', how='A cube is x. A small square is 1.'),
            ask(f'{e}{L[2]} + {f} + {L[2]} + {L[2]} = □{L[2]} + {f}', e + 2)]


def formula():
    t = rng(3, 12)
    a, b, h = rng(3, 8), rng(2, 9), rng(2, 7)
    l = one((8, 'spider', 'legs'), (4, 'cat', 'legs'), (6, 'ant', 'legs'), (4, 'car', 'wheels'))
    j, v, d = rng(5, 9), rng(2, 9), rng(2, 4)
    return [ask(f'P = 4t. t = {t}. P = □', 4 * t), ask(f'1 {l[1]} has {l[0]} {l[2]}. {l[2][0].upper()} = □{l[1][0]}', l[0]),
            ask(f'c = {a}h + {b}. h = {h}. c = □', a * h + b), ask(f'QR {j} to join, QR {d} a visit. {v} visits: QR □', j + d * v)]


def subst():
    a, m, d = rng(3, 9), rng(2, 5), rng(1, 9)
    x, y = one(8, 9, 10, 11), rng(3, 9)
    b, n = rng(2, 9), rng(3, 8)
    p, q, r = rng(2, 5), rng(2, 4), rng(15, 20)
    return [ask(f'x = {x}. x + {y} = □', x + y), ask(f'a = {b}. {n}a = □', b * n), ask(f'a = {a}. {m}a + {d} = □', a * m + d), ask(f'm = {p}. {r} − {q}m = □', r - p * q)]


def eq1():
    a, x = rng(2, 9), rng(3, 9)
    c, m = rng(2, 9), rng(3, 9)
    y, b = rng(4, 12), rng(5, 9)
    d, q = rng(2, 5), rng(3, 9)
    return [ask(f'x + {a} = {a + x}. x = □', x), ask(f'{m}c = {m * c}. c = □', c), ask(f'n + {b} = {y + b}. n = □', y), ask(f'q ÷ {d} = {q}. q = □', d * q)]


def eq_bar():
    a, x = rng(3, 9), rng(4, 9)
    m, n = rng(3, 8), rng(3, 9)
    b, y = rng(3, 8), rng(6, 12)
    d, z = rng(2, 5), rng(3, 9)
    return [pic(f'What is n? n = □', x, 'g5BM', str(a + x), [['n', x, 1], [str(a), a, 2]], say='n is / □.', how=f'n + {a} = {a + x}. Subtract {a}.'),
            ask(f'{m} × n = {m * n}. n = □', n), ask(f'n − {b} = {y}. n = □', y + b), ask(f'n ÷ {d} = {z}. n = □', d * z)]


def eq2():
    m, x, d = rng(2, 5), rng(3, 9), rng(1, 9)
    n, y, e = rng(2, 5), rng(2, 9), rng(1, 9)
    p, z, f = rng(2, 5), rng(3, 9), rng(2, 9)
    q, w, g = rng(2, 5), rng(3, 9), rng(1, 9)
    return [ask(f'{m}s + {d} = {m * x + d}. {m}s = □', m * x), ask(f'{n}x + {e} = {n * y + e}. x = □', y), ask(f'{p}b + {f} = {p * z + f}. b = □', z), ask(f'{q}t − {g} = {q * w - g}. t = □', w)]


def unknowns():
    b, d = rng(4, 12), rng(3, 9)
    c, e = rng(5, 15), rng(2, 8)
    p = rng(4, 12)
    return [pic('What is b? b = □', b, 'g5Two', d, 2 * b + d, say='b is / □.', how='Take away the extra. Then halve.'),
            ask(f'b = {b}. a is {d} more. a = □', b + d),
            pic('What is b? b = □', c, 'g5Two', e, 2 * c + e, say='b is / □.', how='Take away the extra. Then halve.'),
            pic('What is b? b = □', p, 'g5Two', 0, 3 * p, '', '', 1, say='b is / □.', how='a is double b: 3 equal parts.')]


def brackets():
    a, b, c, d = rng(2, 5), rng(2, 6), rng(6, 10), rng(2, 5)
    e, f, g, h = rng(3, 6), rng(2, 4), rng(2, 5), rng(1, 9)
    i, j, k = rng(3, 9), rng(2, 5), rng(2, 5)
    x = j * k
    y = rng(2, 5)
    m, n = rng(6, 9), rng(1, 4)
    return [ask(f'{m} + (10 − {i})', m + 10 - i), ask(f'{a} × [{b} + ({c} − {d})]', a * (b + c - d)),
            ask(f'[({e} + {f}) × {g}] − {h}' if (e + f) * g > h else f'[({e} + {f}) × {g}] + {h}', (e + f) * g + (-h if (e + f) * g > h else h)), ask(f'{x * y} ÷ [{j} × ({k + n} − {n})]', y)]


def order_ops():
    a, b, c = rng(3, 9), rng(2, 9), rng(2, 5)
    d, e, f = rng(2, 6), rng(2, 5), rng(1, 5)
    g, h, i = rng(15, 25), rng(2, 5), rng(2, 5)
    j, k, m = rng(9, 15), rng(2, 6), rng(2, 7)
    return [ask(f'{a} + {b} × {c}', a + b * c), ask(f'{d} × ({e} + {f})', d * (e + f)), ask(f'{g} − {h * i} ÷ {h}', g - i), ask(f'{j} − {k} + {m}', j - k + m)]


def words_expr():
    def big(): return rng(12, 95) * 10 + rng(1, 9), rng(12, 48)
    a, b, c, d = big(), big(), rng(3, 9), rng(3, 9)
    e, f, g = rng(4, 9), rng(4, 9), rng(2, 6)
    h, i, j = rng(9, 15), rng(2, 7), rng(2, 6)
    return [ask(f'Add {e} and {f}, then × {g}: □ × ({e} + {f})', g), ask(f'Subtract {i} from {h}, then × {j}: {j} × (□ − {i})', h),
            ask(f'{c} × ({a[0]} + {a[1]}) is □ times {a[0]} + {a[1]}', c), ask(f'□ × ({b[0]} − {b[1]}) is {d} times {b[0]} − {b[1]}', d)]


def arithmetic():
    a, b, c = rng(3, 9), rng(2, 6), rng(2, 5)
    d, e, f = rng(18, 30), rng(2, 5), rng(2, 5)
    g, h = rng(52, 89), one(12, 14, 23, 25, 31, 34)
    i, j = no10(21, 49), rng(3, 8)
    return [ask(f'({a} + {b}) × {c}', (a + b) * c), ask(f'{d} − {e} × {f}', d - e * f), ask(f'{N(g / 10)} − {N(h / 10)}', (g - h) / 10), ask(f'{i} × {j}', i * j)]


# ---- fractions
def fr2(L):
    a, b, o, c, d, m = one(*L)
    z = calc(Q(a, b), o, Q(c, d)) * m
    return [f'{a}/{b} {o} {c}/{d} = □/{m}', str(z)]


def fr_sets(plus, minus, both=True):
    P, S = [(a, b, '+', c, d, lcm(b, d)) for a, b, c, d in plus], [(a, b, '−', c, d, lcm(b, d)) for a, b, c, d in minus]
    return lambda: until(lambda: [fr2(P[:len(P) // 2]), fr2(S[:len(S) // 2]), fr2(P[len(P) // 2:]), fr2(S[len(S) // 2:])], lambda s: len({x[0] for x in s}) == 4)


any_two = fr_sets([(1, 2, 1, 3), (1, 2, 1, 5), (1, 2, 2, 5), (1, 3, 1, 5), (2, 5, 1, 3), (3, 5, 1, 4), (1, 6, 1, 4), (1, 6, 3, 4), (2, 3, 1, 4), (3, 4, 1, 6), (1, 5, 1, 4), (2, 5, 1, 4)],
                  [(1, 2, 1, 3), (1, 2, 1, 5), (2, 3, 1, 2), (3, 5, 1, 2), (4, 5, 1, 2), (3, 4, 1, 3), (3, 4, 2, 3), (3, 4, 1, 5), (4, 5, 1, 3), (4, 5, 3, 4), (2, 3, 1, 4), (5, 6, 3, 4)])
simple_two = fr_sets([(1, 2, 1, 6), (1, 2, 1, 10), (1, 2, 3, 8), (2, 5, 3, 10), (3, 5, 1, 10), (1, 4, 3, 8), (2, 3, 1, 6), (1, 4, 5, 12), (2, 3, 1, 12), (1, 3, 5, 12)],
                     [(1, 2, 1, 4), (1, 2, 3, 8), (3, 4, 1, 8), (2, 3, 1, 6), (5, 6, 1, 3), (4, 5, 3, 10), (7, 10, 2, 5), (5, 8, 1, 2), (7, 8, 3, 4), (11, 12, 3, 4), (5, 12, 1, 4), (11, 12, 2, 3)])


def mixed_add():
    L = pick([(1, 2, 1, 4), (1, 2, 1, 6), (1, 2, 2, 5), (1, 4, 2, 3), (1, 3, 2, 5), (3, 8, 1, 4), (1, 3, 1, 5), (1, 5, 1, 2), (1, 6, 1, 4), (3, 10, 1, 2), (1, 4, 1, 5)], 3)
    B = one((1, 2, 3, 4), (2, 3, 1, 2), (3, 4, 5, 8), (4, 5, 1, 2), (5, 6, 1, 2), (7, 10, 2, 5))
    out = []
    for a, b, c, d in L + [B]:
        w, v = rng(1, 5), rng(1, 4)
        out.append([f'{w} {a}/{b} + {v} {c}/{d}', M(w + v + Q(a, b) + Q(c, d))])
    return out


def mixed_sub():
    L = pick([(1, 2, 1, 4), (3, 4, 1, 2), (2, 3, 1, 6), (5, 6, 1, 3), (7, 8, 1, 2), (3, 5, 1, 10), (4, 5, 1, 2), (3, 4, 1, 8), (2, 3, 1, 2)], 3)
    B = one((1, 4, 1, 2), (1, 3, 5, 6), (1, 2, 3, 4), (1, 5, 1, 2), (1, 8, 1, 2), (1, 6, 1, 2))
    out = []
    for a, b, c, d in L + [B]:
        v = rng(1, 3)
        w = v + rng(1, 4) + ((a, b, c, d) == B)
        out.append([f'{w} {a}/{b} − {v} {c}/{d}', M(w - v + Q(a, b) - Q(c, d))])
    return out


def multi_frac():
    a, b, c, d = one((1, 4, 1, 3), (2, 5, 1, 2), (1, 2, 1, 3), (1, 3, 1, 5), (3, 5, 1, 4), (1, 6, 1, 2))
    e, f, g, h = one((3, 4, 1, 2), (2, 3, 1, 2), (5, 6, 1, 2), (4, 5, 1, 2), (3, 4, 1, 3), (7, 8, 1, 4))
    x, y, z = one((1, 2, 1), (2, 3, 1), (3, 2, 4), (4, 1, 2), (1, 4, 2), (3, 4, 2))
    w, n, m = rng(2, 7), *one((1, 2), (1, 4), (3, 4), (1, 3), (2, 3), (2, 5), (3, 5))
    s = [Q(v, 8) for v in (x, y, z)]
    T = one(8, 10, 12)
    v = rng(1, 3)
    return [[f'{a}/{b} + {c}/{d}', M(Q(a, b) + Q(c, d))], [f'{e}/{f} − {g}/{h}', M(Q(e, f) - Q(g, h))],
            [f'{M(s[0])} + {M(s[1])} − {M(s[2])}', M(s[0] + s[1] - s[2])], [f'{T} − {w} {n}/{m}', M(T - w - Q(n, m))]]


def cmp_den():
    L = [(2, 3, 3, 4), (3, 5, 7, 10), (5, 6, 7, 12), (2, 3, 4, 5), (3, 4, 5, 8), (1, 2, 3, 8), (2, 3, 5, 6), (1, 2, 4, 10), (3, 4, 7, 12), (2, 5, 3, 10), (4, 5, 7, 10), (5, 8, 1, 2), (1, 3, 5, 12), (3, 4, 9, 12), (4, 6, 2, 3), (4, 5, 8, 10), (1, 2, 5, 10), (4, 9, 1, 3), (1, 4, 3, 8)]

    def row(a, b, c, d):
        x, y = Q(a, b), Q(c, d)
        return [f'{a}/{b} □ {c}/{d}', '<' if x < y else '>' if x > y else '=']
    L = [x for x in L if x not in ((2, 3, 3, 4), (3, 4, 5, 8), (1, 2, 3, 8))]
    return until(lambda: [row(*x) for x in pick(L)], lambda s: len({x[1] for x in s}) == 3)


def cmp_num():
    def row():
        n = rng(1, 5)
        a, b = pick(range(n + 1, 12), 2)
        return [f'{n}/{a} □ {n}/{b}', '>' if a < b else '<']

    def two():
        a, b, c, d = one((3, 7, 6, 11), (2, 5, 4, 9), (1, 3, 2, 7), (2, 3, 4, 7), (1, 4, 2, 9), (3, 4, 6, 7), (2, 9, 4, 15), (3, 5, 6, 11))
        return [f'{a}/{b} □ {c}/{d}', '>' if Q(a, b) > Q(c, d) else '<']
    return until(lambda: [row(), row(), row(), two()], lambda s: 2 <= sum(x[1] == '<' for x in s) < 4 and s[0][0][0] != s[1][0][0])


def f_dec(hard=0):
    a = one((1, 2), (2, 5), (3, 5), (1, 5), (3, 10), (7, 10), (9, 10))
    b = one(*[n for n in range(2, 60) if n % 10 and n not in (3, 9)])
    c = one((3, 20), (7, 20), (9, 20), (11, 20), (13, 20), (6, 25), (7, 25), (9, 25), (1, 4), (3, 4), (9, 50), (13, 50), (21, 50))
    d, e = one((86, 200), (124, 200), (62, 200), (212, 400), (28, 200), (142, 200)), one((3, 500), (12, 500), (41, 500), (111, 500), (213, 500), (62, 500))
    return [ask(f'{a[0]}/{a[1]} = □', a[0] / a[1]), ask(f'{b}/100 = □', b / 100), ask(f'{c[0]}/{c[1]} = □/100', 100 * c[0] // c[1]), ask(f'{d[0]}/{d[1]}', d[0] / d[1]) if R.random() < .5 else ask(f'{e[0]}/{e[1]}', e[0] / e[1])]


def f_div_int():
    def sh():
        n, k = rng(2, 5), rng(1, 4)
        b = rng(max(n * k + 1, 5), max(n * k + 3, 12))
        return [f'{n * k}/{b} ÷ {n}', f'{k}/{b}']

    def sp():
        b, n = one(3, 4, 5, 6, 7, 8), rng(2, 4)
        return [f'1/{b} ÷ {n}', f'1/{b * n}']
    return until(lambda: [sh(), sh(), sp(), sp()], lambda s: '6/7 ÷ 2' not in str(s) and '6/8 ÷ 3' not in str(s) and '8/9 ÷ 4' not in str(s) and '/19' not in str(s))


def f_div_any():
    def p(uni):
        b, n = rng(3, 9), rng(2, 5)
        a = 1 if uni else rng(2, b - 1)
        return [f'{a}/{b} ÷ {n}', f'{a}/{b * n}'] if a == 1 or (gcd(a, b) == 1 and gcd(a, n) == 1) else p(uni)
    return [p(1), p(1), p(0), p(0)]


def w_div_uf():
    def p(lo, hi): return rng(lo, hi), rng(2, 6)
    L = until(lambda: [p(2, 3), p(2, 4), p(3, 5), p(4, 6)], lambda L: len(set(L)) == 4)
    return [[f'{w} ÷ 1/{d}', str(w * d)] for w, d in L]


def simplify():
    def p(g):
        b = rng(2, 7)
        a = one(*[x for x in range(1, b) if gcd(x, b) == 1])
        return [f'{a * g}/{b * g} = □/{b}', str(a)]
    G = [2, one(2, 3), one(3, 4, 5), one(5, 6, 10)]
    return [p(g) for g in G]


def f_line():
    d1, d2 = pick([4, 5, 6, 8, 10], 2)
    n1, n2 = (one(*[x for x in range(1, d) if gcd(x, d) == 1]) for d in (d1, d2))   # one name only
    b, m = one((3, 2), (4, 2), (5, 2), (2, 4), (3, 3), (2, 3))
    a = one(*[x for x in range(1, b) if gcd(x, b) == 1])
    c, e, g = one((6, 10, 2), (4, 10, 2), (2, 8, 2), (6, 8, 2), (4, 6, 2), (3, 9, 3), (3, 6, 3), (4, 8, 4), (2, 6, 2))
    say = 'The point is at / □.'
    how = 'Count the parts from 0 to 1. Then count to the point.'
    return [pic('What fraction is the point?', f'{n1}/{d1}', 'g5FL', n1, d1, '', say=say, how=how), pic('What fraction is the point?', f'{n2}/{d2}', 'g5FL', n2, d2, '', say=say, how=how),
            pic(f'What fraction is the same?', f'{a * m}/{b * m}', 'g5FL', a, b, f'{a}/{b}', [a * m, b * m, '?'], say='The same point is / □.', how='Count the parts on the second line.'), [f'{c}/{e} = □/{e // g}', str(c // g)]]


def fdp():
    p, q = pick([n for n in range(11, 98) if n % 10], 2)
    s, t = rng(2, 8), rng(1, 9)
    a, b = one((1, 5), (2, 5), (3, 5), (4, 5), (1, 4), (3, 4), (1, 2), (3, 20), (7, 20), (9, 20), (3, 10), (7, 10))
    return [ask(f'{p}% = □/100', p), ask(f'{q}% as a decimal = □', q / 100), ask(f'{N(t / 10)} = □%', t * 10), ask(f'{a}/{b} = □%', 100 * a // b)]


def f_pct():
    T = [n for n in (1, 2, 3, 6, 7, 8)]
    a, b, c, d = one(*T), one(1, 2, 4), one((1, 4), (3, 4), (1, 2)), one((3, 20), (7, 20), (9, 20), (11, 20), (13, 20), (3, 25), (6, 25), (9, 25), (7, 50), (9, 50), (21, 50))
    return [ask(f'{a}/10 = □%', a * 10), ask(f'{b}/5 = □%', b * 20), ask(f'{c[0]}/{c[1]} = □%', 100 * c[0] // c[1]), ask(f'{d[0]}/{d[1]} = □%', 100 * d[0] // d[1])]


def f_area():
    P = [(1, 2, 1, 4), (1, 3, 1, 3), (1, 2, 1, 5), (1, 4, 1, 3), (2, 3, 1, 4), (3, 4, 1, 3), (2, 5, 1, 2), (3, 4, 1, 2), (2, 3, 2, 3), (4, 5, 1, 2), (3, 5, 1, 3), (3, 4, 3, 4), (2, 5, 2, 3)]
    a, b = sorted(pick(P, 2), key=lambda q: q[0] * q[2])
    c, d = sorted(pick([p for p in P if p not in (a, b)], 2), key=lambda q: q[1] * q[3])

    def p(a, b, c, d): return pic('What fraction is orange? □', f'{a * c}/{b * d}', 'g5FRect', a, b, c, d, say='The orange area is / □.', how='Orange parts over all the parts.')
    return [p(*a), p(*b), [f'{c[0]}/{c[1]} × {c[2]}/{c[3]}', f'{c[0] * c[2]}/{c[1] * c[3]}'], [f'{d[0]}/{d[1]} × {d[2]}/{d[3]}', f'{d[0] * d[2]}/{d[1] * d[3]}']]


def f_of(hard=1):
    def p(D, hi):
        b = one(*D)
        a, k = rng(2, b - 1) if b > 2 else 1, rng(4, hi)
        return b, a, b * k
    b, w = one(3, 4, 5, 6, 8), rng(3, 9)
    L = [(b, 1, b * w), p([3, 4, 5], 9), p([5, 6, 8], 9)]
    c = one(4, 5, 10)
    L.append((c, rng(2, c - 1), c * one(20, 30, 40, 50)))
    return [ask(f'{a}/{b} of {w}', w // b * a) for b, a, w in L]


def f_whole():
    b, p = rng(3, 6), rng(4, 9)
    c, q = rng(5, 9), one(10, 20, 30)
    d, r = one((2, 3), (2, 5), (3, 4), (3, 5)), rng(4, 9)
    e, s = one((3, 8), (5, 8), (5, 6), (4, 5), (3, 10)), rng(3, 8)
    return [ask(f'1/{b} of □ children = {p}', b * p), ask(f'1/{c} of □ children = {q}', c * q), ask(f'{d[0]}/{d[1]} of □ children = {d[0] * r}', d[1] * r), ask(f'{e[0]}/{e[1]} of □ children = {e[0] * s}', e[1] * s)]


def f_as_div():
    a, b = until(lambda: (rng(2, 6), rng(5, 9)), lambda x: x[0] < x[1] and gcd(*x) == 1)
    c, d = until(lambda: (rng(2, 7), rng(4, 9)), lambda x: x[0] < x[1] and x != (a, b) and gcd(*x) == 1)
    e = one((1, 5), (2, 5), (3, 5), (1, 4), (1, 2), (3, 10), (7, 10))
    n, m = until(lambda: (rng(5, 17), rng(2, 5)), lambda x: gcd(*x) == 1 and x[0] > x[1] and x != (7, 3))
    return [[f'{a} ÷ {b}', f'{a}/{b}'], [f'{c}/{d} = {c} ÷ □', str(d)], ask(f'{e[0]}/{e[1]} = □', e[0] / e[1]), [f'{n} ÷ {m}', M(Q(n, m))]]


def f_mixed():
    a, b, c = one((1, 4, 2), (1, 5, 3), (1, 6, 4), (1, 8, 4), (1, 5, 2), (2, 9, 3), (1, 7, 3))
    d, e, f, g = one((3, 4, 1, 2), (1, 2, 3, 5), (2, 3, 2, 5), (1, 3, 3, 4), (4, 5, 1, 2), (1, 4, 2, 5))
    h, i, j, k = one((1, 5, 2, 5, ), (2, 7, 1, 7), (1, 9, 4, 9), (3, 8, 2, 8), (2, 5, 2, 5), (1, 6, 4, 6))
    n = rng(2, 4)
    p, q, r, s, m = one((1, 5, 2, 5, 2), (2, 7, 3, 7, 3), (1, 4, 2, 4, 2), (2, 9, 2, 9, 3), (1, 7, 2, 7, 4), (2, 5, 1, 5, 4))
    return [[f'{h}/{i} + {j}/{k}', M(Q(h, i) + Q(j, k))], [f'{d}/{e} × {f}/{g}', M(Q(d, e) * Q(f, g))], [f'{a}/{b} + {a}/{b} × {c}', M(Q(a, b) * (1 + c))], [f'({p}/{q} + {r}/{s}) × {m}', M((Q(p, q) + Q(r, s)) * m)]]


def scaling():
    def p(k):
        b = rng(3, 9)
        a = b if k == '=' else rng(1, b - 1) if k == '<' else b + rng(1, 3)
        n = rng(4, 9)
        return [f'{a}/{b} × {n} □ {n}', k]
    L = pick(['<', '>', '=', one('<', '>')])
    return [p(k) for k in L]


def f_x_f():
    P = pick([(1, 2, 1, 4), (1, 3, 1, 5), (1, 2, 1, 6), (1, 4, 1, 5), (1, 3, 1, 3)], 1) + pick([(3, 4, 1, 5), (2, 3, 1, 5), (3, 5, 1, 2), (2, 5, 1, 3), (3, 4, 3, 5), (2, 3, 4, 5), (2, 5, 2, 3), (5, 6, 1, 2)], 2)
    s = one((1, 2, 2, 3), (2, 3, 3, 4), (3, 4, 2, 3), (2, 5, 1, 4), (2, 5, 5, 6), (1, 3, 3, 5), (4, 5, 1, 2))
    return [[f'{a}/{b} × {c}/{d}', M(Q(a * c, b * d))] for a, b, c, d in P + [s]]


def f_x_int():
    def p(lo, hi):
        b = rng(4, 9)
        a, n = rng(2, b - 1), rng(2, 5)
        return p(lo, hi) if not lo < a * n / b < hi or gcd(a * n, b) > 1 else [a, b, n]
    a, b, n = p(0, 1) if R.random() < .5 else (1, rng(5, 9), rng(2, 4))
    c, d = p(1, 2), p(1, 4)
    w, m = rng(1, 3), one(3, 5, 4)
    f = one((1, 2), (1, 3), (1, 4), (1, 5))
    return [[f'{a}/{b} × {n}', M(Q(a * n, b))], [f'{c[0]}/{c[1]} × {c[2]} = □/{c[1]}', str(c[0] * c[2])], [f'{d[0]}/{d[1]} × {d[2]}', M(Q(d[0] * d[2], d[1]))], [f'{w} {f[0]}/{f[1]} × {m}', M((w + Q(*f)) * m)]]


# ---- decimals and place value
def D(lo, hi, k):
    """a decimal with k places, its last digit not 0"""
    n = until(lambda: rng(int(lo * 10 ** k), int(hi * 10 ** k)), lambda n: n % 10)
    return n, dec(n, k)


def places(a, b): return [str(a).split('.')[1], str(b).split('.')[1]]


def dcols(kind, op=None):
    """kind 'mix': 1 and 2 places; 'same': the same number of places. op: + or − or both"""
    def one_sum(o, x, ka, kb):
        def ok(q):
            (m, a), (n, b) = q
            p = max(ka, kb)
            A, B = [f'{v:.{p}f}'.replace('.', '')[-(p + 1):] for v in (a, b)]
            if o == '−' and a <= b + .5:
                return False
            carry = sum((int(i) + int(j) > 9) if o == '+' else int(i) < int(j) for i, j in zip(A, B))
            return carry == x
        (m, a), (n, b) = until(lambda: (D(2, 9.9, ka), D(1, 6.9, kb)), ok)
        return ex(a, o, b)
    O = [op] * 4 if op else ['+', '−', '+', '−']
    K = [(1, 2), (2, 1), (2, 1), (1, 2)] if kind == 'mix' else [(1, 1), (2, 2), (2, 2), (2, 2)]
    if op == '−' and kind == 'mix':
        K = [(2, 1), (2, 1), (1, 2), (2, 1)]
    X = [0, 0, 1, 1]
    return lambda: [one_sum(o, 1 if o == '−' and k == (1, 2) else x, *k) for o, k, x in zip(O, K, X)]


def ints():
    def p(o, x):
        def ok(q):
            a, b = q
            c = sum((int(i) + int(j) > 9) if o == '+' else int(i) < int(j) for i, j in zip(str(a), str(b)))
            return c == x and str(a)[0] > str(b)[0] and (o == '−' or int(str(a)[0]) + int(str(b)[0]) < 10) and int(str(a)[-1]) + int(str(b)[-1]) not in ((0,) if o == '+' else ())
        a, b = until(lambda: (rng(31000, 88000), rng(11000, 56000)), ok)
        return ex(a, o, b)
    n = rng(40, 90) * 1000 + rng(2, 9) * 100 + rng(11, 98)
    m = one(20000, 30000)
    return [p('+', 0), p('−', 0), p('+', 1), ex(n, '−', m - 1)]


def cmp_ints():
    def close(n):
        a = digits(n)
        s = list(str(a))
        i = rng(1, 3)
        j = i + 1
        s[i], s[j] = s[j], s[i]
        return a, int(''.join(s))
    a, b = digits(5), digits(6)
    L = [(a, b) if str(a)[0] > str(b)[0] or R.random() < .5 else (b, a), close(6), close(7), close(7)]
    return [[f'{N(x)} □ {N(y)}', '<' if x < y else '>'] for x, y in L]


def ten_times():
    a, b, c = pick(range(2, 10), 3)
    z = one(100, 10, 1000)
    d, e = pick(range(2, 10), 2)
    return [ask(f'{N(a * z)} is □ times {N(a * z / 10)}', 10), ask(f'10 × 0.0{b} = □', b / 10), ask(f'1/10 of {c}', c / 10), ask(f'The {d} in {N(e * 10 + d / 10)} is worth □', d / 10) if R.random() < .5 else ask(f'The {d} in {N(e * 100 + d * 10 + 1)} is worth □', d * 10)]


def d_words():
    a = digits(3)
    w, h = rng(2, 9), no10(12, 98)
    v, t = rng(2, 9), digits(3)
    x, y, z = pick(range(1, 10), 3)
    return [ask(f'{a} thousandths = □', a / 1000), ask(f'{w} and {h} hundredths = □', w + h / 100), ask(f'{N(v + t / 1000)} = {v} and □ thousandths', t), ask(f'{N(x + y / 10 + z / 100)} = {x} + □ + {N(z / 100)}', y / 10) if R.random() < .5 else ask(f'{x} + {N(y / 10)} + {N(z / 1000)} = □', x + y / 10 + z / 1000)]


def pv_dec():
    def p(i):
        d = pick(range(1, 10), 5)
        n = d[0] * 10 + d[1] + d[2] / 10 + d[3] / 100 + d[4] / 1000
        v = [10, 1, .1, .01, .001][i]
        return ask(f'The {d[i]} in {N(n)} is worth □', d[i] * v)
    t, u, h = pick(range(2, 10), 3)
    return [p(one(0, 1)), p(2), p(3), ask(f'{t} tens, {u} ones, {h} tenths = □', t * 10 + u + h / 10)]


def pv_1():
    a, b, c, d, e, f, g, h = [rng(2, 9) for _ in range(8)]
    u = one(('1 tenth', 'hundredths'), ('1 hundredth', 'thousandths'), ('1 one', 'tenths'))
    x = [a / 10, b / 100, c / 1000]
    i = rng(0, 2)
    n = a * 100 + b * 10 + c
    return [ask(f'{d} tenths, {e} hundredths = □', d / 10 + e / 100), ask(f'{u[0]} = □ {u[1]}', 10), ask(f'{N(n / 1000)} = ' + ' + '.join('□' if j == i else N(v) for j, v in enumerate(x)), x[i]), ask(f'{g} hundredths, {h} thousandths = □', g / 100 + h / 1000)]


def shift(kind):
    def go():
        a, b = no10(12, 98), digits(3)
        c, d = no10(12, 98), one(2, 4, 5, 6, 7, 8, 9)
        if kind == 'x':
            return [ex(d / 10, '×', 10), ex(a / 10, '×', 100), ex(b / 100, '×', 100), ex(c / 10, '×', 1000)]
        if kind == 'd':
            return [ex(a * 10, '÷', 10), ex(b, '÷', 10), ex(b + 1, '÷', 100), ex(c / 10, '÷', 10) if R.random() < .5 else ex(a * 10, '÷', 1000)]
        if kind == 'p':
            return [ex(b, '×', 100), ex(a * 1000, '÷', 100), ask(f'{c} × □ = {N(c * one(10, 100, 1000))}', 0), ask(f'{N(digits(4) * 10)} ÷ 10', 0)]
        if kind == 'miss':
            return [ask(f'{N(a / 10)} × □ = {N(a * 10)}', 100), ask(f'{c} ÷ □ = {N(c / 10)}', 10) if R.random() < .5 else ask(f'{c} ÷ □ = {N(c / 100)}', 100), ask(f'□ ÷ 10 = {N(b / 100)}', b / 10), ask(f'□ ÷ 100 = {N(b / 1000)}', b / 10)]
        E = '¹²³'

        def p(n, o, k): return ask(f'{N(n)} {o} 10{E[k - 1]}', n * 10 ** k if o == '×' else n / 10 ** k)
        return [p(d, '×', rng(2, 3)), p(a / 10, '×', rng(1, 3)), p(c * 10, '÷', rng(1, 2)), p(rng(12, 98), '÷', rng(2, 3))]

    def fix(s):   # the missing powers are worked out from the numbers
        out = []
        for t, a in s:
            if a == '0' and '□' in t:
                l, r = t.split(' = ')
                a = N(float(r.replace(',', '')) / float(l.split(' ')[0].replace(',', '')))
            elif a == '0':
                a = N(float(t.split(' ')[0].replace(',', '')) / 10)
            out.append([t, a])
        return out
    return lambda: fix(go())


def d_div_d():
    def p():
        b, n = rng(2, 9), rng(2, 9)
        return b, n
    (b, n), (c, m) = until(lambda: (p(), p()), lambda x: x[0] != x[1])
    w = one((1, 5), (2, 5), (3, 5), (1, 2), (4, 5), (4, 8), (2, 4))
    h = one(12, 15, 21, 11, 13)
    k = rng(2, 4)
    return [ex(b * 2 / 10, '÷', b / 10), ex(w[0], '÷', w[1] / 10), ex(c * m / 10, '÷', c / 10) if m > 2 else ex(c * 6 / 10, '÷', c / 10), ex(h * k / 100, '÷', h / 100)]


def d_div_i():
    n = rng(2, 4)
    a = [rng(1, 9 // n) for _ in range(2)]
    m = rng(2, 3)
    b = [rng(1, 9 // m) for _ in range(3)]
    c, q = rng(3, 9), rng(3, 9)
    d = one(3, 4, 5, 6)
    z = until(lambda: digits(3), lambda z: z % 10 and 2 < z * d / 100 < 10 and int(str(z * d)[0]) % d and len(str(z * d)) == 3 and z // 100 < 3)
    return [ex((a[0] * 10 + a[1]) * n / 10, '÷', n), ex((b[0] * 100 + b[1] * 10 + b[2]) * m / 100, '÷', m), ex(c * q / 10, '÷', c), ex(z * d / 100, '÷', d)]


def d_ctx():
    U = pick(['bananas', 'books', 'boxes', 'cups', 'bags', 'pencils'], 4)
    n, p = rng(3, 8), rng(2, 9)
    m, q = rng(3, 6), rng(2, 8)
    k, r = rng(3, 6), rng(11, 25)
    j, s = rng(2, 4), one(125, 150, 220, 310, 105, 210)
    return [ask(f'1 table is {N(p / 10)} m. {n} tables = □ m', n * p / 10), ask(f'{m} marbles: {N(m * q / 10)} g. 1 marble = □ g', q / 10), ask(f'1 banana is {N(r / 100)} kg. {k} bananas = □ kg', k * r / 100), ask(f'{j} pens cost QR {j * s / 100:.2f}. 1 pen = QR □', f'{s / 100:.2f}')]


def d_x_d():
    a, b = rng(2, 5), rng(2, 5)
    c, d = rng(6, 9), rng(3, 9)
    e, f = one(11, 12, 13, 21, 22, 23, 31), rng(2, 3)
    g, h = one(15, 25, 14, 16, 24, 32), rng(2, 4)
    return [ex(a / 10, '×', b / 10), ex(c / 10, '×', d / 10), ex(e / 10, '×', f / 10), ex(g / 10, '×', h / 10)]


def d_x_i():
    a, b, c, d = rng(3, 9), rng(3, 9), rng(3, 9), rng(3, 9)
    e, f = one(11, 12, 13, 21, 22, 23, 31, 32), rng(2, 3)
    g, h = one(103, 104, 205, 114, 126, 215, 213, 324), rng(2, 4)
    return [ex(a / 10, '×', b), ex(e / 10, '×', f), ex(c / 100, '×', d), ex(g / 100, '×', h)]


def ord_fdp():
    def cm():
        a, b = one((1, 2), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5), (3, 10), (7, 10), (7, 20))
        h = 100 * a // b
        p = one(a * 10 + b if a * 10 + b != h else h + 5, h + one(-5, 5), h + one(-10, 10), h)
        return [f'{a}/{b} □ {p}%', '<' if h < p else '>' if h > p else '=']

    def dp():
        t, p = rng(1, 9), no10(12, 95)
        return [f'{N(t / 10)} □ {p}%', '<' if t * 10 < p else '>']

    def least(w):
        a, b = one((1, 2), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5), (4, 5))
        L = [(f'{a}/{b}', 100 * a // b), (N(rng(1, 9) / 10), 0), (f'{no10(11, 95)}%', 0)]
        L = [L[0], (L[1][0], round(float(L[1][0]) * 100)), (L[2][0], int(L[2][0][:-1]))]
        if len({v for _, v in L}) < 3:
            return least(w)
        R.shuffle(L)
        z = (min if w == 'Smallest' else max)(L, key=lambda x: x[1])
        return [f'{w}: ' + ', '.join(x for x, _ in L), z[0]]
    return until(lambda: [ask(f'{N(digits(2) / 100)} = □ hundredths', 0), dp(), cm(), least(one('Smallest', 'Greatest'))], lambda s: 1)


def ord_fdp2():
    s = ord_fdp()
    n = digits(2)
    s[0] = ask(f'{N(n / 100)} = □ hundredths', n)
    return s


def rounding(kind):
    def go():
        if kind == 'int':
            a, b, c, d = [until(lambda k=k: digits(k), lambda x: x % 1000) for k in (5, 6, 6, 7)]
            return [[f'Round {N(n)} to the nearest {N(p)}', N((n + p // 2) // p * p)] for n, p in ((a, 1000), (b, 10000), (c, 100000), (d, 1000000))]
        a, b, c, d = no10(12, 98), digits(3), digits(3), digits(4)

        def r(n, k, w, j):   # n has k places; keep j
            z = 10 ** (k - j)
            return [f'Round {N(dec(n, k))} to the nearest {w}', N(dec((n + z // 2) // z * z, k))]
        return [r(a, 1, 'whole number', 0), r(b, 2, 'tenth', 1), r(c, 2, 'whole number', 0), r(d, 3, 'hundredth', 2)]
    return go


# ---- percents
def pct1():
    a, b, c, d = rng(4, 30) * 20, rng(3, 25) * 4, rng(12, 58) * 10, rng(2, 9) * 100
    return [ask(f'50% of {a} = □', a // 2), ask(f'10% of {c} = □', c // 10), ask(f'25% of {b} = □', b // 4), ask(f'1% of {d} = □', d // 100) if R.random() < .5 else ask(f'20% of {d} = □', d // 5)]


def pct_multi():
    a, p, b, c, d = rng(2, 9) * 100, one(20, 30, 40, 60, 70), rng(2, 9) * 20, rng(2, 9) * 40, rng(2, 9) * 1000
    return [ask(f'{p}% of {a} = □', a * p // 100), ask(f'15% of {b} = □', b * 15 // 100), ask(f'75% of {c} = □', c * 3 // 4), ask(f'99% of {N(d)} = □', d * 99 // 100)]


def pct_bar():
    a, b, c, d = [rng(2, 9) * 10 for _ in range(4)]
    p, q = pick([20, 30, 40, 60, 70, 80, 90], 2)
    e = rng(3, 12) * 4
    m = p // 10
    return [ask(f'10% of {a} = □', a // 10), pic(f'What is {p}% of {b}? □', b * p // 100, 'g5BM', str(b), [['10%', 1, 1 if i < m else 0] for i in range(10)], say=f'{p}% of {b} / is □.', how='Find 10% first. Then count the parts.'),
            ask(f'{q}% of {c} = □', c * q // 100), ask(f'25% of {e} = □', e // 4)]


def pct_whole():
    a, b, c = rng(3, 9) * 10, rng(3, 40), one(12, 15, 20, 25, 30, 40, 50)
    p, u = one(20, 30, 40, 60), rng(3, 9)
    return [ask(f'50% of □ = {a}', 2 * a), ask(f'10% of □ = {b}', 10 * b), ask(f'25% of □ = {c}', 4 * c), ask(f'{p}% of □ = {p // 10 * u}', 10 * u)]


def pct_pie():
    def two(p, t):
        return pic('How many chose blue? □', t * p // 100, 'g5Pie', [p, 100 - p], [f'blue|{p}%', f'{100 - p}%'], say='□ children / chose blue.', how=f'{t} children in all. Find 10% first.')
    T = one(60, 80, 120, 160, 180)
    U = one(60, 80, 120, 140, 160, 300)
    p, q = one(50, 25), one(20, 30, 40)
    w = rng(5, 11)
    x, y, z = one((40, 30, 30), (50, 30, 20), (60, 30, 10), (50, 40, 10))

    def P(t, p, q=0):
        g = [p, 100 - p] if not q else [p, q, 100 - p - q]
        return pic(f'{t} children. How many blue? □', t * p // 100, 'g5Pie', g, [f'blue|{p}%'] + [f'{v}%' for v in g[1:]], say='□ children / chose blue.', how='Find 10% of the total first.')
    v = rng(6, 20)
    return [P(T, p), P(U, q), P(100 if U != 100 else 50, x, y), pic('What is the total? □', v * 10 if q == 20 else v * 4, 'g5Pie', [10, 90] if q == 20 else [25, 75], [f'10%|{v}' if q == 20 else f'25%|{v}', ''], say='The total is / □.', how='How many of this part make 100%?')]


def pct_shade():
    a, b = pick([n for n in range(12, 96) if n not in (54, 49, 38)], 2)
    n = one(4, 5, 10)
    k = rng(1, n - 1)
    m = one(*[x for x in (4, 5, 10) if x != n])
    j = rng(1, m - 1)
    if (k, n) == (2, 5):
        k = 3
    if (j, m) == (2, 5):
        j = 4
    s = 'It is / □ percent.'
    return [pic('What percent is shaded? □%', a, 'grid', a, say=s, how='Count the parts out of 100.'), pic('What percent is not shaded? □%', 100 - b, 'grid', b, say=s, how='Take the shaded percent from 100%.'),
            pic('What percent is shaded? □%', 100 // n * k, 'g5Bar', n, k, say=s, how=f'1 part is 100% ÷ {n}.'), pic('What percent is not shaded? □%', 100 - 100 // m * j, 'g5Bar', m, j, say=s, how=f'1 part is 100% ÷ {m}.')]


# ---- whole numbers
def factors(n): return [i for i in range(1, n + 1) if n % i == 0]


def fac():
    a, b = pick([8, 9, 10, 12, 14, 15, 16, 18, 21, 27, 28], 2)
    f = factors(a)
    i = rng(1, len(f) - 2)
    c, d = until(lambda: (rng(3, 9), rng(3, 9)), lambda x: x[0] != x[1])
    g = factors(b)[1:-1]
    n = one(30, 36, 40, 42)
    x = one(*factors(n)[2:-2])
    y = one(*[k for k in range(3, 10) if n % k])
    z = one(x, y)
    return [ask(f'Factors of {a}: ' + ', '.join('□' if j == i else str(v) for j, v in enumerate(f)), f[i]), ask(f'{b} = {g[0]} × □', b // g[0]), ask(f'{c * d} = {c} × □', d), [f'Is {z} a factor of {n}?', 'yes' if n % z == 0 else 'no']]


def com_fac():
    P = pick([(6, 9), (4, 10), (6, 15), (9, 15), (10, 15), (8, 20), (12, 16), (12, 18), (16, 20), (18, 27), (20, 30), (8, 28), (14, 21), (10, 25), (16, 24), (12, 30)], 4)

    def p(a, b):
        c = [x for x in factors(a) if b % x == 0]
        return ask(f'Common factors of {a} and {b}: ' + ', '.join(map(str, c[:-1])) + ', □', c[-1])
    return [p(*x) for x in sorted(P, key=lambda x: (len([f for f in factors(x[0]) if x[1] % f == 0]), x))]


def com_mul():
    P = [(2, 3), (3, 4), (2, 5), (3, 5), (4, 5), (6, 9), (4, 10), (5, 6), (3, 7), (6, 10), (8, 12), (2, 7), (5, 7), (4, 7), (9, 12), (3, 8), (10, 15)]
    a, b, c = pick(P, 3)
    d = one((2, 3), (3, 4), (2, 5), (4, 6), (3, 5), (5, 10), (3, 6))
    m = lcm(*d)
    L = sorted((a, b, c), key=lambda x: lcm(*x))
    s = [ask(f'First common multiple of {x} and {y}: □', lcm(x, y)) for x, y in L]
    return s + [ask(f'In the {d[0]}s and the {d[1]}s: {m}, {2 * m}, □', 3 * m)]


def primes():
    P, C = [7, 11, 13, 17, 19, 23, 29], [(9, 3), (15, 3), (21, 3), (25, 5), (27, 3), (33, 3), (35, 5), (39, 3), (49, 7), (51, 3)]
    p, q = pick(P, 2)
    c, d = pick(C, 2)
    e = one(2, 3, 5)
    n = one(12, 18, 20, 30, 28, 36)
    x, y = [[f'Is {p} prime?', 'yes'], [f'Is {c[0]} prime?', 'no']][::one(1, -1)]
    pf = one((12, '2 × 2', 3), (18, '2 × 3', 3), (20, '2 × 2', 5), (30, '2 × 3', 5), (28, '2 × 2', 7), (45, '3 × 3', 5), (42, '2 × 3', 7))
    return [ask(f'Factors of {q}: 1 and □', q), x, y, ask(f'{d[0]} = {d[1]} × □', d[0] // d[1]) if R.random() < .5 else ask(f'{pf[0]} = {pf[1]} × □', pf[2])]


def divis():
    def yn(n, k): return [f'Is {n} divisible by {k}?', 'yes' if n % k == 0 else 'no']
    a, b = digits(3), digits(3)
    k = one(2, 5, 10)
    c = rng(11, 60) * 10 + one(0, 2, 5, 7) if k != 2 else digits(3)
    d = rng(12, 33) * 9 if R.random() < .5 else rng(12, 33) * 9 + rng(1, 5)
    e = until(lambda: rng(26, 98), lambda n: n % 2 == 0)
    s = [yn(c, k), ask(' + '.join(str(a)) + ' = □', sum(map(int, str(a)))), yn(d, one(3, 9)), yn(e, one(4, 6))]
    return s if len({x[1] for x in s if x[1] in ('yes', 'no')}) == 2 else divis()


def powers():
    L = [('²', x) for x in (2, 6, 7, 9, 10, 1, 11)]
    a, b = sorted(pick([6, 7, 9, 10, 1, 11, 12], 2))
    c = one(1, 4, 10)
    d = one(3, 5, 6, 7, 9, 10)
    return [ask(f'{a}²', a * a), ask(f'{b}²', b * b), ask(f'{c}³', c ** 3), ask(f'{d} squared = {d} × □', d) if R.random() < .5 else ask(f'{d} × {d} = □', d * d)]


def div_fac():
    a, n = one((2, 10), (3, 10), (4, 10), (5, 10)), rng(12, 29)
    b, m = one((4, 6), (3, 6), (2, 7), (3, 5), (2, 9)), one(20, 30, 40, 50)
    c, k = one((2, 10), (3, 10), (4, 10)), rng(6, 9)
    d = one((24, 6), (18, 3), (15, 5), (24, 4), (32, 8), (28, 4), (40, 10), (36, 9))
    w = a[0] * a[1]
    return [ask(f'{d[0]} = {d[1]} × □', d[0] // d[1]), ask(f'{N(n * w)} ÷ 10 ÷ {a[0]}', n), ask(f'{c[0] * 10 * k} ÷ {c[0] * 10}', k), ask(f'{N(b[0] * b[1] * m)} ÷ {b[0]} ÷ {b[1]}', m)]


def longdiv(kind):
    def go():
        d = one(12, 13, 14, 15, 16, 21, 22, 23, 24, 25, 31, 32)
        t, o = rng(2, 4), rng(2, 6)
        a = d * t + rng(1, d - 1)
        m = rng(3, 4)
        if kind == 'area':
            w = d * (10 * t + o)
            return [ask(f'{d} × {t * 10}', d * t * 10), ask(f'{N(w)} − {N(d * t * 10)}', d * o), ask(f'{d * o} ÷ {d}', o), ask(f'{N(w)} ÷ {d}', 10 * t + o)]
        if kind == 'rem':
            e = one(12, 14, 15, 16, 18, 20, 25)
            q = rng(2, 4)
            r = rng(1, e - 1)
            f, p = one(11, 12, 15, 20, 21, 25), rng(2, 4)
            s = rng(1, f - 1)
            return [ask(f'How many {d}s fit in {a}? □', t), ask(f'{e * q + r} ÷ {e} = {q} r □', r), ask(f'{f * p + s} ÷ {f} = {p} r □', s), ask(f'{12 * o + 5} people, 12 at a table. Tables: □', o + 1)]
        e, q = one(13, 14, 15, 16, 21, 22, 32), rng(4, 7)
        return [ask(f'Count by {d}s: {d}, {2 * d}, {3 * d}, □', 4 * d), ask(f'How many {d}s fit in {a}? □', t), ask(f'{a} − {d * t}', a - d * t), ask(f'{e * q} ÷ {e}', q)]
    return lambda: until(go, lambda s: len({x[0] for x in s}) == 4)


def shortdiv():
    n = rng(2, 4)
    a = int(''.join(str(rng(1, 9 // n) * n) for _ in range(3)))
    m = rng(2, 3)
    b = int(''.join(str(rng(1, 9 // m) * m) for _ in range(4)))
    k = rng(3, 6)
    c = until(lambda: rng(121, 199), lambda x: x * k < 1000 and int(str(x * k)[0]) % k)
    d, q = rng(3, 8), rng(12, 29)
    r = rng(1, d - 1)
    return [ex(a, '÷', n), ex(b, '÷', m), ex(c * k, '÷', k), ask(f'{d * q + r} ÷ {d} = {q} r □', r)]


def col_mult(kind):
    def go():
        if kind == '1':
            a = until(lambda: rng(1111, 3333), lambda n: max(map(int, str(n))) < 5)
            b = until(lambda: rng(1111, 2444), lambda n: max(map(int, str(n))) < 4)
            c, d = rng(1, 3) * 1000 + rng(1, 4) * 100 + rng(1, 2) * 10 + rng(4, 9), rng(12, 40) * 100 + rng(1, 9)
            return [ex(a, '×', 2), ex(b, '×', 3), ex(c, '×', rng(3, 4)), ex(d, '×', rng(3, 5))]
        big = kind == '4'
        a = one(121, 122, 212, 213, 211, 223, 321, 132, 231, 312, 221)
        t, o = rng(2, 4), rng(2, 4)
        b = one(1102, 1201, 2103, 1210, 2011, 1021, 2120, 1203) if big else one(114, 125, 216, 105, 206, 115)
        m = rng(2, 4)
        x, y = rng(21, 94), rng(2, 9)
        return [ex(a, '×', o), ex(b, '×', m), ex(b, '×', m * 10), ex(a * o, '+', a * t * 10) if big else ex(a, '×', t * 10)]
    return lambda: until(go, lambda s: len({x[0] for x in s}) == 4)


def mental():
    a, b = rng(1, 7) * 10 + rng(8, 9), no10(13, 47)
    c = rng(3, 8) * 10 - 1
    d = c + rng(3, 7)
    e = rng(6, 24) * 2
    f, g = rng(2, 8) * 1000, rng(1, 5)
    return [ex(a, '+', b), ex(d, '−', c), ex(e, '×', 5), ex(f + g, '−', f - rng(1, 4))]


def mult_ways():
    a, b, c, d = no10(13, 48), no10(12, 48), rng(12, 48) * 2, no10(13, 35)
    k = rng(12, 24)
    return [ex(a, '×', 5), ex(b, '×', 99), ex(c, '×', one(50, 5)), ex(d, '×', one(11, 12, 19))]


def div_ways():
    d = one(4, 6, 3, 7)
    q = until(lambda: rng(11, 24) * 10, lambda q: q % 100)
    e, p = rng(3, 6), until(lambda: rng(101, 149), lambda p: p % 10)
    f = one((40, 'bus'), (30, 'bus'), (50, 'bus'), (20, 'boat'))
    n = rng(2, 5)
    r = rng(1, 3) * 5
    g, h = one(20, 30, 40), rng(12, 48) * 100
    return [ex(d * q, '÷', d), ex(e * p, '÷', e), ex(h * g // 10, '÷', g), ask(f'{f[0] * n + r} people, {f[0]} on a {f[1]}. {f[1].title()}{"es" if f[1] == "bus" else "s"}: □', n + 1)]


def known():
    (a, b), (c, d), (e, f) = until(lambda: [pick(range(3, 10), 2) for _ in range(3)], lambda L: [8, 9] not in L and [9, 8] not in L)
    g, h = one(15, 25, 35, 45, 55, 75, 85), rng(4, 6)
    return [ask(f'{a} × {b} = {a * b}. {a} × {b}0 = □', a * b * 10), ask(f'{c} × {d} = {c * d}. {c * d}0 ÷ {c} = □', d * 10), ask(f'{e} × {f} = {e * f}. 0.{e} × {f} = □', e * f / 10), ask(f'{g} × {h} = {g * h}. {g} × {h + 1} = □', g * (h + 1))]


def negatives():
    a, b = rng(1, 5), rng(2, 9)
    b = a + rng(1, 5)
    c, d = rng(2, 6), rng(3, 9)
    e, f = rng(4, 12), rng(2, 6)
    g = rng(2, 7)
    return [pic(f'What is {a} − {b}?', a - b, 'g5Neg', -6, 6, a, 0, say=f'{a} take away {b} / is □.', how='Jump to 0. Then go past it.'), ask(f'−{c} + {d} = □', d - c), ask(f'{g} less than {rng(0, 0)} = □', -g),
            ask(f'From {e} °C to −{f} °C: □ degrees', e + f)]


def number_line():
    def p(hi, n):
        i = rng(1, n - 1)
        if n == 10 and i in (0,):
            i = 3
        return pic('What number is at the arrow?', hi // n * i, 'g5NL', 0, hi, n, i, say='The number is / □.', how=f'Find 1 jump: divide by {n}. Then count the jumps.')
    s = [(1000000, 10), (10000000, 10), (1000000, 5), (10000000, 5), (1000000, 4), (10000000, 4)]
    a, b, c = pick(s, 3)
    d = one((1000000, 10), (1000000, 5), (10000000, 10), (1000000, 4), (1000000, 2))
    m = rng(1, 8)
    return [pic('What is each jump worth?', d[0] // d[1], 'g5NL', 0, d[0], d[1], None, say='Each jump is / □.', how=f'Divide by the number of jumps: {d[1]}.'), p(*a), p(*b), ask(f'{m} million to {m + 1} million. Halfway: □', m * 1000000 + 500000) if R.random() < .5 else p(*c)]


def big_pv(n):
    def go():
        def w(i, x):
            s = str(x)
            return ask(f'The {s[i]} in {N(x)} is worth □', int(s[i]) * 10 ** (len(s) - 1 - i))
        a, b, c = digits(n), digits(n), digits(n)
        d = pick(range(1, 10), 3)
        z = [d[0] * 10 ** (n - 1), d[1] * 10 ** (n - 2 if n == 7 else n - 3), d[2] * 100]
        i = rng(0, 1)
        k = [2, 3, 4] if n == 6 else [2, 1, 3]
        return [w(one(3, 4), a), w(1 if n == 6 else 2, b), w(0 if n == 6 else 1, c), ask(f'{N(sum(z))} = {N(z[0])} + □ + {N(z[2])}', z[1])]
    return go


ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = '. . twenty thirty forty fifty sixty seventy eighty ninety'.split()


def word(n):
    if n >= 100:
        return ONES[n // 100] + ' hundred' + (' ' + word(n % 100) if n % 100 else '')
    return ONES[n] if n < 20 else TENS[n // 10] + ('-' + ONES[n % 10] if n % 10 else '')


def big_words():
    a, b = pick(range(2, 10), 2)
    c, d = rng(2, 9) * 10, rng(11, 19)
    e, f = pick(range(1, 10), 2)
    return [ask('half a million = □', 500000) if R.random() < .25 else ask(f'{word(a)} and a half million = □', a * 1000000 + 500000), ask(f'{word(c)} thousand, {word(d)} = □', c * 1000 + d),
            ask(f'{word(b)} million, {word(c)} thousand = □', b * 1000000 + c * 1000), ask(f'{word(e)} million, {word(f * 100)} = □', e * 1000000 + f * 100) if R.random() < .5 else ask(f'{word(e)} million, {word(f)} thousand = □', e * 1000000 + f * 1000)]


def multi_steps():
    n, m, l = rng(6, 12), rng(9, 15), rng(4, 7)
    a, q = one(20, 25, 24, 30), rng(3, 8)
    p, g = one((250, 75), (350, 45), (400, 65), (275, 50), (320, 35), (180, 45)), 0
    b, r = one(12, 15, 20, 24, 25), rng(2, 5)
    s = rng(1, 9)
    return [ask(f'{n} in a bag. {m - l} bags = □', n * (m - l)), ask(f'{a * q} kg. {a} kg in a box. Boxes: □', q), ask(f'{p[0]} pencils. {p[1]} go. Left: □', p[0] - p[1]), ask(f'{b * r + s} books, {b} in a box. Full boxes: □', r)]


def strands():
    n, p = rng(2, 5), one(1.5, 2.5, 3.5, 4.5, 6.5)
    l, w = rng(6, 9), rng(3, 5)
    m, c = rng(2, 4), one(25, 45, 60, 75, 80)
    b, a, k = one((3, 2, 10), (4, 3, 6), (5, 3, 6), (5, 2, 5), (6, 5, 4), (4, 3, 7), (3, 2, 9), (5, 4, 6))
    t = one(20, 50, 100)
    return [ask(f'{n} books, QR {p:.2f} each: QR □', f'{n * p:.2f}'), ask(f'Garden {l} m by {w} m: area = □ m²', l * w), ask(f'{m} m − {c} cm = □ cm', m * 100 - c), ask(f'{b * k} students. {a}/{b} walk. □ walk', a * k)]


def projects():
    t, a = one((24, 8), (20, 4), (30, 10), (20, 10), (24, 12), (18, 6), (16, 4), (30, 5))
    n, p = one(4, 6, 8, 10), one(2.5, 1.5, 3.5)
    c, k = one(25, 30, 35, 40, 45), rng(3, 6)
    v = one((2, 3, 4), (2, 2, 5), (3, 3, 2), (4, 2, 5), (3, 4, 5), (2, 4, 3))
    return [ask(f'{a} of {t} chose football. That is 1/□', t // a), ask(f'{n} juices, QR {p:.2f} each: QR □', N(n * p)), ask(f'QR {c * k} to spend. 1 pizza: QR {c}. Pizzas: □', k), ask(f'Box {v[0]} cm by {v[1]} cm by {v[2]} cm: □ cm³', v[0] * v[1] * v[2])]


def reasoning():
    a, b = rng(2, 9), no10(12, 89)
    while b // 10 >= a:
        b = no10(12, 89)
    o = pick([('odd', 'odd', 'even'), ('even', 'even', 'even'), ('odd', 'even', 'odd')], 2)
    c = no10(12, 89)
    f = one((1, 2, '0.5', '='), (5, 10, '0.05', '>'), (1, 4, '0.4', '<'), (1, 5, '0.5', '<'), (3, 4, '0.75', '='), (1, 2, '0.2', '>'), (3, 10, '0.3', '='))
    return [[f'0.{b} □ 0.{a}', '<'] if R.random() < .5 else [f'0.{a} □ 0.{b}', '>'], [f'{o[0][0]} + {o[0][1]} is odd or even?', o[0][2]], ask(f'{N(c / 10)} × 10', c), [f'{f[0]}/{f[1]} □ {f[2]}', f[3]]]


# ---- angles and shapes
def ang(t, a, n, *v, how=None, s='x'): return pic(f'How many degrees is {s}?', a, n, *v, say=f'Angle {s} is / □ degrees.', how=how)
def deg(*L): return [f'{x}°' if isinstance(x, int) else x for x in L]


def tri_sum():
    def p(rt=0):
        a, b = until(lambda: (rng(7, 18) * 5, 90 if rt else rng(7, 18) * 5), lambda q: 50 <= 180 - q[0] - q[1] and q[0] != 90 and q[1] != 90 or rt and q[0] <= 60)
        c = 180 - a - b
        return ang(0, c, 'g5Tri', a, b, deg(a, '' if rt else b, 'x'), how='Add the angles you know. Subtract from 180°.')
    s = rng(8, 14) * 10
    x, y = one((70, 50), (80, 60), (40, 60), (90, 30), (30, 70), (110, 40), (90, 45), (100, 50))
    return [ask(f'180° − {s}° = □°', 180 - s), p(), p(1), p()]


def tri_line():
    st = 'A straight line is 180°.'

    def p():
        return until(lambda: (rng(7, 15) * 5, rng(21, 28) * 5), lambda q: 35 <= q[1] - q[0] <= 100)
    (a, x), (c, y), (e, z) = p(), p(), p()
    g, h = until(lambda: (rng(8, 14) * 5, rng(8, 14) * 5), lambda q: 40 <= 180 - sum(q) <= 100 and q[0] != q[1])
    return [ang(0, 180 - x, 'g5TriLine', a, x, deg(a, 'b', ''), s='b', how=st), ang(0, y - c, 'g5TriLine', c, y, deg(c, 180 - y, 'c'), s='c', how='A triangle is 180°.'),
            ang(0, g, 'g5TriX', g, h, deg('a', h, ''), f'{g}°', s='a', how='The angles across are equal.'), ang(0, z - e, 'g5TriLine', e, z, deg(e, 'b', 'c'), s='c', how='Find b on the line first. Then use the triangle.')]


def iso():
    t, u, v = pick([44, 50, 60, 70, 80, 90, 100, 110, 120], 3)
    if 60 in (t, u, v):
        t, u, v = 56 if t == 60 else t, 64 if u == 60 else u, 84 if v == 60 else v
    b, c = pick([35, 40, 50, 55, 65, 45], 2)
    e = 'Equal sides have equal angles.'
    return [ang(0, b, 'g5Tri', b, b, deg('a', b, ''), [1, 2], s='a', how=e), ang(0, 180 - 2 * c, 'g5Tri', c, c, deg(c, c, 'a'), [1, 2], s='a', how='Take the 2 equal angles from 180°.'),
            ang(0, (180 - t) // 2, 'g5Tri', (180 - t) // 2, (180 - t) // 2, deg('a', '', t), [1, 2], s='a', how=f'180° − {t}°. Then halve.'), ang(0, (180 - u) // 2, 'g5Tri', (180 - u) // 2, (180 - u) // 2, deg('', 'a', u), [1, 2], s='a', how=f'180° − {u}°. Then halve.')]


def polygons():
    a, b = pick([5, 6, 7, 8], 2)
    c, d = one(3, 4, 5, 2), one((540, 5), (720, 6), (360, 4), (1440, 10), (1260, 9))
    n = one(5, 6, 7, 9, 10)
    return [pic('How many triangles? □', a - 2, 'g5Poly', a, 1, say='There are □ triangles.', how='Triangles = sides − 2.'), ask(f'{b} sides: {b} − 2 = □ triangles', b - 2), ask(f'{c} × 180° = □°', c * 180), ask(f'{N(d[0])}° ÷ {d[1]} = □°', d[0] // d[1])]


def quads():
    def p(par=0):
        if par:
            a = rng(11, 16) * 5
            return ang(0, a, 'g5Quad', [a, 180 - a, a, 180 - a], deg(a, 180 - a, 'x', 180 - a), how='The 4 angles make 360°.')
        a, b, c = until(lambda: [rng(12, 24) * 5 for _ in range(3)], lambda q: 60 <= 360 - sum(q) <= 125 and 90 not in q and 360 - sum(q) != 90 and abs(q[0] + q[1] - 180) < 50)
        return ang(0, 360 - a - b - c, 'g5Quad', [a, b, c, 360 - a - b - c], deg(a, b, c, 'x'), how='Add the 3 angles. Subtract from 360°.')

    def rt():
        c = one(65, 70, 75, 80, 100, 110, 115, 120)
        return ang(0, 180 - c, 'g5Quad', [90, 90, c, 180 - c], deg(90, 90, c, 'x'), how='90° + 90° = 180°. Then add the other one.')
    s = rng(26, 32) * 10
    return [ask(f'360° − {s}° = □°', 360 - s), rt(), p(1), p()]


def calc_angles():
    a = no10(21, 68)
    b = one(*[x for x in range(36, 146) if x % 10 and x not in (58, 98, 122, 90)])
    c, d = rng(6, 10) * 5, rng(9, 14) * 5
    e, f = rng(20, 25) * 5, rng(22, 27) * 5
    return [ang(0, 90 - a, 'g5Angles', [a, 90 - a], deg(a, 'a'), s='a', how='A right angle is 90°.'), ang(0, 180 - b, 'g5Angles', [b, 180 - b], deg(b, 'a'), s='a', how='A straight line is 180°.'),
            ang(0, 180 - c - d, 'g5Angles', [c, 180 - c - d, d], deg(c, 'a', d), s='a', how='A straight line is 180°.'), ang(0, 360 - e - f, 'g5Angles', [e, f, 360 - e - f], deg(e, f, 'a'), s='a', how='All around a point is 360°.')]


def vertical():
    a, b, c = pick([x for x in range(40, 141, 5) if x not in (90, 110, 125)], 3)
    d = one(*[x for x in range(50, 135, 5) if x not in (90, a, b, c)])
    q = 'The angles across are equal.'
    return [ang(0, a, 'g5Cross', a, deg(a, '', 'b', ''), s='b', how=q), ang(0, b, 'g5Cross', 180 - b, deg('', b, '', 'd'), s='d', how=q), ang(0, 180 - c, 'g5Cross', c, deg(c, 'a', '', ''), s='a', how='A straight line is 180°.'), ang(0, 180 - d, 'g5Cross', d, deg('', '', d, 'c'), s='c', how='A straight line is 180°.')]


def classify():
    def p(a): return pic('What type of angle is it?', 'acute' if a < 90 else 'right' if a == 90 else 'obtuse', 'g5Angle', a, '', say='It is / □.', how='Compare it with 90°.')
    a, b, c = rng(7, 15) * 5, rng(21, 32) * 5, rng(10, 30) * 5
    r = one(3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16) * 10
    x = one(*[n for n in range(20, 175) if n not in (122, 91, 90)])
    first = one(a, 90, b)
    s = one(100, 110, 120, 130, 150, 160, 80, 60)
    return [p(first), pic('How many degrees is it?', r, 'g5Prot', r, say='It is / □ degrees.', how='Read the scale that starts at 0.'), ask(f'{x}°: acute or obtuse?', 'acute' if x < 90 else 'obtuse'), pic('Reflex: how many degrees?', 360 - s, 'g5Angle', s, f'{s}°', say='The reflex angle is / □ degrees.', how=f'360° − {s}°.')]


def draw_tri():
    def p(rt=0):
        a, b, l = until(lambda: (rng(6, 18) * 5, rng(6, 18) * 5, rng(4, 10)), lambda q: 50 <= 180 - q[0] - q[1] <= 110 and q[0] != q[1])
        return pic('3rd angle: how many degrees?', 180 - a - b, 'g5Tri', a, b, deg(a, b, '?'), [], f'{l} cm', say='The 3rd angle is / □ degrees.', how='The 3 angles make 180°.')
    x, y = one((40, 60), (90, 30), (70, 60), (80, 40), (100, 30), (60, 60), (50, 50), (90, 50), (110, 20))
    w, h = rng(4, 9), rng(2, 5)
    return [ask(f'{x}° + {y}° = □°', x + y), p(), p(), p()]


def area_per():
    def r(): return until(lambda: (rng(4, 10), rng(2, 7)), lambda q: q[0] > q[1] and q not in ((7, 4), (6, 4)))
    a, b, c = until(lambda: (r(), r(), r()), lambda q: len(set(q)) == 3)
    sq, how = 'The area is / □ square cm.', 'Area: inside. Multiply.'
    return [pic('Area: how many square cm? □', a[0] * a[1], 'g5Rect', *a, f'{a[0]} cm', f'{a[1]} cm', say=sq, how=how), pic('Perimeter: how many cm? □', 2 * sum(a), 'g5Rect', *a, f'{a[0]} cm', f'{a[1]} cm', say='The perimeter is / □ cm.', how='Perimeter: around. Add every side.'),
            pic('Perimeter: how many cm? □', 2 * sum(b), 'g5Rect', *b, f'{b[0]} cm', f'{b[1]} cm', say='The perimeter is / □ cm.', how='Perimeter: around. Add every side.'), pic('Width: how many cm? □', c[1], 'g5Rect', *c, f'{c[0]} cm', '?', f'{c[0] * c[1]} cm²', say='The width is / □ cm.', how='Divide the area by the length.')]


def para_area():
    def p(): return until(lambda: (rng(5, 11), rng(3, 7)), lambda q: q not in ((9, 4), (9, 5), (6, 5), (8, 4)))
    a, b, c = until(lambda: (p(), p(), p()), lambda q: len(set(q)) == 3)
    H = 'Base × height. Do not use the slant side.'

    def f(q, s): return pic('Area: how many cm²? □', q[0] * q[1], 'g5Para', q[0], q[1], q[1] + 1, f'{q[0]} cm', f'{q[1]} cm', f'{q[1] + 1} cm' if s else '', say='The area is / □ square cm.', how=H)
    return [f(a, 0), f(b, 1), ask(f'Base {c[0]} cm, height {c[1]} cm: area = □ cm²', c[0] * c[1]), ask(f'Area {b[1] * a[0]} cm², base {a[0]} cm: height = □ cm', b[1])]


def tri_area(rt):
    def p(): return until(lambda: (rng(4, 12), rng(3, 9)), lambda q: q[0] * q[1] % 2 == 0 and q[0] >= q[1] and q not in ((10, 6), (5, 4), (8, 6), (7, 6), (6, 3)))
    a, b, c = until(lambda: (p(), p(), p()), lambda q: len(set(q)) == 3)
    s, how = 'The area is / □ square cm.', 'Base × height. Then halve it.'
    n = a[0] * a[1]

    def f(q, sl):
        x = 0 if rt else round(q[0] * .35, 2)
        return pic('Area: how many square cm? □', q[0] * q[1] // 2, 'g5Tri2', q[0], q[1], x, f'{q[0]} cm', f'{q[1]} cm', f'{round((q[1] ** 2 + (q[0] - x) ** 2) ** .5)} cm' if sl else '', say=s, how=how)
    first = ask(f'Rectangle {b[0] * b[1]} cm². Triangle: half = □ cm²', b[0] * b[1] // 2) if rt else ask(f'{b[0]} × {b[1]} ÷ 2 = □', b[0] * b[1] // 2)
    return [first, f(a, 0), f(c, not rt), ask(f'Base {b[1] + 4} cm, height {2 * rt + 2} cm: area = □ cm²', (b[1] + 4) * (rt + 1))]


def tri_count():
    def p(n, k):
        full, h = (n * (n - 1), 2 * n) if k else (n * (n - 1) // 2, n)
        return pic('Area: how many square cm? □', full + Q(h, 2), 'g5Sq', n, k, 0, say='The area is / □ square cm.', how='2 half squares make 1 full square.')
    A = [(2, 0), (4, 0), (6, 0), (2, 1), (3, 1)]
    a, b = pick(A, 2)
    h = rng(2, 7) * 2
    f, g = rng(4, 15), rng(1, 6) * 2
    if (f, g) == (6, 4):
        f = 7
    return [ask(f'{h} half squares = □ full squares', h // 2), p(*a), p(*b), ask(f'{f} full and {g} half squares: □ square cm', f + g // 2)]


def circles():
    a, b, c = pick([3, 4, 6, 7, 8, 10, 11, 15, 20], 3)
    d = pick([5, 9, 13, 15, 11, 3], 1)[0]
    return [pic('Diameter: how many cm? □', 2 * a, 'g5Circ', 'r', f'{a} cm', say='The diameter is / □ cm.', how='The diameter is 2 radii.'), pic('Radius: how many cm? □', b, 'g5Circ', 'd', f'{2 * b} cm', say='The radius is / □ cm.', how='Halve the diameter.'),
            ask(f'Radius {c} m: diameter = □ m', 2 * c), ask(f'Diameter {d} km: radius = □ km', d / 2)]


KIND = {'square': {'rectangle', 'rhombus', 'parallelogram', 'quadrilateral'}, 'rectangle': {'parallelogram', 'quadrilateral'}, 'rhombus': {'parallelogram', 'quadrilateral'}, 'parallelogram': {'quadrilateral'}}


def hierarchy():
    Y = [(a, b) for a in KIND for b in KIND[a] if (a, b) != ('square', 'rectangle')]
    Z = [(a, b) for a in KIND for b in ('square', 'rectangle', 'rhombus', 'parallelogram') if a != b and b not in KIND[a] and (a, b) not in (('rhombus', 'square'),)]
    Y.sort(), Z.sort()
    y, z = pick(Y, 2), pick(Z, 2)
    L = [y[0], z[0]] + ([y[1], z[1]] if R.random() < .5 else [z[1], y[1]])
    return [pic(f'Is every {a} a {b}?', 'yes' if b in KIND[a] else 'no', 'g5Shape', a, say='The answer is / □.', how=f'What must a {b} have? Look for it.') for a, b in L]


def nets():
    S = [('cube', v, 6, 'cube') for v in range(4)] + [('prism4', v, 6, 'rectangular prism') for v in range(3)] + [('pyramid', v, 5, 'square pyramid') for v in range(1, 3)] + [('prism3', v, 5, 'triangular prism') for v in range(1, 3)]
    L = until(lambda: pick(S), lambda L: len({x[0] for x in L}) == 4)
    a, b, c, d = L
    H = 'Count the faces. Name the face shapes.'
    return [pic('How many faces? □', a[2], 'g5Net', a[0], a[1], say='There are / □ faces.', how='Count each flat part.')] + [pic('What shape does it make?', q[3], 'g5Net', q[0], q[1], say='It makes a / □.', how=H) for q in (b, c, d)]


def coords(four, m=8):
    def go():
        lo = -4 if four else 1
        P = until(lambda: [(rng(lo, 4 if four else 7), rng(lo, 4 if four else 7)) for _ in range(4)], lambda P: len(set(P)) == 4 and all(x and y and abs(x) != abs(y) for x, y in P) and not {(3, 5), (6, 3), (-3, -4)} & set(P) and (not four or len({(x > 0, y > 0) for x, y in P}) > 2))
        out = []
        for i, (x, y) in enumerate(P):
            if i % 2:
                out.append(pic(f'A = ({N(x)}, y). What is y? □', y, 'g5XY', 4 if four else 8, four, [[x, y, 'A']], say=f'Point A is / ({N(x)}, □).', how='Across first. Then up or down.' if four else 'Across first. Then up.'))
            else:
                out.append(pic(f'A = (x, {N(y)}). What is x? □', x, 'g5XY', 4 if four else 8, four, [[x, y, 'A']], say=f'Point A is / (□, {N(y)}).', how='Across first. Then up or down.' if four else 'Across first. Then up.'))
        return out
    return go


def reflect():
    def p(m):
        x, y = until(lambda: (rng(-4, 4), rng(-4, 4)), lambda q: q[0] and q[1] and abs(q[0]) != abs(q[1]) and q not in ((3, 2), (-3, 2), (4, 1)))
        a, b = (-x, y) if m == 'y' else (x, -y)
        t = f'(□, {N(b)})' if m == 'y' else f'({N(a)}, □)'
        z = 'x' if m == 'y' else 'y'
        return pic(f'Reflect A to {t.replace(chr(0x25A1), z)}: {z} = ? □', a if m == 'y' else b, 'g5XY', 4, 1, [[x, y, 'A']], {'mir': m}, say=f'The new point is / {t}.', how='Same distance, on the other side of the orange line.')
    x, y = until(lambda: (rng(-6, 6), rng(-6, 6)), lambda q: q[0] and q[1] and abs(q[0]) != abs(q[1]))
    return [p('y'), p('x'), p('y'), ask(f'({N(x)}, {N(y)}) across the x-axis: ({N(x)}, □)', -y)]


def translate():
    def p(i):
        x, y = rng(-4, 2), rng(-1, 4)
        a, b = one(1, 2, 3, 4), one(1, 2, 3, 4)
        r = one(1, -1)
        nx, ny = x + r * a, y - b
        t = f'(□, {N(ny)})' if i else f'({N(nx)}, □)'
        w = f'{a} {"right" if r > 0 else "left"}, {b} down'
        z = 'x' if i else 'y'
        return p(i) if not (-4 <= nx <= 4 and -4 <= ny) or (x, y) == (1, 4) or 0 in (x, y) else pic(f'A: {w}. {z} = ? □', nx if i else ny, 'g5XY', 4, 1, [[x, y, 'A']], say=f'The new point is / {t}.', how='Right or left changes x. Up or down changes y.')
    x, y, a, b = rng(1, 5), rng(1, 5), rng(2, 6), rng(2, 7)
    if (x, y) == (1, 4):
        x = 2
    return [ask(f'({x}, {y}) moves {a} right: (□, {y})', x + a), p(1), p(0), ask(f'({x + 1}, {y}) moves {b} down: ({x + 1}, □)', y - b)]


def coord_prob(four):
    def rec(i):
        lo, hi = (-4, 4) if four else (1, 7)
        x1, x2, y1, y2 = until(lambda: sorted(pick(range(lo, hi + 1), 2)) + sorted(pick(range(lo, hi + 1), 2)), lambda q: q[1] - q[0] > 2 and q[3] - q[2] > 2 and 0 not in q and q != [1, 6, 2, 5] and q != [-4, 5, -3, 6])
        c = [(x1, y1), (x1, y2), (x2, y2), (x2, y1)]
        k = rng(0, 3)
        d = c.pop(k)
        t = f'(□, {N(d[1])})' if i else f'({N(d[0])}, □)'
        P = [c[(k + j) % 3] for j in range(3)] if k else c
        return pic(f'4th corner {t.replace(chr(0x25A1), "xy"[not i])}: {"xy"[not i]} = ? □', d[0] if i else d[1], 'g5XY', 4 if four else 8, four, [[*q, ''] for q in c], {'path': [c[(k + j) % 3] for j in range(3)]}, say=f'The 4th corner is / {t}.', how='Level: the same y. Above or below: the same x.')

    def ln():
        a, b, y = until(lambda: (rng(-4, 1), rng(2, 4), rng(-4, 4)), lambda q: q[2] and q[0]) if four else until(lambda: (rng(1, 3), rng(5, 7), rng(2, 7)), lambda q: 1)
        return pic(f'How long is AB? □', b - a, 'g5XY', 4 if four else 8, four, [[a, y, 'A'], [b, y, 'B']], {'path': [[a, y], [b, y]]}, say='It is / □ squares long.', how='Count the squares from A to B.')

    def on():
        a, b, y = (rng(-4, -1), rng(2, 4), one(-4, -3, -2, 2, 3, 4)) if four else (rng(1, 3), rng(5, 7), rng(2, 7))
        x = one(*[v for v in range(a + 1, b) if v])
        return pic(f'C = ({N(x)}, y) on AB: y = ? □', y, 'g5XY', 4 if four else 8, four, [[a, y, 'A'], [b, y, 'B']], {'path': [[a, y], [b, y]]}, say=f'C is / ({N(x)}, □).', how='On a level line, y stays the same.')
    return lambda: [on(), ln(), rec(1), rec(0)]


def cubes_pic(kind):
    say, how = 'The volume is / □ cubic cm.', 'Count 1 layer. Then times the layers.'

    def p(l, w, h): return pic('Volume: how many cm³? □', l * w * h, 'g5Cub', l, w, h, 1, 'cm', say=say, how=how)

    def q(l, w, h, u='cm'): return pic(f'Volume: how many {u}³?' + ' □' * (l * w * h < 100), l * w * h, 'g5Cub', l, w, h, 0, u, say=f'The volume is / □ cubic {"cm" if u == "cm" else "m"}.', how='Length × width × height.')

    def go():
        if kind == 'one':     # Grade 4: small solids
            return [p(rng(3, 6), 1, 1), p(rng(2, 5), 1, 2), p(rng(2, 4), 2, 1), p(rng(2, 4), 2, 2)]
        if kind == 'layer':
            a, b = rng(4, 12), rng(2, 4)
            return [p(rng(2, 5), 2, 1), p(rng(3, 5), 2, 2), p(rng(2, 4), 2, 3), ask(f'{a} cubes in a layer, {b} layers: □ cm³', a * b)]
        l, w, h = rng(3, 6), rng(2, 3), rng(2, 5)
        a, b, c = rng(2, 5), rng(2, 5), rng(3, 9)
        return [p(rng(3, 5), 2, rng(2, 3)), q(l, w, h), q(rng(4, 10), rng(2, 4), rng(3, 6), 'm' if R.random() < .5 else 'cm'), ask(f'{a} × {b} × □ = {a * b * c}', c)]
    return lambda: until(go, lambda s: len({x[0] + str(x[2:]) for x in s}) == 4 and not any(x[1] in ('18', '24') and kind == 'layer' and 'layers' in x[0] for x in s) and not any(x[2:] and x[2]['g']['v'][:3] in ([5, 4, 6], [6, 4, 5]) for x in s))


def composite():
    def p(cub):
        w = 2
        a, b = [rng(1, 3), rng(2, 4)], [rng(1, 3), rng(1, 2)]
        if a[1] <= b[1]:
            a[1] = b[1] + 1
        if (a, b) in (([3, 2], [1, 2]), ([2, 3], [3, 1])):
            return p(cub)
        v = [a[0] * a[1] * w, b[0] * b[1] * w]
        if cub:
            return pic('How many cubes in all? □', sum(v), 'g5Comp', a, b, w, 0, say='The total is / □ cubes.', how='Find blue. Find orange. Then add.')
        z = list(one((24, 12), (30, 15), (36, 18), (48, 24), (18, 9), (12, 6), (32, 16), (40, 20), (26, 13), (60, 30)))   # blue is drawn twice as big
        return pic('Volume: how many cm³? □', sum(z), 'g5Comp', [2, 3], [2, 1.5], w, [f'{z[0]} cm³', f'{z[1]} cm³'], say='The volume is / □ cubic cm.', how='Add the 2 volumes.')
    a = [rng(3, 6), rng(2, 4), rng(2, 4)]
    s = [p(1), p(1), p(0), ask(f'{a[0]} × {a[1]} × {a[2]} = □', a[0] * a[1] * a[2])]
    return s if s[0] != s[1] and a not in ([3, 2, 4], [5, 3, 2]) else composite()


def same_area():
    r, w = until(lambda: (rng(2, 4), rng(3, 7)), lambda q: q != (3, 7) and q[0] < q[1] and q != (3, 4))

    def ell():
        a = until(lambda: sorted([rng(1, 6) for _ in range(rng(2, 3))]), lambda a: a[0] < a[-1])
        return [[0, x] for x in a]
    a = ell()
    f = one((2, 5), (2, 8), (3, 5), (3, 6), (4, 6), (4, 5), (3, 8), (4, 9), (2, 9))
    b, c = one((8, 4), (9, 3), (6, 5), (7, 4), (9, 2), (8, 5))
    say, how = 'The area is / □ square cm.', 'Count the squares.'
    return [pic('Area: how many cm²? □', r * w, 'g5Cells', [[0, w]] * r, say=say, how='Rows × squares in a row.'), pic('Area: how many cm²? □', sum(x[1] for x in a), 'g5Cells', a, say=say, how=how), ask(f'Area {f[0] * f[1]} cm²: {f[0]} cm by □ cm', f[1]), ask(f'Rectangle {b} cm by {c} cm: area = □ cm²', b * c)]


def scale_f(kind):
    def rc(): return one((2, 1), (3, 2), (4, 2), (3, 1), (4, 3), (5, 2), (5, 3))

    def go():
        a, b = rc()
        k = rng(2, 4)
        c, d = rc()
        m = rng(2, 4)
        e, n = rng(4, 9), rng(2, 5)
        f, p = rng(3, 9), rng(2, 5)
        cm = lambda *L: [x if x == '?' else f'{x} cm' for x in L]
        s1 = pic('What is the scale factor? □', k, 'g5Sim', a, b, k, cm(a, b, a * k, b * k), say='The scale factor is / □.', how='Divide a side of B by the same side of A.')
        s2 = pic('Missing side: how many cm? □', d * m, 'g5Sim', c, d, m, cm(c, d, c * m, '?'), say='The missing side is / □ cm.', how='Find the scale factor. Then multiply.')
        s3 = pic('Missing side: how many cm? □', c * m, 'g5Sim', c, d, m, cm(c, d, '?', d * m), say='The missing side is / □ cm.', how='Find the scale factor. Then multiply.')
        x = [ask(f'Side {e} cm, scale factor {n}: □ cm', e * n), ask(f'New side {f * p} cm, scale factor {p}. Old side: □ cm', f)]
        g = until(rc, lambda g: g not in ((a, b), (c, d)))
        j = rng(2, 3)
        return [s1, one(s2, s3), *x] if kind == 'sf' else [s1, s2, pic('Missing side: how many cm? □', g[0] * j, 'g5Sim', *g, j, cm(*g, '?', g[1] * j), say='The missing side is / □ cm.', how='Find the scale factor. Then multiply.'), x[0]]
    return go


def scale_draw():
    u, v = pick([2, 3, 4, 5, 10], 2)
    a, b, c, d = pick(range(3, 10), 4)
    x, y = one(2, 5), one(3, 4)
    if (u, a) == (2, 4):
        a = 7
    return [ask(f'1 square = {u} cm. {u * a} cm = □ squares', a), ask(f'1 square = {v} m. {b} squares = □ m', v * b), ask(f'1 square = {y} cm. {y * c} cm = □ squares', c), ask(f'1 square = {x} m. {d} squares = □ m', x * d)]


# ---- measures, ratio, data
def conv(L):
    """L: 4 lists of (big, small, how many, numbers of the big one, back?)"""
    def go():
        out = []
        for K in L:
            a, b, k, ns, back = one(*K)
            n = one(*ns)
            out.append(ask(f'{N(n * k)} {b} = □ {a}', n) if back else ask(f'{N(n)} {a} = □ {b}', n * k))
        return out
    return lambda: until(go, lambda s: len({x[0] for x in s}) == 4)


W2 = range(2, 10)
FI, YF, MF = ('feet', 'inches', 12), ('yards', 'feet', 3), ('miles', 'feet', 5280)
PO, GQ, QP, PC2, GP = ('pounds', 'ounces', 16), ('gallons', 'quarts', 4), ('quarts', 'pints', 2), ('pints', 'cups', 2), ('gallons', 'pints', 8)
customary = conv([[(*FI, [2, 3, 4, 6, 7, 10], 0)], [(*YF, [3, 5, 6, 7, 8, 9, 10], 0)], [(*FI, [2, 3, 5, 6, 10], 1)], [(*YF, [2, 4, 5, 6, 7, 9, 10], 1)]])
imperial = conv([[(*FI, [2, 3, 4, 5, 6, 8], 0)], [(*GP, [2, 3, 4, 6, 7, 9], 0)], [(*PO, [2, 3, 4, 5], 0)], [(*GP, [3, 4, 6, 7, 8], 1), (*PO, [2, 3, 4, 5], 1)]])
capacity = conv([[(*GQ, [2, 4, 5, 6, 7, 8], 0)], [(*PO, [2, 4, 6, 10], 0)], [(*QP, [3, 6, 7, 8, 9], 0), (*PC2, [3, 5, 6, 7, 9], 0)], [(*GQ, [2, 3, 5, 6], 1), (*PC2, [3, 5, 6, 7], 1)]])
metric = conv([[('km', 'm', 1000, [2, 3, 5, 6, 7, 9], 0), ('L', 'mL', 1000, [2, 3, 5, 6], 0)], [('cm', 'mm', 10, [4, 6, 7, 8, 12, 15], 0), ('m', 'cm', 100, [2, 5, 6, 8], 0)], [('kg', 'g', 1000, [1.5, 2.4, 3.2, 4.5, 6.1], 0), ('m', 'cm', 100, [1.2, 2.6, 3.4, 4.7], 0)], [('m', 'cm', 100, [2.4, 3.5, 4.6, 7], 1), ('km', 'm', 1000, [3, 5, 6, 1.5, 2.8], 1)]])


def metric_calc():
    a, b = one(1.5, 2.5, 3.5, 1.2, 2.4), one(20, 30, 40, 10, 60)
    c, d = rng(2, 5), rng(1, 9) * 100
    n, l = rng(3, 6), one(200, 300, 500, 250)
    e, f = one(1, 2), one(250, 300, 150, 400, 750)
    return [ask(f'{a} m + {b} cm = □ cm', a * 100 + b), ask(f'{c} kg − {d} g = □ g', c * 1000 - d), ask(f'{n} × {l} m = {N(n * l)} m = □ km', n * l / 1000), ask(f'{e} L − {f} mL = □ mL', e * 1000 - f)]


def best_unit():
    A = [('an apple', 'g or t', 'g'), ('a truck', 'g or t', 't'), ('a chair', 'kg or t', 'kg'), ('a spoon', 'g or kg', 'g'), ('a bag of rice', 'g or kg', 'kg'), ('a ship', 'kg or t', 't')]
    B = [('a book', 'cm or km', 'cm'), ('a road', 'm or km', 'km'), ('an ant', 'mm or m', 'mm'), ('a classroom', 'm or km', 'm'), ('a pencil', 'cm or m', 'cm')]
    C = [('a spoon', 'mL or L', 'mL'), ('a bathtub', 'mL or L', 'L'), ('a teacup', 'mL or L', 'mL'), ('a pool', 'mL or L', 'L')]
    a, b = pick(A, 2)
    return [[f'How long is {x[0]}? {x[1]}', x[2]] for x in pick(B, 1)] + [[f'Mass of {a[0]}: {a[1]}?', a[2]]] + [[f'Capacity of {x[0]}: {x[1]}?', x[2]] for x in pick(C, 1)] + [[f'Mass of {b[0]}: {b[1]}?', b[2]]]


def best_unit2():
    s = best_unit()
    x = s[0][0].replace('How long is ', 'Length of ').replace('?', ':') + '?'
    return [[x, s[0][1]]] + s[1:]


def miles():
    a, b, c, d = pick([2, 3, 5, 6, 7, 8, 10, 12, 20], 4)
    L = lambda k: ask(f'{5 * k} miles ≈ □ km', 8 * k)
    B = lambda k: ask(f'{8 * k} km ≈ □ miles', 5 * k)
    return [L(min(a, b)), L(max(a, b)), B(min(c, d)), B(max(c, d))]


def ratio_sym():
    def p(rev):
        a, b = until(lambda: (rng(1, 6), rng(1, 6)), lambda q: q[0] != q[1] and gcd(*q) == 1)
        x, y = ('blue', 'orange') if not rev else ('orange', 'blue')
        return pic(f'What is {x} : {y}?', f'{a} : {b}' if not rev else f'{b} : {a}', 'g5Cnts', a, b, 1, say='The ratio is / □.', how=f'Write {x} first.')
    a, b = until(lambda: (rng(2, 6), rng(2, 7)), lambda q: gcd(*q) == 1)
    k = rng(2, 4)
    c, d = until(lambda: (rng(2, 9), rng(2, 9)), lambda q: q[0] != q[1])
    return [p(0), p(1), ask(f'{c} red and {d} green. red : green = {c} : □', d), ask(f'{a} : {b} = {a * k} : □', b * k)]


def ratio_lang():
    def p():
        a, b, g = until(lambda: (rng(1, 3), rng(1, 5), rng(2, 4)), lambda q: q[0] != q[1] and gcd(q[0], q[1]) == 1 and q[0] + q[1] < 7 and (q[0], q[1]) != (2, 1))
        return a, b, g
    P = until(lambda: [p(), p()], lambda P: P[0] != P[1])
    n, m = rng(3, 6), rng(2, 6)
    if n == 5 and m == 6:
        m = 4
    c, k = rng(3, 6), rng(2, 5)
    return [pic(f'Orange for every {a} blue? □', b, 'g5Cnts', a, b, g, say=f'For every {a} blue, there are / □ orange.', how='Look at 1 group.') for a, b, g in P] + [
        ask(f'1 red for every {n} green. {m} red: □ green', n * m), ask(f'1 red for every {c} green. {c * k} green: □ red', k)]


def ratio_frac():
    def p(o):
        a, b = until(lambda: (rng(1, 5), rng(1, 5)), lambda q: q[0] != q[1] and q[0] + q[1] < 9 and gcd(*q) == 1 and q not in ((2, 3), (3, 4)))
        c = 'blue' if not o else 'orange'
        return a, b, pic(f'What fraction is {c}? □', f'{b if o else a}/{a + b}', 'g5Cnts', a, b, 1, say=f'The fraction that is {c} is / □.', how='Count all the parts first.')
    x, y = p(0), p(1)
    a, b = until(lambda: (rng(1, 6), rng(1, 7)), lambda q: q[0] != q[1] and gcd(*q) == 1 and q not in ((2, 3), (3, 4)))
    n, d = one((1, 4), (2, 5), (3, 5), (1, 6), (2, 7), (3, 8), (5, 9), (4, 7), (5, 8), (1, 5))
    return [x[2], y[2], ask(f'red : green = {a} : {b}. Red is □/{a + b}', a), ask(f'{n}/{d} are red. red : not red = {n} : □', d - n)]


def ratio_prob():
    F = pick([('dates', 'figs'), ('cows', 'sheep'), ('red', 'blue'), ('cats', 'dogs'), ('boys', 'girls')], 3)
    a, k = rng(3, 9), rng(3, 9)
    p, q = until(lambda: (rng(2, 5), rng(2, 7)), lambda x: gcd(*x) == 1)
    m = rng(2, 5)
    r, s, t = rng(1, 3), rng(2, 4), rng(2, 6)
    r = r if gcd(r, s) == 1 and r != s else 1
    if s == 1 or r == s:
        s = 3
    x, y = pick([2, 3, 4, 5], 2)
    n = rng(3, 5)
    if gcd(x, y) > 1:
        x, y = 2, 3
    return [ask(f'1 : {a} = {k} : □', a * k), ask(f'{p} {F[0][0]} for every {q} {F[0][1]}. {p * m} {F[0][0]}: □ {F[0][1]}', q * m), ask(f'{x} {F[1][0]} for every {y} {F[1][1]}. {y * n} {F[1][1]}: □ {F[1][0]}', x * n), ask(f'{F[2][0]} : {F[2][1]} = {r} : {s}. {(r + s) * t} in all: □ {F[2][0]}', r * t)]


def ratio_table():
    F = pick([('dates', 'figs'), ('cups', 'spoons'), ('pens', 'books'), ('red', 'blue'), ('boys', 'girls'), ('eggs', 'cakes')], 4)
    out = []
    for i, (x, y) in enumerate(F):
        a, b = until(lambda: (rng(1, 5), rng(2, 7)), lambda q: gcd(*q) == 1 and q not in ((3, 4), (5, 2)))
        k = rng(2, 5)
        up = i == 2
        rows = [[x, a, '?' if up else a * k], [y, b, b * k if up else '?']]
        out.append(pic('What is the missing number? □', a * k if up else b * k, 'g5Tab', rows, 2, say='The missing number is / □.', how=f'Do the same × to both rows.'))
    return out


def proportion():
    I = pick(['books', 'pens', 'juices', 'cakes', 'caps', 'toys'], 3)
    n, c, k = rng(2, 4), rng(5, 12), rng(2, 4)
    m, d = rng(3, 6), rng(2, 9)
    t = rng(7, 10)
    p, e = one((2, 1.5), (4, 0.5), (3, 1.2), (5, 0.8), (2, 2.4), (4, 1.1)), rng(2, 3)
    x, y = rng(2, 4), rng(12, 20)
    return [ask(f'{n} {I[0]} cost QR {n * c}. {n * k} {I[0]}: QR □', n * c * k), ask(f'{m} {I[1]} cost QR {m * d}. 1 costs QR □', d), ask(f'1 box holds {y} pencils. {t} boxes: □', y * t), ask(f'{x} {I[2]} cost QR {x * 4 + x}. {x + 1} {I[2]}: QR □', 5 * (x + 1)) if R.random() < .4 else ask(f'{x} {I[2]} cost QR {x * d}. {x + 3} {I[2]}: QR □', d * (x + 3))]


def recipes():
    F = pick(['flour', 'sugar', 'rice', 'dates', 'oats'], 3)
    a, g, k = rng(2, 5), one(100, 150, 200, 250), rng(2, 4)
    b, h = one(8, 10, 12, 6), one(200, 300, 400, 500)
    c, e = rng(2, 5), rng(2, 4)
    m = rng(2, 4)
    q, r = one(2, 4), one(100, 200, 300, 400)
    n = one(3, 5)
    return [pic('How many eggs? □', e * k, 'g5Tab', [['people', a, a * k], ['eggs', e, '?']], 2, say='You need / □ eggs.', how='Do the same × to both rows.'),
            ask(f'{a} people: {g} g {F[0]}. {a * m} people: □ g', g * m), ask(f'{b} people: {h} g {F[1]}. {b // 2} people: □ g', h // 2), ask(f'{q} people: {r * q // 2} g {F[2]}. 1 person: □ g', r // 2)]


def pie_frac():
    P = pick([(1, 2), (1, 4), (3, 4), (2, 5), (4, 5), (2, 3), (3, 8), (5, 8), (1, 3), (5, 6), (1, 5)], 3)

    def p(a, d):
        k = rng(3, 9)
        return pic(f'{d * k} children. How many blue? □', a * k, 'g5PieN', a, d, say='□ children / chose blue.', how='What fraction is blue? Find that fraction of the total.')
    a, d = one((1, 4), (1, 5), (1, 6), (1, 3), (1, 8))
    v = rng(3, 9)
    return [pic('What fraction is blue? □', f'{P[0][0]}/{P[0][1]}', 'g5PieN', *P[0], say='The fraction is / □.', how='Blue parts over all the parts.'), p(*P[1]), p(*P[2]), ask(f'1/{d} of the pie is {v}. Total: □', d * v)]


def pie_draw():
    T = pick([12, 18, 20, 30, 36, 40, 60, 90, 10], 3)
    d = 360 // T[1]
    n = rng(3, 9)
    e, m = one(4, 5, 6, 9, 10, 12), rng(3, 9)
    f = one(2, 3, 4, 6, 8, 5)
    return [ask(f'{T[0]} children: 360° ÷ {T[0]} = □°', 360 // T[0]), ask(f'1 child is {e}°. {m} children: □°', e * m), ask(f'1/{f} of 360° = □°', 360 // f), ask(f'{T[1]} children. {min(n, T[1] - 1)} chose red: □°', min(n, T[1] - 1) * d)]


DAYS = ['Sun', 'Mon', 'Tue', 'Wed']


def dual():
    a = pick([6, 8, 9, 10, 11, 12, 13, 14, 15], 4)
    b = pick([2, 3, 4, 5, 6, 7], 4)
    a = [x if x > y else y + 3 for x, y in zip(a, b)]
    i, j, k, m = pick(range(4), 4)
    v = [DAYS, a, b, 16, 4]

    def p(t, r, h, s): return pic(t, r, 'g5Chart', *v, h, say=s, how='Blue is school lunch. Orange is home lunch.')
    v = [DAYS, [x + x % 2 for x in a], [x + x % 2 for x in b], 16, 2]
    a, b = v[1], v[2]
    return [p(f'{DAYS[i]}: how many school meals?', a[i], i, '□ children / had a school meal.'), p(f'{DAYS[j]}: how many home meals?', b[j], j, '□ children / had a home meal.'), p(f'{DAYS[k]}: school minus home?', a[k] - b[k], k, '□ more children / had a school meal.') if a[k] > b[k] else p(f'{DAYS[k]}: how many school meals?', a[k], k, '□ children.'), p(f'{DAYS[m]}: how many meals in all?', a[m] + b[m], m, 'There are / □ children in all.')]


def line_g(kind):
    def go():
        if kind == 'draw':
            top, st, u, X = 10, 1, 'km', 'Day'
            a = [rng(2, 9) for _ in range(6)]
            t = 'How many km on day {}? □'
        else:
            top, st, u, X = one((20, 4, 'cm', 'Time (weeks)'), (50, 10, 'cm', 'Time (weeks)'), (10, 2, 'cm', 'Time (weeks)'))
            a = [0]
            for _ in range(5):
                a.append(min(top, a[-1] + one(0, st, st, 2 * st) if len(a) > 1 else st))
            t = 'How many cm after {} weeks? □'
        hd = list(range(6))
        i, j, k = pick(range(1, 6), 3)

        def p(n): return pic(t.format(n) if n > 1 or kind == 'draw' else 'How many cm after 1 week? □', a[n], 'g5Chart', hd, a, 0, top, st if kind != 'draw' else 2, n, X, say='It is / □ ' + u + '.', how='Go up to the line. Then go across.')
        if kind == 'draw':
            D = [([20, 45, 60, 80], '10s'), ([15, 30, 55, 70], '10s'), ([3, 5, 8, 10], '1s'), ([200, 450, 600, 800], '100s'), ([2, 6, 7, 9], '1s'), ([150, 300, 500, 700], '100s'), ([25, 40, 65, 90], '10s')]
            d = one(*D)
            y = [2, 4, 6, 8]
            return [p(i), p(j), p(k), [f'Scale for {", ".join(map(str, d[0]))}: 1s, 10s or 100s?', d[1]]]
        n = rng(1, 4)
        q = pic(f'Week {n} to {n + 1}: up how many cm?', a[n + 1] - a[n], 'g5Chart', hd, a, 0, top, st, n + 1, X, say='It grew / □ cm.', how='Read both points. Then subtract.')
        return [p(i), p(j), p(k), q]
    return lambda: until(go, lambda s: len({x[0] + str(x[2:]) for x in s}) == 4 and (kind == 'draw' or s[3][1] != '0'))


def lplot():
    H = one(['1/4', '1/2', '3/4', '1'], ['1/2', '1', '1 1/2', '2'], ['1/8', '3/8', '5/8', '7/8'], ['1/4', '1/2', '3/4', '1'])
    H = one(['1/4', '1/2', '3/4', '1'], ['1/8', '3/8', '5/8', '7/8'], ['1/5', '2/5', '3/5', '4/5'])
    v = until(lambda: [rng(1, 5) for _ in range(4)], lambda v: len(set(v)) > 2 and max(v) < 6)
    i, j = pick(range(3), 2)
    k = 0
    d = Q(H[-1] if H[-1] != '1' else 1) - Q(H[0])
    say = 'It is / □.'
    return [pic('How many orange X’s? □', v[i], 'g5Plot', H, v, i, say='There are / □.', how='Count the orange X’s.'), pic('How many orange X’s? □', v[j], 'g5Plot', H, v, j, say='There are / □.', how='Count the orange X’s.'), pic('How many X’s in all? □', sum(v), 'g5Plot', H, v, None, say='There are / □ in all.', how='Each X is 1 piece of data.'),
            [f'{H[0]} × {v[0]}', M(Q(H[0]) * v[0])] if v[0] > 1 else [f'{H[1]} × {max(2, v[1])}', M(Q(H[1]) * max(2, v[1]))]]


def two_seq():
    a, m = one((2, 2), (3, 2), (1, 5), (2, 3), (4, 2), (3, 3), (1, 4), (5, 2), (1, 3), (5, 3), (2, 5), (2, 4))
    b, n = until(lambda: (rng(2, 6), rng(2, 3)), lambda q: q not in ((a, m), (4, 2)))
    f = lambda d: [i * d for i in range(4)]
    x, y = pick([3, 4, 5, 6, 7, 8, 9], 2)
    A, B = f(b), f(b * n)
    B2 = B[:3] + ['?']
    return [ask(f'Add {x}: 0, {x}, {2 * x}, □', 3 * x), ask(f'Add {y}: 0, {y}, {2 * y}, {3 * y}, □', 4 * y), pic('What is the missing number? □', b * n * 3, 'g5Tab', [[f'Add {b}', *A], [f'Add {b * n}', *B2]], 4, say='The missing number is / □.', how='Use the rule again.'),
            pic('B is how many times A? □', m, 'g5Tab', [['A', *f(a)], ['B', *f(a * m)]], 3, say='B is / □ times A.', how='Look at 1 column. Divide.')]


def ord_pairs():
    def p(i):
        a, b = until(lambda: (rng(1, 5), rng(1, 6)), lambda q: q[0] != q[1] and q not in ((2, 6), (1, 3)))
        c = rng(1, 3)
        x, y = [k * a for k in range(4)], [k * b for k in range(4)]
        return pic(f'What is the pair? ' + (f'({x[c]}, □)' if i else f'(□, {y[c]})'), y[c] if i else x[c], 'g5Tab', [['x', *x], ['y', *y]], c + 1, say='The missing number is / □.', how='x comes first. Then y.')
    a, m = rng(1, 5), rng(2, 5)
    if m == 3:
        m = 4
    P = [(a * k, a * k * m) for k in (1, 2)]
    return [p(1), p(0), p(1), ask(f'({P[0][0]}, {P[0][1]}), ({P[1][0]}, {P[1][1]}): y is □ times x', m)]


def mean_():
    def L(n, lo=1, hi=12): return until(lambda: [rng(lo, hi) for _ in range(n)], lambda v: sum(v) % n == 0 and len(set(v)) > n - 1 and sorted(v) not in ([2, 4, 6], [3, 4, 8, 9], [3, 5, 7], [2, 5, 8]))
    a, b, c = L(3, 1, 9), L(3, 2, 14), L(4, 1, 10)
    n, m = rng(3, 6), rng(5, 12)
    return [pic('What is the mean? □', sum(a) // 3, 'g5Towers', a, say='The mean is / □.', how='Add them all. Divide by 3.'), ask(f'Mean of {b[0]}, {b[1]} and {b[2]} = □', sum(b) // 3), ask(f'Mean of {c[0]}, {c[1]}, {c[2]} and {c[3]} = □', sum(c) // 4), ask(f'Mean of {n} numbers is {m}. Total = □', n * m)]


# ---- borrowed from Grade 4: decimals
def dfacts():
    a, b = one((2, 5), (4, 3), (5, 4), (2, 7), (1, 6), (5, 3), (4, 2))
    c, d = one((9, 4), (8, 5), (7, 2), (6, 4), (9, 6), (7, 3))
    e, f = until(lambda: (digits(2), digits(2)), lambda q: q[0] + q[1] < 99 and q[0] % 10 + q[1] % 10 < 10)
    g, h = until(lambda: (digits(2), digits(2)), lambda q: q[0] // 10 > q[1] // 10 and q[0] % 10 > q[1] % 10)
    return [ex(a / 10, '+', b / 10), ex(c / 10, '−', d / 10), ex(e / 100, '+', f / 100), ex(g / 100, '−', h / 100)]


def comp1():
    a, b, c, d = rng(1, 9), digits(2), digits(2), digits(3)
    b, c = [x if x % 10 else x + 1 for x in (b, c)]
    return [ask(f'{N(a / 10)} + □ = 1', 1 - a / 10), ask(f'{b} + □ = 100', 100 - b), ask(f'{N(c / 100)} + □ = 1', 1 - c / 100), ask(f'{N(d / 1000)} + □ = 1', 1 - d / 1000)]


def across1():
    a, c = rng(5, 9), rng(6, 9)
    b, d = rng(11 - a, 9), rng(11 - c, 9)
    e = rng(12, 16)
    f = rng(e - 9, 9)
    g = until(lambda: (digits(2), digits(2)), lambda q: q[0] + q[1] > 100 and q[0] % 10 and q[1] % 10)
    return [ex(a / 10, '+', b / 10), ex(c / 10, '+', d / 10), ex(e / 10, '−', f / 10), ex(g[0] / 100, '+', g[1] / 100)]


def dstrat():
    a, b = rng(2, 9), digits(3)
    c, d = rng(11, 18), rng(2, 8) + one(.25, .3, .4, .15, .45, .5)
    e, f = rng(2, 7) + .99, rng(11, 48) / 10
    g, h = rng(11, 59) / 10, rng(5, 9)
    if g % 1 == 0:
        g += .1
    return [ex(g, '+', h), ex(a, '+', b / 100), ex(c, '−', d), ex(e, '+', f)]


def dseq():
    def p(k, up, lo, hi, s):
        a = no10(lo, hi)
        v = [a + (i if up else 3 - i) * s for i in range(4)]
        return ask(', '.join(f'{x / 10 ** k:.{k}f}' for x in v[:3]) + ', □', f'{v[3] / 10 ** k:.{k}f}')
    return until(lambda: [p(1, 1, 11, 60, rng(2, 5)), p(1, 0, 11, 60, rng(2, 6)), p(2, 1, 101, 500, one(2, 3, 4, 5, 11, 12)), p(2, 0, 101, 500, one(2, 3, 4, 5))], lambda s: not any(x[1].endswith('0') for x in s))


def cmp_dec():
    def row(x, y, p): return [f'{x} □ {y}', '<' if float(x) < float(y) else '>' if float(x) > float(y) else '=']

    def close():
        a, b = digits(3), 0
        s = str(a)
        i = rng(0, 1)
        t = s[:i + 1] + s[i + 1:][::-1] if i == 0 else s[0] + s[2] + s[1]
        w = rng(0, 9)
        return row(f'{w}.{s}', f'{w}.{t}', 3)
    a, w = rng(2, 9), rng(0, 9)
    n = no10(11, 89)
    m = digits(2)
    o = row(f'{w}.{a}', f'{w}.{n}', 0)
    z = one(row(f'0.{m}', f'0.{str(m)[0]}0{str(m)[1]}', 0), row(f'0.{a}', f'0.{a}00', 0), row(f'{w}.{m}', f'{w}.{m}0', 0))
    return [o, close(), z, close()]


SPEC = {
    'g5-1-step-function-machines': ('1-step function machines', ['g5mach', [6, '×', 7], [8, '×', 4], [5, '×', 9]], mach1, []),
    'g5-2-step-function-machines': ('2-step function machines', ['g5mach2', [4, '×', 3, '−', 2], [5, '×', 3, '+', 2], [6, '×', 2, '+', 5]], mach2, []),
    'g5-add-and-subtract-any-two-fractions': ('Add and subtract fractions', ['g5fany', [1, 4, 1, 3, '+'], [2, 3, 1, 5, '+'], [1, 2, 1, 4, '+']], any_two, ['1/5 + 3/4 = □/20', '2/3 + 3/4 = □/12']),
    'g5-add-and-subtract-decimals': ('Add and subtract decimals', ['g5dcol', ['2.5', '3.16', '+'], ['4.7', '2.05', '+'], ['1.6', '5.32', '+']], dcols('mix'), []),
    'g5-add-and-subtract-integers': ('Add and subtract big numbers', ['g5icol', [34608, 21087], [42517, 15326], [51246, 23319]], ints, []),
    'g5-add-and-subtract-simple-fractions': ('Add and subtract fractions', ['fadd', [1, 2, 1, 4], [1, 3, 1, 6], [1, 5, 3, 10]], simple_two, ['1/3 + 7/12 = □/12', '3/4 − 5/8 = □/8']),
    'g5-add-mixed-numbers': ('Add mixed numbers', ['g5mixadd', [2, 1, 3, 1, 1, 2], [3, 1, 4, 2, 1, 3], [1, 2, 5, 3, 1, 4]], mixed_add, []),
    'g5-add-or-multiply': ('Add or multiply?', ['g5link', [2, 4], [4, 3], [5, 3]], add_mult, ['9 is □ more than 3', '9 is □ times the size of 3']),
    'g5-angles-in-a-triangle': ('Angles in a triangle', ['g5trisum', [70, 50], [65, 45], [80, 40]], tri_sum, []),
    'g5-angles-in-a-triangle-missing-angles': ('Find missing angles', ['g5triline', [60, 130], [65, 135], [70, 125]], tri_line, []),
    'g5-angles-in-a-triangle-special-cases': ('Triangles with equal sides', ['g5iso', [40], [100]], iso, []),
    'g5-angles-in-polygons': ('Angles in polygons', ['g5poly', [5], [6], [7]], polygons, ['6 × 180° = □°', '1,080° ÷ 8 = □°', '8 sides: 8 − 2 = □ triangles']),
    'g5-angles-in-quadrilaterals': ('Angles in quadrilaterals', ['g5quad', [75, 105, 85], [80, 110, 75]], quads, []),
    'g5-area-and-perimeter': ('Area and perimeter', ['g5per', [6, 4], [8, 5], [9, 3]], area_per, []),
    'g5-area-of-a-parallelogram': ('Area of a parallelogram', ['g5para', [6, 5, 5.6], [8, 4, 5], [9, 5, 6]][:1] + [[8, 4, 5], [9, 5, 6]], para_area, []),
    'g5-area-of-a-right-angled-triangle': ('Area of a right triangle', ['g5rtri', [8, 6], [7, 6], [6, 3]], lambda: tri_area(1), []),
    'g5-area-of-a-triangle-counting-squares': ('Count squares in a triangle', ['g5count', [4, 1]], tri_count, []),
    'g5-area-of-any-triangle': ('Area of any triangle', ['g5atri', [6, 3, 2, 4], [7, 6, 2, 7]], lambda: tri_area(0), []),
    'g5-calculate-angles': ('Find the missing angle', ['g5angs', [180, 98], [180, 70], [180, 130]], calc_angles, []),
    'g5-calculate-with-metric-measures': ('Same unit, then calculate', ['g5sameu', [1.5, 'm', 50, 'cm', 100], [2.5, 'm', 25, 'cm', 100]], metric_calc, []),
    'g5-circles': ('Radius and diameter', ['g5circ', [5], [12], [13]], circles, []),
    'g5-classify-two-dimensional-figures-in-a-hierarchy': ('Shape families', ['g5tree', ['rectangle', 'square']], hierarchy, []),
    'g5-common-factors': ('Common factors', ['g5cf', [8, 12], [12, 20], [15, 20]], com_fac, []),
    'g5-common-multiples': ('Common multiples', ['g5cm', [4, 6], [6, 8], [2, 9]], com_mul, []),
    'g5-compare-and-order-denominator': ('Compare fractions', ['fcmp', [2, 3, 3, 4], [3, 4, 5, 8], [1, 2, 3, 8]], cmp_den, ['3/5 □ 2/3']),
    'g5-compare-and-order-numerator': ('Same numerator: compare', ['g5fnum', [4, 9, 5], [2, 3, 7], [3, 5, 8]], cmp_num, ['4/7 □ 4/5', '3/10 □ 3/11']),
    'g5-compare-and-order-any-integers': ('Compare big numbers', ['cmp', [247612, 247162], [532418, 534218]], cmp_ints, ['3,218,000 □ 3,281,000']),
    'g5-compare-digit-values-a-digit-is-worth-10-times-the-place-to-its-right-and-1-10-of-the-place-to-its-left': ('10 times as much, 1/10 as much', ['g5ten', [5], [3], [7]], ten_times, []),
    'g5-consolidation-of-arithmetic': ('Which step comes first?', ['g5par', [3, 8, 4], [2, 7, 5]], arithmetic, []),
    'g5-convert-customary-units-of-length-inches-feet-yards-miles': ('Inches, feet and yards', ['g5unit', [5, 'feet', 'inches', 12, 'foot'], [4, 'yards', 'feet', 3, 'yard']], customary, ['8 feet = □ inches', '24 feet = □ yards']),
    'g5-convert-metric-measures': ('Convert metric units', ['g5unit', [3.7, 'km', 'm', 1000, 'km'], [4, 'm', 'cm', 100, 'm'], [2.9, 'kg', 'g', 1000, 'kg']], metric, ['4 km = □ m', '900 cm = □ m']),
    'g5-decimal-and-fraction-equivalents': ('Fractions as decimals', ['g5f2d', [4, 5], [19, 20], [8, 25]], f_dec, []),
    'g5-divide-a-fraction-by-an-integer': ('Divide a fraction', ['g5fsh', [6, 7, 2], [6, 8, 3], [8, 9, 4]], f_div_int, ['6/7 ÷ 3', '1/9 ÷ 3']),
    'g5-divide-a-whole-number-by-a-unit-fraction': ('How many parts fit?', ['ufdiv', [3, 4], [2, 3], [4, 2], [2, 5]], w_div_uf, ['3 ÷ 1/5', '4 ÷ 1/3']),
    'g5-divide-any-fraction-by-an-integer': ('Divide any fraction', ['g5fspl', [3, 5, 2], [2, 3, 3], [3, 4, 2]], f_div_any, ['5/6 ÷ 3']),
    'g5-divide-by-10-100-and-1000': ('Divide by 10, 100 and 1,000', ['shift', [210, 1, 0], [434, 2, 0], [365, 2, 0]], shift('d'), []),
    'g5-divide-by-a-decimal': ('Divide by a decimal', ['g5ddiv', [12, 3], [15, 5], [16, 4]], d_div_d, ['2.4 ÷ 0.3', '0.6 ÷ 0.2']),
    'g5-divide-decimals-by-integers': ('Share a decimal', ['g5dsh', [3.96, 3], [4.86, 2], [6.93, 3]], d_div_i, ['7.32 ÷ 3']),
    'g5-division-using-factors': ('Divide using factors', ['g5dfac', [390, 10, 3], [720, 6, 4], [540, 10, 2]], div_fac, []),
    'g5-draw-pie-charts': ('Degrees in a pie chart', ['g5pdeg', [36, 10], [40, 10], [20, 6]], pie_draw, []),
    'g5-draw-shapes-accurately': ('Draw a triangle: angles', ['g5draw', [8, 30, 80], [6, 50, 60]], draw_tri, []),
    'g5-dual-bar-charts': ('Read a dual bar chart', ['g5chart', [['Sun', 'Mon', 'Tue', 'Wed'], [10, 8, 13, 12], [6, 11, 7, 4], 16, 4, 2]], dual, []),
    'g5-end-of-year-investigation-projects': ('Math for a project', ['g5frof', [6, 24], [5, 15], [3, 12]], projects, []),
    'g5-equivalent-fractions-and-simplifying': ('Simplify fractions', ['g5simp', [6, 9, 3], [12, 20, 4], [4, 10, 2]], simplify, ['9/12 = □/4']),
    'g5-equivalent-fractions-on-a-number-line': ('Fractions on a number line', ['g5eqline', [3, 4, 2], [2, 5, 2]], f_line, []),
    'g5-equivalent-fractions-decimals-and-percentages': ('Fraction, decimal, percent', ['g5fdp', [56], [43], [27]], fdp, ['36% = □/100', '36% as a decimal = □', '0.6 = □%']),
    'g5-evaluate-expressions-with-parentheses-brackets-and-braces': ('Work from the inside out', ['g5lay', [2, 3, 10, 4], [3, 2, 8, 6]], brackets, []),
    'g5-factors': ('Factors', ['g5fac', [24], [20], [6]], fac, []),
    'g5-find-pairs-of-values': ('Find pairs of values', ['g5pair', [5, 2], [6, 2], [9, 4]], pairs, []),
    'g5-find-the-area-of-a-rectangle-with-fractional-side-lengths': ('Area with fraction sides', ['g5frect', [1, 2, 1, 3], [1, 4, 1, 4], [3, 5, 1, 2]], f_area, ['2/3 × 3/4']),
    'g5-form-equations': ('Write an equation', ['g5form', [3, 21], [4, 24], [2, 14]], form_eq, []),
    'g5-form-expressions': ('Write an expression', ['g5expr', [2, 3], [3, 2], [2, 5]], form_expr, ['5 more than y', 'Double y', '3a + 2 + a + a = □a + 2']),
    'g5-form-ordered-pairs-from-corresponding-terms': ('Make ordered pairs', ['g5opair', [1, 2], [2, 1]], ord_pairs, []),
    'g5-formulae': ('Use a formula', ['g5fmla', [9, 3, 4], [6, 2, 5]], formula, []),
    'g5-fraction-line-plots': ('Read a line plot', ['g5lplot', [['1/4', '1/2', '3/4', '1'], [2, 3, 1, 1], 1]], lplot, []),
    'g5-fraction-of-an-amount': ('Fraction of an amount', ['g5of', [5, 6, 30], [2, 3, 36], [3, 4, 20]], f_of, ['3/5 of 200', '5/6 of 240']),
    'g5-fraction-of-an-amount-find-the-whole': ('Find the whole', ['g5whole', [2, 5, 50], [1, 3, 18], [2, 3, 20]], f_whole, ['1/3 of □ = 20']),
    'g5-fractions-as-division': ('Fractions as division', ['fdiv', [3, 4], [2, 3], [4, 5]], f_as_div, ['1/8 = □', '7 ÷ 3']),
    'g5-fractions-to-percentages': ('Fractions to percents', ['pct', [3, 5], [1, 20], [17, 20]], f_pct, ['9/10 = □%']),
    'g5-generate-two-sequences-using-two-different-rules': ('Two number patterns', ['g5seq', [3, 2], [2, 2], [1, 5]], two_seq, []),
    'g5-imperial-measures': ('Customary units', ['g5unit', [10, 'feet', 'inches', 12, 'foot'], [5, 'gallons', 'pints', 8, 'gallon']], imperial, ['7 feet = □ inches', '160 ounces = □ pounds']),
    'g5-introduction-to-long-division': ('Steps of long division', ['g5ldiv', [13, 4, 6], [13, 5, 7], [34, 1, 7]], longdiv('intro'), []),
    'g5-introduction-to-the-ratio-symbol': ('Write a ratio', ['g5ratio', [3, 2], [4, 5], [5, 3]], ratio_sym, []),
    'g5-line-graphs': ('Read a line graph', ['g5lineg', [[0, 2, 5, 9, 12, 14], 16, 4, 4, 'cm']], line_g('read'), []),
    'g5-long-division-with-remainders': ('Find the remainder', ['g5rem', [39, 16], [74, 14], [50, 14]], longdiv('rem'), []),
    'g5-measure-and-classify-angles': ('Types of angles', ['g5type', [140], [115]], classify, []),
    'g5-mental-calculations-and-estimation': ('Work it out in your head', ['g5adj', [39, 13], [49, 25], [59, 24]], mental, ['57 + 35']),
    'g5-metric-measures': ('Choose the best unit', ['g5munit', []], best_unit2, []),
    'g5-miles-and-kilometres': ('Miles and kilometers', ['g5mile', [3], [2], [4]], miles, ['20 miles ≈ □ km', '72 km ≈ □ miles']),
    'g5-mixed-questions-with-fractions': ('Which step comes first?', ['g5fops', [2, 7, 2], [1, 9, 3]], f_mixed, []),
    'g5-multi-step-problems': ('Fractions in steps', ['g5fthree', [4, 3, 2, 8], [2, 5, 3, 8]], multi_frac, ['3/4 − 1/5']),
    'g5-multiplication-as-scaling': ('Greater or less?', ['g5scale', [3, 4, 8], [2, 3, 9], [5, 4, 10]], scaling, ['3/5 × 40 □ 40']),
    'g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern': ('Powers of 10', ['shift', [4.6, 2, 1, 1], [3.7, 2, 1, 1], [5.2, 2, 1, 1]], shift('e'), ['6.3 × 10²', '45 ÷ 10³']),
    'g5-multiply-and-divide-decimals-in-context': ('Find the whole or one part', ['g5ctx', [0.7, 8, 'm'], [0.6, 5, 'm'], [0.4, 6, 'm']], d_ctx, []),
    'g5-multiply-by-10-100-and-1000': ('Times 10, 100 and 1,000', ['shift', [3.12, 2, 1], [2.3, 2, 1], [4.56, 2, 1]], shift('x'), ['4.7 × 100', '0.629 × 1,000']),
    'g5-multiply-decimals-by-decimals': ('Multiply decimals', ['g5dxd', [3, 4], [5, 7], [4, 6]], d_x_d, ['0.6 × 0.3', '1.4 × 0.2']),
    'g5-multiply-decimals-by-integers': ('Multiply decimals', ['dmul', [0.6, 4], [0.7, 6], [0.8, 3]], d_x_i, ['4.3 × 4', '0.5 × 3', '0.05 × 3']),
    'g5-multiply-fractions-by-fractions': ('Multiply fractions', ['fxf', [1, 2, 1, 3], [1, 4, 1, 3], [3, 4, 1, 2]], f_x_f, ['1/5 × 1/2', '3/4 × 2/9']),
    'g5-multiply-fractions-by-integers': ('Fraction times a number', ['g5fxn', [2, 5, 4], [2, 5, 3], [3, 5, 4]], f_x_int, ['3/7 × 4', '1 3/4 × 3']),
    'g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number': ('Steps of column times', ['g5twod', [1207, 3, 6], [214, 3, 2]], col_mult('4'), []),
    'g5-negative-numbers': ('Numbers below 0', ['g5neg', [1, 4], [2, 5], [3, 7]], negatives, ['2 − 6 = □', '−5 + 8 = □', 'From 7 °C to −3 °C: □ degrees']),
    'g5-nets-of-3d-shapes': ('Nets of 3D shapes', ['g5net', ['prism3', 0], ['pyramid', 0]], nets, []),
    'g5-number-line-to-10000000': ('Read a number line', ['g5int', [10000000, 5, 3], [1000000, 10, 7]], number_line, []),
    'g5-numbers-to-1000000': ('What is the digit worth?', ['digit', [362415, 10000], [581394, 1000]], big_pv(6), ['The 4 in 472,692 is worth □']),
    'g5-numbers-to-10000000': ('What is the digit worth?', ['digit', [1482365, 100000], [6352918, 100000]], big_pv(7), ['The 4 in 2,741,906 is worth □']),
    'g5-order-fractions-decimals-and-percentages': ('Write them as hundredths', ['g5hund', [3, 5, 35], [2, 5, 24], [7, 20, 33]], ord_fdp2, ['4/5 □ 85%']),
    'g5-order-of-operations': ('Which step comes first?', ['ops', [2, 5, 2], [7, 4, 3], [6, 3, 5]], order_ops, []),
    'g5-percentage-of-an-amount-multi-step': ('Build a percent', ['g5pctm', [30, 500], [40, 300], [60, 200]], pct_multi, ['30% of 600 = □', '75% of 320 = □', '99% of 6,000 = □']),
    'g5-percentage-of-an-amount-one-step': ('Percent of an amount', ['pctof', [25, 120], [50, 120], [20, 40]], pct1, ['25% of 240 = □', '10% of 240 = □', '20% of 380 = □']),
    'g5-percentages-missing-values': ('Find the whole from a percent', ['g5pctw', [25, 35], [25, 60], [50, 25]], pct_whole, ['25% of □ = 45', '15% of □ = 90']),
    'g5-pie-charts-with-percentages': ('Percents in a pie chart', ['g5piep', [40, 150], [20, 300], [30, 200]], pct_pie, []),
    'g5-place-value-integers-and-decimals': ('What is the digit worth?', ['digit', [43.526, 0.01], [68.194, 0.1]], pv_dec, ['The 3 in 3.041 is worth □', 'The 3 in 70.36 is worth □']),
    'g5-place-value-within-1': ('Tenths to thousandths', ['g5pv1', [3, 5, 2], [3, 8, 1], [6, 2, 4]], pv_1, ['0.573 = 0.5 + □ + 0.003', '0.573 = □ + 0.07 + 0.003', '0.573 = 0.5 + 0.07 + □']),
    'g5-powers-of-10': ('Times and divide by 10s', ['shift', [256, 2, 1], [314, 2, 1], [478, 2, 1]], shift('p'), ['5,241 × 100', '52,410 ÷ 10']),
    'g5-primes-to-100': ('Prime or not prime?', ['g5prime', [8, 2], [10, 2], [7]], primes, ['Is 31 prime?']),
    'g5-problem-solving-across-strands': ('One step at a time', ['g5chg', [3, 12, 50], [4, 9, 50]], strands, []),
    'g5-proportion-problems': ('Same times for both', ['g5rt', [2, 18, 3, 'books', 'QR'], [3, 36, 2, 'boxes', 'pencils']], proportion, []),
    'g5-ratio-and-fractions': ('Ratio and fractions', ['g5rfrac', [3, 4], [2, 5], [1, 2]], ratio_frac, []),
    'g5-ratio-problems': ('Ratio problems', ['g5rt', [2, 3, 4, 'red', 'blue'], [2, 7, 2, 'cows', 'sheep']], ratio_prob, ['1 : 4 = 10 : □']),
    'g5-read-and-interpret-pie-charts': ('Read a pie chart', ['g5piefr', [3, 5, 30], [5, 8, 56]], pie_frac, []),
    'g5-read-and-plot-points-in-four-quadrants': ('Points in 4 quadrants', ['g5pt', [-4, 2, 1], [-2, -3, 1]], coords(1), []),
    'g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form': ('Read and write decimals', ['g5dwords', [7, 462], [2, 345]], d_words, []),
    'g5-read-and-write-numbers-to-10000000': ('Write big numbers in digits', ['g5big', ['three million, fifty-two thousand', ['three million', 3000000], ['fifty-two thousand', 52000]], ['one million, twenty-six thousand', ['one million', 1000000], ['twenty-six thousand', 26000]]], big_words, ['half a million = □']),
    'g5-reason-from-known-facts': ('Use a fact you know', ['g5know', [3, 4], [7, 8], [6, 8]], known, []),
    'g5-reasoning-tasks': ('Is it true? Check it', ['g5odd', [3, 5], [7, 9]], reasoning, []),
    'g5-recipes': ('Change a recipe', ['g5rt', [4, 600, 2, 'people', 'mL of water'], [2, 150, 3, 'people', 'g of rice']], recipes, []),
    'g5-reflections': ('Reflect a point', ['g5refl', [3, 2], [4, 1]], reflect, []),
    'g5-round-any-integer': ('Round big numbers', ['round', [427241, 10000], [563180, 10000]], rounding('int'), ['Round 34,682 to the nearest 1,000', 'Round 4,712,300 to the nearest 1,000,000']),
    'g5-round-decimals': ('Round decimals', ['round', [5.47, 0.1, 'tenth'], [3.82, 0.1, 'tenth']], rounding('dec'), ['Round 6.84 to the nearest whole number', 'Round 6.84 to the nearest tenth', 'Round 22.745 to the nearest hundredth']),
    'g5-rules-of-divisibility': ('Can you divide it?', ['g5div3', [522], [351]], divis, ['Is 702 divisible by 3?', 'Is 702 divisible by 9?', 'Is 14 divisible by 4?']),
    'g5-scale-drawing': ('Scale drawing', ['g5scaled', [2, 6], [5, 4], [4, 5]], scale_draw, []),
    'g5-shapes-same-area': ('Different shape, same area', ['g5same', [3, 4, [[0, 2], [0, 2], [0, 8]]]], same_area, []),
    'g5-short-division': ('Short division', ['g5sdiv', [859, 6], [742, 5]], shortdiv, []),
    'g5-similar-shapes': ('Similar shapes', ['g5sf', [3, 2, 2], [4, 3, 2]], scale_f('sim'), []),
    'g5-solve-1-step-equations': ('Solve 1-step equations', ['g5eq1', [3, 5], [6, 7], [4, 9]], eq1, ['y + 5 = 11. y = □', '3x = 21. x = □']),
    'g5-solve-2-step-equations': ('Solve 2-step equations', ['g5eq2', [2, 4, 2], [3, 6, 3]], eq2, ['3b + 4 = 19. b = □']),
    'g5-solve-multi-step-problems': ('What do I find first?', ['g5bags', [12, 16, 9], [10, 14, 6]], multi_steps, []),
    'g5-solve-problems-with-coordinates': ('Points and rectangles', ['g5rectpt', [-3, -2, 4, 3, 1], [-2, -4, 3, 2, 1]], coord_prob(1), []),
    'g5-solve-problems-with-division': ('Break apart to divide', ['div1', [4, 100, 40], [6, 100, 30]], div_ways, ['868 ÷ 4', '800 ÷ 4', '68 ÷ 4']),
    'g5-solve-problems-with-multiplication': ('Quick ways to multiply', ['g5x99', [63], [45]], mult_ways, ['53 × 99', '53 × 100']),
    'g5-solve-problems-with-two-unknowns': ('Find 2 unknown numbers', ['g5two', [13, 4], [8, 4], [17, 6]], unknowns, []),
    'g5-square-and-cube-numbers': ('Square and cube numbers', ['g5sq', [3], [2], [5]], powers, ['8²', '6³']),
    'g5-substitution': ('Put a number for the letter', ['g5subst', [2, 1, 5], [3, 1, 4]], subst, []),
    'g5-subtract-mixed-numbers': ('Subtract mixed numbers', ['g5mixsub', [3, 1, 3, 1, 1, 2], [5, 1, 4, 2, 2, 3]], mixed_sub, []),
    'g5-the-first-quadrant': ('Read coordinates', ['g5pt', [2, 4, 0], [3, 4, 0], [6, 8, 0]], coords(0), []),
    'g5-the-mean': ('Find the mean', ['g5mean', [[7, 3, 5]], [[2, 6, 4]]], mean_, []),
    'g5-translations': ('Slide a point', ['g5trans', [-2, 3, 4, 5], [-3, 4, 5, 2]], translate, []),
    'g5-understand-percentages': ('What percent is shaded?', ['g5pcts', [49], [38]], pct_shade, []),
    'g5-use-ratio-language': ('Say “for every”', ['g5lang', [2, 1, 4], [2, 1, 3]], ratio_lang, []),
    'g5-use-scale-factors': ('Scale factors', ['g5sf', [3, 2, 3], [2, 1, 3]], scale_f('sf'), []),
    'g5-vertically-opposite-angles': ('Vertical angles', ['g5vert', [62], [110], [125]], vertical, []),
    'g5-volume-counting-cubes': ('Volume: count the layers', ['g5cub', [3, 2, 3], [4, 3, 2]], cubes_pic('layer'), []),
    'g5-volume-of-a-cuboid': ('Volume of a box', ['g5cub', [4, 3, 2], [5, 3, 2]], cubes_pic('box'), []),
    'g5-volume-of-composite-solids': ('Volume of 2 joined boxes', ['g5comp', [[3, 2], [1, 1], 2]], composite, []),
    'g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words': ('Words to expressions', ['g5words', [8, 7, 2], [6, 9, 3]], words_expr, []),
    'g5-divide-by-a-2-digit-number-with-an-area-model': ('Divide with an area model', ['g5adiv', [23, 40, 5], [14, 20, 7], [16, 40, 2]], longdiv('area'), []),
    'g5-convert-customary-units-of-weight-and-capacity': ('Convert weight and capacity', ['g5unit', [3, 'gallons', 'quarts', 4, 'gallon'], [3, 'pounds', 'ounces', 16, 'pound'], [9, 'gallons', 'quarts', 4, 'gallon']], capacity, ['5 pounds = □ ounces', '8 pints = □ quarts']),
    'g5-solve-ratio-problems-with-a-ratio-table': ('Use a ratio table', ['g5rt', [2, 5, 3, 'teachers', 'students'], [3, 2, 4, 'red beads', 'blue beads']], ratio_table, []),
    'g5-find-a-percent-of-a-number-with-a-percent-bar': ('Use a percent bar', ['g5pctm', [40, 50], [20, 70], [60, 40]], pct_bar, ['30% of 90 = □', '25% of 60 = □']),
    'g5-solve-one-step-equations-with-a-bar-model': ('Solve with a bar model', ['g5eqx', [3, 4], [4, 5], [5, 6]], eq_bar, ['n + 9 = 20. n = □', '7 × n = 56. n = □']),
    'g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number': ('Column multiplication', ['g5x1', [2114, 3], [1243, 4]], col_mult('1'), ['1,430 × 6', '2,607 × 4']),
    'g4-multiply-a-3-digit-number-by-a-2-digit-number': ('Steps of column times', ['g5twod', [123, 2, 3], [214, 3, 2]], col_mult('3'), ['231 × 3', '231 × 10', '231 × 13']),
    'g4-order-and-compare-any-decimals-with-up-to-3-decimal-places': ('Compare decimals', ['cmp', [0.441, 0.463], [0.572, 0.527]], cmp_dec, ['2.7 □ 2.55']),
    'g4-add-decimals-with-the-same-number-of-decimal-places': ('Add decimals', ['g5dcol', ['4.45', '3.21', '+'], ['2.34', '5.42', '+']], dcols('same', '+'), ['4.45 + 3.78']),
    'g4-subtract-decimals-with-the-same-number-of-decimal-places': ('Subtract decimals', ['g5dcol', ['4.68', '2.45', '−'], ['7.59', '3.24', '−']], dcols('same', '−'), ['7.43 − 2.18']),
    'g4-cubic-centimetres': ('Count cubes: volume', ['g5solid', [4, 2]], cubes_pic('one'), []),
    'g4-read-and-plot-coordinates': ('Read coordinates', ['g5pt', [2, 4, 0], [4, 2, 0], [5, 7, 0]], coords(0), []),
    'g4-problem-solving-with-coordinates': ('Corners of a rectangle', ['g5rectpt', [2, 1, 6, 4, 0], [1, 2, 7, 6, 0]], coord_prob(0), []),
    'g4-draw-line-graphs': ('Points on a line graph', ['g5plotg', [[0, 8, 6, 7], 10, 2, 2]], line_g('draw'), []),
    'g4-use-known-facts-to-add-and-subtract-decimals-within-1': ('Use a fact with decimals', ['g5dfact', [34, 15], [23, 14]], dfacts, ['0.56 + 0.12']),
    'g4-complements-to-1': ('Make 1', ['bond', [0.43, 1, 0.1], [0.67, 1, 0.1], [0.36, 1, 0.1]], comp1, ['0.58 + □ = 1', '58 + □ = 100', '0.385 + □ = 1']),
    'g4-add-and-subtract-decimals-across-1': ('Add and subtract across 1', ['g5make1', [8, 7, '+'], [7, 5, '+'], [6, 5, '+'], [9, 3, '+']], across1, ['0.8 + 0.5', '1.4 − 0.9']),
    'g4-add-decimals-with-different-numbers-of-decimal-places': ('Add decimals', ['g5dcol', ['1.6', '5.32', '+'], ['1.4', '2.53', '+']], dcols('mix', '+'), ['2.36 + 1.9', '0.59 + 11.9']),
    'g4-subtract-decimals-with-different-numbers-of-decimal-places': ('Subtract decimals', ['g5dcol', ['6.73', '1.3', '−'], ['5.36', '1.2', '−']], dcols('mix', '−'), ['8.4 − 2.15']),
    'g4-efficient-strategies-for-adding-and-subtracting-decimals': ('Quick ways with decimals', ['g5dsplit', [16, 6, 0.33, '−'], [12, 3, 0.35, '−']], dstrat, ['15 − 4.25']),
    'g4-decimal-sequences': ('Decimal patterns', ['next', [2.7, 0.2], [3.1, 0.4], [1.2, 0.2]], dseq, ['2.36, 2.39, 2.42, □']),
    'g4-multiply-and-divide-decimals-missing-values': ('Times or divide by what?', ['g5miss', [6.2, 2], [4.3, 3], [3.8, 2]], shift('miss'), ['7.7 × □ = 770', '□ ÷ 10 = 0.95']),
}

SKIP = {}
