"""Addition and Subtraction bank (warmups-all, Phase 1: Grade 2). Contract: bank/__init__.py.

Lesson questions (make) follow each G2 lesson's own method and numbers (lessons/_kit/defs/g2_*.py): base 10 with the
new pieces in blue or the pieces taken away crossed out, place value counters for hundreds, number lines with 2 jumps
(to the next 10 or past the hundred), bar models, a function machine, a hundred grid. Core uses the grade's numbers
(3-digit) and a picture only where the lesson's question has one; Support uses smaller numbers (mostly 2-digit) and a
picture that shows the numbers. Question types are adapted from our lessons and from White Rose Flashback 4 and Corbett
5-a-day styles; numbers, words and drawings are our own (addsub_pics.py).

Long-term review (review): 'bonds' (PK: parts of 5 and 10; K: bonds to 10; G1: bonds to 20 and tens to 100; G2 on:
complements to 100) and 'addsub' (K: within 10; G1: within 20 and 2-digit; G2 on: the G2 column skills).

Phase 1 covers the G2 lessons. Phase 2 adds the G1 lessons (addsub_g1.py: their skills and solve; the G1 review
below is unchanged) and the G3 lessons (addsub_g3.py: their skills, Grade 3 review of 'bonds'
as complements to 1,000 and 'addsub' as the G3 column skills, and their solve). A lesson of another grade raises
NotImplementedError (the scheduler's fallback).
"""
from .. import items as I
from . import addsub_pics as P

# ---------------------------------------------------------------- skills
SKILLS = {
    'as1': 'add or subtract 1s, no new ten (243 + 5)',
    'as10': 'add or subtract 10s, no new hundred (352 + 30)',
    'as100': 'add or subtract 100s (434 + 200)',
    'add1x': 'add 1s across a 10, 2 jumps (348 + 7)',
    'sub1x': 'subtract 1s across a 10, 2 jumps (245 − 8)',
    'add10x': 'add 10s across a 100, jump past the hundred (376 + 50)',
    'sub10x': 'subtract 10s across a 100 (247 − 70)',
    'addnox': 'add two 3-digit numbers, no exchange',
    'addx10': 'add two 3-digit numbers, exchange 10 ones',
    'addx100': 'add two 3-digit numbers, exchange 10 tens',
    'add23': 'add a 2-digit number to a 3-digit number',
    'subnox': 'subtract two 3-digit numbers, no exchange',
    'subx10': 'subtract, exchange 1 ten for 10 ones',
    'subx100': 'subtract, exchange 1 hundred for 10 tens',
    'sub23': 'subtract a 2-digit number from a 3-digit number',
    'add4': 'add three or four 2-digit numbers (tens, then ones)',
    'bonds10': 'use a bond within 10 for tens and hundreds (3 + 4 = 7, so 300 + 400)',
    'connect': 'use a fact within 20 for tens (8 + 5 = 13, so 80 + 50)',
    'comp100': 'complements to 100 (64 + ? = 100)',
    'estimate': 'estimate: round to the nearest 100 (or 10), then add or subtract',
    'inverse': 'use the inverse (39 + 43 = 82, so 82 − 43)',
    'decide': 'a word problem: add or subtract? (and a quick way: + 20 − 1)',
    'pattern': 'a function machine: + or − 1s, 10s, 100s',
}

G2_TITLES = {
    'Add and subtract 1s': 'as1', 'Add and subtract 10s': 'as10', 'Add and subtract 100s': 'as100',
    'Add 1s across a 10': 'add1x', 'Subtract 1s across a 10': 'sub1x',
    'Add 10s across a 100': 'add10x', 'Subtract 10s across a 100': 'sub10x',
    'Add two numbers (no exchange)': 'addnox', 'Add two numbers (across a 10)': 'addx10',
    'Add two numbers (across a 100)': 'addx100', 'Add 2-digit and 3-digit numbers': 'add23',
    'Subtract two numbers (no exchange)': 'subnox', 'Subtract two numbers (across a 10)': 'subx10',
    'Subtract two numbers (across a 100)': 'subx100', 'Subtract a 2-digit number from a 3-digit number': 'sub23',
    'Add up to four two-digit numbers': 'add4', 'Apply number bonds within 10': 'bonds10',
    'Make connections': 'connect', 'Complements to 100': 'comp100', 'Estimate answers': 'estimate',
    'Inverse operations': 'inverse', 'Make decisions': 'decide', 'Spot the pattern': 'pattern',
}

REVIEW = {'bonds': 'PK', 'addsub': 'K'}
DOMAIN_NAME = {'bonds': 'Number bonds', 'addsub': 'Addition and subtraction'}

GIRLS = ['Mariam', 'Fatima', 'Noor', 'Aisha', 'Salma']
BOYS = ['Ahmed', 'Khalid', 'Hamad', 'Omar', 'Yousef']
THINGS = ['stickers', 'beads', 'marbles', 'pencils', 'dates', 'shells']
MINUS = '−'
NBSP = '\u00a0'                                     # keeps a number sentence on one line ("70 − 10 =")


def skill_of(title, grade):
    if grade == 'G2' and title in G2_TITLES: return G2_TITLES[title]
    if grade == 'G3' and title in G3.TITLES: return G3.TITLES[title]
    if grade == 'G1' and title in G1.TITLES: return G1.TITLES[title]
    return 'later'                                   # Phase 2: the other grades


# ---------------------------------------------------------------- item helpers
def S(text, change=''):
    return {'text': text, 'change': change}


def spoken(p):
    return (p.replace(' = ?', ' equals what?').replace('? +', 'What plus').replace(' + ', ' plus ').replace(f' {MINUS} ', ' minus ')
            .replace(' =', ' equals').replace('?', '?'))


def mk(skill, grade, level, prompt, answer, pic='', calc=None, mistakes='', say='', stuck='', ell='', tier2='', steps=None, read=None):
    it = I.item(skill, grade, level, prompt, answer, pic, focus=bool(pic), read=read or spoken(prompt), mistakes=mistakes,
                say=say, stuck=stuck, calc=calc or {})
    it['teacher'].update(ell=ell, tier2=tier2)
    it['steps'] = steps or []
    if pic: it['min_h_mm'] = P.min_h_mm(pic)
    return it


def dig(v, unit=None):
    a = {'type': 'digits', 'value': f'{v:,}' if v >= 1000 else str(v)}
    if unit: a['unit'] = unit
    return a


def sgn(op): return '+' if op == '+' else MINUS


def name(rng):
    g = rng.random() < .5
    return rng.choice(GIRLS if g else BOYS), ('She' if g else 'He')


# ---------------------------------------------------------------- column numbers
def carries(a, b):
    """columns that exchange in a + b: 'o' (10 ones), 't' (10 tens)."""
    out, c = set(), 0
    for k, p in (('o', 1), ('t', 10), ('h', 100)):
        s = a // p % 10 + b // p % 10 + c
        c = 1 if s >= 10 else 0
        if c: out.add(k)
    return out


def borrows(a, b):
    """columns that need an exchange in a − b: 'o' (1 ten for 10 ones), 't' (1 hundred for 10 tens)."""
    out, br = set(), 0
    for k, p in (('o', 1), ('t', 10), ('h', 100)):
        x = a // p % 10 - br
        br = 1 if x < b // p % 10 else 0
        if br: out.add(k)
    return out


def rnd_n(rng, nd, lo=None, hi=None):
    lo = lo or 10 ** (nd - 1) + 1
    hi = hi or 10 ** nd - 1
    return rng.randint(lo, hi)


def pick_add(rng, nda, ndb, ex, top=999, alo=None, ahi=None, total_min=0):
    for _ in range(4000):
        a, b = rnd_n(rng, nda, alo, ahi), rnd_n(rng, ndb)
        if a + b > top or a + b < total_min or carries(a, b) != ex: continue
        if a % 10 == 0 or b % 10 == 0: continue
        return a, b
    raise RuntimeError(f'no numbers for {nda}+{ndb} {ex}')


def pick_sub(rng, nda, ndb, ex, alo=None, ahi=None):
    for _ in range(4000):
        a, b = rnd_n(rng, nda, alo, ahi), rnd_n(rng, ndb)
        if b >= a or borrows(a, b) != ex: continue
        if b % 10 == 0 or (a - b) < 10: continue
        return a, b
    raise RuntimeError(f'no numbers for {nda}-{ndb} {ex}')


def no_carry_sum(a, b):
    """the sum written column by column without exchanging (a common mistake)."""
    return int(''.join(str(a // p % 10 + b // p % 10) for p in (100, 10, 1) if a >= p or b >= p))


def small_from_big(a, b):
    """each column: the smaller digit from the bigger one (the common subtraction mistake)."""
    return int(''.join(str(abs(a // p % 10 - b // p % 10)) for p in (100, 10, 1) if a >= p))


PLACES = [(1, 'ones'), (10, 'tens'), (100, 'hundreds')]


def col_steps(a, b, op):
    out = [S('Line up the ones, tens and hundreds.', f'{a} {sgn(op)} {b}')]
    c = 0
    for p, nm in PLACES:
        if a < p and b < p and not c: break
        x, y = a // p % 10, b // p % 10
        if op == '+':
            s = x + y + c
            ch = f'{x} + {y}{" + 1" if c else ""} = {s}'
            if s >= 10 and p < 100: ch += f': write {s - 10}, exchange 1'
            out.append(S(f'Add the {nm}.' + (' Add the 1 we exchanged.' if c else ''), ch))
            c = 1 if s >= 10 else 0
        else:
            if a < p: break
            x -= c
            if x < y:
                out.append(S(f'Subtract the {nm}. {x} is less than {y}: exchange 1 {PLACES[PLACES.index((p, nm)) + 1][1][:-1]}.', f'{x + 10} {MINUS} {y} = {x + 10 - y}'))
                c = 1
            else:
                out.append(S(f'Subtract the {nm}.', f'{x} {MINUS} {y} = {x - y}'))
                c = 0
    r = a + b if op == '+' else a - b
    out.append(S(f'{a} {sgn(op)} {b} = {r}.', str(r)))
    return out


# ---------------------------------------------------------------- the lesson skills
COLUMN = {   # skill: (op, Core (nd a, nd b, exchanges), Support (nd a, nd b, exchanges, a range))
    'addnox': ('+', [(3, 3, set())], (2, 2, set(), None)),
    'addx10': ('+', [(3, 3, {'o'})], (2, 2, {'o'}, None)),
    'addx100': ('+', [(3, 3, {'t'}), (3, 3, {'o', 't'})], (2, 2, {'t'}, None)),
    'add23': ('+', [(3, 2, set()), (3, 2, {'o'}), (3, 2, {'t'}), (3, 2, {'o', 't'})], (3, 2, set(), (101, 199))),
    'subnox': ('-', [(3, 3, set())], (2, 2, set(), None)),
    'subx10': ('-', [(3, 3, {'o'})], (2, 2, {'o'}, None)),
    'subx100': ('-', [(3, 3, {'t'}), (3, 3, {'o', 't'})], (3, 2, {'t'}, (101, 199))),
    'sub23': ('-', [(3, 2, set()), (3, 2, {'o'}), (3, 2, {'t'})], (3, 2, set(), (101, 199))),
}


def column(skill, grade, level, rng):
    op, core, sup = COLUMN[skill]
    s = level == 'Support'
    if s:
        nda, ndb, ex, ar = sup
        alo, ahi = ar or (None, None)
    else:
        nda, ndb, ex = rng.choice(core); alo = ahi = None
    if op == '+':
        a, b = pick_add(rng, nda, ndb, ex, alo=alo, ahi=ahi, total_min=100 if skill == 'addx100' else 0)
        r = a + b
    else:
        a, b = pick_sub(rng, nda, ndb, ex, alo=alo, ahi=ahi)
        r = a - b
    calc = dict(a=a, b=b, op=op)
    pic = ''
    if s:
        if op == '+':
            pic = P.blocks_sum([a, b], '+', s=11 if a >= 100 else 12); calc['pic'] = 'total'
        elif not ex:
            pic = P.blocks(a, take=b, s=12 if a >= 100 else 13); calc['pic'] = 'total'
        else:
            pic = P.blocks(a, s=12 if a >= 100 else 13); calc['pic'] = 'start'
    story = not s and rng.random() < .3
    if story:
        nm, he = name(rng); th = rng.choice(THINGS)
        if op == '+':
            prompt = f'{nm} has {a} {th}. {he} gets {b} more. How many now?'
        else:
            prompt = f'{nm} has {a} {th}. {he} gives away {b}. How many are left?'
    else:
        prompt = f'{a} {sgn(op)} {b} ='
    if op == '+':
        wrong = no_carry_sum(a, b) if ex else r + 10
        mis = (f'{wrong:,}: wrote each column total and did not exchange.' if ex else
               f'{r + 10}: added 1 ten too many; {r - 1} or {r + 1}: a slip adding the ones.')
        say = 'Ones first. If the ones make 10 or more, exchange 10 ones for 1 ten.' if 'o' in ex else (
            'Ones, then tens. 10 tens make 1 hundred.' if 't' in ex else 'Add the ones, then the tens, then the hundreds.')
    else:
        wrong = small_from_big(a, b)
        mis = (f'{wrong}: took the smaller digit from the bigger one instead of exchanging.' if ex and wrong != r else
               f'{a + b}: added instead of subtracting; {r + 10} or {r - 10}: a slip in the tens.')
        say = 'Ones first. Not enough ones? Exchange 1 ten for 10 ones.' if 'o' in ex else (
            'Not enough tens? Exchange 1 hundred for 10 tens.' if 't' in ex else 'Subtract the ones, then the tens, then the hundreds.')
    stuck = ('Build both numbers with base 10 and join them; swap 10 ones for a rod.' if op == '+' else
             'Build only the first number with base 10. Take away; swap a rod for 10 cubes when you need to.')
    steps = col_steps(a, b, op)
    if story: steps.insert(0, S('More or fewer? ' + ('More come: add.' if op == '+' else 'Some go away: subtract.'), f'{a} {sgn(op)} {b}'))
    return mk(skill, grade, level, prompt, dig(r), pic, calc, mis, say, stuck,
              ell='Point to each column: "ones", "tens", "hundreds". Say "exchange" with the base 10 in your hand.',
              tier2='Place value chart and base 10 on the table. Write the numbers in the chart first.', steps=steps)


def as_place(skill, grade, level, rng):
    """add or subtract 1s, 10s or 100s: only one digit changes."""
    s = level == 'Support'
    p = {'as1': 1, 'as10': 10, 'as100': 100}[skill]
    op = '+' if rng.random() < .55 else '-'
    nm = {1: 'ones', 10: 'tens', 100: 'hundreds'}[p]
    if skill == 'as100' and s:
        x = rng.randint(2, 7)
        y = rng.randint(1, 9 - x) if op == '+' else rng.randint(1, x - 1)
        a, d = x * 100, y * 100
        pic = P.counters_sum([x, y]) if op == '+' else P.counters_sum([x], take=y)
    else:
        for _ in range(500):
            a = rnd_n(rng, 2 if s and p < 100 else 3)
            dg = a // p % 10
            if op == '+' and dg <= 7:
                d = rng.randint(1, 9 - dg) * p; break
            if op == '-' and dg >= 2 and (p < 100 or dg >= 2):
                d = rng.randint(1, dg - (1 if p == 100 else 0)) * p; break
        pic = (P.blocks(a, add=d) if op == '+' else P.blocks(a, take=d)) if s else ''
    r = a + d if op == '+' else a - d
    calc = dict(a=a, b=d, op=op)
    if pic: calc['pic'] = 'total'
    dg0, dg1 = a // p % 10, r // p % 10
    wp = {1: 10, 10: 100, 100: 1}[p]
    wrong = a + d // p * wp if op == '+' else a - d // p * wp
    return mk(skill, grade, level, f'{a} {sgn(op)} {d} =', dig(r), pic, calc,
              mistakes=f'{wrong}: changed the wrong digit (the {"tens" if p == 1 else "hundreds" if p == 10 else "ones"}).',
              say=f'Which digit changes? Only the {nm} digit.', stuck=f'Build {a} with base 10. {"Add" if op == "+" else "Take away"} {d // p} {nm[:-1] if d // p == 1 else nm}.',
              ell=f'Point to the {nm} digit: "This digit changes." Students repeat.',
              tier2='Base 10 on the table: build it, then add or take away the pieces.',
              steps=[S(f'Only the {nm} change.', f'{dg0} {sgn(op)} {d // p} = {dg1}'),
                     S('The other digits stay the same.', ''), S(f'{a} {sgn(op)} {d} = {r}.', str(r))])


def across(skill, grade, level, rng):
    """1s across a 10 or 10s across a 100, on a number line with 2 jumps."""
    s = level == 'Support'
    tens = skill in ('add10x', 'sub10x')
    add = skill in ('add1x', 'add10x')
    p = 10 if tens else 1
    big = 10 * p
    for _ in range(2000):
        if tens:
            a = (rng.randint(5, 9) * 10 if add else rng.randint(11, 19) * 10) if s else rng.randint(150, 880)
        else:
            a = rng.randint(24, 88) if s else rng.randint(121, 889)
        dg = a // p % 10
        if add:
            if dg < 3 or a // big % 10 == 9 and not tens: continue
            k = rng.randint(10 - dg + 1, 9)                # crosses the 10 (or the 100)
            if a + k * p > 999: continue
            first = (10 - dg) * p if not tens else (10 - dg) * p
        else:
            if dg < 1 or dg > 7 or a < big or (not tens and a // 10 % 10 == 0): continue
            k = rng.randint(dg + 1, 9)
            first = dg * p
        break
    d = k * p
    r = a + d if add else a - d
    mid = a + first if add else a - first
    op = '+' if add else '-'
    calc = dict(a=a, b=d, op=op)
    line = s or rng.random() < .5
    pic = ''
    if line:
        lab = s
        pic = P.jump_line([a, mid, r], [(a, mid, f'{sgn(op)}{first}' if lab else ''), (mid, r, f'{sgn(op)}{d - first}' if lab else '')],
                          unknown=r, tick=p)
        calc['line'] = [a, mid, r]
    if not tens and s and add and rng.random() < .5:
        pic = P.blocks(a, add=d); calc['pic'] = 'total'; calc.pop('line', None)
    tgt = 'the next 10' if not tens else 'past the hundred'
    unit = 'ones' if not tens else 'tens'
    wrong = (r - big if add else r + big)
    steps = [S(f'Jump to {tgt} first.' if add else ('Jump back to the 10 first.' if not tens else 'Jump back to the hundred first.'),
               f'{a} {sgn(op)} {first} = {mid}'),
             S(f'{d} is {first} and {d - first}.', f'{d} = {first} + {d - first}'),
             S(f'{sgn(op) if not add else "Add"} the rest.' if add else 'Take away the rest.', f'{mid} {sgn(op)} {d - first} = {r}'),
             S(f'{a} {sgn(op)} {d} = {r}.', str(r))]
    return mk(skill, grade, level, f'{a} {sgn(op)} {d} =', dig(r), pic, calc,
              mistakes=f'{wrong}: forgot that the {"tens" if not tens else "hundreds"} digit changes too.',
              say=(f'How far to the next {"10" if not tens else "hundred"}? Jump there first, then {"add" if add else "take"} the rest.'),
              stuck=('Number bonds to 10: how many to the next 10? Show it on a ten frame.' if not tens else
                     'Count in 10s on a number line: how many tens to get past the hundred?'),
              ell=f'Say with the student: "I {"add" if add else "take away"} {first} to get to {mid}. Then I {"add" if add else "take away"} {d - first} more."',
              tier2=f'A number line with every {"number" if not tens else "ten"} marked. Point and jump.', steps=steps)


def add4(skill, grade, level, rng):
    s = level == 'Support'
    for _ in range(4000):
        n = 3 if s else rng.choice([3, 4])
        nums = [rng.randint(11, 39 if s else 49) for _ in range(n)]
        if sum(nums) > 99: continue
        if s and sum(x % 10 for x in nums) > 9: continue
        if not s and sum(x % 10 for x in nums) < 10: continue
        if any(x % 10 == 0 for x in nums): continue
        break
    r = sum(nums)
    pic = P.blocks_sum(nums, '+', s=11) if s else ''
    calc = dict(nums=nums)
    if pic: calc['pic'] = 'total'
    t, o = sum(x // 10 for x in nums) * 10, sum(x % 10 for x in nums)
    return mk(skill, grade, level, ' + '.join(map(str, nums)) + ' =', dig(r), pic, calc,
              mistakes=f'{t + o % 10}: forgot the ten made by the ones.' if o >= 10 else f'{r - 10} or {r + 10}: miscounted the tens.',
              say='Add all the tens. Then add all the ones. Look for two ones that make 10.',
              stuck='Build each number with base 10. Put all the rods together, then all the cubes.',
              ell='Point and say: "tens", "ones", "in all". Students point with you.',
              tier2='Base 10 for each number. Count the rods in 10s, then the cubes.',
              steps=[S('Add the tens.', ' + '.join(str(x // 10 * 10) for x in nums) + f' = {t}'),
                     S('Add the ones.', ' + '.join(str(x % 10) for x in nums) + f' = {o}'),
                     S('Put them together.', f'{t} + {o} = {r}'), S(f'The total is {r}.', str(r))])


def bonds(skill, grade, level, rng):
    """a fact within 10 (bonds10) or within 20 (connect), used for tens or hundreds."""
    s = level == 'Support'
    add = rng.random() < .55
    for _ in range(500):
        if skill == 'bonds10':
            x, y = rng.randint(1, 8), rng.randint(1, 8)
            if x + y > (9 if not s else 9): continue
        else:
            x, y = rng.randint(3, 9), rng.randint(3, 9)
            if x + y <= 10: continue
        break
    w = x + y
    m = 10 if (s or skill == 'connect') else rng.choice([10, 100])
    tens_var = skill == 'connect' and not s and rng.random() < .35
    if add:
        fact, q, r = f'{x} + {y} = {w}', f'{x * m} + {y * m}', w * m
    else:
        fact, q, r = f'{w} {MINUS} {y} = {x}', f'{w * m} {MINUS} {y * m}', x * m
    pic, calc = '', dict(x=x, y=y, w=w, m=m, add=add)
    if s:
        pic = P.blocks_sum([x * m, y * m], '+', s=11) if add else P.rods(w, take=y, s=12)
        calc['pic'] = 'total'
    if tens_var:
        calc['tens'] = True
        a, b = (x, y) if add else (w, y)
        prompt = f'{a} tens {sgn("+" if add else "-")} {b} tens = ? tens'
        ans = dig(w if add else x, 'tens')
        steps = [S('Think of the fact.', fact), S('Tens work like ones.', f'{a} tens {sgn("+" if add else "-")} {b} tens = {w if add else x} tens'),
                 S(f'The answer is {w if add else x} tens.', str(w if add else x))]
        read = f'{a} tens {"plus" if add else "minus"} {b} tens equals how many tens?'
    else:
        prompt = f'Use {fact.replace(" ", NBSP)}. {(q + " =").replace(" ", NBSP)}'
        read = f'Use {fact}. {q} ='.replace(' + ', ' plus ').replace(f' {MINUS} ', ' minus ').replace(' =', ' equals')
        ans = dig(r)
        unit = 'tens' if m == 10 else 'hundreds'
        steps = [S('Find the fact you know.', fact),
                 S(f'Use it with {unit}.', f'{x if add else w} {unit} {sgn("+" if add else "-")} {y} {unit} = {r // m} {unit}'),
                 S(f'{q} = {r}.', str(r))]
    other = r * 10 if m == 10 else r // 10
    return mk(skill, grade, level, prompt, ans, pic, calc,
              mistakes=f'{w if add else x}: wrote the fact, not the {"tens" if m == 10 else "hundreds"}; {other}: one zero too many or too few.',
              say=f'You know {fact}. So {w if add else x} {"tens" if m == 10 else "hundreds"}.',
              stuck=f'Number bonds to 10 with a ten frame; then the same with rods{" or flats" if m == 100 else ""}.',
              ell=f'Hold up 1 rod: "1 ten". Say "{x} tens and {y} tens" with the student.' if add else f'Hold up rods: "{w} tens. Take away {y} tens."',
              tier2='Rods on the table: build the fact with tens.', steps=steps, read=read)


def comp100(skill, grade, level, rng):
    s = level == 'Support'
    if s:
        k = rng.choice([rng.randint(2, 8) * 10, rng.randint(12, 88)])
        if k % 10 in (0,) and rng.random() < .3: k += rng.randint(1, 4)
        pic = P.hundred_grid(k)
        r = 100 - k
        return mk(skill, grade, level, f'{k} squares are blue. How many are white?', dig(r), pic, dict(k=k, pic='grid'),
                  mistakes=f'{k}: counted the blue squares, not the white ones.',
                  say='100 squares in all. Count the white rows in 10s, then the white ones.',
                  stuck='Bonds to 10: the ones need a bond to make the next 10.', ell='Point: "blue", "white". "How many are white?"',
                  tier2='A hundred square: cover the blue part with paper and count the white.',
                  steps=[S('The grid has 100 squares.', '100'), S(f'{k} are blue. Count on to 100.', f'{k} + ? = 100'),
                         S(f'{k} + {r} = 100.', f'{r}'), S(f'{r} squares are white.', str(r))])
    k = rng.randint(11, 89)
    if k % 10 == 0: k += 3
    r = 100 - k
    use_bar = rng.random() < .5
    pic = P.bar(100, [(k, str(k)), (r, '?')]) if use_bar else ''
    calc = dict(k=k)
    if use_bar: calc['pic'] = 'bar'
    nt = (10 - k % 10) % 10
    return mk(skill, grade, level, f'{k} + ? = 100' if not use_bar else 'Find the missing part.', dig(r), pic, calc,
              read=f'{k} plus what equals 100?' if not use_bar else 'Find the missing part. The whole is 100.',
              mistakes=f'{(10 - k // 10) * 10 + 10 - k % 10}: made the tens 100 and the ones 10 (1 ten too many).',
              say=f'Jump to the next 10, then to 100.',
              stuck='Bonds to 10, then tens bonds to 100 (30 + 70).', ell='Say: "The whole is 100. One part is ___."',
              tier2='A hundred square or a number line 0 to 100: jump to the next 10, then to 100.',
              steps=[S('Jump to the next 10.', f'{k} + {nt} = {k + nt}'), S('Jump to 100.', f'{k + nt} + {100 - k - nt} = 100'),
                     S('Add the jumps.', f'{nt} + {100 - k - nt} = {r}'), S(f'The missing part is {r}.', str(r))])


def near(rng, lo_h, hi_h, unit=100):
    while True:
        h = rng.randint(lo_h, hi_h)
        off = rng.choice([-1, 1]) * rng.randint(1, unit // 4 if unit == 100 else 2) if unit == 100 else rng.choice([-2, -1, 1, 2])
        v = h * unit + off
        if v > unit: return v, h * unit


def estimate(skill, grade, level, rng):
    s = level == 'Support'
    add = rng.random() < .55
    unit = 10 if s else 100
    for _ in range(500):
        if s:
            a, ra = near(rng, 2, 8, 10); b, rb = near(rng, 1, 7, 10)
        else:
            a, ra = near(rng, 2, 7, 100); b, rb = near(rng, 1, 6, 100)
        if add and ra + rb > (90 if s else 900): continue
        if not add and ra <= rb: continue
        break
    r = ra + rb if add else ra - rb
    op = '+' if add else '-'
    calc = dict(a=a, b=b, op=op, unit=unit)
    pic = P.round_pair([a, b]) if s else ''
    if pic: calc['pic'] = 'arrows'
    steps = [S(f'Round {a} to the nearest {unit}.', f'{a} → {ra}'), S(f'Round {b} to the nearest {unit}.', f'{b} → {rb}'),
             S(f'{"Add" if add else "Subtract"} the round numbers.', f'{ra} {sgn(op)} {rb} = {r}'), S(f'The estimate is {r}.', str(r))]
    common = dict(say=f'Change each number to the nearest {unit}. Then work it out.',
                  stuck=f'Which {unit} is it closer to? Put it on a number line.',
                  ell='Say "about" with the student: "about 300". Point to the close number on the line.',
                  tier2=f'A number line marked in {unit}s: find each number, then the closest {unit}.', steps=steps)
    if not s and rng.random() < .4:
        opts = [r, r - 100, r + 100]
        if r - 100 <= 0: opts = [r, r + 100, r + 200]
        order = sorted(range(3), key=lambda i: rng.random())
        o2 = [f'{opts[i]:,}' for i in order]
        calc['choice'] = [opts[i] for i in order]
        return mk(skill, grade, level, f'Which is the best estimate for {a} {sgn(op)} {b}?',
                  {'type': 'choice', 'options': o2, 'right': o2.index(f'{r:,}')}, '', calc,
                  mistakes='The other two: rounded a number to the wrong hundred.', **common)
    return mk(skill, grade, level, f'Estimate {a} {sgn(op)} {b}. Round to the nearest {unit}.', dig(r), pic, calc,
              read=f'Estimate {a} {"plus" if add else "minus"} {b}. Round each number to the nearest {unit}.',
              mistakes=f'{a + b if add else a - b}: worked out the exact answer, not an estimate; {r + unit} or {r - unit}: rounded the wrong way.',
              **common)


def inverse(skill, grade, level, rng):
    s = level == 'Support'
    if s:
        for _ in range(500):
            c = rng.randint(3, 6) * 10 + rng.randint(0, 9)
            a = rng.randint(1, c // 10 - 1) * 10 + rng.randint(0, c % 10)
            if 10 <= a < c and c - a >= 10: break
        b = c - a
        pic = P.bar(c, [(a, str(a)), (b, '?')])
        return mk(skill, grade, level, f'{c} {MINUS} {a} =', dig(b), pic, dict(a=a, c=c, pic='bar'),
                  mistakes=f'{c + a}: added. The part is smaller than the whole.',
                  say='The whole is ' + str(c) + '. One part is ' + str(a) + '. Find the other part.',
                  stuck='Part-whole model with cubes: the parts make the whole.', ell='Point: "whole", "part". "The parts make the whole."',
                  tier2='Cubes on the bar model: build the whole, take the part away.',
                  steps=[S('The whole is on top.', str(c)), S('One part is known.', str(a)),
                         S('Whole take away the part.', f'{c} {MINUS} {a} = {b}'), S(f'The missing part is {b}.', str(b))])
    for _ in range(500):
        a, b = rng.randint(21, 69), rng.randint(12, 48)
        if a + b <= 99 and a != b and (a + b) % 10: break
    c = a + b
    v = rng.random()
    if v < .5:
        prompt, ans, calc = f'{a} + {b} = {c}. So {c} {MINUS} {b} =', a, dict(a=a, b=b, c=c, kind='fact')
        read = f'{a} plus {b} equals {c}. So {c} minus {b} equals what?'
        steps = [S('The numbers are a fact family.', f'{a}, {b}, {c}'), S('Subtraction undoes addition.', f'{c} {MINUS} {b}'),
                 S(f'{c} {MINUS} {b} = {a}.', str(a))]
        mis = f'{c + b}: added again; {b}: took away the wrong part.'
    else:
        prompt, ans, calc = f'? + {b} = {c}', a, dict(a=a, b=b, c=c, kind='missing')
        read = f'What plus {b} equals {c}?'
        steps = [S('Use the inverse: subtract.', f'{c} {MINUS} {b}'), S('Subtract the tens, then the ones.', f'{c} {MINUS} {b} = {a}'),
                 S('Check with addition.', f'{a} + {b} = {c}'), S(f'The missing number is {a}.', str(a))]
        mis = f'{c + b}: added the numbers it shows.'
    return mk(skill, grade, level, prompt, dig(ans), '', calc, mistakes=mis,
              say='Addition and subtraction undo each other. Use the inverse.',
              stuck='Fact families with a part-whole model: 2 parts and the whole.', ell='Say: "inverse means the opposite: add, then subtract."',
              tier2='A bar model: write the whole on top, the parts below.', steps=steps, read=read)


def decide(skill, grade, level, rng):
    s = level == 'Support'
    nm, he = name(rng)
    v = rng.random()
    if not s and v < .25:                                         # a quick way: + 20 − 1
        a = rng.randint(23, 69); k = rng.choice([1, 2, 3, 4]); b = k * 10 - 1
        add = rng.random() < .6
        if not add and a <= b + 5: a = b + rng.randint(12, 40)
        r = a + b if add else a - b
        op = '+' if add else '-'
        return mk(skill, grade, level, f'{a} {sgn(op)} {b} = ? Use a quick way.', dig(r), '', dict(a=a, b=b, op=op),
                  read=f'{a} {"plus" if add else "minus"} {b}. Use a quick way.',
                  mistakes=f'{a + k * 10 if add else a - k * 10}: did {sgn(op)} {k * 10} and forgot to {"take 1 back" if add else "add 1 back"}.',
                  say=f'{b} is close to {k * 10}. {"Add" if add else "Take away"} {k * 10}, then {"take away 1" if add else "add 1"}.',
                  stuck=f'A number line: jump {k * 10}, then 1 back.', ell=f'Say: "{b} is 1 less than {k * 10}."',
                  tier2='A hundred square: move down the tens, then 1 back.',
                  steps=[S(f'{b} is 1 less than {k * 10}.', f'{b} = {k * 10} {MINUS} 1'),
                         S(f'{"Add" if add else "Take away"} {k * 10}.', f'{a} {sgn(op)} {k * 10} = {a + k * 10 if add else a - k * 10}'),
                         S('Then 1 back.' if add else 'Then 1 forward.', f'{a + k * 10 if add else a - k * 10} {MINUS if add else "+"} 1 = {r}'),
                         S(f'{a} {sgn(op)} {b} = {r}.', str(r))])
    add = rng.random() < .5
    th = rng.choice(THINGS)
    lo, hi = (11, 29) if s else (24, 68)
    for _ in range(500):
        a, b = rng.randint(lo, hi), rng.randint(lo if add else 6, hi if add else 29 if s else 45)
        if add and a + b > (50 if s else 99): continue
        if not add and (b >= a - 5): continue
        break
    if add and s:
        story = f'{a} {th} and {b} more {th}.'
    else:
        story = rng.choice([f'{nm} has {a} {th}. {he} gets {b} more.', f'{nm} scores {a} points, then {b} points.'])
    if add:
        q = 'How many in all?' if 'points' not in story else 'What is the total?'
        r = a + b
        pic = P.bar('?', [(a, str(a)), (b, str(b))]) if s else ''
    else:
        story = f'{a} {th}. {b} are lost.' if s else rng.choice([f'{nm} has {a} {th}. {he} gives away {b}.', f'There are {a} {th}. {b} are lost.'])
        q = 'How many are left?'
        r = a - b
        pic = P.bar(a, [(b, str(b)), (r, '?')]) if s else ''
    op = '+' if add else '-'
    calc = dict(a=a, b=b, op=op)
    if pic: calc['pic'] = 'bar'
    common = dict(stuck='Act it out with cubes: more joins in (add) or some go away (subtract)?',
                  ell='Act it out: "gets more" (hands together), "gives away" (hand out). Then say + or −.',
                  tier2='Draw a bar model first: is the whole known or not?')
    if not s and v < .55:
        opts = [I.big('+', 44), I.big(MINUS, 44)]
        short = f'{a} {th}, then {b} more.' if add else f'{a} {th}. {b} are lost.'
        return mk(skill, grade, level, f'{short} Circle + or {MINUS}.', {'type': 'circle', 'options': opts, 'right': 0 if add else 1}, '',
                  dict(calc, circle=True), mistakes=f'{"−" if add else "+"}: did not think about more or fewer.',
                  say='Do we put together (add) or take away (subtract)?',
                  steps=[S('Read the story. ' + ('They join: Put together.' if add else 'Some go: Take away.'), ''),
                         S('Put together: add. Take away: subtract.', sgn(op)), S(f'Circle {sgn(op)}.', sgn(op))], **common)
    return mk(skill, grade, level, f'{story} {q}', dig(r), pic, calc,
              mistakes=f'{a - b if add else a + b}: {"subtracted" if add else "added"} instead of {"adding" if add else "subtracting"}.',
              say='Do we put together (add) or take away (subtract)?',
              steps=[S('Put together or take away? ' + ('Put together: add.' if add else 'Take away: subtract.'), f'{a} {sgn(op)} {b}'),
                     S(f'{"Add" if add else "Subtract"} the tens, then the ones.', f'{a} {sgn(op)} {b} = {r}'), S(f'The answer is {r}.', str(r))],
              **common)


def pattern(skill, grade, level, rng):
    s = level == 'Support'
    for _ in range(500):
        if s:
            p = rng.choice([1, 10]); k = rng.randint(1, 3); add = True
            a = rng.randint(21, 86)
        else:
            p = rng.choice([1, 10, 100]); k = rng.randint(1, 4); add = rng.random() < .6
            a = rng.randint(121, 879)
        dg = a // p % 10
        if add and dg + k > 9: continue
        if not add and dg - k < (1 if p == 100 else 0): continue
        break
    d = k * p
    op = '+' if add else '-'
    out = a + d if add else a - d
    nm = {1: 'ones', 10: 'tens', 100: 'hundreds'}[p]
    back = not s and rng.random() < .35
    if back:
        pic = P.machine('?', f'{sgn(op)} {d}', f'{out}')
        ans, prompt = a, f'{out} comes out. What number went in?'
        steps = [S('Work backwards: do the opposite.', f'{"−" if add else "+"} {d}'),
                 S(f'Only the {nm} digit changes.', f'{out} {"−" if add else "+"} {d} = {a}'), S(f'{a} went in.', str(a))]
        mis = f'{out + d if add else out - d}: did the same as the machine, not the opposite.'
    else:
        pic = P.machine(f'{a}', f'{sgn(op)} {d}', '?')
        ans, prompt = out, f'{a} goes in. What comes out?'
        steps = [S(f'The machine does {sgn(op)} {d}.', f'{sgn(op)} {d}'), S(f'Only the {nm} digit changes.', f'{a // p % 10} {sgn(op)} {k} = {out // p % 10}'),
                 S(f'{a} {sgn(op)} {d} = {out}.', str(out))]
        wp = {1: 10, 10: 100, 100: 1}[p]
        mis = f'{a + k * wp if add else a - k * wp}: changed the wrong digit.'
    return mk(skill, grade, level, prompt, dig(ans), pic, dict(a=a if not back else None, out=out if back else None, d=d, op=op, back=back), mistakes=mis,
              say=f'The machine {"adds" if add else "takes away"} {d}. Which digit changes?',
              stuck=f'Add and subtract {nm} with base 10 or a place value chart.', ell='Point: "in", "machine", "out".',
              tier2='A place value chart: put the number in, change one column.', steps=steps)


MAKERS = {'as1': as_place, 'as10': as_place, 'as100': as_place, 'add1x': across, 'sub1x': across, 'add10x': across,
          'sub10x': across, 'add4': add4, 'bonds10': bonds, 'connect': bonds, 'comp100': comp100, 'estimate': estimate,
          'inverse': inverse, 'decide': decide, 'pattern': pattern}


def make(skill, grade, level, rng, title=''):
    if grade == 'G3' and skill in G3.SKILLS: return G3.make(skill, grade, level, rng, title)
    if grade == 'G1' and skill in G1.SKILLS: return G1.make(skill, grade, level, rng, title)
    if grade != 'G2' or skill not in SKILLS or skill in G3.SKILLS or skill in G1.SKILLS: raise NotImplementedError(f'addsub {grade} {title!r}: Phase 2')
    if skill in COLUMN: return column(skill, grade, level, rng)
    return MAKERS[skill](skill, grade, level, rng)


# ---------------------------------------------------------------- long-term review (earlier grades)
def review(domain, grade, level, rng):
    s = level == 'Support'
    gi = I.G_ORDER.index(grade)
    if grade == 'G3': return G3.review(domain, grade, level, rng)
    if domain == 'bonds':
        if gi == 0:                                                   # PK: parts of 5 (Support) or 10, in all
            n = rng.randint(3, 5) if s else rng.randint(5, 10)
            a = rng.randint(1, n - 1); b = n - a
            return mk('rv_inall', grade, level, f'{a} red and {b} yellow. How many in all?', dig(n), P.frames(a, b, cell=40),
                      dict(a=a, b=b, pic='frames'), mistakes=f'{n - 1} or {n + 1}: missed a counter or counted one twice.',
                      say='Count the red. Count on the yellow.', stuck='Touch and count each counter, one at a time.',
                      ell='Point and say "red", "yellow", "in all". The student points too.', tier2='Real counters on a ten frame.',
                      steps=[S('Count the red.', str(a)), S('Count on the yellow.', f'{a + 1} … {n}'), S(f'{n} in all.', str(n))])
        if gi == 1 or (gi == 2 and s):                                # K: bonds to 10 (Support G1 too)
            a = rng.randint(1, 9)
            pic = P.frames(a, 0, cell=40)
            return mk('rv_bond10', grade, level, f'{a} + ? = 10', dig(10 - a), pic, dict(a=a, pic='frames10'), read=f'{a} plus what makes 10?',
                      mistakes=f'{a}: copied the number; {10 - a + 1}: counted a counter as empty.',
                      say='Count the empty boxes. They make 10 with the counters.', stuck='Ten frame: fill it to 10 with a second color.',
                      ell='Say "full" and "empty". "How many empty?"', tier2='A real ten frame and counters.',
                      steps=[S('Count the counters.', str(a)), S('Count the empty boxes.', str(10 - a)), S(f'{a} + {10 - a} = 10.', str(10 - a))])
        if gi == 2:                                                   # G1: bonds to 20, tens to 100
            if rng.random() < .5:
                a = rng.randint(11, 19)
                return mk('rv_bond', grade, level, f'{a} + ? = 20', dig(20 - a), '', dict(a=a, whole=20), read=f'{a} plus what makes 20?',
                          mistakes=f'{20 - a + 10}: used 30, not 20.', say=f'{a % 10} + ? = 10, so {a} + ? = 20.',
                          stuck='Bonds to 10 on a ten frame first.', ell='Say: "make 20".', tier2='Two ten frames: fill them to 20.',
                          steps=[S('Use a bond to 10.', f'{a % 10} + {10 - a % 10} = 10'), S(f'So {a} + {20 - a} = 20.', str(20 - a))])
            t = rng.randint(1, 9)
            return mk('rv_bond', grade, level, f'{t * 10} + ? = 100', dig(100 - t * 10), '', dict(a=t * 10, whole=100),
                      read=f'{t * 10} plus what makes 100?', mistakes=f'{10 - t}: wrote ones, not tens.',
                      say=f'{t} + {10 - t} = 10, so {t} tens + {10 - t} tens = 100.', stuck='Bonds to 10, then count rods in 10s to 100.',
                      ell='Say: "tens". Hold up rods.', tier2='Rods: count on in 10s to 100.',
                      steps=[S('Use a bond to 10.', f'{t} + {10 - t} = 10'), S('Tens: the same bond.', f'{t * 10} + {100 - t * 10} = 100'),
                             S(f'The answer is {100 - t * 10}.', str(100 - t * 10))])
        it = comp100('comp100', 'G2', level, rng)
        it['grade'] = grade
        return it
    if domain == 'addsub':
        if gi <= 1:                                                   # PK, K: within 10
            add = rng.random() < .55
            hi = 6 if s else 10
            if add:
                a = rng.randint(1, hi - 1); b = rng.randint(1, hi - a); r = a + b
            else:
                a = rng.randint(3, hi); b = rng.randint(1, a - 1); r = a - b
            pic = (P.frames(a, b, cell=40) if add else P.frames(a, 0, crossed=b, cell=40)) if s else ''
            op = '+' if add else '-'
            return mk('rv_fact', grade, level, f'{a} {sgn(op)} {b} =', dig(r), pic, dict(a=a, b=b, op=op, pic='total' if pic else ''),
                      mistakes=f'{r + 1} or {r - 1}: a counting slip.' + (f' {a + b}: added.' if not add else ''),
                      say='Count all of them.' if add else 'Take away. Count what is left.',
                      stuck='Counters on a ten frame: put together or take away.', ell=f'Say: "{"and" if add else "take away"}". Act it out.',
                      tier2='Real counters. Count with a finger on each one.',
                      steps=[S('Start with ' + str(a) + '.', str(a)), S(('Count on ' if add else 'Take away ') + str(b) + '.', f'{a} {sgn(op)} {b}'),
                             S(f'{a} {sgn(op)} {b} = {r}.', str(r))])
        if gi == 2:                                                   # G1: within 20; Core also 2-digit
            add = rng.random() < .55
            if not s and rng.random() < .4:
                if add:
                    a, b = pick_add(rng, 2, 2, set(), top=99)
                else:
                    a, b = pick_sub(rng, 2, 1, set())
                op = '+' if add else '-'
                r = a + b if add else a - b
                return mk('rv_fact', grade, level, f'{a} {sgn(op)} {b} =', dig(r), '', dict(a=a, b=b, op=op),
                          mistakes=f'{r + 10 if add else r - 10}: a slip in the tens.', say='Tens, then ones.',
                          stuck='Build it with base 10.', ell='Point: "tens", "ones".', tier2='Base 10 on the table.',
                          steps=col_steps(a, b, op))
            if add:
                a = rng.randint(5, 9); b = rng.randint(11 - a, 9); r = a + b
                pic = P.frames(a, b, cell=34) if s else ''
            else:
                a = rng.randint(11, 18); b = rng.randint(a - 9, 9); r = a - b
                pic = P.frames(a, 0, crossed=b, cell=34) if s else ''
            op = '+' if add else '-'
            if add:
                steps = [S(f'Make 10: {a} needs {10 - a}.', f'{a} + {10 - a} = 10'), S(f'{b} is {10 - a} and {b - 10 + a}.', f'{b} = {10 - a} + {b - 10 + a}'),
                         S(f'10 and {r - 10} more.', f'10 + {r - 10} = {r}')]
            else:
                steps = [S(f'Take {a - 10} to get to 10.', f'{a} {MINUS} {a - 10} = 10'), S(f'Take {b - a + 10} more.', f'10 {MINUS} {b - a + 10} = {r}'),
                         S(f'{a} {MINUS} {b} = {r}.', str(r))]
            return mk('rv_fact', grade, level, f'{a} {sgn(op)} {b} =', dig(r), pic, dict(a=a, b=b, op=op, pic='total' if pic else ''),
                      mistakes=f'{r - 1} or {r + 1}: counted on or back by one too many or too few.',
                      say='Make 10 first.' if add else 'Take away to 10 first.', stuck='Two ten frames: fill the first one to 10.',
                      ell='Say: "make 10".', tier2='Two ten frames and counters.', steps=steps)
        it = column(rng.choice(['addnox', 'addx10', 'subnox', 'subx10']), 'G2', level, rng)
        it['grade'] = grade
        return it
    raise ValueError(domain)


# ---------------------------------------------------------------- solve: recompute from calc (and the picture)
def _fmt(v): return f'{v:,}' if v >= 1000 else str(v)


def solve(it):
    if it['skill'] in G3.SOLVES: return G3.solve(it)
    if it['skill'] in G1.SOLVES: return G1.solve(it)
    c, sk, pic = it['calc'], it['skill'], it.get('picture', '')
    kind = c.get('pic')
    if kind == 'total':                       # the picture shows the answer: count the pieces that are not crossed out
        return _fmt(P.count_value(pic))
    if kind == 'start':                       # the picture shows the first number only
        if P.count_value(pic) != c['a']: raise ValueError('picture does not show the first number')
    if kind == 'grid':
        shaded, white = P.count_squares(pic)
        if shaded != c['k']: raise ValueError('grid shading')
        return _fmt(white)
    if kind == 'frames':
        red, yel = P.count_colors(pic); return _fmt(red + yel)
    if kind == 'frames10':
        red, yel = P.count_colors(pic); return _fmt(10 - red)
    if kind == 'bar':
        import re
        whole = re.search(r'data-whole="([^"]+)"', pic).group(1)
        parts = re.findall(r'data-part="([^"]+)"', pic)
        known = [int(x.replace(',', '')) for x in parts if x != '?']
        if whole == '?': return _fmt(sum(known))
        return _fmt(int(whole.replace(',', '')) - sum(known))
    if sk in COLUMN or sk in ('as1', 'as10', 'as100', 'add1x', 'sub1x', 'add10x', 'sub10x', 'rv_fact'):
        a, b = c['a'], c['b']
        return _fmt(a + b if c['op'] == '+' else a - b)
    if sk == 'add4': return _fmt(sum(c['nums']))
    if sk in ('bonds10', 'connect'):
        x, y, m = c['x'], c['y'], c['m']
        v = x + y if c['add'] else c['w'] - y
        return _fmt(v if c.get('tens') else v * m)
    if sk == 'comp100': return _fmt(100 - c['k'])
    if sk == 'estimate':
        u = c['unit']
        rd = lambda v: (v + u // 2) // u * u
        r = rd(c['a']) + rd(c['b']) if c['op'] == '+' else rd(c['a']) - rd(c['b'])
        if 'choice' in c: return c['choice'].index(r)
        return _fmt(r)
    if sk == 'inverse': return _fmt(c['c'] - c['b'])
    if sk == 'decide':
        if c.get('circle'): return 0 if c['op'] == '+' else 1
        return _fmt(c['a'] + c['b'] if c['op'] == '+' else c['a'] - c['b'])
    if sk == 'pattern':
        if c['back']: return _fmt(c['out'] - c['d'] if c['op'] == '+' else c['out'] + c['d'])
        return _fmt(c['a'] + c['d'] if c['op'] == '+' else c['a'] - c['d'])
    if sk == 'rv_bond': return _fmt(c['whole'] - c['a'])
    raise KeyError(sk)


# ---------------------------------------------------------------- Grade 3 (Phase 2): its own module, loaded last
from . import addsub_g3 as G3  # noqa: E402
from . import addsub_g1 as G1  # noqa: E402

SKILLS.update(G3.SKILLS)
SKILLS.update(G1.SKILLS)
