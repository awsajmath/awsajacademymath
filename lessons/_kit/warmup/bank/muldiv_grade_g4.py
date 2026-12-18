"""Multiplication and Division bank, Grade 4 lessons (warmups-all, Phase 2, per-grade module). The contract is in
bank/__init__.py: this module owns every G4 lesson of the muldiv bank (SKILLS, skill_of, make, solve).

The skills follow the G4 lessons' own questions (lessons/g4-*/sheet.html: WRM Year 5 Autumn Block 3, Spring Block 1 and
Summer Block 4, and the custom CCSS lessons 36 to 40): multiples, factors, common factors and multiples, primes, square
and cube numbers, multiplying and dividing by 10, 100, 1,000 and their multiples, counting through zero, the written
methods (4-digit × 1-digit, the area model, 2-, 3- and 4-digit × 2-digit, short division, 4-digit ÷ 1-digit, with
remainders), efficient division, quick ways to multiply, word problems (choose × or ÷, what the remainder means),
multiplicative comparison (times as many, how many times as many), growing shape patterns and features of a pattern.

Core uses the lesson's own numbers and a picture only where the lesson's question has one. Support uses smaller numbers,
fewer words and a picture that shows the numbers (column method on squared paper, a bus stop, a place value chart with
hops, a two-step flow, an area model with its parts, arrays, layers of cubes, a number line through zero, bar models),
and 2 options rather than 3 where it fits. Drawings: muldiv_grade_g4_pics.py (our own SVG).

The Support level of "Divide with remainders" follows the lesson's own first question (ring groups, 27 ÷ 4 = 6 r 3) with
our own counters picture, drawn small enough for the one-page homework. This module does not call the base muldiv bank:
the lessons it already made (×/÷ 10, 100, 1,000, 2-digit × 2-digit, remainders) gave G2 and G3 numbers there.

solve() works every answer out again from item['calc'] (and, where there is a picture, from what the picture shows),
never from the generator's own result.
"""
import math
import re

import tiny_names as TN

from .. import items as I
from . import muldiv_grade_g4_pics as P

MINUS = '−'
NBSP = ' '
NAMES = ['Mariam', 'Ahmed', 'Fatima', 'Khalid', 'Noor', 'Hamad', 'Aisha', 'Omar', 'Salma', 'Yousef', 'Huda', 'Ali']

SKILLS = {
    'g4mult': 'multiples: count in steps, circle the multiple, the nth multiple, is it a multiple?',
    'g4fact': 'factors: the missing factor in a pair, circle the factor, how many factors',
    'g4comfact': 'common factors and the greatest common factor of two numbers',
    'g4commult': 'common multiples and the first common multiple of two numbers',
    'g4prime': 'prime numbers: circle the prime, is it prime?',
    'g4square': 'square numbers: 7², circle the square number',
    'g4cube': 'cube numbers: 5³, circle the cube number, layers of cubes',
    'g4x10': 'multiply by 10, 100 and 1,000 (digits move left)',
    'g4d10': 'divide by 10, 100 and 1,000 (digits move right)',
    'g4xm10': 'multiply and divide by multiples of 10, 100 and 1,000 in two steps (7 × 500, 4,200 ÷ 70)',
    'g4negcount': 'count forwards and backwards in steps through zero',
    'g4mul41': 'multiply up to a 4-digit number by a 1-digit number; estimate',
    'g4area': '2-digit × 2-digit with an area model',
    'g4mul22': '2-digit × 2-digit by the column method',
    'g4mul32': '3-digit × 2-digit; the best estimate',
    'g4mul42': '4-digit × 2-digit; × a multiple of 10',
    'g4shortdiv': 'short division: 2- or 3-digit ÷ 1-digit',
    'g4div41': 'short division: 4-digit ÷ 1-digit',
    'g4divrem': '4-digit ÷ 1-digit with a remainder; a remainder that is not possible',
    'g4effdiv': 'efficient division: split the divisor (÷ 6 is ÷ 2 then ÷ 3), use a known fact',
    'g4quickmul': 'quick ways to multiply: × 99 is × 100 then subtract; one more group',
    'g4muldivword': 'word problems: choose × or ÷',
    'g4interp': 'divide and say what the remainder means (round up or drop it)',
    'g4timesas': 'multiplicative comparison: times as many',
    'g4howmany': 'multiplicative comparison: how many times as many? (unknown multiplier)',
    'g4grow': 'extend a growing shape pattern',
    'g4emerg': 'features of a pattern: odd or even, which numbers are in it',
}

TITLES = {
    'Multiples': 'g4mult',
    'Factors': 'g4fact',
    'Common factors': 'g4comfact',
    'Common multiples': 'g4commult',
    'Prime numbers': 'g4prime',
    'Square numbers': 'g4square',
    'Cube numbers': 'g4cube',
    'Multiply by 10, 100 and 1,000': 'g4x10',
    'Divide by 10, 100 and 1,000': 'g4d10',
    'Multiples of 10, 100 and 1,000': 'g4xm10',
    'Count through zero in multiples': 'g4negcount',
    'Multiply up to a 4-digit number by a 1-digit number': 'g4mul41',
    'Multiply a 2-digit number by a 2-digit number (area model)': 'g4area',
    'Multiply a 2-digit number by a 2-digit number': 'g4mul22',
    'Multiply a 3-digit number by a 2-digit number': 'g4mul32',
    'Multiply a 4-digit number by a 2-digit number': 'g4mul42',
    'Short division': 'g4shortdiv',
    'Divide a 4-digit number by a 1-digit number': 'g4div41',
    'Divide with remainders': 'g4divrem',
    'Efficient division': 'g4effdiv',
    'Solve problems with multiplication': 'g4quickmul',
    'Solve problems with multiplication and division': 'g4muldivword',
    'Multi-step word problems: divide and interpret the remainder': 'g4interp',
    'Multiplicative comparison: times as many': 'g4timesas',
    'Multiplicative comparison word problems: how many times as many? (unknown multiplier)': 'g4howmany',
    'Extend growing shape patterns': 'g4grow',
    'Find emergent features (e.g., units digit cycle)': 'g4emerg',
}


def skill_of(title, grade):
    if title in TITLES: return TITLES[title]
    t = title.lower()
    for k, v in TITLES.items():
        if k.lower() in t: return v
    raise NotImplementedError(title)


def make(skill, grade, level, rng, title=''):
    if skill not in GEN: raise NotImplementedError(skill)
    return GEN[skill](grade, level, rng)


# ================================================================ helpers
def S(text, change=''):
    return {'text': text, 'change': str(change)}


def f(v): return P.fnum(v)


def val(v):
    """an answer box value: commas from 1,000, a plain hyphen for a minus sign (the box format)."""
    return ('-' if v < 0 else '') + (f'{abs(v):,}' if abs(v) >= 1000 else str(abs(v)))


def dg(v, unit=None):
    a = {'type': 'digits', 'value': val(v)}
    if unit: a['unit'] = unit
    return a


def ns(t): return t.replace(' ', NBSP)


def spoken(p):
    out = p
    for a, b in (('²', ' squared'), ('³', ' cubed'), (' × ', ' times '), (' ÷ ', ' divided by '), (f' {MINUS} ', ' minus '),
                 (' + ', ' plus '), (' = ?', ' equals what?'), (' =', ' equals'), (MINUS, 'negative '), (NBSP, ' ')):
        out = out.replace(a, b)
    return out


def mk(skill, grade, level, prompt, answer, pic='', calc=None, mistakes='', say='', stuck='', ell='', tier2='', steps=(), read=None):
    it = I.item(skill, grade, level, prompt, answer, pic, bool(pic), read or spoken(prompt), mistakes, say, stuck, calc or {})
    it['teacher']['ell'] = ell or 'Read the question slowly and point to each number. Accept pointing or one word.'
    it['teacher']['tier2'] = tier2 or 'Use the Support paper. Build it with counters or base 10 blocks first.'
    it['steps'] = [s if isinstance(s, dict) else S(*s) for s in steps]
    if pic: it['min_h_mm'] = P.min_h_mm(pic)
    elif answer.get('type') == 'circle' and any(str(o).lstrip().startswith('<svg') for o in answer['options']):
        it['min_h_mm'] = max(P.min_h_mm(o) for o in answer['options'])
    return it


def circle_text(opts, right):
    """words or numbers to circle in place; long ones (more than 12 characters in all) are stacked."""
    if sum(len(o) for o in opts) > 12:
        return {'type': 'circle', 'options': [I.big(o, 28) for o in opts], 'right': right, 'stack': True}
    return {'type': 'circle', 'options': [I.big(o) for o in opts], 'right': right}


def choice(opts, right):
    return {'type': 'choice', 'options': list(opts), 'right': right}


def place(rng, right, wrong):
    opts = [right] + list(wrong)
    assert len(set(opts)) == len(opts), opts
    rng.shuffle(opts)
    return opts, opts.index(right)


def yes_no(rng, yes):
    """Yes / No to circle (always in that order, as on the lesson sheets)."""
    return ['Yes', 'No'], (0 if yes else 1)


def ordinal(n):
    return f'{n}{"th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")}'


def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]


def is_prime(n): return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))


def plain(h): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', str(h or ''))).strip()


def opt_texts(it):
    return [plain(o) for o in it['answer']['options']]


# ================================================================ multiples, factors, primes
def g_mult(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        if v < .6:
            m = rng.randint(3, 6); k0 = rng.randint(1, 3)
            shown = [m * (k0 + i) for i in range(3)]
            return mk('g4mult', grade, level, f'Count in {m}s. What comes next?', dg(m * (k0 + 3)),
                      P.track([str(x) for x in shown] + ['']), dict(g4='seq', shown=shown),
                      read=f'Count in {m}s: {", ".join(map(str, shown))}. What comes next?',
                      mistakes=f'{shown[-1] + 1}: counted on 1, not {m}.', say=f'Add {m} each time.',
                      stuck=f'Count in {m}s on a hundred square and color each multiple of {m}.',
                      steps=[(f'Each step adds {m}.', f'{shown[0]} + {m} = {shown[1]}'), (f'Add {m} to {shown[-1]}.', f'{shown[-1]} + {m} = {shown[-1] + m}'),
                             (f'The next multiple of {m} is {shown[-1] + m}.', shown[-1] + m)])
        m = rng.choice([2, 5, 10])
        right = m * rng.randint(2, 9 if m < 10 else 6)
        wrong = right + (rng.choice([1, 3]) if m == 2 else rng.choice([2, 3, 4]) if m == 5 else rng.choice([2, 5]))
        opts, ri = place(rng, str(right), [str(wrong)])
        return mk('g4mult', grade, level, f'Circle the multiple of {m}.', circle_text(opts, ri), P.track([str(m * i) for i in range(1, 4)] + ['', '']),
                  dict(g4='mcircle', m=m, opts=opts),
                  mistakes=f'{wrong}: not in the {m}s count.', say=f'Multiples of {m} are in the {m}s count.',
                  stuck=f'Count in {m}s out loud and stop at each number.',
                  steps=[(f'Count in {m}s.', ', '.join(str(m * i) for i in range(1, 6)) + ' …'), (f'{right} = {right // m} × {m}.', right), (f'Circle {right}.', right)])
    m = rng.choice([3, 4, 6, 7, 8, 9, 11, 12])
    if v < .3:
        right = m * rng.randint(3, 12)
        wr = set()
        while len(wr) < 2:
            w = right + rng.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 10])
            if w > 0 and w % m and w != right: wr.add(w)
        opts, ri = place(rng, str(right), [str(w) for w in sorted(wr)])
        return mk('g4mult', grade, level, f'Circle the multiple of {m}.', circle_text(opts, ri), '', dict(g4='mcircle', m=m, opts=opts),
                  mistakes='Picked a number close to a multiple, not in the count.', say=f'Is it in the {m} times table? Divide by {m}: no remainder.',
                  stuck=f'Count in {m}s on a hundred square.',
                  steps=[('Divide each number by ' + str(m) + '.', ''), (f'{right} ÷ {m} = {right // m}, no remainder.', f'{right // m} × {m} = {right}'), (f'Circle {right}.', right)])
    if v < .55:
        n = rng.randint(4, 9)
        return mk('g4mult', grade, level, f'What is the {ordinal(n)} multiple of {m}?', dg(n * m), '', dict(g4='mul', a=n, b=m),
                  mistakes=f'{(n - 1) * m} or {(n + 1) * m}: counted one too few or too many.', say=f'The {ordinal(n)} multiple is {n} × {m}.',
                  stuck=f'Count in {m}s on your fingers: {n} fingers.',
                  steps=[(f'Count in {m}s.', ', '.join(str(m * i) for i in range(1, n + 1))), (f'The {ordinal(n)} multiple is {n} × {m}.', n * m)])
    if v < .8:
        yes = rng.random() < .5
        q = rng.randint(4, 12)
        x = m * q if yes else m * q + rng.randint(1, m - 1)
        opts, ri = yes_no(rng, yes)
        return mk('g4mult', grade, level, f'Is {x} a multiple of {m}?', circle_text(opts, ri), '', dict(g4='ismult', x=x, m=m, opts=opts),
                  mistakes='Guessed from the last digit.', say=f'Divide {x} by {m}. No remainder: it is a multiple.',
                  stuck=f'Count in {m}s up to {x}.',
                  steps=[(f'{x} ÷ {m}.', f'{x // m} r {x % m}' if x % m else f'{x // m}, no remainder'), (('Yes: ' if yes else 'No: ') + f'{x} is {"" if yes else "not "}a multiple of {m}.', opts[ri])])
    for _ in range(200):
        mm = rng.choice([12, 15, 20, 25])
        lo = 10 * rng.randint(10, 15); hi = lo + 10 * rng.choice([1, 2])
        ins = [x for x in range(lo + 1, hi) if x % mm == 0]
        if len(ins) == 1: break
    t = ins[0]
    return mk('g4mult', grade, level, f'Which multiple of {mm} is between {lo} and {hi}?', dg(t), '', dict(g4='between', m=mm, lo=lo, hi=hi),
              mistakes=f'{t - mm} or {t + mm}: a multiple outside {lo} to {hi}.', say=f'Count in {mm}s past {lo}.',
              stuck=f'Count in {mm}s: {mm}, {2 * mm}, {3 * mm} … and stop between {lo} and {hi}.',
              steps=[(f'Count in {mm}s.', ', '.join(str(mm * i) for i in range(max(1, t // mm - 2), t // mm + 2))), (f'{t} is between {lo} and {hi}.', t)])


def g_fact(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        if v < .65:
            r = rng.randint(2, 4); c = rng.randint(3, 7)
            if r == c: c += 1
            n = r * c
            return mk('g4fact', grade, level, f'{r} × ? = {n}', dg(c), P.dots(r, c), dict(g4='arrayf', r=r, n=n),
                      read=f'Look at the array. {r} times what equals {n}?',
                      mistakes=f'{n - r}: subtracted. {r}: wrote the rows.', say=f'{r} rows. How many in each row?',
                      stuck='Point along one row and count.', ell='Say "row" and slide a finger along each row.',
                      steps=[('Count the rows.', r), ('Count one row.', c), (f'{r} × {c} = {n}, so {r} and {c} are factors of {n}.', c)])
        n = rng.choice([12, 15, 16, 18, 20])
        right = rng.choice([d for d in divisors(n) if 2 <= d < n])
        wrong = rng.choice([x for x in range(3, 10) if n % x])
        opts, ri = place(rng, str(right), [str(wrong)])
        r = min(right, n // right)
        return mk('g4fact', grade, level, f'Circle the factor of {n}.', circle_text(opts, ri), P.dots(r, n // r, s=26), dict(g4='fcircle', n=n, opts=opts),
                  mistakes=f'{wrong}: {n} ÷ {wrong} has a remainder.', say=f'A factor divides {n} with no remainder.',
                  stuck=f'Make {n} counters into equal rows.',
                  steps=[(f'{n} ÷ {right} = {n // right}.', f'{right} × {n // right} = {n}'), (f'Circle {right}.', right)])
    if v < .3:
        n = rng.choice([24, 30, 36, 40, 42, 45, 48, 54, 56, 60, 63, 64, 72, 80, 84, 90, 96])
        right = rng.choice([d for d in divisors(n) if 3 <= d <= n // 2])
        cand = [x for x in range(3, min(n // 2, 20) + 4) if n % x]
        wr = rng.sample(cand, 2)
        opts, ri = place(rng, str(right), [str(w) for w in wr])
        return mk('g4fact', grade, level, f'Circle the factor of {n}.', circle_text(opts, ri), '', dict(g4='fcircle', n=n, opts=opts),
                  mistakes='Picked a number that leaves a remainder.', say=f'Which number divides {n} exactly?',
                  stuck=f'Find factor pairs of {n}: 1 × {n}, 2 × …',
                  steps=[(f'{n} ÷ {right} = {n // right}, no remainder.', f'{right} × {n // right} = {n}'), (f'Circle {right}.', right)])
    if v < .6:
        a = rng.randint(3, 9); b = rng.randint(4, 12)
        while b == a: b = rng.randint(4, 12)
        return mk('g4fact', grade, level, f'Find the missing factor. {a} × ? = {a * b}', dg(b), '', dict(g4='missf', a=a, p=a * b),
                  read=f'Find the missing factor. {a} times what equals {a * b}?',
                  mistakes=f'{a * b - a}: subtracted.', say=f'{a * b} ÷ {a}.', stuck=f'Count in {a}s to {a * b}.',
                  steps=[(f'{a * b} ÷ {a}.', f'{a * b} ÷ {a} = {b}'), (f'{a} × {b} = {a * b}.', b)])
    if v < .8:
        n = rng.choice([6, 8, 10, 12, 14, 15, 16, 18, 20, 21, 24, 28, 30, 32, 36, 40])
        ds = divisors(n)
        pairs = [(d, n // d) for d in ds if d <= n // d]
        return mk('g4fact', grade, level, f'How many factors does {n} have?', dg(len(ds)), '', dict(g4='nfact', n=n),
                  mistakes=f'{len(pairs)}: counted the factor pairs, not the factors.', say='Find the factor pairs. Count every factor once.',
                  stuck='Start at 1 and work up: 1 × ' + str(n) + ', 2 × …',
                  steps=[('Find the factor pairs.', ', '.join(f'{a} × {b}' for a, b in pairs)), ('List the factors.', ', '.join(map(str, ds))), (f'{n} has {len(ds)} factors.', len(ds))])
    n = rng.choice([24, 28, 32, 36, 42, 45, 48, 54, 56, 60, 63, 72])
    yes = rng.random() < .5
    a = rng.choice([d for d in divisors(n) if 3 <= d <= 9] if yes else [x for x in range(3, 10) if n % x])
    opts, ri = yes_no(rng, yes)
    return mk('g4fact', grade, level, f'Is {a} a factor of {n}?', circle_text(opts, ri), '', dict(g4='isfact', a=a, n=n, opts=opts),
              mistakes='Guessed without dividing.', say=f'Divide {n} by {a}. No remainder: it is a factor.', stuck=f'Count in {a}s to {n}.',
              steps=[(f'{n} ÷ {a}.', f'{n // a}' + (f' r {n % a}' if n % a else ', no remainder')), (f'{"Yes" if yes else "No"}.', opts[ri])])


def g_comfact(grade, level, rng):
    sup = level == 'Support'
    if sup:
        for _ in range(500):
            a, b = rng.sample(range(6, 21), 2)
            com = [d for d in divisors(a) if b % d == 0 and d > 1]
            only = [d for d in divisors(a) + divisors(b) if (a % d == 0) != (b % d == 0)]
            if com and only and len(divisors(a)) <= 6 and len(divisors(b)) <= 6: break
        a, b = min(a, b), max(a, b)
        right, wrong = rng.choice(com), rng.choice(only)
        opts, ri = place(rng, str(right), [str(wrong)])
        pic = P.lists([(f'{a}:', divisors(a)), (f'{b}:', divisors(b))])
        return mk('g4comfact', grade, level, f'The factors of {a} and {b}. Circle a common factor.', circle_text(opts, ri), pic,
                  dict(g4='comf_list', opts=opts),
                  mistakes=f'{wrong}: in only one list.', say='A common factor is in both lists.', stuck='Point to each number in the top list. Is it in the bottom list too?',
                  steps=[(f'Factors of {a}.', ', '.join(map(str, divisors(a)))), (f'Factors of {b}.', ', '.join(map(str, divisors(b)))), (f'{right} is in both. Circle it.', right)])
    v = rng.random()
    for _ in range(1000):
        g = rng.randint(2, 9); x, y = rng.sample(range(2, 9), 2)
        a, b = g * x, g * y
        if a > 60 or b > 60 or math.gcd(a, b) == min(a, b): continue
        com = [d for d in divisors(math.gcd(a, b)) if d > 1]
        oa = [d for d in divisors(a) if b % d and 1 < d < a]
        ob = [d for d in divisors(b) if a % d and 1 < d < b]
        if com and oa and ob: break
    a, b = min(a, b), max(a, b)
    gcd = math.gcd(a, b)
    if v < .5:
        right = rng.choice(com)
        w = [rng.choice(oa), rng.choice(ob)]
        if w[0] == w[1]: w = [w[0]]
        opts, ri = place(rng, str(right), [str(x) for x in w])
        return mk('g4comfact', grade, level, f'Circle the common factor of {a} and {b}.', circle_text(opts, ri), '', dict(g4='comf', a=a, b=b, opts=opts),
                  mistakes='Picked a factor of only one of the numbers.', say=f'A common factor divides {a} and {b}.',
                  stuck=f'List the factors of {a}, then of {b}. Ring the numbers in both lists.',
                  steps=[(f'Factors of {a}.', ', '.join(map(str, divisors(a)))), (f'Factors of {b}.', ', '.join(map(str, divisors(b)))), (f'{right} is in both lists.', right)])
    return mk('g4comfact', grade, level, f'What is the greatest common factor of {a} and {b}?', dg(gcd), '', dict(g4='gcf', a=a, b=b),
              mistakes='A common factor, but not the greatest.', say='List both sets of factors. Find the biggest number in both.',
              stuck=f'List the factors of {a} and of {b}. Ring the ones in both lists.',
              steps=[(f'Factors of {a}.', ', '.join(map(str, divisors(a)))), (f'Factors of {b}.', ', '.join(map(str, divisors(b)))),
                     ('Common factors.', ', '.join(map(str, divisors(gcd)))), (f'The greatest is {gcd}.', gcd)])


def lcm(a, b): return a * b // math.gcd(a, b)


def g_commult(grade, level, rng):
    sup = level == 'Support'
    if sup:
        a, b = rng.choice([(2, 3), (2, 5), (3, 4), (2, 4), (3, 5), (4, 5), (3, 6), (4, 6)])
        if rng.random() < .5: a, b = b, a
        pic = P.lists([(f'{a}s:', [a * i for i in range(1, 7)]), (f'{b}s:', [b * i for i in range(1, 7)])])
        L = lcm(a, b)
        return mk('g4commult', grade, level, 'What is the first number in both lists?', dg(L), pic, dict(g4='lcm_list'),
                  read=f'Multiples of {a} and multiples of {b}. What is the first number in both lists?',
                  mistakes=f'{a * b}: multiplied, but a smaller number is in both lists.' if a * b != L else 'Picked a number in only one list.',
                  say='Look along the top list. Is the number in the bottom list too?', stuck='Ring each number that is in both lists.',
                  steps=[(f'Multiples of {a}.', ', '.join(str(a * i) for i in range(1, 7))), (f'Multiples of {b}.', ', '.join(str(b * i) for i in range(1, 7))),
                         (f'{L} is the first number in both.', L)])
    v = rng.random()
    for _ in range(500):
        a, b = rng.sample(range(2, 13), 2)
        if lcm(a, b) <= 72 and max(a, b) % min(a, b): break
    a, b = min(a, b), max(a, b)
    L = lcm(a, b)
    if v < .4:
        return mk('g4commult', grade, level, f'What is the first common multiple of {a} and {b}?', dg(L), '', dict(g4='lcm', a=a, b=b),
                  mistakes=f'{a * b}: multiplied the numbers.' if a * b != L else 'A multiple of only one number.',
                  say=f'Count in {b}s. Stop at the first number that is in the {a}s count too.', stuck=f'Write the {a}s and the {b}s in two rows. Ring the first match.',
                  steps=[(f'Count in {b}s.', ', '.join(str(b * i) for i in range(1, L // b + 1))), (f'{L} ÷ {a} = {L // a}: in the {a}s too.', L)])
    if v < .7:
        right = L * rng.randint(1, max(1, 100 // L))
        wa = [a * i for i in range(2, 100 // a) if (a * i) % b and abs(a * i - right) < 30]
        wb = [b * i for i in range(2, 100 // b) if (b * i) % a and abs(b * i - right) < 30]
        if not wa: wa = [a * i for i in range(2, 100 // a) if (a * i) % b]
        if not wb: wb = [b * i for i in range(2, 100 // b) if (b * i) % a]
        w1 = rng.choice(wa); w2 = rng.choice([x for x in wb if x != w1])
        opts, ri = place(rng, str(right), [str(w1), str(w2)])
        return mk('g4commult', grade, level, f'Circle the common multiple of {a} and {b}.', circle_text(opts, ri), '', dict(g4='comm', a=a, b=b, opts=opts),
                  mistakes='A multiple of only one of the numbers.', say=f'A common multiple is in the {a}s and in the {b}s.',
                  stuck=f'Divide each number by {a} and by {b}.',
                  steps=[(f'{right} ÷ {a} = {right // a} and {right} ÷ {b} = {right // b}.', ''), (f'Circle {right}.', right)])
    a, b = rng.sample([2, 3, 4, 5, 6], 2)
    n1, n2 = rng.sample(NAMES, 2)
    L = lcm(a, b)
    return mk('g4commult', grade, level, f'{n1} swims every {a} days, {n2} every {b} days. In how many days do they swim together again?',
              dg(L), '', dict(g4='lcm', a=a, b=b),
              mistakes=f'{a + b}: added the days.' + (f' {a * b}: multiplied.' if a * b != L else ''), say=f'The first common multiple of {a} and {b}.',
              stuck=f'Write the days for each one: {a}, {2 * a}, … and {b}, {2 * b}, …',
              steps=[(f'{n1}: day {", ".join(str(a * i) for i in range(1, L // a + 1))}.', ''), (f'{n2}: day {", ".join(str(b * i) for i in range(1, L // b + 1))}.', ''), (f'Both on day {L}.', L)])


def g_prime(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        if v < .6:
            if rng.random() < .5:
                p = rng.choice([5, 7, 11, 13])
                opts, ri = yes_no(rng, True)
                return mk('g4prime', grade, level, f'{p} counters make only 1 row. Is {p} prime?', circle_text(opts, ri), P.dots(1, p, s=26),
                          dict(g4='isprime', n=p, opts=opts),
                          mistakes='No: thought every odd number has more factors.', say=f'The only array is 1 row of {p}. Its factors are 1 and {p}.',
                          stuck=f'Try to put {p} counters in 2 equal rows, then 3.',
                          steps=[(f'Factors of {p}.', f'1, {p}'), ('Exactly 2 factors: prime.', 'Yes')])
            r = rng.randint(2, 3); c = rng.randint(3, 6); n = r * c
            opts, ri = yes_no(rng, False)
            return mk('g4prime', grade, level, f'{n} counters make {r} rows of {c}. Is {n} prime?', circle_text(opts, ri), P.dots(r, c, s=26),
                      dict(g4='isprime', n=n, opts=opts),
                      mistakes=f'Yes: forgot that {r} and {c} are factors of {n}.', say=f'{r} × {c} = {n}, so {n} has more than 2 factors.',
                      stuck='Count the rows and the counters in a row.', steps=[(f'{r} × {c} = {n}.', f'{r} and {c} are factors'), ('More than 2 factors: not prime.', 'No')])
        p = rng.choice([3, 5, 7, 11, 13, 17, 19]); c = rng.choice([x for x in (4, 6, 8, 9, 10, 12, 14, 15, 16, 18) if abs(x - p) <= 4])
        opts, ri = place(rng, str(p), [str(c)])
        return mk('g4prime', grade, level, 'Circle the prime number.', circle_text(opts, ri),
                  P.lists([(f'Factors of {o}', divisors(int(o))) for o in opts]), dict(g4='pcircle', opts=opts, want=True),
                  mistakes=f'{c}: it has more than 2 factors.', say='A prime has exactly 2 factors: 1 and itself.',
                  stuck='Try to split each number into equal rows.', steps=[(f'Factors of {c}.', ', '.join(map(str, divisors(c)))), (f'{p} has only 1 and {p}.', p)])
    if v < .4:
        p = rng.choice([x for x in range(11, 60) if is_prime(x)])
        comp = [x for x in range(max(10, p - 12), p + 13) if not is_prime(x) and x % 2 == 1 and x != p]
        comp += [x for x in range(max(10, p - 6), p + 7) if not is_prime(x) and x % 2 == 0]
        wr = rng.sample(comp, 2)
        opts, ri = place(rng, str(p), [str(x) for x in wr])
        return mk('g4prime', grade, level, 'Circle the prime number.', circle_text(opts, ri), '', dict(g4='pcircle', opts=opts, want=True),
                  mistakes='Picked an odd number that has more factors (like 21 = 3 × 7).', say='A prime has exactly 2 factors.',
                  stuck='Try 2, 3, 5 and 7: does any one divide the number?',
                  steps=[(f'{wr[0]} = ' + next(f'{d} × {wr[0] // d}' for d in range(2, wr[0]) if wr[0] % d == 0) + '.', ''), (f'{p}: only 1 × {p}.', p), (f'Circle {p}.', p)])
    if v < .75:
        n = rng.choice([x for x in range(11, 60) if is_prime(x)] if rng.random() < .5 else [x for x in range(11, 60) if not is_prime(x) and x % 2])
        yes = is_prime(n)
        opts, ri = yes_no(rng, yes)
        d = next((d for d in range(2, n) if n % d == 0), None)
        return mk('g4prime', grade, level, f'Is {n} a prime number?', circle_text(opts, ri), '', dict(g4='isprime', n=n, opts=opts),
                  mistakes='Odd does not mean prime.' if not yes else 'No: looked for a factor that is not there.',
                  say='Find its factors. Exactly 2 factors: prime.', stuck='Try dividing by 2, 3, 5 and 7.',
                  steps=[(f'Factors of {n}.', ', '.join(map(str, divisors(n)))), (('Exactly 2: prime.' if yes else f'{d} × {n // d} = {n}: not prime.'), opts[ri])])
    ps = rng.sample([x for x in range(11, 50) if is_prime(x)], 2)
    c = rng.choice([x for x in range(15, 50, 2) if not is_prime(x)])
    opts, ri = place(rng, str(c), [str(x) for x in ps])
    return mk('g4prime', grade, level, 'Circle the number that is not prime.', circle_text(opts, ri), '', dict(g4='pcircle', opts=opts, want=False),
              mistakes='Picked a prime: it has only 2 factors.', say='Look for a number with more than 2 factors.',
              stuck='Try dividing each number by 3, 5 and 7.',
              steps=[(f'{c} = ' + next(f'{d} × {c // d}' for d in range(2, c) if c % d == 0) + '.', ''), (f'Circle {c}.', c)])


def g_square(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        k = rng.randint(2, 5)
        return mk('g4square', grade, level, f'{k}² = {k} × {k} =', dg(k * k), P.dots(k, k), dict(g4='sqpic'),
                  read=f'{k} squared is {k} times {k}. It equals what?',
                  mistakes=f'{2 * k}: did {k} + {k} or {k} × 2.', say=f'{k} rows of {k}. Count them all.',
                  stuck='Count one row, then count on row by row.',
                  steps=[(f'{k} rows of {k}.', f'{k} × {k}'), ('Count the counters.', k * k), (f'{k}² = {k * k}.', k * k)])
    if v < .35:
        k = rng.randint(6, 12)
        return mk('g4square', grade, level, f'{k}² =', dg(k * k), '', dict(g4='pow', a=k, e=2),
                  mistakes=f'{2 * k}: did {k} × 2.', say=f'{k}² means {k} × {k}.', stuck=f'Draw a {k} by {k} square of dots, or use {k} × {k}.',
                  steps=[(f'{k}² = {k} × {k}.', f'{k} × {k}'), (f'{k} × {k} = {k * k}.', k * k)])
    if v < .6:
        k = rng.randint(4, 12)
        right = k * k
        wr = set()
        while len(wr) < 2:
            w = rng.choice([right + 1, right - 1, right + 2, 2 * k * rng.randint(2, 4), k * (k + 1), (k - 1) * (k + 1) + 3])
            if w > 1 and int(round(w ** .5)) ** 2 != w: wr.add(w)
        opts, ri = place(rng, str(right), [str(w) for w in sorted(wr)])
        return mk('g4square', grade, level, 'Circle the square number.', circle_text(opts, ri), '', dict(g4='sqcircle', opts=opts),
                  mistakes='Picked a number that is not a number times itself.', say='A square number is a number times itself.',
                  stuck='Say the square numbers: 1, 4, 9, 16, 25 …', steps=[(f'{k} × {k} = {right}.', right), (f'Circle {right}.', right)])
    if v < .8:
        k = rng.randint(3, 9)
        opts, ri = place(rng, str(k * k), [str(2 * k), f'{k}2'])
        return mk('g4square', grade, level, f'Which is {k}²?', choice(opts, ri), '', dict(g4='powchoice', a=k, e=2, opts=opts),
                  read=f'Which is {k} squared?',
                  mistakes=f'{2 * k}: did {k} × 2. {k}2: wrote the small 2 as a digit.', say=f'{k}² is {k} × {k}.', stuck=f'{k} rows of {k} dots.',
                  steps=[(f'{k}² = {k} × {k}.', k * k), (f'The answer is {k * k}.', k * k)])
    yes = rng.random() < .5
    k = rng.randint(4, 10)
    x = k * k if yes else k * k + rng.choice([1, 2, 3, -1, -2]) if k > 3 else k * k + 1
    opts, ri = yes_no(rng, yes)
    return mk('g4square', grade, level, f'Is {x} a square number?', circle_text(opts, ri), '', dict(g4='issq', x=x, opts=opts),
              mistakes='Guessed from the size.', say='Is it a number times itself?', stuck='Say the square numbers up to 100.',
              steps=[(f'{k} × {k} = {k * k}' + (f', {k + 1} × {k + 1} = {(k + 1) ** 2}.' if not yes else '.'), ''), ('Yes.' if yes else f'{x} is between them: No.', opts[ri])])


def g_cube(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        k = rng.choice([2, 3])
        return mk('g4cube', grade, level, f'{k}³ = {k} × {k} × {k}. How many cubes in all?', dg(k ** 3), P.layers(k), dict(g4='cubepic'),
                  read=f'{k} cubed is {k} times {k} times {k}. The picture shows the {k} layers. How many cubes in all?',
                  mistakes=f'{k * k}: counted 1 layer. {3 * k}: did {k} × 3.', say=f'Count 1 layer. Then count all {k} layers.',
                  stuck='Count one layer. Then add a layer at a time.',
                  steps=[('1 layer.', f'{k} × {k} = {k * k}'), (f'{k} layers.', f'{k * k} × {k} = {k ** 3}'), (f'{k}³ = {k ** 3}.', k ** 3)])
    if v < .4:
        k = rng.choice([2, 3, 4, 5, 6, 10])
        return mk('g4cube', grade, level, f'{k}³ =', dg(k ** 3), '', dict(g4='pow', a=k, e=3),
                  mistakes=f'{3 * k}: did {k} × 3. {k * k}: stopped after {k} × {k}.', say=f'{k}³ is {k} × {k} × {k}. Do it in 2 steps.',
                  stuck=f'{k} × {k} first. Then × {k} again.',
                  steps=[(f'{k} × {k} = {k * k}.', k * k), (f'{k * k} × {k} = {k ** 3}.', k ** 3)])
    if v < .7:
        right = rng.choice([8, 27, 64, 125, 216])
        wr = rng.sample([9, 16, 18, 24, 36, 49, 81, 100, 12, 15, 32, 60, 150, 200], 2)
        opts, ri = place(rng, str(right), [str(x) for x in wr])
        k = round(right ** (1 / 3))
        return mk('g4cube', grade, level, 'Circle the cube number.', circle_text(opts, ri), '', dict(g4='cubecircle', opts=opts),
                  mistakes='Picked a square number (a number × itself only once).', say='A cube number is a number × itself × itself.',
                  stuck='Say the cube numbers: 1, 8, 27, 64, 125.', steps=[(f'{k} × {k} × {k} = {right}.', right), (f'Circle {right}.', right)])
    k = rng.randint(2, 5)
    true = rng.random() < .4
    shown = k ** 3 if true else rng.choice([3 * k, k * k])
    opts = ['True', 'False']
    ri = 0 if true else 1
    return mk('g4cube', grade, level, f'{k}³ = {shown}. True or false?', circle_text(opts, ri), '', dict(g4='cubetf', a=k, shown=shown, opts=opts),
              read=f'{k} cubed equals {shown}. True or false?',
              mistakes=f'True: {k}³ is not {k} × 3 or {k} × {k}.' if not true else 'False: worked it out wrong.',
              say=f'{k}³ = {k} × {k} × {k}.', stuck=f'{k} × {k} first, then × {k}.',
              steps=[(f'{k} × {k} × {k} = {k ** 3}.', k ** 3), ('True.' if true else f'Not {shown}: false.', opts[ri])])


# ================================================================ × and ÷ by 10, 100, 1,000 and their multiples
def g_x10(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        k = rng.choice([1, 1, 2])
        n = rng.randint(2, 9) if rng.random() < .3 else rng.randint(11, 99)
        if n % 10 == 0: n += 1
        p = 10 ** k
        return mk('g4x10', grade, level, f'{n} × {p:,} =', dg(n * p), P.pv_hops(n, k, '×'), dict(g4='hops'),
                  mistakes=f'{n}{"0" * (k - 1) if k > 1 else ""}' + f': moved the digits {k - 1} place{"s" if k - 1 != 1 else ""}, not {k}.' if k > 1 else f'{n + 10}: added 10.',
                  say=f'× {p:,}: every digit moves {k} place{"s" if k > 1 else ""} to the left. Fill the empty places with 0.',
                  stuck='Use a place value chart and digit cards. Slide each card along.',
                  steps=[(f'Every digit moves {k} place{"s" if k > 1 else ""} left.', ''), ('Put 0 in the empty place' + ('s.' if k > 1 else '.'), '0' * k),
                         (f'{n} × {p:,} = {f(n * p)}.', f(n * p))])
    k = rng.choice([1, 2, 3])
    p = 10 ** k
    n = rng.randint(12, 99) if k == 3 else rng.randint(12, 999)
    if v < .5:
        return mk('g4x10', grade, level, f'{f(n)} × {p:,} =', dg(n * p), '', dict(g4='mul', a=n, b=p),
                  mistakes=f'{f(n * p // 10)}: moved the digits 1 place too few.', say=f'Every digit moves {k} place{"s" if k > 1 else ""} to the left.',
                  stuck='Write the number in a place value chart and move each digit.',
                  steps=[(f'× {p:,}: every digit moves {k} place{"s" if k > 1 else ""} left.', ''), (f'{f(n)} × {p:,} = {f(n * p)}.', f(n * p))])
    if v < .75:
        return mk('g4x10', grade, level, ns(f'? × {p:,} = {f(n * p)}'), dg(n), '', dict(g4='div', a=n * p, b=p),
                  read=f'What times {p:,} equals {f(n * p)}?', mistakes=f'{f(n * p)}: copied the answer.', say=f'Work back: ÷ {p:,}.',
                  stuck='Put the answer in a place value chart and move the digits back.',
                  steps=[(f'{f(n * p)} ÷ {p:,}.', f'{f(n)}'), (f'{f(n)} × {p:,} = {f(n * p)}.', f(n))])
    n = rng.randint(4, 95)
    return mk('g4x10', grade, level, f'A rope is {n} m long. How many cm is that?', dg(n * 100, 'cm'), '', dict(g4='mul', a=n, b=100),
              mistakes=f'{n * 10}: × 10, not × 100.', say='1 m is 100 cm, so × 100.', stuck='Count in 100s: 1 m is 100 cm, 2 m is 200 cm …',
              steps=[(f'{n} m = {n} × 100 cm.', f'{n} × 100'), (f'{n} × 100 = {f(n * 100)}.', f'{f(n * 100)} cm')])


def g_d10(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        k = rng.choice([1, 1, 2])
        q = rng.randint(2, 9) if rng.random() < .3 else rng.randint(11, 99)
        if q % 10 == 0: q += 1
        n = q * 10 ** k
        return mk('g4d10', grade, level, f'{f(n)} ÷ {10 ** k:,} =', dg(q), P.pv_hops(n, k, '÷'), dict(g4='hops'),
                  mistakes=f'{f(n * 10 ** k)}: multiplied.', say=f'÷ {10 ** k:,}: every digit moves {k} place{"s" if k > 1 else ""} to the right.',
                  stuck='Use a place value chart and digit cards. Slide each card along.',
                  steps=[(f'Every digit moves {k} place{"s" if k > 1 else ""} right.', ''), (f'{f(n)} ÷ {10 ** k:,} = {q}.', q)])
    k = rng.choice([1, 2, 3])
    p = 10 ** k
    q = rng.randint(2, 99) if k == 3 else rng.randint(12, 999)
    n = q * p
    if v < .55:
        return mk('g4d10', grade, level, f'{f(n)} ÷ {p:,} =', dg(q), '', dict(g4='div', a=n, b=p),
                  mistakes=f'{f(n // 10) if k > 1 else f(n * 10)}: moved the digits the wrong number of places.', say=f'Every digit moves {k} place{"s" if k > 1 else ""} to the right.',
                  stuck='Write the number in a place value chart and move each digit.',
                  steps=[(f'÷ {p:,}: every digit moves {k} place{"s" if k > 1 else ""} right.', ''), (f'{f(n)} ÷ {p:,} = {f(q)}.', f(q))])
    if v < .78:
        return mk('g4d10', grade, level, ns(f'? ÷ {p:,} = {f(q)}'), dg(n), '', dict(g4='mul', a=q, b=p),
                  read=f'What divided by {p:,} equals {f(q)}?', mistakes=f'{f(q)}: copied the number.', say=f'Work back: × {p:,}.',
                  stuck='Move the digits back to the left in a place value chart.',
                  steps=[(f'{f(q)} × {p:,}.', f(n)), (f'{f(n)} ÷ {p:,} = {f(q)}.', f(n))])
    kg = rng.randint(2, 19)
    return mk('g4d10', grade, level, f'A bag of rice is {f(kg * 1000)} g. 1,000 g = 1 kg. How many kg is it?', dg(kg, 'kg'), '', dict(g4='div', a=kg * 1000, b=1000),
              mistakes=f'{kg * 10}: ÷ 100, not ÷ 1,000.', say='1,000 g is 1 kg, so ÷ 1,000.', stuck='Count in 1,000s up to the mass.',
              steps=[(f'{f(kg * 1000)} ÷ 1,000.', ''), (f'{f(kg * 1000)} ÷ 1,000 = {kg}.', f'{kg} kg')])


def g_xm10(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        a = rng.randint(2, 9); e = rng.randint(2, 5); k = rng.choice([1, 1, 2])
        m = e * 10 ** k
        pic = P.flow([str(a), f'× {e}', str(a * e), f'× {10 ** k:,}', '?'])
        return mk('g4xm10', grade, level, f'{a} × {m:,} =', dg(a * m), pic, dict(g4='mul', a=a, b=m),
                  read=f'{a} times {m}. First times {e}, then times {10 ** k}. What is the answer?',
                  mistakes=f'{a * e}: stopped after × {e}.', say=f'× {m:,} is × {e}, then × {10 ** k:,}.',
                  stuck=f'Do {a} × {e} with counters. Then move the digits {k} place{"s" if k > 1 else ""} left.',
                  steps=[(f'{a} × {e} = {a * e}.', a * e), (f'{a * e} × {10 ** k:,} = {f(a * m)}.', f(a * m))])
    if v < .4:
        a = rng.choice(list(range(2, 10)) + [11, 12, 13, 14, 15])
        e = rng.randint(2, 9); k = rng.choice([1, 2, 3] if a < 10 else [1, 2])
        m = e * 10 ** k
        return mk('g4xm10', grade, level, f'{a} × {m:,} =', dg(a * m), '', dict(g4='mul', a=a, b=m),
                  mistakes=f'{f(a * e * 10 ** (k - 1)) if k > 1 else a * e}: forgot a 0.', say=f'× {m:,} is × {e}, then × {10 ** k:,}.',
                  stuck=f'Do {a} × {e} first. Then × {10 ** k:,}.',
                  steps=[(f'{a} × {e} = {a * e}.', a * e), (f'{a * e} × {10 ** k:,} = {f(a * m)}.', f(a * m))])
    if v < .65:
        e = rng.randint(2, 9); q1 = rng.randint(2, 9)
        m = e * 10; q = q1 * 10 if rng.random() < .6 else q1
        n = q * m
        return mk('g4xm10', grade, level, f'{f(n)} ÷ {m} =', dg(q), '', dict(g4='div', a=n, b=m),
                  mistakes=f'{q * 10}: divided by {e} only.' if q else '', say=f'÷ {m} is ÷ 10, then ÷ {e}.',
                  stuck=f'÷ 10 first: move the digits right. Then use the {e} times table.',
                  steps=[(f'{f(n)} ÷ 10 = {f(n // 10)}.', f(n // 10)), (f'{f(n // 10)} ÷ {e} = {q}.', q)])
    if v < .85:
        a = rng.randint(3, 9); e = rng.randint(2, 9); k = rng.choice([2, 3])
        p = 10 ** k
        right = f'{a} × {e} × {p:,}'
        w1 = f'{a} × {e} × {p // 10:,}'
        w2 = f'{a} × {e * 10} × {p:,}'
        opts, ri = place(rng, right, [w1, w2])
        return mk('g4xm10', grade, level, f'Circle the one that is equal to {a} × {e * p:,}.', circle_text(opts, ri), '',
                  dict(g4='eqcircle', a=a, m=e * p, opts=opts),
                  mistakes='Picked one with too few or too many zeros.', say=f'{e * p:,} = {e} × {p:,}.',
                  stuck=f'Count the zeros in {e * p:,}.',
                  steps=[(f'{e * p:,} = {e} × {p:,}.', ''), (f'So {a} × {e * p:,} = {right}.', right)])
    m = rng.choice([200, 300, 400, 500, 600])
    b = rng.choice([20, 30, 40, 50, 60, 70, 80, 90])
    return mk('g4xm10', grade, level, ns(f'{m} × ? = {f(m * b)}'), dg(b), '', dict(g4='div', a=m * b, b=m),
              read=f'{m} times what equals {f(m * b)}?', mistakes=f'{b // 10}: lost a 0.', say=f'{f(m * b)} ÷ {m}.',
              stuck=f'Use {m // 100} × {b // 10} = {m // 100 * (b // 10)} and count the zeros.',
              steps=[(f'{m // 100} × {b // 10} = {m // 100 * (b // 10)}.', ''), (f'{m} × {b} = {f(m * b)}.', b)])


def g_negcount(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        s = rng.choice([1, 2])
        back = rng.random() < .65
        if back:
            start = s * rng.randint(1, 2)
            shown = [start - s * i for i in range(3)]
        else:
            start = -s * rng.randint(3, 4)
            shown = [start + s * i for i in range(3)]
        nxt = shown[-1] + (shown[1] - shown[0])
        lo, hi = (-6, 6) if s == 1 else (-8, 8)
        pic = P.int_line(lo, hi, label_every=s, jumps=[(shown[0], shown[1], ''), (shown[1], shown[2], '')], dots_at=shown, w=440)
        word = 'back' if back else 'on'
        return mk('g4negcount', grade, level, f'Count {word} in {s}s. What comes next? {", ".join(f(x) for x in shown)}, ?', dg(nxt), pic,
                  dict(g4='seq', shown=shown),
                  read=f'Count {word} in {s}s: {", ".join(spoken(f(x)) for x in shown)}. What comes next?',
                  mistakes=f'{f(-nxt)}: forgot the minus sign.' if nxt else 'Stopped at 0.', say=f'Make one more jump of {s} {"to the left" if back else "to the right"}.',
                  stuck='Put a finger on the last number. Jump along the line.',
                  ell='Say "negative" for numbers below 0: "negative 2".',
                  steps=[(f'Each jump is {s} {"back" if back else "on"}.', f'{f(shown[0])} → {f(shown[1])}'), (f'One more jump from {f(shown[-1])}.', f(nxt)), (f'The next number is {f(nxt)}.', f(nxt))])
    s = rng.choice([2, 3, 4, 5, 6, 10, 20, 25])
    if v < .55:
        nxt = -rng.randint(1, 2 * s) if s <= 6 else -s * rng.randint(1, 2)
        start = nxt + 3 * s
        shown = [start - s * i for i in range(3)]
        back = True
    else:
        start = -s * rng.randint(3, 6) + (0 if rng.random() < .6 else rng.randint(1, s - 1))
        shown = [start + s * i for i in range(3)]
        back = False
    nxt = shown[-1] + (shown[1] - shown[0])
    word = 'back' if back else 'on'
    return mk('g4negcount', grade, level, f'Count {word} in {s}s. What comes next? {", ".join(f(x) for x in shown)}, ?', dg(nxt), '',
              dict(g4='seq', shown=shown),
              read=f'Count {word} in {s}s: {", ".join(spoken(f(x)) for x in shown)}. What comes next?',
              mistakes=(f'{f(-nxt)}: counted the wrong way past 0.' if nxt else '') + ' Watch the minus sign below 0.',
              say='Below 0 the numbers get bigger after the minus sign as we count back.', stuck='Draw a number line through 0 and make the jumps.',
              ell='Say "negative" for numbers below 0.',
              steps=[(f'Each step is {"−" if back else "+"}{s}.', f'{f(shown[1])} {"−" if back else "+"} {s} = {f(shown[2])}'),
                     (f'{f(shown[-1])} {MINUS if back else "+"} {s} = {f(nxt)}.', f(nxt))])


# ================================================================ written multiplication
def no_exch_mul(a, k):
    return all(int(d) * k < 10 for d in str(a))


def g_mul41(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        k = rng.choice([2, 3, 4])
        for _ in range(500):
            a = rng.randint(101, 499 if k == 2 else 333)
            if a % 10 == 0: continue
            ex = sum(1 for d in str(a) if int(d) * k >= 10)
            if ex <= 1: break
        return mk('g4mul41', grade, level, f'Multiply. {a} × {k} =', dg(a * k), P.column([a, k], '×', answer_cells=len(str(a * k))), dict(g4='colmul'),
                  read=f'Multiply {a} times {k} in columns.',
                  mistakes=f'{a + k}: added.', say='Ones first, then tens, then hundreds. Exchange 10 for 1 in the next column.',
                  stuck=f'Make {a} with place value counters {k} times.',
                  steps=[(f'Ones: {a % 10} × {k} = {a % 10 * k}.', ''), (f'Tens: {a // 10 % 10} × {k} = {a // 10 % 10 * k}.', ''), (f'Hundreds: {a // 100} × {k} = {a // 100 * k}.', ''),
                         (f'{a} × {k} = {f(a * k)}.', f(a * k))])
    k = rng.randint(3, 9)
    a = rng.randint(1001, 4999) if rng.random() < .7 else rng.randint(234, 987)
    while a % 10 == 0: a += 1
    if v < .45:
        return mk('g4mul41', grade, level, f'{f(a)} × {k} =', dg(a * k), '', dict(g4='mul', a=a, b=k),
                  mistakes=f'{f(a * k - 10)}: forgot an exchanged ten.', say='Ones, tens, hundreds, thousands. Add the exchanged digit each time.',
                  stuck='Use place value counters: make the number, then make it again.',
                  steps=_mul_steps(a, k))
    if v < .75:
        th = rng.choice(['bottles of water', 'dates', 'pencils', 'books'])
        car = {'bottles of water': 'A truck carries', 'dates': 'A box holds', 'pencils': 'A box holds', 'books': 'A shelf holds'}[th]
        many = {'A truck carries': 'trucks', 'A box holds': 'boxes', 'A shelf holds': 'shelves'}[car]
        return mk('g4mul41', grade, level, f'{car} {f(a)} {th}. How many {th} do {k} {many} hold?', dg(a * k), '', dict(g4='mul', a=a, b=k),
                  mistakes=f'{f(a + k)}: added.', say=f'{k} groups of {f(a)}: {f(a)} × {k}.', stuck='Draw a bar model: one bar for each.',
                  steps=[(f'{k} groups of {f(a)}.', f'{f(a)} × {k}')] + _mul_steps(a, k)[-1:])
    a = rng.randint(1100, 4900)
    while a % 1000 in range(450, 551) or a % 10 == 0: a = rng.randint(1100, 4900)
    r = (a + 500) // 1000 * 1000
    est = r * k
    w1 = (r + 1000 if r < a else r - 1000) * k
    w2 = est * 10
    opts, ri = place(rng, f(est), [f(w1), f(w2)])
    return mk('g4mul41', grade, level, f'Round {f(a)} to the nearest 1,000. Then estimate {f(a)} × {k}.', choice(opts, ri), '',
              dict(g4='estmul', a=a, b=k, unit=1000, opts=opts),
              mistakes=f'{f(w1)}: rounded the wrong way. {f(w2)}: too many zeros.', say=f'Round {f(a)} first, then × {k}.',
              stuck='Is it closer to the thousand below or above? Use a number line.',
              steps=[(f'{f(a)} → {f(r)}.', f(r)), (f'{f(r)} × {k} = {f(est)}.', f(est))])


def _mul_steps(a, k):
    out, c = [], 0
    for p, nm in ((1, 'ones'), (10, 'tens'), (100, 'hundreds'), (1000, 'thousands')):
        if a < p: break
        d = a // p % 10
        s = d * k + c
        out.append(S(f'Multiply the {nm}: {d} × {k}' + (f' + {c}' if c else '') + '.', f'{s}' + (f': write {s % 10}, exchange {s // 10}' if s >= 10 and a >= 10 * p else '')))
        c = s // 10
    out.append(S(f'{f(a)} × {k} = {f(a * k)}.', f(a * k)))
    return out


def g_area(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        A = rng.randint(11, 19); B = rng.randint(11, 15)
        while A % 10 == 0 or B % 10 == 0 or A == B: A, B = rng.randint(11, 19), rng.randint(11, 15)
        a1, a2, b1, b2 = A // 10 * 10, A % 10, B // 10 * 10, B % 10
        cells = [[str(a1 * b1), str(a2 * b1)], [str(a1 * b2), str(a2 * b2)]]
        pic = P.area_model((a1, a2), (b1, b2), cells)
        return mk('g4area', grade, level, f'Add the parts. {A} × {B} =', dg(A * B), pic, dict(g4='areaparts'),
                  read=f'Add the 4 parts of the area model. {A} times {B} equals what?',
                  mistakes=f'{a1 * b1 + a2 * b2}: added only 2 parts.', say='Add all 4 parts.', stuck='Add the top row, then the bottom row, then both.',
                  steps=[('Top row.', f'{a1 * b1} + {a2 * b1} = {a1 * b1 + a2 * b1}'), ('Bottom row.', f'{a1 * b2} + {a2 * b2} = {a1 * b2 + a2 * b2}'),
                         (f'{A} × {B} = {A * B}.', A * B)])
    for _ in range(500):
        A, B = rng.randint(12, 49), rng.randint(12, 39)
        if A % 10 and B % 10 and A != B: break
    a1, a2, b1, b2 = A // 10 * 10, A % 10, B // 10 * 10, B % 10
    steps = [(f'{a1} × {b1} = {a1 * b1}.', ''), (f'{a2} × {b1} = {a2 * b1}.', ''), (f'{a1} × {b2} = {a1 * b2}.', ''), (f'{a2} × {b2} = {a2 * b2}.', ''),
             ('Add the 4 parts.', f'{a1 * b1} + {a2 * b1} + {a1 * b2} + {a2 * b2} = {f(A * B)}')]
    common = dict(say='Split both numbers into tens and ones. Multiply each part, then add.', stuck='Draw the area model: a box split into 4 parts.',
                  ell='Point to each part: "tens times tens", "ones times tens" …')
    if v < .35:
        return mk('g4area', grade, level, f'Find {A} × {B}. Use the area model.', dg(A * B), P.area_model((a1, a2), (b1, b2)), dict(g4='areapic'),
                  read=f'Find {A} times {B}. Fill the area model.', mistakes=f'{a1 * b1 + a2 * b2}: multiplied only tens × tens and ones × ones.', steps=steps, **common)
    if v < .6:
        right = a1 * b2
        opts, ri = place(rng, str(right), [str(a1 * b1), str(a2 * b2)]) if len({right, a1 * b1, a2 * b2}) == 3 else place(rng, str(right), [str(a1 * b1)])
        return mk('g4area', grade, level, f'Which part of {A} × {B} is {a1} × {b2}?', choice(opts, ri), '', dict(g4='areapart', a=a1, b=b2, opts=opts),
                  mistakes='Multiplied the wrong pair of parts.', steps=[(f'{a1} × {b2} = {right}.', right)], **common)
    if v < .82:
        return mk('g4area', grade, level, f'{A} × {B} =', dg(A * B), '', dict(g4='mul', a=A, b=B), mistakes=f'{a1 * b1 + a2 * b2}: missed 2 parts.', steps=steps, **common)
    return mk('g4area', grade, level, f'A hall has {B} rows of chairs. Each row has {A} chairs. How many chairs?', dg(A * B), '', dict(g4='mul', a=A, b=B),
              mistakes=f'{A + B}: added.', steps=[(f'{B} rows of {A}.', f'{A} × {B}')] + steps, **common)


def g_mul22(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        A = rng.randint(12, 35); B = rng.randint(11, 15)
        while A % 10 == 0: A += 1
        r1, r2 = A * (B % 10), A * (B // 10 * 10)
        return mk('g4mul22', grade, level, f'Add the 2 rows. {A} × {B} =', dg(A * B), P.column([A, B], '×', rows=[r1, r2], answer_cells=len(str(A * B))),
                  dict(g4='colrows'), read=f'{A} times {B}. Add the 2 rows to find the answer.',
                  mistakes=f'{r1 + r2 // 10}: forgot the 0 in the tens row.', say=f'Row 1 is {A} × {B % 10}. Row 2 is {A} × {B // 10 * 10}. Add them.',
                  stuck='Add the rows in columns: ones, then tens, then hundreds.',
                  steps=[(f'{A} × {B % 10} = {r1}.', r1), (f'{A} × {B // 10 * 10} = {r2}.', r2), (f'{r1} + {r2} = {A * B}.', A * B)])
    for _ in range(500):
        A, B = rng.randint(12, 59), rng.randint(12, 39)
        if A % 10 and B % 10 and A != B: break
    o, t = B % 10, B // 10 * 10
    steps = [(f'{A} × {o} = {A * o}.', A * o), (f'{A} × {t} = {A * t}.', A * t), (f'{A * o} + {A * t} = {f(A * B)}.', f(A * B))]
    common = dict(say=f'Multiply by the ones, then by the tens (put a 0 first), then add the rows.', stuck='Use the area model: split both numbers into tens and ones.')
    if v < .45:
        return mk('g4mul22', grade, level, f'{A} × {B} =', dg(A * B), '', dict(g4='mul', a=A, b=B), mistakes=f'{f(A * o + A * t // 10)}: forgot the 0 in the tens row.',
                  steps=steps, **common)
    if v < .75:
        return mk('g4mul22', grade, level, f'There are {B} buses. Each bus holds {A} students. How many students?', dg(A * B), '', dict(g4='mul', a=A, b=B),
                  mistakes=f'{A + B}: added.', steps=[(f'{B} groups of {A}.', f'{A} × {B}')] + steps, **common)
    k = rng.randint(2, 9)
    return mk('g4mul22', grade, level, f'{A} × {k} = {A * k}. So {A} × {k * 10} =', dg(A * k * 10), '', dict(g4='mul', a=A, b=k * 10),
              read=f'{A} times {k} equals {A * k}. So {A} times {k * 10} equals what?', mistakes=f'{A * k}: did not × 10.', say=f'{k * 10} is 10 times {k}, so the answer is 10 times bigger.',
              stuck='Move the digits 1 place left.', steps=[(f'{k * 10} = {k} × 10.', ''), (f'{A * k} × 10 = {f(A * k * 10)}.', f(A * k * 10))])


def g_mul32(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        A = rng.randint(101, 234); B = rng.randint(12, 23)
        while A % 10 == 0 or B % 10 == 0: A, B = rng.randint(101, 234), rng.randint(12, 23)
        r1, r2 = A * (B % 10), A * (B // 10 * 10)
        return mk('g4mul32', grade, level, f'Add the 2 rows. {A} × {B} =', dg(A * B), P.column([A, B], '×', rows=[r1, r2], answer_cells=len(str(A * B))),
                  dict(g4='colrows'), read=f'{A} times {B}. Add the 2 rows to find the answer.',
                  mistakes=f'{f(r1 + r2 // 10)}: forgot the 0 in the tens row.', say=f'Row 1 is {A} × {B % 10}. Row 2 is {A} × {B // 10 * 10}.',
                  stuck='Add the rows in columns.', steps=[(f'{A} × {B % 10} = {f(r1)}.', f(r1)), (f'{A} × {B // 10 * 10} = {f(r2)}.', f(r2)), (f'{f(r1)} + {f(r2)} = {f(A * B)}.', f(A * B))])
    for _ in range(500):
        A, B = rng.randint(112, 489), rng.randint(12, 29)
        if A % 10 and B % 10: break
    o, t = B % 10, B // 10 * 10
    steps = [(f'{A} × {o} = {f(A * o)}.', f(A * o)), (f'{A} × {t} = {f(A * t)}.', f(A * t)), (f'Add: {f(A * o)} + {f(A * t)} = {f(A * B)}.', f(A * B))]
    common = dict(say='The ones row, then the tens row (a 0 first), then add.', stuck='Estimate first so you know about how big the answer is.')
    if v < .45:
        return mk('g4mul32', grade, level, f'{A} × {B} =', dg(A * B), '', dict(g4='mul', a=A, b=B), mistakes=f'{f(A * o + A * t // 10)}: forgot the 0 in the tens row.', steps=steps, **common)
    if v < .75:
        for _ in range(500):
            A, B = rng.randint(120, 480), rng.randint(16, 44)
            if A % 100 not in range(40, 61) and B % 10 not in (5,) and A % 10 and B % 10: break
        ra, rb = (A + 50) // 100 * 100, (B + 5) // 10 * 10
        est = ra * rb
        opts, ri = place(rng, f(est), [f(est // 10), f(est * 10)])
        return mk('g4mul32', grade, level, f'Which is the best estimate for {A} × {B}?', choice(opts, ri), '', dict(g4='est2', a=A, b=B, opts=opts),
                  mistakes='Too few or too many zeros.', say=f'Round {A} to the nearest 100 and {B} to the nearest 10.',
                  stuck='Round each number, then multiply the digits and count the zeros.',
                  steps=[(f'{A} → {ra}, {B} → {rb}.', ''), (f'{ra} × {rb} = {f(est)}.', f(est))])
    return mk('g4mul32', grade, level, f'Each box holds {A} pencils. How many pencils are in {B} boxes?', dg(A * B), '', dict(g4='mul', a=A, b=B),
              mistakes=f'{A + B}: added.', steps=[(f'{B} groups of {A}.', f'{A} × {B}')] + steps, **common)


def g_mul42(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        while True:
            A = rng.randint(1000, 2400)
            if no_exch_mul(A, 2) and A % 10: break
        pic = P.flow([f(A), '× 2', f(A * 2), '× 10', '?'])
        return mk('g4mul42', grade, level, f'{f(A)} × 20 =', dg(A * 20), pic, dict(g4='mul', a=A, b=20),
                  read=f'{f(A)} times 20. First times 2, then times 10. What is the answer?',
                  mistakes=f'{f(A * 2)}: stopped after × 2.', say='× 20 is × 2, then × 10.', stuck='× 10: every digit moves 1 place left.',
                  steps=[(f'{f(A)} × 2 = {f(A * 2)}.', f(A * 2)), (f'{f(A * 2)} × 10 = {f(A * 20)}.', f(A * 20))])
    A = rng.randint(1012, 3987)
    while A % 10 == 0: A += 1
    if v < .35:
        B = rng.randint(11, 29)
        while B % 10 == 0: B += 1
        o, t = B % 10, B // 10 * 10
        return mk('g4mul42', grade, level, f'{f(A)} × {B} =', dg(A * B), '', dict(g4='mul', a=A, b=B),
                  mistakes=f'{f(A * o + A * t // 10)}: forgot the 0 in the tens row.', say='The ones row, then the tens row (a 0 first), then add.',
                  stuck='Estimate first: round to the nearest 1,000 and 10.',
                  steps=[(f'{f(A)} × {o} = {f(A * o)}.', f(A * o)), (f'{f(A)} × {t} = {f(A * t)}.', f(A * t)), ('Add the rows.', f(A * B))])
    if v < .6:
        t = rng.randint(2, 4)
        return mk('g4mul42', grade, level, f'{f(A)} × {t * 10} =', dg(A * t * 10), '', dict(g4='mul', a=A, b=t * 10),
                  mistakes=f'{f(A * t)}: forgot the 0 placeholder.', say=f'× {t * 10} is × {t}, then × 10. Write the 0 first.',
                  stuck='Put a 0 in the ones, then multiply by ' + str(t) + '.',
                  steps=[(f'{f(A)} × {t} = {f(A * t)}.', f(A * t)), (f'{f(A * t)} × 10 = {f(A * t * 10)}.', f(A * t * 10))])
    if v < .8:
        for _ in range(500):
            ps = [(rng.choice([1500, 2000, 2500, 3000, 3500, 4000, 4500, 5000]), rng.choice([20, 25, 30, 40])) for _ in range(3)]
            vals = [x * y for x, y in ps]
            if sum(1 for z in vals if z > 100000) == 1 and 100000 not in vals and len(set(ps)) == 3: break
        opts = [f'{x:,} × {y}' for x, y in ps]
        ri = [i for i, z in enumerate(vals) if z > 100000][0]
        return mk('g4mul42', grade, level, 'Circle the product that is greater than 100,000.', circle_text(opts, ri), '', dict(g4='gt100k', opts=opts),
                  mistakes='Did not work out each product.', say='Multiply the digits, then count the zeros.',
                  stuck='Work out each one: 3,000 × 30 = 3 × 3 = 9, then 4 zeros.',
                  steps=[(f'{o} = {f(z)}.', '') for o, z in zip(opts, vals)] + [(f'Circle {opts[ri]}.', opts[ri])])
    B = rng.randint(12, 28)
    while B % 10 == 0: B += 1
    return mk('g4mul42', grade, level, f'A school buys {B} boxes of paper. Each box has {f(A)} sheets. How many sheets?', dg(A * B), '', dict(g4='mul', a=A, b=B),
              mistakes=f'{f(A + B)}: added.', say=f'{B} groups of {f(A)}: {f(A)} × {B}.', stuck='Estimate first, then use the column method.',
              steps=[(f'{f(A)} × {B % 10} = {f(A * (B % 10))}.', ''), (f'{f(A)} × {B // 10 * 10} = {f(A * (B // 10 * 10))}.', ''), ('Add the rows.', f(A * B))])


# ================================================================ written division
def exchanges(n, d):
    r, c = 0, 0
    for ch in str(n):
        x = r * 10 + int(ch)
        if x % d and x >= d: c += 1
        r = x % d
    return c


def div_steps(n, d):
    out, r = [], 0
    names = {4: ['thousands', 'hundreds', 'tens', 'ones'], 3: ['hundreds', 'tens', 'ones'], 2: ['tens', 'ones']}[len(str(n))]
    for ch, nm in zip(str(n), names):
        x = r * 10 + int(ch)
        q, r = divmod(x, d)
        out.append(S(f'{x} {nm} ÷ {d} = {q}' + (f' r {r}' if r else '') + '.', f'{q}' + (f', exchange {r} for {r * 10} of the next' if r and nm != 'ones' else '')))
    return out


def g_shortdiv(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        d = rng.choice([2, 3, 4])
        nd = rng.choice([2, 3])
        while True:
            digs = [rng.choice([x for x in range(d, 10) if x % d == 0])] + [rng.choice([x for x in range(0, 10) if x % d == 0]) for _ in range(nd - 1)]
            n = int(''.join(map(str, digs)))
            if n % 10: break
        return mk('g4shortdiv', grade, level, f'{n} ÷ {d} =', dg(n // d), P.bus_stop(n, d), dict(g4='busstop'),
                  read=f'{n} divided by {d}. Divide one place at a time.',
                  mistakes=f'{n - d}: subtracted.', say=f'Divide each digit by {d}, from the left.', stuck='Make the number with place value counters. Share them into ' + str(d) + ' groups.',
                  steps=div_steps(n, d) + [S(f'{n} ÷ {d} = {n // d}.', n // d)])
    d = rng.randint(3, 8)
    for _ in range(500):
        q = rng.randint(100 // d + 1, 999 // d)
        n = q * d
        if exchanges(n, d) >= 1 and n % 10: break
    steps = div_steps(n, d) + [S(f'{n} ÷ {d} = {q}.', q)]
    common = dict(say='Divide from the left. Carry a remainder to the next digit as tens or ones.', stuck='Use place value counters and share them out.')
    if v < .55:
        return mk('g4shortdiv', grade, level, f'{n} ÷ {d} =', dg(q), '', dict(g4='div', a=n, b=d), mistakes=f'{n // 100 // d}{n // 10 % 10 // d}{n % 10 // d}: did not exchange.', steps=steps, **common)
    if v < .8:
        return mk('g4shortdiv', grade, level, f'{n} marbles are shared equally by {d} children. How many does each child get?', dg(q), '', dict(g4='div', a=n, b=d),
                  mistakes=f'{n - d}: subtracted.', steps=[S('Share equally: divide.', f'{n} ÷ {d}')] + steps, **common)
    d = rng.randint(3, 6)
    while True:
        q = rng.randint(11, 99 // d)
        n = q * d
        if exchanges(n, d) >= 1 and n % 10: break
    return mk('g4shortdiv', grade, level, f'{n} ÷ {d} =', dg(q), '', dict(g4='div', a=n, b=d), mistakes=f'{n // 10 // d}: divided only the tens.',
              steps=div_steps(n, d) + [S(f'{n} ÷ {d} = {q}.', q)], **common)


def g_div41(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        d = rng.choice([2, 3])
        while True:
            digs = [rng.choice([x for x in range(d, 10) if x % d == 0])] + [rng.choice([x for x in range(0, 10) if x % d == 0]) for _ in range(3)]
            n = int(''.join(map(str, digs)))
            if n % 10: break
        return mk('g4div41', grade, level, f'{f(n)} ÷ {d} =', dg(n // d), P.bus_stop(n, d), dict(g4='busstop'),
                  read=f'{f(n)} divided by {d}. Divide one place at a time.',
                  mistakes=f'{n // d // 10}: missed a digit.', say=f'Thousands, hundreds, tens, ones: divide each by {d}.',
                  stuck='Use place value counters: share each column into ' + str(d) + ' groups.',
                  steps=div_steps(n, d) + [S(f'{f(n)} ÷ {d} = {f(n // d)}.', f(n // d))])
    d = rng.randint(3, 9)
    for _ in range(500):
        q = rng.randint(1000 // d + 1, 9999 // d)
        n = q * d
        if exchanges(n, d) >= 1 and n % 10: break
    steps = div_steps(n, d) + [S(f'{f(n)} ÷ {d} = {f(q)}.', f(q))]
    common = dict(say='Divide from the left. Exchange a remainder into the next column.', stuck='Use place value counters and share them out.')
    if v < .45:
        return mk('g4div41', grade, level, f'{f(n)} ÷ {d} =', dg(q), '', dict(g4='div', a=n, b=d), mistakes=f'{f(q * 10)} or {f(q // 10)}: a place slip.', steps=steps, **common)
    if v < .75:
        true = rng.random() < .45
        if true: shown = q
        else:
            s = str(q)
            cand = [int(s[:i] + s[i + 1:]) for i in range(1, len(s)) if s[i] == '0'] + [q + 10, q - 1, q + 100]
            shown = rng.choice([c for c in cand if c != q and c > 0])
        opts = ['True', 'False']; ri = 0 if true else 1
        return mk('g4div41', grade, level, f'{f(n)} ÷ {d} = {f(shown)}. True or false?', circle_text(opts, ri), '', dict(g4='divtf', a=n, b=d, shown=shown, opts=opts),
                  read=f'{f(n)} divided by {d} equals {f(shown)}. True or false?',
                  mistakes='Did not check every place: a 0 is easy to miss.', steps=steps + [S('True.' if true else 'False.', opts[ri])],
                  say=f'Work it out, or check: {f(shown)} × {d}.', stuck='Use short division one place at a time.')
    th = rng.choice(['dates', 'pens', 'eggs'])
    return mk('g4div41', grade, level, f'A farm packs {f(n)} {th} into boxes of {d}. How many boxes?' if th != 'pens' else f'A shop packs {f(n)} pens into boxes of {d}. How many boxes?',
              dg(q), '', dict(g4='div', a=n, b=d), mistakes=f'{f(n * d)}: multiplied.', steps=[S('Boxes of ' + str(d) + ': divide.', f'{f(n)} ÷ {d}')] + steps, **common)


def g_divrem(grade, level, rng):
    sup = level == 'Support'
    if sup:
        d = rng.randint(4, 6)
        n = rng.randint(2 * d + 1, 3 * d - 1)
        q, r = divmod(n, d)
        it = mk('g4divrem', grade, level, f'{n} ÷ {d}. How many left over?', dg(r), P.rows_of(n, d), dict(g4='leftover'),
                read=f'{n} counters. Make groups of {d}. How many are left over?',
                mistakes=f'{q}: wrote the number of groups, not what is left over.', say=f'Ring each row of {d}. Count the counters not in a ring.',
                stuck='Use real counters. Make groups of ' + str(d) + ' until you cannot make another.',
                steps=[S(f'Ring groups of {d}.', f'{q} groups'), S(f'{n} ÷ {d} = {q} r {r}.', f'{r} left over')])
        it['min_h_mm'] = 20
        return it
    v = rng.random()
    d = rng.randint(3, 9)
    q = rng.randint(1000 // d + 1, 9000 // d)
    r = rng.randint(1, d - 1)
    n = q * d + r
    steps = div_steps(n, d) + [S(f'{f(n)} ÷ {d} = {f(q)} r {r}.', f'{f(q)} r {r}')]
    if v < .4:
        right = f'{f(q)} r {r}'
        w1 = f'{f(q - 1)} r {r + d}'
        w2 = f'{f(q)} r {r + 1}' if r + 1 < d else f'{f(q + 1)} r {r}'
        opts, ri = place(rng, right, [w1, w2])
        return mk('g4divrem', grade, level, f'{f(n)} ÷ {d} =', choice(opts, ri), '', dict(g4='remchoice', a=n, b=d, opts=opts),
                  mistakes=f'{w1}: the remainder {r + d} is not less than {d}.', say=f'The remainder must be less than {d}.',
                  stuck='Use short division. What is left at the end?', steps=steps)
    if v < .75:
        th, pk = rng.choice([('water bottles', 'packs'), ('dates', 'boxes'), ('eggs', 'trays')])
        left = rng.random() < .55
        pr = f'{f(n)} {th} go in {pk} of {d}. ' + (f'How many {th} are left over?' if left else f'How many {pk} are full?')
        return mk('g4divrem', grade, level, pr, dg(r if left else q), '', dict(g4='rem_r' if left else 'rem_q', a=n, b=d),
                  mistakes=(f'{f(q)}: wrote the full {pk}, not what is left.' if left else f'{f(q + 1)}: counted a {pk[:-1] if pk != "boxes" else "box"} that is not full.'),
                  say=f'{f(n)} ÷ {d}: the full {pk} and the remainder.', stuck='Use short division.', steps=steps + [S('The answer.', r if left else f(q))])
    good = rng.sample(range(1, d), 2) if d > 2 else [1]
    bad = d + rng.randint(0, 3)
    opts, ri = place(rng, str(bad), [str(x) for x in good])
    return mk('g4divrem', grade, level, f'We divide by {d}. Circle the remainder that is not possible.', circle_text(opts, ri), '', dict(g4='remimp', d=d, opts=opts),
              mistakes=f'Picked a remainder less than {d}: that one is possible.', say=f'A remainder is always less than {d}.',
              stuck=f'With {d} left over you can make 1 more group of {d}.',
              steps=[(f'The remainder must be less than {d}.', f'< {d}'), (f'{bad} is not less than {d}. Circle it.', bad)])


def g_effdiv(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    SPLIT = {4: (2, 2), 6: (2, 3), 8: (2, 4), 9: (3, 3), 12: (3, 4)}
    if sup:
        d = rng.choice([4, 6])
        a, b = SPLIT[d]
        q = rng.randint(3, 9)
        n = q * d
        pic = P.flow([str(n), f'÷ {a}', str(n // a), f'÷ {b}', '?'])
        return mk('g4effdiv', grade, level, f'{n} ÷ {d} =', dg(q), pic, dict(g4='div', a=n, b=d),
                  read=f'{n} divided by {d}. First divide by {a}, then by {b}.',
                  mistakes=f'{n // a}: stopped after ÷ {a}.', say=f'÷ {d} is ÷ {a}, then ÷ {b}.', stuck='Halve with counters, then share into ' + str(b) + ' groups.',
                  steps=[(f'{n} ÷ {a} = {n // a}.', n // a), (f'{n // a} ÷ {b} = {q}.', q)])
    if v < .45:
        d = rng.choice([4, 6, 8, 9])
        a, b = SPLIT[d]
        while True:
            q = rng.randint(14, 99)
            n = q * d
            if 100 <= n <= 999 and n % 10: break
        return mk('g4effdiv', grade, level, f'{n} ÷ {d}. Divide by {a}, then by {b}.', dg(q), '', dict(g4='div', a=n, b=d),
                  read=f'{n} divided by {d}. Divide by {a}, then divide by {b}.',
                  mistakes=f'{n // a}: stopped after ÷ {a}.', say=f'{a} × {b} = {d}, so ÷ {a} then ÷ {b} is ÷ {d}.',
                  stuck='Halve the number first. Then divide again.',
                  steps=[(f'{n} ÷ {a} = {n // a}.', n // a), (f'{n // a} ÷ {b} = {q}.', q)])
    if v < .75:
        d = rng.choice([6, 8, 9, 12])
        a, b = SPLIT[d]
        right = f'÷ {a}, then ÷ {b}'
        sums = {6: (4, 2), 8: (6, 2), 9: (4, 5), 12: (6, 6)}[d]
        prod_wrong = {6: (3, 3), 8: (4, 4), 9: (3, 6), 12: (2, 4)}[d]
        opts, ri = place(rng, right, [f'÷ {sums[0]}, then ÷ {sums[1]}', f'÷ {prod_wrong[0]}, then ÷ {prod_wrong[1]}'])
        return mk('g4effdiv', grade, level, f'Circle the way that is the same as ÷ {d}.', circle_text(opts, ri), '', dict(g4='splitd', d=d, opts=opts),
                  mistakes=f'÷ {sums[0]} then ÷ {sums[1]}: added to make {d}; the two numbers must multiply to make {d}.',
                  say=f'The two divisors multiply to make {d}.', stuck=f'Try it on {d * 4}: which way gives 4?',
                  steps=[(f'{a} × {b} = {d}.', ''), (f'Circle "{right}".', right)])
    x = rng.choice([2, 3, 4, 5, 6, 7, 8, 9]); dd = rng.choice([2, 3, 4, 5, 6])
    p = rng.choice([10, 100])
    n = x * dd
    return mk('g4effdiv', grade, level, f'{n} ÷ {dd} = {x}. So {f(n * p)} ÷ {dd} =', dg(x * p), '', dict(g4='div', a=n * p, b=dd),
              read=f'{n} divided by {dd} equals {x}. So {f(n * p)} divided by {dd} equals what?',
              mistakes=f'{x}: did not × {p}.', say=f'{f(n * p)} is {p} times {n}, so the answer is {p} times {x}.',
              stuck=f'{n} hundreds ÷ {dd} = {x} hundreds.' if p == 100 else f'{n} tens ÷ {dd} = {x} tens.',
              steps=[(f'{f(n * p)} = {n} × {p}.', ''), (f'{x} × {p} = {f(x * p)}.', f(x * p))])


def g_quickmul(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        A = rng.randint(11, 25)
        pic = P.flow([str(A), '× 100', f(A * 100), f'{MINUS} {A}', '?'])
        return mk('g4quickmul', grade, level, f'Find {A} × 99.', dg(A * 99), pic, dict(g4='mul', a=A, b=99),
                  read=f'Find {A} times 99. Times 100, then take away {A}.',
                  mistakes=f'{f(A * 100 - 1)}: took away 1, not {A}.', say=f'{A} × 99 is {A} × 100, take away one {A}.',
                  stuck=f'99 groups of {A} is 1 group less than 100 groups.',
                  steps=[(f'{A} × 100 = {f(A * 100)}.', f(A * 100)), (f'{f(A * 100)} {MINUS} {A} = {f(A * 99)}.', f(A * 99))])
    if v < .35:
        A = rng.randint(11, 59); m = rng.choice([99, 99, 999]) if A < 50 else 99
        return mk('g4quickmul', grade, level, f'{A} × {m} =', dg(A * m), '', dict(g4='mul', a=A, b=m),
                  mistakes=f'{f(A * (m + 1) - 1)}: took away 1, not {A}.', say=f'{A} × {m + 1:,}, then take away {A}.',
                  stuck=f'{m} groups of {A} is one group less than {m + 1:,} groups.',
                  steps=[(f'{A} × {m + 1:,} = {f(A * (m + 1))}.', f(A * (m + 1))), (f'{f(A * (m + 1))} {MINUS} {A} = {f(A * m)}.', f(A * m))])
    if v < .6:
        A = rng.randint(12, 59)
        true = rng.random() < .5
        x = A if true else 1
        opts = ['True', 'False']; ri = 0 if true else 1
        return mk('g4quickmul', grade, level, ns(f'{A} × 99 = {f(A * 100)} {MINUS} {x}') + '. True or false?', circle_text(opts, ri), '',
                  dict(g4='quicktf', a=A, x=x, opts=opts),
                  read=f'{A} times 99 equals {f(A * 100)} minus {x}. True or false?',
                  mistakes='× 99 takes away one whole group, not 1.', say=f'{A} × 99 is 1 group of {A} less than {A} × 100.',
                  stuck='Try a small one: 3 × 9 = 3 × 10 − 3.', steps=[(f'{A} × 99 = {f(A * 100)} {MINUS} {A}.', f(A * 99)), ('True.' if true else 'False.', opts[ri])])
    A = rng.randint(1012, 2999); B = rng.randint(12, 29)
    up = rng.random() < .6
    return mk('g4quickmul', grade, level, f'{f(A)} × {B} = {f(A * B)}. Find {f(A)} × {B + 1 if up else B - 1}.', dg(A * (B + (1 if up else -1))), '',
              dict(g4='mul', a=A, b=B + (1 if up else -1)),
              read=f'{f(A)} times {B} equals {f(A * B)}. Find {f(A)} times {B + 1 if up else B - 1}.',
              mistakes=f'{f(A * B + (1 if up else -1))}: added or took 1, not {f(A)}.', say=f'One {"more" if up else "less"} group of {f(A)}.',
              stuck='Draw a bar: one more part the same size.' if up else 'Draw a bar: take away one part.',
              steps=[(f'{"Add" if up else "Take away"} one {f(A)}.', f'{f(A * B)} {"+" if up else MINUS} {f(A)}'), ('The answer.', f(A * (B + (1 if up else -1))))])


# ================================================================ word problems
def g_muldivword(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        if v < .5:
            r = rng.randint(2, 4); c = rng.randint(5, 8)
            return mk('g4muldivword', grade, level, f'{r} boxes. {c} eggs in each box. How many eggs?', dg(r * c), P.dots(r, c, col='#f2c300'), dict(g4='dotsall'),
                      read=f'There are {r} boxes. Each row is a box with {c} eggs. How many eggs?',
                      mistakes=f'{r + c}: added.', say=f'{r} groups of {c}: multiply.', stuck='Count one row, then count on in ' + str(c) + 's.',
                      steps=[(f'{r} boxes of {c}.', f'{r} × {c}'), (f'{r} × {c} = {r * c}.', r * c)])
        k = rng.randint(2, 4); q = rng.randint(3, 7)
        return mk('g4muldivword', grade, level, f'{k} children share {k * q} stickers. Each row is 1 child. How many each?', dg(q), P.dots(k, q, col='#2e8b3e'),
                  dict(g4='dotsrow'), read=f'{k} children share {k * q} stickers equally. Each row is one child. How many stickers does each child get?',
                  mistakes=f'{k * q - k}: subtracted.', say='Share equally: divide.', stuck='Count one row.',
                  steps=[('Share: divide.', f'{k * q} ÷ {k}'), (f'{k * q} ÷ {k} = {q}.', q)])
    if v < .35:
        k = rng.randint(3, 9); n = rng.randint(12, 36)
        return mk('g4muldivword', grade, level, f'There are {k} boxes of {n} eggs. How many eggs?', dg(k * n), '', dict(g4='mul', a=n, b=k),
                  mistakes=f'{k + n}: added.', say='Equal groups: multiply.', stuck='Draw a bar model with ' + str(k) + ' equal parts.',
                  steps=[(f'{k} groups of {n}.', f'{n} × {k}'), (f'{n} × {k} = {k * n}.', k * n)])
    if v < .7:
        k = rng.randint(3, 8); q = rng.randint(12, 30)
        return mk('g4muldivword', grade, level, f'{k} children share {k * q} stickers equally. How many stickers does each child get?', dg(q), '', dict(g4='div', a=k * q, b=k),
                  mistakes=f'{k * q * k}: multiplied.', say='Share equally: divide.', stuck='Draw a bar model with ' + str(k) + ' equal parts.',
                  steps=[('Share: divide.', f'{k * q} ÷ {k}'), (f'{k * q} ÷ {k} = {q}.', q)])
    c = rng.randint(4, 8)
    n = c * rng.randint(4, 12) + rng.randint(1, c - 1)
    return mk('g4muldivword', grade, level, f'{n} children go on a trip. A car takes {c}. How many cars are needed?', dg(-(-n // c)), '', dict(g4='ceil', a=n, b=c),
              mistakes=f'{n // c}: some children have no car.', say='Divide. The children left over need one more car.',
              stuck='Draw cars and put the children in.', steps=[(f'{n} ÷ {c} = {n // c} r {n % c}.', ''), (f'{n % c} more need a car: round up.', -(-n // c))])


def g_interp(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        d = rng.randint(3, 5); q = rng.randint(2, 4); r = rng.randint(1, d - 1); n = q * d + r
        need = rng.random() < .5
        pr = f'{n} cakes. A box holds {d}. ' + ('How many boxes are needed?' if need else 'How many full boxes?')
        return mk('g4interp', grade, level, pr, dg(q + 1 if need else q), P.rows_of(n, d), dict(g4='rowsneed' if need else 'rowsfull', d=d),
                  read=f'{n} cakes. Each row is a box of {d}. ' + ('How many boxes do we need for all the cakes?' if need else 'How many boxes are full?'),
                  mistakes=(f'{q}: the last {r} cake{"s" if r > 1 else ""} need a box too.' if need else f'{q + 1}: the last box is not full.'),
                  say='Count the full rows. Do the cakes left over need a box?', stuck='Point to each row: is it full?',
                  steps=[(f'{n} ÷ {d} = {q} r {r}.', ''), ((f'{r} left over need 1 more box.' if need else 'Count only the full boxes.'), q + 1 if need else q)])
    c = rng.randint(3, 8); q = rng.randint(3, 9); r = rng.randint(1, c - 1); n = q * c + r
    if v < .4:
        return mk('g4interp', grade, level, f'{n} children. A tent sleeps {c}. How many tents are needed?', dg(q + 1), '', dict(g4='ceil', a=n, b=c),
                  mistakes=f'{q}: {r} child{"ren" if r > 1 else ""} would have no tent.', say='Everyone needs a tent: round up.', stuck='Draw the tents and fill them.',
                  steps=[(f'{n} ÷ {c} = {q} r {r}.', ''), ('Round up: 1 more tent.', q + 1)])
    if v < .75:
        th, cont = rng.choice([('eggs', 'box'), ('cookies', 'bag'), ('pencils', 'pack')])
        return mk('g4interp', grade, level, f'{n} {th}. A {cont} holds {c}. How many full {cont}{"es" if cont == "box" else "s"}?', dg(q), '', dict(g4='floor', a=n, b=c),
                  mistakes=f'{q + 1}: the last one is not full.', say='Only full ones count: drop the remainder.', stuck='Count in ' + str(c) + 's without going past ' + str(n) + '.',
                  steps=[(f'{n} ÷ {c} = {q} r {r}.', ''), ('Drop the remainder.', q)])
    said = rng.choice([q, q + 1])
    opts, ri = yes_no(rng, said == q + 1)
    q_ = f'{n} people. A van takes {c}. Tiny says {said} vans are needed. Is Tiny right?'
    who = TN.name_for_text(q_)          # the find-the-mistake character: a local name from the problem's own text
    return mk('g4interp', grade, level, q_.replace('Tiny', who), circle_text(opts, ri), '',
              dict(g4='vans', a=n, b=c, said=said, opts=opts),
              mistakes='Forgot that the people left over need a van too.' if said == q else 'Thought the extra van is not needed.',
              say=f'{n} ÷ {c} = {q} r {r}. Who rides in the last van?', stuck='Draw the vans and fill them.',
              steps=[(f'{n} ÷ {c} = {q} r {r}.', ''), (f'{r} left over need a van: {q + 1} vans.', q + 1), (opts[ri] + '.', opts[ri])])


def g_timesas(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        n1, n2 = rng.sample(['Ali', 'Sara', 'Omar', 'Noor', 'Huda'], 2)
        base_, k = rng.randint(2, 5), rng.randint(2, 4)
        pic = P.times_bars((n1, n2), base_, k, 'total')
        return mk('g4timesas', grade, level, f'{n1} has {base_}. {n2} has {k} times as many. How many does {n2} have?', dg(base_ * k), pic, dict(g4='barstotal'),
                  mistakes=f'{base_ + k}: added {k}, not {k} times.', say=f'{k} times as many: {k} parts of {base_}.', stuck='Count the parts in the long bar.',
                  steps=[(f'{n2}: {k} parts of {base_}.', f'{base_} × {k}'), (f'{base_} × {k} = {base_ * k}.', base_ * k)])
    a, b = rng.sample(range(3, 10), 2)
    p = a * b
    if v < .4:
        return mk('g4timesas', grade, level, f'{p} = {a} × {b}. {p} is ? times as many as {b}.', dg(a), '', dict(g4='div', a=p, b=b),
                  read=f'{p} equals {a} times {b}. {p} is how many times as many as {b}?',
                  mistakes=f'{b}: wrote the other number. {p - b}: found how many more.', say=f'{p} is {a} groups of {b}.', stuck=f'Count in {b}s to {p}.',
                  steps=[(f'{p} = {a} × {b}.', ''), (f'{p} is {a} times as many as {b}.', a)])
    if v < .7:
        m, k = rng.randint(3, 12), rng.randint(3, 6)
        return mk('g4timesas', grade, level, f'A small bag of rice is {m} kg. A big bag is {k} times as heavy. How heavy is the big bag?',
                  dg(m * k, 'kg'), '', dict(g4='mul', a=m, b=k),
                  mistakes=f'{m + k}: added.', say=f'{k} times as heavy: {m} × {k}.', stuck='Draw a bar for the small bag, and ' + str(k) + ' of them for the big bag.',
                  steps=[(f'{m} × {k}.', ''), (f'{m} × {k} = {m * k}.', f'{m * k} kg')])
    true = rng.random() < .5
    opts = ['True', 'False']; ri = 0 if true else 1
    stmt = f'{p} = {a} × {b} means {p} is {a} times as many as {b}.' if true else f'{p} = {a} × {b} means {p} is {a} more than {b}.'
    return mk('g4timesas', grade, level, f'True or false? {stmt}', circle_text(opts, ri), '', dict(g4='timestf', a=a, b=b, more=not true, opts=opts),
              mistakes='Mixed up "times as many" and "more than".', say=f'{a} times as many is {a} groups. {a} more is + {a}.',
              stuck=f'Check: {b} + {a} = {a + b}, but {a} × {b} = {p}.',
              steps=[(f'{a} × {b} = {p}: {a} times as many.', ''), (('True.' if true else f'{a} more than {b} is {a + b}, not {p}: false.'), opts[ri])])


def g_howmany(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        x, k = rng.randint(2, 5), rng.randint(2, 5)
        n1, n2 = rng.sample(['Ali', 'Sara', 'Omar', 'Noor', 'Huda'], 2)
        pic = P.times_bars((n1, n2), x, k, 'k')
        return mk('g4howmany', grade, level, f'{x * k} is how many times as many as {x}?', dg(k), pic, dict(g4='barsk'),
                  read=f'{n1} has {x}. {n2} has {x * k}. {x * k} is how many times as many as {x}?',
                  mistakes=f'{x * k - x}: found how many more.', say=f'How many {x}s make {x * k}?', stuck=f'Count the parts of the long bar, or count in {x}s.',
                  steps=[(f'{x * k} ÷ {x}.', ''), (f'{x * k} ÷ {x} = {k}.', k)])
    x, k = rng.randint(3, 12), rng.randint(3, 9)
    n1, n2 = rng.sample(NAMES, 2)
    if v < .3:
        th = rng.choice(['apples', 'cards', 'marbles', 'stickers'])
        return mk('g4howmany', grade, level, f'{n1} has {x} {th}. {n2} has {x * k} {th}. How many times as many does {n2} have?', dg(k), '', dict(g4='div', a=x * k, b=x),
                  mistakes=f'{x * k - x}: found how many more, not how many times as many.', say=f'{x * k} = ? × {x}. Divide.', stuck=f'Count in {x}s to {x * k}.',
                  steps=[(f'{x * k} = ? × {x}.', ''), (f'{x * k} ÷ {x} = {k}.', k)])
    if v < .55:
        return mk('g4howmany', grade, level, f'A rope is {x * k} m long. A string is {x} m long. How many times as long is the rope?', dg(k), '', dict(g4='div', a=x * k, b=x),
                  mistakes=f'{x * k - x}: found how much longer.', say=f'{x * k} ÷ {x}.', stuck=f'Count in {x}s to {x * k}.',
                  steps=[(f'{x * k} = ? × {x}.', ''), (f'{x * k} ÷ {x} = {k}.', k)])
    if v < .8:
        right = f'{k} times'
        opts, ri = place(rng, right, [f'{x * k - x} times', f'{x * k + x} times'])
        return mk('g4howmany', grade, level, f'A box holds {x} pencils. A crate holds {x * k} pencils. How many times as many does the crate hold?',
                  choice(opts, ri), '', dict(g4='timeschoice', a=x * k, b=x, opts=opts),
                  mistakes=f'{x * k - x} times: subtracted. {x * k + x} times: added.', say=f'{x * k} ÷ {x}.', stuck=f'Count in {x}s to {x * k}.',
                  steps=[(f'{x * k} ÷ {x} = {k}.', k), (f'{k} times as many.', right)])
    return mk('g4howmany', grade, level, f'{n1} has {x * k} cards. That is {k} times as many as {n2} has. How many cards does {n2} have?', dg(x), '', dict(g4='div', a=x * k, b=k),
              mistakes=f'{x * k * k}: multiplied. {x * k - k}: subtracted.', say=f'{x * k} = {k} × ?. Divide by {k}.', stuck='Draw a bar for ' + n2 + ' and ' + str(k) + ' bars for ' + n1 + '.',
              steps=[(f'{x * k} = {k} × ?.', ''), (f'{x * k} ÷ {k} = {x}.', x)])


# ================================================================ patterns
def g_grow(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        a, d = rng.randint(1, 3), rng.randint(1, 2)
        pic = P.growing(a, d, 3)
        return mk('g4grow', grade, level, 'How many squares in step 4?', dg(a + 3 * d), pic, dict(g4='growpic', n=4),
                  mistakes=f'{a + 2 * d}: copied step 3.', say=f'Each step adds {d}.', stuck='Count each step. What is added each time?',
                  steps=[('Count each step.', f'{a}, {a + d}, {a + 2 * d}'), (f'Each step adds {d}.', f'+{d}'), (f'Step 4: {a + 2 * d} + {d} = {a + 3 * d}.', a + 3 * d)])
    a, d = rng.randint(2, 5), rng.randint(2, 4)
    if v < .4:
        n = rng.choice([5, 6])
        pic = P.growing(a, d, 3)
        return mk('g4grow', grade, level, f'How many squares in step {n}?', dg(a + (n - 1) * d), pic, dict(g4='growpic', n=n),
                  mistakes=f'{a + 3 * d}: found step 4.', say=f'Each step adds {d}. Keep adding.', stuck='Make a table: step and squares.',
                  steps=[('Count the steps.', f'{a}, {a + d}, {a + 2 * d}'), (f'Each step adds {d}.', f'+{d}'),
                         (f'Keep adding {d}.', ', '.join(str(a + i * d) for i in range(3, n))), (f'Step {n} has {a + (n - 1) * d}.', a + (n - 1) * d)])
    if v < .7:
        n = 4
        right = a + 3 * d
        opts, ri = place(rng, str(right), [str(right + d), str(right - d)])
        return mk('g4grow', grade, level, f'Step 1 has {a} squares. Each step adds {d} squares. How many squares in step 4?', choice(opts, ri), '',
                  dict(g4='growchoice', a=a, d=d, n=n, opts=opts),
                  mistakes=f'{right + d}: added {d} four times. {right - d}: added {d} only twice.', say=f'Step 4 is 3 steps after step 1.', stuck='Make a table.',
                  steps=[('Step 1, 2, 3, 4.', ', '.join(str(a + i * d) for i in range(4))), (f'Step 4 has {right}.', right)])
    n = rng.randint(5, 8)
    T = a + (n - 1) * d
    return mk('g4grow', grade, level, f'Step 1 has {a} squares. Each step adds {d} squares. Which step has {T} squares?', dg(n), '', dict(g4='growstep', a=a, d=d, T=T),
              mistakes=f'{(T - a) // d}: forgot step 1.', say=f'Count up in {d}s from {a} to {T}.', stuck='Make a table: step and squares.',
              steps=[('Make a table.', ', '.join(str(a + i * d) for i in range(n))), (f'Step {n} has {T}.', n)])


PAR = ['All odd', 'All even', 'Alternate']


def parity_kind(s, a):
    if a % 2: return 'Alternate'
    return 'All even' if s % 2 == 0 else 'All odd'


def g_emerg(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        s, a = rng.randint(1, 5), rng.randint(1, 4)
        right = parity_kind(s, a)
        wrong = rng.choice([x for x in PAR if x != right])
        opts, ri = place(rng, right, [wrong])
        pic = P.track([str(s + a * i) for i in range(5)])
        return mk('g4emerg', grade, level, f'Start at {s}. Add {a}. Odd or even?', circle_text(opts, ri), pic, dict(g4='parity', s=s, a=a, opts=opts),
                  mistakes='Looked at only the first number.', say='Look at the ones digit of each number: odd or even?', stuck='Write O or E under each number.',
                  steps=[('Odd or even?', ', '.join('E' if (s + a * i) % 2 == 0 else 'O' for i in range(5))), (right + '.', right)])
    s, a = rng.randint(1, 9), rng.randint(2, 9)
    if v < .35:
        right = parity_kind(s, a)
        opts = list(PAR); ri = opts.index(right)
        return mk('g4emerg', grade, level, f'Start at {s}. Add {a}. Odd or even?', circle_text(opts, ri), '', dict(g4='parity', s=s, a=a, opts=opts),
                  mistakes='Guessed from the first number.', say=f'Adding an {"odd" if a % 2 else "even"} number {"changes" if a % 2 else "keeps"} odd or even.',
                  stuck='Write the first 5 numbers and write O or E under each.',
                  steps=[('The first numbers.', ', '.join(str(s + a * i) for i in range(5))), (right + '.', right)])
    if v < .7:
        right = s + a * rng.randint(2, 6)
        wr = set()
        while len(wr) < 2:
            w = right + rng.choice([-2, -1, 1, 2, 3]) if a > 3 else right + rng.choice([1, -1]) if a == 2 else right + rng.choice([1, 2, -1, -2])
            if w > s and (w - s) % a and w != right: wr.add(w)
        opts, ri = place(rng, str(right), [str(w) for w in sorted(wr)])
        return mk('g4emerg', grade, level, f'Start at {s}. Add {a}. Circle the number in the pattern.', circle_text(opts, ri), '', dict(g4='inpat', s=s, a=a, opts=opts),
                  mistakes='Picked a number close to the pattern, but not in it.', say=f'The pattern goes up in {a}s from {s}.', stuck='Write the pattern out.',
                  steps=[('The pattern.', ', '.join(str(s + a * i) for i in range(7))), (f'Circle {right}.', right)])
    a = rng.choice([2, 4, 5, 10]); s = rng.randint(1, a)
    yes = rng.random() < .45
    x = s + a * rng.randint(8, 15) + (0 if yes else rng.randint(1, a - 1))
    opts, ri = yes_no(rng, yes)
    feature = {2: 'odd or even', 4: 'odd or even', 5: 'the ones digit', 10: 'the ones digit'}[a]
    return mk('g4emerg', grade, level, f'Start at {s}. Add {a}. Will {x} be in the pattern?', circle_text(opts, ri), '', dict(g4='willbe', s=s, a=a, x=x, opts=opts),
              mistakes='Guessed from the size of the number.', say=f'Look at {feature} in the pattern.', stuck='Write the first numbers and look at the ones digits.',
              steps=[('The pattern.', ', '.join(str(s + a * i) for i in range(5)) + ' …'), (f'({x} − {s}) ÷ {a} = {(x - s) / a:g}.', ''), (opts[ri] + '.', opts[ri])])


GEN = {'g4mult': g_mult, 'g4fact': g_fact, 'g4comfact': g_comfact, 'g4commult': g_commult, 'g4prime': g_prime, 'g4square': g_square,
       'g4cube': g_cube, 'g4x10': g_x10, 'g4d10': g_d10, 'g4xm10': g_xm10, 'g4negcount': g_negcount, 'g4mul41': g_mul41, 'g4area': g_area,
       'g4mul22': g_mul22, 'g4mul32': g_mul32, 'g4mul42': g_mul42, 'g4shortdiv': g_shortdiv, 'g4div41': g_div41, 'g4divrem': g_divrem,
       'g4effdiv': g_effdiv, 'g4quickmul': g_quickmul, 'g4muldivword': g_muldivword, 'g4interp': g_interp, 'g4timesas': g_timesas,
       'g4howmany': g_howmany, 'g4grow': g_grow, 'g4emerg': g_emerg}


# ================================================================ solve: worked out again from calc and the picture
def _one(xs):
    return xs[0] if len(xs) == 1 else -1


def _int(s): return int(str(s).replace(',', ''))


def solve(it):
    c = it['calc']
    k = c.get('g4')
    pic = it.get('picture') or ''
    opts = c.get('opts')
    if k == 'leftover':                                   # count the counters, the full first row is one group
        rows = [int(x) for x in re.findall(r'data-row="(\d+)"', pic)]
        d = rows.count(0)
        return val(len(rows) % d)
    if k == 'mul': return val(c['a'] * c['b'])
    if k == 'div':
        q, r = divmod(c['a'], c['b'])
        return val(q) if r == 0 else 'not whole'
    if k == 'pow': return val(c['a'] ** c['e'])
    if k == 'seq':
        x, y, z = c['shown']; return val(z + (y - x))
    if k == 'mcircle': return _one([i for i, o in enumerate(opts) if _int(o) % c['m'] == 0])
    if k == 'ismult': return opts.index('Yes' if c['x'] % c['m'] == 0 else 'No')
    if k == 'between':
        ins = [x for x in range(c['lo'] + 1, c['hi']) if x % c['m'] == 0]
        return val(ins[0]) if len(ins) == 1 else 'not one'
    if k == 'arrayf':
        rows, per = P.count_dots(pic)
        assert rows == c['r'] and len(set(per)) == 1 and rows * per[0] == c['n']
        return val(c['n'] // c['r'])
    if k == 'fcircle': return _one([i for i, o in enumerate(opts) if c['n'] % _int(o) == 0])
    if k == 'missf': return val(c['p'] // c['a']) if c['p'] % c['a'] == 0 else 'not whole'
    if k == 'nfact': return val(sum(1 for d in range(1, c['n'] + 1) if c['n'] % d == 0))
    if k == 'isfact': return opts.index('Yes' if c['n'] % c['a'] == 0 else 'No')
    if k == 'comf_list':
        la, lb = P.read_lists(pic)
        return _one([i for i, o in enumerate(opts) if _int(o) in la and _int(o) in lb])
    if k == 'comf': return _one([i for i, o in enumerate(opts) if c['a'] % _int(o) == 0 and c['b'] % _int(o) == 0])
    if k == 'gcf': return val(max(d for d in range(1, min(c['a'], c['b']) + 1) if c['a'] % d == 0 and c['b'] % d == 0))
    if k == 'lcm_list':
        la, lb = P.read_lists(pic)
        both = [x for x in la if x in lb]
        return val(min(both)) if both else 'none'
    if k == 'lcm':
        x = max(c['a'], c['b'])
        while x % c['a'] or x % c['b']: x += 1
        return val(x)
    if k == 'comm': return _one([i for i, o in enumerate(opts) if _int(o) % c['a'] == 0 and _int(o) % c['b'] == 0])
    if k == 'isprime':
        n = c['n']; pr = n > 1 and all(n % d for d in range(2, n))
        if pic:
            rows, per = P.count_dots(pic)
            assert rows * per[0] == n
        return opts.index('Yes' if pr else 'No')
    if k == 'pcircle':
        pr = lambda n: n > 1 and all(n % d for d in range(2, n))
        return _one([i for i, o in enumerate(opts) if pr(_int(o)) == c['want']])
    if k == 'sqpic':
        rows, per = P.count_dots(pic)
        assert set(per) == {rows}
        return val(rows * per[0])
    if k == 'sqcircle': return _one([i for i, o in enumerate(opts) if any(j * j == _int(o) for j in range(1, 40))])
    if k == 'powchoice':
        t = val(c['a'] ** c['e']); return _one([i for i, o in enumerate(opts) if o == t])
    if k == 'issq': return opts.index('Yes' if any(j * j == c['x'] for j in range(1, 40)) else 'No')
    if k == 'cubepic':
        n = P.count_squares(pic); L = len(re.findall(r'data-layer=', pic))
        assert L * L * L == n
        return val(n)
    if k == 'cubecircle': return _one([i for i, o in enumerate(opts) if any(j ** 3 == _int(o) for j in range(1, 12))])
    if k == 'cubetf': return opts.index('True' if c['a'] * c['a'] * c['a'] == c['shown'] else 'False')
    if k == 'hops':
        n = int(re.search(r'<g data-n="(\d+)">', pic).group(1))
        kk = int(re.search(r'data-k="(\d+)"', pic).group(1))
        op = re.search(r'data-op="([^"]+)"', pic).group(1)
        if op == '×': return val(n * 10 ** kk)
        return val(n // 10 ** kk) if n % 10 ** kk == 0 else 'not whole'
    if k == 'eqcircle':
        prod = lambda o: math.prod(_int(x) for x in plain(o).split(' × '))
        return _one([i for i, o in enumerate(opts) if prod(o) == c['a'] * c['m']])
    if k == 'colmul':
        nums, rows, op = P.read_column(pic)
        assert op == '×'
        return val(nums[0] * nums[1])
    if k == 'colrows':
        nums, rows, op = P.read_column(pic)
        assert op == '×' and nums[0] * (nums[1] % 10) == rows[0] and nums[0] * (nums[1] // 10 * 10) == rows[1]
        return val(sum(rows))
    if k == 'estmul':
        u = c['unit']; r = (c['a'] + u // 2) // u * u
        return _one([i for i, o in enumerate(opts) if _int(o) == r * c['b']])
    if k == 'areapic':
        top = [int(x) for x in re.findall(r'data-top="(\d+)"', pic)]
        left = [int(x) for x in re.findall(r'data-left="(\d+)"', pic)]
        return val(sum(top) * sum(left))
    if k == 'areaparts':
        top = [int(x) for x in re.findall(r'data-top="(\d+)"', pic)]
        left = [int(x) for x in re.findall(r'data-left="(\d+)"', pic)]
        parts = [int(x) for x in re.findall(r'data-part="(\d+)"', pic)]
        assert sorted(parts) == sorted(x * y for x in top for y in left)
        return val(sum(parts))
    if k == 'areapart': return _one([i for i, o in enumerate(opts) if _int(o) == c['a'] * c['b']])
    if k == 'est2':
        ra, rb = (c['a'] + 50) // 100 * 100, (c['b'] + 5) // 10 * 10
        return _one([i for i, o in enumerate(opts) if _int(o) == ra * rb])
    if k == 'gt100k':
        prod = lambda o: _int(o.split(' × ')[0]) * _int(o.split(' × ')[1])
        return _one([i for i, o in enumerate(opts) if prod(o) > 100000])
    if k == 'busstop':
        n, d = P.read_bus_stop(pic)
        return val(n // d) if n % d == 0 else 'not whole'
    if k == 'divtf': return opts.index('True' if c['b'] * c['shown'] == c['a'] else 'False')
    if k == 'remchoice':
        q, r = c['a'] // c['b'], c['a'] % c['b']
        return _one([i for i, o in enumerate(opts) if o == f'{q:,} r {r}'])
    if k == 'rem_r': return val(c['a'] % c['b'])
    if k == 'rem_q': return val(c['a'] // c['b'])
    if k == 'remimp': return _one([i for i, o in enumerate(opts) if _int(o) >= c['d']])
    if k == 'splitd':
        def ok(o):
            x, y = [int(t) for t in re.findall(r'÷ (\d+)', o)]
            return x * y == c['d']
        return _one([i for i, o in enumerate(opts) if ok(o)])
    if k == 'quicktf': return opts.index('True' if c['a'] * 99 == c['a'] * 100 - c['x'] else 'False')
    if k == 'dotsall':
        rows, per = P.count_dots(pic); return val(sum(per))
    if k == 'dotsrow':
        rows, per = P.count_dots(pic); assert len(set(per)) == 1
        return val(per[0])
    if k == 'ceil': return val(-(-c['a'] // c['b']))
    if k == 'floor': return val(c['a'] // c['b'])
    if k in ('rowsneed', 'rowsfull'):
        n = len(re.findall(r'data-obj="', pic))
        return val(-(-n // c['d']) if k == 'rowsneed' else n // c['d'])
    if k == 'vans': return opts.index('Yes' if c['said'] == -(-c['a'] // c['b']) else 'No')
    if k == 'barstotal':
        b0 = int(re.search(r'data-base="(\d+)"', pic).group(1))
        return val(b0 * len(re.findall(r'data-seg="', pic)))
    if k == 'barsk':
        b0 = int(re.search(r'data-base="(\d+)"', pic).group(1)); tot = int(re.search(r'data-total="(\d+)"', pic).group(1))
        segs = len(re.findall(r'data-seg="', pic)) + 1
        assert b0 * segs == tot
        return val(tot // b0)
    if k == 'timestf':
        p = c['a'] * c['b']
        return opts.index('False' if c['more'] and c['b'] + c['a'] != p else 'True')
    if k == 'timeschoice':
        t = c['a'] // c['b']; return _one([i for i, o in enumerate(opts) if o == f'{t} times'])
    if k == 'growpic':
        cs = P.step_counts(pic)
        d = cs[1] - cs[0]
        assert cs[2] - cs[1] == d
        return val(cs[0] + (c['n'] - 1) * d)
    if k == 'growchoice': return _one([i for i, o in enumerate(opts) if _int(o) == c['a'] + (c['n'] - 1) * c['d']])
    if k == 'growstep':
        n, x = 1, c['a']
        while x < c['T']: x += c['d']; n += 1
        return val(n) if x == c['T'] else 'none'
    if k == 'parity':
        seq = [c['s'] + c['a'] * i for i in range(6)]
        par = {x % 2 for x in seq}
        kind = ('All even' if par == {0} else 'All odd') if len(par) == 1 else 'Alternate'
        return _one([i for i, o in enumerate(opts) if o == kind])
    if k == 'inpat': return _one([i for i, o in enumerate(opts) if _int(o) >= c['s'] and (_int(o) - c['s']) % c['a'] == 0])
    if k == 'willbe': return opts.index('Yes' if c['x'] >= c['s'] and (c['x'] - c['s']) % c['a'] == 0 else 'No')
    raise KeyError(k)
