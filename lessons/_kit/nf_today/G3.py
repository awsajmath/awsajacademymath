"""Grade 3: today's skill first (see README.md). Cards and pictures: lessons/player/nftoday-G3.js"""
import html
import json
import os
import re

from kit import R, ROOT, add, one, rng, sub


# ---- short helpers
def pick(n, *pool):
    return R.sample(list(pool[0]) if len(pool) == 1 else list(pool), n)


def x(a, b): return [f'{a:,} × {b:,}', f'{a * b:,}']
def dv(w, d): return [f'{w:,} ÷ {d:,}', f'{w // d:,}']
def plus(a, b): return [f'{a:,} + {b:,}', f'{a + b:,}']
def less(a, b): return [f'{a:,} − {b:,}', f'{a - b:,}']
def dec(n, k): return f'{n / 10 ** k:.{k}f}'
def short(n, k): return f'{n / 10 ** k:.{k}f}'.rstrip('0').rstrip('.')
def sign(a, b): return '<' if a < b else '>' if a > b else '='
def tm(h, m): return f'{h}:{m:02d}'
def t24(h, m): return f'{h:02d}:{m:02d}'
def qd(r, d): return f'QR {r} and {d} dh' if d else f'QR {r}'


def later(h, m, d):
    t = h * 60 + m + d
    return (t // 60 - 1) % 12 + 1, t % 60


def mixd(t, d):
    w, n = divmod(t, d)
    return str(w) if not n else (f'{w} ' if w else '') + f'{n}/{d}'


def p(text, ans, name, *v, how=''):
    """a problem with a picture of nfcards.js or nftoday-G3.js"""
    g = {'k': 'pic', 'n': name, 'v': list(v)}
    if text.startswith('How many') and '□ ' not in text:
        g['say'] = 'There are / □.'
    if ans in ('yes', 'no'):
        g['say'] = 'The answer is / □.'
    if how:
        g['how'] = how
    return [text, str(ans), {'g': g}]


def clock(h, m, text='□'): return ['What time is it? ' + text, tm(h, m), {'g': {'k': 'clock', 'h': h, 'm': m}}]
def cash(text, ans, v, c): return ['How much money? ' + text, str(ans), {'g': {'k': 'money', 'v': v, 'c': c}}]
def shade(n, d, sh='bar'): return ['What fraction is shaded? □', f'{n}/{d}', {'g': {'k': 'frac', 'sh': sh, 'n': n, 'd': d}}] if sh == 'circle' else p('What fraction is shaded? □', f'{n}/{d}', 'bar', d, n)


SUM = re.compile(r'[\d,.]+ [+−×÷] [\d,.]+(?: [+−×÷] [\d,.]+)*')


def exit_sums(slug):
    t = open(os.path.join(ROOT, 'lessons', slug, 'index.html'), encoding='utf-8').read()
    m = re.search(r'<section data-sec="Exit.*?</section>', t, re.S)
    b = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<style.*?</style>', '', m[0], flags=re.S))).split('Answer:')[0]
    return set(SUM.findall(re.sub(r'(\d) (?=\d)', r'\1', re.sub(r'\s+', ' ', b))))


def guard(slug, make, exits):
    """no problem of the exit ticket: its sums (found in the page), the words in exits, and pictures ('#[5, 6' is the start of a picture's numbers)"""
    sums = exit_sums(slug)
    words = [re.compile(r'(?<![\d,./])' + re.escape(e) + r'(?![\d/]|,\d|\.\d)') for e in exits if e[0] != '#']
    pics = [e[1:] for e in exits if e[0] == '#']

    def f():
        while True:
            s = make()
            ok = len({q[0] + json.dumps(q[2:]) for q in s}) == 4
            for q in s:
                t = q[0].replace('□', q[1])
                ok = ok and not (set(SUM.findall(t)) & sums) and not any(w.search(t) for w in words)
                if len(q) > 2:
                    ok = ok and not any(json.dumps([q[2]['g']['d'], q[2]['g']['n']] if q[2]['g']['k'] == 'frac' else q[2]['g'].get('v', 0)).startswith(e) for e in pics)
            if ok:
                return s
    return f


# ---- times tables
def table(n, hi=12, lo=2):
    def f():
        a, b, c, d = pick(4, range(lo, hi + 1))
        a, b = sorted((a, b))
        return [x(a, n), x(n, b), dv(n * c, n), [f'{n} × □ = {n * d}', str(d)]]
    return f


def tables(ns, hi=10):
    def f():
        a, b, c, d = pick(4, range(2, hi + 1))
        n = pick(min(3, len(ns)), ns)
        a, b = sorted((a, b))
        return [x(a, min(n)), x(b, n[-1]), x(b, n[0]) if len(ns) > 2 else x(d, n[0]), dv(n[1 % len(n)] * c, n[1 % len(n)])]
    return f


def halves_of(n, hi=10):
    """a × (half of n), then a × n, then divide"""
    def f():
        a, b, c = pick(3, range(2, hi + 1))
        return [x(a, n // 2), x(a, n), x(b, n), dv(n * c, n)]
    return f


def divide(d, lo=2, hi=10):
    def f():
        a = sorted(pick(4, range(lo, hi + 1)))
        return [dv(a[0] * d, d), dv(a[1] * d, d), dv(a[2] * d, d), [f'□ × {d} = {a[3] * d}', str(a[3])]]
    return f


def groups_times():
    n, m, a, b = rng(2, 5), rng(2, 6), rng(2, 6), rng(2, 5)
    k = rng(3, 5)
    return [p('How many altogether? □', n * m, 'g3Rings', n, m, how='Count the groups. How many in each group?'), [' + '.join([str(a)] * k), str(a * k)],
            [f'{b} equal groups of {m + 1} = □', str(b * (m + 1))], p('How many equal groups? □', k, 'g3Rings', k, b)]


def symbol():
    n, m, a, c = rng(2, 5), rng(2, 6), rng(2, 10), rng(3, 6)
    k, j = rng(3, 5), rng(2, 4)
    return [p('How many altogether? □', n * m, 'g3Rings', n, m, how='Count the groups. How many in each group?'), [' + '.join([str(a)] * k) + f' = □ × {a}', str(k)],
            [' + '.join([str(c)] * j) + f' = {j} × □', str(c)], x(rng(2, 5), one(2, 3, 5, 10))]


def grouping(ds, ws='groups'):
    def f():
        d = pick(3, ds)
        n = pick(4, range(2, 7))
        return [p(f'How many groups of {d[0]}? □', n[0], 'dots', n[0], d[0], how='1 row is 1 group.'), dv(n[1] * d[1], d[1]), [f'{n[2] * d[2]} counters. Groups of {d[2]}: □ groups', str(n[2])], dv(n[3] * d[0], d[0])]
    return f


def sharing():
    d = pick(3, 2, 3, 4, 5)
    n = pick(4, range(2, 7))
    return [[f'Share {d[0] * n[0]} between {d[0]}. Each gets □', str(n[0])], dv(d[1] * n[1], d[1]), [f'{d[2] * n[2]} dates, {d[2]} friends: □ dates each', str(n[2])], dv(one(3, 2, 4) * 20, 2)]


def share_group():
    d, n = pick(3, 2, 3, 4, 5), pick(4, range(2, 8))
    return [p(f'How many groups of {d[0]}? □', n[0], 'dots', n[0], d[0], how='1 row is 1 group.'), [f'Share {d[1] * n[1]} between {d[1]}. Each gets □', str(n[1])], dv(d[2] * n[2], d[2]), p('What is 1 part? □', n[3], 'g3Eq', n[3] * d[0], d[0], '?')]


def link():
    a, b = pick(2, range(2, 7))
    c, d = pick(2, range(2, 6))
    return [x(a, b), dv(a * b, a), x(c, d * 10), dv(c * d * 10, c)]


def fives_tens():
    a, b, c, d = pick(4, range(2, 11))
    e = rng(2, 6)
    s = one('5', '10')
    return [x(a, 5), x(b, 10), [f'{e} × 10 = □ × 5', str(2 * e)], [f'{c} × {s} □ {c} × {15 - int(s)}', sign(int(s), 15 - int(s))] if R.random() < .7 else [f'{d} × 5 □ {d} × 5', '=']]


def double_three():
    a, b, c = pick(3, range(3, 11))
    return [x(a, 2), x(a, 4), x(a, 8), dv(c * one(4, 8), 8) if c % 2 == 0 else dv(c * 4, 4)]


def by4():
    a, b, c, d = pick(4, range(2, 13))
    return [x(min(a, b), 2), x(min(a, b), 4), x(4, max(a, b)), dv(c * 4, 4)]


def div4():
    a, b, c = pick(3, range(2, 13))
    return [dv(4 * a, 2), dv(4 * a, 4), dv(4 * b, 4), [f'□ × 4 = {4 * c}', str(c)]]


def three_six_nine():
    a, b, c = pick(3, range(2, 11))
    return [x(a, 3), x(a, 6), x(b, 9), dv(c * one(6, 9), 6) if c % 2 == 0 and c * 9 % 6 == 0 and False else dv(c * 6, 6)]


def one_zero():
    a, b, c, d = pick(4, range(2, 13))
    e, g = pick(2, range(2, 6))
    return [x(a, 1), x(b, 0), x(1, c), [f'{e} × 1 × {g}', str(e * g)]]


def by_one_itself():
    a, b, c, d = pick(4, range(2, 20))
    return [dv(a, 1), dv(b, b), [f'{c} ÷ □ = 1', str(c)], [f'{d} ÷ 1 □ {d} ÷ {d}', '>']]


def times10():
    a, b, c = rng(3, 9), rng(11, 59), rng(3, 9)
    t, u = rng(3, 9) * 10, rng(2, 6)
    return [x(a, 10), x(b, 10), x(t, u), x(rng(60, 99), 10)]


def times100():
    a, b, c, d = rng(2, 9), rng(11, 49), rng(2, 9), rng(12, 60)
    return [x(a, 100), x(b, 100), [f'{c} × 10 □ {c} × 100', '<'] if R.random() < .5 else [f'{d} × 100 □ 100 × {d}', '='], x(rng(50, 99), 100)]


def div10():
    a = sorted(pick(3, range(11, 99)))
    return [dv(rng(3, 9) * 10, 10), dv(a[0] * 10, 10), dv(a[1] * 10, 10), [f'□ ÷ 10 = {a[2]}', str(a[2] * 10)]]


def div100():
    a, b, c = rng(2, 9), rng(12, 49), rng(2, 9)
    return [dv(a * 100, 100), dv(b * 100, 100), dv(c * 100, 10), [f'100 × □ = {rng(11, 40) * 100:,}', None]]


def fix100(f):
    def g():
        s = f()
        s[3][1] = str(int(s[3][0].split('= ')[1].replace(',', '')) // 100)
        return s
    return g


def three_numbers():
    L = [(2, one(3, 4, 6, 7, 8, 9), 5), (5, one(3, 7, 8, 9), 2), (4, one(3, 6, 7, 9), 5), (one(2, 3), one(2, 3), one(3, 4, 5, 6))]
    a, b, c, d = pick(4, L)
    return sorted([[f'{i} × {j} × {k}', str(i * j * k)] for i, j, k in (a, b, c, d)], key=lambda q: int(q[1]))


def factor_pairs():
    n = pick(3, 12, 16, 18, 24, 28, 30, 10, 15)
    pr = lambda w: one(*[(a, w // a) for a in range(2, w) if w % a == 0 and a < w // a])
    a, b = pr(n[0]), pr(n[1])
    F = [k for k in range(1, n[2] + 1) if n[2] % k == 0]
    q = {12: '1, 2, 3, 4, 6, □', 16: '1, 2, 4, 8, □', 18: '1, 2, 3, 6, 9, □', 24: '1, 2, 3, 4, 6, 8, 12, □', 28: '1, 2, 4, 7, 14, □', 30: '1, 2, 3, 5, 6, 10, 15, □', 10: '1, 2, 5, □', 15: '1, 3, 5, □'}[n[2]]
    k = one(*range(1, len(F) - 1))
    w = rng(13, 25)
    d = one(2, 3, 4, 5)
    return [[f'{a[0]} × □ = {n[0]}', str(a[1])], [f'□ × {b[1]} = {n[1]}', str(b[0])], [f'Factors of {n[2]}: ' + ', '.join('□' if i == k else str(v) for i, v in enumerate(F)), str(F[k])], [f'Is {d} a factor of {w}?', 'no' if w % d else 'yes']]


def use_pairs():
    P = {6: (3, 2), 8: (4, 2), 9: (3, 3), 4: (2, 2), 10: (5, 2)}
    m, k = pick(2, 6, 8, 9, 4)
    a, b, c = rng(3, 9), rng(5, 9), rng(12, 16)
    i, j = P[m]
    return [[f'{m} = {i} × □', str(j)], [f'{a} × {m} = {a} × {i} × □', str(j)], x(b, k), x(c, one(4, 6))]


def related():
    a, b = pick(2, range(3, 10))
    c, d = pick(2, range(3, 10))
    return [x(a, b), x(a, b * 10), x(c, d * 100), dv(c * d * 10, c)]


def properties():
    a, b = pick(2, range(3, 10))
    c, d, e = rng(6, 9), rng(3, 9), rng(6, 20)
    k = rng(5, 6) if c > 6 else 5
    return [[f'{a} × {b} = {b} × □', str(a)], [f'{e} × 1', str(e)], [f'{c} × {d} = {k} × {d} + □ × {d}', str(c - k)], x(c, d)]


def efficient_times():
    a = pick(2, 12, 14, 16, 18, 22, 24)
    b, c = rng(6, 9), rng(3, 8)
    return [x(c, 9), x(7, b), x(a[0], 5), x(a[1], 5) if R.random() < .5 else x(rng(12, 16), 4)]


def multiples3():
    a = rng(1, 6) * 3
    b, c = rng(3, 9), rng(1, 3)
    w = rng(16, 35)
    return [[f'{a}, {a + 3}, {a + 6}, □', str(a + 9)], x(rng(6, 12), 3), [f'{b} × 3 + {c} × 3', str(3 * (b + c))], [f'Is {w} a multiple of 3?', 'no' if w % 3 else 'yes']]


def times_col():
    n = one(3, 4, 5)
    k = rng(1, 5)
    col = [n * (k + i) for i in range(4)]
    h = [k + i for i in range(4)]
    q = rng(1, 3)
    m = one(2, 6, 10)
    j = rng(1, 4)
    r2 = [m * (j + i) for i in range(4)]
    a, b = pick(2, range(3, 10))
    c, d = pick(2, range(3, 10))
    e = lambda i, j: 'odd' if i * j % 2 else 'even'
    return [p('What number is missing? □', col[q], 'g3Tab', [['×'] + h, [n] + [('?' if i == q else v) for i, v in enumerate(col)]], 2, how='Go up by the same number.'),
            p('What number is missing? □', r2[3], 'g3Tab', [['×'] + [j + i for i in range(4)], [m] + r2[:3] + ['?']], 2, how='Go up by the same number.'),
            [f'{a} × {b}: odd or even?', e(a, b)], [f'{c} × {d}: odd or even?', e(c, d)]]


def two_step():
    a, b = rng(3, 6), rng(3, 9)
    c = rng(2, 6)
    d, e = rng(2, 5), rng(3, 8)
    m = d * e
    s = rng(2, m - 2)
    q, r = rng(2, 5), one(5, 10)
    pay = one(20, 30, 50)
    while q * r >= pay:
        q, r = rng(2, 5), one(5, 10)
    n1, n2 = rng(2, 3), rng(5, 8)
    k = n1 + rng(2, 4) * 3 - (n1 % 3)
    w = rng(4, 8) * 3
    t = rng(2, 5)
    return [[f'{a} rows of {b} chairs. {c} are empty. Full: □', str(a * b - c)], [f'{d} bags of {e} dates. Eat {min(s, 9)}. Left: □', str(m - min(s, 9))],
            [f'{w - t} students and {t} more. 3 in a car: □ cars', str(w // 3)], [f'Have QR {pay}. Buy {q} books at QR {r}. Left: QR □', str(pay - q * r)]]


def one_step():
    a, b = rng(3, 6), rng(3, 9)
    c, d = rng(3, 6), rng(3, 8)
    e, f = rng(2, 5), rng(3, 9)
    g, h = rng(3, 6), rng(3, 9)
    return [[f'{a} bags, {b} dates in each: □ dates', str(a * b)], [f'Share {c * d} stickers in {c} books: □ each', str(d)], [f'{e * f} m rope, {e} m pieces: □ pieces', str(f)], p('What is 1 part? □', h, 'g3Eq', g * h, g, '?')]


def correspond():
    W = [('shirts', 'caps', 'outfits'), ('cups', 'juices', 'drinks'), ('breads', 'fillings', 'sandwiches'), ('shirts', 'shorts', 'outfits'), ('rides', 'games', 'choices'), ('flavors', 'sauces', 'choices')]
    n = sorted(pick(4, [(a, b) for a in range(2, 7) for b in range(2, 6) if (a, b) != (4, 5)]), key=lambda t: t[0] * t[1])
    return [[f'{a} {w[0]}, {b} {w[1]}: □ {w[2]}', str(a * b)] for (a, b), w in zip(n, pick(4, W))]


# ---- written methods
def by_digit(lo, hi, ms, easy=None):
    def f():
        n = [one(*ms) for _ in range(4)]
        v = sorted((rng(lo, hi), m) for m in n)
        if easy:
            v[0] = easy()
        return [x(a, b) for a, b in v]
    return f


def small3():
    while True:
        a, m = rng(111, 243), rng(2, 4)
        if all(int(d) * m < 10 for d in str(a)):
            return a, m


def div2by1():
    L = [(w, d) for d in (3, 4) for w in range(33, 99) if w % d == 0 and w // d > 10 and w // d < 34]
    easy = [(a, b) for a, b in L if all(int(c) % b == 0 for c in str(a))]
    a = one(*easy)
    return [dv(*a)] + [dv(*q) for q in sorted(pick(3, [q for q in L if q not in easy]))]


def rem():
    def q(w, d): return [f'{w} ÷ {d} = {w // d} r □', str(w % d)]
    def r(w, d): return [f'{w} ÷ {d}', f'{w // d} r {w % d}']
    def m(lo, hi, ds):
        while True:
            w, d = rng(lo, hi), one(*ds)
            if w % d:
                return w, d
    return [q(*m(13, 30, (3, 4, 5))), r(*m(13, 30, (3, 4, 5))), r(*m(31, 59, (3, 5))), r(*m(60, 98, (3, 4)))]


def div3by1():
    def e(d): return sum(rng(1, 9 // d) * d * k for k in (100, 10, 1))
    a, b = one(3, 4, 2), one(3, 2)
    c, d = rng(41, 90) * 4, rng(41, 90) * 3
    while (c // 4) % 10 == 0 or (d // 3) % 10 == 0:
        c, d = rng(105, 190) * 4, rng(105, 190) * 3
    k, m = pick(2, [(d + 200 - (d + 200) % 3 if d < 300 else d, 3), (c + 100 if c < 400 else c, 4)])
    return [dv(e(a), a), dv(e(b), b), dv(*k), dv(*m)]


def column(op, digits, ex):
    """4 sums in columns: ex exchanges in each"""
    def count(a, b):
        c = n = 0
        while a or b:
            t = (a % 10 + b % 10 + c) >= 10 if op == '+' else a % 10 < b % 10 + c
            n, c = n + t, int(t)
            a, b = a // 10, b // 10
        return n

    def q(lo2):
        lo, hi = 10 ** (digits - 1), 10 ** digits - 1
        while True:
            a, b = rng(lo + 11, hi), rng(lo2, hi)
            v = a + b if op == '+' else a - b
            if v <= hi and v > lo // 10 and count(a, b) == ex and a % 10 and b % 10:
                return a, b

    def f():
        lo = 10 ** (digits - 1)
        L = [q(lo // 10 + 1) if False else None]
        while True:
            a, b = q(lo // 10 + 11)
            if b < lo:
                break
        L = [(a, b)] + sorted(q(lo + 11) for _ in range(3))
        return [plus(*t) if op == '+' else less(*t) for t in L]
    return f


def informal():
    v = [(rng(12, 24), one(2, 3))] + sorted((rng(23, 49), one(3, 4, 5, 6)) for _ in range(3))
    return [x(*t) for t in v]


def places4():
    n = [rng(2, 6) * 1000 + rng(2, 6) * 100 + rng(4, 8) * 10 + rng(1, 9) for _ in range(4)]
    a = one(200, 300, 400) if n[0] // 100 % 10 < 6 else 200
    h = n[3] - n[3] // 100 % 10 * 100 + rng(6, 9) * 100
    return [plus(n[0], one(2000, 3000)), plus(n[1], one(200, 300)), less(n[2], one(20, 30, 40)), plus(h, one(500, 600)) if R.random() < .5 else less(n[3] - n[3] // 10 % 10 * 10 + 20, one(50, 70))]


def quick_sub():
    a = rng(3, 9) * 100
    b = rng(3, 9) * 1000
    c, d = rng(3, 9), rng(4, 9)
    w = rng(4, 8) * 1000 + rng(123, 987)
    k = one(1999, 2999)
    e, f = rng(5, 9) * 100, rng(123, 398)
    f += f % 10 == 0
    return [less(a + d, a - c), less(b + rng(4, 9), b - 10), [f'{e} − {f} = {e - 1} − □', str(f - 1)], less(w, k)]


def checks():
    def s(lo, hi, m):
        while True:
            a, b = rng(lo, hi), rng(lo, hi)
            if a + b <= m and all((a // k % 10) + (b // k % 10) < 10 for k in (1, 10, 100, 1000)) and a != b and a % 10 and b % 10:
                return a, b
    (a, b), (c, d), (e, f), (g, h) = s(112, 588, 999), s(112, 588, 999), s(1102, 4588, 9999), s(1102, 4588, 9999)
    return [[f'{a} + {b} = {a + b}, so {a + b} − {b} = □', str(a)], [f'{c + d} − {c} = {d}, so {d} + {c} = □', str(c + d)],
            [f'{e:,} + {f:,} = {e + f:,}, so {e + f:,} − {f:,} = □', f'{e:,}'], [f'{g + h:,} − {g:,} = {h:,}, so {h:,} + {g:,} = □', f'{g + h:,}']]


def bars3():
    def u(lo, hi): return rng(lo, hi)
    a, b = u(121, 389), u(121, 389)
    c, d = u(41, 90) * 10, u(12, 38) * 10 + 5
    e, f = u(41, 90) * 10, u(12, 39) * 10
    g, h = u(121, 389), u(121, 389)
    return [p('What is the whole? □', e + f if e + f < 1000 else e, 'parts', '?', f, (e if e + f < 1000 else e - f), str(f), str(e if e + f < 1000 else e - f), how='The whole is missing: add.'),
            p('What is the missing part? □', c - d, 'parts', c, d, c - d, d, '?', how='A part is missing: subtract.'), p('How many more? □', e - f, 'g3Cmp', e, f, 'Boys', 'Girls', how='Subtract to find the difference.'),
            p('What is the whole? □', a + b, 'parts', '?', a, b, a, b, how='The whole is missing: add.')]


# ---- numbers to 10,000
def cmp_nums():
    def q(k):
        a = [rng(1, 9) for _ in range(4)]
        b = a[:]
        while b[k] == a[k]:
            b[k] = rng(0 if k else 1, 9)
        for j in range(k + 1, 4):
            b[j] = rng(0, 9)
        n = [int(''.join(map(str, v))) for v in (a, b)]
        return [f'{n[0]:,} □ {n[1]:,}', sign(*n)]
    m, big = rng(6, 9) * 100 + rng(2, 98), rng(1, 5) * 1000 + rng(100, 580)
    return [q(0), q(1), [f'{m} □ {big:,}', '<'], q(2)]


def order_nums():
    def three(same):
        t = rng(1, 9)
        while True:
            n = [(t if same else rng(1, 9)) * 1000 + rng(0, 9) * 100 + rng(0, 9) * 10 + rng(0, 9) for _ in range(3)]
            if len({v // 100 for v in n}) == 3:
                return n
    L = [three(0), three(1), three(1), three(0)]
    return [[('Smallest: ' if i % 2 == 0 else 'Greatest: ') + '; '.join(f'{v:,}' for v in n), f'{(min if i % 2 == 0 else max)(n):,}'] for i, n in enumerate(L)]


def ten_more_less():
    n = [rng(2, 8) * 1000 + rng(2, 8) * 100 + rng(2, 8) * 10 + rng(1, 8) for _ in range(3)]
    e = rng(1, 8) * 1000 + rng(1, 9) * 100 + 90 + rng(0, 8)
    f = rng(2, 8) * 1000 + 900 + rng(0, 9)
    q = lambda k, w, v: [f'{k:,} {w} than {v:,}', f'{v + (k if w == "more" else -k):,}']
    return [q(one(1, 10), 'more', n[0]), q(1000, one('more', 'less'), n[1]), q(100, 'less', n[2]), one(q(10, 'more', e), q(100, 'more', f))]


def flexible():
    def n(): return rng(1, 9), rng(2, 9), rng(1, 8), rng(1, 9)
    a, h, t, o = n()
    b, i, u, r = n()
    k = rng(12, 59)
    w = lambda a, h, t, o: f'{a * 1000 + h * 100 + t * 10 + o:,}'
    c, j, v, s = n()
    return [[f'{rng(2, 9) * 10} hundreds = □', None], [f'{w(a, h, t, o)} = {a:,}000 + □ + {t}0 + {o}', f'{h}00'], [f'{w(b, i, u, r)} = {b},000 + {i - 1}00 + □ + {r}', f'{100 + u * 10}'], [f'{k} hundreds = □', f'{k * 100:,}']]


def flex_fix():
    s = flexible()
    s[0][1] = f'{int(s[0][0].split()[0]) * 100:,}'
    s[1][0] = re.sub(r'(\d)000 \+', r'\1,000 +', s[1][0])
    return s


def expand3():
    a, b, c, d = [(rng(2, 9), rng(2, 9), rng(1, 9)) for _ in range(4)]
    n = lambda t: t[0] * 100 + t[1] * 10 + t[2]
    return [[f'{n(a)} = {a[0]}00 + □ + {a[2]}', f'{a[1]}0'], [f'{n(b)} = □ + {b[1]}0 + {b[2]}', f'{b[0]}00'], [f'{c[0]}00 + {c[1]}0 + {c[2]} = □', str(n(c))], [f'{d[0] * 100 + d[2]} = {d[0]}00 + □', str(d[2])]]


def expand4():
    a, b, c, d = [(rng(2, 9), rng(2, 9), rng(2, 9), rng(1, 9)) for _ in range(4)]
    n = lambda t: f'{t[0] * 1000 + t[1] * 100 + t[2] * 10 + t[3]:,}'
    return [[f'{n(a)} = {a[0]},000 + □ + {a[2]}0 + {a[3]}', f'{a[1]}00'], [f'{n(b)} = {b[0]},000 + {b[1]}00 + □ + {b[3]}', f'{b[2]}0'], [f'{c[0]},000 + {c[1]}00 + {c[2]}0 + {c[3]} = □', n(c)], [f'{d[0]},0{d[2]}0 = {d[0]},000 + □', f'{d[2]}0']]


def words_n(v, W):
    return ', '.join(f'{a} {w}{"" if a == 1 else "s"}' for a, w in zip(v, W))


def read3():
    def v(z=None):
        t = [rng(1, 6), rng(1, 6), rng(1, 6)]
        if z is not None:
            t[z] = 0
        return t
    n = lambda t: int(''.join(map(str, t)))
    a, b, c, d = v(), v(1), v(), v(one(1, 2))
    H = ['H', 'T', 'O']
    return [p('What number is it? □', n(a), 'g3PV', H, a, how='Count the hundreds, the tens, the ones.'), p('What number is it? □', n(b), 'g3PV', H, b, how='No counters: write 0.'),
            [words_n(c, ['hundred', 'ten', 'one']) + ' = □', str(n(c))], [words_n(d, ['hundred', 'ten', 'one']) + ' = □', str(n(d))]]


def read4():
    def v(z=None):
        t = [rng(1, 6), rng(1, 6), rng(1, 6), rng(1, 6)]
        if z is not None:
            t[z] = 0
        return t
    n = lambda t: int(''.join(map(str, t)))
    H = ['Th', 'H', 'T', 'O']
    a, b = v(), v(one(1, 2, 3))
    d = pick(4, range(1, 10))
    k = rng(0, 3)
    e = v(one(1, 2))
    return [p('What number is it? □', f'{n(a):,}', 'g3PV', H, a, how='Count in each place.'), p('What number is it? □', f'{n(b):,}', 'g3PV', H, b, how='No counters: write 0.'),
            [f'The {d[k]} in {n(d):,} is worth □', f'{d[k] * 10 ** (3 - k):,}'], [' + '.join(f'{q * 10 ** (3 - i):,}' for i, q in enumerate(e) if q) + ' = □', f'{n(e):,}']]


def thousands():
    a, b, c, d = rng(2, 9), rng(5, 9), rng(2, 9), rng(1, 6)
    return [[f'{a} thousands = □', f'{a},000'], [f'{d},000, {d + 1},000, {d + 2},000, □', f'{d + 3},000'], [f'{b},000, {b - 1},000, □, {b - 3},000', f'{b - 2},000'], [f'{c * 10} hundreds = □ thousands', str(c)]]


ROMAN = [(100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')]


def rom(n):
    s = ''
    for v, l in ROMAN:
        while n >= v:
            s, n = s + l, n - v
    return s


def roman():
    a, b, c, d = rng(11, 38), rng(51, 89), rng(41, 49), rng(91, 98)
    e = rng(12, 89)
    return [[f'{rom(a)} = □', str(a)], [f'{rom(b)} = □', str(b)], [f'{rom(one(c, d))} = □', None], [f'Write {e} in Roman numerals', rom(e)]]


def roman_fix():
    s = roman()
    L = s[2][0].split()[0]
    s[2][1] = str(next(n for n in range(1, 100) if rom(n) == L))
    return s


def rounding(p_, lo, hi, half=True):
    def f():
        def n():
            while True:
                v = rng(lo, hi)
                if v % p_:
                    return v
        a, b, c = n(), n(), n()
        d = (rng(lo, hi) // p_) * p_ + p_ // 2
        return [[f'Round {v:,} to the nearest {p_:,}', f'{(v + p_ // 2) // p_ * p_:,}'] for v in (sorted((a, b)) + ([d] if half else [n()]) + [c])]
    return f


def round_1000():
    v = [rng(12, 88) * 100, rng(12, 88) * 100, rng(1123, 8899), rng(1, 8) * 1000 + 500]
    v = [n + 100 if n % 1000 == 0 else n for n in v]
    return [[f'Round {n:,} to the nearest 1,000', f'{(n + 500) // 1000 * 1000:,}'] for n in v]


def round_all():
    v = [rng(1123, 8899) for _ in range(4)]
    v = [n + 1 if n % 10 == 0 else n for n in v]
    return [[f'Round {n:,} to the nearest {q:,}', f'{(n + q // 2) // q * q:,}'] for n, q in zip(v, (10, 100, 1000, one(10, 100, 1000)))]


def round_whole():
    a, b, c, d = rng(1, 9) * 10 + rng(6, 9), rng(1, 9) * 10 + rng(1, 4), rng(11, 29) * 10 + one(1, 2, 3, 6, 7, 8, 9), rng(1, 9) * 10 + 5
    return [[f'Round {n / 10} to the nearest whole number', str((n + 5) // 10)] for n in (a, b, d, c)]


def estimate():
    def n(lo, hi, z):
        while True:
            v = rng(lo, hi)
            if abs(v % z - z // 2) > z // 10 and v % z > z // 20:
                return v
    r = lambda v, z: (v + z // 2) // z * z
    a, b, c, d = n(180, 480, 100), n(180, 480, 100), n(560, 930, 100), n(150, 440, 100)
    e, f, g, h = n(1200, 4400, 1000), n(1200, 4400, 1000), n(5600, 9200, 1000), n(1200, 4400, 1000)
    # rounding first and rounding at the end must give the same answer
    if any(r(x + y, z) != r(x, z) + r(y, z) for x, y, z in ((a, b, 100), (c, -d, 100), (e, f, 1000), (g, -h, 1000)) if y > 0) or r(c - d, 100) != r(c, 100) - r(d, 100) or r(g - h, 1000) != r(g, 1000) - r(h, 1000):
        return estimate()
    return [[f'Nearest 100: {a} + {b} is about □', f'{r(a, 100) + r(b, 100):,}'], [f'Nearest 100: {c} − {d} is about □', f'{r(c, 100) - r(d, 100):,}'],
            [f'Nearest 1,000: {e:,} + {f:,} is about □', f'{r(e, 1000) + r(f, 1000):,}'], [f'Nearest 1,000: {g:,} − {h:,} is about □', f'{r(g, 1000) - r(h, 1000):,}']]


def arrow(text, lo, hi, n, at, ans=None, unit='', k=0, labs=None):
    f = lambda v: f'{v:,}' if not k else short(round(v * 10 ** k), k)
    v = lo + (hi - lo) * at / n
    return p(text, ans or f(v if k else int(v)), 'g3NL', n, labs or [[0, f(lo) + unit], [n, f(hi) + unit]], at, how='Count the equal parts. Find what each part is.')


def line1000():
    a, b = rng(1, 9), rng(1, 9)
    c = rng(2, 8) * 100
    d = one(500, 0)
    e = rng(1, 9)
    return [arrow('What number is at the arrow? □', 0, 1000, 10, a), arrow('What number is at the arrow? □', c, c + 100, 10, b), arrow('What number is at the arrow? □', d, d + 500, 5, rng(1, 4)) if R.random() < .5 else arrow('What number is at the arrow? □', 0, 500, 10, e), [f'Halfway from {c} to {c + 100} is □', str(c + 50)]]


def line10000():
    c, e = rng(2, 8) * 1000, rng(1, 9) * 1000
    a = rng(1, 9)
    return [arrow('What number is at the arrow? □', 0, 10000, 10, a), arrow('What number is at the arrow? □', c, c + 1000, 5, rng(1, 4)), arrow('What number is at the arrow? □', e, e + 1000, 10, rng(1, 9)) if R.random() < .5 else arrow('What number is at the arrow? □', 0, 10000, 10, rng(1, 8) + .5), [f'Halfway from {e:,} to {e + 1000:,} is □', f'{e + 500:,}']]


def guess_line():
    a, b = one(2000, 4000, 6000, 8000), rng(1, 8) * 1000
    c, d = one(1000, 2000, 3000, 4000), one(1, 3)
    w = one(4000, 8000, 2000)
    e = one(2600, 3900, 4400, 5800, 6100, 7300, 8100, 1900)
    lo = e // 2500 * 2500
    n = lo if e - lo < 1250 else lo + 2500
    return [p('What number is halfway? □', f'{a // 2:,}', 'g3NL', 2, [[0, '0'], [1, '?'], [2, f'{a:,}']], how='Half of the whole line.'), p('What number is halfway? □', f'{b + 500:,}', 'g3NL', 2, [[0, f'{b:,}'], [1, '?'], [2, f'{b + 1000:,}']], how='Half of 1,000 is 500.'),
            p('What is the end number? □', f'{2 * c:,}', 'g3NL', 2, [[0, '0'], [1, f'{c:,}'], [2, '?']], how='The end is double the middle.'), [f'{e:,} is closer to {lo:,} or {lo + 2500:,}?', f'{n:,}']]


# ---- decimals
def dec_cmp():
    def q(k):
        a = [rng(1, 5), rng(1, 9), rng(1, 9)]
        b = a[:]
        while b[k] == a[k]:
            b[k] = rng(1, 9)
        for j in range(k + 1, 3):
            b[j] = rng(1, 9)
        n = [t[0] * 100 + t[1] * 10 + t[2] for t in (a, b)]
        return [f'{dec(n[0], 2)} □ {dec(n[1], 2)}', sign(*n)]
    a, b = rng(1, 6), rng(11, 98)
    t = a * 10
    while abs(b - t) < 3 or b % 10 == 0:
        b = rng(11, 98)
    c = rng(1, 9)
    e = [f'0.{c} □ 0.{c}0', '='] if R.random() < .5 else [f'{rng(1, 5)}.{c}0 □ x', '=']
    if 'x' in e[0]:
        w = e[0].split('.')[0]
        e[0] = f'{w}.{c}0 □ {w}.{c}'
    return [q(0), [f'0.{a} □ 0.{b}', sign(t, b)], e, q(2)]


def dec_order():
    def three(d):
        while True:
            w = pick(3, range(1, 8)) if d == 0 else [rng(0, 4)] * 3
            n = [k * 100 + rng(1, 9) * 10 + rng(1, 9) for k in w]
            if len({v // 10 for v in n}) == 3:
                return n
    a, b, c = three(0), three(1), three(1)
    k = rng(1, 6)
    e, f = pick(2, range(1, 9))
    d = [(k * 100 + e * 10), (e * 100 + k * 10) if e != k else 700, k * 100 + f * 10 + rng(1, 9)]
    if len(set(d)) < 3 or e == k:
        d = three(1)
    return [[('Smallest: ' if i % 2 == 0 else 'Greatest: ') + ', '.join(short(v, 2) for v in n), short((min if i % 2 == 0 else max)(n), 2)] for i, n in enumerate((a, b, d, c))]


def dec_parts():
    a, b, c = [(rng(1, 9), rng(1, 9), rng(1, 9)) for _ in range(3)]
    n = lambda t: f'{t[0]}.{t[1]}{t[2]}'
    d = (rng(1, 9), rng(1, 9))
    return [p('What number is it? □', f'{a[0] % 5 + 1}.{a[1]}{a[2]}', 'g3PV', ['Ones', 'Tenths', 'Hundredths'], [a[0] % 5 + 1, a[1], a[2]], how='Ones, the point, tenths, hundredths.'), [f'{n(b)} = {b[0]} + □ + 0.0{b[2]}', f'0.{b[1]}'], [f'{n(c)} = {c[0]} + 0.{c[1]} + □', f'0.0{c[2]}'], [f'{d[0]} + 0.0{d[1]} = □', f'{d[0]}.0{d[1]}']]


def dec_flex():
    def q():
        a, b = rng(3, 9), rng(1, 9)
        k = rng(1, a - 1)
        return a, b, k
    (a, b, _), (c, d, k), (e, f, m), (g, h, _) = q(), q(), q(), q()
    return [[f'0.{a}{b} = 0.{a} + □', f'0.0{b}'], [f'0.{c}{d} = 0.{c - 1} + □', f'0.1{d}'], [f'0.{e}{f} = 0.{m} + □', f'0.{e - m}{f}'], [f'0.{g}{h} = 0.{g}{h - 1} + □' if h > 1 else f'0.{g}{h} = 0.{g} + □', '0.01' if h > 1 else f'0.0{h}']]


def whole(z):
    def f():
        if z == 10:
            a, b, c, d = pick(4, range(1, 10))
            t = rng(1, 6)
            u = rng(1, 9 - t)
            return [p('How much is not shaded? □', f'0.{10 - a}', 'bar', 10, a, how='10 tenths make 1 whole.'), [f'0.{b} + □ = 1', f'0.{10 - b}'], [f'{c}/10 + □/10 = 1', str(10 - c)], [f'0.{t} + 0.{u} + □ = 1', f'0.{10 - t - u}'] if t + u < 10 else [f'□ + 0.{d} = 1', f'0.{10 - d}']]
        a, b, c, d = [rng(12, 88) for _ in range(4)]
        a, b, c, d = [v + (v % 10 == 0) for v in (a, b, c, d)]
        t = rng(1, 9)
        return [[f'{t * 10}/100 and □/100 make 1', str(100 - t * 10)], p('How much is not shaded? □', dec(100 - a, 2), 'grid', a, how='100 hundredths make 1 whole.'), [f'{b} hundredths + □ hundredths = 1', str(100 - b)], [f'{dec(c, 2)} + □ = 1', dec(100 - c, 2)]]
    return f


def d_by(n, k):
    """divide by 10 (k 1) or 100 (k 2) into decimals"""
    def f():
        z = 10 ** k
        if n == 1:
            a, b, c, d = pick(4, range(1, 10))
            return [[f'{a} ÷ 10', f'0.{a}'], [f'{b} ÷ 10', f'0.{b}'], [f'{c} one{"s" if c > 1 else ""} ÷ 10 = □ tenth{"s" if c > 1 else ""}', str(c)], [f'□ ÷ 10 = 0.{d}', str(d)]]
        a, b, c = [v + (v % 10 == 0) for v in pick(3, range(12, 98))]
        t = rng(2, 9)
        if k == 1:
            return [[f'{t} ÷ 10', f'0.{t}'], [f'{a} ÷ 10', dec(a, 1)], [f'{b} ÷ 10', dec(b, 1)], [f'{c - c % 10} ÷ 10 + {c % 10} ÷ 10', dec(c, 1)]]
        return [[f'{t} ÷ 100', f'0.0{t}'], [f'{a} ÷ 100', dec(a, 2)], [f'{b} ÷ 100', dec(b, 2)], [f'□ ÷ 100 = 0.{one(2, 3, 4, 6, 7, 8)}', None]]
    return f


def d_fix(f):
    def g():
        s = f()
        if s[3][1] is None:
            s[3][1] = s[3][0][-1] + '0'
        return s
    return g


def quarters():
    H = ['What decimal is shaded? □', 'What decimal is at the arrow? □']
    pool = [[['1/2 = □/100', '50'], ['1/4 = □/100', '25']], [p(H[0], '0.5', 'grid', 50), p(H[0], '0.25', 'grid', 25)], [p(H[0], '0.75', 'grid', 75), ['3/4 = □/100', '75']],
            [arrow(H[1], 0, 1, 4, 1, k=2), arrow(H[1], 0, 1, 4, 2, k=2), arrow(H[1], 0, 1, 4, 3, k=2)], [['0.75 = □/4', '3'], ['0.5 = □/2', '1'], ['25/100 = □/4', '1'], ['75/100 = □/4', '3']]]
    a, b, c, d, e = [one(*q) for q in pool]
    return [b, a, d, one(c, e)]


def hundredths_dec():
    a, b, c, d = rng(1, 9), rng(12, 98), rng(12, 98), (rng(1, 9), rng(1, 9))
    return [[f'{a} hundredth{"s" if a > 1 else ""} = □', f'0.0{a}'], p('What decimal is shaded? □', dec(b, 2), 'grid', b, how='1 column is 1 tenth. 1 square is 1 hundredth.'), [f'{c}/100 = □', dec(c, 2)], [f'0.{d[0]}{d[1]} = 0.{d[0]} + □', f'0.0{d[1]}']]


def hundredths_fr():
    a, b, c, d = rng(1, 9), rng(12, 98), rng(1, 9), rng(1, 9)
    b += b % 10 == 0
    c = max(c, 2)
    return [[f'{a}0/100 = □/10', str(a)], p('What fraction is shaded? □', f'{b}/100', 'grid', b, how='1 column is 10 hundredths.'), [f'{c} tenths = □ hundredths', f'{c}0'], p('What fraction is not shaded? □', f'{100 - d * 10}/100', 'grid', d * 10)]


def hundredths_pv():
    H = ['Ones', 'Tenths', 'Hundredths']
    a, b = [rng(1, 5), rng(1, 6), rng(1, 6)], [rng(1, 5), 0, rng(1, 7)]
    c, d = rng(2, 9), (rng(2, 9), rng(2, 9))
    n = lambda t: f'{t[0]}.{t[1]}{t[2]}'
    return [p('What number is it? □', n(a), 'g3PV', H, a, how='Ones, the point, tenths, hundredths.'), p('What number is it? □', n(b), 'g3PV', H, b, how='No counters: write 0.'), [f'{c} tenths = □ hundredths', f'{c}0'], [f'{d[0]} tenths {d[1]} hundredths = □ hundredths', f'{d[0]}{d[1]}']]


def tenths_dec():
    a, b, c, d = pick(4, range(1, 10))
    if b == 1:
        a, b = b, a
    return [p('What decimal is shaded? □', f'0.{a}', 'bar', 10, a, how='10 equal parts: each is 1 tenth.'), [f'{b} tenths = □', f'0.{b}'], [f'{c}/10 = □', f'0.{c}'], arrow('What decimal is at the arrow? □', 0, 1, 10, d, k=1)]


def tenths_fr():
    a, b, c = pick(3, range(1, 10))
    if c == 1:
        a, c = c, a
    d = rng(1, 6)
    return [p('What fraction is shaded? □', f'{a}/10', 'bar', 10, a, how='10 equal parts: each is 1 tenth.'), p('What fraction is empty? □', f'{10 - b}/10', 'frame', b, 0, how='10 equal spaces: each is 1 tenth.'), [f'{c} tenths = □/10', str(c)], [f'What is next: {d}/10, {d + 1}/10, {d + 2}/10, …', f'{d + 3}/10']]


def tenths_line():
    a, b, c, d = pick(4, range(1, 10))
    w, v = pick(2, range(2, 25))
    return [arrow('What number is at the arrow? □', 0, 1, 10, a, k=1), arrow('What number is at the arrow? □', w, w + 1, 10, b, k=1), arrow('What number is at the arrow? □', 0, 1, 5, rng(1, 4), k=1), [f'{v}.8, {v}.9, □', str(v + 1)] if R.random() < .4 else [f'{v}.{min(d, 6)}, {v}.{min(d, 6) + 1}, {v}.{min(d, 6) + 2}, □', f'{v}.{min(d, 6) + 3}']]


def tenths_pv():
    H = ['Ones', 'Tenths']
    a, b, c, d = [(rng(1, 6), rng(1, 9)) for _ in range(4)]
    k = rng(0, 4)
    return [p('What number is it? □', f'{a[0]}.{a[1]}', 'g3PV', H, a, how='Ones, the point, tenths.'), p('What number is it? □', f'{b[0]}.{b[1]}', 'g3PV', H, b, how='Ones, the point, tenths.'), [f'{c[0]} one{"s" if c[0] > 1 else ""}, {c[1]} tenth{"s" if c[1] > 1 else ""} = □', f'{c[0]}.{c[1]}'], [f'{k}.7, {k}.8, {k}.9, □', str(k + 1)] if k and R.random() < .5 else [f'{k}.{d[1] % 6 + 1}, {k}.{d[1] % 6 + 2}, {k}.{d[1] % 6 + 3}, □', f'{k}.{d[1] % 6 + 4}' if d[1] % 6 < 6 else '']]


# ---- fractions
def fr_add_mixed():
    d, e, f = pick(3, 5, 6, 7, 8, 9, 10)
    w, v, u = rng(1, 4), rng(1, 3), rng(1, 3)
    a = rng(1, d - 1)
    b = rng(1, e - 2)
    c = rng(1, e - 1 - b)
    g = rng(2, f - 1)
    h = rng(f - g + 1, f - 1) if f - g + 1 <= f - 1 else f - 1
    k = rng(1, d - 2)
    m = rng(1, d - 1 - k)
    return [[f'{w} + {a}/{d}', f'{w} {a}/{d}'], [f'{v} {b}/{e} + {c}/{e}', f'{v} {b + c}/{e}'], [f'{w} {k}/{d} + {m}/{d}', f'{w} {k + m}/{d}'], [f'{u} {g}/{f} + {h}/{f}', mixd(u * f + g + h, f)]]


def fr_add():
    d, e, f = pick(3, 5, 6, 7, 8, 9, 10)
    a = rng(1, d - 2)
    b = rng(1, d - 1 - a)
    g, h, i = 1, rng(1, 2), rng(1, 2)
    c = rng(2, f - 1)
    k = rng(f - c + 1, f - 1) if c > 1 else f - 1
    n, m = rng(1, 2), rng(1, 2)
    return [[f'{a}/{d} + {b}/{d} = □/{d}', str(a + b)], [f'{h}/{e} + □/{e} = {h + i}/{e}', str(i)], [f'{n}/{f} + {g}/{f} + {m}/{f}', '1' if n + g + m == f else f'{n + g + m}/{f}'], [f'{c}/{f} + {k}/{f}', '1' if c + k == f else f'{c + k}/{f}']]


def fr_sub():
    d, e, f = pick(3, 5, 6, 7, 8, 9, 10)
    a = rng(3, d - 1)
    b = rng(1, a - 1)
    c = rng(3, e - 1)
    g = rng(1, c - 1)
    n = rng(1, f - 1)
    m = rng(1, f - 2)
    k = rng(m + 1, f - 1)
    return [[f'{a}/{d} − {b}/{d} = □/{d}', str(a - b)], p('How many blue parts are left? □', c - g, 'g3Fr', [[c, e]], {'w': 300, 'x': g}, how='Take away the crossed parts.'), [f'{k}/{f} − □/{f} = {m}/{f}', str(k - m)], [f'{f + n}/{f} − {n}/{f} = □', '1']]


def fr_sub_mixed():
    d, e, f = pick(3, 4, 5, 6, 7, 8, 9, 10)
    w = rng(3, 5)
    k = rng(1, w - 1)
    a = rng(1, d - 1)
    v = rng(1, 3)
    b = rng(2, e - 1)
    c = rng(1, b - 1)
    u = rng(2, 4)
    g = rng(1, f - 2)
    h = rng(g + 1, f - 1)
    q = rng(2, d - 1)
    r = rng(1, q)
    return [[f'{w} {a}/{d} − {k}', f'{w - k} {a}/{d}'], [f'{v} {b}/{e} − {c}/{e}', f'{v} {b - c}/{e}'], [f'{v + 1} {q}/{d} − {r}/{d}', mixd((v + 1) * d + q - r, d)], [f'{u} {g}/{f} − {h}/{f}', mixd(u * f + g - h, f)]]


def fr_from_whole():
    d, e, f = pick(3, 3, 4, 5, 6, 7, 8, 9, 10)
    a, b, c = rng(1, d - 1), rng(1, e - 1), rng(1, f - 1)
    k = rng(1, 9)
    return [[f'1 − {a}/{d} = □/{d}', str(d - a)], [f'1 = □/{e}', str(e)], [f'2 − {b}/{e} = 1 □/{e}', str(e - b)], [f'3 − {c}/{f} = 2 □/{f}', str(f - c)]]


def fr_whole():
    d, e, f = pick(3, 3, 4, 5, 6, 7, 8, 9, 10)
    a, b, c = rng(1, d - 1), rng(1, e - 1), rng(1, f - 1)
    return [p('How many more parts make 1 whole? □', d - a, 'bar', d, a, how='Count the white parts.'), [f'{e}/{e} = □', '1'], [f'{b}/{e} + □/{e} = 1', str(e - b)], [f'1 = {c}/{f} + □/{f}', str(f - c)]]


def fr_name(big):
    def f():
        d, e, g = pick(3, *((3, 4, 5, 6, 8, 10) if big else (2, 3, 4, 5, 6, 8)))
        a, b, c = rng(2, d - 1) if d > 2 else 1, rng(2, max(2, e - 1)), rng(2, max(2, g - 1))
        sh = one('circle', 'rect', 'bar')
        return [shade(a, d, 'bar'), shade(b, e, 'circle' if e < 9 else 'bar'), [f'{c}/{g} is □ groups of 1/{g}', str(c)], [f'{d} equal parts, {a} shaded: □', f'{a}/{d}']]
    return f


def fr_denom():
    d, e, f, g = pick(4, 2, 3, 4, 5, 6, 8)
    return [p('How many equal parts? □', d, 'g3Fr', [[0, d]], {'w': 300}), shade(1, e, 'circle'), p('What is the bottom number? □', f, 'bar', f, 1, how='Count all the equal parts.'), shade(1, g, one('bar', 'rect') if g in (4, 6, 8) else 'bar')]


def fr_line():
    d, e, f = pick(3, 3, 4, 5, 6, 8)
    a, b = rng(1, d - 1), rng(2, e - 1)
    ends = lambda n: [[0, '0'], [n, '1']]
    return [p('What fraction is 1 part? □', f'1/{f}', 'g3NL', f, ends(f), None, {'iv': 0}, how='Count the equal parts, not the lines.'), p('How many equal parts from 0 to 1? □', d, 'g3NL', d, ends(d), how='Count the spaces, not the lines.'),
            p('What fraction is at the arrow? □', f'{b}/{e}', 'g3NL', e, ends(e), b, how='Count the parts from 0 to the arrow.'), p('What fraction is at the arrow? □', f'{a}/{d}', 'g3NL', d, ends(d), a, how='Count the parts from 0 to the arrow.')]


def fr_line2():
    s = fr_line()
    d = one(3, 4, 6, 7, 8)
    return s[:2] + [s[2], [f'For {d} equal parts, draw □ lines inside', str(d - 1)]]


def fr_mixed_line():
    d, e, f = pick(3, 3, 4, 5, 6, 8)
    w, v, u = rng(1, 8), rng(1, 8), rng(1, 5)
    a, b, c = rng(1, d - 1), rng(1, e - 1), rng(1, f - 1)
    return [p('What is 1 part? □', f'1/{f}', 'g3NL', f, [[0, str(u)], [f, str(u + 1)]], None, {'iv': 0}, how='Count the equal parts, not the lines.'), p('What number is at the arrow?', f'{w} {a}/{d}', 'g3NL', d, [[0, str(w)], [d, str(w + 1)]], a, how='Find the whole before. Count the parts.'),
            p('What number is at the arrow?', f'{v} {b}/{e}', 'g3NL', e, [[0, str(v)], [e, str(v + 1)]], b, how='Find the whole before. Count the parts.'), p('What number is at the arrow?', f'{u + 1} {c}/{f}', 'g3NL', 2 * f, [[0, str(u)], [f, str(u + 1)], [2 * f, str(u + 2)]], f + c, how='Find the whole before. Count the parts.') if f < 7 else [f'What is next: {u} {a}/{d}, {u} {a + 1}/{d}, …' if a + 2 < d else f'What is next: {u}, {u} 1/{d}, …', f'{u} {a + 2}/{d}' if a + 2 < d else f'{u} 2/{d}']]


def fr_past1():
    d, e, f, g = pick(4, 3, 4, 5, 6, 7, 8)
    a = rng(1, e - 1)
    w = rng(1, 2)
    b = rng(1, f - 1)
    return [[f'What is next: {d - 1}/{d}, 1, …', f'1 1/{d}'], ['What is next: ' + ', '.join(mixd(v, e) for v in range(e + 1 if e > 3 else e, e + 3 if e > 3 else e + 2)) + ', …', mixd(e + 3 if e > 3 else e + 2, e)], p('What number is at the arrow?', f'{w} {b}/{f}', 'g3NL', f, [[0, str(w)], [f, str(w + 1)]], b, how='Find the whole before. Count the parts.'),
            [f'What is next: {w + 1} 1/{g}, {w + 1}, …', f'{w} {g - 1}/{g}']]


def fr_unit():
    q = [pick(2, 2, 3, 4, 5, 6, 7, 8, 10) for _ in range(4)]
    s = [[f'1/{a} □ 1/{b}', '>' if a < b else '<'] for a, b in q]
    t = pick(3, 2, 3, 4, 5, 6, 8, 10)
    return s[:3] + [['Greatest: ' + ', '.join(f'1/{k}' for k in t), f'1/{min(t)}']]


def fr_nonunit():
    d, e = pick(2, 5, 6, 7, 8, 9, 10)
    a, b = pick(2, range(1, d))
    n = rng(2, 5)
    f, g = pick(2, *[k for k in (3, 5, 6, 7, 8, 9, 10) if k > n])
    t = pick(3, range(1, e))
    c = rng(1, e - 1)
    return [[f'{a}/{d} □ {b}/{d}', sign(a, b)], [f'{n}/{f} □ {n}/{g}', '>' if f < g else '<'], one([f'{c}/{e} □ {c}/{e}', '='], [f'{b}/{d} □ {min(b + 1, d)}/{d}', '<']), ['Smallest: ' + ', '.join(f'{k}/{e}' for k in t), f'{min(t)}/{e}']]


def fr_mixcmp():
    d, e, f = pick(3, 3, 4, 5, 6, 8, 9, 10)
    w, v = pick(2, range(1, 5))
    a, b = rng(1, d - 1), rng(1, d - 1)
    c, g = pick(2, range(1, e))
    u = rng(1, 6)
    k = pick(2, range(1, 5))
    h, i = pick(2, range(1, f))
    L = [(k[0], h), (k[1], h), (k[0], i)]
    m = min(L)
    return [[f'{w} {a}/{d} □ {v} {b}/{d}', sign(w, v)], [f'{u} {c}/{e} □ {u} {g}/{e}', sign(c, g)], [f'{v} {d - 1}/{d} □ {v + 1} 1/{d}', '<'], ['Smallest: ' + ', '.join(f'{p_} {q}/{f}' for p_, q in L), f'{m[0]} {m[1]}/{f}']]


def fr_equiv(bars_):
    F = [(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5), (4, 5)]

    def f():
        a, b, c = pick(3, [t for t in F if not bars_ or t[1] < 5])
        k = one(2, 3)
        q = lambda t, k: [f'{t[0]}/{t[1]} = □/{t[1] * k}', str(t[0] * k)]
        if bars_:
            return [p('How many small parts match the blue? □', a[0] * 2, 'g3Fr', [[a[0], a[1]], [0, a[1] * 2]], {'w': 300}, how='Look straight down.'), q(a, 2), q(b, 2), q(c, one(2, 3))]
        return [q(a, 2), [f'Family: {a[0]}/{a[1]}, {a[0] * 2}/{a[1] * 2}, □/{a[1] * 3}', str(a[0] * 3)], q(b, k), [f'{c[0] * 2}/{c[1] * 2} = □/{c[1]}', str(c[0])]]
    return f


def fr_equiv_line():
    F = [(1, 2, 4), (1, 2, 6), (1, 2, 8), (1, 3, 6), (2, 3, 6), (2, 3, 12), (1, 4, 8), (3, 4, 8), (1, 5, 10), (2, 5, 10), (4, 5, 10), (1, 4, 12), (3, 4, 12)]
    a, b, c, e = pick(4, F)
    w = rng(1, 3)
    g = lambda t: p('What is the top number? □', t[0] * t[2] // t[1], 'g3NL2', t[1], t[2], t[0], how='Same point: equal fractions.')
    return [g(a), g(b), [f'{c[0]}/{c[1]} = □/{c[2]}', str(c[0] * c[2] // c[1])], [f'{w} {e[0]}/{e[1]} = {w} □/{e[2]}', str(e[0] * e[2] // e[1])]]


def fr_to_mixed():
    d, e, f, g = pick(4, 2, 3, 4, 5, 6, 7, 8)
    w = rng(1, 2)
    n = rng(1, max(1, d - 1))
    return [p('What mixed number is it?', mixd(w * d + n, d), 'g3Fr', [[d, d]] * w + [[n, d]], how='Count the full bars. Count the parts.'), [f'{rng(2, 5) * e}/{e} as a whole number', None], [f'{f + rng(1, f - 1)}/{f} as a mixed number', None], [f'{g * rng(2, 4) + rng(1, g - 1)}/{g} as a mixed number', None]]


def fr_mixed_fix():
    s = fr_to_mixed()
    for q in s[1:]:
        t, d = map(int, q[0].split(' as')[0].split('/'))
        q[1] = mixd(t, d)
    return s


def fr_to_improper():
    d, e, f, g = pick(4, 2, 3, 4, 5, 6, 8)
    w, v, u = rng(2, 4), rng(1, 2), rng(2, 3)
    a, b = rng(1, e - 1), rng(1, f - 1)
    n = rng(1, g - 1)
    return [[f'{w} = □/{d}', str(w * d)], p('How many parts are shaded? □', g + n, 'g3Fr', [[g, g], [n, g]], how='Count all the blue parts.'), [f'{v} {a}/{e} = □/{e}', str(v * e + a)], [f'{u} {b}/{f} = □/{f}', str(u * f + b)]]


def fr_improper():
    d, e, f, g = pick(4, 2, 3, 4, 5, 6, 8)
    w, v = rng(2, 5), rng(2, 4)
    n, m = rng(1, f - 1), rng(1, g - 1)
    return [[f'{w} wholes = □/{d}', str(w * d)], [f'{v * e}/{e} makes □ wholes', str(v)], p('1 bar is 1. How much is shaded? □', f'{f + n}/{f}', 'g3Fr', [[f, f], [n, f]], how='Count all the blue parts. The bottom is the parts in 1 bar.'), [f'{g + m}/{g} = 1 □/{g}', str(m)]]


def fr_mix_parts():
    d, e, f, g = pick(4, 3, 4, 5, 6, 7, 8, 9)
    w, v, u, t = rng(1, 2), rng(2, 7), rng(2, 7), rng(2, 5)
    a, b, c, h = rng(1, d - 1), rng(1, e - 1), rng(1, f - 1), rng(1, g - 1)
    return [p('What mixed number is it?', f'{w} {a}/{d}', 'g3Fr', [[d, d]] * w + [[a, d]], how='Count the full bars. Count the parts.'), [f'{v} {b}/{e} = {v} + □', f'{b}/{e}'], [f'{u} + {c}/{f}', f'{u} {c}/{f}'], [f'{t} {h}/{g}: how many wholes?', str(t)]]


def equal_areas():
    d, e = pick(2, 2, 3, 4, 6)
    un = {3: [1, 1, 2], 4: [1, 2, 1, 2], 2: [2, 3]}
    k = one(2, 3, 4)
    yes = R.random() < .5
    REG = [(['1122', '1122', '3344', '3344'], 'yes'), (['112233', '112233'], 'yes'), (['1222', '1334', '3344'], 'no'), (['111222', '333444'], 'yes'), (['1123', '1123', '1123'], 'no'), (['111', '222', '333'], 'yes'), (['1112', '3322'], 'no'), (['1133', '1223', '2244'][:2], 'no')]
    r, a = one(*REG[:7])
    n = len(set(''.join(r)))
    r2 = one(*[q for q, y in REG[:7] if y == 'yes' and q != r])
    c = ''.join(r2).count('1')
    return [p('Are the parts equal? yes or no', 'yes' if yes else 'no', 'g3Cut', [1] * k if yes else un[k], how='Look at the size of each part.'), p('What fraction is each part? □', f'1/{d}', 'g3Cut', [1] * d, how='Count the equal parts.'),
            p('How many squares in each part? □', c, 'g3Reg2', r2), p('Are the parts equal? yes or no', a, 'g3Reg2', r, how='Count the squares in each part.')]


# ---- money
def split_money(r, d):
    v, c = [], []
    for k in (50, 10, 5, 1):
        while r >= k:
            v.append(k)
            r -= k
    for k in (50, 25, 10, 5, 1):
        while d >= k:
            c.append(k)
            d -= k
    return v, c


def money_calc():
    a, b = (rng(1, 5), rng(2, 5) * 10 + rng(1, 5)), (rng(1, 4), rng(1, 4) * 10 + rng(1, 4))
    c, d = (rng(4, 8), rng(5, 9) * 10), (rng(1, 3), rng(1, 4) * 10)
    e, f = (rng(1, 4), rng(6, 9) * 10), (rng(1, 4), rng(5, 9) * 10)
    g, h = rng(5, 10), (rng(1, 3), rng(2, 8) * 10)
    t = e[1] + f[1]
    return [[f'{qd(*a)} + {qd(*b)}', qd(a[0] + b[0], a[1] + b[1])], [f'{qd(*c)} − {qd(*d)}', qd(c[0] - d[0], c[1] - d[1])], [f'{qd(*e)} + {qd(*f)}', qd(e[0] + f[0] + t // 100, t % 100)], [f'QR {g} − {qd(*h)}', qd(g - h[0] - 1, 100 - h[1])]]


def money_cmp():
    def s(a, b): return [f'{qd(*a)} □ {qd(*b)}', sign(a, b)]
    r = rng(2, 40)
    u, v = pick(2, range(2, 60))
    k = rng(2, 9)
    d1, d2 = pick(2, range(11, 99))
    e = rng(1, 9)
    f = [(r, k * 10), (r, k)]
    if R.random() < .5:
        f = f[::-1]
    g = rng(2, 9)
    return [s((u, d1), (v, d2)), s((r, d1), (r, d2)), s(*f), s((g, 9 * 10 + e), (g * 10 + e, 5))]


def money_change():
    a, b, c, d, e = rng(2, 9), rng(2, 9), rng(1, 9), rng(11, 99), rng(1, 9)
    f, g = rng(1, 9), rng(12, 99)
    return [[f'QR {a} = □ dh', str(a * 100)], [f'{qd(b, d)} = □ dh', str(b * 100 + d)], [f'{f * 100 + g} dh = QR □ and {g} dh', str(f)], [f'{c * 100 + e} dh = QR {c} and □ dh', str(e)]]


def money_about():
    r, s, t, u = rng(2, 9), rng(2, 9), rng(1, 5), rng(1, 5)
    d, e = rng(55, 95), rng(5, 45)
    n = rng(121, 698)
    n += 1 if n % 10 in (0, 5) else 0
    f, g = rng(60, 95), one(rng(5, 40), rng(60, 95))
    up = lambda r, d: r + (d >= 50)
    if (100 * t + f + 100 * u + g + 50) // 100 != up(t, f) + up(u, g):   # both ways of rounding agree
        return money_about()
    return [[f'{qd(r, d)} is about QR □', str(r + 1)], [f'{qd(s, e)} is about QR □', str(s)], [f'Nearest 10 dirhams: {n} dh is about □ dh', str((n + 5) // 10 * 10)], [f'{qd(t, f)} + {qd(u, g)}: about QR □', str(up(t, f) + up(u, g))]]


def money_count():
    a, b = (rng(2, 9), one(20, 30, 40)), (rng(2, 9), one(65, 70, 35, 75, 85))
    c = (rng(11, 19), one(5, 1, 10))
    n = rng(11, 99)
    n += n % 10 == 0
    q = lambda t: cash(f'QR {t[0]} and □ dh', t[1], *split_money(*t))
    r = lambda t: cash(f'QR □ and {t[1]} dh', t[0], *split_money(*t))
    return [r(a), q(b), [f'{n} dh = {n // 10 * 10} dh + □ dh', str(n % 10)], q(c) if R.random() < .5 else [f'{qd(*b)} = □ dh', str(b[0] * 100 + b[1])]]


def money_dec():
    a, b, c, d = (rng(1, 8), rng(11, 99)), (rng(2, 9), rng(2, 9) * 10), (rng(2, 9), rng(1, 9)), (rng(1, 9), one(25, 30, 45, 60, 75, 80))
    q = lambda t: [f'{qd(*t)} = QR □', f'{t[0]}.{t[1]:02d}']
    s = cash('QR □', f'{d[0]}.{d[1]:02d}', *split_money(*d))
    return [s, q(a), q(b), q(c)]


def money_solve():
    r, k = rng(1, 5), one(2, 3)
    d = rng(1, 9) * 10
    pay, c, e = one(5, 10), rng(1, 4), rng(1, 9) * 10
    n, t = one(2, 4, 5), rng(1, 4)
    q = n * 10
    b1, w = rng(1, 3), rng(2, 6)
    a, s = (rng(2, 5), rng(1, 4) * 10), (rng(6, 9), rng(5, 9) * 10)
    return [[f'How much: QR {k} more than {qd(r, d)}?', qd(r + k, d)], [f'Pay QR {pay} for {qd(c, e)}. Change?', qd(pay - c - 1, 100 - e)], [f'2 drinks at QR {b1} and 50 dh each: QR □', str(2 * b1 + 1)], [f'{qd(*s)} − {qd(*a)}', qd(s[0] - a[0], s[1] - a[1])]]


# ---- time
def times_ap():
    h = pick(3, range(1, 12))
    m = pick(3, range(5, 60, 5))
    k, s, d = rng(1, 10), one(40, 45, 50), one(25, 30, 35, 40, 50)
    n = later(k, s, d)
    w = one('a.m.', 'p.m.')
    return [clock(h[i], m[i], '□ ' + u) for i, u in enumerate(pick(3, 'a.m.', 'p.m.', 'p.m.'))] + [[f'{d} minutes after {tm(k, s)} {w} is □ {w}', tm(*n)]]


def from24():
    a, b, c, d = rng(1, 9), rng(13, 18), rng(19, 23), one(0, 12)
    m = [rng(0, 11) * 5 for _ in range(4)]
    q = lambda h, m: [f'{t24(h, m)} = □ {"a.m." if h < 12 else "p.m."}', tm(h % 12 or 12, m)]
    return [q(a, m[0]), q(b, m[1]), q(c, m[2]), q(d, m[3] or 15)]


def to24():
    a, b, c, d = rng(1, 9), rng(1, 5), rng(6, 11), rng(0, 1)
    m = [rng(0, 11) * 5 for _ in range(4)]
    return [[f'{tm(a, m[0])} a.m. = □', t24(a, m[0])], [f'{tm(b, m[1])} p.m. = □', t24(b + 12, m[1])], [f'{tm(c, m[2])} p.m. = □', t24(c + 12, m[2])], [f'{tm(12, m[3] or 20)} a.m. = □', t24(0, m[3] or 20)]]


def hms():
    a, b, c = pick(3, range(2, 9))
    h, m = rng(1, 11), rng(41, 55)
    d = rng(61 - m, 50)
    return [[f'{a} minutes = □ seconds', str(a * 60)], [f'{b} hours = □ minutes', str(b * 60)], [f'{c * 60} seconds = □ minutes', str(c)], [f'{d} minutes after {tm(h, m)} is □', tm(*later(h, m, d))]]


def ymwd():
    a, b, c, d = rng(2, 9), rng(2, 6), rng(2, 7), (rng(1, 5), rng(1, 6))
    return [[f'{a} weeks = □ days', str(7 * a)], [f'{b} years = □ months', str(12 * b)], [f'{12 * c} months = □ years', str(c)], [f'{d[0]} week{"s" if d[0] > 1 else ""} and {d[1]} day{"s" if d[1] > 1 else ""} = □ days', str(7 * d[0] + d[1])]]


def to_minute():
    h = pick(3, range(1, 12))
    a, b, c = rng(3, 14), rng(16, 29), rng(3, 24)
    b, c, a = [v + (v % 5 == 0) for v in (b, c, a)]
    k = rng(32, 57)
    how = 'Past: count from 12. To: count to 12.'
    return [p(f'How many minutes past {h[0]}? □', a, 'g3Clk', h[0], a, how=how), p(f'How many minutes past {h[1]}? □', b, 'g3Clk', h[1], b, how=how), p(f'How many minutes to {h[2] + 1}? □', c, 'g3Clk', h[2], 60 - c, how=how), [f'{k} minutes past {h[0]} is □ minutes to {h[0] + 1}', str(60 - k)]]


def durations():
    h = pick(4, range(1, 11))
    m = [rng(1, 5) * 5, rng(8, 11) * 5, rng(8, 11) * 5]
    d = [rng(4, 6) * 5, (12 - m[1] // 5 + rng(1, 4)) * 5, 0]
    s = rng(1, 5) * 5
    e = rng(1, 5) * 5
    q = lambda h, m, d: f'From {tm(h, m)} to {tm(*later(h, m, d))} is '
    k = rng(1, 6) * 5
    return [[q(h[0], m[0], d[0]) + '□ minutes', str(d[0])], [q(h[1], k, 25) + '□ minutes', '25'], [q(h[2], m[1], d[1]) + '□ minutes', str(d[1])], [q(h[3], s, 60 + e) + '1 hour and □ minutes', str(e)]]


def time_problems():
    h = pick(4, range(1, 11))
    a, b, c = one(5, 10, 15, 20), one(20, 25, 30), one(35, 40, 45, 50)
    d = one(25, 30, 35, 40)
    s, e = one(10, 20, 15), one(30, 35, 40)
    r = one(70, 75, 80)
    return [[f'Start {tm(h[0], a)}. It lasts {b} minutes. End: □', tm(*later(h[0], a, b))], [f'Start {tm(h[1], s)}. End {tm(h[1], s + e if s + e < 60 else 55)}. It lasts □ minutes', str((s + e if s + e < 60 else 55) - s)], [f'Start {tm(h[2], c)}. It lasts {d} minutes. End: □', tm(*later(h[2], c, d))], [f'Start {tm(h[3], s)}. It lasts {r} minutes. End: □', tm(*later(h[3], s, r))]]


# ---- measuring
def km_m():
    a, b, c = pick(3, range(2, 10))
    d, e = rng(1, 9) * 100, rng(1, 9) * 100
    return [[f'{a} km = □ m', f'{a},000'], [f'{b},000 m = □ km', str(b)], [f'{c} km {d} m = □ m', f'{c * 1000 + d:,}'], [f'{b * 1000 + e:,} m = {b} km □ m', str(e)]]


def km_cmp():
    a, b, c = pick(3, range(2, 9))
    d, e = rng(1, 9) * 50, rng(1, 9) * 100
    f = rng(2, 9) * 10
    g = one((f * 10, f), (f, f * 10))
    return [[f'{a} km = □ m', f'{a},000'], [f'{b} km {d} m = □ m', f'{b * 1000 + d:,}'], [f'{c * 1000 + e:,} m = {c} km □ m', str(e)], [f'{a} km {g[0]} m □ {a * 1000 + g[1]:,} m', sign(*g)]]


def g_kg_ml():
    a, b, c = rng(1, 9), rng(1, 9), rng(1, 4)
    q = one(('A cup of water: 250 mL or 250 L?', '250 mL'), ('A bucket of water: 10 mL or 10 L?', '10 L'), ('A bag of rice: 5 g or 5 kg?', '5 kg'), ('A paper clip: 1 g or 1 kg?', '1 g'), ('A spoon of water: 5 mL or 5 L?', '5 mL'), ('An apple: 200 g or 200 kg?', '200 g'))
    s, t = rng(2, 5), rng(2, 4)
    return [p('What is the mass in kg? □', c, 'g3Dial', 5, 1, 1, c, 'kg', how='Read the number at the hand.'), p('What is the mass in grams? □', a * 100, 'g3Dial', 1000, 200, 100, a * 100, 'g', how='Each line is 100 g.'), p('How many mL of water? □', b * 50, 'g3Jug', 500, 100, 50, b * 50, 'mL', how='Each line is 50 mL.'), list(q)]


def scales():
    a, b = one((100, 10), (100, 4), (200, 10), (200, 4), (100, 2), (1000, 10), (1000, 5), (500, 5)), one((200, 5), (100, 10), (500, 10), (200, 10))
    c, d = rng(1, 9), rng(1, 4)
    e = one(200, 500, 1000)
    f = lambda h, n: p('What is each part worth? □', f'{h // n:,}', 'g3NL', n, [[0, '0'], [n, f'{h:,}']], None, {'iv': 0}, how='Divide by the number of parts.')
    return [f(*a), arrow('What number is at the arrow? □', 0, 100, 10, c), f(*b), arrow('What number is at the arrow? □', 0, e, 5, d) if R.random() < .6 else arrow('What number is at the arrow? □', 100, 200, 2, 1)]


def mass_kg_g():
    a, b, c = rng(1, 4), rng(1, 9), rng(1, 9)
    d, e = rng(0, 3), rng(1, 9)
    L = lambda k: [[0, f'{k} kg'], [10, f'{k + 1} kg']]
    k = rng(2, 9)
    how = '1 kg is 1,000 g. Each part is 100 g.'
    return [p('What is the mass in kg? □', a, 'g3Dial', 5, 1, 1, a, 'kg', how='Read the number at the hand.'), p(f'What is the mass? {a} kg □ g', b * 100, 'g3NL', 10, L(a), b, {'w': 320}, how=how), [f'{k} kg = □ g', f'{k},000'], p(f'What is the mass? {d} kg □ g' if d else 'What is the mass? □ g', e * 100, 'g3NL', 10, L(d), e, {'w': 320}, how=how)]


def volume_l_ml():
    a, b, c = rng(1, 9), rng(1, 4), rng(1, 9)
    k, d = rng(1, 3), rng(1, 9)
    how = 'What is each line? Read the top of the water.'
    return [p('How many mL of water? □', a * 100, 'g3Jug', 1000, 500, 100, a * 100, 'mL', how=how), p('How many mL of water? □', b * 200, 'g3Jug', 1000, 200, 200, b * 200, 'mL', how=how), [f'{rng(2, 9)} L = □ mL', None], p(f'What is the volume? {k} L □ mL', d * 100, 'g3NL', 10, [[0, f'{k} L'], [10, f'{k + 1} L']], d, {'w': 320}, how='1 L is 1,000 mL. Each part is 100 mL.')]


def vol_fix():
    s = volume_l_ml()
    s[2][1] = f'{s[2][0][0]},000'
    return s


def mass_add():
    a, b = rng(2, 5) * 100, rng(2, 9) * 50
    c, d = rng(1, 4) * 100, rng(6, 9) * 100
    e, f = (rng(1, 4), rng(1, 4) * 100), (rng(1, 4), rng(1, 5) * 100)
    g, h = (rng(3, 6), rng(5, 9) * 100), (rng(1, 2), rng(1, 4) * 100)
    return [[f'{a} g + {b} g = □ g', str(a + b)], [f'{d} g − {c} g = □ g', str(d - c)], [f'{e[0]} kg {e[1]} g + {f[0]} kg {f[1]} g = {e[0] + f[0]} kg □ g', str(e[1] + f[1])], [f'{g[0]} kg {g[1]} g − {h[0]} kg {h[1]} g = {g[0] - h[0]} kg □ g', str(g[1] - h[1])]]


def volume_ops():
    a, b = rng(4, 7) * 10, rng(3, 6) * 5
    c, d = rng(5, 9) * 10, rng(3, 9) * 5
    n, l = rng(2, 5), rng(2, 6)
    k = rng(2, 4)
    return [[f'{a} mL + {b} mL = □ mL', str(a + b)], [f'{c} mL − {d} mL = □ mL', str(c - d)], [f'{n} bottles of {l} L = □ L', str(n * l)], [f'{k * one(10, 15, 20)} mL ÷ {k} = □ mL', None]]


def vol_ops_fix():
    s = volume_ops()
    w, k = re.match(r'(\d+) mL ÷ (\d)', s[3][0]).groups()
    s[3][1] = str(int(w) // int(k))
    return s


def inches():
    def q(k, n):
        w, j = rng(1, 5), rng(1, k - 1)
        if k == 4 and j == 2:
            return p('How long is it, in inches?', f'{w} 1/2', 'g3Ruler', w + 1, 0, w + .5, 2, how='Read the end of the pencil.')
        return p('How long is it, in inches?', f'{w} {j}/{k}', 'g3Ruler', w + 1, 0, w + j / k, k, how='Read the end of the pencil.')
    s, e = rng(1, 2), rng(4, 5)
    return [q(2, 0), q(4, 0), p('How long is it, in inches?', e - s, 'g3Ruler', 6, s, e, 2, how='It does not start at 0. Count the inches.'), q(4, 0)]


def line_plot():
    L = one(['1', '1 1/2', '2', '2 1/2', '3'], ['2', '2 1/2', '3', '3 1/2', '4'], ['1', '1 1/4', '1 1/2', '1 3/4', '2'])
    while True:
        v = [rng(0, 4) for _ in range(5)]
        if v.count(max(v)) == 1 and 6 < sum(v) < 13 and sum(1 for k in v if k) > 3:
            break
    i = one(*[j for j in range(5) if v[j]])
    w, k = rng(1, 4), one(2, 4)
    j = one(1, 3) if k == 4 else 1
    return [p('How many have the orange length? □', v[i], 'g3LP', L, v, i, how='1 X is 1 thing. Count the X marks.'), p('Most common length in inches?', L[v.index(max(v))], 'g3LP', L, v, how='Find the most X marks.'), p('How many X marks in all? □', sum(v), 'g3LP', L, v), p('How long is it, in inches?', f'{w} {j}/{k}', 'g3Ruler', w + 1, 0, w + j / k, k, how='Read the end of the pencil.')]


# ---- perimeter
def rect(w, h, u='cm', how='Add all 4 sides.'): return p(f'What is the perimeter in {u}? □', 2 * (w + h), 'g3Rect', w, h, f'{w} {u}', f'{h} {u}', 1, how=how)


def wh():
    w = rng(4, 12)
    return w, rng(2, min(w - 1, 8))


def ell():
    a, b = rng(7, 12), rng(6, 9)
    return a, b, rng(3, a - 3), rng(2, b - 3)


def per_rect():
    s = rng(3, 9)
    a, b = wh(), wh()
    c, d = wh(), one('cm', 'm')
    return [rect(*a), rect(s, s), rect(*b, u=d), [f'2 × ({c[0]} + {c[1]})', None]]


def per_rect_fix():
    s = per_rect()
    a, b = map(int, re.findall(r'\d+', s[3][0])[1:])
    s[3] = [f'Length {a} cm, width {b} cm: perimeter □ cm', str(2 * (a + b))]
    return s


def miss_l(k, L=None):
    a, b, c, d = L or ell()
    v = [c, d, a - c, b - d, a, b]
    no = {2: [1, 3, 5], 3: [0, 2, 4], 4: [1, 3, 5], 5: [0, 2, 4]}[k]
    return p('What is the missing side in cm? □', v[k], 'g3L', a, b, c, d, 'cm', k, no, how='The short sides make the long side.')


def per_l(L=None):
    a, b, c, d = L or ell()
    return p('What is the perimeter in cm? □', 2 * (a + b), 'g3L', a, b, c, d, 'cm', how='Add all 6 sides.')


def small_l():
    a, b = rng(6, 9), rng(5, 7)
    return a, b, rng(3, a - 3), rng(2, b - 2)


def per_poly():
    a = one((8, 8, 6), (7, 7, 5), (5, 6, 7), (6, 7, 8), (9, 9, 4))
    b = one((3, 6, 6), (4, 7, 8), (4, 5, 10), (3, 5, 9), (5, 6, 9), (4, 9, 10))
    h = one((8, 4, 6), (6, 5, 4), (6, 4, 5), (8, 5, 5), (10, 4, 6))
    l, w = rng(6, 9), rng(2, 5)
    return [p('What is the perimeter in cm? □', sum(a), 'g3Sides', 'tri', a, 'cm', how='Add every side.'), p('What is the perimeter in cm? □', b[0] + 2 * b[1] + b[2], 'g3Sides', 'trap', b, 'cm', how='Add every side.'), p('What is the perimeter in cm? □', h[0] + 2 * h[1] + 2 * h[2], 'g3Sides', 'house', h, 'cm', how='Add every side.'), [f'Rectangle: perimeter {2 * (l + w)}, length {l}, width □ cm', str(w)]]


REG = {3: 'triangle', 4: 'square', 5: 'pentagon', 6: 'hexagon', 8: 'octagon'}


REGN = {k: 'Square' if k == 4 else 'Regular ' + v for k, v in REG.items()}


def per_reg():
    a, b, c, d = pick(4, 3, 4, 5, 6, 8)
    s = [rng(3, 9) for _ in range(4)]
    q = lambda n, k: p('Regular shape: perimeter in cm? □', n * k, 'g3Reg', n, f'{k} cm', how='Sides times the length of 1 side.')
    a, b = sorted((a, b))
    return [q(a, s[0]), q(b, s[1]), [f'{REGN[c]}, side {s[2]} cm: perimeter □ cm', str(c * s[2])], [f'{REGN[d]}, perimeter {d * s[3]} cm: side □ cm', str(s[3])]]


def rows(a, b): return ['1' * a] * b


def blob(lo=5, hi=13):
    """a shape of whole squares, its rows start at the left"""
    while True:
        n = rng(2, 4)
        L = [rng(1, 5) for _ in range(n)]
        if lo <= sum(L) <= hi and max(L) > 2 and len(set(L)) > 1:
            m = max(L)
            return ['1' * k + '.' * (m - k) for k in L]


def around(r):
    n = 0
    on = lambda i, j: 0 <= i < len(r) and 0 <= j < len(r[0]) and r[i][j] == '1'
    for i in range(len(r)):
        for j in range(len(r[0])):
            if on(i, j):
                n += sum(not on(i + a, j + b) for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0)))
    return n


def steps():
    """an L or steps shape on the grid"""
    a = sorted(pick(2, range(2, 6)))
    if R.random() < .5:
        a = a[::-1]
    r = [a[0]] * rng(1, 2) + [a[1]] * rng(1, 2)
    return ['1' * k + '.' * (max(a) - k) for k in r]


def per_grid():
    a, b, c = (rng(3, 7), rng(2, 4)), (rng(3, 7), rng(2, 4)), steps()
    q = lambda r: p('1 side = 1 cm. The perimeter? □ cm', around(r), 'g3Sq', r, how='Count the edges, not the squares.')
    return [q(rows(*a)), q(rows(*b)), q(c), q(steps())]


def per_what():
    s = rng(2, 9)
    a, b = wh(), (rng(2, 5), rng(1, 3))
    how = 'Go all the way around.'
    return [rect(s, s, how=how), rect(*a, how=how), p('1 side = 1 cm. The perimeter? □ cm', around(rows(*b)), 'g3Sq', rows(*b), how='Count the edges.'), p('1 side = 1 cm. The perimeter? □ cm', None, 'g3Sq', steps(), how='Count the edges.')]


def per_what_fix():
    s = per_what()
    s[3][1] = str(around(s[3][2]['g']['v'][0]))
    return s


# ---- area
def count(r): return ''.join(r).count('1')


def area_q(r, u='squares', text='What is the area?'): return p(f'{text[:-1]} in {u}? □', count(r), 'g3Sq', r, how='Count the squares.')


def area_count():
    a, b = (rng(3, 6), rng(2, 4)), (rng(3, 8), rng(2, 5))
    return [area_q(rows(*a)), area_q(blob()), [f'{b[1]} rows of {b[0]} squares: area □ squares', str(b[0] * b[1])], area_q(blob(8, 15))]


def area_what():
    a = (rng(2, 5), rng(2, 4))
    x1, x2 = two_blobs()
    return [area_q(blob(4, 8), 'square units'), area_q(rows(*a), 'square units'), area_q(blob(7, 12), 'square units'), p('Which has the greater area? A or B', 'A' if count(x1) > count(x2) else 'B', 'g3Two', x1, x2, how='Count the squares in each.')]


def two_blobs(eq=False):
    while True:
        a, b = blob(5, 11), blob(5, 11)
        if (count(a) == count(b)) == eq and abs(count(a) - count(b)) < 4 and a != b:
            return a, b


def area_cmp():
    a, b, c = two_blobs(), two_blobs(), two_blobs(R.random() < .4)
    d = two_blobs()
    q = lambda t: p('Compare the areas. Which sign? A □ B', sign(count(t[0]), count(t[1])), 'g3Two', *t, how='Count the squares in each.')
    return [p('Which has the greater area? A or B', 'A' if count(a[0]) > count(a[1]) else 'B', 'g3Two', *a, how='Count the squares in each.'), q(b), q(c), p('Which has the smaller area? A or B', 'A' if count(d[0]) < count(d[1]) else 'B', 'g3Two', *d, how='Count the squares in each.')]


def area_more():
    def q():
        r = blob(3, 8)
        n = count(r) + rng(2, 6)
        return p(f'Make area {n}. How many more? □', n - count(r), 'g3Sq', r, how='Count the squares. Then count up.')
    n = rng(4, 9)
    r = blob(5, 11)
    return [area_q(r, 'square units'), q(), q(), [f'{n} squares. Make {n + 5}: □ more', '5'] if R.random() < .3 else q()]


def area_rect(u='cm'):
    a, b, c, d = [(rng(3, 9), rng(2, 7)) for _ in range(4)]
    u = one('cm', 'm')
    return [p('What is the area in square units? □', a[0] % 4 * 0 + (3 + a[0] % 4) * (2 + a[1] % 3), 'g3Sq', rows(3 + a[0] % 4, 2 + a[1] % 3), how='Rows times the squares in each row.'),
            p('What is the area in square cm? □', b[0] * b[1], 'g3Rect', b[0], b[1], f'{b[0]} cm', f'{b[1]} cm', how='Multiply the two sides.'), p(f'What is the area in square {u}? □', c[0] * c[1], 'g3Rect', c[0], c[1], f'{c[0]} {u}', f'{c[1]} {u}', how='Multiply the two sides.'), [f'A rug: {d[0]} m by {d[1]} m. Area: □ square m', str(d[0] * d[1])]]


def area_split():
    h, a, b = rng(3, 6), rng(4, 5), rng(2, 4)
    r = ['1' * a + '2' * b] * h
    c, d, e = rng(4, 8), rng(5, 6), rng(2, 4)
    L = (rng(5, 8), rng(4, 6), rng(2, 3), rng(2, 3))
    L = (L[0], L[1], L[2], min(L[3], L[1] - 2))
    M = (rng(5, 8), rng(4, 6), rng(2, 3), 2)
    ar = lambda t: t[2] * t[3] + t[0] * (t[1] - t[3])
    q = lambda t: p('A and B: how many square units? □', ar(t), 'g3L', *t, '', None, [2, 5], 1, 1, how='Find A. Find B. Add.')
    return [p('What is the area in square units? □', h * (a + b), 'g3Sq', r, how='Find each part. Add.'), [f'{c} × {d + e} = {c} × {d} + {c} × □', str(e)], q(L), q(M)]


# ---- angles, shapes, grids
def ang(lo, hi): return rng(lo // 5, hi // 5) * 5


def ang_cmp():
    def L(n):
        while True:
            v = [ang(25, 150) for _ in range(n)]
            if all(abs(a - b) >= 25 for i, a in enumerate(v) for b in v[:i]):
                return [[d, one(0, 0, 10, 20), one(56, 68, 80)] for d in v]
    q = lambda v, w: p(f'Which angle is {w}? ' + ('A or B' if len(v) < 3 else 'A, B or C'), 'ABC'[(max if 'great' in w else min)(range(len(v)), key=lambda i: v[i][0])], 'g3Ang', v, how='Look at the turn, not at the lines.')
    return [q(L(2), 'greater'), q(L(2), 'smaller'), q(L(3), 'the greatest'), q(L(3), 'the smallest')]


def ang_kind():
    k = lambda d: 'acute' if d < 90 else 'right' if d == 90 else 'obtuse'
    v = [ang(25, 65), 90, ang(115, 155), one(90, ang(25, 65), ang(115, 155))]
    if R.random() < .7:
        a = v[:3]
        R.shuffle(a)
        v[:3] = a
    return [p('Is it acute, right or obtuse?', k(d), 'g3Ang', [[d, one(0, 0, 15, 30, 45)]], how='Compare it with a square corner.') for d in v]


def turns():
    N = {1: 'quarter', 2: 'half', 3: 'three-quarter'}
    a, b = one(1, 2, 3), one(1, 3)
    D = ['north', 'east', 'south', 'west']
    s, k, c = rng(0, 3), one(1, 2), one(1, 0)
    return [p('Quarter, half or three-quarter?', N[a], 'g3Turn', a, one(1, 0) if a == 2 else 1, 0, how='Look from the gray arrow to the blue arrow.'), p('Clockwise or counterclockwise?', 'clockwise' if c else 'counterclockwise', 'g3Turn', one(1, 3), c, rng(0, 3), how='Clockwise is the way a clock goes.'),
            p('Quarter, half or three-quarter?', N[4 - a if a != 2 else b], 'g3Turn', 4 - a if a != 2 else b, 0, 0, how='Look from the gray arrow to the blue arrow.'), p(f'{N[k].title()} turn{" clockwise" if k == 1 else ""}. Where do you look?', D[(s + k) % 4], 'g3Turn', 0, 1, s, 1, how='N north, E east, S south, W west.')]


def symmetry():
    Y = [('heart', 'v'), ('arrow', 'h'), ('T', 'v'), ('square', 'd'), ('square', 'v'), ('square', 'h'), ('rectangle', 'v'), ('rectangle', 'h'), ('triangle', 'v')]
    X_ = [('heart', 'h'), ('arrow', 'v'), ('T', 'h'), ('rectangle', 'd'), ('parallelogram', 'v'), ('parallelogram', 'h'), ('triangle', 'h'), ('L', 'v'), ('L', 'h')]
    q = lambda t, a: p('Is the line a line of symmetry? yes or no', a, 'g3Sym', *t, how='Fold on the line. Do the two sides match?')
    a, b, c = q(one(*Y), 'yes'), q(one(*X_), 'no'), one(3, 4, 5, 6)
    d = one(q(one(*Y), 'yes'), q(one(*X_), 'no'))
    return [a, b, d, p('How many lines of symmetry? □', c, 'g3Reg', c, '', how='A regular shape has as many lines as sides.')]


def mirror():
    def half():
        while True:
            r = [''.join(one('1', '0', '1') for _ in range(rng(3, 3))) for _ in range(rng(2, 4))]
            n = count(r)
            if 3 <= n <= 7 and any(q[-1] == '1' for q in r):
                return r
    q = lambda r: p('How many more squares to shade? □', count(r), 'g3Half', r, how='The same number on each side.')
    d, e = pick(2, range(1, 6))
    f = lambda d: p('How far is the mirror of A from the line? □ squares', d, 'g3Far', d, how='The same distance on each side.')
    return [f(d), q(half()), f(e), q(half())]


def coords():
    P = [(a, b) for a in range(0, 7) for b in range(0, 7) if a != b and a + b > 0]
    a = one(*[t for t in P if t[0] and t[1]])
    b = one(*[t for t in P if 0 in t])
    c = one(*[t for t in P if t[0] and t[1] and t != a])
    d = one(*[t for t in P if t[0] and t[1] and t not in (a, c)])
    s = pick(2, 'A', 'B')
    e = one(*[t for t in P if t not in (d, d[::-1])])
    q = lambda t: p('Where is the point?', f'({t[0]}, {t[1]})', 'g3Dots', [list(t)], 6, how='Across first. Then up.')
    return [q(a), q(c), q(b), p(f'Which point is at ({d[0]}, {d[1]})? A or B', s[0], 'g3Dots', [[*d, s[0]], [d[1], d[0], s[1]]], 6, how='Across first. Then up.')]


def plot():
    a, b, d, e = [(m, n) for m, n in pick(4, [(m, n) for m in range(1, 9) for n in range(1, 9) if m != n])]
    d = (d[0] % 6 + 1, d[1] % 6 + 1)
    if d[0] == d[1]:
        d = (d[0], d[1] % 6 + 1)
    s = pick(2, 'A', 'B')
    e = one((0, rng(1, 6)), (rng(1, 6), 0))
    t = pick(2, 'A', 'B')
    q = lambda t, s: p(f'Which point is at ({t[0]}, {t[1]})? A or B', s[0], 'g3Dots', [[*t, s[0]], [t[1], t[0], s[1]]], 6, how='Across first. Then up.')
    return [[f'({a[0]}, {a[1]}) is □ across', str(a[0])], [f'({b[0]}, {b[1]}) is □ up', str(b[1])], q(d, s), q(e, t)]


def slide(kind):
    def f():
        def go(r=None, u=None):
            while True:
                a = (rng(0, 7), rng(1, 5))
                k, j = (r if r is not None else one(-4, -3, -2, 2, 3, 4)), (u if u is not None else one(-3, -2, 2, 3))
                b = (a[0] + k, a[1] + j)
                if 0 <= b[0] <= 7 and 0 <= b[1] <= 6 and (0 not in a):
                    return a, b
        pts = lambda t: [[*t[0], 'A'], [*t[1], 'B']]
        side = lambda t: ('right' if t[1][0] > t[0][0] else 'left', abs(t[1][0] - t[0][0]))
        up = lambda t: ('up' if t[1][1] > t[0][1] else 'down', abs(t[1][1] - t[0][1]))
        a, b, c = go(u=0), go(), go()
        d = go(r=0)
        how = 'Count the squares, not the lines.'
        if kind:
            q = lambda t: [f'({t[0][0]}, {t[0][1]}) moves {side(t)[1]} {side(t)[0]}' + (f' and {up(t)[1]} {up(t)[0]}' if up(t)[1] else '') + '. Where?', f'({t[1][0]}, {t[1][1]})']
            return [q(a), p(f'A to B: how many squares {side(b)[0]}? □', side(b)[1], 'g3Dots', pts(b), 7, {'up': 6}, how=how), p(f'A to B: how many squares {up(c)[0]}? □', up(c)[1], 'g3Dots', pts(c), 7, {'up': 6}, how=how), q(go())]
        return [p(f'A to B: how many squares {side(a)[0]}? □', side(a)[1], 'g3Dots', pts(a), 7, {'up': 6}, how=how), p(f'A to B: how many squares {up(d)[0]}? □', up(d)[1], 'g3Dots', pts(d), 7, {'up': 6}, how=how), p(f'A to B: {side(b)[1]} {side(b)[0]}, how many {up(b)[0]}? □', up(b)[1], 'g3Dots', pts(b), 7, {'up': 6}, how=how), p('A to B: left or right?', side(c)[0], 'g3Dots', pts(c), 7, {'up': 6})]
    return f


def corner():
    def box(sq_):
        x0, y0, w = rng(0, 3), rng(0, 2), rng(2, 4)
        h = w if sq_ else one(*[k for k in (2, 3, 4) if k != w])
        w = w + 1 if not sq_ and rng(0, 1) and h != w + 1 else w
        x0 = min(x0, 7 - w)   # the grid ends at 7
        return [[x0, y0], [x0, y0 + h], [x0 + w, y0 + h], [x0 + w, y0]]
    t = one([[1, 1], [6, 1], [3, 5]], [[2, 1], [2, 5], [6, 1]], [[1, 5], [6, 5], [4, 1]], [[1, 2], [5, 5], [5, 0]], [[0, 1], [3, 6], [6, 2]])
    a, b, c = box(1), box(0), box(R.random() < .5)
    q = lambda v, n: p('Triangle, square or rectangle?', n, 'g3Dots', v, 7, {'join': 1, 'up': 6}, how='Count the corners. Look at the sides.')
    L = [q(t, 'triangle'), q(a, 'square'), q(b, 'rectangle')]
    R.shuffle(L)
    d = c[3]
    return L + [p('ABCD is a rectangle. Where is D?', f'({d[0]}, {d[1]})', 'g3Dots', [[*v, n] for v, n in zip(c[:3], 'ABC')], 7, {'join': 2, 'up': 6}, how='D is under C.')]


def polygons():
    N = {3: 'triangle', 5: 'pentagon', 6: 'hexagon', 8: 'octagon'}
    a, b, c = pick(3, 5, 6, 8)
    d, s = one(3, 5, 6, 8), rng(2, 9)
    return [p('How many sides? □', a, 'g3Reg', a, '', how='Start at one corner. Count each side.'), p('Pentagon, hexagon or octagon?', N[b], 'g3Reg', b, '', how='5 sides, 6 sides or 8 sides?'), p('Pentagon, hexagon or octagon?', N[c], 'g3Reg', c, '', how='5 sides, 6 sides or 8 sides?'), p('Regular shape: perimeter in cm? □', d * s, 'g3Reg', d, f'{s} cm', how='Sides times the length of 1 side.')]


def quads():
    a, b = pick(2, 'square', 'rectangle', 'rhombus')
    c = one('trapezoid', 'parallelogram', 'kite')
    n = one(3, 5, 6)
    y = R.random() < .5
    d = one('square', 'rectangle', 'rhombus', 'trapezoid', 'kite')
    q1 = 'Square, rectangle or rhombus?'
    return [p('Is it a quadrilateral? yes or no', 'yes', 'g3Shape', d, 0, 1, how='Count the sides: 4?') if y else p('Is it a quadrilateral? yes or no', 'no', 'g3Reg', n, '', how='Count the sides: 4?'), p(q1, a, 'g3Shape', a, how='Look at the sides and the corners.'), p(q1, b, 'g3Shape', b, how='Look at the sides and the corners.'), p('Trapezoid, parallelogram or kite?', c, 'g3Shape', c, how='Look for sides that go the same way.')]


def tris():
    a, b, c = pick(3, 'equilateral', 'isosceles', 'scalene')
    s = one((5, 5, 5), (6, 6, 6), (7, 7, 7), (5, 5, 8), (7, 7, 4), (9, 9, 5), (3, 4, 5), (4, 5, 7), (6, 7, 8), (8, 8, 8), (5, 8, 9))
    k = {1: 'equilateral', 2: 'isosceles', 3: 'scalene'}[len(set(s))]
    q = 'Equilateral, isosceles or scalene?'
    return [p(q, t, 'g3Shape', t, one(0, 180) if t != 'scalene' else 0, how='Count the equal sides: 3, 2 or 0.') for t in (a, b)] + [p('Is it a right triangle? yes or no', *one(('yes', 'g3Shape', 'right'), ('no', 'g3Shape', 'isosceles'), ('no', 'g3Shape', 'equilateral')), one(0, 180), how='Look for a square corner.'), [f'Sides {s[0]} cm, {s[1]} cm, {s[2]} cm: what type?', k]]


# ---- graphs, tables
def bar_pic(names, v, st, mx, ask=None): return ('g3Bars', names, v, st, mx) + ((ask,) if ask is not None else ())


def chart_cmp():
    N = ['Mon', 'Tue', 'Wed', 'Thu']
    v = pick(4, range(1, 9))
    i, j = pick(2, range(4))
    if v[i] < v[j]:
        i, j = j, i
    C_ = ['A', 'B', 'C']
    c = pick(3, 1, 1.5, 2, 2.5, 3, 3.5, 4)
    a, b = pick(2, range(3))
    k = one(2, 4)
    how = 'Read each bar. Then subtract.'
    return [p(f'Hours of sun: how many on {N[i]}? □', v[i], *bar_pic(N, v, 2, 8), how='Go to the top of the bar. Go across.'), p(f'{N[i]}: how many more than {N[j]}? □', v[i] - v[j], *bar_pic(N, v, 2, 8), how=how), p(f'{N[i]} and {N[j]}: how many in all? □', v[i] + v[j], *bar_pic(N, v, 2, 8), how='Read each bar. Then add.'),
            p(f'How many points for Team {C_[a]}? □', int(c[a] * k), 'g3Pict', C_, c, k, 'points', how='Read the key first.')]


def charts():
    N, S = ['Art', 'Music', 'PE', 'Math'], ['Swim', 'Run', 'Jump']
    v = pick(4, range(1, 11))
    c = pick(3, 1, 1.5, 2, 2.5, 3, 4, 5)
    k = one(2, 4)
    i, j = pick(2, range(4))
    a, b = pick(2, range(3))
    q = lambda i: p(f'How many children chose {N[i]}? □', v[i], *bar_pic(N, v, 2, 10), how='Go to the top of the bar. Go across.')
    r = lambda a: p(f'How many children chose {S[a]}? □', int(c[a] * k), 'g3Pict', S, c, k, 'children', how='Read the key first.')
    return [r(a), q(i), r(b), q(j)]


def pict10():
    D = ['Mon', 'Tue', 'Wed', 'Thu']
    c = pick(4, 1, 1.5, 2, 2.5, 3, 3.5, 4, 5)
    a, b = pick(2, range(4))
    if c[a] < c[b]:
        a, b = b, a
    g = ('g3Pict', D, c, 10, 'ice creams')
    how = 'Read the key. Count in 10s.'
    m = c.index(max(c))
    return [p(f'How many ice creams on {D[a]}? □', int(c[a] * 10), *g, how=how), p(f'How many ice creams on {D[b]}? □', int(c[b] * 10), *g, how=how), p('Which day has the most?', D[m], *g, how='Look for the longest row.'), p(f'How many more on {D[a]} than {D[b]}? □', int((c[a] - c[b]) * 10), *g, how='Read each row. Then subtract.')]


def draw_bars():
    N = one(['Red', 'Blue', 'Green'], ['Apple', 'Pear', 'Plum'], ['Sun', 'Rain', 'Wind'])
    v = pick(3, range(1, 7))
    w = pick(3, 1, 3, 5, 7, 9, 2, 4, 8)
    if not any(k % 2 for k in w):
        w[0] = 7
    i, j = rng(0, 2), one(*[k for k in range(3) if w[k] % 2])
    s = one(2, 5, 10)
    t = rng(0, 3) * s
    g = rng(6, 12)
    return [p(f'How many for {N[i]}? □', v[i], *bar_pic(N, v, 1, 6, i), how='Go to the top of the bar. Go across.'), [f'A scale in {s}s: {t}, {t + s}, {t + 2 * s}, □', str(t + 3 * s)], p(f'How many for {N[j]}? □', w[j], *bar_pic(N, w, 2, 10, j), how='Halfway from one line to the next is 1.'), [f'The scale goes to {g - one(0, 2, 3)}. Does {g} fit?', None]]


def draw_bars_fix():
    s = draw_bars()
    a, b = map(int, re.findall(r'\d+', s[3][0]))
    s[3][1] = 'yes' if b <= a else 'no'
    return s


def draw_picts():
    k = one(2, 2, 5, 10)
    a, b = pick(2, range(2, 8))
    c, n = one(2, 5, 10), rng(3, 6)
    W = one(('dogs', 'circles'), ('cats', 'circles'), ('apples', 'circles'))
    q = pick(3, 1, 2, 3, 4, 5)
    N = ['Cats', 'Dogs', 'Fish']
    i = rng(0, 2)
    return [[f'1 circle = 2 {W[0]}. {2 * a} {W[0]} = □ circles', str(a)], [f'{n} squares = {n * c} children. 1 square = □ children', str(c)], p(f'How many {N[i].lower()}? □', q[i] * k, 'g3Pict', N, q, k, 'pets', how='Read the key first.'), [f'1 circle = {k} {W[0]}. {k * b} {W[0]} = □ circles', str(b)]]


def scaled():
    N, S = ['Red', 'Blue', 'White'], ['Ali', 'Sara', 'Omar']
    k, j = pick(2, 2, 5, 10)
    a, b = pick(2, range(2, 7))
    q, v = pick(3, 1, 2, 3, 4, 5), pick(3, range(1, 7))
    s = one(5, 10)
    i, m = rng(0, 2), rng(0, 2)
    return [[f'1 circle = {k} books. {k * a} books = □ circles', str(a)], p(f'How many books for {S[i]}? □', q[i] * j, 'g3Pict', S, q, j, 'books', how='Read the key first.'), p(f'How many {N[m].lower()} cars? □', v[m] * s, *bar_pic(N, [t * s for t in v], s, 6 * s, m), how=f'The scale counts in {s}s.'), [f'1 circle = {j} cars. {j * b} cars = □ circles', str(b)]]


def line_graph():
    X_ = ['8', '9', '10', '11', '12']
    v = one([20, 25, 25, 30, 35], [15, 20, 30, 35, 30], [20, 20, 25, 30, 40], [25, 30, 35, 40, 35], [10, 20, 25, 30, 35], [15, 25, 30, 40, 40])
    Y = ['1', '2', '3', '4', '5', '6']
    w = one([2, 3, 5, 8, 10, 12], [1, 2, 4, 6, 9, 10], [2, 4, 6, 7, 8, 11], [3, 4, 5, 8, 9, 12])
    i, j = rng(0, 3), rng(1, 5)
    k = one(*[n for n in range(5) if v.count(v[n]) == 1])
    m = rng(0, 5)
    g, h = ('g3LG', X_, v, 10, 40, "time (o'clock)", 'temperature (°C)'), ('g3LG', Y, w, 2, 12, 'year', 'height (m)')
    how, h2 = 'Go up to the line. Then go across.', 'Go across to the line. Then go down.'
    return [p(f"How hot is it at {X_[i]} o'clock? □ °C", v[i], *g, how=how), p(f'How high is the tree in year {Y[j]}? □ m', w[j], *h, how=how), p(f"At what hour is it {v[k]} °C? □", X_[k], *g, how=h2), p(f'In what year is the tree {w[m]} m? □', Y[m], *h, how=h2)]


def line_draw():
    a, b = pick(2, 1, 10, 100)
    D = {1: [2, 3, 5, 7], 10: [20, 30, 50, 80], 100: [200, 300, 500, 900]}
    E_ = {1: [1, 4, 6, 8], 10: [10, 20, 40, 70], 100: [100, 400, 600, 700]}
    q = lambda k, L: [f'Scale for {", ".join(map(str, L))}: 1s, 10s or 100s?', f'{k}s']
    s, t = pick(2, 2, 5, 10, 20, 100)
    n = rng(1, 4)
    v = one([0, 10, 20, 30, 30, 50, 70], [0, 20, 30, 40, 40, 60, 70], [0, 10, 30, 50, 50, 60, 70], [0, 20, 40, 50, 60, 60, 70])
    i = rng(1, 6)
    return [[f'A scale in {s}s: {n * s}, {n * s + s}, □, {n * s + 3 * s}', str(n * s + 2 * s)], q(a, one(D, E_)[a]), p(f'How far is it at hour {i}? □ km', v[i], 'g3LG', list('0123456'), v, 10, 70, 'hour', 'distance (km)', how='Go up to the point. Then go across.'), q(b, one(D, E_)[b])]


def rule_table():
    def t(kind, k, i):
        f = {'a': lambda v: v + k, 'm': lambda v: v * k, 's': lambda v: v - k}[kind]
        return [['In'] + i, ['Out'] + [f(v) for v in i]], {'a': f'add {k}', 'm': f'multiply by {k}', 's': f'subtract {k}'}[kind]
    def q(kind, k, i):
        T, w = t(kind, k, i)
        T = [T[0], T[1][:]]
        a = T[1][-1]
        T[1][-1] = '?'
        return p('What number is missing? □', a, 'g3Tab', T, 1, how='Find the rule. Check every pair.')
    s = rng(1, 5)
    a, b, c, d = q('a', rng(3, 10), [s, s + 1, s + 2, s + 3]), q('m', one(2, 3, 4, 5, 10), [1, 2, 3, one(4, 5, 6)]), None, q('s', rng(2, 7), [rng(8, 9), 10, 12, one(15, 20)])
    T, w = t(*one(('a', rng(2, 9)), ('m', rng(2, 6))), pick(1, [[1, 2, 3, 4], [2, 3, 4, 5], [2, 4, 5, 6]])[0])
    c = p('Add or multiply by how much?', w, 'g3Tab', T, 1, how='The same rule for every pair.')
    return [a, b, c, d]


# lesson: (today's skill as the class reads it, card, a set, the exit ticket's own problems; '#...' is the start of a picture's numbers)
SPEC = {
    'g3-11-times-table-and-division-facts': ('11 times table', ['xbreak', [11, 4, 10], [11, 6, 10], [11, 3, 10], [11, 8, 10]], table(11), ['9 × 11']),
    'g3-12-times-table-and-division-facts': ('12 times table', ['x21', [12, 6], [12, 4], [12, 7], [12, 3]], table(12), ['12 × 11']),
    'g3-6-times-table-and-division-facts': ('6 times table', ['g3Fam', [6, 4], [6, 3], [6, 7], [6, 8]], table(6, 10), []),
    'g3-7-times-table-and-division-facts': ('7 times table', ['g3Fam', [7, 8], [7, 4], [7, 3], [7, 5]], table(7), ['11 × 7']),
    'g3-9-times-table-and-division-facts': ('9 times table', ['x9', [4], [6], [7], [5]], table(9, 10), []),
    'g3-add-and-subtract-1s-10s-100s-and-1000s': ('Add 1s, 10s, 100s, 1,000s', ['pv', [6347, 2000], [5378, 200], [4263, 30]], places4, []),
    'g3-add-fractions-and-mixed-numbers': ('Add fractions, mixed numbers', ['g3MAdd', [1, 3, 3, 7], [1, 2, 2, 5], [2, 1, 3, 8], [1, 2, 3, 9]], fr_add_mixed, ['1 4/5 + 3/5', '2 3/10 + 6/10']),
    'g3-add-two-4-digit-numbers-more-than-one-exchange': ('Add with 2 exchanges', ['g3Col', [348, 275, '+'], [357, 465, '+'], [248, 376, '+']], column('+', 3, 2), []),
    'g3-add-two-4-digit-numbers-one-exchange': ('Add with 1 exchange', ['g3Col', [125, 346, '+'], [246, 327, '+'], [563, 281, '+']], column('+', 3, 1), []),
    'g3-add-two-or-more-fractions': ('Add fractions', ['faddSame', [2, 4, 7], [2, 3, 9], [3, 2, 6], [4, 3, 10]], fr_add, ['3/8 + 1/8', '3/5 + 4/5']),
    'g3-add-up-to-two-4-digit-numbers-no-exchange': ('Add 4-digit numbers', ['g3Col', [2151, 4312, '+'], [3214, 5122, '+'], [4122, 2605, '+']], column('+', 4, 0), []),
    'g3-area-as-multiplication': ('Area: rows times columns', ['g3ATimes', [3, 5, 'cm'], [4, 6, 'cm'], [3, 7, 'm']], area_rect, ['A rug: 9 m by 8 m', 'A rug: 8 m by 9 m', '#[["111111", "111111", "111111", "111111", "111111"]', '#[["11111", "11111", "11111", "11111", "11111", "11111"]']),
    'g3-build-a-line-plot-from-inch-measurements': ('Read a line plot in inches', ['g3Plot', [['2', '2 1/2', '3', '3 1/2', '4'], [1, 3, 1, 1, 0], 1], [['1', '1 1/2', '2', '2 1/2', '3'], [2, 1, 4, 0, 1], 2]], line_plot, []),
    'g3-calculate-the-perimeter-of-rectilinear-shapes': ('Find the perimeter', ['g3Peri', [8, 5, 'cm'], [9, 6, 'm'], [6, 4, 'cm']], lambda: [rect(*wh()), rect(*wh(), u='m'), miss_l(2), per_l(small_l())], ['#[7, 5, "7', '#[11, 8, 7, 2']),
    'g3-calculate-with-money-us-dollars-cents': ('Add and subtract money', ['g3MoneyAdd', [3, 19, 1, 54], [2, 41, 3, 25], [4, 23, 2, 34]], money_calc, []),
    'g3-checking-strategies': ('Check with the opposite', ['g3Inv', [271, 516], [342, 236], [413, 265]], checks, ['3,215', '1,195']),
    'g3-compare-amounts-of-money': ('Compare money', ['g3MoneyCmp', [37, 40, 4], [13, 40, 4], [24, 17, 41]], money_cmp, ['QR 40 and 7 dh', 'QR 7 and 20 dh', 'QR 2 and 70 dh', 'QR 20 and 7 dh']),
    'g3-compare-and-order-angles': ('Compare angles', ['g3Angles', [45, 110], [60, 120]], ang_cmp, []),
    'g3-compare-and-order-mixed-numbers': ('Compare mixed numbers', ['g3MCmp', [2, 1, 1, 2, 3], [3, 1, 2, 3, 4], [1, 4, 2, 1, 5]], fr_mixcmp, ['2 3/5 □', '4 1/2 □', '1 3/4, 2 1/4, 1 1/4']),
    'g3-compare-and-order-non-unit-fractions': ('Compare fractions', ['g3FF', [5, 2, 7, 5, 8, 7], [3, 7, 10, 4, 5, 6], [1, 5, 9, 2, 3, 5]], fr_nonunit, ['5/6 □ 2/6', '3/7 > 3/7', '3/7 = 3/7']),
    'g3-compare-areas': ('Compare areas', ['g3ACmp', [['1111', '111.'], ['111', '111']], [['11111', '1....'], ['1111', '1111']], [['111', '111', '111'], ['1111', '1111']]], area_cmp, []),
    'g3-compare-decimals': ('Compare decimals', ['cmp', [2.35, 1.62], [4.56, 4.52], [3.16, 2.76]], dec_cmp, ['0.43 □', '7.04 □', '0.40 =', '0.4 = 0.40']),
    'g3-compare-numbers-to-10000': ('Compare to 10,000', ['cmp', [2500, 3400], [4751, 4758], [5718, 5518]], cmp_nums, ['3,867', '7,050']),
    'g3-comparison-sum-and-difference': ('Read graphs: more, in all', ['g3BarRead', [['Mon', 'Tue', 'Wed', 'Thu'], [7, 4, 5, 3], 2, 8, 0, 3], [['Mon', 'Tue', 'Wed', 'Thu'], [2, 8, 6, 5], 2, 8, 1, 3]], chart_cmp, []),
    'g3-complete-a-symmetric-figure': ('Finish a mirror pattern', ['g3Mirror', [['011', '001', '111']], [['110', '011', '001']]], mirror, []),
    'g3-convert-between-analogue-and-digital-times': ('Write the digital time', ['clock', [6, 10], [7, 55]], times_ap, ['#5']),
    'g3-convert-between-pounds-and-pence': ('Riyals to dirhams', ['g3Rd', [2, 15], [3, 65], [4, 32]], money_change, ['745 dh', '458 dh', 'QR 7 and 45 dh']),
    'g3-convert-from-the-24-hour-clock': ('24-hour to 12-hour time', ['g3From24', [18, 10], [21, 15], [16, 45]], from24, ['22:35', '00:20']),
    'g3-convert-improper-fractions-to-mixed-numbers': ('Make a mixed number', ['mixed', [3, 2, 5], [2, 2, 5], [2, 1, 6]], fr_mixed_fix, ['11/4', '24/6']),
    'g3-convert-mixed-numbers-to-improper-fractions': ('Mixed number to fraction', ['g3Imp', [1, 2, 3], [3, 4, 5], [2, 3, 6]], fr_to_improper, ['2 3/5']),
    'g3-convert-to-the-24-hour-clock': ('12-hour to 24-hour time', ['g3To24', [8, 45], [3, 15], [7, 20]], to24, ['5:50 p.m.', '6:10 a.m.']),
    'g3-correspondence-problems': ('How many combinations?', ['g3Combo', [3, 2], [3, 3], [2, 4]], correspond, []),
    'g3-count-beyond-1': ('Count past 1 in fractions', ['g3Past', [4], [5], [3]], fr_past1, ['1 1/8, 1 2/8, 1 3/8', '7/8, 1, 1 1/8']),
    'g3-count-squares': ('Count squares: area', ['areaRows', [2, 6], [3, 5], [4, 5]], area_count, ['3 rows of 4']),
    'g3-describe-position-using-coordinates': ('Read coordinates', ['g3Coord', [4, 1], [2, 3], [1, 6]], coords, ['#[[[5, 3]', '(2, 4)']),
    'g3-describe-translation-on-a-grid': ('How far did it move?', ['g3Move', [1, 1, 4, 2], [2, 2, 3, 3], [1, 3, 5, 2]], slide(0), []),
    'g3-distributive-and-additive-area': ('Split an area, then add', ['g3ASplit', [4, 4, 3], [3, 5, 3], [6, 5, 4]], area_split, ['#[["1111122', '#[6, 5, 6']),
    'g3-divide-a-1-or-2-digit-number-by-100': ('Divide by 100', ['shift', [32, 2, 0], [48, 2, 0], [67, 2, 0]], d_fix(d_by(2, 2)), ['□ ÷ 100 = 0.5', '50 ÷ 100']),
    'g3-divide-a-1-digit-number-by-10': ('Divide by 10', ['shift', [3, 1, 0], [7, 1, 0], [5, 1, 0], [2, 1, 0], [8, 1, 0]], d_by(1, 1), ['6 ones']),
    'g3-divide-a-2-digit-number-by-10': ('Divide by 10', ['shift', [32, 1, 0], [35, 1, 0], [56, 1, 0]], d_by(2, 1), []),
    'g3-divide-a-2-digit-number-by-a-1-digit-number-1': ('Break apart to divide', ['div1', [3, 10, 7], [4, 20, 4], [3, 10, 9]], div2by1, []),
    'g3-divide-a-2-digit-number-by-a-1-digit-number-2': ('Divide with a remainder', ['g3Rem', [16, 5], [23, 4], [17, 3]], rem, []),
    'g3-divide-a-3-digit-number-by-a-1-digit-number': ('Break apart to divide', ['g3Div3', [[800, 40, 4], 4], [[600, 30, 9], 3], [[300, 150, 6], 3]], div3by1, []),
    'g3-divide-a-number-by-1-and-itself': ('Divide by 1 and by itself', ['g3One', [6], [5], [4]], by_one_itself, ['5 ÷ 1']),
    'g3-divide-by-10': ('Divide by 10', ['shift', [350, 1, 0], [240, 1, 0], [170, 1, 0]], div10, []),
    'g3-divide-by-100': ('Divide by 100', ['shift', [2100, 2, 0], [1600, 2, 0], [3400, 2, 0]], fix100(div100), []),
    'g3-draw-2-d-shapes-on-a-grid': ('Join points. Name the shape.', ['g3Corner', []], corner, ['#[[[1, 1], [3, 4], [6, 1]]']),
    'g3-draw-line-graphs': ('Choose the scale', ['g3Scale', [10, 7], [2, 6]], line_draw, ['10, 30, 50, 60']),
    'g3-efficient-multiplication': ('Quick ways to multiply', ['g3Half10', [18], [14], [16]], efficient_times, []),
    'g3-efficient-subtraction': ('Quick ways to subtract', ['g3Up', [704, 696, 700], [502, 495, 500], [603, 597, 600]], quick_sub, ['3,724', '3,723']),
    'g3-equivalent-fraction-families': ('Equal fraction families', ['equiv', [3, 5, 2], [1, 4, 3], [2, 4, 2]], fr_equiv(0), ['2/3 = 6/9', '4/6 =']),
    'g3-equivalent-fractions-on-a-number-line': ('Equal fractions on a line', ['g3ELine', [2, 3, 6], [1, 2, 8], [3, 5, 10]], fr_equiv_line, ['1/3 = 4/12']),
    'g3-equivalent-lengths-kilometres-and-metres': ('Kilometers and meters', ['unit', [3, 'km', 'm', 1000], [5, 'km', 'm', 1000], [4, 'km', 'm', 1000], [2, 'km', 'm', 1000]], km_m, ['7 km', '9,000 m', '6,450 m']),
    'g3-estimate-answers': ('Estimate the answer', ['g3Est', [385, 567, '+', 100], [437, 266, '+', 100], [5867, 2134, '−', 1000]], estimate, []),
    'g3-estimate-on-a-number-line-to-10000': ('Find halfway to 10,000', ['g3Mid', [0, 2000], [0, 8000], [3000, 4000]], guess_line, ['#[2, [[0, "0"], [1, "?"], [2, "10,000"]]']),
    'g3-estimate-with-money-us-dollars-cents': ('Round money', ['g3MoneyRound', [6, 55], [8, 49], [4, 85]], money_about, ['QR 7 and 80 dh', 'QR 4 and 85 dh', 'QR 2 and 70 dh']),
    'g3-factor-pairs': ('Factor pairs', ['g3Pair', [18, [1, 2, 3]], [28, [1, 2, 4]], [24, [1, 2, 3, 4]], [10, [1, 2]]], factor_pairs, ['Factors of 20', '32']),
    'g3-find-1-10-100-1000-more-or-less': ('1, 10, 100, 1,000 more, less', ['pv', [3615, 100, 1], [3615, 1000, 1], [4263, 10, 1]], ten_more_less, ['3,904', '3,942']),
    'g3-find-missing-lengths-in-rectilinear-shapes': ('Find the missing side', ['g3PMiss', [8, 6, 4, 3], [10, 7, 6, 3], [9, 7, 5, 2]], lambda: [miss_l(4), miss_l(2), miss_l(5), miss_l(3)], ['#[6, 5, 4, 2']),
    'g3-find-the-rule-in-an-input-output-table': ('Find the rule', ['g3Rule', [2, 4, 0], [1, 5, 1], [2, 3, 1]], rule_table, ['add 7']),
    'g3-flexible-partitioning-of-numbers-to-10000': ('Break apart in new ways', ['g3Exch', [2239], [2315], [3427]], flex_fix, ['2,339', '50 hundreds']),
    'g3-flexibly-partition-decimals': ('Break apart decimals', ['g3Flex', [73, 6], [73, 5], [35, 2]], dec_flex, ['0.62', '0.91']),
    'g3-fractions-on-a-number-line': ('Fractions on a number line', ['g3FLine', [3, 4], [2, 5], [4, 6]], fr_line, ['#[7']),
    'g3-halves-and-quarters-as-decimals': ('Halves, fourths as decimals', ['g3Quarters', []], quarters, ['0.25 = 1/4']),
    'g3-hours-minutes-and-seconds': ('Hours, minutes, seconds', ['unit', [3, 'minutes', 'seconds', 60], [2, 'hours', 'minutes', 60], [5, 'minutes', 'seconds', 60], [6, 'minutes', 'seconds', 60]], hms, ['4 minutes', '360 seconds']),
    'g3-hundredths-as-decimals': ('Hundredths as decimals', ['dec', [13, 100], [36, 100], [24, 100]], hundredths_dec, ['0.82', '0.36']),
    'g3-hundredths-as-fractions': ('Hundredths as fractions', ['t2h', [3], [6], [4], [2], [7]], hundredths_fr, ['#[7]']),
    'g3-hundredths-on-a-place-value-chart': ('Read hundredths on a chart', ['g3ReadD', [[3, 2, 5], ['Ones', 'Tenths', 'Hundredths']], [[2, 4, 3], ['Ones', 'Tenths', 'Hundredths']]], hundredths_pv, ['3.08', '7 tenths 4']),
    'g3-identify-angles': ('Acute, right or obtuse?', ['g3Kinds', []], ang_kind, []),
    'g3-informal-written-methods-for-multiplication': ('Break apart to multiply', ['x21', [24, 3], [42, 3], [23, 4]], informal, []),
    'g3-interpret-charts': ('Read charts and graphs', ['g3PictRead', [['Mon', 'Tue', 'Wed'], [2, 2.5, 4], 4, 1, 'shirts'], [['A', 'B', 'C'], [3, 1, 5], 2, 0, 'children']], charts, []),
    'g3-interpret-line-graphs': ('Read a line graph', ['g3LineRead', [['8', '9', '10', '11', '12'], [20, 20, 25, 30, 35], 10, 40, "time (o'clock)", 'temperature (°C)', 2, '°C'], [['0', '1', '2', '3', '4', '5'], [0, 2, 4, 6, 8, 10], 2, 12, 'day', 'height (cm)', 3, 'cm']], line_graph, []),
    'g3-lines-of-symmetry': ('Lines of symmetry', ['g3Lines', []], symmetry, []),
    'g3-make-a-whole-with-hundredths': ('Make 1 with hundredths', ['g3Rest', [91, 100], [85, 100], [64, 100]], whole(100), ['0.34', '34']),
    'g3-make-a-whole-with-tenths': ('Make 1 with tenths', ['g3Rest', [7, 10], [6, 10], [8, 10], [3, 10], [2, 10]], whole(10), ['0.1 + 0.9', '1/10 +']),
    'g3-make-shapes': ('Make a shape with an area', ['g3AMore', [4, 9], [6, 11], [5, 7]], area_more, []),
    'g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l': ('Read grams and milliliters', ['g3Dials', [1000, 200, 100, 700, 'g'], [1000, 200, 100, 300, 'g']], g_kg_ml, []),
    'g3-measure-in-kilometres-and-metres': ('Kilometers and meters', ['g3Km', [6, 200], [7, 350], [2, 50]], km_cmp, ['5 km 600 m', '1 km']),
    'g3-measure-to-the-half-and-quarter-inch': ('Measure in inches', ['g3Inch', [4, 3, 1, 2], [3, 2, 1, 4]], inches, ['#[6, 0, 5.5', '#[2, 0, 1.75']),
    'g3-multiples-of-3': ('Count in 3s', ['next', [9, 3], [6, 3], [15, 3], [12, 3]], multiples3, ['Is 27']),
    'g3-multiply-a-2-digit-number-by-a-1-digit-number': ('Multiply a 2-digit number', ['x21', [32, 4], [24, 4], [28, 6]], by_digit(23, 79, (3, 4, 5, 6), lambda: one((21, 4), (32, 3), (23, 3), (42, 2), (31, 3), (43, 2), (22, 4), (12, 4))), []),
    'g3-multiply-a-3-digit-number-by-a-1-digit-number': ('Multiply a 3-digit number', ['g3Mul3', [243, 4], [251, 3], [216, 4]], by_digit(114, 268, (3, 4, 5), small3), []),
    'g3-multiply-and-divide-by-6': ('Multiply and divide by 6', ['xdbl', [9, 6], [4, 6], [7, 6], [5, 6]], halves_of(6), []),
    'g3-multiply-and-divide-by-7': ('Multiply and divide by 7', ['xbreak', [7, 3, 5], [7, 4, 5], [7, 6, 5], [7, 8, 5]], table(7, 10), []),
    'g3-multiply-and-divide-by-9': ('Multiply and divide by 9', ['x9', [4], [6], [7], [3]], table(9, 10), []),
    'g3-multiply-by-1-and-0': ('Multiply by 1 and by 0', ['g3Zero', [4, 3], [5, 3], [3, 5], [6, 2]], one_zero, []),
    'g3-multiply-by-10': ('Multiply by 10', ['x10', [5], [7], [4], [6]], times10, []),
    'g3-multiply-by-100': ('Multiply by 100', ['shift', [14, 2, 1], [29, 2, 1], [36, 2, 1]], times100, ['60 × 100']),
    'g3-multiply-three-numbers': ('Multiply 3 numbers', ['g3Three', [2, 9, 5], [2, 4, 5], [2, 3, 5], [2, 7, 5]], three_numbers, ['4 × 7 × 5']),
    'g3-number-line-to-1000': ('Number line to 1,000', ['g3Line', [0, 1000, 10, 3], [300, 400, 10, 4], [0, 500, 10, 7]], line1000, ['#[10, [[0, "0"], [10, "1,000"]], 8', '800 to 900']),
    'g3-number-line-to-10000': ('Number line to 10,000', ['g3Line', [3000, 4000, 5, 3], [0, 10000, 10, 6], [8000, 9000, 5, 2]], line10000, ['2,000 to 3,000', '#[10, [[0, "0"], [10, "10,000"]], 3]']),
    'g3-number-lines-with-mixed-numbers': ('Mixed numbers on a line', ['g3MLine', [3, 1, 4], [2, 3, 5], [5, 2, 3]], fr_mixed_line, ['#[6, [[0, "2"]']),
    'g3-order-decimals': ('Order decimals', ['order', [[1.68, 1.35, 1.32]], [[4.6, 4.46, 6.4]], [[2.41, 1.42, 1.24]]], dec_order, []),
    'g3-order-numbers-to-10000': ('Order to 10,000', ['order', [[3105, 2400, 3150]], [[2600, 2540, 2595]], [[1750, 2304, 1780]]], order_nums, []),
    'g3-partition-a-mixed-number': ('Break apart a mixed number', ['g3MPart', [2, 3, 5], [3, 1, 4], [4, 2, 5]], fr_mix_parts, ['4 2/3']),
    'g3-partition-decimals': ('Break apart decimals', ['expand', [7.26], [8.75], [2.35]], dec_parts, ['3.45']),
    'g3-partition-numbers-to-1000': ('Break apart to 1,000', ['g3Exp', [259], [182], [609]], expand3, ['486', '405', '250']),
    'g3-partition-numbers-to-10000': ('Break apart to 10,000', ['g3Exp', [3472], [6238], [6038]], expand4, ['8,294']),
    'g3-partition-shapes-into-equal-areas': ('Split into equal parts', ['g3Equal', [4], [6], [3], [2]], equal_areas, ['#[[1, 1, 1]]']),
    'g3-patterns-on-the-multiplication-table': ('Patterns in times tables', ['g3Pattern', [5], [3], [2]], times_col, ['8 × 5', '#[[["\\u00d7", 2, 3']),
    'g3-perimeter-of-a-rectangle': ('Perimeter of a rectangle', ['g3Peri', [8, 4, 'cm'], [9, 2, 'cm'], [5, 4, 'cm']], per_rect_fix, ['#[7, 4']),
    'g3-perimeter-of-polygons': ('Perimeter: add every side', ['g3PShape', ['trap', [3, 10, 6]], ['house', [8, 4, 6]], ['tri', [7, 7, 5]]], per_poly, ['perimeter 26 cm']),
    'g3-perimeter-of-rectilinear-shapes': ('Perimeter with 6 sides', ['g3PSix', [6, 5, 3, 2], [7, 5, 4, 2], [8, 6, 3, 3]], lambda: [per_l(small_l()), miss_l(one(2, 4)), miss_l(one(3, 5)), per_l()], []),
    'g3-perimeter-of-regular-polygons': ('Perimeter of regular shapes', ['g3PReg', [3, 5, 'triangle'], [6, 4, 'hexagon'], [8, 3, 'octagon']], per_reg, ['octagon, side 4', 'hexagon, perimeter 30']),
    'g3-perimeter-on-a-grid': ('Perimeter on a grid', ['g3PGrid', [4, 2], [5, 2], [4, 3]], per_grid, ['#[["1111111", "1111111"]]']),
    'g3-plot-coordinates': ('Across, then up', ['g3Coord', [3, 6], [5, 3], [1, 4]], plot, ['(5, 2)', '(0, 3)']),
    'g3-polygons': ('Name the polygon', ['g3Poly', []], polygons, ['#[5, "5 cm']),
    'g3-pounds-tens-ones-and-pence-us-dollars-cents': ('Count riyals and dirhams', ['g3MoneyCount', [5, 36], [13, 5], [7, 41]], money_count, ['QR 3 and 20 dh', 'QR 4 and 5 dh']),
    'g3-properties-of-multiplication-commutative-identity-and-distributive': ('Turn it, split it, × 1', ['g3Commute', [6, 3, 4], [8, 4, 5], [6, 4, 5], [7, 3, 5]], properties, []),
    'g3-quadrilaterals': ('Shapes with 4 sides', ['g3Quads', []], quads, []),
    'g3-related-facts-multiplication-and-division': ('Use a fact you know', ['use', [5, 10, 3], [6, 10, 4], [3, 10, 7], [9, 10, 4]], related, ['8 × 60']),
    'g3-represent-numbers-to-1000': ('Read a number to 1,000', ['g3Read', [[3, 6, 4], ['H', 'T', 'O']], [[2, 0, 4], ['H', 'T', 'O']], [[4, 2, 5], ['H', 'T', 'O']]], read3, ['306']),
    'g3-represent-numbers-to-10000': ('Read a number to 10,000', ['g3Read', [[3, 2, 3, 5], ['Th', 'H', 'T', 'O']], [[4, 0, 8, 3], ['Th', 'H', 'T', 'O']]], read4, ['4,672', '3,042']),
    'g3-roman-numerals': ('Roman numerals to 100', ['g3Rom', [76], [46], [59]], roman_fix, ['LXIV', 'XCIX', 'XCVII']),
    'g3-round-to-the-nearest-1000': ('Round to the nearest 1,000', ['round', [2400, 1000], [7800, 1000], [5768, 1000]], round_1000, ['Round 5,300', 'Round 2,904']),
    'g3-round-to-the-nearest-10': ('Round to the nearest 10', ['round', [73, 10], [86, 10], [78, 10], [153, 10]], rounding(10, 21, 498), ['Round 34', 'Round 145']),
    'g3-round-to-the-nearest-10-100-or-1000': ('Round to 10, 100, 1,000', ['round', [2478, 100], [5836, 10], [2478, 1000]], round_all, ['Round 7,126']),
    'g3-round-to-the-nearest-100': ('Round to the nearest 100', ['round', [130, 100], [270, 100], [384, 100]], rounding(100, 31, 948), ['Round 713', 'Round 44', 'Round 250']),
    'g3-round-to-the-nearest-whole-number': ('Round to a whole number', ['round', [6.7, 1, 'whole number'], [3.2, 1, 'whole number'], [8.2, 1, 'whole number'], [4.3, 1, 'whole number']], round_whole, ['Round 4.2', 'Round 13.7', 'Round 3.5']),
    'g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models': ('Use a bar: add or subtract', ['g3Bar', [450, 280], [520, 185], [800, 345]], bars3, []),
    'g3-solve-problems-with-money-us-dollars-cents': ('Solve money problems', ['g3MoneyUp', [6, 75, 10], [3, 25, 5], [2, 45, 10]], money_solve, ['QR 2 and 50 dh each']),
    'g3-subtract-from-mixed-numbers': ('Subtract from mixed numbers', ['g3MSub', [1, 9, 3, 10], [1, 5, 3, 7], [2, 4, 1, 5]], fr_sub_mixed, ['4 5/6']),
    'g3-subtract-from-whole-amounts': ('Subtract from wholes', ['g3WSub', [2, 3, 5], [1, 3, 10], [2, 1, 4]], fr_from_whole, ['2 − 5/8']),
    'g3-subtract-two-4-digit-numbers-more-than-one-exchange': ('Subtract with 2 exchanges', ['g3Col', [435, 268, '−'], [461, 278, '−'], [413, 234, '−']], column('−', 3, 2), []),
    'g3-subtract-two-4-digit-numbers-no-exchange': ('Subtract 4-digit numbers', ['g3Col', [7438, 5206, '−'], [2154, 1021, '−'], [6859, 2437, '−']], column('−', 4, 0), []),
    'g3-subtract-two-4-digit-numbers-one-exchange': ('Subtract with 1 exchange', ['g3Col', [829, 145, '−'], [472, 238, '−'], [583, 264, '−']], column('−', 3, 1), []),
    'g3-subtract-two-fractions': ('Subtract fractions', ['g3FSub', [7, 3, 8], [4, 2, 5], [9, 3, 10]], fr_sub, ['11/6', '7/9 −']),
    'g3-tenths-as-decimals': ('Tenths as decimals', ['dec', [8, 10], [3, 10], [6, 10], [4, 10], [2, 10]], tenths_dec, ['0.7']),
    'g3-tenths-as-fractions': ('Tenths as fractions', ['shaded', [4, 10], [3, 10]], tenths_fr, ['#[10, 7']),
    'g3-tenths-on-a-number-line': ('Tenths on a number line', ['g3Line', [4, 5, 10, 3], [0, 1, 10, 6], [2, 3, 10, 7]], tenths_line, ['1.2, 1.3', '1.3, 1.4', '1.4, 1.5']),
    'g3-tenths-on-a-place-value-chart': ('Ones and tenths', ['g3ReadD', [[4, 2], ['Ones', 'Tenths']], [[3, 7], ['Ones', 'Tenths']]], tenths_pv, ['#[["Ones", "Tenths"], [3, 5]', '0.9, 1']),
    'g3-the-3-6-and-9-times-tables': ('3, 6 and 9 times tables', ['xdbl', [4, 6], [5, 6], [8, 6], [7, 6]], three_six_nine, []),
    'g3-thousands': ('Count in 1,000s', ['next', [7000, -1000], [1000, 1000], [2000, 1000], [6000, -1000]], thousands, ['70 hundreds', '8,000, 7,000, 6,000']),
    'g3-translate-on-a-grid': ('Move points on a grid', ['g3Move', [2, 1, 2, 3], [1, 2, 5, 3], [3, 1, 3, 4]], slide(1), ['(2, 5) moves 4', '#[[[1, 1, "A"], [4, 3']),
    'g3-triangles': ('Name the triangle', ['g3Tris', []], tris, ['Sides 6 cm, 6 cm, 4 cm']),
    'g3-two-step-word-problems-with-the-four-operations': ('Two-step problems', ['g3Story', [3, 5, 2], [4, 6, 5], [4, 5, 3]], two_step, ['3 bags of 7', '2 books at QR 7']),
    'g3-understand-angles-as-turns': ('Name the turn', ['g3Turns', []], turns, ['#[1, 0, 0']),
    'g3-understand-improper-fractions': ('Fractions greater than 1', ['g3Wholes', [3, 4], [2, 3], [4, 3], [2, 6]], fr_improper, ['3 wholes = 12/4']),
    'g3-understand-the-numerators-of-non-unit-fractions': ('Name the shaded fraction', ['shaded', [3, 4], [2, 5], [2, 3]], fr_name(1), ['5/6 is', '7 equal parts', '6 equal parts, 5', '#[6, 5', '#[7, 5']),
    'g3-understand-the-whole': ('Make 1 whole', ['g3Whole', [3, 5], [3, 7], [5, 9]], fr_whole, []),
    'g3-use-factor-pairs': ('Use factor pairs', ['g3FP', [7, 3, 2], [4, 3, 2], [5, 4, 2], [6, 2, 2]], use_pairs, []),
    'g3-what-is-area': ('What is area?', ['g3Area', [['1111', '111.']], [['1111', '1111', '1...']], [['11111', '11111']]], area_what, []),
    'g3-write-money-using-decimals': ('Money as a decimal', ['g3MoneyDec', [3, 45], [2, 5], [8, 60]], money_dec, ['QR 6 and 30 dh', 'QR 9 and 4 dh']),
    'g3-years-months-weeks-and-days': ('Weeks, months and years', ['unit', [3, 'weeks', 'days', 7], [4, 'weeks', 'days', 7], [5, 'weeks', 'days', 7], [2, 'years', 'months', 12]], ymwd, ['6 weeks', '60 months']),
    'g3-one-step-multiplication-and-division-word-problems': ('Multiply or divide?', ['g3Word', [4, 5], [3, 6], [5, 4]], one_step, []),
    'g3-draw-scaled-picture-and-bar-graphs': ('Graphs with a scale', ['g3PictDraw', [8, 2], [15, 5], [30, 10]], scaled, ['1 circle = 5 books. 20 books', '#[["Red", "Blue", "White"], [30']),
    # borrowed from Grades 1 and 2
    'g2-multiplication-equal-groups': ('Equal groups', ['g3Groups', [3, 5], [4, 5], [5, 2]], groups_times, ['4 equal groups of 3', '#[4, 3]']),
    'g1-introduce-the-multiplication-symbol': ('Write × for equal groups', ['g3Groups', [4, 3], [3, 6], [2, 3], [5, 4]], symbol, ['4 + 4 + 4']),
    'g1-make-equal-groups-grouping': ('How many groups?', ['g3Rings3', [15, 3], [20, 5], [10, 2]], grouping((2, 3, 5, 10)), []),
    'g1-make-equal-groups-sharing': ('Share equally', ['g3Share', [15, 3], [20, 4], [12, 3], [12, 4]], sharing, ['Share 18 between 3', '18 dates, 3']),
    'g2-sharing-and-grouping': ('Share or make groups', ['g3Rings3', [15, 5], [14, 2], [12, 3]], share_group, ['#[5, 4]', 'Share 15 between 3']),
    'g2-link-multiplication-and-division': ('Link × and ÷', ['g3Fam', [3, 4], [2, 6], [3, 5], [5, 4]], link, ['120 ÷ 4']),
    'g1-the-5-and-10-times-tables': ('5 and 10 times tables', ['x5', [6], [8], [4], [3]], fives_tens, []),
    'g1-divide-by-5': ('Divide by 5', ['g3Jump', [30, 5], [15, 5], [20, 5], [25, 5]], divide(5), []),
    'g1-divide-by-10': ('Divide by 10', ['g3Jump', [40, 10], [30, 10], [60, 10], [70, 10]], divide(10), []),
    'g2-the-8-times-table': ('8 times table', ['g3Fam', [3, 8], [5, 8], [4, 8], [7, 8]], table(8, 10), []),
    'g2-the-2-4-and-8-times-tables': ('2, 4 and 8 times tables', ['g3Dbl', [3], [7], [4], [2]], double_three, []),
    'g2-the-4-times-table': ('4 times table', ['xdbl', [6, 4], [3, 4], [5, 4], [8, 4]], by4, []),
    'g2-divide-by-4': ('Divide by 4', ['div', [24, 4], [20, 4], [16, 4], [32, 4]], div4, []),
    'g2-divide-by-8': ('Divide by 8', ['div', [32, 8], [24, 8], [16, 8], [56, 8], [64, 8], [72, 8]], divide(8), ['5 × 8']),
    'g2-the-3-times-table': ('3 times table', ['g3Fam', [4, 3], [5, 3], [7, 3], [8, 3]], table(3), []),
    'g2-divide-by-3': ('Divide by 3', ['g3Jump', [24, 3], [15, 3], [21, 3], [18, 3], [27, 3]], divide(3), []),
    'g2-understand-the-denominators-of-unit-fractions': ('The bottom number', ['g3Denom', [3], [4], [5], [6]], fr_denom, ['#[4, 1']),
    'g2-understand-the-numerators-of-non-unit-fractions': ('Name the shaded fraction', ['shaded', [2, 3], [3, 4], [2, 5]], fr_name(1), ['5/6 is', '7 equal parts', '6 equal parts, 5', '#[6, 5', '#[7, 5']),
    'g2-fractions-on-a-number-line': ('Fractions on a number line', ['g3FLine', [3, 4], [2, 5], [2, 3]], fr_line2, ['For 5 equal parts']),
    'g2-compare-and-order-unit-fractions': ('Compare unit fractions', ['g3Unit', [6, 5], [4, 3], [2, 5]], fr_unit, ['1/7 □ 1/8', '1/10 □ 1/8', '1/7 > 1/8', '1/10 < 1/8']),
    'g2-compare-and-order-non-unit-fractions': ('Compare fractions', ['g3FF', [4, 2, 7, 3, 8, 5], [5, 7, 9, 2, 3, 5], [3, 1, 6, 4, 5, 7]], fr_nonunit, ['6/8 >', '4/9 =']),
    'g2-equivalent-fractions-as-bar-models': ('Equal fractions', ['equiv', [1, 2, 2], [1, 3, 3], [2, 3, 2], [3, 4, 2]], fr_equiv(1), ['1/4 = 2/8', '#[[[1, 4], [0, 8]']),
    'g2-what-is-perimeter': ('Go around: perimeter', ['g3Closed', [2], [3], [5], [6]], per_what_fix, ['#[4, 4, "4']),
    'g2-use-scales': ('Read a scale', ['g3Line', [0, 100, 10, 6], [0, 200, 5, 3], [0, 100, 4, 3]], scales, ['#[5, [[0, "0"], [5, "100"]]']),
    'g2-measure-mass-in-kilograms-and-grams': ('Read kilograms and grams', ['g3KgG', [2, 100], [1, 500], [1, 300]], mass_kg_g, ['1 kg 600 g']),
    'g2-measure-capacity-and-volume-in-litres-and-millilitres': ('Read liters and milliliters', ['g3Jugs', [1000, 500, 100, 300], [1000, 500, 100, 800]], vol_fix, ['#[1000, 500, 100, 700']),
    'g2-add-and-subtract-mass': ('Add and subtract mass', ['sameUnit', [450, 300, 'g'], [250, 300, 'g'], [350, 200, 'g']], mass_add, ['700 g − 300 g', '2 kg 300 g + 1 kg 500 g', '1 kg 500 g + 2 kg 300 g']),
    'g1-four-operations-with-volume-and-capacity': ('Add, subtract milliliters', ['sameUnit', [40, 25, 'mL'], [60, 30, 'mL'], [30, 45, 'mL']], vol_ops_fix, ['50 mL + 35', '50 mL − 35', '4 bottles of 2 L']),
    'g2-tell-the-time-to-the-minute': ('Time to the minute', ['g3Min', [4, 23], [1, 7], [9, 52]], to_minute, ['#[6, 18']),
    'g2-hours-and-minutes-use-start-and-end-times': ('How long is it?', ['g3Dur', [2, 45, 30], [2, 35, 35], [9, 45, 30]], durations, ['From 3:00', 'From 3:10']),
    'g2-solve-problems-with-time': ('Find the end time', ['g3End', [4, 40, 30], [3, 45, 50], [5, 35, 40]], time_problems, ['Start 9:45', 'Start 1:30']),
    'g2-draw-bar-charts': ('Bars and scales', ['g3BarRead', [['Red', 'Blue', 'Green'], [4, 2, 3], 1, 6, 2, 1], [['Bus', 'Car', 'Bike'], [6, 8, 2], 2, 10, 1, 2]], draw_bars_fix, ['#[["Apple", "Pear"']),
    'g2-draw-pictograms': ('Use the key', ['g3PictDraw', [8, 2], [6, 2], [40, 10]], draw_picts, ['4 cats', '10 dogs', '5 squares = 50']),
    'g2-interpret-pictograms': ('Read a picture graph', ['g3PictRead', [['Mon', 'Tue', 'Wed', 'Thu'], [3, 2, 4, 1.5], 10, 3, 'ice creams'], [['Mon', 'Tue', 'Wed', 'Thu'], [2, 5, 3, 2.5], 10, 2, 'ice creams']], pict10, []),
}


def fitted(q):
    """g3Fit draws the picture smaller, or with room at its sides, when it would come up to the round's number: it needs the size of the words beside it"""
    if len(q) < 3 or q[2]['g']['k'] != 'pic':
        return q
    t, _, r = q[0].partition('?')
    r = r.strip()
    box = lambda a: .3 + sum(.2 if c == ',' else .85 for c in a)
    n = .3 + max(map(box, q[1].split('/'))) if re.fullmatch(r'\d+/\d+', q[1]) else box(q[1])
    w = (.35 + (n if '□' in r else 0) + sum(.28 if c == ' ' else .9 if c in 'mw' else .57 for c in r.replace('□', ''))) if r else 0
    g = q[2]['g']
    return [q[0], q[1], {'g': {**g, 'n': 'g3Fit', 'v': [round(.185 * len(t) + .1, 2), round(w, 2), 2.5 if '□' in r and '/' in q[1] else 1.3 if r else 0, g['n'], *g['v']]}}]


def fit_all(make):
    return lambda: [fitted(q) for q in make()]


SPEC = {k: (n, c, fit_all(guard(k, m, e)), [q for q in e if q[0] != '#']) for k, (n, c, m, e) in SPEC.items()}

SKIP = {}
