"""Statistics bank, Grade 5 lessons (warmups-all, Phase 2). The per-grade module for stats at G5 (bank/__init__.py,
PER-GRADE MODULES): skill_of, make and solve for all 7 G5 stats lessons (lessons/_kit/defs/g5_*.py, WRM Year 6).

  piedraw    Draw pie charts (4.MD.C.6, 5.NF.B.4): the angle of a sector from the data (15 of 60 people: 90°), the
             missing angle of a pie chart (360° in all); Support: a circle cut into equal parts, the angle of the
             shaded part, or the missing angle with 180° and 90° parts
  piefrac    Read and interpret pie charts (5.NF.B.4): sectors of halves, quarters, eighths, thirds and sixths, and the
             total: how many chose one, what fraction chose one, how many chose one or the other; Support shows the
             equal parts with dashed lines
  piepct     Pie charts with percentages (6.RP.A.3): sectors labeled in percents: how many chose one, the missing
             percent, how many more chose one than another
  mean       The mean (5.MD.B.2): the mean of 3 or 4 numbers, a missing number from the mean, the total from the mean;
             Support: level the cube towers
  dualbar    Dual bar charts (3.MD.B.3): 2 bars for each category and a key: read one, the difference in one category,
             the total for one category, the most for one group
  fracplot   Fraction line plots (5.MD.B.2, stats_grade_g3.py at G5): quarters and eighths of inches, liters and
             kilograms: how many, the most, longest minus shortest, the total of one column
  readline   Line graphs (stats_grade_g3.py at G5 numbers): a value, when, how much it grew or leaked, the most
Pie charts print with 3.5 mm labels (stats_grade_g5_draw.py, min_h_mm 40). solve() reads the drawing back: each
sector's fraction from its arc end points, the printed percents and angles, the bars against the scale, the cubes.
"""
import re
from fractions import Fraction as Fr

from .. import items as I
from . import stats as base
from . import stats_grade_g3 as G3
from . import stats_grade_g5_draw as P

S, mk, dg, mis, frs = base.S, G3.mk, G3.dg, G3.mis, G3.frs

SKILLS = {
    'piedraw': 'pie chart angles: the angle for a number of people, the missing angle (360° in all)',
    'piefrac': 'read a pie chart in fractions: how many chose one, what fraction, one or the other',
    'piepct': 'read a pie chart in percents: how many chose one, the missing percent, how many more',
    'mean': 'the mean of a small set, a missing number from the mean, or level the towers',
    'dualbar': 'read a dual bar chart: one bar, the difference in a category, a category total, the most',
}
TITLES = {'draw pie charts': 'piedraw', 'read and interpret pie charts': 'piefrac', 'pie charts with percentages': 'piepct',
          'the mean': 'mean', 'dual bar charts': 'dualbar', 'fraction line plots': 'fracplot', 'line graphs': 'readline'}


def skill_of(title, grade):
    t = title.lower().strip()
    if t in TITLES: return TITLES[t]
    return base.skill_of(title, grade)


def make(skill, grade, level, rng, title=''):
    if skill in GEN: return GEN[skill](grade, level, rng)
    if skill in G3.GEN: return G3.GEN[skill](grade, level, rng)
    return base.make(skill, grade, level, rng, title)


PCTX = [  # (what was chosen, who, names: 4 or 5 letters at most so they fit a 1/8 sector)
    ('a color', 'children', ['Red', 'Blue', 'Green', 'Pink', 'Gray']),
    ('a way to school', 'children', ['Bus', 'Car', 'Walk', 'Bike']),
    ('a juice', 'children', ['Mango', 'Apple', 'Lime', 'Kiwi']),
    ('a sport', 'children', ['Swim', 'Run', 'Chess', 'Golf']),
    ('a lunch', 'people', ['Fish', 'Rice', 'Soup', 'Salad']),
    ('a fruit', 'children', ['Dates', 'Mango', 'Figs', 'Pear']),
]
FSETS = [[Fr(1, 2), Fr(1, 4), Fr(1, 4)], [Fr(1, 2), Fr(1, 4), Fr(1, 8), Fr(1, 8)], [Fr(3, 8), Fr(1, 4), Fr(1, 4), Fr(1, 8)],
         [Fr(1, 3), Fr(1, 3), Fr(1, 6), Fr(1, 6)], [Fr(1, 2), Fr(1, 3), Fr(1, 6)], [Fr(3, 4), Fr(1, 8), Fr(1, 8)],
         [Fr(1, 2), Fr(3, 8), Fr(1, 8)], [Fr(2, 3), Fr(1, 6), Fr(1, 6)], [Fr(1, 4), Fr(1, 4), Fr(1, 4), Fr(1, 4)]]
SUP_FSETS = [[Fr(1, 2), Fr(1, 4), Fr(1, 4)], [Fr(1, 2), Fr(1, 2)], [Fr(3, 4), Fr(1, 4)], [Fr(1, 4), Fr(1, 4), Fr(1, 2)]]


def lcd(fs):
    from math import lcm
    out = 1
    for f in fs: out = lcm(out, f.denominator)
    return out


WORD = {'Bus': 'the bus', 'Car': 'the car', 'Walk': 'walking', 'Bike': 'the bike', 'Swim': 'swimming', 'Run': 'running'}


def w(nm):
    """a label as it reads in a sentence: 'Swim' -> 'swimming', 'Red' -> 'red'."""
    return WORD.get(nm, nm.lower())


def _pie_ctx(rng, n, fs=None):
    """names for n sectors; a small sector (1/8 or 15%) gets a name of 4 letters or fewer, so it fits."""
    what, who, names = rng.choice(PCTX)
    if not fs: return what, who, rng.sample(names, n)
    small = [i for i in range(n) if fs[i] <= Fr(3, 20)]
    short = rng.sample([x for x in names if len(x) <= 4], len(small))
    rest = rng.sample([x for x in names if x not in short], n - len(small))
    out = [None] * n
    for i in small: out[i] = short.pop()
    for i in range(n):
        if out[i] is None: out[i] = rest.pop()
    return what, who, out


TEACH = dict(say='The whole circle is everyone (all 360°). Each sector is a part of the whole.',
             ell='Point to one sector: "part". Trace the circle: "whole". Students repeat.',
             tier2='Fold a paper circle into the equal parts. Color the parts for one sector and count them.')


# ---------------------------------------------------------------- read and interpret pie charts (fractions)
def piefrac(grade, level, rng):
    sup = level == 'Support'
    fs = list(rng.choice(SUP_FSETS if sup else FSETS))
    rng.shuffle(fs)
    what, who, names = _pie_ctx(rng, len(fs), fs)
    d = lcd(fs)
    N = d * rng.randint(2, 5 if sup else 12)
    if not sup and N > 120: N = d * rng.randint(2, 120 // d)
    secs = list(zip(names, fs))
    q = rng.choice(['count', 'frac'] if sup else ['count', 'frac', 'frac', 'two'])
    pic = P.pie(secs, parts=d if sup else None)
    i = rng.randrange(len(fs))
    nm, f = secs[i]
    if q == 'count':
        a = f * N
        p = f'{N} {who} chose {what}. How many chose {w(nm)}?'
        steps = [S(f'{nm} is {frs(f)} of the circle.', frs(f)), S(f'Find {frs(f)} of {N}: divide by {f.denominator}, then multiply by {f.numerator}.',
                                                                   f'{N} ÷ {f.denominator} × {f.numerator} = {a}'), S(f'{a} {who}.', str(a))]
        wrong = mis(a, [(N // f.denominator if f.numerator > 1 else None, f'found 1/{f.denominator}, not {frs(f)}'), (N - a, 'found the rest, not the sector'),
                        (f.denominator, 'wrote the bottom of the fraction')])
        ans = dg(a)
        calc = dict(q='count', N=N, a=nm)
    elif q == 'frac':
        p = f'What fraction of the {who} chose {w(nm)}?'
        ans = {'type': 'fraction', 'value': frs(f)}
        if not sup:                     # Core: circle 1 of 3 (the sectors counted, another sector's fraction)
            opts = [frs(f)]
            for x in [Fr(1, len(fs))] + [g for g in fs if g != f] + [f / 2, min(f * 2, Fr(1))]:
                if frs(x) not in opts and len(opts) < 3: opts.append(frs(x))
            rng.shuffle(opts)
            ans = {'type': 'choice', 'options': opts, 'right': opts.index(frs(f))}
        steps = [S(f'How many equal parts of this size make the whole circle?', f'{f.denominator} parts' if f.numerator == 1 else f'{f.denominator} parts, {nm} has {f.numerator}'),
                 S(f'{nm} is {frs(f)} of the circle.', frs(f))]
        wrong = 'A fraction of the wrong sector. Counted the sectors (1/3 for 3 sectors) instead of the size of the part.'
        calc = dict(q='frac', a=nm)
    else:
        j = rng.choice([x for x in range(len(fs)) if x != i])
        nm2, f2 = secs[j]
        a = (f + f2) * N
        p = f'{N} {who} chose {what}. How many chose {w(nm)} or {w(nm2)}?'
        steps = [S(f'{nm} is {frs(f)}, {nm2} is {frs(f2)}.', f'{frs(f)} + {frs(f2)} = {frs(f + f2)}'),
                 S(f'Find {frs(f + f2)} of {N}.', f'{N} ÷ {(f + f2).denominator} × {(f + f2).numerator} = {a}'), S(f'{a} {who}.', str(a))]
        wrong = mis(a, [(f * N, f'found {nm} only'), (N - a, 'found the other sectors')])
        ans = dg(a)
        calc = dict(q='two', N=N, a=nm, b=nm2)
    return mk('piefrac', grade, level, p, ans, pic, calc=calc, steps=steps, mistakes=wrong, min_h=P.PIE_MIN_H,
              stuck='If stuck, say or show: how many of this sector make the whole circle? That is the bottom of the fraction (fraction of an amount).',
              **TEACH)


# ---------------------------------------------------------------- pie charts with percentages
PSETS = [[50, 25, 25], [50, 30, 20], [40, 35, 25], [40, 30, 15, 15], [45, 25, 15, 15], [35, 25, 20, 20], [30, 30, 25, 15], [60, 25, 15]]
SUP_PSETS = [[50, 25, 25], [50, 30, 20], [75, 25], [60, 20, 20]]


def piepct(grade, level, rng):
    sup = level == 'Support'
    ps = list(rng.choice(SUP_PSETS if sup else PSETS))
    rng.shuffle(ps)
    what, who, names = _pie_ctx(rng, len(ps), [Fr(x, 100) for x in ps])
    N = rng.choice([20, 40, 100] if sup else [20, 40, 60, 80, 100, 200, 300, 400])
    secs = [(nm, Fr(p, 100)) for nm, p in zip(names, ps)]
    q = rng.choice(['count', 'missing'] if sup else ['count', 'missing', 'missing', 'more'])
    lab = {nm: f'{p}%' for nm, p in zip(names, ps)}
    i = rng.randrange(len(ps))
    nm, pc = names[i], ps[i]
    if q == 'missing':
        lab[nm] = '?'
        pic = P.pie(secs, second=lab)
        others = [p for k, p in enumerate(ps) if k != i]
        p = 'Find the missing percent.'
        ans = dg(pc, '%')
        steps = [S('The whole circle is 100%.', '100%'), S('Add the other percents.', ' + '.join(f'{x}%' for x in others) + f' = {sum(others)}%'),
                 S('Take it away from 100%.', f'100 − {sum(others)} = {pc}'), S(f'The missing percent is {pc}%.', f'{pc}%')]
        wrong = mis(pc, [(360 - sum(others), 'used 360, not 100'), (sum(others), 'added, but did not take away from 100')])
        calc = dict(q='missing', a=nm)
    else:
        pic = P.pie(secs, second=lab)
        if q == 'count':
            a = pc * N // 100
            p = f'{N} {who} chose {what}. How many chose {w(nm)}?'
            steps = [S(f'{nm} is {pc}%.', f'{pc}%'), S(f'Find {pc}% of {N}.', f'{N} ÷ 100 × {pc} = {a}' if N % 100 == 0 else f'{pc}% = {pc}/100; {pc}/100 × {N} = {a}'),
                     S(f'{a} {who}.', str(a))]
            wrong = mis(a, [(pc, 'wrote the percent, not the number'), (N - a, 'found the rest')])
            calc = dict(q='count', N=N, a=nm)
        else:
            j = rng.choice([x for x in range(len(ps)) if ps[x] != pc])
            if ps[j] > pc: i, j = j, i
            nm, nm2 = names[i], names[j]
            a = (ps[i] - ps[j]) * N // 100
            p = f'{N} {who} chose {what}. How many more chose {w(nm)} than {w(nm2)}?'
            steps = [S(f'{nm} is {ps[i]}%, {nm2} is {ps[j]}%.', f'{ps[i]} − {ps[j]} = {ps[i] - ps[j]}%'),
                     S(f'Find {ps[i] - ps[j]}% of {N}.', f'{a}'), S(f'{a} more.', str(a))]
            wrong = mis(a, [(ps[i] - ps[j], 'wrote the difference in percent, not in people'), (ps[i] * N // 100, f'found {nm} only')])
            calc = dict(q='more', N=N, a=nm, b=nm2)
        ans = dg(a)
    return mk('piepct', grade, level, p, ans, pic, calc=calc, steps=steps, mistakes=wrong, min_h=P.PIE_MIN_H,
              stuck='If stuck, say or show: 10% is the total ÷ 10; build the percent from 10%s and 5%s (percent of an amount).',
              **TEACH)


# ---------------------------------------------------------------- draw pie charts (angles)
ANG_N = [12, 18, 20, 24, 30, 36, 40, 45, 60, 72, 90, 120]
MSETS = [[180, 90, 90], [180, 120, 60], [120, 120, 60, 60], [150, 90, 60, 60], [100, 80, 120, 60], [200, 100, 60], [140, 100, 70, 50], [90, 90, 120, 60]]
SUP_MSETS = [[180, 90, 90], [180, 120, 60], [90, 90, 180], [120, 120, 120]]


def piedraw(grade, level, rng):
    sup = level == 'Support'
    q = rng.choice(['parts', 'missing'] if sup else ['angle', 'angle', 'missing'])
    if q == 'angle':
        what, who, names = _pie_ctx(rng, 1)
        N = rng.choice(ANG_N)
        per = 360 // N
        k = rng.choice([x for x in range(1, N) if Fr(x, N).denominator <= 12 and x * per <= 270])
        a = k * per
        p = f'{N} {who} chose {what}. {k} chose {w(names[0])}. What angle is the {names[0]} sector?'
        return mk('piedraw', grade, level, p, dg(a, '°'), calc=dict(q='angle', N=N, k=k),
                  steps=[S('The whole circle is 360°.', '360°'), S(f'Each one of the {N} {who} gets 360° ÷ {N}.', f'{per}°'),
                         S(f'{k} {who}: multiply.', f'{k} × {per} = {a}'), S(f'The angle is {a}°.', f'{a}°')],
                  mistakes=mis(a, [(k, 'wrote the number of people'), (100 * k // N if 100 * k % N == 0 else None, 'used 100, not 360'), (per, 'found one person only')]),
                  stuck=f'If stuck, say or show: 360 ÷ {N} = {per}, so each one is {per}° (angles in a circle).', **TEACH)
    if q == 'parts':
        n = rng.choice([2, 3, 4, 6])
        k = 1 if n < 4 else rng.choice([1, 2] if n == 4 else [1, 2])
        if n == 4 and k == 2: k = 1 if rng.random() < .5 else 3
        f = Fr(k, n)
        nm = 'A'
        secs = [(nm, f), ('', 1 - f)]
        pic = P.pie(secs, parts=n, fills={nm: '#8cc4ee', '': '#fff'})
        a = 360 * k // n
        p = f'The circle has {n} equal parts. What is the angle of the blue part?'
        return mk('piedraw', grade, level, p, dg(a, '°'), pic, calc=dict(q='parts', n=n), min_h=P.PIE_MIN_H,
                  steps=[S('The whole circle is 360°.', '360°'), S(f'1 part is 360° ÷ {n}.', f'{360 // n}°'),
                         S(f'The blue part is {k} part{"s" if k > 1 else ""}.', f'{k} × {360 // n} = {a}'), S(f'The angle is {a}°.', f'{a}°')],
                  mistakes=mis(a, [(k, 'counted the parts, not the degrees'), (100 * k // n if 100 * k % n == 0 else None, 'used 100, not 360')]),
                  stuck='If stuck, say or show: a whole turn is 360°, a half turn 180°, a quarter turn 90° (angles in a circle).', **TEACH)
    angs = list(rng.choice(SUP_MSETS if sup else MSETS))
    rng.shuffle(angs)
    what, who, names = _pie_ctx(rng, len(angs), [Fr(x, 360) for x in angs])
    i = rng.randrange(len(angs))
    lab = {nm: f'{x}°' for nm, x in zip(names, angs)}
    lab[names[i]] = '?'
    pic = P.pie([(nm, Fr(x, 360)) for nm, x in zip(names, angs)], second=lab)
    others = [x for k, x in enumerate(angs) if k != i]
    a = angs[i]
    return mk('piedraw', grade, level, 'Find the missing angle.', dg(a, '°'), pic, calc=dict(q='missing', a=names[i]), min_h=P.PIE_MIN_H,
              steps=[S('The angles in a whole circle add to 360°.', '360°'), S('Add the other angles.', ' + '.join(f'{x}°' for x in others) + f' = {sum(others)}°'),
                     S('Take it away from 360°.', f'360 − {sum(others)} = {a}'), S(f'The missing angle is {a}°.', f'{a}°')],
              mistakes=mis(a, [(100 - sum(others) if sum(others) < 100 else None, 'used 100, not 360'), (sum(others), 'added, but did not take away from 360'),
                               (180 - sum(others) if sum(others) < 180 else None, 'used 180, not 360')]),
              stuck='If stuck, say or show: the angles around the middle of a circle make a whole turn, 360° (angles on a point).', **TEACH)


# ---------------------------------------------------------------- the mean
def mean(grade, level, rng):
    sup = level == 'Support'
    if sup:
        n = 3
        m = rng.randint(3, 6)
        while True:
            hs = [rng.randint(1, 8) for _ in range(n - 1)]
            last = m * n - sum(hs)
            if 1 <= last <= 8 and len(set(hs + [last])) > 1: break
        hs.append(last); rng.shuffle(hs)
        pic = P.towers(hs)
        return mk('mean', grade, level, 'Make the towers the same height. What is the mean?', dg(m), pic, calc=dict(q='towers'), min_h=24,
                  steps=[S('Count the cubes in each tower.', ', '.join(map(str, hs))), S('Add them.', ' + '.join(map(str, hs)) + f' = {sum(hs)}'),
                         S(f'Share them into {n} equal towers.', f'{sum(hs)} ÷ {n} = {m}'), S(f'The mean is {m}.', str(m))],
                  mistakes=mis(m, [(sum(hs), 'added, but did not share'), (max(hs), 'gave the tallest tower'), (n, 'wrote the number of towers')]),
                  say='Move cubes from the tall towers to the short ones until they are all the same height.',
                  stuck='If stuck, say or show: real cube towers; move one cube at a time from the tallest to the shortest (leveling to find the mean).',
                  ell='Say: "the same height". Students point to the tallest and the shortest tower.',
                  tier2='Build the towers with real cubes. Level them, then count one tower.')
    q = rng.choice(['list', 'list', 'missing', 'total'])
    if q == 'list':
        n = rng.choice([3, 4])
        m = rng.randint(4, 20)
        unit = rng.choice([None, None, 'mL'])
        mul = 50 if unit == 'mL' else 1
        while True:
            xs = [rng.randint(max(1, m - 8), m + 8) for _ in range(n - 1)]
            last = m * n - sum(xs)
            if 1 <= last and abs(last - m) <= 10 and len(set(xs + [last])) == n: break
        xs.append(last); rng.shuffle(xs)
        xs = [x * mul for x in xs]; m *= mul
        if unit:
            lst = ', '.join(f'{x} mL' for x in xs[:-1]) + f' and {xs[-1]} mL'
            p = f'{n} glasses hold {lst} of juice. Find the mean.'
        else:
            p = f'Find the mean of {", ".join(map(str, xs[:-1]))} and {xs[-1]}.'
        return mk('mean', grade, level, p, dg(m, unit), calc=dict(q='list', xs=xs),
                  steps=[S('Add the numbers.', ' + '.join(map(str, xs)) + f' = {sum(xs)}'), S(f'There are {n} numbers. Divide by {n}.', f'{sum(xs)} ÷ {n} = {m}'),
                         S(f'The mean is {m}.', str(m))],
                  mistakes=mis(m, [(sum(xs), 'added, but did not divide'), (sum(xs) // 10 if sum(xs) % 10 == 0 and n != 10 else None, 'divided by 10, not by how many numbers'),
                                   (sorted(xs)[n // 2], 'gave the middle number')]),
                  say='Mean: add them all, then divide by how many there are.',
                  stuck='If stuck, say or show: towers of cubes for each number, then level them (the mean shares the total equally).',
                  ell='Say: "add, then share". Students repeat.', tier2='Use cube towers for each number. Level them.')
    if q == 'missing':
        m = rng.randint(5, 15)
        while True:
            a, b = rng.sample(range(max(1, m - 7), m + 8), 2)
            c = 3 * m - a - b
            if c >= 1 and c not in (a, b): break
        p = f'The mean of 3 numbers is {m}. Two of them are {a} and {b}. Find the third number.'
        return mk('mean', grade, level, p, dg(c), calc=dict(q='missing', m=m, k=[a, b]),
                  steps=[S('Find the total: mean × how many.', f'{m} × 3 = {3 * m}'), S('Take away the 2 numbers you know.', f'{3 * m} − {a} − {b} = {c}'),
                         S(f'The third number is {c}.', str(c))],
                  mistakes=mis(c, [(m, 'gave the mean'), (3 * m - a, 'took away only one number'), (m * 2 - a - b if m * 2 > a + b else None, 'used 2 numbers, not 3, for the total')]),
                  say='Total = mean × how many. Then take away the numbers you know.',
                  stuck=f'If stuck, say or show: 3 towers of {m} cubes; take away towers of {a} and {b} (total from the mean).',
                  ell='Say: "total", "mean", "how many". Students repeat.', tier2=f'Build 3 towers of {m}. Remove cubes to make {a} and {b}.')
    n = rng.choice([4, 5, 6])
    m = rng.randint(3, 12)
    p = f'The mean of {n} numbers is {m}. What is the total of the {n} numbers?'
    return mk('mean', grade, level, p, dg(n * m), calc=dict(q='total', n=n, m=m),
              steps=[S('The mean shares the total equally.', f'{n} numbers of {m}'), S('Total = mean × how many.', f'{m} × {n} = {n * m}'),
                     S(f'The total is {n * m}.', str(n * m))],
              mistakes=mis(n * m, [(n + m, 'added, not multiplied'), (m, 'gave the mean')]),
              say='The mean is the total shared equally. So the total is the mean times how many.',
              stuck=f'If stuck, say or show: {n} towers, each {m} cubes high; count all the cubes (total from the mean).',
              ell='Say: "total", "mean", "how many". Students repeat.', tier2=f'Build {n} towers of {m} cubes and count them.')


# ---------------------------------------------------------------- dual bar charts
DCTX = [
    dict(groups=['Boys', 'Girls'], cats=['Swim', 'Run', 'Chess', 'Golf'], one=['boys', 'girls'],
         value='How many {g} chose {c}?', diff='How many more {g} than {h} chose {c}?', total='How many chose {c} in all?',
         most='Which sport did the most {g} choose?'),
    dict(groups=['Grade 4', 'Grade 5'], cats=['Swim', 'Run', 'Chess', 'Golf'], one=['Grade 4 students', 'Grade 5 students'],
         value='How many in {G} chose {c}?', diff='How many more {g} than {h} chose {c}?', total='How many chose {c} in all?',
         most='Which sport did the most {g} choose?'),
    dict(groups=['Adults', 'Children'], cats=['Jan', 'Feb', 'Mar', 'Apr'], full={'Jan': 'January', 'Feb': 'February', 'Mar': 'March', 'Apr': 'April'},
         one=['adults', 'children'], value='How many {g} visited in {c}?', diff='How many more {g} than {h} visited in {c}?',
         total='How many people visited in {c}?', most='In which month did the most {g} visit?'),
]


def dualbar(grade, level, rng):
    sup = level == 'Support'
    c = rng.choice(DCTX)
    n = 3 if sup else 4
    cats = c['cats'][:n] if 'full' in c else rng.sample(c['cats'], n)
    if sup: step, k = rng.choice([1, 2]), rng.choice([5, 6])
    else: step, k = rng.choice([2, 5, 10]), rng.randint(6, 8)
    top = step * k
    while True:
        vals = [(rng.randint(1, k) * step, rng.randint(1, k) * step) for _ in range(n)]
        if all(a != b for a, b in vals) and len({v[0] for v in vals}) == n and len({v[1] for v in vals}) == n: break
    pic = P.dual_bar(cats, c['groups'], vals, step, top)
    cw = lambda x: c.get('full', {}).get(x, w(x))
    q = rng.choice(['value', 'diff'] if sup else ['value', 'value', 'diff', 'total', 'most'])
    i = rng.randrange(n)
    g = rng.randrange(2)
    calc = dict(q=q, c=cats[i], g=g, cats=cats, vals=[list(v) for v in vals])
    rd = lambda gg: S(f'{cats[i]}, the {c["groups"][gg]} bar ({["dark", "light"][gg]} in the key): go across to the scale.', str(vals[i][gg]))
    if q == 'value':
        a = vals[i][g]
        p = c['value'].format(g=c['one'][g], G=c['groups'][g], c=cw(cats[i]))
        steps = [rd(g), S(f'The answer is {a}.', str(a))]
        wrong = mis(a, [(vals[i][1 - g], 'read the other bar (check the key)'), (a + step, 'read the next line')])
        ans = dg(a)
    elif q == 'diff':
        g = 0 if vals[i][0] > vals[i][1] else 1
        a = vals[i][g] - vals[i][1 - g]
        calc['g'] = g
        p = c['diff'].format(g=c['one'][g], h=c['one'][1 - g], c=cw(cats[i]))
        steps = [rd(g), rd(1 - g), S('Subtract.', f'{vals[i][g]} − {vals[i][1 - g]} = {a}'), S(f'{a} more.', str(a))]
        wrong = mis(a, [(vals[i][g], 'read one bar, not the difference'), (sum(vals[i]), 'added the 2 bars')])
        ans = dg(a)
    elif q == 'total':
        a = sum(vals[i])
        p = c['total'].format(c=cw(cats[i]))
        steps = [rd(0), rd(1), S('Add the 2 bars.', f'{vals[i][0]} + {vals[i][1]} = {a}'), S(f'{a} in all.', str(a))]
        wrong = mis(a, [(max(vals[i]), 'read one bar only'), (abs(vals[i][0] - vals[i][1]), 'subtracted')])
        ans = dg(a)
    else:
        top_i = max(range(n), key=lambda x: vals[x][g])
        picks = sorted(rng.sample([x for x in range(n) if x != top_i], 2) + [top_i])
        opts = [cats[x] if 'full' not in c else cw(cats[x]) for x in picks]
        right = picks.index(top_i)
        p = c['most'].format(g=c['one'][g])
        steps = [S(f'Look only at the {c["groups"][g]} bars.', ', '.join(f'{cats[x]} {vals[x][g]}' for x in range(n))),
                 S('Find the tallest of them.', str(vals[top_i][g])), S(f'The answer is {opts[right]}.', opts[right])]
        wrong = 'Picked the tallest bar of the other group: check the key.'
        ans = {'type': 'choice', 'options': opts, 'right': right}
        calc['opts_c'] = [cats[x] for x in picks]
    return mk('dualbar', grade, level, p, ans, pic, calc=calc, steps=steps, mistakes=wrong, min_h=34,
              say=f'Read the key first: which color is which group. The scale goes up in {step}s.',
              stuck='If stuck, say or show: cover one group\'s bars with a strip of paper; read the key (dual bar charts).',
              ell='Point to the key: "dark: ' + c['groups'][0] + '. light: ' + c['groups'][1] + '." Students repeat.',
              tier2='Color the key squares and the bars the same color. Lay a ruler across from the top of the bar.')


GEN = {'piedraw': piedraw, 'piefrac': piefrac, 'piepct': piepct, 'mean': mean, 'dualbar': dualbar}


# ---------------------------------------------------------------- solve
def solve(it):
    sk, c, a = it['skill'], it['calc'], it['answer']
    pic = it.get('picture') or ''
    if sk == 'piefrac':
        secs = dict(P.decode_pie(pic))
        if c['q'] == 'frac':
            r = frs(secs[c['a']])
            return a['options'].index(r) if a['type'] == 'choice' else r
        f = secs[c['a']] + (secs[c['b']] if c['q'] == 'two' else 0)
        v = f * c['N']
        if v.denominator != 1: raise ValueError('not a whole number of people')
        return str(v.numerator)
    if sk == 'piepct':
        secs = dict(P.decode_pie(pic))
        lab = P.pie_labels(pic)
        pct = {}
        for nm, t in lab.items():
            if t != '?':
                pct[nm] = int(t.rstrip('%'))
                if Fr(pct[nm], 100) != secs[nm]: raise ValueError(f'{nm}: the label says {t}, the sector is {secs[nm]}')
        if c['q'] == 'missing': return str(100 - sum(pct.values()))
        if c['q'] == 'count': return str(pct[c['a']] * c['N'] // 100) if pct[c['a']] * c['N'] % 100 == 0 else 'not whole'
        return str((pct[c['a']] - pct[c['b']]) * c['N'] // 100)
    if sk == 'piedraw':
        q = c['q']
        if q == 'angle':
            v = Fr(360 * c['k'], c['N'])
            return str(v.numerator) if v.denominator == 1 else 'not whole'
        secs = P.decode_pie(pic)
        if q == 'parts':
            f = dict(secs)['A']
            return str(int(360 * f))
        lab = P.pie_labels(pic)
        known = 0
        for nm, f in secs:
            if lab[nm] != '?':
                if int(lab[nm].rstrip('°')) != 360 * f: raise ValueError(f'{nm}: label {lab[nm]}, sector {360 * f}°')
                known += int(lab[nm].rstrip('°'))
        return str(360 - known)
    if sk == 'mean':
        q = c['q']
        if q == 'towers':
            hs = P.decode_towers(pic)
            v = Fr(sum(hs), len(hs))
        elif q == 'list': v = Fr(sum(c['xs']), len(c['xs']))
        elif q == 'missing': v = Fr(3 * c['m'] - sum(c['k']))
        else: v = Fr(c['n'] * c['m'])
        if v.denominator != 1: raise ValueError('the mean is not whole')
        return f'{v.numerator:,}'
    if sk == 'dualbar':
        data = P.decode_dual(pic)
        want = {(cc, g): v[g] for cc, v in zip(c['cats'], c['vals']) for g in (0, 1)}
        if data != want: raise ValueError(f'the chart shows {data}, the data is {want}')
        q, cc, g = c['q'], c['c'], c['g']
        if q == 'value': return str(data[(cc, g)])
        if q == 'diff': return str(data[(cc, g)] - data[(cc, 1 - g)])
        if q == 'total': return str(data[(cc, 0)] + data[(cc, 1)])
        best = max(c['opts_c'] + [x for x in c['cats'] if x not in c['opts_c']], key=lambda x: data[(x, g)])
        return c['opts_c'].index(best)
    return G3.solve(it)
