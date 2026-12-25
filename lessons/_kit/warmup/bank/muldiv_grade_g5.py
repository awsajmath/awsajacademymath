"""Multiplication and Division bank, Grade 5 lessons (warmups-all, Phase 2, per-grade module). Contract: bank/__init__.py.

All 27 Grade 5 lessons of the bank have their own skill here (the base module's three title matches for G5, 'divide',
'times' and 'remainder', make Grade 2 and 3 items: the 10 times table and 2-digit ÷ 1-digit, so none is delegated).
Each skill follows the lesson's own method and numbers (lessons/_kit/defs/g5_*.py, WRM Year 6 Autumn Block 2, Spring
Blocks 1 and 3, and the end-of-year lessons): function machines, column addition and subtraction of big numbers, add or
multiply, factors, common factors and multiples, primes, divisibility rules, square and cube numbers, × and ÷ by 10,
100 and 1,000 with decimals, 4-digit × 2-digit, short division, division using factors, long division (with and without
a remainder, the remainder read in context), mental strategies and estimates, known facts, the order of operations,
multi-step problems, ordered pairs from two patterns, reasoning (always, sometimes, never) and a project (volume, area).

Core uses the lesson's numbers; Support uses smaller numbers, fewer words, 2 options rather than 3 where it fits, and a
picture that shows the numbers (a function machine, a place value chart, the bus stop, lists of factors or multiples,
the multiples of the divisor, a part-whole model, the grid method, arrays, cube layers, bars). Drawings:
bank/muldiv_grade_g5_pics.py (our own SVG). No money: the base bank has none, so contexts use things (seats, boxes,
eggs, cups). solve() works every answer out again from item['calc'] with its own code and, where the picture shows the
numbers, checks the picture against them.
"""
import ast
import math
import re

import tiny_names as TN
from fractions import Fraction

from .. import items as I
from . import muldiv_grade_g5_pics as P

NBSP = ' '
NAMES = ['Mariam', 'Ahmed', 'Fatima', 'Khalid', 'Noor', 'Hamad', 'Aisha', 'Omar', 'Salma', 'Yousef', 'Huda', 'Ali']

SKILLS = {
    'g5fm1': '1-step function machines: the output, the input (work backward) or the rule',
    'g5fm2': '2-step function machines: the output or the input (undo the last box first)',
    'g5bigadd': 'add or subtract big whole numbers with the column method (45,326 + 18,457)',
    'g5addmul': 'add or multiply: link two numbers by + and by ×, continue a pattern, which link is true',
    'g5cfac': 'common factors: circle the common factor, the greatest common factor',
    'g5cmul': 'common multiples: circle the common multiple, the first common multiple',
    'g5order': 'the order of operations: × and ÷ before + and −, parentheses first (6 + 4 × 5)',
    'g5div10': 'divide by 10, 100 and 1,000 (43.4 ÷ 100), with a place value chart on Support',
    'g5mul10': 'multiply by 10, 100 and 1,000 (3.12 × 100), with a place value chart on Support',
    'g5divfac': 'divide by a 2-digit number using a factor pair (390 ÷ 30: ÷ 10, then ÷ 3)',
    'g5project': 'project: volume of a box from its layers, cubes, area and packets',
    'g5factors': 'factors: the missing factor pair, how many factors, circle the one that is not a factor',
    'g5pairs': 'ordered pairs from two patterns: the missing term, which pair',
    'g5longdiv': 'long division by a 2-digit number, using the multiples of the divisor (442 ÷ 13)',
    'g5longrem': 'long division with a remainder: q r, full groups, groups needed (359 ÷ 16)',
    'g5mental': 'mental strategies and estimates: round and adjust, × 5, double and halve, best estimate',
    'g5mul42': 'multiply up to a 4-digit number by a 2-digit number; best estimate',
    'g5primes': 'primes to 100: circle the prime, the next prime, how many primes',
    'g5mixed': 'problem solving across strands: liters and ml, m and cm, a fraction of an amount, area and perimeter',
    'g5known': 'reason from known facts (7 × 6 = 42, so 0.7 × 6; 12 × 15 = 180, so 12 × 16)',
    'g5reason': 'reasoning: always, sometimes or never; the odd one out; true or false',
    'g5divrule': 'rules of divisibility for 2, 3, 4, 5, 6, 9 and 10',
    'g5short': 'short division: 4-digit ÷ 1-digit, with or without a remainder',
    'g5multi': 'multi-step word problems (rows of seats, packs, bags)',
    'g5divprob': 'problems with division: part-whole, round up or down, ÷ 20',
    'g5mulprob': 'problems with multiplication: × 99, × 5 as × 10 then halve, × 12 as × 10 and × 2',
    'g5sqcube': 'square and cube numbers (5², 3³), circle the square or cube number',
}

TITLES = {
    '1-step function machines': 'g5fm1',
    '2-step function machines': 'g5fm2',
    'Add and subtract integers': 'g5bigadd',
    'Add or multiply?': 'g5addmul',
    'Common factors': 'g5cfac',
    'Common multiples': 'g5cmul',
    'Consolidation of arithmetic': 'g5order',
    'Divide by 10, 100 and 1,000': 'g5div10',
    'Division using factors': 'g5divfac',
    'End-of-year investigation projects': 'g5project',
    'Factors': 'g5factors',
    'Form ordered pairs from corresponding terms': 'g5pairs',
    'Introduction to long division': 'g5longdiv',
    'Long division with remainders': 'g5longrem',
    'Mental calculations and estimation': 'g5mental',
    'Multiply by 10, 100 and 1,000': 'g5mul10',
    'Multiply up to a 4-digit number by a 2-digit number': 'g5mul42',
    'Primes to 100': 'g5primes',
    'Problem solving across strands': 'g5mixed',
    'Reason from known facts': 'g5known',
    'Reasoning tasks': 'g5reason',
    'Rules of divisibility': 'g5divrule',
    'Short division': 'g5short',
    'Solve multi-step problems': 'g5multi',
    'Solve problems with division': 'g5divprob',
    'Solve problems with multiplication': 'g5mulprob',
    'Square and cube numbers': 'g5sqcube',
}


def skill_of(title, grade):
    if title in TITLES: return TITLES[title]
    raise NotImplementedError(title)


def make(skill, grade, level, rng, title=''):
    return GEN[skill](grade, level, level == 'Support', rng)


# ---------------------------------------------------------------- helpers
def S(text, change=''):
    return {'text': text, 'change': str(change)}


def fmt(x):
    """a whole number with commas (6,058) or a decimal with no trailing 0s (0.434)."""
    x = Fraction(x)
    neg, x = x < 0, abs(x)
    k = 0
    while (x * 10 ** k).denominator != 1:
        k += 1
        if k > 8: raise ValueError(f'not a short decimal: {x}')
    n = int(x * 10 ** k)
    whole, frac = divmod(n, 10 ** k)
    s = f'{whole:,}' + (('.' + str(frac).rjust(k, '0')) if k else '')
    return ('-' if neg else '') + s


def dig(v): return {'type': 'digits', 'value': fmt(v)}


def choice(opts, right): return {'type': 'choice', 'options': list(opts), 'right': right}


def circle_text(opts, right):
    tot = sum(len(o) for o in opts)
    if tot > 10: return {'type': 'circle', 'options': [I.big(o, 30) for o in opts], 'right': right, 'stack': True}
    return {'type': 'circle', 'options': [I.big(o) for o in opts], 'right': right}


def place(rng, right, wrong):
    opts = [right] + list(wrong)
    if len(set(opts)) != len(opts): raise ValueError(f'repeated option {opts}')
    rng.shuffle(opts)
    return opts, opts.index(right)


def min_h(svg_s):
    """the smallest print height (mm) that keeps the picture's labels about 3.5 mm (22 units)."""
    m = re.search(r'viewBox="[-0-9.]+ [-0-9.]+ ([0-9.]+) ([0-9.]+)"', svg_s)
    w, h = (float(m.group(1)), float(m.group(2))) if m else (300, 100)
    return int(max(12, min(42, round(h * 3.5 / 22))))


def ns(t): return t.replace(' ', NBSP)


def mk(skill, grade, level, prompt, answer, picture='', read=None, mistakes='', say='', stuck='', ell='', tier2='',
       steps=(), calc=None, focus=None):
    it = I.item(skill, grade, level, prompt, answer, picture, bool(picture) if focus is None else focus, read, mistakes,
                say, stuck, calc)
    it['teacher']['ell'] = ell or 'Point to the numbers and say the question slowly. Accept pointing or a number card.'
    it['teacher']['tier2'] = tier2 or 'Use the Support paper: smaller numbers and a picture that shows them.'
    it['steps'] = [s if isinstance(s, dict) else S(*s) for s in steps]
    if picture: it['min_h_mm'] = min_h(picture)
    return it


OPS = {'+': lambda a, b: Fraction(a) + Fraction(b), '−': lambda a, b: Fraction(a) - Fraction(b),
       '×': lambda a, b: Fraction(a) * Fraction(b), '÷': lambda a, b: Fraction(a) / Fraction(b)}
UNDO = {'+': '−', '−': '+', '×': '÷', '÷': '×'}


def whole(x):
    """a Fraction that is a whole number, as an int (so calc stays JSON); anything else is an error."""
    x = Fraction(x)
    if x.denominator != 1: raise ValueError(f'not whole: {x}')
    return int(x)


def half_up(x, unit):
    return (x + unit // 2) // unit * unit


def lead_round(x):
    """round to 1 nonzero digit, halves up (2,031 -> 2,000; 25 -> 30)."""
    p = 10 ** (len(str(x)) - 1)
    return half_up(x, p)


def distinct(right, cands, n):
    """the first n candidates that differ from right and from each other."""
    out = []
    for c in cands:
        if c != right and c not in out: out.append(c)
        if len(out) == n: return out
    raise ValueError(f'not enough options for {right}: {cands}')


def ev(expr):
    """the value of a printed expression (× ÷ + − and parentheses) by Python's own order of operations."""
    src = plain(expr).replace('×', '*').replace('÷', '/').replace('−', '-').replace(',', '')
    tree = ast.parse(src, mode='eval')
    def e(n):
        if isinstance(n, ast.Expression): return e(n.body)
        if isinstance(n, ast.Constant): return Fraction(str(n.value))
        if isinstance(n, ast.BinOp):
            a, b = e(n.left), e(n.right)
            return {ast.Add: a + b, ast.Sub: a - b, ast.Mult: a * b, ast.Div: a / b if b else None}[type(n.op)]
        raise ValueError(ast.dump(n))
    return e(tree)


def plain(h): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', str(h or ''))).strip()


def factors(n): return [d for d in range(1, n + 1) if n % d == 0]


def is_prime(n): return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))


def ordinal(i): return ['1st', '2nd', '3rd', '4th', '5th', '6th'][i]


# ---------------------------------------------------------------- 1-step and 2-step function machines
def _op_pick(rng, sup, kinds='+−×÷'):
    op = rng.choice(kinds)
    if op == '+': return op, (rng.randint(3, 9) if sup else rng.choice([rng.randint(12, 99), 25 * rng.randint(2, 9), 10 * rng.randint(11, 40)]))
    if op == '−': return op, (rng.randint(2, 9) if sup else rng.choice([rng.randint(12, 99), 10 * rng.randint(2, 30)]))
    if op == '×': return op, (rng.choice([2, 3, 4, 5, 10]) if sup else rng.choice([3, 4, 6, 7, 8, 9, 11, 12, 10, 100]))
    return op, (rng.choice([2, 5, 10]) if sup else rng.choice([3, 4, 6, 7, 8, 9, 12, 10, 100]))


def _input_for(rng, sup, op, k):
    """an input that keeps every step whole and the numbers at the lesson's size."""
    if op == '÷': return k * (rng.randint(2, 10) if sup else rng.randint(6, 40 if k < 10 else 90))
    if op == '×': return rng.randint(2, 10) if sup else (rng.randint(12, 60) if k <= 12 else rng.randint(4, 90))
    if op == '−': return rng.randint(k + 4, k + 30) if sup else rng.randint(k + 20, k + 600)
    return rng.randint(5, 30) if sup else rng.randint(20, 700)


def g_fm1(grade, level, sup, rng):
    v = rng.random()
    if sup or v < .45:
        op, k = _op_pick(rng, sup)
        x = _input_for(rng, sup, op, k)
        y = whole(OPS[op](x, k))
        opp = OPS[UNDO[op]](x, k)
        return mk('g5fm1', grade, level, 'Find the output.', dig(y), P.machine([fmt(x), '?'], [f'{op} {k}']),
                  read=f'The input is {fmt(x)}. The machine does {op} {k}. Find the output.',
                  mistakes=(f'{fmt(opp)}: ' if opp.denominator == 1 and opp > 0 else '') + f'did the opposite ({UNDO[op]} {k}).',
                  say=f'Put {fmt(x)} into the machine. Do {op} {k}.', stuck=f'Write the number sentence: {fmt(x)} {op} {k} = ? (function machines).',
                  ell='Say "in" and "out". Point to the input, the machine, then the output.',
                  steps=[('Start with the input.', fmt(x)), (f'The machine does {op} {k}.', f'{fmt(x)} {op} {k}'), (f'The output is {fmt(y)}.', fmt(y))],
                  calc=dict(v='ap', x=x, ops=[[op, k]]))
    if v < .8:
        op, k = _op_pick(rng, sup)
        x = _input_for(rng, sup, op, k)
        y = whole(OPS[op](x, k))
        u = UNDO[op]
        return mk('g5fm1', grade, level, 'Find the input. Work backward.', dig(x), P.machine(['?', fmt(y)], [f'{op} {k}']),
                  read=f'The machine does {op} {k}. The output is {fmt(y)}. Find the input.',
                  mistakes=(f'{fmt(OPS[op](y, k))}: ' if OPS[op](y, k).denominator == 1 else '') + f'did {op} {k} again instead of the inverse ({u} {k}).',
                  say=f'Go backward: the inverse of {op} {k} is {u} {k}.', stuck=f'Start at the output, {fmt(y)}, and undo the machine: {fmt(y)} {u} {k} (inverse operations).',
                  ell='Say "backward". Move your finger from the output back to the input.',
                  steps=[('Start at the output.', fmt(y)), (f'Undo {op} {k}: do {u} {k}.', f'{fmt(y)} {u} {k}'), (f'The input is {fmt(x)}.', fmt(x))],
                  calc=dict(v='inv', y=y, ops=[[op, k]]))
    # the rule: two inputs and outputs, which rule fits both?
    while True:
        op, k = _op_pick(rng, False, '+×')
        if op == '×' and k > 12: continue
        xs = sorted(rng.sample(range(3, 15), 2)) if op == '×' else sorted(rng.sample(range(20, 150), 2))
        ys = [whole(OPS[op](x, k)) for x in xs]
        d0 = ys[0] - xs[0]
        w1 = f'+ {d0}' if op == '×' else (f'× {ys[0] // xs[0]}' if ys[0] % xs[0] == 0 else f'+ {k + 10}')
        w2 = f'{op} {k + 1}'
        right = f'{op} {k}'
        if len({right, w1, w2}) == 3 and w1 != right: break
    opts, ri = place(rng, right, [w1, w2])
    return mk('g5fm1', grade, level, 'Which rule fits both?', choice(opts, ri),
              P.table(('in', 'out'), [[fmt(x) for x in xs], [fmt(y) for y in ys]]),
              read=f'{fmt(xs[0])} goes in and {fmt(ys[0])} comes out. {fmt(xs[1])} goes in and {fmt(ys[1])} comes out. Which rule fits both?',
              mistakes=f'{w1}: fits the 1st pair only. {w2}: one too many.',
              say='Try each rule on both inputs.', stuck='Try the rule on the 1st input, then on the 2nd. It must work both times (function machines).',
              steps=[(f'Try {right} on {fmt(xs[0])}.', f'{fmt(xs[0])} {right} = {fmt(ys[0])}'), (f'Try {right} on {fmt(xs[1])}.', f'{fmt(xs[1])} {right} = {fmt(ys[1])}'),
                     (f'The rule is {right}.', right)],
              calc=dict(v='rule', pairs=[[x, y] for x, y in zip(xs, ys)], opts=opts), focus=True)


def g_fm2(grade, level, sup, rng):
    for _ in range(2000):
        if sup:
            mul = ('×', rng.choice([2, 3, 5, 10]))
            add = (rng.choice('+−'), rng.randint(1, 9))
            (o1, k1), (o2, k2) = (mul, add) if rng.random() < .7 else (add, mul)
            x = rng.randint(2, 9)
        else:
            a = _op_pick(rng, False, '×÷'); b_ = (rng.choice('+−'), rng.randint(2, 40))
            (o1, k1), (o2, k2) = (a, b_) if rng.random() < .55 else (b_, a)
            if k1 == 100 or k2 == 100: continue
            x = k1 * rng.randint(2, 15) if o1 == '÷' else rng.randint(3, 60)
        m = OPS[o1](x, k1)
        if m <= 0 or m.denominator != 1: continue
        y = OPS[o2](m, k2)
        if y <= 0 or y.denominator != 1 or y > (60 if sup else 999): continue
        m, y = int(m), int(y)
        break
    ops = [f'{o1} {k1}', f'{o2} {k2}']
    if sup or rng.random() < .55:
        return mk('g5fm2', grade, level, 'Find the output.', dig(y), P.machine([fmt(x), None, '?'], ops),
                  read=f'The input is {x}. The machine does {o1} {k1}, then {o2} {k2}. Find the output.',
                  mistakes=f'{m}: stopped after the 1st box. Did the boxes in the wrong order.',
                  say='Do the 1st box, then the 2nd box.', stuck=f'Write it in 2 steps: {x} {o1} {k1} = ?, then ? {o2} {k2} = ? (2-step function machines).',
                  ell='Say "first" and "then". Point to each box in turn.',
                  steps=[(f'1st box: {o1} {k1}.', f'{x} {o1} {k1} = {m}'), (f'2nd box: {o2} {k2}.', f'{m} {o2} {k2} = {y}'), (f'The output is {y}.', y)],
                  calc=dict(v='ap', x=x, ops=[[o1, k1], [o2, k2]]))
    u1, u2 = UNDO[o1], UNDO[o2]
    return mk('g5fm2', grade, level, 'Work backward. Find the input.', dig(x), P.machine(['?', None, fmt(y)], ops),
              read=f'The machine does {o1} {k1}, then {o2} {k2}. The output is {y}. Find the input. Undo the last box first.',
              mistakes=f'Undid the 1st box first, or did the boxes again instead of the inverse.',
              say=f'Start at {y}. Undo {o2} {k2} first, then undo {o1} {k1}.', stuck=f'Work backward one box at a time: {y} {u2} {k2}, then {u1} {k1} (inverse operations).',
              ell='Say "backward". Move your finger from the output to the input.',
              steps=[(f'Undo the 2nd box: {u2} {k2}.', f'{y} {u2} {k2} = {m}'), (f'Undo the 1st box: {u1} {k1}.', f'{m} {u1} {k1} = {x}'), (f'The input is {x}.', x)],
              calc=dict(v='inv', y=y, ops=[[o1, k1], [o2, k2]]))


# ---------------------------------------------------------------- big whole numbers: column addition and subtraction
def _cols(n): return [int(c) for c in reversed(str(n))]


def no_exchange(a, b, op):
    """the answer with every exchange missed: each column on its own (+: the ones digit only; −: small from big)."""
    A, B = _cols(a), _cols(b)
    out = []
    for i in range(max(len(A), len(B))):
        x, y = (A[i] if i < len(A) else 0), (B[i] if i < len(B) else 0)
        out.append((x + y) % 10 if op == '+' else abs(x - y))
    return int(''.join(map(str, reversed(out))))


def n_exchanges(a, b, op):
    A, B = _cols(a), _cols(b)
    c, n = 0, 0
    for i in range(max(len(A), len(B))):
        x, y = (A[i] if i < len(A) else 0), (B[i] if i < len(B) else 0)
        if op == '+': c = 1 if x + y + c >= 10 else 0
        else: c = 1 if x - c < y else 0
        n += c
    return n


def g_bigadd(grade, level, sup, rng):
    op = rng.choice('+−')
    lo, hi = ((1001, 8999), (101, 999)) if sup else ((10001, 899999), (1001, 99999))
    for _ in range(5000):
        a, b = rng.randint(*lo), rng.randint(*hi)
        if op == '−' and b >= a: a, b = b, a
        if op == '−' and a - b < (100 if sup else 2000): continue
        if op == '+' and a + b > (9999 if sup else 999999): continue
        ne = n_exchanges(a, b, op)
        if (sup and ne == 1) or (not sup and 1 <= ne <= 3): break
    r = a + b if op == '+' else a - b
    word = 'Add' if op == '+' else 'Subtract'
    ne_ans = no_exchange(a, b, op)
    v = rng.random()
    if sup or v < .6:
        return mk('g5bigadd', grade, level, ns(f'{fmt(a)} {op} {fmt(b)} ='), dig(r), P.column(a, b, op) if sup else '',
                  read=f'{fmt(a)} {"plus" if op == "+" else "minus"} {fmt(b)} equals what?',
                  mistakes=f'{fmt(ne_ans)}: missed the exchange. A slip: the digits not lined up ones under ones.',
                  say=f'{word} one column at a time, from the ones. {"Exchange 10 for 1 in the next column." if op == "+" else "Exchange when the top digit is too small."}',
                  stuck=f'Write the numbers in columns, ones under ones, on squared paper (column {"addition" if op == "+" else "subtraction"}).',
                  ell='Say "ones, tens, hundreds". Point to each column as you go.',
                  steps=[('Line up the columns: ones under ones.', f'{fmt(a)} {op} {fmt(b)}'),
                         (f'{word} from the ones. Exchange where you need to.', f'{ne} exchange{"s" if ne > 1 else ""}'), (f'The answer is {fmt(r)}.', fmt(r))],
                  calc=dict(v='expr', e=f'{a} {op} {b}', pic='col' if sup else None, a=a, b=b), focus=sup)
    w2 = r + rng.choice([10, 100, 1000]) * rng.choice([-1, 1])
    opts, ri = place(rng, fmt(r), distinct(fmt(r), [fmt(ne_ans), fmt(w2), fmt(r + 1000), fmt(r - 100)], 2))
    return mk('g5bigadd', grade, level, ns(f'{fmt(a)} {op} {fmt(b)} =') + ' Circle the answer.', choice(opts, ri),
              read=f'{fmt(a)} {"plus" if op == "+" else "minus"} {fmt(b)}. Which is the answer?',
              mistakes=f'{fmt(ne_ans)}: missed the exchange. {fmt(w2)}: a slip in one column.',
              say='Work it out in columns, then find it.', stuck='Write the column method, then check with the inverse (column methods).',
              steps=[('Line up the columns.', f'{fmt(a)} {op} {fmt(b)}'), (f'{word} from the ones.', fmt(r)), (f'Circle {fmt(r)}.', fmt(r))],
              calc=dict(v='expr_c', e=f'{a} {op} {b}', opts=opts), focus=False)


# ---------------------------------------------------------------- add or multiply?
def g_addmul(grade, level, sup, rng):
    v = rng.random()
    if sup and v < .6:
        a, k = rng.randint(2, 6), rng.randint(2, 5)
        b = a * k
        return mk('g5addmul', grade, level, ns(f'{a} × ? = {b}'), dig(k), P.bar_times(a, k),
                  read=f'Link {a} and {b} by multiplying. {a} times what equals {b}?',
                  mistakes=f'{b - a}: found the link by adding, not multiplying.', say=f'How many {a}s make {b}? Count the parts.',
                  stuck=f'Build {b} as towers of {a} cubes and count the towers (multiplicative links).',
                  ell='Say "times". Point to each part of the long bar.',
                  steps=[(f'Each part is {a}.', a), (f'Count the parts that make {b}.', f'{k} parts'), (f'{a} × {k} = {b}.', k)],
                  calc=dict(v='link', a=a, b=b, how='×', pic='bar'))
    if sup or v < .3:
        op = rng.choice('+×')
        s, k = (rng.randint(1, 6), rng.randint(2, 5)) if op == '+' else (rng.randint(1, 5), 2 if sup else rng.choice([2, 3]))
        if not sup: s, k = (rng.randint(3, 40), rng.randint(4, 25)) if op == '+' else (rng.randint(2, 9), rng.choice([2, 3, 4, 5]))
        seq = [s]
        for _ in range(3): seq.append(whole(OPS[op](seq[-1], k)))
        nxt = whole(OPS[op](seq[-1], k))
        return mk('g5addmul', grade, level, ns(f'Rule: {op} {k}.') + ' ' + ', '.join(fmt(x) for x in seq) + ', ?', dig(nxt),
                  P.machine([fmt(seq[-1]), '?'], [f'{op} {k}']) if sup else '',
                  read=f'The rule is {op} {k}. ' + ', '.join(fmt(x) for x in seq) + '. What comes next?',
                  mistakes=f'{fmt(seq[-1] + (seq[-1] - seq[-2]) if op == "×" else seq[-1] * k)}: used the other kind of step.',
                  say=f'Do {op} {k} to the last number.', stuck=f'Check the rule on the first two numbers, then use it on the last one (sequences).',
                  steps=[(f'Check: {seq[0]} {op} {k} = {seq[1]}.', seq[1]), (f'Do {op} {k} to {fmt(seq[-1])}.', f'{fmt(seq[-1])} {op} {k}'), (f'Next is {fmt(nxt)}.', fmt(nxt))],
                  calc=dict(v='seq', seq=seq, op=op, k=k), focus=False)
    a, k = rng.randint(3, 12), rng.randint(3, 9)
    b = a * k
    if v < .55:
        how = rng.choice('+×')
        ans = b - a if how == '+' else k
        return mk('g5addmul', grade, level, ns(f'Link {a} and {b}. {a} {how} ? = {b}'), dig(ans),
                  read=f'Link {a} and {b} by {"adding" if how == "+" else "multiplying"}. {a} {"plus" if how == "+" else "times"} what equals {b}?',
                  mistakes=f'{k if how == "+" else b - a}: found the other link ({"×" if how == "+" else "+"}).',
                  say='Adding: find the difference. Multiplying: how many times bigger?', stuck=f'Draw 2 bars for {a} and {b}: compare the gap and the number of parts.',
                  steps=[(f'{"Find the difference." if how == "+" else "How many " + str(a) + "s make " + str(b) + "?"}', f'{b} − {a}' if how == '+' else f'{b} ÷ {a}'),
                         (f'{a} {how} {ans} = {b}.', ans), (f'The missing number is {ans}.', ans)],
                  calc=dict(v='link', a=a, b=b, how=how), focus=False)
    right = f'{b} is {k} times {a}'
    w1 = f'{b} is {k} more than {a}'
    w2 = f'{b} is {k + 1} times {a}' if rng.random() < .5 else f'{b} is {b - a + 1} more than {a}'
    opts, ri = place(rng, right, [w1, w2])
    return mk('g5addmul', grade, level, f'Which is true for {a} and {b}?', choice(opts, ri),
              mistakes=f'"{w1}": mixed up "times" and "more than".', say=f'Times: {a} × ? = {b}. More than: {a} + ? = {b}.',
              stuck=f'Work out both links: {b} − {a} and {b} ÷ {a} (add or multiply).',
              steps=[(f'{b} − {a} = {b - a}.', f'{b - a} more'), (f'{b} ÷ {a} = {k}.', f'{k} times'), ('Circle the true one.', right)],
              calc=dict(v='linktrue', a=a, b=b, opts=opts), focus=False)


# ---------------------------------------------------------------- common factors, common multiples
def g_cfac(grade, level, sup, rng):
    for _ in range(2000):
        if sup:
            g = rng.choice([2, 3, 4]); m, n = rng.sample(range(2, 6), 2); a, b = g * m, g * n
            if a > 20 or b > 20: continue
        else:
            g = rng.choice([2, 3, 4, 5, 6, 7, 8]); m, n = rng.sample(range(2, 10), 2); a, b = g * m, g * n
            if a > 72 or b > 72 or math.gcd(m, n) != 1: continue
        fa, fb = set(factors(a)), set(factors(b))
        com = sorted((fa & fb) - {1})
        only = sorted((fa ^ fb) - {a, b} if not sup else (fa ^ fb))
        if not com or len(only) < 2: continue
        break
    a, b = sorted((a, b))
    v = rng.random()
    if sup or v < .6:
        right = rng.choice(com)
        wrong = rng.sample(only, 1 if sup else 2)
        opts, ri = place(rng, str(right), [str(w) for w in wrong])
        pic = P.lists([(f'{a}:', factors(a)), (f'{b}:', factors(b))]) if sup else ''
        return mk('g5cfac', grade, level, f'Circle the common factor of {a} and {b}.', circle_text(opts, ri), pic,
                  mistakes='Picked a factor of only one of the numbers.', say='A common factor is in both lists.',
                  stuck=f'List the factor pairs of {a}, then of {b}, and ring the numbers in both lists (common factors).',
                  ell='Say "common: in both". Point to a number in both lists.',
                  steps=[(f'Factors of {a}.', ', '.join(map(str, factors(a)))), (f'Factors of {b}.', ', '.join(map(str, factors(b)))), (f'{right} is in both. Circle it.', right)],
                  calc=dict(v='cfac_c', a=a, b=b, opts=opts, pic='lists' if sup else None), focus=sup)
    gcf = max(com)
    return mk('g5cfac', grade, level, f'The greatest common factor of {a} and {b} =', dig(gcf),
              read=f'What is the greatest common factor of {a} and {b}?',
              mistakes=f'{min(com)}: a common factor, but not the greatest. {a * b // gcf}: a common multiple, not a factor.',
              say='List the factors of both. Find the greatest number in both lists.', stuck=f'List the factors of {a} and of {b} in order and ring the ones in both (common factors).',
              steps=[(f'Factors of {a}.', ', '.join(map(str, factors(a)))), (f'Factors of {b}.', ', '.join(map(str, factors(b)))),
                     (f'Common factors: {", ".join(map(str, [1] + com))}.', f'greatest {gcf}')],
              calc=dict(v='gcf', a=a, b=b), focus=False)


def g_cmul(grade, level, sup, rng):
    pairs = [(2, 3), (2, 5), (3, 4), (3, 5), (4, 5), (2, 7)] if sup else [(4, 6), (6, 8), (6, 9), (4, 10), (3, 8), (5, 6), (4, 9), (6, 10), (8, 12), (5, 7)]
    a, b = rng.choice(pairs)
    lcm = a * b // math.gcd(a, b)
    v = rng.random()
    if sup or v < .6:
        if sup:
            la, lb = [a * i for i in range(1, 9)], [b * i for i in range(1, 9)]
            right = rng.choice(sorted(set(la) & set(lb)))
            cand = [w for w in sorted(set(la) ^ set(lb)) if (w % a == 0) != (w % b == 0)]
        else:
            right = rng.choice([lcm * i for i in range(1, 100 // lcm + 1)])
            cand = [x for x in range(a, 101) if (x % a == 0) != (x % b == 0)]
        near = [x for x in cand if abs(x - right) <= (12 if sup else 30)]
        wrong = rng.sample(near if len(near) >= 2 else cand, 1 if sup else 2)
        opts, ri = place(rng, str(right), [str(w) for w in wrong])
        pic = P.lists([(f'{a}s:', la), (f'{b}s:', lb)]) if sup else ''
        return mk('g5cmul', grade, level, f'Circle the common multiple of {a} and {b}.', circle_text(opts, ri), pic,
                  mistakes=f'Picked a multiple of only {a} or only {b}.', say=f'A common multiple is in the {a}s count AND the {b}s count.',
                  stuck=f'Count in {a}s and in {b}s and ring the numbers in both lists (common multiples).',
                  ell='Say "common: in both". Point to a number in both lists.',
                  steps=[(f'Multiples of {a}.', ', '.join(str(a * i) for i in range(1, 7)) + ' …'), (f'Multiples of {b}.', ', '.join(str(b * i) for i in range(1, 6)) + ' …'),
                         (f'{right} is in both. Circle it.', right)],
                  calc=dict(v='cmul_c', a=a, b=b, opts=opts), focus=sup)
    return mk('g5cmul', grade, level, f'The first common multiple of {a} and {b} =', dig(lcm),
              read=f'What is the first common multiple of {a} and {b}?',
              mistakes=f'{a * b}: multiplied, but there is a smaller common multiple.' if a * b != lcm else f'{lcm * 2}: a common multiple, but not the first.',
              say=f'Count in {b}s. Stop at the first number that is also in the {a}s count.', stuck=f'Write the {a}s and the {b}s in two rows and find the first number in both (common multiples).',
              steps=[(f'Count in {b}s.', ', '.join(str(b * i) for i in range(1, lcm // b + 1))), (f'Is it in the {a}s count?', f'{lcm} ÷ {a} = {lcm // a}'), (f'The first common multiple is {lcm}.', lcm)],
              calc=dict(v='lcm', a=a, b=b), focus=False)


# ---------------------------------------------------------------- order of operations
def g_order(grade, level, sup, rng):
    for _ in range(500):
        if sup:
            a, b, c = rng.randint(2, 9), rng.randint(2, 5), rng.randint(2, 5)
            form = rng.choice(['a + b × c', '(a + b) × c', 'c × (a + b)'])
        else:
            a, b, c = rng.randint(3, 30), rng.randint(2, 12), rng.randint(2, 9)
            form = rng.choice(['a + b × c', 'a − b × c', '(a + b) × c', '(a − b) × c', 'a + b ÷ c', 'a × (b + c)', 'a − b ÷ c'])
            if 'b ÷ c' in form: b = c * rng.randint(2, 9)
        e = form.replace('a', str(a)).replace('b', str(b)).replace('c', str(c))
        right = ev(e)
        ltr = ev(re.sub(r'[()]', '', e)) if '(' in e else _left_to_right(e)
        if right <= 0 or right.denominator != 1 or ltr == right or ltr <= 0 or ltr.denominator != 1: continue
        break
    right, ltr = int(right), int(ltr)
    first = re.search(r'\(([^)]*)\)', e).group(1) if '(' in e else re.search(r'\d+ [×÷] \d+', e).group(0)
    steps = [(f'Do {"the parentheses" if "(" in e else "× or ÷"} first.', f'{first} = {fmt(ev(first))}'), ('Then do the rest.', f'{e} = {right}'), (f'The answer is {right}.', right)]
    if sup or rng.random() < .4:
        slips = [right + s * c for s in rng.sample([-2, -1, 1, 2], 4)] + [right + 10, right + 20]
        wrong = distinct(str(right), [str(ltr)] + [str(s) for s in slips if s > 0], 1 if sup else 2)
        opts, ri = place(rng, str(right), wrong)
        return mk('g5order', grade, level, ns(f'{e} =') + ' Circle the answer.', choice(opts, ri), _ring_expr(e, first) if sup else '',
                  read=f'{e}. Which is the answer?',
                  mistakes=f'{ltr}: worked from left to right; {"brackets" if "(" in e else "× and ÷"} come first.',
                  say=f'{"Parentheses first." if "(" in e else "Multiply or divide first, then add or subtract."}',
                  stuck='Ring the part to do first, work it out, and write the new, shorter number sentence (the order of operations).',
                  ell='Say "first" and "then". Point to the part we do first.',
                  steps=steps, calc=dict(v='expr_c', e=e, opts=opts), focus=False)
    return mk('g5order', grade, level, ns(f'{e} ='), dig(right), read=f'{e} equals what?',
              mistakes=f'{ltr}: worked from left to right; {"brackets" if "(" in e else "× and ÷"} come first.',
              say=f'{"Parentheses first." if "(" in e else "Multiply or divide first, then add or subtract."}',
              stuck='Ring the part to do first and work it out, then do the rest (the order of operations).',
              steps=steps, calc=dict(v='expr', e=e), focus=False)


def _ring_expr(e, first):
    """the number sentence in cells, the part to do first ringed in red (parentheses, or the × or ÷)."""
    toks = re.findall(r'\d+|[()+−×÷]', e)
    ftoks = re.findall(r'\d+|[()+−×÷]', first)
    if '(' in e: ftoks = ['('] + ftoks + [')']
    start = next(i for i in range(len(toks)) if toks[i:i + len(ftoks)] == ftoks)
    ws = [18 * len(t) + 12 if t.isdigit() else 16 if t in '()' else 34 for t in toks]
    x, b, xs = 10, '', []
    for t, w in zip(toks, ws):
        xs.append(x); b += P.text(x + w / 2, 47, t, 30); x += w
    x0, x1 = xs[start] - 4, xs[start + len(ftoks) - 1] + ws[start + len(ftoks) - 1] + 4
    b = f'<rect x="{x0}" y="10" width="{x1 - x0}" height="50" rx="22" fill="none" stroke="#c0392b" stroke-width="3"/>' + b
    return P._svg(x + 10, 70, b)


def _left_to_right(e):
    toks = e.split()
    acc = Fraction(int(toks[0]))
    for i in range(1, len(toks), 2):
        acc = OPS[toks[i]](acc, Fraction(int(toks[i + 1])))
    return acc


# ---------------------------------------------------------------- × and ÷ by 10, 100, 1,000
def _dec(rng, dp, lo, hi):
    """a number with dp decimal places between lo and hi, its last digit not 0."""
    while True:
        n = rng.randint(lo * 10 ** dp, hi * 10 ** dp)
        if n % 10: return Fraction(n, 10 ** dp)


def _digits_of(x):
    """{place: digit} of a short decimal (place 0 = ones, -1 = tenths)."""
    s = fmt(x).replace(',', '')
    w, _, f = s.partition('.')
    out = {}
    for i, ch in enumerate(reversed(w)):
        if w != '0' or i: out[i] = ch
    if w == '0': out[0] = '0'
    for i, ch in enumerate(f): out[-(i + 1)] = ch
    return out


def _places(*xs):
    ps = set()
    for x in xs: ps |= set(_digits_of(x))
    hi, lo = max(ps | {0}), min(ps | {0, -1})
    return [p for p, _ in P.PLACES if lo <= p <= hi]


def _pow_word(m): return {10: '1 place', 100: '2 places', 1000: '3 places'}[m]


def g_pow10(grade, level, sup, rng, op):
    sk = 'g5mul10' if op == '×' else 'g5div10'
    side = 'left' if op == '×' else 'right'
    v = rng.random()
    if sup:
        m = rng.choice([10, 100])
        x = _dec(rng, 1, 1, 9) if op == '×' else Fraction(rng.choice([rng.randint(11, 99), 10 * rng.randint(11, 99) + rng.randint(1, 9)]))
        if op == '÷' and m == 100 and x < 100: m = 10
    else:
        m = rng.choice([10, 100, 1000])
        if op == '×': x = _dec(rng, rng.choice([1, 2, 2, 3]), 0, 9)
        else: x = rng.choice([Fraction(rng.randint(11, 999)), _dec(rng, 1, 1, 99)])
    y = x * m if op == '×' else x / m
    if fmt(y).count('.') and len(fmt(y).split('.')[1]) > 3: y = x * 10 if op == '×' else x / 10; m = 10
    if not sup and v < .3:
        right = fmt(m)
        opts, ri = place(rng, right, [fmt(w) for w in (10, 100, 1000) if w != m])
        return mk(sk, grade, level, ns(f'{fmt(x)} {op} ? = {fmt(y)}'), choice(opts, ri),
                  read=f'{fmt(x)} {"times" if op == "×" else "divided by"} what equals {fmt(y)}?',
                  mistakes='Counted the zeros in the answer, not how many places the digits moved.',
                  say=f'How many places did the digits move to the {side}?', stuck=f'Write both numbers in a place value chart and count the places the digits move ({"multiply" if op == "×" else "divide"} by 10, 100, 1,000).',
                  steps=[('Find the same digits in both numbers.', f'{fmt(x)} → {fmt(y)}'), (f'They move {_pow_word(m)} to the {side}.', _pow_word(m)), (f'{op} {fmt(m)}.', fmt(m))],
                  calc=dict(v='powmiss', x=str(x), y=str(y), op=op, opts=opts), focus=False)
    pic = P.pv_chart(_digits_of(x), _places(x, y), f'{op} {fmt(m)}') if sup else ''
    slip = fmt(x * m / 10) if op == '×' else fmt(x / m * 10)            # moved one place too few
    wrong_zero = (fmt(x) + '0' * (len(str(m)) - 1) + ' or ' if op == '×' and x.denominator != 1 else '') + slip
    return mk(sk, grade, level, ns(f'{fmt(x)} {op} {fmt(m)} ='), dig(y), pic,
              read=f'{fmt(x)} {"times" if op == "×" else "divided by"} {fmt(m)} equals what?',
              mistakes=f'{wrong_zero}: added 0s, or moved too few places; the digits move {_pow_word(m)} to the {side}.',
              say=f'{op} {fmt(m)}: every digit moves {_pow_word(m)} to the {side}.',
              stuck=f'Write {fmt(x)} in a place value chart and move each digit {_pow_word(m)} to the {side} ({"multiply" if op == "×" else "divide"} by 10, 100, 1,000).',
              ell=f'Say "{side}". Move your finger {_pow_word(m)} to the {side} on the chart.',
              steps=[(f'Write {fmt(x)} in the chart.', fmt(x)), (f'Move every digit {_pow_word(m)} to the {side}.', f'{op} {fmt(m)}'), (f'{fmt(x)} {op} {fmt(m)} = {fmt(y)}.', fmt(y))],
              calc=dict(v='pow', x=str(x), m=m, op=op, pic='pv' if sup else None), focus=sup)


def g_mul10(grade, level, sup, rng): return g_pow10(grade, level, sup, rng, '×')


def g_div10(grade, level, sup, rng): return g_pow10(grade, level, sup, rng, '÷')


# ---------------------------------------------------------------- division using factors
FPAIRS = {12: (3, 4), 14: (2, 7), 15: (3, 5), 16: (4, 4), 18: (3, 6), 20: (10, 2), 21: (3, 7), 24: (4, 6), 25: (5, 5),
          27: (3, 9), 28: (4, 7), 30: (10, 3), 32: (4, 8), 35: (5, 7), 36: (6, 6), 40: (10, 4), 45: (5, 9), 50: (10, 5), 60: (10, 6)}


def g_divfac(grade, level, sup, rng):
    if sup:
        d = rng.choice([20, 30, 40, 50]); q = rng.randint(2, 9)
    else:
        d = rng.choice(list(FPAIRS)); q = rng.randint(11, 40) if d < 20 else rng.randint(6, 30)
    f1, f2 = FPAIRS[d]
    n = d * q
    mid = n // f1
    v = rng.random()
    if not sup and v < .35:
        right = f'÷ {f1}, then ÷ {f2}'
        s1 = d - f2
        w1 = f'÷ {s1}, then ÷ {f2}'                                       # adds to d, does not multiply to it
        w2 = f'÷ {f1}, then ÷ {f2 + 1}' if f2 + 1 != f1 else f'÷ {f1 + 1}, then ÷ {f2}'
        opts, ri = place(rng, right, [w1, w2])
        return mk('g5divfac', grade, level, f'Which way finds {fmt(n)}{NBSP}÷{NBSP}{d}?', choice(opts, ri),
                  read=f'Which way finds {fmt(n)} divided by {d}?',
                  mistakes=f'{w1}: {s1} + {f2} = {d}, but the two numbers must multiply to {d}.',
                  say=f'The two numbers must multiply to make {d}.', stuck=f'List the factor pairs of {d} (division using factors).',
                  steps=[(f'Factor pairs of {d}.', f'{f1} × {f2} = {d}'), (f'{fmt(n)} ÷ {f1} = {fmt(mid)}, then ÷ {f2} = {q}.', q), (f'Circle {right}.', right)],
                  calc=dict(v='fway', d=d, opts=opts), focus=False)
    pic = P.machine([fmt(n), fmt(mid), '?'], [f'÷ {f1}', f'÷ {f2}']) if sup else ''
    return mk('g5divfac', grade, level, ns(f'{fmt(n)} ÷ {d} =') + ('' if sup else f' Use {f1} × {f2} = {d}.'), dig(q), pic,
              read=f'{fmt(n)} divided by {d} equals what? {d} is {f1} times {f2}.',
              mistakes=f'{fmt(mid)}: divided by {f1} only and stopped.',
              say=f'Divide by {f1}, then divide by {f2}.', stuck=f'Divide in 2 steps: {fmt(n)} ÷ {f1} = {fmt(mid)}, then ÷ {f2} (division using factors).',
              ell='Say "then". Point to each step of the chain.',
              steps=[(f'{d} = {f1} × {f2}.', f'÷ {f1}, then ÷ {f2}'), (f'{fmt(n)} ÷ {f1} = {fmt(mid)}.', fmt(mid)), (f'{fmt(mid)} ÷ {f2} = {q}.', q)],
              calc=dict(v='div', a=n, b=d, pic='chain' if sup else None), focus=sup)


# ---------------------------------------------------------------- long division (2-digit divisor)
def g_longdiv(grade, level, sup, rng):
    if sup:
        d = rng.randint(11, 15); q = rng.randint(11, 19)
    else:
        d = rng.choice([x for x in range(11, 35) if x % 10]); q = rng.randint(12, 79)
        if rng.random() < .25: q = rng.randint(101, 199)
    n = d * q
    if n > 9999: q = 9999 // d; n = d * q
    v = rng.random()
    if not sup and v < .3:
        claim = rng.choice([q, q, q + 1, q - 1, q + 10])
        opts = ['True', 'False']
        ri = 0 if claim == q else 1
        q_ = f'Tiny says {fmt(n)}{NBSP}÷{NBSP}{d}{NBSP}={NBSP}{claim}. True or false?'
        who = TN.name_for_text(q_)      # the find-the-mistake character: a local name from the problem's own text
        return mk('g5longdiv', grade, level, q_.replace('Tiny', who), choice(opts, ri),
                  read=f'{who} says {fmt(n)} divided by {d} equals {claim}. Is {who} right?',
                  mistakes='Guessed. Check with the inverse: multiply back.', say=f'Check: {claim} × {d}. Is it {fmt(n)}?',
                  stuck=f'Multiply {claim} × {d} with the column method and compare with {fmt(n)} (inverse operations).',
                  steps=[('Multiply back.', f'{claim} × {d} = {fmt(claim * d)}'), (f'Is it {fmt(n)}?', 'yes' if ri == 0 else 'no'), (f'Circle {opts[ri]}.', opts[ri])],
                  calc=dict(v='tfdiv', a=n, b=d, claim=claim, opts=opts), focus=False)
    pic = P.multiples(d, 10) if sup or rng.random() < .6 else ''
    return mk('g5longdiv', grade, level, ns(f'{fmt(n)} ÷ {d} ='), dig(q), pic,
              read=f'Divide {fmt(n)} by {d}. Use the multiples of {d}.',
              mistakes=f'{q - 1} or {q + 1}: a slip with the multiples of {d}. {fmt(n // 10)}: divided by 10, not {d}.',
              say=f'Use the multiples of {d}. How many {d}s fit into each part?',
              stuck=f'Write the multiples of {d} first, then take away {d} × 10 as many times as you can (long division).',
              ell=f'Say "{d} times". Point to the multiples of {d}.',
              steps=[(f'Take away {d} × {q // 10 * 10}.', f'{fmt(n)} − {fmt(d * (q // 10 * 10))} = {fmt(n - d * (q // 10 * 10))}'),
                     (f'Take away {d} × {q % 10}.', f'{fmt(n - d * (q // 10 * 10))} − {fmt(d * (q % 10))} = 0'),
                     (f'{q // 10 * 10} + {q % 10} = {q}.', q)],
              calc=dict(v='div', a=n, b=d, pic='mult' if pic else None), focus=bool(pic))


def g_longrem(grade, level, sup, rng):
    if sup:
        d = rng.randint(11, 15); q = rng.randint(2, 4); r = rng.randint(1, d - 1)
    else:
        d = rng.choice([x for x in range(12, 26) if x % 10]); q = rng.randint(12, 59); r = rng.randint(1, d - 1)
    n = d * q + r
    v = rng.random()
    if sup:
        ask = rng.choice(['q', 'r'])
        ans = q if ask == 'q' else r
        return mk('g5longrem', grade, level, ns(f'{n} ÷ {d}.') + (' Full groups =' if ask == 'q' else ' Remainder ='), dig(ans),
                  P.multiples(d, q + 1),
                  read=f'{n} divided by {d}. ' + ('How many full groups of ' + str(d) + '?' if ask == 'q' else 'What is left over?'),
                  mistakes=(f'{q + 1}: counted a group that is not full.' if ask == 'q' else f'{q}: wrote the groups, not the remainder.'),
                  say=f'Find the biggest multiple of {d} that is not more than {n}.', stuck=f'Point to the multiples of {d} up to {n}; what is left is the remainder (remainders).',
                  ell=f'Say "{d} times". Point to the multiple of {d} just below {n}.',
                  steps=[(f'The biggest multiple of {d} up to {n}.', f'{q} × {d} = {q * d}'), ('What is left?', f'{n} − {q * d} = {r}'), (f'{n} ÷ {d} = {q} r {r}.', ans)],
                  calc=dict(v='quot' if ask == 'q' else 'rem', a=n, b=d, pic='mult'))
    if v < .4:
        right = f'{q} r {r}'
        w1 = f'{q - 1} r {r + d}'
        w2 = f'{q} r {r + 1}' if r + 1 < d else f'{q} r {r - 1}'
        opts, ri = place(rng, right, [w1, w2])
        return mk('g5longrem', grade, level, ns(f'{n} ÷ {d} =') + ' Circle the answer.', choice(opts, ri),
                  read=f'{n} divided by {d}. Which is the answer?',
                  mistakes=f'{w1}: the remainder {r + d} is more than {d}: divide once more. {w2}: a slip when subtracting.',
                  say=f'The remainder must be less than {d}.', stuck=f'Write the multiples of {d}, then use long division (remainders).',
                  steps=[(f'{q} × {d} = {q * d}.', q * d), (f'{n} − {q * d} = {r}.', r), (f'{n} ÷ {d} = {right}.', right)],
                  calc=dict(v='qr_c', a=n, b=d, opts=opts), focus=False)
    thing = rng.choice([('people', 'table', 'seats', 'tables are needed'), ('students', 'bus', 'holds', 'buses are needed'),
                        ('eggs', 'box', 'holds', 'boxes are full'), ('cupcakes', 'box', 'holds', 'boxes are full'), ('stickers', 'bag', 'holds', 'bags are full')])
    up = 'needed' in thing[3]
    ans = q + 1 if up else q
    return mk('g5longrem', grade, level, f'{n} {thing[0]}. 1 {thing[1]} {thing[2]} {d}. How many {thing[3]}?', dig(ans),
              mistakes=(f'{q}: forgot the {r} {thing[0]} left over also need a {thing[1]}.' if up else f'{q + 1}: counted the {thing[1]} that is not full.'),
              say=f'{n} ÷ {d} = {q} r {r}. ' + ('The left-over ones need one more.' if up else 'Only full ones count.'),
              stuck=f'Divide, then ask: does the remainder need one more {thing[1]}? (remainders in context).',
              steps=[(f'{n} ÷ {d}.', f'{q} r {r}'), ('Read the remainder.', f'round {"up" if up else "down"}'), (f'The answer is {ans}.', ans)],
              calc=dict(v='ceil' if up else 'quot', a=n, b=d), focus=False)


# ---------------------------------------------------------------- mental strategies and estimates
def g_mental(grade, level, sup, rng):
    v = rng.random()
    if v < (.4 if sup else .3):
        if sup: a, b = 10 * rng.randint(2, 6) - rng.choice([1, 2]), rng.randint(11, 39)
        else: a, b = rng.choice([100 * rng.randint(2, 7) - rng.choice([1, 2, 3]), 10 * rng.randint(3, 9) - 1]), rng.randint(112, 456)
        near = a + (10 - a % 10) % 10 if a % 100 > 90 or a < 100 else a + (100 - a % 100)
        adj = near - a
        return mk('g5mental', grade, level, ns(f'{a} + {b} ='), dig(a + b),
                  P.machine([str(a), str(near), None, '?'], [f'+ {adj}', f'+ {b}', f'− {adj}']) if sup else '',
                  read=f'{a} plus {b} equals what? Work it out in your head.',
                  mistakes=f'{near + b}: rounded {a} to {near} but did not take the {adj} away.',
                  say=f'Round {a} to {near}, add, then take away {adj}.', stuck=f'Add {near} + {b}, then subtract {adj} (round and adjust).',
                  steps=[(f'Round {a} to {near}.', f'{a} + {adj} = {near}'), (f'{near} + {b} = {near + b}.', near + b), (f'Take away {adj}.', f'{near + b} − {adj} = {a + b}')],
                  calc=dict(v='expr', e=f'{a} + {b}'), focus=False)
    if not sup and v < .45:
        b = rng.choice([1000 * rng.randint(2, 7) - rng.randint(1, 3), 100 * rng.randint(2, 8) - rng.randint(1, 3)])
        a = b + rng.randint(2, 9) if b > 1000 else (b // 100 + 1) * 100 + rng.randint(1, 9)
        return mk('g5mental', grade, level, ns(f'{fmt(a)} − {fmt(b)} ='), dig(a - b), read=f'{fmt(a)} minus {fmt(b)} equals what? Count on.',
                  mistakes='A slip with the column method and many exchanges: the numbers are close, so count on.',
                  say=f'The numbers are close. Count on from {fmt(b)} to {fmt(a)}.', stuck='Draw a number line and jump from the smaller number to the bigger one (count on).',
                  steps=[(f'Count on from {fmt(b)} to {fmt(half_up(b, 100))}.', half_up(b, 100) - b), (f'Then on to {fmt(a)}.', a - half_up(b, 100)), (f'{fmt(a)} − {fmt(b)} = {a - b}.', a - b)],
                  calc=dict(v='expr', e=f'{a} − {b}'), focus=False)
    if v < (.75 if sup else .7):
        if sup or rng.random() < .5:
            a = 2 * rng.randint(6, 24) if sup else 2 * rng.randint(13, 99)
            return mk('g5mental', grade, level, ns(f'{a} × 5 ='), dig(a * 5), P.machine([str(a), None, '?'], ['× 10', '÷ 2']) if sup else '',
                      read=f'{a} times 5 equals what? Multiply by 10, then halve.',
                      mistakes=f'{a * 10}: multiplied by 10 but did not halve.', say='× 5 is × 10, then halve.',
                      stuck=f'{a} × 10 = {a * 10}. Half of {a * 10} is ? (× 5 as × 10 ÷ 2).',
                      steps=[(f'{a} × 10 = {a * 10}.', a * 10), (f'Halve {a * 10}.', f'{a * 10} ÷ 2'), (f'{a} × 5 = {a * 5}.', a * 5)],
                      calc=dict(v='expr', e=f'{a} × 5'), focus=False)
        a, b = rng.choice([(15, 14), (25, 16), (35, 12), (45, 14), (15, 18), (25, 24), (12, 25), (35, 16)])
        return mk('g5mental', grade, level, ns(f'{a} × {b} ='), dig(a * b), read=f'{a} times {b} equals what? Double and halve.',
                  mistakes=f'{a * 10 + b}: a slip when breaking apart.', say=f'Double {a}, halve {b}: {a * 2} × {b // 2}.',
                  stuck=f'Write {a * 2} × {b // 2} and work it out (double and halve).',
                  steps=[(f'Double {a}, halve {b}.', f'{a * 2} × {b // 2}'), (f'{a * 2} × {b // 2} = {a * b}.', a * b), (f'{a} × {b} = {a * b}.', a * b)],
                  calc=dict(v='expr', e=f'{a} × {b}'), focus=False)
    op = rng.choice('+−')
    while True:
        a, b = rng.randint(210, 990), rng.randint(110, 790)
        if a - b < 150 or 40 <= a % 100 <= 60 or 40 <= b % 100 <= 60: continue          # no close calls when rounding
        break
    ra, rb = half_up(a, 100), half_up(b, 100)
    est = ra + rb if op == '+' else ra - rb
    exact = a + b if op == '+' else a - b
    if sup:
        wrong = [est + 100 if exact > est else est - 100]
    else:
        wrong = [est + 100, est - 100]
    opts, ri = place(rng, fmt(est), [fmt(w) for w in wrong])
    near_pic = P.lists([(f'{a} is near', [a // 100 * 100, a // 100 * 100 + 100]), (f'{b} is near', [b // 100 * 100, b // 100 * 100 + 100])], cw=96) if sup else ''
    return mk('g5mental', grade, level, ns(f'Estimate {fmt(a)} {op} {fmt(b)}.') + ' Round to the nearest 100.', circle_text(opts, ri), near_pic,
              read=f'Round each number to the nearest 100. Estimate {fmt(a)} {"plus" if op == "+" else "minus"} {fmt(b)}.',
              mistakes='Rounded a number the wrong way (look at the tens digit), or worked out the exact answer.',
              say='Round each number to the nearest 100 first.', stuck='Find each number on a number line between two hundreds (rounding to estimate).',
              steps=[(f'Round {fmt(a)} and {fmt(b)}.', f'{fmt(ra)} and {fmt(rb)}'),
                     (f'{fmt(ra)} {op} {fmt(rb)} = {fmt(est)}.', fmt(est)), (f'Circle {fmt(est)}.', fmt(est))],
              calc=dict(v='est', a=a, b=b, op=op, unit=100, opts=opts), focus=False)


# ---------------------------------------------------------------- multiply up to 4-digit × 2-digit
def g_mul42(grade, level, sup, rng):
    if sup:
        a, b = rng.randint(12, 39), rng.randint(11, 19)
        if a % 10 == 0: a += 1
        t, o = a // 10 * 10, a % 10
        return mk('g5mul42', grade, level, ns(f'{a} × {b} ='), dig(a * b), P.grid([t, o], [10, b - 10]),
                  read=f'{a} times {b} equals what? Use the grid.',
                  mistakes=f'{a * 10 + a * (b - 10) - 1}: a slip adding the parts. {a * 10}: did only the 10.',
                  say=f'Multiply each part: {t} and {o} by 10 and by {b - 10}. Add the 4 parts.', stuck=f'Fill the grid cell by cell, then add (the grid method).',
                  ell='Say "times". Point to the row number and the column number for each cell.',
                  steps=[(f'{t} × 10 = {t * 10} and {o} × 10 = {o * 10}.', t * 10 + o * 10), (f'{t} × {b - 10} = {t * (b - 10)} and {o} × {b - 10} = {o * (b - 10)}.', t * (b - 10) + o * (b - 10)),
                         ('Add the parts.', f'{t * 10 + o * 10} + {t * (b - 10) + o * (b - 10)} = {a * b}')],
                  calc=dict(v='grid', a=a, b=b))
    a = rng.choice([rng.randint(201, 999), rng.randint(1001, 4999)]); b = rng.randint(12, 49)
    if b % 10 == 0: b += 1
    if rng.random() < .3:
        ar, br = lead_round(a), lead_round(b)
        est = ar * br
        opts, ri = place(rng, fmt(est), [fmt(est * 10), fmt(est // 10)])
        return mk('g5mul42', grade, level, ns(f'Best estimate for {fmt(a)} × {b}?'), circle_text(opts, ri),
                  read=f'Round the numbers. Which is the best estimate for {fmt(a)} times {b}?',
                  mistakes=f'{fmt(est * 10)} or {fmt(est // 10)}: a 0 too many or too few.', say=f'Round {fmt(a)} to {fmt(ar)} and {b} to {br}.',
                  stuck='Round each number to 1 nonzero digit, multiply the digits, then count the 0s (estimating).',
                  steps=[(f'Round: {fmt(a)} → {fmt(ar)}, {b} → {br}.', f'{fmt(ar)} × {br}'), (f'{fmt(ar)} × {br} = {fmt(est)}.', fmt(est)), (f'Circle {fmt(est)}.', fmt(est))],
                  calc=dict(v='estmul', a=a, b=b, opts=opts), focus=False)
    o, t = b % 10, b // 10 * 10
    return mk('g5mul42', grade, level, ns(f'{fmt(a)} × {b} ='), dig(a * b), read=f'{fmt(a)} times {b} equals what? Use the column method.',
              mistakes=f'{fmt(a * o + a * (t // 10))}: forgot the 0 in the tens row. {fmt(a * o)}: did only the ones row.',
              say=f'The ones row: {fmt(a)} × {o}. The tens row: {fmt(a)} × {t}. Then add.',
              stuck=f'Estimate first ({fmt(lead_round(a))} × {lead_round(b)}), then do the column method row by row (long multiplication).',
              steps=[(f'Ones row: {fmt(a)} × {o}.', fmt(a * o)), (f'Tens row: {fmt(a)} × {t}.', fmt(a * t)), ('Add the rows.', f'{fmt(a * o)} + {fmt(a * t)} = {fmt(a * b)}')],
              calc=dict(v='expr', e=f'{a} × {b}'), focus=False)


# ---------------------------------------------------------------- factors, primes, divisibility, squares and cubes
def g_factors(grade, level, sup, rng):
    v = rng.random()
    if sup:
        n = rng.choice([6, 8, 10, 12, 14, 15, 16, 18, 20])
        fs = [d for d in factors(n) if 1 < d <= 5 and n // d <= 10]
        if v < .5:
            d = rng.choice(fs); q = n // d
            return mk('g5factors', grade, level, ns(f'{n} = {d} × ?'), dig(q), P.array(d, q),
                      read=f'{n} counters in {d} rows. {n} equals {d} times what?',
                      mistakes=f'{n - d}: subtracted. {d}: wrote the rows again.', say=f'{d} rows. How many in each row?',
                      stuck=f'Build {n} counters in {d} equal rows and count one row (factor pairs).',
                      ell='Say "rows". Slide a finger along one row.',
                      steps=[(f'Count the rows.', f'{d} rows'), ('Count one row.', f'{q} in a row'), (f'{n} = {d} × {q}.', q)],
                      calc=dict(v='pair', n=n, a=d, pic='array'))
        d = rng.choice([3, 4, 5])
        q, r = divmod(n, d)
        opts = ['Yes', 'No']
        ri = 0 if r == 0 else 1
        return mk('g5factors', grade, level, f'Is {d} a factor of {n}?', choice(opts, ri), P.array(d, q, extra_col=r),
                  read=f'{n} counters in columns of {d}. Is {d} a factor of {n}?',
                  mistakes='A factor makes equal groups with none left over.', say=f'Columns of {d}: is any counter left over?',
                  stuck=f'Put {n} counters in groups of {d}. If none are left, {d} is a factor (factors).',
                  steps=[(f'Make columns of {d}.', f'{q} columns'), ('Is any left over?', f'{r} left'), (f'Circle {opts[ri]}.', opts[ri])],
                  calc=dict(v='isfac', n=n, d=d, opts=opts, pic='array'))
    n = rng.choice([18, 20, 24, 28, 30, 32, 36, 40, 42, 45, 48, 54, 56, 60, 64, 72])
    fs = factors(n)
    if v < .35:
        d = rng.choice([x for x in fs if 1 < x < n])
        return mk('g5factors', grade, level, ns(f'{n} = {d} × ?'), dig(n // d), read=f'{n} equals {d} times what?',
                  mistakes=f'{n - d}: subtracted.', say=f'Think: {d} times what is {n}? Or {n} ÷ {d}.',
                  stuck=f'Count in {d}s to {n} and count the jumps (factor pairs).',
                  steps=[(f'{n} ÷ {d}.', f'{n} ÷ {d}'), (f'{d} × {n // d} = {n}.', n // d), (f'The pair is {d} and {n // d}.', n // d)],
                  calc=dict(v='pair', n=n, a=d), focus=False)
    if v < .65:
        return mk('g5factors', grade, level, f'How many factors does {n} have?', dig(len(fs)),
                  mistakes=f'{len(fs) - 2}: left out 1 and {n}. {len(fs) - 1}: counted a square factor twice or missed one.' if int(n ** .5) ** 2 == n else f'{len(fs) - 2}: left out 1 and {n}.',
                  say=f'Work in order: 1 × {n}, 2 × ?, 3 × ? … Stop when the pairs meet.', stuck=f'List the factor pairs of {n} in order from 1 (factors).',
                  steps=[('Find the pairs in order.', ', '.join(f'{d} × {n // d}' for d in fs if d * d <= n)), ('List the factors.', ', '.join(map(str, fs))), (f'{n} has {len(fs)} factors.', len(fs))],
                  calc=dict(v='nfac', n=n), focus=False)
    good = rng.sample([x for x in fs if 1 < x < n], 2)
    bad = rng.choice([x for x in range(3, min(n, 15)) if n % x])
    opts, ri = place(rng, str(bad), [str(g) for g in good])
    return mk('g5factors', grade, level, f'Circle the number that is NOT a factor of {n}.', circle_text(opts, ri),
              mistakes='Picked a factor: it divides with nothing left over.', say=f'Check each one: does it divide {n} exactly?',
              stuck=f'List the factor pairs of {n} (factors).',
              steps=[(f'Factors of {n}.', ', '.join(map(str, fs))), (f'{bad} is not in the list.', f'{n} ÷ {bad} = {n // bad} r {n % bad}'), (f'Circle {bad}.', bad)],
              calc=dict(v='notfac', n=n, opts=opts), focus=False)


def g_primes(grade, level, sup, rng):
    v = rng.random()
    if sup:
        p = rng.choice([2, 3, 5, 7, 11, 13, 17, 19])
        c = rng.choice([4, 6, 8, 9, 10, 12, 14, 15, 16, 18])
        lo, hi = sorted((p, c))
        opts, ri = place(rng, str(p), [str(c)])
        return mk('g5primes', grade, level, 'Circle the prime number.', circle_text(opts, ri),
                  P.lists([(f'{lo}:', factors(lo)), (f'{hi}:', factors(hi))]),
                  read='Look at the factors. A prime number has exactly 2 factors. Circle the prime number.',
                  mistakes='Picked the number with more factors. A prime has only 1 and itself.', say='A prime has exactly 2 factors: 1 and itself.',
                  stuck='Count the factors in each list (prime numbers).', ell='Say "prime: 2 factors". Count the factors with the student.',
                  steps=[(f'Count the factors of {lo} and {hi}.', f'{len(factors(lo))} and {len(factors(hi))}'), (f'{p} has 2 factors.', '1 and itself'), (f'Circle {p}.', p)],
                  calc=dict(v='prime_c', opts=opts, pic='lists'))
    if v < .5:
        p = rng.choice([x for x in range(11, 98) if is_prime(x)])
        comps = [x for x in range(21, 100) if not is_prime(x) and x % 2 and x % 5 and abs(x - p) < 30]
        wrong = rng.sample(comps, 2)
        opts, ri = place(rng, str(p), [str(w) for w in wrong])
        return mk('g5primes', grade, level, 'Circle the prime number.', circle_text(opts, ri),
                  mistakes=f'Picked an odd number that is not prime: ' + ', '.join(f'{w} = {min(d for d in range(3, w) if w % d == 0)} × {w // min(d for d in range(3, w) if w % d == 0)}' for w in wrong) + '.',
                  say='A prime has exactly 2 factors. Try 3, 7 … (use the divisibility rules).', stuck='Try dividing by 2, 3, 5 and 7 (prime numbers, divisibility rules).',
                  steps=[('Try each number with 3, 5 and 7.', ', '.join(f'{w} = {min(d for d in range(3, w) if w % d == 0)} × {w // min(d for d in range(3, w) if w % d == 0)}' for w in wrong)),
                         (f'{p} has only the factors 1 and {p}.', 'prime'), (f'Circle {p}.', p)],
                  calc=dict(v='prime_c', opts=opts), focus=False)
    if v < .75:
        n = rng.choice([x for x in range(11, 90) if is_prime(x)])
        nxt = next(x for x in range(n + 1, 200) if is_prime(x))
        return mk('g5primes', grade, level, f'The next prime number after {n} =', dig(nxt), read=f'What is the next prime number after {n}?',
                  mistakes=f'{n + 2}: odd, but not always prime.' if not is_prime(n + 2) else f'{n + 1}: even numbers above 2 are not prime.',
                  say=f'Try {n + 1}, {n + 2} … : does it have a factor other than 1 and itself?', stuck='Use a hundred square: cross out multiples of 2, 3, 5 and 7 (the sieve).',
                  steps=[(f'Check the numbers after {n}.', ', '.join(f'{x}{"" if is_prime(x) else " ×"}' for x in range(n + 1, nxt + 1))), (f'{nxt} has 2 factors.', 'prime'), (f'The next prime is {nxt}.', nxt)],
                  calc=dict(v='nextprime', n=n), focus=False)
    lo = rng.choice([10, 20, 30, 40, 50, 60, 70, 80, 90])
    cnt = sum(1 for x in range(lo, lo + 11) if is_prime(x))
    return mk('g5primes', grade, level, f'How many prime numbers are there from {lo} to {lo + 10}?', dig(cnt),
              mistakes='Counted every odd number. Odd numbers like 21, 27 and 33 are not prime.', say='Check each odd number: does 3 or 7 divide it?',
              stuck='Write the numbers in a row and cross out the ones with another factor (the sieve).',
              steps=[('Cross out the even numbers and the 5s.', ''), ('Try 3 and 7.', ''), ('The primes: ' + ', '.join(str(x) for x in range(lo, lo + 11) if is_prime(x)) + '.', cnt)],
              calc=dict(v='nprimes', lo=lo, hi=lo + 10), focus=False)


RULES = {2: 'the ones digit is even', 3: 'the digit sum is a multiple of 3', 4: 'the last 2 digits make a multiple of 4',
         5: 'the ones digit is 0 or 5', 6: 'it is even and the digit sum is a multiple of 3', 9: 'the digit sum is a multiple of 9',
         10: 'the ones digit is 0'}


def g_divrule(grade, level, sup, rng):
    d = rng.choice([2, 5, 10]) if sup else rng.choice([3, 4, 6, 9])
    v = rng.random()
    lo, hi = (12, 99) if sup else (102, 999)
    if not sup and v < .3:
        n = rng.randint(1000, 9999)
        if rng.random() < .5: n -= n % d
        opts = ['Yes', 'No']
        ri = 0 if n % d == 0 else 1
        dsum = sum(map(int, str(n)))
        return mk('g5divrule', grade, level, f'Is {fmt(n)} divisible by {d}?', choice(opts, ri),
                  mistakes='Guessed from the size of the number. Use the rule.', say=f'Divisible by {d}: {RULES[d]}.',
                  stuck=f'Use the rule for {d}: {RULES[d]} (rules of divisibility).',
                  steps=[('Use the rule.', RULES[d]), ('Check the number.', f'digit sum {dsum}' if d in (3, 6, 9) else f'last 2 digits {n % 100}' if d == 4 else ''), (f'Circle {opts[ri]}.', opts[ri])],
                  calc=dict(v='divyn', n=n, d=d, opts=opts), focus=False)
    right = rng.randint(lo // d + 1, hi // d) * d
    # the classic slips first: an odd multiple of 3 (for 6), an even number that is not a multiple of 4 (for 4),
    # a multiple of 3 that is not a multiple of 9 (for 9), a number ending in 5 (for 10); then any number that fails
    near = {6: lambda w: w % 3 == 0 and w % 2, 4: lambda w: w % 2 == 0, 9: lambda w: w % 3 == 0, 10: lambda w: w % 5 == 0}.get(d, lambda w: True)
    pool = [w for w in range(max(lo, right - 60), min(hi, right + 60) + 1) if w % d]
    classic = [w for w in pool if near(w)]
    rng.shuffle(pool); rng.shuffle(classic)
    wrong = distinct(str(right), [str(w) for w in classic[:1] + pool], 1 if sup else 2)
    opts, ri = place(rng, str(right), wrong)
    return mk('g5divrule', grade, level, f'Circle the number divisible by {d}.', circle_text(opts, ri),
              P.lists([('Ones digit', {2: [0, 2, 4, 6, 8], 5: [0, 5], 10: [0]}[d])]) if sup else '',
              mistakes=f'Picked a number that fails the rule: {RULES[d]}.', say=f'Divisible by {d}: {RULES[d]}.',
              stuck=f'Use the rule for {d}: {RULES[d]}. Check each number (rules of divisibility).',
              ell=f'Say "divisible: no remainder". Point to the digits the rule uses.',
              steps=[('The rule.', RULES[d]), ('Check each number.', ', '.join(opts)), (f'{right} is divisible by {d}. Circle it.', right)],
              calc=dict(v='divis_c', d=d, opts=opts), focus=False)


def g_sqcube(grade, level, sup, rng):
    v = rng.random()
    if sup:
        if v < .55:
            n = rng.randint(2, 5)
            return mk('g5sqcube', grade, level, ns(f'{n}² ='), dig(n * n), P.array(n, n),
                      read=f'{n} squared equals what? {n} squared is {n} times {n}.',
                      mistakes=f'{2 * n}: did {n} × 2, not {n} × {n}.', say=f'{n}² means {n} × {n}: a square of {n} rows of {n}.',
                      stuck=f'Build a square of {n} rows of {n} counters and count (square numbers).', ell='Say "squared". Trace the square with a finger.',
                      steps=[(f'{n}² = {n} × {n}.', f'{n} × {n}'), (f'{n} rows of {n}.', f'{n * n} dots'), (f'{n}² = {n * n}.', n * n)],
                      calc=dict(v='pow', n=n, e=2, pic='array'))
        n = rng.choice([2, 3])
        return mk('g5sqcube', grade, level, ns(f'{n}³ ='), dig(n ** 3), P.layers(n, n, n),
                  read=f'{n} cubed equals what? {n} cubed is {n} times {n} times {n}.',
                  mistakes=f'{3 * n}: did {n} × 3. {n * n}: one layer only.', say=f'{n}³ = {n} × {n} × {n}: {n} layers of {n} × {n}.',
                  stuck=f'Build a cube {n} cubes long, {n} wide and {n} high and count (cube numbers).', ell='Say "cubed". Count one layer, then the layers.',
                  steps=[(f'One layer: {n} × {n}.', n * n), (f'{n} layers.', f'{n * n} × {n}'), (f'{n}³ = {n ** 3}.', n ** 3)],
                  calc=dict(v='pow', n=n, e=3, pic='layers'))
    if v < .25:
        n = rng.choice([2, 3, 4, 5, 6, 10])
        return mk('g5sqcube', grade, level, ns(f'{n}³ ='), dig(n ** 3), read=f'{n} cubed equals what?',
                  mistakes=f'{3 * n}: did {n} × 3. {n * n}: did {n}².', say=f'{n}³ = {n} × {n} × {n}.', stuck=f'Work out {n} × {n} first, then × {n} (cube numbers).',
                  steps=[(f'{n} × {n} = {n * n}.', n * n), (f'{n * n} × {n} = {n ** 3}.', n ** 3), (f'{n}³ = {n ** 3}.', n ** 3)],
                  calc=dict(v='pow', n=n, e=3), focus=False)
    if v < .5:
        n = rng.randint(4, 12); m = rng.choice([1, 2])
        if m == 2 and rng.random() < .5:
            a, b = rng.randint(2, 9), rng.choice([2, 3])
            return mk('g5sqcube', grade, level, ns(f'{a}² + {b}³ ='), dig(a * a + b ** 3), read=f'{a} squared plus {b} cubed equals what?',
                      mistakes=f'{2 * a + 3 * b}: did × 2 and × 3, not squared and cubed.', say=f'{a}² = {a} × {a}. {b}³ = {b} × {b} × {b}.',
                      stuck='Work out each power on its own first, then add (square and cube numbers).',
                      steps=[(f'{a}² = {a * a}.', a * a), (f'{b}³ = {b ** 3}.', b ** 3), (f'{a * a} + {b ** 3} = {a * a + b ** 3}.', a * a + b ** 3)],
                      calc=dict(v='expr', e=f'{a} × {a} + {b} × {b} × {b}'), focus=False)
        return mk('g5sqcube', grade, level, ns(f'{n}² ='), dig(n * n), read=f'{n} squared equals what?',
                  mistakes=f'{2 * n}: did {n} × 2.', say=f'{n}² = {n} × {n}.', stuck=f'{n}² is {n} rows of {n} (square numbers).',
                  steps=[(f'{n}² = {n} × {n}.', f'{n} × {n}'), (f'{n} × {n} = {n * n}.', n * n), (f'{n}² = {n * n}.', n * n)],
                  calc=dict(v='pow', n=n, e=2), focus=False)
    kind = 'square' if v < .8 else 'cube'
    if kind == 'square':
        r0 = rng.randint(4, 12); right = r0 * r0
        pool = [x for x in range(right - 12, right + 13) if x > 3 and not isqrt_exact(x, 2)]
        rng.shuffle(pool)
        wrong = distinct(right, [2 * r0] + pool, 2) if not isqrt_exact(2 * r0, 2) else distinct(right, pool, 2)
    else:
        right = rng.choice([8, 27, 64, 125])
        wrong = rng.sample([x for x in (6, 9, 12, 16, 18, 24, 30, 36, 81, 100, 49) if abs(x - right) <= 60], 2)
    opts, ri = place(rng, str(right), [str(w) for w in wrong])
    return mk('g5sqcube', grade, level, f'Circle the {kind} number.', circle_text(opts, ri),
              mistakes=f'Picked a number that is not {"n × n" if kind == "square" else "n × n × n"}.' + (' 9 and 16 are square, not cube.' if kind == 'cube' else ''),
              say=f'A {kind} number is a number {"times itself" if kind == "square" else "times itself, times itself again"}.',
              stuck=f'List the {kind} numbers: ' + (', '.join(str(i * i) for i in range(1, 13)) if kind == 'square' else '1, 8, 27, 64, 125') + f' ({kind} numbers).',
              steps=[(f'List the {kind} numbers.', ', '.join(str(i ** (2 if kind == "square" else 3)) for i in range(1, 13 if kind == 'square' else 6))),
                     (f'{right} is in the list.', f'{int(round(right ** (1 / (2 if kind == "square" else 3))))}{"²" if kind == "square" else "³"}'), (f'Circle {right}.', right)],
              calc=dict(v=f'{kind}_c', opts=opts), focus=False)


# ---------------------------------------------------------------- short division
def g_short(grade, level, sup, rng):
    if sup:
        d = rng.choice([2, 3, 4, 5]); q = rng.randint(21, 99 if d < 4 else 199)
        n = d * q
        return mk('g5short', grade, level, ns(f'{n} ÷ {d} ='), dig(q), P.bus(n, d),
                  read=f'{n} divided by {d} equals what? Use short division.',
                  mistakes=f'{q + 1} or {q - 1}: forgot to exchange what was left in a place.', say=f'Divide each place by {d}, from the greatest place. Exchange what is left.',
                  stuck=f'Make {n} with place value counters and share each place into {d} groups (short division).',
                  ell=f'Say "divide, multiply, subtract, bring down". Point to each digit in turn.',
                  steps=[('Start with the greatest place.', f'{str(n)[0]} ÷ {d}'), ('Exchange what is left into the next place.', 'small digits'), (f'{n} ÷ {d} = {q}.', q)],
                  calc=dict(v='div', a=n, b=d, pic='bus'))
    d = rng.randint(3, 9)
    q = rng.randint(1001 // d + 1, 9999 // d)
    if rng.random() < .3: q = q // 100 * 100 + rng.randint(1, 9)            # a 0 in the answer, as in the lesson (2,009)
    if d * q < 1000: q += 100
    v = rng.random()
    if v < .55:
        n = d * q
        return mk('g5short', grade, level, ns(f'{fmt(n)} ÷ {d} ='), dig(q), P.bus(n, d) if rng.random() < .5 else '',
                  read=f'{fmt(n)} divided by {d} equals what? Use short division.',
                  mistakes=f'{fmt(int(str(q).replace("0", "")) if "0" in str(q) else q + 1)}: lost a 0 or a slip in an exchange.',
                  say='Divide one place at a time. If a place has no full group, write 0 and exchange.',
                  stuck=f'Use the bus stop: {d} outside, {fmt(n)} inside; divide each place (short division).',
                  steps=[('Divide the thousands, exchange what is left.', ''), ('Then the hundreds, tens and ones.', ''), (f'{fmt(n)} ÷ {d} = {fmt(q)}.', fmt(q))],
                  calc=dict(v='div', a=n, b=d), focus=False)
    r = rng.randint(1, d - 1)
    n = d * q + r
    if v < .8:
        right = f'{fmt(q)} r {r}'
        w1 = f'{fmt(q - 1)} r {r + d}'
        w2 = f'{fmt(q)} r {r + 1}' if r + 1 < d else f'{fmt(q + 1)} r {r}'
        opts, ri = place(rng, right, [w1, w2])
        return mk('g5short', grade, level, ns(f'{fmt(n)} ÷ {d} =') + ' Circle the answer.', choice(opts, ri),
                  read=f'{fmt(n)} divided by {d}. Which is the answer?',
                  mistakes=f'{w1}: the remainder is not less than {d}. {w2}: a slip in the last place.',
                  say=f'Short division. The remainder must be less than {d}.', stuck=f'Use the bus stop, then check: {fmt(q)} × {d} + r (short division).',
                  steps=[('Short division, place by place.', fmt(q)), ('What is left at the end?', f'r {r}'), (f'Circle {right}.', right)],
                  calc=dict(v='qr_c', a=n, b=d, opts=opts), focus=False)
    thing = rng.choice([('strawberries', 'box'), ('eggs', 'box'), ('pencils', 'pack'), ('dates', 'bag')])
    return mk('g5short', grade, level, f'{fmt(n)} {thing[0]}. {d} in each {thing[1]}. How many full {thing[1]}{"es" if thing[1] == "box" else "s"}?', dig(q),
              mistakes=f'{fmt(q + 1)}: counted the {thing[1]} that is not full.', say=f'{fmt(n)} ÷ {d}. Only full ones count.',
              stuck=f'Divide with short division; the remainder is not a full {thing[1]} (remainders in context).',
              steps=[(f'{fmt(n)} ÷ {d}.', f'{fmt(q)} r {r}'), (f'{r} {thing[0]} are left over.', 'not full'), (f'{fmt(q)} full.', fmt(q))],
              calc=dict(v='quot', a=n, b=d), focus=False)


# ---------------------------------------------------------------- word problems
def g_multi(grade, level, sup, rng):
    t = rng.choice(['seats', 'packs', 'bags', 'boxes'])
    if sup:
        r, c = rng.randint(3, 5), rng.choice([5, 6, 8, 10])
        x = rng.randint(3, r * c - 4)
        thing = {'seats': ('rows of', 'seats', 'people sit', 'seats are empty'), 'packs': ('packs of', 'pencils', 'are given out', 'pencils are left'),
                 'bags': ('bags of', 'dates', 'are eaten', 'dates are left'), 'boxes': ('boxes of', 'cups', 'break', 'cups are left')}[t]
        return mk('g5multi', grade, level, f'{r} {thing[0]} {c}. {x} {thing[2]}. How many {thing[3]}?', dig(r * c - x),
                  P.bar_two_step(f'{r} × {c}', [(str(x), x), ('?', r * c - x)]),
                  read=f'There are {r} {thing[0]} {c} {thing[1]}. {x} {thing[2]}. How many {thing[3]}?',
                  mistakes=f'{r * c}: did step 1 only. {r * c + x}: added in step 2.', say=f'Step 1: {r} × {c}. Step 2: take away {x}.',
                  stuck='Draw the bar: the whole is the multiplication; take away the part (multi-step problems).',
                  ell='Say "step 1, step 2". Point to the whole bar, then the parts.',
                  steps=[('Step 1: find the whole.', f'{r} × {c} = {r * c}'), (f'Step 2: take away {x}.', f'{r * c} − {x} = {r * c - x}'), (f'{r * c - x} {thing[1]}.', r * c - x)],
                  calc=dict(v='rcx', r=r, c=c, x=x))
    if t == 'seats':
        r, c = rng.randint(7, 25), rng.randint(12, 30); x = rng.randint(r * c // 2, r * c - 5)
        return mk('g5multi', grade, level, f'{r} rows of {c} seats. {x} people sit. How many seats are empty?', dig(r * c - x),
                  mistakes=f'{r * c}: did step 1 only.', say='Step 1: all the seats. Step 2: take away the people.',
                  stuck='Draw a bar for all the seats and split it (multi-step problems).',
                  steps=[('Step 1: all the seats.', f'{r} × {c} = {r * c}'), ('Step 2: take away the people.', f'{r * c} − {x} = {r * c - x}'), (f'{r * c - x} seats are empty.', r * c - x)],
                  calc=dict(v='rcx', r=r, c=c, x=x), focus=False)
    if t == 'packs':
        c, r = rng.choice([6, 8, 12, 24]), rng.randint(5, 15); x = rng.randint(c, r * c - 3)
        return mk('g5multi', grade, level, f'{r} packs of {c} pencils. {x} are given out. How many are left?', dig(r * c - x),
                  mistakes=f'{r * c}: did step 1 only.', say='Step 1: all the pencils. Step 2: take away the ones given out.',
                  stuck='Draw a bar for all the pencils and split it (multi-step problems).',
                  steps=[('Step 1: all the pencils.', f'{r} × {c} = {r * c}'), ('Step 2: take away.', f'{r * c} − {x} = {r * c - x}'), (f'{r * c - x} pencils.', r * c - x)],
                  calc=dict(v='rcx', r=r, c=c, x=x), focus=False)
    if t == 'bags':
        c, r = rng.randint(8, 25), rng.randint(9, 20); x = rng.randint(2, r - 2)
        return mk('g5multi', grade, level, f'{r} bags of {c} dates. {x} bags are eaten. How many dates are left?', dig((r - x) * c),
                  mistakes=f'{r * c - x}: took away {x} dates, not {x} bags.', say=f'Step 1: bags left. Step 2: dates in them.',
                  stuck='Find the bags left first, then multiply (multi-step problems).',
                  steps=[('Step 1: bags left.', f'{r} − {x} = {r - x}'), ('Step 2: dates in them.', f'{r - x} × {c} = {(r - x) * c}'), (f'{(r - x) * c} dates.', (r - x) * c)],
                  calc=dict(v='bagsleft', r=r, c=c, x=x), focus=False)
    a = b = rng.choice([12, 15, 20, 24, 25])
    qa, qb = rng.randint(4, 14), rng.randint(4, 14)
    return mk('g5multi', grade, level, f'{a * qa} kg of apples and {b * qb} kg of oranges go in {a} kg boxes. How many boxes?', dig(qa + qb),
              mistakes=f'{qa}: found the apple boxes only.', say='Step 1: apple boxes. Step 2: orange boxes. Step 3: add.',
              stuck='Divide each amount by its box size, then add (multi-step problems).',
              steps=[('Apple boxes.', f'{a * qa} ÷ {a} = {qa}'), ('Orange boxes.', f'{b * qb} ÷ {b} = {qb}'), ('Add.', f'{qa} + {qb} = {qa + qb}')],
              calc=dict(v='boxes', a=a, b=b, ka=a * qa, kb=b * qb), focus=False)


def g_divprob(grade, level, sup, rng):
    v = rng.random()
    if sup:
        d = rng.choice([2, 3, 4, 5, 6])
        h = 100 * d * rng.randint(1, 2)
        rest = d * rng.randint(2, 19)
        n = h + rest
        return mk('g5divprob', grade, level, ns(f'{n} ÷ {d} ='), dig(n // d), P.part_whole(str(n), str(h), str(rest)),
                  read=f'{n} is {h} and {rest}. {n} divided by {d} equals what?',
                  mistakes=f'{h // d}: divided only the first part. {rest // d}: divided only the second part.',
                  say=f'Divide each part by {d}, then add.', stuck=f'{h} ÷ {d} = {h // d} and {rest} ÷ {d} = {rest // d} (part-whole division).',
                  ell='Say "part" and "whole". Point to each part.',
                  steps=[(f'{h} ÷ {d} = {h // d}.', h // d), (f'{rest} ÷ {d} = {rest // d}.', rest // d), ('Add.', f'{h // d} + {rest // d} = {n // d}')],
                  calc=dict(v='pw', d=d, pic='pw'))
    if v < .3:
        d = rng.choice([30, 40, 45, 50, 52, 56]); n = d * rng.randint(2, 6) + rng.randint(1, d - 1)
        return mk('g5divprob', grade, level, f'A bus holds {d}. {n} people go. How many buses are needed?', dig(-(-n // d)),
                  mistakes=f'{n // d}: forgot the people left over need a bus too.', say=f'{n} ÷ {d} has a remainder. They need one more bus.',
                  stuck='Divide, then ask: do the people left over need a bus? (remainders in context).',
                  steps=[(f'{n} ÷ {d}.', f'{n // d} r {n % d}'), (f'{n % d} people still need a bus.', 'round up'), (f'{-(-n // d)} buses.', -(-n // d))],
                  calc=dict(v='ceil', a=n, b=d), focus=False)
    if v < .55:
        d = rng.choice([6, 8, 12]); n = d * rng.randint(15, 60) + rng.randint(1, d - 1)
        return mk('g5divprob', grade, level, f'{n} eggs go in boxes of {d}. How many boxes are full?', dig(n // d),
                  mistakes=f'{n // d + 1}: counted a box that is not full.', say=f'{n} ÷ {d}. Only full boxes count.',
                  stuck='Divide, then ask: is the last box full? (remainders in context).',
                  steps=[(f'{n} ÷ {d}.', f'{n // d} r {n % d}'), (f'{n % d} eggs are left over.', 'round down'), (f'{n // d} boxes.', n // d)],
                  calc=dict(v='quot', a=n, b=d), focus=False)
    if v < .8:
        d = rng.choice([3, 4, 6, 7, 8]); q = rng.randint(101, 199); n = d * q
        h = 100 * d
        return mk('g5divprob', grade, level, ns(f'{n} ÷ {d} ='), dig(q), read=f'{n} divided by {d} equals what? Use a part-whole model.',
                  mistakes=f'{q - 100}: divided only the second part.', say=f'Split {n} into {h} and {n - h}. Divide each part by {d}.',
                  stuck=f'Draw a part-whole model: {n} = {h} + {n - h} (part-whole division).',
                  steps=[(f'{h} ÷ {d} = 100.', 100), (f'{n - h} ÷ {d} = {q - 100}.', q - 100), ('Add.', f'100 + {q - 100} = {q}')],
                  calc=dict(v='div', a=n, b=d), focus=False)
    a = 1000 * rng.choice([24, 36, 48, 68, 84, 92, 66]); d = rng.choice([20, 40]) if (a // 1000) % 4 == 0 else 20
    q = a // d
    opts, ri = place(rng, fmt(q), [fmt(q // 10), fmt(q * 10)])
    return mk('g5divprob', grade, level, ns(f'{fmt(a)} ÷ {d} =') + ' Circle the answer.', circle_text(opts, ri),
              read=f'{fmt(a)} divided by {d}. Which is the answer?',
              mistakes=f'{fmt(q // 10)} or {fmt(q * 10)}: a 0 too few or too many.', say=f'÷ {d} is ÷ 10, then ÷ {d // 10}.',
              stuck=f'{fmt(a)} ÷ 10 = {fmt(a // 10)}, then ÷ {d // 10} (division using factors).',
              steps=[(f'{fmt(a)} ÷ 10 = {fmt(a // 10)}.', fmt(a // 10)), (f'{fmt(a // 10)} ÷ {d // 10} = {fmt(q)}.', fmt(q)), (f'Circle {fmt(q)}.', fmt(q))],
              calc=dict(v='div_c', a=a, b=d, opts=opts), focus=False)


def g_mulprob(grade, level, sup, rng):
    v = rng.random()
    if sup:
        a = 2 * rng.randint(6, 45)
        return mk('g5mulprob', grade, level, ns(f'{a} × 5 ='), dig(a * 5), P.machine([str(a), str(a * 10), '?'], ['× 10', '÷ 2']),
                  read=f'{a} times 5 equals what? Multiply by 10, then halve.',
                  mistakes=f'{a * 10}: did × 10 but did not halve.', say='× 5 is × 10, then ÷ 2.', stuck=f'{a} × 10 = {a * 10}; half of {a * 10} (× 5 as × 10 ÷ 2).',
                  ell='Say "then". Point to each step of the chain.',
                  steps=[(f'{a} × 10 = {a * 10}.', a * 10), (f'Halve {a * 10}.', f'{a * 10} ÷ 2'), (f'{a} × 5 = {a * 5}.', a * 5)],
                  calc=dict(v='expr', e=f'{a} × 5', pic='chain'))
    if v < .3:
        a = rng.randint(13, 89); k = rng.choice([99, 99, 999, 19, 29])
        r = round(k, -1) if k < 100 else k + 1
        return mk('g5mulprob', grade, level, ns(f'{a} × {k} ='), dig(a * k), read=f'{a} times {k} equals what? Use {a} times {r}, then adjust.',
                  mistakes=f'{fmt(a * r)}: did not take away the extra {a}. {fmt(a * r - 1)}: took away 1, not {a}.',
                  say=f'{a} × {r}, then take away 1 lot of {a}.', stuck=f'{k} is 1 less than {r}: {a} × {r} − {a} (round and adjust).',
                  steps=[(f'{a} × {r} = {fmt(a * r)}.', fmt(a * r)), (f'Take away {a}.', f'{fmt(a * r)} − {a}'), (f'{a} × {k} = {fmt(a * k)}.', fmt(a * k))],
                  calc=dict(v='expr', e=f'{a} × {k}'), focus=False)
    if v < .55:
        a = 2 * rng.randint(51, 499)
        return mk('g5mulprob', grade, level, ns(f'{a} × 5 ='), dig(a * 5), read=f'{a} times 5 equals what? Multiply by 10, then halve.',
                  mistakes=f'{fmt(a * 10)}: did not halve.', say='× 5 is × 10, then ÷ 2.', stuck=f'{a} × 10 = {fmt(a * 10)}; halve it (× 10, then halve).',
                  steps=[(f'{a} × 10 = {fmt(a * 10)}.', fmt(a * 10)), (f'Halve {fmt(a * 10)}.', f'{fmt(a * 10)} ÷ 2'), (f'{a} × 5 = {fmt(a * 5)}.', fmt(a * 5))],
                  calc=dict(v='expr', e=f'{a} × 5'), focus=False)
    if v < .8:
        a = rng.randint(112, 499); k = rng.choice([11, 12, 21])
        t, o = k // 10 * 10, k % 10
        return mk('g5mulprob', grade, level, ns(f'{a} × {k} ='), dig(a * k), read=f'{a} times {k} equals what? Split {k} into {t} and {o}.',
                  mistakes=f'{fmt(a * t)}: did only the {t}.', say=f'{a} × {t}, then {a} × {o}, then add.',
                  stuck=f'Split {k} into {t} and {o} and multiply each part (breaking apart).',
                  steps=[(f'{a} × {t} = {fmt(a * t)}.', fmt(a * t)), (f'{a} × {o} = {fmt(a * o)}.', fmt(a * o)), ('Add.', f'{fmt(a * t)} + {fmt(a * o)} = {fmt(a * k)}')],
                  calc=dict(v='expr', e=f'{a} × {k}'), focus=False)
    c, n = rng.choice([24, 36, 48, 18, 32]), rng.choice([19, 29, 39, 21, 31])
    return mk('g5mulprob', grade, level, f'A box holds {c} cans. How many cans are in {n} boxes?', dig(c * n),
              mistakes=f'{c + n}: added.', say=f'{c} × {n}. Use {c} × {round(n, -1)}, then adjust.',
              stuck=f'Use {c} × {round(n, -1)} and add or take away {c} (round and adjust).',
              steps=[(f'{c} × {round(n, -1)} = {fmt(c * round(n, -1))}.', fmt(c * round(n, -1))), (f'{"Take away" if n % 10 == 9 else "Add"} {c}.', f'{c} × {n}'), (f'{fmt(c * n)} cans.', fmt(c * n))],
              calc=dict(v='expr', e=f'{c} × {n}'), focus=False)


def g_mixed(grade, level, sup, rng):
    v = rng.random()
    if sup:
        if v < .5:
            d = rng.choice([2, 3, 4, 5]); k = rng.randint(2, 6); n = d * k
            a = rng.randint(1, d - 1)
            return mk('g5mixed', grade, level, f'Find {a}/{d} of {n}.', dig(a * k), P.frac_bar(n, d, a),
                      read=f'Split {n} into {d} equal parts. How much is {a} of the parts?',
                      mistakes=f'{k}: found 1/{d}, not {a}/{d}. {n - a * k}: found the parts not shaded.',
                      say=f'Split {n} into {d} equal parts. Count {a} parts.', stuck=f'Share {n} counters into {d} groups; take {a} groups (a fraction of an amount).',
                      ell='Say "part". Point to the green parts.',
                      steps=[(f'1/{d} of {n} = {n} ÷ {d}.', k), (f'{a}/{d} is {a} parts.', f'{a} × {k}'), (f'{a}/{d} of {n} is {a * k}.', a * k)],
                      calc=dict(v='fracof', n=n, a=a, d=d, pic='bar'))
        l, w = rng.randint(3, 9), rng.randint(2, 6)
        if l == w: l += 1
        what = rng.choice(['perimeter', 'area'])
        return mk('g5mixed', grade, level, f'Find the {what} of the garden.', dig(2 * (l + w) if what == 'perimeter' else l * w),
                  P.rect_sides(l, w), read=f'A garden is {l} m long and {w} m wide. Find the {what}.',
                  mistakes=(f'{l * w}: found the area, not the perimeter.' if what == 'perimeter' else f'{2 * (l + w)}: found the perimeter, not the area.'),
                  say=('Perimeter: add all 4 sides.' if what == 'perimeter' else 'Area: length × width.'),
                  stuck=('Trace around the rectangle and add each side.' if what == 'perimeter' else f'Draw {w} rows of {l} squares and count (area).'),
                  steps=[(('Add the 4 sides.' if what == 'perimeter' else 'Length × width.'), f'{l} + {w} + {l} + {w}' if what == 'perimeter' else f'{l} × {w}'),
                         ('Work it out.', 2 * (l + w) if what == 'perimeter' else l * w), (f'The {what} is {2 * (l + w) if what == "perimeter" else l * w} {"m" if what == "perimeter" else "square meters"}.', '')],
                  calc=dict(v='perim' if what == 'perimeter' else 'area', l=l, w=w, pic='rect'))
    if v < .25:
        L, c = rng.choice([1, 2, 3, 4, 5]), rng.choice([100, 200, 250, 500])
        return mk('g5mixed', grade, level, f'A {L} liter pitcher fills cups of {c} ml. How many cups?', dig(L * 1000 // c),
                  mistakes=f'{L * 100 // c if L * 100 >= c else L}: used 1 liter = 100 ml. 1 liter = 1,000 ml.', say='Change liters to ml first: 1 liter = 1,000 ml.',
                  stuck=f'{L} liters = {fmt(L * 1000)} ml. How many {c}s make {fmt(L * 1000)}? (converting units).',
                  steps=[(f'{L} liters = {fmt(L * 1000)} ml.', fmt(L * 1000)), (f'{fmt(L * 1000)} ÷ {c}.', L * 1000 // c), (f'{L * 1000 // c} cups.', L * 1000 // c)],
                  calc=dict(v='jug', L=L, c=c), focus=False)
    if v < .5:
        m, k = rng.choice([(2, 4), (3, 6), (2, 5), (4, 8), (3, 4), (5, 4), (6, 8), (3, 5)])
        return mk('g5mixed', grade, level, f'{m} m of rope is cut into {k} equal pieces. How long is each piece?', dict(dig(m * 100 // k), unit='cm'),
                  mistakes=f'{fmt(Fraction(m, k))}: the answer in m, not cm.', say='Change m to cm first: 1 m = 100 cm.',
                  stuck=f'{m} m = {m * 100} cm. Share {m * 100} into {k} equal parts (converting units).',
                  steps=[(f'{m} m = {m * 100} cm.', m * 100), (f'{m * 100} ÷ {k}.', m * 100 // k), (f'Each piece is {m * 100 // k} cm.', m * 100 // k)],
                  calc=dict(v='rope', m=m, k=k), focus=False)
    if v < .75:
        d = rng.choice([3, 4, 5, 6]); k = rng.randint(4, 8); n = d * k; a = rng.randint(1, d - 1)
        return mk('g5mixed', grade, level, f'{n} students. {a}/{d} walk to school. How many do not walk?', dig(n - a * k),
                  mistakes=f'{a * k}: found the students who walk.', say=f'Find {a}/{d} of {n}, then take it away from {n}.',
                  stuck=f'Draw a bar of {n} split into {d} equal parts; shade {a} parts (a fraction of an amount).',
                  steps=[(f'1/{d} of {n} = {k}.', k), (f'{a}/{d} of {n} = {a * k} walk.', a * k), (f'{n} − {a * k} = {n - a * k}.', n - a * k)],
                  calc=dict(v='fracnot', n=n, a=a, d=d), focus=False)
    n, wk = rng.choice([125, 150, 75, 60, 45, 250]), rng.choice([1, 2, 3])
    return mk('g5mixed', grade, level, f'A shop sells {n} juices a day. How many in {wk} week{"s" if wk > 1 else ""}?', dig(n * 7 * wk),
              mistakes=f'{n * wk}: used {wk} day{"s" if wk > 1 else ""}, not {wk} week{"s" if wk > 1 else ""}.', say=f'{wk} week{"s" if wk > 1 else ""} = {7 * wk} days.',
              stuck=f'Change weeks to days first: 1 week = 7 days (converting time).',
              steps=[(f'{wk} week{"s" if wk > 1 else ""} = {7 * wk} days.', 7 * wk), (f'{n} × {7 * wk}.', fmt(n * 7 * wk)), (f'{fmt(n * 7 * wk)} juices.', fmt(n * 7 * wk))],
              calc=dict(v='juice', n=n, wk=wk), focus=False)


def g_project(grade, level, sup, rng):
    v = rng.random()
    if sup:
        l, w, h = rng.randint(2, 4), rng.randint(2, 3), rng.randint(2, 3)
        return mk('g5project', grade, level, 'How many cubes make the box?', dig(l * w * h), P.layers(l, w, h),
                  read=f'The box is made of {h} layers. Each layer is {l} by {w} cubes. How many cubes in all?',
                  mistakes=f'{l * w}: counted one layer only. {l + w + h}: added the sides.', say=f'Count one layer: {l} × {w}. Then times {h} layers.',
                  stuck='Build the box with cubes, one layer at a time (volume).', ell='Say "layer". Count one layer, then count the layers.',
                  steps=[(f'One layer: {l} × {w}.', l * w), (f'{h} layers.', f'{l * w} × {h}'), (f'{l * w * h} cubes.', l * w * h)],
                  calc=dict(v='vol', l=l, w=w, h=h, pic='layers'))
    if v < .35:
        l, w, h = rng.randint(2, 9), rng.randint(2, 6), rng.randint(2, 5)
        return mk('g5project', grade, level, f'A box is {l} cm by {w} cm by {h} cm. Find its volume.', dict(dig(l * w * h), unit='cm³'),
                  mistakes=f'{l + w + h}: added. {l * w}: found the area of the bottom only.', say='Volume = length × width × height.',
                  stuck=f'Find one layer ({l} × {w}), then times the {h} layers (volume).',
                  steps=[(f'{l} × {w} = {l * w}.', l * w), (f'{l * w} × {h} = {l * w * h}.', l * w * h), (f'The volume is {l * w * h} cm³.', l * w * h)],
                  calc=dict(v='vol', l=l, w=w, h=h), focus=False)
    if v < .7:
        V = rng.choice([24, 30, 36, 48, 60])
        while True:
            a, b = rng.sample([x for x in range(2, 7) if V % x == 0], 2)
            if V % (a * b) == 0: break
        right = f'{a} × {b} × {V // (a * b)}'
        w1 = f'{a} × {b} × {V // (a * b) + 1}'
        w2 = f'{a} + {b} + {V // (a * b)}' if rng.random() < .5 else f'{a + 1} × {b} × {V // (a * b)}'
        opts, ri = place(rng, right, [w1, w2])
        return mk('g5project', grade, level, f'Which box has a volume of {V} cm³?', choice(opts, ri),
                  mistakes=f'{w1}: one layer too many.', say=f'Multiply the 3 lengths. Which makes {V}?', stuck='Work out each one: length × width × height (volume).',
                  steps=[('Multiply each set of 3 lengths.', '; '.join(f'{o} = {fmt(ev(o))}' for o in opts)), (f'{right} = {V}.', V), (f'Circle {right}.', right)],
                  calc=dict(v='vol_c', V=V, opts=opts), focus=False)
    l, w, c = rng.randint(4, 10), rng.randint(3, 8), rng.choice([2, 3, 4, 5, 6])
    while (l * w) % c: l += 1
    return mk('g5project', grade, level, f'1 packet of seeds covers {c} m². A garden is {l} m by {w} m. How many packets?', dig(l * w // c),
              mistakes=f'{l * w}: found the area but did not divide. {2 * (l + w) // c}: used the perimeter.', say=f'Step 1: the area, {l} × {w}. Step 2: ÷ {c}.',
              stuck=f'Find the area first, then share it into groups of {c} (area, division).',
              steps=[('Find the area.', f'{l} × {w} = {l * w} m²'), (f'{l * w} ÷ {c}.', l * w // c), (f'{l * w // c} packets.', l * w // c)],
              calc=dict(v='packets', l=l, w=w, c=c), focus=False)


# ---------------------------------------------------------------- known facts, ordered pairs, reasoning
def _how(f): return 'the same' if f == 1 else f'× {fmt(f)}' if f > 1 else f'÷ {fmt(1 / f)}'


def g_known(grade, level, sup, rng):
    v = rng.random()
    if sup and v < .5:
        n, k = rng.randint(11, 25), rng.randint(3, 5)
        return mk('g5known', grade, level, ns(f'{n} × {k} = {n * k}. {n} × {k + 1} ='), dig(n * (k + 1)), P.bar_known(n, k, n * k),
                  read=f'{n} times {k} is {n * k}. So {n} times {k + 1} equals what?',
                  mistakes=f'{n * k + 1}: added 1, not 1 more {n}.', say=f'{n} × {k + 1} is 1 more {n} than {n} × {k}.',
                  stuck=f'Draw the bar: {k} parts of {n} make {n * k}; add 1 more part of {n} (known facts).',
                  ell='Say "1 more". Point to the dashed part.',
                  steps=[(f'{n} × {k} = {n * k}.', n * k), (f'Add 1 more {n}.', f'{n * k} + {n}'), (f'{n} × {k + 1} = {n * (k + 1)}.', n * (k + 1))],
                  calc=dict(v='known1', n=n, k=k, pic='bar'))
    a, b = rng.randint(2, 9), rng.randint(3, 9)
    if sup:
        m = rng.choice([10, 100])
        return mk('g5known', grade, level, ns(f'{a} × {b} = {a * b}. {a * m} × {b} ='), dig(a * m * b), P.machine([str(a * b), '?'], [f'× {m}']),
                  read=f'{a} times {b} is {a * b}. So {a * m} times {b} equals what?',
                  mistakes=f'{a * b}: forgot the {m} is {m} times bigger.', say=f'{a * m} is {m} times {a}, so the answer is {m} times {a * b}.',
                  stuck=f'{a} × {b} = {a * b}; {a * m} × {b} = {a * b} × {m} (known facts, × 10).',
                  steps=[(f'{a * m} = {a} × {m}.', f'{a} × {m}'), (f'{a * b} × {m}.', a * b * m), (f'{a * m} × {b} = {a * b * m}.', a * b * m)],
                  calc=dict(v='expr', e=f'{a * m} × {b}'), focus=False)
    if v < .45:
        fa, fb = rng.choice([(10, 10), (100, 1), (Fraction(1, 10), 1), (10, 100), (Fraction(1, 10), 10), (Fraction(1, 100), 1)])
        x, y = a * fa, b * fb
        return mk('g5known', grade, level, ns(f'{a} × {b} = {a * b}. {fmt(x)} × {fmt(y)} ='), dig(x * y),
                  read=f'{a} times {b} is {a * b}. So {fmt(x)} times {fmt(y)} equals what?',
                  mistakes=f'{fmt(x * y * 10)} or {fmt(x * y / 10)}: a place value slip.', say=f'Start from {a * b}. How many times bigger or smaller is each number?',
                  stuck=f'Write how each number changed (× 10, × 100, ÷ 10) and do the same to {a * b} (known facts).',
                  steps=[(f'{a} → {fmt(x)}: {_how(fa)}.', fmt(x)), (f'{b} → {fmt(y)}: {_how(fb)}.', fmt(y)),
                         (f'{fmt(x)} × {fmt(y)} = {fmt(x * y)}.', fmt(x * y))],
                  calc=dict(v='expr', e=f'{fmt(x)} × {fmt(y)}'), focus=False)
    n, k = rng.randint(11, 48), rng.choice([5, 10, 15, 20, 25])
    d = rng.choice([1, -1])
    return mk('g5known', grade, level, ns(f'{n} × {k} = {fmt(n * k)}. {n} × {k + d} ='), dig(n * (k + d)),
              read=f'{n} times {k} is {fmt(n * k)}. So {n} times {k + d} equals what?',
              mistakes=f'{fmt(n * k + d)}: {"added" if d > 0 else "took away"} 1, not 1 lot of {n}.', say=f'{n} × {k + d} is 1 {"more" if d > 0 else "fewer"} {n}.',
              stuck=f'Draw a bar of {k} parts of {n}, then {"add" if d > 0 else "take away"} 1 part (known facts).',
              steps=[(f'{n} × {k} = {fmt(n * k)}.', fmt(n * k)), (f'{"Add" if d > 0 else "Take away"} 1 lot of {n}.', f'{fmt(n * k)} {"+" if d > 0 else "−"} {n}'),
                     (f'{n} × {k + d} = {fmt(n * (k + d))}.', fmt(n * (k + d)))],
              calc=dict(v='expr', e=f'{n} × {k + d}'), focus=False)


def g_pairs(grade, level, sup, rng):
    k = rng.choice([2, 3, 4, 5]) if not sup else rng.choice([2, 3])
    step = 1 if sup else rng.choice([1, 2, 3])
    n = 4 if sup else 5
    xs = [step * i for i in range(n)]
    ys = [k * x for x in xs]
    v = rng.random()
    if sup or v < .5:
        j = rng.randrange(1, n)
        right = f'({xs[j]}, {ys[j]})'
        wrong = [f'({ys[j]}, {xs[j]})'] + ([] if sup else [f'({xs[j]}, {ys[j] + k})'])
        if xs[j] == ys[j]: wrong[0] = f'({xs[j]}, {ys[j] + 1})'
        opts, ri = place(rng, right, wrong)
        return mk('g5pairs', grade, level, f'Which pair is column {j + 1}?', choice(opts, ri),
                  P.table(('x', 'y'), [[str(x) for x in xs], [str(y) for y in ys]]),
                  read=f'Look at column {j + 1}. x is {xs[j]} and y is {ys[j]}. Which ordered pair is it?',
                  mistakes=f'({ys[j]}, {xs[j]}): swapped the terms. x comes first.', say='An ordered pair is (x, y): x first, then y.',
                  stuck='Point to x in the column, then y. Write (x, y) (ordered pairs).', ell='Say "x first, then y". Point to the top, then the bottom.',
                  steps=[(f'x is {xs[j]}.', xs[j]), (f'y is {ys[j]}.', ys[j]), (f'The pair is {right}.', right)],
                  calc=dict(v='pair_c', j=j, opts=opts, pic='table'))
    j = rng.randrange(2, n)
    yshow = [str(y) for y in ys]; yshow[j] = '?'
    return mk('g5pairs', grade, level, f'Find the missing y.', dig(ys[j]), P.table(('x', 'y'), [[str(x) for x in xs], yshow]),
              read=f'The table shows x and y. Find the missing y when x is {xs[j]}.',
              mistakes=f'{ys[j - 1] + k}: added {k} each time, but x goes up in {step}s.' if step > 1 else f'{xs[j] + k}: added {k}, not × {k}.',
              say='Find the rule from x to y in another column.', stuck=f'Look at x = {xs[1]}, y = {ys[1]}: y is {k} times x (patterns and rules).',
              steps=[(f'Find the rule: {xs[1]} → {ys[1]}.', f'y = {k} × x'), (f'x is {xs[j]}.', f'{k} × {xs[j]}'), (f'y = {ys[j]}.', ys[j])],
              calc=dict(v='tabley', j=j, pic='table'), focus=True)


# always / sometimes / never: each statement is checked by solve() on the numbers 1 to 60
ASN = {
    'odd+odd': 'The sum of 2 odd numbers is even.',
    'even+even': 'The sum of 2 even numbers is odd.',
    'odd*odd': 'The product of 2 odd numbers is even.',
    'even*even': 'The product of 2 even numbers is a multiple of 4.',
    'm6m3': 'A multiple of 6 is a multiple of 3.',
    'm3m6': 'A multiple of 3 is a multiple of 6.',
    'm4even': 'A multiple of 4 is even.',
    'evenm4': 'An even number is a multiple of 4.',
    'primeodd': 'A prime number is odd.',
    'm10m5': 'A multiple of 10 is a multiple of 5.',
    'm5m10': 'A multiple of 5 is a multiple of 10.',
    'sq_even': 'A square number is even.',
}
ASN_TRUTH = {'odd+odd': 'always', 'even+even': 'never', 'odd*odd': 'never', 'even*even': 'always', 'm6m3': 'always', 'm3m6': 'sometimes',
             'm4even': 'always', 'evenm4': 'sometimes', 'primeodd': 'sometimes', 'm10m5': 'always', 'm5m10': 'sometimes', 'sq_even': 'sometimes'}


def g_reason(grade, level, sup, rng):
    v = rng.random()
    if sup:
        if v < .5:
            a, b = rng.randint(2, 9), rng.randint(2, 9)
            claim = rng.choice(['even', 'odd'])
            opts = ['True', 'False']
            ri = 0 if ((a + b) % 2 == 0) == (claim == 'even') else 1
            return mk('g5reason', grade, level, ns(f'{a} + {b} is {claim}.') + ' True or false?', choice(opts, ri), P.pairs(a + b),
                      read=f'{a} plus {b} is {claim}. Is it true or false? Look at the pairs.',
                      mistakes='Odd: 1 cube has no partner. Even: every cube has a partner.', say=f'{a} + {b} = {a + b}. Is 1 cube left over?',
                      stuck='Put cubes in pairs. Even: no cube is left over (odd and even).', ell='Say "pair". Point to each pair.',
                      steps=[(f'{a} + {b} = {a + b}.', a + b), ('Is 1 cube left over?', 'yes' if (a + b) % 2 else 'no'), (f'Circle {opts[ri]}.', opts[ri])],
                      calc=dict(v='tfpar', n=a + b, claim=claim, opts=opts, pic='pairs'))
        m = rng.choice([3, 4, 5]); n = m * rng.randint(2, 6) + rng.choice([0, 0, 1, 2])
        opts = ['True', 'False']
        ri = 0 if n % m == 0 else 1
        q, r = divmod(n, m)
        return mk('g5reason', grade, level, f'{n} is a multiple of {m}. True or false?', choice(opts, ri), P.array(m, q, extra_col=r),
                  read=f'{n} counters in columns of {m}. Is {n} a multiple of {m}?', mistakes='A multiple makes full columns with none left over.',
                  say=f'Columns of {m}: is any counter left over?', stuck=f'Count in {m}s: is {n} in the count? (multiples).',
                  steps=[(f'Columns of {m}.', f'{q} columns'), ('Left over?', r), (f'Circle {opts[ri]}.', opts[ri])],
                  calc=dict(v='tfmul', n=n, m=m, opts=opts, pic='array'))
    if v < .65:
        sid = rng.choice(sorted(ASN))
        opts = ['always', 'sometimes', 'never']
        ri = opts.index(ASN_TRUTH[sid])
        return mk('g5reason', grade, level, ASN[sid] + ' Circle.', circle_text(opts, ri),
                  read=ASN[sid] + ' Is it always, sometimes or never true?',
                  mistakes='Tried only 1 example. "Always" needs it true every time; 1 example that fails makes it "sometimes" or "never".',
                  say='Try 3 or 4 examples. Look for one that does not work.', stuck='Make a table of examples and mark each one true or false (reasoning).',
                  steps=[('Try some examples.', ''), ('Is there one that does not work? One that does?', ''), (f'Circle {opts[ri]}.', opts[ri])],
                  calc=dict(v='asn', sid=sid, opts=opts), focus=False)
    m = rng.choice([6, 7, 8, 9])
    good = rng.sample([m * i for i in range(3, 12)], 2)
    bad = rng.choice([x for x in range(20, 100) if x % m and abs(x - good[0]) < 25 and str(x) not in map(str, good)])
    opts, ri = place(rng, str(bad), [str(g) for g in good])
    return mk('g5reason', grade, level, f'Two are multiples of {m}. Circle the odd one out.', circle_text(opts, ri),
              mistakes=f'Picked a multiple of {m}.', say=f'Check each number: is it in the {m}s count?', stuck=f'Count in {m}s (multiples).',
              steps=[(f'Try each with ÷ {m}.', ', '.join(f'{o} ÷ {m} = {int(o) // m}' + (f' r {int(o) % m}' if int(o) % m else '') for o in opts)), (f'{bad} is not a multiple of {m}.', bad), (f'Circle {bad}.', bad)],
              calc=dict(v='oddone', m=m, opts=opts), focus=False)


GEN = {'g5fm1': g_fm1, 'g5fm2': g_fm2, 'g5bigadd': g_bigadd, 'g5addmul': g_addmul, 'g5cfac': g_cfac, 'g5cmul': g_cmul,
       'g5order': g_order, 'g5div10': g_div10, 'g5mul10': g_mul10, 'g5divfac': g_divfac, 'g5project': g_project,
       'g5factors': g_factors, 'g5pairs': g_pairs, 'g5longdiv': g_longdiv, 'g5longrem': g_longrem, 'g5mental': g_mental,
       'g5mul42': g_mul42, 'g5primes': g_primes, 'g5mixed': g_mixed, 'g5known': g_known, 'g5reason': g_reason,
       'g5divrule': g_divrule, 'g5short': g_short, 'g5multi': g_multi, 'g5divprob': g_divprob, 'g5mulprob': g_mulprob,
       'g5sqcube': g_sqcube}


# ---------------------------------------------------------------- solve: worked out again from calc (and the picture)
def vals(pic, key=None):
    """the data-val strings of a picture (optionally only those starting with key + ':')."""
    out = re.findall(r'data-val="([^"]*)"', pic)
    if key is None: return out
    return [x.split(':', 1)[1] for x in out if x.startswith(key + ':')]


def num(s): return Fraction(str(s).replace(',', ''))


def one(ok):
    if len(ok) != 1: raise ValueError(f'{len(ok)} options fit')
    return ok[0]


def run(x, ops):
    for op, k in ops: x = OPS[op](Fraction(x), Fraction(k))
    return x


def undo(y, ops):
    for op, k in reversed(ops): y = OPS[UNDO[op]](Fraction(y), Fraction(k))
    return y


def isqrt_exact(n, e):
    r = round(n ** (1 / e))
    return any((r + d) ** e == n for d in (-1, 0, 1))


def asn_test(sid):
    odd = [x for x in range(1, 61) if x % 2]; even = [x for x in range(1, 61) if x % 2 == 0]
    cases = {'odd+odd': [(a + b) % 2 == 0 for a in odd for b in odd], 'even+even': [(a + b) % 2 == 1 for a in even for b in even],
             'odd*odd': [(a * b) % 2 == 0 for a in odd for b in odd], 'even*even': [(a * b) % 4 == 0 for a in even for b in even],
             'm6m3': [x % 3 == 0 for x in range(6, 361, 6)], 'm3m6': [x % 6 == 0 for x in range(3, 181, 3)],
             'm4even': [x % 2 == 0 for x in range(4, 241, 4)], 'evenm4': [x % 4 == 0 for x in even],
             'primeodd': [x % 2 == 1 for x in range(2, 100) if all(x % d for d in range(2, x))],
             'm10m5': [x % 5 == 0 for x in range(10, 601, 10)], 'm5m10': [x % 10 == 0 for x in range(5, 301, 5)],
             'sq_even': [(i * i) % 2 == 0 for i in range(1, 30)]}[sid]
    return 'always' if all(cases) else 'never' if not any(cases) else 'sometimes'


def solve(it):
    c, a, pic = it['calc'], it['answer'], it.get('picture') or ''
    v = c['v']
    opts = c.get('opts')
    if v == 'ap':
        if pic: assert vals(pic)[0] == fmt(c['x']) and re.findall(r'data-op="([^"]*)"', pic) == [f'{o} {k}' for o, k in c['ops']]
        return fmt(run(c['x'], c['ops']))
    if v == 'inv':
        assert vals(pic)[-1] == fmt(c['y'])
        return fmt(undo(c['y'], c['ops']))
    if v == 'rule':
        ok = [i for i, o in enumerate(opts) if all(OPS[o.split()[0]](Fraction(x), Fraction(int(o.split()[1]))) == y for x, y in c['pairs'])]
        return one(ok)
    if v == 'expr':
        if c.get('pic') == 'col': assert vals(pic, 'a') == [str(c['a'])] and vals(pic, 'b') == [str(c['b'])]
        if c.get('pic') == 'chain':
            x = int(vals(pic)[0]); assert re.findall(r'data-op="([^"]*)"', pic) == ['× 10', '÷ 2'] and int(vals(pic)[1]) == x * 10
        return fmt(ev(c['e']))
    if v == 'expr_c': return one([i for i, o in enumerate(opts) if num(o) == ev(c['e'])])
    if v == 'link':
        if c.get('pic') == 'bar': return fmt(len(re.findall(r'data-part="1"', pic)))
        return fmt(c['b'] - c['a'] if c['how'] == '+' else Fraction(c['b'], c['a']))
    if v == 'seq':
        s = c['seq']
        assert all(OPS[c['op']](s[i], c['k']) == s[i + 1] for i in range(len(s) - 1))
        return fmt(OPS[c['op']](s[-1], c['k']))
    if v == 'linktrue':
        def true(o):
            m = re.fullmatch(r'(\d+) is (\d+) (times|more than) (\d+)', o)
            b, k, how, x = int(m.group(1)), int(m.group(2)), m.group(3), int(m.group(4))
            return b == k * x if how == 'times' else b == k + x
        return one([i for i, o in enumerate(opts) if true(o)])
    if v == 'cfac_c':
        if c.get('pic') == 'lists':
            assert [int(x) for x in vals(pic, '0')] == factors(c['a']) and [int(x) for x in vals(pic, '1')] == factors(c['b'])
        return one([i for i, o in enumerate(opts) if c['a'] % int(o) == 0 and c['b'] % int(o) == 0])
    if v == 'gcf': return fmt(max(d for d in range(1, min(c['a'], c['b']) + 1) if c['a'] % d == 0 and c['b'] % d == 0))
    if v == 'cmul_c': return one([i for i, o in enumerate(opts) if int(o) % c['a'] == 0 and int(o) % c['b'] == 0])
    if v == 'lcm': return fmt(next(x for x in range(1, c['a'] * c['b'] + 1) if x % c['a'] == 0 and x % c['b'] == 0))
    if v == 'pow':
        if 'n' in c:
            if c.get('pic') == 'array': return fmt(len(re.findall(r'data-dot=', pic)))
            if c.get('pic') == 'layers': return fmt(len(re.findall(r'data-cube=', pic)))
            r = 1
            for _ in range(c['e']): r *= c['n']
            return fmt(r)
        x, m = Fraction(c['x']), c['m']
        if c.get('pic') == 'pv':
            shown = {int(p): d for p, d in (s.split(':') for s in vals(pic))}
            assert sum(int(d) * Fraction(10) ** p for p, d in shown.items()) == x
        y = x
        for _ in range(len(str(m)) - 1): y = y * 10 if c['op'] == '×' else y / 10
        return fmt(y)
    if v == 'powmiss':
        x, y = Fraction(c['x']), Fraction(c['y'])
        return one([i for i, o in enumerate(opts) if OPS[c['op']](x, num(o)) == y])
    if v == 'fway':
        def prod(o):
            p = 1
            for k in re.findall(r'÷ (\d+)', o): p *= int(k)
            return p
        return one([i for i, o in enumerate(opts) if prod(o) == c['d']])
    if v == 'div':
        if c.get('pic') == 'chain':
            assert vals(pic)[0] == fmt(c['a'])
            x = c['a']
            for op in re.findall(r'data-op="÷ (\d+)"', pic): x = Fraction(x, int(op))
            assert x == Fraction(c['a'], c['b'])
        if c.get('pic') == 'bus': assert vals(pic, 'n') == [str(c['a'])] and vals(pic, 'd') == [str(c['b'])]
        if c.get('pic') == 'mult': assert all(int(m) % c['b'] == 0 for m in vals(pic, 'm'))
        q, r = divmod(c['a'], c['b'])
        if r: raise ValueError('not exact')
        return fmt(q)
    if v == 'tfdiv': return opts.index('True' if c['claim'] * c['b'] == c['a'] else 'False')
    if v == 'quot': return fmt(c['a'] // c['b'])
    if v == 'rem': return fmt(c['a'] % c['b'])
    if v == 'ceil': return fmt(-(-c['a'] // c['b']))
    if v == 'qr_c':
        q, r = divmod(c['a'], c['b'])
        return one([i for i, o in enumerate(opts) if o == f'{fmt(q)} r {r}'])
    if v == 'div_c': return one([i for i, o in enumerate(opts) if num(o) * c['b'] == c['a']])
    if v == 'est':
        rd = lambda x: (x + c['unit'] // 2) // c['unit'] * c['unit']
        e = rd(c['a']) + rd(c['b']) if c['op'] == '+' else rd(c['a']) - rd(c['b'])
        return one([i for i, o in enumerate(opts) if num(o) == e])
    if v == 'estmul':
        def lead(x):
            p = 10 ** (len(str(x)) - 1)
            return (x + p // 2) // p * p
        return one([i for i, o in enumerate(opts) if num(o) == lead(c['a']) * lead(c['b'])])
    if v == 'grid':
        ta = [int(x) for x in vals(pic, 'a')]; tb = [int(x) for x in vals(pic, 'b')]
        assert sum(ta) == c['a'] and sum(tb) == c['b']
        return fmt(sum(x * y for x in ta for y in tb))
    if v == 'pair':
        if c.get('pic') == 'array': return fmt(len(re.findall(r'data-dot=', pic)) // c['a'])
        return fmt(c['n'] // c['a'])
    if v == 'isfac': return opts.index('Yes' if c['n'] % c['d'] == 0 else 'No')
    if v == 'nfac': return fmt(sum(1 for d in range(1, c['n'] + 1) if c['n'] % d == 0))
    if v == 'notfac': return one([i for i, o in enumerate(opts) if c['n'] % int(o)])
    if v == 'prime_c':
        pr = lambda n: n > 1 and all(n % d for d in range(2, n))
        return one([i for i, o in enumerate(opts) if pr(int(o))])
    if v == 'nextprime':
        x = c['n'] + 1
        while not all(x % d for d in range(2, x)): x += 1
        return fmt(x)
    if v == 'nprimes': return fmt(sum(1 for x in range(c['lo'], c['hi'] + 1) if x > 1 and all(x % d for d in range(2, x))))
    if v == 'divyn': return opts.index('Yes' if c['n'] % c['d'] == 0 else 'No')
    if v == 'divis_c': return one([i for i, o in enumerate(opts) if int(o) % c['d'] == 0])
    if v == 'square_c': return one([i for i, o in enumerate(opts) if isqrt_exact(int(o), 2)])
    if v == 'cube_c': return one([i for i, o in enumerate(opts) if isqrt_exact(int(o), 3)])
    if v == 'rcx': return fmt(c['r'] * c['c'] - c['x'])
    if v == 'bagsleft': return fmt((c['r'] - c['x']) * c['c'])
    if v == 'boxes': return fmt(Fraction(c['ka'], c['a']) + Fraction(c['kb'], c['b']))
    if v == 'pw':
        w = int(vals(pic, 'w')[0]); ps = [int(x) for x in vals(pic, 'p')]
        assert sum(ps) == w and all(p % c['d'] == 0 for p in ps)
        return fmt(sum(p // c['d'] for p in ps))
    if v == 'fracof':
        n = int(vals(pic, 'n')[0]); parts = re.findall(r'data-part="([01])"', pic)
        return fmt(Fraction(n, len(parts)) * parts.count('1'))
    if v == 'fracnot': return fmt(c['n'] - Fraction(c['n'] * c['a'], c['d']))
    if v == 'perim':
        l, w = int(vals(pic, 'l')[0]), int(vals(pic, 'w')[0]); return fmt(l + w + l + w)
    if v == 'area':
        l, w = int(vals(pic, 'l')[0]), int(vals(pic, 'w')[0]); return fmt(l * w)
    if v == 'jug': return fmt(Fraction(c['L'] * 1000, c['c']))
    if v == 'rope': return fmt(Fraction(c['m'] * 100, c['k']))
    if v == 'juice': return fmt(c['n'] * 7 * c['wk'])
    if v == 'vol':
        if c.get('pic') == 'layers': return fmt(len(re.findall(r'data-cube=', pic)))
        return fmt(c['l'] * c['w'] * c['h'])
    if v == 'vol_c': return one([i for i, o in enumerate(opts) if '+' not in o and ev(o) == c['V']])
    if v == 'packets': return fmt(Fraction(c['l'] * c['w'], c['c']))
    if v == 'known1':
        n = int(re.findall(r'>(\d+)</text>', pic)[0])
        return fmt(n * len(re.findall(r'data-part="[12]"', pic)))
    if v == 'pair_c':
        x = [vv.split(':')[2] for vv in vals(pic) if vv.startswith(f'0:{c["j"]}:')][0]
        y = [vv.split(':')[2] for vv in vals(pic) if vv.startswith(f'1:{c["j"]}:')][0]
        return one([i for i, o in enumerate(opts) if o == f'({x}, {y})'])
    if v == 'tabley':
        cells = [vv.split(':') for vv in vals(pic)]
        xs = {int(cc): int(val) for r, cc, val in cells if r == '0'}
        ys = {int(cc): val for r, cc, val in cells if r == '1'}
        known = [(xs[k], int(y)) for k, y in ys.items() if y != '?' and xs[k]]
        ratios = {Fraction(y, x) for x, y in known}
        assert len(ratios) == 1
        return fmt(ratios.pop() * xs[c['j']])
    if v == 'tfpar':
        n = len(re.findall(r'data-dot=', pic))
        return opts.index('True' if (n % 2 == 0) == (c['claim'] == 'even') else 'False')
    if v == 'tfmul': return opts.index('True' if c['n'] % c['m'] == 0 else 'False')
    if v == 'asn': return opts.index(asn_test(c['sid']))
    if v == 'oddone': return one([i for i, o in enumerate(opts) if int(o) % c['m']])
    raise KeyError(v)
