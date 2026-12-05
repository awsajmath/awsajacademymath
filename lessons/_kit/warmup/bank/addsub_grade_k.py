"""Addition and Subtraction bank, Kindergarten lessons (warmups-all, Phase 2, per-grade module). Contract: bank/__init__.py.

Each of the 26 K lessons has its own skill, following the lesson's own questions (lessons/_kit/defs/k_*.py): put
together and add more, count on and count back on a 0 to 10 number line, take away (crossed out, or cross out
yourself), find a part (under a cup, not red), the difference of two rows lined up, part-whole models, bonds to 10
and within 10 (and in order), bonds to 20, doubles, fact families (the swap and the whole first; the 8 facts), missing
numbers, a sum written going down, and a teen fact from a bond (6 + 2 = 8, so 16 + 2 = 18).

Kindergarten children barely read: the picture carries the question, the words are few, and the instructional
assistant reads each one aloud (read_aloud). Core uses numbers within 10 (the teen lessons within 20); Support uses
numbers within 5 (or the same teen fact with base 10 drawn), always with a picture that shows the numbers.

Long-term review of K content stays in addsub.review (so the G1 and later papers that review it do not change).
Pictures are our own (addsub_grade_k_pics.py, addsub_pics.py, muldiv_pics.py).
"""
from . import addsub as A
from . import addsub_pics as P
from . import addsub_grade_k_pics as KP
from . import muldiv_pics as MP

S, sgn, MINUS, NBSP = A.S, A.sgn, A.MINUS, A.NBSP
NAMES = ['Noor', 'Omar', 'Huda', 'Ali', 'Sara', 'Hamad', 'Aisha', 'Yousef']

SKILLS = {
    'k_col': 'add or take away within 5 written going down (column form)',
    'k_counton': 'add by counting on along a 0 to 10 number line',
    'k_bondadd': 'add ones to a teen number with a bond (6 + 2 = 8, so 16 + 2)',
    'k_pm12': 'add or subtract 1 or 2 on a number line',
    'k_addmore': 'a group and some more come: how many now?',
    'k_addtog': 'two parts put together: how many in all?',
    'k_addprob': 'a short adding story: how many in all? (bar model or labeled groups)',
    'k_doubles': 'doubles: n + n (two rows the same)',
    'k_ffadd': 'fact families: swap the parts, or put the whole first',
    'k_ff8': 'the 8 facts: a subtraction from an addition or a part-whole model',
    'k_findpart': 'find the part under the cup',
    'k_bonds20': 'bonds to 20 (14 + ? = 20; two ten frames)',
    'k_partswholes': 'parts and the whole: how many of one kind, or in all',
    'k_missing': 'missing number sentences (3 + ? = 8, 9 − ? = 4)',
    'k_bonds10': 'bonds to 10 (4 + ? = 10; a ten frame)',
    'k_bondsin10': 'bonds within 10: split a whole into 2 parts',
    'k_pwm': 'the part-whole model: the missing part or whole',
    'k_subbond': 'subtract ones from a teen number with a fact (8 − 3 = 5, so 18 − 3)',
    'k_countback': 'subtract by counting back on a number line',
    'k_subpart': 'subtraction to find a part: how many are not red?',
    'k_diff': 'the difference: two rows lined up, how many more?',
    'k_takeleft': 'take away: some are crossed out, how many are left?',
    'k_takecross': 'take away: cross out some, how many are left?',
    'k_subnl': 'subtraction on a number line: jumps back',
    'k_systematic': 'bonds in order (0 + 5, 1 + 4, 2 + 3, ...): the next one',
    'k_write': 'write a number sentence for two groups (whole first too)',
}

TITLES = {
    'Add and subtract within 5 written vertically (column form)': 'k_col',
    'Add by counting on within 10': 'k_counton', 'Add ones using number bonds': 'k_bondadd',
    'Add or subtract 1 or 2': 'k_pm12', 'Addition - add more': 'k_addmore', 'Addition - add together': 'k_addtog',
    'Addition problems': 'k_addprob', 'Doubles': 'k_doubles', 'Fact families - addition facts': 'k_ffadd',
    'Fact families - the eight facts': 'k_ff8', 'Find a part': 'k_findpart',
    'Find and make number bonds to 20': 'k_bonds20', 'Introduce parts and wholes': 'k_partswholes',
    'Missing number problems': 'k_missing', 'Number bonds to 10': 'k_bonds10',
    'Number bonds within 10': 'k_bondsin10', 'Part-whole model': 'k_pwm',
    'Subtract ones using number bonds': 'k_subbond', 'Subtraction - counting back': 'k_countback',
    'Subtraction - find a part': 'k_subpart', 'Subtraction - finding the difference': 'k_diff',
    'Subtraction - take away (How many left )': 'k_takeleft',
    'Subtraction - take away cross out (How many left )': 'k_takecross',
    'Subtraction on a number line': 'k_subnl', 'Systematic number bonds within 10': 'k_systematic',
    'Write number sentences': 'k_write',
}

READ = 'The instructional assistant reads the question aloud and points to the picture.'


def skill_of(title, grade):
    if title in TITLES: return TITLES[title]
    t = title.lower().replace('(how many left)', '(how many left )')
    for k, v in TITLES.items():
        if k.lower() == t: return v
    raise NotImplementedError(f'addsub K: {title!r}')


# ---------------------------------------------------------------- helpers
def ns(t): return t.replace(' ', NBSP)


def dig(v): return A.dig(v)


def say_op(op): return 'plus' if op == '+' else 'minus'


def mk(skill, level, prompt, answer, pic='', calc=None, read=None, mistakes='', say='', stuck='', ell='', tier2='', steps=None):
    it = A.mk(skill, 'K', level, prompt, answer, pic, calc, mistakes=mistakes, say=say, stuck=stuck,
              ell=ell or READ, tier2=tier2 or 'Real counters on the table. Build it, then count with a finger on each one.',
              steps=steps, read=read or A.spoken(prompt.replace(NBSP, ' ')).replace('?', 'what'))
    if pic and 'data-minh' in pic: it['min_h_mm'] = KP.minh(pic)
    return it


def kind(rng, pool=None): return rng.choice(pool or KP.KINDS)


def things(k, n): return KP.NOUN[k][0 if n == 1 else 1]


def sent(L, R):
    """a number sentence L = R, each side [x] or [x, op, y]; None is the unknown, shown as ?."""
    def side(s): return ' '.join('?' if v is None else (sgn(v) if v in ('+', '-') else str(v)) for v in s)
    return ns(f'{side(L)} = {side(R)}')


def eq_value(L, R):
    """the unknown (None) in L = R: worked out here, apart from the generators."""
    known, unk = (L, R) if None in R else (R, L)
    tot = known[0] if len(known) == 1 else (known[0] + known[2] if known[1] == '+' else known[0] - known[2])
    if len(unk) == 1: return tot
    x, op, y = unk
    if x is None: return tot - y if op == '+' else tot + y
    return tot - x if op == '+' else x - tot


# ---------------------------------------------------------------- column form, counting on and back
def col(skill, level, rng):
    s = level == 'Support'
    hi = 4 if s else 5
    add = rng.random() < .5
    if add:
        a = rng.randint(1, hi - 1); b = rng.randint(1, hi - a); r = a + b
    else:
        a = rng.randint(2, hi); b = rng.randint(1, a - 1); r = a - b
    op = '+' if add else '-'
    pic = KP.column(a, op, b, dots=s)
    word = 'Add.' if add else 'Take away.'
    return mk(skill, level, word, dig(r), pic, dict(v='col', a=a, b=b, op=op),
              read=f'{a} {say_op(op)} {b}. The numbers go down. {"Add" if add else "Take away"}. Write the answer under the line.',
              mistakes=f'{a + b if not add else a - b}: {"added" if not add else "took away"}. {r + 1} or {r - 1}: a counting slip.',
              say='Read it from the top: the first number, the sign, the next number. The answer goes under the line.',
              stuck='Show the top number with counters. Put more (or take some away). Count.',
              steps=[S('Start with the top number.', str(a)), S('Add.' if add else 'Take away.', f'{a} {sgn(op)} {b}'),
                     S('Write the answer under the line.', str(r))])


def counton(skill, level, rng):
    s = level == 'Support'
    if s:
        a, b, hi = rng.randint(1, 4), rng.randint(1, 2), 6
    else:
        b = rng.randint(1, 4); a = rng.randint(2, 10 - b); hi = 10
    r = a + b
    pic = KP.numline(0, hi, start=a, jumps=b if s else 0)
    return mk(skill, level, ns(f'{a} + {b} ='), dig(r), pic, dict(v='line', a=a, b=b, op='+'),
              read=f'Start at {a}. Count on {b}. {a} plus {b} equals what?',
              mistakes=f'{r + 1}: counted the start number too. {a}: did not jump.',
              say=f'Put your finger on {a}. Jump {b}: say the numbers as you jump.',
              stuck='Do not count the start number. Say it, then jump: one, two ... Count on with fingers.',
              ell=f'Point to {a}. Say "count on". Jump with the student.',
              steps=[S(f'Start at {a}.', str(a)), S(f'Count on {b}.', ', '.join(str(a + i) for i in range(1, b + 1))), S(f'{a} + {b} = {r}.', str(r))])


def pm12(skill, level, rng):
    s = level == 'Support'
    hi = 6 if s else 10
    d = rng.choice([1, 2])
    op = rng.choice('+-')
    a = rng.randint(d, hi - d) if op == '-' else rng.randint(1, hi - d)
    if op == '-' and a < d: a = d
    r = a + d if op == '+' else a - d
    pic = KP.numline(0, hi, start=a, jumps=d if s else 0, back=op == '-')
    return mk(skill, level, ns(f'{a} {sgn(op)} {d} ='), dig(r), pic, dict(v='line', a=a, b=d, op=op),
              read=f'Start at {a}. Jump {d} {"on" if op == "+" else "back"}. {a} {say_op(op)} {d} equals what?',
              mistakes=f'{a - d if op == "+" else a + d}: jumped the wrong way. {r + (1 if op == "+" else -1)}: jumped one too many.',
              say=f'{"Add" if op == "+" else "Subtract"} {d}: {d} jump{"s" if d > 1 else ""} {"on" if op == "+" else "back"}.',
              stuck='Stand on a floor number line. Jump with the student.',
              steps=[S(f'Start at {a}.', str(a)), S(f'Jump {d} {"on" if op == "+" else "back"}.', f'{a} {sgn(op)} {d}'), S(f'You land on {r}.', str(r))])


def countback(skill, level, rng, show=False):
    s = level == 'Support'
    if s:
        a, b, hi = rng.randint(3, 6), rng.randint(1, 2), 6
    else:
        a = rng.randint(4, 10); b = rng.randint(1, min(4, a - 1)); hi = 10
    r = a - b
    pic = KP.numline(0, hi, start=a, jumps=b if (s or show) else 0, back=True)
    return mk(skill, level, ns(f'{a} {MINUS} {b} ='), dig(r), pic, dict(v='line', a=a, b=b, op='-'),
              read=f'Start at {a}. Count back {b}. {a} minus {b} equals what?',
              mistakes=f'{r - 1}: counted the start number. {a + b}: jumped forwards.',
              say=f'Finger on {a}. Jump back {b}: say the numbers as you go.',
              stuck='Count back on the number line: say the start number, then jump back one at a time.',
              ell='Say "back" and move your finger to the left.',
              steps=[S(f'Start at {a}.', str(a)), S(f'Count back {b}.', ', '.join(str(a - i) for i in range(1, b + 1))), S(f'{a} {MINUS} {b} = {r}.', str(r))])


# ---------------------------------------------------------------- teen facts from bonds
def bondadd(skill, level, rng):
    s = level == 'Support'
    a = rng.randint(1, 5 if s else 7)
    b = rng.randint(1, min(3 if s else 8, 9 - a))
    r = 10 + a + b
    if s:
        pic = P.blocks(10 + a, add=b, s=14)
        return mk(skill, level, ns(f'{10 + a} + {b} ='), dig(r), pic, dict(v='blocks'),
                  read=f'{10 + a} plus {b} equals what? Count the ten, then the ones.',
                  mistakes=f'{a + b}: forgot the ten. {r + 10}: added a ten.',
                  say=f'The ten stays. Add the ones: {a} + {b} = {a + b}.', stuck='Base 10: one ten and the ones. Add the blue ones.',
                  steps=[S('The ten stays.', '10'), S('Add the ones.', f'{a} + {b} = {a + b}'), S(f'10 and {a + b} is {r}.', str(r))])
    return mk(skill, level, ns(f'{a} + {b} = {a + b}.') + ' ' + ns(f'{10 + a} + {b} ='), dig(r), '',
              dict(v='teen', a=a, b=b, op='+'),
              read=f'{a} plus {b} is {a + b}. {10 + a} plus {b} equals what?',
              mistakes=f'{a + b}: forgot the ten. {r + 10}: added a ten.',
              say=f'{a} + {b} = {a + b}, so {10 + a} + {b} is 10 and {a + b}.', stuck='Base 10: one ten and some ones. Add the ones only.',
              steps=[S('Use the fact.', f'{a} + {b} = {a + b}'), S('Add the ten.', f'10 + {a + b} = {r}'), S(f'{10 + a} + {b} = {r}.', str(r))])


def subbond(skill, level, rng):
    s = level == 'Support'
    a = rng.randint(3, 6 if s else 9)
    b = rng.randint(1, min(a - 1, 3 if s else 8))
    r = 10 + a - b
    if s:
        pic = P.blocks(10 + a, take=b, s=14)
        return mk(skill, level, ns(f'{10 + a} {MINUS} {b} ='), dig(r), pic, dict(v='blocks'),
                  read=f'{10 + a} minus {b} equals what? Count what is not crossed out.',
                  mistakes=f'{a - b}: forgot the ten. {r + 2 * b}: added.', say=f'The ten stays. Take {b} ones away.',
                  stuck='Base 10: cover the crossed-out cubes. Count the ten and the ones left.',
                  steps=[S('The ten stays.', '10'), S('Take away the ones.', f'{a} {MINUS} {b} = {a - b}'), S(f'10 and {a - b} is {r}.', str(r))])
    return mk(skill, level, ns(f'{a} {MINUS} {b} = {a - b}.') + ' ' + ns(f'{10 + a} {MINUS} {b} ='), dig(r), '',
              dict(v='teen', a=a, b=b, op='-'),
              read=f'{a} minus {b} is {a - b}. {10 + a} minus {b} equals what?',
              mistakes=f'{a - b}: forgot the ten. {r - 10}: took away a ten.',
              say=f'{a} {MINUS} {b} = {a - b}, so {10 + a} {MINUS} {b} is 10 and {a - b}.', stuck='Base 10: take away ones only. The ten stays.',
              steps=[S('Use the fact.', f'{a} {MINUS} {b} = {a - b}'), S('The ten stays.', f'10 + {a - b} = {r}'), S(f'{10 + a} {MINUS} {b} = {r}.', str(r))])


# ---------------------------------------------------------------- adding pictures
def addmore(skill, level, rng):
    s = level == 'Support'
    if s: a, b = rng.randint(1, 3), rng.randint(1, 2)
    else: a, b = rng.randint(3, 7), rng.randint(1, 3)
    k = kind(rng)
    pic = KP.groups2(a, b, k, k, plus=True)
    return mk(skill, level, 'How many now?', dig(a + b), pic, dict(v='all'),
              read=f'There are {a} {things(k, a)}. {b} more come. How many now?',
              mistakes=f'{a}: counted the first group only. {a + b + 1}: counted one twice.',
              say=f'Start with {a}. Count on the ones that come.', stuck=f'Act it out: {a} counters, then {b} more. Count them all.',
              ell='Say "more come" and move counters in.',
              steps=[S('Count the first group.', str(a)), S(f'{b} more come. Count on.', ', '.join(str(a + i) for i in range(1, b + 1))),
                     S(f'{a + b} now.', str(a + b))])


def addtog(skill, level, rng):
    s = level == 'Support'
    hi = 5 if s else 10
    a = rng.randint(1, hi - 1); b = rng.randint(1, hi - a)
    if not s and a + b < 5: b += 5 - a - b
    ka, kb = rng.choice([('red', 'yellow'), ('apple', 'banana'), ('star', 'cookie')])
    pic = KP.groups2(a, b, ka, kb)
    return mk(skill, level, 'How many in all?', dig(a + b), pic, dict(v='all'),
              read=f'{a} {things(ka, a)} and {b} {things(kb, b)}. How many in all?',
              mistakes=f'{max(a, b)}: counted one part only. {a + b - 1} or {a + b + 1}: missed one or counted one twice.',
              say='Put the 2 parts together. Count them all.', stuck='Touch and count each one. Push them together first.',
              ell='Say "in all" and sweep both groups together with your hands.',
              steps=[S('Count one part.', str(a)), S('Count the other part.', str(b)), S('Put them together.', f'{a} + {b} = {a + b}')])


def addprob(skill, level, rng):
    s = level == 'Support'
    n1, n2 = rng.sample(NAMES, 2)
    if s:
        a, b = rng.randint(1, 3), rng.randint(1, 2)
        k = kind(rng)
        pic = KP.groups2(a, b, k, k, labels=(n1, n2))
        return mk(skill, level, 'How many in all?', dig(a + b), pic, dict(v='all'),
                  read=f'{n1} has {a} {things(k, a)}. {n2} has {b}. How many in all?',
                  mistakes=f'{a}: counted {n1}\'s only.', say='Count all of them.', stuck='Act it out with counters for each child.',
                  steps=[S(f'{n1}: {a}.', str(a)), S(f'{n2}: {b}.', str(b)), S('Count them all.', f'{a} + {b} = {a + b}')])
    a = rng.randint(2, 6); b = rng.randint(1, 9 - a)
    pic = P.bar('?', [(a, str(a)), (b, str(b))], w=300, h=52, fs=30)
    return mk(skill, level, f'{n1} has {a}. {n2} has {b}. How many in all?', dig(a + b), pic, dict(v='bar'),
              read=f'{n1} has {a}. {n2} has {b}. How many in all?',
              mistakes=f'{a - b if a > b else b - a}: took away. {a + b + 1}: counted on one too many.',
              say='The 2 parts are under the bar. The whole is on top. Add the parts.', stuck='Act it out: counters for each child, then push them together.',
              ell='Say "in all": sweep your hands together.',
              steps=[S('The parts.', f'{a} and {b}'), S('Add.', f'{a} + {b} = {a + b}'), S(f'{a + b} in all.', str(a + b))])


def doubles(skill, level, rng):
    s = level == 'Support'
    n = rng.randint(1, 3) if s else rng.randint(2, 5)
    if s or rng.random() < .5:
        pic = MP.double_rows(n)
        calc = dict(v='objs')
    else:
        pic, calc = '', dict(v='double', n=n)
    return mk(skill, level, ns(f'{n} + {n} ='), dig(2 * n), pic, calc,
              read=f'Double {n}. {n} plus {n} equals what?',
              mistakes=f'{n + 1}: added 1. {n}: did not double. {n}{n}: wrote the numbers side by side.',
              say='A double: 2 groups that are the same. Count them all.', stuck=f'Show {n} fingers on each hand. Count them all.',
              ell='Say "double: the same again". Show the same number on 2 hands.',
              steps=[S('2 groups the same.', f'{n} and {n}'), S('Count them all.', f'{n} + {n} = {2 * n}'), S(f'Double {n} is {2 * n}.', str(2 * n))])


# ---------------------------------------------------------------- fact families, missing numbers, bonds
def ffadd(skill, level, rng):
    s = level == 'Support'
    w = rng.randint(3, 5) if s else rng.randint(4, 10)
    a = rng.randint(1, w - 1); b = w - a
    if s:
        L, R = [w], [a, '+', None]
        pic = KP.part_whole(w, a, b)
        return mk(skill, level, sent(L, R), dig(b), pic, dict(v='eq', L=L, R=R, pw=1),
                  read=f'{w} equals {a} plus what? The whole goes first.',
                  mistakes=f'{w}: wrote the whole again. {a}: copied the part.', say='The whole is the big number. The parts make it.',
                  stuck='Point to the whole, then each part on the model.',
                  steps=[S('The whole goes first.', str(w)), S('Find the other part.', f'{w} = {a} + {b}'), S(f'The part is {b}.', str(b))])
    if rng.random() < .5:
        L, R = [b, '+', a], [None]
        prompt = ns(f'{a} + {b} = {w}.') + ' ' + ns(f'{b} + {a} =')
        read = f'{a} plus {b} is {w}. Swap the parts. {b} plus {a} equals what?'
        say = 'Swap the parts: the whole stays the same.'
    else:
        L, R = [w], [a, '+', None]
        prompt = ns(f'{a} + {b} = {w}.') + ' ' + sent(L, R)
        read = f'{a} plus {b} is {w}. Put the whole first. {w} equals {a} plus what?'
        say = 'The whole can go first: 9 = 5 + 4.'
    return mk(skill, level, prompt, dig(eq_value(L, R)), '', dict(v='eq', L=L, R=R), read=read,
              mistakes=f'{w}: wrote the whole for a part. {a}: copied a number.', say=say,
              stuck='Part-whole model with counters: the whole on top, the parts below.',
              steps=[S('The fact.', f'{a} + {b} = {w}'), S('Same 3 numbers.', f'{a}, {b}, {w}'), S('Write the missing one.', str(eq_value(L, R)))])


def ff8(skill, level, rng):
    s = level == 'Support'
    w = rng.randint(3, 5) if s else rng.randint(5, 10)
    a = rng.randint(1, w - 1); b = w - a
    if s:
        L, R = [w, '-', a], [None]
        pic = KP.part_whole(w, a, b)
        return mk(skill, level, sent(L, R), dig(b), pic, dict(v='eq', L=L, R=R, pw=1),
                  read=f'{w} minus {a} equals what? Use the model.',
                  mistakes=f'{w + a}: added. {a}: copied the part.', say='Whole take away one part leaves the other part.',
                  stuck='Cover one part of the model with a finger. What is left?',
                  steps=[S('Start with the whole.', str(w)), S(f'Take away {a}.', f'{w} {MINUS} {a}'), S(f'The other part is {b}.', str(b))])
    v = rng.random()
    if v < .4: L, R = [w, '-', b], [None]
    elif v < .7: L, R = [w, '-', None], [a]
    else: L, R = [None], [w, '-', a]
    prompt = ns(f'{a} + {b} = {w}.') + ' ' + sent(L, R)
    return mk(skill, level, prompt, dig(eq_value(L, R)), '', dict(v='eq', L=L, R=R),
              read=f'{a} plus {b} is {w}. ' + A.spoken(sent(L, R).replace(NBSP, ' ')).replace('?', 'what'),
              mistakes=f'{w}: wrote the whole. {w + a}: added.', say='Subtract: start with the whole. Take away a part. The other part is left.',
              stuck='Part-whole model: whole on top. Cover a part.',
              steps=[S('The 3 numbers.', f'{a}, {b} and {w}'), S('The whole comes first in a subtraction.', str(w)), S('Write the missing number.', str(eq_value(L, R)))])


def missing(skill, level, rng):
    s = level == 'Support'
    w = rng.randint(3, 5) if s else rng.randint(5, 10)
    a = rng.randint(1, w - 1); b = w - a
    if s:
        L, R = [a, '+', None], [w]
        pic = KP.part_whole(w, a, '?')
        return mk(skill, level, sent(L, R), dig(b), pic, dict(v='eq', L=L, R=R, pw=1),
                  read=f'{a} plus what equals {w}?', mistakes=f'{w}: wrote the whole. {w + a}: added them.',
                  say=f'{a} and how many more make {w}? Count on from {a}.', stuck=f'{w} counters: hide {a}. How many are left?',
                  steps=[S('The whole.', str(w)), S('One part.', str(a)), S('Count on to the whole.', f'{a} + {b} = {w}')])
    v = rng.random()
    if v < .35: L, R = [a, '+', None], [w]
    elif v < .55: L, R = [None, '+', b], [w]
    else: L, R = [w, '-', None], [b]
    return mk(skill, level, sent(L, R), dig(eq_value(L, R)), '', dict(v='eq', L=L, R=R),
              mistakes=f'{w + b}: added. {w}: copied the whole.', say='Find the whole and the part you know. What is missing?',
              stuck='Part-whole model with counters. Fill in what you know first.',
              steps=[S('The whole.', str(w)), S('The part you know.', str(b if R == [b] or L[2:] == [b] else a)), S('The missing number.', str(eq_value(L, R)))])


def findpart(skill, level, rng):
    s = level == 'Support'
    n = rng.randint(3, 5) if s else rng.randint(5, 10)
    out = rng.randint(1, n - 1)
    k = kind(rng)
    pic = KP.in_cup(out, k)
    return mk(skill, level, f'{n} in all. How many under the cup?', dig(n - out), pic, dict(v='cup', n=n),
              read=f'There are {n} {things(k, n)} in all. Some are under the cup. How many are under the cup?',
              mistakes=f'{out}: counted the ones you can see. {n}: wrote the whole.',
              say=f'{n} in all. Count the ones you see. Count on to {n}.', stuck=f'Act it out: {n} counters, hide some under a cup.',
              ell='Lift a real cup: "under".',
              steps=[S('The whole.', str(n)), S('Count the ones you see.', str(out)), S(f'Count on to {n}.', f'{out} + {n - out} = {n}')])


def bonds20(skill, level, rng):
    s = level == 'Support'
    if s:
        a = rng.randint(12, 18)
        pic = P.frames(a, 0, cell=30)
        return mk(skill, level, ns(f'{a} + ? = 20'), dig(20 - a), pic, dict(v='empty20'),
                  read=f'{a} plus what makes 20? Count the empty boxes.', mistakes=f'{a}: counted the counters. {20 - a + 1}: counted a box twice.',
                  say='2 ten frames hold 20. Count the empty boxes.', stuck='Fill the empty boxes with yellow counters. Count them.',
                  steps=[S('Count the counters.', str(a)), S('Count the empty boxes.', str(20 - a)), S(f'{a} + {20 - a} = 20.', str(20 - a))])
    a = rng.choice([x for x in range(2, 19) if x != 10])
    o = a % 10
    L, R = [a, '+', None], [20]
    prompt = (ns(f'{o} + {10 - o} = 10.') + ' ' if a > 10 else '') + sent(L, R)
    return mk(skill, level, prompt, dig(20 - a), '', dict(v='eq', L=L, R=R),
              read=(f'{o} plus {10 - o} is 10. ' if a > 10 else '') + f'{a} plus what makes 20?',
              mistakes=f'{10 - o}: made 10, not 20. {20 - a + 10}: one ten too many.',
              say='Use a bond to 10. 20 is 2 tens.', stuck='2 ten frames: fill them to 20 with a second color.',
              steps=[S('Bond to 10.', f'{o} + {10 - o} = 10'), S('20 is 2 tens.', '20'), S(f'{a} + {20 - a} = 20.', str(20 - a))])


def partswholes(skill, level, rng):
    s = level == 'Support'
    hi = 5 if s else 10
    a = rng.randint(1, hi - 1); b = rng.randint(1, hi - a)
    ka, kb = rng.choice([('apple', 'banana'), ('red', 'blue'), ('star', 'cookie')])
    pic = KP.groups2(a, b, ka, kb)
    ask = rng.choice(['whole', ka, kb]) if not s else rng.choice(['whole', ka])
    if ask == 'whole':
        prompt, r = 'How many in all?', a + b
        read = f'{a} {things(ka, a)} and {b} {things(kb, b)}. These are the parts. How many in all? That is the whole.'
    else:
        word = things(ask, 2)
        prompt, r = f'How many {word}?', a if ask == ka else b
        read = f'The {things(ka, 2)} and the {things(kb, 2)} are the parts. How many {word}?'
    return mk(skill, level, prompt, dig(r), pic, dict(v='kind', ask=ask),
              read=read, mistakes='Counted the other part, or the whole for a part.' if ask != 'whole' else f'{max(a, b)}: counted one part only.',
              say='The parts are the 2 groups. The whole is all of them.', stuck='Sort real objects into 2 hoops. Count each part, then all.',
              ell='Point: "part", "part", sweep both: "whole".',
              steps=[S('A part.', str(a)), S('The other part.', str(b)), S('The whole.', f'{a} + {b} = {a + b}')])


def bonds10(skill, level, rng):
    s = level == 'Support'
    a = rng.randint(1, 9)
    L, R = [a, '+', None], [10]
    if s:
        pic = P.frames(a, 0, cell=40)
        return mk(skill, level, sent(L, R), dig(10 - a), pic, dict(v='empty10'),
                  read=f'{a} plus what makes 10? Count the empty boxes.', mistakes=f'{a}: copied the number. {10 - a + 1}: counted a box twice.',
                  say='A ten frame holds 10. Count the empty boxes.', stuck='Fill the empty boxes with yellow counters. Count the yellow.',
                  steps=[S('Count the counters.', str(a)), S('Count the empty boxes.', str(10 - a)), S(f'{a} + {10 - a} = 10.', str(10 - a))])
    if rng.random() < .3: L, R = [None, '+', a], [10]
    return mk(skill, level, sent(L, R), dig(10 - a), '', dict(v='eq', L=L, R=R),
              mistakes=f'{a}: copied the number. {10 - a + 1} or {10 - a - 1}: a counting slip.',
              say='Bonds to 10: show it on your fingers.', stuck='A ten frame: fill it to 10 with a second color.',
              steps=[S('One part.', str(a)), S('How many more make 10?', f'{a} + {10 - a} = 10'), S('Write it.', str(10 - a))])


def bondsin10(skill, level, rng):
    s = level == 'Support'
    w = rng.randint(3, 5) if s else rng.randint(5, 9)
    a = rng.randint(1, w - 1); b = w - a
    if s:
        pic = KP.groups2(a, b, 'red', 'yellow')
        L, R = [a, '+', None], [w]
        return mk(skill, level, sent(L, R), dig(b), pic, dict(v='eq', L=L, R=R, grp=1),
                  read=f'{a} plus what makes {w}? Count the yellow.', mistakes=f'{w}: wrote the whole. {a}: copied the part.',
                  say=f'{w} split into {a} and ?', stuck=f'{w} counters. Split them into 2 groups. Count each.',
                  steps=[S('The whole.', str(w)), S('Red part.', str(a)), S('Yellow part.', str(b))])
    L, R = ([a, '+', None], [w]) if rng.random() < .5 else ([w], [None, '+', b])
    return mk(skill, level, sent(L, R), dig(eq_value(L, R)), '', dict(v='eq', L=L, R=R),
              mistakes=f'{w}: wrote the whole. {w + a}: added.', say=f'Split {w} into 2 parts. Use your fingers.',
              stuck=f'Shake and spill {w} two-color counters. Count each color.',
              steps=[S('The whole.', str(w)), S('One part.', str(a if None not in L[:1] else b)), S('The other part.', str(eq_value(L, R)))])


def pwm(skill, level, rng):
    s = level == 'Support'
    w = rng.randint(2, 5) if s else rng.randint(4, 10)
    a = rng.randint(1, w - 1); b = w - a
    where = 'whole' if s and rng.random() < .6 else rng.choice(['whole', 'part'])
    pic = KP.part_whole('?', a, b) if where == 'whole' else KP.part_whole(w, a, '?')
    r = w if where == 'whole' else b
    return mk(skill, level, 'Find the missing number.', dig(r), pic, dict(v='pw'),
              read='Look at the part-whole model. Find the missing number.',
              mistakes=f'{a}: copied a part. {w + a}: added the whole and a part.' if where == 'part' else f'{max(a, b)}: wrote one part.',
              say='The whole is on top. The 2 parts are below. The parts make the whole.',
              stuck='Put counters in each circle of a model. Move the parts up to the whole.',
              ell='Point: "whole" (top), "part", "part".',
              steps=[S('The whole is on top.', str(w) if where == 'part' else '?'), S('The parts are below.', f'{a} and {b if where == "whole" else "?"}'),
                     S('The missing number.', str(r))])


def systematic(skill, level, rng):
    s = level == 'Support'
    w = rng.randint(3, 5) if s else rng.randint(6, 10)
    start = 0 if s else rng.randint(0, w - 3)
    shown = 2 if s else 3
    rows = [(start + i, w - start - i) for i in range(shown)] + [(start + shown, None)]
    pic = KP.bond_list(w, rows)
    r = w - start - shown
    return mk(skill, level, 'What comes next?', dig(r), pic, dict(v='list'),
              read=f'The bonds to {w} are in order. What is the missing part?',
              mistakes=f'{r + 2}: did not see the pattern. {w - r}: copied the first part.',
              say='The first number goes up 1. The next number goes down 1.', stuck=f'Make {w} with cubes. Move 1 cube across each time.',
              ell='Point down the list: "up 1", "down 1".',
              steps=[S('The first part goes up 1.', ', '.join(str(x) for x, _ in rows)), S('The other part goes down 1.', str(r)),
                     S(f'{start + shown} + {r} = {w}.', str(r))])


# ---------------------------------------------------------------- subtraction pictures
def subpart(skill, level, rng):
    s = level == 'Support'
    n = rng.randint(3, 5) if s else rng.randint(5, 10)
    red = rng.randint(1, n - 1)
    other = rng.choice(['blue', 'yellow'])
    pic = KP.row_mixed(['red'] * red + [other] * (n - red))
    return mk(skill, level, 'How many are not red?', dig(n - red), pic, dict(v='notred'),
              read=f'There are {n} counters. {red} are red. How many are not red?',
              mistakes=f'{red}: counted the red. {n}: counted them all.',
              say=f'{n} take away the {red} red is the part that is not red.', stuck='Cover the red counters. Count the rest.',
              ell='Point: "red", "not red".',
              steps=[S('The whole.', str(n)), S('Take away the red.', f'{n} {MINUS} {red}'), S(f'{n - red} are not red.', str(n - red))])


def diff(skill, level, rng):
    s = level == 'Support'
    hi = 5 if s else 10
    big, small = sorted(rng.sample(range(1, hi + 1), 2), reverse=True)
    if big - small > 5: small = big - rng.randint(1, 5)
    top_big = rng.random() < .5
    a, b = (big, small) if top_big else (small, big)
    lab = 'A' if top_big else 'B'
    pic = KP.two_rows(a, b)
    return mk(skill, level, f'How many more in row {lab}?', dig(big - small), pic, dict(v='diff', row=lab),
              read=f'Line up the rows. How many more counters are in row {lab}?',
              mistakes=f'{big}: counted the longer row. {big + small}: counted both rows.',
              say='Match them one to one. Count the ones with no partner.', stuck='Line up 2 rows of real counters. Join pairs with your finger.',
              ell='Point to the end of the short row: "more" are here.',
              steps=[S(f'Row A: {a}. Row B: {b}.', f'{a}, {b}'), S('Match one to one.', str(small)), S('Count the extra ones.', f'{big} {MINUS} {small} = {big - small}')])


def takeleft(skill, level, rng):
    s = level == 'Support'
    a = rng.randint(2, 5) if s else rng.randint(4, 10)
    b = rng.randint(1, min(a - 1, 5))
    k = kind(rng)
    pic = KP.row(a, k, crossed=b)
    prompt = 'How many are left?' if s else ns(f'{a} {MINUS} {b} =')
    return mk(skill, level, prompt, dig(a - b), pic, dict(v='left', a=a, b=b),
              read=f'There are {a} {things(k, a)}. {b} are taken away. How many are left?',
              mistakes=f'{b}: counted the crossed-out ones. {a}: counted them all.',
              say='Count the ones that are not crossed out.', stuck='Cover the crossed-out ones with a finger. Count the rest.',
              ell='Say "take away" and "left". Point to the crosses.',
              steps=[S('Start with all of them.', str(a)), S(f'{b} are taken away.', f'{a} {MINUS} {b}'), S(f'{a - b} are left.', str(a - b))])


def takecross(skill, level, rng):
    s = level == 'Support'
    a = rng.randint(3, 5) if s else rng.randint(5, 10)
    b = rng.randint(1, min(a - 1, 5))
    k = kind(rng)
    pic = KP.row(a, k)
    return mk(skill, level, f'Cross out {b}. How many are left?', dig(a - b), pic, dict(v='cross', b=b),
              read=f'Cross out {b} {things(k, b)}. How many are left?',
              mistakes=f'{b}: counted the crossed-out ones. {a}: forgot to take away.',
              say=f'Cross out {b}, from the end. Count what is left.', stuck='Cross out one at a time, counting: 1, 2 ... Then count the rest.',
              ell='Show a cross. Say "cross out".',
              steps=[S('Count them all.', str(a)), S(f'Cross out {b}.', f'{a} {MINUS} {b}'), S(f'{a - b} are left.', str(a - b))])


def subnl(skill, level, rng):
    return countback(skill, level, rng, show=True)


def write(skill, level, rng):
    s = level == 'Support'
    hi = 5 if s else 10
    a = rng.randint(1, hi - 1); b = rng.randint(1, hi - a)
    pic = KP.groups2(a, b, 'red', 'yellow')
    w = a + b
    if s or rng.random() < .4:
        L, R = [a, '+', b], [None]
    else:
        L, R = [w], [a, '+', None]
    return mk(skill, level, sent(L, R), dig(eq_value(L, R)), pic, dict(v='eq', L=L, R=R, grp=1),
              read=A.spoken(sent(L, R).replace(NBSP, ' ')).replace('?', 'what') + ' Use the picture.',
              mistakes=f'{max(a, b)}: counted one group. {w}: wrote the whole for a part.' if R[0] != None else f'{a + b - 1} or {a + b + 1}: a counting slip.',
              say='Red is one part. Yellow is the other part. All of them is the whole.', stuck='Count the red, then the yellow, then all.',
              ell='Point: "and" (+), "makes" (=).',
              steps=[S('Red.', str(a)), S('Yellow.', str(b)), S('The sentence.', f'{a} + {b} = {w}')])


MAKERS = {'k_col': col, 'k_counton': counton, 'k_bondadd': bondadd, 'k_pm12': pm12, 'k_addmore': addmore, 'k_addtog': addtog,
          'k_addprob': addprob, 'k_doubles': doubles, 'k_ffadd': ffadd, 'k_ff8': ff8, 'k_findpart': findpart,
          'k_bonds20': bonds20, 'k_partswholes': partswholes, 'k_missing': missing, 'k_bonds10': bonds10,
          'k_bondsin10': bondsin10, 'k_pwm': pwm, 'k_subbond': subbond, 'k_countback': countback, 'k_subpart': subpart,
          'k_diff': diff, 'k_takeleft': takeleft, 'k_takecross': takecross, 'k_subnl': subnl, 'k_systematic': systematic,
          'k_write': write}


def make(skill, grade, level, rng, title=''):
    if skill not in MAKERS: raise NotImplementedError(f'addsub K skill {skill}')
    return MAKERS[skill](skill, level, rng)


# ---------------------------------------------------------------- solve: worked out again from the picture and calc
def solve(it):
    c, pic = it['calc'], it.get('picture', '') or ''
    v = c['v']
    if v == 'col':
        a, op, b = KP.column_vals(pic)
        if (a, op, b) != (c['a'], c['op'], c['b']): raise ValueError('the column does not show the numbers')
        r = a + b if op == '+' else a - b
        if 'data-o=' in pic:
            shown = KP.count(pic, 'red', False) + (KP.count(pic, 'yellow') if op == '+' else 0)
            if shown != r: raise ValueError('the counters do not match')
        return str(r)
    if v == 'line':
        st = KP.start_of(pic)
        if st != c['a']: raise ValueError('the ringed start is not the first number')
        js = KP.jumps_of(pic)
        if js:
            end = st
            for x, y in js:
                if x != end or abs(y - x) != 1: raise ValueError('the jumps are not a chain of 1s')
                end = y
            if len(js) != c['b']: raise ValueError('wrong number of jumps')
            return str(end)
        return str(c['a'] + c['b'] if c['op'] == '+' else c['a'] - c['b'])
    if v == 'blocks': return str(P.count_value(pic))
    if v == 'teen':
        base = c['a'] + c['b'] if c['op'] == '+' else c['a'] - c['b']
        return str(10 + base)
    if v == 'all': return str(KP.count(pic))
    if v == 'bar':
        import re
        whole = re.search(r'data-whole="([^"]+)"', pic).group(1)
        parts = [int(x) for x in re.findall(r'data-part="([^"]+)"', pic) if x != '?']
        return str(sum(parts)) if whole == '?' else str(int(whole) - sum(parts))
    if v == 'objs': return str(MP_count(pic))
    if v == 'double': return str(c['n'] * 2)
    if v == 'eq':
        r = eq_value(c['L'], c['R'])
        nums = None
        if c.get('pw'):                                   # the model's 3 numbers (its ? worked out first)
            whole, parts = KP.pw_values(pic)
            m = KP.pw_missing(pic) if '?' in [whole] + parts else None
            vals = [m if x == '?' else int(x) for x in [whole] + parts]
            if vals[0] != vals[1] + vals[2]: raise ValueError('the model does not add up')
            nums = vals
        if c.get('grp'):                                  # two groups: each group is a part, all of them the whole
            g = KP.grp_counts(pic)
            nums = [sum(g)] + g
        if nums:                                          # the number from the picture that makes the sentence true
            fits = {x for x in nums if _holds(c['L'], c['R'], x)}
            if fits != {r}: raise ValueError(f'the picture gives {fits}, the sentence {r}')
        return str(r)
    if v == 'cup': return str(c['n'] - KP.count(pic))
    if v == 'empty20':
        red, _ = P.count_colors(pic); return str(20 - red)
    if v == 'empty10':
        red, _ = P.count_colors(pic); return str(10 - red)
    if v == 'kind':
        return str(KP.count(pic) if c['ask'] == 'whole' else KP.count(pic, c['ask']))
    if v == 'pw': return str(KP.pw_missing(pic))
    if v == 'list':
        import re
        a_s = [int(x) for x in re.findall(r'data-ra="(\d+)"', pic)]
        b_s = re.findall(r'data-rb="([^"]+)"', pic)
        w = int(re.search(r'data-rw="(\d+)"', pic).group(1))
        if any(a_s[i + 1] - a_s[i] != 1 for i in range(len(a_s) - 1)): raise ValueError('not in order')
        if any(int(b) + a != w for a, b in zip(a_s, b_s) if b != '?'): raise ValueError('a bond is wrong')
        return str(w - a_s[-1])
    if v == 'notred': return str(KP.count(pic) - KP.count(pic, 'red'))
    if v == 'diff':
        ra, rb = KP.row_counts(pic)
        if (ra > rb) != (c['row'] == 'A'): raise ValueError('the row asked about is not the longer one')
        return str(abs(ra - rb))
    if v == 'left':
        if KP.count(pic) != c['a'] or KP.count(pic, crossed=True) != c['b']: raise ValueError('the picture does not match')
        return str(KP.count(pic, crossed=False))
    if v == 'cross': return str(KP.count(pic) - c['b'])
    raise KeyError(v)


def _holds(L, R, x):
    def val(s):
        s = [x if v is None else v for v in s]
        return s[0] if len(s) == 1 else (s[0] + s[2] if s[1] == '+' else s[0] - s[2])
    return val(L) == val(R)


def MP_count(pic):
    import re
    return len(re.findall(r'data-obj="', pic))
