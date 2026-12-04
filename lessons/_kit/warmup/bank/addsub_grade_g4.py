"""Addition and Subtraction bank, Grade 4 lessons (warmups-all, Phase 2, per-grade module). The contract is in
bank/__init__.py: this module owns every G4 lesson of the addsub bank (SKILLS, skill_of, make, solve).

The skills follow the G4 lessons' own questions (lessons/g4-*/sheet.html, WRM Year 5 Autumn Block 2 and Summer Block 4,
CCSS 4.NBT.B.4, 4.NBT.A.3, 4.OA.A.3, 6.NS.C.7): column addition and subtraction with more than 4 digits, mental
strategies (round and adjust, facts scaled up), the inverse to check and to find a missing number, multi-step problems,
rounding to check, comparing calculations without working them out, missing numbers in related calculations
(36 + 45 = 35 + ?), and the difference between a positive and a negative number.

Core uses the lesson's own numbers and a picture only where the lesson's question has one. Support uses smaller numbers,
fewer words and a picture that shows the numbers (the column method on squared paper, bar models, a number line through
zero, number lines for rounding, a jump line for round and adjust), and 2 options rather than 3 where it fits.
Drawings: muldiv_grade_g4_pics.py (our own SVG, shared by the two G4 modules).

solve() works every answer out again from item['calc'] (and, where there is a picture, from what the picture shows).
"""
import re

from .. import items as I
from . import muldiv_grade_g4_pics as P

MINUS = '−'
NBSP = ' '
NAMES = ['Mariam', 'Ahmed', 'Fatima', 'Khalid', 'Noor', 'Hamad', 'Aisha', 'Omar', 'Salma', 'Yousef', 'Huda', 'Ali']

SKILLS = {
    'g4add5': 'add numbers with more than 4 digits in columns',
    'g4sub5': 'subtract numbers with more than 4 digits in columns',
    'g4cmp': 'compare calculations without working them out (circle the greater, the greatest, the equal one)',
    'g4missing': 'find a missing number from a related calculation (536 + 275 = 540 + ?)',
    'g4negdiff': 'the difference between a positive and a negative number',
    'g4inverse': 'inverse operations: find a missing number, check an answer',
    'g4mental': 'mental strategies: round and adjust (+ 99, − 999), facts scaled up',
    'g4multistep': 'multi-step addition and subtraction problems',
    'g4roundchk': 'round to estimate and check an answer',
}

TITLES = {
    'Add whole numbers with more than four digits': 'g4add5',
    'Subtract whole numbers with more than four digits': 'g4sub5',
    'Compare calculations': 'g4cmp',
    'Find missing numbers': 'g4missing',
    'Find the difference': 'g4negdiff',
    'Inverse operations (addition and subtraction)': 'g4inverse',
    'Mental strategies': 'g4mental',
    'Multi-step addition and subtraction problems': 'g4multistep',
    'Round to check answers': 'g4roundchk',
}


def skill_of(title, grade):
    if title in TITLES: return TITLES[title]
    raise NotImplementedError(title)


def make(skill, grade, level, rng, title=''):
    if skill not in GEN: raise NotImplementedError(skill)
    return GEN[skill](grade, level, rng)


# ================================================================ helpers
def S(text, change=''):
    return {'text': text, 'change': str(change)}


def f(v): return P.fnum(v)


def val(v):
    return ('-' if v < 0 else '') + (f'{abs(v):,}' if abs(v) >= 1000 else str(abs(v)))


def dg(v, unit=None):
    a = {'type': 'digits', 'value': val(v)}
    if unit: a['unit'] = unit
    return a


def ns(t): return t.replace(' ', NBSP)


def sgn(op): return '+' if op == '+' else MINUS


def spoken(p):
    out = p
    for a, b in ((f' {MINUS} ', ' minus '), (' + ', ' plus '), (' = ?', ' equals what?'), (' =', ' equals'), (MINUS, 'negative '), (NBSP, ' ')):
        out = out.replace(a, b)
    return out


def mk(skill, grade, level, prompt, answer, pic='', calc=None, mistakes='', say='', stuck='', ell='', tier2='', steps=(), read=None):
    it = I.item(skill, grade, level, prompt, answer, pic, bool(pic), read or spoken(prompt), mistakes, say, stuck, calc or {})
    it['teacher']['ell'] = ell or 'Read the question slowly and point to each number. Accept pointing or one word.'
    it['teacher']['tier2'] = tier2 or 'Use the Support paper. Place value counters or a bar model on the table first.'
    it['steps'] = [s if isinstance(s, dict) else S(*s) for s in steps]
    if pic: it['min_h_mm'] = P.min_h_mm(pic)
    return it


def circle_text(opts, right):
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


def dgt(v, p): return v // p % 10


def carries(a, b):
    return sum(1 for p in (1, 10, 100, 1000, 10000) if (a % (p * 10)) // p + (b % (p * 10)) // p + (1 if (a % p) + (b % p) >= p else 0) >= 10)


def borrows(a, b):
    out, br = 0, 0
    for p in (1, 10, 100, 1000, 10000):
        br = 1 if dgt(a, p) - br < dgt(b, p) else 0
        out += br
    return out


def col_steps(a, b, op):
    names = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands']
    out, c = [S('Line up the digits: ones under ones.', f'{f(a)} {sgn(op)} {f(b)}')], 0
    for i, p in enumerate((1, 10, 100, 1000, 10000)):
        if a < p and b < p: break
        x, y = dgt(a, p), dgt(b, p)
        if op == '+':
            s = x + y + c
            out.append(S(f'Add the {names[i]}.' + (' Add the 1 we exchanged.' if c else ''), f'{x} + {y}{" + 1" if c else ""} = {s}' + (f': write {s - 10}, exchange 1' if s >= 10 else '')))
            c = 1 if s >= 10 else 0
        else:
            x -= c
            if x < y:
                out.append(S(f'Subtract the {names[i]}: exchange 1 from the next column.', f'{x + 10} {MINUS} {y} = {x + 10 - y}')); c = 1
            else:
                out.append(S(f'Subtract the {names[i]}.', f'{x} {MINUS} {y} = {x - y}')); c = 0
    r = a + b if op == '+' else a - b
    out.append(S(f'{f(a)} {sgn(op)} {f(b)} = {f(r)}.', f(r)))
    return out


# ================================================================ column addition and subtraction
def g_add5(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        for _ in range(2000):
            a, b = rng.randint(1101, 5999), rng.randint(1101, 3999)
            if a + b <= 9999 and a % 10 and b % 10 and carries(a, b) <= 1: break
        return mk('g4add5', grade, level, f'Add. {f(a)} + {f(b)} =', dg(a + b), P.column([a, b], '+', answer_cells=len(str(a + b))), dict(g4='col'),
                  read=f'Add {f(a)} plus {f(b)} in columns.',
                  mistakes='Wrote a column total of 10 or more and did not exchange.', say='Ones first. 10 or more? Exchange 10 for 1 in the next column.',
                  stuck='Make both numbers with place value counters, then join each column.', steps=col_steps(a, b, '+'))
    for _ in range(2000):
        a = rng.randint(10101, 69999)
        b = rng.randint(1011, 9999) if rng.random() < .5 else rng.randint(10101, 39999)
        if a + b <= 99999 and a % 10 and b % 10 and carries(a, b) >= 1: break
    common = dict(say='Line up the digits. Add from the ones. Exchange when a column makes 10 or more.',
                  stuck='Write the numbers in a place value chart first.', ell='Point to each column: "ones", "tens", "hundreds" …')
    if v < .45:
        return mk('g4add5', grade, level, f'{f(a)} + {f(b)} =', dg(a + b), '', dict(g4='add', a=a, b=b),
                  mistakes=f'{f(a + b - 10)} or {f(a + b - 100)}: forgot an exchanged 1.' + (f' {f(a + 10 * b)}: did not line up the ones.' if b < 10000 and a + 10 * b < 10 ** 6 else ''),
                  steps=col_steps(a, b, '+'), **common)
    if v < .75:
        return mk('g4add5', grade, level, f'{f(a)} fans come to match 1. {f(b)} fans come to match 2. How many fans altogether?', dg(a + b), '', dict(g4='add', a=a, b=b),
                  mistakes=f'{f(abs(a - b))}: subtracted.', steps=[S('Altogether: add.', f'{f(a)} + {f(b)}')] + col_steps(a, b, '+'), **common)
    for _ in range(2000):
        ps = [(rng.randint(15, 40) * 1000 + rng.choice([0, 250, 500, 750]), rng.randint(9, 30) * 1000 + rng.choice([0, 500, 800])) for _ in range(3)]
        s = [x + y for x, y in ps]
        if sum(1 for z in s if z > 50000) == 1 and 50000 not in s and len(set(ps)) == 3 and all(abs(z - 50000) >= 500 for z in s): break
    opts = [f'{f(x)} + {f(y)}' for x, y in ps]
    ri = [i for i, z in enumerate(s) if z > 50000][0]
    return mk('g4add5', grade, level, 'Circle the sum that is greater than 50,000.', circle_text(opts, ri), '', dict(g4='gt', limit=50000, opts=opts),
              mistakes='Looked at the first number only.', say='Add the ten thousands and the thousands first.',
              steps=[S(f'{o} = {f(z)}.', '') for o, z in zip(opts, s)] + [S(f'Circle {opts[ri]}.', opts[ri])],
              stuck='Round each number to the nearest 1,000 and add.', ell='Say "greater than 50,000".')


def g_sub5(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        for _ in range(2000):
            a, b = rng.randint(3101, 9899), rng.randint(1101, 5999)
            if b < a - 500 and a % 10 and b % 10 and borrows(a, b) <= 1: break
        return mk('g4sub5', grade, level, f'Subtract. {f(a)} {MINUS} {f(b)} =', dg(a - b), P.column([a, b], '-', answer_cells=len(str(a))), dict(g4='col'),
                  read=f'Subtract {f(a)} minus {f(b)} in columns.',
                  mistakes='Took the smaller digit from the bigger one instead of exchanging.', say='Ones first. Not enough? Exchange 1 from the next column.',
                  stuck='Make the first number with place value counters. Take away the second.', steps=col_steps(a, b, '-'))
    common = dict(say='Line up the digits. Subtract from the ones. Exchange when the top digit is too small.',
                  stuck='Use place value counters: make the first number only, then take away.', ell='Say "exchange" as you swap 1 counter for 10.')
    if v < .4:
        for _ in range(2000):
            a = rng.randint(12011, 89999)
            b = rng.choice([rng.randint(101, 999), rng.randint(1011, 9999), rng.randint(10101, 49999)])
            if b < a - 1000 and a % 10 and b % 10 and borrows(a, b) >= 1: break
        return mk('g4sub5', grade, level, f'{f(a)} {MINUS} {f(b)} =', dg(a - b), '', dict(g4='sub', a=a, b=b),
                  mistakes='Took the smaller digit from the bigger one in a column.', steps=col_steps(a, b, '-'), **common)
    if v < .65:
        a = rng.choice([10000, 20000, 30000, 50000])
        b = rng.randint(1011, 9899)
        while b % 10 == 0: b += 1
        return mk('g4sub5', grade, level, f'{f(a)} {MINUS} {f(b)} =', dg(a - b), '', dict(g4='sub', a=a, b=b),
                  mistakes='Wrote 0 − a digit as the digit: exchange across the zeros first.',
                  steps=[S('No ones, tens or hundreds: exchange from the left.', f'{f(a)} = {f(a - 10)} + 10'), S(f'Or: {f(a - 1)} {MINUS} {f(b - 1)}, no exchange.', f(a - b))],
                  say='Exchange across the zeros, or take 1 from both numbers first.', stuck='Use a number line: count on from ' + f(b) + '.')
    for _ in range(2000):
        a, b = rng.randint(10101, 29999), rng.randint(5011, 19999)
        if b < a - 1000 and a % 10 and b % 10 and borrows(a, b) >= 1: break
    return mk('g4sub5', grade, level, f'Plane A flies {f(a)} km. Plane B flies {f(b)} km. How much farther does plane A fly?', dg(a - b, 'km'), '', dict(g4='sub', a=a, b=b),
              mistakes=f'{f(a + b)}: added.', steps=[S('How much farther: subtract.', f'{f(a)} {MINUS} {f(b)}')] + col_steps(a, b, '-'), **common)


# ================================================================ compare calculations, missing numbers
def g_cmp(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        x = rng.randint(21, 59); y, z = rng.sample(range(11, 39), 2)
        exprs = [(x, y), (x, z)]
        rng.shuffle(exprs)
        opts = [f'{p} + {q}' for p, q in exprs]
        ri = 0 if exprs[0][1] > exprs[1][1] else 1
        pic = P.scaled_rows([[(p, str(p)), (q, str(q))] for p, q in exprs])
        return mk('g4cmp', grade, level, 'Which is greater? Circle it.', circle_text(opts, ri), pic, dict(g4='cmpbig', opts=opts),
                  read=f'Which is greater: {spoken(opts[0])} or {spoken(opts[1])}? Circle it.',
                  mistakes='Looked at the first number only: both start the same.', say=f'Both start with {x}. Which adds more?',
                  stuck='Compare the bars: the longer bar is greater.', steps=[S(f'Both start with {x}.', ''), S(f'{max(y, z)} > {min(y, z)}.', ''), S(f'Circle {opts[ri]}.', opts[ri])])
    if v < .4:
        x = rng.randint(1200, 8999) if rng.random() < .6 else rng.randint(240, 899)
        op = rng.choice(['+', '-'])
        y, z = rng.sample(range(100, min(x - 50, 1500) if op == '-' else 1500), 2)
        opts = [ns(f'{f(x)} {sgn(op)} {f(y)}'), ns(f'{f(x)} {sgn(op)} {f(z)}')]
        vals = [x + y, x + z] if op == '+' else [x - y, x - z]
        ri = 0 if vals[0] > vals[1] else 1
        return mk('g4cmp', grade, level, 'Which is greater? Circle it. Do not work them out.', circle_text(opts, ri), '', dict(g4='cmpbig', opts=opts),
                  read=f'Which is greater: {spoken(opts[0])} or {spoken(opts[1])}? Circle it.',
                  mistakes='Subtracting more leaves less.' if op == '-' else 'Adding more gives more.',
                  say=('The same start. Take away less to keep more.' if op == '-' else 'The same start. Add more to get more.'),
                  stuck='Draw two bars that start the same.', steps=[S(f'Both start with {f(x)}.', ''), S(f'Circle {opts[ri]}.', opts[ri])])
    if v < .7:
        b = rng.randint(110, 480); a = rng.randint(250, 690)
        ds = rng.sample([100, 20, 200, 10, 300], 2)
        firsts = [a, a + ds[0], a + ds[1]]
        rng.shuffle(firsts)
        opts = [ns(f'{p} + {b}') for p in firsts]
        ri = firsts.index(max(firsts))
        return mk('g4cmp', grade, level, 'Circle the one with the greatest answer.', circle_text(opts, ri), '', dict(g4='cmpbig', opts=opts),
                  mistakes='Worked out only one, or looked at the ones digits.', say=f'Each one adds {b}. Which first number is greatest?',
                  stuck='Compare the first numbers: hundreds, then tens.', steps=[S(f'All add {b}.', ''), S(f'{max(firsts)} is the greatest first number.', ''), S(f'Circle {opts[ri]}.', opts[ri])])
    a, b = rng.randint(21, 89), rng.randint(11, 79)
    while a == b: b += 1
    right = ns(f'{b} + {a}')
    w1 = ns(f'{a} {MINUS} {b}') if a > b else ns(f'{b} {MINUS} {a}')
    w2 = ns(f'{b} + {a + 10}')
    opts, ri = place(rng, right, [w1, w2])
    return mk('g4cmp', grade, level, ns(f'Circle the one equal to {a} + {b}.'), circle_text(opts, ri), '', dict(g4='cmpeq', a=a, b=b, opts=opts),
              read=f'Circle the one equal to {a} plus {b}.', mistakes='Picked a subtraction: you can swap the numbers in an addition, not in a subtraction.',
              say='Adding in any order gives the same answer.', stuck='Make the two numbers with cubes. Swap them round.',
              steps=[S(f'{a} + {b} = {b} + {a}.', ''), S(f'Circle {right}.', right)])


def g_missing(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        a, b = rng.randint(21, 59), rng.randint(21, 49)
        d = rng.choice([-2, -1, 1, 2])
        c = a + d
        m = a + b - c
        pic = P.two_bars([(a, str(a)), (b, str(b))], [(c, str(c)), (m, '?')])
        return mk('g4missing', grade, level, ns(f'{a} + {b} = {c} + ?'), dg(m), pic, dict(g4='bars2'),
                  read=f'{a} plus {b} equals {c} plus what?',
                  mistakes=f'{b}: copied the number. {b + d}: changed it the wrong way.', say=f'{c} is {abs(d)} {"more" if d > 0 else "less"} than {a}, so the other part is {abs(d)} {"less" if d > 0 else "more"}.',
                  stuck='Both bars are the same length. One part grows, the other shrinks.',
                  steps=[S(f'{a} → {c}: {"+" if d > 0 else MINUS}{abs(d)}.', ''), S(f'So {b} → {m}.', m)])
    if v < .4:
        a, b = rng.randint(120, 890), rng.randint(110, 690)
        c = (a + 5) // 10 * 10 if a % 10 else a + rng.choice([-1, 1])
        if c == a: c = a + 10
        m = a + b - c
        return mk('g4missing', grade, level, ns(f'{f(a)} + {f(b)} = {f(c)} + ?'), dg(m), '', dict(g4='addeq', a=a, b=b, c=c),
                  read=f'{f(a)} plus {f(b)} equals {f(c)} plus what?',
                  mistakes=f'{f(b + (c - a))}: changed both numbers the same way.', say=f'{f(a)} → {f(c)} is {"+" if c > a else MINUS}{abs(c - a)}. Do the opposite to {f(b)}.',
                  stuck='Draw two bars of the same length.', steps=[S(f'{f(a)} → {f(c)}: {"+" if c > a else MINUS}{abs(c - a)}.', ''), S(f'{f(b)} {MINUS if c > a else "+"} {abs(c - a)} = {f(m)}.', f(m))])
    if v < .75:
        x = rng.choice([1000, 2000, 3000, 5000, 600, 800])
        y = rng.randint(111, min(x - 100, 999))
        while y % 10 == 0: y += 1
        return mk('g4missing', grade, level, ns(f'{f(x)} {MINUS} {f(y)} = {f(x - 1)} {MINUS} ?'), dg(y - 1), '', dict(g4='subeq', x=x, y=y, x2=x - 1),
                  read=f'{f(x)} minus {f(y)} equals {f(x - 1)} minus what?',
                  mistakes=f'{f(y + 1)}: changed the number the wrong way.', say='Take 1 from both numbers: the difference stays the same.',
                  stuck='Two cube towers: take 1 cube off each. The difference does not change.',
                  steps=[S(f'{f(x)} → {f(x - 1)}: {MINUS}1.', ''), S(f'Take 1 from {f(y)} too.', f(y - 1))])
    x = rng.randint(2101, 8999); y = rng.choice([99, 199, 299, 999])
    true = rng.random() < .5
    lhs = f'{f(x)} {MINUS} {f(y)}'
    rhs = f'{f(x + 1)} {MINUS} {f(y + 1)}' if true else f'{f(x - 1)} {MINUS} {f(y + 1)}'
    opts = ['True', 'False']; ri = 0 if true else 1
    return mk('g4missing', grade, level, ns(f'{lhs} = {rhs}') + '. True or false?', circle_text(opts, ri), '',
              dict(g4='eqtf', l=[x, y], r=[x + 1 if true else x - 1, y + 1], opts=opts),
              read=f'{spoken(lhs)} equals {spoken(rhs)}. True or false?',
              mistakes='Thought any change keeps the difference: both numbers must change the same way.', say='The difference stays the same when both numbers go up or down by the same amount.',
              stuck='Put both on a number line: is the gap the same?', steps=[S('Compare each number.', ''), S('True.' if true else 'One number went down and one went up: false.', opts[ri])])


def g_negdiff(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        p, n = rng.randint(1, 5), rng.randint(1, 5)
        pic = P.int_line(-6, 6, 1, dots_at=[-n, p], w=440)
        return mk('g4negdiff', grade, level, f'Find the difference between {p} and {MINUS}{n}.', dg(p + n), pic, dict(g4='dots'),
                  read=f'Find the difference between {p} and negative {n}. Count the jumps.',
                  mistakes=f'{abs(p - n)}: took away the numbers.', say='Count the jumps from one dot to the other.',
                  stuck=f'Jump from {MINUS}{n} to 0, then from 0 to {p}.', ell='Say "negative" for numbers below 0.',
                  steps=[S(f'{MINUS}{n} to 0.', n), S(f'0 to {p}.', p), S(f'{n} + {p} = {p + n}.', p + n)])
    if v < .4:
        p, n = rng.randint(2, 20), rng.randint(2, 15)
        return mk('g4negdiff', grade, level, f'Find the difference between {p} and {MINUS}{n}.', dg(p + n), '', dict(g4='diff', a=p, b=-n),
                  read=f'Find the difference between {p} and negative {n}.', mistakes=f'{abs(p - n)}: took away the numbers.',
                  say=f'Jump to 0: {n}. Then 0 to {p}: {p}. Add the jumps.', stuck='Draw a number line through 0.', ell='Say "negative" for numbers below 0.',
                  steps=[S(f'{MINUS}{n} to 0.', n), S(f'0 to {p}.', p), S(f'{n} + {p} = {p + n}.', p + n)])
    if v < .7:
        n, p = rng.randint(2, 9), rng.randint(3, 15)
        return mk('g4negdiff', grade, level, f'At night it is {MINUS}{n} °C. In the day it is {p} °C. What is the difference?', dg(p + n, '°C'), '', dict(g4='diff', a=p, b=-n),
                  read=f'At night it is negative {n} degrees. In the day it is {p} degrees. What is the difference?',
                  mistakes=f'{abs(p - n)}: took away {n} from {p}.', say='Count from the night temperature up to 0, then up to the day temperature.',
                  stuck='Use a thermometer drawing: count the steps.', ell='Say "negative" and "degrees".',
                  steps=[S(f'{MINUS}{n} to 0.', n), S(f'0 to {p}.', p), S(f'{n} + {p} = {p + n}.', f'{p + n} °C')])
    n, p = rng.randint(11, 45), rng.randint(20, 75)
    return mk('g4negdiff', grade, level, f'Find the difference between {MINUS}{n} and {p}.', dg(p + n), '', dict(g4='diff', a=-n, b=p),
              read=f'Find the difference between negative {n} and {p}.', mistakes=f'{abs(p - n)}: took away the numbers.',
              say=f'{n} to get to 0, then {p} more.', stuck='Draw a number line with 0 in the middle.', ell='Say "negative" for numbers below 0.',
              steps=[S(f'{MINUS}{n} to 0.', n), S(f'0 to {p}.', p), S(f'{n} + {p} = {p + n}.', p + n)])


# ================================================================ inverse, mental, multi-step, rounding
def g_inverse(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        c = rng.randint(12, 40) * 100; a = rng.randint(5, c // 100 - 4) * 100
        pic = P.bar(f(c), [(a, f(a)), (c - a, '?')])
        return mk('g4inverse', grade, level, ns(f'{f(a)} + ? = {f(c)}'), dg(c - a), pic, dict(g4='bar'),
                  read=f'{f(a)} plus what equals {f(c)}?', mistakes=f'{f(a + c)}: added.', say=f'The whole take away the part: {f(c)} {MINUS} {f(a)}.',
                  stuck='Cover the part you know on the bar. What is left?', steps=[S('Whole take away the part.', f'{f(c)} {MINUS} {f(a)}'), S(f'= {f(c - a)}.', f(c - a))])
    common = dict(say='Addition and subtraction undo each other.', stuck='Draw a bar model: the whole on top, the two parts under it.',
                  ell='Say "inverse: the opposite".')
    if v < .4:
        b = rng.randint(1100, 4999); x = rng.randint(1100, 4999)
        nm = rng.choice(NAMES)
        return mk('g4inverse', grade, level, f'{nm} adds {f(b)} to a number. The answer is {f(x + b)}. What was the number?', dg(x), '', dict(g4='undo', c=x + b, b=b),
                  mistakes=f'{f(x + 2 * b)}: added again.', steps=[S('Undo the addition: subtract.', f'{f(x + b)} {MINUS} {f(b)}'), S(f'= {f(x)}.', f(x))], **common)
    if v < .7:
        a = rng.randint(3100, 9899); b = rng.randint(1100, a - 900); d = a - b
        right = ns(f'{f(d)} + {f(b)}')
        opts, ri = place(rng, right, [ns(f'{f(a)} + {f(b)}'), ns(f'{f(a)} + {f(d)}')])
        return mk('g4inverse', grade, level, ns(f'{f(a)} {MINUS} {f(b)} = {f(d)}.') + ' Circle the addition that checks it.', circle_text(opts, ri), '',
                  dict(g4='check', a=a, b=b, d=d, opts=opts),
                  read=f'{f(a)} minus {f(b)} equals {f(d)}. Circle the addition that checks it.',
                  mistakes='Added the whole: the two parts add to make the whole.', steps=[S('The parts add to make the whole.', f'{f(d)} + {f(b)} = {f(a)}'), S(f'Circle {right}.', right)], **common)
    x = rng.randint(1011, 4999); y = rng.randint(1011, 4999)
    return mk('g4inverse', grade, level, ns(f'{f(x)} + {f(y)} = {f(x + y)}.') + ' ' + ns(f'So {f(x + y)} {MINUS} {f(y)} ='), dg(x), '', dict(g4='undo', c=x + y, b=y),
              read=f'{f(x)} plus {f(y)} equals {f(x + y)}. So {f(x + y)} minus {f(y)} equals what?',
              mistakes=f'{f(y)}: wrote the part we took away.', steps=[S('Take one part from the whole: the other part is left.', f(x))], **common)


def g_mental(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        a = rng.randint(120, 780)
        while a % 10 == 0: a += 1
        add = rng.random() < .6
        jumps = [(100, '+100'), (-1, f'{MINUS}1')] if add else [(-100, f'{MINUS}100'), (1, '+1')]
        pic = P.jump_line(a, jumps)
        r = a + 99 if add else a - 99
        return mk('g4mental', grade, level, (f'{a} + 99. Add 100, then take away 1.' if add else f'{a} {MINUS} 99. Take away 100, then add 1.'), dg(r), pic,
                  dict(g4='jumps'), read=(f'{a} plus 99. Add 100, then take away 1.' if add else f'{a} minus 99. Take away 100, then add 1.'),
                  mistakes=(f'{a + 101}: added 1 back, not took it away.' if add else f'{a - 101}: took 1 more away, not added it back.'),
                  say='99 is 1 less than 100.', stuck='Follow the jumps on the line.',
                  steps=[S('First jump.', f'{a} {"+" if add else MINUS} 100 = {a + 100 if add else a - 100}'), S('Second jump.', f'= {r}')])
    if v < .4:
        m = rng.choice([99, 999, 1999])
        add = rng.random() < .45
        a = rng.randint(m + 1200, 8999) if not add else rng.randint(1201, 8999 - m)
        while a % 10 == 0: a += 1
        r = a + m if add else a - m
        R = m + 1
        return mk('g4mental', grade, level, f'{f(a)} {sgn("+" if add else "-")} {f(m)} =', dg(r), '', dict(g4='add' if add else 'sub', a=a, b=m),
                  mistakes=(f'{f(r + 2)}: added {f(R)} and then added 1 more.' if add else f'{f(r - 2)}: took away {f(R)} and then took 1 more.'),
                  say=f'{f(m)} is 1 less than {f(R)}. Round and adjust.', stuck=f'Number line: jump {f(R)}, then 1 back.',
                  steps=[S(f'{"Add" if add else "Take away"} {f(R)}.', f'{f(a)} {"+" if add else MINUS} {f(R)} = {f(a + R if add else a - R)}'),
                         S(f'{"Take away" if add else "Add"} 1.', f(r))])
    if v < .7:
        a = rng.randint(1210, 8890)
        while a % 10 == 0: a += 1
        r = a + 99
        opts, ri = place(rng, f(r), [f(r + 2), f(a - 1)])
        return mk('g4mental', grade, level, f'Find {f(a)} + 99.', choice(opts, ri), '', dict(g4='addchoice', a=a, b=99, opts=opts),
                  mistakes=f'{f(r + 2)}: added 100 and 1. {f(a - 1)}: took away 1 and forgot the 100.',
                  say='Add 100, then take away 1.', stuck='Number line: jump 100, then 1 back.', steps=[S('Add 100.', f(a + 100)), S('Take away 1.', f(r))])
    x, y = rng.randint(1, 8), rng.randint(1, 9)
    while x + y > 10: y = rng.randint(1, 10 - x)
    p = rng.choice([100, 1000, 10000])
    add = rng.random() < .6 or x == y
    if add:
        return mk('g4mental', grade, level, f'{x} + {y} = {x + y}. So {f(x * p)} + {f(y * p)} =', dg((x + y) * p), '', dict(g4='add', a=x * p, b=y * p),
                  read=f'{x} plus {y} equals {x + y}. So {f(x * p)} plus {f(y * p)} equals what?',
                  mistakes=f'{x + y}: forgot the place value.', say=f'{x} {f(p)}s + {y} {f(p)}s = {x + y} {f(p)}s.',
                  stuck='Use place value counters worth ' + f(p) + '.', steps=[S(f'{x} + {y} = {x + y}.', ''), S(f'{x + y} × {f(p)} = {f((x + y) * p)}.', f((x + y) * p))])
    a_, b_ = max(x, y), min(x, y)
    return mk('g4mental', grade, level, f'{a_} {MINUS} {b_} = {a_ - b_}. So {f(a_ * p)} {MINUS} {f(b_ * p)} =', dg((a_ - b_) * p), '', dict(g4='sub', a=a_ * p, b=b_ * p),
              read=f'{a_} minus {b_} equals {a_ - b_}. So {f(a_ * p)} minus {f(b_ * p)} equals what?',
              mistakes=f'{a_ - b_}: forgot the place value.', say=f'{a_} {f(p)}s {MINUS} {b_} {f(p)}s = {a_ - b_} {f(p)}s.',
              stuck='Use place value counters worth ' + f(p) + '.', steps=[S(f'{a_} {MINUS} {b_} = {a_ - b_}.', ''), S(f'{a_ - b_} × {f(p)} = {f((a_ - b_) * p)}.', f((a_ - b_) * p))])


def g_multistep(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    nm = rng.choice(NAMES)
    if sup:
        a, b = rng.randint(11, 25), rng.randint(11, 25)
        T = a + b + rng.randint(8, 30)
        pic = P.bar(str(T), [(a, str(a)), (b, str(b)), (T - a - b, '?')])
        return mk('g4multistep', grade, level, f'A book has {T} pages. {nm} reads {a} pages, then {b} pages. How many pages are left?', dg(T - a - b), pic, dict(g4='bar'),
                  mistakes=f'{T - a}: did only 1 step.', say='Add the pages read. Then take them from the whole book.',
                  stuck='Point to each part of the bar.', steps=[S('Pages read.', f'{a} + {b} = {a + b}'), S('Pages left.', f'{T} {MINUS} {a + b} = {T - a - b}')])
    common = dict(say='Find the hidden step first. Draw a bar model.', stuck='Draw a bar model and label each part.')
    if v < .35:
        T = rng.randint(150, 400); a, b = rng.randint(31, 99), rng.randint(31, 99)
        while T - a - b < 10: T += 50
        return mk('g4multistep', grade, level, f'A book has {T} pages. {nm} reads {a} pages on Monday and {b} pages on Tuesday. How many pages are left?',
                  dg(T - a - b), '', dict(g4='left', T=T, parts=[a, b]),
                  mistakes=f'{T - a}: did only 1 step. {T + a + b}: added everything.', steps=[S('Pages read.', f'{a} + {b} = {a + b}'), S('Pages left.', f'{T} {MINUS} {a + b} = {T - a - b}')], **common)
    if v < .7:
        T = rng.randint(20, 90) * 100; x = rng.randint(3, T // 200 - 1) * 100
        y = T - x
        return mk('g4multistep', grade, level, f'Two numbers add to {f(T)}. One number is {f(x)}. What is the difference between the two numbers?', dg(y - x), '',
                  dict(g4='twodiff', T=T, x=x), mistakes=f'{f(y)}: found the other number but not the difference.',
                  steps=[S('The other number.', f'{f(T)} {MINUS} {f(x)} = {f(y)}'), S('The difference.', f'{f(y)} {MINUS} {f(x)} = {f(y - x)}')], **common)
    a, b = rng.randint(25, 80), rng.randint(5, 20)
    return mk('g4multistep', grade, level, f'{nm} runs {a} laps on Monday. On Tuesday, {nm} runs {b} more laps than on Monday. How many laps altogether?', dg(2 * a + b), '',
              dict(g4='more', a=a, b=b), mistakes=f'{a + b}: found only Tuesday.',
              steps=[S('Tuesday.', f'{a} + {b} = {a + b}'), S('Altogether.', f'{a} + {a + b} = {2 * a + b}')], **common)


def rnd(v, u=1000): return (v + u // 2) // u * u


def near(rng, lo, hi, u=1000):
    while True:
        x = rng.randint(lo, hi)
        if abs(x % u - u // 2) > 60 and x % 10: return x


def g_roundchk(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    if sup:
        a, b = near(rng, 1100, 4900), near(rng, 1100, 3900)
        pic = P.round_lines([a, b])
        return mk('g4roundchk', grade, level, f'Estimate {f(a)} + {f(b)}. Round to the nearest 1,000.', dg(rnd(a) + rnd(b)), pic, dict(g4='roundpic'),
                  read=f'Estimate {f(a)} plus {f(b)}. Round each number to the nearest 1,000, then add.',
                  mistakes=f'{f(a + b)}: worked out the exact answer.', say='Which thousand is each number closer to?',
                  stuck='Look at the arrow on each line.', steps=[S(f'{f(a)} → {f(rnd(a))}.', ''), S(f'{f(b)} → {f(rnd(b))}.', ''), S('Add.', f(rnd(a) + rnd(b)))])
    a, b = near(rng, 2100, 8900), near(rng, 1100, 5900)
    op = '+' if rng.random() < .65 or b > a else '-'
    if op == '+':
        while a + b > 9999 or rnd(a) + rnd(b) > 9000: a, b = near(rng, 2100, 6900), near(rng, 1100, 3900)
    ex = a + b if op == '+' else a - b
    est = rnd(a) + rnd(b) if op == '+' else rnd(a) - rnd(b)
    if v < .45:
        return mk('g4roundchk', grade, level, f'Estimate {f(a)} {sgn(op)} {f(b)}. Round to the nearest 1,000.', dg(est), '', dict(g4='est', a=a, b=b, op=op),
                  mistakes=f'{f(ex)}: worked out the exact answer.', say='Round each number first, then work it out.',
                  stuck='Draw a number line from one thousand to the next.', steps=[S(f'{f(a)} → {f(rnd(a))}.', ''), S(f'{f(b)} → {f(rnd(b))}.', ''), S(f'{f(rnd(a))} {sgn(op)} {f(rnd(b))} = {f(est)}.', f(est))])
    ok = rng.random() < .5
    shown = ex if ok else (abs(a - b) if op == '+' else a + b) if rng.random() < .5 else ex + rng.choice([-1, 1]) * rng.choice([2000, 3000])
    if not ok and abs(shown - est) < 2000: shown = ex + 3000
    nm = rng.choice(NAMES)
    opts = ['Yes', 'No']; ri = 0 if ok else 1
    return mk('g4roundchk', grade, level, f'{nm} says {f(a)} {sgn(op)} {f(b)} = {f(shown)}. Round to check. Is it reasonable?', circle_text(opts, ri), '',
              dict(g4='reason', a=a, b=b, op=op, shown=shown, opts=opts),
              read=f'{nm} says {spoken(f"{f(a)} {sgn(op)} {f(b)}")} equals {f(shown)}. Round to check. Is it reasonable?',
              mistakes='Did not estimate before deciding.', say='Estimate. Is the answer close to the estimate?',
              stuck='Round each number to the nearest 1,000 and work it out.',
              steps=[S('Estimate.', f'{f(rnd(a))} {sgn(op)} {f(rnd(b))} = {f(est)}'), S(f'{f(shown)} is {"close to" if ok else "far from"} {f(est)}.', opts[ri])])


GEN = {'g4add5': g_add5, 'g4sub5': g_sub5, 'g4cmp': g_cmp, 'g4missing': g_missing, 'g4negdiff': g_negdiff, 'g4inverse': g_inverse,
       'g4mental': g_mental, 'g4multistep': g_multistep, 'g4roundchk': g_roundchk}


# ================================================================ solve
def _int(s): return int(str(s).replace(',', '').replace(MINUS, '-'))


def _one(xs): return xs[0] if len(xs) == 1 else -1


def _ev(s):
    m = re.fullmatch(r'\s*([\d,]+)\s*([+−])\s*([\d,]+)\s*', s.replace(NBSP, ' '))
    x, op, y = _int(m.group(1)), m.group(2), _int(m.group(3))
    return x + y if op == '+' else x - y


def solve(it):
    c = it['calc']; k = c['g4']
    pic = it.get('picture') or ''
    opts = c.get('opts')
    if k == 'add': return val(c['a'] + c['b'])
    if k == 'sub': return val(c['a'] - c['b'])
    if k == 'col':
        nums, rows, op = P.read_column(pic)
        return val(nums[0] + nums[1] if op == '+' else nums[0] - nums[1])
    if k == 'gt': return _one([i for i, o in enumerate(opts) if _ev(o) > c['limit']])
    if k == 'cmpbig':
        vs = [_ev(o) for o in opts]
        return vs.index(max(vs)) if vs.count(max(vs)) == 1 else -1
    if k == 'cmpeq': return _one([i for i, o in enumerate(opts) if _ev(o) == c['a'] + c['b']])
    if k == 'bars2':
        top = [int(v) for r, v in re.findall(r'data-r="(\d)" data-p="([^"]+)"', pic) if r == '0']
        bot = [int(v) for r, v in re.findall(r'data-r="(\d)" data-p="([^"]+)"', pic) if r == '1' and v != '?']
        return val(sum(top) - sum(bot))
    if k == 'addeq': return val(c['a'] + c['b'] - c['c'])
    if k == 'subeq': return val(c['x2'] - (c['x'] - c['y']))
    if k == 'eqtf': return opts.index('True' if c['l'][0] - c['l'][1] == c['r'][0] - c['r'][1] else 'False')
    if k == 'dots':
        d = [int(x) for x in re.findall(r'data-dot="(-?\d+)"', pic)]
        return val(max(d) - min(d))
    if k == 'diff': return val(abs(c['a'] - c['b']))
    if k == 'bar':
        whole = _int(re.search(r'data-whole="([^"]+)"', pic).group(1))
        parts = [_int(x) for x in re.findall(r'data-part="([^"]+)"', pic) if x != '?']
        return val(whole - sum(parts))
    if k == 'undo': return val(c['c'] - c['b'])
    if k == 'check': return _one([i for i, o in enumerate(opts) if _ev(o) == c['a'] and sorted(map(_int, re.findall(r'[\d,]+', o))) == sorted([c['b'], c['d']])])
    if k == 'jumps':
        start = int(re.search(r'data-m="(\d+)"', pic).group(1))
        return val(start + sum(int(x) for x in re.findall(r'data-j="(-?\d+)"', pic)))
    if k == 'addchoice': return _one([i for i, o in enumerate(opts) if _int(o) == c['a'] + c['b']])
    if k == 'left': return val(c['T'] - sum(c['parts']))
    if k == 'twodiff':
        y = c['T'] - c['x']; return val(abs(y - c['x']))
    if k == 'more': return val(c['a'] + c['a'] + c['b'])
    if k == 'roundpic':
        vs = [int(x) for x in re.findall(r'data-val="(\d+)"', pic)]
        return val(sum(rnd(x) for x in vs))
    if k == 'est': return val(rnd(c['a']) + rnd(c['b']) if c['op'] == '+' else rnd(c['a']) - rnd(c['b']))
    if k == 'reason':
        est = rnd(c['a']) + rnd(c['b']) if c['op'] == '+' else rnd(c['a']) - rnd(c['b'])
        return opts.index('Yes' if abs(c['shown'] - est) < 1000 else 'No')
    raise KeyError(k)
