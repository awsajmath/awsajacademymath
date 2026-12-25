"""Multiplication and Division bank (warmups-all, strand owner muldiv). Contract: bank/__init__.py.

Phase 1: every Grade 2 lesson of the bank has its own skill (skill_of reads the lesson title), at two levels:
Support = smaller numbers and a picture that shows the numbers; Core = the grade's numbers, a picture only where the
question needs it. Question types follow our lessons' own problems (equal groups on plates, arrays, number lines with
equal jumps, bar models, times tables, odd and even, doubling and halving, multiples, scaling, 2-digit x 1-digit and
÷ 1-digit, remainders as a choice or one number at a time). Drawings: bank/muldiv_pics.py (our own SVG).

solve() works every answer out again from item['calc'] and, where there is a picture, from what the picture shows
(the groups, counters, rods and jumps are tagged in the SVG and counted), never from the generator's own result.
"""
import math
import re

from .. import items as I
from . import muldiv_pics as P

SKILLS = {
    'groups': 'equal groups on plates: how many altogether? / circle the equal groups',
    'array': 'an array: how many? / which multiplication matches it?',
    'multiples': 'multiples of 2, 5 and 10: count on, circle the multiple, groups of 10',
    'times': 'the 3, 4 and 8 times tables: groups, jumps, facts, missing factor, count in steps',
    'divide': 'divide by 3, 4 and 8: groups, jumps, facts, sharing and grouping stories',
    'share': 'sharing onto plates and making groups of a size',
    'link': 'a multiplication fact gives the division fact (and the tens fact)',
    'compare': 'reasoning: circle the greater product or quotient, or the equal one',
    'double': 'doubling and halving',
    'oddeven': 'odd and even: pairs, circle the even number, the next even number',
    'ways': 'how many ways: 1 shirt and 1 pair of shorts',
    'scale': 'times as many (scaling) with a bar model',
    'barmodel': 'one-step addition and subtraction word problems with a bar model',
    'twostep': 'two-step word problems: the answer, or the two operations',
    'mul21': '2-digit × 1-digit, no exchange',
    'mul21x': '2-digit × 1-digit, with an exchange',
    'div21': '2-digit ÷ 1-digit, no exchange',
    'divflex': '2-digit ÷ 1-digit by breaking apart in different ways',
    'remainder': '2-digit ÷ 1-digit with a remainder: the quotient, the remainder, or a choice',
}
REVIEW = {'doubles': 'K', 'groups': 'G1', 'tables': 'G2'}
DOMAIN_NAME = {'doubles': 'Doubles', 'groups': 'Equal groups', 'tables': 'Times tables'}

NAMES = ['Mariam', 'Ahmed', 'Fatima', 'Khalid', 'Noor', 'Hamad', 'Aisha', 'Omar', 'Salma', 'Yousef', 'Huda', 'Ali']
FOOD = ['apple', 'cookie', 'star']
G = I.G_ORDER


def _small(grade): return grade in ('PK', 'K')


def _all(grade): return 'in all' if _small(grade) else 'altogether'


def S(text, change=''):
    return {'text': text, 'change': str(change)}


def mk(skill, grade, level, prompt, answer, picture='', read=None, mistakes='', say='', stuck='', ell='', tier2='',
       steps=(), calc=None, focus=None):
    it = I.item(skill, grade, level, prompt, answer, picture, bool(picture) if focus is None else focus, read, mistakes,
                say, stuck, calc)
    it['teacher']['ell'] = ell or 'Point to the picture and say the question slowly. Accept pointing, one word or a number card.'
    it['teacher']['tier2'] = tier2 or 'Build it with counters first, then answer. Use the Support paper.'
    it['steps'] = [s if isinstance(s, dict) else S(*s) for s in steps]
    if picture: it['min_h_mm'] = min_h(picture)
    elif answer.get('type') == 'circle' and any(str(o).lstrip().startswith('<svg') for o in answer['options']):
        it['min_h_mm'] = max(min_h(o) for o in answer['options'])
    return it


def min_h(svg_s):
    """the smallest print height (mm) that keeps the picture's smallest labels and objects about 3.5 mm (20 units)."""
    m = re.search(r'viewBox="[-0-9.]+ [-0-9.]+ [0-9.]+ ([0-9.]+)"', svg_s)
    h = float(m.group(1)) if m else 100
    return int(max(15, min(45, round(h * 3.5 / 20))))


def dig(v): return I._digits(v)


def circle_text(opts, right):
    """words or numbers to circle in place; long ones (more than 10 characters in all) are stacked, so they fit a narrow card."""
    tot = sum(len(o) for o in opts)
    if tot > 10: return {'type': 'circle', 'options': [I.big(o, 30) for o in opts], 'right': right, 'stack': True}
    return {'type': 'circle', 'options': [I.big(o) for o in opts], 'right': right}


def choice(opts, right):
    return {'type': 'choice', 'options': list(opts), 'right': right}


def place(rng, right, wrong):
    """the right option and the wrong ones in a random order -> (options, right index)."""
    opts = [right] + [w for w in wrong]
    rng.shuffle(opts)
    return opts, opts.index(right)


def tables_of(title, default=(2, 5, 10)):
    t = title.lower()
    nums = [int(x) for x in re.findall(r'(?:multiply by|divide by|the|multiples of|and)\s+(\d+)\b', t)]
    nums = [x for x in nums if 2 <= x <= 12]
    return nums or list(default)


# ---------------------------------------------------------------- skill from the lesson title
RULES = [('remainder', 'remainder'), ('different ways to break apart', 'divflex'), ('divide a 2-digit', 'div21'), ('divide 2-digit', 'div21'),
         ('2-digit number by a 1-digit number - with exchange', 'mul21x'), ('multiply a 2-digit', 'mul21'),
         ('how many ways', 'ways'), ('link multiplication', 'link'), ('related calculations', 'link'), ('reasoning about multiplication', 'compare'),
         ('scaling', 'scale'), ('sharing and grouping', 'share'), ('doubling', 'double'), ('halving', 'double'),
         ('odd and even', 'oddeven'), ('two-step', 'twostep'), ('bar model', 'barmodel'), ('array', 'array'),
         ('equal groups', 'groups'), ('multiples of', 'multiples'), ('divide by', 'divide'), ('times table', 'times'),
         ('times-table', 'times'), ('multiply by', 'times')]


def skill_of(title, grade):
    if grade == 'G3': return G3.skill_of(title)              # Phase 2: Grade 3 skills (bank/muldiv_g3.py)
    t = title.lower()
    for k, v in RULES:
        if k in t: return v
    raise NotImplementedError(title)


def make(skill, grade, level, rng, title=''):
    sup = level == 'Support'
    if skill in G3.GEN: return G3.GEN[skill](grade, level, sup, rng, title)
    return GEN[skill](grade, level, sup, rng, title)


# ---------------------------------------------------------------- equal groups, arrays
def _groups_count(grade, level, sup, rng, k, n, kind, prompt=None, skill='groups'):
    one, many = P.NOUN[kind]
    prompt = prompt or f'How many {many} {_all(grade)}?'
    return mk(skill, grade, level, prompt, dig(k * n), P.groups([n] * k, kind),
              mistakes=f'{k + n}: added the number of groups and the number in a group. {k * n - n} or {k * n + n}: missed or counted a group twice.',
              say=f'How many groups? How many in each group? Count in {n}s.',
              stuck=f'Show {k} plates with {n} counters on each. Touch each group and count on in {n}s (equal groups).',
              ell=f'Say "{k} groups of {n}". Point to each plate as you count.',
              steps=[(f'Count the groups.', f'{k} groups'), (f'Count one group.', f'{n} in each group'),
                     (f'Count in {n}s, one group at a time.', ', '.join(str(n * i) for i in range(1, k + 1))),
                     (f'{k} groups of {n} is {k * n}.', k * n)],
              calc=dict(v='count', k=k, n=n))


def _circle_equal(grade, level, sup, rng, kind, skill='groups'):
    n = rng.randint(2, 3) if sup else rng.randint(3, 5)
    k = 3
    good = [n] * k
    i = rng.randrange(k)
    bad = list(good); bad[i] += rng.choice([-1, 1])
    cell = (2, math.ceil((n + 1) / 2))
    sets, right = place(rng, good, [bad])
    kind = 'counter' if kind != 'apple' else kind
    opts = [P.groups(s, kind, s=44, per_row=3, cell=cell, frame=True) for s in sets]
    return mk(skill, grade, level, 'Circle the equal groups.', {'type': 'circle', 'options': opts, 'right': right},
              mistakes='Picked groups that look alike but have 1 more or 1 fewer on a plate.',
              say='Equal groups have the same number in each group. Count each plate.',
              stuck='Count each plate out loud and write the number under it (equal groups: the same number in each).',
              ell='Say "equal: the same". Point to each plate and count with the student.',
              steps=[('Count every plate in each picture.', ' | '.join('-'.join(map(str, s)) for s in sets)),
                     ('Equal groups: every plate has the same number.', '-'.join(map(str, good))),
                     ('Circle that picture.', f'{["1st", "2nd"][right]}')],
              calc=dict(v='equal'), focus=True)


def g_groups(grade, level, sup, rng, title):
    kind = rng.choice(FOOD)
    v = rng.random()
    if v < .25: return _circle_equal(grade, level, sup, rng, kind)
    if sup: return _groups_count(grade, level, sup, rng, rng.randint(2, 4), rng.randint(2, 4), kind)
    if v < .75: return _groups_count(grade, level, sup, rng, rng.randint(3, 5), rng.randint(3, 6), kind)
    k, n = rng.randint(3, 6), rng.randint(3, 6)
    return mk('groups', grade, level, f'How many are in {k} equal groups of {n}?', dig(k * n),
              mistakes=f'{k + n}: added instead of counting {k} groups of {n}.', say=f'{k} groups of {n}: count in {n}s {k} times.',
              stuck=f'Draw {k} circles with {n} dots in each, then count in {n}s (equal groups).',
              steps=[(f'{k} groups of {n}: add {n} {k} times.', ' + '.join([str(n)] * k)), (f'Count in {n}s.', ', '.join(str(n * i) for i in range(1, k + 1))),
                     (f'{k} groups of {n} is {k * n}.', k * n)], calc=dict(v='mul', a=k, b=n))


def _array_count(grade, level, sup, rng, r, c, skill='array'):
    return mk(skill, grade, level, 'How many counters?', dig(r * c), P.array(r, c),
              mistakes=f'{r + c}: added the rows and the columns. {r * c - c}: missed a row.',
              say=f'Count the rows. How many in each row? {r} rows of {c}.', stuck=f'Cover all but one row. Count it, then count on in {c}s, row by row (arrays).',
              ell='Say "row" and slide a finger across each row.',
              steps=[('Count the rows.', f'{r} rows'), ('Count one row.', f'{c} in a row'),
                     (f'Count in {c}s, row by row.', ', '.join(str(c * i) for i in range(1, r + 1))), (f'{r} rows of {c} is {r * c}.', r * c)],
              calc=dict(v='array'))


def g_array(grade, level, sup, rng, title):
    if sup: return _array_count(grade, level, sup, rng, rng.randint(2, 3), rng.randint(2, 5))
    v = rng.random()
    r, c = rng.randint(2, 5), rng.randint(3, 6)
    if r == c: c += 1
    if v < .45: return _array_count(grade, level, sup, rng, r, c)
    if v < .85:
        right = f'{r} × {c}'
        opts, ri = place(rng, right, [f'{r} + {c}', f'{r} × {c + 1}'])
        return mk('array', grade, level, 'Which one matches the array?', choice(opts, ri), P.array(r, c),
                  mistakes=f'{r} + {c}: added the rows and the columns. {r} × {c + 1}: miscounted a row.',
                  say='How many rows? How many in each row?', stuck='Point to the rows, then count one row (arrays: rows of equal size).',
                  steps=[('Count the rows.', f'{r} rows'), ('Count one row.', f'{c} in each row'), (f'{r} rows of {c} is {r} × {c}.', right)],
                  calc=dict(v='arraychoice', opts=opts))
    return mk('array', grade, level, f'How many counters are in {r} rows of {c}?', dig(r * c),
              mistakes=f'{r + c}: added. {r * c - c}: one row short.', say=f'{r} rows of {c}: count in {c}s.',
              stuck=f'Draw the array: {r} rows of {c} dots. Count in {c}s.',
              steps=[(f'{r} rows of {c} is {r} × {c}.', f'{r} × {c}'), (f'Count in {c}s.', ', '.join(str(c * i) for i in range(1, r + 1))), (f'{r} × {c} = {r * c}.', r * c)],
              calc=dict(v='mul', a=r, b=c))


# ---------------------------------------------------------------- multiples and times tables
def _seq(grade, level, rng, m, start, skill):
    cells = [str(start + i * m) for i in range(3)] + ['']
    return mk(skill, grade, level, f'Count in {m}s. What comes next?', dig(start + 3 * m), P.track(cells),
              read=f'Count in {m}s. {start}, {start + m}, {start + 2 * m}. What comes next?',
              mistakes=f'{start + 2 * m + 1}: counted on 1, not {m}. {start + 2 * m + 10 if m != 10 else start + 2 * m + 5}: jumped the wrong amount.',
              say=f'Count in {m}s. What do we add each time?', stuck=f'Count in {m}s together on a number line or a hundred square (counting in {m}s).',
              steps=[(f'Find the jump: {start} to {start + m}.', f'+{m}'), (f'Add {m} to {start + 2 * m}.', f'{start + 2 * m} + {m} = {start + 3 * m}'),
                     (f'The next number is {start + 3 * m}.', start + 3 * m)],
              calc=dict(v='seq', shown=[start, start + m, start + 2 * m]))


def _circle_multiple(grade, level, sup, rng, m, skill='multiples'):
    hi = 30 if sup else 100
    right = m * rng.randint(2, hi // m - 1 if hi // m > 3 else 3)
    wrong = set()
    while len(wrong) < 2:
        if m == 10 and rng.random() < .5: w = rng.randint(1, hi // 10 - 1) * 10 + 5          # a multiple of 5, not of 10
        else: w = right + rng.choice([-3, -1, 1, 3, 7, -7, 11]) if m != 2 else right + rng.choice([-5, -3, -1, 1, 3, 5])
        if 1 < w < hi + 10 and w % m and w != right: wrong.add(w)
    opts, ri = place(rng, str(right), [str(w) for w in sorted(wrong)])
    ends = {2: '0, 2, 4, 6 or 8', 5: '0 or 5', 10: '0'}.get(m, '')
    return mk(skill, grade, level, f'Circle the multiple of {m}.', circle_text(opts, ri),
              mistakes=f'A number that does not end in {ends}: guessed from the size.' if ends else 'Picked a number not in the count.',
              say=f'Multiples of {m} are in the {m}s count.' + (f' They end in {ends}.' if ends else ''),
              stuck=f'Count in {m}s on a hundred square and color the multiples of {m}.',
              steps=[(f'Count in {m}s.', ', '.join(str(m * i) for i in range(1, 6)) + ' …'), (f'Look at the last digit.' if ends else 'Check each number.', ends),
                     (f'{right} is a multiple of {m}. Circle it.', right)],
              calc=dict(v='multiple', m=m, opts=opts))


def _frames_count(grade, level, sup, rng, m, k, skill='multiples'):
    pic = P.frames(k, 10) if m == 10 else P.frames(k, 5) if m == 5 else P.groups([m] * k, 'counter')   # groups of m (was pairs for every m)
    what = {10: 'ten frames', 5: 'five frames', 2: 'pairs'}.get(m, 'groups')
    return mk(skill, grade, level, 'How many counters?', dig(m * k), pic,
              mistakes=f'{k}: counted the {what}, not the counters. {m * k - m}: missed one.',
              say=f'Each one has {m}. Count in {m}s.', stuck=f'Touch each of the {what} and say the {m}s count together.',
              steps=[(f'Count the {what}.', k), (f'Each one has {m}. Count in {m}s.', ', '.join(str(m * i) for i in range(1, k + 1))), (f'There are {m * k}.', m * k)],
              calc=dict(v='count'))


def g_multiples(grade, level, sup, rng, title):
    ms = tables_of(title)
    m = rng.choice(ms)
    v = rng.random()
    if sup:
        if v < .4: return _frames_count(grade, level, sup, rng, m, rng.randint(2, 5 if m < 10 else 4))
        if v < .75: return _seq(grade, level, rng, m, m * rng.randint(1, 4), 'multiples')
        return _circle_multiple(grade, level, sup, rng, m)
    if v < .3: return _seq(grade, level, rng, m, m * rng.randint(3, 8), 'multiples')
    if v < .6: return _circle_multiple(grade, level, sup, rng, m)
    k = rng.randint(3, 10)
    return _fact(grade, level, rng, k, m, 'multiples')


def _fact(grade, level, rng, k, t, skill, swap=None):
    a, b = (t, k) if (swap if swap is not None else rng.random() < .3) else (k, t)
    return mk(skill, grade, level, f'{a} × {b} =', dig(a * b), read=f'{a} times {b} equals what?',
              mistakes=f'{a + b}: added. {a * b - t} or {a * b + t}: counted one {t} too few or too many.',
              say=f'{k} groups of {t}. Count in {t}s, or use a fact you know.',
              stuck=f'Count in {t}s on your fingers {k} times, or draw {k} groups of {t} (the {t} times table).',
              steps=[(f'{k} groups of {t}.', f'{a} × {b}'), (f'Count in {t}s {k} times.', ', '.join(str(t * i) for i in range(1, min(k, 6) + 1)) + (' …' if k > 6 else '')),
                     (f'{a} × {b} = {a * b}.', a * b)],
              calc=dict(v='mul', a=a, b=b), focus=False)


def _jumps_land(grade, level, rng, t, k, skill):
    return mk(skill, grade, level, f'{k} × {t} =', dig(k * t), P.jumps(t, k, ask_end=True),
              read=f'{k} jumps of {t}. {k} times {t} equals what?',
              mistakes=f'{k * t - t}: one jump short. {k + t}: added.', say=f'Each jump is {t}. Count the jumps: {k}.',
              stuck=f'Jump along a number line in {t}s and count the jumps (counting in {t}s).',
              steps=[('Count the jumps.', f'{k} jumps'), (f'Each jump is {t}.', f'+{t}'), (f'Count in {t}s.', ', '.join(str(t * i) for i in range(1, k + 1))),
                     (f'{k} × {t} = {k * t}.', k * t)],
              calc=dict(v='jumpsland'))


def g_times(grade, level, sup, rng, title):
    t = rng.choice(tables_of(title, (3, 4, 8)))
    v = rng.random()
    if sup:
        k = rng.randint(2, 4 if t == 8 else 5)
        if v < .5:
            kind = rng.choice(FOOD)
            it = _groups_count(grade, level, sup, rng, k, t, kind, prompt=f'{k} × {t} =', skill='times')
            it['read_aloud'] = f'{k} groups of {t}. {k} times {t} equals what?'
            return it
        if v < .8 and t * k <= 40 and k <= 4: return _jumps_land(grade, level, rng, t, k, 'times')
        return _seq(grade, level, rng, t, t, 'times')
    k = rng.randint(2, 10)
    if v < .4: return _fact(grade, level, rng, k, t, 'times')
    if v < .6:
        return mk('times', grade, level, f'? × {t} = {k * t}', dig(k), read=f'What times {t} equals {k * t}?',
                  mistakes=f'{k * t - t}: subtracted. {k + 1} or {k - 1}: a slip counting in {t}s.',
                  say=f'How many {t}s make {k * t}? Count in {t}s.', stuck=f'Count in {t}s and keep track of how many {t}s on your fingers (the {t} times table).',
                  steps=[(f'Count in {t}s to {k * t}.', ', '.join(str(t * i) for i in range(1, k + 1))), (f'That is {k} jumps of {t}.', f'{k} × {t} = {k * t}'),
                         (f'The missing number is {k}.', k)],
                  calc=dict(v='missing', b=t, c=k * t))
    if v < .8: return _seq(grade, level, rng, t, t * rng.randint(2, 7), 'times')
    kind = rng.choice(['apple', 'cookie', 'date'])
    many = P.NOUN[kind][1]
    k = rng.randint(3, 9)
    return mk('times', grade, level, f'How many {many} are in {k} bags of {t}?', dig(k * t),
              mistakes=f'{k + t}: added the bags and the {many}.', say=f'{k} bags, {t} in each bag: {k} × {t}.',
              stuck=f'Draw {k} bags with {t} dots in each. Count in {t}s (equal groups).',
              steps=[(f'{k} bags of {t} is {k} × {t}.', f'{k} × {t}'), (f'Count in {t}s.', ', '.join(str(t * i) for i in range(1, k + 1))), (f'There are {k * t} {many}.', k * t)],
              calc=dict(v='mul', a=k, b=t))


# ---------------------------------------------------------------- division
def _div_rows(grade, level, rng, d, q, skill):
    n = d * q
    if d > 5:                                                   # long rows print too small: groups of d on plates
        return mk(skill, grade, level, f'{n} ÷ {d} =', dig(q), P.groups([d] * q, 'counter'), read=f'{n} counters in groups of {d}. {n} divided by {d} equals what?',
                  mistakes=f'{d}: wrote the group size. {n - d}: subtracted.', say=f'Each plate is a group of {d}. How many groups?',
                  stuck=f'Put {n} counters into groups of {d} and count the groups (grouping).',
                  steps=[(f'Each plate has {d}.', f'{d} on a plate'), ('Count the plates.', f'{q} plates'), (f'{n} ÷ {d} = {q}.', q)],
                  calc=dict(v='plates', d=d))
    return mk(skill, grade, level, f'{n} ÷ {d} =', dig(q), P.rows_of(n, d), read=f'{n} counters in groups of {d}. {n} divided by {d} equals what?',
              mistakes=f'{d}: wrote the group size. {n - d}: subtracted.', say=f'Each row is a group of {d}. How many groups?',
              stuck=f'Put {n} counters into groups of {d} and count the groups (grouping).',
              steps=[(f'Each row is a group of {d}.', f'{d} in a row'), ('Count the rows.', f'{q} rows'), (f'{n} ÷ {d} = {q}.', q)],
              calc=dict(v='rows', d=d))


def _div_jumps(grade, level, rng, d, q, skill):
    n = d * q
    return mk(skill, grade, level, f'{n} ÷ {d} =', dig(q), P.jumps(d, q), read=f'How many jumps of {d} make {n}? {n} divided by {d} equals what?',
              mistakes=f'{n}: read the last number, not the jumps. {q - 1} or {q + 1}: miscounted the jumps.',
              say=f'How many jumps of {d} from 0 to {n}?', stuck=f'Jump from 0 in {d}s and count the jumps on your fingers (counting in {d}s).',
              steps=[(f'Each jump is {d}.', f'+{d}'), (f'Count the jumps from 0 to {n}.', f'{q} jumps'), (f'{n} ÷ {d} = {q}.', q)],
              calc=dict(v='jumps'))


def _div_fact(grade, level, rng, d, q, skill):
    n = d * q
    return mk(skill, grade, level, f'{n} ÷ {d} =', dig(q), read=f'{n} divided by {d} equals what?',
              mistakes=f'{n - d}: subtracted. {q + 1} or {q - 1}: a slip in the {d} times table.',
              say=f'How many {d}s make {n}? Think {d} × ? = {n}.', stuck=f'Count in {d}s to {n} and count the jumps (the {d} times table).',
              steps=[(f'How many {d}s make {n}?', f'{d} × ? = {n}'), (f'Count in {d}s to {n}.', ', '.join(str(d * i) for i in range(1, q + 1))),
                     (f'{n} ÷ {d} = {q}.', q)],
              calc=dict(v='div', a=n, b=d), focus=False)


def g_divide(grade, level, sup, rng, title):
    d = rng.choice(tables_of(title, (3, 4, 8)))
    v = rng.random()
    if sup:
        q = rng.randint(2, 4 if d == 8 else 5)
        if v < .5: return _div_rows(grade, level, rng, d, q, 'divide')
        if d * q <= 40 and q <= 4: return _div_jumps(grade, level, rng, d, q, 'divide')
        return _div_rows(grade, level, rng, d, q, 'divide')
    q = rng.randint(2, 10)
    if v < .5: return _div_fact(grade, level, rng, d, q, 'divide')
    n = d * q
    if v < .75:
        kind = rng.choice(['pencils', 'dates', 'cookies'])
        box = {'pencils': 'boxes', 'dates': 'bags', 'cookies': 'boxes'}[kind]
        return mk('divide', grade, level, f'{n} {kind} go in {box} of {d}. How many {box}?', dig(q),
                  mistakes=f'{d}: wrote the number in each box. {n - d}: subtracted.', say=f'Groups of {d}: how many groups make {n}?',
                  stuck=f'Count in {d}s to {n}; each {d} is one of the {box} (grouping).',
                  steps=[(f'Make groups of {d}.', f'{n} ÷ {d}'), (f'Count in {d}s to {n}.', ', '.join(str(d * i) for i in range(1, q + 1))), (f'{q} {box}.', q)],
                  calc=dict(v='div', a=n, b=d))
    name = rng.choice(NAMES)
    return mk('divide', grade, level, f'{name} shares {n} stickers equally between {d} friends. How many does each friend get?', dig(q),
              mistakes=f'{d}: wrote the number of friends. {q + 1}: a slip in the {d}s count.', say=f'Share {n} into {d} equal groups.',
              stuck=f'Deal {n} counters onto {d} plates, one at a time (sharing).',
              steps=[(f'Share {n} into {d} equal groups.', f'{n} ÷ {d}'), (f'Think {d} × ? = {n}.', f'{d} × {q} = {n}'), (f'Each friend gets {q}.', q)],
              calc=dict(v='div', a=n, b=d))


def g_share(grade, level, sup, rng, title):
    v = rng.random()
    if v < .45:
        k, q = (rng.randint(2, 3), rng.randint(2, 4)) if sup else (rng.randint(3, 4), rng.randint(3, 5))
        n = k * q
        return mk('share', grade, level, 'How many on each plate?', dig(q), P.share(n, k),
                  read=f'Share {n} counters equally onto {k} plates. How many on each plate?',
                  mistakes=f'{k}: wrote the number of plates. {n - k}: subtracted.', say=f'Give 1 to each plate, then again, until all {n} are shared.',
                  stuck=f'Deal real counters onto {k} plates, one each in turn (sharing equally).',
                  ell='Say "share: give one each, again and again". Act it out with counters.',
                  steps=[(f'There are {k} plates.', f'{k} groups'), ('Give 1 counter to each plate, again and again.', f'{n} counters'),
                         (f'Each plate gets {q}.', f'{n} ÷ {k} = {q}')],
                  calc=dict(v='share'))
    if v < .8 or sup:
        g = rng.choice([2, 3, 4, 5]) if not sup else rng.choice([2, 3])
        q = rng.randint(2, 4) if sup else rng.randint(3, 5)
        n = g * q
        return mk('share', grade, level, f'Circle groups of {g}. How many groups?', dig(q), _loose_svg(n, g),
                  mistakes=f'{g}: wrote the group size. {n}: counted the counters.', say=f'Circle {g}, then {g} more, until none are left.',
                  stuck=f'Move counters into groups of {g} and count the groups (grouping).',
                  steps=[(f'Circle {g} counters at a time.', f'groups of {g}'), ('Count the circles.', f'{q} groups'), (f'{n} ÷ {g} = {q}.', q)],
                  calc=dict(v='group', g=g))
    g, q = rng.choice([2, 5, 10]), rng.randint(3, 6)
    n = g * q
    return mk('share', grade, level, f'{n} children make teams of {g}. How many teams?', dig(q),
              mistakes=f'{g}: wrote the team size. {n - g}: subtracted.', say=f'Groups of {g}: count in {g}s to {n}.',
              stuck=f'Count in {g}s to {n} and keep track of the teams on your fingers (grouping).',
              steps=[(f'Make groups of {g}.', f'{n} ÷ {g}'), (f'Count in {g}s to {n}.', ', '.join(str(g * i) for i in range(1, q + 1))), (f'{q} teams.', q)],
              calc=dict(v='div', a=n, b=g))


def _loose_svg(n, g=4):
    b, w, h = P.loose(n, per_row=n if n <= 6 else (6 if g == 5 else 5))
    return P._svg(w, h, b)


def g_link(grade, level, sup, rng, title):
    v = rng.random()
    if sup:
        r, c = rng.randint(2, 4), rng.choice([2, 3, 4, 5])
        if r == c: r += 1
        n = r * c
        return mk('link', grade, level, f'{r} × {c} = {n}, so {n}\u00a0÷\u00a0{c}\u00a0=', dig(r), P.array(r, c),
                  read=f'{r} times {c} equals {n}. So {n} divided by {c} equals what?',
                  mistakes=f'{c}: wrote the number in a row. {n}: copied the total.', say=f'{n} in rows of {c}: how many rows?',
                  stuck=f'Build {r} rows of {c}. Count the rows: that is {n} ÷ {c} (the array shows both facts).',
                  steps=[(f'The array has {n} counters.', n), (f'Each row has {c}.', f'{c} in a row'), (f'There are {r} rows.', f'{n} ÷ {c} = {r}')],
                  calc=dict(v='linkarr'))
    a, b = rng.choice([2, 3, 4, 5, 8, 10]), rng.randint(2, 9)
    if a == b: b += 1
    n = a * b
    if v < .4:
        return mk('link', grade, level, f'{a} × {b} = {n}, so {n}\u00a0÷\u00a0{b}\u00a0=', dig(a), read=f'{a} times {b} equals {n}. So {n} divided by {b} equals what?',
                  mistakes=f'{b}: picked the wrong number from the fact. {n}: copied the total.', say='The same 3 numbers make the division fact.',
                  stuck=f'Draw the array {a} rows of {b} and read it both ways (fact families).',
                  steps=[(f'The fact family uses {a}, {b} and {n}.', f'{a}, {b}, {n}'), (f'{n} ÷ {b}: how many {b}s make {n}?', f'{a} × {b} = {n}'), (f'{n} ÷ {b} = {a}.', a)],
                  calc=dict(v='div', a=n, b=b), focus=False)
    if v < .7:
        a, b = rng.randint(2, 5), rng.randint(2, 4)
        return mk('link', grade, level, f'{a} × {b} = {a * b}, so {a * 10}\u00a0×\u00a0{b}\u00a0=', dig(a * b * 10), read=f'{a} times {b} equals {a * b}. So {a * 10} times {b} equals what?',
                  mistakes=f'{a * b}: forgot the 10 is 10 times bigger. {a * b * 100}: made it 100 times bigger.', say=f'{a * 10} is 10 times {a}, so the answer is 10 times {a * b}.',
                  stuck=f'Use tens: {a} tens × {b} = {a * b} tens (counters as tens).',
                  steps=[(f'{a * 10} is {a} tens.', f'{a} tens'), (f'{a} tens × {b} = {a * b} tens.', f'{a} × {b} = {a * b}'), (f'{a * b} tens is {a * b * 10}.', a * b * 10)],
                  calc=dict(v='mul', a=a * 10, b=b), focus=False)
    return mk('link', grade, level, f'{a} × ? = {n}', dig(b), read=f'{a} times what equals {n}?',
              mistakes=f'{n - a}: subtracted. {n}: copied the total.', say=f'Use division: {n} ÷ {a}.',
              stuck=f'Count in {a}s to {n} and count the jumps (inverse: × and ÷).',
              steps=[(f'Use the inverse: {n} ÷ {a}.', f'{n} ÷ {a}'), (f'Count in {a}s to {n}.', ', '.join(str(a * i) for i in range(1, b + 1))), (f'The missing number is {b}.', b)],
              calc=dict(v='missing', b=a, c=n), focus=False)


def g_compare(grade, level, sup, rng, title):
    v = rng.random()
    if v < .35 or sup:
        t = rng.choice([2, 3, 4, 5, 10] if sup else [3, 4, 5, 6, 8])
        a, b = rng.sample(range(2, 6 if sup else 10), 2)
        x, y = (f'{a} × {t}', f'{b} × {t}') if rng.random() < .5 else (f'{t} × {a}', f'{b} × {t}')
        ri = 0 if a > b else 1
        return mk('compare', grade, level, 'Circle the greater.', circle_text([x, y], ri),
                  mistakes='Picked the one with the bigger number in it, without working out both.',
                  say=f'Both have a {t}. More groups of {t} is greater.', stuck=f'Draw both as groups of {t} and compare (equal groups).',
                  steps=[(f'Work out {x}.', f'{x} = {eval_expr(x)}'), (f'Work out {y}.', f'{y} = {eval_expr(y)}'),
                         (f'{[x, y][ri]} is greater. Circle it.', [x, y][ri])],
                  calc=dict(v='greater'))
    if v < .65:
        a, b = rng.sample([2, 3, 4, 5, 6, 8, 10], 2)
        right = f'{b} × {a}'
        opts, ri = place(rng, right, [f'{a} + {b}', f'{a} × {b + 1}'])
        return mk('compare', grade, level, f'Circle the one equal to {a} × {b}.', circle_text(opts, ri),
                  mistakes=f'{a} + {b}: mixed up × and +. {a} × {b + 1}: one more group.', say='Swap the numbers in a multiplication: the answer stays the same.',
                  stuck=f'Turn an array of {a} rows of {b} on its side (× in any order).',
                  steps=[(f'{a} × {b} = {a * b}.', a * b), ('Work out each card.', ', '.join(f'{o} = {eval_expr(o)}' for o in opts)), (f'{right} = {a * b}. Circle it.', right)],
                  calc=dict(v='equal_to', a=a, b=b))
    n = rng.choice([12, 18, 20, 24, 30, 40])
    ds = [d for d in (2, 3, 4, 5, 6, 10) if n % d == 0]
    d1, d2 = rng.sample(ds, 2)
    x, y = f'{n} ÷ {d1}', f'{n} ÷ {d2}'
    ri = 0 if d1 < d2 else 1
    return mk('compare', grade, level, 'Circle the greater.', circle_text([x, y], ri),
              mistakes='Picked the one with the bigger number: sharing into more groups makes each group smaller.',
              say=f'{n} shared into fewer groups gives more in each group.', stuck=f'Share {n} counters into {d1} groups and into {d2} groups and compare one group (sharing).',
              steps=[(f'{x} = {n // d1}.', n // d1), (f'{y} = {n // d2}.', n // d2), (f'{[x, y][ri]} is greater. Circle it.', [x, y][ri])],
              calc=dict(v='greater'))


# ---------------------------------------------------------------- doubling, halving, odd and even
def _double(grade, level, rng, n, pic, skill='double', small=False):
    pr = f'{n} + {n} =' if small else f'Double {n} ='
    return mk(skill, grade, level, pr, dig(2 * n), P.double_rows(n) if pic else '',
              read=f'{n} and {n} more. How many {_all(grade)}?' if small else f'Double {n} equals what?',
              mistakes=f'{n + 2}: added 2, not {n}. {n}: did not double.', say=f'Double means 2 lots: {n} and {n} more.',
              stuck=f'Show {n} counters and {n} more and count them all (doubles).',
              steps=[('Double means 2 groups of the number.', f'{n} + {n}'), (f'{n} + {n} = {2 * n}.', f'{n} × 2 = {2 * n}'), (f'Double {n} is {2 * n}.', 2 * n)],
              calc=dict(v='double', n=n, pic=pic), focus=pic)


def _half(grade, level, rng, n, pic, skill='double'):
    return mk(skill, grade, level, f'Half of {n} =', dig(n // 2), P.array(2, n // 2, col=P.RED) if pic else '', read=f'Half of {n} equals what?',
              mistakes=f'{n - 2}: took away 2. {n * 2}: doubled.', say=f'Half: 2 equal parts. What doubles to make {n}?',
              stuck=f'Share {n} counters into 2 equal rows and count one row (halves).',
              steps=[('Half means 2 equal parts.', f'{n} ÷ 2'), (f'What doubles to make {n}?', f'{n // 2} + {n // 2} = {n}'), (f'Half of {n} is {n // 2}.', n // 2)],
              calc=dict(v='half', n=n, pic=pic), focus=pic)


def g_double(grade, level, sup, rng, title):
    v = rng.random()
    if sup:
        if v < .55: return _double(grade, level, rng, rng.randint(3, 8), True)
        return _half(grade, level, rng, 2 * rng.randint(2, 6), True)
    if v < .3: return _double(grade, level, rng, rng.choice([rng.randint(6, 15), 10 * rng.randint(2, 5)]), False)
    if v < .6: return _half(grade, level, rng, rng.choice([2 * rng.randint(5, 15), 20 * rng.randint(1, 5)]), False)
    a = rng.randint(2, 5)
    return mk('double', grade, level, f'Double {a} is {2 * a}, so double {a * 10} =', dig(20 * a), read=f'Double {a} is {2 * a}. So double {a * 10} equals what?',
              mistakes=f'{2 * a}: forgot the tens. {a * 10 + 2}: added 2.', say=f'{a * 10} is {a} tens. Double {a} tens is {2 * a} tens.',
              stuck=f'Use ten rods: double {a} tens (doubles of tens).',
              steps=[(f'{a * 10} is {a} tens.', f'{a} tens'), (f'Double {a} tens is {2 * a} tens.', f'{a} + {a} = {2 * a}'), (f'{2 * a} tens is {20 * a}.', 20 * a)],
              calc=dict(v='double', n=10 * a))


def _odd_even_pic(grade, level, rng, n, skill='oddeven'):
    opts = ['odd', 'even']
    ri = opts.index('even' if n % 2 == 0 else 'odd')
    p, l = n // 2, n % 2
    return mk(skill, grade, level, f'Is {n} odd or even?', choice(opts, ri), P.pairs(n),
              mistakes='Odd: 1 cube has no partner. Even: every cube has a partner.',
              say='Look at the pairs. Is 1 cube left over?', stuck='Put cubes in pairs, two by two. Even: no cube is left (pairs).',
              ell='Say "pair: 2". Point to each pair.',
              steps=[('Count the pairs.', f'{p} pairs'), ('Is a cube left over?', f'{l} left over'), (f'{n} is {opts[ri]}.', opts[ri])],
              calc=dict(v='oddeven_pic'))


def g_oddeven(grade, level, sup, rng, title):
    v = rng.random()
    if sup:
        if v < .65: return _odd_even_pic(grade, level, rng, rng.randint(5, 14))
        n = 2 * rng.randint(2, 9)
        return mk('oddeven', grade, level, f'What is the next even number after {n}?', dig(n + 2),
                  mistakes=f'{n + 1}: the next number, not the next even number.', say='Count in 2s from ' + str(n) + '.',
                  stuck='Count in 2s on a number line: the even numbers.', steps=[(f'{n} is even.', n), ('Count on 2.', f'{n} + 2'), (f'The next even number is {n + 2}.', n + 2)],
                  calc=dict(v='nexteven', n=n), focus=False)
    if v < .3: return _odd_even_pic(grade, level, rng, rng.randint(11, 20))
    if v < .75:
        want = rng.choice(['even', 'odd'])
        base = rng.randint(11, 98)
        nums = set()
        right = base if (base % 2 == 0) == (want == 'even') else base + 1
        while len(nums) < 2:
            w = rng.randint(11, 99)
            if (w % 2 == 0) != (want == 'even') and w != right: nums.add(w)
        opts, ri = place(rng, str(right), [str(x) for x in sorted(nums)])
        return mk('oddeven', grade, level, f'Circle the {want} number.', circle_text(opts, ri),
                  mistakes='Looked at the tens digit, not the ones digit.', say='Look at the ones digit. Even numbers end in 0, 2, 4, 6 or 8.',
                  stuck='Count in 2s on a hundred square and look at the ones digits (odd and even).',
                  steps=[('Look at the ones digit of each number.', ', '.join(o[-1] for o in opts)), ('Even ends in 0, 2, 4, 6 or 8.', '0 2 4 6 8'),
                         (f'{right} is {want}. Circle it.', right)],
                  calc=dict(v='oddeven_circle', want=want, opts=opts))
    n = rng.randint(21, 97)
    nxt = n + 2 if n % 2 == 0 else n + 1
    return mk('oddeven', grade, level, f'What is the next even number after {n}?', dig(nxt),
              mistakes=f'{n + 1 if n % 2 == 0 else n + 2}: counted on 1, or 2 from an odd number.', say='Even numbers end in 0, 2, 4, 6 or 8.',
              stuck='Count on from the number and stop at the first number that ends in 0, 2, 4, 6 or 8.',
              steps=[(f'{n} is {"even" if n % 2 == 0 else "odd"}.', n), ('Count on to a number ending in 0, 2, 4, 6 or 8.', f'{n} → {nxt}'), (f'The next even number is {nxt}.', nxt)],
              calc=dict(v='nexteven', n=n), focus=False)


# ---------------------------------------------------------------- how many ways, scaling
CLR = ['red', 'blue', 'green', 'yellow', 'purple', 'orange']


def g_ways(grade, level, sup, rng, title):
    v = rng.random()
    if sup or v < .6:
        a, b = (rng.randint(2, 3), 2) if sup else (rng.randint(3, 4), rng.randint(2, 3))
        sh = rng.sample(CLR, a); so = rng.sample(['blue', 'gray', 'black', 'green'], b)
        return mk('ways', grade, level, 'How many outfits can you make?', dig(a * b), P.outfits(sh, so),
                  read='Pick 1 shirt and 1 pair of shorts. How many different outfits?',
                  mistakes=f'{a + b}: added the shirts and the shorts. {a * b - b}: missed one shirt.',
                  say=f'Keep 1 shirt. Change the shorts. For every shirt there are {b} shorts.',
                  stuck=f'List them in order: the {sh[0]} shirt with each pair of shorts, then the next shirt (a table of the ways).',
                  steps=[(f'Take the {sh[0]} shirt. It goes with {b} pairs of shorts.', f'{b} outfits'),
                         (f'Every shirt goes with {b} pairs of shorts.', ' + '.join([str(b)] * a)), (f'{a} × {b} = {a * b} outfits.', a * b)],
                  calc=dict(v='ways'))
    a, b = rng.randint(3, 6), rng.randint(2, 4)
    return mk('ways', grade, level, f'There are {a} sandwiches and {b} drinks. How many ways to pick 1 of each?', dig(a * b),
              mistakes=f'{a + b}: added instead of finding all the pairs.', say=f'For every sandwich, there are {b} drinks.',
              stuck='Draw a table: keep 1 sandwich, change the drink (combinations).',
              steps=[(f'For every sandwich there are {b} drinks.', f'{b} ways'), (f'{a} sandwiches: {a} groups of {b}.', ' + '.join([str(b)] * a)),
                     (f'{a} × {b} = {a * b} ways.', a * b)],
              calc=dict(v='mul', a=a, b=b))


def g_scale(grade, level, sup, rng, title):
    n1, n2 = rng.sample(NAMES, 2)
    v = rng.random()
    if sup or v < .45:
        base, k = (rng.randint(2, 5), rng.randint(2, 3)) if sup else (rng.randint(3, 8), rng.randint(3, 5))
        tw = 'twice' if k == 2 else f'{k} times'
        return mk('scale', grade, level, f'{n2} has {tw} as many. How many?', dig(k * base),
                  P.bar_scale(n1, n2, base, k), read=f'{n1} has {base}. {n2} has {tw} as many as {n1}. How many does {n2} have?',
                  mistakes=f'{base + k}: added {k}, not {k} groups of {base}.', say=f'{n2}\'s bar is {k} parts. Each part is {base}.',
                  stuck=f'Make {n1}\'s tower of {base} cubes, then {k} towers the same for {n2} (times as many).',
                  steps=[(f'{n1} has {base}.', base), (f'{n2} has {k} parts of {base}.', f'{k} × {base}'), (f'{k} × {base} = {k * base}.', k * base)],
                  calc=dict(v='scale'))
    base, k = rng.randint(3, 10), rng.randint(2, 5)
    if base + k == base * k: base += 1
    right = str(base * k)
    opts, ri = place(rng, right, [str(base + k), str(base * (k + 1))])
    tw = 'twice' if k == 2 else f'{k} times'
    return mk('scale', grade, level, f'Circle the number that is {tw} as many as {base}.', circle_text(opts, ri),
              mistakes=f'{base + k}: added {k}. {base * (k + 1)}: one part too many.', say=f'{tw} as many as {base} is {k} groups of {base}.',
              stuck=f'Draw a bar of {base}, then {k} bars of {base} under it (times as many).',
              steps=[(f'{tw} as many is {k} lots.', f'{k} × {base}'), (f'{k} × {base} = {base * k}.', base * k), (f'Circle {base * k}.', base * k)],
              calc=dict(v='scale_circle', base=base, k=k, opts=opts))


# ---------------------------------------------------------------- bar models and two-step problems (addition and subtraction)
def g_barmodel(grade, level, sup, rng, title):
    if sup:
        a, b = rng.randint(11, 34), rng.randint(11, 24)
        if a % 10 + b % 10 >= 10: b -= b % 10 - rng.randint(0, 9 - a % 10)
        missing = rng.choice(['whole', 'part'])
        w = a + b
        pic = P.bar_whole('?', [(a, str(a)), (b, str(b))]) if missing == 'whole' else P.bar_whole(str(w), [(a, str(a)), (b, '?')])
        ans = w if missing == 'whole' else b
        return mk('barmodel', grade, level, 'Find the missing number.', dig(ans), pic,
                  mistakes='Added when a part was missing, or subtracted when the whole was missing.',
                  say='Is the whole missing, or a part? Whole missing: add. Part missing: subtract.',
                  stuck='Point to the top bar (the whole) and the bars under it (the parts) (part-whole models).',
                  steps=[('Find the whole and the parts.', 'whole on top'), (('The whole is missing: add the parts.', f'{a} + {b}') if missing == 'whole' else
                                                                           ('A part is missing: whole − part.', f'{w} − {a}')),
                         (f'The missing number is {ans}.', ans)],
                  calc=dict(v='bar', whole=None if missing == 'whole' else w, parts=[a, None if missing == 'part' else b]))
    kind = rng.choice(['add', 'left', 'more'])
    name = rng.choice(NAMES)
    if kind == 'add':
        a, b = rng.randint(24, 58), rng.randint(15, 39)
        return mk('barmodel', grade, level, f'There are {a} red apples and {b} green apples. How many apples?', dig(a + b),
                  mistakes=f'{a - b}: subtracted. {a + b - 10}: forgot to exchange 10 ones.', say='Both are parts. The whole is missing: add.',
                  stuck='Draw the bar: ? on top, the two parts under it (part-whole bar model).',
                  steps=[('The whole is missing.', '? on top'), ('Add the parts.', f'{a} + {b}'), (f'{a} + {b} = {a + b} apples.', a + b)],
                  calc=dict(v='add', a=a, b=b), focus=False)
    if kind == 'left':
        a, b = rng.randint(45, 92), rng.randint(16, 38)
        return mk('barmodel', grade, level, f'There are {a} balloons. {b} pop. How many are left?', dig(a - b),
                  mistakes=f'{a + b}: added. A slip when exchanging a ten for 10 ones.', say=f'{a} is the whole. {b} is a part. Subtract.',
                  stuck=f'Draw the bar: {a} on top, {b} and ? under it (part-whole bar model).',
                  steps=[(f'{a} is the whole.', f'{a} on top'), ('Take away the part.', f'{a} − {b}'), (f'{a} − {b} = {a - b} balloons.', a - b)],
                  calc=dict(v='sub', a=a, b=b), focus=False)
    a, b = rng.randint(21, 45), rng.randint(46, 89)
    n2 = rng.choice([x for x in NAMES if x != name])
    return mk('barmodel', grade, level, f'{name} has {a} cards. {n2} has {b}. How many more does {n2} have?', dig(b - a),
              mistakes=f'{a + b}: added. "More" here means the difference.', say='Draw 2 bars and find the difference.',
              stuck=f'Draw a bar for {a} and a longer bar for {b}; the gap is the difference (comparison bar model).',
              steps=[('Two bars: find the difference.', f'{b} − {a}'), (f'{b} − {a} = {b - a}.', b - a), (f'{n2} has {b - a} more.', b - a)],
              calc=dict(v='sub', a=b, b=a), focus=False)


def g_twostep(grade, level, sup, rng, title):
    v = rng.random()
    if sup:
        a, b, c = rng.randint(4, 8), rng.randint(2, 5), rng.randint(2, 4)
        name = rng.choice(NAMES)
        return mk('twostep', grade, level, f'{a} apples, {b} more, {c} eaten. How many now?', dig(a + b - c),
                  P.add_take(a, b, c), read=f'{name} has {a} apples, gets {b} more, then eats {c}. How many apples now?', mistakes=f'{a + b}: did only step 1. {a + b + c}: added all 3 numbers.',
                  say='Step 1: add the new apples. Step 2: take away the ones eaten.',
                  stuck='Act it out with counters: put out the apples, add some, take some away (two steps).',
                  steps=[('Step 1: add.', f'{a} + {b} = {a + b}'), ('Step 2: subtract.', f'{a + b} − {c} = {a + b - c}'), (f'{name} has {a + b - c} apples now.', a + b - c)],
                  calc=dict(v='addtake'))
    ops = rng.choice([('+', '−'), ('−', '−'), ('−', '+'), ('+', '+')])
    a = rng.randint(30, 60)
    b = rng.randint(11, 25); c = rng.randint(8, 19)
    if ops == ('−', '−') and a - b - c < 5: a += 20
    r1 = a + b if ops[0] == '+' else a - b
    r2 = r1 + c if ops[1] == '+' else r1 - c
    story = {('+', '−'): f'A shop has {a} hats, gets {b} more, then sells {c}.',
             ('−', '−'): f'A shop has {a} hats, sells {b}, then sells {c} more.',
             ('−', '+'): f'A shop has {a} hats, sells {b}, then gets {c} more.',
             ('+', '+'): f'A shop has {a} hats, gets {b} more, then gets {c} more.'}[ops]
    if v < .35:
        right = f'{ops[0]} then {ops[1]}'
        alls = ['+ then −', '− then −', '− then +', '+ then +']
        wrong = [w for w in alls if w != right]
        rng.shuffle(wrong)
        opts, ri = place(rng, right, wrong[:2])
        return mk('twostep', grade, level, f'{story} Which 2 steps?', choice(opts, ri),
                  read=f'{story} Which 2 operations do we use?', mistakes='Picked "+" for every step: "sells" means take away.',
                  say='Gets more: add. Sells: subtract. Find step 1, then step 2.', stuck='Act out the story with counters, one step at a time (add or subtract).',
                  steps=[('Step 1.', f'{a} {ops[0]} {b} = {r1}'), ('Step 2.', f'{r1} {ops[1]} {c} = {r2}'), (f'Circle {right}.', right)],
                  calc=dict(v='ops', a=a, b=b, c=c, opts=opts))
    return mk('twostep', grade, level, f'{story} How many hats now?', dig(r2),
              mistakes=f'{r1}: did only step 1.', say='Step 1, then step 2. Write each number sentence.',
              stuck='Draw a bar for each step (two-step problems).',
              steps=[('Step 1.', f'{a} {ops[0]} {b} = {r1}'), ('Step 2.', f'{r1} {ops[1]} {c} = {r2}'), (f'The shop has {r2} hats now.', r2)],
              calc=dict(v='two', a=a, b=b, c=c, ops=list(ops)), focus=False)


# ---------------------------------------------------------------- 2-digit × and ÷ 1-digit
def _mul21_item(grade, level, rng, a, k, pic, skill):
    t, o = divmod(a, 10)
    ex = o * k >= 10
    return mk(skill, grade, level, f'{a} × {k} =', dig(a * k), P.b10_groups(t, o, k) if pic else '', read=f'{a} times {k} equals what?',
              mistakes=(f'{t * k}{o * k}: wrote the ones without exchanging 10 ones for a ten. ' if ex else '') + f'{a + k}: added.',
              say=f'Multiply the ones, then the tens. {"Exchange 10 ones for 1 ten." if ex else ""}'.strip(),
              stuck=f'Build {a} with tens and ones {k} times; count the tens, then the ones (break apart into tens and ones).',
              steps=[(f'Break apart {a} into {t * 10} and {o}.', f'{a} = {t * 10} + {o}'), ('Multiply the ones.', f'{o} × {k} = {o * k}'),
                     ('Multiply the tens.', f'{t * 10} × {k} = {t * 10 * k}'), ('Add the parts.', f'{t * 10 * k} + {o * k} = {a * k}')],
              calc=dict(v='mul', a=a, b=k, pic=pic), focus=pic)


def g_mul21(grade, level, sup, rng, title, exch=False):
    if exch:
        if sup:
            k = rng.choice([2, 3]); a = 10 + rng.randint(5 if k == 2 else 4, 9)
        else:
            k = rng.choice([3, 4, 5]); t = rng.randint(1, 3 if k < 5 else 3); o = rng.randint(10 // k + (1 if 10 % k == 0 else 1), 9)
            a = 10 * t + o
            while (a % 10) * k < 10: a += 1
    else:
        if sup: k = rng.choice([2, 3]); a = 10 * rng.randint(1, 3 if k == 2 else 2) + rng.randint(1, 4 if k == 2 else 3)
        else: k = rng.choice([2, 3, 4]); a = 10 * rng.randint(1, 9 // k) + rng.randint(1, 9 // k)
    sk = 'mul21x' if exch else 'mul21'
    if sup: return _mul21_item(grade, level, rng, a, k, True, sk)
    if rng.random() < .65: return _mul21_item(grade, level, rng, a, k, False, sk)
    kind = rng.choice(['pencils', 'marbles', 'dates'])
    box = {'pencils': 'boxes', 'marbles': 'jars', 'dates': 'bags'}[kind]
    t, o = divmod(a, 10)
    return mk(sk, grade, level, f'There are {k} {box} with {a} {kind} in each. How many {kind}?', dig(a * k),
              mistakes=f'{a + k}: added. {t * k * 10 + (o * k) % 10}: lost the exchanged ten.' if exch else f'{a + k}: added the numbers.',
              say=f'{k} {box} of {a}: {a} × {k}.', stuck=f'Break apart {a} into tens and ones and multiply each part (2-digit × 1-digit).',
              steps=[(f'{k} groups of {a}.', f'{a} × {k}'), ('Multiply the ones, then the tens.', f'{o} × {k} = {o * k}, {t * 10} × {k} = {t * 10 * k}'),
                     ('Add the parts.', f'{t * 10 * k} + {o * k} = {a * k}')],
              calc=dict(v='mul', a=a, b=k))


def g_mul21x(grade, level, sup, rng, title): return g_mul21(grade, level, sup, rng, title, exch=True)


def g_div21(grade, level, sup, rng, title):
    d = rng.choice([2, 3] if sup else [2, 3, 4])
    t, o = rng.randint(1, 9 // d if not sup else min(2, 9 // d)), rng.randint(1, 9 // d if not sup else min(3, 9 // d))
    q = 10 * t + o; n = q * d
    if sup:
        return mk('div21', grade, level, f'{n} ÷ {d} =', dig(q), P.b10_groups(t, o, d), read=f'{n} shared into {d} equal groups. {n} divided by {d} equals what?',
                  mistakes=f'{n - d}: subtracted. {t}{o * d}: shared only the tens.', say=f'Share the tens, then the ones, into {d} groups.',
                  stuck=f'Build {n} with tens and ones and deal them onto {d} plates (sharing tens and ones).',
                  steps=[(f'Share the tens into {d} groups.', f'{t * d} tens ÷ {d} = {t} tens'), (f'Share the ones into {d} groups.', f'{o * d} ÷ {d} = {o}'),
                         ('Count one group.', f'{t * 10} + {o} = {q}')],
                  calc=dict(v='b10share'))
    if rng.random() < .6:
        return mk('div21', grade, level, f'{n} ÷ {d} =', dig(q), read=f'{n} divided by {d} equals what?',
                  mistakes=f'{n - d}: subtracted. {o}{t}: wrote the digits the wrong way round.', say=f'Break apart {n} into {t * d * 10} and {o * d}. Divide each part by {d}.',
                  stuck=f'Build {n} with tens and ones and share them into {d} groups (break apart to divide).',
                  steps=[(f'Break apart {n}.', f'{n} = {t * d * 10} + {o * d}'), (f'Divide each part by {d}.', f'{t * d * 10} ÷ {d} = {t * 10}, {o * d} ÷ {d} = {o}'),
                         ('Add the answers.', f'{t * 10} + {o} = {q}')],
                  calc=dict(v='div', a=n, b=d), focus=False)
    return mk('div21', grade, level, f'Share {n} dates equally into {d} bags. How many in each bag?', dig(q),
              mistakes=f'{d}: wrote the number of bags. {n - d}: subtracted.', say=f'{n} ÷ {d}: share the tens, then the ones.',
              stuck=f'Build {n} with tens and ones and share them onto {d} plates (sharing).',
              steps=[(f'Break apart {n}.', f'{t * d * 10} + {o * d}'), (f'Share each part into {d}.', f'{t * 10} and {o}'), (f'{q} in each bag.', q)],
              calc=dict(v='div', a=n, b=d))


def g_divflex(grade, level, sup, rng, title):
    d = rng.choice([3, 4])
    while True:
        q = rng.randint(11, 19 if sup else 24)
        n = q * d
        if n < 100 and ((n // 10) * 10) % d: break
    p1 = (q // 10) * 10 * d; p2 = n - p1
    v = rng.random()
    if sup:
        return mk('divflex', grade, level, f'{n} ÷ {d} =', dig(q), P.part_whole(str(n), str(p1), str(p2)),
                  read=f'{n} is {p1} and {p2}. {n} divided by {d} equals what?',
                  mistakes=f'{p1 // d}: divided only the first part. {p2 // d}: divided only the second part.',
                  say=f'Divide each part by {d}, then add.', stuck=f'Count in {d}s to {p1} and to {p2} (breaking apart in different ways).',
                  steps=[(f'{n} = {p1} + {p2}: both are in the {d}s count.', f'{p1} + {p2}'), (f'{p1} ÷ {d} = {p1 // d}.', p1 // d), (f'{p2} ÷ {d} = {p2 // d}.', p2 // d),
                         ('Add the answers.', f'{p1 // d} + {p2 // d} = {q}')],
                  calc=dict(v='pw_div', d=d))
    if v < .6:
        return mk('divflex', grade, level, f'{n} ÷ {d} =', dig(q), read=f'{n} divided by {d} equals what?',
                  mistakes=f'{n // 10 // d}{n % 10 // d if n % 10 >= d else ""}: divided the tens and ones without exchanging. {n - d}: subtracted.',
                  say=f'Break apart {n} into 2 numbers in the {d}s count: {p1} and {p2}.', stuck=f'Break apart {n} into {p1} and {p2} and divide each part (breaking apart in different ways).',
                  steps=[(f'Break apart {n} into {p1} and {p2}.', f'{p1} + {p2}'), (f'Divide each part by {d}.', f'{p1 // d} and {p2 // d}'), ('Add.', f'{p1 // d} + {p2 // d} = {q}')],
                  calc=dict(v='div', a=n, b=d), focus=False)
    t10 = (n // 10) * 10
    wrong = [f'{t10} and {n - t10}']
    ok = lambda x: x % d == 0 and (n - x) % d == 0
    alt = next(x for x in (p1 + 10, p1 - 10, p1 + 5, t10 - 10, t10 - 5, 20, 25) if 0 < x < n and x not in (t10, p1) and not ok(x))
    wrong.append(f'{alt} and {n - alt}')
    right = f'{p1} and {p2}'
    opts, ri = place(rng, right, wrong)
    return mk('divflex', grade, level, f'Which split helps to find {n} ÷ {d}?', choice(opts, ri),
              mistakes=f'{t10} and {n - t10}: the tens and ones, but {t10} is not in the {d}s count.',
              say=f'Both parts must be in the {d}s count.', stuck=f'Count in {d}s and find a part near {n} (multiples of {d}).',
              steps=[(f'Both parts must divide by {d}.', f'{d}s: {d}, {2 * d}, {3 * d} …'), (f'{p1} ÷ {d} = {p1 // d} and {p2} ÷ {d} = {p2 // d}.', right), (f'Circle {right}.', right)],
              calc=dict(v='split', n=n, d=d, opts=opts))


def g_remainder(grade, level, sup, rng, title):
    d = rng.randint(2, 5) if sup else rng.randint(3, 6)
    q = rng.randint(2, 4) if sup else rng.randint(3, 9)
    r = rng.randint(1, d - 1)
    n = d * q + r
    v = rng.random()
    if sup:
        if v < .5:
            return mk('remainder', grade, level, f'Make groups of {d}. How many are left over?', dig(r), P.rows_of(n, d),
                      read=f'{n} counters. Make groups of {d}. How many are left over?',
                      mistakes=f'{q}: wrote the groups, not the ones left over. {d - r}: counted the gaps.', say=f'Each row is a group of {d}. Which counters are not in a full group?',
                      stuck=f'Put {n} counters in groups of {d}; the ones that cannot make a group are left over (remainders).',
                      steps=[(f'Each full row is a group of {d}.', f'{q} groups'), ('Count the counters in the short row.', f'{r} left over'), (f'{n} ÷ {d} = {q} r {r}.', r)],
                      calc=dict(v='rem_left', d=d))
        return mk('remainder', grade, level, f'Make groups of {d}. How many full groups?', dig(q), P.rows_of(n, d),
                  read=f'{n} counters. Make groups of {d}. How many full groups?',
                  mistakes=f'{q + 1}: counted the short row as a group. {r}: wrote the remainder.', say=f'Count only the full rows of {d}.',
                  stuck=f'Put {n} counters in groups of {d} and count only the full groups (remainders).',
                  steps=[(f'A full group has {d}.', d), ('Count the full rows.', f'{q} groups'), (f'{n} ÷ {d} = {q} r {r}.', q)],
                  calc=dict(v='rem_groups', d=d))
    if v < .45:
        right = f'{q} r {r}'
        w1 = f'{q - 1} r {r + d}'
        w2 = f'{q + 1} r {r}' if rng.random() < .5 else f'{q} r {r + 1 if r + 1 < d else r - 1}'
        if w2 == right: w2 = f'{q + 1} r {r}'
        opts, ri = place(rng, right, [w1, w2])
        return mk('remainder', grade, level, f'{n} ÷ {d} =', choice(opts, ri), read=f'{n} divided by {d} equals what?',
                  mistakes=f'{w1}: the remainder {r + d} is not less than {d}: make 1 more group. {w2}: a slip counting in {d}s.',
                  say=f'Count in {d}s up to {n} without going past. The remainder is less than {d}.',
                  stuck=f'Count in {d}s on a number line to {n}; the jump that does not fit is the remainder (remainders).',
                  steps=[(f'Count in {d}s up to {n}.', ', '.join(str(d * i) for i in range(1, q + 1))), (f'{q} groups of {d} is {q * d}.', f'{q} × {d} = {q * d}'),
                         ('What is left over?', f'{n} − {q * d} = {r}'), (f'{n} ÷ {d} = {q} r {r}.', right)],
                  calc=dict(v='rem_choice', a=n, b=d, opts=opts), focus=False)
    if v < .75:
        ask = rng.choice(['left', 'bags'])
        pr = f'{n} dates go in bags of {d}. ' + ('How many dates are left over?' if ask == 'left' else 'How many bags are full?')
        ans = r if ask == 'left' else q
        return mk('remainder', grade, level, pr, dig(ans),
                  mistakes=(f'{q}: wrote the bags, not the dates left over.' if ask == 'left' else f'{q + 1}: counted the bag that is not full.'),
                  say=f'{n} ÷ {d}: how many full bags, and how many left?', stuck=f'Count in {d}s to {n} on a number line (remainders).',
                  steps=[(f'{n} ÷ {d}.', f'{n} ÷ {d}'), (f'{q} bags of {d} is {q * d}.', f'{q} × {d} = {q * d}'), (f'{r} dates are left over.', f'{n} − {q * d} = {r}'),
                         (f'The answer is {ans}.', ans)],
                  calc=dict(v='rem_r' if ask == 'left' else 'rem_q', a=n, b=d), focus=False)
    good = rng.sample(range(1, d), 2) if d > 2 else [1, 0]
    bad = d + rng.randint(0, 2)
    opts, ri = place(rng, str(bad), [str(x) for x in good])
    return mk('remainder', grade, level, f'We divide by {d}. Circle the remainder that is not possible.', circle_text(opts, ri),
              mistakes=f'A remainder less than {d} is possible.', say=f'A remainder is always less than {d}: {d} more would make another group.',
              stuck=f'Make groups of {d} with counters: with {d} left over you can make 1 more group (remainders).',
              steps=[(f'The remainder must be less than {d}.', f'< {d}'), ('Check each number.', ', '.join(opts)), (f'{bad} is not less than {d}. Circle it.', bad)],
              calc=dict(v='rem_impossible', d=d, opts=opts))


GEN = {'groups': g_groups, 'array': g_array, 'multiples': g_multiples, 'times': g_times, 'divide': g_divide, 'share': g_share,
       'link': g_link, 'compare': g_compare, 'double': g_double, 'oddeven': g_oddeven, 'ways': g_ways, 'scale': g_scale,
       'barmodel': g_barmodel, 'twostep': g_twostep, 'mul21': g_mul21, 'mul21x': g_mul21x, 'div21': g_div21,
       'divflex': g_divflex, 'remainder': g_remainder}


# ---------------------------------------------------------------- long-term review (earlier grades)
def review(domain, grade, level, rng):
    sup = level == 'Support'
    gi = G.index(grade)
    if domain == 'doubles':
        if gi <= G.index('K'): return _double(grade, level, rng, rng.randint(1, 3) if sup else rng.randint(2, 5), True, 'doubles', small=True)
        if grade == 'G1': return _double(grade, level, rng, rng.randint(3, 6) if sup else rng.randint(5, 10), sup, 'doubles', small=sup)
        if grade == 'G2':
            if rng.random() < .5: return _double(grade, level, rng, rng.randint(4, 9) if sup else rng.randint(8, 20), sup, 'doubles')
            return _half(grade, level, rng, 2 * (rng.randint(3, 8) if sup else rng.randint(6, 20)), sup, 'doubles')
        if rng.random() < .5: return _double(grade, level, rng, rng.randint(11, 25) if sup else rng.randint(16, 49), False, 'doubles')
        return _half(grade, level, rng, 2 * (rng.randint(10, 25) if sup else rng.randint(16, 49)), False, 'doubles')
    if domain == 'groups':
        if gi <= G.index('G1'):
            m = rng.choice([2, 5, 10])
            if sup or rng.random() < .6: return _frames_count(grade, level, sup, rng, m, rng.randint(2, 4 if m == 10 else 5), 'groups')
            return _seq(grade, level, rng, m, m * rng.randint(1, 5), 'groups')
        if sup: return _groups_count(grade, level, sup, rng, rng.randint(2, 4), rng.randint(2, 5), rng.choice(FOOD))
        if rng.random() < .5: return _array_count(grade, level, sup, rng, rng.randint(2, 5), rng.randint(3, 6), 'groups')
        return _groups_count(grade, level, sup, rng, rng.randint(3, 5), rng.randint(3, 6), rng.choice(FOOD))
    if domain == 'tables':
        ts = {'G2': [2, 5, 10] if sup else [2, 3, 4, 5, 10], 'G3': [2, 3, 4, 5, 8, 10] if sup else [3, 4, 6, 7, 8, 9],
              'G4': [3, 4, 6, 7, 8, 9] if sup else [6, 7, 8, 9, 11, 12]}.get(grade, [6, 7, 8, 9, 12])
        t = rng.choice(ts)
        k = rng.randint(2, 5) if sup else rng.randint(2, 10 if gi <= G.index('G3') else 12)
        if sup and grade == 'G2' and rng.random() < .5:
            it = _groups_count(grade, level, sup, rng, k, t if t <= 5 else 5, 'counter', prompt=f'{k} × {t if t <= 5 else 5} =', skill='tables')
            it['read_aloud'] = f'{k} groups of {t if t <= 5 else 5}. {k} times {t if t <= 5 else 5} equals what?'
            return it
        if rng.random() < .6: return _fact(grade, level, rng, k, t, 'tables')
        return _div_fact(grade, level, rng, t, k, 'tables')
    raise ValueError(domain)


# ---------------------------------------------------------------- solve: worked out again, from calc and the picture
def plain(h): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', str(h or ''))).strip()


def eval_expr(s):
    """'4 × 5' -> 20, '18 ÷ 3' -> 6, '3 + 4' -> 7 (one operation, whole numbers)."""
    m = re.fullmatch(r'\s*(\d+)\s*([×÷+−])\s*(\d+)\s*', plain(s))
    a, op, b = int(m.group(1)), m.group(2), int(m.group(3))
    return {'×': a * b, '÷': a / b, '+': a + b, '−': a - b}[op]


def grp_counts(svg_s):
    """the number of objects in each data-grp of a picture."""
    parts = re.split(r'data-grp="', svg_s)[1:]
    return [len(re.findall(r'data-obj="', p)) for p in parts]


def n_obj(svg_s, kind=None):
    return len(re.findall(r'data-obj="' + (re.escape(kind) if kind else r'[^"]+') + '"', svg_s))


def rows(svg_s):
    """counters by row, read from their centers (cy)."""
    cys = [round(float(y)) for y in re.findall(r'<circle cx="[\d.]+" cy="([\d.]+)"', svg_s)]
    return [cys.count(y) for y in sorted(set(cys))]


def _num(v): return f'{v:,}' if v >= 1000 else str(v)


def solve(it):
    c, a, pic = it['calc'], it['answer'], it.get('picture') or ''
    v = c['v']
    if v.startswith('g3_'): return G3.solve_g3(it)
    if v == 'count': return _num(n_obj(pic))
    if v == 'equal':
        good = [i for i, o in enumerate(a['options']) if len(set(grp_counts(o))) == 1]
        return good[0] if len(good) == 1 else -1
    if v == 'array': return _num(n_obj(pic))
    if v == 'arraychoice':
        rs = rows(pic); r, cc = len(rs), rs[0]
        ok = [i for i, o in enumerate(c['opts']) if re.fullmatch(rf'({r} × {cc}|{cc} × {r})', o)]
        return ok[0] if len(ok) == 1 else -1
    if v == 'mul': return _num(c['a'] * c['b'])
    if v == 'div': return _num(c['a'] // c['b']) if c['a'] % c['b'] == 0 else 'not whole'
    if v == 'seq':
        x, y, z = c['shown']; return _num(z + (y - x))
    if v == 'multiple':
        ok = [i for i, o in enumerate(c['opts']) if int(o) % c['m'] == 0]
        return ok[0] if len(ok) == 1 else -1
    if v == 'missing': return _num(c['c'] // c['b'])
    if v == 'jumpsland':
        labels = [int(x) for x in re.findall(r'>(\d+)</text>', pic)]
        step = labels[1] - labels[0]
        return _num(len(re.findall(r'data-jump=', pic)) * step)
    if v == 'rows':
        rs = rows(pic); full = [x for x in rs if x == c['d']]
        return _num(len(full)) if len(full) == len(rs) else 'not whole'
    if v == 'plates':
        g = grp_counts(pic); return _num(len(g)) if set(g) == {c['d']} else 'unequal'
    if v == 'jumps': return _num(len(re.findall(r'data-jump=', pic)))
    if v == 'share':
        k = len(re.findall(r'data-plate=', pic)); n = n_obj(pic)
        return _num(n // k) if n % k == 0 else 'not whole'
    if v == 'group':
        n = n_obj(pic); return _num(n // c['g']) if n % c['g'] == 0 else 'not whole'
    if v == 'linkarr': return _num(len(rows(pic)))
    if v == 'greater':
        vals = [eval_expr(o) for o in a['options']]
        return vals.index(max(vals)) if len(set(vals)) == len(vals) else -1
    if v == 'equal_to':
        ok = [i for i, o in enumerate(a['options']) if eval_expr(o) == c['a'] * c['b']]
        return ok[0] if len(ok) == 1 else -1
    if v == 'double':
        if c.get('pic'): return _num(n_obj(pic))
        return _num(c['n'] + c['n'])
    if v == 'half':
        if c.get('pic'): return _num(rows(pic)[0])
        return _num(c['n'] // 2)
    if v == 'oddeven_pic':
        n = n_obj(pic, 'cube'); return a['options'].index('even' if n % 2 == 0 else 'odd')
    if v == 'oddeven_circle':
        ok = [i for i, o in enumerate(c['opts']) if (int(o) % 2 == 0) == (c['want'] == 'even')]
        return ok[0] if len(ok) == 1 else -1
    if v == 'nexteven':
        x = c['n'] + 1
        while x % 2: x += 1
        return _num(x)
    if v == 'ways': return _num(n_obj(pic, 'shirt') * n_obj(pic, 'shorts'))
    if v == 'scale':
        base = int(re.search(r'data-part="a"[^>]*/>\s*<text[^>]*>(\d+)<', pic).group(1))
        return _num(base * len(re.findall(r'data-part="b"', pic)))
    if v == 'scale_circle':
        ok = [i for i, o in enumerate(c['opts']) if int(o) == c['base'] * c['k']]
        return ok[0] if len(ok) == 1 else -1
    if v == 'bar':
        if c['whole'] is None: return _num(sum(c['parts']))
        return _num(c['whole'] - sum(p for p in c['parts'] if p is not None))
    if v == 'add': return _num(c['a'] + c['b'])
    if v == 'sub': return _num(c['a'] - c['b'])
    if v == 'addtake': return _num(n_obj(pic) - len(re.findall(r'data-cross=', pic)))
    if v in ('two', 'ops'):
        o1 = '+' if c.get('ops', ['+'])[0] == '+' else '−'
        if v == 'two':
            r1 = c['a'] + c['b'] if c['ops'][0] == '+' else c['a'] - c['b']
            return _num(r1 + c['c'] if c['ops'][1] == '+' else r1 - c['c'])
        words = plain(it['prompt'])
        sig = ['+' if 'gets' in s else '−' for s in re.findall(r'(gets \d+|sells \d+)', words)]
        want = f'{sig[0]} then {sig[1]}'
        ok = [i for i, o in enumerate(c['opts']) if o == want]
        return ok[0] if len(ok) == 1 else -1
    if v == 'b10share':
        g = grp_counts(pic)
        parts = re.split(r'data-grp="', pic)[1:]
        val = [10 * len(re.findall(r'data-obj="ten"', p)) + len(re.findall(r'data-obj="one"', p)) for p in parts]
        return _num(val[0]) if len(set(val)) == 1 else 'unequal'
    if v == 'pw_div':
        nums = [int(x) for x in re.findall(r'>(\d+)</text>', pic)]
        whole, p1, p2 = nums
        assert p1 + p2 == whole and p1 % c['d'] == 0 and p2 % c['d'] == 0
        return _num(p1 // c['d'] + p2 // c['d'])
    if v == 'split':
        ok = []
        for i, o in enumerate(c['opts']):
            x, y = map(int, re.findall(r'\d+', o))
            if x + y == c['n'] and x % c['d'] == 0 and y % c['d'] == 0: ok.append(i)
        return ok[0] if len(ok) == 1 else -1
    if v == 'rem_left':
        rs = rows(pic); return _num(sum(x for x in rs if x != c['d']))
    if v == 'rem_groups':
        rs = rows(pic); return _num(sum(1 for x in rs if x == c['d']))
    if v == 'rem_choice':
        q, r = c['a'] // c['b'], c['a'] - c['b'] * (c['a'] // c['b'])
        ok = [i for i, o in enumerate(c['opts']) if o == f'{q} r {r}']
        return ok[0] if len(ok) == 1 else -1
    if v == 'rem_r': return _num(c['a'] % c['b'])
    if v == 'rem_q': return _num(c['a'] // c['b'])
    if v == 'rem_impossible':
        ok = [i for i, o in enumerate(c['opts']) if int(o) >= c['d']]
        return ok[0] if len(ok) == 1 else -1
    raise KeyError(v)


# Grade 3 skills live in bank/muldiv_g3.py (imported last: it uses the helpers above).
from . import muldiv_g3 as G3  # noqa: E402

SKILLS.update(G3.SKILLS)
