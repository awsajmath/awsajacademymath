"""Addition and Subtraction bank, Grade 1 lessons (warmups-all, Phase 2). addsub.py calls make and solve here for its
G1 skills; the contract is in bank/__init__.py. Long-term review of Grade 1 content stays in addsub.review (bonds to
20 and tens to 100; facts within 20 and 2-digit), so the G2 and G3 papers that review it do not change.

Each G1 lesson has its own skill, following the lesson's own method and numbers (lessons/_kit/defs/g1_*.py): facts
within 20 by making 10 (CCSS 1.OA.6), bonds to 10 and tens bonds to 100, fact families and related facts (1.OA.4),
missing numbers and comparing number sentences (1.OA.7, 1.OA.8), 10 more and 10 less (1.NBT.5), adding and subtracting
1s and 10s and two 2-digit numbers within 100 with and without an exchange (1.NBT.4, 1.NBT.6, as the lessons go on to
do), and one-step word problems within 20 with a bar model (1.OA.1).

Core uses the lesson's numbers and a picture only where the lesson's question has one. Support uses smaller numbers,
fewer words and a picture that shows the numbers: ten frames (red counters, then yellow; taken ones crossed out), base
10 (new pieces blue, taken pieces crossed out), a number line with labeled jumps, a hundred grid, a bar model.
Numbers, words and drawings are our own (addsub_pics.py).
"""
import re

from .. import items as I
from . import addsub as A
from . import addsub_pics as P

S, mk, dig, sgn, MINUS, NBSP = A.S, A.mk, A.dig, A.sgn, A.MINUS, A.NBSP

SKILLS = {
    'g1tenmore': '10 more or 10 less than a 2-digit number',
    'g1addx': 'add across a 10 (8 + 5, 28 + 7)',
    'g1as10': 'add or subtract 10s (42 + 20, 87 − 30)',
    'g1as1': 'add or subtract 1s, no new ten (23 + 4, 47 − 3)',
    'g1make10': 'add by making 10 (8 + 5 = 10 + 3)',
    'g1add3': 'add three 1-digit numbers (bond to 10 first)',
    'g1next10': 'add to the next 10 (43 + ? = 50)',
    'g1add2nox': 'add two 2-digit numbers, not across a 10 (34 + 25)',
    'g1add2x': 'add two 2-digit numbers, across a 10 (45 + 37)',
    'g1bonds10': 'bonds to 10 (6 + ? = 10)',
    'g1bonds100': 'bonds to 100 in tens (30 + ? = 100)',
    'g1compare': 'compare number sentences with <, > or =',
    'g1factfam': 'fact families: addition and subtraction bonds within 20',
    'g1missing': 'missing number problems (10 + 6 = 12 + ?)',
    'g1mixed': 'mixed addition and subtraction within 100',
    'g1related': 'related facts (3 + 5 = 8, so 30 + 50 = 80)',
    'g1sub1x': 'subtract a 1-digit number from a 2-digit number across a 10 (43 − 7)',
    'g1subx10': 'subtract across 10 (14 − 6)',
    'g1subfrom10': 'subtract from a 10 (80 − 4)',
    'g1sub2x': 'subtract two 2-digit numbers, across a 10 (62 − 37)',
    'g1sub2nox': 'subtract two 2-digit numbers, not across a 10 (57 − 25)',
    'g1word': 'a one-step word problem within 20 with a bar model',
}

TITLES = {
    '10 more, 10 less': 'g1tenmore', 'Add across a 10': 'g1addx', 'Add and subtract 10s': 'g1as10',
    'Add and subtract 1s': 'g1as1', 'Add by making 10': 'g1make10', 'Add three 1-digit numbers': 'g1add3',
    'Add to the next 10': 'g1next10', 'Add two 2-digit numbers (across a 10)': 'g1add2x',
    'Add two 2-digit numbers (not across a 10)': 'g1add2nox', 'Bonds to 10': 'g1bonds10',
    'Bonds to 100 (tens)': 'g1bonds100', 'Compare number sentences': 'g1compare',
    'Fact families - addition and subtraction bonds within 20': 'g1factfam', 'Missing number problems': 'g1missing',
    'Mixed addition and subtraction': 'g1mixed', 'Related facts': 'g1related',
    'Solve one-step word problems within 20 using bar models': 'g1word',
    'Subtract a 1-digit number from a 2-digit number (across a 10)': 'g1sub1x', 'Subtract across 10': 'g1subx10',
    'Subtract from a 10': 'g1subfrom10', 'Subtract two 2-digit numbers (across a 10)': 'g1sub2x',
    'Subtract two 2-digit numbers (not across a 10)': 'g1sub2nox',
}

SOLVES = set(SKILLS)
NAMES = A.GIRLS + A.BOYS
THINGS = ['stickers', 'pencils', 'marbles', 'dates', 'shells', 'cubes']


def ns(t): return t.replace(' ', NBSP)


def ex(x, op=None, y=None):
    """one side of a number sentence for calc: [x] or [x, op, y]; None is the unknown."""
    return [x] if op is None else [x, op, y]


def txt(side):
    return ' '.join('?' if v is None else (sgn(v) if v in ('+', '-') else str(v)) for v in side)


def eq_mk(skill, grade, level, L, R, pic='', calc_extra=None, **kw):
    """a number sentence L = R with one unknown (?), e.g. [10, '+', 6] = [12, '+', None]."""
    prompt = kw.pop('prompt', None) or ns(f'{txt(L)} = {txt(R)}')
    calc = dict(form='eq', L=L, R=R)
    calc.update(calc_extra or {})
    ans = _eq(L, R)
    read = kw.pop('read', None) or A.spoken(prompt.replace(NBSP, ' ')).replace('?', 'what')
    return mk(skill, grade, level, prompt, dig(ans), pic, calc, read=read, **kw)


def common(**kw):
    base = dict(ell='Point and say the numbers with the student: "and", "take away", "equals".',
                tier2='Counters, ten frames or base 10 on the table. Build it, then count.')
    base.update(kw)
    return base


# ---------------------------------------------------------------- the lesson skills
def tenmore(skill, grade, level, rng):
    s = level == 'Support'
    more = rng.random() < .5
    a = rng.randint(21 if not more else 11, 59 if s else (89 if more else 99))
    if a % 10 == 0: a += 3
    r = a + 10 if more else a - 10
    calc = dict(a=a, b=10, op='+' if more else '-')
    pic = ''
    if s:
        pic = P.blocks(a, add=10) if more else P.blocks(a, take=10); calc['pic'] = 'total'
    word = 'more' if more else 'less'
    return mk(skill, grade, level, f'10 {word} than {a} is', dig(r), pic, calc, read=f'What is 10 {word} than {a}?',
              mistakes=f'{a + 1 if more else a - 1}: changed the ones, not the tens.',
              say=f'10 {word}: only the tens digit changes. The ones stay the same.',
              stuck=f'Make {a} with base 10. {"Add" if more else "Take away"} 1 ten.',
              steps=[S('Only the tens change.', f'{a // 10} tens {sgn(calc["op"])} 1 ten = {r // 10} tens'),
                     S(f'The ones stay {a % 10}.', str(a % 10)), S(f'10 {word} than {a} is {r}.', str(r))],
              **common(ell=f'Say "10 {word}" with the student and move 1 ten.'))


def addx(skill, grade, level, rng):
    """add across a 10: 1-digit facts on Support, 2-digit + 1-digit on Core."""
    s = level == 'Support'
    while True:
        a, b = rng.randint(5, 9), rng.randint(3, 9)
        if a + b > 10: break
    if not s and rng.random() < .65:
        a = rng.randint(1, 8) * 10 + a
    r = a + b
    pic = P.frames(a, b, cell=34) if s else ''
    calc = dict(a=a, b=b, op='+')
    if pic: calc['pic'] = 'total'
    o = a % 10
    need = 10 - o
    return mk(skill, grade, level, f'{a} + {b} =', dig(r), pic, calc,
              mistakes=f'{r - 10}: forgot the new ten; {r - 1} or {r + 1}: counted on one too many or too few.',
              say=f'Make the ten first: {o} needs {need}.', stuck='Ten frames: fill the first frame, then put the rest in the next.',
              steps=[S(f'Split {b} into {need} and {b - need}.', f'{b} = {need} + {b - need}'),
                     S('Make the next ten.', f'{a} + {need} = {a + need}'), S('Add the rest.', f'{a + need} + {b - need} = {r}'),
                     S(f'{a} + {b} = {r}.', str(r))], **common(ell='Say "make 10" and point to the full frame.'))


def as_place(skill, grade, level, rng):
    """add or subtract 10s (g1as10) or 1s (g1as1): only one digit changes."""
    s = level == 'Support'
    p = 10 if skill == 'g1as10' else 1
    op = '+' if rng.random() < .55 else '-'
    for _ in range(500):
        a = rng.randint(21, 59 if s else 89)
        if a % 10 == 0: continue
        x = a // p % 10
        k = rng.randint(1, 3 if s else (5 if p == 10 else 6))
        if (op == '+' and x + k <= 9) or (op == '-' and x - k >= (1 if p == 10 else 0)): break
    d = k * p
    r = a + d if op == '+' else a - d
    calc = dict(a=a, b=d, op=op)
    pic = ''
    if s:
        pic = P.blocks(a, add=d) if op == '+' else P.blocks(a, take=d); calc['pic'] = 'total'
    fact = not s and p == 1 and rng.random() < .3
    nm = 'tens' if p == 10 else 'ones'
    if fact:
        o = a % 10
        prompt = f'Use {ns(f"{o} {sgn(op)} {k} = {o + k if op == chr(43) else o - k}")}. {ns(f"{a} {sgn(op)} {k} =")}'
        read = f'Use {o} {"plus" if op == "+" else "minus"} {k}. {a} {"plus" if op == "+" else "minus"} {k} equals what?'
    else:
        prompt, read = f'{a} {sgn(op)} {d} =', None
    wrong = a + k * (10 if p == 1 else 1) if op == '+' else a - k * (10 if p == 1 else 1)
    return mk(skill, grade, level, prompt, dig(r), pic, calc, read=read,
              mistakes=f'{wrong}: changed the {"tens" if p == 1 else "ones"} digit, not the {nm}.',
              say=f'Which digit changes? Only the {nm}.', stuck=f'Make {a} with base 10. {"Add" if op == "+" else "Take away"} {k} {nm if k > 1 else nm[:-1]}.',
              steps=[S(f'Only the {nm} change.', f'{a // p % 10} {sgn(op)} {k} = {r // p % 10}'),
                     S('The other digit stays the same.', ''), S(f'{a} {sgn(op)} {d} = {r}.', str(r))],
              **common(ell=f'Point to the {nm} digit: "This digit changes."'))


def make10(skill, grade, level, rng):
    s = level == 'Support'
    while True:
        a, b = rng.randint(6, 9), rng.randint(2, 9)
        if 10 < a + b <= 18: break
    r = a + b
    need = 10 - a
    if not s and rng.random() < .35:                       # 8 + 5 = 10 + ?
        return eq_mk(skill, grade, level, [a, '+', b], [10, '+', None], '',
                     mistakes=f'{r}: wrote the total, not the part after 10; {b}: copied a number.',
                     say=f'{a} needs {need} to make 10. What is left of {b}?', stuck='Ten frames: fill the first frame. How many in the second?',
                     steps=[S(f'{a} and {need} make 10.', f'{a} + {need} = 10'), S(f'{b} take away {need} is {b - need}.', f'{b} {MINUS} {need} = {b - need}'),
                            S(f'{a} + {b} = 10 + {b - need}.', str(b - need))], **common())
    pic = P.frames(a, b, cell=34) if s else ''
    calc = dict(a=a, b=b, op='+')
    if pic: calc['pic'] = 'total'
    return mk(skill, grade, level, f'{a} + {b} =' if s else f'{a} + {b} = ? Make 10 first.', dig(r), pic, calc,
              read=f'{a} plus {b}. Make 10 first.' if not s else None,
              mistakes=f'{r - 1} or {r + 1}: counted on one too many or too few.',
              say=f'{a} needs {need} to make 10. Then add the rest.', stuck='Ten frames: fill the first frame, then count the rest.',
              steps=[S(f'Split {b} into {need} and {b - need}.', f'{b} = {need} + {b - need}'), S('Make 10.', f'{a} + {need} = 10'),
                     S('Add the rest.', f'10 + {b - need} = {r}'), S(f'{a} + {b} = {r}.', str(r))], **common(ell='Say "make 10" and point to the full frame.'))


def add3(skill, grade, level, rng):
    s = level == 'Support'
    x = rng.randint(1, 9)
    nums = [x, 10 - x, rng.randint(1, 5 if s else 9)]
    rng.shuffle(nums)
    r = sum(nums)
    pic = P.cube_groups(nums) if s else ''
    calc = dict(nums=nums)
    if pic: calc['pic'] = 'total'
    i, j = next((i, j) for i in range(3) for j in range(i + 1, 3) if nums[i] + nums[j] == 10)
    k = 3 - i - j
    return mk(skill, grade, level, ' + '.join(map(str, nums)) + ' =', dig(r), pic, calc,
              mistakes=f'{r - 1} or {r + 1}: a counting slip; {nums[0] + nums[1]}: added only 2 numbers.',
              say='Look for 2 numbers that make 10. Add them first.', stuck='Cubes in 3 colors: join the 2 that make 10 first.',
              steps=[S('Find a bond to 10.', f'{nums[i]} + {nums[j]} = 10'), S('Add the third number.', f'10 + {nums[k]} = {r}'),
                     S(f'The total is {r}.', str(r))], **common())


def next10(skill, grade, level, rng):
    s = level == 'Support'
    a = rng.randint(11, 49 if s else 98)
    if a % 10 == 0: a += rng.randint(1, 9)
    t = (a // 10 + 1) * 10
    pic = P.frames(a % 10, 0, cell=40) if s else ''
    kw = dict(mistakes=f'{a % 10}: wrote the ones, not how many more; {t}: wrote the next 10.',
              say=f'The ones digit is {a % 10}. {a % 10} + ? = 10.', stuck='A ten frame: how many empty boxes?',
              steps=[S(f'The next 10 after {a} is {t}.', str(t)), S(f'Bond to 10: {a % 10} + {10 - a % 10} = 10.', f'{a % 10} + {10 - a % 10} = 10'),
                     S(f'{a} + {t - a} = {t}.', str(t - a))], **common(ell='Say "the next 10" and point to the empty boxes.'))
    return eq_mk(skill, grade, level, [a, '+', None], [t], pic, dict(pic='empty10') if s else None, **kw)


COLUMN = {   # skill: (op, exchange?, Core a range, Support a range)
    'g1add2nox': ('+', False, (11, 79), (11, 45)), 'g1add2x': ('+', True, (11, 79), (11, 49)),
    'g1sub2nox': ('-', False, (25, 99), (25, 59)), 'g1sub2x': ('-', True, (31, 99), (31, 59)),
}


def column(skill, grade, level, rng):
    op, xch, ar, sr = COLUMN[skill]
    s = level == 'Support'
    lo, hi = sr if s else ar
    for _ in range(4000):
        a, b = rng.randint(lo, hi), rng.randint(11, 59 if not s else 35)
        if a % 10 == 0 or b % 10 == 0: continue
        if op == '+':
            if a + b > (69 if s else 99) or ((a % 10 + b % 10 >= 10) != xch): continue
        else:
            if b >= a or a - b < 10 or ((a % 10 < b % 10) != xch): continue
        break
    r = a + b if op == '+' else a - b
    calc = dict(a=a, b=b, op=op)
    pic = ''
    if s:
        if op == '+': pic = P.blocks_sum([a, b], '+', s=12); calc['pic'] = 'total'
        elif not xch: pic = P.blocks(a, take=b, s=13); calc['pic'] = 'total'
        else: pic = P.blocks(a, s=13); calc['pic'] = 'start'
    story = not s and rng.random() < .3
    if story:
        n1, th = rng.choice(NAMES), rng.choice(THINGS)
        prompt = (f'{n1} has {a} {th}. {n1} gets {b} more. How many now?' if op == '+' else
                  f'{n1} has {a} {th}. {n1} gives away {b}. How many are left?')
    else:
        prompt = f'{a} {sgn(op)} {b} ='
    if op == '+':
        mis = (f'{A.no_carry_sum(a, b)}: wrote the ones total (more than 9) and did not exchange.' if xch else
               f'{r + 10}: added 1 ten too many; {r - 1} or {r + 1}: a slip adding the ones.')
        say = 'Ones first. 10 ones or more? Exchange 10 ones for 1 ten.' if xch else 'Add the ones, then the tens.'
    else:
        wrong = A.small_from_big(a, b)
        mis = (f'{wrong}: took the smaller digit from the bigger one instead of exchanging.' if xch and wrong != r else
               f'{a + b}: added instead of subtracting; {r + 10} or {r - 10}: a slip in the tens.')
        say = 'Ones first. Not enough ones? Exchange 1 ten for 10 ones.' if xch else 'Subtract the ones, then the tens.'
    steps = A.col_steps(a, b, op)
    if story: steps.insert(0, S('More or fewer? ' + ('More come: add.' if op == '+' else 'Some go: subtract.'), f'{a} {sgn(op)} {b}'))
    return mk(skill, grade, level, prompt, dig(r), pic, calc, mis, say,
              'Build ' + ('both numbers with base 10 and join them; swap 10 ones for a ten.' if op == '+' else
                          'only the first number with base 10. Take away; swap a ten for 10 ones when you need to.'),
              ell='Point to each column: "ones", "tens". Say "exchange" with the base 10 in your hand.',
              tier2='Base 10 and a tens and ones chart on the table.', steps=steps)


def bonds10(skill, grade, level, rng):
    s = level == 'Support'
    a = rng.randint(1, 9)
    v = rng.random()
    pic = P.frames(a, 0, cell=40) if s else ''
    kw = dict(mistakes=f'{a}: copied the number; {10 - a + 1} or {10 - a - 1}: counted one too many or too few.',
              say=f'{a} and what make 10?', stuck='A ten frame: count the empty boxes.',
              steps=[S(f'Start with {a}.', str(a)), S(f'Count on to 10: {10 - a} more.', f'{a} + {10 - a} = 10'), S(f'The answer is {10 - a}.', str(10 - a))],
              **common(ell='Say "make 10" with the student. Point to the empty boxes.'))
    extra = dict(pic='empty10') if s else None
    if s or v < .45: return eq_mk(skill, grade, level, [a, '+', None], [10], pic, extra, **kw)
    if v < .75: return eq_mk(skill, grade, level, [None, '+', a], [10], '', None, **kw)
    return eq_mk(skill, grade, level, [10, '-', a], [None], '', None, prompt=f'10 {MINUS} {a} =', **kw)


def bonds100(skill, grade, level, rng):
    s = level == 'Support'
    t = rng.randint(1, 9)
    k = t * 10
    if s:
        pic = P.hundred_grid(k)
        return mk(skill, grade, level, f'{k} squares are blue. How many are white?', dig(100 - k), pic, dict(k=k, pic='grid'),
                  mistakes=f'{k}: counted the blue squares; {10 - t}: wrote the rows, not the squares.',
                  say='Count the white rows in 10s.', stuck='Bonds to 10: the blue rows and the white rows make 10 rows.',
                  steps=[S(f'{t} rows are blue.', f'{t} + {10 - t} = 10'), S(f'{10 - t} rows are white: count in 10s.', str(100 - k)),
                         S(f'{100 - k} squares are white.', str(100 - k))], **common(ell='Point: "blue", "white". "How many are white?"'))
    kw = dict(mistakes=f'{10 - t}: wrote the bond to 10, not the tens; {100 - k + 10}: 1 ten too many.',
              say=f'{t} + {10 - t} = 10, so {k} + {100 - k} = 100.', stuck='Bonds to 10 with ten frames; then the same with ten rods.',
              steps=[S('Use a bond to 10.', f'{t} + {10 - t} = 10'), S('Make it tens.', f'{k} + {100 - k} = 100'), S(f'The answer is {100 - k}.', str(100 - k))],
              **common(ell='Hold up rods: "10 tens make 100."'))
    if rng.random() < .6: return eq_mk(skill, grade, level, [k, '+', None], [100], **kw)
    return eq_mk(skill, grade, level, [100, '-', k], [None], prompt=f'100 {MINUS} {k} =', **kw)


def side_val(side):
    if len(side) == 1: return side[0]
    x, op, y = side
    return x + y if op == '+' else x - y


def compare(skill, grade, level, rng):
    s = level == 'Support'
    pic = ''
    if s:
        a, b = rng.randint(2, 7), rng.randint(1, 3)
        L, R = [a, '+', b], [rng.choice([a + b - 1, a + b, a + b + 1, a + b + 2])]
        pic = P.frames(a, b, cell=34)
    else:
        v = rng.random()
        if v < .4:                                      # same start: compare the other number (do not work it out)
            x, y, z = rng.randint(21, 59), rng.randint(2, 19), rng.randint(2, 19)
            if y == z: z += 3
            op = rng.choice(['+', '-'])
            L, R = [x, op, y], [x, op, z]
        elif v < .7:                                    # two sums that may be equal (13 + 4 = 12 + 5)
            x, y = rng.randint(11, 18), rng.randint(2, 9)
            d = rng.choice([-1, 0, 1, 0])
            L, R = [x, '+', y], [x - 1, '+', y + 1 + d]
        else:
            x, y = rng.randint(11, 19), rng.randint(2, 9)
            L, R = [x, '-', y], [x - y + rng.choice([-1, 0, 1])]
    lv, rv = side_val(L), side_val(R)
    sign = '<' if lv < rv else '>' if lv > rv else '='
    lt, rt = txt(L), txt(R)
    return mk(skill, grade, level, 'Write <, > or =.', {'type': 'sign', 'value': sign, 'left': lt, 'right_n': rt}, pic,
              dict(form='cmp', L=L, R=R), read=f'Compare {A.spoken(lt)} and {A.spoken(rt)}. Write less than, greater than, or equal to.',
              mistakes='< and > swapped: the sign opens to the greater side.',
              say='Work out each side, or look at what changes. The open side faces the greater amount.',
              stuck='Make both sides with cubes, then match them up.',
              steps=[S('Work out the left side.', f'{lt} = {lv}'), S('Work out the right side.', f'{rt} = {rv}'),
                     S(f'{lv} {sign} {rv}.', sign)],
              **common(ell='Say "greater than", "less than", "equal to" with the hand signs.'))


def factfam(skill, grade, level, rng):
    s = level == 'Support'
    while True:
        a, b = rng.randint(2, 9), rng.randint(2, 9 if s else 11)
        if a != b and 10 < a + b <= (15 if s else 20): break
    c = a + b
    kw = dict(mistakes=f'{c + b}: added; {b}: took away the wrong part.',
              say=f'{a}, {b} and {c} are a fact family. The parts make the whole.',
              stuck='A part-whole model with cubes: 2 parts and the whole.',
              steps=[S('The fact family.', f'{a} + {b} = {c}, {b} + {a} = {c}, {c} {MINUS} {a} = {b}, {c} {MINUS} {b} = {a}'),
                     S('Whole take away a part.', f'{c} {MINUS} {b} = {a}'), S(f'The answer is {a}.', str(a))],
              **common(ell='Point: "whole", "part". "The parts make the whole."'))
    if s:
        pic = P.bar(c, [(a, '?'), (b, str(b))])
        return eq_mk(skill, grade, level, [c, '-', b], [None], pic, dict(pic='bar'), prompt=f'{c} {MINUS} {b} =', **kw)
    if rng.random() < .5:
        return eq_mk(skill, grade, level, [c, '-', b], [None], prompt=f'{a} + {b} = {c}. So {ns(f"{c} {MINUS} {b} =")}',
                     read=f'{a} plus {b} equals {c}. So {c} minus {b} equals what?', **kw)
    return eq_mk(skill, grade, level, [c, '-', None], [a], **kw)


def missing(skill, grade, level, rng):
    s = level == 'Support'
    if s:
        while True:
            b, c = rng.randint(3, 9), rng.randint(11, 15)
            if c - b >= 2: break
        pic = P.bar(c, [(c - b, '?'), (b, str(b))])
        return eq_mk(skill, grade, level, [None, '+', b], [c], pic, dict(pic='bar'),
                     mistakes=f'{c + b}: added the numbers shown.', say='The whole is on top. Whole take away the part.',
                     stuck='Cubes: make the whole, take away the part you know.',
                     steps=[S('The whole is on top.', str(c)), S('Take away the part.', f'{c} {MINUS} {b} = {c - b}'), S(f'The missing number is {c - b}.', str(c - b))],
                     **common(ell='Point: "whole", "part", "missing".'))
    v = rng.random()
    if v < .5:                                        # 10 + 6 = 12 + ?
        x = rng.randint(4, 9); y = rng.randint(11, 10 + x - 1)
        L, R = [10, '+', x], [y, '+', None]
        if rng.random() < .4: L, R = R, L
    else:                                             # 17 − ? = 10 + 2
        z = rng.randint(1, 6); w = rng.randint(10 + z + 2, 19)
        L, R = [w, '-', None], [10, '+', z]
    sv = side_val(L if None not in L else R)
    return eq_mk(skill, grade, level, L, R,
                 mistakes=f'{sv}: wrote the total of the other side, not the missing number.',
                 say='Both sides are the same amount. Work out the side you know first.',
                 stuck='A balance or cubes: make the side you know. Make the other side match.',
                 steps=[S('Work out the side you know.', f'{txt(L if None not in L else R)} = {sv}'),
                        S('Make the other side the same.', f'{txt(R if None not in L else L)} = {sv}'), S(f'The missing number is {_eq(L, R)}.', str(_eq(L, R)))],
                 **common(ell='Say "the same as" for =. Point to both sides.'))


def mixed(skill, grade, level, rng):
    s = level == 'Support'
    v = rng.random()
    if s:
        sk = rng.choice(['g1add2nox', 'g1sub2nox', 'g1add2x'])
        it = column(sk, grade, level, rng)
        it['skill'] = skill
        return it
    if v < .35:                                       # the difference between two numbers
        a, b = rng.randint(41, 89), rng.randint(15, 39)
        if a - b < 10: a += 10
        return mk(skill, grade, level, f'Find the difference between {a} and {b}.', dig(a - b), '', dict(a=a, b=b, op='-'),
                  mistakes=f'{a + b}: added; {A.small_from_big(a, b)}: took the smaller digit from the bigger one.',
                  say='Difference means subtract: the greater number take away the smaller one.',
                  stuck=f'A number line: count on from {b} to {a}.',
                  steps=[S('Difference: subtract.', f'{a} {MINUS} {b}')] + A.col_steps(a, b, '-')[1:], **common())
    if v < .55:                                       # n2 has b more than n1
        n1, n2 = rng.sample(NAMES, 2)
        a, b = rng.randint(12, 45), rng.randint(11, 39)
        if a + b > 99: b = 99 - a
        return mk(skill, grade, level, f'{n1} scores {a} points. {n2} scores {b} more than {n1}. How many points does {n2} score?',
                  dig(a + b), '', dict(a=a, b=b, op='+'), mistakes=f'{abs(a - b)}: subtracted; "more than" here means add.',
                  say=f'{n2} has the same as {n1} and {b} more: add.', stuck='Draw 2 bars: the second bar is longer.',
                  steps=[S(f'{n2} scores more: add.', f'{a} + {b}')] + A.col_steps(a, b, '+')[1:], **common())
    sk = rng.choice(['g1add2x', 'g1sub2x', 'g1add2nox', 'g1sub2nox'])
    it = column(sk, grade, level, rng)
    it['skill'] = skill
    return it


def related(skill, grade, level, rng):
    s = level == 'Support'
    add = rng.random() < .55
    while True:
        x, y = rng.randint(1, 8), rng.randint(1, 8)
        if x + y <= 9: break
    w = x + y
    if add:
        fact, q, r, a, b, op = f'{x} + {y} = {w}', f'{x * 10} + {y * 10}', w * 10, x * 10, y * 10, '+'
    else:
        fact, q, r, a, b, op = f'{w} {MINUS} {y} = {x}', f'{w * 10} {MINUS} {y * 10}', x * 10, w * 10, y * 10, '-'
    calc = dict(a=a, b=b, op=op)
    pic = ''
    if s:
        pic = P.blocks_sum([a, b], '+', s=11) if add else P.rods(w, take=y, s=12)
        calc['pic'] = 'total'
    return mk(skill, grade, level, f'Use {ns(fact)}. {ns(q + " =")}', dig(r), pic, calc,
              read=f'Use {A.spoken(fact)}. {A.spoken(q + " =")}',
              mistakes=f'{w if add else x}: wrote the fact, not the tens; {r * 10}: one zero too many.',
              say=f'You know {fact}. So {r // 10} tens.', stuck='Ten frames for the fact; then the same with ten rods.',
              steps=[S('Find the fact you know.', fact), S('Use it with tens.', f'{a // 10} tens {sgn(op)} {b // 10} tens = {r // 10} tens'),
                     S(f'{q} = {r}.', str(r))], **common(ell='Hold up 1 rod: "1 ten". Say the tens with the student.'))


def sub1x(skill, grade, level, rng):
    """a 2-digit number take away a 1-digit number, across a 10 (43 − 7): back to the ten, then the rest."""
    s = level == 'Support'
    for _ in range(500):
        a = rng.randint(21, 39 if s else 95)
        o = a % 10
        if 1 <= o <= 7: break
    b = rng.randint(o + 1, 9)
    r, ten = a - b, a - o
    calc = dict(a=a, b=b, op='-')
    pic = ''
    if s or rng.random() < .3:
        pic = P.jump_line([r, ten, a], [(a, ten, f'{MINUS}{o}' if s else ''), (ten, r, f'{MINUS}{b - o}' if s else '')], unknown=r, tick=1)
    return mk(skill, grade, level, f'{a} {MINUS} {b} =', dig(r), pic, calc,
              mistakes=f'{r + 10}: forgot that the tens digit changes too; {a + b}: added.',
              say=f'Take away {o} to get to {ten}. Then take away {b - o} more.', stuck='A number line: jump back to the ten first.',
              steps=[S(f'Split {b} into {o} and {b - o}.', f'{b} = {o} + {b - o}'), S('Back to the ten.', f'{a} {MINUS} {o} = {ten}'),
                     S('Take away the rest.', f'{ten} {MINUS} {b - o} = {r}'), S(f'{a} {MINUS} {b} = {r}.', str(r))],
              **common(ell=f'Say with the student: "I take away {o} to get to {ten}."'))


def subx10(skill, grade, level, rng):
    """teen number take away a 1-digit number, across 10 (14 − 6)."""
    s = level == 'Support'
    a = rng.randint(11, 17 if s else 18)
    b = rng.randint(a - 9, 9) if a - 9 <= 9 else 9
    b = max(b, a % 10 + 1)
    r = a - b
    calc = dict(a=a, b=b, op='-')
    pic = ''
    if s:
        pic = P.frames(a, 0, crossed=b, cell=34); calc['pic'] = 'total'
    o = a - 10
    return mk(skill, grade, level, f'{a} {MINUS} {b} =', dig(r), pic, calc,
              mistakes=f'{a + b}: added; {r + 1} or {r - 1}: counted back one too many or too few.',
              say=f'Get to 10 first: take away {o}. Then take away {b - o} more.', stuck='Two ten frames: take from the second frame first.',
              steps=[S(f'Split {b} into {o} and {b - o}.', f'{b} = {o} + {b - o}'), S('Get to 10.', f'{a} {MINUS} {o} = 10'),
                     S('Take away the rest.', f'10 {MINUS} {b - o} = {r}'), S(f'{a} {MINUS} {b} = {r}.', str(r))],
              **common(ell='Say "get to 10" and point to the full frame.'))


def subfrom10(skill, grade, level, rng):
    """a multiple of 10 take away a 1-digit number (80 − 4), using 10 − 4 = 6."""
    s = level == 'Support'
    t = rng.choice([1, 2]) if s else rng.randint(2, 9)
    b = rng.randint(1, 9)
    a = t * 10
    r = a - b
    calc = dict(a=a, b=b, op='-')
    pic = ''
    if s:
        pic = P.frames(a, 0, crossed=b, cell=34); calc['pic'] = 'total'
    return mk(skill, grade, level, f'{a} {MINUS} {b} =', dig(r), pic, calc,
              mistakes=f'{a + 10 - b}: added 10 − {b} to {a}; {a - 10 + b}: wrote the ones the wrong way round.',
              say=f'10 {MINUS} {b} = {10 - b}. So {a} {MINUS} {b} is {t - 1} tens and {10 - b}.',
              stuck='Ten frames: take from one full frame.',
              steps=[S('Use a bond to 10.', f'10 {MINUS} {b} = {10 - b}'), S(f'One ten is used. {t - 1} tens are left.', f'{a - 10} + {10 - b}'),
                     S(f'{a} {MINUS} {b} = {r}.', str(r))], **common(ell='Say "10 take away" with the student.'))


def word(skill, grade, level, rng):
    """one-step word problems within 20 (join, take away, difference, change unknown, more than)."""
    s = level == 'Support'
    kind = rng.choice(['join', 'left', 'diff', 'change', 'morethan'] if not s else ['join', 'left', 'diff', 'morethan'])
    hi = 15 if s else 20
    for _ in range(500):
        a, b = rng.randint(3, 12), rng.randint(2, 9)
        if kind in ('join', 'change', 'morethan') and not (10 <= a + b <= hi): continue
        if kind in ('left', 'diff') and not (a > b + 1 and a <= hi): continue
        if kind in ('left', 'diff') and a < 9: continue
        break
    n1, n2 = rng.sample(NAMES, 2)
    th = rng.choice(['stickers', 'pens', 'books', 'cars', 'dates', 'shells'])
    if kind == 'join':
        prompt = f'{n1} has {a} red {th}. {n1} has {b} blue {th}. How many {th} in all?' if th in ('pens', 'cars') else \
                 f'{n1} has {a} {th}. {n2} has {b} {th}. How many {th} in all?'
        r, pic = a + b, P.bar('?', [(a, str(a)), (b, str(b))])
    elif kind == 'left':
        verb = {'dates': 'eats', 'books': 'gives away', 'stickers': 'gives away', 'pens': 'gives away', 'cars': 'gives away', 'shells': 'loses'}[th]
        prompt = f'There are {a} {th}. {n1} {verb} {b}. How many are left?'
        r, pic = a - b, P.bar(a, [(b, str(b)), (a - b, '?')])
    elif kind == 'diff':
        prompt = f'{n1} has {a} {th}. {n2} has {b} {th}. How many more {th} does {n1} have?'
        r, pic = a - b, P.compare_bars((a, str(a)), (b, str(b)), (a - b, '?'), (n1, n2))
    elif kind == 'change':
        prompt = f'{n1} has {a} {th}. {n1} gets some more. Now {n1} has {a + b}. How many did {n1} get?'
        r, pic = b, P.bar(a + b, [(a, str(a)), (b, '?')])
    else:
        prompt = f'{n1} has {a} {th}. {n2} has {b} more {th} than {n1}. How many {th} does {n2} have?'
        r, pic = a + b, P.compare_bars((a + b, '?'), (a, str(a)), (b, str(b)), (n2, n1))
    calc = dict(kind=kind, a=a, b=b)
    if s or rng.random() < .35:
        calc['pic'] = 'cmp' if kind in ('diff', 'morethan') else 'bar'
    else:
        pic = ''
    add = kind in ('join', 'morethan')
    op = '+' if add else '-'
    x, y = (a, b) if kind != 'change' else (a + b, a)
    how = {'join': 'Put the parts together: add.', 'left': 'Some go: subtract.', 'diff': 'Find the difference: subtract.',
           'change': 'Whole take away the part we know: subtract.', 'morethan': f'{n2} has more: add.'}[kind]
    return mk(skill, grade, level, prompt, dig(r), pic, calc,
              mistakes=f'{x - y if add else x + y}: {"subtracted" if add else "added"} instead of {"adding" if add else "subtracting"}.',
              say='Draw the bar model. Is the whole known? Then subtract. Is the whole missing? Then add.',
              stuck='Act it out with cubes. Then draw the bar and write the numbers on it.',
              steps=[S(how, f'{x} {sgn(op)} {y}'), S(f'{x} {sgn(op)} {y} = {r}.', str(r)), S(f'The answer is {r}.', str(r))],
              **common(ell='Act it out: "in all" (hands together), "left" (hand out). Point to the bars.',
                       tier2='Draw the bar model first, with the numbers on it. Put ? where the answer goes.'))


MAKERS = {'g1tenmore': tenmore, 'g1addx': addx, 'g1as10': as_place, 'g1as1': as_place, 'g1make10': make10, 'g1add3': add3,
          'g1next10': next10, 'g1bonds10': bonds10, 'g1bonds100': bonds100, 'g1compare': compare, 'g1factfam': factfam,
          'g1missing': missing, 'g1mixed': mixed, 'g1related': related, 'g1sub1x': sub1x, 'g1subx10': subx10,
          'g1subfrom10': subfrom10, 'g1word': word}


def make(skill, grade, level, rng, title=''):
    if skill in COLUMN: return column(skill, grade, level, rng)
    return MAKERS[skill](skill, grade, level, rng)


# ---------------------------------------------------------------- solve: recompute from calc (and the picture)
def _eq(L, R):
    """the unknown (None) in the number sentence L = R."""
    known, unk = (L, R) if None in R else (R, L)
    v = side_val(known)
    if len(unk) == 1: return v
    x, op, y = unk
    if y is None: return v - x if op == '+' else x - v
    return v - y if op == '+' else v + y


def _bar(pic):
    whole = re.search(r'data-whole="([^"]+)"', pic).group(1)
    known = [int(x) for x in re.findall(r'data-part="([^"]+)"', pic) if x != '?']
    return sum(known) if whole == '?' else int(whole) - sum(known)


def _cmp(pic):
    g = {k: re.search(rf'data-{k}="([^"]+)"', pic).group(1) for k in ('top', 'bot', 'diff')}
    v = {k: int(x) for k, x in g.items() if x != '?'}
    return v['bot'] + v['diff'] if g['top'] == '?' else v['top'] - v['bot']


def solve(it):
    c, sk, pic = it['calc'], it['skill'], it.get('picture', '')
    kind = c.get('pic')
    if kind == 'total': return str(P.count_value(pic))
    if kind == 'empty10': return str(10 - P.count_value(pic))
    if kind == 'grid': return str(P.count_squares(pic)[1])
    if kind == 'bar': return str(_bar(pic))
    if kind == 'cmp': return str(_cmp(pic))
    if kind == 'start' and P.count_value(pic) != c['a']: raise ValueError('the picture does not show the first number')
    if c.get('form') == 'eq':
        v = c['L'] + c['R']
        if v.count(None) != 1: raise ValueError('one unknown')
        known, unk = (c['L'], c['R']) if None in c['R'] else (c['R'], c['L'])
        tot = known[0] if len(known) == 1 else (known[0] + known[2] if known[1] == '+' else known[0] - known[2])
        if len(unk) == 1: return str(tot)
        x, op, y = unk
        return str((tot - x if op == '+' else x - tot) if y is None else (tot - y if op == '+' else tot + y))
    if c.get('form') == 'cmp':
        lv, rv = (s[0] if len(s) == 1 else (s[0] + s[2] if s[1] == '+' else s[0] - s[2]) for s in (c['L'], c['R']))
        return '<' if lv < rv else '>' if lv > rv else '='
    if 'nums' in c: return str(sum(c['nums']))
    if sk == 'g1word':
        a, b = c['a'], c['b']
        return str(a + b if c['kind'] in ('join', 'morethan') else b if c['kind'] == 'change' else a - b)
    if 'op' in c: return str(c['a'] + c['b'] if c['op'] == '+' else c['a'] - c['b'])
    raise KeyError(sk)
