"""Grade 3 items for the Multiplication and Division bank (bank/muldiv.py; contract: bank/__init__.py).

Phase 2, Grade 3: every G3 lesson of the bank has its own skill (RULES below, read from the lesson title), at two
levels: Support = smaller numbers, a picture that shows the numbers, fewer words; Core = the lesson's numbers.
Question types follow our G3 lessons' own problems: the 3, 6, 7, 9, 11 and 12 times tables with their division facts
and the lessons' strategies (double the 3s, 5 + 2, 10 - 1, 10 + 1, 10 + 2), multiples of 3, x and / by 10 and 100
with place value counters, x by 1 and 0, / by 1 and itself, three numbers, the properties (turn the array, x 1,
split the array), related facts with tens and hundreds, 2-digit and 3-digit x 1-digit, 2-digit / 1-digit (sharing
tens and ones, remainders), 3-digit / 1-digit by breaking apart, correspondence (1 of each), efficient methods, factor
pairs, patterns on the multiplication chart, input-output tables and two-step problems with the four operations.
Drawings: bank/muldiv_pics.py (our own SVG).

solve_g3() works each answer out again from item['calc'] and, where there is a picture, from what the picture shows
(counters and place value counters are tagged in the SVG and counted or added), never from the generator's result.
"""
import re

from . import muldiv_pics as P


class _Muldiv:
    """bank/muldiv.py's helpers, looked up when used (muldiv imports this module last, so either can load first)."""
    def __getattr__(self, name):
        from . import muldiv
        return getattr(muldiv, name)


M = _Muldiv()

SKILLS = {
    'tablefacts': 'the 3, 6, 7, 9, 11 and 12 times tables: facts, division facts, missing factor, the strategy',
    'muldivby': 'multiply and divide by 6, 7 or 9: groups, facts, stories, the strategy',
    'mult3': 'multiples of 3: count in 3s, circle the multiple, groups of 3, partition to multiply',
    'times10': 'multiply by 10 or 100: place value counters, facts, missing number, stories',
    'div10': 'divide by 10 or 100: how many tens or hundreds, facts, stories',
    'mul01': 'multiply by 1 and by 0',
    'div1': 'divide a number by 1 and by itself',
    'mul3n': 'multiply three numbers: the easiest pair first',
    'props': 'commutative, identity and distributive properties',
    'related': 'related facts with tens and hundreds (3 × 5 = 15, so 3 × 50 = 150)',
    'informal': '2-digit × 1-digit: break apart, multiply each part, add',
    'mul2d': '2-digit × 1-digit with an exchange',
    'mul3d': '3-digit × 1-digit',
    'div2d': '2-digit ÷ 1-digit: share the tens, then the ones',
    'div2dr': '2-digit ÷ 1-digit with a remainder',
    'div3d': '3-digit ÷ 1-digit by breaking apart',
    'corresp': 'correspondence: 1 from each set, multiply to count the ways',
    'efficient': 'efficient multiplication: split, double, or adjust a known fact',
    'factors': 'factor pairs: missing factor, circle a factor, count the pairs',
    'usefactors': 'use a factor pair to multiply',
    'patterns': 'patterns on the multiplication chart: columns, odd and even products',
    'inout': 'input-output tables: the missing output or the rule',
    'twostep4': 'two-step word problems with the four operations',
    'onestep': 'one-step × and ÷ word problems: equal groups, arrays, sharing, grouping, riyals and lengths (facts within 100)',
}

RULES = [('one-step multiplication and division', 'onestep'), ('times-table and division facts', 'tablefacts'), ('3, 6 and 9 times', 'tablefacts'), ('multiply and divide by', 'muldivby'),
         ('multiples of', 'mult3'), ('multiply by 1 and 0', 'mul01'), ('multiply by 10', 'times10'), ('divide by 10', 'div10'),
         ('by 1 and itself', 'div1'), ('multiply three', 'mul3n'), ('properties of multiplication', 'props'),
         ('related facts', 'related'), ('informal written', 'informal'), ('multiply a 2-digit', 'mul2d'),
         ('multiply a 3-digit', 'mul3d'), ('1-digit number (2)', 'div2dr'), ('divide a 2-digit', 'div2d'),
         ('divide a 3-digit', 'div3d'), ('correspondence', 'corresp'), ('efficient multiplication', 'efficient'),
         ('use factor pairs', 'usefactors'), ('factor pairs', 'factors'), ('patterns on the multiplication', 'patterns'),
         ('input-output', 'inout'), ('two-step', 'twostep4')]


def skill_of(title):
    t = title.lower()
    for k, v in RULES:
        if k in t: return v
    raise NotImplementedError(title)


def mk(*a, **k): return M.mk(*a, **k)
def dig(v): return M.dig(v)
def choice(o, r): return M.choice(o, r)
def place(rng, right, wrong): return M.place(rng, right, wrong)
def circle_text(o, r): return M.circle_text(o, r)
def counts(t, k, n=6): return ', '.join(str(t * i) for i in range(1, min(k, n) + 1)) + (' …' if k > n else '')
def nm(v): return f'{v:,}'


def nums_in(title, lo=2, hi=12):
    return [int(x) for x in re.findall(r'\d+', title) if lo <= int(x) <= hi]


def _unique_vals(exprs):
    vals = [ev(e) for e in exprs]
    return len(set(vals)) == len(vals)


# ---------------------------------------------------------------- times tables (3, 6, 7, 9, 11, 12)
STORY = {3: ('wheels', 'tricycle', 'tricycles', '1 tricycle has 3 wheels.'), 6: ('eggs', 'box', 'boxes', '1 box holds 6 eggs.'),
         7: ('days', 'week', 'weeks', '1 week has 7 days.'), 9: ('dates', 'bag', 'bags', '1 bag holds 9 dates.'),
         11: ('players', 'team', 'teams', '1 team has 11 players.'), 12: ('eggs', 'box', 'boxes', '1 box holds 12 eggs.')}


def _strategy(grade, level, rng, t, k, skill):
    """the lesson's own way to the fact: 6 = double 3, 7 = 5 + 2, 9 = 10 - 1, 11 = 10 + 1, 12 = 10 + 2."""
    if t == 6:
        pr, steps = f'3 × {k} = {3 * k}, so 6 × {k} =', [(f'6 is double 3.', f'6 × {k} = double 3 × {k}'), (f'Double {3 * k}.', f'{3 * k} + {3 * k} = {6 * k}')]
        say, mis = f'The 6s are double the 3s. Double {3 * k}.', f'{3 * k + 3}: added 3, not doubled.'
    elif t == 7:
        pr, steps = f'5 × {k} = {5 * k}. 2 × {k} = {2 * k}. 7 × {k} =', [('7 is 5 and 2.', f'7 × {k} = 5 × {k} + 2 × {k}'), ('Add the parts.', f'{5 * k} + {2 * k} = {7 * k}')]
        say, mis = f'7 groups of {k} is 5 lots and 2 lots. Add them.', f'{5 * k * 2 * k}: multiplied the parts. {5 * k}: only the 5s.'
    elif t == 9:
        pr, steps = f'10 × {k} = {10 * k}, so 9 × {k} =', [(f'9 lots is 10 lots take away 1 lot.', f'10 × {k} − {k}'), ('Subtract.', f'{10 * k} − {k} = {9 * k}')]
        say, mis = f'9 groups of {k} is 1 lot less than 10 lots.', f'{10 * k - 1}: took away 1, not {k}.'
    elif t == 11:
        pr, steps = f'10 × {k} = {10 * k}, so 11 × {k} =', [(f'11 lots is 10 lots and 1 lot.', f'10 × {k} + {k}'), ('Add.', f'{10 * k} + {k} = {11 * k}')]
        say, mis = f'11 groups of {k} is 10 lots and 1 more lot.', f'{10 * k + 1}: added 1, not {k}.'
    elif t == 12:
        pr, steps = f'10 × {k} = {10 * k}. 2 × {k} = {2 * k}. 12 × {k} =', [('12 is 10 and 2.', f'12 × {k} = 10 × {k} + 2 × {k}'), ('Add the parts.', f'{10 * k} + {2 * k} = {12 * k}')]
        say, mis = f'12 groups of {k} is 10 lots and 2 lots. Add them.', f'{10 * k + 2}: added 2, not 2 groups of {k}.'
    else:                                               # 3: the 9s are treble the 3s, the 6s double
        u = rng.choice([6, 9])
        pr = f'{k} × 3 = {3 * k}, so {k} × {u} ='
        steps = [(f'{u} is {"double" if u == 6 else "treble"} 3.', f'{"2" if u == 6 else "3"} groups of {3 * k}'), ('Work it out.', f'{" + ".join([str(3 * k)] * (u // 3))} = {u * k}')]
        say, mis = f'The {u}s are {"double" if u == 6 else "3 times"} the 3s.', f'{3 * k + u - 3}: added, not {"doubled" if u == 6 else "trebled"}.'
        return mk(skill, grade, level, pr, dig(k * u), mistakes=mis, say=say, stuck=f'Build {k} × 3 with counters, then make it {u // 3} times (the 3, 6 and 9 times tables).',
                  steps=steps + [(f'{k} × {u} = {k * u}.', k * u)], calc=dict(v='mul', a=k, b=u), focus=False)
    return mk(skill, grade, level, pr, dig(t * k), mistakes=mis, say=say, stuck=f'Draw {k} rows of {t} and split each row (the {t} times table).',
              steps=steps + [(f'{t} × {k} = {t * k}.', t * k)], calc=dict(v='mul', a=t, b=k), focus=False)


def _t_fact(grade, level, rng, t, k, skill):
    return M._fact(grade, level, rng, k, t, skill)


def _t_div(grade, level, rng, t, k, skill):
    return M._div_fact(grade, level, rng, t, k, skill)


def _t_missing(grade, level, rng, t, k, skill):
    n = t * k
    left = rng.random() < .5
    eq = f'? × {t} = {n}' if left else f'{t} × ? = {n}'
    return mk(skill, grade, level, eq, dig(k), read=eq.replace('?', 'what').replace('×', 'times').replace('=', 'equals') + '?',
              mistakes=f'{n - t}: subtracted. {k + 1} or {k - 1}: a slip in the {t}s.', say=f'How many {t}s make {n}? Think {n} ÷ {t}.',
              stuck=f'Count in {t}s to {n} and count the jumps on your fingers (the {t} times table).',
              steps=[(f'Use the inverse: {n} ÷ {t}.', f'{n} ÷ {t}'), (f'Count in {t}s to {n}.', counts(t, k)), (f'The missing number is {k}.', k)],
              calc=dict(v='g3_findx', eq=eq), focus=False)


def _t_story(grade, level, rng, t, k, skill, div=False):
    things, one, many, phrase = STORY[t]
    n = t * k
    if div:
        return mk(skill, grade, level, f'{n} {things}. {phrase} How many {many}?', dig(k),
                  mistakes=f'{t}: wrote the number in 1 {one}. {n - t}: subtracted.', say=f'How many groups of {t} make {n}? {n} ÷ {t}.',
                  stuck=f'Count in {t}s to {n}; each {t} is 1 {one} (grouping).',
                  steps=[(f'Make groups of {t}.', f'{n} ÷ {t}'), (f'Count in {t}s to {n}.', counts(t, k)), (f'{k} {many}.', k)],
                  calc=dict(v='div', a=n, b=t))
    return mk(skill, grade, level, f'{phrase} How many {things} in {k} {many}?', dig(n),
              mistakes=f'{t + k}: added. {n - t}: one {one} short.', say=f'{k} {many} of {t}: {k} × {t}.',
              stuck=f'Draw {k} {many} with {t} in each. Count in {t}s (equal groups).',
              steps=[(f'{k} groups of {t}.', f'{k} × {t}'), (f'Count in {t}s.', counts(t, k)), (f'{k} × {t} = {n} {things}.', n)],
              calc=dict(v='mul', a=k, b=t))


def _t_support(grade, level, rng, t, skill, div=False):
    """a picture of the groups: plates of counters (3 to 9), or tens and ones in boxes (11, 12)."""
    k = rng.randint(2, 4 if t <= 7 else 3)
    n = t * k
    if t >= 11:
        pic = P.b10_groups(1, t - 10, k)
        if div:
            return mk(skill, grade, level, f'{n} ÷ {t} =', dig(k), pic, read=f'{n} in groups of {t}. {n} divided by {t} equals what?',
                      mistakes=f'{t}: wrote the group size. {n - t}: subtracted.', say=f'Each box is {t}: 1 ten and {t - 10} ones. How many boxes?',
                      stuck=f'Build {t} with a ten and {t - 10} ones, again and again, until you reach {n} (grouping).',
                      steps=[(f'Each box shows {t}.', f'10 + {t - 10} = {t}'), ('Count the boxes.', f'{k} boxes'), (f'{n} ÷ {t} = {k}.', k)],
                      calc=dict(v='g3_b10grp', d=t))
        return mk(skill, grade, level, f'{k} × {t} =', dig(n), pic, read=f'{k} groups of {t}. {k} times {t} equals what?',
                  mistakes=f'{k * 10 + t - 10}: added the ones only once. {k + t}: added.', say=f'Count the tens, then the ones.',
                  stuck=f'Count the ten rods: {k} tens. Then count the ones (10 and {t - 10} more).',
                  steps=[('Count the tens.', f'{k} tens = {10 * k}'), ('Count the ones.', f'{k} × {t - 10} = {k * (t - 10)}'), ('Add.', f'{10 * k} + {k * (t - 10)} = {n}')],
                  calc=dict(v='g3_b10sum'))
    if div:                                     # rows of t: each row is a group (compact for 6 to 9 in a group)
        return mk(skill, grade, level, f'{n} ÷ {t} =', dig(k), P.rows_of(n, t, s=30), read=f'{n} counters in rows of {t}. {n} divided by {t} equals what?',
                  mistakes=f'{t}: wrote the group size. {n - t}: subtracted.', say=f'Each row is a group of {t}. How many rows?',
                  stuck=f'Put {n} counters into rows of {t} and count the rows (grouping).',
                  steps=[(f'Each row has {t}.', f'{t} in a row'), ('Count the rows.', f'{k} rows'), (f'{n} ÷ {t} = {k}.', k)],
                  calc=dict(v='rows', d=t))
    if rng.random() < .35 and k <= 4 and n <= 48: return M._jumps_land(grade, level, rng, t, k, skill)
    if t <= 5: return _groups(grade, level, k, t, f'{k} × {t} =', f'{k} groups of {t}. {k} times {t} equals what?', skill)
    return mk(skill, grade, level, f'{k} × {t} =', dig(n), P.array(k, t, s=30), read=f'{k} rows of {t}. {k} times {t} equals what?',
              mistakes=f'{k + t}: added the rows and the columns. {n - t}: missed a row.', say=f'{k} rows of {t}. Count in {t}s, row by row.',
              stuck=f'Cover all but 1 row. Count it, then count on in {t}s (arrays).',
              steps=[('Count the rows.', f'{k} rows'), ('Count 1 row.', f'{t} in a row'), (f'Count in {t}s.', counts(t, k)), (f'{k} × {t} = {n}.', n)],
              calc=dict(v='count'))


def plates(k, n):
    """k plates of n counters, drawn smaller than Grade 2's (up to 12 on a plate), so 3 or 4 plates fit a card."""
    best = None
    for per in range(1, k + 1):
        s = P.groups([n] * k, 'counter', s=30 if n > 5 else 36, per_row=per)
        w, h = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s).groups())
        score = max(w / 340, h / 230)                 # the layout that prints biggest in a card about 340 by 230 units
        if not best or score < best[0]: best = (score, s)
    return best[1]


def _groups(grade, level, k, n, prompt, read, skill):
    return mk(skill, grade, level, prompt, dig(k * n), plates(k, n), read=read,
              mistakes=f'{k + n}: added the groups and the number in a group. {k * n - n}: missed a group.',
              say=f'How many groups? How many in each group? Count in {n}s.',
              stuck=f'Show {k} plates with {n} counters on each. Count on in {n}s, 1 plate at a time (equal groups).',
              steps=[('Count the groups.', f'{k} groups'), ('Count 1 group.', f'{n} in each group'), (f'Count in {n}s.', counts(n, k)), (f'{k} × {n} = {k * n}.', k * n)],
              calc=dict(v='count'))


def g_tablefacts(grade, level, sup, rng, title):
    ts = nums_in(title) or [6]
    t = rng.choice(ts if len(ts) == 1 else ([3, 6] if sup else ts))
    v = rng.random()
    if sup: return _t_support(grade, level, rng, t, 'tablefacts', div=v < .35)
    k = rng.randint(2, 12 if t >= 11 else 10)
    if v < .25: return _t_fact(grade, level, rng, t, k, 'tablefacts')
    if v < .5: return _t_div(grade, level, rng, t, k, 'tablefacts')
    if v < .65: return _t_missing(grade, level, rng, t, k, 'tablefacts')
    if v < .9: return _strategy(grade, level, rng, t, rng.randint(3, 9), 'tablefacts')
    return M._circle_multiple(grade, level, False, rng, t, 'tablefacts') if t <= 9 else _t_story(grade, level, rng, t, k, 'tablefacts')


def g_muldivby(grade, level, sup, rng, title):
    t = (nums_in(title) or [7])[0]
    v = rng.random()
    if sup:
        if t in (6, 7) and v < .3:
            r, c2 = rng.randint(2, 4), t - 5
            return mk('muldivby', grade, level, f'{r} × {t} =', dig(r * t), P.split_array(r, 5, c2),
                      read=f'{r} rows of {t}. Each row is 5 blue and {c2} red. {r} times {t} equals what?',
                      mistakes=f'{r * 5}: counted only the blue. {r + t}: added.', say=f'{r} rows of 5 and {r} rows of {c2}. Add them.',
                      stuck=f'Cover the red counters: {r} × 5. Then the red: {r} × {c2} (split {t} into 5 and {c2}).',
                      steps=[('Blue: 5 in each row.', f'{r} × 5 = {5 * r}'), (f'Red: {c2} in each row.', f'{r} × {c2} = {c2 * r}'), ('Add.', f'{5 * r} + {c2 * r} = {t * r}')],
                      calc=dict(v='count'))
        return _t_support(grade, level, rng, t, 'muldivby', div=v > .65)
    k = rng.randint(2, 10)
    if v < .2: return _t_fact(grade, level, rng, t, k, 'muldivby')
    if v < .4: return _t_div(grade, level, rng, t, k, 'muldivby')
    if v < .55: return _t_story(grade, level, rng, t, rng.randint(3, 9), 'muldivby')
    if v < .75: return _t_story(grade, level, rng, t, rng.randint(3, 9), 'muldivby', div=True)
    return _strategy(grade, level, rng, t, rng.randint(3, 9), 'muldivby')


# ---------------------------------------------------------------- multiples of 3
def g_mult3(grade, level, sup, rng, title):
    m = (nums_in(title) or [3])[0]
    v = rng.random()
    if sup:
        if v < .4:
            k = rng.randint(2, 4)
            return _groups(grade, level, k, m, 'How many counters?', f'{k} groups of {m}. How many counters?', 'mult3')
        if v < .7: return M._seq(grade, level, rng, m, m * rng.randint(1, 3), 'mult3')
        return M._jumps_land(grade, level, rng, m, rng.randint(2, 4), 'mult3')
    if v < .25: return M._seq(grade, level, rng, m, m * rng.randint(4, 9), 'mult3')
    if v < .5: return M._circle_multiple(grade, level, False, rng, m, 'mult3')
    if v < .75: return _t_fact(grade, level, rng, m, rng.randint(4, 12), 'mult3')
    a = rng.randint(13, 19)
    eq = f'{a} × {m} = {10 * m} + ?'
    return mk('mult3', grade, level, eq, dig((a - 10) * m), read=f'{a} times {m} equals {10 * m} plus what?',
              mistakes=f'{a - 10}: wrote the ones, not {a - 10} × {m}. {a * m}: wrote the whole product.',
              say=f'Break apart {a} into 10 and {a - 10}. 10 × {m} = {10 * m}. What is {a - 10} × {m}?',
              stuck=f'Split {a} rows of {m} into 10 rows and {a - 10} rows (partition to multiply).',
              steps=[(f'{a} = 10 + {a - 10}.', f'10 × {m} + {a - 10} × {m}'), (f'{a - 10} × {m} = {(a - 10) * m}.', (a - 10) * m),
                     (f'{a} × {m} = {10 * m} + {(a - 10) * m} = {a * m}.', (a - 10) * m)],
              calc=dict(v='g3_findx', eq=eq), focus=False)


# ---------------------------------------------------------------- × and ÷ by 10 and 100
def g_times10(grade, level, sup, rng, title):
    m = 100 if '100' in title else 10
    w = 'tens' if m == 10 else 'hundreds'
    v = rng.random()
    if sup:
        k = rng.randint(2, 8 if m == 10 else 6)
        pic = P.pv_grid([m] * k, per_row=min(k, 4))
        if v < .6:
            return mk('times10', grade, level, f'{k} × {m} =', dig(k * m), pic, read=f'{k} counters of {m}. {k} times {m} equals what?',
                      mistakes=f'{k + m}: added. {k * m // 10 if m == 100 else k}: lost a zero.', say=f'Count in {m}s: {counts(m, k, 4)}',
                      stuck=f'Touch each counter and count in {m}s (multiply by {m}).',
                      steps=[(f'Each counter is {m}.', m), (f'Count in {m}s.', counts(m, k, 5)), (f'{k} {w} = {nm(k * m)}.', nm(k * m))],
                      calc=dict(v='g3_pvsum'))
        return mk('times10', grade, level, f'? × {m} = {nm(k * m)}', dig(k), pic, read=f'What times {m} equals {nm(k * m)}? Count the counters.',
                  mistakes=f'{k * m}: copied the total. {k * 10 if m == 100 else k * 100}: the wrong number of zeros.', say=f'How many {w} make {nm(k * m)}?',
                  stuck=f'Count the counters of {m} (how many {w}).',
                  steps=[(f'Each counter is {m}.', m), ('Count the counters.', f'{k} {w}'), (f'{k} × {m} = {nm(k * m)}.', k)],
                  calc=dict(v='g3_pvcount', m=m))
    n = rng.randint(11, 99) if m == 10 else rng.randint(3, 45)
    if v < .45:
        eq = f'{n} × {m} =' if rng.random() < .6 else f'{m} × {n} ='
        return mk('times10', grade, level, eq, dig(n * m), read=eq.replace('×', 'times').replace('=', 'equals what?'),
                  mistakes=f'{n}{"0" if m == 100 else ""}: {"one zero, not two" if m == 100 else "did not move the digits"}. {n + m}: added.',
                  say=f'× {m}: every digit moves {"1 place" if m == 10 else "2 places"} to the left. A 0 holds the {"ones" if m == 10 else "tens and ones"}.',
                  stuck=f'Put {n} on a place value chart and move each digit {"1 place" if m == 10 else "2 places"} left (multiply by {m}).',
                  steps=[(f'{n} ones become {n} {w}.', f'{n} {w}'), (f'Move each digit {"1 place" if m == 10 else "2 places"} left.', nm(n * m)), (f'{n} × {m} = {nm(n * m)}.', nm(n * m))],
                  calc=dict(v='mul', a=n, b=m), focus=False)
    if v < .7:
        eq = f'? × {m} = {nm(n * m)}'
        return mk('times10', grade, level, eq, dig(n), read=f'What times {m} equals {nm(n * m)}?',
                  mistakes=f'{nm(n * m)}: copied the total. {n * 10 if m == 100 else n // 10 or n}: moved the digits the wrong number of places.',
                  say=f'How many {w} are in {nm(n * m)}?', stuck=f'Use a place value chart: move the digits back {"1 place" if m == 10 else "2 places"} (multiply by {m}).',
                  steps=[(f'{nm(n * m)} is {n} {w}.', f'{n} {w}'), (f'{n} × {m} = {nm(n * m)}.', f'{n} × {m}'), (f'The missing number is {n}.', n)],
                  calc=dict(v='g3_findx', eq=eq), focus=False)
    k = rng.randint(3, 9) if m == 100 else rng.randint(12, 45)
    thing, box = rng.choice([('pencils', 'box'), ('dates', 'box'), ('cards', 'pack')])
    return mk('times10', grade, level, f'1 {box} has {m} {thing}. How many {thing} in {k} {box}{"es" if box == "box" else "s"}?', dig(k * m),
              mistakes=f'{k + m}: added. {k * (m // 10) if m == 100 else k}: lost a zero.', say=f'{k} groups of {m}: {k} × {m}.',
              stuck=f'Count in {m}s, or write {k} and move the digits {"1 place" if m == 10 else "2 places"} left (multiply by {m}).',
              steps=[(f'{k} groups of {m}.', f'{k} × {m}'), (f'{k} {w}.', nm(k * m)), (f'There are {nm(k * m)} {thing}.', nm(k * m))],
              calc=dict(v='mul', a=k, b=m))


def g_div10(grade, level, sup, rng, title):
    m = 100 if '100' in title else 10
    w = 'tens' if m == 10 else 'hundreds'
    v = rng.random()
    if sup:
        k = rng.randint(3, 8 if m == 10 else 6)
        n = k * m
        return mk('div10', grade, level, f'{nm(n)} ÷ {m} =', dig(k), P.pv_grid([m] * k, per_row=min(k, 4)),
                  read=f'How many {w} are in {nm(n)}? {nm(n)} divided by {m} equals what?',
                  mistakes=f'{nm(n)}: copied the number. {n // 10 if m == 100 else n}: moved the digits the wrong number of places.',
                  say=f'Count the counters of {m}: how many {w} make {nm(n)}?', stuck=f'Group the counters and count how many {w} (divide by {m}).',
                  steps=[(f'Each counter is {m}.', m), ('Count the counters.', f'{k} {w}'), (f'{nm(n)} ÷ {m} = {k}.', k)],
                  calc=dict(v='g3_pvcount', m=m, n=n))
    q = rng.randint(11, 99) if m == 10 else rng.randint(3, 45)
    n = q * m
    if v < .55:
        return mk('div10', grade, level, f'{nm(n)} ÷ {m} =', dig(q), read=f'{nm(n)} divided by {m} equals what?',
                  mistakes=f'{nm(n * m)}: multiplied. {n // 10 if m == 100 else n}: moved the digits only {"1 place" if m == 100 else "0 places"}.',
                  say=f'÷ {m}: every digit moves {"1 place" if m == 10 else "2 places"} to the right.',
                  stuck=f'Put {nm(n)} on a place value chart and move each digit {"1 place" if m == 10 else "2 places"} right (divide by {m}).',
                  steps=[(f'How many {w} are in {nm(n)}?', f'{q} {w}'), (f'Move each digit {"1 place" if m == 10 else "2 places"} right.', q), (f'{nm(n)} ÷ {m} = {q}.', q)],
                  calc=dict(v='div', a=n, b=m), focus=False)
    if v < .75:
        return mk('div10', grade, level, f'How many {w} are in {nm(n)}?', dig(q),
                  mistakes=f'{q // 10 or q}: counted the {"hundreds" if m == 10 else "thousands"} only.', say=f'{nm(n)} ÷ {m}: how many {w}?',
                  stuck=f'Exchange each {"hundred for 10 tens" if m == 10 else "thousand for 10 hundreds"} and count (divide by {m}).',
                  steps=[(f'Find {nm(n)} ÷ {m}.', f'{nm(n)} ÷ {m}'), (f'Move the digits {"1 place" if m == 10 else "2 places"} right.', q), (f'There are {q} {w}.', q)],
                  calc=dict(v='div', a=n, b=m), focus=False)
    thing, one, box = rng.choice([('dates', 'box', 'boxes'), ('pencils', 'box', 'boxes'), ('cards', 'pack', 'packs')])
    return mk('div10', grade, level, f'{nm(n)} {thing}. {m} go in each {one}. How many {box}?', dig(q),
              mistakes=f'{m}: wrote the number in each. {nm(n - m)}: subtracted.', say=f'Groups of {m}: {nm(n)} ÷ {m}.',
              stuck=f'Count in {m}s to {nm(n)}, or move the digits {"1 place" if m == 10 else "2 places"} right (divide by {m}).',
              steps=[(f'Make groups of {m}.', f'{nm(n)} ÷ {m}'), (f'{nm(n)} is {q} {w}.', q), (f'{q} {box}.', q)],
              calc=dict(v='div', a=n, b=m))


# ---------------------------------------------------------------- × 1 and 0, ÷ 1 and itself
def g_mul01(grade, level, sup, rng, title):
    v = rng.random()
    if sup:
        k = rng.randint(2, 5)
        z = v < .45
        return mk('mul01', grade, level, f'{k} × {0 if z else 1} =', dig(0 if z else k), P.groups([0 if z else 1] * k, 'apple'),
                  read=f'{k} plates. {"No apples on each plate" if z else "1 apple on each plate"}. {k} times {0 if z else 1} equals what?',
                  mistakes=(f'{k}: counted the plates, not the apples.' if z else f'1: wrote the apples on 1 plate. {k + 1}: added.'),
                  say=('Count the apples. Empty plates: 0 apples.' if z else 'Count the apples: 1 on each plate.'),
                  stuck=('Any number × 0 = 0. Show empty plates and count the apples together.' if z else 'Any number × 1 = the same number. Touch each apple and count.'),
                  steps=[(f'There are {k} plates.', f'{k} groups'), (f'Each plate has {0 if z else 1}.', f'{k} × {0 if z else 1}'), (f'{k} × {0 if z else 1} = {0 if z else k}.', 0 if z else k)],
                  calc=dict(v='count'))
    a = rng.randint(6, 99)
    if v < .3:
        z = rng.random() < .5
        eq = rng.choice([f'{a} × {0 if z else 1} =', f'{0 if z else 1} × {a} ='])
        return mk('mul01', grade, level, eq, dig(0 if z else a), read=eq.replace('×', 'times').replace('=', 'equals what?'),
                  mistakes=(f'{a}: × 0 is 0, not the same number.' if z else f'{a + 1}: added 1. 1: mixed up × 1 and × 0.'),
                  say=('Any number × 0 = 0.' if z else 'Any number × 1 = the same number.'),
                  stuck=(f'{a} plates with nothing on them: 0 in all (multiply by 0).' if z else f'{a} plates with 1 on each: {a} in all (multiply by 1).'),
                  steps=[('Look for × 1 or × 0.', '× 0' if z else '× 1'), (('× 0: nothing in each group.', 0) if z else ('× 1: the number stays the same.', a)),
                         (f'{eq} {0 if z else a}', 0 if z else a)],
                  calc=dict(v='g3_expr', e=eq.rstrip(' =')), focus=False)
    if v < .5:
        eq = rng.choice([f'? × 1 = {a}', f'1 × ? = {a}', f'{a} × ? = {a}'])
        return mk('mul01', grade, level, eq, dig(1 if eq.startswith(f'{a} ×') else a), read=eq.replace('?', 'what').replace('×', 'times').replace('=', 'equals') + '?',
                  mistakes='Mixed up the number and the 1.', say='Any number × 1 = the same number.', stuck=f'Think: {a} groups of 1, or 1 group of {a} (multiply by 1).',
                  steps=[('× 1 keeps the number the same.', f'{a} × 1 = {a}'), ('Find the missing number.', eq), (f'The missing number is {1 if eq.startswith(f"{a} ×") else a}.', 1 if eq.startswith(f'{a} ×') else a)],
                  calc=dict(v='g3_findx', eq=eq), focus=False)
    if v < .75:
        b, c = rng.randint(2, 9), rng.randint(2, 9)
        e = f'{b} × 1 × {c}'
        return mk('mul01', grade, level, f'{e} =', dig(b * c), read=f'{b} times 1 times {c} equals what?',
                  mistakes=f'{b + 1 + c}: added. {b * c + 1}: added the 1.', say='The 1 does not change the number.',
                  stuck=f'First {b} × 1 = {b}. Then {b} × {c} (multiply by 1).',
                  steps=[(f'{b} × 1 = {b}.', b), (f'{b} × {c} = {b * c}.', b * c), (f'{e} = {b * c}.', b * c)],
                  calc=dict(v='g3_expr', e=e), focus=False)
    b = rng.randint(3, 9)
    opts, ri = place(rng, f'{b} × 0', [f'{b} × 1', f'{b} + 0'])
    return mk('mul01', grade, level, 'Circle the one that equals 0.', circle_text(opts, ri),
              mistakes=f'{b} + 0: adding 0 keeps the number. {b} × 1: the number stays the same.', say='Only × 0 makes 0.',
              stuck=f'{b} plates with 0 on each plate: 0 in all (multiply by 0).',
              steps=[('Work out each one.', ', '.join(f'{o} = {ev(o)}' for o in opts)), ('Find the 0.', f'{b} × 0 = 0'), (f'Circle {b} × 0.', f'{b} × 0')],
              calc=dict(v='g3_eq', target=0, opts=opts))


def g_div1(grade, level, sup, rng, title):
    v = rng.random()
    if sup:
        if v < .5:
            n = rng.randint(2, 4)
            return mk('div1', grade, level, f'{n} ÷ {n} =', dig(1), P.share(n, n), read=f'Share {n} counters onto {n} plates. {n} divided by {n} equals what?',
                      mistakes=f'{n}: wrote the counters, not 1 plate. 0: thought it was nothing.', say='Give 1 to each plate. How many on each plate?',
                      stuck=f'Deal {n} counters onto {n} plates: 1 each (divide a number by itself).',
                      steps=[(f'{n} counters, {n} plates.', f'{n} ÷ {n}'), ('Give 1 to each plate.', '1 each'), (f'{n} ÷ {n} = 1.', 1)],
                      calc=dict(v='share'))
        n = rng.randint(3, 8)
        return mk('div1', grade, level, f'{n} ÷ 1 =', dig(n), P.share(n, 1), read=f'Share {n} counters onto 1 plate. {n} divided by 1 equals what?',
                  mistakes=f'1: wrote the plates. {n - 1}: subtracted.', say='1 plate gets all the counters.',
                  stuck=f'Put all {n} counters on 1 plate and count them (divide by 1).',
                  steps=[('There is 1 plate.', '1 group'), ('All the counters go on it.', f'{n} counters'), (f'{n} ÷ 1 = {n}.', n)],
                  calc=dict(v='share'))
    n = rng.randint(6, 99)
    if v < .5:
        e = rng.choice([f'{n} ÷ 1', f'{n} ÷ {n}'])
        ans = n if e.endswith('÷ 1') else 1
        return mk('div1', grade, level, f'{e} =', dig(ans), read=f'{e.replace("÷", "divided by")} equals what?',
                  mistakes=('1: mixed up ÷ 1 and ÷ itself.' if ans == n else f'{n}: mixed up ÷ itself and ÷ 1. 0: subtracted.'),
                  say=('÷ 1: the number stays the same.' if ans == n else 'A number ÷ itself = 1.'),
                  stuck=(f'Share {n} into 1 group: all {n} are in it (divide by 1).' if ans == n else f'Make groups of {n} from {n}: 1 group (divide by itself).'),
                  steps=[('Look at the number you divide by.', e), (('÷ 1 keeps the number.', n) if ans == n else ('A number ÷ itself is 1.', 1)), (f'{e} = {ans}.', ans)],
                  calc=dict(v='g3_expr', e=e), focus=False)
    if v < .75:
        eq = rng.choice([f'? ÷ 1 = {n}', f'{n} ÷ ? = 1', f'{n} ÷ ? = {n}'])
        ans = n if eq.startswith('?') else (n if eq.endswith('= 1') else 1)
        return mk('div1', grade, level, eq, dig(ans), read=eq.replace('?', 'what').replace('÷', 'divided by').replace('=', 'equals') + '?',
                  mistakes='Mixed up ÷ 1 and ÷ the number itself.', say='÷ 1: the number stays the same. A number ÷ itself = 1.',
                  stuck='Use counters: share into 1 group, or make groups as big as the number (dividing by 1 and itself).',
                  steps=[('Read the fact.', eq), ('÷ 1 keeps the number. ÷ itself makes 1.', ans), (f'The missing number is {ans}.', ans)],
                  calc=dict(v='g3_findx', eq=eq), focus=False)
    n = 2 * rng.randint(3, 9)
    opts, ri = place(rng, f'{n} ÷ {n}', [f'{n} ÷ 1', f'{n} ÷ 2'])
    return mk('div1', grade, level, 'Circle the one that equals 1.', circle_text(opts, ri),
              mistakes=f'{n} ÷ 1 = {n}, not 1.', say='A number ÷ itself = 1.', stuck=f'{n} counters in groups of {n}: 1 group (divide by itself).',
              steps=[('Work out each one.', ', '.join(f'{o} = {nm(int(ev(o)))}' for o in opts)), ('Find the 1.', f'{n} ÷ {n} = 1'), (f'Circle {n} ÷ {n}.', f'{n} ÷ {n}')],
              calc=dict(v='g3_eq', target=1, opts=opts))


# ---------------------------------------------------------------- three numbers, properties, related facts
def g_mul3n(grade, level, sup, rng, title):
    v = rng.random()
    if sup:
        k, r, c = rng.randint(2, 3), rng.randint(1, 2), rng.randint(2, 4)
        if k == 3: c = min(c, 3)
        if r == 1 and c == 2: c = 3
        return mk('mul3n', grade, level, f'{r} × {c} × {k} =', dig(r * c * k), P.arrays(k, r, c, s=30),
                  read=f'{k} arrays. Each is {r} row{"s" if r > 1 else ""} of {c}. {r} times {c} times {k} equals what?',
                  mistakes=f'{r * c}: counted only 1 array. {r + c + k}: added.', say=f'First {r} × {c} in 1 array. Then {k} arrays.',
                  stuck=f'Count 1 array: {r} × {c} = {r * c}. Then count in {r * c}s, 1 array at a time (multiply 3 numbers).',
                  steps=[(f'1 array: {r} × {c}.', f'{r} × {c} = {r * c}'), (f'{k} arrays.', f'{r * c} × {k}'), (f'{r * c} × {k} = {r * c * k}.', r * c * k)],
                  calc=dict(v='count'))
    x = rng.randint(3, 9)
    a, b, c = rng.choice([(2, x, 5), (5, x, 2), (x, 2, 5), (3, 4, 2), (2, 3, 4), (4, 5, 3), (2, x, 3), (x, 5, 2)])
    e = f'{a} × {b} × {c}'
    if v < .6:
        pair = (a, c) if a * c in (10, 20) or (a, c) in ((2, 5), (5, 2)) else (a, b)
        return mk('mul3n', grade, level, f'{e} =', dig(a * b * c), read=f'{a} times {b} times {c} equals what?',
                  mistakes=f'{a + b + c}: added. {a * b + c}: added the last number.', say='Multiply 2 numbers first. Pick the easiest pair, like 2 × 5.',
                  stuck=f'Write the 3 numbers on cards. Multiply 2 of them, then the third (multiply 3 numbers).',
                  steps=[(f'Easiest pair first: {pair[0]} × {pair[1]}.', pair[0] * pair[1]), ('Then multiply by the third number.', f'{pair[0] * pair[1]} × {a * b * c // (pair[0] * pair[1])}'),
                         (f'{e} = {a * b * c}.', a * b * c)],
                  calc=dict(v='g3_expr', e=e), focus=False)
    right = f'{a * b} × {c}'
    wrong = [f'{a + b} × {c}', f'{a} × {b + c}']
    if not _unique_vals([right] + wrong): wrong = [f'{a * b} + {c}', f'{a} + {b * c}']
    opts, ri = place(rng, right, wrong)
    return mk('mul3n', grade, level, f'Circle the one equal to {e}.', circle_text(opts, ri),
              mistakes=f'{a + b} × {c}: added the first 2 numbers.', say=f'{a} × {b} first, then × {c}.',
              stuck=f'Work out {a} × {b} = {a * b}. Find the card with {a * b} × {c} (multiply 3 numbers).',
              steps=[(f'{a} × {b} = {a * b}.', a * b), (f'So {e} = {a * b} × {c}.', right), (f'Circle {right}.', right)],
              calc=dict(v='g3_eq', e=e, opts=opts))


def _split_support(grade, level, rng, skill):
    r, c2 = rng.randint(2, 4), rng.randint(1, 3)
    c = 5 + c2
    return mk(skill, grade, level, f'{r} × {c} =', dig(r * c), P.split_array(r, 5, c2),
              read=f'{r} rows of {c}. Split each row: 5 blue and {c2} red. {r} times {c} equals what?',
              mistakes=f'{r * 5}: counted only the blue. {r * 5 + c2}: added {c2}, not {r} × {c2}.', say=f'Blue: {r} × 5. Red: {r} × {c2}. Add them.',
              stuck=f'Cover the red counters and count the blue in 5s. Then count the red (split the array).',
              steps=[('Blue part.', f'{r} × 5 = {5 * r}'), ('Red part.', f'{r} × {c2} = {r * c2}'), ('Add the parts.', f'{5 * r} + {r * c2} = {r * c}')],
              calc=dict(v='count'))


def g_props(grade, level, sup, rng, title):
    v = rng.random()
    if sup:
        if v < .55: return _split_support(grade, level, rng, 'props')
        r, c = rng.randint(2, 4), rng.randint(3, 5)
        if r == c: c += 1
        eq = f'{r} × {c} = {c} × ?'
        return mk('props', grade, level, eq, dig(r), P.array(r, c, s=36), read=f'{r} rows of {c}. Turn the array. {r} times {c} equals {c} times what?',
                  mistakes=f'{c}: copied the same number. {r * c}: wrote the product.', say='Turn the array: the rows become columns. The total stays the same.',
                  stuck=f'Turn the array on its side: {c} rows of {r} (commutative).',
                  steps=[(f'{r} rows of {c}.', f'{r} × {c} = {r * c}'), (f'Turn it: {c} rows of {r}.', f'{c} × {r} = {r * c}'), (f'The missing number is {r}.', r)],
                  calc=dict(v='g3_findx', eq=eq))
    a, b = rng.randint(3, 9), rng.randint(3, 9)
    if a == b: b += 1
    if v < .3:
        return mk('props', grade, level, f'{a} × {b} = {a * b}, so {b} × {a} =', dig(a * b), read=f'{a} times {b} equals {a * b}. So {b} times {a} equals what?',
                  mistakes=f'{a + b}: added. A slip working it out again.', say='Swap the factors: the product stays the same.',
                  stuck=f'Turn an array of {a} rows of {b} on its side (commutative).',
                  steps=[('The factors swap places.', f'{b} × {a}'), ('The product stays the same.', a * b), (f'{b} × {a} = {a * b}.', a * b)],
                  calc=dict(v='mul', a=b, b=a), focus=False)
    if v < .5:
        n = rng.randint(7, 60)
        eq = rng.choice([f'? × 1 = {n}', f'1 × {n} =', f'{n} × ? = {n}'])
        ans = 1 if eq.startswith(f'{n} ×') else n
        return mk('props', grade, level, eq, dig(ans), read=eq.replace('?', 'what').replace('×', 'times').replace('=', 'equals') + ('?' if eq.endswith(str(n)) else ' what?'),
                  mistakes='Mixed up the number and the 1.', say='Identity: any number × 1 = the same number.',
                  stuck=f'1 row of {n}: {n} counters (identity property).',
                  steps=[('× 1 keeps the number the same.', f'{n} × 1 = {n}'), ('Read the fact.', eq), (f'The answer is {ans}.', ans)],
                  calc=dict(v='g3_findx', eq=eq) if '?' in eq else dict(v='g3_expr', e=eq.rstrip(' =')), focus=False)
    x = rng.randint(1, 4)
    a = 5 + x
    if v < .8:
        return mk('props', grade, level, f'5 × {b} = {5 * b}. {x} × {b} = {x * b}. {a} × {b} =', dig(a * b),
                  read=f'5 times {b} equals {5 * b}. {x} times {b} equals {x * b}. So {a} times {b} equals what?',
                  mistakes=f'{5 * b * x * b}: multiplied the parts. {5 * b + x}: added {x}, not {x} × {b}.', say=f'{a} = 5 + {x}. Add the 2 parts.',
                  stuck=f'Draw {a} rows of {b}. Split them into 5 rows and {x} rows (distributive).',
                  steps=[(f'{a} rows = 5 rows + {x} rows.', f'(5 × {b}) + ({x} × {b})'), ('Add the parts.', f'{5 * b} + {x * b} = {a * b}'), (f'{a} × {b} = {a * b}.', a * b)],
                  calc=dict(v='mul', a=a, b=b), focus=False)
    p, q = rng.randint(2, 5), rng.randint(2, 4)
    eq = f'{a} × {p + q} = ({a} × {p}) + ({a} × ?)'
    return mk('props', grade, level, eq, dig(q), read=f'{a} times {p + q} equals {a} times {p}, plus {a} times what?',
              mistakes=f'{p + q}: wrote the whole factor. {p}: copied the first part.', say=f'{p + q} is split into {p} and ?.',
              stuck=f'Split {p + q} into 2 parts: {p} and {q} (distributive).', steps=[(f'Split {p + q} into {p} + ?.', f'{p} + {q} = {p + q}'), ('Each part × the same number.', f'({a} × {p}) + ({a} × {q})'), (f'The missing number is {q}.', q)],
              calc=dict(v='g3_findx', eq=eq), focus=False)


def g_related(grade, level, sup, rng, title):
    v = rng.random()
    if sup:
        r, c = rng.randint(2, 3), rng.randint(2, 4)
        return mk('related', grade, level, f'{r} × {c * 10} =', dig(r * c * 10), P.pv_grid([10] * (r * c), per_row=c),
                  read=f'{r} rows of {c} tens. {r} times {c * 10} equals what?', mistakes=f'{r * c}: counted the counters, not their value. {r + c * 10}: added.',
                  say=f'{r} × {c} = {r * c}, so {r} × {c} tens = {r * c} tens.', stuck=f'Count the counters: {r * c}. Each one is 10, so count in 10s (related facts).',
                  steps=[(f'{r} × {c} = {r * c}.', r * c), (f'Each counter is 10: {r * c} tens.', f'{r * c} tens'), (f'{r * c} tens = {r * c * 10}.', r * c * 10)],
                  calc=dict(v='g3_pvsum'))
    a, b = rng.randint(2, 9), rng.randint(2, 9)
    if v < .5:
        m = 10 if rng.random() < .6 else 100
        return mk('related', grade, level, f'{a} × {b} = {a * b}, so {a} × {b * m} =', dig(a * b * m),
                  read=f'{a} times {b} equals {a * b}. So {a} times {b * m} equals what?',
                  mistakes=f'{a * b}: forgot the {"tens" if m == 10 else "hundreds"}. {a * b * m * 10}: made it too big.',
                  say=f'{b * m} is {b} {"tens" if m == 10 else "hundreds"}, so the answer is {a * b} {"tens" if m == 10 else "hundreds"}.',
                  stuck=f'Use counters of {m}: {a} × {b} counters of {m} (related facts).',
                  steps=[(f'{b * m} is {b} {"tens" if m == 10 else "hundreds"}.', f'{b} {"tens" if m == 10 else "hundreds"}'),
                         (f'{a} × {b} = {a * b}, so {a * b} {"tens" if m == 10 else "hundreds"}.', a * b), (f'{a} × {b * m} = {nm(a * b * m)}.', nm(a * b * m))],
                  calc=dict(v='mul', a=a, b=b * m), focus=False)
    if v < .8:
        n = a * b
        return mk('related', grade, level, f'{n} ÷ {b} = {a}, so {n * 10} ÷ {b} =', dig(a * 10), read=f'{n} divided by {b} equals {a}. So {n * 10} divided by {b} equals what?',
                  mistakes=f'{a}: forgot the tens. {a * 100}: too many zeros.', say=f'{n * 10} is {n} tens. {n} tens ÷ {b} = {a} tens.',
                  stuck=f'Share {n} counters of 10 into {b} equal rows (related facts).',
                  steps=[(f'{n * 10} is {n} tens.', f'{n} tens'), (f'{n} tens ÷ {b} = {a} tens.', f'{a} tens'), (f'{a} tens = {a * 10}.', a * 10)],
                  calc=dict(v='div', a=n * 10, b=b), focus=False)
    eq = f'{a} × {b} tens = ? tens'
    return mk('related', grade, level, eq, dig(a * b), read=f'{a} times {b} tens equals how many tens?',
              mistakes=f'{a * b * 10}: wrote the number, not the tens. {a + b}: added.', say=f'{a} × {b} = {a * b}, so {a} × {b} tens = {a * b} tens.',
              stuck=f'Make {a} rows of {b} counters of 10 and count the counters (related facts).',
              steps=[(f'{a} × {b} = {a * b}.', a * b), ('Tens stay tens.', f'{a * b} tens'), (f'The answer is {a * b} tens.', a * b)],
              calc=dict(v='mul', a=a, b=b), focus=False)


# ---------------------------------------------------------------- written multiplication
def _pw_support(grade, level, rng, a, k, skill):
    t, o = divmod(a, 10)
    return mk(skill, grade, level, f'{a} × {k} =', dig(a * k), P.part_whole(str(a), str(t * 10), str(o)),
              read=f'{a} is {t * 10} and {o}. {a} times {k} equals what?',
              mistakes=f'{t * 10 * k + o}: forgot to multiply the ones. {t * 10 * k}: left out the ones.', say=f'Multiply each part by {k}. Add the parts.',
              stuck=f'Build {a} with tens and ones {k} times (break apart to multiply).',
              steps=[(f'{t * 10} × {k} = {t * 10 * k}.', t * 10 * k), (f'{o} × {k} = {o * k}.', o * k), ('Add the parts.', f'{t * 10 * k} + {o * k} = {a * k}')],
              calc=dict(v='g3_pw_mul', k=k))


def _b10_mul_support(grade, level, rng, t, o, k, skill):
    a = 10 * t + o
    return mk(skill, grade, level, f'{a} × {k} =', dig(a * k), P.b10_groups(t, o, k), read=f'{k} groups of {a}. {a} times {k} equals what?',
              mistakes=f'{a + k}: added. {t * k}{o * k}: wrote the tens and ones side by side.' if o * k >= 10 else f'{a + k}: added. {a * k - a}: one group short.',
              say='Count all the tens, then all the ones.' + (' Exchange 10 ones for 1 ten.' if o * k >= 10 else ''),
              stuck=f'Build {a} with tens and ones {k} times. Count the tens, then the ones (2-digit × 1-digit).',
              steps=[('Count the tens.', f'{t * k} tens = {t * k * 10}'), ('Count the ones.', f'{o * k} ones'), ('Add.', f'{t * k * 10} + {o * k} = {a * k}')],
              calc=dict(v='g3_b10sum'))


def g_informal(grade, level, sup, rng, title):
    v = rng.random()
    if sup:
        if v < .5:
            k = rng.choice([2, 3])
            return _b10_mul_support(grade, level, rng, rng.randint(1, 2), rng.randint(1, 4), k, 'informal')
        return _pw_support(grade, level, rng, 10 * rng.randint(1, 3) + rng.randint(1, 4), rng.choice([2, 3]), 'informal')
    k = rng.randint(3, 6)
    a = 10 * rng.randint(2, 5) + rng.randint(2, 9)
    t, o = divmod(a, 10)
    if v < .4:
        eq = f'{a} × {k} = {t * 10 * k} + ?'
        return mk('informal', grade, level, eq, dig(o * k), read=f'{a} times {k} equals {t * 10 * k} plus what?',
                  mistakes=f'{o}: forgot to multiply the ones. {a * k}: wrote the whole answer.', say=f'{t * 10 * k} is {t * 10} × {k}. What is {o} × {k}?',
                  stuck=f'Break apart {a} into {t * 10} and {o}. Multiply each part by {k} (informal written methods).',
                  steps=[(f'{a} = {t * 10} + {o}.', f'{t * 10} + {o}'), (f'{t * 10} × {k} = {t * 10 * k}.', t * 10 * k), (f'{o} × {k} = {o * k}.', o * k)],
                  calc=dict(v='g3_findx', eq=eq), focus=False)
    if v < .7: return _pw_support(grade, level, rng, a, k, 'informal')
    right = f'{t * 10} × {k} + {o} × {k}'
    wrong = [f'{t * 10} × {k} + {o}', f'{t} × {k} + {o} × {k}']
    opts, ri = place(rng, right, wrong)
    return mk('informal', grade, level, f'Which is the same as {a} × {k}?', choice(opts, ri),
              mistakes=f'{wrong[0]}: did not multiply the ones. {wrong[1]}: used {t}, not {t * 10}.', say='Both parts are multiplied.',
              stuck=f'Break apart {a} into {t * 10} and {o}, and multiply each part by {k} (informal written methods).',
              steps=[(f'{a} = {t * 10} + {o}.', f'{t * 10} + {o}'), (f'Multiply both parts by {k}.', right), (f'Pick {right}.', right)],
              calc=dict(v='g3_eq', e=f'{a} × {k}', opts=opts))


def g_mul2d(grade, level, sup, rng, title):
    v = rng.random()
    if sup:
        k = rng.choice([2, 3])
        t, o = rng.randint(1, 2), rng.randint(2, 6 if k == 2 else 4)
        return _b10_mul_support(grade, level, rng, t, o, k, 'mul2d')
    k = rng.randint(3, 6)
    t, o = rng.randint(1, 4), rng.randint(2, 9)
    while o * k < 10: o += 1
    a = 10 * t + o
    if v < .6:
        return M._mul21_item(grade, level, rng, a, k, False, 'mul2d') if rng.random() < .6 else _swap_mul(grade, level, rng, a, k)
    thing, box = rng.choice([('pencils', 'box'), ('dates', 'bag'), ('marbles', 'jar')])
    return mk('mul2d', grade, level, f'{k} {box}{"es" if box == "box" else "s"}. {a} {thing} in each. How many {thing}?', dig(a * k),
              mistakes=f'{a + k}: added. {t * k * 10 + (o * k) % 10}: lost the exchanged ten.', say=f'{k} groups of {a}: {a} × {k}.',
              stuck=f'Break apart {a} into tens and ones and multiply each part (2-digit × 1-digit).',
              steps=[(f'{k} groups of {a}.', f'{a} × {k}'), ('Ones, then tens.', f'{o} × {k} = {o * k}, {t * 10} × {k} = {t * 10 * k}'), ('Add.', f'{t * 10 * k} + {o * k} = {a * k}')],
              calc=dict(v='mul', a=a, b=k))


def _swap_mul(grade, level, rng, a, k):
    t, o = divmod(a, 10)
    return mk('mul2d', grade, level, f'{k} × {a} =', dig(a * k), read=f'{k} times {a} equals what?',
              mistakes=f'{t * k}{o * k}: did not exchange 10 ones for a ten. {a + k}: added.', say='Multiply the ones, then the tens. Exchange 10 ones for 1 ten.',
              stuck=f'Build {a} {k} times with tens and ones (2-digit × 1-digit).',
              steps=[('Ones.', f'{o} × {k} = {o * k}'), ('Tens.', f'{t * 10} × {k} = {t * 10 * k}'), ('Add.', f'{t * 10 * k} + {o * k} = {a * k}')],
              calc=dict(v='mul', a=k, b=a), focus=False)


def g_mul3d(grade, level, sup, rng, title):
    v = rng.random()
    if sup:
        k = rng.choice([2, 3])
        h, t, o = 1 if k == 3 else rng.randint(1, 2), rng.randint(0, 2), rng.randint(1, 2)
        a = 100 * h + 10 * t + o
        return mk('mul3d', grade, level, f'{a} × {k} =', dig(a * k), P.pv_rows([(h, t, o)] * k),
                  read=f'{k} rows of {a}. {a} times {k} equals what?', mistakes=f'{a + k}: added. {a * k - a}: one row short.',
                  say='Count the hundreds, then the tens, then the ones.', stuck=f'Build {a} with place value counters {k} times (3-digit × 1-digit).',
                  steps=[('Hundreds.', f'{h * k} hundreds = {100 * h * k}'), ('Tens and ones.', f'{t * k} tens, {o * k} ones'), ('Add.', f'{100 * h * k} + {10 * t * k} + {o * k} = {a * k}')],
                  calc=dict(v='g3_pvsum'))
    k = rng.randint(2, 5)
    a = rng.randint(102, 999 // k if k > 3 else 299)
    if a % 10 == 0: a += 3
    h, t, o = a // 100, a // 10 % 10, a % 10
    steps = [('Ones.', f'{o} × {k} = {o * k}'), ('Tens.', f'{t * 10} × {k} = {t * 10 * k}'), ('Hundreds.', f'{h * 100} × {k} = {h * 100 * k}'),
             ('Add.', f'{h * 100 * k} + {t * 10 * k} + {o * k} = {nm(a * k)}')]
    if v < .5:
        return mk('mul3d', grade, level, f'{a} × {k} =', dig(a * k), read=f'{a} times {k} equals what?',
                  mistakes=f'{a + k}: added. A lost exchange when ones or tens made 10 or more.', say='Ones, then tens, then hundreds. Exchange when a place has 10 or more.',
                  stuck=f'Use place value counters: {a}, {k} times (3-digit × 1-digit).', steps=steps, calc=dict(v='mul', a=a, b=k), focus=False)
    if v < .75:
        name = rng.choice(M.NAMES)
        right = rng.random() < .5
        claim = a * k if right else a * k + rng.choice([-100, 100, -10, 10])
        return mk('mul3d', grade, level, f'{name} says {a} × {k} = {nm(claim)}. Is {name} correct?', choice(['Yes', 'No'], 0 if right else 1),
                  mistakes='Said yes without working it out.', say=f'Work out {a} × {k} yourself, then compare.',
                  stuck=f'Break apart {a} into hundreds, tens and ones and multiply each part (3-digit × 1-digit).',
                  steps=steps[:3] + [(f'{a} × {k} = {nm(a * k)}.', 'Yes' if right else 'No')],
                  calc=dict(v='g3_claim', e=f'{a} × {k}', claim=claim))
    km = rng.randint(102, 249) if k <= 3 else rng.randint(102, 199)
    return mk('mul3d', grade, level, f'A bus goes {km} km each day. How far in {k} days?', {**dig(km * k), 'unit': 'km'},
              mistakes=f'{km + k}: added. A lost exchange.', say=f'{k} groups of {km}: {km} × {k}.',
              stuck=f'Break apart {km} into hundreds, tens and ones (3-digit × 1-digit).',
              steps=[(f'{k} days of {km} km.', f'{km} × {k}'), ('Multiply each part.', f'{km // 100 * 100 * k} + {km // 10 % 10 * 10 * k} + {km % 10 * k}'), (f'{nm(km * k)} km.', nm(km * k))],
              calc=dict(v='mul', a=km, b=k))


# ---------------------------------------------------------------- written division
def g_div2d(grade, level, sup, rng, title):
    v = rng.random()
    if sup:
        d = rng.choice([2, 3])
        t, o = rng.randint(1, 2), rng.randint(1, 4 if d < 4 else 2)
        q = 10 * t + o; n = q * d
        return mk('div2d', grade, level, f'{n} ÷ {d} =', dig(q), P.b10_groups(t, o, d), read=f'{n} shared into {d} equal groups. {n} divided by {d} equals what?',
                  mistakes=f'{n - d}: subtracted. {d}: wrote the number of groups.', say=f'Count 1 group: its tens, then its ones.',
                  stuck=f'Build {n} and deal the tens, then the ones, onto {d} plates (share the tens, then the ones).',
                  steps=[(f'Share the tens.', f'{t * d} tens ÷ {d} = {t} tens'), ('Share the ones.', f'{o * d} ÷ {d} = {o}'), ('1 group.', f'{t * 10} + {o} = {q}')],
                  calc=dict(v='b10share'))
    d = rng.randint(2, 6)
    q = rng.randint(11, 99 // d)
    n = q * d
    ex = (n // 10) % d != 0
    if v < .65:
        return mk('div2d', grade, level, f'{n} ÷ {d} =', dig(q), read=f'{n} divided by {d} equals what?',
                  mistakes=f'{n - d}: subtracted.' + (f' {n // 10 // d}{(n % 10) // d}: did not exchange the ten that was left over.' if ex else ''),
                  say='Share the tens first. Then share the ones.' + (' Exchange a left-over ten for 10 ones.' if ex else ''),
                  stuck=f'Build {n} with tens and ones and share into {d} groups (share the tens, then the ones).',
                  steps=[(f'Share {n // 10} tens into {d}.', f'{n // 10 // d} tens each' + (f', {n // 10 % d} left' if ex else '')),
                         ('Share the ones.', f'{n - n // 10 // d * d * 10} ÷ {d} = {(n - n // 10 // d * d * 10) // d}'), (f'{n} ÷ {d} = {q}.', q)],
                  calc=dict(v='div', a=n, b=d), focus=False)
    thing, box = rng.choice([('dates', 'bags'), ('pencils', 'boxes'), ('stickers', 'pages')])
    return mk('div2d', grade, level, f'Share {n} {thing} equally into {d} {box}. How many in each?', dig(q),
              mistakes=f'{d}: wrote the number of {box}. {n - d}: subtracted.', say=f'{n} ÷ {d}: share the tens, then the ones.',
              stuck=f'Build {n} with tens and ones and share them onto {d} plates (sharing).',
              steps=[(f'{n} ÷ {d}.', f'{n} ÷ {d}'), (f'Think {d} × ? = {n}.', f'{d} × {q} = {n}'), (f'{q} in each.', q)],
              calc=dict(v='div', a=n, b=d))


def g_div2dr(grade, level, sup, rng, title):
    v = rng.random()
    if sup:
        d, q = rng.randint(3, 5), rng.randint(2, 3)
        r = rng.randint(1, d - 1); n = d * q + r
        pic = P.rows_of(n, d, s=34)
        if v < .5:
            return mk('div2dr', grade, level, f'Make groups of {d}. How many are left over?', dig(r), pic, read=f'{n} counters. Make groups of {d}. How many are left over?',
                      mistakes=f'{q}: wrote the groups. {d - r}: counted the gaps.', say=f'Each full row is a group of {d}. Count the short row.',
                      stuck=f'Put {n} counters in groups of {d}; the ones left are the remainder (remainders).',
                      steps=[(f'Full rows of {d}.', f'{q} groups'), ('Count the short row.', f'{r} left over'), (f'{n} ÷ {d} = {q} r {r}.', r)],
                      calc=dict(v='rem_left', d=d))
        return mk('div2dr', grade, level, f'Make groups of {d}. How many full groups?', dig(q), pic, read=f'{n} counters. Make groups of {d}. How many full groups?',
                  mistakes=f'{q + 1}: counted the short row. {r}: wrote the remainder.', say=f'Count only the full rows of {d}.',
                  stuck=f'Put {n} counters in groups of {d} and count the full groups (remainders).',
                  steps=[(f'A full group has {d}.', d), ('Count the full rows.', f'{q} groups'), (f'{n} ÷ {d} = {q} r {r}.', q)],
                  calc=dict(v='rem_groups', d=d))
    d = rng.randint(3, 6)
    q = rng.randint(10, (99 - d) // d)
    r = rng.randint(1, d - 1); n = d * q + r
    if v < .45:
        right = f'{q} r {r}'
        w1 = f'{q - 1} r {r + d}'
        w2 = f'{q + 1} r {r}' if rng.random() < .5 else f'{q} r {r + 1 if r + 1 < d else r - 1}'
        if w2 == right or (r + 1 >= d and r - 1 == 0 and w2.endswith('r 0')): w2 = f'{q + 1} r {r}'
        opts, ri = place(rng, right, [w1, w2])
        return mk('div2dr', grade, level, f'{n} ÷ {d} =', choice(opts, ri), read=f'{n} divided by {d} equals what?',
                  mistakes=f'{w1}: the remainder {r + d} is not less than {d}. {w2}: a slip in the {d}s.', say=f'The remainder is always less than {d}.',
                  stuck=f'Share the tens, then the ones, into {d} groups; what is left is the remainder (remainders).',
                  steps=[(f'{q} groups of {d} is {q * d}.', f'{q} × {d} = {q * d}'), ('What is left over?', f'{n} − {q * d} = {r}'), (f'{n} ÷ {d} = {right}.', right)],
                  calc=dict(v='rem_choice', a=n, b=d, opts=opts), focus=False)
    ask = rng.choice(['left', 'full'])
    thing, box = rng.choice([('dates', 'bags'), ('eggs', 'boxes'), ('pencils', 'packs')])
    pr = f'{n} {thing} go in {box} of {d}. ' + (f'How many {thing} are left over?' if ask == 'left' else f'How many {box} are full?')
    ans = r if ask == 'left' else q
    return mk('div2dr', grade, level, pr, dig(ans),
              mistakes=(f'{q}: wrote the {box}, not the {thing} left.' if ask == 'left' else f'{q + 1}: counted the {box[:-1] if box != "boxes" else "box"} that is not full.'),
              say=f'{n} ÷ {d}: how many full {box}? How many left?', stuck=f'Count in {d}s up to {n} without going past (remainders).',
              steps=[(f'{n} ÷ {d}.', f'{n} ÷ {d}'), (f'{q} × {d} = {q * d}.', q * d), (f'{n} − {q * d} = {r} left over.', r), (f'The answer is {ans}.', ans)],
              calc=dict(v='rem_r' if ask == 'left' else 'rem_q', a=n, b=d), focus=False)


def g_div3d(grade, level, sup, rng, title):
    v = rng.random()
    if sup:
        d = rng.choice([2, 3])
        h, t, o = 1, rng.randint(0, 2), rng.randint(1, 2) if d == 3 else rng.randint(1, 3)
        q = 100 * h + 10 * t + o; n = q * d
        return mk('div3d', grade, level, f'{n} ÷ {d} =', dig(q), P.pv_rows([(h, t, o)] * d), read=f'{n} shared into {d} equal rows. {n} divided by {d} equals what?',
                  mistakes=f'{n - d}: subtracted. {d}: wrote the number of rows.', say='Add up 1 row: hundreds, tens, ones.',
                  stuck=f'Build {n} with place value counters and share them into {d} rows (partition to divide).',
                  steps=[('Share the hundreds.', f'{h * d} hundreds ÷ {d} = {h} hundred'), ('Share the tens and ones.', f'{t} tens and {o} ones in each row'), ('Add 1 row.', f'{100 * h} + {10 * t} + {o} = {q}')],
                  calc=dict(v='g3_pvshare'))
    d = rng.randint(2, 5)
    h, t, o = rng.randint(1, 9 // d), rng.randint(0, 9 // d), rng.randint(1, 9 // d)
    q = 100 * h + 10 * t + o; n = q * d
    if v < .45:
        return mk('div3d', grade, level, f'{n} ÷ {d} =', dig(q), read=f'{n} divided by {d} equals what?',
                  mistakes=f'{h}{o}: missed the tens digit{" (a 0 holds the tens)" if t == 0 else ""}. {n - d}: subtracted.',
                  say='Break apart into hundreds, tens and ones. Divide each part.', stuck=f'Break apart {n} and share each part into {d} groups (break apart to divide).',
                  steps=[('Break apart.', f'{n} = {100 * h * d} + {10 * t * d} + {o * d}'), (f'Divide each part by {d}.', f'{100 * h} + {10 * t} + {o}'), (f'{n} ÷ {d} = {q}.', q)],
                  calc=dict(v='div', a=n, b=d), focus=False)
    if v < .7:
        wrong = {q + 10, q - 10 if q - 10 > 100 else q + 100, 10 * h + o if t == 0 else q + 1}
        wrong.discard(q)
        wrong = sorted(wrong)[:2]
        opts, ri = place(rng, str(q), [str(w) for w in wrong])
        return mk('div3d', grade, level, f'{n} ÷ {d} = ?', circle_text(opts, ri), read=f'{n} divided by {d} equals what? Circle the answer.',
                  mistakes='Lost or added a 0 in the tens place.', say='Divide the hundreds, the tens, then the ones.',
                  stuck=f'Break apart {n} and divide each part by {d} (break apart to divide).',
                  steps=[('Break apart.', f'{100 * h * d} + {10 * t * d} + {o * d}'), (f'Divide each part by {d}.', f'{100 * h} + {10 * t} + {o} = {q}'), (f'Circle {q}.', q)],
                  calc=dict(v='g3_eq', e=f'{n} ÷ {d}', opts=opts))
    who = rng.choice(['classes', 'teams', 'shops'])
    thing = rng.choice(['pencils', 'books', 'dates'])
    return mk('div3d', grade, level, f'{d} {who} share {n} {thing} equally. How many does each get?', dig(q),
              mistakes=f'{d}: wrote the number of {who}. {n - d}: subtracted.', say=f'{n} ÷ {d}: divide the hundreds, tens and ones.',
              stuck=f'Break apart {n} into parts you can divide by {d} (break apart to divide).',
              steps=[(f'{n} ÷ {d}.', f'{n} ÷ {d}'), ('Break apart and divide.', f'{100 * h} + {10 * t} + {o}'), (f'Each gets {q}.', q)],
              calc=dict(v='div', a=n, b=d))


# ---------------------------------------------------------------- correspondence, efficient methods, factor pairs
def g_corresp(grade, level, sup, rng, title):
    v = rng.random()
    if sup:
        a = rng.randint(2, 3)
        sh = rng.sample(M.CLR, a); so = rng.sample(['blue', 'gray', 'black', 'green'], 2)
        return mk('corresp', grade, level, 'How many outfits?', dig(a * 2), P.outfits(sh, so, s=74),
                  read='Pick 1 shirt and 1 pair of shorts. How many different outfits?',
                  mistakes=f'{a + 2}: added. {a * 2 - 2}: missed a shirt.', say='For each shirt, there are 2 shorts.',
                  stuck=f'Take 1 shirt. Match it with each pair of shorts. Then the next shirt (combinations).',
                  steps=[(f'The {sh[0]} shirt goes with 2 shorts.', '2 outfits'), (f'{a} shirts, 2 each.', ' + '.join(['2'] * a)), (f'{a} × 2 = {a * 2} outfits.', a * 2)],
                  calc=dict(v='ways'))
    a, b = rng.randint(3, 6), rng.randint(2, 5)
    if a == b: b -= 1
    if v < .35:
        sh = rng.sample(M.CLR, a if a <= 4 else 4); a = len(sh)
        so = rng.sample(['blue', 'gray', 'black', 'green'], 3 if a != 3 else 2)
        b = len(so)
        right = f'{a} × {b}'
        opts, ri = place(rng, right, [f'{a} + {b}', f'{a} × {a}'])
        return mk('corresp', grade, level, 'Which finds all the outfits?', choice(opts, ri), P.outfits(sh, so, s=74),
                  read='Pick 1 shirt and 1 pair of shorts. Which number sentence finds all the outfits?',
                  mistakes=f'{a} + {b}: added the clothes, not the ways.', say=f'For each shirt there are {b} shorts.',
                  stuck='Keep 1 shirt and change the shorts. Then the next shirt (combinations).',
                  steps=[(f'{a} shirts.', a), (f'{b} shorts for each shirt.', b), (f'Pick {right}.', right)],
                  calc=dict(v='g3_waysmul', opts=opts))
    things = rng.choice([('ice cream flavors', 'sauces', 'choices'), ('sandwiches', 'drinks', 'meals'), ('shirts', 'caps', 'outfits'), ('cups', 'juices', 'drinks')])
    return mk('corresp', grade, level, f'{a} {things[0]}. {b} {things[1]}. Pick 1 of each. How many {things[2]}?', dig(a * b),
              mistakes=f'{a + b}: added.', say=f'For each of the {a}, there are {b} {things[1]}.',
              stuck=f'Draw a table: {a} rows, {b} columns. Count the boxes (combinations).',
              steps=[(f'For each one there are {b} {things[1]}.', b), (f'{a} groups of {b}.', f'{a} × {b}'), (f'{a} × {b} = {a * b} {things[2]}.', a * b)],
              calc=dict(v='mul', a=a, b=b))


def g_efficient(grade, level, sup, rng, title):
    v = rng.random()
    if sup:
        if v < .55: return _split_support(grade, level, rng, 'efficient')
        r, c = rng.randint(2, 3), rng.randint(2, 3)
        return mk('efficient', grade, level, f'{r} × {2 * c} =', dig(r * 2 * c), P.arrays(2, r, c),
                  read=f'{r} × {c} twice. Double {r} × {c}. {r} times {2 * c} equals what?', mistakes=f'{r * c}: counted only 1 array. {r + 2 * c}: added.',
                  say=f'{r} × {c} = {r * c}. Double it.', stuck=f'Count 1 array, then double it (double a known fact).',
                  steps=[(f'1 array: {r} × {c}.', r * c), ('Double it.', f'{r * c} + {r * c}'), (f'{r} × {2 * c} = {2 * r * c}.', 2 * r * c)],
                  calc=dict(v='count'))
    a, b = rng.randint(6, 9), rng.randint(3, 9)
    if v < .3:
        eq = f'{a} × {b} = 5 × {b} + ?'
        return mk('efficient', grade, level, eq, dig((a - 5) * b), read=f'{a} times {b} equals 5 times {b} plus what?',
                  mistakes=f'{a - 5}: wrote the rows left, not {a - 5} × {b}.', say=f'{a} = 5 + {a - 5}. What is {a - 5} × {b}?',
                  stuck=f'Split {a} rows of {b} into 5 rows and {a - 5} rows (efficient multiplication).',
                  steps=[(f'{a} = 5 + {a - 5}.', f'5 × {b} + {a - 5} × {b}'), (f'{a - 5} × {b} = {(a - 5) * b}.', (a - 5) * b), (f'The missing number is {(a - 5) * b}.', (a - 5) * b)],
                  calc=dict(v='g3_findx', eq=eq), focus=False)
    if v < .55:
        eq = f'9 × {b} = 10 × {b} − ?'
        return mk('efficient', grade, level, eq, dig(b), read=f'9 times {b} equals 10 times {b} take away what?',
                  mistakes=f'1: took away 1, not 1 lot of {b}. 9: copied the 9.', say=f'9 lots is 10 lots take away 1 lot of {b}.',
                  stuck=f'Make 10 rows of {b}. Cover 1 row (adjust a known fact).',
                  steps=[(f'10 × {b} = {10 * b}.', 10 * b), (f'9 lots is 1 lot of {b} less.', f'{10 * b} − {b}'), (f'The missing number is {b}.', b)],
                  calc=dict(v='g3_findx', eq=eq), focus=False)
    if v < .75:
        c = rng.randint(3, 9)
        return mk('efficient', grade, level, f'4 × {c} = {4 * c}, so 8 × {c} =', dig(8 * c), read=f'4 times {c} equals {4 * c}. So 8 times {c} equals what?',
                  mistakes=f'{4 * c + 4}: added 4, not doubled.', say='8 is double 4. Double the answer.',
                  stuck=f'Draw 4 rows of {c}, then 4 more rows (double a known fact).',
                  steps=[('8 is double 4.', f'8 × {c} = double 4 × {c}'), (f'Double {4 * c}.', f'{4 * c} + {4 * c}'), (f'8 × {c} = {8 * c}.', 8 * c)],
                  calc=dict(v='mul', a=8, b=c), focus=False)
    x = a - 5
    right = f'5 × {b} + {x} × {b}'
    wrong = [f'5 × {b} + {x}', f'{a} × 5 + {b}']
    if not _unique_vals([right] + wrong): wrong = [f'5 × {b} + {x}', f'{a} × 10 + {b}']
    opts, ri = place(rng, right, wrong)
    return mk('efficient', grade, level, f'Which is the same as {a} × {b}?', choice(opts, ri),
              mistakes=f'{wrong[0]}: added {x}, not {x} × {b}.', say=f'{a} = 5 + {x}. Both parts × {b}.',
              stuck=f'Split {a} rows of {b} into 5 rows and {x} rows (efficient multiplication).',
              steps=[(f'{a} = 5 + {x}.', f'5 + {x}'), (f'Each part × {b}.', right), (f'Pick {right}.', right)],
              calc=dict(v='g3_eq', e=f'{a} × {b}', opts=opts))


FACTOR_N = [6, 8, 10, 12, 14, 15, 18, 20, 21, 24, 28, 30]


def g_factors(grade, level, sup, rng, title):
    v = rng.random()
    if sup:
        r, c = rng.randint(2, 4), rng.randint(2, 6)
        if r == c: c += 1
        n = r * c
        if v < .55:
            eq = f'{r} × ? = {n}'
            return mk('factors', grade, level, eq, dig(c), P.array(r, c, s=36), read=f'The array has {r} rows. {r} times what equals {n}?',
                      mistakes=f'{r}: copied the rows. {n}: copied the total.', say='Count the counters in 1 row.',
                      stuck=f'Count 1 row of the array. That is the other factor (factor pairs).',
                      steps=[(f'{r} rows.', r), ('Count 1 row.', f'{c} in a row'), (f'{r} × {c} = {n}. {r} and {c} are a factor pair.', c)],
                      calc=dict(v='g3_arrcols', r=r, n=n))
        right = f'{r} × {c}'
        opts, ri = place(rng, right, [f'{r} × {c + 1}', f'{r} + {c}'])
        return mk('factors', grade, level, 'Which factor pair does the array show?', choice(opts, ri), P.array(r, c, s=36),
                  mistakes=f'{r} + {c}: added. {r} × {c + 1}: miscounted a row.', say='Count the rows. Count 1 row.',
                  stuck='Point to each row, then count 1 row (factor pairs).',
                  steps=[('Count the rows.', f'{r} rows'), ('Count 1 row.', f'{c} in a row'), (f'Pick {right}.', right)],
                  calc=dict(v='arraychoice', opts=opts))
    n = rng.choice(FACTOR_N)
    fs = [f for f in range(2, n) if n % f == 0]
    if v < .3:
        a = rng.choice(fs)
        eq = f'{a} × ? = {n}' if rng.random() < .5 else f'? × {a} = {n}'
        return mk('factors', grade, level, eq, dig(n // a), read=eq.replace('?', 'what').replace('×', 'times').replace('=', 'equals') + '?',
                  mistakes=f'{n - a}: subtracted. {n}: copied the number.', say=f'{a} times what makes {n}? Think {n} ÷ {a}.',
                  stuck=f'Make an array of {n} counters with {a} rows (factor pairs).',
                  steps=[(f'Find {n} ÷ {a}.', f'{n} ÷ {a}'), (f'{a} × {n // a} = {n}.', n // a), (f'{a} and {n // a} are a factor pair of {n}.', n // a)],
                  calc=dict(v='g3_findx', eq=eq), focus=False)
    if v < .6:
        f = rng.choice(fs)
        wrong = set()
        while len(wrong) < 2:
            w = rng.randint(2, 11)
            if n % w and w != f: wrong.add(w)
        opts, ri = place(rng, str(f), [str(w) for w in sorted(wrong)])
        return mk('factors', grade, level, f'Circle a factor of {n}.', circle_text(opts, ri),
                  mistakes=f'Picked a number that does not divide {n} with none left over.', say=f'A factor of {n} multiplies by a whole number to make {n}.',
                  stuck=f'Try to make {n} counters into equal rows of each number (factor pairs).',
                  steps=[(f'Try each number: does it go into {n}?', ', '.join(f'{o}: {"yes" if n % int(o) == 0 else "no"}' for o in opts)),
                         (f'{f} × {n // f} = {n}.', f), (f'Circle {f}.', f)],
                  calc=dict(v='g3_factor', n=n, opts=opts))
    if v < .8:
        pairs = [(a, n // a) for a in range(1, n + 1) if n % a == 0 and a <= n // a]
        return mk('factors', grade, level, f'How many factor pairs does {n} have?', dig(len(pairs)),
                  mistakes=f'{len(pairs) - 1}: forgot 1 × {n}. {2 * len(pairs)}: counted each factor, not the pairs.',
                  say=f'Go in order: 1 × {n}, 2 × ?, 3 × ? … Stop when the pairs repeat.', stuck=f'Make every array of {n} counters (factor pairs).',
                  steps=[('Go in order from 1.', ', '.join(f'{a} × {b}' for a, b in pairs)), ('Count the pairs.', len(pairs)), (f'{n} has {len(pairs)} factor pairs.', len(pairs))],
                  calc=dict(v='g3_npairs', n=n), focus=False)
    a = rng.choice(fs); b = n // a
    right = f'{a} × {b}'
    wrong = [f'{a} × {b + 1}', f'{a + 1} × {b}'] if b > 1 else [f'{a} × 2', f'{a + 1} × 1']
    opts, ri = place(rng, right, wrong)
    return mk('factors', grade, level, f'Circle a factor pair of {n}.', circle_text(opts, ri),
              mistakes='Picked a pair that makes a number near, not equal to, ' + str(n) + '.', say=f'Multiply each pair. Which makes {n}?',
              stuck=f'Make an array of {n} counters (factor pairs).',
              steps=[('Multiply each pair.', ', '.join(f'{o} = {ev(o)}' for o in opts)), (f'{right} = {n}.', right), (f'Circle {right}.', right)],
              calc=dict(v='g3_eq', target=n, opts=opts))


def g_usefactors(grade, level, sup, rng, title):
    v = rng.random()
    if sup:
        r, c = rng.randint(2, 3), rng.randint(2, 3)
        return mk('usefactors', grade, level, f'{r} × {2 * c} =', dig(2 * r * c), P.arrays(2, r, c),
                  read=f'{2 * c} is {c} × 2. 2 arrays of {r} × {c}. {r} times {2 * c} equals what?',
                  mistakes=f'{r * c}: counted 1 array. {r + 2 * c}: added.', say=f'{r} × {2 * c} = {r} × {c} × 2.',
                  stuck=f'Count 1 array: {r} × {c}. There are 2 arrays (use factor pairs).',
                  steps=[(f'Split {2 * c} into {c} × 2.', f'{r} × {c} × 2'), (f'{r} × {c} = {r * c}.', r * c), (f'{r * c} × 2 = {2 * r * c}.', 2 * r * c)],
                  calc=dict(v='count'))
    if v < .35:
        a, p, q = rng.randint(11, 19), rng.choice([2, 3]), rng.choice([2, 3])
        eq = f'{a} × {p * q} = {a} × {p} × ?'
        return mk('usefactors', grade, level, eq, dig(q), read=f'{a} times {p * q} equals {a} times {p} times what?',
                  mistakes=f'{p * q}: copied the factor. {p * q - p}: subtracted.', say=f'{p * q} = {p} × ?',
                  stuck=f'Write {p * q} as a factor pair with {p} (use factor pairs).',
                  steps=[(f'{p * q} = {p} × {q}.', f'{p} × {q}'), (f'So {a} × {p * q} = {a} × {p} × {q}.', q), (f'The missing number is {q}.', q)],
                  calc=dict(v='g3_findx', eq=eq), focus=False)
    x, z = rng.randint(4, 9), rng.randint(3, 6)
    y = 2
    if v < .7:
        e = f'{x * y} × {z}'
        return mk('usefactors', grade, level, f'{e} = {x} × {y * z} =', dig(x * y * z), read=f'{x * y} times {z} equals {x} times {y * z}. What is it?',
                  mistakes=f'{x * y + z}: added. {x * (y + z)}: added 2 and {z}.', say=f'{x * y} = {x} × 2. 2 × {z} = {y * z} first.',
                  stuck=f'Split {x * y} into {x} × 2. Multiply 2 × {z} first (use factor pairs).',
                  steps=[(f'{x * y} = {x} × 2.', f'{x} × 2 × {z}'), (f'2 × {z} = {2 * z}.', 2 * z), (f'{x} × {2 * z} = {x * 2 * z}.', x * 2 * z)],
                  calc=dict(v='g3_expr', e=e), focus=False)
    e = f'{x * y} × {z}'
    right = f'{x} × {y} × {z}'
    wrong = [f'{x + y} × {z}', f'{x} × {y} + {z}']
    if not _unique_vals([right] + wrong): wrong = [f'{x + y} × {z}', f'{x} × {z} + {y}']
    opts, ri = place(rng, right, wrong)
    return mk('usefactors', grade, level, f'Which is the same as {e}?', choice(opts, ri),
              mistakes=f'{x + y} × {z}: split {x * y} into {x} + {y}, not {x} × {y}.', say=f'{x * y} = {x} × {y}. Keep the ×.',
              stuck=f'Write {x * y} as a factor pair (use factor pairs).',
              steps=[(f'{x * y} = {x} × {y}.', f'{x} × {y}'), (f'So {e} = {right}.', right), (f'Pick {right}.', right)],
              calc=dict(v='g3_eq', e=e, opts=opts))


# ---------------------------------------------------------------- patterns, input-output tables, two steps
def g_patterns(grade, level, sup, rng, title):
    v = rng.random()
    if sup:
        t = rng.choice([2, 3, 4, 5])
        if v < .5: return M._seq(grade, level, rng, t, t * rng.randint(1, 3), 'patterns')
        k0 = rng.randint(1, 3)
        cells = [t * (k0 + i) for i in range(4)]
        gap = rng.randint(1, 2)
        shown = [str(x) if i != gap else '' for i, x in enumerate(cells)]
        return mk('patterns', grade, level, f'The {t} column. What is missing?', dig(cells[gap]), P.track(shown),
                  read=f'Down the {t} column: {", ".join(s or "what" for s in shown)}. What is missing?',
                  mistakes=f'{cells[gap - 1] + 1}: counted on 1, not {t}.', say=f'The numbers go up by {t} each time.',
                  stuck=f'Count in {t}s on the multiplication chart (patterns).',
                  steps=[('Find the jump.', f'+{t}'), (f'{cells[gap - 1]} + {t} = {cells[gap]}.', cells[gap]), (f'The missing number is {cells[gap]}.', cells[gap])],
                  calc=dict(v='g3_gap', cells=[None if s == '' else int(s) for s in shown]))
    if v < .3:
        a, b = rng.randint(2, 12), rng.randint(2, 12)
        par = 'even' if a * b % 2 == 0 else 'odd'
        return mk('patterns', grade, level, f'Is {a} × {b} odd or even?', choice(['odd', 'even'], ['odd', 'even'].index(par)),
                  mistakes='Odd × odd = odd. If one factor is even, the product is even.', say='Look at the 2 factors. Is one of them even?',
                  stuck='Color the odd products on the chart and look for the pattern (odd and even products).',
                  steps=[(f'{a} is {"even" if a % 2 == 0 else "odd"}. {b} is {"even" if b % 2 == 0 else "odd"}.', f'{a}, {b}'),
                         ('Odd × odd = odd. Even × any = even.', par), (f'{a} × {b} = {a * b}: {par}.', par)],
                  calc=dict(v='g3_parity', a=a, b=b))
    if v < .55:
        o1, o2 = rng.sample([3, 5, 7, 9], 2)
        e1, e2 = rng.choice([2, 4, 6, 8]), rng.choice([2, 4, 6, 8])
        right = f'{o1} × {o2}'
        opts, ri = place(rng, right, [f'{e1} × {o1}', f'{o2} × {e2}'])
        return mk('patterns', grade, level, 'Circle the odd product.', circle_text(opts, ri),
                  mistakes='Picked one with an even factor: its product is even.', say='Odd × odd = odd.',
                  stuck='Find the one where both factors are odd (odd and even products).',
                  steps=[('Look for 2 odd factors.', right), (f'{right} = {o1 * o2}.', o1 * o2), (f'Circle {right}.', right)],
                  calc=dict(v='g3_oddprod', opts=opts))
    if v < .8:
        t = rng.choice([6, 7, 8, 9, 11, 12])
        k0 = rng.randint(2, 6)
        cells = [t * (k0 + i) for i in range(4)]
        gap = rng.randint(1, 3)
        shown = [str(x) if i != gap else '' for i, x in enumerate(cells)]
        return mk('patterns', grade, level, f'The {t} column. What is missing?', dig(cells[gap]), P.track(shown),
                  read=f'Down the {t} column: {", ".join(s or "what" for s in shown)}. What is missing?',
                  mistakes=f'A slip adding {t}.', say=f'Down the {t} column, the numbers go up by {t}.',
                  stuck=f'Count in {t}s on the multiplication chart (patterns).',
                  steps=[('Find the jump.', f'+{t}'), (f'{cells[gap - 1]} + {t} = {cells[gap]}.', cells[gap]), (f'The missing number is {cells[gap]}.', cells[gap])],
                  calc=dict(v='g3_gap', cells=[None if s == '' else int(s) for s in shown]))
    k = rng.randint(3, 9)
    return mk('patterns', grade, level, f'5 × {k} = {5 * k}, so 10 × {k} =', dig(10 * k), read=f'5 times {k} equals {5 * k}. So 10 times {k} equals what?',
              mistakes=f'{5 * k + 5}: added 5, not doubled.', say='The 10 column is double the 5 column.',
              stuck='Put a finger on the 5 column and the 10 column of the chart, row by row (patterns).',
              steps=[('10 is double 5.', f'double {5 * k}'), (f'{5 * k} + {5 * k} = {10 * k}.', 10 * k), (f'10 × {k} = {10 * k}.', 10 * k)],
              calc=dict(v='mul', a=10, b=k), focus=False)


def _apply(op, k, x): return x * k if op == '×' else x + k if op == '+' else x - k


def g_inout(grade, level, sup, rng, title):
    v = rng.random()
    if sup:
        op = rng.choice(['×', '+'])
        k = rng.choice([2, 3, 5, 10]) if op == '×' else rng.randint(2, 9)
        ins = sorted(rng.sample(range(1, 10), 4))
    else:
        op = rng.choice(['×', '+', '−'])
        k = rng.randint(2, 9) if op == '×' else rng.randint(3, 20)
        ins = sorted(rng.sample(range(2, 13) if op == '×' else range(max(2, k + 1) if op == '−' else 2, 50), 4))
    outs = [_apply(op, k, x) for x in ins]
    rule = f'{op} {k}'
    gap = 3 if sup else rng.randint(0, 3)
    shown = [None if i == gap else o for i, o in enumerate(outs)]
    word = {'×': 'multiply by', '+': 'add', '−': 'subtract'}[op]
    if sup or v < .6:
        return mk('inout', grade, level, 'Find the missing output.' if not sup else 'Find the missing number.', dig(outs[gap]),
                  P.io_table(ins, shown, rule if sup else None),
                  read=('The rule is ' + word + f' {k}. ' if sup else 'Look at each input and its output. ') + 'What is the missing number?',
                  mistakes=f'Used the rule on the wrong input. {ins[gap] + k if op == "×" else ins[gap] * k}: used the wrong operation.',
                  say=('Use the rule on the input.' if sup else 'Find the rule: what happens to every input? Check it works for each pair.'),
                  stuck='Take each input and its output in turn: what did we do to it? (input-output tables)',
                  steps=[('Find the rule.', f'{word} {k}'), ('Check a pair.', f'{ins[(gap + 1) % 4]} {op} {k} = {outs[(gap + 1) % 4]}'),
                         ('Use it on the input.', f'{ins[gap]} {op} {k} = {outs[gap]}')],
                  calc=dict(v='g3_io'))
    cands = {f'× {j}' for j in range(2, 10)} | {f'+ {j}' for j in range(1, 40)} | {f'− {j}' for j in range(1, 40)}
    pairs = list(zip(ins, outs))
    wrong = set()
    first_d = outs[0] - ins[0]
    for w in ([f'+ {first_d}' if first_d > 0 else f'− {-first_d}'] + ([f'× {outs[0] // ins[0]}'] if ins[0] and outs[0] % ins[0] == 0 else []) +
              [f'{op} {k + 1}', f'{op} {k - 1}' if k > 2 else f'{op} {k + 2}']):
        if w != rule and w in cands and not all(_apply(w[0], int(w[2:]), a) == b for a, b in pairs): wrong.add(w)
    wrong = sorted(wrong)[:2]
    opts, ri = place(rng, rule, wrong)
    return mk('inout', grade, level, 'Circle the rule.', circle_text(opts, ri), P.io_table(ins, outs),
              mistakes='Picked a rule that works for the first pair only.', say='Check the rule on every pair, not just one.',
              stuck='Try each rule on every input (input-output tables).',
              steps=[('Try each rule on the first pair.', f'{ins[0]} → {outs[0]}'), ('Check the other pairs.', f'{ins[1]} → {outs[1]}, {ins[2]} → {outs[2]}'), (f'Circle {rule}.', rule)],
              calc=dict(v='g3_iorule', opts=opts))


def g_twostep4(grade, level, sup, rng, title):
    if sup:
        r, c = rng.randint(2, 3), rng.randint(3, 5)
        x = rng.randint(1, c)
        thing = rng.choice(['dates', 'apples', 'cookies'])
        return mk('twostep4', grade, level, f'{r} bags of {c}. {x} {"is" if x == 1 else "are"} eaten. How many are left?', dig(r * c - x), P.array_cross(r, c, x),
                  read=f'{r} bags of {c} {thing}. {x} {"is" if x == 1 else "are"} eaten. How many {thing} are left?',
                  mistakes=f'{r * c}: did only step 1. {r + c - x}: added the bags.', say=f'Step 1: {r} × {c}. Step 2: take away {x}.',
                  stuck='Count all, then count the ones crossed out and take them away (two steps).',
                  steps=[('Step 1: how many in all?', f'{r} × {c} = {r * c}'), ('Step 2: take away.', f'{r * c} − {x} = {r * c - x}'), (f'{r * c - x} are left.', r * c - x)],
                  calc=dict(v='g3_cross'))
    kind = rng.randrange(5)
    if kind == 0:
        a, b = rng.randint(3, 6), rng.randint(4, 9); c = rng.randint(2, a * b - 5)
        pr, ops = f'{a} bags of {b} dates. {c} are eaten. How many are left?', [['×', b], ['−', c]]
    elif kind == 1:
        d = rng.choice([3, 4, 5]); tot = d * rng.randint(5, 9); b = rng.randint(2, 6); a = tot - b
        pr, ops = f'{a} students. {b} more come. {d} sit in each car. How many cars?', [['+', b], ['÷', d]]
    elif kind == 2:
        a, b = rng.randint(3, 8), rng.randint(4, 9); c = rng.randint(3, 15)
        pr, ops = f'{a} rows of {b} chairs. {c} more chairs. How many chairs?', [['×', b], ['+', c]]
    elif kind == 3:
        d = rng.choice([3, 4, 5]); q = rng.randint(6, 12); c = rng.randint(1, q - 2); a = d * q
        pr, ops = f'{d} children share {a} pencils equally. Each gives {c} away. How many does each have now?', [['÷', d], ['−', c]]
    else:
        d = rng.choice([3, 4, 6]); q = rng.randint(4, 9); c = rng.randint(2, 9); a = d * q + c
        pr, ops = f'{a} cookies. {c} are eaten. The rest go in {d} boxes equally. How many in each box?', [['−', c], ['÷', d]]
    r1 = _step(a, *ops[0]); r2 = _step(r1, *ops[1])
    return mk('twostep4', grade, level, pr, dig(r2),
              mistakes=f'{r1}: did only step 1.', say='Step 1: find the number you need first. Step 2: use it. Does the answer make sense?',
              stuck='Draw a bar model for each step, or act it out with counters (two-step problems).',
              steps=[('Step 1.', f'{a} {ops[0][0]} {ops[0][1]} = {r1}'), ('Step 2.', f'{r1} {ops[1][0]} {ops[1][1]} = {r2}'), (f'The answer is {r2}.', r2)],
              calc=dict(v='g3_steps', start=a, ops=ops), focus=False)


# ---------------------------------------------------------------- one-step × and ÷ word problems (3.OA.A.3)
ONE_NAMES = ['Sara', 'Omar', 'Ali', 'Noor', 'Huda', 'Mariam', 'Ahmed', 'Mona']
ONE_HOLD = [('bags', 'bag', 'dates'), ('plates', 'plate', 'dates'), ('boxes', 'box', 'pencils'), ('packs', 'pack', 'stickers'), ('bags', 'bag', 'cookies')]


def g_onestep(grade, level, sup, rng, title):
    """the lesson's stories: choose × or ÷, one step. g groups of e (g × e = t), facts within 100. Support: the 2, 5 and
    10 facts and small groups, with the Equal groups bar that shows the numbers (? for the unknown)."""
    nm = rng.choice(ONE_NAMES)
    if sup:
        e = rng.choice([2, 5, 10]); g = rng.randint(2, 5)
        kind = rng.choice(['groups', 'share'])
    else:
        g = rng.randint(3, 9); e = rng.randint(3, 9)
        kind = rng.choice(['groups', 'array', 'riyals', 'share', 'group', 'cut'])
    t = g * e
    holds, hold, thing = rng.choice(ONE_HOLD)
    unit = prefix = None
    if kind == 'groups':
        op = '×'
        pr = f'{nm} has {g} {holds}. Each {hold} has {e} {thing}. How many {thing} in all?'
        pic, end = P.bar_equal(g, str(e), '?'), f'{t} {thing} in all.'
    elif kind == 'array':
        op, row_thing = '×', rng.choice(['chairs', 'eggs', 'trees', 'desks'])
        pr = f'There are {g} rows of {row_thing}. Each row has {e} {row_thing}. How many {row_thing} are there?'
        pic, end = '', f'{t} {row_thing}.'
    elif kind == 'riyals':
        op, prefix, buy = '×', 'QR', rng.choice(['packs of pens', 'books', 'boxes of dates', 'toy cars'])
        one = {'packs of pens': 'pack', 'books': 'book', 'boxes of dates': 'box', 'toy cars': 'car'}[buy]
        pr = f'{nm} buys {g} {buy}. Each {one} costs QR {e}. How much does {nm} pay?'
        pic, end = '', f'{nm} pays QR {t}.'
    elif kind == 'share':
        op = '÷'
        on = 'on' if hold == 'plate' else 'in'
        pr = f'{nm} shares {t} {thing} equally {on}to {g} {holds}. How many {thing} are {on} each {hold}?'
        pic, end = (P.bar_equal(g, '?', str(t)) if sup else ''), f'{e} {thing} {on} each {hold}.'
    elif kind == 'group':
        op = '÷'
        pr = f'There are {t} {thing}. {e} {thing} go {"on" if hold == "plate" else "in"} each {hold}. How many {holds}?'
        pic, end = '', f'{g} {holds}.'
    else:
        op, unit = '÷', 'cm'
        pr = f'A ribbon is {t} cm long. {nm} cuts it into {g} equal pieces. How long is each piece?'
        pic, end = '', f'Each piece is {e} cm long.'
    if op == '×':
        ans, sent, mis = t, f'{g} × {e} = {t}', f'{g + e}: added the two numbers. Equal groups: multiply.'
        say, stuck = f'{g} equal groups of {e}. Equal groups put together: multiply.', f'Draw {g} groups of {e} dots, or count in {e}s: ' + counts(e, g) + '.'
    else:
        d, ans = (g, e) if kind in ('share', 'cut') else (e, g)
        sent, mis = f'{t} ÷ {d} = {ans}', f'{t - d}: took away, not shared. {t * d}: multiplied.'
        say = (f'{t} shared equally into {d}: divide.' if kind != 'group' else f'How many groups of {d} are in {t}? Divide.')
        stuck = f'Share {t} counters into {d} equal groups, one at a time.' if kind != 'group' else f'Count in {d}s up to {t}: ' + counts(d, ans) + '. Count the jumps.'
    answer = dict(dig(ans))
    if unit: answer['unit'] = unit
    if prefix: answer['prefix'] = prefix
    return mk('onestep', grade, level, pr, answer, pic, mistakes=mis, say=say, stuck=stuck,
              ell='Read the story twice. Circle the two numbers. Ask: "Put equal groups together, or share?"',
              tier2='Act it out with counters and paper plates. Then draw the Equal groups bar.',
              steps=[('Read. Circle the numbers.', f'{t if op == "÷" else g} and {(d if op == "÷" else e)}'),
                     ('Equal groups together: ×.' if op == '×' else 'Shared or grouped equally: ÷.', op), ('Write and solve.', sent), (end, ans)],
              calc=dict(v='g3_onestep', op=op), focus=bool(pic))


def _step(x, op, k): return {'×': x * k, '÷': x // k, '+': x + k, '−': x - k}[op]


GEN = {'tablefacts': g_tablefacts, 'muldivby': g_muldivby, 'mult3': g_mult3, 'times10': g_times10, 'div10': g_div10, 'mul01': g_mul01,
       'div1': g_div1, 'mul3n': g_mul3n, 'props': g_props, 'related': g_related, 'informal': g_informal, 'mul2d': g_mul2d,
       'mul3d': g_mul3d, 'div2d': g_div2d, 'div2dr': g_div2dr, 'div3d': g_div3d, 'corresp': g_corresp, 'efficient': g_efficient,
       'factors': g_factors, 'usefactors': g_usefactors, 'patterns': g_patterns, 'inout': g_inout, 'twostep4': g_twostep4,
       'onestep': g_onestep}


# ---------------------------------------------------------------- solve: worked out again from calc and the picture
def ev(s):
    """the value of a printed expression: whole numbers (commas allowed), × ÷ + − and parentheses, in the usual order."""
    t = M.plain(s).replace(',', '').replace('×', '*').replace('÷', '/').replace('−', '-')
    if not re.fullmatch(r'[\d\s+\-*/()]+', t): raise ValueError(s)
    v = eval(t, {'__builtins__': {}}, {})          # safe: only digits, spaces, + - * / and parentheses get here
    return int(v) if float(v).is_integer() else v


def findx(eq):
    """the whole number that makes eq ('? × 6 = 42', '12 × 4 = 12 × 2 × ?') true; None when there is not exactly one."""
    lhs, rhs = M.plain(eq).split('=')
    hits = []
    for x in range(0, 2001):
        try:
            if abs(ev(lhs.replace('?', str(x))) - ev(rhs.replace('?', str(x)))) < 1e-9: hits.append(x)
        except ZeroDivisionError:
            pass
    return hits[0] if len(hits) == 1 else None


def pv_vals(svg_s): return [int(x) for x in re.findall(r'data-val="(\d+)"', svg_s)]


def one_index(ok): return ok[0] if len(ok) == 1 else -1


def solve_g3(it):
    c, a, pic = it['calc'], it['answer'], it.get('picture') or ''
    v = c['v']
    num = M._num
    if v == 'g3_onestep':                                   # read the story again: its two numbers, × or ÷
        n = [int(x) for x in re.findall(r'\d+', M.plain(it['prompt']))]
        if len(n) != 2: return 'not two numbers'
        if c['op'] == '×': return num(n[0] * n[1])
        hi, lo = max(n), min(n)
        return num(hi // lo) if hi % lo == 0 else 'not exact'
    if v == 'g3_findx':
        x = findx(c['eq']); return num(x) if x is not None else 'none'
    if v == 'g3_expr': return num(ev(c['e']))
    if v == 'g3_eq':
        want = ev(c['e']) if 'e' in c else c['target']
        return one_index([i for i, o in enumerate(c['opts']) if ev(o) == want])
    if v == 'g3_pvsum': return num(sum(pv_vals(pic)))
    if v == 'g3_pvcount':
        vals = pv_vals(pic)
        if c.get('n') is not None and sum(vals) != c['n']: return 'wrong picture'
        return num(sum(1 for x in vals if x == c['m']))
    if v == 'g3_pvshare':
        parts = re.split(r'data-grp="', pic)[1:]
        tot = [sum(pv_vals(p)) for p in parts]
        return num(tot[0]) if len(set(tot)) == 1 else 'unequal'
    if v in ('g3_b10sum', 'g3_b10grp'):
        parts = re.split(r'data-grp="', pic)[1:]
        val = [10 * len(re.findall(r'data-obj="ten"', p)) + len(re.findall(r'data-obj="one"', p)) for p in parts]
        if v == 'g3_b10sum': return num(sum(val))
        return num(len(val)) if set(val) == {c['d']} else 'unequal'
    if v == 'g3_pw_mul':
        whole, p1, p2 = [int(x) for x in re.findall(r'>(\d+)</text>', pic)]
        assert p1 + p2 == whole
        return num(whole * c['k'])
    if v == 'g3_claim': return ['Yes', 'No'].index('Yes' if ev(c['e']) == c['claim'] else 'No')
    if v == 'g3_waysmul':
        n = M.n_obj(pic, 'shirt') * M.n_obj(pic, 'shorts')
        return one_index([i for i, o in enumerate(c['opts']) if '×' in o and ev(o) == n])
    if v == 'g3_arrcols':
        rs = M.rows(pic)
        return num(rs[0]) if len(rs) == c['r'] and len(set(rs)) == 1 and sum(rs) == c['n'] else 'not the array'
    if v == 'g3_factor': return one_index([i for i, o in enumerate(c['opts']) if c['n'] % int(o) == 0])
    if v == 'g3_npairs': return num(sum(1 for x in range(1, c['n'] + 1) if c['n'] % x == 0 and x * x <= c['n']))
    if v == 'g3_parity': return a['options'].index('even' if (c['a'] * c['b']) % 2 == 0 else 'odd')
    if v == 'g3_oddprod': return one_index([i for i, o in enumerate(c['opts']) if ev(o) % 2 == 1])
    if v == 'g3_gap':
        cells = c['cells']
        known = [(i, x) for i, x in enumerate(cells) if x is not None]
        (i0, x0), (i1, x1) = known[0], known[1]
        step = (x1 - x0) // (i1 - i0)
        j = cells.index(None)
        return num(x0 + (j - i0) * step)
    if v in ('g3_io', 'g3_iorule'):
        ins = {int(i): int(x) for i, x in re.findall(r'data-in="(\d+):(\d+)"', pic)}
        outs = {int(i): (int(x) if x else None) for i, x in re.findall(r'data-out="(\d+):(\d*)"', pic)}
        pairs = [(ins[i], outs[i]) for i in ins if outs.get(i) is not None]
        if v == 'g3_iorule':
            ok = []
            for i, o in enumerate(c['opts']):
                op, k = M.plain(o).split()
                if all(_apply(op, int(k), x) == y for x, y in pairs): ok.append(i)
            return one_index(ok)
        rules = []
        d = {y - x for x, y in pairs}
        if len(d) == 1: rules.append(('+', d.pop()))
        if all(x and y % x == 0 for x, y in pairs) and len({y // x for x, y in pairs}) == 1: rules.append(('×', pairs[0][1] // pairs[0][0]))
        if len(rules) != 1: return 'no rule'
        miss = [i for i in ins if outs.get(i) is None]
        op, k = rules[0]
        return num(_apply(op, k, ins[miss[0]]))
    if v == 'g3_cross': return num(M.n_obj(pic) - len(re.findall(r'data-cross=', pic)))
    if v == 'g3_steps':
        x = c['start']
        for op, k in c['ops']:
            if op == '÷' and x % k: return 'not whole'
            x = {'×': x * k, '÷': x // k, '+': x + k, '−': x - k}[op]
        return num(x)
    raise KeyError(v)
