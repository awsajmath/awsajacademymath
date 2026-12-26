"""Number Fluency: today's skill first (Tim, 27 Dec: "Grade 1 adding first").
In a lesson that has it, a fluency round starts with 4 problems on the lesson's own skill, with no timer. Then the ladder.

  writes  lessons/player/fluency/today-G1.json   {lesson: {name, card: [way, example, ...], sets: [[[problem, answer] x 4], ...]}}
  read by lessons/player/numfluency.js (the class's grade picks the file; TODAY_G lists the grades that have one)

A set is 4 problems in teaching order (an easy one first); a round plays one whole set. Every answer is worked out here from
the numbers. No set holds a problem of the lesson's exit ticket (EXIT below, also read from the lesson and checked).
card: a way of nfcards.js (W) and its examples, for the strategy card before the round.

Run from the repo root:  python3 lessons/_kit/build_nf_today.py            (then lessons/_kit/handoff/team/tests/nf_today_test.js)
"""
import html
import json
import os
import random
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
N_SETS = 12
R = random.Random()


def add(a, b): return [f'{a} + {b}', str(a + b)]
def sub(a, b): return [f'{a} − {b}', str(a - b)]
def one(*L): return R.choice(L)
def rng(a, b): return R.randint(a, b)


def bond(a, w, side=0):
    return [[f'{a} + □ = {w}', f'□ + {a} = {w}', f'{w} = {a} + □'][side], str(w - a)]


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
G1 = {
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


def exit_facts(slug):
    """the sums an exit ticket shows ("1 3" is 13 in boxes): {'13 − 5'}"""
    t = open(os.path.join(ROOT, 'lessons', slug, 'index.html'), encoding='utf-8').read()
    m = re.search(r'<section data-sec="Exit.*?</section>', t, re.S)
    b = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<style.*?</style>', '', m[0], flags=re.S))).split('Answer:')[0]
    b = re.sub(r'(?<=\d)\s+(?=\d)', '', re.sub(r'\s+', ' ', b))
    return set(re.findall(r'\d+ [+−] \d+(?: [+−] \d+)*', b))


def turn(t):
    m = re.fullmatch(r'(\d+) \+ (\d+)', t)
    return f'{m[2]} + {m[1]}' if m else t


def filled(f):
    return f[0].replace('□', f[1]) if '□' in f[0] else f[0]


def build(spec):
    out = {}
    for slug, (name, card, make, exits) in spec.items():
        R.seed(slug)
        no = set(exits) | {turn(x) for x in exits}
        shown = exit_facts(slug)
        sets, seen = [], set()
        for _ in range(5000):
            s = make()
            k = tuple(f[0] for f in s)
            eqs = {e for f in s for e in re.findall(r'\d+ [+−] \d+(?: [+−] \d+)*', filled(f))}
            if k in seen or len(set(k)) < 4 or no & set(k) or (eqs | {turn(e) for e in eqs}) & shown:
                continue
            seen.add(k)
            sets.append(s)
            if len(sets) == N_SETS:
                break
        assert len(sets) == N_SETS, (slug, len(sets))
        out[slug] = {'name': name, 'card': card, 'sets': sets}
    return out


if __name__ == '__main__':
    d = build(G1)
    p = os.path.join(ROOT, 'lessons', 'player', 'fluency', 'today-G1.json')
    with open(p, 'w', encoding='utf-8') as f:
        f.write('{\n' + ',\n'.join(json.dumps(k) + ': ' + json.dumps(v, ensure_ascii=False, separators=(',', ':')) for k, v in d.items()) + '\n}\n')
    print(len(d), 'lessons,', sum(len(v['sets']) for v in d.values()) * 4, 'problems,', os.path.getsize(p), 'bytes')
