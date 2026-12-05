"""Counting and Place Value bank, Pre-K 4 lessons (warmups-all, phase 2). Contract: bank/__init__.py.

The 50 PK lessons of the bank (WRM Reception number steps; CCSS K.CC, K.OA.A.3 and K.MD.B.3 readiness). The base
bank (cpv.py) asked every one of them a generic question: "How many?" with a box to write in (with numbers up to 7 for
"Find 1, 2 and 3"), "1 + 2 =" for the composition, bond and double lessons, "What comes next? 3, 4, 5" for counting
past 20, and "Circle the one that is different" (shapes) for every sorting and matching lesson. This module asks what
each lesson teaches, from its own You Do and exit questions (lessons/_kit/defs/pk_*.py):
  count       count objects, dots on a plate or counters in a ten frame; circle the numeral (in the lesson's range);
              find zero (the empty plate); circle the ten frame that shows a number
  1 more / 1 less   objects and 1 more in a dashed box, or 1 crossed out: circle how many now
  parts       2 parts (hoops, red and yellow counters, a 2-color dot plate): circle how many in all; the empty boxes
              of a ten frame (bonds to 10); 3 parts; 10 in different arrangements
  doubles     circle the double domino; double n (2 equal rows): circle how many in all
  odd, even   the group where everyone has a partner; make pairs: odd or even
  sorting     the match, the shadow that matches, the one that belongs (or not), sort buttons by color, size or holes,
              a sorting rule, a set
  compare     the group with more (or fewer), lined up one above the other
  teens       a full ten frame and some more: circle the number (10 to 20)
  counting    number cards with a missing number (past 10, past 20, after 19, 29, 39)
Four-year-olds do not read: every question is a picture and numerals (or pictures) to circle, with no + or = signs;
the instructional assistant reads every prompt aloud (read_aloud). Core: 3 choices; Support: smaller numbers or a more
structured picture, and 2 choices.

solve() reads the answer again from the PICTURE (cpv_grade_pk_pics.py tags every object, ten frame box, number card,
domino dot and button) with its own rules: it counts, finds the parity, the match, the missing card.
Long-term review of PK content stays with bank/cpv.py (this module defines no REVIEW).
"""
import re

from .. import items as I
from . import cpv as base
from . import addsub_grade_pk_pics as PK
from . import cpv_grade_pk_pics as P
from . import muldiv_pics as MP
from . import muldiv_grade_pk as MDK

SKILLS = {
    'pk_count': 'count objects or counters; circle the numeral (or the ten frame that shows a number) (PK)',
    'pk_subitize': 'dots on a plate: circle how many, or the plate with that many dots (PK)',
    'pk_zero': 'the plate with zero; how many on an empty plate (PK)',
    'pk_more1': 'some objects and 1 more: circle how many now (PK)',
    'pk_less1': 'some objects, 1 crossed out: circle how many now (PK)',
    'pk_whole': '2 parts (hoops, red and yellow counters, a 2-color dot plate): circle how many in all (PK)',
    'pk_ten': 'circle the group of 10; count 10 laid out a new way (PK)',
    'pk_bond10': 'a ten frame: count the empty boxes (the other part of 10) (PK)',
    'pk_bond3': '3 parts: circle how many in all (PK)',
    'pk_finddouble': 'circle the domino that is a double (PK)',
    'pk_makedouble': 'double n: 2 equal rows; circle how many in all (PK)',
    'pk_partner': 'circle the group where everyone has a partner (even) (PK)',
    'pk_pairs': 'objects in pairs: circle odd or even (PK)',
    'pk_match': 'circle the match (the same thing, the same color) (PK)',
    'pk_shadow': 'circle the shadow that matches the object (PK)',
    'pk_sort': 'circle the one that is not a ...; the one that belongs in the hoop (PK)',
    'pk_sortby': 'circle the big, the red or the 4-hole button (PK)',
    'pk_rule': 'a sorting rule (all red, all round): the one that does not belong (PK)',
    'pk_set': 'a set: the one that does not belong; the one that goes in the set (PK)',
    'pk_more': 'circle the group with more (or fewer) (PK)',
    'pk_teen': 'a full ten frame and some more: circle the number (PK)',
    'pk_next': 'number cards: circle the missing number (past 10, past 20, after 19, 29) (PK)',
}
TITLES = {
    '1 more': 'pk_more1', '1 less': 'pk_less1',
    'Find 0 to 5': 'pk_count', 'Find 1, 2 and 3': 'pk_count', 'Find 4 and 5': 'pk_count', 'Find 6, 7 and 8': 'pk_count',
    'Find 9 and 10': 'pk_count', 'Represent 0 to 5': 'pk_count', 'Represent 1, 2 and 3': 'pk_count',
    'Represent 4 and 5': 'pk_count', 'Represent 6, 7 and 8': 'pk_count', 'Represent 9 and 10': 'pk_count',
    'Subitise 0 to 5': 'pk_subitize', 'Subitise 1, 2 and 3': 'pk_subitize', 'Subitise 4 and 5': 'pk_subitize',
    'Introduce zero': 'pk_zero',
    'Composition': 'pk_whole', 'Composition of 1 - 5': 'pk_whole', 'Composition of 1, 2 and 3': 'pk_whole',
    'Composition of 4 and 5': 'pk_whole', 'Composition of 6, 7 and 8': 'pk_whole', 'Composition to 10': 'pk_whole',
    'Combine 2 groups': 'pk_whole', 'Conceptual subitising': 'pk_whole', 'Conceptual subitising to 10': 'pk_whole',
    'Conceptual subitising to 5': 'pk_whole',
    'Make arrangements of 10': 'pk_ten', 'Bonds to 10 (2 parts)': 'pk_bond10', 'Bonds to 10 (3 parts)': 'pk_bond3',
    'Double to 8 (find a double)': 'pk_finddouble', 'Doubles to 10 (find a double)': 'pk_finddouble',
    'Double to 8 (make a double)': 'pk_makedouble', 'Doubles to 10 (make a double)': 'pk_makedouble',
    'Explore even and odd': 'pk_partner', 'Make pairs-odd and even': 'pk_pairs',
    'Match objects': 'pk_match', 'Match pictures and objects': 'pk_shadow', 'Sort objects to a type': 'pk_sort',
    'Explore sorting techniques': 'pk_sortby', 'Create sorting rules': 'pk_rule', 'Identify a set': 'pk_set',
    'Compare amounts': 'pk_more', 'Compare numbers to 10': 'pk_more',
    'Build numbers beyond 10 (10 -13)': 'pk_teen', 'Build numbers beyond 10 (14-20)': 'pk_teen',
    'Continue patterns beyond 10 (10-13)': 'pk_next', 'Continue patterns beyond 10 (14-20)': 'pk_next',
    'Verbal counting beyond 20': 'pk_next', 'Verbal counting patterns': 'pk_next',
}
COUNT_RANGE = {'0 to 5': (0, 5), '1, 2 and 3': (1, 3), '4 and 5': (4, 5), '6, 7 and 8': (6, 8), '9 and 10': (9, 10)}
WHOLE_RANGE = {   # title: (Core lo, hi), (Support lo, hi), the picture forms
    'Composition': ((3, 5), (2, 4), 'hf'), 'Composition of 1 - 5': ((2, 5), (2, 4), 'hf'),
    'Composition of 1, 2 and 3': ((2, 3), (2, 3), 'h'), 'Composition of 4 and 5': ((4, 5), (4, 5), 'hf'),
    'Composition of 6, 7 and 8': ((6, 8), (6, 7), 'hfd'), 'Composition to 10': ((5, 10), (4, 7), 'hf'),
    'Combine 2 groups': ((3, 8), (2, 5), 'h'), 'Conceptual subitising to 5': ((3, 5), (2, 4), 'd'),
    'Conceptual subitising': ((6, 8), (6, 7), 'd'), 'Conceptual subitising to 10': ((6, 10), (5, 8), 'df'),
}
KINDS = ['apple', 'ball', 'fish', 'duck', 'star', 'cookie', 'car', 'leaf', 'cup', 'flower']
PKK = ['apple', 'ball', 'fish', 'duck', 'star', 'cookie']          # the kinds the PK First / More pictures draw


def skill_of(title, grade):
    if title in TITLES: return TITLES[title]
    return base.skill_of(title, grade)


def make(skill, grade, level, rng, title=''):
    if skill in FN: return FN[skill](grade, level, rng, title)
    return base.make(skill, grade, level, rng, title)


# ---------------------------------------------------------------- helpers
def S(text, change=''):
    return {'text': text, 'change': str(change)}


def mk(skill, grade, level, prompt, answer, pic, read, calc, mistakes, say, stuck, ell, tier2, steps, min_h):
    it = I.item(skill, grade, level, prompt, answer, pic, bool(pic), read, mistakes, say, stuck, calc)
    it['teacher'].update(ell=ell, tier2=tier2)
    it['steps'] = steps
    it['min_h_mm'] = min_h
    return it


def nums(rng, right, wrongs, k, lo=0, hi=40):
    """k numerals to circle: the right one and the first distinct wrong ones (lo to hi), shuffled."""
    opts = [right]
    for w in wrongs:
        if len(opts) == k: break
        if lo <= w <= hi and w not in opts: opts.append(w)
    x = right + 1
    while len(opts) < k:
        if lo <= x <= hi and x not in opts: opts.append(x)
        x = x + 1 if x < hi else lo
    rng.shuffle(opts)
    return {'type': 'circle', 'options': [PK.num(o) for o in opts], 'right': opts.index(right)}


def pics(rng, right, wrongs, stack=False):
    opts = [right] + list(wrongs)
    rng.shuffle(opts)
    a = {'type': 'circle', 'options': opts, 'right': opts.index(right)}
    if stack: a['stack'] = True
    return a


def noun(kind, n=2):
    return P.NOUN[kind][0 if n == 1 else 1]


def a_(word):
    return ('an ' if word[0] in 'aeiou' else 'a ') + word


def k_(level):
    return 2 if level == 'Support' else 3


def counting(n):
    return ', '.join(str(i) for i in range(1, n + 1))


# ---------------------------------------------------------------- count (Find, Represent)
def count(grade, level, rng, title):
    sup = level == 'Support'
    lo, hi = next(v for k, v in COUNT_RANGE.items() if title.endswith(k))
    if lo > 0 and not sup and lo >= 6 and rng.random() < .35:          # circle the ten frame that shows n (6 to 10)
        n = rng.randint(lo, hi)
        others = [x for x in (n - 1, n + 1, n - 2, n + 2) if 5 <= x <= 10][:2]
        fr = {x: P.ten_frame(['r'] * x, 40) for x in [n] + others}
        return mk('pk_count', grade, level, f'Circle the ten frame with {n}.', pics(rng, fr[n], [fr[x] for x in others]), '',
                  f'Look at the ten frames. Which one shows {n}? Circle it.', dict(v='frame', n=n),
                  mistakes=f'A ten frame with {n - 1} or {n + 1}: count the empty boxes too, or count again.',
                  say='A full row is 5. Count on from 5.', stuck=f'Build {n} on a real ten frame. Fill the top row first. Reteach: {title} (PK).',
                  ell=f'Say "{n}". Show {n} fingers.', tier2='Point to each counter as you count.',
                  steps=[S('The top row is 5.', 5), S('Count on in the bottom row.', ''), S(f'Circle the ten frame with {n}.', n)], min_h=18)
    n = rng.randint(lo, hi)
    if n == 0:
        kind = rng.choice(['cookie', 'apple', 'banana'])
        pic = P.plate(kind, 0)
        ans = nums(rng, 0, [1, 2, 3], k_(level), 0, 10)
        return mk('pk_count', grade, level, 'How many on the plate? Circle the number.', ans, pic,
                  f'Look at the plate. How many {noun(kind)} are on the plate? Circle the number.', dict(v='count'),
                  mistakes='1: said 1 for the plate. Zero means none.', say='Is anything on the plate? None is zero.',
                  stuck=f'Show an empty plate. Say "zero: none". Reteach: {title} (PK).', ell='Show a closed hand: "zero, none".',
                  tier2='Touch the plate: nothing to count. Say "zero".', steps=[S('Look at the plate.', ''), S('There is nothing on it.', ''), S('Zero. Circle 0.', 0)],
                  min_h=22)
    kind = rng.choice(KINDS)
    if sup:
        form = 'frame' if n >= 6 or n >= 4 and rng.random() < .5 else 'rows'
    else:
        form = rng.choice(['rows', 'scatter'] + (['frame'] if n >= 4 else []))
    if form == 'frame':
        pic, unit = P.ten_frame(['r'] * n, 46), 46
        what, read = 'counters', f'Count the counters on the ten frame. How many? Circle the number.'
    elif form == 'scatter':
        pic, unit = P.scatter(kind, n, 46), 46
        what, read = noun(kind), f'Count the {noun(kind)}. Touch each one. How many? Circle the number.'
    else:
        pic, unit = P.rows(kind, n, 50), 50
        what, read = noun(kind), f'Count the {noun(kind)}. Touch each one. How many? Circle the number.'
    ans = nums(rng, n, [n + 2, n - 2, n + 1, n - 1] if sup else [n + 1, n - 1, n + 2, n - 2], k_(level), max(lo - 1, 1 if lo else 0), min(10, hi + 2))
    return mk('pk_count', grade, level, f'Count the {what if form != "frame" else "counters"}. Circle the number.', ans, pic, read,
              dict(v='count'),
              mistakes=f'{n - 1} or {n + 1}: missed one or counted one twice.',
              say='Touch each one and say a number. The last number tells how many.',
              stuck=f'Count real objects with the student, one touch each. Reteach: {title} (PK).',
              ell=f'Count together out loud. Say "{n}". Accept pointing to the numeral.', tier2='Move each object (or a counter) as you count it.',
              steps=[S('Touch each one and count.', counting(n)), S(f'The last number is {n}.', n), S(f'Circle {n}.', n)],
              min_h=P.min_h(pic, unit))


def subitize(grade, level, rng, title):
    sup = level == 'Support'
    lo, hi = next(v for k, v in COUNT_RANGE.items() if title.endswith(k))
    n = rng.randint(lo, hi)
    if not sup and rng.random() < .4:
        others = [x for x in (n + 1, n - 1, n + 2, n - 2) if 0 <= x <= 6 and x != n][:2]
        pl = {x: P.plate_dots(x) for x in [n] + others}
        return mk('pk_subitize', grade, level, f'Circle the plate with {n} {"dot" if n == 1 else "dots"}.', pics(rng, pl[n], [pl[x] for x in others]), '',
                  f'Look at the plates. Do not count. Which plate has {n} dots? Circle it.', dict(v='plate', n=n),
                  mistakes=f'A plate with {n - 1} or {n + 1} dots: looked too fast. Look at the pattern.',
                  say='Look at the dot pattern. You can see how many.', stuck=f'Show dot cards for a moment. Say how many. Reteach: {title} (PK).',
                  ell=f'Say "{n}" and show {n} fingers.', tier2='Show the plate for 2 seconds, then let the student look again.',
                  steps=[S('Look at each plate.', ''), S(f'Find the pattern for {n}.', n), S('Circle that plate.', '')], min_h=20)
    pic = P.plate_dots(n)
    ans = nums(rng, n, [n + 2, n - 2, n + 1] if sup else [n + 1, n - 1, n + 2], k_(level), 0, 6)
    return mk('pk_subitize', grade, level, 'Look at the dots. Circle the number.', ans, pic,
              'Look at the dots. Do not count. How many dots? Circle the number.', dict(v='count'),
              mistakes=f'{n - 1} or {n + 1}: guessed. Look at the pattern.' if n else '1: said 1 for the plate. No dots is zero.',
              say='Look at the dots. You can see how many without counting.' if n else 'No dots: zero.',
              stuck=f'Flash dot cards. Say how many. Reteach: {title} (PK).', ell=f'Say "{n}". Show {n} fingers.' if n else 'Show a closed hand: "zero".',
              tier2='Match each dot to a finger.', steps=[S('Look at the dot pattern.', ''), S(f'It shows {n}.', n), S(f'Circle {n}.', n)],
              min_h=20)


def zero(grade, level, rng, title):
    sup = level == 'Support'
    kind = rng.choice(['cookie', 'apple', 'banana'])
    if sup or rng.random() < .6:
        others = rng.sample([1, 2, 3], 1 if sup else 2)
        pl = {x: P.plate(kind, x) for x in [0] + others}
        return mk('pk_zero', grade, level, f'Circle the plate with zero {noun(kind)}.', pics(rng, pl[0], [pl[x] for x in others]), '',
                  f'Look at the plates. Which plate has zero {noun(kind)}? Zero means none. Circle it.', dict(v='zero'),
                  mistakes='A plate with 1: zero means none, not 1.', say='Zero means none. Find the empty plate.',
                  stuck=f'Put 2 plates out: one with a cookie, one empty. "Which has zero?" Reteach: {title} (PK).',
                  ell='Show a closed hand: "zero, none". Point to the empty plate.', tier2='Touch each plate. Is anything on it?',
                  steps=[S('Look at each plate.', ''), S('Zero means none.', 0), S('Circle the empty plate.', '')], min_h=20)
    pic = P.plate(kind, 0)
    ans = nums(rng, 0, [1, 2], 3, 0, 5)
    return mk('pk_zero', grade, level, 'How many on the plate? Circle the number.', ans, pic,
              f'Look at the plate. How many {noun(kind)} are on it? Circle the number.', dict(v='count'),
              mistakes='1: said 1 for the plate. Zero means none.', say='Nothing on the plate: zero.', stuck=f'Show an empty plate: "zero". Reteach: {title} (PK).',
              ell='Show a closed hand: "zero".', tier2='Touch the plate: nothing to count.', steps=[S('Look at the plate.', ''), S('None: zero.', 0), S('Circle 0.', 0)],
              min_h=22)


# ---------------------------------------------------------------- 1 more, 1 less
def more1(grade, level, rng, title):
    sup = level == 'Support'
    n = rng.randint(1, 3) if sup else rng.randint(1, 4)
    kind = rng.choice(PKK)
    pic = PK.two_groups(kind, n, 1)
    ans = nums(rng, n + 1, [n, n + 2], k_(level), 1, 6)
    return mk('pk_more1', grade, level, f'{n} {noun(kind, n)}. 1 more. Circle how many now.', ans, pic,
              f'There {"is" if n == 1 else "are"} {n} {noun(kind, n)}. 1 more comes. How many now? Circle the number.', dict(v='more1'),
              mistakes=f'{n}: did not count the new one. {n + 2}: counted one twice.',
              say=f'1 more is the next number. {n} ... {n + 1}.', stuck=f'Put {n} real objects down. Add 1. Count them all. Reteach: 1 more (PK).',
              ell=f'Say: "1 more than {n} is {n + 1}."', tier2='Use a five frame and counters. Add 1 counter.',
              steps=[S(f'There {"is" if n == 1 else "are"} {n}.', n), S('1 more comes.', '+1'), S(f'Now there are {n + 1}. Circle {n + 1}.', n + 1)],
              min_h=PK.min_h(pic, 50 * 1.18))


def less1(grade, level, rng, title):
    sup = level == 'Support'
    n = rng.randint(2, 4) if sup else rng.randint(2, 5)
    kind = rng.choice(PKK)
    pic = PK.group(kind, n, s=50, per=5, crossed=1)
    ans = nums(rng, n - 1, [n, n + 1, n - 2], k_(level), 0, 6)
    return mk('pk_less1', grade, level, f'{n} {noun(kind, n)}. 1 goes away. Circle how many now.', ans, pic,
              f'There are {n} {noun(kind, n)}. 1 goes away: it has an X. How many now? Circle the number.', dict(v='less1'),
              mistakes=f'{n}: counted the one with an X. {n + 1}: counted on, not back.',
              say=f'1 less is the number before. {n} ... {n - 1}.', stuck=f'Put {n} real objects down. Take 1 away. Count what is left. Reteach: 1 less (PK).',
              ell=f'Show {n} fingers. Fold 1 down: "1 less than {n} is {n - 1}."', tier2='Use a five frame. Take 1 counter off.',
              steps=[S(f'There are {n}.', n), S('1 goes away.', 'X'), S(f'Now there {"is" if n == 2 else "are"} {n - 1}. Circle {n - 1}.', n - 1)],
              min_h=PK.min_h(pic, 50 * 1.18))


# ---------------------------------------------------------------- parts and wholes
def whole(grade, level, rng, title):
    sup = level == 'Support'
    (clo, chi), (slo, shi), forms = WHOLE_RANGE[title]
    w = rng.randint(slo, shi) if sup else rng.randint(clo, chi)
    form = rng.choice(list(forms))
    a = rng.randint(max(1, w - 5), min(5, w - 1)) if form == 'd' else rng.randint(1, w - 1)
    b = w - a
    if form == 'h':
        kind = rng.choice(KINDS)
        pic, unit = P.hoops(kind, [a, b]), 42
        prompt = f'Count all the {noun(kind)}. Circle how many in all.'
        read = f'There are {noun(kind)} in 2 hoops. Count all of them. How many in all? Circle the number.'
    elif form == 'f':
        pic, unit = P.ten_frame(['r'] * a + ['y'] * b), 46
        prompt = 'Red and yellow. Circle how many in all.'
        read = 'Count the red counters and the yellow counters. How many in all? Circle the number.'
    else:
        pic, unit = P.plate_dots(0, two=(a, b)), 28
        prompt = 'See the 2 groups. Circle how many in all.'
        read = 'Look at the red dots and the blue dots. How many in all? Circle the number.'
    ans = nums(rng, w, [max(a, b), w + 1, w - 1, min(a, b)], k_(level), 1, 10)
    return mk('pk_whole', grade, level, prompt, ans, pic, read, dict(v='whole'),
              mistakes=f'{a} or {b}: counted one part only. {w - 1} or {w + 1}: a counting slip.',
              say=f'{a} is a part. {b} is a part. The whole is {w}.', stuck=f'Put {a} and {b} real counters in 2 hoops. Count them all. Reteach: {title} (PK).',
              ell=f'Say: "{a} and {b} make {w}." Point to each part.', tier2='Touch each one as you count. Start with the first part.',
              steps=[S('Count the first part.', a), S('Count the other part.', b), S(f'{a} and {b} make {w} in all. Circle {w}.', w)],
              min_h=P.min_h(pic, unit))


def ten(grade, level, rng, title):
    sup = level == 'Support'
    kind = rng.choice(['dot', 'counter', 'star', 'apple'])
    if sup:
        n = rng.choice([10, 10, 9])
        pic = P.scatter(kind, n, 46, P.ROWS5[n])
        ans = nums(rng, n, [8 if n == 10 else 10], 2, 1, 12)
        return mk('pk_ten', grade, level, 'Count them all. Circle how many.', ans, pic,
                  'Count them all. Touch each one. How many? Circle the number.', dict(v='count'),
                  mistakes='A counting slip: touch each one once.', say='5 on top. Count on in the bottom row.',
                  stuck=f'Lay out 10 real counters in 2 rows of 5. Count them. Reteach: {title} (PK).', ell='Say "5 and 5 make 10".',
                  tier2='Move each counter as you count it.', steps=[S('Count the top row.', 5), S('Count on.', ''), S(f'There are {n}. Circle {n}.', n)],
                  min_h=P.min_h(pic, 46))
    counts = [10] + rng.sample([8, 9, 11], 2)
    ways = [None, 'rows', None]
    rng.shuffle(ways)
    opt = {c: P.scatter(kind, c, 40, P.ROWS5[c] if w == 'rows' and c <= 10 else None) if c <= 10 else
           P.scatter(kind, 11, 40, P.SCATTER[10] + [(3, 0)]) for c, w in zip(counts, ways)}
    return mk('pk_ten', grade, level, 'Circle the group of 10.', pics(rng, opt[10], [opt[c] for c in counts[1:]]), '',
              'Count each group. Which group has 10? Circle it.', dict(v='ten'),
              mistakes='A group of 9 or 11: count again, touch each one once.', say='10 can look different. Count each group.',
              stuck=f'Make 10 with real counters in a line, in 2 rows, in a ring. Count each time: still 10. Reteach: {title} (PK).',
              ell='Say "10" and show 10 fingers.', tier2='Put a counter on each dot as you count.',
              steps=[S('Count each group.', ''), S('Find the one with 10.', 10), S('Circle it.', '')], min_h=22)


def bond10(grade, level, rng, title):
    sup = level == 'Support'
    n = rng.randint(6, 9) if sup else rng.randint(2, 8)
    g = 10 - n
    pic = P.ten_frame(['r'] * n)
    ans = nums(rng, g, [n, g + 1, g - 1], k_(level), 1, 10)
    return mk('pk_bond10', grade, level, 'Count the empty boxes. Circle the number.', ans, pic,
              'Look at the ten frame. How many more make 10? Count the empty boxes. Circle the number.', dict(v='gaps'),
              mistakes=f'{n}: counted the counters, not the empty boxes.',
              say=f'{n} and {g} make 10. The empty boxes are the other part.', stuck=f'Fill the empty boxes with real counters, counting. Reteach: {title} (PK).',
              ell=f'Say: "{n} and {g} make 10."', tier2='Put a counter in each empty box as you count.',
              steps=[S(f'There are {n} counters.', n), S('Count the empty boxes.', counting(g)), S(f'{n} and {g} make 10. Circle {g}.', g)],
              min_h=P.min_h(pic, 46))


def bond3(grade, level, rng, title):
    sup = level == 'Support'
    t = rng.randint(4, 7) if sup else rng.choice([8, 9, 10, 10])
    a = rng.randint(1, t - 2); b = rng.randint(1, t - a - 1); c = t - a - b
    if not sup and rng.random() < .5:
        kind = rng.choice(['duck', 'fish', 'apple', 'star'])
        pic, unit = P.hoops(kind, [a, b, c], 36), 36
        prompt, read = f'Count the {noun(kind)} in each hoop. Circle how many in all.', f'Count the {noun(kind)} in each hoop. How many in all? Circle the number.'
    else:
        cells = ['r'] * a + ['y'] * b + ['b'] * c
        pic, unit = P.ten_frame(cells), 46
        prompt, read = 'Red, yellow and blue. Circle how many in all.', 'Count the red, the yellow and the blue counters. How many in all? Circle the number.'
    ans = nums(rng, t, [t - 1, t + 1, a + b], k_(level), 1, 12)
    return mk('pk_bond3', grade, level, prompt, ans, pic, read, dict(v='whole'),
              mistakes=f'{a + b}: forgot a part. {t - 1} or {t + 1}: a counting slip.',
              say=f'3 parts: {a}, {b} and {c}. Count them all.', stuck=f'Put 3 groups of real counters down. Count them all. Reteach: {title} (PK).',
              ell=f'Say: "{a}, {b} and {c} make {t}."', tier2='Count one part at a time and count on.',
              steps=[S('Count the first part.', a), S('Count on: the next part, then the last part.', f'{b}, {c}'), S(f'{t} in all. Circle {t}.', t)],
              min_h=P.min_h(pic, unit))


# ---------------------------------------------------------------- doubles
def finddouble(grade, level, rng, title):
    sup = level == 'Support'
    top = 3 if sup else (4 if '8' in title else 5)
    a = rng.randint(1, top)
    pool = [(x, y) for x in range(1, top + 1) for y in range(1, top + 1) if x != y and (abs(x - y) > 1 or not sup)]
    rng.shuffle(pool)
    bad = []
    for x, y in pool:
        if (y, x) not in bad: bad.append((x, y))
        if len(bad) == k_(level) - 1: break
    ans = pics(rng, MDK.domino(a, a), [MDK.domino(x, y) for x, y in bad])
    return mk('pk_finddouble', grade, level, 'Circle the double.', ans, '',
              'A double has the same number on both sides. Circle the domino that is a double.', dict(v='domino'),
              mistakes='A domino with nearly the same on both sides: count each side.',
              say='Count each side. A double is the same and the same again.',
              stuck=f'Use real dominoes. Count each side. Reteach: {title} (PK).', ell='Say "double: the same again". Show it with 2 hands.',
              tier2='Cover one side, count, then count the other side.',
              steps=[S('Count the dots on each side.', ''), S('Find the same on both sides.', f'{a} and {a}'), S('Circle it.', '')], min_h=22)


def makedouble(grade, level, rng, title):
    sup = level == 'Support'
    n = rng.randint(1, 3) if sup else rng.randint(2, 4 if '8' in title else 5)
    pic = MP.double_rows(n, 40)
    ans = nums(rng, 2 * n, [n, 2 * n + 1, 2 * n - 1], k_(level), 1, 12)
    return mk('pk_makedouble', grade, level, f'Double {n}. Circle how many in all.', ans, pic,
              f'{n} red and the same again: {n} yellow. Double {n}. How many in all? Circle the number.', dict(v='double'),
              mistakes=f'{n}: counted one row only. {2 * n + 1}: counted one twice.',
              say=f'Double {n} is {n} and {n} more.', stuck=f'Show {n} fingers on each hand. Count them all. Reteach: {title} (PK).',
              ell=f'Say: "Double {n} is {2 * n}."', tier2='Touch each counter, the red row first.',
              steps=[S(f'{n} red and {n} yellow.', f'{n} and {n}'), S('Count them all.', counting(2 * n)), S(f'Double {n} is {2 * n}. Circle {2 * n}.', 2 * n)],
              min_h=P.min_h(pic, 40))


# ---------------------------------------------------------------- odd and even
def partner(grade, level, rng, title):
    sup = level == 'Support'
    kind = rng.choice(['apple', 'ball', 'car', 'duck', 'cup'])
    even = rng.choice([2, 4, 6] if sup else [4, 6, 8, 10])
    odd = rng.sample([3, 5] if sup else [3, 5, 7, 9], 1 if sup else 2)
    opt = {n: P.pairs(kind, n, 40) for n in [even] + odd}
    return mk('pk_partner', grade, level, 'Circle the group where all have a partner.', pics(rng, opt[even], [opt[n] for n in odd]), '',
              'Look at each group. Partners are one above the other. In which group does every one have a partner? Circle it.', dict(v='partner'),
              mistakes='A group with one left over at the end.', say='Look at the end of each group. Is one on its own?',
              stuck=f'Make pairs with real counters, 2 by 2. Reteach: {title} (PK).', ell='Say "partner: 2 together". Pair children up.',
              tier2='Put a finger on each pair as you go along.',
              steps=[S('Look at the pairs in each group.', ''), S('Is one left over?', ''), S('Circle the group with no one left over.', even)],
              min_h=18)


def pairs_q(grade, level, rng, title):
    sup = level == 'Support'
    n = rng.randint(2, 6) if sup else rng.randint(3, 10)
    cols = rng.sample(list(P.COL), 5)
    pic = P.pairs('sock', n, 46, cols)
    word = 'even' if n % 2 == 0 else 'odd'
    opts = ['odd', 'even']
    rng.shuffle(opts)
    ans = {'type': 'circle', 'options': [PK.num(o, 36) for o in opts], 'right': opts.index(word)}
    return mk('pk_pairs', grade, level, 'Look at the pairs. Circle odd or even.', ans, pic,
              f'Here are {n} socks in pairs. Is one left over? None left over is even. One left over is odd. Circle odd or even.', dict(v='parity'),
              mistakes='Odd and even mixed up: look for a sock with no partner.',
              say='Everyone has a partner: even. One left over: odd.', stuck=f'Pair real socks or counters. Reteach: {title} (PK).',
              ell='Say "even: all have a partner", "odd: one left over". Point to the words.', tier2='Loop each pair with a finger.',
              steps=[S('Look at each pair.', ''), S('Is one left over?', 'yes' if n % 2 else 'no'), S(f'It is {word}. Circle {word}.', word)],
              min_h=P.min_h(pic, 46))


# ---------------------------------------------------------------- sorting and matching
COLOR_KINDS = ['ball', 'car', 'cup', 'sock', 'flower', 'apple']
SHADOW_KINDS = ['apple', 'fish', 'duck', 'star', 'car', 'leaf', 'cup', 'banana', 'flower', 'sock']
SETS = {'fruit': ['apple', 'banana'], 'toys': ['ball', 'car'], 'animals': ['fish', 'duck'], 'plants': ['leaf', 'flower']}


def colors_for(kind):
    if kind == 'apple': return ['red', 'green']
    if kind == 'leaf': return ['green', 'orange', 'yellow', 'red']
    return ['red', 'blue', 'green', 'yellow', 'purple', 'orange']


# A question here never has both a picture and picture choices: the printed card (render.card_html) draws only the
# choices when every choice is a picture. So the thing to match goes inside each choice (a pair in a card).
def match(grade, level, rng, title):
    sup = level == 'Support'
    kind = rng.choice(COLOR_KINDS)
    col, col2 = rng.sample(colors_for(kind), 2)
    k2 = rng.choice([k for k in COLOR_KINDS if k != kind])
    c2 = col if k2 != 'apple' else rng.choice(colors_for('apple'))
    right = P.bag([(kind, col, False), (kind, col, False)], 64, hoop=False)
    wrong = [P.bag([(kind, col, False), (k2, c2, False)], 64, hoop=False)]
    if not sup: wrong.append(P.bag([(kind, col, False), (kind, col2, False)], 64, hoop=False))
    return mk('pk_match', grade, level, 'Circle the 2 that match.', pics(rng, right, wrong, stack=True), '',
              'Look at each card. Which card has 2 that are the same? Circle it.', dict(v='match'),
              mistakes='The same color but a different thing, or the same thing in a different color.' if not sup else 'A different thing.',
              say='A match is the same thing and the same color.', stuck=f'Put real toys out in pairs. Find the pair that is the same. Reteach: {title} (PK).',
              ell='Say "the same". Point to one picture, then to its match.', tier2='Cover the other cards. Look at one card at a time.',
              steps=[S('Look at the 2 things on each card.', ''), S('Find the same thing, the same color.', f'{col} {noun(kind, 1)}'), S('Circle that card.', '')],
              min_h=30 if sup else 44)


def shadow(grade, level, rng, title):
    sup = level == 'Support'
    kinds = rng.sample(SHADOW_KINDS, k_(level))
    kind = kinds[0]
    opts = [P.bag([(kind, None, False), (k, None, True)], 64, hoop=False) for k in kinds]
    return mk('pk_shadow', grade, level, f'Circle the {noun(kind, 1)} and its shadow.', pics(rng, opts[0], opts[1:], stack=True), '',
              f'Look at each card: {a_(noun(kind, 1))} and a shadow. Which shadow matches the {noun(kind, 1)}? Circle that card.', dict(v='shadow'),
              mistakes='A shadow of another thing: look at the outline.', say='A shadow has the same outline. Look at the shape.',
              stuck=f'Shine a flashlight on real objects to make shadows. Reteach: {title} (PK).', ell='Say "shadow". Trace the outline with a finger.',
              tier2='Trace the outline of the picture, then the shadow next to it.',
              steps=[S(f'Look at the {noun(kind, 1)}: its outline.', ''), S('Find the shadow with the same outline.', ''), S('Circle that card.', '')],
              min_h=30 if sup else 44)


def sort_q(grade, level, rng, title):
    sup = level == 'Support'
    kind = rng.choice(['apple', 'leaf', 'ball', 'car', 'cup', 'flower'])
    k2 = rng.choice([k for k in ['apple', 'leaf', 'ball', 'car', 'cup', 'flower', 'fish', 'star', 'banana'] if k != kind])
    if sup:
        cs = [rng.choice(colors_for(kind)) for _ in range(3)]
        right = P.bag([(kind, c, False) for c in cs], 50)
        bad = [(kind, c, False) for c in cs]
        bad[rng.randint(0, 2)] = (k2, None, False)
        return mk('pk_sort', grade, level, f'Circle the hoop with only {noun(kind)}.', pics(rng, right, [P.bag(bad, 50)], stack=True), '',
                  f'Look at the 2 hoops. Which hoop has only {noun(kind)}? Circle it.', dict(v='only'),
                  mistakes=f'The hoop with the {noun(k2, 1)}: it is not {a_(noun(kind, 1))}.', say=f'Name each one. Is it {a_(noun(kind, 1))}?',
                  stuck=f'Sort real objects into 2 hoops. Reteach: {title} (PK).', ell=f'Say "{noun(kind, 1)}" and point.', tier2='Name each picture first.',
                  steps=[S('Look in each hoop.', ''), S(f'Is each one {a_(noun(kind, 1))}?', ''), S('Circle the hoop with only those.', '')], min_h=30)
    same = [P.one(kind, 80, c, 110) for c in rng.sample(colors_for(kind), 2)]
    return mk('pk_sort', grade, level, f'Circle the one that is not {a_(noun(kind, 1))}.', pics(rng, P.one(k2, 80, None, 110), same), '',
              f'Look at the pictures. Which one is not {a_(noun(kind, 1))}? Circle it.', dict(v='not', kind=kind),
              mistakes=f'{a_(noun(kind, 1)).capitalize()} in another color or size: it is still {a_(noun(kind, 1))}.',
              say=f'Name each one. Is it {a_(noun(kind, 1))}?', stuck=f'Sort real objects: {noun(kind)} and not {noun(kind)}. Reteach: {title} (PK).',
              ell=f'Say "{noun(kind, 1)}" and "not {a_(noun(kind, 1))}".', tier2='Name each picture first.',
              steps=[S('Name each one.', ''), S(f'Find the one that is not {a_(noun(kind, 1))}.', noun(k2, 1)), S('Circle it.', '')], min_h=20)


def sortby(grade, level, rng, title):
    sup = level == 'Support'
    by = rng.choice(['color', 'size'] if sup else ['color', 'size', 'holes'])
    cols = rng.sample(list(P.COL), 3)
    k = k_(level)
    if by == 'color':
        want = cols[0]
        opts = [dict(col=c, big=rng.random() < .5, holes=rng.choice([2, 4])) for c in cols[:k]]
        prompt = f'Circle the {want} button.'
    elif by == 'size':
        opts = [dict(col=cols[i], big=i == 0, holes=rng.choice([2, 4])) for i in range(k)]
        prompt = 'Circle the big button.'
    else:
        opts = [dict(col=cols[i], big=rng.random() < .5, holes=4 if i == 0 else 2) for i in range(k)]
        prompt = 'Circle the button with 4 holes.'
    B = [P.button(o['col'], o['big'], o['holes']) for o in opts]
    return mk('pk_sortby', grade, level, prompt, pics(rng, B[0], B[1:]), '', f'Look at the buttons. {prompt}', dict(v='btn', by=by, want=opts[0]['col'] if by == 'color' else None),
              mistakes={'color': 'A button of another color.', 'size': 'A small button.', 'holes': 'A button with 2 holes: count the holes.'}[by],
              say={'color': 'Look at the colors.', 'size': 'Which one is big?', 'holes': 'Count the holes in each button.'}[by],
              stuck=f'Sort real buttons by color, by size and by holes. Reteach: {title} (PK).', ell='Point to the color, the size, the holes. Say the word.',
              tier2='Look at one button at a time.', steps=[S(f'Look at the {by if by != "holes" else "holes"} of each button.', ''), S(prompt, '')], min_h=18)


def rule(grade, level, rng, title):
    sup = level == 'Support'
    if sup or rng.random() < .55:
        c, c2 = rng.sample(list(P.COL), 2)
        rule_w = f'all {c}'
        ins = [P.button(c, True, 2, True), P.button(c, False, 4, False)]
        out = P.button(c2, rng.random() < .5, rng.choice([2, 4]), rng.random() < .5)
        calc = dict(v='rule', by='col', val=c)
    else:
        c, c2, c3 = rng.sample(list(P.COL), 3)
        rule_w = 'all round'
        ins = [P.button(c, True, 2, True), P.button(c2, False, 4, True)]
        out = P.button(c3, rng.random() < .5, rng.choice([2, 4]), False)
        calc = dict(v='rule', by='round', val=True)
    if sup:
        return mk('pk_rule', grade, level, f'My rule is: {rule_w}. Circle the one that belongs.', pics(rng, ins[0], [out]), '',
                  f'My rule is: {rule_w}. Which button belongs? Circle it.', dict(calc, ask='in'),
                  mistakes='The button that breaks the rule.', say=f'The rule is {rule_w}. Check each button.',
                  stuck=f'Sort real buttons with one rule. Reteach: {title} (PK).', ell=f'Say the rule: "{rule_w}". Point.', tier2='Check one button at a time.',
                  steps=[S(f'The rule: {rule_w}.', ''), S('Check each button.', ''), S('Circle the one that belongs.', '')], min_h=18)
    return mk('pk_rule', grade, level, f'My rule is: {rule_w}. Circle the one that does not belong.', pics(rng, out, ins), '',
              f'My rule is: {rule_w}. Which button does not belong? Circle it.', dict(calc, ask='out'),
              mistakes='A button that follows the rule: check the rule word.', say=f'The rule is {rule_w}. Which one breaks the rule?',
              stuck=f'Sort real buttons with one rule. Reteach: {title} (PK).', ell=f'Say the rule: "{rule_w}". Point.', tier2='Check one button at a time.',
              steps=[S(f'The rule: {rule_w}.', ''), S('Check each button.', ''), S('Circle the one that does not belong.', '')], min_h=18)


def set_q(grade, level, rng, title):
    sup = level == 'Support'
    s1, s2 = rng.sample(list(SETS), 2)
    odd = rng.choice(SETS[s2])
    if sup:
        a, b = SETS[s1]
        right = P.bag([(a, None, False), (b, None, False)], 64)
        wrong = P.bag([(rng.choice([a, b]), None, False), (odd, None, False)], 64)
        return mk('pk_set', grade, level, 'Circle the set that goes together.', pics(rng, right, [wrong], stack=True), '',
                  'Look at the 2 sets. In which set do the 2 things go together? Circle it.', dict(v='set', ask='in'),
                  mistakes=f'The set with the {noun(odd, 1)}: it does not go with the other one.', say=f'{noun(a, 2).capitalize()} and {noun(b, 2)} go together.',
                  stuck=f'Make sets with real objects: fruit, toys. Reteach: {title} (PK).', ell='Say "set: they go together".', tier2='Name each picture first.',
                  steps=[S('Name the things in each set.', ''), S('Do they go together?', ''), S('Circle the set that goes together.', '')], min_h=30)
    ins = [P.one(k, 80, None, 110) for k in SETS[s1]]
    return mk('pk_set', grade, level, 'Circle the one that does not belong.', pics(rng, P.one(odd, 80, None, 110), ins), '',
              'Look at the pictures. Two go together in a set. Which one does not belong? Circle it.', dict(v='set', ask='out'),
              mistakes='One of the 2 that go together.', say=f'Which 2 go together? The {noun(SETS[s1][0], 1)} and the {noun(SETS[s1][1], 1)}.',
              stuck=f'Make sets with real objects: fruit, toys, animals. Reteach: {title} (PK).', ell='Say "set: they go together".', tier2='Name each picture first.',
              steps=[S('Name each one.', ''), S('Find the 2 that go together.', ''), S('Circle the one that does not belong.', noun(odd, 1))], min_h=20)


# ---------------------------------------------------------------- compare
def more(grade, level, rng, title):
    sup = level == 'Support'
    to10 = '10' in title
    if to10:
        a, b = rng.sample(range(2, 11) if sup else range(3, 11), 2)
        while sup and abs(a - b) < 3: a, b = rng.sample(range(2, 11), 2)
    else:
        a, b = rng.sample(range(1, 6 if sup else 7), 2)
        while sup and abs(a - b) < 2: a, b = rng.sample(range(1, 6), 2)
    want = 'fewer' if not sup and rng.random() < .35 else 'more'
    kind = rng.choice(['apple', 'ball', 'duck', 'car', 'star', 'cookie', 'fish'])
    per = 5 if to10 else 6
    ga, gb = P.group_box(kind, a, 40, per), P.group_box(kind, b, 40, per)
    right = (a > b) == (want == 'more')
    ans = {'type': 'circle', 'options': [ga, gb], 'right': 0 if right else 1, 'stack': True}
    big_, small_ = max(a, b), min(a, b)
    return mk('pk_more', grade, level, f'Circle the group with {want}.', ans, '',
              f'Look at the 2 groups of {noun(kind)}. Which group has {want}? Circle it.', dict(v='more', want=want),
              mistakes=f'The group with {"fewer" if want == "more" else "more"}: match them one to one.',
              say='Match them one to one. The group with some left over has more.',
              stuck=f'Line up 2 groups of real objects, one to one. Reteach: {title} (PK).', ell=f'Say "{want}". Show more and fewer with your hands.',
              tier2='Draw a line from each one in the top group to one in the bottom group.',
              steps=[S('Match them one to one.', ''), S(f'{big_} is more than {small_}.', f'{big_} and {small_}'), S(f'Circle the group with {want}.', big_ if want == 'more' else small_)],
              min_h=26)


# ---------------------------------------------------------------- teens
def teen(grade, level, rng, title):
    sup = level == 'Support'
    lo, hi = (11, 13) if '10 -13' in title else (14, 20)
    if sup: hi = min(hi, lo + (1 if lo == 11 else 2))
    n = rng.randint(lo, hi)
    pic = P.frames(n, 34)
    ans = nums(rng, n, [n - 10, n + 1, n - 1], k_(level), 1, 20)
    return mk('pk_teen', grade, level, 'Count the counters. Circle the number.', ans, pic,
              'The first ten frame is full: 10. Count on. How many counters? Circle the number.', dict(v='cells'),
              mistakes=f'{n - 10}: forgot the full ten frame. {n - 1} or {n + 1}: a counting slip.',
              say=f'A full ten frame is 10. Count on: {", ".join(str(10 + i) for i in range(1, n - 9))}.',
              stuck=f'Fill a real ten frame, then put {n - 10} more. Say "10 and {n - 10}". Reteach: {title} (PK).',
              ell=f'Say: "{n} is 10 and {n - 10}."', tier2='Cover the full frame: "10". Then count on.',
              steps=[S('The full ten frame is 10.', 10), S('Count on.', ', '.join(str(10 + i) for i in range(1, n - 9))), S(f'{n}. Circle {n}.', n)],
              min_h=P.min_h(pic, 34, 6))


# ---------------------------------------------------------------- counting on (number cards)
def nxt(grade, level, rng, title):
    sup = level == 'Support'
    t = title.lower()
    if '10-13' in t:
        start = rng.choice([9, 10]) if sup else rng.choice([8, 9, 10])
    elif '14-20' in t:
        start = rng.randint(14, 17) if sup else rng.randint(13, 17)
    elif 'beyond 20' in t:
        start = rng.randint(20, 22) if sup else rng.randint(20, 27)
    else:                                                         # verbal counting patterns: over 19, 29, 39
        x = rng.choice([1, 2]) if sup else rng.choice([1, 2, 3])
        start = 10 * x + 7 if sup else 10 * x + rng.choice([7, 8])
    vals = list(range(start, start + 4))
    if sup: gap = 3
    elif t == 'verbal counting patterns': gap = vals.index(next(v for v in vals if v % 10 == 0))
    else: gap = rng.randint(1, 3)
    want = vals[gap]
    shown = [None if i == gap else v for i, v in enumerate(vals)]
    pic = P.track(shown)
    wrongs = [want + 1, want - 1] if want % 10 else [want - 10, want + 1]
    ans = nums(rng, want, wrongs, k_(level), 1, 50)
    last = gap == 3
    prompt = 'What comes next? Circle the number.' if last else 'Circle the missing number.'
    return mk('pk_next', grade, level, prompt, ans, pic,
              f'Count along the cards: {", ".join("what" if v is None else str(v) for v in shown)}. {"What comes next?" if last else "What is missing?"} Circle the number.',
              dict(v='track'),
              mistakes=f'{want - 1} or {want + 1}: said the number before or after.' + (f' {want - 10}: went back to the start of the 10s.' if want % 10 == 0 else ''),
              say='Say the numbers out loud. Say the next one.' if want % 10 else f'After {want - 1} comes {want}: a new 10.',
              stuck=f'Count on along a floor number track or a hundred square. Reteach: {title} (PK).',
              ell=f'Say the counting words together: "{", ".join(str(v) for v in vals)}".', tier2='Point to each card as you say it.',
              steps=[S('Say the numbers.', ', '.join(str(v) for v in vals[:gap])), S('Say the next number.', want), S(f'Circle {want}.', want)],
              min_h=16)


FN = {'pk_count': count, 'pk_subitize': subitize, 'pk_zero': zero, 'pk_more1': more1, 'pk_less1': less1, 'pk_whole': whole,
      'pk_ten': ten, 'pk_bond10': bond10, 'pk_bond3': bond3, 'pk_finddouble': finddouble, 'pk_makedouble': makedouble,
      'pk_partner': partner, 'pk_pairs': pairs_q, 'pk_match': match, 'pk_shadow': shadow, 'pk_sort': sort_q,
      'pk_sortby': sortby, 'pk_rule': rule, 'pk_set': set_q, 'pk_more': more, 'pk_teen': teen, 'pk_next': nxt}


# ---------------------------------------------------------------- solve: read the picture again
def _unique(flags):
    hits = [i for i, f in enumerate(flags) if f]
    return hits[0] if len(hits) == 1 else -1


def _count(s):
    """what a picture shows: counters in ten frames, else objects not crossed out (any PK picture)."""
    c = P.cells(s)
    if c: return sum(1 for x in c if x != 'g')
    return len(re.findall(r'<g data-obj="[a-z]+"', s)) - len(re.findall(r'<g data-obj="[a-z]+"[^>]*data-x="1"', s))


def _kind(s):
    m = re.search(r'data-obj="([a-z]+)" data-col="([a-z#0-9]*)"', s)
    return (m.group(1), m.group(2)) if m else (None, None)


def solve(it):
    sk = it['skill']
    if sk not in FN: return base.solve(it)
    c, pic, opts = it['calc'], it.get('picture') or '', it['answer']['options']
    val = [P.num_of(o) for o in opts]
    num_index = lambda x: _unique([o == str(x) for o in val])
    v = c['v']
    if v in ('count', 'whole', 'more1', 'less1', 'double', 'cells'):
        return num_index(_count(pic))
    if v == 'gaps':
        return num_index(P.cells(pic).count('g'))
    if v in ('frame', 'plate'):
        return _unique([_count(o) == c['n'] for o in opts])
    if v == 'zero':
        return _unique([_count(o) == 0 for o in opts])
    if v == 'ten':
        return _unique([_count(o) == 10 for o in opts])
    if v == 'domino':
        def dbl(o):
            h = [x.count('data-dot=') for x in re.split(r'data-half="', o)[1:]]
            return len(h) == 2 and h[0] == h[1]
        return _unique([dbl(o) for o in opts])
    if v == 'partner':
        return _unique([_count(o) % 2 == 0 for o in opts])
    if v == 'parity':
        return _unique([o == ('even' if _count(pic) % 2 == 0 else 'odd') for o in val])
    T = [P.tags(o) for o in opts]
    if v == 'match':                     # a card whose 2 things are the same thing in the same color
        return _unique([len(t) == 2 and t[0][:2] == t[1][:2] for t in T])
    if v == 'shadow':                    # a card whose shadow has the outline of the thing next to it
        return _unique([len(t) == 2 and t[1][2] and t[0][0] == t[1][0] for t in T])
    if v == 'only':                      # a hoop with one kind of thing only
        return _unique([len({k for k, _, _ in t}) == 1 for t in T])
    if v == 'not':
        return _unique([_kind(o)[0] != c['kind'] for o in opts])
    if v == 'btn':
        B = [P.btn(o) for o in opts]
        if c['by'] == 'color': return _unique([b['col'] == c['want'] for b in B])
        if c['by'] == 'size': return _unique([b['big'] for b in B])
        return _unique([b['holes'] == 4 for b in B])
    if v == 'rule':
        B = [P.btn(o) for o in opts]
        ok = [(b['col'] == c['val']) if c['by'] == 'col' else b['round'] for b in B]
        return _unique(ok if c['ask'] == 'in' else [not x for x in ok])
    if v == 'set':
        group = {k: g for g, ks in SETS.items() for k in ks}
        if c['ask'] == 'in':             # a set whose things all belong to one group
            return _unique([len({group[k] for k, _, _ in t}) == 1 for t in T])
        ks = [group[_kind(o)[0]] for o in opts]
        return _unique([ks.count(k) == 1 for k in ks])
    if v == 'more':
        n = [_count(o) for o in opts]
        return _unique([x == (max(n) if c['want'] == 'more' else min(n)) for x in n])
    if v == 'track':
        cs = P.cards(pic)
        i0 = next(i for i, x in enumerate(cs) if x is not None)
        gap = cs.index(None)
        known = [(i, x) for i, x in enumerate(cs) if x is not None]
        if any(x - cs[i0] != i - i0 for i, x in known): return -1          # the cards must count on in 1s
        return num_index(cs[i0] + gap - i0)
    raise KeyError(v)
