"""Pre-K: today's skill first (see README.md). The children cannot read: every problem is a picture and a few words the teacher
reads, and the answer is said out loud. The pictures and the one card way (pkCard) are in lessons/player/nftoday-PK.js."""
import json
import re

from kit import R, one, rng

MANY = {'fish': 'fish', 'sheep': 'sheep', 'strawberry': 'strawberries', 'sandwich': 'sandwiches', 'leaf': 'leaves', 'teddy': 'teddies'}
KINDS = ['apple', 'strawberry', 'date', 'duck', 'fish', 'car', 'ball', 'star', 'flower', 'button', 'shell', 'cookie', 'frog', 'bird']      # chick, sheep and teddy are kept for the cards
COLORS = ['red', 'yellow', 'green', 'blue', 'orange', 'purple', 'pink']


def many(k): return MANY.get(k, k + 's')
def sample(L, n): return R.sample(list(L), n)
def the(w): return 'an' if w[0] in 'aeiou' else 'a'


def P(text, answer, pic, args, say=None, how=None):
    """a problem with a picture of nftoday-PK.js"""
    g = {'k': 'pic', 'n': pic, 'v': args + ['b' * len(str(answer)) if '□' in text else 'o']}      # the last one: how many answer boxes stand beside it
    if say:
        g['say'] = say
    if how:
        g['how'] = how
    return [text, str(answer), {'g': g}]


def ex(p, echo, *steps, free=False):
    """a card example: p is the example as a problem (its numbers are kept out of the round), steps are (words, picture, its numbers, line).
    free: the round uses all the numbers, so the card shows other things than the round in place of other numbers."""
    k = [] if free else [int(x) for x in re.findall(r'\d+', json.dumps(p[2]['g']) + p[0])]
    return [p[0].replace(' □', ''), echo, k, [list(s) + [''] * (4 - len(s)) for s in steps]]


def nums(a, b): return ', '.join(str(x) for x in range(a, b + 1))


# ---------------------------------------------------------------- how many
def howmany(k, n, lay='r'): return P('How many? □', n, 'pkMany', [k, n, lay], 'There is / □.' if n == 1 else 'There are / □.', 'Touch each one. Say one number each time.')


def count_card(k, n, lay='r', free=True):
    v = ['pkMany', [k, n, lay]]
    if n > 5:
        return ex(howmany(k, n, lay), 'Count each one / one time.', ('See 5 in the top row.', 'pkMany', [k, 5, lay]), ('Count on.', *v, '<o>' + nums(6, n) + '</o>'), ('The last number is how many.', *v, '{%d}' % n), free=free)
    return ex(howmany(k, n, lay), 'Count each one / one time.', (f'Look at the {many(k)}.', *v), ('Touch and count.', *v, nums(1, n)), ('The last number is how many.', *v, '{%d}' % n), free=free)


def counting(ns, lays=('r', 'd')):
    """4 how many problems with the numbers ns, each with other things"""
    def make():
        L = list(ns) if len(ns) >= 4 else list(ns) * 4
        while True:
            n = sorted(sample(L, 4))
            if len(set(n)) >= min(3, len(ns)):
                break
        return [howmany(k, x, one(*lays) if x <= 5 else 'r') for x, k in zip(n, sample(KINDS, 4))]
    return make


def frame(n, x='red', size='ten'): return P('How many? □', n, 'pkFrame', [n, 0, x, x, size], 'There is / □.' if n == 1 else 'There are / □.', 'A full row is five. Count on.')


def frame_card(n, size='ten', free=True):
    v = ['pkFrame', [n, 0, 'purple', 'purple', size]]
    if n > 5:
        return ex(frame(n, 'purple', size), 'See 5. / Then count on.', ('A full row is 5.', 'pkFrame', [5, 0, 'purple', 'purple', size]), ('Count on.', *v, '<o>' + nums(6, n) + '</o>'), (f'5 and {n - 5} is {n}.', *v, '{%d}' % n), free=free)
    return ex(frame(n, 'purple', size), 'Count each one / one time.', ('Look at the counters.', *v), ('Touch and count.', *v, nums(1, n)), ('The last number is how many.', *v, '{%d}' % n), free=free)


def showing(ns, size):
    """counters on a frame and things in a row, by turns"""
    def make():
        n = sorted(sample(list(ns) * 3, 4))
        if len(set(n)) < min(3, len(ns)):
            return make()
        c, k = sample(['red', 'yellow', 'green', 'blue', 'orange'], 2), sample(KINDS, 2)
        a = one(0, 1)
        return [frame(x, c[i // 2], size) if i % 2 == a else howmany(k[i // 2], x) for i, x in enumerate(n)]
    return make


def dots(n, lay, c): return P('How many dots? □', n, 'pkDots', [n, lay, c], 'I see / □.', 'Look at all the dots. Say the number fast.')


def subitise(ns):
    def make():
        n = sample(list(ns) * 4, 4)
        L = [dots(x, one('a', 'b', 'c', 'd') if x else 'a', one('red', 'blue', 'green', 'black')) for x in n]
        return L if len(set(n)) >= min(3, len(ns)) and len({json.dumps(p[2]) for p in L}) == 4 and n.count(0) < 2 else make()
    return make


def dots_card(n, lay='a'):
    v = ['pkDots', [n, lay, 'purple']]
    a = {2: '1 and 1', 3: '2 and 1', 4: '2 and 2', 5: '4 and 1'}[n]
    return ex(dots(n, lay, 'purple'), 'See the dots. / Say how many.', ('Look at all the dots.', *v), (f'See {a}.', *v, '<o>' + a + '</o>'), (f'That is {n}.', *v, '{%d}' % n), free=True)


def zero():
    def q(k, n): return P(f'How many {many(k)}? □', n, 'pkOnPlate', [k, n], 'There are zero. / Not one.' if not n else 'There is / □.' if n == 1 else 'There are / □.', 'No things on the plate is zero.')
    k = sample(['date', 'pear', 'apple', 'cookie', 'strawberry', 'banana', 'plum', 'shell'], 4)
    a, b = sample([1, 2, 3, 4], 2)
    return [q(x, n) for x, n in zip(k, one([a, 0, b, 0], [0, a, 0, b], [a, 0, 0, b]))]


# ---------------------------------------------------------------- one more, one less, add, take away
def more(k, a, b): return P('How many now? □', a + b, 'pkMore', [k, a, b], 'Now there are / □.', 'Start with the first group. Count on.')
def take(k, a, b): return P('How many now? □', a - b, 'pkTake', [k, a, b], 'Now there is / □.' if a - b == 1 else 'Now there are / □.', 'Count the ones that are not crossed out.')


def more_card(k, a, b, free=False):
    w = f'{a}, {nums(a + 1, a + b)}'
    return ex(more(k, a, b), f'Start at {a}. / Count on {b}.', (f'First there are {a}.', 'pkMany', [k, a, 'r']), (f'Then {b} more.', 'pkMore', [k, a, b], w), (f'Now there are {a + b}.', 'pkMany', [k, a + b, 'r'], f'{a} and {b} is ' + '{%d}' % (a + b)), free=free)


def take_card(k, a, b, free=False):
    return ex(take(k, a, b), f'Start with {a}. / Take away {b}.', (f'First there are {a}.', 'pkMany', [k, a, 'r']), (f'Take away {b}.', 'pkTake', [k, a, b]), ('Count what is left.', 'pkMany', [k, a - b, 'r'], f'{a} take away {b} is ' + '{%d}' % (a - b)), free=free)


def one_more(): return [more(k, n, 1) for k, n in zip(sample(KINDS, 4), [1, 2, 3, 4])]
def one_less(): return [take(k, n, 1) for k, n in zip(sample(KINDS, 4), [1, 2, 3, 4])]


def add_more():
    L = [(a, b) for a in range(2, 9) for b in range(2, 5) if 4 < a + b <= 10 and (a, b) not in [(4, 3), (5, 2), (6, 3), (3, 2)]]
    return [more(k, a, b) for k, (a, b) in zip(sample(KINDS, 4), sorted(sample(L, 4), key=sum))]


def take_away():
    L = [(a, b) for a in range(3, 11) for b in range(1, 5) if a - b > 1 and (a, b) not in [(7, 3), (8, 3), (5, 2), (9, 4)]]
    return [take(k, a, b) for k, (a, b) in zip(sample(KINDS, 4), sorted(sample(L, 4)))]


def added(k, a, w): return P('How many were added? □', w - a, 'pkFirstNow', [k, a, w], 'We added / □.', 'Look at First. Count on to Now.')
def taken(k, a, w): return P('How many were taken away? □', a - w, 'pkFirstNow', [k, a, w], 'We took away / □.', 'Look at First. Count back to Now.')


def how_added():
    L = [(a, a + d) for a in range(1, 9) for d in range(1, 5) if 3 < a + d <= 10 and (a, a + d) not in [(4, 7), (5, 8), (3, 5)]]
    return [added(k, a, w) for k, (a, w) in zip(sample(KINDS, 4), sorted(sample(L, 4), key=lambda x: x[1]))]


def how_taken():
    L = [(a, a - d) for a in range(3, 11) for d in range(1, 6) if a - d > 0 and (a, a - d) not in [(5, 2), (6, 4), (8, 5)]]
    return [taken(k, a, w) for k, (a, w) in zip(sample(KINDS, 4), sorted(sample(L, 4)))]


def added_card(a, w):
    d = w - a
    return ex(added('chick', a, w), 'Start at First. / Count on to Now.', (f'First {a}. Now {w}.', 'pkFirstNow', ['chick', a, w]), (f'Count on from {a}.', 'pkMore', ['chick', a, d], '<o>' + nums(a + 1, w) + '</o>'), (f'{d} were added.', 'pkMore', ['chick', a, d], '{%d}' % d))


def taken_card(a, w):
    d = a - w
    return ex(taken('chick', a, w), 'First, then now. / How many went away?', (f'First {a}. Now {w}.', 'pkFirstNow', ['chick', a, w]), (f'Cross out until {w} are left.', 'pkTake', ['chick', a, d]), (f'{d} were taken away.', 'pkTake', ['chick', a, d], '{%d}' % d))


# ---------------------------------------------------------------- parts and wholes
def part(w, a, k, q='How many in the other ring? □'): return P(q, w - a, 'pkPart', [w, a, k], 'The other part is / □.', 'The card shows the whole. Count on from the part.')


def part_card(w, a, k='chick', free=False, q=None):
    b = w - a
    return ex(part(w, a, k, *([q] if q else [])), 'See the whole. / Find the other part.', (f'The whole is {w}.', 'pkMany', [k, w, 'r']), (f'{a} is a part.', 'pkPart', [w, a, k]), (f'{b} is the other part.', 'pkPart', [w, a, k, b], f'{a} and ' + '{%d}' % b + f' make {w}'), free=free)


def parts_of(pairs, kinds, q='How many in the other ring? □'):
    def make():
        L = sorted(sample(pairs, 4))
        ks = sample(kinds, 4) if len(kinds) >= 4 else [one(*kinds) for _ in range(4)]
        return [part(w, a, k, q) for k, (w, a) in zip(ks, L)]
    return make


def bug(w, a): return P('How many on this wing? □', w - a, 'pkBug', [w, a, '?'], 'The other wing has / □.', 'Start at the spots you see. Count on to the whole.')


def bugs(): return [bug(*x) for x in sorted(sample([(w, a) for w in (6, 7, 8) for a in range(2, 7) if 0 < w - a <= 6 and (w, a) not in [(6, 4), (6, 3), (7, 4), (8, 5)]], 4))]


def bug_card(w, a):
    b = w - a
    return ex(bug(w, a), 'See the whole. / Find the other part.', (f'The whole is {w}.', 'pkBug', [w, a, '?']), (f'Start at {a}. Count on to {w}.', 'pkBug', [w, a, '?'], '<o>' + nums(a + 1, w) + '</o>'), (f'{a} and {b} make {w}.', 'pkBug', [w, a, b], '{%d}' % b))


def in_all(a, b, k): return P('How many in all? □', a + b, 'pkGroups', [[a, b], k], 'There are / □ in all.', 'Count one group. Then count on.')


def in_all_card(a, b, k='chick'):
    return ex(in_all(a, b, k), 'Count one group. / Then count on.', (f'See {a} here.', 'pkGroups', [[a], k]), (f'See {b} there. Count on.', 'pkGroups', [[a, b], k], '<o>' + nums(a + 1, a + b) + '</o>'), (f'{a} and {b} make {a + b}.', 'pkGroups', [[a, b], k], '{%d}' % (a + b) + ' in all'))


def two_groups():
    L = [(a, b) for a in range(2, 6) for b in range(2, 6) if a + b <= 8 and (a, b) not in [(2, 5), (5, 2), (4, 3), (3, 3), (2, 4)]]
    return [in_all(a, b, k) for k, (a, b) in zip(sample(KINDS, 4), sorted(sample(L, 4), key=sum))]


def two_dots(a, b, x, y, lay='a'): return P('How many in all? □', a + b, 'pkTwoDots', [a, b, x, y, lay], 'I see / □ in all.', 'See one group. See the other group. Say how many in all.')


def two_dots_card(a, b):
    v = ['pkTwoDots', [a, b, 'purple', 'orange']]
    return ex(two_dots(a, b, 'purple', 'orange'), f'{a} and {b} / make {a + b}.', (f'See {a}.', 'pkTwoDots', [a, 0, 'purple', 'orange']), (f'See {b} more.', *v), (f'{a} and {b} make {a + b}.', *v, '{%d}' % (a + b) + ' in all'))


def dot_groups(pairs):
    def make():
        c = [('red', 'yellow'), ('blue', 'yellow'), ('red', 'blue'), ('green', 'yellow')]
        return [two_dots(a, b, x, y, one('a', 'b')) for (a, b), (x, y) in zip(sorted(sample(pairs, 4), key=sum), sample(c, 4))]
    return make


def to_ten(a, b=0, x='red'): return P('How many more make 10? □', 10 - a - b, 'pkFrame', [a, b, x, 'yellow' if x != 'yellow' else 'blue', 'ten'], 'To make ten / we need □ more.', 'Count the empty boxes.')


def to_ten_card(a, b=0):
    n, v = 10 - a - b, [a, b, 'purple', 'yellow', 'ten']
    s = f'See {a}.' if not b else f'See {a} and {b}.'
    return ex(to_ten(a, b, 'purple'), 'Count the empty boxes. / Make 10.', (s, 'pkFrame', v), ('Count the empty boxes.', 'pkFrame', v, '<o>' + nums(1, n) + '</o>'), ('Now the frame is full. That is 10.', 'pkFrame', [a, b, 'purple', 'yellow', 'ten', n, 'orange'], '{%d}' % n + ' more'))


def bonds2(): return [to_ten(a, 0, c) for a, c in zip(sorted(sample([1, 3, 4, 5, 6, 7, 9], 4), reverse=True), sample(['red', 'blue', 'green', 'orange', 'pink'], 4))]
def bonds3(): return [to_ten(a, b, c) for (a, b), c in zip(sorted(sample([(5, 1), (5, 2), (5, 4), (4, 4), (3, 3), (2, 5), (4, 2), (3, 4), (6, 2), (2, 6), (4, 5), (7, 2)], 4), key=sum, reverse=True), sample(['red', 'blue', 'green', 'pink'], 4))]


def ten_ways():
    def is10(a, b, k): return P('Is it 10?', 'yes' if a + b == 10 else 'no', 'pkGroups', [[a, b], k], 'Is it ten? / □.', 'Count one group. Count on to the end.')
    y, n = sample([(5, 5), (7, 3), (8, 2), (9, 1), (3, 7), (2, 8)], 2), sample([(5, 4), (7, 2), (8, 1), (6, 3), (3, 5)], 2)
    k = sample(KINDS, 4)
    L = [is10(*y[1], k[2]), is10(*n[1], k[3])]
    return [in_all(*y[0], k[0]), in_all(*n[0], k[1])] + sample(L, 2)


# ---------------------------------------------------------------- doubles
def domino(a, b, k): return P('Double or not double?', 'double' if a == b else 'not double', 'pkSides', [a, b, k], 'It is / □.', 'Are the two sides the same? Then it is a double.')
def double(n, x, y): return P(f'Double {n}. How many? □', 2 * n, 'pkRows', [n, n, x, y], f'Double {n} / is □.', 'Two rows, the same. Count them all.')
def doubled(n, x, y): return P('Which number is doubled? □', n, 'pkRows', [n, n, x, y], f'Double □ / is {2 * n}.', 'Count one row.')


PAIR = [('dot/red', 'dot/blue'), ('dot/green', 'dot/orange'), ('dot/yellow', 'dot/purple'), ('apple', 'apple'), ('fish', 'fish'), ('strawberry', 'strawberry'), ('car', 'car'), ('ball', 'ball'), ('star', 'star'), ('duck', 'duck')]


def double_card(n, free=False):
    return ex(double(n, 'chick', 'chick'), f'Double {n} / is {2 * n}.', (f'See {n}.', 'pkRows', [n, 0, 'chick', 'chick']), (f'See {n} again. The same.', 'pkRows', [n, n, 'chick', 'chick']), ('Count them all.', 'pkRows', [n, n, 'chick', 'chick'], f'Double {n} is ' + '{%d}' % (2 * n)), free=free)


def domino_card(a, b):
    return ex(domino(a, b, 'dot/purple'), 'The same on both sides: / a double.', ('Look at the two sides.', 'pkSides', [a, b, 'dot/purple'], f'{a} and {b}'), (f'{a} and {b} are the same.', 'pkSides', [a, b, 'dot/purple']), ('The same? It is a double.', 'pkSides', [a, b, 'dot/purple'], '{double}'), free=True)


def find_double(ds, no):
    def make():
        k = sample(['dot/black', 'dot/red', 'dot/blue', 'dot/green', 'star', 'apple', 'ball'], 4)
        L = [(d, d) for d in sample(ds, 2)] + sample(no, 2)
        return [domino(a, b, x) for (a, b), x in zip(sample(L, 4), k)]
    return make


def make_double(ds): return lambda: [double(n, *p) for n, p in zip(sorted(sample(ds, 4)), sample(PAIR, 4))]


def play_double():
    a, b = sorted(sample([1, 2, 3, 5], 2))
    c, d = sorted(sample([1, 2, 3, 5], 2))
    p = sample(PAIR, 4)
    return [double(a, *p[0]), double(b, *p[1]), doubled(c, *p[2]), doubled(d, *p[3])]


# ---------------------------------------------------------------- odd and even, sharing, grouping
def oe(n): return 'even' if n % 2 == 0 else 'odd'
def pairs(k, n): return P('Odd or even?', oe(n), 'pkPairs', [k, n], 'It is / □.', 'Everyone has a partner: even. One left over: odd.')
def alien(n, c): return P('Odd or even?', oe(n), 'pkAlien', [n, c], 'It is / □.', 'Put the spots in twos. One left over is odd.')


def pairs_card(n, k='chick', free=False):
    p = n // 2
    s = ('Everyone has a partner.', 'One is left over.')[n % 2]
    return ex(pairs(k, n), 'All in pairs: even. / One left over: odd.', (f'There are {n}.', 'pkMany', [k, n, 'r']), ('Make pairs.', 'pkPairs', [k, n]), (s, 'pkPairs', [k, n], f'{n} is ' + '{%s}' % oe(n)), free=free)


def mix(ns):
    """4 of ns, 2 odd and 2 even"""
    return sample(sample([n for n in ns if n % 2], 2) + sample([n for n in ns if n % 2 == 0], 2), 4)


def make_pairs(): return [pairs(k, n) for k, n in zip(sample(['sock', 'duck', 'frog', 'button', 'shell', 'car', 'star'], 4), mix([2, 3, 4, 5, 7, 8, 9]))]


def odd_even():
    n, c = mix([1, 2, 3, 6, 7, 8]), sample(['blue', 'green', 'orange', 'purple', 'pink'], 4)
    return [alien(x, y) for x, y in zip(n, c)]


def share_odd():
    def q(n, c): return P('Odd or even?', oe(n), 'pkPlates', [[n // 2, n // 2], 'dot/' + c, n % 2], 'It is / □.', 'Two equal groups: even. One left over: odd.')
    return [q(n, c) for n, c in zip(mix([2, 3, 4, 5, 8, 9]), sample(['red', 'blue', 'yellow', 'green', 'orange'], 4))]


def share_card(n):
    v = ['pkPlates', [[n // 2, n // 2], 'dot/purple', n % 2]]
    return ex(P('Odd or even?', oe(n), *v), '2 equal groups: even. / One left over: odd.', (f'There are {n}.', 'pkMany', ['dot/purple', n, 'r']), ('Put them in 2 groups.', *v), ('Equal. None left over.', *v, f'{n} is ' + '{%s}' % oe(n)), free=True)


def fair(L, k): return P('Is it fair?', 'yes' if len(set(L)) == 1 else 'no', 'pkPlates', [L, k, 0, 'teddy'], 'Is it fair? / □.', 'The same on each plate is fair.')
def each(n, t, k, left=0): return P('How many for each teddy? □', n, 'pkPlates', [[n] * t, k, left, 'teddy'], 'Each one gets / □.', 'Count what is on one plate.')
def over(L, k, left, who=None): return P('How many are left over? □', left, 'pkPlates', [L, k, left] + ([who] if who else []), 'Left over: / □.', 'Count the ones that are not on a plate.')


FOOD = ['cookie', 'strawberry', 'date', 'apple', 'plum', 'pear', 'banana']


def is_fair():
    f = sample([[1, 1], [2, 2], [3, 3], [4, 4], [5, 5], [2, 2, 2], [3, 3, 3]], 2)
    n = sample([[3, 1], [4, 2], [1, 4], [3, 5], [2, 1], [4, 1], [2, 2, 4], [3, 1, 3]], 2)
    return [fair(L, k) for L, k in zip(sample(f + n, 4), sample(FOOD, 4))]


def sharing():
    a = sorted(sample([(1, 2), (2, 2), (5, 2), (1, 3), (2, 3), (3, 3), (1, 4)], 3))
    k = sample(FOOD, 4)
    n, t, r = one((2, 2, 1), (3, 2, 1), (4, 2, 1), (1, 3, 1), (2, 3, 1), (2, 3, 2), (1, 4, 2))
    return [each(n, t, x) for (n, t), x in zip(a, k)] + [over([n] * t, k[3], r, 'teddy')]


def grouping(shown):
    """shown 'fields': animals in fields. shown 'cookies': raisins on cookies, seeds left over"""
    def fields(L, k): return P('How many groups? □', len(L), 'pkFields', [L, k], 'I see / □ groups.', 'Count the fields.')
    def equal(L, k): return P('Are the groups equal?', 'yes' if len(set(L)) == 1 else 'no', 'pkFields', [L, k], 'Are they equal? / □.', 'Equal groups have the same number.')
    def cookies(n, m): return P(f'How many groups of {m}? □', n, 'pkCookies', [[m] * n], 'I see / □ groups.', 'Count the cookies.')

    def make():
        if shown == 'fields':
            k = sample(['cow', 'hen', 'duck', 'cat', 'dog'], 4)
            a, b = sorted(sample([(2, 2), (3, 2), (4, 2), (2, 3), (3, 3), (2, 4), (4, 1), (3, 4)], 2))
            y, n = one([3, 3], [2, 2, 2], [4, 4], [1, 1, 1]), one([3, 1], [2, 4], [2, 1, 2], [4, 3], [1, 3, 3])
            return [fields([m] * g, x) for (g, m), x in zip((a, b), k)] + [equal(L, x) for L, x in zip(sample([y, n], 2), k[2:])]
        L = sorted(sample([(2, 2), (3, 2), (5, 2), (4, 3), (2, 4), (3, 4), (2, 5)], 3))
        g, m, r = one((2, 3, 1), (2, 3, 2), (3, 2, 1), (2, 4, 1), (2, 4, 2), (3, 3, 1))
        return [cookies(*x) for x in L] + [over([m] * g, one('strawberry', 'shell', 'button', 'date'), r)]
    return make


# ---------------------------------------------------------------- numbers past 10
def train(n): return P('How many cubes? □', 10 + n, 'pkTrain', [n], 'There are / □ cubes.', 'The yellow part is ten. Count on.')
def ten_and(n): return P(f'{10 + n} has 10 and how many? □', n, 'pkTrain', [n], f'{10 + n} has ten / and □.', 'The yellow part is ten. Count the blue cubes.')
def twenty(n, c): return P('How many? □', 10 + n, 'pkFrame', [10, n, c, 'blue', 'twenty'], 'There are / □.', 'A full frame is ten. Count on.')


def beyond(ns):
    def make():
        a, b, c, d = sample(ns, 4)
        if not d: c, d = d, c          # not "10 has 10 and how many?"
        return sample([train(a), twenty(b, one('red', 'yellow', 'orange', 'green')), twenty(c, one('pink', 'purple'))], 3) + [ten_and(d)]
    return make


def train_card(n):
    w = nums(11, 10 + n) if n <= 4 else f'11, 12, 13 ... {10 + n}'
    return ex(train(n), f'10 and {n} / is {10 + n}.', ('The yellow part is 10.', 'pkTrain', [0]), ('Count on.', 'pkTrain', [n], '<o>' + w + '</o>'), (f'10 and {n} is {10 + n}.', 'pkTrain', [n], '{%d}' % (10 + n)), free=True)


def nxt(L, a): return P('What comes next? □', a, 'pkNums', [L + ['?']], '□ / comes next.', 'Say the numbers. Say the next one.')
def missing(lo, hi, m): return P('Which number is missing? □', m, 'pkNums', [[x if x != m else '?' for x in range(lo, hi + 1)]], '□ / is missing.', 'Say the numbers in order.')


def nxt_card(L, a, words='Count on 1.'):
    return ex(nxt(L, a), 'Say the numbers. / Say the next one.', ('Say the numbers.', 'pkNums', [L + ['?']]), (words, 'pkNums', [L + ['?']], ', '.join(map(str, L)) + ' ...'), ('Say the next number.', 'pkNums', [L + [a]], '{%d}' % a))


def seq(pool):
    """4 of the pool, small numbers first"""
    return lambda: [f for f in sorted((p() if callable(p) else p for p in sample(pool, 4)), key=lambda f: int(f[1]))]


def upto(L): return nxt(L, L[-1] + 1)
def back(L): return P('Count back. What is next? □', L[-1] - 1, 'pkNums', [L + ['?']], '□ / comes next.', 'Say the numbers back. Say the next one.')


# ---------------------------------------------------------------- comparing
def which(word, x, a, y, b):
    m, l = (x, y) if a > b else (y, x)
    if word == 'same':
        return P('Is the number the same?', 'yes' if a == b else 'no', 'pkTwo', [x, a, y, b], 'The same number? / □.', 'Match them one to one. No one left over: the same.')
    return P(f'Which has {word}?', many(m if word == 'more' else l), 'pkTwo', [x, a, y, b], f'There are {word} / □.', 'Match them one to one. The longer row has more.')


def compare(lo, hi):
    def make():
        k = sample(KINDS, 8)
        ab = [(a, b) for a in range(lo, hi + 1) for b in range(lo, hi + 1) if 0 < abs(a - b) <= 3 and (a, b) not in [(5, 2), (2, 5), (8, 6), (6, 8)]]
        x = sorted(sample(ab, 3), key=lambda p: -abs(p[0] - p[1]))
        s = rng(lo + 1, hi - 1)
        return [which(w, k[2 * i], a, k[2 * i + 1], b) for i, ((a, b), w) in enumerate(zip(x + [(s, s + one(0, 0, 1))], ['more', 'more', 'fewer', 'same']))]
    return make


def which_card(a, b, free=False):
    m, l = ('chicks', 'sheep') if a > b else ('sheep', 'chicks')
    v = ['pkTwo', ['chick', a, 'sheep', b]]
    return ex(which('more', 'chick', a, 'sheep', b), 'Match them one to one. / The extra ones are more.', ('Line them up.', *v), ('Match them one to one.', *v), (f'The {m} have extra.', *v, 'more: {%s}' % m), free=free)


def ask(text, a, pic, args, say, how): return P(text, a, pic, args, say, how)


def by_color(text, L, a, pic, say, how, *more_args): return P(text, a, pic, [L, *more_args], say, how)


def tower2(word, a, b, x, y):
    t = {'taller': a > b, 'shorter': a < b, 'tall': a > b, 'short': a < b}[word]
    q = {'tall': 'Which tower is tall?', 'short': 'Which tower is short?'}.get(word, f'Which tower is {word}?')
    return P(q, x if t else y, 'pkTowers', [[[a, x], [b, y]]], '□ / is ' + word + '.', 'Look at the tops of the towers.')


def heights(kind):
    def two(d=2):
        a = rng(1, 3)
        L = [a, a + rng(d, 3)]
        R.shuffle(L)
        return L

    def make():
        c = sample(['red', 'yellow', 'green', 'blue', 'orange', 'purple', 'pink'], 7)
        if kind == 'explore':
            if ('green' in c[:4] and 'yellow' in c[:4]):          # the exit ticket has a green and a yellow tower
                return make()
            s = rng(2, 5)
            return [tower2('tall', *two(), c[0], c[1]), tower2('short', *two(), c[2], c[3]), tower2('taller', *two(1), c[4], c[5]),
                    P('Are they the same height?', 'yes', 'pkTowers', [[[s, c[6]], [s, c[0]]]], 'The same height? / □.', 'Look at the tops of the towers.') if R.random() < .5 else
                    P('Are they the same height?', 'no', 'pkTowers', [[[s, c[6]], [s - 1, c[0]]]], 'The same height? / □.', 'Look at the tops of the towers.')]
        A = [('giraffe', 'cat'), ('palm', 'sunflower'), ('tree', 'sunflower'), ('building', 'cat'), ('giraffe', 'candle'), ('palm', 'cat'), ('tree', 'candle'), ('building', 'sunflower'), ('palm', 'building')]
        NM = {'palm': 'palm tree', 'sunflower': 'flower'}
        def st(w, p):
            t, s = p
            return P(f'Which is {w}?', NM.get(t, t) if w == 'taller' else NM.get(s, s), 'pkStand', [['tall ' + n for n in sample(p, 2)]], 'The □ / is ' + w + '.', 'Look at the tops.')
        p, q = sample(A, 2)
        L = sample([1, 2, 3, 4, 5], 3)
        w = one('tallest', 'shortest')
        return [st('taller', p), tower2('taller', *two(1), c[0], c[1]), st('shorter', q),
                P(f'Which is the {w}?', c[2 + L.index(max(L) if w == 'tallest' else min(L))], 'pkTowers', [[[n, x] for n, x in zip(L, c[2:5])]], '□ / is the ' + w + '.', 'Look at the tops of the towers.')]
    return make


def lengths(kind):
    LONG = ['ruler', 'ribbon', 'stick', 'pencil', 'straw', 'spoon']
    SHORT = ['crayon', 'clip', 'key', 'pencil', 'ribbon', 'stick', 'straw', 'spoon']

    def make():
        if kind == 'explore':
            out, g = [], sample(LONG, 4)
            for w, a, b in zip(('long', 'short', 'long', 'short'), g, sample([x for x in SHORT if x not in g], 4)):
                L = ['long ' + a, 'short ' + b]
                R.shuffle(L)
                out.append(P(f'Which is {w}?', a if w == 'long' else b, 'pkFlat', [L], 'The □ / is ' + w + '.', 'Look from end to end.'))
            return out
        c = sample(['red', 'yellow', 'green', 'blue', 'orange', 'pink'], 6) + sample(['red', 'green', 'blue'], 3)
        def two(w, x, y, k):
            a = rng(3, 6)
            L = [a, a + rng(1, 3)]
            R.shuffle(L)
            hit = max(L) if w == 'longer' else min(L)
            return P(f'Which {k} is {w}?', x if L[0] == hit else y, 'pkRibbons', [[[L[0], x], [L[1], y]], k], '□ / is ' + w + '.', 'Start at the same line. Look at the ends.')
        L = sample([3, 4, 5, 6, 7, 8], 3)
        w = one('longest', 'shortest')
        return [two('longer', c[0], c[1], 'ribbon'), two('shorter', c[2], c[3], 'pencil'), two(one('longer', 'shorter'), c[4], c[5], 'ribbon'),
                P(f'Which is the {w}?', c[6 + L.index(max(L) if w == 'longest' else min(L))], 'pkRibbons', [[[n, x] for n, x in zip(L, c[6:9])], 'ribbon'], '□ / is the ' + w + '.', 'Start at the same line. Look at the ends.')]
    return make


def sizes():
    def q(w, k, x, y):
        big = one(0, 1)
        L = [[f'{k}:{x}', 170 if big == 0 else 76], [f'{k}:{y}', 170 if big == 1 else 76]]
        return P(f'Which {k if k != "mug" else "cup"} is {w}?', (x, y)[big if w in ('big', 'bigger') else 1 - big], 'pkSizes', [L], '□ / is ' + w + '.', 'Look at the two. Which one takes more space?')
    k = sample(['car', 'ball', 'mug', 'button', 'balloon', 'star', 'flower'], 4)
    return [q(w, x, *sample(['red', 'yellow', 'green', 'blue', 'orange', 'purple'], 2)) for w, x in zip(['big', 'small', 'bigger', 'smaller'], k)]


HEAVY = [('apple', 'strawberry'), ('teddy', 'button'), ('melon', 'apple'), ('bottle', 'letter'), ('stone', 'leaf'), ('melon', 'date'), ('teddy', 'key'), ('ball', 'balloon'), ('hat', 'feather'), ('pear', 'leaf'), ('stone', 'feather')]


def mass():
    L = sample(HEAVY, 4)
    if len({x for p in L for x in p}) < 8:
        return mass()
    out = []
    for (h, l), w in zip(L, ['heavier', 'lighter', 'heavier', 'lighter']):
        s = one(0, 1)
        out.append(P(f'Which is {w}?', h if w == 'heavier' else l, 'pkBalance', [h, l, 'l'] if s else [l, h, 'r'], 'The □ / is ' + w + '.', 'The heavy side goes down.'))
    return out


def mass_card():
    v = ['pkBalance', ['car', 'pencil', 'l']]
    return ex(P('Which is heavier?', 'car', *v), 'The heavy side goes down. / The light side goes up.', ('Look at the two sides.', *v), ('The car side is down.', *v), ('Down is heavier.', *v, '{car}'), free=True)


def balance(k, n, c): return P('How many cubes? □', n, 'pkBalance', [k, [n, c], '='], 'It is the same as / □ cube.' if n == 1 else 'It is the same as / □ cubes.', 'The two sides are level. Count the cubes.')


def balances():
    L = sorted(sample([('strawberry', 1), ('date', 1), ('shell', 2), ('button', 1), ('banana', 3), ('pear', 4), ('hat', 2), ('car', 5), ('ball', 5), ('book', 6), ('melon', 6), ('stone', 2), ('teddy', 6)], 4), key=lambda x: x[1])
    return [balance(k, n, one('green', 'blue', 'orange')) for k, n in L] if len({n for _, n in L}) > 2 else balances()


VES = {'jug': 'pitcher', 'mug': 'cup', 'tall': 'vase'}


def holds(): return [cups(v, one(*n)) for v, n in sorted(sample([('tall', [2]), ('bowl', [2, 3]), ('jug', [3, 4]), ('bucket', [4, 5]), ('pot', [5, 6])], 3), key=lambda x: x[1])] + [most()]
def cups(v, n): return P('How many cups fill it? □', n, 'pkCups', [v, n], 'It holds / □ ' + ('cup.' if n == 1 else 'cups.'), 'Count the cups.')


def most():
    b, L = one(('bucket', ['mug', 'glass']), ('pot', ['mug', 'glass']))
    return P('Which holds the most?', b, 'pkStand', [['full ' + x for x in sample([b] + sample(L, 2), 3)]], 'The □ / holds the most.', 'The biggest one holds the most.')


def capacity():
    p = sample([('bucket', 'mug'), ('pot', 'glass'), ('jug', 'mug'), ('pot', 'mug'), ('bucket', 'glass'), ('jug', 'glass')], 2)
    more_ = [P('Which holds more?', VES.get(a, a), 'pkStand', [['full ' + x for x in sample([a, b], 2)]], 'The □ / holds more.', 'The bigger one holds more.') for a, b in p]
    v = sample(['glass', 'bottle', 'jug', 'bucket', 'mug', 'bowl'], 2)
    f = sample(['full', 'empty'], 2)
    return more_[:1] + [P('Is it full or empty?', w, 'pkScene', [f'{w} {x}'], 'It is / □.', 'Look for the water.') for w, x in zip(f, v)] + more_[1:]


def fill(): 
    def jug(k, n): return P(f'How many {many(k)} fill it? □', n, 'pkJug', [k, n], 'It holds / □.', 'Count from the bottom to the top.')
    n = sorted(sample([2, 3, 4, 5, 6], 3))
    a, b = one(('bucket', 'mug'), ('pot', 'glass'), ('jug', 'mug'), ('pot', 'mug'), ('bucket', 'glass'))
    return [jug(k, x) for k, x in zip(sample(['stone', 'ball', 'apple', 'cookie', 'shell', 'button'], 3), n)] + [P('Which holds more?', VES.get(a, a), 'pkStand', [['full ' + x for x in sample([a, b], 2)]], 'The □ / holds more.', 'The bigger one holds more.')]


# ---------------------------------------------------------------- patterns
SETS = [['red', 'blue', 'yellow', 'green'], ['orange', 'purple', 'green', 'red'], ['yellow', 'pink', 'blue', 'red'], ['apple', 'banana', 'strawberry', 'pear'], ['star', 'ball', 'car', 'flower'], ['duck', 'fish', 'frog', 'bird'], ['shell', 'stone', 'leaf', 'acorn'], ['circle/red', 'square/blue', 'triangle/yellow', 'star/green']]


def pattern(unit, n, q='What comes next?'):
    L = [unit[i % len(unit)] for i in range(n + 1)]
    return P(q, L[n].split('/')[0], 'pkPat', [L[:n] + ['?']], '□ / comes next.', 'Say the pattern from the start.')


def repeat(unit, reps=2): return P('How many in the repeat? □', len(unit), 'pkPat', [list(unit) * reps], 'The repeat has / □.', 'Find where the pattern starts again.')


def unit(rule, S):
    k = sample(S, 4)
    return [k['ABCD'.index(x)] for x in rule]


def patterns(rules, bad=()):
    """rules: ('AB', 5) is the rule and how many are shown"""
    def make():
        out = []
        for (r, n), S in zip([one(*x) if isinstance(x, list) else x for x in rules], sample(SETS, 4)):
            u = unit(r, S)
            while u in [list(b) for b in bad]:
                u = unit(r, S)
            out.append(pattern(u, n))
        return out
    return make


def pattern_card(u, n, words):
    L = [u[i % len(u)] for i in range(n + 1)]
    a = L[n].split('/')[0]
    return ex(pattern(u, n), 'Say the pattern. / Say what comes next.', ('Say the pattern.', 'pkPat', [L[:n] + ['?']]), ('Find the part that repeats.', 'pkPat', [list(u)], words), ('Start again. Say what comes next.', 'pkPat', [L], '{%s}' % a), free=True)


def units():
    s = sample(SETS, 4)
    a, b = one('AAB', 'ABB', 'ABC'), one('ABB', 'AAB', 'ABC', 'AABB')
    x, y = unit(one('AAB', 'ABB', 'ABC'), s[1]), unit(b, s[3])
    if ['red', 'blue', 'blue'] in (x, y):
        return units()
    return [pattern(unit('AB', s[0]), one(4, 5, 6)), repeat(x), pattern(unit(a, s[2]), one(6, 7, 8)), repeat(y)]


CLOTH = ['striped', 'spotted', 'check', 'star', 'flower']


def cloth():
    def q(m):
        x, y = one(('red', 'yellow'), ('blue', 'yellow'), ('green', 'white'), ('red', 'white'), ('purple', 'white'), ('orange', 'white'), ('pink', 'white'), ('blue', 'white'))
        return P('What pattern is it?', m, 'pkCloth', [m, x, y], 'It is a / □ pattern.', 'Look at the lines, the spots or the pictures.')
    return [q(m) for m in sample(CLOTH, 4)]


# ---------------------------------------------------------------- sorting and matching
FRUIT, ANIMAL, THING = ['apple', 'banana', 'pear', 'date', 'strawberry', 'plum'], ['cow', 'sheep', 'cat', 'dog', 'frog', 'duck', 'bird', 'fish'], ['car', 'book', 'hat', 'key', 'sock', 'ball', 'clock']


def odd_one(L, x, q='Which does not belong?', a=None, how='Three are the same kind. One is different.'):
    return P(q, a or x, 'pkCards', [sample(L + [x], 4)], '□ / does not belong.' if 'belong' in q else 'It is the / □.', how)


def rules():
    k, (x, y) = one('ball', 'car', 'mug', 'balloon', 'flower'), sample(['red', 'yellow', 'green', 'blue'], 2)
    L = [odd_one(sample(FRUIT, 3), one(*THING)), odd_one(sample(ANIMAL, 3), one(*THING)), odd_one([f'{k}:{x}'] * 3, f'{k}:{y}', a=y, how='Three are the same color. One is different.'),
         odd_one(sample(THING, 3), one(*(FRUIT + ANIMAL))) if R.random() < .5 else odd_one(sample(ANIMAL, 3), one(*FRUIT))]
    # three red things and one that is not: a second right answer, by color
    red = lambda p: sum(x in ('apple', 'strawberry', 'car', 'sock') for x in p[2]['g']['v'][0]) == 3
    return L if len({p[1] for p in L}) == 4 and not any(red(p) for p in L) else rules()


def types():
    c = one('red', 'yellow', 'green', 'blue')
    o = one(*[x for x in ['red', 'yellow', 'green', 'blue'] if x != c])
    k = one('ball', 'star', 'flower', 'button', 'balloon')
    L = [odd_one(['leaf', 'maple', 'leaf:yellow'], one('stick', 'stone', 'acorn', 'feather', 'shell'), 'Which is not a leaf?', how='Three are leaves.'),
         odd_one(sample(ANIMAL, 3), one(*THING), 'Which is not an animal?', how='Three are animals.'),
         odd_one([f'{x}:{c}' for x in sample([z for z in ['ball', 'star', 'flower', 'button', 'balloon', 'mug'] if z != k], 3)], f'{k}:{o}', f'Which is not {c}?', a=k, how='Look at the colors.'),
         odd_one(sample(FRUIT, 3), one(*THING), 'Which is not a fruit?', how='Three are fruits.')]
    return L if len({p[1] for p in L}) == 4 else types()


def hoops(way):
    c, f = ['red', 'yellow', 'green', 'blue', 'orange', 'purple'], ['circle', 'square', 'triangle']
    a, b = sample(c, 2)
    s, t = sample(f, 2)

    def side(i):
        z = sample(['big', 'small', 'big', 'small'], 4)
        return [[one(*f) if way != 'shape' else (s, t)[i], one(*c) if way != 'color' else (a, b)[i], z[j] if way != 'size' else ('big', 'small')[i]] for j in range(4)]
    L, M = side(0), side(1)
    if way != 'color' and min(len({q[1] for q in L}), len({q[1] for q in M})) < 3 or way != 'shape' and min(len({q[0] for q in L}), len({q[0] for q in M})) < 2:
        return hoops(way)
    return P('How are they sorted?', way, 'pkHoops', [L, M], 'They are sorted / by □.', 'What is the same in each hoop?')


def sorted_by():
    w = sample(['color', 'size', 'shape'], 3)
    return [hoops(x) for x in w + [one(*w[:2])]]


def lunch():
    f = ['apple', 'banana', 'pear', 'plum', 'strawberry']
    a, b, c = sample(f, 3)
    n = sample(['ball', 'car', 'key', 'sock', 'book', 'hat', 'clock'], 3)
    how = 'A lunch set has things to eat and drink.'
    def box(L, q, ans, say): return P(q, ans, 'pkBox', [sample(L, 3), one('green', 'blue', 'orange', 'pink')], say, how)
    y = box(['sandwich', a, 'juice'], 'Is it a lunch set?', 'yes', 'Is it a lunch set? / □.')
    z = box(['sandwich', n[0], 'juice'], 'Is it a lunch set?', 'no', 'Is it a lunch set? / □.')
    return sample([y, z], 2) + [box(['sandwich', b, n[1]], 'Which is not for lunch?', n[1], 'The □ / is not for lunch.'), box([c, n[2], 'juice'], 'Which is not for lunch?', n[2], 'The □ / is not for lunch.')]


THINGS = ['apple', 'banana', 'strawberry', 'pear', 'duck', 'fish', 'sheep', 'cat', 'dog', 'frog', 'bird', 'car', 'star', 'flower', 'button', 'shell', 'teddy', 'leaf', 'sock', 'hat', 'key', 'book', 'camel']


def match(k, others, dark=0):
    L = sample([k] + others, 3)
    a = ' '.join(reversed(k.split(':')))
    return P('What makes this shadow?' if dark else 'Which one is the same?', a, 'pkMatch', [k, L] + (['dark'] if dark else []), 'It is the / □.', 'Look at the shape.' if dark else 'Look for the one that is just the same.')


def matching(dark):
    def make():
        T = [x for x in THINGS if x != ('teddy' if dark else 'cow')]
        g = [sample(T, 3) for _ in range(4)]
        if len({x[0] for x in g}) < 4:
            return make()
        L = [match(x[0], x[1:]) for x in g]
        if dark:
            D = [['duck', 'fish'], ['banana', 'apple'], ['fish', 'car'], ['key', 'sock'], ['car', 'star'], ['hat', 'leaf'], ['star', 'button'], ['camel', 'bird'], ['sock', 'flower'], ['frog', 'key'], ['flower', 'pear'], ['bird', 'hat'], ['shell', 'key'], ['pear', 'fish']]
            for i, x in enumerate(sample(D, 3)):
                L[i + 1] = match(x[0], [x[1], one(*[t for t in ('leaf', 'book', 'strawberry', 'banana', 'cat') if t not in x])], 1)
            return L if len({p[1] for p in L}) == 4 else make()
        k = one('car', 'ball', 'button', 'balloon', 'sock', 'hat', 'star')
        c = sample(['red', 'yellow', 'green', 'blue'], 3)
        L[3] = match(f'{k}:{c[0]}', [f'{k}:{x}' for x in c[1:]])
        return L
    return make


# ---------------------------------------------------------------- shapes
SIDES = {'triangle': 3, 'square': 4, 'rectangle': 4}


def shape(n, c, rot=0, q='What shape is it?'): return P(q, n, 'pkShape', [n, c, rot], 'It is a / □.', 'Round is a circle. Count the straight sides.' if n in ('circle', 'triangle') else 'Count the sides. Are they the same?')
def corners(n, c, rot=0): return P('How many corners? □', SIDES.get(n, 0), 'pkShape', [n, c, rot], 'It has / □ corners.', 'Touch each corner. Count.')
def sides(n, c, rot=0): return P('How many sides? □', SIDES[n], 'pkShape', [n, c, rot], 'It has / □ sides.', 'Touch each side. Count.')


def circle_triangle(more_):
    def make():
        c = sample(COLORS, 5)
        t = one(20, 40, 160, 180, 200, 330)
        a = [shape('circle', c[0]), shape('triangle', c[1], t if more_ else one(0, 0, 180))]
        if more_:
            z = one(('circle', 'triangle'), ('triangle', 'circle'))
            b = P('Are they the same shape?', 'yes', 'pkShapes', [[[s, c[2], 150, 0], [s, c[3], 90, one(20, 180, 40) if s == 'triangle' else 0]]], 'The same shape? / □.', 'Look at the shape, not the size or the color.') if (s := one('circle', 'triangle')) and R.random() < .5 else \
                P('Are they the same shape?', 'no', 'pkShapes', [[[z[0], c[2], 150, 0], [z[1], c[2], 130, 0]]], 'The same shape? / □.', 'One is round. One has straight sides.')
        else:
            b = shape(*one(('circle', c[2]), ('triangle', c[2], one(0, 180, 20))))
        return sample(a, 2) + [b, corners('triangle', c[4], one(0, 180, 20, 340))]
    return make


def four_sides():
    c = sample(COLORS, 4)
    a = [shape('square', c[0]), shape('rectangle', c[1], one(0, 90))]
    q = P('Does it have 4 sides?', *(lambda n: ('yes' if n in ('square', 'rectangle') else 'no', 'pkShape', [n, c[2], one(0, 45) if n == 'square' else one(0, 90) if n == 'rectangle' else 0]))(one('circle', 'triangle', 'square', 'rectangle')), 'Four sides? / □.', 'Touch each side. Count.')
    return sample(a, 2) + [q, sides(one('square', 'rectangle', 'triangle'), c[3])]


def turned():
    c = sample(COLORS, 4)
    n = sample(['triangle', 'square', 'rectangle'], 3)
    n.append(one(*n[:2]))
    r = {'triangle': [90, 180, 270, 30, 150, 210], 'square': [45, 20, 70, 30], 'rectangle': [90, 45, 135, 30, 150]}
    return [shape(x, y, one(*r[x]), 'What shape is it now?') for x, y in zip(n, c)]


def fits():
    def q(n, rot):
        o = [x for x in ('circle', 'triangle', 'square', 'rectangle') if x != n and {x, n} != {'square', 'rectangle'}] if n in ('square', 'rectangle') else sample([x for x in ('circle', 'triangle', 'square', 'rectangle') if x != n], 2)
        c = one('red', 'blue', 'green', 'purple')
        return P('Which shape fits the hole?', n, 'pkHole', [n, rot, sample([[x, c, 0] for x in [n] + o], 3)], 'The □ / fits.', 'Turn it to make it fit.')
    r = {'triangle': [90, 180, 270], 'square': [45], 'rectangle': [90, 45, 135], 'circle': [0]}
    n = sample(['triangle', 'square', 'rectangle', 'circle'], 4)
    return [q(x, one(*r[x])) for x in n]


def purpose():
    c = sample(COLORS, 4)
    def same(x, y, r): return P('Are they the same shape?', 'yes' if x == y else 'no', 'pkShapes', [[[x, c[0], 140, 0], [y, c[1] if x != y else c[0], 140, r]]], 'The same shape? / □.', 'Turning does not change the shape.')
    y = one(('triangle', 180), ('triangle', 90), ('rectangle', 90), ('rectangle', 45), ('triangle', 30))
    n = one(('triangle', 'square'), ('circle', 'square'), ('triangle', 'rectangle'), ('circle', 'triangle'))
    need = [P('Which shape for wheels?', 'circle', 'pkScene', ['no wheels'], 'A wheel is a / □.', 'Wheels are round. They roll.'), P('Which shape makes a pointed roof?', 'triangle', 'pkScene', ['no roof'], 'The roof is a / □.', 'A roof has a point at the top.')]
    return sample([same(y[0], y[0], y[1]), same(*sample(n, 2), 0)], 2) + sample(need, 2)


def shapes_here():
    a = sample([('wheel', 'circle'), ('plate', 'circle'), ('jarlid', 'circle'), ('cookie', 'circle'), ('button', 'circle')], 2)
    b = sample([('warnsign', 'triangle'), ('triblock', 'triangle'), ('sandwich3', 'triangle'), ('flag', 'triangle')][:3], 2)
    return [P('What shape is it?', s, 'pkMany', [k, 1, 'r'], 'It is a / □.', 'Round: a circle. Three sides: a triangle.') for k, s in sample(a + b, 4)]


def join(m, c): return P('What shape do they make?', 'square' if m[0] == 'r' else 'rectangle', 'pkJoin', [m, c], 'They make a / □.', 'Look at the sides. All the same is a square.')
def cut(m, c, n=0): return P('How many small shapes? □', n, 'pkCut', [m, c], 'I see / □ small shapes.', 'Count each piece.') if n else P('What shapes do you make?', {'d': 'triangles', 'v': 'squares' if m[0] == 'r' else 'rectangles', 'h': 'rectangles', 'x': 'squares'}[m[1]], 'pkCut', [m, c], 'They are / □.', 'Look at one piece. Count its sides.')


def joins():
    c = sample(['red', 'yellow', 'green', 'blue', 'orange', 'purple'], 4)
    return sample([join(one('r2', 'r2t'), c[0]), join(one('s2', 's2t'), c[1])], 2) + [join(one('r2', 'r2t', 's2', 's2t'), c[2]), cut('sx', c[3], 4)]


def cuts():
    c = sample(['red', 'yellow', 'green', 'blue', 'orange', 'pink'], 4)
    return [cut('sd', c[0]), cut(one('sv', 'sh'), c[1])] + sample([cut('rv', c[2]), cut(*one(('sx', c[3], 4), ('rv', c[3], 2), ('sh', c[3], 2)))], 2)


BLOCKS = {'t4': 4, 'h2': 2, 'h3': 3, 'h6': 6, 'd2': 2, 'r3': 3, 'b4': 4, 't3': 3}


def blocks(m): return P('How many shapes make it? □', BLOCKS[m], 'pkBlocks', [m], 'It has / □ shapes.', 'Touch each piece. Count.')
def composed(): return [blocks(m) for m in sorted(sample(['t4', 'h2', 'h3', 'h6', 'd2', 'r3', 'b4'], 4), key=BLOCKS.get)]


PICS = [('dog', 'triangle', 3), ('rocket', 'triangle', 3), ('flower', 'triangle', 6), ('boat', 'triangle', 1), ('tree', 'triangle', 1), ('dog', 'circle', 1), ('flower', 'circle', 1), ('rocket', 'circle', 1), ('car', 'rectangle', 2), ('tree', 'rectangle', 1)]


def in_picture(p, s, n): return P(f'How many {s}s? □', n, 'pkScene', ['pic ' + p], 'I see / □.', 'Look for one shape at a time.')


def pictures():
    L = sample(PICS, 4)
    return [in_picture(*x) for x in sorted(L, key=lambda x: x[2])] if len({x[0] for x in L}) > 2 and sum(x[2] > 1 for x in L) > 1 else pictures()


SOLID = ['cube', 'rectangular prism', 'cylinder', 'cone', 'sphere', 'pyramid']


def solid(n, c): return P('What shape is it?', n, 'pkScene', [f'{n}:{c}'], 'It is a / □.', 'Look for flat faces, a curve or a point.')


def solids():
    n, c = sample([x for x in SOLID if x != 'sphere'], 3), [one('blue', 'orange', 'green', 'purple') for _ in range(4)]
    r, a = one(('cylinder', 'yes'), ('sphere', 'yes'), ('cube', 'no'), ('pyramid', 'no'), ('rectangular prism', 'no'))
    return [solid(x, y) for x, y in zip(n, c)] + [P('Does it roll?', a, 'pkScene', [f'{r}:{c[3]}'], 'Does it roll? / □.', 'A curved surface rolls.')]


def solid_things():
    L = [('3 drum', 'cylinder'), ('3 dice', 'cube'), ('3 gift', 'cube'), ('3 orange', 'sphere'), ('3 hat', 'cone'), ('3 can', 'cylinder')]
    x = sample([q for q in L if q[0] != '3 can'], 4)
    return [P('What 3-D shape is it?', s, 'pkScene', [k], 'It is a / □.', 'Look for flat faces, a curve or a point.') for k, s in x]


def rolls():
    def q(k, a): return P('Does it roll or stack?', a, 'pkScene', [k], 'It can / □.', 'A curve rolls. Flat faces stack.')
    c = sample(['blue', 'orange', 'green', 'purple'], 3)
    r, s = sample(['3 ball', '3 orange', 'sphere:' + c[0]], 2), sample(['3 dice', '3 box', '3 brick', 'cube:' + c[1], 'rectangular prism:' + c[2]], 2)
    return sample([q(k, 'roll') for k in r] + [q(k, 'stack') for k in s], 4)


def prints(cone):
    def make():
        c = [one('blue', 'orange', 'green', 'purple') for _ in range(3)]
        L = [('3 dice', 'square'), ('3 gift', 'square'), ('cube:' + c[0], 'square'), ('3 brick', 'rectangle'), ('rectangular prism:' + c[1], 'rectangle'), ('3 can', 'circle'), ('3 drum', 'circle'), ('cylinder:' + c[2], 'circle')] + ([('3 hat', 'circle')] if cone else [])
        x = sample(L, 4)
        if len({s for _, s in x}) < 3:
            return make()
        return [P('What shape is the face?' if cone else 'What shape is the print?', s, 'pkPrint', [k], 'It is a / □.', 'Think of the flat part on the table.') for k, s in x]
    return make


# ---------------------------------------------------------------- where is it, time
PLACE = [('on table', 'on'), ('under table', 'under'), ('in box', 'in'), ('on box', 'on'), ('behind box', 'behind'), ('front box', 'in front'), ('between cones', 'between')]


def where():
    p = sample(PLACE, 4)
    return [P(f'Where is the {k}?', w, 'pkScene', [f'{k} {s}'], 'It is / □.', 'Look at the big thing. Where is the small one?') for (s, w), k in zip(p, sample(['teddy', 'duck'] * 2, 4))] if len({w for _, w in p}) == 4 else where()


def spots(names, text=str):
    """what is above, under, between: things on shelves"""
    def make():
        def n(x): return text(x)
        a, b, c = sample(names, 3)
        d, e = sample(names, 2)
        f, g = sample(names, 2)
        h, i, j = sample(names, 3)
        L = [P(f'What is above the {n(e)}?', n(d), 'pkShelf', [[[d], [e]]], 'The □ / is above.', 'Above is higher up.'), P(f'What is under the {n(f)}?' if text is str else f'What is below the {n(f)}?', n(g), 'pkShelf', [[[f], [g]]], 'The □ / is ' + ('under it.' if text is str else 'below it.'), 'Look lower down.'),
             P('What is in between?', n(b), 'pkShelf', [[[a, b, c]]], 'The □ / is between.', 'Between is in the middle.'), P('What is in between?', n(i), 'pkShelf', [[[h, i, j]]], 'The □ / is between.', 'Between is in the middle.')]
        ok = len({n(x) for x in (a, b, c)}) == 3 and len({n(x) for x in (h, i, j)}) == 3 and n(d) != n(e) and n(f) != n(g) and len({p[1] for p in L}) == 4
        return [L[0], L[2], L[1], L[3]] if ok and all(len(p[0]) <= 48 for p in L) else make()
    return make


FORMS = [f'{s}/{c}' for s in ('circle', 'square', 'triangle', 'rectangle') for c in ('red', 'yellow', 'green', 'blue', 'orange', 'purple')]


def log(k, w): return P('In front or behind?', w, 'pkLog', [k, 'behind' if w == 'behind' else 'front'], 'It is / □.' if w == 'behind' else 'It is / □.', 'Can you see all of it? Then it is in front.')
def logs(): return [log(k, w) for k, w in zip(sample(['cow', 'cat', 'dog', 'duck', 'frog', 'giraffe', 'bird', 'teddy'], 4), sample(['in front', 'in front', 'behind', 'behind'], 4))]


def day_night(): return [P('Day or night?', a, 'pkScene', [k], 'It is for / □.', 'When do we do this?') for k, a in sample([('do school', 'day'), ('do play', 'day'), ('do bowl', 'day'), ('do pjs', 'night'), ('do bed', 'night')], 4)]


DAY = {'Sun': 'Sunday', 'Mon': 'Monday', 'Tue': 'Tuesday', 'Wed': 'Wednesday', 'Thu': 'Thursday', 'Fri': 'Friday', 'Sat': 'Saturday'}
D3 = list(DAY)


def after(i): return P('What day comes after?', DAY[D3[i + 1]], 'pkWeek', [D3[i], D3[i + 1]], '□ / comes next.', 'Start at the yellow day. Say the days in order.')
def before(i): return P('What day comes before?', DAY[D3[i - 1]], 'pkWeek', [D3[i], D3[i - 1]], '□ / comes before.', 'Start at the yellow day. Say the days in order.')
def yesterday(i): return P('What day was yesterday?', DAY[D3[i - 1]], 'pkWeek', [D3[i], D3[i - 1], 'today'], 'Yesterday was / □.', 'Yesterday is the day before today.')
def tomorrow(i): return P('What day is tomorrow?', DAY[D3[i + 1]], 'pkWeek', [D3[i], D3[i + 1], 'today'], 'Tomorrow is / □.', 'Tomorrow is the day after today.')


def days(f, g, fi, gi):
    def make():
        a, b = sorted(sample(fi, 2)), sorted(sample(gi, 2))
        L = [f(a[0]), f(a[1]), g(b[0]), g(b[1])]
        return L if len({p[1] for p in L}) == 4 else make()
    return make


def week_card(i, d, words, echo, q):
    a, b = D3[i], D3[i + d]
    return ex(q(i), echo, (f'Find {DAY[a]}.', 'pkWeek', [a, '-']), (words, 'pkWeek', [a, b]), (f'It is {DAY[b]}.', 'pkWeek', [b, '-'], '{%s}' % DAY[b]), free=True)


ROD = {2: 'red', 3: 'green', 4: 'purple', 5: 'yellow', 6: 'green', 7: 'black', 8: 'brown', 10: 'orange'}


def rods(n, u): return P('How many small rods? □', n, 'pkRods', [n, u, ROD[n * u], 'white' if u == 1 else 'red'], 'It is the same as / □ small rods.', 'Count the small rods from end to end.')
def rod4(): return [rods(*x) for x in sorted(sample([(2, 1), (3, 1), (5, 1), (6, 1), (8, 1), (2, 2), (3, 2), (5, 2)], 4))]


def boats():
    def boat(n, c): return P('How many marbles? □', n, 'pkBoat', [n, c], 'The boat holds / □.', 'Touch each marble. Count.')
    a, b = sorted(sample([3, 4, 5, 7, 8], 2))
    c = sample(['red', 'blue', 'green', 'purple'], 2)
    L = [(1, 3), (2, 2), (3, 3), (4, 2), (2, 3), (4, 1), (4, 3), (5, 2)]
    return [boat(a, c[0]), boat(b, c[1])] + [in_all(x, y, k) for (x, y), k in zip(sorted(sample(L, 2), key=sum), sample(['fish', 'frog', 'bird', 'car'], 2))]


def simple(p, echo, *steps): return ex(p, echo, *steps, free=True)


def shape_card(n, c, w, line):
    return simple(shape(n, c), {'circle': 'Round: / it is a circle.', 'triangle': '3 sides, 3 corners: / a triangle.', 'square': '4 sides, all the same: / a square.', 'rectangle': '2 long sides, 2 short sides: / a rectangle.'}[n],
                  ('Look at the shape.', 'pkShape', [n, c, 0]), (w, 'pkShape', [n, c, 0], line), (f'It is a {n}.', 'pkShape', [n, c, 0], '{%s}' % n))


def C(*L): return ['pkCard', *L]


TAKE_K = [(2, 1), (2, 2), (3, 0), (3, 1), (3, 2), (3, 3), (2, 0)]
BEAN = ['beanbag', 'ball', 'star', 'car', 'button']
print_card = lambda k, s, w: simple(P('What shape is the print?', s, 'pkPrint', [k]), 'Look at the flat face. / Say its shape.', (w, 'pkPrint', [k]), ('Press it in paint. Lift it.', 'pkPrint', [k, s]), ('Look at the print.', 'pkShape', [s, 'blue', 0], '{%s}' % s))
shelf_card = lambda a, b, c: simple(P('What is in between?', b, 'pkShelf', [[[a, b, c]]]), 'Between is / in the middle.', ('Look at the three.', 'pkShelf', [[[a, b, c]]]), ('Find the two on the sides.', 'pkShelf', [[[a, '?', c]]]), ('The one in the middle is between.', 'pkShelf', [[[a, b, c]]], '{%s}' % b.split('/')[0]))
towers_card = lambda w: simple(P(f'Which tower is {w}?', 'red', 'pkTowers', [[[4, 'red'], [2, 'blue']]]), 'Look at the tops. / The higher one is ' + w + '.', ('Stand them on one line.', 'pkTowers', [[[4, 'red'], [2, 'blue']]]), ('Look at the tops.', 'pkTowers', [[[4, 'red'], [2, 'blue']]]), (f'The red one is {w}.', 'pkTowers', [[[4, 'red'], [2, 'blue']]], '{red}'))

# lesson: (today's skill as the class reads it, card, a set, the exit ticket's own problems: they are kept out in the code above)
SPEC = {
    # counting and how many
    'pk-find-1-2-and-3': ('How many? 1, 2 or 3', C(count_card('chick', 3)), counting([1, 2, 3]), []),
    'pk-represent-1-2-and-3': ('How many? 1, 2 or 3', C(frame_card(3, 'five')), showing([1, 2, 3], 'five'), []),
    'pk-subitise-1-2-and-3': ('See 1, 2 or 3 fast', C(dots_card(3)), subitise([1, 2, 3]), []),
    'pk-find-4-and-5': ('How many? 4 or 5', C(count_card('chick', 5)), counting([3, 4, 4, 5, 5]), []),
    'pk-represent-4-and-5': ('How many? 4 or 5', C(frame_card(4, 'five')), showing([3, 4, 5], 'five'), []),
    'pk-subitise-4-and-5': ('See 4 or 5 fast', C(dots_card(4)), subitise([3, 4, 5]), []),
    'pk-find-0-to-5': ('How many? 0 to 5', C(count_card('chick', 4)), counting([0, 1, 2, 3, 4, 5]), []),
    'pk-represent-0-to-5': ('How many? 0 to 5', C(frame_card(4, 'five')), showing([0, 1, 2, 4, 5], 'five'), []),
    'pk-subitise-0-to-5': ('See 0 to 5 fast', C(dots_card(5)), subitise([0, 1, 2, 3, 4, 5]), []),
    'pk-introduce-zero': ('Zero is none', C(simple(P('How many chicks? □', 0, 'pkOnPlate', ['chick', 0]), 'No things left. / That is zero.', ('Two chicks.', 'pkOnPlate', ['chick', 2], '2'), ('One goes. One chick.', 'pkOnPlate', ['chick', 1], '1'), ('No chicks. That is zero.', 'pkOnPlate', ['chick', 0], '{0}'))), zero, []),
    'pk-find-6-7-and-8': ('How many? 6, 7 or 8', C(count_card('chick', 7)), counting([5, 6, 7, 8]), []),
    'pk-represent-6-7-and-8': ('5 and some more', C(frame_card(7)), showing([5, 6, 7, 8], 'ten'), []),
    'pk-find-9-and-10': ('How many? 9 or 10', C(count_card('chick', 9)), counting([8, 9, 9, 10, 10]), []),
    'pk-represent-9-and-10': ('How many? 9 or 10', C(frame_card(9)), showing([8, 9, 10], 'ten'), []),
    'pk-deepen-understanding': ('Count them all', C(count_card('chick', 6)), boats, []),
    'pk-build-numbers-beyond-10-10-13': ('10 and some more', C(train_card(3), train_card(1)), beyond([0, 1, 2, 3]), []),
    'pk-build-numbers-beyond-10-14-20': ('10 and some more', C(train_card(5)), beyond([4, 6, 7, 8, 9, 10]), []),
    'pk-continue-patterns-beyond-10-10-13': ('What number comes next?', C(nxt_card([8, 9, 10], 11), nxt_card([7, 8, 9], 10), nxt_card([6, 7, 8], 9)),
                                             seq([upto([9, 10]), upto([10]), upto([11]), upto([12]), upto([9, 10, 11]), upto([10, 11]), upto([11, 12]), missing(10, 12, 11), missing(9, 11, 10), missing(11, 13, 12), missing(9, 12, 11)]), []),
    'pk-continue-patterns-beyond-10-14-20': ('Find the missing number', C(nxt_card([15, 16, 17], 18), nxt_card([12, 13, 14], 15), nxt_card([16, 17, 18], 19)),
                                             seq([missing(14, 16, 15), missing(15, 17, 16), missing(13, 16, 14), missing(16, 18, 17), missing(16, 20, 18), missing(17, 20, 19), missing(14, 18, 17), upto([14, 15]), upto([17, 18]), upto([18, 19]), upto([15, 16]), upto([13, 14])]), []),
    'pk-verbal-counting-beyond-20': ('Count past 20', C(nxt_card([20, 21, 22], 23), nxt_card([25, 26, 27], 28), nxt_card([23, 24, 25], 26)),
                                     seq([upto([20]), upto([21]), upto([22]), upto([19, 20, 21]), upto([25, 26]), upto([26, 27]), upto([27, 28]), upto([28, 29]), back([25, 24]), back([23, 22]), back([22, 21]), back([28, 27]), missing(20, 22, 21), missing(22, 25, 23)]), []),
    'pk-verbal-counting-patterns': ('Count to 30 and past it', C(nxt_card([11, 12, 13], 14), nxt_card([21, 22, 23], 24), nxt_card([24, 25, 26], 27)),
                                    seq([upto([10]), upto([20]), upto([30]), upto([30, 31]), upto([12, 13]), upto([22, 23]), missing(19, 21, 20), missing(29, 31, 30), missing(28, 30, 29), back([32, 31]), back([31, 30]), back([22, 21]), upto([25, 26])]), []),
    # one more, one less, adding, taking away
    'pk-1-more': ('1 more', C(more_card('chick', 2, 1, True)), one_more, []),
    'pk-1-less': ('1 less', C(take_card('chick', 4, 1, True)), one_less, []),
    'pk-add-more': ('Add more', C(more_card('chick', 5, 2), more_card('chick', 6, 3), more_card('chick', 3, 2)), add_more, []),
    'pk-take-away': ('Take away', C(take_card('chick', 5, 2), take_card('chick', 8, 3), take_card('chick', 9, 4)), take_away, []),
    'pk-how-many-did-i-add': ('How many were added?', C(added_card(5, 8), added_card(3, 5)), how_added, []),
    'pk-how-many-did-i-take-away': ('How many were taken away?', C(taken_card(6, 4), taken_card(8, 5)), how_taken, []),
    'pk-combine-2-groups': ('How many in all?', C(in_all_card(4, 3), in_all_card(3, 3), in_all_card(2, 4)), two_groups, []),
    # parts and wholes
    'pk-composition-of-1-2-and-3': ('Parts of 2 and 3', C(part_card(3, 2, 'chick', True)), parts_of(TAKE_K, ['sheep', 'apple', 'ball', 'star', 'duck', 'fish']), []),
    'pk-composition-of-4-and-5': ('Parts of 4 and 5', C(part_card(5, 3, 'chick', True)), parts_of([(4, 1), (4, 2), (4, 3), (4, 4), (5, 1), (5, 4), (5, 5), (5, 3)], ['frog', 'fish', 'duck', 'bird', 'car', 'star']), []),
    'pk-composition-of-1-5': ('Parts of 3, 4 and 5', C(part_card(5, 3, 'chick', True)), parts_of([(3, 1), (3, 2), (4, 1), (4, 2), (4, 3), (5, 2), (5, 3), (5, 4), (5, 5)], BEAN), []),
    'pk-composition': ('Find the other part', C(part_card(5, 3, 'chick', True)), parts_of([(4, 1), (4, 2), (4, 3), (4, 4), (5, 1), (5, 2), (5, 4), (5, 3)], KINDS), []),
    'pk-composition-of-6-7-and-8': ('Parts of 6, 7 and 8', C(bug_card(7, 4), bug_card(8, 5), bug_card(6, 3)), bugs, []),
    'pk-composition-to-10': ('Find the other part', C(part_card(7, 4), part_card(6, 4), part_card(9, 5)), parts_of([(6, 5), (6, 3), (7, 5), (7, 6), (7, 3), (9, 6), (9, 7), (9, 8), (10, 6), (10, 5), (10, 8), (10, 7)], ['cookie', 'date', 'strawberry', 'apple', 'plum', 'button']), []),
    'pk-conceptual-subitising-to-5': ('See 2 groups', C(two_dots_card(2, 2), two_dots_card(3, 1)), dot_groups([(1, 2), (2, 1), (1, 3), (2, 3), (3, 2), (4, 1), (1, 1)]), []),
    'pk-conceptual-subitising': ('See 2 groups', C(two_dots_card(4, 2), two_dots_card(3, 3)), dot_groups([(4, 3), (3, 4), (5, 2), (2, 5), (4, 4), (5, 3), (3, 5), (2, 6), (5, 1), (2, 4)]), []),
    'pk-conceptual-subitising-to-10': ('See 2 groups', C(two_dots_card(5, 3), two_dots_card(4, 4)), dot_groups([(4, 2), (5, 2), (5, 4), (5, 5), (6, 3), (6, 4), (4, 6), (4, 3), (5, 1), (6, 1)]), []),
    'pk-bonds-to-10-2-parts': ('Bonds to 10', C(to_ten_card(8), to_ten_card(2)), bonds2, []),
    'pk-bonds-to-10-3-parts': ('3 parts make 10', C(to_ten_card(5, 3), to_ten_card(4, 3), to_ten_card(6, 1)), bonds3, []),
    'pk-make-arrangements-of-10': ('Is it still 10?', C(in_all_card(3, 7), in_all_card(2, 8), in_all_card(1, 9)), ten_ways, []),
    # doubles
    'pk-double-to-8-find-a-double': ('Double or not double?', C(domino_card(3, 3)), find_double([1, 2, 4], [(1, 3), (3, 2), (2, 1), (4, 3), (3, 4), (2, 4), (1, 2)]), []),
    'pk-doubles-to-10-find-a-double': ('Double or not double?', C(domino_card(2, 2)), find_double([1, 3, 5], [(3, 4), (2, 3), (4, 5), (5, 3), (1, 3), (4, 2), (5, 4)]), []),
    'pk-double-to-8-make-a-double': ('Make a double', C(double_card(3, True)), make_double([1, 2, 3, 4]), []),
    'pk-doubles-to-10-make-a-double': ('Make a double', C(double_card(4, True)), make_double([1, 2, 4, 5]), []),
    'pk-play-with-and-build-doubles': ('Doubles', C(double_card(4)), play_double, []),
    # odd and even, sharing, grouping
    'pk-make-pairs-odd-and-even': ('Make pairs. Odd or even?', C(pairs_card(6)), make_pairs, []),
    'pk-explore-even-and-odd': ('Odd or even?', C(pairs_card(5)), odd_even, []),
    'pk-even-and-odd-sharing': ('2 groups. Odd or even?', C(share_card(4)), share_odd, []),
    'pk-explore-sharing': ('Is it fair?', C(simple(fair([2, 2], 'pear'), 'The same for each one: / it is fair.', ('Look at the two plates.', 'pkPlates', [[2, 2], 'pear', 0, 'teddy']), ('Count each plate.', 'pkPlates', [[2, 2], 'pear', 0, 'teddy'], '2 and 2'), ('The same. It is fair.', 'pkPlates', [[2, 2], 'pear', 0, 'teddy'], '{yes}'))), is_fair, []),
    'pk-sharing': ('Share: how many each?', C(simple(each(3, 2, 'pear'), 'One for you, one for me. / How many each?', ('Share 6 pears.', 'pkMany', ['pear', 6, 'p']), ('One for you, one for me.', 'pkPlates', [[2, 2], 'pear', 2, 'teddy']), ('3 for each teddy.', 'pkPlates', [[3, 3], 'pear', 0, 'teddy'], '{3}'))), sharing, []),
    'pk-explore-grouping': ('Equal groups', C(simple(P('How many groups?', 4, 'pkFields', [[2, 2, 2, 2], 'sheep']), 'Count the groups. / Not the animals.', ('2 sheep in each field.', 'pkFields', [[2, 2, 2, 2], 'sheep']), ('Count the fields.', 'pkFields', [[2, 2, 2, 2], 'sheep'], '1, 2, 3, 4'), ('4 groups of 2.', 'pkFields', [[2, 2, 2, 2], 'sheep'], '{4}'))), grouping('fields'), []),
    'pk-grouping': ('How many groups?', C(simple(P('How many groups of 3?', 2, 'pkCookies', [[3, 3]]), 'Make equal groups. / Count the groups.', ('Put 3 raisins on each cookie.', 'pkCookies', [[3, 3]]), ('Count the cookies.', 'pkCookies', [[3, 3]], '1, 2'), ('2 groups of 3.', 'pkCookies', [[3, 3]], '{2}'))), grouping('cookies'), []),
    # comparing
    'pk-compare-amounts': ('Which has more?', C(which_card(4, 3), which_card(2, 4), which_card(5, 3)), compare(1, 6), []),
    'pk-compare-numbers-to-10': ('Which has more?', C(which_card(6, 4, True)), compare(5, 10), []),
    'pk-compare-size': ('Big and small', C(simple(P('Which teddy is big?', 'x', 'pkSizes', [[['teddy', 170], ['teddy', 76]]]), 'Big takes more space. / Small takes less.', ('Look at the two teddies.', 'pkSizes', [[['teddy', 170], ['teddy', 76]]]), ('This teddy is big.', 'pkSizes', [[['teddy', 170], ['teddy', 76]], 0], '{big}'), ('This teddy is small.', 'pkSizes', [[['teddy', 170], ['teddy', 76]], 1], '{small}'))), sizes, []),
    'pk-compare-height': ('Taller and shorter', C(towers_card('taller')), heights('compare'), []),
    'pk-explore-height': ('Tall and short', C(towers_card('tall')), heights('explore'), []),
    'pk-compare-length': ('Longer and shorter', C(simple(P('Which ribbon is longer?', 'purple', 'pkRibbons', [[[7, 'purple'], [4, 'green']], 'ribbon']), 'Line up the ends. / Which is longer?', ('Line up one end.', 'pkRibbons', [[[7, 'purple'], [4, 'green']], 'ribbon']), ('Look at the other end.', 'pkRibbons', [[[7, 'purple'], [4, 'green']], 'ribbon']), ('Purple goes on. It is longer.', 'pkRibbons', [[[7, 'purple'], [4, 'green']], 'ribbon'], '{purple}'))), lengths('compare'), []),
    'pk-explore-length': ('Long and short', C(simple(P('Which is long?', 'scarf', 'pkFlat', [['long scarf', 'short clip']]), 'Look from end to end. / Long or short?', ('Look from end to end.', 'pkFlat', [['long scarf', 'short scarf']]), ('This scarf is long.', 'pkFlat', [['long scarf']], '{long}'), ('This scarf is short.', 'pkFlat', [['short scarf']], '{short}'))), lengths('explore'), []),
    'pk-compare-mass': ('Heavier and lighter', C(mass_card()), mass, []),
    'pk-compare-mass-spring': ('Heavier and lighter', C(mass_card()), mass, []),
    'pk-find-a-balance': ('Count the cubes', C(simple(balance('apple', 3, 'purple'), 'The scale is level. / Count the cubes.', ('Look at the scale.', 'pkBalance', ['apple', [3, 'purple'], '=']), ('It is level: the same mass.', 'pkBalance', ['apple', [3, 'purple'], '=']), ('The apple is 3 cubes.', 'pkBalance', ['apple', [3, 'purple'], '='], '{3}'))), balances, []),
    'pk-compare-capacity': ('Which holds more?', C(simple(P('Which holds more?', 'pot', 'pkStand', [['full pot', 'full bottle']]), 'Big holds more. / Small holds less.', ('Look at the two.', 'pkStand', [['empty jug', 'empty glass']]), ('Fill them with water.', 'pkStand', [['full jug', 'full glass']]), ('The pitcher holds more.', 'pkStand', [['full jug', 'full glass']], '{pitcher}'))), capacity, []),
    'pk-compare-capacity-spring': ('How many cups fill it?', C(simple(cups('bottle', 2), 'Fill it with cups. / Count the cups.', ('Look at the glass.', 'pkScene', ['empty glass']), ('Fill it. Count the cups.', 'pkCups', ['glass', 2], '1, 2'), ('It holds 2 cups.', 'pkCups', ['glass', 2], '{2}'))), holds, []),
    'pk-explore-capacity': ('How many fill it?', C(simple(P('How many plums fill it?', 4, 'pkJug', ['plum', 4]), 'Fill it to the top. / Count them.', ('This pitcher is empty.', 'pkJug', ['plum', 0, 2]), ('Fill it. Count.', 'pkJug', ['plum', 4], '1, 2, 3, 4'), ('It holds 4 plums.', 'pkJug', ['plum', 4], '{4}'))), fill, []),
    'pk-patterns-and-relationships': ('Match the long rod', C(simple(rods(4, 1), 'The same length. / Count the small rods.', ('Look at the long rod.', 'pkRods', [4, 1, 'purple', 'white']), ('Small rods match it.', 'pkRods', [4, 1, 'purple', 'white'], '1, 2, 3, 4'), ('4 small rods are the same.', 'pkRods', [4, 1, 'purple', 'white'], '{4}'))), rod4, []),
    # patterns
    'pk-copy-and-continue-simple-patterns': ('What comes next?', C(pattern_card(['cow', 'sheep'], 3, 'cow, sheep')), patterns([('AB', 4), [('AB', 5), ('AB', 6)], ('AB', 5), [('AB', 6), ('AB', 7)]], [('blue', 'yellow')]), []),
    'pk-create-simple-patterns': ('What comes next?', C(pattern_card(['cow', 'sheep'], 3, 'cow, sheep')), patterns([('AB', 4), ('AB', 5), ('AB', 6), ('AB', 7)], [('red', 'yellow'), ('yellow', 'red')]), []),
    'pk-copy-and-continue-patterns': ('What comes next?', C(pattern_card(['cow', 'sheep', 'sheep'], 4, 'cow, sheep, sheep')), patterns([('ABB', 6), [('ABC', 6), ('ABC', 7)], [('ABB', 7), ('AAB', 7)], [('AABB', 8), ('ABC', 8)]], [('red', 'blue', 'blue')]), []),
    'pk-identify-more-complex-patterns': ('What comes next?', C(pattern_card(['cow', 'cow', 'sheep'], 4, 'cow, cow, sheep')), patterns([('AAB', 6), [('ABB', 7), ('ABB', 6)], [('ABC', 6), ('ABC', 8)], [('AABB', 8), ('ABCD', 8), ('ABBA', 8)]]), []),
    'pk-patterns-in-the-environment': ('What comes next?', C(pattern_card(['cow', 'sheep'], 3, 'cow, sheep')), patterns([('AB', 4), ('AB', 5), [('ABC', 6), ('ABC', 7)], [('AB', 6), ('AAB', 6)]]), []),
    'pk-explore-own-pattern-rules': ('Find the rule', C(pattern_card(['cow', 'cow', 'sheep'], 4, 'cow, cow, sheep')), patterns([('AB', 4), [('AAB', 6), ('AAB', 7)], [('ABC', 6), ('ABC', 7)], ('AB', 7)], [('stone', 'shell', 'shell')]), []),
    'pk-create-own-pattern-rules': ('Find the rule', C(pattern_card(['cow', 'sheep', 'sheep'], 4, 'cow, sheep, sheep')), patterns([('AB', 5), [('AAB', 6), ('AAB', 7)], [('ABC', 6), ('ABC', 8)], [('ABB', 6), ('ABB', 7)]], [('red', 'red', 'blue')]), []),
    'pk-identify-units-of-repeating-patterns': ('Find the part that repeats', C(simple(repeat(['cow', 'sheep', 'sheep']), 'Find the repeat. / Count its parts.', ('Say the pattern.', 'pkPat', [['cow', 'sheep', 'sheep'] * 2]), ('Cow again: it starts again.', 'pkPat', [['cow', 'sheep', 'sheep', '?']]), ('The repeat: cow, sheep, sheep.', 'pkPat', [['cow', 'sheep', 'sheep']], '{3}'))), units, []),
    'pk-explore-simple-patterns': ('What pattern is it?', C(simple(P('What pattern is it?', 'striped', 'pkCloth', ['striped', 'black', 'yellow']), 'Lines: striped. / Spots: spotted.', ('This has lines. It is striped.', 'pkCloth', ['striped', 'black', 'yellow'], '{striped}'), ('This has spots. It is spotted.', 'pkCloth', ['spotted', 'black', 'yellow'], '{spotted}'), ('This has squares. It is a check.', 'pkCloth', ['check', 'black', 'yellow'], '{check}'))), cloth, []),
    # sorting and matching
    'pk-create-sorting-rules': ('Which does not belong?', C(simple(P('Which does not belong?', 'spoon', 'pkCards', [['cow', 'sheep', 'spoon', 'dog']]), 'Find what is the same. / Find the different one.', ('Look at all four.', 'pkCards', [['cow', 'sheep', 'spoon', 'dog']]), ('Three are animals.', 'pkCards', [['cow', 'sheep', 'dog']]), ('The spoon is not an animal.', 'pkCards', [['spoon']], '{spoon}'))), rules, []),
    'pk-sort-objects-to-a-type': ('Same kind, or not?', C(simple(P('Which is not an animal?', 'spoon', 'pkCards', [['cow', 'sheep', 'spoon', 'dog']]), 'Find the same kind. / Find the other one.', ('Look at all four.', 'pkCards', [['cow', 'sheep', 'spoon', 'dog']]), ('These are animals.', 'pkCards', [['cow', 'sheep', 'dog']]), ('This is not an animal.', 'pkCards', [['spoon']], '{spoon}'))), types, []),
    'pk-explore-sorting-techniques': ('How are they sorted?', C(simple(P('How are they sorted?', 'color', 'pkHoops', [[], []]), 'What is the same / in each hoop?', ('Look at the two hoops.', 'pkHoops', [[['circle', 'pink', 'big'], ['square', 'pink', 'small'], ['triangle', 'pink', 'big']], [['square', 'blue', 'big'], ['circle', 'blue', 'small'], ['circle', 'blue', 'big']]]), ('All pink here. All blue there.', 'pkHoops', [[['circle', 'pink', 'big'], ['square', 'pink', 'small'], ['triangle', 'pink', 'big']], [['square', 'blue', 'big'], ['circle', 'blue', 'small'], ['circle', 'blue', 'big']]]), ('They are sorted by color.', 'pkHoops', [[['circle', 'pink', 'big'], ['square', 'pink', 'small'], ['triangle', 'pink', 'big']], [['square', 'blue', 'big'], ['circle', 'blue', 'small'], ['circle', 'blue', 'big']]], '{color}'))), sorted_by, []),
    'pk-identify-a-set': ('Is it a set?', C(simple(P('Is it a lunch set?', 'no', 'pkBox', [['sandwich', 'teddy', 'juice'], 'purple']), 'Things that go together / make a set.', ('This is a lunch set.', 'pkBox', [['sandwich', 'plum', 'juice'], 'purple']), ('Look at this box.', 'pkBox', [['sandwich', 'teddy', 'juice'], 'purple']), ('We do not eat a teddy.', 'pkBox', [['sandwich', 'teddy', 'juice'], 'purple'], 'a set? {no}'))), lunch, []),
    'pk-match-objects': ('Find the same one', C(simple(match('cow', ['bird', 'key']), 'Look at the first one. / Find the same one.', ('Look at the cow.', 'pkCards', [['cow']]), ('Look at each one.', 'pkMatch', ['cow', ['bird', 'cow', 'key']]), ('The cow matches the cow.', 'pkCards', [['cow', 'cow']], '{cow}'))), matching(False), []),
    'pk-match-pictures-and-objects': ('Match the picture', C(simple(match('teddy', ['key', 'cow'], 1), 'Look at the shape. / Find the match.', ('Look at the shadow.', 'pkMatch', ['teddy', [], 'dark']), ('Which one has this shape?', 'pkMatch', ['teddy', ['key', 'teddy', 'cow'], 'dark']), ('The teddy matches.', 'pkMatch', ['teddy', ['teddy'], 'dark'], '{teddy}'))), matching(True), []),
    # shapes
    'pk-identify-and-name-circles-and-triangles': ('Circle or triangle?', C(shape_card('triangle', 'pink', 'Count the sides.', '1, 2, 3'), shape_card('circle', 'pink', 'It is round. No corners.', 'round')), circle_triangle(False), []),
    'pk-compare-circles-and-triangles': ('Circles and triangles', C(shape_card('triangle', 'pink', 'Count the corners.', '1, 2, 3')), circle_triangle(True), []),
    'pk-identify-and-name-shapes-with-4-sides': ('Shapes with 4 sides', C(shape_card('square', 'pink', 'Count the sides.', '1, 2, 3, 4')), four_sides, []),
    'pk-rotate-shapes': ('Turn it. What is it?', C(simple(shape('triangle', 'pink', 90), 'Turn it. / It is the same shape.', ('This is a triangle.', 'pkShape', ['triangle', 'pink', 0]), ('Turn it.', 'pkShape', ['triangle', 'pink', 90]), ('Still 3 sides. Still a triangle.', 'pkShape', ['triangle', 'pink', 90], '{triangle}'))), turned, []),
    'pk-manipulate-shapes': ('Which shape fits?', C(simple(P('Which shape fits the hole?', 'triangle', 'pkHole', ['triangle', 180, []]), 'Look at the hole. / Turn the shape to fit.', ('Look at the hole. 3 sides.', 'pkHole', ['triangle', 180, [['triangle', 'pink', 0]]]), ('Turn the triangle.', 'pkHole', ['triangle', 180, [['triangle', 'pink', 180]]]), ('Now it fits.', 'pkShape', ['triangle', 'pink', 180], '{triangle}'))), fits, []),
    'pk-select-shapes-for-a-purpose': ('Pick the right shape', C(simple(P('Which shape for a wheel?', 'circle', 'pkShapes', [[['circle', 'pink', 120, 0], ['square', 'pink', 120, 0]]]), 'Think: what do we need? / Pick the shape.', ('A wheel must roll.', 'pkMany', ['wheel', 1, 'r']), ('A square cannot roll.', 'pkShapes', [[['circle', 'pink', 120, 0], ['square', 'pink', 120, 0]]]), ('A circle can roll.', 'pkShape', ['circle', 'pink', 0], '{circle}'))), purpose, []),
    'pk-shapes-in-the-environment': ('What shape is it?', C(simple(P('What shape is it?', 'circle', 'pkMany', ['clock', 1, 'r']), 'Round: a circle. / 3 sides: a triangle.', ('Look at the clock.', 'pkMany', ['clock', 1, 'r']), ('It is round.', 'pkMany', ['clock', 1, 'r'], 'round'), ('The clock is a circle.', 'pkShape', ['circle', 'pink', 0], '{circle}'))), shapes_here, []),
    'pk-combine-shapes-with-4-sides': ('Join 2 shapes', C(simple(join('s2', 'pink'), 'Join them. / Look at the new shape.', ('Here are 2 squares.', 'pkShapes', [[['square', 'pink', 110, 0], ['square', 'pink', 110, 0]]]), ('Join them.', 'pkJoin', ['s2', 'pink']), ('2 long sides, 2 short sides.', 'pkShape', ['rectangle', 'pink', 0], '{rectangle}'))), joins, []),
    'pk-compose-shapes': ('How many shapes make it?', C(simple(blocks('t3'), 'Touch each piece. / Count the pieces.', ('Look at the big triangle.', 'pkBlocks', ['t3']), ('Count each piece.', 'pkBlocks', ['t3'], '1, 2, 3'), ('3 shapes make it.', 'pkBlocks', ['t3'], '{3}'))), composed, []),
    'pk-decompose-shapes': ('Cut a shape', C(simple(cut('sd', 'purple'), 'Cut on the line. / Look at the pieces.', ('Here is a square.', 'pkShape', ['square', 'purple', 0]), ('Cut it on the line.', 'pkCut', ['sd', 'purple']), ('Each piece has 3 sides.', 'pkCut', ['sd', 'purple'], '{triangles}'))), cuts, []),
    'pk-copy-2-d-shape-pictures': ('Shapes in a picture', C(simple(in_picture('car', 'circle', 2), 'Look for one shape. / Count them.', ('Look at the car.', 'pkScene', ['pic car']), ('Find the circles. Count.', 'pkScene', ['pic car'], '1, 2'), ('2 circles.', 'pkScene', ['pic car'], '{2}'))), pictures, []),
    'pk-recognise-and-name-3-d-shapes': ('Name the 3-D shape', C(simple(solid('sphere', 'blue'), 'Round all over: / it is a sphere.', ('Look at the shape.', 'pkScene', ['sphere:blue']), ('It is round all over. It rolls.', 'pkScene', ['sphere:blue'], 'It rolls.'), ('It is a sphere.', 'pkScene', ['sphere:blue'], '{sphere}'))), solids, []),
    'pk-3-d-shapes-in-the-environment': ('3-D shapes around us', C(simple(P('What 3-D shape is it?', 'sphere', 'pkScene', ['3 ball']), 'Look at the thing. / Say its shape.', ('Look at the ball.', 'pkScene', ['3 ball']), ('It is round all over.', 'pkScene', ['sphere:blue']), ('The ball is a sphere.', 'pkScene', ['3 ball'], '{sphere}'))), solid_things, []),
    'pk-use-3-d-shapes-for-tasks': ('Roll or stack?', C(simple(P('Does it roll or stack?', 'stack', 'pkScene', ['3 gift']), 'A curve rolls. / Flat faces stack.', ('A curved surface rolls.', 'pkScene', ['sphere:green'], '{roll}'), ('Flat faces stack.', 'pkScene', ['cube:green'], '{stack}'), ('This box has flat faces.', 'pkScene', ['3 gift'], '{stack}'))), rolls, []),
    'pk-find-2-d-shapes-within-3-d-shapes': ('Find the flat face', C(print_card('cone:purple', 'circle', 'A cone has a flat face.')), prints(True), []),
    'pk-find-2-d-shapes-within-3-d-shapes-summer': ('What shape is the print?', C(print_card('3 box', 'rectangle', 'The box has flat faces.')), prints(False), []),
    # where, and when
    'pk-describe-position': ('Where is it?', C(simple(P('Where is the ball?', 'in', 'pkScene', ['ball in box']), 'Look at the ball. / Say where it is.', ('Find the ball.', 'pkScene', ['ball in box']), ('Look at the box.', 'pkScene', ['ball in box']), ('The ball is in the box.', 'pkScene', ['ball in box'], '{in}'))), where, []),
    'pk-describe-positions': ('Above, under, between', C(shelf_card('cow', 'hen', 'sheep')), spots(['apple', 'banana', 'pear', 'hat', 'plum', 'ball', 'duck', 'car']), []),
    'pk-explain-shape-arrangements': ('Above, below, between', C(shelf_card('square/pink', 'star/pink', 'circle/pink')), spots(FORMS, lambda x: x.split('/')[0]), []),
    'pk-visualise-from-different-positions': ('In front or behind?', C(simple(log('sheep', 'behind'), 'You see all of it: in front. / The log hides it: behind.', ('The sheep is in front.', 'pkLog', ['sheep', 'front'], '{in front}'), ('Now the log hides some of it.', 'pkLog', ['sheep', 'behind']), ('The sheep is behind.', 'pkLog', ['sheep', 'behind'], '{behind}'))), logs, []),
    'pk-my-day-and-night': ('Day or night?', C(simple(P('Day or night?', 'day', 'pkScene', ['sun']), 'The sun is out: day. / It is dark: night.', ('The sun is out. It is day.', 'pkScene', ['sun'], '{day}'), ('It is dark. It is night.', 'pkScene', ['moon'], '{night}'), ('A bedtime story: night.', 'pkScene', ['do book'], '{night}'))), day_night, []),
    'pk-order-and-sequence-time': ('What day comes next?', C(week_card(1, 1, 'What comes after Monday?', 'Say the days. / Say the next one.', after)), days(after, before, [0, 3, 4, 5], [1, 2, 4, 5, 6]), []),
    'pk-talk-about-time': ('Yesterday and tomorrow', C(week_card(3, 1, 'Tomorrow is the next day.', 'Yesterday: the day before. / Tomorrow: the day after.', tomorrow)), days(yesterday, tomorrow, [1, 2, 4, 5, 6], [0, 1, 2, 4, 5]), []),
}

MAP = 'drawing and reading a map, no quick answer'
SKIP = {
    'pk-create-own-maps-and-plans-from-story-situations': MAP,
    'pk-create-own-maps-from-familiar-places': MAP,
    'pk-explore-mapping': MAP,
    'pk-represent-maps-with-models': 'making a model of a map, no quick answer',
    'pk-give-instructions-to-build': 'building with a partner, no quick answer',
    'pk-replicate-and-build-scenes-and-constructions': 'building and copying a scene, no quick answer',
}
