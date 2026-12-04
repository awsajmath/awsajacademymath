"""Addition and Subtraction bank, Grade 3 lessons (warmups-all, Phase 2). addsub.py calls make, review and solve here
for its G3 skills; the contract is in bank/__init__.py.

Each G3 lesson has its own skill, following the lesson's own method and numbers (lessons/_kit/defs/g3_*.py): one
digit changes when adding 1s, 10s, 100s or 1,000s (or a jump split past the next 100 or 1,000); column addition and
subtraction with no exchange (4-digit), one exchange and more than one exchange (mostly 3-digit, as in the lessons,
with some 4-digit on Core, CCSS 3.NBT.2); efficient subtraction (count on, subtract 1 from both, take 2,000 then add
1); estimates to the nearest 100 or 1,000 (3.OA.8); checking with the inverse or an estimate; word problems within
1,000 with a bar model (3.OA.8); subtracting a fraction from a whole amount (2 − 3/5).

Core uses the lesson's numbers and a picture only where the lesson's question has one. Support uses smaller numbers,
fewer words and a picture that shows the numbers: a place value chart with counters (new ones blue, ones taken away
crossed out), a number line with labeled jumps, a bar model, number lines for rounding, fraction bars.

Long-term review of Grade 3 content: 'bonds' (complements to 1,000) and 'addsub' (the G3 column skills).
Numbers, words and drawings are our own (addsub_pics.py).
"""
import re

from .. import items as I
from . import addsub as A
from . import addsub_pics as P

S, mk, sgn, MINUS, NBSP = A.S, A.mk, A.sgn, A.MINUS, A.NBSP

SKILLS = {
    'g3pv': 'add or subtract 1s, 10s, 100s or 1,000s (6,347 + 2,000; 4,745 + 500)',
    'g3addnox': 'add up to two 4-digit numbers, no exchange (2,151 + 4,312)',
    'g3add1x': 'add two numbers with one exchange (346 + 528)',
    'g3addxx': 'add two numbers with more than one exchange (357 + 465)',
    'g3subnox': 'subtract two 4-digit numbers, no exchange (5,647 − 2,406)',
    'g3sub1x': 'subtract two numbers with one exchange (472 − 238)',
    'g3subxx': 'subtract two 3-digit numbers with more than one exchange (402 − 119)',
    'g3eff': 'efficient subtraction: count on, subtract 1 from both, or take 2,000 then add 1',
    'g3est': 'estimate: round to the nearest 100 or 1,000, then add or subtract',
    'g3check': 'check an addition or subtraction with the inverse',
    'g3word': 'a word problem within 1,000 with a bar model',
    'g3fracwhole': 'subtract a fraction from a whole amount (2 − 3/5)',
}

TITLES = {
    'Add and subtract 1s, 10s, 100s and 1,000s': 'g3pv',
    'Add up to two 4-digit numbers - no exchange': 'g3addnox',
    'Add two 4-digit numbers - one exchange': 'g3add1x',
    'Add two 4-digit numbers - more than one exchange': 'g3addxx',
    'Subtract two 4-digit numbers - no exchange': 'g3subnox',
    'Subtract two 4-digit numbers - one exchange': 'g3sub1x',
    'Subtract two 3-digit numbers - more than one exchange': 'g3subxx',
    'Subtract two 4-digit numbers - more than one exchange': 'g3subxx',
    'Efficient subtraction': 'g3eff',
    'Estimate answers': 'g3est',
    'Checking strategies': 'g3check',
    'Solve addition and subtraction word problems within 1,000 using bar models': 'g3word',
    'Subtract from whole amounts': 'g3fracwhole',
}

SOLVES = set(SKILLS) | {'rv_comp1000'}

NAMES = A.GIRLS + A.BOYS
PL = [(1, 'ones', 'one'), (10, 'tens', 'ten'), (100, 'hundreds', 'hundred'), (1000, 'thousands', 'thousand')]
PLACE = {p: nm for p, nm, _ in PL}
FRAC_NAME = {2: ('half', 'halves'), 3: ('third', 'thirds'), 4: ('fourth', 'fourths'), 5: ('fifth', 'fifths'),
             6: ('sixth', 'sixths'), 8: ('eighth', 'eighths'), 10: ('tenth', 'tenths')}


def f(v): return f'{v:,}'


def dg(v): return {'type': 'digits', 'value': f(v)}


def dgt(v, p): return v // p % 10


def ns(t): return t.replace(' ', NBSP)        # keep a number sentence on one line


# ---------------------------------------------------------------- column numbers (up to 4 digits)
def carries(a, b):
    """columns that exchange in a + b: 'o' (10 ones), 't' (10 tens), 'h' (10 hundreds), 'th' (10 thousands)."""
    out, c = set(), 0
    for k, p in (('o', 1), ('t', 10), ('h', 100), ('th', 1000)):
        c = 1 if dgt(a, p) + dgt(b, p) + c >= 10 else 0
        if c: out.add(k)
    return out


def borrows(a, b):
    """columns of a − b that need an exchange: 'o' (a ten for 10 ones), 't' (a hundred for 10 tens), 'h'."""
    out, br = set(), 0
    for k, p in (('o', 1), ('t', 10), ('h', 100), ('th', 1000)):
        br = 1 if dgt(a, p) - br < dgt(b, p) else 0
        if br: out.add(k)
    return out


def rng_nd(nd): return (10 ** (nd - 1) + 1, 10 ** nd - 1)


def pick(rng, op, nda, ndb, ex, ar=None, br=None, maxcol=None, zero=False):
    """numbers for a column question with exactly the exchanges `ex`. maxcol: the most counters in a column of the
    Support chart (the digits of a and b in that column added). zero: a has 0 tens (402, 500), as in the lesson."""
    alo, ahi = ar or rng_nd(nda)
    blo, bhi = br or rng_nd(ndb)
    for _ in range(8000):
        if zero:
            a = rng.randint(max(2, alo // 100), ahi // 100) * 100 + rng.choice([0, rng.randint(1, 9)])
        else:
            a = rng.randint(alo, ahi)
        b = rng.randint(blo, bhi)
        if b % 10 == 0 or (a % 10 == 0 and not zero): continue
        if op == '+':
            if a + b > (999 if max(nda, ndb) == 3 else 9999) or carries(a, b) != ex: continue
            if maxcol and any(dgt(a, p) + dgt(b, p) > maxcol for p in (1, 10, 100, 1000)): continue
        else:
            if b >= a or a - b < 10 or borrows(a, b) != ex: continue
            if not zero and ex and dgt(a, 10) == 0: continue
        return a, b
    raise RuntimeError(f'addsub G3: no numbers for {op} {nda},{ndb} {ex}')


def col_steps(a, b, op):
    out = [S('Line up the digits: ones under ones.', f'{f(a)} {sgn(op)} {f(b)}')]
    c = 0
    for i, (p, nm, _) in enumerate(PL):
        if a < p and b < p and not c: break
        x, y = dgt(a, p), dgt(b, p)
        nxt = PL[i + 1][2] if i + 1 < len(PL) else 'ten thousand'
        if op == '+':
            s = x + y + c
            ch = f'{x} + {y}{" + 1" if c else ""} = {s}'
            if s >= 10 and (a + b) >= 10 * p: ch += f': write {s - 10}, exchange 10 {nm} for 1 {nxt}'
            out.append(S(f'Add the {nm}.' + (' Add the 1 we exchanged.' if c else ''), ch))
            c = 1 if s >= 10 else 0
        else:
            if a < p: break
            x -= c
            if x < y:
                lead = f'No {nm} left' if x < 0 else f'{x} is less than {y}'
                if i + 2 < len(PL) and dgt(a, PL[i + 1][0]) == 0 and a >= PL[i + 2][0]:
                    lead += f'. There are 0 {PL[i + 1][1]}, so first exchange 1 {PL[i + 2][2]} for 10 {PL[i + 1][1]}'
                out.append(S(f'Subtract the {nm}. {lead}: exchange 1 {nxt} for 10 {nm}.', f'{x + 10} {MINUS} {y} = {x + 10 - y}'))
                c = 1
            else:
                out.append(S(f'Subtract the {nm}.', f'{x} {MINUS} {y} = {x - y}'))
                c = 0
    r = a + b if op == '+' else a - b
    out.append(S(f'{f(a)} {sgn(op)} {f(b)} = {f(r)}.', f(r)))
    return out


def no_carry_sum(a, b):
    return int(''.join(str(dgt(a, p) + dgt(b, p)) for p in (1000, 100, 10, 1) if a >= p or b >= p))


def small_from_big(a, b):
    return int(''.join(str(abs(dgt(a, p) - dgt(b, p))) for p in (1000, 100, 10, 1) if a >= p))


CONTEXTS = [  # (place, things, add verb, take verb)
    ('A library', 'books', 'buys', 'gives away'), ('A shop', 'bottles of water', 'gets', 'sells'),
    ('A farm', 'eggs', 'gets', 'sells'), ('A school', 'pencils', 'buys', 'gives out'),
    ('A mall', 'lights', 'puts up', 'takes down'), ('A bakery', 'bread rolls', 'makes', 'sells'),
]

COLUMN = {   # skill: (op, Core [(nd a, nd b, exchanges, zero)], Support (nd a, nd b, [exchanges], a range, b range, maxcol))
    'g3addnox': ('+', [(4, 4, set(), 0), (4, 3, set(), 0)], (4, 3, [set()], (1001, 3999), None, 9)),
    'g3add1x': ('+', [(3, 3, {'o'}, 0), (3, 3, {'t'}, 0), (4, 4, {'o'}, 0), (4, 4, {'t'}, 0), (4, 4, {'h'}, 0), (4, 3, {'o'}, 0)],
                (3, 3, [{'o'}, {'t'}], (101, 499), (101, 499), 12)),
    'g3addxx': ('+', [(3, 3, {'o', 't'}, 0), (3, 3, {'o', 't'}, 0), (3, 2, {'o', 't'}, 0), (4, 4, {'o', 't'}, 0),
                      (4, 4, {'t', 'h'}, 0), (4, 3, {'o', 't', 'h'}, 0)],
                (3, 2, [{'o', 't'}], (101, 599), (11, 99), 12)),
    'g3subnox': ('-', [(4, 4, set(), 0), (4, 3, set(), 0)], (4, 3, [set()], (1001, 4999), None, None)),
    'g3sub1x': ('-', [(3, 3, {'o'}, 0), (3, 3, {'t'}, 0), (3, 2, {'o'}, 0), (4, 4, {'o'}, 0), (4, 4, {'h'}, 0)],
                (3, 2, [{'o'}, {'t'}], (101, 599), (11, 99), None)),
    'g3subxx': ('-', [(3, 3, {'o', 't'}, 0), (3, 3, {'o', 't'}, 1), (3, 3, {'o', 't'}, 1)],
                (3, 3, [{'o', 't'}], (201, 599), (101, 399), None)),
}


def column(skill, grade, level, rng):
    op, core, sup = COLUMN[skill]
    s = level == 'Support'
    if s:
        nda, ndb, exs, ar, br, maxcol = sup
        ex, zero = rng.choice(exs), 0
        a, b = pick(rng, op, nda, ndb, ex, ar, br, maxcol)
    else:
        nda, ndb, ex, zero = rng.choice(core)
        a, b = pick(rng, op, nda, ndb, ex, zero=bool(zero))
    r = a + b if op == '+' else a - b
    calc = dict(a=a, b=b, op=op)
    pic = ''
    if s:
        if op == '+':
            pic = P.pv_chart(a, add=b); calc['pic'] = 'total'
        elif not ex:
            pic = P.pv_chart(a, take=b); calc['pic'] = 'total'
        else:
            pic = P.pv_chart(a); calc['pic'] = 'start'
    story = not s and rng.random() < .3
    if story:
        place, th, more, less = rng.choice(CONTEXTS)
        prompt = (f'{place} has {f(a)} {th}. It {more} {f(b)} more. How many {th} now?' if op == '+' else
                  f'{place} has {f(a)} {th}. It {less} {f(b)}. How many {th} are left?')
    else:
        prompt = f'{f(a)} {sgn(op)} {f(b)} ='
    if op == '+':
        wrong = no_carry_sum(a, b) if ex else r + 10
        mis = (f'{f(wrong)}: wrote each column total and did not exchange.' if ex else
               f'{f(a + 10 * b)}: did not line up the ones; {f(r + 10)}: added 1 ten too many.' if b < 1000 else
               f'{f(r + 10)}: added 1 ten too many; {f(r - 1)} or {f(r + 1)}: a slip adding the ones.')
        say = ('Ones first. 10 or more in a column? Exchange 10 for 1 in the next column.' if ex else
               'Line up the digits. Add the ones, tens, hundreds, then thousands.')
        stuck = 'Make both numbers with place value counters. Join each column. Swap 10 counters for 1 in the next column.'
    else:
        wrong = small_from_big(a, b)
        mis = (f'{f(wrong)}: took the smaller digit from the bigger one instead of exchanging.' if ex and wrong != r else
               f'{f(a + b)}: added instead of subtracting; {f(r + 10)} or {f(r - 10)}: a slip in the tens.')
        say = ('Ones first. Not enough? Exchange 1 from the next column for 10.' if ex else
               'Line up the digits. Subtract the ones, tens, hundreds, then thousands.')
        stuck = 'Make only the first number with place value counters. Take away. Swap 1 counter for 10 when you need more.'
    if zero and op == '-':
        say = 'No tens? Exchange 1 hundred for 10 tens first. Then exchange 1 ten for 10 ones.'
    steps = col_steps(a, b, op)
    if story: steps.insert(0, S('More or fewer? ' + ('More come: add.' if op == '+' else 'Some go: subtract.'), f'{f(a)} {sgn(op)} {f(b)}'))
    return mk(skill, grade, level, prompt, dg(r), pic, calc, mis, say, stuck,
              ell='Point to each column: "ones", "tens", "hundreds", "thousands". Say "exchange" with the counters in your hand.',
              tier2='Place value chart and counters on the table. Write the numbers in the chart first.', steps=steps)


# ---------------------------------------------------------------- add or subtract 1s, 10s, 100s, 1,000s
def pv(skill, grade, level, rng):
    s = level == 'Support'
    op = '+' if rng.random() < .55 else '-'
    v = rng.random()
    cross = not s and .2 <= v < .42
    missing = not s and v < .2
    for _ in range(4000):
        if s:
            a = rng.randint(1, 4) * 1000 + rng.randint(0, 5) * 100 + rng.randint(0, 5) * 10 + rng.randint(1, 5)
            p = rng.choice([1, 10, 100, 1000])
            k = rng.randint(1, 3)
        else:
            a = rng.randint(1011, 8989)
            p = rng.choice([10, 100]) if cross else rng.choice([1, 10, 100, 1000])
            k = rng.randint(1, 8)
        x = dgt(a, p)
        if cross:
            ok = x + k >= 10 if op == '+' else x < k
        else:
            ok = x + k <= 9 if op == '+' else x >= k
        d = k * p
        r = a + d if op == '+' else a - d
        if ok and 1000 <= r <= 9999: break
    nm = PLACE[p]
    calc = dict(a=a, b=d, op=op)
    pic = ''
    if s:
        pic = P.pv_chart(a, add=d) if op == '+' else P.pv_chart(a, take=d)
        calc['pic'] = 'total'
    if missing:
        calc = dict(a=a, r=r, op=op, missing=True)
        prompt = ns(f'{f(a)} {sgn(op)} ? = {f(r)}')
        read = f'{f(a)} {"plus" if op == "+" else "minus"} what equals {f(r)}?'
        ans = d
        steps = [S('Which digit changes?', f'the {nm}'), S(f'It changes by {k}. That is {k} {nm}.', f'{k} {nm} = {f(d)}'),
                 S(f'{f(a)} {sgn(op)} {f(d)} = {f(r)}.', f(d))]
        mis = f'{k}: wrote the digit, not {k} {nm}; {f(r)}: copied the answer.'
    else:
        prompt, read, ans = f'{f(a)} {sgn(op)} {f(d)} =', None, r
        if cross:
            nxt = p * 10
            first = (10 - x) * p if op == '+' else x * p
            mid = a + first if op == '+' else a - first
            steps = [S(f'Split the jump: to the next {f(nxt)} first.' if op == '+' else f'Split the jump: back to the {f(nxt)} first.',
                       f'{f(a)} {sgn(op)} {f(first)} = {f(mid)}'),
                     S('Then the rest.', f'{f(mid)} {sgn(op)} {f(d - first)} = {f(r)}'), S(f'{f(a)} {sgn(op)} {f(d)} = {f(r)}.', f(r))]
            mis = f'{f(r - 10 * p if op == "+" else r + 10 * p)}: forgot that the {PLACE[nxt]} digit changes too.'
        else:
            steps = [S(f'Only the {nm} change.', f'{x} {sgn(op)} {k} = {dgt(r, p)}'), S('The other digits stay the same.', ''),
                     S(f'{f(a)} {sgn(op)} {f(d)} = {f(r)}.', f(r))]
            wp = {1: 10, 10: 100, 100: 1000, 1000: 1}[p]
            w = a + k * wp if op == '+' else a - k * wp
            mis = f'{f(w)}: changed the wrong digit.' if 0 < w else 'Changed the wrong digit.'
    return mk(skill, grade, level, prompt, dg(ans), pic, calc, read=read or A.spoken(prompt), mistakes=mis,
              say=f'Which place? The {nm}. Which digits change?',
              stuck=f'Make {f(a)} with place value counters. {"Add" if op == "+" else "Take away"} {k} {nm if k > 1 else nm[:-1]}.',
              ell=f'Point to the {nm} column: "{nm}". Students point and repeat.',
              tier2='Place value chart and counters: change one column, then read the number.', steps=steps)


# ---------------------------------------------------------------- efficient subtraction
def efficient(skill, grade, level, rng):
    s = level == 'Support'
    v = rng.random()
    common = dict(ell='Say "close", "count on", "the same difference" with the student. Point to the jumps.',
                  tier2='A number line: mark both numbers, then count on with jumps.')
    if s or v < .38:                                            # count on from the smaller number
        if s:
            T = rng.randint(2, 9) * 100; x, y = rng.randint(1, 6), rng.randint(1, 6)
        else:
            T = rng.randint(2, 9) * (1000 if rng.random() < .7 else 100); x, y = rng.randint(1, 9), rng.randint(2, 14)
        a, b = T + x, T - y
        calc = dict(a=a, b=b, op='-')
        pic = ''
        if s or rng.random() < .4:
            pic = P.jump_line([b, T, a], [(b, T, f'+{y}' if s else ''), (T, a, f'+{x}' if s else '')], tick=1)
        prompt = f'Count on from {f(b)}. Find {f(a)} {MINUS} {f(b)}.' if s else f'Find {f(a)} {MINUS} {f(b)}. Count on from {f(b)}.'
        return mk(skill, grade, level, prompt, dg(a - b), pic, calc,
                  mistakes=f'{f(small_from_big(a, b))}: subtracted in columns and did not exchange; {x} or {y}: only one jump.',
                  say=f'The numbers are close. Count on from {f(b)} to {f(T)}, then to {f(a)}.',
                  stuck='Draw a number line. Jump to the round number, then to the end. Add the jumps.',
                  steps=[S(f'Jump to {f(T)}.', f'{f(b)} + {y} = {f(T)}'), S(f'Jump to {f(a)}.', f'{f(T)} + {x} = {f(a)}'),
                         S('Add the jumps.', f'{y} + {x} = {x + y}'), S(f'{f(a)} {MINUS} {f(b)} = {x + y}.', str(x + y))], **common)
    if v < .7:                                                  # a whole thousand (or hundred): subtract 1 from both
        th = rng.random() < .7
        a = rng.randint(3, 9) * (1000 if th else 100)
        for _ in range(500):
            b = rng.randint(1101 if th else 111, a - (300 if th else 60))
            if b % 10 and dgt(b, 10) and (not th or dgt(b, 100)): break
        r = a - b
        return mk(skill, grade, level, f'Find {f(a)} {MINUS} {f(b)}. Subtract 1 from both numbers first.', dg(r), '',
                  dict(a=a, b=b, op='-'),
                  mistakes=f'{f(small_from_big(a, b))}: took the smaller digit from the bigger one; {f(r - 1)} or {f(r + 1)}: changed only one number.',
                  say=f'{f(a)} {MINUS} {f(b)} has the same difference as {f(a - 1)} {MINUS} {f(b - 1)}. No exchange now.',
                  stuck='Cube towers: take 1 cube off both. The difference stays the same.',
                  steps=[S('Subtract 1 from both numbers.', f'{f(a - 1)} {MINUS} {f(b - 1)}'), S('No exchange: subtract each column.', f'{f(a - 1)} {MINUS} {f(b - 1)} = {f(r)}'),
                         S(f'{f(a)} {MINUS} {f(b)} = {f(r)}.', f(r))], **common)
    m = rng.choice([99, 199, 999, 1999, 2999])                  # take a round number, then add 1 back
    lo = m + (400 if m < 1000 else 900)
    a = rng.randint(max(lo, 1200), 9800)
    while a % 10 == 0: a += 1
    r = a - m
    return mk(skill, grade, level, f'Find {f(a)} {MINUS} {f(m)}. Subtract {f(m + 1)}. Then add 1.', dg(r), '', dict(a=a, b=m, op='-'),
              mistakes=f'{f(r - 1)}: subtracted {f(m + 1)} and forgot to add 1 back; {f(r - 2)}: took 1 away instead.',
              say=f'{f(m)} is 1 less than {f(m + 1)}. Take away {f(m + 1)}: you took 1 too many, so add 1 back.',
              stuck=f'A number line: jump back {f(m + 1)}, then 1 forward.',
              steps=[S(f'Subtract {f(m + 1)}.', f'{f(a)} {MINUS} {f(m + 1)} = {f(a - m - 1)}'), S('Add 1 back.', f'{f(a - m - 1)} + 1 = {f(r)}'),
                     S(f'{f(a)} {MINUS} {f(m)} = {f(r)}.', f(r))], **common)


# ---------------------------------------------------------------- estimate
def near(rng, lo_h, hi_h, unit):
    while True:
        h = rng.randint(lo_h, hi_h)
        off = rng.choice([-1, 1]) * rng.randint(unit // 20, unit * 2 // 5)
        v = h * unit + off
        if v % 10 and v > unit: return v, h * unit


def rnd(v, u): return (v + u // 2) // u * u


def estimate(skill, grade, level, rng):
    s = level == 'Support'
    add = rng.random() < .55
    v = rng.random()
    unit = 1000 if (not s and (v < .4 or (v >= .65 and rng.random() < .5))) else 100
    for _ in range(500):
        a, ra = near(rng, 2, 8, unit); b, rb = near(rng, 1, 6, unit)
        if add and ra + rb > 9 * unit: continue
        if not add and ra <= rb: continue
        break
    op = '+' if add else '-'
    r = ra + rb if add else ra - rb
    calc = dict(a=a, b=b, op=op, unit=unit)
    pic = ''
    if s:
        pic = P.round_pair([a, b], unit=100); calc['pic'] = 'arrows'
    steps = [S(f'Round {f(a)} to the nearest {f(unit)}.', f'{f(a)} → {f(ra)}'), S(f'Round {f(b)} to the nearest {f(unit)}.', f'{f(b)} → {f(rb)}'),
             S(f'{"Add" if add else "Subtract"} the round numbers.', f'{f(ra)} {sgn(op)} {f(rb)} = {f(r)}'), S(f'The estimate is {f(r)}.', f(r))]
    common = dict(say=f'Round each number to the nearest {f(unit)}. Then work it out.',
                  stuck=f'Which {f(unit)} is it closer to? Find it on a number line.',
                  ell='Say "about" with the student: "about 600". Point to the closer number on the line.',
                  tier2=f'A number line marked in {f(unit)}s: find each number, then the closer {f(unit)}.', steps=steps)
    if not s and v >= .65:
        opts = [r - unit, r, r + unit] if r - unit > 0 else [r, r + unit, r + 2 * unit]
        order = sorted(range(3), key=lambda i: rng.random())
        calc['choice'] = [opts[i] for i in order]
        o2 = [f(x) for x in calc['choice']]
        return mk(skill, grade, level, f'Which is the best estimate for {f(a)} {sgn(op)} {f(b)}?',
                  {'type': 'choice', 'options': o2, 'right': o2.index(f(r))}, '', calc,
                  mistakes=f'The other two: rounded a number to the wrong {f(unit)}.', **common)
    return mk(skill, grade, level, f'Estimate {f(a)} {sgn(op)} {f(b)}. Round to the nearest {f(unit)}.', dg(r), pic, calc,
              read=f'Estimate {f(a)} {"plus" if add else "minus"} {f(b)}. Round each number to the nearest {f(unit)}.',
              mistakes=f'{f(a + b if add else a - b)}: worked out the exact answer, not an estimate; {f(r + unit)} or {f(r - unit)}: rounded the wrong way.',
              **common)


# ---------------------------------------------------------------- checking strategies
def check(skill, grade, level, rng):
    s = level == 'Support'
    common = dict(ell='Say "check" and "inverse": "Add, then subtract to check."',
                  tier2='A bar model: the whole on top, the 2 parts below. Read the facts from it.')
    if s:
        for _ in range(500):
            a, b = rng.randint(120, 480), rng.randint(110, 450)
            if a + b <= 999 and a % 10 and b % 10 and abs(a - b) > 40 and min(a, b) >= .3 * (a + b): break
        c = a + b
        pic = P.bar(c, [(a, '?'), (b, str(b))])
        return mk(skill, grade, level, f'{a} + {b} = {c}. Check: {ns(f"{c} {MINUS} {b} =")}', dg(a), pic, dict(a=a, b=b, c=c, pic='bar'),
                  read=f'{a} plus {b} equals {c}. Check: {c} minus {b} equals what?',
                  mistakes=f'{c + b}: added instead of subtracting; {b}: wrote the part that is shown.',
                  say='The whole take away one part gives the other part.',
                  stuck='Point to the whole, then to each part on the bar. Cover the part we take away.',
                  steps=[S('The whole is on top.', str(c)), S('Take away the part we know.', f'{c} {MINUS} {b} = {a}'),
                         S(f'We get {a}, the other part. The addition is right.', str(a))], **common)
    v = rng.random()
    big = rng.random() < .6
    for _ in range(500):
        a, b = (rng.randint(1101, 5999), rng.randint(1101, 3999)) if big else (rng.randint(121, 599), rng.randint(111, 399))
        if a % 10 and b % 10 and a != b and a + b <= (9999 if big else 999): break
    c = a + b
    if v < .35:
        o = [[c, '-', b], [c, '+', b], [max(a, b), '-', min(a, b)]]
        order = sorted(range(3), key=lambda i: rng.random())
        opts = [o[i] for i in order]
        texts = [f'{f(x)} {sgn(op)} {f(y)}' for x, op, y in opts]
        return mk(skill, grade, level, f'{f(a)} + {f(b)} = {f(c)}. Which subtraction checks it?',
                  {'type': 'choice', 'options': texts, 'right': order.index(0)}, '', dict(a=a, b=b, c=c, opts=opts),
                  mistakes=f'{f(c)} + {f(b)}: added again (not the inverse); {texts[order.index(2)]}: subtracted the 2 parts.',
                  say='The inverse of add is subtract. Start with the whole and take away a part.',
                  stuck='Draw a bar: whole on top, 2 parts below. Whole take away a part.',
                  steps=[S('Find the whole.', f(c)), S('Take away one part.', f'{f(c)} {MINUS} {f(b)}'),
                         S(f'{f(c)} {MINUS} {f(b)} = {f(a)}. It checks.', texts[order.index(0)])], **common)
    if v < .65:
        return mk(skill, grade, level, f'{f(c)} {MINUS} {f(b)} = {f(a)}. Add to check: {ns(f"{f(a)} + {f(b)} =")}', dg(c), '',
                  dict(a=a, b=b, c=c, kind='add'),
                  read=f'{f(c)} minus {f(b)} equals {f(a)}. Add to check: {f(a)} plus {f(b)} equals what?',
                  mistakes=f'{f(a - b) if a > b else f(b - a)}: subtracted, not added.',
                  say=f'If the subtraction is right, the 2 parts add to the whole, {f(c)}.',
                  stuck='Draw a bar: the 2 parts below make the whole on top.',
                  steps=[S('Add the 2 parts.', f'{f(a)} + {f(b)} = {f(c)}'), S(f'We get {f(c)}, the number we started with. It checks.', f(c))], **common)
    nm = rng.choice(NAMES)
    right = rng.random() < .5
    z = a if right else a + rng.choice([-1000, 1000, -100, 100, -10, 10] if big else [-100, 100, -10, 10])
    if z <= 0: z = a + 100
    calc = dict(x=c, y=b, z=z)
    return mk(skill, grade, level, f'{nm} says {f(c)} {MINUS} {f(b)} = {f(z)}. Add to check. Is {nm} right?',
              {'type': 'circle', 'options': [I.big('Yes', 36), I.big('No', 36)], 'right': 0 if right else 1}, '', calc,
              mistakes='Yes or No without checking: add the 2 parts first.',
              say=f'Add {f(z)} + {f(b)}. Do we get {f(c)}?',
              stuck='Add the answer and the number taken away. It must make the first number.',
              steps=[S('Add to check.', f'{f(z)} + {f(b)} = {f(z + b)}'),
                     S(f'{f(z + b)} {"is" if z + b == c else "is not"} {f(c)}.', 'Yes' if right else 'No'),
                     S(f'{nm} is {"right" if right else "not right"}.', 'Yes' if right else 'No')], **common)


# ---------------------------------------------------------------- word problems within 1,000, bar models
JOIN = [('A school has', 'boys', 'girls', 'children'), ('A parking lot has', 'red cars', 'blue cars', 'cars'),
        ('A show has', 'adults', 'children', 'people'), ('A shop has', 'red pens', 'blue pens', 'pens')]
MORE = [('A library', 'books', 'gets'), ('A farm', 'eggs', 'gets'), ('A school', 'pencils', 'buys'), ('A shop', 'bottles of water', 'gets')]
LEFT = [('A shop', 'bottles of water', 'sells'), ('A farm', 'eggs', 'sells'), ('A bakery', 'bread rolls', 'sells'), ('A hall', 'chairs', 'gives away')]
PART = [('A farm has', 'chickens', 'brown', 'white'), ('A garden has', 'flowers', 'yellow', 'red'), ('A box has', 'pencils', 'red', 'blue'),
        ('A mall has', 'lights', 'blue', 'white')]
CMP = [('reads', 'read', 'pages'), ('scores', 'score', 'points'), ('has', 'have', 'stickers'), ('has', 'have', 'marbles')]


def word(skill, grade, level, rng):
    s = level == 'Support'
    kind = rng.choice(['join', 'more', 'left', 'part', 'diff', 'morethan'])
    add = kind in ('join', 'more', 'morethan')
    for _ in range(1000):
        if s:
            a, b = rng.randint(12, 79) * 10, rng.randint(11, 59) * 10
        else:
            a, b = rng.randint(121, 789), rng.randint(105, 489)
            if a % 10 == 0 and b % 10 == 0: continue
        if add and a + b > (900 if s else 999): continue
        if not add and a - b < 50: continue
        parts, whole = ((a, b), a + b) if add else ((b, a - b), a)
        if min(parts) < .25 * whole: continue                  # every bar piece is wide enough for its label
        break
    r = a + b if add else a - b
    n1, n2 = rng.sample(NAMES, 2)
    if kind == 'join':
        ctx, x, y, all_ = rng.choice(JOIN)
        prompt = f'{ctx} {a} {x} and {b} {y}. How many {all_} are there?'
    elif kind == 'more':
        place, th, vb = rng.choice(MORE)
        prompt = f'{place} has {a} {th}. It {vb} {b} more. How many {th} now?'
    elif kind == 'left':
        place, th, vb = rng.choice(LEFT)
        prompt = f'{place} has {a} {th}. It {vb} {b}. How many are left?'
    elif kind == 'part':
        ctx, th, c1, c2 = rng.choice(PART)
        prompt = f'{ctx} {a} {th}. {b} are {c1}. The rest are {c2}. How many are {c2}?'
    elif kind == 'diff':
        v1, v2, th = rng.choice(CMP)
        prompt = f'{n1} {v1} {a} {th}. {n2} {v1} {b} {th}. How many more {th} does {n1} {v2}?'
    else:
        v1, v2, th = rng.choice(CMP)
        prompt = f'{n1} {v1} {a} {th}. {n2} {v1} {b} more than {n1}. How many {th} does {n2} {v2}?'
    calc = dict(kind=kind, a=a, b=b)
    pic = ''
    if s or rng.random() < .35:
        if kind in ('join', 'more'):
            pic = P.bar('?', [(a, str(a)), (b, str(b))]); calc['pic'] = 'bar'
        elif kind in ('left', 'part'):
            pic = P.bar(a, [(b, str(b)), (r, '?')]); calc['pic'] = 'bar'
        elif kind == 'diff':
            pic = P.compare_bars((a, str(a)), (b, str(b)), (a - b, '?'), (n1, n2)); calc['pic'] = 'cmp'
        else:
            pic = P.compare_bars((a + b, '?'), (a, str(a)), (b, str(b)), (n2, n1)); calc['pic'] = 'cmp'
    op = '+' if add else '-'
    how = {'join': 'The parts join: add.', 'more': 'More come: add.', 'left': 'Some go: subtract.',
           'part': 'Whole take away a part: subtract.', 'diff': 'Find the difference: subtract.',
           'morethan': f'{n2} has more: add.'}[kind]
    return mk(skill, grade, level, prompt, dg(r), pic, calc,
              mistakes=f'{a - b if add else a + b}: {"subtracted" if add else "added"} instead of {"adding" if add else "subtracting"}.',
              say='Draw the bar model. Is the whole known? Then subtract. Is the whole missing? Then add.',
              stuck='Act it out with base 10 or counters. Then draw the bar and write the numbers on it.',
              ell='Point to the bars: "whole", "part", "more", "fewer". Read each sentence with the student.',
              tier2='Draw the bar model first, with the numbers on it. Put ? where the answer goes.',
              steps=[S(how, f'{a} {sgn(op)} {b}'), S(f'{"Add" if add else "Subtract"} in columns.', f'{a} {sgn(op)} {b} = {r}'),
                     S(f'The answer is {r}.', str(r))])


# ---------------------------------------------------------------- subtract from whole amounts (fractions)
def fw(n, d):
    one, many = FRAC_NAME[d]
    return f'{n} {one if n == 1 else many}'


def mixed(parts, d):
    w, rem = divmod(parts, d)
    return f'{w} {rem}/{d}' if w else f'{rem}/{d}'


def say_mixed(parts, d):
    w, rem = divmod(parts, d)
    return f'{w} and {fw(rem, d)}' if w else fw(rem, d)


def fracwhole(skill, grade, level, rng):
    s = level == 'Support'
    if s:
        w, d = rng.choice([1, 1, 2]), rng.choice([3, 4, 5, 6, 8])
        n = rng.randint(1, d - 1)
    else:
        w, d = rng.randint(1, 4), rng.choice([3, 4, 5, 6, 8, 10])
        n = rng.randint(1, d - 1)
        if w >= 2 and rng.random() < .25:
            n = rng.choice([k for k in range(d + 1, 2 * d) if k % d])
    left = w * d - n
    ans = {'type': 'fraction', 'value': mixed(left, d)}
    calc = dict(w=w, n=n, d=d)
    pic = ''
    if s:
        pic = P.frac_wholes(w, n, d); calc['pic'] = 'fbars'
    common = dict(say=f'{w} whole{"s" if w > 1 else ""} is {w * d}/{d}. Take away {n}/{d}.',
                  stuck=f'Draw {w} bar{"s" if w > 1 else ""} cut into {FRAC_NAME[d][1]}. Cross out {n} parts. Count the parts left.',
                  ell=f'Point: "1 whole", "{FRAC_NAME[d][1]}". Count the parts with the student.',
                  tier2=f'Fraction strips: {w} whole strip{"s" if w > 1 else ""} and {d} {FRAC_NAME[d][1]} in each.')
    if not s and n < d and rng.random() < .2:                   # the missing fraction: w − ? = the part left
        calc.update(missing=True, left=left); del calc['n']
        res = mixed(left, d)
        return mk(skill, grade, level, ns(f'{w} {MINUS} ? = {res}'), {'type': 'fraction', 'value': f'{n}/{d}'}, '', calc,
                  read=f'{w} minus what equals {say_mixed(left, d)}?',
                  mistakes=f'{res}: copied the answer; {left}/{d}: wrote the part left, not the part taken.',
                  steps=[S(f'{w} is {w * d}/{d}.', f'{w} = {w * d}/{d}'), S(f'{res} is {left}/{d}.', f'{res} = {left}/{d}'),
                         S('Find the difference.', f'{w * d}/{d} {MINUS} {left}/{d} = {n}/{d}'), S(f'The missing fraction is {n}/{d}.', f'{n}/{d}')],
                  **common)
    prompt = f'{w} {MINUS} {n}/{d} ='
    return mk(skill, grade, level, prompt, ans, pic, calc, read=f'{w} minus {fw(n, d)} equals what?',
              mistakes=f'{n}/{d}: wrote the part taken away, not the part left.' + (f' {w - 1} {n}/{d}: took 1 whole and kept {n}/{d}.' if w > 1 and n < d else ''),
              steps=[S(f'Write {w} as {FRAC_NAME[d][1]}.', f'{w} = {w * d}/{d}'), S(f'Take away {n}/{d}.', f'{w * d}/{d} {MINUS} {n}/{d} = {left}/{d}'),
                     S('Write it as a mixed number.' if left > d else 'This is the answer.', f'{left}/{d} = {mixed(left, d)}'),
                     S(f'{w} {MINUS} {n}/{d} = {mixed(left, d)}.', mixed(left, d))], **common)


MAKERS = {'g3pv': pv, 'g3eff': efficient, 'g3est': estimate, 'g3check': check, 'g3word': word, 'g3fracwhole': fracwhole}


def make(skill, grade, level, rng, title=''):
    if skill in COLUMN: return column(skill, grade, level, rng)
    return MAKERS[skill](skill, grade, level, rng)


# ---------------------------------------------------------------- long-term review of Grade 3 content
def review(domain, grade, level, rng):
    s = level == 'Support'
    if domain == 'bonds':                                           # complements to 1,000
        if s:
            k = rng.randint(1, 9) * 100
            return mk('rv_comp1000', grade, level, 'Find the missing part.', dg(1000 - k), P.bar(1000, [(k, f(k)), (1000 - k, '?')]),
                      dict(k=k, pic='bar'), read='Find the missing part. The whole is 1,000.',
                      mistakes=f'{1000 - k + 100}: 1 hundred too many; {10 - k // 100}: wrote the hundreds digit only.',
                      say=f'{k // 100} + {10 - k // 100} = 10, so {k} + {1000 - k} = 1,000.',
                      stuck='Bonds to 10, then the same with hundreds.', ell='Say: "The whole is 1,000. One part is ___."',
                      tier2='Ten 100 counters make 1,000: count on in 100s.',
                      steps=[S('Use a bond to 10.', f'{k // 100} + {10 - k // 100} = 10'), S('Hundreds: the same bond.', f'{k} + {1000 - k} = 1,000'),
                             S(f'The missing part is {1000 - k}.', str(1000 - k))])
        k = rng.randint(11, 99) * 10
        if k % 100 == 0: k += 30
        nh = (1000 - k) // 100 * 100
        return mk('rv_comp1000', grade, level, ns(f'{k} + ? = 1,000'), dg(1000 - k), '', dict(k=k), read=f'{k} plus what equals 1,000?',
                  mistakes=f'{1000 - k + 100}: made the tens 100 and the hundreds 1,000 (1 hundred too many).',
                  say='Jump to the next hundred, then to 1,000.', stuck='Bonds to 100 in tens (30 + 70), then bonds to 10 in hundreds.',
                  ell='Say: "make 1,000".', tier2='A number line 0 to 1,000 in hundreds: jump to the next hundred, then to 1,000.',
                  steps=[S('Jump to the next hundred.', f'{k} + {1000 - k - nh} = {k + 1000 - k - nh}'), S('Jump to 1,000.', f'{k + 1000 - k - nh} + {nh} = 1,000'),
                         S('Add the jumps.', f'{1000 - k - nh} + {nh} = {1000 - k}'), S(f'The missing number is {1000 - k}.', str(1000 - k))])
    if domain == 'addsub':
        return column(rng.choice(['g3add1x', 'g3addxx', 'g3sub1x', 'g3subxx']), grade, level, rng)
    raise ValueError(domain)


# ---------------------------------------------------------------- solve: recompute from calc (and the picture)
def _bar(pic):
    whole = re.search(r'data-whole="([^"]+)"', pic).group(1)
    known = [int(x.replace(',', '')) for x in re.findall(r'data-part="([^"]+)"', pic) if x != '?']
    return sum(known) if whole == '?' else int(whole.replace(',', '')) - sum(known)


def _cmp(pic):
    g = {k: re.search(rf'data-{k}="([^"]+)"', pic).group(1) for k in ('top', 'bot', 'diff')}
    v = {k: int(x.replace(',', '')) for k, x in g.items() if x != '?'}
    return v['bot'] + v['diff'] if g['top'] == '?' else v['top'] - v['bot']


def solve(it):
    c, sk, pic = it['calc'], it['skill'], it.get('picture', '')
    kind = c.get('pic')
    if kind == 'total': return f(P.count_value(pic))
    if kind == 'start' and P.count_value(pic) != c['a']: raise ValueError('the chart does not show the first number')
    if kind == 'bar': return f(_bar(pic))
    if kind == 'cmp': return f(_cmp(pic))
    if kind == 'fbars':
        left, d = P.count_parts(pic)
        return f'{left // d} {left % d}/{d}' if left >= d else f'{left}/{d}'
    if kind == 'arrows':
        shown = [int(x) for x in re.findall(r'data-val="(\d+)"', pic)]
        if shown != [c['a'], c['b']]: raise ValueError('the number lines do not show the numbers')
    if sk in COLUMN or sk == 'g3eff':
        return f(c['a'] + c['b'] if c['op'] == '+' else c['a'] - c['b'])
    if sk == 'g3pv':
        if c.get('missing'): return f(c['r'] - c['a'] if c['op'] == '+' else c['a'] - c['r'])
        return f(c['a'] + c['b'] if c['op'] == '+' else c['a'] - c['b'])
    if sk == 'g3est':
        u = c['unit']
        r = rnd(c['a'], u) + rnd(c['b'], u) if c['op'] == '+' else rnd(c['a'], u) - rnd(c['b'], u)
        return c['choice'].index(r) if 'choice' in c else f(r)
    if sk == 'g3check':
        if 'opts' in c:
            return next(i for i, (x, op, y) in enumerate(c['opts']) if op == '-' and x == c['c'] and x - y in (c['a'], c['b']))
        if c.get('kind') == 'add': return f(c['a'] + c['b'])
        return 0 if c['z'] + c['y'] == c['x'] else 1
    if sk == 'g3word':
        return f(c['a'] + c['b'] if c['kind'] in ('join', 'more', 'morethan') else c['a'] - c['b'])
    if sk == 'g3fracwhole':
        if c.get('missing'): return f"{c['w'] * c['d'] - c['left']}/{c['d']}"
        left, d = c['w'] * c['d'] - c['n'], c['d']
        return f'{left // d} {left % d}/{d}' if left >= d else f'{left}/{d}'
    if sk == 'rv_comp1000': return f(1000 - c['k'])
    raise KeyError(sk)
