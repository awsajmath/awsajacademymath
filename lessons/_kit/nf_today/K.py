"""Kindergarten: today's skill first (see README.md). The pictures (kgObj, kgTrack ...) are in lessons/player/nftoday-K.js."""
import json
import re

from kit import R, add, bond, one, rng, sub

DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
WORDS = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty']
SIDES = {'triangle': 3, 'square': 4, 'rectangle': 4, 'pentagon': 5, 'hexagon': 6, 'octagon': 8, 'plus': 12, 'star': 10, 'kite': 4, 'arrow': 7}


# ---- one problem
def pic(q, a, name, *v, say=None, how=None):
    """a picture problem: the question ends with "?" or "? □" """
    g = {'k': 'pic', 'n': name, 'v': list(v)}
    if say:
        g['say'] = say
    if how:
        g['how'] = how
    return [q, str(a), {'g': g}]


def some(L, k):
    return R.sample(list(L), k)


def cnt(n, w):
    return f'{n} {w}' + ('' if n == 1 else 's')


def sg(a, b):
    """two 2-digit numbers and a sign: hard spaces, so that the big text stays clear of the problem's number"""
    n = '\u00a0' if min(a, b) > 9 else ''
    return f'{a}{n} □ {n}{b}'


def sign(a, b):
    return [sg(a, b), '<' if a < b else '>' if a > b else '=']


def seq(a, j, box=3):
    """3 numbers of a count and the one to find (box: where it is)"""
    L = [a + i * j for i in range(4)]
    return [', '.join('□' if i == box else str(x) for i, x in enumerate(L)), str(L[box])]


def howmany(name, n, *v, q='How many? □', say='There are / □.', how=None):
    return pic(q, n, name, *v, say=say, how=how)


def yes(b):
    return 'yes' if b else 'no'


def mix4(f):
    """a set in which the answers are not all the same"""
    def g():
        for _ in range(500):
            L = f()
            if len({x[1] for x in L}) > 1 and len({str(x) for x in L}) == 4:
                return L
    return g


# ---- counting and numbers
def one_step(lo, hi, dirs, ban=(), first=None):
    def g():
        L = []
        for d in dirs():
            while True:
                n = rng(lo, hi)
                if (n, d) not in L and (n, d) not in ban and n not in [x[0] for x in L]:
                    break
            L.append((n, d))
        out = [[f'1 {"more" if d > 0 else "less"} than {n}', str(n + d)] for n, d in L]
        if first:
            n, d = L[0]
            out[0] = pic('Take 1 away. How many now? □', n - 1, 'kgObj', n, 'redcube', 1, say='Now there are / □.', how='1 less: the number before.') if d < 0 else pic(f'{n} and 1 more. How many now? □', n + 1, 'kgFrame', n, 1, say='Now there are / □.', how='1 more: the next number.')
        return out
    return g


def updown():
    return R.choice([[1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1]])


def tens50():
    """3 tens is the card, 4 tens is the exit ticket"""
    b = one(2, 5)
    a = one(4, 7 - b)
    return [pic('How many tens? □', a, 'kgBlk', a, 0, say='There are / □ tens.', how='Each stick is 1 ten.'), [f'{b} tens', str(b * 10)], [f'{a} tens', str(a * 10)] if a != 4 and R.random() < .5 else pic('How many? □', b * 10, 'kgBlk', b, 0, how='Count by tens.'), one([f'□ tens = {a * 10}', str(a)], seq(one(0, 10, 20), 10))]


def tens100():
    """tens, and tens with ones"""
    a, b, c, d = some([2, 3, 4, 5, 6, 8, 9], 4)
    o = rng(1, 9)
    return [pic('How many? □', a * 10, 'kgBlk', a, 0, how='Count by tens.'), [f'{b} tens', str(b * 10)], [f'□ tens = {c * 10}', str(c)], one([f'{d} tens and {o}', str(d * 10 + o)], ['10 tens', '100'])]


def column():
    P = [(1, 1), (1, 2), (2, 1), (2, 2), (3, 1), (1, 3), (3, 2), (2, 3)]
    M = [(2, 1), (3, 1), (3, 2), (4, 1), (4, 2), (4, 3), (5, 1), (5, 2), (5, 3), (5, 4)]
    a, b = some(P, 2)
    c, d = some(M, 2)
    def p(x, op):
        return pic('What is the answer? □', x[0] + x[1] if op == '+' else x[0] - x[1], 'kgCol', x[0], x[1], op, how='Look at the sign first.')
    return [p(a, '+'), p(c, '−'), p(b, '+'), p(d, '−')]


def back10():
    a, b = some(range(4, 11), 2)
    c, d = some([3, 4, 5, 6, 7, 9, 10], 2)
    return [seq(a, -1), [f'Before {c} is □', str(c - 1)], seq(b, -1), [f'Before {d} is □', str(d - 1)]]


def track(lo, hi, cross, back=1):
    """counting on and back; cross: the tens to go over"""
    def g():
        t, u = some(cross, 2) if len(cross) > 1 else (cross[0], cross[0])
        a, b = some(range(lo, hi - 3), 2)
        return [seq(a, 1), [f'After {t - 1} is □', str(t)] if R.random() < .5 else [f'Before {t} is □', str(t - 1)], seq(b + 3, -1) if back else seq(b, 1), seq(u - (3 if u == max(cross) else one(1, 2, 3)), 1)]
    return g


def by(j, top, ban=()):
    """counting in 2s, 5s or 10s, first with groups"""
    def g():
        m = top // j
        n = rng(2, 5)
        a, b = rng(0, m - 3), rng(3, m)
        x = rng(0, m - 3)
        L = [howmany('kgSame', n * j, n, j, how=f'Each group is {WORDS[j]}.') if j < 10 else howmany('kgBlk', n * j, n, 0, how='Each stick is 1 ten.'), seq(a * j, j), seq(x * j, j, 1), seq(b * j, -j)]
        return g() if any(p[0] in ban for p in L) else L
    return g


def count_kind(lo, hi, ban, kinds=('apple', 'car', 'star', 'ball', 'redcube', 'cookie')):
    def g():
        L = sorted(some([n for n in range(lo, hi + 1) if n not in ban], 4))
        K = some(kinds, 4)
        return [howmany('kgObj', n, n, k, how='Touch each one one time.') for n, k in zip(L, K)]
    return g


def larger():
    a, b, c = some([2, 3, 4, 6, 7], 3)
    d = one(2, 3, 4)
    n = rng(d + 2, 8)
    q = 'How many are red? □'
    say = 'There are / □ red.'
    return [pic(q, a, 'kgRed', a, rng(2, 4), say=say, how='Count only the red ones.'), pic(q, b, 'kgRed', b, rng(2, 5), 'yellowcube', say=say, how='Count only the red ones.'), pic('How many have a ring? □', d, 'kgObj', n, one('apple', 'car', 'ball'), 0, d, say='There are / □ in the ring.', how='Count only in the ring.'), pic(q, c, 'kgRed', c, rng(2, 4), say=say, how='Count only the red ones.')]


def count_on_from():
    a, b = some([1, 3, 4, 5, 6, 7], 2)
    c, d = some([1, 2, 3, 4, 5, 6], 2)
    x, y = rng(2, 4), rng(2, 4)
    return [seq(a, 1), [f'Start at {c}. Count on {x}: □', str(c + x)], seq(b, 1), [f'Start at {d}. Count on {y}: □', str(d + y)]]


def within20():
    a, b = some([2, 4, 5, 6, 7, 8, 9], 2)
    x, y = rng(10, 15), rng(13, 19)
    return [howmany('kgFrame', 10 + a, 10, a, how='A full frame is ten. Count on.'), seq(x, 1), howmany('kgFrame', 10 + b, 10, b, how='A full frame is ten. Count on.'), seq(y, -1)]


def words():
    L = some([0, 1, 2, 4, 6, 7, 9, 10], 4)
    if not L[2]:
        L[1], L[2] = L[2], L[1]
    def w(n):
        gap = '\u00a0' * max(1, 6 - len(WORDS[n]))  # a short word stays clear of the number circle
        return [f'{WORDS[n]}{gap} = {gap}□', str(n)]
    return [w(L[0]), w(L[1]), pic('Which word is it?', WORDS[L[2]], 'kgFrame', L[2], 0, how='Count. Then say the word.'), w(L[3])]


def represent():
    a, b, c, d = some([3, 4, 5, 6, 8, 9, 10], 4)
    k = some(['cookie', 'apple', 'bird', 'star', 'ball'], 2)
    q = '1 counter for each. How many? □'
    return [pic(q, a, 'kgObj', a, k[0], say='I need / □ counters.', how='Count each one one time.'), howmany('kgFrame', c, c, 0, how='A full row is five.'), pic(q, b, 'kgObj', b, k[1], say='I need / □ counters.', how='Count each one one time.'), howmany('kgFrame', d, d, 0, how='A full row is five.')]


def verbal():
    a, b = some([10, 11, 20, 21, 22, 23, 24, 25, 30], 2)
    x = rng(10, 24)
    if x in (16, 17):
        x = 21
    return [[f'After {a} is □', str(a + 1)], seq(x, 1), [f'After {b} is □', str(b + 1)], seq(rng(26, 32), -1)]


# ---- comparing and order
def more_fewer():
    def p(q, w):
        a, b = some(range(2, 9), 2)
        big = 'A' if a > b else 'B'
        return pic(q, big if w == 'more' else ('B' if big == 'A' else 'A'), 'kgAb', [a, b], say='□ / has ' + w + '.', how='The long row has more.')
    def s():
        a = rng(2, 8)
        b = one(a, one(*[x for x in range(2, 9) if x != a]))
        return pic('A has more, fewer or the same?', 'more' if a > b else 'fewer' if a < b else 'the same', 'kgAb', [a, b], say='Row A has / □.', how='Look at the ends of the rows.')
    return [p('Which has more?', 'more'), p('Which has fewer?', 'fewer'), s(), s()]


def matching():
    K = some([('cat', 'ball'), ('child', 'apple'), ('dog', 'bone'), ('bird', 'worm')], 4)
    out = []
    for i, (x, y) in enumerate(K):
        a = rng(2, 5)
        b = one(a, a - 1, a + 1)
        out.append(pic(f'Can each {x} have {"an" if y[0] == "a" else "a"} {y}?', yes(b >= a), 'kgMatch', a, b, x, y, 1 if i == 0 else 0, say='□.', how='Match one to one.'))
    return out


def signs10():
    a = [tuple(some(range(1, 11), 2)) for _ in range(3)]
    e = rng(1, 10)
    L = [sign(*x) for x in a]
    L.insert(rng(1, 3), sign(e, e))
    if {x[1] for x in L} == {'<', '>', '='}:
        return L
    return signs10()


def signs20():
    a = [(rng(10, 20), rng(1, 9)), tuple(some(range(11, 21), 2)), tuple(some(range(11, 21), 2))]
    L = [sign(*x) for x in a]
    L.insert(rng(1, 3), sign(*one(some(range(11, 21), 2), [15, 15], [20, 20], [12, 12])))
    return L if {'<', '>'} <= {x[1] for x in L} else signs20()


def signs100():
    t = some(range(2, 10), 2)
    a = [x * 10 for x in t]
    u, v = some(range(2, 10), 2)
    lo, hi = min(u, v), max(u, v)
    trap = [lo * 10 + rng(6, 9), hi * 10 + rng(1, 4)]
    R.shuffle(trap)
    x, y = some(range(3, 9), 2)
    z = rng(2, 9) * 10
    L = [sign(*a), sign(x * 10 + rng(1, 9), y * 10 + rng(1, 9)), sign(*trap), sign(*one((z - 1, z), (z, z - 1), (z + 1, z)))]
    return L if {'<', '>'} <= {q[1] for q in L} else signs100()


def signs_tens():
    T = some(range(2, 9), 4)
    L = []
    for i, t in enumerate(T):
        a, b = some(range(1, 10), 2)
        if i == 3 and R.random() < .4:
            b = a
        L.append(sign(t * 10 + a, t * 10 + b))
    return L if {'<', '>'} <= {q[1] for q in L} else signs_tens()


def units_ab(unit, things, w1, w2, last):
    """two rows of cups or cubes: which holds more, which is heavier"""
    def g():
        P = [some(range(2, 9), 2) for _ in range(4)]
        def ab(p, q, w, big):
            t = some(things, 2) if len(things) > 1 else things * 2
            m = (p[0] > p[1]) == big
            return pic(q, 'A' if m else 'B', 'kgMeas', [[t[0], unit, p[0]], [t[1], unit, p[1]]], say='□ / ' + w + '.', how=f'Count the {unit}s.')
        a, b = P[3]
        return [ab(P[0], f'Which {w1}?', w1, True), ab(P[1], f'Which {w2}?', w2, False), ab(P[2], f'Which {w1}?', w1, True), last(max(a, b), min(a, b), a, b, things)]
    return g


def cups_last(hi, lo, a, b, t):
    return [f'{cnt(a, "cup")} □ {cnt(b, "cup")}', '<' if a < b else '>']


def mass_last(hi, lo, a, b, t):
    x = some(t, 2)
    return pic('How many more cubes? □', hi - lo, 'kgMeas', [[x[0], 'cube', hi], [x[1], 'cube', lo]], say='A is / □ cubes heavier.', how='Match them. Count the extra.')


def lengths():
    def p(q, w, big, tall):
        a, b = some(range(3, 9) if not tall else range(2, 7), 2)
        m = (a > b) == big
        return pic(q, 'A' if m else 'B', 'kgLong' if tall == 0 else 'kgAb', *([a, b] if tall == 0 else [[a, b], tall == 2]), say=f'□ / is {w}.', how='They start at the same line. Look at the ends.')
    L = [p('Which is longer?', 'longer', True, 0), p('Which is taller?', 'taller', True, 2), p('Which is shorter?', 'shorter', False, one(0, 1)), p(*one(('Which is longer?', 'longer', True, 1), ('Which is shorter?', 'shorter', False, 2)))]
    return L


def volume():
    def p(q, w, big, n=2):
        L = some([1, 2, 3, 4, 5, 6, 7, 8, 9], n)
        while min(abs(x - y) for i, x in enumerate(L) for y in L[:i]) < 2:
            L = some(range(1, 10), n)
        return pic(q, 'ABC'[L.index(max(L) if big else min(L))], 'kgGlasses', L, say='□ / has ' + w + '.', how='Look how high the water is.')
    return [p('Which has more water?', 'more', True), p('Which has less water?', 'less', False), p('Which has the most water?', 'the most', True, 3), p('Which has the least water?', 'the least', False, 3) if R.random() < .5 else p('Which has less water?', 'less', False)]


def full_empty():
    def lv(n, s):
        a = {0: 'empty', 1: 'nearly empty', 9: 'nearly full', 10: 'full'}[n]
        return pic('How full is it?', a, 'kgGlasses', [n], [s], say='It is / □.', how='Look at the top of the water.')
    def hold():
        B = ['spoon', 'cup', 'jug', 'bucket', 'bath']
        a, b = some([x for x in B if x != 'bucket'], 2)
        return pic('Which can hold more?', 'A' if B.index(a) > B.index(b) else 'B', 'kgHold', [a, b], say='□ / can hold more.', how='Think: which takes more water?')
    a, b, c = some([0, 1, 9, 10], 3)
    return [lv(a, one(0, 2)), hold(), lv(b, one(0, 2)), lv(c, one(0, 2))]


def heavy():
    B = ['feather', 'pencil', 'apple', 'book']
    def p(q, w, big):
        a, b = some(range(4), 2)
        t = 1 if a > b else -1
        return pic(q, B[a] if (a > b) == big else B[b], 'kgScale', t, B[a], B[b], say=f'The □ / is {w}.', how='The low side is heavier.')
    def same():
        a, b = one(('ball', 'apple'), ('apple', 'ball'), ('can', 'melon'), ('melon', 'can'), ('book', 'can'))
        t = one(0, 0, 1)
        return pic('Are they the same?', yes(t == 0), 'kgScale', t, a, b, say='□.', how='A level scale means the same.')
    return [p('Which is heavier?', 'heavier', True), p('Which is lighter?', 'lighter', False), same(), p(*one(('Which is heavier?', 'heavier', True), ('Which is lighter?', 'lighter', False)))]


def order20():
    def s(teen):
        L = some(range(11, 21) if teen else [rng(0, 9), rng(10, 14), rng(15, 20)], 3)
        return L if sorted(L) != [16, 17, 18] else s(teen)
    def p(w, f, L):
        return pic(f'Which is {w}? □', f(L), 'kgCards', L, say=f'□ / is {w}.', how='Look at the tens first. Then the ones.')
    return [p('the smallest', min, s(0)), p('the greatest', max, s(1)), p('the smallest', min, s(1)), p('in the middle', lambda L: sorted(L)[1], s(one(0, 1)))]


def order10():
    def s():
        L = some(range(1, 10), 3)
        return L if sorted(L) != [2, 5, 8] else s()
    def c(w, f):
        L = s()
        return pic(f'Which is {w}? □', f(L), 'kgCards', L, say=f'□ / is {w}.')
    def g(w, f):
        L = some(range(1, 7), 3)
        return pic(f'Which is {w}?', 'ABC'[L.index(f(L))], 'kgAb', L, True, say=f'□ / is {w}.', how='Look at the tops.')
    return [g('the greatest', max), g('the smallest', min), c('the smallest', min), c('the greatest', max)]


def ordinal():
    N = ['1st', '2nd', '3rd', '4th', '5th']
    C = ['red', 'blue', 'green', 'yellow', 'orange']
    S = ['circle', 'square', 'triangle', 'star', 'heart', 'rectangle']
    a, b, c = some([1, 2, 4, 5], 2) + [3]
    def color(i):
        q = some(C, 5)
        return pic(f'What color is {N[i - 1]}?', q[i - 1], 'kgQueue', q, say=f'{N[i - 1]} is / □.', how='Start at the front.')
    q = some(S, 5)
    return [color(a), pic('Which place has the ring?', N[b - 1], 'kgQueue', some(C, 5), b, say='It is / □.', how='Start at the front.'), color(c), pic('Which shape is last?', q[4], 'kgQueue', q, say='The last one is / □.', how='Last is at the end.') if R.random() < .5 else pic(f'Which shape is {N[b - 1]}?', q[b - 1], 'kgQueue', q, say=f'{N[b - 1]} is / □.', how='Start at the front.')]


# ---- number lines
def arrow_at(lo, hi, v, lab):
    return pic('What number is it? □', v, 'kgArrow', lo, hi, v, lab, say='The arrow is at / □.', how='Start at a number you know. Count the marks.')


def line10():
    a, b = some([1, 2, 3, 4, 6, 8, 9], 2)
    n, m = some([1, 2, 3, 4, 5, 6, 7, 8, 9], 2)
    d = one(1, -1)
    x = rng(2, 4)
    y = rng(x + 1, 9)
    return [arrow_at(0, 10, a, 2), one(seq(m if m < 8 else 4, 1), seq(m if m < 8 else 4, 1, 1)), [f'1 {"more" if d > 0 else "less"} than {n}', str(n + d)], pic('How many jumps? □', x, 'kgJumps', y, x, 1, say='There are / □ jumps.', how='Count the jumps, not the numbers.') if R.random() < .5 else arrow_at(0, 10, b, 1)]


def line20():
    a, c = rng(8, 15), rng(9, 17)
    b = rng(12, 19)
    n = one(11, 12, 13, 14, 15, 16)
    L = [seq(a, 1), seq(b, -1), seq(c, 1, 1), [f'After {n} is □', str(n + 1)]]
    return L


def use20():
    a, b = one(2, 3, 4, 6, 8, 9), one(11, 12, 13, 14, 16, 17, 18, 19)
    n = rng(11, 19)
    d = one(1, -1)
    return [arrow_at(0, 10, a, 1), [f'1 {"more" if d > 0 else "less"} than {n}', str(n + d)], arrow_at(10, 20, b, 1), seq(rng(10, 16), 1, 1)]


def line50():
    t, u = some([10, 20, 30, 40], 2)
    x, y = rng(1, 9), one(2, 3, 4, 6, 7, 8)
    c = one(*[v for v in range(22, 48) if v not in range(29, 35)])
    return [arrow_at(t, t + 10, t + x, 2), seq(c, 1, one(1, 3)), arrow_at(u, u + 10, u + y, 1), seq(one(0, 10, 20), 10) if R.random() < .5 else seq(rng(24, 49), -1)]


def line100():
    t = one(50, 60, 80, 90)
    x = one(2, 3, 4, 6, 7, 8, 9)
    n = one(59, 69, 79, 89, 99, 67, 84, 58, 95)
    return [seq(rng(51, 96), 1, one(1, 3)), arrow_at(t, t + 10, t + x, 1), [f'After {n} is □', str(n + 1)], seq(one(0, 10, 20, 30, 40, 50, 60), 10, one(1, 3))]


def estimate(T, ban):
    def g():
        def ab(t):
            a, b = one((1, 4), (2, 6), (3, 7), (2, 9), (4, 8), (3, 9), (1, 7), (4, 9), (1, 5), (6, 9))
            v = t + one(a, b)
            if v in ban or v - t == 5:
                return ab(t)
            L = [t + a, t + b]
            if R.random() < .5:
                L.reverse()
            return pic(f'Which arrow shows {v}?', 'AB'[L.index(v)], 'kgArrows', t, t + 10, L, 1, say=f'□ / shows {v}.', how='Is it before or after halfway?')
        t = [one(*T) for _ in range(4)]
        half = [f'Halfway from {t[0]} to {t[0] + 10} is □', str(t[0] + 5)]
        v = one(1, 2, 3, 4, 6, 7, 8, 9)
        while t[3] + v in ban:
            v = one(1, 2, 3, 4, 6, 7, 8, 9)
        bf = pic(f'Is {t[3] + v} before or after halfway?', 'before' if v < 5 else 'after', 'kgLine', t[3], t[3] + 10, say='It is / □ halfway.', how='Find halfway first.')
        p = q = ab(t[1])
        while q[0] == p[0]:
            q = ab(t[2])
        return [half if len(T) > 1 else pic('What number is halfway? □', 15, 'kgArrow', 10, 20, 15, 0, say='Halfway is / □.', how='It is in the middle.'), p, q, bf]
    return g


# ---- tens and ones
def tens_ones(ban):
    def g():
        P = []
        while len(P) < 4:
            p = (rng(1, 4), rng(1, 9))
            if p not in P and p != ban:
                P.append(p)
        a, b, c, d = P
        return [howmany('kgBlk', a[0] * 10 + a[1], *a, how='Count the tens. Then the ones.'), [f'{cnt(b[0], "ten")} and {cnt(b[1], "one")}', str(b[0] * 10 + b[1])], pic('How many tens? □', c[0], 'kgBlk', *c, say='There are / □ tens.' if c[0] > 1 else 'There is / □ ten.', how='Each stick is 1 ten.') if R.random() < .5 else pic('How many ones? □', c[1], 'kgBlk', *c, say='There are / □ ones.' if c[1] > 1 else 'There is / □ one.', how='Count the small cubes.'), [f'{cnt(d[0], "ten")} and {cnt(d[1], "one")}', str(d[0] * 10 + d[1])]]
    return g


def break_apart():
    P = some([n for n in range(21, 60) if n % 10 and n != 35], 4)
    t = [n // 10 * 10 for n in P]
    return [howmany('kgBlk', P[0], P[0] // 10, P[0] % 10, how='Count the tens. Then the ones.'), [f'{P[1]} = {t[1]} + □', str(P[1] - t[1])], [f'{P[2]} = □ + {P[2] - t[2]}', str(t[2])], [f'{P[3]} = □ tens and {cnt(P[3] % 10, "one")}', str(P[3] // 10)]]


def teens(L, last):
    """the numbers L of the lesson (last: the exit ticket's number, in other questions)"""
    def g():
        n = one(*L)
        o = n - 10
        x = some([howmany('kgFrame', n, 10, o, how='A full frame is ten.'), [f'{n} is 1 ten and □ {"one" if o == 1 else "ones"}', str(o)], [f'10 + {o}', str(n)]], 2)
        y = one([f'{last} = 10 + □', str(last - 10)], [f'{WORDS[last]} = □', str(last)], [f'{last - 2}, {last - 1}, □', str(last)])
        return [x[0], [f'1 ten and {cnt(o, "one")}', str(n)], x[1], y]
    return g


def ten():
    a, b = some([1, 3, 4, 5, 6, 7, 9], 2)
    c = one(5, 6, 7, 8, 9)
    d = one(10, 10, 9, 8)
    n = d if d < 10 else one(3, 4, 5, 6, 7)
    q = pic('Is it 10?', yes(d == 10), 'kgFrame', n, 0 if d < 10 else 10 - n, say='□.', how='A full frame is ten.')
    return [q, pic('How many more make 10? □', 10 - c, 'kgFrame', c, 0, say='□ more / makes 10.', how='Count the empty boxes.'), [f'{a} and {10 - a} make □', '10'], [f'{b} and □ make 10', str(10 - b)]]


def twenty():
    return some([howmany('kgFrame', 20, 10, 10, how='A full frame is ten.'), howmany('kgBlk', 20, 2, 0, how='Each stick is 1 ten.'), ['1 more than 19', '20'], ['2 tens', '20'], ['17, 18, 19, □', '20'], ['twenty = □', '20'], ['10 + 10', '20'], ['20 is □ ones', '20'], ['10 is □ ten', '1'], ['20 = 10 + □', '10']], 4)


# ---- adding
def add_groups():
    n = [(g, k) for g in range(2, 6) for k in (2, 3, 5, 10) if g * k <= 30 and (g, k) != (3, 2) and (k != 3 or g == 2)]
    a, b, c, d = some(n, 4)
    def s(p):
        return [' + '.join([str(p[1])] * p[0]), str(p[0] * p[1])]
    if a[1] == 10:
        a, b = b, a
    if a[1] == 10:
        return add_groups()
    return [howmany('kgSame', a[0] * a[1], *a, how='Count in groups.'), s(b), s(c), s(d)]


def teen_add():
    while True:
        a, b, c, d = rng(2, 7), rng(2, 6), rng(2, 7), rng(2, 6)
        if a + b < 10 and c + d < 10 and {a, b} != {6, 3} and {c, d} != {6, 3} and {a, b} != {c, d}:
            return [add(a, b), add(10 + a, b), add(c, d), add(10 + c, d)]


def teen_sub():
    while True:
        a, b, c, d = rng(4, 9), rng(1, 7), rng(4, 9), rng(1, 7)
        if a > b and c > d and (a, b) != (6, 3) and (c, d) != (6, 3) and (a, b) != (c, d):
            return [sub(a, b), sub(10 + a, b), sub(c, d), sub(10 + c, d)]


def one_two():
    n = some(range(3, 9), 4)
    return [add(n[0], 1), sub(n[1], 1), add(n[2], 2), sub(n[3], 2)]


def pairs(ban, lo=2, hi=10, big=1):
    P = [(a, b) for a in range(1, 10) for b in range(1, 6) if lo < a + b <= hi and (not big or a >= b) and {a, b} not in [set(x) for x in ban]]
    return P


def add_more():
    a, b, c, d = some(pairs([(6, 2), (5, 3)], 4), 4)
    return [pic(f'{a[0]} and {a[1]} more. How many? □', sum(a), 'kgFrame', *a, say='Now there are / □.', how='Start with the first number. Count on.'), add(*b), add(*c), bond(d[0], sum(d))]


def together():
    a, b, c, d = some(pairs([(5, 3), (4, 5)], 4, big=0), 4)
    q = 'What is the whole? □'
    return [pic(q, sum(a), 'kgKinds', *a, 'red', 'yellow', say='The whole is / □.', how='Count both parts.'), pic(q, sum(b), 'kgBond', None, *b, say='The whole is / □.', how='Put the parts together.'), add(*c), add(*d)]


def problems():
    a, b, c = some([p for p in pairs([(5, 3)], 4) if p[1] > 1], 3)
    w = one('cats', 'cars', 'pens', 'cookies', 'stickers')
    x, y = one('balls', 'books', 'apples', 'dates'), rng(1, 9)
    e = one(*[(p, q, r) for p in range(1, 5) for q in range(1, 5) for r in range(2, 5) if p + q + r <= 10 and p + q < 8])
    return [[f'{a[0]} {w} and {a[1]} {w}', str(sum(a))], [f'{b[0]} {x} and {b[1]} more', str(sum(b))], add(y, 10 - y) if {y, 10 - y} != {5, 3} else add(*c), [f'{e[0]} + {e[1]} + {e[2]}', str(sum(e))]]


def count_on():
    a = R.sample([(4, 2), (4, 3), (5, 2), (5, 3), (5, 4), (6, 2), (6, 3), (6, 4), (7, 2), (8, 2), (4, 4), (3, 4)], 4)
    return [add(*x) for x in sorted(a, key=sum)]


def doubles(L):
    def g():
        a, b, c = some(L, 3)
        P = [pic('How many in all? □', 2 * a, 'kgDbl', a, say=f'Double {a} / is □.', how='Two rows. The same.'), [f'Double {b}', str(2 * b)], add(c, c), [f'Double {a}', str(2 * a)]]
        P[2 if R.random() < .5 else 1] = [f'Double {c}', str(2 * c)] if P[1][0] != f'Double {c}' else P[1]
        if not any(x[0] == f'Double {b}' for x in P):
            P[2] = [f'Double {b}', str(2 * b)]
            P[1] = [f'Double {c}', str(2 * c)]
        return P
    return g


def near():
    a, b = sorted(some([2, 3, 4, 5, 6], 2))
    return [add(a, a), add(a, a + 1), add(b, b), add(b + 1, b) if R.random() < .5 else add(b, b + 1)]


def swap():
    while True:
        a, b = rng(1, 8), rng(1, 8)
        if a != b and 4 < a + b <= 10 and {a, b} != {6, 1}:
            w = a + b
            return [add(a, b), add(b, a), [f'{w} = {a} + □', str(b)], [f'{w} = {b} + □', str(a)]]


def eight():
    while True:
        a, b = rng(1, 9), rng(1, 9)
        if a != b and 4 < a + b <= 10 and {a, b} != {2, 5}:
            w = a + b
            return [add(a, b), sub(w, a), sub(w, b), [f'{a} = {w} − □', str(b)]]


def family20():
    while True:
        a, b = rng(10, 16), rng(2, 9)
        if a + b < 20:
            w = a + b
            return [add(a, b), add(b, a), sub(w, a), sub(w, b)]


def parts_wholes():
    a, b, c, d = some(pairs([(2, 4)], 4, 9, 0), 4)
    q = 'What is the whole? □'
    def p(n, x, kx, ky):
        return pic(q, sum(x), n, *x, *([kx, ky] if kx else []), say='The whole is / □.', how='Count both parts.')
    return [p('kgKinds', a, 'blue', 'red'), p('kgKinds', b, 'apple', 'ball'), pic(q, sum(c), 'kgBond', None, *c, say='The whole is / □.', how='Put the parts together.'), pic('What is the other part? □', d[1], 'kgBond', sum(d), d[0], None, say='The other part is / □.', how='Count on to the whole.')]


def part_whole():
    L = some(pairs([(3, 5)], 3, 10, 0), 4)
    S = ['t', 'l', 'b', one('t', 'l')]
    out = [pic('What is the whole? □', sum(x), 'kgBond', None, *x, s, say='The whole is / □.', how='Put the parts together.') for x, s in zip(L, S)]
    a = L[3]
    out[3] = pic('Which number is the whole? □', sum(a), 'kgBond', sum(a), *a, one('l', 'b'), say='The whole is / □.', how='The whole joins to both parts.')
    return out


def find_part():
    P = some(pairs([(2, 3)], 4, 10, 0), 4)
    def b(p):
        return pic('What is the other part? □', p[1], 'kgBond', sum(p), p[0], None, say='The other part is / □.', how='Count on to the whole.')
    return [b(P[0]), bond(P[1][0], sum(P[1])), b(P[2]), bond(P[3][0], sum(P[3]), 1)]


def bonds10():
    a = some([1, 2, 4, 5, 6, 8, 9], 4)
    return [pic('How many more make 10? □', 10 - a[0], 'kgFrame', a[0], 0, say='□ more / makes 10.', how='Count the empty boxes.'), bond(a[1], 10), bond(a[2], 10), bond(a[3], 10, 1)]


def bonds9():
    P = some(pairs([(6, 2)], 3, 9, 0), 4)
    a = P[0]
    return [pic('What is the other part? □', a[1], 'kgBond', sum(a), a[0], None, say='The other part is / □.', how='Count on to the whole.'), bond(P[1][0], sum(P[1])), bond(P[2][0], sum(P[2]), 1), bond(P[3][0], sum(P[3]), 2)]


def sentences():
    P = some(pairs([(3, 4)], 3, 10, 0), 4)
    a = P[0]
    return [pic('What is the whole? □', sum(a), 'kgBond', None, *a, say='The whole is / □.', how='Put the parts together.'), add(*P[1]), [f'□ = {P[2][0]} + {P[2][1]}', str(sum(P[2]))], [f'{sum(P[3])} = {P[3][0]} + □', str(P[3][1])]]


def all_bonds():
    w = one(6, 7, 8, 9, 10)
    s = rng(0, w - 3)
    return [[f'{w - i} + □ = {w}', str(i)] for i in range(s, s + 4)]


def to20():
    a = one(4, 6, 7, 8, 9, 2, 3)
    b, c = some([x for x in (2, 3, 4, 5, 6, 7, 8) if x != a], 2)
    if a == 9:
        a = 8 if 8 not in (b, c) else 5 if 5 not in (b, c) else 4
    if a in (b, c):
        return to20()
    return [bond(a, 10), bond(10 + a, 20), bond(10 + b, 20), bond(10 + c, 20, one(1, 2))]


# ---- taking away
def count_back():
    a = R.sample([(6, 2), (7, 2), (7, 3), (7, 4), (8, 2), (8, 3), (8, 5), (9, 3), (9, 4), (9, 5), (10, 3), (10, 4), (10, 5), (10, 6)], 4)
    return [sub(*x) for x in sorted(a)]


def subs(ban, lo=5):
    return [(w, a) for w in range(lo, 11) for a in range(1, w) if (w, a) not in ban and w - a < 9 and a < 8]


def sub_part():
    a, b, c, d = sorted(some(subs([(6, 2), (6, 4)]), 4))
    return [pic('What is the other part? □', a[0] - a[1], 'kgBond', a[0], a[1], None, say='The other part is / □.', how='Take the part from the whole.'), sub(*b), sub(*c), sub(*d)]


def differ():
    P = some([(w, a) for w, a in subs([(9, 5), (9, 4)]) if a > 1 and w - a > 1], 4)
    def p(x, q, w, how):
        return pic(q, x[0] - x[1], 'kgRows', x[0], x[1], say=f'□ {w}.', how=how)
    return [p(P[0], 'How many more blue? □', 'more', 'Match them. Count the extra.'), p(P[1], 'How many fewer orange? □', 'fewer', 'Match them. Count the extra.'), sub(*P[2]), sub(*P[3])]


def take_away():
    P = sorted(some(subs([(8, 2), (8, 6)]), 4))
    a = P[0]
    return [pic('How many are left? □', a[0] - a[1], 'kgFrame', a[0], 0, {'cross': a[1]}, say='There are / □ left.', how='Count the ones with no cross.'), sub(*P[1]), sub(*P[2]), sub(*P[3])]


def cross_out():
    P = sorted(some(subs([(6, 4)]), 4))
    K = some(['apple', 'car', 'cookie', 'bird', 'ball'], 2)
    def p(x, k):
        return pic('How many are left? □', x[0] - x[1], 'kgObj', x[0], k, x[1], say='Now there are / □.', how='Count the ones with no cross.')
    def t(x):
        return [f'First {x[0]}. Take away {x[1]}. Now □', str(x[0] - x[1])]
    return [p(P[0], K[0]), t(P[1]), p(P[2], K[1]), t(P[3])]


def sub_line():
    P = sorted(some([x for x in subs([(9, 3), (9, 6)], 4) if x[1] < 6], 4))
    a = P[1]
    return [sub(*P[0]), pic('Where do you land? □', a[0] - a[1], 'kgJumps', a[0], a[1], 1, 1, say='You land on / □.', how='Count back from the start.'), sub(*P[2]), sub(*P[3])]


def missing():
    P = some(pairs([(2, 7)], 4, 10, 0), 4)
    a, b, c, d = P
    return [bond(a[0], sum(a)), bond(b[0], sum(b)), [f'{sum(c)} − □ = {c[1]}', str(c[0])], [f'□ + {d[0]} = {sum(d)}', str(d[1])]]


# ---- groups, halves, fourths
def recog_groups():
    def eqv(e):
        k, n = rng(2, 4), rng(2, 6)
        L = [n] * k
        if not e:
            L[rng(0, k - 1)] += one(1, -1) if n > 2 else 1
        return pic('Are the groups equal?', yes(e), 'kgGroups', L, say='□.', how='Count each group.')
    k, n = rng(2, 5), rng(2, 6)
    q = pic('How many equal groups? □', k, 'kgSame', k, n, say='There are / □ equal groups.') if R.random() < .5 else pic('How many in each group? □', n, 'kgSame', k, n, say='There are / □ in each group.')
    e = [True, False]
    R.shuffle(e)
    return [eqv(e[0]), eqv(e[1]), q, eqv(one(True, False))]


def arrays():
    P = [(r, c) for r in range(2, 6) for c in range(2, 6) if r != c and (r, c) not in ((2, 4), (4, 2))]
    a, b, c, d = some(P, 4)
    return [pic('How many rows? □', a[0], 'kgArr', *a, 'r', say='There are / □ rows.', how='Rows go side to side.'), pic('How many in each row? □', b[1], 'kgArr', *b, 'r', say='There are / □ in each row.', how='Count one row.'), pic('How many columns? □', c[1], 'kgArr', *c, say='There are / □ columns.', how='Columns go up and down.'), pic('How many in all? □', d[0] * d[1], 'kgArr', *d, say='There are / □ in all.', how='Count in rows.')]


def grouping():
    P = [(g, n) for g in range(2, 7) for n in (2, 3, 4, 5) if g * n <= 20 and (g, n) not in ((3, 5), (6, 3)) and g < 6]
    a, b, c, d = some(P, 4)
    def r(p):
        return pic(f'How many groups of {p[1]}? □', p[0], 'kgRings', *p, say=f'□ groups / of {p[1]}.', how='Count the rings.')
    def l(p):
        return pic(f'How many groups of {p[1]}? □', p[0], 'kgLoose', p[0] * p[1], p[1] if p[1] > 3 else 6, say=f'□ groups / of {p[1]}.', how=f'Ring {p[1]} each time.')
    return [r(a), r(b), l(c), l(d)]


def sharing():
    P = [(n * g, g) for g in (2, 3, 4, 5) for n in range(2, 7) if n * g <= 15 and (n * g, g) not in ((12, 3), (12, 4))]
    a, b, c, d = some(P, 4)
    q = 'How many on each plate? □'
    s = 'There are / □ on each plate.'
    def e(p):
        return pic(f'Share {p[0]}. How many each? □', p[0] // p[1], 'kgShare', *p, say='There are / □ on each plate.', how='Put 1 on each plate. Do it again.')
    return [pic(q, a[0] // a[1], 'kgSame', a[1], a[0] // a[1], say=s, how='Count one plate.'), e(b), e(c), e(d)]


def halves(ban, recog=0):
    def g():
        a, b, c = some([n for n in range(4, 19, 2) if n not in ban], 3)
        h = one(2, 3, 5, 6, 7, 8, 9)
        return [pic(f'What is half of {a}? □', a // 2, 'kgHalf', a, say=f'Half of {a} / is □.', how='Count one group.'), [f'Half of {b}', str(b // 2)], [f'Half of {c}', str(c // 2)], [f'{h} is half of □', str(2 * h)]]
    return g


def recog_half():
    def y(e):
        n = rng(2, 5)
        L = [n, n] if e else some([n, n + one(1, 2)], 2)
        return pic('Is each group half?', yes(e), 'kgGroups', L, say='□.', how='Half: two equal groups.')
    n, m = rng(2, 5), one(2, 3, 4, 5)
    e = [True, False]
    R.shuffle(e)
    return [y(e[0]), y(e[1]), pic(f'{n} is half of what number? □', 2 * n, 'kgGroups', [n, n], say=f'{n} is half of / □.', how='Count both groups.'), y(False) if R.random() < .5 else [f'Half of {2 * m}', str(m)]]


def fourths(ban, recog=0):
    """fourths of 4, 8, 12, 16, 20 (24): one number is kept for the card"""
    def g():
        a, b, c = some([n for n in (4, 8, 12, 16, 20) if n not in ban], 3)
        def y(e):
            n = rng(2, 4)
            L = [n] * 4
            if not e:
                L = one([n, n, n, n + 1], [n, n + 1, n, n], [n] * 3, [n - 1, n, n, n])
            return pic('Does it show fourths?', yes(e), 'kgGroups', L, say='□.', how='Fourths: four equal groups.')
        p = pic(f'What is a fourth of {a}? □', a // 4, 'kgFourth', a, say=f'A fourth of {a} / is □.', how='Count one group.')
        if recog:
            e = [True, False]
            R.shuffle(e)
            return [y(e[0]), p, y(e[1]), [f'A fourth of {b}', str(b // 4)]]
        d = one(a, b, c)
        return [p, [f'A fourth of {b}', str(b // 4)], [f'A fourth of {c}', str(c // 4)], pic(f'Share {d}. How many each? □', d // 4, 'kgShare', d, 4, say='There are / □ on each plate.', how='Put 1 on each plate. Do it again.')]
    return g


def cut_ab(n):
    """which one is cut in the right place?"""
    w = 'in half' if n == 2 else 'into fourths'
    def g():
        def ab():
            sh = one('rect', 'square', 'circle')
            x = [one(0, 1, 2) if sh != 'circle' and (n == 2 or sh != 'rect') else one(0, 1), 'x']
            R.shuffle(x)
            return pic(f'Which is cut {w}?', 'BA'[x.index('x')], 'kgCutAB', sh, n, x, say=f'□ / is cut {w}.', how='The parts are equal.')
        def eq():
            sh = one('rect', 'square', 'circle')
            m = one(2, 4)
            return pic('How many equal parts? □', m, 'kgCut', sh, m, one(0, 1), say='There are / □ equal parts.', how='Count the parts.')
        def on():
            sh = one('rect', 'square', 'circle')
            k = one(1, 1, 2 if n == 2 else 3)
            return pic('Is only half blue?' if n == 2 else 'Is only one fourth blue?', yes(k == 1), 'kgCut', sh, n, one(0, 1), k, say='□.', how='Look for 1 of the equal parts.')
        return [ab(), eq(), on(), ab()]
    return mix4(g)


def cut_yes(n):
    w = 'in half' if n == 2 else 'into fourths'
    def g():
        def y(e):
            sh = one('rect', 'square', 'circle')
            return pic(f'Is it cut {w}?', yes(e), 'kgCut', sh, n, 'x' if not e else one(0, 1) if sh == 'circle' or n == 4 and sh == 'rect' else one(0, 1, 2), say='□.', how='Are the parts equal?')
        def on():
            sh = one('rect', 'square', 'circle')
            k = one(1, 1, 2)
            return pic('Is only half shaded?' if n == 2 else 'Is only one fourth shaded?', yes(k == 1), 'kgCut', sh, n, one(0, 1), k, say='□.', how='Look for 1 of the equal parts.')
        e = [True, False]
        R.shuffle(e)
        return [y(e[0]), y(e[1]), on(), y(one(True, False))]
    return mix4(g)


def equal_parts():
    def cut(e):
        sh, n = one('rect', 'square', 'circle'), one(2, 2, 4)
        return pic('Are the parts equal?', yes(e), 'kgCut', sh, n, one(0, 1) if e else 'x', say='□.', how='Equal parts are the same size.')

    def grp(e):
        a = rng(2, 5)
        return pic('Are the groups equal?', yes(e), 'kgGroups', [a, a if e else one(*[x for x in range(2, 6) if x != a])], say='□.', how='Count each group.')
    e = [True, False]
    R.shuffle(e)
    f = [True, False]
    R.shuffle(f)
    return [cut(e[0]), grp(f[0]), cut(e[1]), grp(f[1])]


# ---- time, money, measuring
def before_after():
    L = ['wake up', 'breakfast', 'school', 'play', 'bed']
    P = []
    while len(P) < 4:
        i = rng(1, 3)
        a, b = L[rng(0, i - 1)], L[rng(i + 1, 4)]
        w = 'before' if len(P) % 2 == 0 else 'after'
        if (i, w) in [x[:2] for x in P] or (i == 2 and w == 'before' and a == 'wake up'):
            continue
        P.append((i, w, a, b))
    out = []
    for i, w, a, b in P:
        x = [a, b]
        R.shuffle(x)
        out.append(pic(f'What do I do {w} {"I play" if L[i] == "play" else L[i]}?', a if w == 'before' else b, 'kgDay', x, say='□.', how='Think of your day.'))
    return out


def days():
    a, b, c, d = some(range(7), 4)
    def t(i, up):
        return pic('What day is tomorrow?' if up else 'What day was yesterday?', DAYS[(i + (1 if up else -1)) % 7], 'kgWeek', i, say='It is / □.' if up else 'It was / □.', how='Tomorrow: go right. Yesterday: go left.')
    if a == 1:
        a, b = b, a
    if d == 1:
        d, b = b, d
    return [t(a, True), pic('Which day is missing?', DAYS[c], 'kgWeek', None, c, say='□ / is missing.', how='Say the days in order.'), t(b, False), t(d, True)]


def months():
    a, b, c, d = some([i for i in range(1, 11) if i not in (4, 5)], 4)
    how = 'Say the months in order.'
    return [pic('Which month is next?', MONTHS[a + 1] if a != 4 else 'June', 'kgMonths', [a - 1, a, a + 1], 2, say='Next is / □.', how=how), pic('Which month is missing?', MONTHS[b], 'kgMonths', [b - 1, b, b + 1], 1, say='□ / is missing.', how=how), pic(f'Which month is before {MONTHS[c]}?', MONTHS[c - 1], 'kgMonths', [c - 1, c, c + 1], 0, say='Before is / □.', how=how), pic('Which month is next?', MONTHS[d + 1], 'kgMonths', [d - 1, d, d + 1], 2, say='Next is / □.', how=how)]


def units_time():
    T = {'seconds': ['clap 1 time', 'sneeze', 'say your name', 'sit down'], 'minutes': ['brush your teeth', 'eat breakfast', 'read a short book'], 'hours': ['sleep at night', 'fly to London', 'a school day']}
    def p(u):
        t = one(*T[u])
        return pic('Seconds, minutes or hours?', u, 'kgAct', t, say='It takes / □.', how='Seconds are short. Hours are long.')
    L = [p('seconds'), p('hours'), p('minutes'), p(one(*T))]
    a, b = one(('1 hour', '1 minute'), ('1 minute', '10 seconds'), ('1 minute', '1 second'), ('1 hour', '10 seconds'))
    if R.random() < .5:
        L[3] = pic('Which time is longer?', a, 'kgAct', ' or '.join(some([a, b], 2)), say='□ / is longer.', how='Seconds are short. Hours are long.')
    return L


def coins_count():
    P = [(5, n) for n in (2, 3, 4, 5, 6)] + [(10, n) for n in (2, 3, 4)] + [(1, n) for n in (3, 4, 5, 6)]
    a = one(*[p for p in P if p[0] == 1])
    b, c = some([p for p in P if p[0] == 5], 2)
    d = one(*[p for p in P if p[0] == 10])
    L = [b, d, c, a]
    if R.random() < .5:
        L = [d, b, c, one(*[p for p in P if p[0] == 10 and p != d])]
    return [pic('How many dirhams? □', v * n, 'kgCoins', [v] * n, say='The total is / □ dirhams.', how=f'Count in {WORDS[v]}s.') for v, n in L]


def coin_names():
    a, b = some([1, 5, 10, 25], 2)
    def name(v):
        return pic('Which coin is it? □ dh', v, 'kgCoins', [v], say='It is / □ dirhams.', how='Read the number on the coin.')
    v = one(1, 5, 10, 25)
    n = rng(2, 4)
    L = [v] * n + some([x for x in (1, 5, 10, 25, 50) if x != v], 2)
    R.shuffle(L)
    G = some([1, 5, 10, 25, 50], 3)
    if max(G) == 50 and sorted(G) == [5, 10, 50]:
        G = [25, 5, 1]
    return [name(a), pic(f'How many {v} dh coins? □', n, 'kgCoins', L, say=f'There are / □ coins of {v} ' + ('dirham.' if v == 1 else 'dirhams.'), how='Look at the number.'), name(b), pic('Which is worth the most?', f'{max(G)} dh', 'kgCoins', G, say='It is / □.', how='The greatest number is worth the most.')]


def note_names():
    a = one(1, 5, 10, 50)
    v = one(1, 5, 10)
    n = rng(2, 4)
    L = [v] * n + some([x for x in (1, 5, 10, 50) if x != v], 2)
    R.shuffle(L)
    def ab():
        x, y = one(([1] * 4, [5]), ([1] * 3, [5]), ([5], [50]), ([10], [5]), ([10], [50]), ([1, 1], [5]), ([5], [1]), ([10], [1, 1]), ([50], [1]))
        if R.random() < .5:
            x, y = y, x
        return pic('Which is worth more?', 'A' if sum(x) > sum(y) else 'B', 'kgNoteAB', x, y, say='□ / is worth more.', how='Say how many riyals.')
    return [pic('How many riyals is it? □', a, 'kgNotes', [a], say='It is / □ riyals.', how='Read the number on the note.'), ab(), pic(f'How many QR {v} notes? □', n, 'kgNotes', L, say=f'There are / □ QR {v} notes.', how='Look at the number.'), ab()]


def clock(m, ban):
    def g():
        L = some([h for h in range(1, 13) if h != ban], 4)
        return [['What time is it? ' + ('half past □' if m else '□ o’clock'), str(h), {'g': {'k': 'clock', 'h': h, 'm': m}}] for h in L]
    return g


def capacity():
    a, b = some([3, 5, 6, 7, 8], 2)
    c, d = some([1, 3, 4, 5], 2)
    def p(n):
        return pic('How many cups fill it? □', n, 'kgCups', n, say='It holds / □ cups.', how='Count the full cups.')
    def t(n):
        return pic('How many cups for 2 jugs? □', 2 * n, 'kgTwo', n, say='2 jugs hold / □ cups.', how='Double the cups.')
    return [p(a), p(b), t(c), t(d)]


def length_cm():
    a, b = some([3, 4, 5, 6, 7, 8, 9, 10], 2)
    c = one(12, 13, 14)
    s = rng(1, 3)
    n = rng(3, 6)
    q, say = 'How many cm long? □', 'It is / □ centimeters long.'
    return [pic(q, a, 'kgRuler', 0, a, 10, say=say, how='Read the number at the end.'), pic(q, b, 'kgRuler', 0, b, 10, say=say, how='Read the number at the end.'), pic(q, c, 'kgRuler', 0, c, 14, say=say, how='Read the number at the end.'), pic(q, n, 'kgRuler', s, s + n, 10, say=say, how='It does not start at zero. Count the spaces.')]


def length_units():
    a, b, c, d = some([3, 4, 6, 7, 8, 9], 4)
    def p(n, u):
        w = 'cubes' if u == 'cube' else 'clips'
        return pic(f'How many {w} long? □', n, 'kgUnits', n, u, say=f'It is / □ {w} long.', how='Count each one. No gaps.')
    return [p(a, 'cube'), p(b, 'cube'), p(c, 'clip'), p(d, 'cube')]


def mass_units():
    a, b, c = some([2, 3, 4, 5, 6, 8, 9], 3)
    K = some(['apple', 'ball', 'book', 'car', 'can', 'melon'], 3)
    def p(n, k):
        return pic('How many cubes? □', n, 'kgScale', 0, k, n, say=f'The {k} is / □ cubes.', how='The scale is level. Count the cubes.')
    x, y = some(range(2, 9), 2)
    t = some(['book', 'pencil', 'ball', 'apple'], 2)
    return [p(a, K[0]), p(b, K[1]), pic('Which is heavier?', 'A' if x > y else 'B', 'kgMeas', [[t[0], 'cube', x], [t[1], 'cube', y]], say='□ / is heavier.', how='More cubes: heavier.'), p(c, K[2])]


def values():
    P = [(2, n) for n in (2, 3, 4)] + [(5, n) for n in (2, 3, 4, 5)] + [(10, n) for n in (2, 3, 4, 5)]
    while True:
        L = some(P, 4)
        if len({v for v, n in L}) == 3:
            return [pic('What is the total value? □', v * n, 'kgVal', v, n, say='The total is / □.', how=f'Count in {WORDS[v]}s.') for v, n in L]


# ---- shapes and places
def name_shape(L, turn=1, q='What shape is it?'):
    n = one(*L)
    t = {'triangle': [0, 20, 180, 340], 'square': [0, 0, 20, 45], 'rectangle': [0, 90, 20], 'hexagon': [0, 30], 'octagon': [0], 'circle': [0], 'pentagon': [0, 36]}[n]
    return pic(q, n, 'kgShape', n, one(*t) if turn else 0, one('blue', 'red', 'green', 'yellow'), say='It is / a □.', how='Count the sides.')


def corners(L, w='sides'):
    n = one(*L)
    return pic(f'How many {w}? □', SIDES[n], 'kgShape', n, one(0, 90, 180) if n != 'arrow' else one(0, 90, 180, 270), one('blue', 'red', 'green', 'yellow'), say=f'It has / □ {w}.', how=f'Touch each {"side" if w == "sides" else "corner"} one time.')


def build_shapes():
    a, b = some(['triangle', 'rectangle', 'hexagon'], 2)
    s = one('triangle', 'square', 'hexagon')
    c = one('triangle', 'square', 'rectangle', 'hexagon')
    return [pic('How many sticks? □', SIDES[s], 'kgSticks', s, say='There are / □ sticks.', how='Count each stick one time.'), corners([a]), name_shape(['triangle', 'rectangle']), corners([b]) if R.random() < .5 else name_shape([c])]


def names2d():
    a = some(['circle', 'square', 'triangle', 'rectangle'], 3)
    return [name_shape([a[0]], 0), name_shape([a[1]]), corners(['triangle', 'rectangle', 'pentagon', 'hexagon']), name_shape([a[2]])]


def sides():
    a, b, c, d = some(['triangle', 'square', 'rectangle', 'hexagon', 'octagon'], 2) + [one('hexagon', 'octagon'), one('plus', 'arrow', 'star')]
    q = name_shape([c], 0) if c not in (a, b) else corners(['triangle', 'square', 'rectangle'])
    return [corners([a]), corners([b]), q, corners([d])]


def vertices():
    a, b, c = some(['triangle', 'square', 'rectangle', 'octagon', 'kite'], 3)
    return [corners([a], 'vertices'), corners([b], 'vertices'), corners([c], 'vertices'), corners(['star', 'plus', 'arrow'], 'vertices')]


def compose():
    SQ = {'sq2': 2, 'sq3': 3, 'sq4': 4, 'sq22': 4, 'sq5': 5, 'sq6': 6}
    TR = {'trisq': 2, 'trisq4': 4, 'tri2': 2, 'tri4': 4, 'hex': 6}
    NM = {'sq22': 'square', 'trisq': 'square', 'trisq4': 'square', 'tri2': 'triangle', 'tri4': 'triangle', 'hex': 'hexagon'}
    a, b = some(SQ, 2)
    c, d = some([x for x in TR if x != 'trisq'], 2)
    def n(k, w, t):
        return pic(f'How many small {w}? □', t[k], 'kgTiles', k, say=f'There are / □ small {w}.', how='Count each small shape.')
    def s(k):
        return pic('What big shape do they make?', NM.get(k, 'rectangle'), 'kgTiles', k, say='They make / a □.', how='Look at the outside.')
    return [n(a, 'squares', SQ), s(b), n(c, 'triangles', TR), s(d)]


S2 = ['circle', 'square', 'triangle', 'rectangle']
S3 = ['cube', 'sphere', 'cone', 'cylinder', 'pyramid']


def pattern():
    def p(L, t):
        a, b, c = some(L, 3)
        U = {'AB': [a, b], 'AAB': [a, a, b], 'ABB': [a, b, b], 'ABC': [a, b, c]}[t]
        n = {'AB': one(4, 5), 'AAB': 5, 'ABB': 5, 'ABC': one(4, 5, 6)}[t]
        S = [U[i % len(U)] for i in range(n + 1)]
        return pic('What comes next?', S[n], 'kgPat', S[:n], say='Next is / □.', how='Say the pattern.')
    return [p(S2, 'AB'), p(S3, 'AB'), p(S2, one('AAB', 'ABB')), p(one(S2, S3), 'ABC')]


def position(R1, S):
    def g():
        out, seen = [], []
        while len(out) < 4:
            a, b = some(S, 2)
            r = one(*R1)
            if {a, b} == {'heart', 'star'} or {a, b} == {'circle', 'square'} and 'left' in R1 or [a, b] in seen:
                continue
            seen.append([a, b])
            x = ' or '.join(R1)
            out.append(pic(f'Is the {a} {x}?', r, 'kgPos', a, b, r, say=f'The {a} is / □{" the " + b if r in ("above", "below") else ""}.', how='Find the shape. Then look at the other one.'))
        return out
    return mix4(g)


def move():
    P = [(n, b, l) for n in range(1, 5) for b in (0, 1) for l in (0, 1) if (n, b) != (3, 0)]
    a, b, c, d = some(P, 4)
    def w(p):
        return pic('Forward or backward?', 'backward' if p[1] else 'forward', 'kgMove', *p, say='The car goes / □.', how='Find the front of the car.')
    def n(p):
        return pic('How many squares to the dot? □', p[0], 'kgMove', *p, say='It moves / □ squares.' if p[0] > 1 else 'It moves / □ square.', how='Count the squares to the dot.')
    return [w(a), n(b), w(c), n(d)]


def turns():
    N = ['', 'quarter turn', 'half turn', 'three-quarter turn', 'full turn']
    L = [(d, q) for d in range(4) for q in range(1, 5) if (d, q) != (0, 1)]
    q = [1, 2, one(3, 4), one(1, 2, 3, 4)]
    P = []
    for x in q:
        P.append(one(*[p for p in L if p[1] == x and p not in P]))
    R.shuffle(P)
    return [pic('What turn is it?', N[x[1]], 'kgTurn', *x, say='It is / a □.', how='Follow the turn from the start.') for x in P]


NM3 = {'cube': 'cube', 'sphere': 'sphere', 'cylinder': 'cylinder', 'box': 'rectangular prism', 'cone': 'cone', 'can': 'cylinder', 'ball': 'sphere', 'dice': 'cube', 'gift': 'rectangular prism'}


def solid(n, q='What solid shape is it?'):
    return pic(q, NM3[n], 'kgFaces', n, one('#1E88E5', '#D62828', '#2E9E5B', '#F4C430'), say='It is / a □.', how='Look at the faces.')


def names3d():
    a, b = some(['cube', 'sphere', 'box', 'cylinder'], 2)
    c = one(*[x for x in ('can', 'ball', 'dice', 'gift') if NM3[x] not in (NM3[a], NM3[b])])
    f = one('circle', 'square', 'triangle', 'cube', 'sphere', 'cylinder')
    return [solid(a), solid(b), solid(c), pic('Is it flat or solid?', 'flat' if f in SIDES or f == 'circle' else 'solid', 'kgFaces', f, one('#1E88E5', '#D62828', '#2E9E5B'), say='It is / □.', how='Can you hold it? Then it is solid.')]


FLATF = ['cube', 'box', 'pyramid']
CURV = ['sphere', 'cone', 'cylinder']
COLS = ['red', 'blue', 'green', 'yellow']


def odd3():
    """three of one solid and one other; the colors are 2 and 2, so a color is never the odd one"""
    x, y = one(*[(a, b) for a in ('cube', 'sphere', 'cylinder', 'cone') for b in ('cube', 'sphere', 'cylinder', 'cone') if a != b and {a, b} != {'cube', 'cylinder'}])
    i = rng(0, 3)
    L = [x] * 4
    L[i] = y
    c = some(COLS, 2) * 2
    R.shuffle(c)
    return pic('Which is the odd one out?', 'ABCD'[i], 'kgOdd', [f'{s} {k}' for s, k in zip(L, c)], say='□ / is the odd one out.', how='Three are the same shape.')


def face(n):
    return pic('Flat faces only, or curved?', 'flat' if n in FLATF else 'curved', 'kgFaces', n, one('#1E88E5', '#D62828', '#2E9E5B', '#F4C430'), say='It is / □.', how='Is there a round part?')


def sort3a():
    a, b = one(*FLATF), one(*CURV)
    x = [face(a), face(b)]
    R.shuffle(x)
    n = one('cube', 'box', 'sphere')
    return [x[0], odd3(), x[1], pic('Does it stack?', yes(n != 'sphere'), 'kgFaces', n, one('#1E88E5', '#2E9E5B'), say='□.', how='Flat faces stack.')]


def sort3b():
    r, s = one('sphere', 'cylinder', 'cube', 'box', 'pyramid'), one('cube', 'box', 'sphere')
    c = ['#1E88E5', '#D62828', '#2E9E5B']
    return [pic('Does it roll?', yes(r in CURV), 'kgFaces', r, one(*c), say='□.', how='A curved surface rolls.'), pic('Does it stack?', yes(s != 'sphere'), 'kgFaces', s, one(*c), say='□.', how='Flat faces stack.'), odd3(), face(one(*(FLATF + CURV)))]


def hoops(ban=()):
    """two hoops of 3 shapes, sorted by color or by shape"""
    def g(rule):
        S, C = some(S2 + ['star'], 4), some(COLS, 3)
        if rule == 'color':
            L = [[f'{s} {C[j]}' for s in some(S, 3)] for j in (0, 1)]
        else:
            L = [[f'{S[j]} {c}' for c in some(C, 3)] for j in (0, 1)]
        return pic('Sorted by color or by shape?', rule, 'kgSort', L, say='The rule is / □.', how='What is the same in each hoop?')
    return g


def sort2d():
    a, b = some(['circle', 'square', 'triangle'], 2)
    def find(s):
        n = rng(2, 5)
        o = [x for x in ('circle', 'square', 'triangle', 'rectangle') if x != s]
        L = [f'{s} {one(*COLS)}' for _ in range(n)] + [f'{one(*o)} {one(*COLS)}' for _ in range(rng(2, 4))]
        R.shuffle(L)
        return pic(f'How many {s}s? □', n, 'kgMix', L, say=f'There are / □ {s}s.', how='Look at the shape, not the color.')
    r = ['color', 'shape']
    R.shuffle(r)
    return [find(a), hoops()(r[0]), find(b), hoops()(r[1])]


def sort_rule():
    r = one(['color', 'shape', 'shape', 'color'], ['shape', 'color', 'shape', 'color'], ['color', 'shape', 'color', 'shape'], ['shape', 'color', 'color', 'shape'])
    return [hoops()(x) for x in r]


def sort_total():
    K = [('apple', 'car'), ('ball', 'bird'), ('cookie', 'star'), ('redcube', 'bluecube'), ('car', 'ball')]
    W = {'redcube': 'red cubes', 'bluecube': 'blue cubes'}
    p, q = some(K, 2)
    a, b, c = some([(x, y) for x in range(2, 7) for y in range(2, 7) if x != y and x + y <= 10 and {x, y} != {4, 3}], 3)
    w = W.get(p[0], p[0] + 's')
    return [pic(f'How many {w}? □', a[0], 'kgKinds', *a, *p, say=f'There are / □ {w}.', how='Count one group.'), pic('How many in all? □', sum(a), 'kgKinds', *a, *p, say='There are / □ in all.', how='Count both groups.'), pic('How many in all? □', sum(b), 'kgKinds', *b, *q, say='There are / □ in all.', how='Count both groups.'), add(*c)]


# lesson: (today's skill as the class reads it, card, a set, the exit ticket's own problems)
SPEC = {
    # numbers to 10
    'k-count-objects': ('Count: how many?', ['kgCount', [5, 'star'], [6, 'star'], [4, 'star'], [8, 'star'], [3, 'star'], [9, 'star']], count_kind(3, 10, [7]), []),
    'k-count-objects-from-a-larger-group': ('Count only some', ['kgRed', [5, 3], [5, 4]], larger, []),
    'k-represent-objects': ('1 counter for each', ['kgCount', [7, 'cookie'], [6, 'cookie'], [5, 'cookie'], [8, 'cookie'], [4, 'cookie']], represent, []),
    'k-recognise-numbers-as-words': ('Number words', ['kgWord', [5]], words, ['eight = □', 'three = □']),
    'k-count-on-from-any-number': ('Count on', ['kgFrom', [2, 5], [3, 5]], count_on_from, []),
    'k-count-backwards-within-10': ('Count back', ['kgNext', [9, -1], [8, -1], [7, -1]], back10, ['Before 8 is □']),
    'k-1-more': ('1 more', ['kgHop', [3, 1], [5, 1], [7, 1], [4, 1], [6, 1]], one_step(1, 8, lambda: [1] * 4, first=1), ['1 more than 9']),
    'k-1-less': ('1 less', ['kgHop', [5, -1], [4, -1], [7, -1], [8, -1], [3, -1]], one_step(2, 10, lambda: [-1] * 4, ban=[(6, -1)], first=1), ['1 less than 6']),
    'k-the-number-line': ('The number line', ['kgAt', [0, 10, 8], [0, 10, 9], [0, 10, 6], [0, 10, 3], [0, 10, 4]], line10, []),
    'k-compare-groups-by-matching': ('Match 1 to 1', ['kgMatch', [6, 5], [6, 4]], mix4(matching), []),
    'k-fewer-more-same': ('More, fewer or the same', ['kgMore', [9, 6], [9, 5]], mix4(more_fewer), []),
    'k-less-than-greater-than-equal-to': ('Use < > or =', ['kgSign', [6, 4], [5, 8], [7, 5]], signs10, ['4 □ 4', '3 □ 7']),
    'k-compare-numbers': ('Compare numbers', ['kgSign', [4, 9], [8, 5], [6, 2]], signs10, ['3 □ 8', '7 □ 7']),
    'k-order-objects-and-numbers': ('Smallest and greatest', ['kgOrder', [4, 9, 1], [7, 3, 10], [10, 2, 6]], order10, []),
    'k-understand-10': ('Make 10', ['make10', [6], [7], [4], [8], [9]], ten, ['2 and 8 make □', '8 and □ make 10']),
    'pk-verbal-counting-patterns': ('What number comes next?', ['kgNext', [12, 1], [21, 1], [22, 1], [13, 1]], verbal, ['17, 18, 19, □', '27, 28, 29, □', '16, 17, 18, □', '26, 27, 28, □', 'After 19 is □', 'After 29 is □']),
    # numbers to 20 and to 100
    'k-count-within-20': ('Count to 20', ['teen', [3], [6], [4]], within20, ['16, 17, 18, □', '17, 18, 19, □']),
    'k-1-more-and-1-less': ('1 more, 1 less', ['kgHop', [14, 1], [13, 1], [16, 1], [12, 1]], one_step(11, 19, updown, ban=[(17, 1), (20, -1)]), ['1 more than 17', '1 less than 20']),
    'k-1-more-1-less': ('1 more, 1 less', ['kgHop', [34, 1], [25, 1], [42, 1]], one_step(20, 49, updown, ban=[(40, -1)]), ['1 less than 40']),
    'k-understand-11-12-and-13': ('11, 12 and 13', ['kgTO', [1, 1, 1], [1, 2, 1]], teens([11, 12], 13), ['1 ten and 3 ones']),
    'k-understand-14-15-and-16': ('14, 15 and 16', ['kgTO', [1, 5, 1], [1, 6, 1]], teens([15, 16], 14), []),
    'k-understand-17-18-and-19': ('17, 18 and 19', ['kgTO', [1, 7, 1], [1, 8, 1]], teens([17, 18], 19), ['19 is 1 ten and □ ones']),
    'k-understand-20': ('20 is 2 tens', ['kg20', []], twenty, ['20 is □ tens and 0 ones']),
    'k-compare-numbers-to-20': ('Compare numbers to 20', ['kgSign', [14, 18], [17, 12], [13, 16]], signs20, [sg(15, 13), sg(12, 15)]),
    'k-order-numbers-to-20': ('Order numbers to 20', ['kgOrder', [14, 8, 19], [12, 5, 17], [15, 3, 20]], order20, []),
    'k-the-number-line-to-20': ('The number line to 20', ['kgNext', [10, 1], [12, 1], [14, 1]], line20, ['17, 18, 19, □', '17, □, 19, 20', '8, □, 10, 11', 'Before 20 is □']),
    'k-use-a-number-line-to-20': ('Use a number line', ['kgAt', [10, 20, 17], [10, 20, 18], [10, 20, 13], [10, 20, 12]], use20, []),
    'k-estimate-on-a-number-line-to-20': ('Where is it on the line?', ['kgNear', [10, 20, 12], [10, 20, 18], [10, 20, 13], [10, 20, 17]], mix4(estimate([10], [14])), []),
    'k-estimate-on-a-number-line-to-50': ('Where is it on the line?', ['kgNear', [30, 40, 33], [20, 30, 27], [40, 50, 42]], mix4(estimate([20, 30, 40], [38])), []),
    'k-20-30-40-and-50': ('Tens to 50', ['kgTens', [3], [2], [5]], tens50, ['4 tens']),
    'k-count-from-20-to-50': ('Count to 50', ['kgNext', [31, 1], [24, 1], [43, 1]], track(20, 50, [30, 40, 50]), ['38, 39, 40, □', '39, 40, 41, □', '38, 39, □', 'After 39 is □']),
    'k-the-number-line-to-50': ('The number line to 50', ['kgAt', [20, 30, 27], [30, 40, 38], [20, 30, 28], [40, 50, 47], [10, 20, 18], [30, 40, 37], [40, 50, 48], [20, 30, 23]], line50, []),
    'k-count-by-making-groups-of-tens': ('Count tens, then ones', ['kgTO', [2, 5], [3, 2], [4, 3], [2, 3]], tens_ones((3, 4)), ['3 tens and 4 ones']),
    'k-groups-of-tens-and-ones': ('Tens and ones', ['kgTO', [3, 5], [2, 6], [4, 2], [3, 2]], tens_ones((2, 4)), ['2 tens and 4 ones']),
    'k-partition-into-tens-and-ones': ('Break apart tens and ones', ['kgBreak', [4, 7], [2, 6], [5, 3]], break_apart, ['35 = 30 + □']),
    'k-count-from-50-to-100': ('Count to 100', ['kgNext', [71, 1], [64, 1], [82, 1]], track(60, 100, [60, 70, 80, 90, 100]), ['57, 58, 59, □', '58, 59, 60, □', 'After 59 is □']),
    'k-tens-to-100': ('Tens to 100', ['kgTens', [4], [6], [3], [5], [8]], tens100, ['7 tens', '□ tens = 70']),
    'k-the-number-line-to-100': ('The number line to 100', ['kgAt', [70, 80, 78], [70, 80, 77], [60, 70, 68], [80, 90, 87], [90, 100, 97]], line100, []),
    'k-compare-numbers-with-the-same-number-of-tens': ('Same tens: compare the ones', ['cmp', [34, 38], [57, 52], [73, 76]], signs_tens, [sg(85, 87), sg(99, 91)]),
    'k-compare-any-two-numbers': ('Compare two numbers', ['cmp', [38, 52], [64, 47], [29, 71]], signs100, [sg(70, 80)]),
    # adding
    'k-introduce-parts-and-wholes': ('Parts and wholes', ['kgWhole', [4, 3], [5, 2], [3, 2], [6, 2]], parts_wholes, []),
    'k-part-whole-model': ('Find the whole', ['kgWhole', [4, 2], [5, 2], [6, 3], [4, 3]], part_whole, []),
    'k-write-number-sentences': ('Write number sentences', ['kgWhole', [4, 2], [5, 2], [6, 3], [5, 3]], sentences, ['3 + 4', '4 + 3']),
    'k-fact-families-addition-facts': ('Swap the parts', ['kgFam', [5, 3], [6, 3], [7, 2]], swap, ['6 + 1', '1 + 6', '7 = 6 + □', '7 = 1 + □']),
    'k-number-bonds-within-10': ('Number bonds', ['kgPart', [7, 4], [9, 6], [5, 3], [6, 4], [9, 7]], bonds9, ['6 + □ = 8']),
    'k-systematic-number-bonds-within-10': ('All the bonds in order', ['kgSys', [3]], all_bonds, []),
    'k-number-bonds-to-10': ('Bonds to 10', ['make10', [7], [6], [8], [5], [4]], bonds10, ['3 + □ = 10', '□ + 3 = 10']),
    'k-addition-add-together': ('Add the parts', ['kgWhole', [4, 2], [3, 3], [6, 2], [7, 2]], together, ['5 + 3', '4 + 5']),
    'k-addition-add-more': ('Add more', ['kgJump', [4, 3, '+'], [5, 2, '+'], [6, 3, '+'], [7, 2, '+']], add_more, ['6 + 2', '5 + 3']),
    'k-addition-problems': ('How many in all?', ['kgWhole', [4, 3], [6, 2], [5, 2], [6, 3]], problems, ['5 + 3', '3 + 5']),
    'k-find-a-part': ('Find the other part', ['kgPart', [8, 5], [7, 4], [9, 6], [10, 7]], find_part, ['2 + □ = 5', '□ + 2 = 5']),
    'k-add-by-counting-on-within-20': ('Count on to add', ['countOn', [5, 3], [6, 3], [4, 3], [5, 2], [6, 2]], count_on, ['7 + 3']),
    'k-add-and-subtract-within-5-written-vertically-column-form': ('Add and subtract in a column', ['kgCol', [2, 2, '+'], [3, 1, '+'], [3, 2, '+'], [1, 2, '+']], column, []),
    'k-add-or-subtract-1-or-2': ('Add or take away 1 or 2', ['kgJump', [5, 2, '+'], [6, 2, '+'], [7, 2, '−'], [4, 2, '+'], [8, 2, '−']], one_two, ['2 + 1', '4 − 2', '3 − 1', '3 + 2']),
    'k-fact-families-the-eight-facts': ('Fact families', ['family', [6, 3], [5, 4], [6, 2]], eight, ['7 − 2', '7 − 5']),
    'k-missing-number-problems': ('Find the missing number', ['kgMiss', [5, 8], [4, 7], [6, 10], [5, 9]], missing, ['2 + □ = 9']),
    'k-doubles': ('Doubles', ['kgDbl', [2], [4], [5], [1]], doubles([1, 2, 4, 5]), ['Double 3', '3 + 3']),
    'k-make-doubles': ('Make doubles', ['kgDbl', [3], [4], [2], [1]], doubles([1, 2, 3, 4]), ['Double 5', '5 + 5']),
    'k-near-doubles': ('Near doubles', ['near', [3], [4], [5]], near, ['7 + 7', '7 + 8']),
    'k-add-ones-using-number-bonds': ('Use a bond to add', ['kgTeen', [5, 3, '+'], [4, 3, '+'], [6, 2, '+'], [4, 2, '+']], teen_add, ['16 + 3', '6 + 3', '13 + 6']),
    'k-find-and-make-number-bonds-to-20': ('Bonds to 20', ['kgTo20', [16], [17], [14], [18], [15]], to20, ['11 + □ = 20', '9 + □ = 20', '20 = 11 + □', '□ + 11 = 20']),
    'k-related-facts': ('Fact families to 20', ['family', [12, 5], [11, 6], [13, 4]], family20, ['2 + 6', '8 − 6']),
    # taking away
    'k-subtraction-take-away-cross-out-how-many-left': ('Take away: how many left?', ['takeAway', [7, 3], [8, 4], [9, 4], [6, 3]], cross_out, ['First 6. Take away 4. Now □']),
    'k-subtraction-take-away-how-many-left': ('Take away', ['takeAway', [7, 3], [9, 4], [6, 2], [10, 4]], take_away, ['8 − 2']),
    'k-subtraction-find-a-part': ('Take away to find a part', ['kgMinus', [8, 3], [7, 4], [9, 5], [7, 2]], sub_part, ['6 − 2']),
    'k-subtraction-on-a-number-line': ('Jump back', ['kgJump', [8, 3, '−'], [7, 4, '−'], [10, 3, '−'], [6, 3, '−']], sub_line, ['9 − 3']),
    'k-subtraction-counting-back': ('Count back to subtract', ['kgJump', [9, 4, '−'], [7, 3, '−'], [8, 3, '−'], [9, 3, '−'], [7, 4, '−']], count_back, ['10 − 7', '8 − 4']),
    'k-subtraction-finding-the-difference': ('Find the difference', ['moreBy', [8, 5], [7, 4], [9, 6], [8, 3]], differ, ['9 − 5']),
    'k-subtract-ones-using-number-bonds': ('Use a bond to subtract', ['kgTeen', [8, 3, '−'], [7, 4, '−'], [9, 5, '−'], [9, 3, '−']], teen_sub, ['6 − 3', '16 − 3']),
    # groups
    'k-count-in-2s': ('Count in 2s', ['kgSkip', [2, 5], [2, 4], [2, 3]], by(2, 20, ['8, 10, 12, □', '20, 18, 16, □', '18, 16, 14, □', '10, 12, 14, □', '10, □, 14, 16', '14, □, 18, 20', '8, □, 12, 14', '12, 14, 16, □']), []),
    'k-count-in-5s': ('Count in 5s', ['kgSkip', [5, 4], [5, 3], [5, 5]], by(5, 30, ['10, 15, 20, □', '15, □, 25, 30', '10, □, 20, 25', '15, 20, 25, □']), []),
    'k-count-in-10s': ('Count in 10s', ['kgTens', [5], [4], [3]], by(10, 50, ['10, 20, 30, □', '10, □, 30, 40']), []),
    'k-equal-parts': ('Are the parts equal?', ['kgParts', ['rect'], ['circle']], equal_parts, []),
    'k-recognise-equal-groups': ('Equal groups', ['kgEqual', [3, 5], [4, 2], [6, 4]], recog_groups, []),
    'k-add-equal-groups': ('Add equal groups', ['kgAdds', [4, 5], [3, 5], [5, 2], [4, 2]], add_groups, ['2 + 2 + 2']),
    'k-make-arrays': ('Rows and columns', ['kgArr', [3, 5], [4, 3], [2, 5], [2, 6], [3, 6]], arrays, []),
    'k-make-equal-groups-grouping': ('Make equal groups', ['kgRing', [4, 3], [5, 2], [3, 4]], grouping, []),
    'k-make-equal-groups-sharing': ('Share equally', ['kgShare', [8, 2], [6, 3], [10, 5], [6, 2], [8, 4]], sharing, []),
    'k-unitising': ('Count the value', ['kgVal', [5, 6], [10, 6]], values, []),
    'k-recognise-a-half-of-an-object-or-a-shape': ('Is it a half?', ['kgCut', ['rect', 2]], cut_yes(2), []),
    'k-find-a-half-of-an-object-or-a-shape': ('Find a half', ['kgCutHere', ['rect', 2]], cut_ab(2), []),
    'k-recognise-a-half-of-a-quantity': ('Two equal groups: half', ['kgHalves', [6, 4]], mix4(recog_half), ['Half of 12']),
    'k-find-a-half-of-a-quantity': ('Find half', ['kgHalf', [8], [12], [6], [14], [10]], halves([20, 8]), ['Half of 20', '4 is half of □', 'Half of 8']),
    'k-recognise-a-quarter-of-an-object-or-a-shape': ('Is it a fourth?', ['kgCut', ['square', 4]], cut_yes(4), []),
    'k-find-a-quarter-of-an-object-or-a-shape': ('Find a fourth', ['kgCutHere', ['square', 4]], cut_ab(4), []),
    'k-recognise-a-quarter-of-a-quantity': ('Four equal groups: a fourth', ['kgHalves', [5, 6, 1]], fourths([20], 1), ['A fourth of 20']),
    'k-find-a-quarter-of-a-quantity': ('Find a fourth', ['kgFourth', [12], [8], [20], [4]], fourths([16]), ['A fourth of 16']),
    # measuring
    'k-compare-lengths-and-heights': ('Longer, taller, shorter', ['kgLong', [9, 6], [9, 5]], mix4(lengths), []),
    'k-measure-length-using-objects': ('How many cubes long?', ['kgUnits', [6], [7], [8], [4], [9]], length_units, []),
    'k-measure-length-in-centimetres': ('How many cm long?', ['kgRule', [7, 10], [5, 10], [8, 10], [6, 10]], length_cm, []),
    'k-heavier-and-lighter': ('Heavier or lighter?', ['kgScale', ['car', 'ball']], heavy, []),
    'k-measure-mass': ('How many cubes heavy?', ['kgCubes', [5, 'apple'], [6, 'apple'], [4, 'apple'], [8, 'apple']], mass_units, []),
    'k-compare-mass': ('Which is heavier?', ['kgMeas', [9, 5, 'cube'], [9, 6, 'cube']], mix4(units_ab('cube', ['apple', 'ball', 'book', 'car', 'can'], 'is heavier', 'is lighter', mass_last)), []),
    'k-full-and-empty': ('Full or empty?', ['kgFull', []], full_empty, []),
    'k-compare-volume': ('More water, less water', ['kgWater', [8, 4], [9, 3], [7, 2], [10, 5]], mix4(volume), []),
    'k-measure-capacity': ('How many cups?', ['kgCap', [4], [2]], capacity, []),
    'k-compare-capacity': ('Which holds more?', ['kgMeas', [9, 5, 'cup'], [9, 6, 'cup']], mix4(units_ab('cup', ['jug'], 'holds more', 'holds less', cups_last)), []),
    # time and money
    'k-before-and-after': ('Before and after', ['kgDay', ['school', 'breakfast', 'play']], before_after, []),
    'k-days-of-the-week': ('Days of the week', ['kgWeek', [3], [2], [4], [5], [1]], days, []),
    'k-months-of-the-year': ('Months of the year', ['kgMonth', [2], [3], [6], [7], [8]], months, []),
    'k-hours-minutes-and-seconds': ('Seconds, minutes, hours', ['kgTime', []], units_time, []),
    'k-tell-the-time-to-the-hour': ('O’clock', ['kgClock', [3, 0], [9, 0], [2, 0], [4, 0], [10, 0]], clock(0, 7), []),
    'k-tell-the-time-to-the-half-hour': ('Half past', ['kgClock', [3, 30], [9, 30], [2, 30], [4, 30], [10, 30]], clock(30, 8), []),
    'k-recognise-coins': ('Dirham coins', ['kgCoin', [50]], coin_names, []),
    'k-count-in-coins': ('Count the coins', ['kgCoins', [10, 6], [5, 7]], coins_count, []),
    'k-recognise-notes-us-dollars-cents': ('Riyal notes', ['kgNote', [10, 100], [5, 100]], note_names, []),
    # shapes, sorting and places
    'k-recognise-and-name-2d-shapes': ('Name flat shapes', ['kgFlat', []], names2d, []),
    'g1-count-sides-on-2d-shapes': ('Count the sides', ['kgSides', ['pentagon', 36, 0]], sides, []),
    'g1-count-vertices-on-2d-shapes': ('Count the vertices', ['kgSides', ['hexagon', 30, 1]], vertices, []),
    'k-build-and-draw-shapes': ('How many sticks?', ['kgSticks', ['pentagon']], build_shapes, []),
    'k-compose-shapes-from-smaller-shapes': ('Make a big shape', ['kgTiles', ['trisq', 'triangle', 'square']], compose, []),
    'k-recognise-and-name-3d-shapes': ('Name solid shapes', ['kgSolid', [0]], names3d, []),
    'k-sort-2d-shapes': ('Sort flat shapes', ['kgSort', ['shape']], sort2d, []),
    'k-sort-3-d-shapes': ('Sort solid shapes', ['kgSolid', [1]], sort3a, []),
    'k-sort-3d-shapes': ('Roll or stack?', ['kgSolid', [1]], sort3b, []),
    'k-sort-objects': ('What is the rule?', ['kgSort', ['color']], sort_rule, []),
    'k-sort-into-categories-count-each-group-and-find-the-total': ('Count each group. Add.', ['kgTwo', [5, 3, 'apple', 'ball'], [6, 2, 'apple', 'ball'], [5, 2, 'apple', 'ball'], [4, 2, 'apple', 'ball']], sort_total, ['4 + 3', '3 + 4']),
    'k-patterns-with-2d-and-3d-shapes': ('What comes next?', ['kgPat', [['heart', 'star', 'heart', 'star'], ['heart', 'star'], 'heart']], mix4(pattern), []),
    'k-ordinal-numbers': ('1st, 2nd, 3rd, 4th, 5th', ['kgPlace', [3]], ordinal, []),
    'k-describe-position-above-and-below': ('Above or below', ['kgPos', ['star', 'circle', 'above']], position(['above', 'below'], ['circle', 'square', 'triangle', 'star', 'heart']), []),
    'k-describe-position-left-and-right': ('Left or right', ['kgPos', ['star', 'heart', 'left']], position(['left', 'right'], ['circle', 'square', 'triangle', 'heart', 'star']), []),
    'k-describe-position-forwards-and-backwards': ('Forward or backward', ['kgMove', [5, 1]], mix4(move), []),
    'k-describe-turns': ('What turn is it?', ['kgTurn', [3, 1], [2, 1], [1, 1], [3, 2]], turns, []),
}

SKIP = {}


# ---- the first card example stays out of the round (the page compares the numbers of a card with the text of a problem, and misses pictures)
def apart(make, *nums):
    def digits(p):
        t = p[0] + (json.dumps(p[2]['g'].get('v', [])) if len(p) > 2 else '')
        return [int(x) for x in re.findall(r'\d+', t)]

    def g():
        for _ in range(500):
            r = make()
            if not any(all(digits(p).count(n) >= nums.count(n) for n in nums) for p in r):
                return r
        raise SystemExit(f'K: no round without {nums}')
    return g


for _s, _n in {'k-1-more': (1, 3), 'k-1-less': (1, 5), 'k-the-number-line': (0, 10, 8), 'k-use-a-number-line-to-20': (10, 20, 17), 'k-the-number-line-to-50': (20, 30, 27), 'k-estimate-on-a-number-line-to-20': (12,), 'k-estimate-on-a-number-line-to-50': (33,),
               'k-20-30-40-and-50': (3,), 'k-tens-to-100': (4,), 'k-count-in-10s': (5,), 'k-addition-add-more': (4, 3), 'k-subtraction-take-away-how-many-left': (7, 3), 'k-subtraction-on-a-number-line': (8, 3),
               'k-make-equal-groups-grouping': (4, 3), 'k-find-a-half-of-a-quantity': (8,), 'k-find-a-quarter-of-a-quantity': (12,), 'k-measure-mass': (5,), 'k-measure-capacity': (4,), 'k-months-of-the-year': (1, 2, 3)}.items():
    _x = SPEC[_s]
    SPEC[_s] = (*_x[:2], apart(_x[2], *_n), *_x[3:])
