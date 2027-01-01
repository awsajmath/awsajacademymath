"""Grade 1: today's skill first (see README.md)."""
import re

from kit import R, add, bond, one, rng, sub


def across(lo, hi):
    """a 1-digit number added to a 2-digit number, past the next ten"""
    while True:
        a, b = rng(lo, hi), rng(3, 9)
        if a % 10 and a % 10 + b > 10:
            return a, b


def bonds10():
    a = R.sample([1, 2, 4, 5, 7, 8, 9], 4)
    return [bond(a[0], 10), bond(a[1], 10), bond(a[2], 10, 1), bond(a[3], 10, 2)]


def bonds100():
    a = R.sample([10, 20, 30, 50, 60, 70, 80, 90], 4)
    return [bond(a[0], 100), bond(a[1], 100), bond(a[2], 100, 1), bond(a[3], 100, 2)]


def make10():
    a, c, d = one([9, 8, 7], [8, 9, 7], [9, 7, 8], [8, 7, 9])
    return [add(a, 10 - a), add(a, rng(12 - a, 9)), add(c, rng(12 - c, 9)), add(d, rng(12 - d, 9))]


def next10():
    t = R.sample(range(2, 10), 3)
    o = R.sample(range(1, 10), 4)
    return [bond(10 + o[0], 20)] + [bond(x * 10 + y, x * 10 + 10) for x, y in zip(t, o[1:])]


def add_across():
    a = one(9, 8, 7)
    return [add(a, rng(12 - a, 6)), add(*across(11, 19)), add(*across(21, 59)), add(*across(31, 89))]


def ten_more():
    n = R.sample(range(11, 90), 4)
    return [[f'10 {w} than {x}', str(x + (10 if w == 'more' else -10))] for x, w in zip(n, one(['more', 'less', 'more', 'less'], ['more', 'more', 'less', 'less']))]


def tens():
    def p(t, s=0):
        o = 0 if s else rng(1, 9)
        k = rng(1, 9 - t)
        return t * 10 + o, k * 10

    def m():
        t = rng(4, 9)
        return t * 10 + rng(1, 9), rng(1, t - 1) * 10
    return [add(*p(rng(2, 5), 1)), add(*p(rng(2, 6))), sub(*m()), sub(*m()) if R.random() < .5 else add(*p(rng(2, 6)))]


def related():
    a = rng(2, 6)
    b = rng(2, 9 - a)
    w = rng(5, 9)
    c = rng(2, w - 1)
    return [add(a, b), add(a * 10, b * 10), sub(w, c), sub(w * 10, c * 10)]


def ones():
    def p():
        t, o = rng(2, 9), rng(1, 6)
        return t * 10 + o, rng(2, 9 - o)

    def m():
        t, o = rng(2, 9), rng(4, 9)
        return t * 10 + o, rng(2, o - 1)
    return [add(*p()), sub(*m()), add(*p()), sub(*m())]


def family():
    while True:
        a, b = rng(5, 9), rng(2, 9)
        if a > b and 10 < a + b <= 17:
            return [add(a, b), add(b, a), sub(a + b, b), sub(a + b, a)]


def count_on():
    a = R.sample([(4, 2), (4, 3), (5, 2), (5, 3), (5, 4), (6, 2), (6, 3), (6, 4), (7, 2), (8, 2), (4, 4), (3, 2)], 4)
    return [add(*x) for x in sorted(a, key=sum)]


def count_back():
    a = R.sample([(6, 2), (7, 2), (7, 3), (7, 4), (8, 2), (8, 3), (8, 5), (9, 3), (9, 4), (9, 5), (10, 3), (10, 4), (10, 5), (10, 6)], 4)
    return [sub(*x) for x in sorted(a)]


def missing():
    a, b = rng(5, 9), rng(3, 9)
    w = rng(11, 15)
    c = one(*[x for x in range(3, 10) if 2 < w - x < 10])
    v, d = rng(5, 9), rng(2, 6)
    e = rng(6, 9)
    return [bond(e, rng(11, 14)), [f'□ + {b} = {a + b}', str(a)], [f'{w} − □ = {w - c}', str(c)], [f'□ − {d} = {v}', str(v + d)]]


def sub_across():
    w = rng(12, 16)
    b = rng(w - 9, 9)
    x, y = R.sample([k for k in range(11, 18) if k != w], 2)
    return [sub(w, w - 10), sub(w, b), sub(x, rng(x - 9, 9)), sub(y, rng(y - 9, 9))]


def balance():
    def teen():
        b = rng(4, 9)
        k = rng(1, b - 1)
        return [f'10 + {b} = {10 + k} + □', str(b - k)]

    def minus():
        w, b = rng(15, 19), rng(2, 4)
        return [f'{w} − {b} = 10 + □', str(w - b - 10)]

    def big():
        t, b = rng(2, 5) * 10, rng(4, 9)
        k = rng(1, b - 1)
        return [f'{t} + {b} = {t + k} + □', str(b - k)]
    return [teen(), teen(), minus(), big()]


def join_take():
    a, w = rng(6, 9), rng(11, 15)
    v = rng(11, 16)
    b = rng(v - 9, 9)
    c, d = rng(4, 6), rng(5, 9)
    return [add(rng(5, 8), rng(4, 6)), bond(a, w), [f'{v} − □ = {v - b}', str(b)], [f'□ − {c} = {d}', str(c + d)]]


def put_together():
    a, w, c, v = rng(5, 9), rng(11, 14), rng(6, 9), rng(14, 17)
    return [add(rng(4, 8), rng(4, 8)), bond(a, w), add(rng(6, 9), rng(3, 7)), bond(max(c, v - 9), v)]


def more_fewer():
    a, b = one((9, 5), (8, 3), (10, 7), (9, 4), (7, 3), (10, 6), (9, 6), (8, 5))
    w = rng(11, 15)
    c = rng(w - 9, 9)
    x, y, z, q = rng(3, 5), rng(7, 9), rng(3, 6), rng(12, 15)
    return [[f'{a} is □ more than {b}', str(a - b)], [f'{w} is □ more than {c}', str(w - c)], [f'{x} more than {y}', str(x + y)], [f'{z} less than {q}', str(q - z)]]


def bars():
    a, b, c = rng(12, 15), rng(4, 9), rng(11, 14)
    return [add(rng(6, 9), rng(5, 8)), sub(a, max(b, a - 9)), sub(c, rng(c - 9, 9)), add(rng(5, 8), rng(6, 9))]


def compare():
    def row(l, r):
        x, y = sum(l), sum(r)
        return [f'{l[0]} + {l[1]} □ {r[0]} + {r[1]}', '<' if x < y else '>' if x > y else '=']
    a, b, c = rng(3, 6), *R.sample(range(2, 7), 2)
    t, u, v = rng(11, 13), *R.sample(range(2, 7), 2)
    s = rng(8, 12)
    p, q = R.sample(range(max(2, s - 9), min(9, s - 1) + 1), 2)
    while p + q == s:
        p, q = R.sample(range(max(2, s - 9), min(9, s - 1) + 1), 2)
    m, n = (rng(5, 9), rng(3, 6)), (rng(4, 8), rng(2, 5))
    if R.random() < .5:
        m, n = n, m
    L = [row((a, b), (a, c)), row((p, s - p), (q, s - q)), row((t, u), (t, v)), row(m, n)]
    return L if len({x[1] for x in L}) == 3 else compare()


def three():
    def p(mix):
        a = rng(1, 9)
        c = rng(2, 8)
        L = [a, 10 - a, c]
        return L if not mix else [a, c, 10 - a]
    L = [p(0), p(1), p(1), p(0)[::-1]]
    return [[' + '.join(map(str, x)), str(sum(x))] for x in L]


def double_half():
    a, b = sorted(R.sample([2, 3, 4, 5, 6, 7, 8, 10], 2))
    c, d = sorted(R.sample([4, 6, 8, 10, 12, 14, 16, 20], 2))
    return [[f'Double {a}', str(2 * a)], [f'Double {b}', str(2 * b)], [f'Half of {c}', str(c // 2)], [f'Half of {d}', str(d // 2)]]


def from_ten():
    b, c, d = R.sample([1, 2, 3, 4, 5, 7, 8, 9], 3)
    x, y = R.sample([3, 4, 6, 7, 8, 9], 2)
    return [sub(10, b), sub(20, b), sub(x * 10, c), sub(y * 10, d)]


def sub_ones_across():
    def p(lo, hi):
        while True:
            a, b = rng(lo, hi), rng(4, 9)
            if 0 < a % 10 < b:
                return a, b
    a, b = p(21, 49)
    return [sub(a, a % 10), sub(a, b), sub(*p(31, 69)), sub(*p(51, 99))]


def add_two(cross):
    def p():
        while True:
            a, b = rng(12, 58), rng(12, 48)
            if a + b < 100 and a % 10 and b % 10 and (a % 10 + b % 10 > 10 if cross else a % 10 + b % 10 < 10):
                return a, b
    L = [p() for _ in range(4)]
    return [add(*x) for x in sorted(L, key=sum)]


def sub_two(cross):
    def p():
        while True:
            a, b = rng(31, 98), rng(12, 58)
            if a - b > 9 and a % 10 and b % 10 and (a % 10 < b % 10 if cross else a % 10 > b % 10):
                return a, b
    return [sub(*x) for x in sorted(p() for _ in range(4))]


def mixed():
    a, b, c, d = add_two(0)[1], sub_two(0)[1], across(21, 69), None
    while not d or not 0 < d[0] % 10 < d[1]:
        d = rng(21, 79), rng(4, 9)
    return [a, b, add(*c), sub(*d)]


# lesson: (today's skill as the class reads it, card, a set, the exit ticket's own problems)
SPEC = {
    'g1-bonds-to-10': ('Bonds to 10', ['make10', [8], [7], [5], [9], [4]], bonds10, ['3 + □ = 10', '10 = 6 + □']),
    'g1-bonds-to-100-tens': ('Bonds to 100', ['bond', [60, 100, 10], [70, 100, 10], [50, 100, 10], [80, 100, 10], [30, 100, 10]], bonds100, ['40 + □ = 100']),
    'g1-add-by-making-10': ('Make 10 to add', ['fill10', [8, 5], [9, 4], [7, 5]], make10, ['8 + 7', '9 + 6']),
    'g1-add-to-the-next-10': ('Add to the next 10', ['next10', [43], [54], [36]], next10, ['67 + □ = 70']),
    'g1-add-across-a-10': ('Add across a 10', ['across', [18, 7], [27, 5], [36, 8]], add_across, ['8 + 5']),
    'g1-10-more-10-less': ('10 more, 10 less', ['tens', [32, 10, 1], [45, 10, 1]], ten_more, ['10 more than 13', '10 less than 81']),
    'g1-add-and-subtract-10s': ('Add and subtract 10s', ['tens', [42, 20], [35, 30]], tens, ['24 + 20', '57 − 20']),
    'g1-related-facts': ('Related facts', ['related', [4, 3], [5, 2], [3, 4]], related, ['6 + 3', '60 + 30']),
    'g1-add-and-subtract-1s': ('Add and subtract 1s', ['add1', [35, 2], [42, 3], [53, 4]], ones, ['34 + 5', '78 − 6', '18 − 5']),
    'g1-fact-families-addition-and-subtraction-bonds-within-20': ('Fact families', ['family', [8, 6], [7, 4], [9, 5]], family, ['9 + 8', '8 + 9', '17 − 9', '17 − 8']),
    'k-add-by-counting-on-within-20': ('Count on to add', ['countOn', [5, 3], [6, 3], [4, 3], [5, 2], [6, 2]], count_on, ['7 + 3']),
    'k-subtraction-counting-back': ('Count back to subtract', ['countBack', [9, 4], [7, 3], [8, 3], [9, 3], [7, 4]], count_back, ['10 − 7', '8 − 4']),
    'g1-find-the-missing-number-within-20': ('Find the missing number', ['miss', [8, 11], [7, 12], [6, 11]], missing, ['9 + □ = 12']),
    'g1-subtract-across-10': ('Subtract across 10', ['down10', [14, 6], [13, 7], [12, 5]], sub_across, ['13 − 5']),
    'g1-missing-number-problems': ('Make both sides the same', ['balance', [10, 6, 12], [10, 8, 13], [10, 5, 12]], balance, ['20 + 9 = 25 + □', '53 − 9 = 50 − □']),
    'g1-word-problems-join-and-take-away': ('Join and take away', ['miss', [7, 12], [8, 13], [9, 13]], join_take, ['6 + □ = 13']),
    'g1-word-problems-put-together-and-take-apart': ('Put together, take apart', ['miss', [5, 13], [7, 11], [6, 12]], put_together, ['8 + 7', '7 + 8']),
    'g1-word-problems-how-many-more-how-many-fewer': ('How many more?', ['moreBy', [9, 5], [8, 5], [7, 3]], more_fewer, ['13 is □ more than 6']),
    'g1-solve-one-step-word-problems-within-20-using-bar-models': ('Add the parts, find a part', ['think', [13, 4], [12, 7], [14, 8]], bars, ['11 + 3']),
    'g1-compare-number-sentences': ('Compare number sentences', ['cmpAdds', [3, 6, 7, 1], [5, 4, 6, 2], [6, 3, 4, 4]], compare, ['13 + 5 □ 13 + 9']),
    'g1-add-three-1-digit-numbers': ('Add three numbers', ['add3', [5, 9, 1], [4, 7, 3], [6, 8, 2]], three, ['6 + 8 + 4']),
    'g1-doubling-and-halving': ('Doubles and halves', ['dblHalf', [6], [5], [4], [3], [7]], double_half, ['Double 9']),
    'g1-subtract-from-a-10': ('Subtract from a 10', ['fromTen', [40, 6], [30, 4], [50, 3]], from_ten, ['50 − 6', '10 − 6']),
    'g1-subtract-a-1-digit-number-from-a-2-digit-number-across-a-10': ('Subtract across a 10', ['back', [45, 8], [32, 5], [53, 7]], sub_ones_across, ['36 − 8', '36 − 6']),
    'g1-add-two-2-digit-numbers-not-across-a-10': ('Add two 2-digit numbers', ['split2', [34, 25], [42, 36]], lambda: add_two(0), ['43 + 25']),
    'g1-add-two-2-digit-numbers-across-a-10': ('Add two 2-digit numbers', ['split2', [45, 37], [26, 18]], lambda: add_two(1), ['35 + 26']),
    'g1-subtract-two-2-digit-numbers-not-across-a-10': ('Subtract two 2-digit numbers', ['back2', [57, 25], [68, 34]], lambda: sub_two(0), ['47 − 12']),
    'g1-subtract-two-2-digit-numbers-across-a-10': ('Subtract two 2-digit numbers', ['back2', [43, 16], [52, 27]], lambda: sub_two(1), ['43 − 25']),
    'g1-mixed-addition-and-subtraction': ('Add or subtract? Read the sign', ['split2', [36, 21], [42, 35], [53, 24]], mixed, ['45 + 13', '45 − 13']),
}



# ---- the other lessons: numbers, money, groups, fractions, measuring, time, graphs, shapes. Pictures and cards: lessons/player/nftoday-G1.js
def P(text, answer, pic, *v, say=None, how=None):
    """a problem with a picture of nftoday-G1.js"""
    g = {'k': 'pic', 'n': 'g1P' + pic, 'v': list(v)}
    if say:
        g['say'] = say
    if how:
        g['how'] = how
    return [text, str(answer), {'g': g}]


def pick(pool, n, *no):
    return R.sample([x for x in pool if x not in no], n)


def mix(*L):
    """the same problems, in another order"""
    return R.sample(list(L), len(L))


def nxt(*L):
    return [', '.join(map(str, L[:-1])) + ', □', str(L[-1])]


ARROW = 'The arrow is on / □.'


def marks_ones():
    lo = R.sample([20, 30, 50, 60, 70, 80, 90], 3)
    d = [rng(1, 4), rng(6, 9), one(3, 4, 6, 7)]
    a = one(24, 35, 46, 57, 68, 79)
    return [nxt(a, a + 1, a + 2, a + 3)] + [P('What number is it? □', x + y, 'Ticks', x, x + 10, 1, x + y, say=ARROW, how=f'Start at {x}. Each mark is 1.') for x, y in zip(lo, d) if x + y != 53 or (x, y) == (50, 4)]


def marks_tens():
    a, b = pick(range(20, 100, 10), 2, 60, 70)
    lo = one(20, 30, 40)
    c = one(*[x for x in range(lo + 20, 100, 10)])
    s = one(10, 20, 30, 40, 50, 60)
    w = 'Each mark is 10. Count in 10s.'
    return [nxt(s, s + 10, s + 20, s + 30)] + [P('What number is it? □', x, 'Ticks', 0, 100, 10, x, say=ARROW, how=w) for x in (a, b)] + [P('What number is it? □', c, 'Ticks', lo, 100, 10, c, say=ARROW, how=f'Start at {lo}. Each mark is 10.')]


def about():
    a, b, c, d = pick([10, 20, 30, 40, 50, 70, 80], 4)
    x, y = a + rng(1, 9), b + one(1, 2, 3, 7, 8, 9)
    z = d + one(1, 2, 8, 9)
    q = [f'{x} is between the tens {a} and □', str(a + 10)]
    return [q] + mix(*[P('Which ten is closer? □', n // 10 * 10 + (10 if n % 10 > 5 else 0), 'Ticks', 0, 100, 10, n, 10, say='The arrow is closer to / □.', how='Find halfway. Which ten is closer?') for n in (y, z)]) + [P('It is halfway. What number? □', c + 5, 'Ticks', 0, 100, 10, c + 5, 10, say='It is about / □.', how=f'Halfway between {c} and {c + 10}.')]


def straws():
    a, b, c, d = pick([n for n in range(21, 79) if n % 10 > 1], 4, 54, 36, 47, 23, 38)
    d = d % 40 + 30 if d > 69 or d in (36, 47, 54) else d
    S = 'There are / □.'
    return [P('How many straws? □', min(a, b), 'Straws', min(a, b) // 10, min(a, b) % 10, say=S, how='Count the 10s. Then count the ones.'), [f'{c // 10} groups of 10 and {c % 10} more', str(c)],
            P('How many straws? □', max(a, b), 'Straws', max(a, b) // 10, max(a, b) % 10, say=S, how='Count the 10s. Then count the ones.'), [f'{d // 10} groups of 10 and {d % 10} more', str(d)]]


def to_120():
    a, b, c = one(97, 98, 99), one(105, 106, 107, 108, 109, 111, 112, 115, 116), one(85, 86, 87, 88, 93, 94)
    t = one(12, 14, 15, 16, 17, 18, 19)
    return [nxt(a, a + 1, a + 2, a + 3), nxt(b, b + 1, b + 2, b + 3), [f'11 tens and {t - 10} ones', str(100 + t)], [f'Start at {c}. Count on {(k := rng(3, 7))}.', str(c + k)]]


def in_steps():
    a, b, c, d = one(2, 4, 6, 8, 10, 12, 14), one(5, 10, 15, 20, 25, 30, 35, 40), rng(11, 49), rng(6, 9) * 10 + rng(1, 9)
    d = 74 if d == 82 else d
    return [nxt(a, a + 2, a + 4, a + 6), nxt(b, b + 5, b + 10, b + 15), nxt(c, c + 10, c + 20, c + 30), one(nxt(d, d - 10, d - 20, d - 30), nxt(b + 40, b + 35, b + 30, b + 25), nxt(a + 12, a + 10, a + 8, a + 6))]


def in_3s():
    a, b, c, d = one(3, 6, 9, 12), one(15, 18, 21, 24, 27, 30, 33), one(45, 48, 51, 54, 57, 60), one(22, 25, 28, 31, 16, 19)
    return [nxt(a, a + 3, a + 6, a + 9), nxt(b, b + 3, b + 6, b + 9), nxt(c, c - 3, c - 6, c - 9), [f'{d}, {d + 3}, □, {d + 9}', str(d + 6)]]


def tens_ones(kind):
    a, b, c, d = pick([n for n in range(22, 99) if n % 10 > 1], 4, 45, 47, 36, 58, 53, 25, 38, 74, 64)
    if kind == 'blocks':
        return [P('What number is it? □', (a := one(22, 24, 26, 27, 32, 33, 35, 39)), 'Chart', a // 10, a % 10, say='The number is / □.', how='Count the tens. Then the ones.'), [f'{b // 10} tens {b % 10} ones', str(b)],
                P('What number is it? □', (c := one(52, 54, 57, 59, 62, 63, 65, 68)), 'Chart', c // 10, c % 10, say='The number is / □.', how='Count the tens. Then the ones.'), [f'{d // 10} tens {d % 10} ones', str(d)]]
    if kind == 'chart':
        e = one(20, 30, 40, 50, 60, 80, 90)
        x = [n for n in (a, c) if n < 80] or [32, 57]
        return [P('What number is it? □', x[0], 'Chart', x[0] // 10, x[0] % 10, say='The number is / □.', how='Read the tens. Read the ones.'), [f'{b // 10} tens and {b % 10} ones', str(b)], [f'{d} = □ tens and {d % 10} ones', str(d // 10)], [f'{e // 10} tens and 0 ones', str(e)]]
    if kind == 'parts':
        return [[f'{a} = {a // 10 * 10} + □', str(a % 10)], [f'{b} has □ tens and {b % 10} ones', str(b // 10)], [f'{c // 10} tens and {c % 10} ones', str(c)], [f'{d} = □ + {d % 10}', str(d // 10 * 10)]]
    return [[f'{a} = {a // 10 * 10} + □', str(a % 10)], [f'{b} = □ + {b % 10}', str(b // 10 * 10)], [f'{c // 10} tens + {c % 10} ones', str(c)], [f'{d % 10} + {d // 10 * 10}', str(d)]]


def flex():
    a, b, c, d = pick([n for n in range(32, 90) if n % 10], 4, 53, 74, 46, 35, 57, 47, 64)
    return [[f'{x} = {x // 10 * 10 - k} + □', str(x % 10 + k)] for x, k in ((a, 0), (b, 10), (c, 10), (d, 10))]


SP2 = '\u00a0'   # more room around the box: the numbers stay clear of the problem's number


def cmp_num():
    def s(x, y):
        return '<' if x < y else '>' if x > y else '='
    a, b = rng(2, 9) * 10 + rng(1, 9), rng(2, 9) * 10 + rng(1, 9)
    t, (x, y) = rng(2, 9) * 10, pick(range(1, 10), 2)
    c, d = one(3, 4, 5, 7, 8, 9), rng(2, 9)
    e, f = rng(2, 8), rng(2, 9)
    m, n = pick(range(2, 10), 2)
    L = [[f'{a}{SP2} □ {SP2}{b}', s(a, b)], [f'{t + x}{SP2} □ {SP2}{t + y}', s(t + x, t + y)], [f'{c * 10} + {d} □ {m * 10 + f}', s(c * 10 + d, m * 10 + f)], [f'{e} tens {f} ones □ {n} tens {d} ones', s(e * 10 + f, n * 10 + d)]]
    ok = a // 10 != b // 10 and e != n and {x[1] for x in L} >= {'<', '>'} and '=' not in {x[1] for x in L} and not {f'{a}{b}', f'{t + x}{t + y}'} & {'9339', '6269', '3993', '6962'}
    return L if ok else cmp_num()


def cmp_obj():
    a, b = pick([n for n in range(12, 49) if n % 10], 2, 23, 19, 34, 28)
    c, d = pick([n for n in range(21, 60) if n % 10], 2, 53, 47, 34, 28)
    x = rng(1, 3) * 10
    y = x + rng(1, 9)
    e = one(31, 32, 43, 25, 27)
    s = '<' if c < d else '>'
    q, w = one(('Which has more? □', 'B' if b > a else 'A'), ('Which has fewer? □', 'A' if b > a else 'B'))
    z = [f'{y}{SP2} □ {SP2}{y + 10}', '<'] if R.random() < .5 else [f'{e}{SP2} □ {SP2}{e}', '=']
    return [P(q, w, 'Two', a, b, say=('More: / □.' if 'more' in q else 'Fewer: / □.'), how='Count the tens. Then the ones.'), [f'{c}{SP2} □ {SP2}{d}', s], z, P('Which sign? A □ B', '>' if (t := pick(range(12, 48), 2, 23, 19, 34, 28, 30, 20, 40))[0] > t[1] else '<', 'Two', *t, say='The sign is / □.', how='Compare the tens first.')]


def order3():
    def three_(same):
        if same:
            t = rng(2, 9) * 10
            return [t + x for x in pick(range(10), 3)]
        a, b = pick(range(1, 10), 2)
        return R.sample([a * 10 + b, b * 10 + a, one(a, b) * 10 + one(*[x for x in range(10) if x not in (a, b)])], 3)
    L = [three_(1), three_(0), three_(0), three_(1)]
    if any(sorted(x) in ([37, 70, 73], [8, 58, 85], [52, 37, 73], [45, 47, 49], [47, 63, 74]) or len(set(x)) < 3 for x in L):
        return order3()
    f = [('Smallest', min), ('Greatest', max), ('Smallest', min), ('Greatest', max)]
    return [[f'{w}: ' + ', '.join(map(str, x)), str(g(x))] for (w, g), x in zip(f, L)]


NUM = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TEN = '0 0 twenty thirty forty fifty sixty seventy eighty ninety'.split()


def word(n):
    return NUM[n] if n < 20 else TEN[n // 10] + ('-' + NUM[n % 10] if n % 10 else '')


def words100():
    a, b, c, d = pick([n for n in range(21, 100) if n % 10], 4, 53, 47, 62, 38)
    return [[f'{word(a)} = □', str(a)], [f'{word(b)} = □', str(b)], [f'{c} in words', word(c)], [f'{word(d)} = □', str(d)]]


def to20():
    a, b, c, d = pick([2, 3, 5, 6, 7, 8, 9], 4)
    s = rng(11, 16)
    return [add(10, a), P('How many? □', 10 + b, 'Frame', b, say='There are / □.', how='A full frame is 10. Count on.'), nxt(s, s + 1, s + 2, s + 3), one([f'{word(10 + c)} = □', str(10 + c)], [f'1 ten and {c} ones', str(10 + c)])]


def odd_even():
    a, b = one(6, 8, 10, 14, 16), one(5, 7, 9, 11, 15, 17)
    x, y = mix(a, b)
    c, d = one(12, 20, 24, 26, 30, 38), one(21, 23, 27, 29, 33, 35)
    e = 'Make groups of 2. Is 1 left?'
    return [P('Odd or even?', 'odd' if n % 2 else 'even', 'Pairs', n, say=f'{n} is / □.', how=e) for n in (x, y)] + [[f'Is {n} odd or even?', 'odd' if n % 2 else 'even'] for n in mix(c, d)]


def whole():
    L = [(9, 6), (7, 4), (8, 3), (6, 5), (12, 6), (10, 4), (11, 5), (9, 8)]
    a, b, c, d = pick(L, 4)
    n = one(*c, sum(c), sum(c))
    q = P('Which number is the whole? □', sum(a), 'Whole', *a, say='The whole is / □.', how='The whole is all of it.')
    return [q, [f'Parts: {b[0]} and {b[1]}. The whole is □', str(sum(b))], P(f'Is {n} a part or the whole?', 'the whole' if n == sum(c) else 'a part', 'Whole', *c, say=f'{n} is / □.', how='The whole is all of it.'),
            P('Which number is the whole? □', sum(d), 'Whole', *d, 1, say='The whole is / □.', how='The whole is all of it.')]


# money
def qr(x): return f'QR {x}'
def dh(x): return f'{x} dh'


def money_add():
    a, b = one((5, 2), (6, 1), (6, 3), (7, 2), (4, 3), (10, 3), (10, 6))
    c, d = pick([10, 15, 20, 25, 30, 35, 40], 2)
    e, f = one((50, 20), (40, 10), (60, 20), (50, 30), (70, 40), (35, 10), (45, 20))
    g, h = one((10, 4), (9, 5), (15, 5), (20, 10), (12, 2), (10, 7))
    return [[f'QR {a} + QR {b} = QR □', str(a + b)], [f'{c} dh + {d} dh = □ dh', str(c + d)], [f'{e} dh − {f} dh = □ dh', str(e - f)], [f'QR {g} − QR {h} = QR □', str(g - h)]]


def choose_coins():
    a = one((10, 1), (10, 10), (5, 1), (5, 5))
    b, c = pick([(25, 5), (25, 1), (10, 5), (10, 1), (50, 10), (50, 25), (50, 5), (25, 25)], 2)
    n = one(20, 30, 40, 50, 60)
    return [[f'QR {a[0]} + QR □ = QR {sum(a)}', str(a[1])], [f'{b[0]} dh + □ dh = {sum(b)} dh', str(b[1])], [f'{c[0]} dh + □ dh = {sum(c)} dh', str(c[1])], [f'How many 10 dh coins make {n} dh? □', str(n // 10)]]


def cmp_money():
    def s(x, y): return '<' if x < y else '>' if x > y else '='
    a, b = pick([15, 20, 25, 30, 35, 40, 45, 50], 2)
    c, d = pick([1, 2, 3, 6, 7, 9, 10, 15], 2)
    e, f = one(2, 3, 6, 9, 10), one(20, 25, 45, 50, 60, 67, 75)
    g = one(((25, 5), 30), ((10, 10), 20), ((25, 25), 50), ((10, 5), 25), ((25, 10), 30), ((50, 10), 70))
    L = [[f'{a} dh □ {b} dh', s(a, b)], [f'QR {c} □ QR {d}', s(c, d)], [f'QR {e} □ {f} dh', '>'] if R.random() < .5 else [f'{f} dh □ QR {e}', '<'], [f'{g[0][0]} dh + {g[0][1]} dh □ {g[1]} dh', s(sum(g[0]), g[1])]]
    return L


def cash(v, c, text, a, say, how):
    return P(text, a, 'Cash', v, c, say=say, how=how)


def count_dh():
    def c(L): return cash([], L, 'How much money? □ dh', sum(L), 'The money is / □ dirhams.', 'Biggest coin first. Then count on.')
    n, k = rng(3, 5), one(5, 10)
    x, y = pick([[25, 10, 1], [25, 5, 1], [50, 10, 5], [50, 25, 1], [25, 25, 10], [10, 10, 5, 1], [50, 10, 10]], 2)
    return [c([k] * n), c(x), c(y), c(one([10, 25, 10, 5], [5, 50, 10, 1], [10, 1, 25, 25], [50, 1, 25, 5], [10, 5, 10, 25]))]


def count_qr():
    def c(L): return cash(L, [], 'How much money? QR □', sum(L), 'The money is / QR □.', 'Biggest note first. Then count on.')
    n, k = one((3, 5), (4, 5), (3, 10), (4, 10), (5, 1), (5, 5))
    x, y = pick([[10, 5, 1], [10, 10, 1], [10, 10, 5], [50, 10], [50, 5, 1], [5, 5, 1], [10, 1, 1]], 2)
    return [c([k] * n), c(x), c(y), c(one([5, 10, 1, 10], [10, 50, 5, 1], [1, 10, 5, 5], [10, 50, 10, 1], [5, 1, 10, 1]))]


def count_mix():
    def c(v, k): return cash(v, k, 'How much money? QR □', sum(v) + sum(k) // 100, 'The money is / QR □.', '100 dirhams is QR 1.')
    H, F, M = [50, 50], [25] * 4, [50, 25, 25]
    v = pick([[5], [10], [5, 1], [10, 10], [5, 5], [10, 5], [5, 1, 1], [1, 1]], 4)
    return [c(v[0], H), c(v[1], H), c(v[2], M), c(v[3], F)]


def count_both():
    v = pick([[5], [10], [10, 1], [5, 5], [10, 5], [10, 10], [1, 1], [10, 5, 1]], 4)
    k = pick([[10, 5], [25, 10], [50, 10], [10, 10, 1], [25, 5], [50, 25], [50, 5], [10, 1]], 4)
    L = []
    for i, (a, b) in enumerate(zip(v, k)):
        L.append(cash(a, b, f'How many riyals? QR □' if i == 1 else f'QR {sum(a)} and how many dh? □', sum(a) if i == 1 else sum(b), f'QR □ / and {sum(b)} dirhams.' if i == 1 else f'QR {sum(a)} / and □ dirhams.', 'Riyals first. Then dirhams.'))
    return L


def change():
    a, b = rng(3, 9), one(30, 40, 50, 60, 70, 90)
    c, d = pick([15, 25, 35, 45, 55, 65, 75, 85, 95], 2, 45)
    e = one(38, 28, 72, 63, 56, 47, 81)
    return [[f'QR 10 − QR {a} = QR □', str(10 - a)], [f'100 dh − {b} dh = □ dh', str(100 - b)], [f'100 dh − {c} dh = □ dh', str(100 - c)], [f'Pay QR 1 for {one(e, d)} dh. Change: □ dh', '']]


def change_():
    L = change()
    L[3][1] = str(100 - int(re.search(r'for (\d+)', L[3][0])[1]))
    return L


def riyal():
    a, b, c = one(10, 20, 30, 40, 50, 60, 70, 80, 90), one(35, 45, 55, 65, 75, 85, 25), one(32, 56, 64, 48, 77, 82, 91, 43)
    n = one((25, 4), (50, 2), (5, 20))
    return [[f'{a} dh + □ dh = 100 dh', str(100 - a)], [f'How many {n[0]} dh coins make QR 1? □', str(n[1])], [f'{b} dh + □ dh = 100 dh', str(100 - b)], [f'{c} dh + □ dh = 100 dh', str(100 - c)]]


def same_money():
    a = one((10, 5), (50, 25), (50, 10), (10, 1), (5, 1), (25, 5))
    b = one((10, 5), (50, 10), (5, 1), (20, 10), (20, 5))
    c = one((75, 50), (60, 50), (35, 25), (30, 25), (55, 50), (50, 25))
    d = one((30, 10), (40, 10), (15, 5), (20, 5), (50, 25), (20, 10), (60, 10))
    L = [[f'QR {b[0]} = □ notes of QR {b[1]}', str(b[0] // b[1])], [f'{a[0]} dh = □ coins of {a[1]} dh', str(a[0] // a[1])], [f'{c[1]} dh + □ dh = {c[0]} dh', str(c[0] - c[1])], [f'{d[0]} dh = □ coins of {d[1]} dh', str(d[0] // d[1])]]
    return L if a != d and a != (25, 5) else same_money()


def two_step():
    def p():
        while True:
            a, b = one(10, 15, 20, 25, 30, 35, 40), one(5, 10, 12, 15, 20)
            c = one(5, 10, 12, 15, 17, 20, 25)
            if 0 < a + b - c and c not in (a, b) and (a, b, c) not in ((30, 15, 20), (15, 12, 17), (20, 15, 10), (25, 10, 15)):
                return a, b, c
    a, b, c, d = p(), p(), p(), p()
    k, m = one((25, 10), (30, 20), (40, 15), (45, 30), (35, 25), (20, 50))
    return [[f'{a[0]} + {a[1]} − {a[2]}', str(a[0] + a[1] - a[2])], [f'QR {b[0]} + QR {b[1]} − QR {b[2]} = QR □', str(b[0] + b[1] - b[2])],
            [f'{k} dh + {m} dh. Pay QR 1. Change: □ dh', str(100 - k - m)], [f'Have QR {d[0]}. Get QR {d[1]}. Spend QR {d[2]}. Now: QR □', str(d[0] + d[1] - d[2])]]


# groups, times, sharing
def grp(g, n, text, a, say, how=None):
    return P(text, a, 'Groups', [n] * g, say=say, how=how)


def add_equal():
    a, b = one((3, 2), (3, 5), (2, 5), (4, 2), (2, 4), (2, 6)), one((3, 5), (3, 3), (4, 3), (2, 6), (3, 4), (5, 2))
    L = [' + '.join([str(n)] * g) for g, n in pick([(3, 2), (4, 2), (5, 2), (3, 5), (4, 5), (5, 5), (2, 6), (3, 10), (4, 10), (2, 10), (3, 3), (3, 4)], 2)]
    x = [grp(*p, 'How many in all? □', p[0] * p[1], 'There are / □ in all.', f'Count in {p[1]}s.') for p in (a, b)]
    return [x[0], [L[0], str(sum(map(int, L[0].split(' + '))))], x[1], [L[1], str(sum(map(int, L[1].split(' + '))))]] if a != b else add_equal()


GRP = [(2, 3), (3, 2), (2, 5), (3, 3), (4, 2), (3, 4), (5, 2), (4, 3), (2, 6), (4, 5), (5, 3), (3, 6)]


def equal_groups():
    a, b, c, d = pick(GRP, 4)
    return [grp(*a, 'How many equal groups? □', a[0], 'There are / □ equal groups.', 'Count the rings.'), grp(*b, 'How many in each group? □', b[1], 'There are / □ in each group.', 'Count in one ring.'),
            grp(*c, f'How many groups of {c[1]}? □', c[0], f'There are / □ groups of {c[1]}.', 'Count the rings.'), grp(*d, 'How many in each group? □', d[1], f'There are / {d[0]} groups of □.', 'Count in one ring.')]


def see_equal():
    a, b, c = pick(GRP, 3)
    g, n = one((3, 3), (3, 4), (4, 3), (3, 5), (4, 2), (3, 2))
    u = [n] * g
    u[rng(0, g - 1)] += one(-1, 1)
    e = P('Equal or unequal groups?', 'equal', 'GroupsN', [a[1]] * a[0], say='The groups are / □.', how='Same number in each? Equal.')
    f = P('Equal or unequal groups?', 'unequal', 'GroupsN', u, say='The groups are / □.', how='Same number in each? Equal.')
    return mix(e, f) + [grp(*b, 'How many equal groups? □', b[0], 'There are / □ equal groups.', 'Count the rings.'), grp(*c, 'How many altogether? □', c[0] * c[1], 'There are / □ altogether.', f'Count in {c[1]}s.')]


def times_sign():
    a, b, c, d = pick([(2, 3), (3, 2), (4, 2), (3, 5), (4, 5), (3, 3), (2, 5), (2, 6), (5, 2), (3, 6), (2, 10), (3, 10), (5, 3), (2, 4)], 4)
    return [grp(*a, f'How many groups of {a[1]}? □', a[0], f'There are / □ groups of {a[1]}.', 'Count the rings.'), [' + '.join([str(b[1])] * b[0]) + f' = □ × {b[1]}', str(b[0])], [f'{c[0]} × {c[1]}', str(c[0] * c[1])], [' + '.join([str(d[1])] * d[0]) + f' = {d[0]} × □', str(d[1])]]


def times_sentence():
    a, b, c, d = pick([(2, 3), (3, 2), (4, 2), (3, 5), (2, 5), (3, 3), (2, 7), (2, 8), (3, 10), (6, 5), (2, 9), (4, 10), (7, 2)], 4)
    return [grp(a[0], a[1], f'What is {a[0]} × {a[1]}? □', a[0] * a[1], f'{a[0]} times {a[1]} / is □.', f'Count in {a[1]}s.') if a[0] < 6 and a[1] < 9 else [f'{a[0]} groups of {a[1]}', str(a[0] * a[1])], [f'{b[0]} groups of {b[1]}', str(b[0] * b[1])], [f'{c[0]} × {c[1]}', str(c[0] * c[1])], [f'{c[1]} × {c[0]}', str(c[0] * c[1])]]


def arrays():
    a, b, c = pick([(2, 3), (2, 4), (2, 5), (3, 3), (4, 5), (2, 7), (2, 8), (3, 7), (2, 9), (4, 4)], 3)
    def d(p, t, x, s): return P(t, x, 'Dots', *p, say=s, how=f'{p[0]} rows of {p[1]}.')
    e = (c[1], c[0])
    return [d(a, 'How many counters? □', a[0] * a[1], 'There are / □ counters.'), [' + '.join([str(b[1])] * b[0]), str(b[0] * b[1])], d(c, f'What is {c[0]} × {c[1]}? □', c[0] * c[1], f'{c[0]} times {c[1]} / is □.'), [f'{e[0]} × {e[1]}', str(e[0] * e[1])]]


def table(k, lo, hi, *no):
    a, b, c, d = pick(range(lo, hi + 1), 4, *no)
    a, b = sorted((a, b))
    return [[f'{a} × {k}', str(a * k)], [f'{b} × {k}', str(b * k)], [f'□ × {k} = {c * k}', str(c)], [f'{d} groups of {k}', str(d * k)]]


def five_ten():
    a, b = pick([2, 5, 6, 9, 10], 2)
    c = one(2, 5, 6)
    return [[f'{a} × 10', str(a * 10)], [f'{a} × 5', str(a * 5)], [f'{b} × 5', str(b * 5)], [f'{c} × 10 = □ × 5', str(2 * c)]]


def divide(k, *no):
    a, b, c, d = pick(range(2, 11 if k == 10 else 10), 4, *no)
    a, b = sorted((a, b))
    return [[f'{a * k} ÷ {k}', str(a)], [f'How many {k}s in {b * k}? □', str(b)], [f'{c * k} ÷ {k}', str(c)], [f'{d * k} ÷ {k}', str(d)]]


def grouping():
    a, b = pick([(10, 5), (6, 2), (8, 2), (9, 3), (12, 3), (10, 2), (6, 3), (12, 4)], 2)
    c, d = pick([(15, 5), (20, 10), (30, 5), (14, 2), (16, 2), (25, 5), (40, 10), (18, 2)], 2)
    return [P(f'How many groups of {a[1]}? □', a[0] // a[1], 'Groups', [a[1]] * (a[0] // a[1]), say=f'There are / □ groups of {a[1]}.', how='Count the rings.'), [f'{b[0]} apples. {b[1]} on each plate. Plates: □', str(b[0] // b[1])], [f'{c[0]} ÷ {c[1]}', str(c[0] // c[1])], [f'{d[0]} ÷ {d[1]}', str(d[0] // d[1])]]


def sharing():
    a, b = pick([(6, 2), (8, 2), (9, 3), (12, 4), (10, 2), (6, 3), (12, 2)], 2)
    c, d = pick([(15, 5), (20, 4), (20, 5), (16, 2), (16, 4), (14, 2), (20, 2), (60, 3), (40, 2), (60, 2)], 2)
    return [[f'Share {a[0]} into {a[1]} groups. Each gets □', str(a[0] // a[1])], [f'{b[0]} ÷ {b[1]}', str(b[0] // b[1])], [f'Share {c[0]} into {c[1]} groups. Each gets □', str(c[0] // c[1])], [f'{d[0]} ÷ {d[1]}', str(d[0] // d[1])]]


# fractions
def cutp(sh, d, n, bad=0, q=None, a=None):
    if d == 4 and n == 2 and not q:   # 2/4 is 1/2 too: ask for the fourths
        return P('How many fourths are shaded? □', 2, 'Cut', sh, d, n, bad, say='□ fourths / are shaded.', how='Count the shaded parts.')
    q = q or 'What fraction is shaded? □'
    say = f'{n} of {d} equal parts / {"is" if n == 1 else "are"} shaded: □.' if 'fraction' in q else 'It is / □.' if a not in ('yes', 'no') else '□, / the parts are ' + ('not equal.' if bad else 'equal.')
    return P(q, a or f'{n}/{d}', 'Cut', sh, d, n, bad, say=say, how='Count all the parts. Count the shaded parts.' if 'fraction' in q else 'Are the parts the same size?')


def count_frac():
    a, b = pick([2, 3, 4], 2)
    c = one(*[(3, 2), (4, 2), (4, 3), (3, 1), (4, 1)])
    h = one(4, 6, 8, 10, 2)
    w = [f'{b}/{b} of a cake = □ whole cake', '1'] if R.random() < .5 else [f'{h} halves = □ whole apple' + ('s' if h > 2 else ''), str(h // 2)]
    k = one(3, 4)
    return [cutp(0, c[0], c[1]), [f'1/4, 2/4, □, 4/4', '3/4'] if k == 4 else ['1/3, □, 3/3', '2/3'], w, one(['1/2, □', '2/2'], ['1/3, 2/3, □', '3/3'], ['2/4, 3/4, □', '4/4'], ['□, 2/4, 3/4', '1/4'])]


def eq_parts():
    d, e = pick([2, 3, 4], 2)
    a, b = cutp(one(0, 1), d, 0, 0, 'Equal or unequal parts?', 'equal'), cutp(one(0, 1), one(2, 3, 4), 0, 1, 'Equal or unequal parts?', 'unequal')
    c = one((8, 2), (6, 2), (10, 2), (12, 4), (9, 3), (12, 3), (8, 4))
    return mix(a, b) + [cutp(one(0, 1, 2) if e < 4 else one(0, 1), e, 0, 0, 'How many equal parts? □', e), [f'{c[0]} in {c[1]} equal groups. In each: □', str(c[0] // c[1])]]


def frac_of(n, d, pool, *no):
    L = pick(pool, 4, *no)
    i = L.index(min(L))
    L = [L[i]] + L[:i] + L[i + 1:]
    if n > 1:
        return [[f'1/{d} of {L[0]} = □', str(L[0] // d)]] + [[f'{n}/{d} of {w}' + (' = □' if w * n // d < 10 else ''), str(w * n // d)] for w in L[:3]]
    return [[f'1/{d} of {w} = □', str(w // d)] for w in L]


def find_whole():
    a, b, c = pick(range(1, 10), 3)
    d = [(2, a), (4, one(1, 2, 3)), (3, one(1, 2, 3)), (2, b)]
    return [[f'1/{x} of □ = {y}', str(x * y)] for x, y in [d[0]] + mix(*d[1:])]


def shaded(L, q, no_=0):
    """a yes/no question on equal parts, then fractions to name; L: [(shape, parts, shaded)]"""
    return L


def see_half():
    s, u = pick([0, 1, 2], 2)
    y, n = cutp(s, 2, 1, 0, 'Is one half shaded?', 'yes'), cutp(u, 2, 1, 1, 'Is one half shaded?', 'no')
    a = cutp(one(0, 1), 2, 1)
    w = one(4, 6, 8, 10, 12)
    return mix(y, n) + [a, [f'2 equal parts. Each part is 1/□', '2'] if R.random() < .3 else [f'{w} in 2 equal groups. Half is □', str(w // 2)]]


def see_part(d):
    """one fourth, one third"""
    nm = {3: 'one third', 4: 'one fourth'}[d]
    q = f'Is it {nm}?'
    y, n = cutp(one(0, 1), d, 1, 0, q, 'yes'), cutp(one(0, 1), d, 1, 1, q, 'no') if R.random() < .6 else cutp(one(0, 1), {3: 4, 4: 3}[d], 1, 0, q, 'no')
    if n[2]['g']['v'][3] == 0:
        n[2]['g']['say'] = '□, / it is not ' + str(d) + ' parts.'
    e = cutp(one(0, 1), d, 0, 0, 'Halves, thirds or fourths?', {3: 'thirds', 4: 'fourths'}[d])
    e[2]['g'].update(say='The parts are / □.', how='Count the equal parts.')
    return mix(y, n) + [cutp(one(0, 1), d, 1), one(e, [f'1 of {d} equal parts = 1/□', str(d)])]


def see_34():
    q = 'Is it three fourths?'
    y = cutp(one(0, 2), 4, 3, 0, q, 'yes')
    n = one(cutp(0, 4, 3, 1, q, 'no'), cutp(1, 4, 3, 1, q, 'no'), cutp(one(0, 1), 4, 2, 0, q, 'no'), cutp(one(0, 1), 4, 1, 0, q, 'no'))
    if n[2]['g']['v'][3] == 0:
        n[2]['g']['say'] = '□, / 3 parts are not shaded.' if n[2]['g']['v'][2] == 1 else '□, / only 2 parts are shaded.'
    a = one(['Three fourths = □/4', '3'], ['3 of 4 equal parts = □/4', '3'], ['1/4, 2/4, □', '3/4'])
    return mix(y, n) + [cutp(0, 4, one(1, 2)), a]


def unit_frac():
    a, b, c = pick([(0, 2), (1, 2), (0, 4), (1, 4), (2, 2)], 3)
    x = one((2, 4), (2, 3), (3, 4), (1, 4), (1, 2), (1, 3))
    return [cutp(s, d, 1) for s, d in (a, b, c)] + [[f'Is {x[0]}/{x[1]} a unit fraction?', 'yes' if x[0] == 1 else 'no']]


def non_unit():
    L = pick([(0, 3, 2), (1, 3, 2), (0, 4, 3), (2, 4, 3), (0, 4, 2), (1, 4, 2), (0, 5, 3), (0, 5, 2), (1, 5, 3)], 3)
    x = one((2, 4), (2, 3), (3, 5), (1, 4), (1, 2), (1, 3))
    return [cutp(*p) for p in sorted(L, key=lambda p: p[1])] + [[f'Is {x[0]}/{x[1]} a unit fraction?', 'yes' if x[0] == 1 else 'no']]


def half_two_q():
    a, b = pick([4, 12, 16, 20], 2)
    L = [['1/2 = □/4', '2'], ['2/4 = 1/□', '2'], cutp(one(0, 1), 4, 2, 0, 'It is 2/4. What half is the same? □/2', '1')]
    x = one(*L)
    if len(x) > 2:
        x[0] = 'How many halves are shaded? □'
        x[2]['g'].update(say='2 fourths / is □ half.', how='2 of 4 parts is the same as 1 of 2.')
    return [x, [f'1/2 of {a} = □', str(a // 2)], [f'2/4 of {a} = □', str(a // 2)], [f'2/4 of {b}' + (' = □' if b < 20 else ''), str(b // 2)]]


# measuring
def lengths():
    a, b = pick(range(3, 13), 2)
    c, d = pick(range(12, 60), 2)
    m = rng(1, 5)
    k = one(3, 5, 10, 15, 20)
    q, w = one(('Which is longer? □', 'A' if a > b else 'B'), ('Which is shorter? □', 'B' if a > b else 'A'))
    x, y = pick(range(4, 13), 2)
    z = [f'{m} m □ {k} cm', '>'] if R.random() < .6 else [f'{k} cm □ {m} m', '<']
    ok = {(a, b), (x, y)} & {(11, 7), (7, 11), (7, 10), (6, 9), (8, 5)}
    return lengths() if ok or {a, b} == {x, y} else [P(q, w, 'Ruler', a, b, say=q.split()[2][:-1].capitalize() + ': / □.', how='Read the ruler. Compare the numbers.'), [f'{x} cm □ {y} cm', '<' if x < y else '>'], [f'{c} cm □ {d} cm', '<' if c < d else '>'], z]


THINGS = ['cup', 'can', 'book', 'ball', 'apple', 'box', 'pear', 'shoe']


def masses():
    a, b, c, d, e, f = R.sample(THINGS, 6)
    t = one(1, -1)
    q = one('heavier', 'lighter')
    n = rng(2, 6)
    x, y = pick(range(2, 10), 2, 4)
    g = one('heavier', 'lighter')
    low = b if t == 1 else a
    return [P(f'Which is {q}?', low if q == 'heavier' else (a if low == b else b), 'Scales', t, a, b, say=q.capitalize() + ': / the □.', how='The low side is heavier.'), P(f'The {c} is how many cubes? □', n, 'Scales', 0, c, n, say=f'The {c} is / □ cubes.', how='The sides are level. Count the cubes.'),
            P(f'Which is {("lighter" if q == "heavier" else "heavier")}?', (d if q == 'heavier' else e) if t == 1 else (e if q == 'heavier' else d), 'Scales', t, d, e, say=('Lighter' if q == 'heavier' else 'Heavier') + ': / the □.', how='The low side is heavier.'),
            [f'{f.capitalize()}: {x} cubes. {a.capitalize()}: {y} cubes. Which is {g}?', f if (x > y) == (g == 'heavier') else a]]


def volumes():
    a, b = one((8, 3), (3, 8), (9, 5), (5, 9), (6, 2), (2, 6), (4, 8), (7, 4))
    c, d = one((9, 6), (3, 7), (5, 2), (2, 8), (8, 5), (4, 9))
    lv = one((10, 'full'), (5, 'half full'), (0, 'empty'))
    q, w = one(('Which has more water? □', 'A' if a > b else 'B'), ('Which has less water? □', 'B' if a > b else 'A'))
    e = R.sample([2, 5, 8, 9, 3], 3)
    k = one(('most', max), ('least', min))
    if len(set(e)) < 3 or abs(e[0] - e[1]) < 2 or abs(e[1] - e[2]) < 2 or abs(e[0] - e[2]) < 2:
        return volumes()
    return [P(q, w, 'Glass', [a, b], say=q.split()[2].capitalize() + ' water: / □.', how='Higher water is more.'), P('Full, half full or empty?', lv[1], 'Glass', [lv[0]], say='The glass is / □.', how='Look at the top of the water.'),
            P('Which sign? A □ B', '>' if c > d else '<', 'Glass', [c, d], say='The sign is / □.', how='Higher water is more.'), P(f'Which has the {k[0]} water? □', 'ABC'[e.index(k[1](e))], 'Glass', e, say=f'The {k[0]} water: / □.', how='Look at the top of the water.')]


def with_cm():
    a, b = one((50, 30), (40, 20), (60, 30), (20, 15), (35, 20), (25, 30))
    c, d = one((7, 3), (9, 4), (10, 6), (8, 5), (12, 7), (15, 5))
    n, k = one((3, 5), (4, 5), (3, 2), (4, 2), (3, 10), (2, 6))
    h = one(8, 10, 12, 14, 16, 20)
    e = one(3, 4, 5, 6, 7, 8, 9)
    return [[f'{c} cm − {d} cm = □ cm', str(c - d)], [f'{a} cm + {b} cm = □ cm', str(a + b)], [' + '.join([f'{k} cm'] * n) + ' = □ cm', str(k * n)], [f'Half of {h} cm = □ cm', str(h // 2)] if R.random() < .5 else [f'Double {e} cm = □ cm', str(2 * e)]]


def with_mass():
    a, b = one((40, 20), (30, 50), (20, 50), (60, 30), (30, 10), (70, 20))
    c, d = one((40, 20), (50, 30), (80, 30), (60, 20), (90, 40), (70, 10))
    n, k = one((4, 5), (3, 5), (3, 2), (5, 2), (3, 10), (4, 10))
    e, f = one((64, 23), (56, 14), (48, 25), (75, 32), (39, 16), (87, 45))
    return [[f'{a} g + {b} g = □ g', str(a + b)], [f'{c} g − {d} g = □ g', str(c - d)], [f'{n} bags. Each is {k} kg. Total: □ kg', str(n * k)], [f'{e} g − {f} g = □ g', str(e - f)]]


def with_vol():
    a, b = one((40, 25), (60, 30), (20, 45), (70, 15), (50, 40), (30, 35))
    c, d = one((40, 25), (60, 30), (85, 50), (70, 20), (90, 40), (45, 20))
    n, k = one((3, 2), (5, 2), (4, 5), (3, 5), (2, 5), (6, 2))
    h = one(20, 30, 40, 60, 80, 10)
    return [[f'{a} mL + {b} mL = □ mL', str(a + b)], [f'{c} mL − {d} mL = □ mL', str(c - d)], [f'{n} bottles. Each is {k} L. Total: □ L', str(n * k)], [f'Half of {h} mL = □ mL', str(h // 2)]]


def grams():
    W = pick([(10, 5, 1), (20, 5, 2), (50, 10, 5), (20, 10, 1), (50, 20, 2), (10, 2, 2), (50, 5, 1), (20, 2, 1)], 1)[0]
    a, b = rng(1, 9) * 10, rng(1, 8) * 10 + one(2, 4, 6, 8)
    c = rng(1, 8) * 10 + one(2, 4, 6, 8)
    if {a, b, c} & {44, 34, 58, 76} or b == c:
        return grams()
    return [P('What is the mass? □ g', x, 'Dial', x, 10, 2, 'g', say='The mass is / □ grams.', how='Find the 10 before. Each small mark is 2.') for x in (a, b)] + [[f'{W[0]} g + {W[1]} g + {W[2]} g = □ g', str(sum(W))], P('What is the mass? □ g', c, 'Dial', c, 10, 2, 'g', say='The mass is / □ grams.', how='Find the 10 before. Each small mark is 2.')]


def kilos():
    W = pick([(5, 2, 2), (10, 2, 1), (10, 5, 1), (5, 1, 1), (10, 5, 2), (5, 5, 1)], 1)[0]
    a, b, c = one(2, 4, 8, 10, 12, 14, 16), one(3, 5, 7, 11, 13), one(10, 20, 30, 40)
    s = 'The mass is / □ kilograms.'
    return [P('What is the mass? □ kg', a, 'Dial', a, 2, 1, 'kg', say=s, how='Read the number at the pointer.'), [f'{W[0]} kg + {W[1]} kg + {W[2]} kg = □ kg', str(sum(W))], P('What is the mass? □ kg', b, 'Dial', b, 2, 1, 'kg', say=s, how='Find the number before. Each small mark is 1.'), P('What is the mass? □ kg', c, 'Dial', c, 10, 5, 'kg', 5, say=s, how='Read the number at the pointer.')]


def liters():
    a, b, c = one(1, 3, 4, 5), one(2, 6, 8, 10), one(5, 10, 20)
    d = one(3, 5, 7)
    n, k = one((3, 2), (5, 2), (2, 5), (3, 5), (4, 5), (3, 10))
    s = 'The volume is / □ liters.'
    x = P('What is the volume? □ L', d, 'Jug', d, 10, 2, 0, 'L', say=s, how='It is halfway between 2 marks.') if R.random() < .5 else P('What is the volume? □ L', c, 'Jug', c, 20, 5, 0, 'L', say=s, how='Each mark is 5 liters.')
    return [P('What is the volume? □ L', a, 'Jug', a, 5, 1, 0, 'L', say=s, how='Look at the top of the water.'), P('What is the volume? □ L', b, 'Jug', b, 10, 2, 0, 'L', say=s, how='Each mark is 2 liters.'), [f'{n} bottles. Each is {k} L. Total: □ L', str(n * k)], x]


def millis():
    a, b, c = one(40, 60, 80, 100), one(10, 30, 50, 70, 90), one(15, 25, 35, 45, 55, 65, 75, 85)
    n = one(2, 4, 5, 6)
    def j(v, h): return P('What is the volume? □ mL', v, 'Jug', v, 100, 10, 5, 'mL', 20, say='The volume is / □ milliliters.', how=h)
    return [j(a, 'Read the number at the water.'), j(b, 'Long marks are 10 mL.'), j(c, 'Short marks are 5 mL.'), [f'1 spoon is 5 mL. {n} spoons: □ mL', str(5 * n)]]


def meters():
    a, b = pick([1, 2, 3, 5, 6], 2)
    L = pick([('pencil', 'cm'), ('book', 'cm'), ('school bus', 'm'), ('spoon', 'cm'), ('wall', 'm'), ('hand', 'cm'), ('soccer field', 'm'), ('car', 'm'), ('eraser', 'cm'), ('street', 'm')], 2)
    m = [P('How long is it? □ m', x, 'Meters', x, say='It is / □ meters long.' if x > 1 else 'It is / □ meter long.', how='Each stick is 1 meter. Count them.') for x in (a, b)]
    q = [[f'Measure {"an" if w[0] == "e" else "a"} {w}: cm or m?', u] for w, u in L]
    return [m[0], q[0], m[1], q[1]] if L[0][1] != L[1][1] else meters()


def cubes(k):
    """k 1: measure length with cubes; 0: the kindergarten lesson"""
    a, b, c = pick([3, 4, 6, 7, 8, 5, 9, 10] if k else [2, 3, 4, 6, 7, 8], 3)
    if k and (b in (6, 9) or c in (6, 9) or a == 9):
        return cubes(k)
    H = 'Count only the cubes under it.'
    p = P('How many cubes long? □', a, 'Under', a, 0, 0, say='It is / □ cubes long.', how='Count each cube once.')
    q = P('How many cubes long? □', b, 'Under', b, 0, rng(1, 2), say='It is / □ cubes long.', how=H)
    r = P('How many cubes long? □', c, 'Under', c, rng(1, 3), one(0, 1), say='It is / □ cubes long.', how=H)
    if k:
        h = rng(3, 6)
        return [p, P('How many cubes tall? □', h, 'Towers', [h], say='It is / □ cubes tall.', how='Count from the bottom up.'), q, r]
    n = one(2, 3, 4, 5)
    return [p, P('How many paper clips long? □', n, 'Under', n, 0, 0, 1, say='It is / □ paper clips long.', how='Count each paper clip once.'), q, r]


def order_len():
    a, b, c = R.sample([3, 5, 7, 9, 11], 3)
    d, e, f = R.sample([4, 6, 8, 10, 12], 3)
    x, y = [R.sample(range(5, 20), 3) for _ in 'ab']
    q = [('longest', max), ('shortest', min)]
    R.shuffle(q)
    return [P(f'Which is the {q[0][0]}? □', 'ABC'['abc'.index('abc'[(v := [a, b, c]).index(q[0][1](v))])], 'Bars', v, say=f'The {q[0][0]} is / □.', how='Look at the ends of the bars.'), P(f'Which is the {q[1][0]}? □', 'ABC'[(w := [d, e, f]).index(q[1][1](w))], 'Bars', w, say=f'The {q[1][0]} is / □.', how='Look at the ends of the bars.'),
            [f'Shortest: {x[0]} cm, {x[1]} cm, {x[2]} cm', f'{min(x)} cm'], [f'Longest: {y[0]} cm, {y[1]} cm, {y[2]} cm', f'{max(y)} cm']]


def string():
    L = pick([(6, 9), (8, 5), (5, 8), (9, 6), (7, 10), (10, 7), (4, 7), (7, 4), (6, 3)], 4)
    q = mix('longer', 'shorter', 'longer', 'shorter')
    return [P(f'Which is {w}? □', 'A' if (a > b) == (w == 'longer') else 'B', 'Rope', a, b, say=w.capitalize() + ': / □.', how='The string is as long as A.') for (a, b), w in zip(L, q)]


def temps():
    a, b, c = one(2, 4, 6, 8, 14, 16, 18), one(10, 20, 30, 40), one(5, 15, 25, 35, 45)
    d, e = one((12, 5), (20, 4), (15, 3), (24, 6), (30, 5), (18, 2), (25, 10), (14, 4))
    w = one(('warmer', d + e), ('colder', d - e))
    def t(v, *k, h): return P('What is the temperature? □ °C', v, 'Thermo', v, *k, say='It is / □ degrees.', how=h)
    return [t(b, 50, 10, 5, h='Read the number at the end of the red.'), t(c, 50, 10, 5, h='Each small mark is 5.'), t(a, 20, 10, 2, h='Each small mark is 2.'), [f'{d} °C. It gets {e} °C {w[0]}: □ °C', str(w[1])]]


# time
def ck(h, m, text, a, say, how, five=0, to=0):
    return P(text, a, 'Clock', h, m, five, to, say=say, how=how)


def oclock():
    a, b, c, d = pick(range(1, 13), 4, 6)
    o = 'The long hand is at 12. Read the short hand.'
    f = 'The long hand is at 6. The short hand is past the hour.'
    return [ck(a, 0, 'What o’clock is it? □', a, 'It is / □ o’clock.', o)] + mix(ck(b, 0, 'What o’clock is it? □', b, 'It is / □ o’clock.', o), ck(c, 30, 'Half past what hour? □', c, 'It is / half past □.', f)) + [ck(d, 30, 'Half past what hour? □', d, 'It is / half past □.', f)]


def quarter():
    a, b, c, d = pick(range(1, 12), 4)
    def p(h): return ck(h, 15, 'Quarter past what hour? □', h, 'It is / quarter past □.', 'The long hand is at 3. The short hand is just past the hour.')
    def t(h): return ck((h - 2) % 12 + 1, 45, 'Quarter to what hour? □', h, 'It is / quarter to □.', 'The long hand is at 9. The short hand is nearly at the hour.')
    return [p(a)] + mix(t(b), p(c)) + [t(d)]


def past(h, m, u=0):
    return ck(h, m, f'{m} minutes past what hour? □', h, f'It is {m} minutes / past □.', 'The short hand is past the hour.', 1) if u and (h, m) != (1, 5) else ck(h, m, f'How many minutes past {h}? □', m, f'It is □ minutes / past {h}.', 'Count in 5s from 12.', 1)


def to_hour(h, k):
    if k == 15:
        return ck((h - 2) % 12 + 1, 45, 'Quarter to what hour? □', h, 'It is / quarter to □.', 'The long hand is at 9. The short hand is nearly at the hour.')
    return ck((h - 2) % 12 + 1, 60 - k, f'How many minutes to {h}? □', k, f'It is □ minutes / to {h}.', 'Count in 5s on to 12.', 1, 1)


def past_hour():
    a, b, c, d = pick([1, 3, 4, 5, 7, 8, 9, 11, 12], 4)
    m = R.sample([5, 10, 20, 25], 4)
    return [past(a, m[0]), past(b, m[1]), past(c, m[2], 1), past(d, m[3])]


def before_hour():
    a, b, c, d = pick([1, 2, 3, 4, 6, 9, 10, 11, 12], 4)
    m = R.sample([5, 10, 20, 25], 3)
    return [to_hour(a, m[0]), to_hour(b, m[1]), to_hour(c, 15), to_hour(d, m[2])]


def five_min():
    a, b, c, d = pick([1, 2, 4, 5, 6, 7, 8, 9, 10, 11], 4)
    m, n = R.sample([5, 10, 20, 25], 2), R.sample([5, 10, 20, 25], 2)
    return [past(a, m[0]), to_hour(b, n[0]), past(c, m[1]), to_hour(d, n[1])]


def minutes():
    a, b = pick([5, 10, 15, 25, 30, 40, 45], 2)
    s = one(5, 10, 15, 20, 25, 30, 35, 40)
    return [nxt(s, s + 5, s + 10, s + 15), one(['Half an hour = □ minutes', '30'], ['Three quarters of an hour = □ minutes', '45']), [f'1 hour and {a} minutes = □ minutes', str(60 + a)], [f'1 hour and {b} minutes = □ minutes', str(60 + b)]]


def hours():
    a, b = pick([2, 4, 6, 7, 9, 10, 11, 12], 2)
    c, d = one((10, 7), (9, 7), (10, 6), (9, 6), (11, 7), (10, 5))
    w = one(['12 at night: noon or midnight?', 'midnight'], ['12 in the day: noon or midnight?', 'noon'])
    u = one(['Sleep at night: seconds, minutes or hours?', 'hours'], ['A school day: seconds, minutes or hours?', 'hours'], ['Half a day = □ hours', '12'], ['The hour hand goes around □ times in a day', '2'])
    return [w, u, [f'24 hours − {a} hours = □ hours', str(24 - a)], [f'24 hours. Sleep {c}. School {d}. Left: □ hours', str(24 - c - d)]]


# graphs and tables
FL = ['mint', 'lemon', 'vanilla', 'mango', 'date', 'apple', 'banana', 'pear']
SP = ['tennis', 'soccer', 'running', 'rugby', 'swimming']


def block():
    n = R.sample(['mint', 'lemon', 'vanilla', 'mango', 'date'], 4)
    m = R.sample(['red', 'blue', 'green', 'yellow'], 3)
    v, w = R.sample(range(1, 9), 4), R.sample(range(1, 9), 3)
    i, j, k = R.sample(range(4), 3)
    t = sorted(range(3), key=lambda x: -w[x])
    S = 'Read the top block.'
    return [P(f'How many chose {n[i]}? □', v[i], 'Block', n, v, 8, say='□ children / chose ' + n[i] + '.', how=S), P('Which is the most popular?', n[v.index(max(v))], 'Block', n, v, 8, say='The most popular / is □.', how='Find the tallest.'),
            P(f'How many chose {m[t[1]]}? □', w[t[1]], 'Block', m, w, 8, say='□ children / chose ' + m[t[1]] + '.', how=S), P(f'How many more: {m[t[0]]} than {m[t[2]]}? □', w[t[0]] - w[t[2]], 'Block', m, w, 8, say='□ more / like ' + m[t[0]] + '.', how=f'{w[t[0]]} take away {w[t[2]]}.')] if 0 not in w else block()


def picto(k):
    if k == 1:
        n, u = one((['cheese', 'egg', 'tuna'], 'child'), (['cat', 'dog', 'bird'], 'animal'), (['ant', 'bee', 'fly'], 'insect'))
        v, k_ = R.sample(range(1, 8), 3), 1
    else:
        k_, n, u = one((2, ['Bilal', 'Saad', 'Tariq'], 'goals'), (5, ['cheese', 'egg', 'tuna'], 'children'), (10, ['red', 'blue', 'green'], 'votes'), (2, ['apple', 'pear', 'kiwi'], 'children'))
        v = R.sample(range(1, 7), 3)
    t = sorted(range(3), key=lambda x: -v[x])
    i, j = pick(range(3), 2)
    H = 'Count the circles.' if k == 1 else f'Count in {k_}s.'
    g = (n, v, k_, u)
    q = [P(f'{n[i]}: how many? □', v[i] * k_, 'Graph', *g, say=n[i] + ': / □.', how=H), P(f'{n[j]}: how many? □', v[j] * k_, 'Graph', *g, say=n[j] + ': / □.', how=H),
         P(f'How many more: {n[t[0]]} than {n[t[2]]}? □', (v[t[0]] - v[t[2]]) * k_, 'Graph', *g, say='□ more / for ' + n[t[0]] + '.', how=f'{v[t[0]] * k_} take away {v[t[2]] * k_}.')]
    s = P('How many altogether? □', sum(v) * k_, 'Graph', *g, say='There are / □ altogether.', how='Add the rows.') if k == 1 or sum(v) < 11 else P('Which has the most?', n[t[0]], 'Graph', *g, say='The most: / □.', how='Find the longest row.')
    if k == 5 and k_ == 5 and 4 in v:
        return picto(k)
    return q + [s]


def draw_picto():
    a, b = pick([4, 5, 6, 7, 9], 2)
    c, d = pick([6, 7, 9, 11, 12, 13], 2)
    m = one('vote', 'child', 'animal')
    pl = {'vote': 'votes', 'child': 'children', 'animal': 'animals'}[m]
    return [[f'1 circle = 1 {m}. {a} {pl} = □ circles', str(a)]] + [P('1 circle for 1 mark. How many? □', x, 'Tally', x, say='Draw / □ circles.', how='Count the 5s. Then the 1s.') for x in (c, d)] + [[f'1 circle = 1 {m}. {b} {pl} = □ circles', str(b)]]


def draw_picto_n():
    a, b, c, d = pick([(2, 6), (2, 8), (2, 10), (2, 4), (5, 10), (5, 20), (5, 15), (5, 30), (10, 20), (10, 40), (10, 50), (10, 60)], 4)
    return [[f'1 circle = {k} votes. {n} votes = □ circles', str(n // k)] for k, n in sorted((a, b, c, d))] if len({a[0], b[0], c[0], d[0]}) == 3 else draw_picto_n()


def tables():
    n = R.sample(SP, 3)
    v = R.sample([2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 15], 3)
    t = sorted(range(3), key=lambda x: -v[x])
    h, r = ['Sport', 'Children'], [[a, b] for a, b in zip(n, v)]
    i = rng(0, 2)
    x, y = pick(range(5, 15), 2)
    x, y = max(x, y), min(x, y)
    if (x, y) == (13, 7):
        return tables()
    a, b = R.sample(['cow', 'sheep', 'bird', 'cat'], 2)
    return [P(f'How many chose {n[i]}? □', v[i], 'Tab', h, r, say='□ children / chose ' + n[i] + '.', how=f'Find the {n[i]} row.'), P('Which is the most popular?', n[t[0]], 'Tab', h, r, say='The most popular / is □.', how='Find the greatest number.'),
            P(f'How many more: {n[t[0]]} than {n[t[1]]}? □', v[t[0]] - v[t[1]], 'Tab', h, r, say='□ more / chose ' + n[t[0]] + '.', how=f'{v[t[0]]} take away {v[t[1]]}.'), P(f'How many more: {a} than {b}? □', x - y, 'Tab', ['Animal', 'Total'], R.sample([[a, x], [b, y]], 2), say='There are / □ more.', how=f'{x} take away {y}.')]


def tallies():
    a, b, c, d = one(3, 4, 5, 6), one(7, 8, 9), one(10, 11, 13), one(16, 18, 19)
    return [P('How many? □', x, 'Tally', x, say='There are / □.', how='Count the 5s. Then the 1s.') for x in (a, b, c, d)]


# shapes: numbers of 2D shapes and solids are in nftoday-G1.js (S2, S3)
SIDES = {3: 3, 4: 4, 5: 5, 6: 6, 7: 7, 8: 8, 10: 10, 12: 12, 13: 3, 14: 4, 15: 5, 16: 6, 18: 8, 24: 4, 34: 4}
SHAPE = {1: 'circle', 2: 'half circle', 3: 'triangle', 4: 'square', 5: 'pentagon', 6: 'hexagon', 8: 'octagon', 10: 'star', 13: 'triangle', 14: 'rectangle'}
SOLID = {1: 'cube', 2: 'rectangular prism', 3: 'triangular prism', 4: 'square-based pyramid', 5: 'triangle-based pyramid', 6: 'cylinder', 7: 'cone', 8: 'sphere'}
EDGE = {1: 12, 2: 12, 3: 9, 4: 8, 5: 6, 6: 2}
FACE = {1: 6, 2: 6, 3: 5, 4: 5, 5: 4, 6: 2, 7: 1, 8: 0}
VERT = {1: 8, 2: 8, 3: 6, 4: 5, 5: 4, 6: 0, 7: 1, 8: 0}


def flat_q(c, w):
    n = SIDES[c]
    return P(f'How many {w}? □', n, 'Flat', c, say=f'It has / □ {w}.', how=f'Start at one. Count each {"side" if w == "sides" else "vertex"} once.')


def sides():
    return [flat_q(c, 'sides') for c in [one(3, 4, 13, 14)] + mix(6, one(8, 18), one(12, 7, 24))]


def verts():
    return [flat_q(c, 'vertices') for c in [one(3, 4, 13, 14)] + mix(one(16, 15), one(8, 18), one(10, 24, 34))]


def solid_q(c, w, D):
    q = {'faces': 'flat faces' if c in (6, 7, 8) else 'faces', 'edges': 'curved edges' if c == 6 else 'edges'}.get(w, w)
    return P(f'How many {q}? □', D[c], 'Solid', c, say=f'It has / □ {q if D[c] != 1 else q.replace("faces", "face").replace("vertices", "vertex")}.', how='Count the hidden ones too.' if c < 6 else 'Look at the top and the bottom.')


def draw2d():
    c, d = pick([3, 4, 14, 6], 2)
    x, y = R.sample(['triangle', 'square', 'rectangle', 'hexagon'], 2)
    N = {'triangle': 3, 'square': 4, 'rectangle': 4, 'hexagon': 6}
    w = {3: '3 straight sides. What shape?', 6: '6 straight sides. What shape?'}
    s = one(3, 6)
    return [flat_q(c, 'sides'), [f'A {x} has □ sides', str(N[x])], [w[s], SHAPE[s]], [f'A {y} has □ vertices', str(N[y])]]


def names():
    a, b = pick([1, 3, 4, 5, 6, 14], 2)
    c, d = pick([1, 6, 7, 8], 2)
    k = mix((0, a), (1, c))
    def two(t, x): return P('2D or 3D?', '3D' if t else '2D', 'Solid' if t else 'Flat', x, say='It is / □.', how='2D is flat. 3D is solid.')
    return [two(*x) for x in k] + [P('What shape is it?', SOLID[d], 'Solid', d, say='It is a / □.', how='It is a 3D shape.'), P('What shape is it?', SHAPE[b], 'Flat', b, say='It is ' + ('an' if b == 8 else 'a') + ' / □.', how='Count the sides.')]


def sort2():
    a, b = one(3, 4, 5, 6, 14, 13), one(1, 9)
    c, d = pick([4, 5, 6, 14], 2)
    e = one(*[x for x in (13, 5, 6, 16) if x != c])
    def s(x): return P('Straight or curved sides?', 'curved' if x in (1, 9) else 'straight', 'Flat', x, say='The sides are / □.' if x not in (1, 9) else 'The side is / □.', how='Look at the sides.')
    q = P('Is it a triangle?', 'yes' if e == 13 else 'no', 'Flat', e, say='□, / it has ' + str(SIDES[e]) + ' sides.', how='A triangle has 3 sides.')
    return mix(s(a), s(b)) + [q, P('What shape is it?', SHAPE[c], 'Flat', c, say='It is a / □.', how='Count the sides.')]


def sort3():
    a, b = one(6, 7, 8), one(1, 2, 3, 4)
    c, d = one(6, 7, 8), one(1, 2, 3, 4, 5)
    def r(x): return P('Does it roll?', 'yes' if x > 5 else 'no', 'Solid', x, say='□, / it ' + ('rolls.' if x > 5 else 'does not roll.'), how='A curved surface can roll.')
    def v(x): return P('Is there a curved surface?', 'yes' if x > 5 else 'no', 'Solid', x, say='□, / it has ' + ('' if x > 5 else 'no ') + ('a ' if x > 5 else '') + 'curved surface.', how='Look for a round side.')
    return mix(r(a), r(b)) + mix(v(c), v(d)) if a != c or b != d else sort3()


def compose():
    c, d = pick([1, 3, 4], 2)
    t, u = pick([[2], [2, 1], [1, 2], [2, 2], [3, 1], [2, 1, 1], [1, 2, 1], [3, 2], [2, 2, 1], [3, 1, 1], [3, 2, 1]], 2)
    N = {1: ('half circles', 'circle'), 3: ('rectangles', 'square'), 4: ('trapezoids', 'hexagon')}
    def j(x): return P(f'2 {N[x][0]} make what?', N[x][1], 'Join', x, say=f'2 {N[x][0]} / make a □.', how='Push the 2 shapes together.')
    def k(x): return P('How many cubes? □', sum(x), 'Towers', x, say='There are / □ cubes.', how='Count each tower.')
    return [k(min(t, u, key=sum)), j(c), k(max(t, u, key=sum)) if sum(t) != sum(u) else k(t if t != min(t, u, key=sum) else u), j(d)]


def pattern():
    a, b = pick([1, 3, 4], 2)
    c, d = pick([1, 3, 4, 6], 2)
    k = one(([a, b], 5), ([a, b], 4), ([a, a, b], 5), ([a, b, b], 5))
    L = (k[0] * 4)[:k[1] + 1]
    m = one([c, d], [c, c, d], [c, d, d])
    n = one(7, 8)
    M = m * 4
    z = [1, 3, 4]
    R.shuffle(z)
    e = (z * 3)[:one(5, 6, 7)]
    nm = 'What comes next?'
    H = 'Find the part that repeats.'
    e2 = one([c, d], [d, c]) * 2 + [c]
    q = [P(nm, SHAPE[L[-1]], 'Row', L[:-1] + [0], say='Next is a / □.', how=H), P(f'What is shape number {n}?', SHAPE[M[n - 1]], 'RowN', M[:5] + [0] * (n - 5), say=f'Number {n} is a / □.', how='Say the pattern. Count to ' + str(n) + '.'),
         P(nm, SHAPE[(z * 3)[len(e)]], 'Row', e + [0], say='Next is a / □.', how=H)]
    s, t = R.sample(['cube', 'cone', 'sphere', 'cylinder'], 2)
    return q + [[f'{s}, {t}, {s}, {t}, {s}: next?', t]] if (c, d) != (a, b) else pattern()


def position():
    a, b, c = pick([1, 3, 4, 10], 3)
    d, e, f = pick([1, 3, 4, 10], 3)
    g, h = pick([1, 3, 4, 10], 2)
    s = one(('left', 0), ('right', 2))
    o = {'left': 'right', 'right': 'left'}
    L, M = [a, b, c], [d, e, f]
    u = one(0, 1)
    x = P(f'What is just {s[0]} of the {SHAPE[b]}?', SHAPE[L[s[1]]], 'RowJ', L, say='It is the / □.', how=f'Find the {SHAPE[b]}. Look {s[0]}.')
    y = P(f'Is the {SHAPE[g if u else h]} above or below the {SHAPE[h if u else g]}?', 'above' if u else 'below', 'Stack', g, h, say='It is / □.', how='Above is higher. Below is lower.')
    z = P(f'What is between the {SHAPE[d]} and the {SHAPE[f]}?', SHAPE[e], 'RowW', M, say='It is the / □.', how='Between is in the middle.')
    k = one(0, 1)
    w = P(f'Is the {SHAPE[M[2 * k]]} left or right of the {SHAPE[e]}?', 'right' if k else 'left', 'RowW', M, say='It is on the / □.', how=f'Find the {SHAPE[e]}.')
    return [x, y, z, w] if L != M else position()


YES, NO = [34, 24, 15, 6, 10, 4, 5], [16, 54, 13]


def match(c, l=0):
    y = 'yes' if l == 0 and c in YES else 'no'
    return P('Do both sides match?', y, 'Fold', c, l, say='□, / the sides ' + ('match.' if y == 'yes' else 'do not match.'), how='Fold on the line. Do the sides match?')


def symmetry():
    a, b = pick(YES, 2)
    c, (d, l) = one(16, 54), one((14, 1), (14, 2), (6, 1), (13, 0), (4, 1))
    return mix(match(a), match(c)) + mix(match(b), match(d, l))


def complete():
    a, b = pick([1, 2, 4, 5], 2)
    def m(n): return P('How many squares to color? □', n, 'Mirror', n, say='Both sides have / □ squares.' if n > 1 else 'Both sides have / □ square.', how='Count to the line. Count the same after it.')
    return [m(a)] + mix(match(one(*YES)), match(one(*NO))) + [m(b)]


D4 = ['up', 'right', 'down', 'left']


def moves():
    a, b, n, m = one(1, 3), one(0, 2), rng(1, 5), rng(1, 3)
    c, d = one(1, 3), one(0, 2)
    x, y = pick([1, 2, 3, 4], 1)[0], one(1, 2)
    if (c, d, x, y) == (3, 0, 2, 1):
        return moves()
    ga = (6, 2, 0 if a == 1 else 5, 1, [[a, n]])
    gb = (6, 4, 2, 3 if b == 0 else 0, [[b, m]])
    gc = (6, 3, 0 if c == 1 else 5, 2 if d == 0 else 0, [[c, x], [d, y]])
    s = lambda k, w: f'It moves / □ {"square" if k == 1 else "squares"} {w}.'  # noqa: E731
    return [P(f'How many squares to the {D4[a]}? □', n, 'Grid', *ga, say=s(n, D4[a]), how='Count the jumps, not the start.'), P('It moves to the star. Which way?', D4[b], 'Grid', *gb, say='It moves / □.', how='Go from the counter to the star.'),
            P(f'How many squares to the {D4[c]}? □', x, 'Grid', *gc, say=s(x, D4[c]), how=f'It goes {D4[c]} first.'), P(f'Then how many squares {D4[d]}? □', y, 'Grid', *gc, say=s(y, D4[d]), how=f'It goes {D4[d]} next.')]


def route():
    d, q = one(0, 1, 2, 3), one(1, -1)
    n, t, k = rng(1, 3), one(1, 3), rng(1, 3)
    f = one(0, 2)
    fw = one(1, 0)
    g = (6, 4, 2 if t == 1 else 3, 3, [[0, n], [t, k]], {'face': 0})
    e, p = one(0, 1, 2, 3), one(1, -1)
    h = (5, 4, 2, 0 if (f == 2) == bool(fw) else 3, [[f if fw else (f + 2) % 4, rng(1, 3)]], {'face': f})
    if h[4][0][0] == 0:
        h = (5, 4, 2, 3, h[4], h[5])
    else:
        h = (5, 4, 2, 0, h[4], h[5])
    return [P('Left turn or right turn?', 'right' if q > 0 else 'left', 'Turn', d, q, say='It is a / □ turn.', how='The way a clock goes: right.'), P('Forward or backward?', 'forward' if fw else 'backward', 'Grid', *h, say='It moves / □.', how='The arrow shows the way it faces.'),
            P('Then which turn: left or right?', 'right' if t == 1 else 'left', 'Grid', *g, say='It is a / □ turn.', how='Turn the way the path goes.'), P('Clockwise or counterclockwise?', 'clockwise' if p > 0 else 'counterclockwise', 'Turn', e, p, say='It turns / □.', how='Clockwise is the way a clock goes.')] if (d, q) != (e, p) else route()


def turning():
    a, b, c = [(one(0, 1, 2, 3), q) for q in mix(one(1, -1), one(2, -2), 4)]
    d, w = one(1, 2, 3), one((2, 'half'), (1, 'quarter'), (4, 'full'))
    N = {1: 'quarter', 2: 'half', 4: 'full'}
    L = [P('Full, half or quarter turn?', N[abs(q)], 'Turn', s, q, say='It is a / □ turn.', how='See how much of the circle it turns.') for s, q in (a, b, c)]
    t = {1: 'A quarter turn clockwise', 2: 'A half turn', 4: 'A full turn'}[w[0]]
    return L + [P(f'{t}. Which way?', D4[(d + w[0]) % 4], 'Turn', d, w[0], {'ask': 1, 'plain': 1}, say='It points / □.', how='Turn the first arrow.')]


def turn_pattern():
    def p(d, q, n): return [(d + i * q) % 4 for i in range(n)]
    def nx(d, q, n): return P('Which way is next?', D4[(d + n * q) % 4], 'Turns', p(d, q, n), say='The next one points / □.', how=f'It makes a {"half" if q == 2 else "quarter"} turn each time.')
    a, b, c, e = one(0, 1, 2, 3), one(1, 2, 3), one(0, 1, 2, 3), one(1, 2, 3)   # up and a quarter turn: the card
    q = one(1, 2)
    x = P('Half turns or quarter turns?', 'half' if q == 2 else 'quarter', 'Turns', p(e, q, 4), say='It is a / □ turn.', how='Half: it points the other way.')
    return [nx(a, 2, 3), nx(b, 1, 4), x, nx(c, 3, 4)]


SPEC.update({
    'g1-10s-and-1s-on-the-number-line-to-100': ('Numbers on a number line', ['g1Marks', [40, 50, 1, 47], [10, 20, 1, 16], [40, 50, 1, 44]], marks_ones, ['53']),
    'g1-10s-on-the-number-line-to-100': ('10s on the number line', ['g1Marks', [0, 100, 10, 60], [50, 100, 10, 80], [10, 60, 10, 40]], marks_tens, ['70']),
    'g1-estimate-numbers-on-a-number-line': ('About where is it?', ['g1About', [62], [68], [63]], about, []),
    'g1-count-objects-to-100-by-making-10s': ('Count by making 10s', ['g1Bundle', [36], [47], [23]], straws, ['5 groups of 10 and 4 more']),
    'g1-count-on-to-120': ('Count on to 120', ['next', [103, 1], [101, 1], [113, 1]], to_120, ['96, 97, 98, □', '11 tens and 3 ones']),
    'g1-count-in-2s-5s-and-10s': ('Count in 2s, 5s and 10s', ['next', [55, 5], [16, 2], [50, 5]], in_steps, ['60, 65, 70, □', '82, 72, 62, □']),
    'g1-count-in-3s': ('Count in 3s', ['next', [36, 3], [39, 3], [66, 3]], in_3s, ['63, 66, 69, □', '90, 87, 84, □']),
    'g1-recognise-tens-and-ones': ('Tens and ones', ['g1TO', [47], [36], [58]], lambda: tens_ones('blocks'), ['4 tens 5 ones']),
    'g1-use-a-place-value-chart': ('Tens and ones in a chart', ['g1TO', [53], [38], [25]], lambda: tens_ones('chart'), ['4 tens and 7 ones']),
    'g1-partition-numbers-to-100': ('Break apart into tens, ones', ['g1Break', [25], [38], [36]], lambda: tens_ones('parts'), ['74 = 70 + □', '5 tens and 8 ones']),
    'g1-write-numbers-to-100-in-expanded-form': ('Tens + ones', ['g1Break', [53], [64], [36]], lambda: tens_ones('plus'), ['68 = 60 + □', '7 + 60']),
    'g1-flexibly-partition-numbers-to-100': ('Break apart in another way', ['g1Flex', [35], [46], [57]], flex, ['53 = 50 + □', '53 = 40 + □']),
    'g1-compare-numbers': ('Compare numbers', ['cmp', [65, 25], [83, 87], [73, 37]], cmp_num, ['93 □ 39', '62 □ 69']),
    'g1-compare-objects': ('Who has more?', ['g1CmpAB', [23, 19], [34, 28], [28, 34]], cmp_obj, ['5 tens 3 ones □ 4 tens 7 ones', '53 □ 47']),
    'g1-order-objects-and-numbers': ('Order numbers', ['order', [[52, 37, 73]], [[45, 49, 47]], [[47, 74, 63]]], order3, []),
    'g1-write-numbers-to-100-in-words': ('Number words', ['g1Words', [47, 'forty', 'seven'], [62, 'sixty', 'two'], [38, 'thirty', 'eight']], words100, ['fifty-three = □']),
    'g1-numbers-to-20': ('Numbers to 20', ['teen', [4], [8], [6]], to20, ['10 + 1']),
    'g1-odd-and-even-numbers': ('Odd and even', ['g1Odd', [13], [9], [15]], odd_even, ['Is 18 odd or even?']),
    'g1-introduction-to-parts-and-whole': ('Parts and whole', ['g1PW', [8, 4], [9, 7], [7, 5]], whole, []),
    'g1-calculate-with-money': ('Add and take away money', ['g1Add', [10, 5, 'QR'], [5, 1, 'QR'], [10, 1, 'QR']], money_add, ['QR 4 + QR 5 = QR □', '30 dh − 22 dh = □ dh']),
    'g1-choose-notes-and-coins': ('Choose notes and coins', ['g1Pay', [25, 10], [10, 5, 1], [50, 1]], choose_coins, []),
    'g1-compare-amounts-of-money': ('Compare money', ['g1CmpM', [5, 67], [10, 90], [1, 80]], cmp_money, ['QR 8 □ 3 dh', 'QR 8 □ 30 dh']),
    'g1-count-money-pence-us-dollars-cents': ('Count dirhams', ['g1Dh', [[25, 10, 10, 1]], [[50, 25, 10]], [[25, 25, 5, 1]]], count_dh, []),
    'g1-count-money-pounds-notes-and-coins-us-dollars-cents': ('Count riyals', ['g1Qr', [[10, 10, 5, 1]], [[50, 10, 5]], [[10, 5, 5]]], count_qr, []),
    'g1-count-money-notes-and-coins-us-dollars-cents': ('100 dirhams make QR 1', ['g1Mix', [[10, 5], [50, 50]], [[5, 1], [25, 25, 25, 25]], [[10, 1], [50, 50]]], count_mix, []),
    'g1-count-money-pounds-and-pence': ('Riyals and dirhams', ['g1Both', [[5, 1], [10, 10, 1]], [[5, 1], [50, 25]], [[10, 1], [50, 25]]], count_both, []),
    'g1-find-change-us-dollars-cents': ('Find the change', ['g1Riyal', [28, 1], [45, 1], [37, 1]], change_, ['100 dh − 80 dh = □ dh']),
    'g1-make-a-pound': ('Make QR 1', ['g1Riyal', [46], [37], [68]], riyal, ['58 dh + □ dh = 100 dh', 'How many 10 dh coins make QR 1? □']),
    'g1-make-the-same-amount-us-dollars-cents': ('Same money, another way', ['g1Swap', [25, 5], [10, 5, 1], [50, 10]], same_money, []),
    'g1-two-step-problems-us-dollars-cents': ('Two steps with money', ['g1Two', [15, 12, 17], [20, 15, 10], [25, 10, 15]], two_step, ['30 + 15 − 20']),
    'g1-add-equal-groups': ('Add equal groups', ['g1AddEq', [3, 6], [4, 4], [5, 3]], add_equal, ['7 + 7', '4 + 4 + 4 + 4']),
    'g1-make-equal-groups': ('Equal groups', ['g1Eq', [3, 5], [2, 4], [4, 4]], equal_groups, []),
    'g1-recognise-equal-groups': ('Equal groups', ['g1Eq', [3, 5], [2, 4], [4, 4]], see_equal, []),
    'g1-introduce-the-multiplication-symbol': ('Groups of: the × sign', ['g1Times', [4, 3], [5, 4], [4, 6]], times_sign, ['3 × 4', '4 + 4 + 4 = □ × 4']),
    'g1-multiplication-sentences': ('Multiplication sentences', ['g1Times', [5, 3], [4, 5], [3, 6]], times_sentence, ['5 × 4', '3 × 4', '2 × 6', '4 × 3', '6 × 2']),
    'g1-use-arrays': ('Rows and columns', ['g1Array', [3, 5], [3, 4], [2, 6]], arrays, ['6 + 6 + 6', '3 × 6', '6 × 3']),
    'g1-the-2-times-table': ('Times 2', ['g1Times', [5, 2], [3, 2]], lambda: table(2, 2, 10, 6, 8, 5, 3), ['6 × 2', '□ × 2 = 16']),
    'g1-the-5-times-table': ('Times 5', ['g1Times', [4, 5], [5, 5]], lambda: table(5, 2, 10, 10, 3, 4, 5), ['10 × 5', '□ × 5 = 15']),
    'g1-the-10-times-table': ('Times 10', ['x10', [4], [3]], lambda: table(10, 2, 10, 9, 6, 4, 3), ['9 × 10', '6 × 10']),
    'g1-the-5-and-10-times-tables': ('Times 5 and times 10', ['g1FiveTen', [3]], five_ten, ['7 × 5', '7 × 10', '4 × 10 = □ × 5']),
    'g1-divide-by-10': ('Divide by 10', ['g1Jumps', [30, 10], [40, 10]], lambda: divide(10, 5, 10, 3, 4), ['50 ÷ 10', '100 ÷ 10']),
    'g1-divide-by-2': ('Divide by 2', ['g1Jumps', [12, 2], [8, 2]], lambda: divide(2, 8, 6, 4), ['16 ÷ 2']),
    'g1-divide-by-5': ('Divide by 5', ['g1Jumps', [30, 5], [20, 5]], lambda: divide(5, 7, 8, 6, 4) if R.random() < .5 else [['10 ÷ 5', '2'], ['□ × 5 = ' + str(5 * (n := one(3, 5, 9))), str(n)], *mix([f'{5 * n} ÷ 5', str(n)], ['How many 5s in 50? □', '10'])], ['35 ÷ 5', '40 ÷ 5']),
    'g1-make-equal-groups-grouping': ('Make groups: how many groups?', ['g1Ring', [15, 3], [20, 5], [20, 4]], grouping, ['12 ÷ 2']),
    'g1-make-equal-groups-sharing': ('Share into equal groups', ['g1Share', [15, 3], [16, 8], [20, 10]], sharing, ['18 ÷ 3']),
    'g1-count-in-fractions-up-to-a-whole': ('Count in fractions', ['g1CountF', [4], [3], [2]], count_frac, []),
    'g1-equal-and-unequal-parts': ('Equal or unequal parts', ['g1EqP', [3], [4], [2]], eq_parts, []),
    'g1-find-a-half': ('Find half of a number', ['g1Of', [1, 2, 8], [1, 2, 18]], lambda: frac_of(1, 2, [2, 4, 6, 10, 12, 16], 0), ['1/2 of 14 = □']),
    'g1-find-a-quarter': ('Find a fourth of a number', ['g1Of', [1, 4, 20], [1, 4, 12], [1, 4, 8], [1, 4, 16], [1, 4, 4]], lambda: frac_of(1, 4, [4, 8, 12, 16, 20], 24), ['1/4 of 24 = □']),
    'g1-find-a-third': ('Find a third of a number', ['g1Of', [1, 3, 15], [1, 3, 12], [1, 3, 9], [1, 3, 18], [1, 3, 6], [1, 3, 3]], lambda: frac_of(1, 3, [3, 6, 9, 12, 15, 18], 24), ['1/3 of 24 = □']),
    'g1-find-three-quarters': ('Find three fourths', ['g1Of', [3, 4, 12], [3, 4, 16], [3, 4, 20], [3, 4, 4]], lambda: frac_of(3, 4, [4, 12, 16, 20, 40]), ['3/4 of 8 = □']),
    'g1-find-the-whole': ('Find the whole', ['g1Whole', [4, 5], [3, 4], [4, 4]], find_whole, ['1/3 of □ = 5']),
    'g1-recognise-a-half': ('One half', ['g1Frac', [1, 2, 0]], see_half, []),
    'g1-recognise-a-third': ('One third', ['g1Frac', [1, 3, 0]], lambda: see_part(3), []),
    'g1-recognise-a-quarter': ('One fourth', ['g1Frac', [1, 4, 0]], lambda: see_part(4), []),
    'g1-recognise-three-quarters': ('Three fourths', ['g1Frac', [3, 4, 1]], see_34, []),
    'g1-unit-fractions': ('One part of the whole', ['g1Frac', [1, 4, 2]], unit_frac, []),
    'g1-non-unit-fractions': ('More than one part shaded', ['g1Frac', [3, 4, 1], [2, 5, 1]], non_unit, []),
    'g1-recognise-the-equivalence-of-a-half-and-two-quarters': ('1 half is 2 fourths', ['g1HalfQ', [8]], half_two_q, []),
    'g1-compare-lengths-and-heights': ('Compare lengths', ['g1Len', [7, 10], [6, 9], [8, 5]], lengths, ['11 cm □ 7 cm']),
    'g1-compare-lengths-with-a-string': ('Longer or shorter?', ['g1Str', [9, 4, 'shelf', 'desk'], [5, 9, 'shelf', 'desk']], string, []),
    'g1-order-lengths-and-heights': ('Shortest and longest', ['g1Ord', [[8, 5, 7]], [[6, 11, 9]]], order_len, []),
    'g1-measure-in-centimetres': ('Measure with cubes', ['g1Cubes', [5, 2], [7, 2]], lambda: cubes(1), []),
    'k-measure-length-using-objects': ('Measure with cubes', ['g1Cubes', [6, 2], [4, 2], [3, 2]], lambda: cubes(0), []),
    'g1-measure-in-metres': ('Measure in meters', ['g1Meters', [4]], meters, []),
    'g1-four-operations-with-lengths-and-heights': ('Add and take away cm', ['g1Add', [30, 40, 'cm'], [20, 30, 'cm'], [40, 50, 'cm']], with_cm, ['45 cm + 30 cm = □ cm']),
    'g1-compare-mass': ('Heavier or lighter?', ['g1Heavy', [2, 4, 'cup', 'can'], [4, 5, 'cup', 'can']], masses, []),
    'g1-measure-in-grams': ('Read the scale in grams', ['g1Dial', [34, 10, 2, 'g'], [58, 10, 2, 'g'], [76, 10, 2, 'g']], grams, []),
    'g1-measure-in-kilograms': ('Read the scale in kg', ['g1Dial', [15, 2, 1, 'kg'], [9, 2, 1, 'kg'], [17, 2, 1, 'kg']], kilos, []),
    'g1-four-operations-with-mass': ('Add and take away g and kg', ['g1Add', [20, 40, 'g'], [30, 40, 'g'], [10, 60, 'g']], with_mass, ['40 g + 50 g = □ g']),
    'g1-compare-volume-and-capacity': ('More water or less?', ['g1Vol', [4, 7], [3, 9]], volumes, []),
    'g1-measure-in-litres': ('Read the volume in liters', ['g1Jug', [2, 5, 1, 0, 'L', 0], [15, 20, 5, 0, 'L', 0]], liters, []),
    'g1-measure-in-millilitres': ('Read the volume in mL', ['g1Jug', [20, 100, 10, 5, 'mL', 20]], millis, []),
    'g1-four-operations-with-volume-and-capacity': ('Add and take away mL and L', ['g1Add', [20, 30, 'mL'], [40, 20, 'mL'], [30, 40, 'mL']], with_vol, ['50 mL + 35 mL = □ mL', '50 mL − 35 mL = □ mL', '4 bottles. Each is 2 L. Total: □ L']),
    'g1-temperature': ('Read the thermometer', ['g1Temp', [12, 50, 10, 2]], temps, []),
    'g1-o-clock-and-half-past': ('O’clock and half past', ['g1Clock', [2, 30], [7, 30], [10, 30], [4, 30], [11, 30]], oclock, []),
    'g1-quarter-past-and-quarter-to': ('Quarter past, quarter to', ['g1Clock', [4, 15], [8, 15], [3, 15], [1, 15], [6, 15]], quarter, []),
    'g1-tell-the-time-to-5-minutes': ('Minutes past, minutes to', ['g1Clock', [2, 10], [9, 25], [6, 10], [3, 5], [7, 20]], five_min, []),
    'g1-tell-time-past-the-hour': ('Minutes past the hour', ['g1Clock', [10, 5], [10, 20], [6, 20], [6, 10]], past_hour, []),
    'g1-tell-time-to-the-hour': ('Minutes to the hour', ['g1Clock', [6, 40], [4, 50], [4, 55]], before_hour, []),
    'g1-minutes-in-an-hour': ('Minutes in an hour', ['g1Hour', [20], [35]], minutes, []),
    'g1-hours-in-a-day': ('Hours in a day', ['g1Day', [8], [5]], hours, []),
    'g1-block-diagrams': ('Read a block diagram', ['g1Block', [['red', 'blue', 'green'], [7, 5, 3], 0, 1], [['red', 'blue', 'green'], [4, 6, 2], 1, 2], [['red', 'blue', 'green'], [8, 5, 4], 0, 2]], block, []),
    'g1-interpret-pictograms-1-1': ('Read a picture graph', ['g1Graph', [['cheese', 'egg', 'rice'], [7, 5, 3], 1, 'child', 0, 1], [['cheese', 'egg', 'rice'], [6, 4, 2], 1, 'child', 0, 1]], lambda: picto(1), []),
    'g1-interpret-pictograms-2-5-and-10': ('Read a picture graph', ['g1Graph', [['Ali', 'Omar', 'Majid'], [2, 4, 5], 2, 'goals', 2, 0], [['Ali', 'Omar', 'Majid'], [3, 1, 6], 2, 'goals', 2, 0]], lambda: picto(5), []),
    'g1-draw-pictograms-1-1': ('How many circles to draw?', ['g1Draw', [1, 8, 'votes'], [1, 3, 'votes']], draw_picto, ['1 circle = 1 vote. 8 votes = □ circles']),
    'g1-draw-pictograms-2-5-and-10': ('How many circles to draw?', ['g1Draw', [5, 25, 'votes'], [10, 30, 'votes']], draw_picto_n, []),
    'g1-tables': ('Read a table', ['g1Tab', [['soccer', 'tennis', 'running'], [16, 8, 3], 0, 1], [['soccer', 'tennis', 'running'], [14, 9, 2], 0, 1]], tables, []),
    'g1-make-tally-charts': ('Count tally marks', ['g1Tally', [17], [12]], tallies, []),
    'g1-count-sides-on-2d-shapes': ('Count the sides', ['g1Sides', [16], [15]], sides, []),
    'g1-count-vertices-on-2d-shapes': ('Count the vertices', ['g1Verts', [12], [7]], verts, []),
    'g1-count-edges-on-3d-shapes': ('Count the edges', ['g1Edges', [1], [4], [5], [2]], lambda: [solid_q(c, 'edges', EDGE) for c in mix(6, *pick([1, 2, 4, 5], 3))], []),
    'g1-count-faces-on-3d-shapes': ('Count the faces', ['g1Faces', [4], [3], [1], [5]], lambda: [solid_q(c, 'faces', FACE) for c in R.sample([1, 3, 4, 5, 7, 8], 4)], []),
    'g1-count-vertices-on-3d-shapes': ('Count the vertices', ['g1Verts3', [3], [1], [5], [2]], lambda: [solid_q(c, 'vertices', VERT) for c in mix(one(6, 7), 8, *pick([1, 2, 3, 5], 2))], []),
    'g1-draw-2d-shapes': ('Sides and vertices', ['g1Name', [6], [3], [14]], draw2d, ['5 straight sides. What shape?']),
    'g1-recognise-2d-and-3d-shapes': ('2D or 3D?', ['g1Flat', [4, 1]], names, []),
    'g1-sort-2d-shapes': ('Sort 2D shapes', ['g1Sort', [3, 5]], sort2, []),
    'g1-sort-3d-shapes': ('Sort 3D shapes', ['g1Sort3', []], sort3, []),
    'g1-compose-and-recompose-shapes': ('Put shapes together', ['g1Join', [5]], compose, []),
    'g1-make-patterns-with-2d-and-3d-shapes': ('What comes next?', ['g1Pat', [4, 1], [3, 1], [6, 3]], pattern, []),
    'g1-language-of-position': ('Left, right, above, below', ['g1Pos', [3, 6, 4], [1, 6, 3]], position, []),
    'g1-lines-of-symmetry-on-shapes': ('Do both sides match?', ['g1Fold', [8, 7]], symmetry, []),
    'g1-use-lines-of-symmetry-to-complete-shapes': ('Complete the shape', ['g1Mirror', [3]], complete, []),
    'g1-describe-movement': ('How does it move?', ['g1Move', [1, 4], [3, 3]], moves, []),
    'g1-describe-movement-and-turns': ('Moves and turns', ['g1LR', [1, 1], [3, 1]], route, []),
    'g1-describe-turns': ('Full, half, quarter turns', ['g1Turn', [0, 1], [3, 1]], turning, []),
    'g1-shape-patterns-with-turns': ('Patterns that turn', ['g1TurnP', [0, 1]], turn_pattern, []),
})

SKIP = {}
