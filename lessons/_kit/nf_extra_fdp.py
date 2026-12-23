"""Number Fluency Phase 3 wave 2: fractions, decimals and percents (strand 'fdp'), US Common Core placement.

Imported by nf_extra.extra(g). Same skill and fact form as nf_extra.py:
  skill {'id', 'name', 'strand': 'fdp', 'levels': [], 'facts', 'x': 1}; fact {'s', 't' (with one □), 'a'}.
Fractions are written "3/4" in the prompt and the answer; the board (numfluency.js) and the paper (nfprint.js) draw
every "n/d" stacked, and a fraction answer gets a stacked box (top number over bottom number).
A shaded shape is a picture as data, drawn in the browser:
  'g': {'k': 'frac', 'sh': 'bar'|'circle'|'rect', 'n': 3, 'd': 4}    n of d equal parts shaded
Placement: G3 name, equivalent, compare (3.NF.1-3); G4 equivalent incl. twelfths and hundredths, compare,
add/subtract like denominators, tenths and hundredths, decimal bonds to 1 (4.NF.1-7); G5 decimal bonds to 1 and 10
(5.NBT.7); percents are grade 6 in CCSS, so the two percent skills are G5 enrichment.
G1-G2 shapes (halves, thirds, fourths named in words) are left out: too few different facts and word answers read badly.
Every answer is worked out here and lessons/_kit/check_number_fluency_extra.py checks it again.
"""
import random
from fractions import Fraction as Fr
from decimal import Decimal as D

SID = 'fdp'


def skill(sid, name, facts):
    ts = [f['t'] + repr(f.get('g')) for f in facts]
    assert len(ts) == len(set(ts)), sid + ': two facts the same'
    assert 30 <= len(facts) <= 60, '%s: %d facts' % (sid, len(facts))
    return {'id': sid, 'name': name, 'strand': SID, 'levels': [], 'facts': facts, 'x': 1}


def fs(n, d):
    return '%d/%d' % (n, d)


def dec(x):   # Decimal or Fraction to "0.35", "6.3", "4"
    x = D(x.numerator) / D(x.denominator) if isinstance(x, Fr) else D(x)
    s = format(x.normalize(), 'f')
    return s


def take(rng, pool, n):
    pool = list(dict.fromkeys(pool))
    rng.shuffle(pool)
    return pool[:n]


def name_facts(sid):
    f = []
    for d in (2, 3, 4, 6, 8):
        for sh in ('bar', 'circle', 'rect'):
            if sh == 'rect' and d < 4:
                continue
            for n in range(1, d):
                f.append({'s': sid, 't': 'What fraction is shaded? □', 'a': fs(n, d), 'g': {'k': 'frac', 'sh': sh, 'n': n, 'd': d}})
    return f


def equiv_pairs(dens, top):   # (a, b, c, d): a/b = c/d, b < d, d a multiple of b, a/b in lowest terms
    out = []
    for b in dens:
        for d in dens:
            if d <= b or d % b or d > top:
                continue
            for a in range(1, b):
                if Fr(a, b).denominator == b:
                    out.append((a, b, a * d // b, d))
    return out


def equiv_facts(sid, rng, dens, top, n, wholes):
    P = equiv_pairs(dens, top)
    pool = []
    for a, b, c, d in P:
        pool += ['%s = □/%d|%d' % (fs(a, b), d, c), '%s = %d/□|%d' % (fs(a, b), c, d),
                 '%s = □/%d|%d' % (fs(c, d), b, a), '%s = %d/□|%d' % (fs(c, d), a, b)]
    pool = take(rng, pool, n - len(wholes)) + wholes
    return [{'s': sid, 't': p.split('|')[0], 'a': p.split('|')[1]} for p in pool]


def sym(x, y):
    return '<' if x < y else '>' if x > y else '='


def cmp_facts(sid, rng, n, g4):
    pool = set()
    tries = 0
    while len(pool) < n and tries < 50000:
        tries += 1
        if not g4:
            d = rng.choice([2, 3, 4, 6, 8])
            if rng.random() < 0.5:   # same denominator
                a, c = rng.sample(range(1, d + 1), 2)
                x, y = (a, d), (c, d)
            else:                    # same numerator
                b, e = rng.sample([2, 3, 4, 6, 8], 2)
                a = rng.randint(1, min(b, e) - 1) if min(b, e) > 2 else 1
                x, y = (a, b), (a, e)
        else:
            b, e = rng.sample([2, 3, 4, 5, 6, 8, 10, 12], 2)
            if len(pool) % 8 == 0:   # some equal pairs
                k = rng.choice([2, 3, 4])
                if b * k > 12:
                    continue
                a = rng.randint(1, b - 1); x, y = (a, b), (a * k, b * k)
                if rng.random() < 0.5: x, y = y, x
            else:
                x, y = (rng.randint(1, b - 1), b), (rng.randint(1, e - 1), e)
        if x == y:
            continue
        pool.add((x, y))
    return [{'s': sid, 't': '%s □ %s' % (fs(*x), fs(*y)), 'a': sym(Fr(*x), Fr(*y))} for x, y in sorted(pool, key=lambda p: rng.random())]


def addsub_facts(sid, rng, n):
    pool = set()
    while len(pool) < n:
        d = rng.choice([3, 4, 5, 6, 8, 10, 12])
        a, b = rng.randint(1, d - 1), rng.randint(1, d - 1)
        if len(pool) % 2 == 0:
            if a + b >= d: continue
            pool.add(('+', a, b, d))
        else:
            if a <= b: continue
            pool.add(('−', a, b, d))
    out = []
    for o, a, b, d in sorted(sorted(pool), key=lambda p: rng.random()):   # sorted first: the same order on every run (print codes)
        r = a + b if o == '+' else a - b
        out.append({'s': sid, 't': '%s %s %s = □/%d' % (fs(a, d), o, fs(b, d), d), 'a': str(r)})   # 1/4 + 1/4 is 2/4 or 1/2: the bottom number is given
    return out


def tenths_facts(sid, rng):
    f = []
    for a in range(1, 10):
        f.append({'s': sid, 't': '0.%d = □/10' % a, 'a': str(a)})
        f.append({'s': sid, 't': 'Decimal: %d/10 = □' % a, 'a': '0.%d' % a})
    for a in rng.sample(range(1, 10), 6):
        f.append({'s': sid, 't': '%d/10 = □/100' % a, 'a': str(a * 10)})
    hs = rng.sample([h for h in range(1, 100) if h % 10], 20)
    for i, h in enumerate(hs):
        if i % 2:
            f.append({'s': sid, 't': '%s = □/100' % dec(Fr(h, 100)), 'a': str(h)})
        else:
            f.append({'s': sid, 't': 'Decimal: %d/100 = □' % h, 'a': dec(Fr(h, 100))})
    rng.shuffle(f)
    return f


def bonds_facts(sid, rng, kinds, n):
    pool = []
    for k in kinds:
        if k == 't1': pool += [(D(a) / 10, 1) for a in range(1, 10)]
        if k == 'h1': pool += [(D(a) / 100, 1) for a in range(5, 100, 5) if a % 10]
        if k == 'hh1': pool += [(D(a) / 100, 1) for a in rng.sample([x for x in range(11, 99) if x % 5], 22)]
        if k == 't10': pool += [(D(a) / 10, 10) for a in rng.sample([x for x in range(11, 99) if x % 10], 22)]
    out = []
    for i, (x, tot) in enumerate(pool):
        t = '%s + □ = %d' % (dec(x), tot) if i % 3 else '□ + %s = %d' % (dec(x), tot)
        out.append({'s': sid, 't': t, 'a': dec(tot - x)})
    out = take(rng, [repr(o) for o in out], n)
    return [eval(o) for o in out]


def pct_facts(sid, rng):
    f = []
    for a, b in [(1, 2), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5), (4, 5), (1, 10), (3, 10), (7, 10), (9, 10), (1, 20), (3, 20), (1, 25), (1, 50), (9, 20)]:
        f.append({'s': sid, 't': '%s = □%%' % fs(a, b), 'a': str(Fr(a, b) * 100)})
    for x in ['0.1', '0.2', '0.3', '0.4', '0.5', '0.6', '0.7', '0.8', '0.9', '0.25', '0.75', '0.05', '0.35', '0.45', '0.12', '0.99', '0.01', '0.08']:
        f.append({'s': sid, 't': '%s = □%%' % x, 'a': dec(D(x) * 100)})
    for p in rng.sample(range(1, 100), 12):
        f.append({'s': sid, 't': '%d%% = □/100' % p, 'a': str(p)})
    rng.shuffle(f)
    return f


def pctof_facts(sid, rng):
    pool = set()
    for p, nums in [(50, range(10, 202, 2)), (10, range(10, 1010, 10)), (25, range(4, 104, 4)), (20, range(5, 205, 5)), (100, range(2, 100)), (75, range(4, 104, 4))]:
        want = {50: 12, 10: 12, 25: 10, 20: 6, 100: 3, 75: 5}[p]
        for x in rng.sample(list(nums), want):
            pool.add((p, x))
    out = []
    for p, x in sorted(pool, key=lambda q: rng.random()):
        out.append({'s': sid, 't': '%d%% of %d = □' % (p, x), 'a': dec(Fr(p * x, 100))})
    return out


def extra(g):
    rng = random.Random('nf-fdp-' + g)
    S = []
    if g == 'G3':
        S.append(skill('G3-x-fname', 'Name the shaded fraction (3/4)', name_facts('G3-x-fname')))
        wholes = ['%d/%d = □|1' % (d, d) for d in (2, 3, 4, 6, 8)] + ['6/2 = □|3', '8/4 = □|2', '6/3 = □|2', '8/2 = □|4', '4/2 = □|2', '3 = □/1|3', '5 = □/1|5']
        S.append(skill('G3-x-fequiv', 'Equivalent fractions (1/2 = 2/4)', equiv_facts('G3-x-fequiv', rng, [2, 3, 4, 6, 8], 8, 44, wholes)))
        S.append(skill('G3-x-fcmp', 'Compare fractions: same top or bottom number (3/8 < 5/8)', cmp_facts('G3-x-fcmp', rng, 44, False)))
    if g == 'G4':
        S.append(skill('G4-x-fequiv', 'Equivalent fractions (3/4 = 9/12)', equiv_facts('G4-x-fequiv', rng, [2, 3, 4, 5, 6, 8, 10, 12, 100], 100, 50, [])))
        S.append(skill('G4-x-fcmp', 'Compare fractions (2/3 > 1/2)', cmp_facts('G4-x-fcmp', rng, 48, True)))
        S.append(skill('G4-x-faddsub', 'Add and subtract fractions, same denominator (3/8 + 2/8)', addsub_facts('G4-x-faddsub', rng, 48)))
        S.append(skill('G4-x-tenths', 'Tenths and hundredths (0.3 = 3/10)', tenths_facts('G4-x-tenths', rng)))
        S.append(skill('G4-x-dbond', 'Decimal bonds to 1 (0.4 + 0.6 = 1)', bonds_facts('G4-x-dbond', rng, ['t1', 'h1', 'hh1'], 44)))
    if g == 'G5':
        S.append(skill('G5-x-dbond', 'Decimal bonds to 1 and 10 (6.3 + 3.7 = 10)', bonds_facts('G5-x-dbond', rng, ['t1', 'hh1', 't10'], 48)))
        S.append(skill('G5-x-fdp', 'Fraction, decimal, percent (1/4 = 25%) (enrichment)', pct_facts('G5-x-fdp', rng)))
        S.append(skill('G5-x-pctof', 'Percent of an amount (50% of 80) (enrichment)', pctof_facts('G5-x-pctof', rng)))
    return S
