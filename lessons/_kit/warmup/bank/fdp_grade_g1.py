"""Fractions bank, Grade 1 lessons (warmups-all, phase 2). The contract is in bank/__init__.py.

All 16 G1 fdp lessons are made here (WRM Year 2 Spring Block 3 Fractions and the quarter past / quarter to lesson,
CCSS 1.G.A.3 with 2.G.A.3 and 3.NF readiness). The skills follow the lessons' own questions (defs/g1_*.py):
  pwhole       parts and whole: a bar model (find the whole or the missing part); circle the whole in a + b = c
  eqparts      equal and unequal parts: circle the shape with equal parts; equal or unequal; count the equal parts
  rechalf / recthird / recquarter   circle the shape with 1/d shaded (equal parts); how much is shaded
  recthreeq    circle the shape with 3/4 shaded; how much is shaded (quarters)
  findhalf / findthird / findquarter / findthreeq   a fraction of an amount (objects in groups, a bar model, a number)
  findwhole    1/d of the whole is v: find the whole (a bar in d parts)
  unitfr / nonunitfr   what fraction is shaded; circle the unit (non-unit) fraction
  halfquarters 1/2 and 2/4: circle the bar with 1/2 shaded (in quarters); 1/2 = ? quarters; find 2/4 of an amount
  countwhole   count in fractions up to a whole: a number line or fraction cards, the fraction in the box
  quarterpast  quarter past and quarter to on the shared clock (lessons/_kit/clock.py, key on Support only)
Support: halves, thirds and quarters, smaller amounts, the groups drawn and ringed, 2 choices.

Pictures: fdp_draw.py (bars, pies, groups, number lines, fraction cards) and our own bar models below; every part,
object, group, label and box is tagged (data-p, data-obj, data-grp, data-v, data-q, data-fr), and the clock's hands are
read back from their angles, so solve() works each answer out from the picture, not from the generator.
"""
import math
import re
from fractions import Fraction

from .. import items as I
from . import fdp as base
from . import fdp_draw as D

SKILLS = {
    'pwhole': 'parts and whole: a bar model (the whole or the missing part); circle the whole',
    'eqparts': 'equal and unequal parts: circle the shape with equal parts; equal or unequal; how many equal parts',
    'rechalf': 'recognize a half: circle the shape with 1/2 shaded; how much is shaded',
    'recthird': 'recognize a third: circle the shape with 1/3 shaded; how much is shaded',
    'recquarter': 'recognize a quarter: circle the shape with 1/4 shaded; how much is shaded',
    'recthreeq': 'recognize three quarters: circle the shape with 3/4 shaded; how much is shaded',
    'findhalf': 'half of an amount (groups, a bar model or a number)',
    'findthird': 'a third of an amount',
    'findquarter': 'a quarter of an amount',
    'findthreeq': 'three quarters of an amount',
    'findwhole': '1/d of the whole is v: find the whole',
    'unitfr': 'name the unit fraction shaded; circle the unit fraction',
    'nonunitfr': 'name the non-unit fraction shaded; circle the non-unit fraction',
    'halfquarters': '1/2 and 2/4: the bar with 1/2 shaded in quarters; 1/2 = ? quarters; 2/4 of an amount',
    'countwhole': 'count in fractions up to a whole: the missing fraction on a number line or fraction cards',
    'quarterpast': 'quarter past and quarter to: what time is it?',
}
RULES = [('equivalence of a half', 'halfquarters'), ('half and two quarters', 'halfquarters'), ('count in fractions', 'countwhole'),
         ('quarter past', 'quarterpast'), ('equal and unequal', 'eqparts'), ('parts and whole', 'pwhole'),
         ('find the whole', 'findwhole'), ('find three', 'findthreeq'), ('find a half', 'findhalf'), ('find a third', 'findthird'),
         ('find a quarter', 'findquarter'), ('three quarters', 'recthreeq'), ('a half', 'rechalf'), ('a third', 'recthird'),
         ('a quarter', 'recquarter'), ('non-unit', 'nonunitfr'), ('unit fraction', 'unitfr')]

ORD, FR, DG, mk, words = base.ORD, base.FR, base.DG, base.mk, base.words
S, _shuffle, _unequal, _parts, _equal = base.S, base._shuffle, base._unequal, base._parts, base._equal
REC_D = {'rechalf': 2, 'recthird': 3, 'recquarter': 4}
FIND = {'findhalf': (2, 1, 'half'), 'findthird': (3, 1, 'a third'), 'findquarter': (4, 1, 'a quarter'), 'findthreeq': (4, 3, 'three quarters')}
OF = {'half': (2, 1), 'a third': (3, 1), 'a quarter': (4, 1), 'three quarters': (4, 3), '2/4': (4, 2)}
NAMES = base.NAMES
ELL, T2 = base.ELL_SHADE, base.T2_STRIP


def skill_of(title, grade):
    t = title.lower()
    for k, v in RULES:
        if k in t: return v
    raise NotImplementedError(f'fdp G1: no skill for "{title}"')


def make(skill, grade, level, rng, title=''):
    sup = level == 'Support'
    if skill in REC_D: return rec_unit(skill, grade, level, sup, rng, REC_D[skill])
    if skill in FIND: return find_amount(skill, grade, level, sup, rng, *FIND[skill])
    return GEN[skill](skill, grade, level, sup, rng)


def big(t): return I.big(t)


def circle_words(opts, right):
    tot = sum(len(o) for o in opts)
    return {'type': 'circle', 'options': [I.big(o, 30 if tot > 14 else 40) for o in opts], 'right': right, 'stack': tot > 14}


# ---------------------------------------------------------------- our own drawings (tagged for solve)
def pw_bar(whole, a, b, ask, dots=False, W=460, fs=34):
    """A part-whole bar model: the whole on top, the 2 parts under it (widths to scale). ask: 'whole', 'a' or 'b' gets
    a '?' box. dots: each part also shows its counters (Support)."""
    x0, w = 20, W - 40
    h1, h2 = 64, 96 if dots else 64
    y1, y2 = 10, 10 + 64 + 10
    b_ = f'<rect x="{x0}" y="{y1}" width="{w}" height="{h1}" fill="#d6ecd0" stroke="{D.INK}" stroke-width="3.5" data-role="whole"/>'
    b_ += (D.qbox(x0 + w / 2, y1 + 9, 48, 46) if ask == 'whole' else
           f'<g data-v="{whole}" data-role="whole">' + D.T(x0 + w / 2, y1 + h1 / 2 + fs * .36, whole, fs) + '</g>')
    wa = w * a / (a + b)
    for key, v, x, pw in (('a', a, x0, wa), ('b', b, x0 + wa, w - wa)):
        b_ += f'<rect x="{x:.1f}" y="{y2}" width="{pw:.1f}" height="{h2}" fill="#fdeebd" stroke="{D.INK}" stroke-width="3.5" data-role="part"/>'
        ty = y2 + (30 if dots else h2 / 2 - 23)
        if ask == key: b_ += D.qbox(x + pw / 2, ty - 4 if dots else y2 + 9, 48, 46)
        else: b_ += f'<g data-v="{v}" data-role="part">' + D.T(x + pw / 2, ty + 28 if not dots else ty + 4, v, fs) + '</g>'
        if dots:
            r, sp = 9, 21
            per = max(1, min(5, v, int((pw - 8) // sp)))
            for i in range(v):
                rr, cc = divmod(i, per)
                n_in = min(per, v - rr * per)
                cx = x + pw / 2 - (n_in - 1) * sp / 2 + cc * sp
                b_ += f'<circle cx="{cx:.1f}" cy="{y2 + 59 + rr * 21}" r="{r}" fill="#d62828" stroke="{D.INK}" stroke-width="1.5" data-dot="1"/>'
    return D.svg._svg(W, y2 + h2 + 10, b_)


def whole_bar(d, v, all_lab, W=460, fs=34):
    """A bar in d equal parts under a brace with a '?' box (the whole). The first part (all_lab: every part) shows v."""
    x0, w, y0, h = 20, W - 40, 92, 78
    b_ = D.qbox(x0 + w / 2, 6, 52, 50)
    b_ += (f'<path d="M{x0},{78} L{x0},{68} L{x0 + w / 2 - 40},{68} M{x0 + w / 2 + 40},{68} L{x0 + w},{68} L{x0 + w},{78}" '
           f'fill="none" stroke="{D.INK}" stroke-width="3"/>')
    b_ += D.bar_body(x0, y0, w, h, d, shaded=range(d if all_lab else 1))
    pw = w / d
    for i in range(d if all_lab else 1):
        b_ += f'<g data-v="{v}">' + D.T(x0 + pw * (i + .5), y0 + h / 2 + fs * .36, v, fs) + '</g>'
    return D.svg._svg(W, y0 + h + 12, b_)


# ---------------------------------------------------------------- parts and whole
def g_pwhole(skill, g, level, sup, rng):
    if not sup and rng.random() < .3:
        a = rng.randint(3, 9); b = rng.randint(3, 9)
        while b == a: b = rng.randint(3, 9)
        c = a + b
        opts = [str(a), str(b), str(c)]; rng.shuffle(opts)
        return mk(skill, g, level, f'{a} + {b} = {c}. Circle the whole.', {'type': 'circle', 'options': [big(o) for o in opts], 'right': opts.index(str(c))},
                  focus=False, read=f'{a} plus {b} equals {c}. Circle the whole.',
                  mistakes=f'{a} or {b}: picked a part. The whole is all of it.', say='The parts join to make the whole.',
                  stuck=f'Build {a} and {b} with cubes and join them: {c} is the whole. Reteach: parts and whole.',
                  ell='Point: "part", "part", "whole". Students sweep their hands together for "whole".', tier2='Use a part-whole model: put cubes in each part, then join them.',
                  calc=dict(mode='circle'),
                  steps=[S('The parts are the numbers we add.', f'{a} and {b}'), S('The whole is what they make.', c), S(f'Circle {c}.', c)])
    whole = rng.randint(4, 10) if sup else rng.randint(10, 20)
    a = rng.randint(2 if sup else 3, whole - (2 if sup else 3)); b = whole - a
    ask = 'whole' if sup or rng.random() < .45 else rng.choice(['a', 'b'])
    pic = pw_bar(whole, a, b, ask, dots=sup)
    if ask == 'whole':
        return mk(skill, g, level, 'Find the whole.', DG(whole), pic,
                  mistakes=f'{a} or {b}: wrote a part. {abs(a - b)}: subtracted.', say='The whole is both parts together. Add the parts.',
                  stuck=f'Count all the counters, or count on from {max(a, b)}. Reteach: parts and whole.',
                  ell='Point: "part", "part", "whole". Students count all.', tier2='Put cubes in each part. Push them together and count.',
                  calc=dict(mode='bar'),
                  steps=[S('The parts are under the whole.', f'{a} and {b}'), S('Add the parts.', f'{a} + {b} = {whole}'), S(f'The whole is {whole}.', whole)])
    known = b if ask == 'a' else a; miss = a if ask == 'a' else b
    return mk(skill, g, level, 'Find the missing part.', DG(miss), pic,
              mistakes=f'{whole + known}: added the whole and the part. {known}: copied the other part.',
              say=f'The whole is {whole}. One part is {known}. What is the other part?',
              stuck=f'Count on from {known} to {whole}, or take {known} away from {whole}. Reteach: parts and whole.',
              ell='Point: "whole", "part", "missing part". Students count on with fingers.', tier2=f'Take {whole} cubes. Make {known}. How many are left?',
              calc=dict(mode='bar'),
              steps=[S('The whole is on top.', whole), S('One part is shown.', known), S('Whole take away the part.', f'{whole} − {known} = {miss}'),
                     S(f'The missing part is {miss}.', miss)])


# ---------------------------------------------------------------- equal and unequal parts
def _bars(specs, w=300, h=96):
    """choice bars of ONE size: specs = [(d, shaded, cuts or None)]."""
    return [D.bar_option(d, k, cuts=c, w=w, h=h) for d, k, c in specs]


def g_eqparts(skill, g, level, sup, rng):
    v = rng.random()
    if v < .45:
        d = rng.choice([2, 3, 4] if sup else [3, 4, 5, 6])
        specs = [(d, 0, None), (d, 0, _unequal(d, rng))]
        if not sup:
            d2 = rng.choice([x for x in (2, 3, 4, 5) if x != d])
            specs.append((d2, 0, _unequal(d2, rng)))
        opts, right = _shuffle(_bars(specs), rng)
        return mk(skill, g, level, 'Circle the shape with equal parts.', {'type': 'circle', 'options': opts, 'right': right, 'stack': True},
                  focus=False, mistakes='Picked parts that are not the same size: count is not enough, the parts must match.',
                  say='Equal parts are all the same size.', stuck='Cut paper strips the same way and lay the parts on top of each other. Reteach: equal parts.',
                  ell='Point: "equal" (same size), "not equal". Students point to the equal parts.', tier2='Fold a paper strip into equal parts. Match it to each shape.',
                  calc=dict(mode='equal'),
                  steps=[S('Look at the parts in each shape.'), S('Are they all the same size?'), S('Circle the shape with equal parts.', f'{d} equal parts')])
    if v < .75:
        d = rng.choice([2, 3, 4] if sup else [3, 4, 5])
        eq = rng.random() < .5
        pic = D.bar(d, 0, cuts=None if eq else _unequal(d, rng), w=360, h=110)
        opts = ['equal', 'unequal']
        return mk(skill, g, level, 'Are the parts equal or unequal?', circle_words(opts, 0 if eq else 1), pic,
                  mistakes='Counted the parts but did not check their size.', say='Equal parts are the same size. Look at each part.',
                  stuck='Cover one part with your finger. Is every part the same? Reteach: equal parts.',
                  ell='Say "equal" (hands the same) and "unequal" (hands different). Students say the word.', tier2='Cut a paper copy and lay the parts on top of each other.',
                  calc=dict(mode='eqword'),
                  steps=[S('Look at each part.'), S('Are they the same size?', 'yes' if eq else 'no'), S(f'Circle {opts[0 if eq else 1]}.', opts[0 if eq else 1])])
    d = rng.choice([2, 3, 4] if sup else [3, 4, 5, 6, 8])
    kind = rng.choice(['bar', 'pie'] + (['grid'] if d in (4, 6, 8) and not sup else []))
    return mk(skill, g, level, 'How many equal parts?', DG(d), base._shape_pic(kind, d, 0),
              mistakes=f'{d - 1}: counted the lines, not the parts. {d + 1}: counted a part twice.', say='Touch each part and count.',
              stuck='Put a counter on each part, then count the counters. Reteach: equal parts.',
              ell='Point and count: "1 part, 2 parts ...". Students count aloud.', tier2='Color each part as you count it.',
              calc=dict(mode='count'),
              steps=[S('Touch each part.'), S('Count the parts.', f'1 … {d}'), S(f'There are {d} equal parts.', d)])


# ---------------------------------------------------------------- recognize a half, a third, a quarter, three quarters
def _how_much(skill, g, level, sup, rng, d, k, choices):
    kind = rng.choice(['bar', 'pie'] + (['grid'] if d == 4 else []))
    opts = [D.frac_html(n, dd) for n, dd in choices]
    right = choices.index((k, d))
    return mk(skill, g, level, 'How much is shaded?', {'type': 'circle', 'options': opts, 'right': right}, base._shape_pic(kind, d, k),
              read='How much is shaded? ' + ', '.join(base.fw(n, dd) for n, dd in choices) + '?',
              mistakes=f'The wrong one: counted the lines, or the parts not shaded.', say='How many equal parts? How many are shaded?',
              stuck=f'Count all the equal parts: {ORD[d][1]}. Count the shaded parts. Reteach: recognize {base.fw(k, d)}.',
              ell=ELL, tier2=T2, calc=dict(mode='howmuch'),
              steps=[S('Count the equal parts.', d), S('Count the shaded parts.', k), S(f'{base.fw(k, d).capitalize()} is shaded.', f'{k}/{d}')])


def rec_unit(skill, g, level, sup, rng, d):
    if rng.random() < .55:
        other = {2: 4, 3: 4, 4: 3}[d] if not sup else {2: 3, 3: 2, 4: 2}[d]
        specs = [(d, 1, None), (d, 1, _unequal(d, rng))] + ([] if sup else [(other, 1, None)])
        opts, right = _shuffle(_bars(specs), rng)
        return mk(skill, g, level, f'Circle the shape with 1/{d} shaded.', {'type': 'circle', 'options': opts, 'right': right, 'stack': True},
                  focus=False, mistakes=f'The shape with {d} parts that are not equal: {ORD[d][1]} must be equal.' + ('' if sup else f' The shape with {other} parts: 1/{other}.'),
                  say=f'1/{d}: {d} EQUAL parts, 1 shaded.', stuck=f'Fold a paper strip into {d} equal parts and lay it on each shape. Reteach: recognize {base.fw(1, d)}.',
                  ell=f'Point: "equal", "not equal". Students point and say "1 {ORD[d][0]}".', tier2=T2,
                  calc=dict(mode='pick', k=1),
                  steps=[S(f'1/{d} needs {d} equal parts, 1 shaded.', d), S('Check the parts: same size? How many?'), S('Circle that shape.', f'1/{d}')])
    pool = [(1, 2), (1, 3), (1, 4)]
    choices = pool if not sup else [(1, d), (1, {2: 4, 3: 2, 4: 2}[d])]
    choices = sorted(choices, key=lambda c: c[1])
    return _how_much(skill, g, level, sup, rng, d, 1, choices)


def g_recthreeq(skill, g, level, sup, rng):
    if rng.random() < .55:
        specs = [(4, 3, None), (4, 2, None)] + ([] if sup else [(4, 3, _unequal(4, rng))])
        opts, right = _shuffle(_bars(specs), rng)
        return mk(skill, g, level, 'Circle the shape with 3/4 shaded.', {'type': 'circle', 'options': opts, 'right': right, 'stack': True},
                  focus=False, mistakes='2 quarters shaded: counted wrong.' + ('' if sup else ' The parts that are not equal: quarters must be equal.'),
                  say='3/4: 4 equal parts, 3 shaded.', stuck='Count the parts: 4 equal parts? Count the shaded parts: 3? Reteach: recognize three quarters.',
                  ell='Hold up 3 fingers, then 4: "3 quarters". Students point.', tier2=T2, calc=dict(mode='pick', k=3),
                  steps=[S('3/4 needs 4 equal parts.', 4), S('3 of them are shaded.', 3), S('Circle that shape.', '3/4')])
    k = 3 if rng.random() < .6 else rng.choice([1, 2, 4])
    pool = [(1, 4), (2, 4), (3, 4), (4, 4)]
    if sup: choices = [(k, 4), (3, 4) if k != 3 else (2, 4)]
    else: choices = [(k, 4)] + rng.sample([c for c in pool if c != (k, 4)], 2)
    return _how_much(skill, g, level, sup, rng, 4, k, sorted(choices))


# ---------------------------------------------------------------- find a fraction of an amount
def find_amount(skill, g, level, sup, rng, d, k, word):
    per = rng.randint(1 if d == 2 else 1, 5 if d == 2 else 3) if sup else rng.randint(3, 10 if d == 2 else 6 if d == 3 else 5)
    if sup and per == 1 and k == 1: per = 2
    n = d * per
    kind = rng.choice(list(D.KINDS))
    things = D.KINDS[kind][0]
    v = rng.random()
    if sup: pic = D.groups(n, d, kind)
    elif v < .35: pic = D.amount_bar(n, d, k)
    elif v < .7: pic = D.groups(n, 1, kind, ring=False) if n <= 16 else ''
    else: pic = ''
    ans = k * per
    steps = [S(f'Share {n} into {d} equal groups.', f'{n} ÷ {d} = {per}')]
    if k > 1: steps.append(S(f'Take {k} groups.', ' + '.join([str(per)] * k) + f' = {ans}'))
    steps.append(S(f'{word.capitalize()} of {n} is {ans}.', ans))
    return mk(skill, g, level, f'Find {word} of {n}.', DG(ans), pic, focus=bool(pic),
              mistakes=(f'{n - ans}: found the part that is left. ' if k == 1 and d > 2 else '') + f'{d}: wrote the number of groups.'
              + (f' {per}: found 1 quarter, not 3.' if k == 3 else ''),
              say=f'Share {n} into {d} equal groups.' + (f' Then take {k} groups.' if k > 1 else ' How many in 1 group?'),
              stuck=f'Deal {n} counters into {d} groups, one at a time. Reteach: find {word}.',
              ell=f'Act it out: "share", "equal", "{word}". Students deal counters and count.', tier2=f'Use {n} real {things if pic else "counters"} and {d} plates.',
              calc=dict(n=n, d=d, k=k), steps=steps)


def g_findwhole(skill, g, level, sup, rng):
    d = rng.choice([2, 3] if sup else [2, 3, 4]); v = rng.randint(2, 5 if sup else 6)
    pic = whole_bar(d, v, sup)
    return mk(skill, g, level, f'1/{d} of the whole is {v}. Find the whole.', DG(d * v), pic,
              mistakes=f'{v}: wrote the part. {d + v}: added.', say=f'The whole has {d} equal parts. Each part is {v}.',
              stuck=f'Write {v} in every part, then add them (or count in {v}s). Reteach: find the whole.',
              ell='Point: "part", "whole". Students write the number in each part.', tier2=f'Make {d} towers of {v} cubes. Join them and count.',
              calc=dict(d=d, v=v),
              steps=[S(f'The whole has {d} equal parts.', d), S(f'Each part is {v}.', ' + '.join([str(v)] * d)), S(f'The whole is {d * v}.', d * v)])


# ---------------------------------------------------------------- unit and non-unit fractions
def _shade_q(skill, g, level, rng, d, k):
    kind = rng.choice(['bar', 'pie'] + (['grid'] if d in (4, 6) else []))
    return mk(skill, g, level, 'What fraction is shaded?', FR(k, d), base._shape_pic(kind, d, k),
              mistakes=f'{k}/{d + 1}: counted the lines, not the parts. {d - k}/{d}: counted the parts not shaded. {d}/{k}: upside down.',
              say='Bottom: all the equal parts. Top: the shaded parts.', stuck='Touch and count all the parts, then the shaded parts. Reteach: name a fraction.',
              ell=ELL, tier2=T2, calc=dict(mode='shade'),
              steps=[S('Count all the equal parts: the bottom number.', d), S('Count the shaded parts: the top number.', k), S(f'{k}/{d} is shaded.', f'{k}/{d}')])


def g_unitfr(skill, g, level, sup, rng):
    if rng.random() < .6:
        d = rng.choice([2, 3, 4] if sup else [3, 4, 5, 6])
        return _shade_q(skill, g, level, rng, d, 1)
    fr = [(1, rng.choice([2, 3, 4, 5, 6]))] + rng.sample([(2, 3), (2, 4), (3, 4), (2, 5), (3, 5), (4, 5), (5, 6)], 1 if sup else 2)
    rng.shuffle(fr)
    right = [n for n, _ in fr].index(1)
    return mk(skill, g, level, 'Circle the unit fraction.', {'type': 'circle', 'options': [D.frac_html(n, dd) for n, dd in fr], 'right': right},
              focus=False, read='Circle the unit fraction: ' + ', '.join(base.fw(n, dd) for n, dd in fr) + '.',
              mistakes='Looked at the bottom number. A unit fraction has 1 on top.', say='A unit fraction has 1 on top: 1 part.',
              stuck='Point to each top number. Which one is 1? Reteach: unit fractions.', ell='Point to the top number: "1". Students point.',
              tier2='Shade each fraction on a strip: 1 part shaded is a unit fraction.', calc=dict(mode='unitpick', want=1),
              steps=[S('Look at the top numbers.', ', '.join(str(n) for n, _ in fr)), S('A unit fraction has 1 on top.', 1), S('Circle it.', f'1/{fr[right][1]}')])


def g_nonunitfr(skill, g, level, sup, rng):
    if rng.random() < .6:
        d = rng.choice([3, 4] if sup else [3, 4, 5, 6])
        return _shade_q(skill, g, level, rng, d, rng.randint(2, d - 1))
    d = rng.choice([3, 4, 5]); k = rng.randint(2, d - 1)
    others = rng.sample([x for x in (2, 3, 4, 5, 6) if x != d], 2)
    fr = [(k, d), (1, others[0])] + ([] if sup else [(1, others[1])])
    rng.shuffle(fr)
    right = fr.index((k, d))
    return mk(skill, g, level, 'Circle the non-unit fraction.', {'type': 'circle', 'options': [D.frac_html(n, dd) for n, dd in fr], 'right': right},
              focus=False, read='Circle the non-unit fraction: ' + ', '.join(base.fw(n, dd) for n, dd in fr) + '.',
              mistakes='Picked a fraction with 1 on top: that is a unit fraction.', say='A non-unit fraction has more than 1 on top.',
              stuck='Point to each top number. Which one is not 1? Reteach: non-unit fractions.', ell='Point to the top numbers. Students say "1" or "not 1".',
              tier2='Shade each fraction on a strip: more than 1 part shaded is a non-unit fraction.', calc=dict(mode='unitpick', want='many'),
              steps=[S('Look at the top numbers.', ', '.join(str(n) for n, _ in fr)), S('Non-unit: more than 1 on top.', k), S('Circle it.', f'{k}/{d}')])


# ---------------------------------------------------------------- a half and two quarters
def g_halfquarters(skill, g, level, sup, rng):
    v = rng.random()
    if v < .4:
        specs = [(4, 2, None), (4, 1, None)] + ([] if sup else [(4, 3, None)])
        opts, right = _shuffle(_bars(specs), rng)
        return mk(skill, g, level, 'Circle the bar with 1/2 shaded.', {'type': 'circle', 'options': opts, 'right': right, 'stack': True},
                  focus=False, mistakes='1 quarter or 3 quarters: half of 4 parts is 2 parts.', say='The bars are in quarters. Half is 2 of the 4 quarters.',
                  stuck='Fold a paper strip in half, then in half again: 2 quarters cover 1 half. Reteach: a half and two quarters.',
                  ell='Show half a strip, then 2 quarters on top: "the same". Students point.', tier2='Lay a half strip on each bar. Which one matches?',
                  calc=dict(mode='half'),
                  steps=[S('Each bar has 4 equal parts: quarters.', 4), S('Half of 4 parts is 2 parts.', '2/4'), S('Circle the bar with 2 quarters shaded.', '2/4 = 1/2')])
    if v < .7 and not sup or v < .5:
        pic = D.two_bars(2, 1, 4, 2 if sup else 0, lab1=(1, 2), lab2='?')
        return mk(skill, g, level, '1/2 is the same as ? quarters.', DG(2), pic, read='1 half is the same as how many quarters?',
                  mistakes='1: thought 1 half is 1 quarter. 4: counted all the quarters.', say='Look down from the half. How many quarters fit under it?',
                  stuck='Fold a paper strip in half, then in half again. Count the quarters in 1 half. Reteach: a half and two quarters.',
                  ell='Trace the half with a finger, then the quarters under it: "1 half", "2 quarters".', tier2='Lay 2 quarter strips on a half strip.',
                  calc=dict(mode='bars'),
                  steps=[S('The 2 bars are the same size.'), S('Look under the half.', 'quarters'), S('2 quarters fit under 1 half.', 2)])
    per = rng.randint(1, 3) if sup else rng.randint(2, 5)
    n = 4 * per
    kind = rng.choice(list(D.KINDS))
    pic = D.groups(n, 4, kind) if sup else ''
    return mk(skill, g, level, f'Find 2/4 of {n}.', DG(2 * per), pic, focus=bool(pic),
              mistakes=f'{per}: found 1 quarter only. {n // 2 + per}: took 3 groups.', say=f'Share {n} into 4 equal groups. Take 2 groups. It is the same as half of {n}.',
              stuck=f'Deal {n} counters onto 4 plates. Count 2 plates. Reteach: a half and two quarters.',
              ell='Act it out: "4 equal groups", "2 groups". Students count.', tier2=f'Use {n} counters and 4 plates.',
              calc=dict(n=n, d=4, k=2),
              steps=[S(f'Share {n} into 4 equal groups.', f'{n} ÷ 4 = {per}'), S('Take 2 groups.', f'{per} + {per} = {2 * per}'),
                     S(f'2/4 of {n} is {2 * per}. Half of {n} is {n // 2} too.', 2 * per)])


# ---------------------------------------------------------------- count in fractions up to a whole
def g_countwhole(skill, g, level, sup, rng):
    if not sup and rng.random() < .55:
        d = rng.choice([4, 5, 6]); s = rng.randint(1, d - 3)
        if rng.random() < .3: box, labels = s, {m: (m, d) for m in (s + 1, s + 2, s + 3)}     # the box before the labels
        else: box, labels = s + 3, {m: (m, d) for m in (s, s + 1, s + 2)}
        pic = D.nline(d, labels=labels, boxes=(box,), W=460, fs=28 if d > 5 else 32)
        return mk(skill, g, level, f'Count in {ORD[d][1]}. Fill in the box.', FR(box, d), pic,
                  read=f'Count in {ORD[d][1]}. What fraction goes in the box?',
                  mistakes=f'{box}/{d + 1}: changed the bottom number. {box + 1}/{d}: counted the 0 mark.',
                  say=f'Each jump is 1/{d}. The bottom number stays {d}. {d}/{d} is 1 whole.',
                  stuck=f'Point to each mark from 0 and say "1 {ORD[d][0]}, 2 {ORD[d][1]} …". Reteach: count in fractions.',
                  ell=f'Chorus: "1 {ORD[d][0]}, 2 {ORD[d][1]} …" while pointing to the marks.', tier2='Lay a paper strip folded the same way on the line.',
                  calc=dict(mode='line'),
                  steps=[S(f'The line is in {ORD[d][1]}.', d), S('Count the jumps from 0 to the box.', box), S(f'The box is {box}/{d}.', f'{box}/{d}')])
    d = rng.choice([3, 4] if sup else [3, 4, 5])
    cells = [(i, d) for i in range(1, d + 1)]
    miss = d - 1 if sup else rng.randint(1, d - 1)
    ans = cells[miss]
    cells[miss] = '?'
    return mk(skill, g, level, f'Count in {ORD[d][1]}. Fill in the box.', FR(*ans), D.track(cells),
              read=f'Count in {ORD[d][1]}. What fraction goes in the box?',
              mistakes=f'{ans[0]}/{d + 1}: changed the bottom number. {ans[0] + 1}/{d}: skipped one.',
              say=f'The top number goes up by 1. The bottom number stays {d}. {d}/{d} is 1 whole.',
              stuck=f'Count the parts of a strip cut into {ORD[d][1]}, adding 1 part at a time. Reteach: count in fractions up to a whole.',
              ell=f'Chorus: "1 {ORD[d][0]}, 2 {ORD[d][1]} …" pointing to each card.', tier2=f'Use a strip cut into {d}: add 1 part at a time.',
              calc=dict(mode='cards'),
              steps=[S(f'The bottom number stays {d}.', d), S('The top number goes up by 1.', ', '.join(str(i) for i in range(1, d + 1))),
                     S(f'The box is {ans[0]}/{d}.', f'{ans[0]}/{d}')])


# ---------------------------------------------------------------- quarter past and quarter to
def tname(h, m):
    if m == 15: return f'quarter past {h}'
    if m == 45: return f'quarter to {h % 12 + 1}'
    if m == 30: return f'half past {h}'
    return f"{h} o'clock"


def g_quarterpast(skill, g, level, sup, rng):
    h = rng.randint(1, 12)
    m = rng.choice([15, 45]) if sup or rng.random() < .8 else 30
    right = tname(h, m)
    nh = h % 12 + 1
    if m == 15: wrong = [f'quarter to {h}', f'quarter past {nh}']
    elif m == 45: wrong = [f'quarter past {h}', f'quarter to {h}']
    else: wrong = [f'quarter past {h}', f'half past {nh}']
    opts = [right] + wrong[:1 if sup else 2]
    rng.shuffle(opts)
    pic = I.clock(h, m, 1.0, key=sup)
    ans = {'type': 'circle', 'options': [I.big(o, 30) for o in opts], 'right': opts.index(right), 'stack': True} if sup else \
        {'type': 'choice', 'options': opts, 'right': opts.index(right)}
    it = mk(skill, g, level, 'What time is it?', ans, '',
            mistakes=(f'{wrong[0]}: mixed up past and to. ' if m != 30 else '') + 'Read the hour from the wrong number: the hour hand is between 2 numbers.',
            say='The minute hand on 3: quarter past. On 9: quarter to. On 6: half past. Then look at the short hand.',
            stuck='On a clock, move the minute hand a quarter turn from 12 (quarter past) and three quarters (quarter to). Reteach: quarter past and quarter to.',
            ell='Point to the 3: "quarter past". Point to the 9: "quarter to". Students point and say it.', tier2='Use a geared clock: move the minute hand and watch the hour hand.',
            calc=dict(mode='clock'),
            steps=[S('Look at the long red minute hand.', {15: 'on 3', 45: 'on 9', 30: 'on 6'}[m]),
                   S({15: 'On 3: quarter past.', 45: 'On 9: quarter to.', 30: 'On 6: half past.'}[m]),
                   S('The short blue hour hand: past ' + str(h) + ('.' if m != 45 else f', nearly {nh}.')), S(f'It is {right}.', right)])
    it['picture'], it['focus'], it['min_h_mm'] = pic, True, 45
    return it


GEN = {'pwhole': g_pwhole, 'eqparts': g_eqparts, 'recthreeq': g_recthreeq, 'findwhole': g_findwhole, 'unitfr': g_unitfr,
       'nonunitfr': g_nonunitfr, 'halfquarters': g_halfquarters, 'countwhole': g_countwhole, 'quarterpast': g_quarterpast}


# ---------------------------------------------------------------- solve: from the picture (parts, objects, labels, hands)
def _plain(o): return re.sub(r'<[^>]+>', '', str(o)).strip()


def _frac_of(o):
    """the shaded fraction of a bar (or pie) drawing, by width."""
    ps = _parts(o)
    return Fraction(round(sum(w for s, w in ps if s) / sum(w for _, w in ps) * 120), 120)


def _hands(pic):
    ang = {}
    for x2, y2, col in re.findall(r'<line x1="100" y1="100" x2="([\d.]+)" y2="([\d.]+)" stroke="(#[0-9A-Fa-f]+)"', pic):
        ang[col.upper()] = math.degrees(math.atan2(float(x2) - 100, 100 - float(y2))) % 360
    from clock import HOUR_COL, MIN_COL
    m = round(ang[MIN_COL.upper()] / 6) % 60
    h = int(round((ang[HOUR_COL.upper()] - m * .5) / 30)) % 12 or 12
    return h, m


def solve(it):
    sk, c, a, pic = it['skill'], it['calc'], it['answer'], it.get('picture') or ''
    opts = a.get('options', [])
    mode = c.get('mode')
    if sk == 'pwhole':
        if mode == 'circle':
            x, y, z = map(int, re.fullmatch(r'(\d+) \+ (\d+) = (\d+)\. Circle the whole\.', it['prompt']).groups())
            assert x + y == z
            return [_plain(o) for o in opts].index(str(max(x, y, z)))
        vals = {r: int(v) for v, r in re.findall(r'data-v="(\d+)" data-role="(\w+)"', pic)}
        parts = [int(v) for v in re.findall(r'data-v="(\d+)" data-role="part"', pic)]
        if 'data-dot' in pic: assert pic.count('data-dot="1"') == sum(parts)
        if 'whole' not in vals: return str(sum(parts))
        assert len(parts) == 1
        return str(vals['whole'] - parts[0])
    if sk == 'eqparts':
        if mode == 'equal':
            ok = [i for i, o in enumerate(opts) if _equal(_parts(o))]
            assert len(ok) == 1; return ok[0]
        if mode == 'eqword':
            return [_plain(o) for o in opts].index('equal' if _equal(_parts(pic)) else 'unequal')
        ps = _parts(pic); assert _equal(ps); return str(len(ps))
    if sk in REC_D or sk == 'recthreeq':
        if mode == 'pick':
            want = Fraction(3, 4) if sk == 'recthreeq' else Fraction(1, REC_D[sk])
            ok = [i for i, o in enumerate(opts) if _equal(_parts(o)) and Fraction(sum(s for s, _ in _parts(o)), len(_parts(o))) == want]
            assert len(ok) == 1; return ok[0]
        ps = _parts(pic); assert _equal(ps)
        k, d = sum(s for s, _ in ps), len(ps)
        return [re.search(r'data-fr="([^"]+)"', o).group(1) for o in opts].index(f'{k}/{d}')
    if sk in FIND or (sk == 'halfquarters' and 'n' in c):
        m = re.fullmatch(r'Find (half|a third|a quarter|three quarters|2/4) of (\d+)\.', it['prompt'])
        d, k = OF[m.group(1)]; n = int(m.group(2))
        if 'data-grp' in pic:
            assert len(re.findall(r'data-grp=', pic)) == d and len(re.findall(r'data-obj=', pic)) == n
        elif 'data-total' in pic:
            assert int(re.search(r'data-total="(\d+)"', pic).group(1)) == n and len(_parts(pic)) == d
        elif pic: assert len(re.findall(r'data-obj=', pic)) == n
        assert n % d == 0
        return str(n // d * k)
    if sk == 'findwhole':
        vs = {int(x) for x in re.findall(r'data-v="(\d+)"', pic)}
        assert len(vs) == 1
        d = int(re.match(r'1/(\d+) of', it['prompt']).group(1))
        assert len(_parts(pic)) == d and _equal(_parts(pic))
        return str(vs.pop() * len(_parts(pic)))
    if sk in ('unitfr', 'nonunitfr'):
        if mode == 'shade':
            ps = _parts(pic); assert _equal(ps)
            return f'{sum(s for s, _ in ps)}/{len(ps)}'
        nums = [int(re.search(r'data-fr="(\d+)/', o).group(1)) for o in opts]
        ok = [i for i, x in enumerate(nums) if (x == 1) == (c['want'] == 1)]
        assert len(ok) == 1; return ok[0]
    if sk == 'halfquarters':
        if mode == 'half':
            ok = [i for i, o in enumerate(opts) if _equal(_parts(o)) and _frac_of(o) == Fraction(1, 2)]
            assert len(ok) == 1; return ok[0]
        top, bot = _parts(pic, 0), _parts(pic, 1)
        v = Fraction(sum(s for s, _ in top), len(top)) * len(bot)
        assert v.denominator == 1 and len(bot) == 4
        return str(int(v))
    if sk == 'countwhole':
        if mode == 'line':
            xs = base._ticks(pic, 0)
            bx = [float(x) + float(w) / 2 for x, w in re.findall(r'<rect x="([\d.]+)" y="[\d.]+" width="([\d.]+)"[^>]*data-q="1"', pic)]
            n = len(xs) - 1
            labs = sorted(x for x, _ in base._raw(pic)); assert all(y == n for _, y in base._raw(pic))
            i = base._index(xs, bx[0])
            assert i in (labs[0] - 1, labs[-1] + 1)
            return f'{i}/{n}'
        seq = re.findall(r'data-fr="(\d+)/(\d+)"|(data-q="1")', pic)
        ds = {int(y) for x, y, q in seq if not q}; assert len(ds) == 1
        d = ds.pop()
        i = [j for j, (x, y, q) in enumerate(seq) if q][0]
        known = [(j, int(x)) for j, (x, y, q) in enumerate(seq) if not q]
        (j0, x0), (j1, x1) = known[0], known[-1]
        st = Fraction(x1 - x0, j1 - j0)
        assert all(x == x0 + (j - j0) * st for j, x in known)
        return f'{x0 + (i - j0) * st}/{d}'
    if sk == 'quarterpast':
        h, m = _hands(pic)
        return [_plain(o) for o in opts].index(tname(h, m))
    raise KeyError(sk)
