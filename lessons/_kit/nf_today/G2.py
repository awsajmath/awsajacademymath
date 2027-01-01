"""Grade 2: today's skill first (see README.md). Cards and pictures that start with g2 are in lessons/player/nftoday-G2.js."""
from kit import R, add, bond, one, rng, sub

ACROSS = range(3, 10)


def smp(L, n): return R.sample(list(L), n)
def comma(n): return f'{n:,}'
def times(a, b): return [f'{a} × {b}', str(a * b)]
def div(w, d): return [f'{w} ÷ {d}', str(w // d)]
def sign(a, b): return '<' if a < b else '>' if a > b else '='


def pic(q, ans, n, v, say='', how=''):
    """a problem with a picture: the question ends with ?, then what stands beside the picture"""
    g = {'k': 'pic', 'n': n, 'v': v}
    if say:
        g['say'] = say
    if how:
        g['how'] = how
    return [q, str(ans), {'g': g}]


def nums(p):
    g = p[2]['g']
    return g['v'] if g['k'] == 'pic' else [g['h'], g['m']] if g['k'] == 'clock' else [g['n'], g['d']] if g['k'] == 'frac' else g.get('v', []) + g.get('c', [])


# how wide the letters of the board's font are (Andika bold), in hundredths of the letters' size
WIDE = {c: k / 100 for k, v in {27: ' ', 31: "il'", 32: ',', 33: 'j', 35: '.:', 38: '!’', 39: 'f', 43: 't', 44: '-', 49: 'r', 50: 'cJ', 51: 'sI', 52: 'z', 53: '?/¢', 54: 'evy', 55: 'L', 56: 'k', 57: 'o', 58: 'gx', 59: 'bqEF−+=×÷', 60: 'hp', 61: 'anuSZ0123456789$', 62: 'dPT', 67: 'RXY', 68: 'BC', 70: 'K', 72: 'GV', 73: 'ADOU', 74: 'H', 75: 'NQ', 77: 'w', 86: 'm', 91: 'M', 104: 'W'}.items() for c in v}


def wide(s):
    return sum(WIDE.get(c, .6) for c in s)


def fitted(p):
    """g2Fit makes the picture smaller when it would come up to the round's number: it needs the size of the words beside it"""
    if len(p) < 3 or p[2]['g']['k'] != 'pic':
        return p
    q, _, r = p[0].partition('?')
    r = r.strip()
    box = .3 + .85 * len(p[1]) if '/' not in p[1] else 1.5
    w = .35 + wide(r.replace('□', '')) + (box if '□' in r else 0) if r else 0
    g = p[2]['g']
    return [p[0], p[1], {'g': {**g, 'n': 'g2Fit', 'v': [round(.36 * wide(q + '?'), 2), round(w, 2), g['n'], *g['v']]}}]


def S(name, card, make, *no):
    """a lesson: no = the exit ticket's problems, text or the numbers of a picture. The card's first example is never a picture of the round."""
    ban = [x for x in no if isinstance(x, list)] + [card[1]]
    txt = {x for x in no if isinstance(x, str)}

    def f():
        for _ in range(3000):
            s = make()
            if not any(len(p) > 2 and any(b and nums(p)[:len(b)] == b for b in ban) for p in s) and not {p[0] for p in s if len(p) < 3} & txt and len({repr(p) for p in s}) == 4:
                return [fitted(x) for x in s]
        raise AssertionError('no set: ' + name)
    return (name, card, f, sorted(txt))


# ---- adding and subtracting
def num3(h, t, o): return rng(*h) * 100 + rng(*t) * 10 + rng(*o)


def pair(d, ok, lo=1, hi=8):
    """two d-digit numbers whose digits pass ok(ones a, ones b, tens a, tens b)"""
    while True:
        a, b = rng(10 ** (d - 1) + 1, 10 ** d - 1), rng(10 ** (d - 1) + 1, 10 ** d - 1)
        if a % 10 and b % 10 and ok(a % 10, b % 10, a // 10 % 10, b // 10 % 10):
            return a, b


def sums(ok, big=2):
    def f():
        L = []
        for d in [2] * (4 - big) + [3] * big:
            while True:
                a, b = pair(d, ok)
                if a + b < (100 if d == 2 else 800):
                    L.append(add(a, b))
                    break
        return L
    return f


def diffs(ok, big=2):
    def f():
        L = []
        for d in [2] * (4 - big) + [3] * big:
            while True:
                a, b = pair(d, ok)
                if a - b > (9 if d == 2 else 99):
                    L.append(sub(a, b))
                    break
        return L
    return f


def add_100():
    a, b = one((40, 70), (60, 90), (80, 50), (70, 60), (90, 40), (80, 70), (50, 90))
    c, d = one((30, 80), (70, 50), (90, 80), (60, 80), (90, 70))
    L = [add(a, b), add(c, d)]
    while len(L) < 4:
        x, y = pair(3, lambda o, p, t, u: o + p < 10 and t + u > 9)
        if x + y < 800:
            L.append(add(x, y))
    return L


def sub_100():
    L = [sub(one(110, 120, 130), one(40, 50, 60)), sub(one(140, 150, 160), one(70, 80, 90))]
    while len(L) < 4:
        x, y = pair(3, lambda o, p, t, u: o > p and t < u)
        if x - y > 99:
            L.append(sub(x, y))
    return L


def add_23():
    def p(ok):
        while True:
            a, b = rng(112, 689), rng(21, 78)
            o, q, t, u = a % 10, b % 10, a // 10 % 10, b // 10
            if o and q and ok(o + q > 9, t + u > 9):
                return add(a, b)
    return [p(lambda x, y: not x and not y), p(lambda x, y: not x and not y), p(lambda x, y: x and not y), p(lambda x, y: y and not x)]


def sub_23():
    def p(ok):
        while True:
            a, b = rng(131, 689), rng(21, 78)
            o, q, t, u = a % 10, b % 10, a // 10 % 10, b // 10
            if o and q and ok(o, q, t, u):
                return sub(a, b)
    return [p(lambda o, q, t, u: o > q and t > u), p(lambda o, q, t, u: o > q and t > u), p(lambda o, q, t, u: o < q and t > u), p(lambda o, q, t, u: o < q and t > u)]


def tens_across(s):
    def f():
        h = smp(range(1, 7), 4)
        o = [0, 0, rng(1, 9), rng(1, 9)]
        L = []
        for i in range(4):
            t, k = one((7, 5), (8, 4), (6, 7), (9, 3), (8, 6), (7, 6), (5, 8)) if s == '+' else one((3, 6), (2, 5), (4, 7), (2, 6), (3, 8), (1, 4), (4, 8))
            n = h[i] * 100 + t * 10 + o[i]
            L.append(add(n, k * 10) if s == '+' else sub(n, k * 10))
        return L
    return f


def ones_across(s):
    def one1(big):
        t = rng(2, 8) * 10 + (rng(1, 7) * 100 if big else 0)
        if s == '+':
            o = rng(4, 9)
            b = rng(11 - o, 9)
            return add(t + o, b)
        o = rng(1, 6)
        return sub(t + o, rng(o + 1, 9))
    return lambda: [one1(0), one1(0), one1(1), one1(1)]


def place(p):
    """1s, 10s or 100s: only one digit changes"""
    def f():
        def q(w):
            while True:
                n, d = rng(112, 879), rng(2, 6)
                x = n // p % 10
                if '0' not in str(n) and (x + d < 10 if w else x - d > 0):
                    return add(n, d * p) if w else sub(n, d * p)
        return [q(1), q(1), q(0), q(0)]
    return f


def ones_place():
    n, d = one((5, 2), (4, 3), (6, 2), (3, 5), (6, 3))
    t, h = rng(2, 8) * 10, rng(1, 6) * 100
    return [add(t + n, d), add(h + t + n, d)] + place(1)()[2:]


def jumps():
    def p(s):
        while True:
            a, b = rng(21, 89), one(12, 13, 14, 15, 21, 22, 23, 24, 25, 31, 32, 34, 35)
            if s == '+' and a + b < 100 and a % 10 + b % 10 < 10:
                return add(a, b)
            if s == '−' and a - b > 9 and a % 10 >= b % 10:
                return sub(a, b)
    return [p('+'), p('+'), p('−'), p('−')]


def many():
    def p(n):
        while True:
            L = [rng(1, 4) * 10 + rng(1, 6) for _ in range(n)]
            if 40 < sum(L) < 100:
                return [' + '.join(map(str, L)), str(sum(L))]
    return [p(3), p(3), p(3), p(4)]


def bonds_tens(sub_too):
    def f():
        a, b = one((2, 4), (3, 2), (5, 3), (4, 4), (6, 2), (1, 7), (6, 3), (3, 4), (5, 2))
        c, d = one((9, 2), (8, 5), (7, 3), (9, 6), (8, 3), (6, 4), (7, 5), (9, 5))
        return [add(a * 10, b * 10), add(a * 100, b * 100), sub(c * 10, d * 10), sub(c * 100, d * 100)]
    return f


def to100():
    a = smp([x for x in range(12, 95) if x % 10], 4)
    return [bond(a[0], 100), bond(a[1], 100), bond(a[2], 100, 1), bond(a[3], 100, 2)]


def kilo(u, U, first):
    def f():
        a = smp([100, 200, 300, 700, 800, 900], 2)
        b = smp([150, 250, 350, 450, 550, 650, 750, 850], 1)
        return [[f'{a[0]} {u} + □ {u} = 1 {U}', str(1000 - a[0])], [f'{a[1]} {u} + □ {u} = 1 {U}', str(1000 - a[1])], [f'{b[0]} {u} + □ {u} = 1 {U}', str(1000 - b[0])], one(*first)]
    return f


def inverse():
    a, b = one((5, 8), (7, 6), (9, 4), (8, 7), (6, 9), (3, 8), (9, 5))
    c, d = one((33, 25), (24, 41), (52, 16), (31, 47), (45, 23), (62, 14))
    e, f = one((39, 43), (28, 35), (47, 26), (56, 38), (19, 45))
    return [add(a, b), sub(a + b, b), [f'□ + {d} = {c + d}', str(c)], [f'If {e} + {f} = {e + f}, then {e + f} − {f} = □', str(e)]]


def connect():
    a, b = one((5, 3), (4, 5), (7, 3), (2, 6), (8, 2), (3, 6), (5, 5))
    c, d = one((9, 4), (8, 6), (7, 3), (9, 5), (10, 4), (10, 7))
    return [add(a * 10, b * 10), add(a * 100, b * 100), sub(c * 10, d * 10), [f'{a * 100} + □ = {(a + b) * 100}', str(b * 100)]]


def estimate():
    def n3(): return rng(1, 8) * 100 + one(-4, -3, -2, -1, 1, 2, 3, 4) + 100   # nearest 10 and nearest 100 give the same number
    def n2(): return rng(2, 6) * 10 + one(-2, -1, 1, 2)
    def r(x): return round(x / 100) * 100 if x > 99 else round(x / 10) * 10
    a, b, c, d, e, f = n3(), n2(), n3(), n2(), n3(), n3()
    if max(a, c, e, f) > 830 or e == f or r(e) <= r(f):
        return estimate()
    return [[f'Nearest 10: {a} + {b} is about □', str(r(a) + r(b))], [f'Nearest 10: {c} − {d} is about □', str(r(c) - r(d))], [f'Nearest 10: {e} + {f} is about □', str(r(e) + r(f))] if r(e) + r(f) < 1000 else [f'Nearest 10: {e} + {b} is about □', str(r(e) + r(b))], [f'Nearest 10: {e} − {f} is about □', str(r(e) - r(f))]]


def fast20():
    a = one(9, 8)
    n = rng(5, 8)
    s = one((2, 9), (3, 8), (4, 7), (3, 9), (4, 8))
    return [add(a, rng(4, 6)), add(n, n + 1), add(*s), add(9 if a == 8 else 8, rng(3, 7))]


def think20():
    w = smp(range(11, 18), 4)
    return [sub(x, rng(x - 9, 9)) for x in w]


def pattern():
    n = one(444, 333, 222, 555)
    d = one(2, 3, 4)
    x = rng(12, 84) * 10 + rng(1, 9)
    while x // 10 % 10 > 4 or x // 10 % 10 == 0:
        x = rng(12, 84) * 10 + rng(1, 9)
    y = rng(12, 84) * 10 + rng(1, 9)
    while y // 10 % 10 < 5:
        y = rng(12, 84) * 10 + rng(1, 9)
    m, p = one((20, 1), (30, 1), (200, 2), (100, 2), (4, 0), (3, 0), (300, 2))
    return [add(n, d * 10), add(n, d * 100), pic('What comes out? □', x + 50, 'g2Machine', [x, '+ 50', '?'], 'The number out / is □.', 'Add 50 to the number in.'),
            pic('What went in? □', y - 50, 'g2Machine', ['?', '+ 50', y], 'The number in / is □.', 'Go back: subtract 50.')]


# ---- word problems with bars
def story(a, b, w):
    """a question under a bar: a total, a part left"""
    return pic(w, a + b, 'g2Whole', ['?', [a, b]], 'The whole / is □.', 'The whole is missing. Add.')


def left(w, a, q):
    return pic(q, w - a, 'g2Whole', [w, [a, '?'], [a, w - a]], 'The other part / is □.', 'A part is missing. Subtract.')


NAMES = ['Ali', 'Sara', 'Omar', 'Noor', 'Reem', 'Saad', 'Dana', 'Hamad']


def two(lo=12, hi=48): return rng(lo, hi), rng(lo, hi)


def one_step():
    def sm():
        while True:
            a, b = two(13, 58)
            if 30 < a + b < 100 and a != b:
                return a, b
    a, b = sm()
    c, d = sm()
    e, f = sm()
    g, h = sm()
    x = smp([(f'{a} red apples. {b} green apples. Total? □', 'a'), (f'{a} children. {b} more come. How many? □', 'a'), (f'{a} points, then {b} points. Total? □', 'a'), (f'{a} dates. {b} more dates. How many? □', 'a')], 1)[0][0]
    y = one(f'{c} girls. {d} boys. How many children? □', f'{c} red beads. {d} blue beads. Total? □', f'{c} books. {d} more books. How many? □')
    w, v = e + f, g + h
    z = one(f'{w} balloons. {e} pop. How many are left? □', f'{w} fish. {e} are sold. How many left? □', f'{w} cookies. {e} are sold. How many left? □')
    u = one(f'{v} children. {g} are girls. How many boys? □', f'{v} cars. {g} drive away. How many left? □', f'{v} riyals. {g} are spent. How many left? □')
    return [story(a, b, x), left(w, e, z), story(c, d, y), left(v, g, u)]


def cmp_bar(q, n1, n2, a, b, hide):
    d = b - a
    ans = {'d': d, 'b': b, 'a': a}[hide]
    v = [n1, n2, '?' if hide == 'a' else a, '?' if hide == 'b' else b, '?' if hide == 'd' else d, a, b]
    return pic(q, ans, 'g2Cmp', v, {'d': 'The difference / is □.', 'b': 'The long one / is □.', 'a': 'The short one / is □.'}[hide], 'Longer or more: add.' if hide == 'b' else 'The gap is missing. Subtract.' if hide == 'd' else 'Shorter or less: subtract.')


def bars2(w):
    """longer by / shorter by"""
    def f():
        L = []
        cs = smp(['rope', 'ribbon', 'stick', 'scarf', 'belt', 'string'], 6)
        for i, h in enumerate(['d', 'd', 'b' if w == 'longer' else 'a', 'b' if w == 'longer' else 'a']):
            u = one('cm', 'in')
            un = 'inches' if u == 'in' else u
            while True:
                a, b = rng(11, 48), rng(25, 85)
                if 6 < b - a < 40 and b / a < 2.8 and (i or a % 10 <= b % 10):
                    break
            n1, n2 = cs[i], cs[i + 1]
            q = {'d': f'How much {w} is the {n2 if w == "longer" else n1}? □ {u}', 'b': f'The {n2} is {b - a} {un} longer. How long? □ {u}', 'a': f'The {n1} is {b - a} {un} shorter. How long? □ {u}'}[h]
            L.append(cmp_bar(q, n1, n2, a, b, h))
        return L
    return f


def decide():
    while True:
        a, b = two(24, 68)
        c, d = two(18, 48)
        w = c + d
        e, g = rng(14, 38), rng(12, 29)
        if a + b < 100 and w > 45 and c != d:
            break
    n = smp(NAMES, 2)
    return [story(a, b, f'{n[0]} scores {a}, then {b}. Total? □'), left(w, c, f'{w} cookies. {c} are sold. How many left? □'),
            cmp_bar(f'{n[1]} has {g} more than {n[0]}. How many? □', n[0], n[1], e, e + g, 'b'), cmp_bar(f'{n[0]} has {g} less than {n[1]}. How many? □', n[0], n[1], e + 7, e + 7 + g, 'a')]


def two_step():
    def p(s1, s2):
        while True:
            a, b, c = rng(24, 58), rng(8, 26), rng(8, 26)
            m = a + b if s1 == '+' else a - b
            z = m + c if s2 == '+' else m - c
            if m > 9 and 9 < z < 95 and b != c:
                return a, b, c, z
    a, b, c, z = p('+', '−')
    d, e, f, y = p('−', '−')
    g, h, i, x = p('−', '+')
    j, k, m, w = p('+', '−')
    return [[f'{a} on a bus. {b} get on. {c} get off. Now: □', str(z)], [f'{d} apples. {e} sold. {f} sold. Left: □', str(y)],
            [f'{g} books. {h} taken. {i} put back. Now: □', str(x)], [f'{j} shells. {k} more. {m} given away. Now: □', str(w)]]


# ---- numbers to 1,000
def dig3(zero=0):
    while True:
        n = rng(121, 889)
        if '0' not in str(n) or zero and n % 100 // 10 == 0 and n % 10:
            return n


def tens_in():
    a, b, c = smp([2, 3, 4, 5, 7, 8, 9], 3)
    h = rng(2, 5)
    return [pic('What number is shown? □', h * 100, 'g2Base', [h, 0, 0], 'The number / is □.', 'Count by 100s.'), [f'{a * 100} = □ tens', str(a * 10)], [f'{b * 100} = □ tens', str(b * 10)], [f'{c * 10} tens = □', str(c * 100)]]


def shown(n, name='g2Counters'):
    return pic('What number is shown? □', n, name, [n // 100, n // 10 % 10, n % 10], 'The number / is □.', 'Count the hundreds, the tens, the ones.')


def hto():
    a, b, c, d = [dig3() for _ in range(4)]
    return [shown(a), [f'{b // 100} hundreds {b // 10 % 10} tens {b % 10} ones = □', str(b)], [f'{c // 100 * 100} + {c % 100 // 10 * 10} + {c % 10} = □', str(c)], shown(d)] if b // 100 > 1 and min(b // 10 % 10, b % 10) > 1 else hto()


def show1000():
    def n(z=0): return rng(1, 4) * 100 + (0 if z else rng(1, 7) * 10) + rng(1, 9)
    b = dig3()
    while min(int(x) for x in str(b)) < 2:
        b = dig3()
    return [shown(n(), 'g2Base'), shown(n(), 'g2Base'), [f'{b // 100} hundreds {b // 10 % 10} tens {b % 10} ones = □', str(b)], shown(n(1), 'g2Base')]


def show100():
    def p(): return rng(2, 7), rng(2, 9)
    (a, b), (c, d), (e, f), (g, h) = [p() for _ in range(4)]
    q = 'What number is shown? □'
    return [pic(q, 10 * a + b, 'blocks', [a, b], 'The number / is □.', 'Count the tens. Then the ones.'), [f'{c} tens and {d} ones = □', str(10 * c + d)], pic(q, 10 * e + f, 'blocks', [e, f], 'The number / is □.', 'Count the tens. Then the ones.'), [f'{10 * g + h} = □ tens and {h} ones', str(g)]]


def expand():
    def p(n, i):
        v = [n // 100 * 100, n // 10 % 10 * 10, n % 10]
        w = [str(x) for x in v if x]
        a = str(v[i])
        return [f'{n} = ' + ' + '.join('□' if x == a else x for x in w), a]
    return [p(dig3(), 0), p(dig3(), 1), p(dig3(), 2), p(rng(2, 8) * 100 + rng(2, 9), 2)]


def expand100():
    n = smp([x for x in range(23, 98) if x % 10], 4)
    return [[f'{n[0]} = {n[0] // 10 * 10} + □', str(n[0] % 10)], [f'{n[1]} = □ + {n[1] % 10}', str(n[1] // 10 * 10)], [f'{n[2]} = {n[2] // 10 * 10 - 10} + □', str(n[2] % 10 + 10)], [f'{n[3]} = {n[3] // 10 * 10 - 10} + □', str(n[3] % 10 + 10)]]


def flexible():
    def n(): return rng(2, 6) * 100 + rng(2, 8) * 10 + rng(1, 8)
    a, b, c = n(), n(), n()
    d = rng(11, 19)
    h, t, o = b // 100, b // 10 % 10, b % 10
    return [[f'{d} tens = □', str(d * 10)], [f'{a} = {a // 100 * 100 - 100} + □ + {a % 10}', str(100 + a % 100 // 10 * 10)], [f'{b} = {h * 100} + {t * 10 - 10} + □', str(o + 10)], [f'{c} = {c // 100 * 100 - 100} + □ + {c % 10}', str(100 + c % 100 // 10 * 10)]]


W1 = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
W10 = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()


def words(n):
    h, r = n // 100, n % 100
    s = W1[r] if r < 20 else W10[r // 10] + ('-' + W1[r % 10] if r % 10 else '')
    return (W1[h] + ' hundred ' if h else '') + s


def read1000():
    a = rng(2, 6) * 100 + one(12, 14, 15, 16, 18, 19)
    b, c = dig3(), dig3()
    d = rng(2, 8) * 100 + rng(2, 9)
    return [[f'{c // 100 * 100} + {c % 100 // 10 * 10} + {c % 10} = □', str(c)], [f'{words(b)} = □', str(b)], [f'{words(a)} = □', str(a)], [f'{words(d)} = □', str(d)]]


def compare3():
    h, h2 = smp(range(2, 9), 2)
    a = [h * 100 + rng(11, 99), h2 * 100 + rng(11, 99)]
    t, u = smp(range(1, 9), 2)
    k = rng(2, 9) * 100
    b = [k + t * 10 + rng(1, 9), k + u * 10 + rng(1, 9)]
    o, p = smp(range(1, 9), 2)
    m = rng(2, 9) * 100 + rng(1, 9) * 10
    n = rng(3, 9)
    c = [m + o, m + p]
    d = [n * 100 + rng(1, 9), n * 100 + rng(2, 9) * 10]
    R.shuffle(d)
    return [[f'{x} □ {y}', sign(x, y)] for x, y in (a, b, c, d)]


def order3():
    def tri(k):
        h = rng(2, 8)
        if k == 0:
            L = [x * 100 + rng(11, 98) for x in smp(range(1, 10), 3)]
        elif k == 1:
            L = [h * 100 + t * 10 + rng(1, 9) for t in smp(range(1, 10), 3)]
        else:
            a, b = smp(range(1, 10), 2)
            L = [h * 100 + a * 10 + b, h * 100 + b * 10 + a, rng(h + 1, 9) * 100 + a * 10 + b]
        R.shuffle(L)
        return L
    a, b, c, d = tri(0), tri(1), tri(2), tri(1)
    return [['Smallest: ' + ', '.join(map(str, a)), str(min(a))], ['Greatest: ' + ', '.join(map(str, b)), str(max(b))], ['Smallest: ' + ', '.join(map(str, c)), str(min(c))], ['Greatest: ' + ', '.join(map(str, d)), str(max(d))]]


def more_less():
    n = [dig3() for _ in range(3)]
    e = one(rng(2, 8) * 100 + rng(2, 9), rng(2, 8) * 100 + 90 + rng(1, 8))
    w = one('more', 'less')
    q = lambda p, w, x: [f'{p} {w} than {x}', str(x + (p if w == 'more' else -p))]
    return [q(1, one('more', 'less'), n[0]), q(10, one('more', 'less') if 10 < n[1] % 100 < 90 else 'more' if n[1] % 100 < 20 else 'less', n[1]), q(100, one('more', 'less'), n[2]), q(10, 'more' if e % 100 > 89 else 'less', e)]


def seqs(L):
    """L: (start, jump) -> count on or back"""
    return [[f'{a}, {a + j}, {a + 2 * j}, □', str(a + 3 * j)] for a, j in L]


def count50():
    a = smp([50, 100, 200, 250, 300, 400, 450, 500, 550, 600], 2)
    b = smp([950, 900, 800, 750, 700, 600, 500, 450], 2)
    return seqs([(min(a), 50), (max(a), 50), (max(b), -50), (min(b), -50)])


def count2510():
    a, b, c, d = rng(3, 9) * 2, rng(2, 14) * 5, rng(11, 59), rng(41, 99)
    return seqs([(a, 2), (b, 5), (c, 10), (d, -10)])


NL_ARROW = 'What number is at the arrow? □'


def nl(lo, hi, n, i, show=(), q=NL_ARROW):
    """a number line with labels at both ends and at show; the arrow is at mark i"""
    st = (hi - lo) / n
    lab = {str(k): comma(int(lo + k * st)) for k in (0, *show, n)}
    return pic(q, int(lo + i * st), 'g2Nl', [n, lab, i], 'The number / is □.', f'Each part is {int(st)}.' if i == int(i) else 'The arrow is halfway between two numbers.')


def interval(lo, hi, n):
    return pic('Each part is worth how much? □', (hi - lo) // n, 'g2Nl', [n, {'0': comma(lo), str(n): comma(hi)}, None, 0], 'Each part / is □.', f'{comma(hi - lo)} ÷ {n} = {(hi - lo) // n}.')


def line1000():
    a = one(2, 3, 4, 6, 7, 8)
    lo = rng(1, 8) * 100
    return [nl(0, 1000, 10, a, (5,)), nl(lo, lo + 100, 2, 1), interval(*one((0, 500, 10), (0, 500, 5), (0, 200, 4), (200, 400, 4), (0, 400, 4), (300, 400, 10))), nl(lo + 100 if lo < 800 else 100, lo + 200 if lo < 800 else 200, 10, one(3, 4, 6, 7, 8))]


def line100():
    lo, hi, n = one((0, 40, 4), (0, 60, 6), (20, 40, 4), (0, 20, 10), (0, 30, 6), (10, 50, 4), (0, 80, 8))
    a, b, c = one((0, 20, 10), (0, 40, 4), (0, 20, 4), (0, 60, 6), (0, 100, 10), (20, 40, 4), (0, 25, 5))
    if (lo, hi, n) == (a, b, c):
        return line100()
    return [nl(0, 100, 10, rng(2, 8)), interval(a, b, c), nl(lo, hi, n, rng(1, n - 1)), nl(0, 100, 10, rng(2, 8) + .5, (5,))]


def scales():
    a, b, c = one((0, 100, 4), (0, 200, 5), (0, 100, 10), (0, 200, 4), (0, 200, 10), (0, 50, 5))
    d = one((0, 100, 5), (0, 200, 4), (0, 100, 4), (0, 200, 10))
    return [interval(a, b, c), nl(0, 100, 10, rng(2, 9)), nl(*d, rng(1, d[2] - 1)), interval(*one((0, 60, 6), (0, 80, 4), (0, 40, 4), (0, 60, 3), (0, 80, 8), (0, 100, 2)))]


def near1000():
    def q(n):
        lo = n // 100 * 100
        return [f'Is {n} closer to {lo} or {comma(lo + 100)}? □', comma(lo if n % 100 < 50 else lo + 100)]
    k = smp(range(1, 10), 4)
    return [q(k[0] * 100 + one(8, 12, 20, 85, 91)), nl(0, 1000, 10, k[1] + .5 if k[1] < 9 else 3.5, (5,)), q(k[2] * 100 + one(28, 36, 64, 72)), q(k[3] * 100 + one(41, 43, 57, 58))]


# ---- multiples, equal groups, times and divide
def yes_no(q, n, d):
    return pic(q, 'yes' if n % d == 0 else 'no', 'g2Chips', [n], 'The answer / is □.', {2: 'Look at the ones: 0, 2, 4, 6 or 8.', 5: 'Look at the ones: 0 or 5.', 10: 'Look at the ones: 0.'}[d])


def mult10():
    a, b = smp(range(12, 30), 2)
    c = rng(3, 14) * 10
    return seqs([(c, 10)]) + [times(a, 10), [f'{b} tens = □', str(b * 10)], yes_no('Multiple of 10: yes or no?', one(rng(3, 60) * 10, rng(3, 60) * 10 + rng(1, 9), 501, 105), 10)]


def mult2():
    a, b, c = rng(7, 40) * 2, rng(50, 160) * 2, rng(24, 48) * 2
    return seqs([(a, 2), (c, -2)]) + [[f'The next multiple of 2 after {b} is □', str(b + 2)], yes_no('Multiple of 2: yes or no?', rng(51, 499), 2)]


def mult510():
    a, b = rng(3, 9), rng(3, 9)
    return [times(a, 5), times(b, 10), seqs([(rng(4, 14) * 5, 5)])[0], yes_no(*one(('Multiple of 5: yes or no?', rng(6, 99), 5), ('Multiple of 10: yes or no?', rng(6, 19) * 5, 10)))]


def group(n, c, q='How many altogether? □'):
    return pic(q, n * c, 'g2Groups', [n, c], f'{n} groups of {c} / is □.', f'Count by {c}s.')


def equal():
    p = smp([(3, 4), (4, 2), (2, 5), (3, 5), (5, 2), (4, 5), (3, 3), (5, 3), (2, 6), (4, 4), (3, 6), (6, 2), (2, 4)], 4)
    (a, b), (c, d), (e, f), (g, h) = p
    return [group(a, b), [' + '.join([str(d)] * c) + ' = □', str(c * d)], [f'{e} groups of {f} = □', str(e * f)], group(g, h)]


def groups1():
    p = smp([(3, 4), (4, 2), (2, 5), (3, 5), (5, 2), (2, 3), (3, 3), (5, 3), (2, 6), (4, 3), (3, 2), (6, 2)], 4)
    q = lambda n, c, w: pic('How many groups? □' if w else 'How many in each group? □', n if w else c, 'g2Groups', [n, c], 'There are □ groups.' if w else 'There are / □ in each group.', 'Count the circles.' if w else 'Count the dots in 1 circle.')
    return [q(*p[0], 1), q(*p[1], 0), q(*p[2], 1), q(*p[3], 0)]


def addgroups():
    p = smp([(3, 4), (4, 2), (2, 5), (3, 5), (5, 2), (3, 6), (3, 3), (5, 3), (2, 6), (2, 8), (3, 2), (4, 5), (2, 9), (3, 10)], 4)
    s = lambda n, c: [' + '.join([str(c)] * n) + ' = □', str(n * c)]
    return [group(*p[0]) if p[0][1] < 7 else s(*p[0]), s(*p[1]), [f'{p[2][0]} groups of {p[2][1]} = □', str(p[2][0] * p[2][1])], s(*p[3])]


def array(r, c, q='How many altogether? □', a=None, sq=0):
    say = {'How many altogether? □': f'{r} rows of {c} / is □.', 'How many squares? □': f'{r} rows of {c} squares / is □.', 'How many rows? □': 'There are / □ rows.', 'How many in each row? □': 'There are / □ in each row.', 'How many columns? □': 'There are / □ columns.'}[q]
    return pic(q, r * c if a is None else a, 'dots', [r, c, '#8FC3F2', 1] if sq else [r, c], say, 'Rows go across. Columns go up and down.' if a else 'Add the rows.')


def arrays():
    p = smp([(3, 4), (2, 5), (3, 5), (4, 5), (2, 6), (3, 6), (2, 3), (3, 3), (4, 2), (5, 2), (4, 3)], 4)
    (a, b), (c, d), (e, f), (g, h) = p
    return [array(a, b, 'How many rows? □', a), array(c, d), array(e, f, 'How many columns? □', f), [f'{g} rows of {h} = □', str(g * h)]]


def arrays2():
    p = smp([(3, 4), (2, 5), (3, 5), (4, 5), (2, 6), (3, 6), (2, 10), (3, 10), (5, 2), (4, 3), (2, 7), (5, 4)], 4)
    (a, b), (c, d), (e, f), (g, h) = p
    return [array(a, b), [f'{c} rows of {d} = □', str(c * d)], [f'{e} × {f} = {f} × □', str(e)], array(g, h)]


def squares():
    p = smp([(2, 4), (3, 4), (2, 5), (4, 5), (3, 6), (2, 6), (3, 3), (4, 4), (2, 3), (4, 3), (5, 5), (4, 6)], 4)
    return [array(*p[0], 'How many rows? □', p[0][0], 1), array(*p[1], 'How many squares? □', None, 1), array(*p[2], 'How many in each row? □', p[2][1], 1), array(*p[3], 'How many squares? □', None, 1)]


def tab_x(n, lo=2, hi=10):
    def f():
        a = sorted(smp(range(lo, hi + 1), 4))
        a = [a[0], a[2], a[1], a[3]]
        return [times(a[0], n), times(a[1], n), times(n, a[2]), times(a[3], n)]
    return f


def tab_d(n):
    def f():
        a = sorted(smp(range(2, 13 if n < 8 else 11), 4))
        return [div(a[0] * n, n), div(a[2] * n, n), div(a[1] * n, n), [f'□ × {n} = {a[3] * n}', str(a[3])]]
    return f


def tab_xd(n):
    def f():
        a = smp(range(3, 13 if n < 8 else 11), 4)
        return [times(a[0], n), div(a[1] * n, n), times(n, a[2]) if a[2] != n else times(a[2], n), div(a[3] * n, n)]
    return f


def t248():
    n = one(3, 4, 7, 8, 9, 10)
    w = one(3, 4, 5, 6)
    return [times(n, 2), times(n, 4), times(n, 8), div(w * 8, 8)]


def share():
    p = smp([(15, 5), (12, 3), (14, 2), (10, 5), (12, 4), (16, 2), (20, 5), (18, 3), (16, 4), (9, 3), (8, 2), (24, 4)], 4)
    (a, b), (c, d), (e, f), (g, h) = p
    return [[f'Share {a} into {b} groups. Each: □', str(a // b)], [f'{c} into groups of {d}. Groups: □', str(c // d)], div(e, f), div(g, h)]


def linked():
    a, b = one((3, 4), (2, 6), (3, 5), (2, 7), (4, 5), (3, 6), (2, 9), (3, 8), (4, 6), (5, 7))
    c, d = one((3, 2), (4, 2), (5, 2), (3, 3), (4, 3), (6, 2), (5, 3))
    return [times(a, b), div(a * b, a), div(a * b, b), div(c * d * 10, c)]


def related_x():
    a, b = one((3, 2), (4, 3), (5, 7), (2, 6), (3, 5), (5, 4), (2, 8), (3, 4), (5, 6))
    c, d = one((2, 7), (3, 3), (5, 3), (4, 5), (3, 6), (2, 9), (5, 8), (4, 4))
    return [times(a, b), times(a, b * 10), div(c * d, c), div(c * d * 10, c)]


def cmp_x():
    def row(a, b, c, d): return [f'{a} × {b} □ {c} × {d}', sign(a * b, c * d)]
    a, b = smp([2, 3, 4, 5, 6, 8, 10], 2)
    c, d = smp([3, 4, 5, 6, 7, 8], 2)
    m = one(2, 3, 4, 5)
    e, f = smp([2, 3, 5, 6, 7, 9], 2)
    k = one(2, 5, 10)
    w, x, y = one((15, 3, 5), (12, 3, 4), (20, 4, 5), (30, 5, 10), (24, 3, 4), (12, 4, 2), (20, 5, 2))
    if R.random() < .5:
        x, y = y, x
    return [row(a, b, b, a), row(m, c, m, d), row(e, k, f, k), [f'{w} ÷ {x} □ {w} ÷ {y}', sign(w // x, w // y)]]


def x21(ex):
    def f():
        P = [(n, m) for n in range(12, 48) for m in (2, 3, 4, 5) if n % 10 and ((n % 10 * m > 9 and n * m < 190) if ex else (n % 10 * m < 10 and n // 10 * m < 10))]
        a = sorted(smp([p for p in P if not ex or p[0] < 30], 3), key=lambda p: p[0] * p[1])
        c = one(*P)
        L = [times(rng(2, 4) * 10, 2) if not ex else times(one(20, 30, 40), one(3, 4)), times(*a[0]), times(*a[1]), times(*(a[2] if ex else c))]
        return L if len({x[0] for x in L}) == 4 else f()
    return f


def d21(ex):
    def f():
        P = [(q * d, d) for d in (2, 3, 4) for q in range(11, 33) if q * d < 100 and q % 10 and ((q * d // 10 % d and q * d % 10) if ex else (q * d // 10 % d == 0 and q % 10 * d < 10 and q * d // 10 < 10))]
        a = smp(P, 3)
        a.sort()
        return [div(one(30, 60, 90), 3) if R.random() < .5 else div(one(40, 80), 4)] + [div(*x) for x in a]
    return f


def rem():
    def p():
        d = rng(2, 5)
        q, r = rng(2, 6), rng(1, d - 1)
        return q * d + r, d
    L = [p() for _ in range(4)]
    L.sort()
    return [[f'{w} ÷ {d} = {w // d} r □', str(w % d)] if i % 2 == 0 else [f'{w} ÷ {d} = □ r {w % d}', str(w // d)] for i, (w, d) in enumerate(L)]


def double_half():
    a, b = sorted(smp([3, 5, 6, 7, 9, 10], 2))
    c, d = sorted(smp([6, 8, 10, 12, 14, 18, 20], 2))
    return [[f'Double {a}', str(2 * a)], [f'Half of {c}', str(c // 2)], [f'Double {b}', str(2 * b)], [f'Half of {d}', str(d // 2)]]


def scaling():
    p = smp([(3, 2), (10, 3), (3, 4), (5, 3), (4, 2), (2, 5), (4, 3), (6, 2), (10, 2), (5, 4), (2, 4)], 4)
    n = smp(NAMES, 4)
    q = lambda i, a, b: pic(f'{p[i][1]} times as many as {a}? □', p[i][0] * p[i][1], 'g2Times', [a, b, *p[i], 1], f'{p[i][1]} times {p[i][0]} / is □.', 'Each bar is the same.')
    a, t = p[1]
    c, s = p[3]
    return [q(0, n[0], n[1]), [f'{t} times as many as {a} = □', str(a * t)], q(2, n[2], n[3]), [f'{c * s} is □ times as many as {c}', str(s)]]


def ways():
    it = smp([('hats', 'scarves'), ('fruits', 'drinks'), ('shirts', 'skirts'), ('pens', 'books'), ('caps', 'bags'), ('cups', 'plates')], 4)
    p = smp([(3, 2), (4, 3), (4, 2), (5, 2), (3, 3), (5, 4), (2, 6), (8, 2), (3, 4), (2, 5), (10, 2), (6, 3)], 4)
    return [[f'{a} {x} and {b} {y}: □ ways', str(a * b)] for (a, b), (x, y) in zip(sorted(p, key=lambda q: q[0] * q[1]), it)]


def odd_even():
    a, b = smp([5, 6, 7, 8, 10, 11, 12, 13, 14], 2)
    c, d = rng(11, 20), rng(21, 60)
    w = lambda n: 'even' if n % 2 == 0 else 'odd'
    s = '/ is □.'
    return [pic('Odd or even?', w(n), 'g2Pairs', [n], f'{n} {s}', '1 left over: odd. 0 left over: even.') for n in (a, b)] + [pic('Odd or even?', w(n), 'g2Chips', [n], f'{n} {s}', 'Look at the ones digit.') for n in (c, d)]


# ---- fractions
def shade(n, d, sh='bar'):
    """a bar of 2 or 3 parts is so tall that it covers the round's number: a circle"""
    sh = 'circle' if d < 4 else sh
    return ['What fraction is shaded? □', f'{n}/{d}', {'g': {'k': 'frac', 'sh': sh, 'n': n, 'd': d}}]


def fr_add(s):
    def f():
        L = []
        for d in smp([5, 6, 7, 8, 9, 10], 4):
            if s == '+':
                t = rng(3, d - 1)
                a = rng(1, t - 1)
                L.append([f'{a}/{d} + {t - a}/{d}', f'{t}/{d}'])
            else:
                a = rng(3, d)
                b = rng(1, a - 1)
                L.append([f'{a}/{d} − {b}/{d}', f'{a - b}/{d}'])
        return L
    return f


def fr_cmp():
    d, e = smp([5, 6, 7, 8, 9, 10], 2)
    a, b = smp(range(2, d), 2)
    c, f = smp(range(2, e), 2)
    x, y = smp([3, 4, 5, 6, 8], 2)
    n = 2
    g, h = smp([4, 5, 6, 8, 10], 2)
    return [[f'{a}/{d} □ {b}/{d}', sign(a, b)], [f'{c}/{e} □ {f}/{e}', sign(c, f)], [f'{n}/{x} □ {n}/{y}', sign(y, x)], [f'3/{g} □ 3/{h}', sign(h, g)]]


def fr_unit():
    L = []
    while len(L) < 4:
        a, b = smp([2, 3, 4, 5, 6, 7, 8, 9, 10], 2)
        if [a, b] not in L and [b, a] not in L:
            L.append([a, b])
    return [[f'1/{a} □ 1/{b}', sign(b, a)] for a, b in L]


def find_of(n, d, w):
    """a longer text with a 2-digit answer: the short one is as wide as the box and comes up to the round's number"""
    v = w * n // d
    return [f'{n}/{d} of {w} = □' if v < 10 else f'Find {n}/{d} of {w}. □', str(v)]


FR_ARROW = 'Fraction at the arrow? □'


def fnl(i, d): return pic(FR_ARROW, f'{i}/{d}', 'g2Nl', [d, {'0': '0', str(d): '1'}, i], f'{i} of {d} equal parts: / □.', f'Count the parts from 0 to 1: {d}.')


def fr_count():
    d, e, g, h = smp([4, 5, 6, 7, 9, 10], 4)
    a = rng(1, d - 3) if d > 4 else 1
    e2 = max(e, 5)
    b = rng(4, e2 - 1)
    if e2 in (d, g, h) and e2 != e:
        return fr_count()
    m = 2 if d in (4, 10) else 3   # three tenths and the box are as wide as the card
    up = [', '.join(f'{a + i}/{d}' for i in range(m)) + ', □', f'{a + m}/{d}']
    return [up, fnl(rng(1, g - 1), g), [', '.join(f'{b - i}/{e2}' for i in range(2 if e2 == 10 else 3)) + ', □', f'{b - (2 if e2 == 10 else 3)}/{e2}'], fnl(rng(1, h - 1), h)]


def fr_scale():
    a, b, c = smp([(1, 3), (3, 4), (1, 2), (2, 3), (1, 4), (2, 5), (4, 5), (3, 5), (5, 6), (3, 8), (1, 5)], 3)
    d, e = smp([(1, 4), (3, 4), (1, 2), (2, 3), (1, 3), (2, 5), (4, 5)], 2)
    jug = lambda n, k: pic('How many liters of water? □', f'{n}/{k}', 'g2Jug', [n, k, 1, [[k, '1 liter']]], f'{n} of {k} equal parts: / □.', 'Count all the parts. Then count the water.')
    return [fnl(*a), jug(*d), fnl(*b), jug(*e)]


def fr_part():
    d = smp([2, 3, 4, 6, 7, 8, 10], 4)
    ends = lambda n: {'0': '0', str(n): '1'}
    p = lambda n: pic('What fraction is each part? □', f'1/{n}', 'g2Nl', [n, ends(n), None, 0], 'Each part / is □.', f'Count the equal parts: {n}.')
    return [pic('How many equal parts? □', d[0], 'g2Nl', [d[0], ends(d[0])], 'There are / □ equal parts.', 'Count the parts, not the lines.'), p(d[1]), p(d[2]), [f'{d[3]} equal parts. Each part is □', f'1/{d[3]}']]


def fr_same(L):
    def f():
        return [[f'{a}/{b} = □/{b * m}', str(a * m)] for a, b, m in smp(L, 4)]
    return f


def fr_whole():
    d = smp([3, 4, 5, 6, 7, 8, 10], 4)
    n = [rng(1, x - 1) for x in d]
    k = d[0]
    return [[f'{k}/{k} = □', '1']] + [[f'{a}/{b} + □ = 1' if i < 2 else f'1 = {a}/{b} + □', f'{b - a}/{b}'] for i, (a, b) in enumerate(zip(n[1:], d[1:]))]


FN = {2: 'halves', 3: 'thirds', 4: 'fourths', 5: 'fifths', 6: 'sixths', 8: 'eighths'}
F1 = {2: 'half', 3: 'third', 4: 'fourth', 5: 'fifth', 6: 'sixth', 8: 'eighth'}


def whole():
    a, b = smp([2, 4, 6, 8], 2)
    c, d = smp([3, 4, 6, 8], 2)
    m, n = rng(1, c - 1), rng(1, d - 1)
    more = lambda x, y: pic('How many more make 1 whole? □', y - x, 'bar', [y, x], f'□ more {FN[y]} / make 1 whole.', 'Count the white parts.')
    return [[f'□ {FN[a]} = 1 whole', str(a)], more(m, c), [f'{b} {FN[b]} = □ whole', '1'], more(n, d)]


def denom():
    L = [(s, d) for s in ('bar', 'circle', 'rect') for d in (2, 3, 4, 6, 8) if not (s == 'rect' and d < 4)]
    a, b, c = smp(L, 3)
    e = one(2, 3, 4, 6, 8)
    return [pic('How many equal parts? □', e, 'bar', [e, 0], 'There are / □ equal parts.', 'Count every part.')] + [shade(1, d, s) for s, d in (a, b, c)]


def numer():
    d, e, g = smp([3, 4, 5, 6, 8, 10], 3)
    h = one(4, 5, 7, 8, 9)
    n = rng(2, h - 1)
    return [shade(rng(2, d - 1), d, one('bar', 'circle')), shade(rng(2, e - 1), e, 'bar'), [f'{n}/{h} is □ groups of 1/{h}', str(n)], shade(rng(2, g - 1), g, one('bar', 'circle'))]


def of_unit():
    P = [(d, w) for d, L in {2: (6, 8, 12, 14, 20, 84, 46), 3: (6, 9, 12, 15, 18, 30), 4: (8, 12, 16, 20, 40), 5: (10, 15, 25, 30)}.items() for w in L]
    return [find_of(1, d, w) for d, w in sorted(smp(P, 4))]


def of_non():
    P = [(n, d, w) for d, L in {3: (9, 12, 15, 18), 4: (8, 12, 20), 5: (10, 15, 20, 40)}.items() for w in L for n in range(2, d)]
    a = smp(P, 3)
    d, w = one((3, 9), (4, 12), (5, 15), (3, 15), (5, 10), (4, 20))
    return [find_of(1, d, w)] + [find_of(n, d, w) for n, d, w in a]


def rest():
    P = [(n, d, w) for d, L in {3: (9, 12, 15, 30), 4: (8, 12, 16, 20), 5: (10, 15, 20), 8: (16, 32)}.items() for w in L for n in range(1, d) if d < 8 or n > 4]
    T = smp([('{w} balloons. {f} are red. Not red: □', 0), ('{w} cakes. {f} have icing. Plain: □', 0), ('{w} km race. {f} is done. Left: □ km', 0), ('{w} riyals. {f} is spent. Left: □', 0), ('{w} children. {f} are boys. Girls: □', 0), ('{w} dates. {f} are eaten. Left: □', 0)], 4)
    return [[t.format(w=w, f=f'{n}/{d}'), str(w - w * n // d)] for (t, _), (n, d, w) in zip(T, sorted(smp(P, 4), key=lambda p: p[2]))]


# ---- length, mass, capacity


def rul(a, b, mx, u, step=1, minor=1, ans=None, tail=None):
    w = 'inches' if u == 'in' else u
    return pic(f"How many {tail or w} long? □", b - a if ans is None else ans, 'g2Ruler', [a, b, mx, step, minor, u], f'It is / □ {tail or w} long.', 'Read the number at the end.' if not a else f'It starts at {a}, not at 0. Subtract.')


def cm_mm():
    def p(mx):
        c, m = rng(1, mx - 1), rng(1, 9)
        return c, m, round(c + m / 10, 1)
    c, m, b = p(5)
    d, n, e = p(5)
    f, k, g = p(5)
    q = lambda c, m, b, i: pic(f'{c} cm and how many mm? □' if i else 'How many full cm? □', m if i else c, 'g2Ruler', [0, b, 5, 1, 10, 'cm'], ('It is / □ centimeters and a bit.' if not i else f'{c} centimeters / and □ millimeters.'), 'Count the small lines after the number.')
    return [rul(0, rng(2, 5), 6, 'cm', 1, 10), q(d, n, e, 0), q(c, m, b, 1), q(f, k, g, 1)]


def m_cm():
    a, b, c = smp(range(3, 15), 3)
    h = one(20, 40, 60, 80)
    p = lambda x: rul(0, x, 15 if x > 10 else 10, 'cm')
    lab = {'0': '0', '5': '1 m', '10': '2 m'}
    return [p(a), p(b), p(c), pic('1 m and how many cm? □', h, 'g2Nl', [10, lab, 5 + h // 20], '1 meter / and □ centimeters.', 'Each part is 20 cm. Count on from 1 m.')]


def mm():
    a = rng(2, 9) * 10
    b = rng(2, 9) * 10 + 5
    c = rng(1, 9) + rng(1, 9) / 10
    d = rng(1, 9) + .5
    return [rul(0, a, 100, 'mm', 10, 10), rul(0, b, 100, 'mm', 10, 10), rul(0, c, 10, 'cm', 1, 10, round(c * 10), 'mm'), rul(0, d, 10, 'cm', 1, 10, round(d * 10), 'mm')]


def draw_len():
    a = rng(3, 11)
    s = rng(1, 4)
    e = rng(s + 3, 10)
    c = rng(2, 7) + rng(1, 9) / 10
    d = one(4, 5, 6, 8, 9)
    return [rul(0, a, 12, 'cm'), rul(0, d, 10, 'cm'), rul(s, e, 10, 'cm'), rul(0, c, 8, 'cm', 1, 10, round(c * 10), 'mm')]


BIG = [('a teacher', 5, 'feet'), ('a classroom door', 7, 'feet'), ('a bus', 40, 'feet'), ('a classroom', 30, 'feet'), ('a crayon', 3, 'inches'), ('a pencil', 7, 'inches'), ('a spoon', 6, 'inches'), ('a key', 2, 'inches'), ('a book', 10, 'inches')]


def best_ft():
    x, n, u = one(*BIG)
    return pic(f'How {"tall" if x in ("a teacher", "a classroom door", "a door") else "long"} is {x}?', f'{n} {u}', 'g2Chips', [f'{n} inches', f'{n} feet'], 'It is about / □.', 'Inches: small things. Feet: big things.')


def inches():
    a, b = smp(range(1, 7), 2)
    s = rng(1, 3)
    return [rul(0, a, 6, 'in'), rul(0, b, 7, 'in'), rul(s, rng(s + 2, 6), 6, 'in'), best_ft()]


def nearest():
    def p(mx, u):
        c = rng(3, mx - 1)
        b = c + one(-.3, -.2, -.1, .1, .2, .3)
        return pic(f'About how many {"inches" if u == "in" else "cm"}? □', c, 'g2Ruler', [0, round(b, 1), mx, 1, 2, u], f'It is about / □ {"inches" if u == "in" else "centimeters"}.', 'Which number is closer to the end?')
    return [p(6, 'in'), p(7, 'in'), p(10, 'cm'), p(11, 'cm')]


def two_units():
    n, m = [2 * x for x in smp([2, 3, 4, 5, 6, 7], 2)]
    f = rng(2, 6)
    u = smp(['centimeter', 'inch', 'foot', 'yard'], 3)
    O_ = ['centimeter', 'inch', 'foot', 'yard']
    w = one('longest', 'shortest')
    a = (max if w == 'longest' else min)(u, key=O_.index)
    return [pic('How many big cubes long? □', n // 2, 'g2Units', [n, 0], 'It is / □ big cubes long.', 'Count the big cubes under it.'), pic('How many small cubes long? □', m, 'g2Units', [m, 0], 'It is / □ small cubes long.', 'Count the small cubes under it.'), rul(0, f, 7, 'in'), pic(f'Which unit is the {w}?', a, 'g2Chips', u, f'The {w} unit / is □.', 'centimeter, inch, foot, yard')]


def conv(U, u, k, hi=9):
    """2 m 65 cm = 265 cm, both ways"""
    def f():
        a, b, c, d = smp(range(2, hi + 1), 4)
        r, s = (rng(12, 94), rng(12, 94)) if k > 10 else (rng(1, 9), rng(1, 9))
        return [[f'{a} {U} = □ {u}', str(a * k)], [f'{b * k} {u} = □ {U}', str(b)], [f'{c} {U} {r} {u} = □ {u}', str(c * k + r)], [f'{d * k + s} {u} = {d} {U} □ {u}', str(s)]]
    return f


def cmp_len():
    a, b = rng(2, 4), rng(11, 48) * 10
    c, d = rng(2, 9), one(20, 30, 40, 60, 70, 80, 90, 95, 45)
    e = rng(2, 6)
    f = rng(12, 40)
    g = f * 10 + one(-20, 20, 50, -30)
    return [[f'{a} m □ {b} cm', sign(a * 100, b)], [f'{c} cm □ {d} mm', sign(c * 10, d)], [f'{e} m □ {e * 100} cm', '='] if R.random() < .5 else [f'{e * 100 - 50} cm □ {e} m', '<'], [f'{g} mm □ {f} cm', sign(g, f * 10)]]


THING = [('an ant', 'mm'), ('a crayon', 'cm'), ('a football field', 'm'), ('a pencil', 'cm'), ('a grain of rice', 'mm'), ('a book', 'cm'), ('a swimming pool', 'm'), ('a street', 'm'), ('a small bead', 'mm'), ('your hand', 'cm'), ('a school hall', 'm')]


def units3():
    p, q = smp(THING, 2)
    if p[1] == q[1]:
        return units3()
    a, b = rng(2, 9), one(30, 40, 70, 80, 90, 120, 150)
    c = rng(2, 9)
    f = lambda x: pic(f'Best unit for {x[0]}?', x[1], 'g2Chips', ['mm', 'cm', 'm'], 'The best unit / is □.', 'Small thing: small unit. Big thing: big unit.')
    d = c * 10 + one(-15, -5, 4, 15, 24)
    return [f(p), [f'1 m □ {b} cm', sign(100, b)], f(q), [f'{c} cm □ {d} mm', sign(c * 10, d)] if R.random() < .6 else [f'{a} cm = □ mm', str(a * 10)]]


def len_add():
    while True:
        a, b = rng(21, 68), rng(15, 68)
        if a + b < 95 and a % 10 + b % 10 > 9:
            break
    c = rng(2, 9)
    d = rng(3, 12)
    e, f = rng(46, 89), rng(56, 95)
    x, y = one((23, 17), (14, 26), (32, 18), (15, 35), (41, 19))
    z = rng(12, 29)
    return [[f'{a} cm + {b} cm = □ cm', str(a + b)], [f'{c * 10} mm + {d} cm = □ cm', str(c + d)], [f'{x} cm + {y} cm + {z} cm = □ cm', str(x + y + z)], [f'{e + f} cm = 1 m and □ cm', str(e + f - 100)]] if 100 < e + f < 200 else len_add()


def len_sub():
    s = rng(1, 3)
    e = rng(s + 2, 9)
    while True:
        a, b = rng(51, 95), rng(18, 48)
        if a % 10 < b % 10:
            break
    c = rng(4, 9)
    d = rng(1, c - 2)
    m, r = rng(2, 5), rng(3, 9) * 10
    return [rul(s, e, 10, 'cm'), [f'{a} cm − {b} cm = □ cm', str(a - b)], [f'{c} cm − {d * 10} mm = □ cm', str(c - d)], [f'{m} m {r} cm = □ cm', str(m * 100 + r)]]


def two_u(U, u, s):
    """2 L 300 mL + 4 L 200 mL: the big unit is given, the small one is asked"""
    a, c = (rng(1, 5), rng(1, 4)) if s == '+' else (rng(4, 8), rng(1, 3))
    if s == '+':
        t = rng(4, 9)
        b = rng(1, t - 1)
        d = t - b
    else:
        b = rng(4, 9)
        d = rng(1, b - 1)
    x, y = (a + c, b + d) if s == '+' else (a - c, b - d)
    return pic(f'{"Total" if s == "+" else "Left"}: {x} {U} and how many {u}? □', y * 100, 'g2Tags', [f'{a} {U} {b * 100} {u}', f'{c} {U} {d * 100} {u}', s], f'It is {x} {U} / □ {u}.', 'The big unit first. Then the small unit.')


def cap_mass(U, u):
    def f():
        a, b = one((300, 600), (450, 250), (200, 500), (350, 150), (400, 350), (250, 350), (500, 300), (150, 450))
        c = one(310, 200, 400, 650, 700, 250, 150, 800)
        w = one([f'1 {U} − {c} {u} = □ {u}', str(1000 - c)], sub_u(u)) if u == 'g' else [f'1 {U} − {c} {u} = □ {u}', str(1000 - c)]
        p, q = two_u(U, u, '+'), two_u(U, u, '−')
        return [[f'{a} {u} + {b} {u} = □ {u}', str(a + b)], w, p, q]
    return f


def sub_u(u):
    a, b = one((500, 200), (900, 300), (800, 500), (700, 250), (600, 350), (900, 600))
    return [f'{a} {u} − {b} {u} = □ {u}', str(a - b)]


def cmp_cap():
    v = [x for x in range(100, 1000, 100)]
    n, m = rng(2, 9), one(*v)
    h = one(200, 300, 400, 600, 700, 800)
    a = one(300, 700, 800, 900)
    b = one(*v)
    x, y = rng(2, 4), one(2500, 3500, 1500, 4500, 3000, 2000)
    return [pic('How many mL of water? □', a, 'g2Jug', [a, 1000, 100, LAB1000], 'There are / □ milliliters.', 'Each part is 100 mL.'), [f'Half a liter □ {h} mL', sign(500, h)], [f'{n} L □ {m} mL', '>'], [f'{comma(y)} mL □ {x} L', sign(y, x * 1000)]]


def cmp_mass():
    n = rng(1, 5)
    a, b = smp(range(1, 10), 2)
    c = one(100, 200, 300, 500, 750, 800)
    d = one(1, 2, 10, 50)
    e, f = smp(range(1, 6), 2)
    r, s = rng(1, 9), rng(1, 9)
    return [[f'{e} kg □ {f} kg', sign(e, f)], [f'{c} g □ {d} kg', '<'] if R.random() < .6 else [f'{d} kg □ {c} g', '>'], [f'{n} kg {a}00 g □ {n} kg {b}00 g', sign(a, b)], [f'{e} kg {r}00 g □ {f} kg {s}00 g', sign(e * 10 + r, f * 10 + s)]]


LAB1000 = [[500, '500 mL'], [1000, '1,000 mL']]
LABL = [[500, '500 mL'], [1000, '1 L']]


def jug(v, mx, st, lab, q='How many mL of water? □', a=None):
    return pic(q, v if a is None else a, 'g2Jug', [v, mx, st, lab], 'There are / □ milliliters.', f'Each part is {st} mL.')


def jugs_ml():
    a = one(200, 300, 400, 600, 700, 800, 900)
    b = one(250, 750)
    c = one(20, 40, 60, 80, 120, 140, 160, 180)
    d = one(200, 400, 600, 800)
    return [jug(a, 1000, 100, LAB1000), jug(b, 1000, 250, LAB1000), jug(c, 200, 20, [[100, '100 mL'], [200, '200 mL']]), jug(d, 1000, 200, [[1000, '1,000 mL']])]


def jugs_l():
    a = one(200, 300, 400, 600, 800, 900)
    b = one(200, 400, 600, 800)
    c = one(200, 400, 600, 800)
    d = one(250, 750)
    return [jug(a, 1000, 100, LABL), jug(b, 1000, 200, [[1000, '1 L']]), jug(d, 1000, 250, LABL), jug(1000 + c, 2000, 200, [[1000, '1 L'], [2000, '2 L']], '1 L and how many mL? □', c)]


def dial(v, mx, major, minor, u): return pic(f'How many {u}? □', v, 'g2Dial', [v, mx, major, minor, u], f'The mass is / □ {"grams" if u == "g" else "kilograms"}.', f'Each small part is {minor} {u}.')


def grams():
    a = rng(1, 9) * 100
    b = rng(1, 9) * 100 + 50
    c = rng(0, 8) * 50 + one(10, 20, 30, 40)
    d = rng(1, 8) * 50 + one(10, 20, 30, 40)
    return [dial(a, 1000, 100, 50, 'g'), dial(b, 1000, 100, 50, 'g'), dial(c, 500, 50, 10, 'g'), dial(d, 500, 50, 10, 'g')]


def kilos():
    k = lambda c, m, i: pic(f'{c} kg and how many g? □' if i else 'How many full kg? □', m * 100 if i else c, 'g2Dial', [round(c + m / 10, 1), 4, 1, .1, 'kg'], f'The mass is {c} kg / □ g.' if i else f'It is □ kg / and {m * 100} g.', 'Each small part is 100 g.')
    (a, b), (c, d), (e, f) = [(rng(1, 3), rng(1, 9)) for _ in range(3)]
    return [dial(rng(1, 3), 4, 1, .1, 'kg'), k(a, b, 0), k(c, d, 1), k(e, f, 1)]


def rect(w, h, u='cm', m=2, q=None): return pic(q or f'Perimeter in {u}? □', 2 * (w + h), 'g2Rect', [w, h, u, m], 'The perimeter / is □.', f'{w} + {h} + {w} + {h}')


def poly_per(n, s, u='cm'):
    nm = {3: 'triangle', 4: 'square', 5: 'pentagon', 6: 'hexagon', 8: 'octagon'}[n]
    return pic(f'Each side: {s} {u}. Perimeter? □', n * s, 'g2Poly', [nm, 0, {'side': f'{s} {u}'}], 'The perimeter / is □.', f'{n} equal sides of {s}.')


WH = [(7, 3), (6, 2), (5, 2), (8, 3), (9, 4), (6, 4), (8, 5), (10, 4), (9, 2), (10, 6), (5, 4), (6, 5)]


def perim():
    (a, b), (c, d) = smp(WH, 2)
    n = smp([3, 4, 5, 6], 2)
    return [rect(a, b), poly_per(n[0], one(2, 3, 5, 10)), rect(c, d), poly_per(n[1], one(2, 3, 4, 5))]


def perim_first():
    (a, b), (c, d) = smp(WH, 2)
    e, f = one((3, 2), (4, 2), (4, 3), (5, 2), (5, 3), (3, 3))
    s = one(2, 3, 5, 6, 10)
    return [poly_per(4, s), rect(a, b, 'cm', 4), pic('1 cm squares. Perimeter? □', 2 * (e + f), 'dots', [f, e, '#8FC3F2', 1], 'The perimeter / is □.', 'Count the sides on the edge.'), rect(c, d, 'cm', 4)]


def perim_rul():
    P = smp([(6, 4), (4, 3), (6, 2), (4, 2), (5, 4), (3, 2), (6, 3), (3, 3)], 2)
    r = lambda w, h: pic('Perimeter in cm? □', 2 * (w + h), 'g2RulRect', [w, h], 'The perimeter / is □.', 'Read both rulers. Add every side once.')
    s, t = smp([2, 3, 5, 6, 7, 8, 10], 2)
    return [r(*P[0]), r(*P[1]), [f'Square. Perimeter {4 * s} cm. 1 side = □ cm', str(s)], [f'Square. Perimeter {4 * t} m. 1 side = □ m', str(t)]]


# ---- money
def coins(L):
    return ['How much money? □ dh', str(sum(L)), {'g': {'k': 'money', 'c': sorted(L, reverse=True)}}]


def money1():
    a = [10] * rng(3, 6)
    b = [5] * rng(4, 8)
    c = [25] * one(0, 1) + [10] * rng(1, 3) + [5] * rng(1, 2) + [1] * rng(1, 2)
    d = [50] + [25] * one(0, 1) + [10] * rng(0, 2) + [5] + [1] * rng(0, 2)
    return [coins(a), coins(b), coins(c), coins(d)]


def riyals():
    c = [25] * rng(1, 3) + [10] * rng(1, 2) + [5]
    d = [50] + [25] * one(0, 1) + [10] * rng(0, 1) + [5] * one(0, 1) + [1]
    q = lambda v, c, i: ['How much money? ' + (f'QR {sum(v)} and □ dh' if i else f'QR □ and {sum(c)} dh'), str(sum(c) if i else sum(v)), {'g': {'k': 'money', 'v': v, 'c': c}}]
    n = lambda: one([5, 1, 1], [5, 1], [1, 1], [5, 5, 1], [10, 1], [10, 5], [5, 1, 1, 1], [1, 1, 1])
    m = lambda: one([50, 10, 5], [25, 25, 10], [50, 25], [50, 10, 1], [25, 10, 5], [50, 10, 10])
    if sum(c) > 99:
        return riyals()
    return [coins(c), coins(d), q(n(), m(), 0), q(n(), m(), 1)]


def convert():
    r = lambda: rng(12, 95)
    a, b, c, d = smp(range(1, 9), 4)
    w, x, y = r(), r(), r()
    return [[f'QR {a} = □ dh', str(a * 100)], [f'QR {b} and {w} dh = □ dh', str(b * 100 + w)], [f'{c * 100 + x} dh = QR {c} and □ dh', str(x)], [f'{d * 100 + y} dh = QR □ and {y} dh', str(d)]]


def tag2(a, b, c, d, s):
    x, y = (a + c, b + d) if s == '+' else (a - c, b - d)
    return pic(f'{"Total" if s == "+" else "Left"}: QR {x} and how many dh? □', y, 'g2Tags', [f'QR {a} and {b} dh', f'QR {c} and {d} dh', s], f'It is {x} riyals / and □ dirhams.', 'The riyals first. Then the dirhams.')


def money_add():
    L = []
    while len(L) < 3:
        a, c, b, d = rng(1, 7), rng(1, 6), rng(2, 9) * 5, rng(2, 9) * 5
        if len(L) == 2:
            b, d = rng(11, 46), rng(11, 46)
        if b + d < 95 and (len(L) != 2 or b % 10 + d % 10 < 10):
            L.append((a, b, c, d))
    e, f = rng(1, 7), rng(1, 7)
    return [tag2(*x, '+') for x in L] + [[f'QR {e} and 50 dh + QR {f} and 50 dh = QR □', str(e + f + 1)]]


def money_sub():
    L = []
    while len(L) < 3:
        a, c, b, d = rng(4, 9), rng(1, 3), rng(4, 18) * 5, rng(1, 9) * 5
        if b > d:
            L.append((a, b, c, d))
    q, d = rng(3, 9), one(75, 60, 80, 90, 50, 65)
    p = q + rng(1, 3)
    return [tag2(*x, '−') for x in L] + [pic(f'Left: QR {p - q - 1} and how many dh? □', 100 - d, 'g2Tags', [f'QR {p}', f'QR {q} and {d} dh', '−'], f'It is {p - q - 1} riyals / and □ dirhams.', f'{d} and {100 - d} make 100.')]


def change():
    a, b = smp([1, 2, 4, 5, 6, 7, 8, 9], 2)
    p = one(5, 10, 10)
    q, d = rng(1, p - 2), one(60, 40, 80, 50, 70, 90, 20, 75, 25)
    e, f = one((50, 20), (50, 35), (50, 42), (50, 26), (100, 60), (100, 85))
    t = 5 if p == 10 else 10
    r, g = rng(1, t - 2), one(60, 40, 80, 50, 70, 90)
    pay = lambda p, q, d: pic(f'Change: QR {p - q - 1} and how many dh? □', 100 - d, 'g2Tags', [f'Pay: QR {p}', f'Cost: QR {q} and {d} dh', '−'], f'The change is {p - q - 1} riyals / and □ dirhams.', f'Count on from {d} dh to 100 dh.')
    return [[f'Pay QR 10 for QR {a}. Change: QR □', str(10 - a)], [f'Pay QR {e} for QR {f}. Change: QR □', str(e - f)], pay(p, q, d), pay(t, r, g)]


# ---- time
def tm(x):
    h = x // 60 % 12 or 12
    return f'{h}:{x % 60:02d}'


def clk(h, m): return ['What time is it? □', f'{h}:{m:02d}', {'g': {'k': 'clock', 'h': h, 'm': m}}]


def digital():
    h = smp(range(1, 13), 4)
    return [clk(h[0], 30), clk(h[1], one(15, 20, 10, 25)), clk(h[2], one(35, 40, 45, 50, 55)), clk(h[3], one(7, 3, 12, 18, 23, 27, 8, 4))]


def past(h, m, i=1):
    H = h % 12 + 1
    return pic(f'How many minutes past {h}? □' if m < 31 else f'How many minutes to {H}? □', m if m < 31 else 60 - m, 'g2Clock', [h, m], f'It is □ minutes / {"past " + str(h) if m < 31 else "to " + str(H)}.', 'Right side: past. Left side: to.')


def five():
    h = smp(range(1, 12), 4)
    a, b = smp([5, 10, 20, 25], 2)
    c, d = smp([35, 40, 50, 55], 2)
    return [past(h[0], a), past(h[1], c), past(h[2], b), past(h[3], d)]


def minute():
    h = smp(range(1, 12), 4)
    a, b = smp([7, 14, 23, 12, 3, 9, 27, 16, 21], 2)
    c, d = smp([52, 47, 33, 58, 41, 36, 49], 2)
    return [past(h[0], a), past(h[1], b), past(h[2], c), past(h[3], d)]


def end(s, d, t='It lasts'): return [f'Start {tm(s)}. {t} {d} minutes. End: □', tm(s + d)]


def durations():
    h = smp(range(1, 11), 4)
    a, b = one((10, 25), (5, 30), (15, 20), (20, 25), (10, 40), (25, 30), (5, 45))
    c, d = one((40, 30), (45, 25), (50, 20), (35, 40), (55, 15), (30, 45))
    e, f = one((45, 23), (15, 20), (20, 30), (10, 15), (25, 10))
    return [end(h[0] * 60 + a, b), end(h[1] * 60 + c, d), [f'Start {tm(h[2] * 60 + 10)}. It lasts 1 hour. End: □', tm(h[2] * 60 + 70)], [f'It lasts {f} minutes. End {tm(h[3] * 60 + 55)}. Start: □', tm(h[3] * 60 + 55 - f)]]


def frm(s, z): return [f'From {tm(s)} to {tm(z)} = □ minutes', str(z - s)]


def spans():
    h = smp(range(1, 12), 4)
    a, b = one((10, 40), (25, 50), (5, 30), (15, 45), (20, 55), (30, 50))
    c, d = smp([(45, 15), (35, 10), (50, 20), (40, 25), (55, 15), (45, 5)], 2)
    e, f = one((20, 25), (10, 15), (30, 20), (5, 40), (15, 10))
    x = h[3] * 60 + e
    return [frm(h[0] * 60 + a, h[0] * 60 + b), frm(h[1] * 60 + c[0], h[1] * 60 + 60 + c[1]), frm(h[2] * 60 + d[0], h[2] * 60 + 60 + d[1]), [f'{tm(x)} to {tm(x + 60 + f)} = 1 hour and □ minutes', str(f)]]


def time_mix():
    h = smp(range(1, 11), 4)
    a, b = one((25, 25), (10, 35), (15, 30), (5, 40), (20, 20))
    c, d = one((40, 30), (50, 25), (55, 20), (45, 35), (30, 40))
    e, f = one((6, 45), (12, 40), (8, 30), (4, 25), (15, 50))
    g, i = one((30, 45), (15, 30), (10, 25), (20, 50))
    x = h[3] * 60 + g
    return [end(h[0] * 60 + a, b), frm(h[1] * 60 + e, h[1] * 60 + f), end(h[2] * 60 + c, d), frm(x, x + 60 + i - g)]


def min_sec():
    a, b = rng(1, 3), rng(1, 3)
    r, s = one(10, 15, 20, 25, 30, 40, 45), one(5, 10, 15, 20, 30, 40, 50)
    n = one(2, 3, 4)
    c, t = rng(1, 2), rng(3, 55)
    d = c * 60 + t + one(-6, -20, 5, 14, 0)
    w = 'minute' if a == 1 else 'minutes'
    v = 'minute' if b == 1 else 'minutes'
    return [[f'{n} minutes = □ seconds', str(n * 60)], [f'{a} {w} {r} seconds = □ seconds', str(a * 60 + r)], [f'{b * 60 + s} seconds = {b} {v} □ seconds', str(s)], [f'{d} seconds □ {c} {"minute" if c == 1 else "minutes"}', sign(d, c * 60)]]


def order_day():
    D = ['morning', 'midday', 'afternoon', 'evening']
    c = smp(D, 3)
    w = one('first', 'last')
    return pic(f'Which comes {w} in the day?', (min if w == 'first' else max)(c, key=D.index), 'g2Chips', c, f'The {w} one / is □.', 'morning, midday, afternoon, evening')


def days_hours():
    a, b = smp([2, 3], 2)
    c = rng(2, 9)
    L = [[f'{a} days = □ hours', str(24 * a)], [f'{24 * b} hours = □ days', str(b)], one([f'1 day = □ hours', '24'], ['24 hours = □ day', '1'], ['12 hours + 12 hours = □ day', '1'], [f'1 day and {c} hours = □ hours', str(24 + c)]), order_day()]
    return L


MONTH = {'January': 31, 'March': 31, 'April': 30, 'May': 31, 'June': 30, 'July': 31, 'August': 31, 'September': 30, 'October': 31, 'November': 30, 'December': 31}


def calendar():
    a, b = smp([2, 3, 4, 5, 6], 2)
    m, n = smp(sorted(MONTH), 2)
    c, d = rng(2, 5), one(7, 14, 21, 28, 30, 35, 10, 20)
    return [[f'{a} weeks = □ days', str(a * 7)], [f'How many days in {m}? □', str(MONTH[m])], [f'{b * 7} days = □ weeks', str(b)], one([f'{c} weeks □ {d} days', sign(c * 7, d)], [f'How many days in {n}? □', str(MONTH[n])])]


ACT = [('clap your hands', 'seconds'), ('write your name', 'seconds'), ('jump 5 times', 'seconds'), ('tie your shoe', 'seconds'), ('eat your lunch', 'minutes'), ('read a short book', 'minutes'), ('take a shower', 'minutes'), ('draw a picture', 'minutes'), ('sleep at night', 'hours'), ('fly to London', 'hours'), ('be at school', 'hours')]


def time_units():
    p, q = smp(ACT, 2)
    if p[1] == q[1]:
        return time_units()
    a = rng(11, 59)
    n = one(100, 90, 45, 70, 60, 50, 30, 80)
    m = one(45, 59, 60, 70, 75, 90, 100, 30)
    f = lambda x: pic(f'How long to {x[0]}?', x[1], 'g2Chips', ['seconds', 'minutes', 'hours'], 'It takes / □.', 'Seconds are short. Hours are long.')
    return [f(p), [f'{n} minutes □ 1 hour', sign(n, 60)] if R.random() < .6 else [f'1 hour □ {a} minutes', '>'], f(q), [f'{m} seconds □ 1 minute', sign(m, 60)]]


DAY = [('You wake up for school.', '6:00', 'a.m.'), ('You eat lunch.', '1:00', 'p.m.'), ('School starts.', '7:15', 'a.m.'), ('School ends.', '2:30', 'p.m.'), ('You go to bed.', '8:30', 'p.m.'), ('You eat dinner.', '7:00', 'p.m.'), ('The sun comes up.', '5:45', 'a.m.'), ('It is dark. You are asleep.', '3:00', 'a.m.'), ('You play after school.', '4:20', 'p.m.'), ('It is just after noon.', '12:15', 'p.m.'), ('You read before bed.', '8:00', 'p.m.'), ('You brush your teeth. It is morning.', '6:20', 'a.m.')]


def ampm():
    d = smp(DAY, 3)
    if len({x[2] for x in d}) < 2:
        return ampm()
    t = [f'{h}:{one("05", "10", "18", "30", "45")}' for h in smp(range(6, 12), 3)]
    a = one('a.m.', 'p.m.')
    e = min(t, key=lambda x: int(x.split(':')[0]))
    return [pic(f'{s} a.m. or p.m.?', a_, 'g2Digital', [c], f'{c} / □', 'Morning: a.m. After noon: p.m.') for s, c, a_ in d] + [pic('Which time is the earliest?', f'{e} {a}', 'g2Chips', [f'{x} {a}' for x in t], 'The earliest time / is □.', 'Look at the hour.')]


ROM = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII']


def roman():
    a, b, c, d = smp([1, 2, 3, 5, 10], 1) + smp([4, 6], 1) + smp([7, 8, 12], 1) + smp([4, 6, 7, 8, 12, 10, 5], 1)
    return [[f'{ROM[a]} = □', str(a)], [f'{ROM[b]} = □', str(b)], [f'{ROM[c]} = □', str(c)], [f'{ROM[d]} + I = □', str(d + 1)] if R.random() < .4 and d not in (8, 10) else [f'{ROM[d]} = □', str(d)]]


# ---- shapes
def ask_poly(nm, q, turn=0):
    n = {'triangle': 3, 'square': 4, 'rectangle': 4, 'quadrilateral': 4, 'pentagon': 5, 'hexagon': 6, 'octagon': 8}[nm]
    if q == 'name':
        return pic('What is this shape called?', nm, 'g2Poly', [nm, turn], 'It is a / □.' if nm != 'octagon' else 'It is an / □.', f'Count the sides: {n}.')
    return pic(f'How many {q}? □', n, 'g2Poly', [nm, turn], f'It has / □ {q}.', 'Go around once. Count each one.')


def shapes2():
    a, b = smp(['triangle', 'pentagon', 'quadrilateral', 'rectangle', 'square', 'octagon'], 2)
    c, d = smp(['pentagon', 'triangle', 'square', 'rectangle', 'hexagon'], 2)
    t = lambda x: one(0, 1) if x == 'quadrilateral' else 0 if x in ('rectangle', 'square') else one(0, 15, 30)
    return [ask_poly(a, 'sides', t(a)), ask_poly(c, 'name', t(c)), ask_poly(b, 'vertices', t(b)), ask_poly(d, 'name', t(d))]


def draw_poly():
    a, b = smp(['triangle', 'pentagon', 'square', 'rectangle', 'hexagon'], 2)
    c, d = smp(['triangle', 'pentagon', 'square', 'rectangle'], 2)
    e, f = one((4, 2), (6, 3), (5, 3), (3, 3), (6, 2), (4, 3))
    return [ask_poly(a, 'sides', 0), pic('Join the crosses. The shape?', c, 'g2Poly', [c, 0, {'x': 1}], 'It is a / □.', 'Count the crosses. 1 cross is 1 vertex.'), pic('How many squares long? □', e, 'dots', [f, e, '#D6E8FA', 1], 'It is / □ squares long.', 'Count the squares across.'), ask_poly(b, 'name', 0)]


SOLID = {'cube': (6, 12, 8), 'rectangular prism': (6, 12, 8), 'pyramid': (5, 8, 5), 'triangular prism': (5, 9, 6)}


def solids():
    n = lambda x: pic('What is this shape called?', x, 'g2Solid', [x], 'It is a / □.', 'Look at the faces.')
    c = lambda x, i: pic(f'How many {["faces", "edges", "vertices"][i]}? □', SOLID[x][i], 'g2Solid', [x], f'It has / □ {["faces", "edges", "vertices"][i]}.', ['Count the flat faces. Some are hidden.', 'Count the lines. Some are hidden.', 'Count the corners.'][i])
    a, b = smp(['cube', 'sphere', 'cylinder', 'cone', 'pyramid'], 2)
    p = smp([(x, i) for x in ('pyramid', 'cube', 'rectangular prism') for i in range(3)], 2)
    return [n(a), c(*p[0]), n(b), c(*p[1])]


def straws():
    s = {'cube': (12, 8), 'triangular prism': (9, 6), 'triangular pyramid': (6, 4), 'pyramid': (8, 5)}
    a, b = smp([(x, i) for x in s for i in (0, 1)], 2)
    c, d = smp([(2, 2, 2), (3, 1, 2), (4, 1, 1), (3, 2, 1), (2, 1, 3), (2, 2, 1), (3, 1, 1), (4, 1, 2), (3, 2, 2)], 2)
    f = lambda x, i: pic('How many clay balls? □' if i else 'How many straws? □', s[x][i], 'g2Solid', [x, {'straw': 1}], f'There are / □ {"clay balls" if i else "straws"}.', 'Balls are the corners.' if i else 'Straws are the edges.')
    g = lambda w, e, h: pic('How many cubes? □', w * e * h, 'g2Cubes', [w, e, h], 'There are / □ cubes.', 'Count 1 layer. Then count the layers.')
    return [g(*min(c, d, key=lambda x: x[0] * x[1] * x[2])), f(*a), g(*max(c, d, key=lambda x: x[0] * x[1] * x[2])), f(*b)]


def ang(a, t): return pic('Is it acute or obtuse?', 'acute' if a < 90 else 'obtuse', 'g2Angle', [a, t], 'This angle / is □.', 'Is it smaller or bigger than a right angle?')


def angles():
    ac, ob = smp([30, 40, 50, 60], 2), smp([110, 120, 135, 145, 155], 2)
    t = [one(0, 10, 20, 150, 200, 340) for _ in range(4)]
    L = [ang(ac[0], t[0]), ang(ob[0], t[1]), ang(*one((ac[1], t[2]), (ob[1], t[2])))]
    a, b = one((35, 70), (80, 40), (60, 120), (130, 75), (100, 45), (50, 100))
    R.shuffle(L)
    return L + [pic('Which angle is greater?', 'A' if a > b else 'B', 'g2Angles', [a, 0, 100 if a < b else 60, b, 0, 60 if a < b else 100], 'The greater angle / is □.', 'Look at the turn. Not the length of the lines.')]


def right_ang():
    s, k = smp([('rectangle', 4), ('triangle', 0), ('square', 4), ('pentagon', 0), ('hexagon', 0)], 1)[0]
    t, u = one(0, 25, 40, 60, 200), one(0, 15, 35, 160)
    x = one(60, 50, 70, 115, 125)
    q = lambda a, t: pic('Right angle: yes or no?', 'yes' if a == 90 else 'no', 'g2AngleQ', [a, t], 'The answer / is □.', 'Use a square corner to check.')
    turn = one(('A quarter turn', 1), ('A full turn', 4), ('2 quarter turns', 2), ('4 quarter turns', 4), ('3 quarter turns', 3))
    L = [q(90, t), q(x, u)]
    R.shuffle(L)
    return L + [pic('How many right angles? □', k, 'g2Poly', [s, 0], 'It has / □ right angles.', 'Look for square corners.'), [f'{turn[0]} = □ right angle{"" if turn[1] == 1 else "s"}', str(turn[1])]]


def lines():
    P = [('parallel', t) for t in (0, 90, 30, 145, 60)] + [('perpendicular', t) for t in (0, 180, 35, 90, 140)]
    L = smp(P, 3)
    if len({x[0] for x in L}) < 2:
        return lines()
    q = [pic('Parallel or perpendicular?', k, 'g2Lines', [k, t], 'The lines / are □.', 'Same space apart: parallel. Square corner: perpendicular.') for k, t in L]
    k, t = one(('no', 0), ('no', 90), ('no', 40), ('parallel', 20), ('parallel', 110))
    return q[:2] + [pic('Parallel: yes or no?', 'yes' if k == 'parallel' else 'no', 'g2Lines', [k, t], 'The answer / is □.', 'Is the space the same all the way?')] + q[2:]


def horiz():
    P = [('rect', 0, 'h'), ('rect', 1, 'v'), ('rect', 2, 'h'), ('rect', 3, 'v'), ('tri', 0, 'h'), ('tri', 1, 'v'), ('T', 0, 'h'), ('T', 1, 'v'), ('L', 0, 'h'), ('L', 1, 'v'), ('H', 0, 'h'), ('H', 1, 'v'), ('F', 0, 'h'), ('F', 1, 'v')]
    L = [('line', *one((0, 'h'), (1, 'v')))] + smp(P, 3)
    if len({x[2] for x in L[1:]}) < 2 or len({x[0] for x in L}) < 4:
        return horiz()
    return [pic('Horizontal or vertical?', 'horizontal' if w == 'h' else 'vertical', 'g2Hv', [s, i], 'The orange line / is □.', 'Across: horizontal. Up and down: vertical.') for s, i, w in L]


def turns():
    D = 'NESW'
    P = [(f, q, c) for f in D for q in (1, 2) for c in (1, 0) if q == 1 or c]
    L = []
    for f, q, c in smp(P, 4):
        L.append(pic('Where does it face after?', D[(D.index(f) + (q if c else 4 - q)) % 4], 'g2Comp', [f, 0, ['Quarter turn' if q == 1 else 'Half turn', 'clockwise' if c else 'counterclockwise']], 'It faces / □.', 'Clockwise: the way a clock goes.' if c else 'Counterclockwise: the other way.'))
    k = [str(x[2]['g']['v'][2]) for x in L]
    return L if len(set(k)) == 3 else turns()


# ---- data
SETS = [(['apple', 'banana', 'pear', 'grapes'], 'chose'), (['red', 'blue', 'green', 'pink'], 'chose'), (['cat', 'dog', 'fish', 'bird'], 'chose'), (['bus', 'car', 'bike', 'walk'], 'chose'), (['swim', 'run', 'jump', 'play'], 'chose')]


def bar_read(n, v, st, mx, i): return pic(f'How many chose {n[i]}? □', v[i], 'g2Bars', [n, v, st, mx], f'□ children / chose {n[i]}.', 'Go across from the top of the bar.')


def bar_more(n, v, st, mx, i, j): return pic(f'How many more: {n[i]} than {n[j]}? □', v[i] - v[j], 'g2Bars', [n, v, st, mx], '□ more children.', 'Read both bars. Subtract.')


def bar_q():
    (a, _), (b, _) = smp(SETS, 2)
    v, w = smp(range(2, 11), 4), [x * 10 for x in smp(range(1, 7), 4)]
    i, j = sorted(range(4), key=lambda k: -v[k])[:2]
    p, q = one(*[(x, y) for x in range(4) for y in range(4) if w[x] > w[y]])
    return [bar_read(a, v, 1, 10, rng(0, 3)), bar_more(a, v, 1, 10, i, one(*[k for k in range(4) if k != i])), bar_read(b, w, 10, 60, rng(0, 3)), bar_more(b, w, 10, 60, p, q)]


def bar_draw():
    (a, _), (b, _) = smp(SETS, 2)
    v, w = smp(range(1, 7), 3), smp(range(2, 11), 3)
    a, b = a[:3], b[:3]
    o = [i for i in range(3) if w[i] % 2]
    if not o or len(o) == 3:
        return bar_draw()
    e = [i for i in range(3) if w[i] % 2 == 0]
    i, j = smp(range(3), 2)
    return [bar_read(a, v, 1, 6, i), bar_read(a, v, 1, 6, j), bar_read(b, w, 2, 10, one(*e)), bar_read(b, w, 2, 10, one(*o))]


def pg_read(n, v, key, i, u): return pic(f'How many {u} {n[i]}? □', v[i], 'g2Picto', [n, v, key], '□ children.', 'Count the circles.' if key == 1 else f'Count by {key}s.')


def picto10():
    D = ['Mon', 'Tue', 'Wed', 'Thu']
    v, w = [5 * x for x in smp(range(2, 11), 4)], [2 * x for x in smp(range(2, 8), 4)]
    if len([x for x in v if x % 10]) != 2:
        return picto10()
    e, o = one(*[i for i in range(4) if v[i] % 10 == 0]), one(*[i for i in range(4) if v[i] % 10])
    i, j = one(*[(x, y) for x in range(4) for y in range(4) if v[x] - v[y] >= 10 and v[x] % 10 == v[y] % 10] or [(0, 0)])
    if i == j:
        return picto10()
    q = lambda k: pic(f'How many ice creams on {D[k]}? □', v[k], 'g2Picto', [D, v, 10], '□ ice creams.', '1 circle is 10. Half a circle is 5.')
    b = SETS[one(0, 1, 2)][0]
    k = rng(0, 3)
    return [q(e), q(o), pic(f'How many chose {b[k]}? □', w[k], 'g2Picto', [b, w, 2], '□ children.', 'Count by 2s.'), pic(f'How many more {D[i]} than {D[j]}? □', v[i] - v[j], 'g2Picto', [D, v, 10], '□ more ice creams.', 'Read both rows. Subtract.')]


def picto1():
    (a, _), (b, _) = smp(SETS, 2)
    v, w = smp(range(2, 9), 4), smp(range(1, 8), 3)
    i, j = one(*[(x, y) for x in range(4) for y in range(4) if v[x] > v[y]])
    k = max(range(3), key=lambda x: w[x])
    return [pic(f'How many chose {a[i]}? □', v[i], 'g2Picto', [a, v, 1], '□ children.', 'Count the circles.'), pic(f'How many more: {a[i]} than {a[j]}? □', v[i] - v[j], 'g2Picto', [a, v, 1], '□ more children.', 'Match the rows. Count the extra.'),
            pic(f'How many chose {b[0]}? □', w[0], 'g2Picto', [b[:3], w, 1], '□ children.', 'Count the circles.'), pic('Which one has the most?', b[k], 'g2Picto', [b[:3], w, 1], 'The most children / chose □.', 'Look for the longest row.')]


def picto_draw(first):
    def f():
        w = one('apples', 'cars', 'pets', 'books')
        if first:
            a, b = smp(range(3, 11), 2)
            n = one(*SETS)[0][:3]
            v = smp(range(2, 8), 3)
            i = rng(0, 2)
            return [pic(f'{w.title()}: how many? □', a, 'g2Tally', [a], 'There are / □.', 'A group is 5.'), [f'1 circle = 1. Draw {b}: □ circles', str(b)], pic(f'How many chose {n[i]}? □', v[i], 'g2Picto', [n, v, 1], '□ children.', 'Count the circles.'), pic('How many altogether? □', sum(v), 'g2Picto', [n, v, 1], 'There are / □ altogether.', 'Count all the circles.')]
        a = rng(3, 8)
        b, k = rng(2, 6), one(5, 10)
        c, m = one((4, 8), (3, 6), (5, 10), (3, 30), (4, 40), (2, 20), (6, 12), (3, 15), (4, 20))
        x = one(*SETS)[0][:3]
        v = [2 * i + 1 if j == 0 else 2 * i for j, i in enumerate(smp(range(1, 7), 3))]
        return [[f'1 circle = 2. Draw {2 * a}: □ circles', str(a)], [f'1 circle = {k}. Draw {b * k}: □ circles', str(b)], [f'{c} circles show {m}. 1 circle = □', str(m // c)], pic(f'How many chose {x[0]}? □', v[0], 'g2Picto', [x, v, 2], '□ children.', '1 circle is 2. Half a circle is 1.')]
    return f


def collect():
    a, b = smp(range(6, 20), 2)
    n = one(*SETS)[0][:3]
    v = smp(range(2, 8), 3)
    i, j = smp(range(3), 2)
    t = lambda x: pic('How many tally marks? □', x, 'g2Tally', [x], 'There are / □.', 'Count the groups by 5s. Then count the extra.')
    return [t(a), t(b), pic(f'How many chose {n[i]}? □', v[i], 'g2Picto', [n, v, 1], '□ children.', 'Count the circles.'), [f'1 circle = 1 child. {v[j] + 2} children: □ circles', str(v[j] + 2)]]


def line_plot():
    def p(w):
        lo = rng(2, 6)
        c = [0] * 5
        for _ in range(rng(6, 8)):
            c[rng(0, 4)] += 1
        if max(c) > 4 or c.count(max(c)) > 1:
            return p(w)
        i = one(*[k for k in range(5) if c[k]])
        return [pic(f'How many are {lo + i} inches long? □', c[i], 'g2Plot', [lo, c], '□ ' + w + '.', 'Count the Xs above the number.'), pic('Which length has the most Xs? □', lo + c.index(max(c)), 'g2Plot', [lo, c], 'The most common length / is □ inches.', 'Look for the tallest stack.')]
    a, b, c = smp(['pencils', 'crayons', 'straws', 'spoons', 'ribbons'], 3)
    x, y, z = p(a), p(b), p(c)
    return [x[0], x[1], y[0], z[1]]


def two_way():
    r = smp(['Swim', 'Run', 'Chess', 'Art', 'Tennis'], 2)
    v = [[rng(3, 12), rng(3, 12)] for _ in range(2)]
    T = [['', 'Boys', 'Girls'], [r[0], *v[0]], [r[1], *v[1]]]
    i, j = rng(0, 1), rng(0, 1)
    k = rng(0, 1)
    w, a = one((12, 5), (10, 4), (15, 8), (20, 12), (14, 9), (18, 11), (16, 7))
    s = [sum(x) for x in v]
    if s[0] == s[1]:
        return two_way()
    m = 0 if s[0] > s[1] else 1
    return [pic(f'How many {["boys", "girls"][j]} chose {r[i]}? □', v[i][j], 'g2Tab', [T], f'□ {["boys", "girls"][j]} / chose {r[i]}.', 'Find the row. Find the column.'), pic(f'How many chose {r[k]}? □', s[k], 'g2Tab', [T], f'□ children / chose {r[k]}.', 'Add the numbers in the row.'),
            pic('What is the missing number? □', w - a, 'g2Tab', [[['', 'Class A', 'Class B', 'Total'], ['Car', a, '?', w]], 60, 82], 'The missing number / is □.', 'The total take away the part.'), pic(f'How many more: {r[m]} than {r[1 - m]}? □', abs(s[0] - s[1]), 'g2Tab', [T], '□ more children.', 'Find both totals. Subtract.')]


def table_len():
    n = smp(['pencil', 'crayon', 'eraser', 'glue', 'spoon', 'straw'], 3)
    v = smp(range(2, 11), 3)
    u = one('in', 'cm')
    T = [[f'Object', u]] + [[a, b] for a, b in zip(n, v)]
    i, j = rng(0, 2), one(0, 1)
    w = one('longest', 'shortest')
    k = (max if w == 'longest' else min)(range(3), key=lambda x: v[x])
    un = 'inches' if u == 'in' else 'cm'
    a, b = smp(range(2, 8), 2)
    return [rul(0, a, 8, 'in'), pic(f'{n[i][0].upper() + n[i][1:]}: how many {un}? □', v[i], 'g2Tab', [T], f'The {n[i]} is / □ {un} long.', 'Find the row.'), rul(0, b, 10, 'cm'), pic(f'Which object is the {w}?', n[k], 'g2Tab', [T], f'The {w} / is the □.', 'Compare the numbers.')]


def near():
    n = smp(range(2, 10), 4)
    n = [x for x in n if x != 7] if 7 in n else n
    n = sorted((n + [x for x in range(2, 10) if x not in n and x != 7])[:4])
    return [add(n[0], n[0]), add(n[0], n[0] + 1), add(n[1], n[1] + 1), add(n[2], n[2] + 1) if R.random() < .5 else add(n[3], n[3] + 1)]


def bonds20():
    a = smp([1, 2, 3, 4, 6, 7, 8, 9], 1)[0]
    b = smp([12, 13, 14, 15, 16, 17, 18, 19], 3)
    return [bond(a, 10), bond(10 + a, 20)] + [bond(x, 20, i + 1) for i, x in enumerate([y for y in b if y != 10 + a][:2])]


def sub2():
    return [[t, a] for t, a in (sub(*x) for x in sorted(pair_sub() for _ in range(4)))]


def pair_sub():
    while True:
        a, b = rng(31, 98), rng(12, 58)
        if a - b > 9 and 0 < a % 10 < b % 10:
            return a, b


COL = 'g2Col'
SPEC = {
    'g2-add-10s-across-a-100': S('Add 10s across a 100', ['g2Hop', [280, 60, '+'], [463, 70, '+'], [372, 80, '+']], tens_across('+'), '376 + 50'),
    'g2-add-1s-across-a-10': S('Add 1s across a 10', ['across', [436, 7], [527, 5], [264, 8]], ones_across('+'), '348 + 7'),
    'g2-add-2-digit-and-3-digit-numbers': S('Add 2-digit and 3-digit', [COL, [246, 37, '+'], [327, 45, '+'], [418, 56, '+']], add_23, '156 + 63'),
    'g2-add-and-subtract-100s': S('Add and subtract 100s', ['pv', [346, 200], [523, 300], [257, 400]], place(100), '462 + 300', '845 − 800'),
    'g2-add-and-subtract-10s': S('Add and subtract 10s', ['pv', [342, 20], [425, 50], [536, 40]], place(10), '523 + 40', '368 − 50'),
    'g2-add-and-subtract-1s': S('Add and subtract 1s', ['pv', [421, 3], [345, 4], [236, 2]], ones_place, '632 + 4', '857 − 5'),
    'g2-add-and-subtract-capacity-and-volume': S('Add liters and milliliters', ['g2Mix', [3, 500, 2, 400, 'L', 'mL', '+'], [2, 200, 1, 300, 'L', 'mL', '+'], [4, 100, 2, 600, 'L', 'mL', '+']], cap_mass('L', 'mL'), '1 L − 450 mL = □ mL', ['2 L 600 mL', '1 L 300 mL'], ['3 L 500 mL', '2 L 400 mL']),
    'g2-add-and-subtract-mass': S('Add and subtract kg and g', ['g2Mix', [1, 100, 2, 700, 'kg', 'g', '+'], [2, 200, 1, 300, 'kg', 'g', '+'], [4, 100, 2, 600, 'kg', 'g', '+']], cap_mass('kg', 'g'), '700 g − 300 g = □ g', ['2 kg 300 g', '1 kg 500 g'], ['1 kg 100 g', '2 kg 700 g']),
    'g2-add-and-subtract-within-100-on-a-number-line-jumps-of-tens-and-ones': S('Jump tens and ones', ['g2Jumps', [34, 23, '+'], [52, 24, '+'], [61, 22, '+']], jumps, '43 + 25', '86 − 34'),
    'g2-add-fractions': S('Add fractions', ['faddSame', [2, 3, 7], [3, 2, 6], [2, 3, 8]], fr_add('+'), '5/8 + 2/8', '2/8 + 5/8'),
    'g2-add-lengths': S('Add lengths', ['g2LenAdd', [20, 10, '+'], [30, 6, '+'], [40, 5, '+']], len_add, '50 mm + 8 cm = □ cm', '126 cm = 1 m and □ cm'),
    'g2-add-money-us-dollars-cents': S('Add riyals and dirhams', ['g2Mix', [2, 20, 2, 15, 'QR', 'dh', '+'], [3, 40, 1, 25, 'QR', 'dh', '+'], [5, 10, 2, 45, 'QR', 'dh', '+']], money_add, ['QR 4 and 25 dh', 'QR 2 and 30 dh'], ['QR 2 and 20 dh', 'QR 2 and 15 dh']),
    'g2-add-two-numbers-across-a-10': S('Add. Exchange 10 ones', [COL, [138, 124, '+'], [247, 135, '+'], [326, 157, '+']], sums(lambda o, p, t, u: o + p > 9 and t + u < 9), '136 + 457'),
    'g2-add-two-numbers-across-a-100': S('Add. Exchange 10 tens', [COL, [243, 172, '+'], [361, 254, '+'], [182, 345, '+']], add_100, '284 + 135'),
    'g2-add-two-numbers-no-exchange': S('Add. No exchange', [COL, [212, 147, '+'], [351, 213, '+'], [423, 164, '+']], sums(lambda o, p, t, u: o + p < 10 and t + u < 10, 3), '345 + 432'),
    'g2-add-up-to-four-two-digit-numbers': S('Add 3 or 4 numbers', ['g2Many', [23, 14, 31], [32, 15, 21], [14, 23, 42]], many, '34 + 12 + 21 + 23'),
    'g2-apply-number-bonds-within-10': S('Use a small fact', ['g2Rel', [2, 5, '+'], [3, 3, '+'], [4, 1, '+']], bonds_tens(1), '700 + 200'),
    'g2-calculate-perimeter': S('Find the perimeter', ['g2Per', [7, 5, 'cm']], perim, [7, 4]),
    'g2-collect-and-represent-data': S('Tally marks and picture graphs', ['g2Tally', [12]], collect, [13], '1 circle = 1 child. 5 children: □ circles'),
    'g2-compare-and-order-non-unit-fractions': S('Compare fractions', ['g2FrTwo', []], fr_cmp, '6/8 □ 3/8'),
    'g2-compare-and-order-unit-fractions': S('Compare unit fractions', ['g2FrUnit', [6, 5], [4, 3], [2, 5], [3, 6]], fr_unit, '1/7 □ 1/8', '1/10 □ 1/8'),
    'g2-compare-angles': S('Acute and obtuse angles', ['g2Angle', []], angles),
    'g2-compare-capacity-and-volume': S('Compare liters and milliliters', ['g2Same', [3, 'L', 1000, 700, 'mL'], [2, 'L', 1000, 900, 'mL'], [4, 'L', 1000, 500, 'mL']], cmp_cap, '5 L □ 200 mL', 'Half a liter □ 400 mL'),
    'g2-compare-lengths': S('Compare lengths', ['g2Same', [2, 'm', 100, 120, 'cm', 1], [3, 'm', 100, 250, 'cm', 1], [4, 'm', 100, 350, 'cm', 1]], cmp_len, '2 m □ 170 cm', '7 cm □ 60 mm'),
    'g2-compare-mass': S('Compare kilograms and grams', ['g2Same', [2, 'kg', 1000, 400, 'g', 1], [4, 'kg', 1000, 600, 'g', 1], [3, 'kg', 1000, 900, 'g', 1]], cmp_mass, '900 g □ 1 kg', '1 kg 300 g □ 3 kg 300 g'),
    'g2-compare-numbers-to-1000': S('Compare numbers to 1,000', ['cmp', [531, 517], [426, 462], [738, 751]], compare3, '538 □ 583'),
    'g2-compare-units-inches-feet-yards-and-centimetres': S('Small and big units', ['g2UnitCard', [8]], two_units, [0, 5, 7, 1, 1, 'in']),
    'g2-complements-to-100': S('Make 100', ['bond', [23, 100, 10], [65, 100, 10], [38, 100, 10], [71, 100, 10]], to100, '46 + □ = 100', '18 + □ = 100', '□ + 46 = 100', '100 = 46 + □', '□ + 18 = 100', '100 = 18 + □'),
    'g2-convert-pounds-and-pence-us-dollars-cents': S('Change riyals and dirhams', ['g2Change', [3, 38, 'QR', 'dh', 100], [2, 45, 'QR', 'dh', 100], [3, 20, 'QR', 'dh', 100]], convert, 'QR 2 and 24 dh = □ dh', '645 dh = QR 6 and □ dh'),
    'g2-count-in-50s': S('Count in 50s', ['next', [350, 50], [650, 50], [150, 50], [750, 50]], count50, '50, 100, 150, □'),
    'g2-count-in-fractions-on-a-number-line': S('Count in fractions', ['g2FrLine', [3, 5]], fr_count),
    'g2-days-and-hours': S('Days and hours', ['g2Days', [5]], days_hours, '1 day = □ hours'),
    'g2-divide-a-2-digit-number-by-a-1-digit-number-flexible-partitioning': S('Break apart, then divide', ['div1', [3, 10, 4], [3, 20, 8], [4, 10, 5], [3, 10, 7]], d21(1), '81 ÷ 3'),
    'g2-divide-a-2-digit-number-by-a-1-digit-number-no-exchange': S('Divide tens, then ones', ['div1', [3, 10, 3], [4, 20, 1], [2, 20, 4], [3, 20, 3]], d21(0), '64 ÷ 2'),
    'g2-divide-a-2-digit-number-by-a-1-digit-number-with-remainders': S('Divide with remainders', ['g2Rem', [9, 4], [17, 5], [11, 3], [14, 4]], rem, '26 ÷ 4 = 6 r □', '26 ÷ 4 = □ r 2', '23 ÷ 5 = 4 r □', '23 ÷ 5 = □ r 3', '19 ÷ 5 = 3 r □', '19 ÷ 5 = □ r 4'),
    'g2-divide-by-3': S('Divide by 3', ['div', [21, 3], [15, 3], [24, 3], [18, 3], [9, 3]], tab_d(3), '12 ÷ 3', '33 ÷ 3', '□ × 3 = 33'),
    'g2-divide-by-4': S('Divide by 4', ['div', [16, 4], [24, 4], [20, 4], [28, 4], [12, 4]], tab_d(4), '44 ÷ 4', '□ × 4 = 44'),
    'g2-divide-by-8': S('Divide by 8', ['div', [32, 8], [24, 8], [16, 8], [56, 8], [40, 8]], tab_d(8), '48 ÷ 8', '40 ÷ 8', '□ × 8 = 40', '□ × 8 = 48'),
    'g2-doubling-and-halving': S('Doubles and halves', ['dblHalf', [4], [6], [5], [7], [3]], double_half, 'Double 8'),
    'g2-draw-bar-charts': S('Bars and the scale', ['g2BarDraw', [['red', 'blue', 'green'], [5, 2, 3], 2, 1, 6]], bar_draw),
    'g2-draw-pictograms': S('How many circles to draw?', ['g2PictoDraw', [18, 2], [20, 2], [14, 2]], picto_draw(0), '1 circle = 2. Draw 10: □ circles', '1 circle = 2. Draw 4: □ circles', '5 circles show 50. 1 circle = □'),
    'g2-draw-polygons': S('Sides and names of shapes', ['g2Shape', ['hexagon']], draw_poly, [2, 5]),
    'g2-equivalent-capacities-and-volumes-litres-and-millilitres': S('Make 1 liter', ['bond', [400, 1000, 100], [600, 1000, 100]], kilo('mL', 'L', [['5 × 200 mL = □ mL', '1000'], ['2 × 500 mL = □ mL', '1000'], ['10 × 100 mL = □ mL', '1000'], ['Half a liter = □ mL', '500'], ['4 × 250 mL = □ mL', '1000']]), '350 mL + □ mL = 1 L', '300 mL + □ mL = 1 L', '100 mL + □ mL = 1 L'),
    'g2-equivalent-fractions-as-bar-models': S('Equal fractions', ['g2FrSame', [1, 2, 2], [1, 3, 3], [1, 2, 4]], fr_same([(1, 2, 2), (1, 2, 3), (1, 2, 4), (1, 2, 5), (1, 3, 2), (1, 3, 3), (1, 4, 3), (1, 5, 2), (1, 3, 4)]), '1/4 = □/8'),
    'g2-equivalent-fractions-on-a-number-line': S('Equal fractions in line', ['g2FrSameLine', [1, 3, 3], [2, 5, 2], [2, 3, 2]], fr_same([(1, 3, 2), (1, 3, 3), (2, 3, 2), (2, 3, 3), (1, 4, 2), (3, 4, 2), (1, 5, 2), (2, 5, 2), (3, 5, 2), (4, 5, 2), (1, 2, 5)]), '1/2 = □/4', '1/2 = □/6', '1/2 = □/8'),
    'g2-equivalent-lengths-centimetres-and-millimetres': S('Centimeters and millimeters', ['g2Change', [5, 2, 'cm', 'mm', 10], [3, 6, 'cm', 'mm', 10], [4, 7, 'cm', 'mm', 10]], conv('cm', 'mm', 10), '7 cm = □ mm', '64 mm = 6 cm □ mm'),
    'g2-equivalent-lengths-metres-and-centimetres': S('Meters and centimeters', ['g2Change', [3, 16, 'm', 'cm', 100], [2, 45, 'm', 'cm', 100], [4, 30, 'm', 'cm', 100]], conv('m', 'cm', 100), '9 m = □ cm', '265 cm = 2 m □ cm'),
    'g2-equivalent-masses-kilograms-and-grams': S('Make 1 kilogram', ['bond', [400, 1000, 100], [600, 1000, 100]], kilo('g', 'kg', [['Half a kilogram = □ g', '500'], ['500 g + 200 g + 200 g + □ g = 1 kg', '100'], ['500 g + 500 g = □ kg', '1'], ['500 g + 300 g + □ g = 1 kg', '200'], ['1 kg = □ g', '1000']]), '400 g + □ g = 1 kg'),
    'g2-estimate-answers': S('Estimate the answer', ['g2Est', [198, 402, '+'], [203, 397, '+'], [301, 199, '+']], estimate, 'Nearest 10: 806 − 291 is about □'),
    'g2-estimate-on-a-number-line-to-1000': S('Which hundred is closer?', ['g2Closer', [670, 600, 700], [330, 300, 400], [220, 200, 300]], near1000, 'Is 934 closer to 900 or 1,000? □'),
    'g2-find-1-10-or-100-more-or-less': S('1, 10 or 100 more or less', ['pv', [245, 10, True], [364, 10, True], [527, 10, True]], more_less, '10 less than 109', '1 less than 699'),
    'g2-find-change-us-dollars-cents': S('Find the change', ['g2Pay', [5, 2, 60]], change, 'Pay QR 10 for QR 3. Change: QR □', ['Pay: QR 5', 'Cost: QR 1 and 30 dh'], ['Pay: QR 5', 'Cost: QR 2 and 60 dh']),
    'g2-flexible-partitioning-of-numbers-to-1000': S('Break apart in new ways', ['g2Flex', [234], [352], [461]], flexible, '345 = 200 + □ + 5'),
    'g2-fractions-and-scales': S('Read fractions on a scale', ['g2FrLine', [2, 6]], fr_scale),
    'g2-fractions-on-a-number-line': S('What is each part?', ['g2FrPart', [5]], fr_part),
    'g2-horizontal-and-vertical': S('Horizontal and vertical', ['g2Across', []], horiz, ['x']),
    'g2-hours-and-minutes-use-durations': S('Find the end time', ['g2End', [165, 35]], durations, 'Start 3:40. It lasts 45 minutes. End: □'),
    'g2-hours-and-minutes-use-start-and-end-times': S('How many minutes?', ['g2Long', [165, 200], [275, 310], [580, 625]], spans, 'From 3:00 to 3:40 = □ minutes'),
    'g2-how-many-ways': S('How many ways?', ['g2Ways', [3, 2], [4, 3], [5, 3]], ways, '6 hats and 2 scarves: □ ways', '5 fruits and 3 drinks: □ ways'),
    'g2-hundreds': S('Hundreds and tens', ['g2Hundreds', [2], [3], [4], [5]], tens_in, '600 = □ tens', '100 = □ tens'),
    'g2-hundreds-tens-and-ones': S('Hundreds, tens and ones', ['g2Show', [3, 5, 8]], hto, [5, 2, 8]),
    'g2-interpret-bar-charts': S('Read a bar graph', ['g2BarMore', [['apple', 'banana', 'pear', 'grapes'], [8, 3, 6, 4], 0, 3, 1, 10]], bar_q),
    'g2-interpret-pictograms': S('Read a picture graph', ['g2Picto', [['Mon', 'Tue', 'Wed', 'Thu'], [20, 30, 45, 10], 10, 2]], picto10),
    'g2-inverse-operations': S('Add and subtract: go back', ['family', [32, 26], [41, 23], [54, 15]], inverse),
    'g2-link-multiplication-and-division': S('Multiply and divide facts', ['g2Family', [2, 8], [3, 7], [4, 4]], linked, '8 ÷ 2', '80 ÷ 2', '80 ÷ 4', '120 ÷ 4', '2 × 7'),
    'g2-make-3d-shapes': S('Straws, clay balls and cubes', ['g2Straws', ['rectangular prism']], straws, ['pyramid']),
    'g2-make-connections': S('Use a fact you know', ['g2Rel', [4, 3, '+'], [2, 5, '+'], [6, 3, '+']], connect, '60 + 40', '600 + 400'),
    'g2-make-decisions': S('Add or subtract?', ['g2BarSum', [32, 46], [25, 41], [53, 24]], decide, ['?', [46, 37]]),
    'g2-measure-and-draw-accurately': S('Read a ruler', ['g2RulerFrom', [2, 8, 10, 'cm']], draw_len, [0, 7]),
    'g2-measure-and-estimate-in-inches-and-feet': S('Inches and feet', ['g2Foot', [5, 6]], inches),
    'g2-measure-capacity-and-volume-in-litres-and-millilitres': S('Read a pitcher', ['g2Jug', [600, 1000, 100, LABL]], jugs_l, [700, 1000, 100]),
    'g2-measure-capacity-and-volume-in-millilitres': S('Read a pitcher', ['g2Jug', [600, 1000, 200, [[1000, '1,000 mL']]]], jugs_ml, [400, 1000]),
    'g2-measure-in-centimetres-and-millimetres': S('Centimeters and millimeters', ['g2RulerMm', [2.8, 4]], cm_mm, [0, 3.5]),
    'g2-measure-in-metres-and-centimetres': S('Read a ruler in cm', ['g2Ruler', [0, 7, 10, 1, 1, 'cm']], m_cm, [0, 9]),
    'g2-measure-in-millimetres': S('Measure in millimeters', ['g2RulerIn', [6.4, 10]], mm, [0, 7.5], [0, 75]),
    'g2-measure-lengths-of-a-set-of-objects-to-the-nearest-whole-unit': S('To the nearest whole unit', ['g2RulerNear', [4.8, 7, 'in']], nearest),
    'g2-measure-mass-in-grams': S('Read a scale in grams', ['g2Dial', [130, 500, 50, 10, 'g']], grams, [40, 500]),
    'g2-measure-mass-in-kilograms-and-grams': S('Kilograms and grams', ['g2DialKg', [2.1]], kilos, [1.6]),
    'g2-measure-perimeter': S('Measure the perimeter', ['g2Per', [6, 5, 'cm']], perim_rul, [5, 2], 'Square. Perimeter 16 cm. 1 side = □ cm'),
    'g2-metres-centimetres-and-millimetres': S('m, cm and mm', ['g2Best', []], units3, '1 m □ 50 cm', '8 cm □ 94 mm', '8 cm = □ mm'),
    'g2-minutes-and-seconds': S('Minutes and seconds', ['g2Change', [2, 17, 'minutes', 'seconds', 60], [3, 12, 'minutes', 'seconds', 60], [2, 8, 'minutes', 'seconds', 60]], min_sec, '3 minutes 25 seconds = □ seconds'),
    'g2-multiples-of-10': S('Multiples of 10', ['g2X10', [16], [18], [23]], mult10, '24 × 10', '24 tens = □'),
    'g2-multiples-of-2': S('Multiples of 2', ['next', [68, 2], [34, 2], [52, 2]], mult2, 'The next multiple of 2 after 30 is □'),
    'g2-multiples-of-5-and-10': S('Multiples of 5 and 10', ['g2Skip', [6, 5], [4, 5], [3, 5]], mult510, [90]),
    'g2-multiplication-equal-groups': S('Equal groups', ['g2Equal', [3, 5], [5, 4], [2, 3]], equal, [4, 3], '4 groups of 3 = □'),
    'g2-multiply-a-2-digit-number-by-a-1-digit-number-no-exchange': S('Multiply tens, then ones', ['x21', [24, 2], [31, 3], [12, 4], [32, 2]], x21(0), '23 × 2', '14 × 2'),
    'g2-multiply-a-2-digit-number-by-a-1-digit-number-with-exchange': S('Multiply tens, then ones', ['x21', [24, 4], [26, 3], [15, 4], [35, 3]], x21(1), '27 × 3', '45 × 3'),
    'g2-multiply-by-3': S('Multiply by 3', ['g2Skip', [5, 3], [6, 3], [8, 3], [7, 3], [9, 3]], tab_x(3), '4 × 3', '3 × 4'),
    'g2-multiply-by-4': S('Multiply by 4', ['xdbl', [7, 4], [6, 4], [8, 4], [3, 4], [9, 4]], tab_x(4), '4 × 5', '5 × 4'),
    'g2-multiply-by-8': S('Multiply by 8', ['xdbl', [3, 8], [5, 8], [4, 8], [6, 8], [9, 8]], tab_x(8), '7 × 8', '8 × 7'),
    'g2-non-unit-fractions-of-a-set-of-objects': S('Fractions of a number', ['g2Of', [3, 4, 12], [2, 3, 15], [2, 5, 10]], of_non, '3/4 of 16 = □'),
    'g2-number-line-to-1000': S('Number line to 1,000', ['g2Scale', [0, 500, 10, 3]], line1000, [2, {'0': '200', '2': '400'}]),
    'g2-number-line-to-100': S('Number line to 100', ['g2Scale', [20, 40, 4, 3]], line100, [5, {'0': '0', '5': '50'}], [4, {'0': '20', '4': '40'}, 3]),
    'g2-odd-and-even-numbers': S('Odd and even numbers', ['odd', [9], [16], [17], [18]], odd_even, [15]),
    'g2-order-numbers-to-1000': S('Order numbers to 1,000', ['order', [[431, 413, 341]], [[524, 542, 245]], [[617, 671, 167]]], order3),
    'g2-parallel-and-perpendicular': S('Parallel and perpendicular', ['g2TwoLines', []], lines),
    'g2-partition-a-rectangle-into-rows-and-columns-of-squares': S('Rows and columns of squares', ['g2Rows', [3, 5]], squares, [2, 4], [3, 5]),
    'g2-partition-numbers-to-1000': S('Break apart numbers', ['g2Parts', [343], [257], [482]], expand, '518 = 500 + □ + 8'),
    'g2-partition-numbers-to-100': S('Break apart tens and ones', ['g2Parts', [32], [46], [58], [73]], expand100, '67 = 60 + □', '67 = 50 + □', '67 = □ + 7'),
    'g2-partition-the-whole': S('Make 1 whole', ['g2FrWhole', [3, 7], [2, 6], [5, 8]], fr_whole, '5/9 + □ = 1'),
    'g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form': S('Read and write numbers', ['words', ['three hundred seventeen', ['three hundred', 300], ['seventeen', 17]]], read1000, 'three hundred seventeen = □', 'three hundred fifty-nine = □', '300 + 20 + 5 = □', '300 + 50 + 9 = □'),
    'g2-read-time-on-a-digital-clock': S('Read the time', ['clock', [3, 20]], digital, [9, 45]),
    'g2-reasoning-about-multiplication': S('Compare × and ÷ facts', ['g2CmpX', [2, 6, 2, 7], [3, 5, 3, 4], [5, 6, 4, 6]], cmp_x, '4 × 5 □ 5 × 4'),
    'g2-reasoning-with-fractions-of-an-amount': S('Find the part that is left', ['g2Rest', [3, 5, 15], [2, 3, 12], [3, 4, 20]], rest),
    'g2-recognise-and-describe-2d-shapes': S('Name 2D shapes', ['g2Shape', ['pentagon']], shapes2, ['hexagon']),
    'g2-recognise-and-describe-3d-shapes': S('3D shapes', ['g2Solid', []], solids, ['rectangular prism']),
    'g2-record-the-measurement-data-in-a-table': S('Lengths in a table', ['g2Tab', [[['Object', 'in'], ['pencil', 6], ['crayon', 3], ['eraser', 2]], 1, 1]], table_len),
    'g2-related-calculations': S('Use a times fact for tens', ['g2TenX', [3, 3], [2, 5], [4, 4]], related_x, '4 × 2', '4 × 20', '12 ÷ 3', '120 ÷ 3'),
    'g2-represent-numbers-to-1000': S('Numbers to 1,000', ['g2ShowB', [3, 1, 6]], show1000, [2, 5, 8]),
    'g2-represent-numbers-to-100': S('Tens and ones', ['g2ShowT', [4, 5]], show100, [5, 2], [6, 7], '6 tens and 7 ones = □'),
    'g2-right-angles': S('Right angles and turns', ['g2Turns', []], right_ang),
    'g2-pounds-and-pence-us-dollars-cents': S('Count riyals and dirhams', ['money', [[50, 25, 10, 5], 'dh']], riyals, [5, 1, 1, 50, 10, 5]),
    'g2-roman-numerals-to-12': S('Roman numerals', ['g2Roman', []], roman, 'IX = □', 'XI = □'),
    'g2-scaling': S('Times as many', ['g2TimesAs', [6, 3]], scaling, '6 times as many as 5 = □'),
    'g2-sharing-and-grouping': S('Share and group', ['div', [15, 3], [12, 2], [10, 2], [18, 2]], share, '20 ÷ 4', '15 ÷ 3'),
    'g2-show-measurement-data-on-a-line-plot': S('Read a line plot', ['g2Plot', [3, [0, 2, 1, 3, 1], 3]], line_plot),
    'g2-solve-longer-by-problems-using-bar-models': S('How much longer?', ['g2Diff', ['pen', 'pencil', 28, 45, 'cm', 'longer'], ['pen', 'pencil', 32, 57, 'cm', 'longer']], bars2('longer')),
    'g2-solve-shorter-by-problems-using-bar-models': S('How much shorter?', ['g2Diff', ['pen', 'pencil', 27, 43, 'cm', 'shorter'], ['pen', 'pencil', 32, 57, 'cm', 'shorter']], bars2('shorter')),
    'g2-solve-one-step-word-problems-using-bar-models': S('Whole or part?', ['g2BarSum', [24, 15], [32, 26], [41, 17]], one_step),
    'g2-solve-problems-with-time': S('Time problems', ['g2Long', [215, 255], [275, 310], [580, 625]], time_mix, 'Start 9:45. It lasts 30 minutes. End: □', 'From 1:30 to 2:45 = □ minutes'),
    'g2-solve-two-step-word-problems-identifying-both-operations': S('Two steps', ['g2Two', [28, 15, 9, '+', '−'], [36, 17, 20, '+', '−']], two_step),
    'g2-spot-the-pattern': S('Which digit changes?', ['g2Digit', [342, 5]], pattern, '452 + 30', ['?', '+ 50', 495]),
    'g2-subtract-10s-across-a-100': S('Subtract 10s across a 100', ['g2Hop', [330, 60, '−'], [528, 60, '−'], [247, 70, '−']], tens_across('−'), '436 − 70'),
    'g2-subtract-1s-across-a-10': S('Subtract 1s across a 10', ['back', [245, 8], [343, 7], [534, 6]], ones_across('−'), '452 − 6'),
    'g2-subtract-a-2-digit-number-from-a-3-digit-number': S('Subtract 2-digit numbers', [COL, [351, 26, '−'], [253, 27, '−'], [462, 35, '−']], sub_23, '463 − 38'),
    'g2-subtract-fractions': S('Subtract fractions', ['g2FrSub', [5, 3, 7], [4, 1, 6], [6, 4, 9]], fr_add('−'), '6/8 − 2/8'),
    'g2-subtract-lengths': S('Subtract lengths', ['g2LenAdd', [10, 3, '−'], [20, 6, '−'], [30, 7, '−']], len_sub, '5 cm − 20 mm = □ cm', '3 m 60 cm = □ cm'),
    'g2-subtract-money-us-dollars-cents': S('Subtract riyals and dirhams', ['g2Mix', [5, 50, 2, 10, 'QR', 'dh', '−'], [7, 60, 3, 25, 'QR', 'dh', '−']], money_sub, ['QR 6 and 75 dh', 'QR 2 and 40 dh'], ['QR 5 and 50 dh', 'QR 2 and 10 dh']),
    'g2-subtract-two-numbers-across-a-10': S('Subtract. Exchange 1 ten', [COL, [451, 325, '−'], [362, 147, '−'], [573, 246, '−']], diffs(lambda o, p, t, u: o < p and t > u), '62 − 18'),
    'g2-subtract-two-numbers-across-a-100': S('Subtract. Exchange 1 hundred', [COL, [326, 134, '−'], [444, 262, '−'], [537, 254, '−']], sub_100, '418 − 153'),
    'g2-subtract-two-numbers-no-exchange': S('Subtract. No exchange', [COL, [438, 325, '−'], [586, 243, '−'], [679, 354, '−']], diffs(lambda o, p, t, u: o > p and t > u, 3), '678 − 345'),
    'g2-tell-the-time-to-5-minutes': S('Minutes past and to', ['g2Past', [8, 50, 1]], five, [8, 20]),
    'g2-tell-the-time-to-the-minute': S('Tell time to the minute', ['g2Past', [4, 23, 0]], minute, [6, 18]),
    'g2-the-2-4-and-8-times-tables': S('Double the 2s and the 4s', ['g2Dbl3', [3], [5], [4]], t248, '6 × 4', '6 × 8', '5 × 2', '5 × 4', '5 × 8', '9 × 2'),
    'g2-the-3-times-table': S('The 3 times table', ['xbreak', [12, 3, 10], [7, 3, 5], [11, 3, 10], [9, 3, 5]], tab_xd(3), '6 × 3', '18 ÷ 3', '3 × 6'),
    'g2-the-4-times-table': S('The 4 times table', ['xdbl', [6, 4], [8, 4], [9, 4], [3, 4], [5, 4]], tab_xd(4), '4 × 7', '28 ÷ 4', '7 × 4'),
    'g2-the-8-times-table': S('The 8 times table', ['xbreak', [7, 8, 5], [3, 8, 2], [4, 8, 2], [5, 8, 3], [10, 8, 5]], tab_xd(8), '8 × 6', '48 ÷ 8', '9 × 8', '6 × 8', '8 × 9'),
    'g2-turns-and-angles': S('Turns', ['g2Compass', ['E', 1, 1]], turns),
    'g2-two-way-tables': S('Read a two-way table', ['g2TabSum', [[['', 'Boys', 'Girls'], ['Swim', 8, 7], ['Run', 3, 6]], 1]], two_way),
    'g2-understand-the-denominators-of-unit-fractions': S('1 equal part', ['g2Denom', [5]], denom),
    'g2-understand-the-numerators-of-non-unit-fractions': S('How many parts are shaded?', ['shaded', [5, 6], [4, 9], [3, 7]], numer, [5, 7], '5/6 is □ groups of 1/6'),
    'g2-understand-the-whole': S('Make 1 whole', ['g2Whole', [2, 5, 'fifths']], whole, '3 thirds = □ whole', '□ thirds = 1 whole'),
    'g2-unit-fractions-of-a-set-of-objects': S('1 part of a number', ['g2Of', [1, 4, 12], [1, 3, 12], [1, 5, 15], [1, 4, 16], [1, 3, 9]], of_unit, '1/5 of 20 = □'),
    'g2-units-of-time': S('Seconds, minutes, hours', ['g2Opp', []], time_units),
    'g2-use-am-and-pm': S('a.m. and p.m.', ['g2AmPm', []], ampm, ['8:00']),
    'g2-use-arrays': S('Rows and columns', ['g2Family', [3, 5], [2, 4], [3, 3]], arrays2, [4, 10]),
    'g2-use-scales': S('Read a scale', ['g2Scale', [0, 100, 5, 3]], scales, [5, {'0': '0', '5': '100'}, None], [5, {'0': '0', '5': '100'}, 3]),
    'g2-what-is-perimeter': S('Perimeter: all the way around', ['g2Per', [5, 3, 'cm']], perim_first, 'x'),
    'g2-years-months-and-days': S('Weeks, months and days', ['g2Weeks', [3], [2], [4], [5]], calendar),
    'g1-count-in-2s-5s-and-10s': S('Count in 2s, 5s and 10s', ['next', [20, 5], [35, 5], [50, 5], [25, 5]], count2510, '60, 65, 70, □', '65, 70, 75, □', '70, 75, 80, □', '82, 72, 62, □'),
    'g1-subtract-two-2-digit-numbers-across-a-10': S('Subtract. Exchange 1 ten', [COL, [43, 16, '−'], [52, 27, '−'], [64, 38, '−']], sub2, '43 − 25'),
    'g1-count-money-pence-us-dollars-cents': S('Count dirhams', ['money', [[25, 10, 10, 1], 'dh']], money1, [25, 10, 10, 5, 1]),
    'g1-interpret-pictograms-1-1': S('Read a picture graph', ['g2Picto', [['cheese', 'egg', 'tuna'], [7, 5, 3], 1, 0]], picto1),
    'g1-draw-pictograms-1-1': S('1 circle for each one', ['g2PictoDraw', [6, 1]], picto_draw(1), '1 circle = 1. Draw 8: □ circles', '1 circle = 1. Draw 5: □ circles', '1 circle = 1. Draw 3: □ circles'),
    'g1-make-equal-groups': S('Equal groups', ['g2Equal', [4, 5], [3, 7], [2, 7]], groups1, [5, 4]),
    'g1-add-equal-groups': S('Add equal groups', ['g2Equal', [4, 3], [2, 4], [5, 4]], addgroups, '7 + 7 = □', '4 + 4 + 4 + 4 = □'),
    'k-make-arrays': S('Rows and columns', ['rows', [4, 4], [6, 4], [3, 6]], arrays, [2, 4]),
    'k-find-and-make-number-bonds-to-20': S('Make 20', ['next10', [16], [13], [17], [14], [12]], bonds20, '11 + □ = 20'),
    'k-near-doubles': S('Near doubles', ['near', [3], [5], [4], [6], [8]], near, '7 + 7', '7 + 8'),
    'g2-add-within-20-pick-a-fast-way': S('Add: pick a fast way', ['fill10', [9, 5], [8, 6], [9, 7], [9, 3]], fast20, '9 + 6', '6 + 9'),
    'g2-subtract-within-20-think-of-the-add-fact': S('Think of the add fact', ['think', [13, 8], [11, 6], [16, 7], [14, 9]], think20, '13 − 9'),
}

SKIP = {}
