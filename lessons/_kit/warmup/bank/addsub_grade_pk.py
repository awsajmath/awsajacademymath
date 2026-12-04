"""Addition and Subtraction bank, Pre-K 4 lessons (warmups-all, phase 2). Contract: bank/__init__.py.

The 4 PK lessons (WRM Reception Summer Block 2, CCSS K.OA.A.1 and K.OA.A.2 readiness): Add more, How many did I add,
Take away, How many did I take away. As in the lessons: stories and objects only (no +, − or = signs, no number
sentences), ten frames with red counters first and yellow counters added, First and Now panels, crossed-out objects for
take away and dashed empty circles for the ones taken away. Four-year-olds do not read: every question is a picture to
count and a numeral to circle; the instructional assistant reads each prompt aloud (read_aloud).
Core: numbers within 10 (as the lessons), 3 numerals to circle. Support: within 5, 2 numerals, a ten frame or objects
that show every number.

solve() counts the picture again (objects not crossed out, ten frame cells by kind, the objects in each panel) and
finds that numeral among the options; it never reuses the generator's answer.
Long-term review of PK content stays with bank/addsub.py (this module defines no REVIEW).
"""
from .. import items as I
from . import addsub_grade_pk_pics as P

SKILLS = {
    'pk_addmore': 'add more: a ten frame or objects, first and then more; circle how many now (PK)',
    'pk_howadded': 'how many were added: the yellow counters, or First and Now panels; circle how many (PK)',
    'pk_takeaway': 'take away: objects or counters crossed out; circle how many are left (PK)',
    'pk_howtaken': 'how many were taken away: empty circles, or First and Now panels; circle how many (PK)',
}
TITLES = {'Add more': 'pk_addmore', 'How many did I add': 'pk_howadded', 'Take away': 'pk_takeaway',
          'How many did I take away': 'pk_howtaken'}


def skill_of(title, grade):
    if title in TITLES: return TITLES[title]
    t = title.lower()
    if 'take' in t: return 'pk_howtaken' if 'how many' in t else 'pk_takeaway'
    if 'add' in t: return 'pk_howadded' if 'how many' in t else 'pk_addmore'
    raise NotImplementedError(title)


# ---------------------------------------------------------------- helpers
def S(text, change=''):
    return {'text': text, 'change': str(change)}


def mk(skill, grade, level, prompt, answer, pic, read, calc, mistakes, say, stuck, ell, tier2, steps, unit):
    it = I.item(skill, grade, level, prompt, answer, pic, True, read, mistakes, say, stuck, calc)
    it['teacher'].update(ell=ell, tier2=tier2)
    it['steps'] = steps
    it['min_h_mm'] = P.min_h(pic, unit)
    return it


def num_answer(rng, right, wrongs, k):
    """k numerals to circle: the right one and the first distinct wrong ones (1 to 10), in a random order."""
    opts = [right]
    for w in wrongs:
        if len(opts) == k: break
        if 1 <= w <= 10 and w not in opts: opts.append(w)
    x = 1
    while len(opts) < k:
        if x not in opts: opts.append(x)
        x += 1
    rng.shuffle(opts)
    return {'type': 'circle', 'options': [P.num(o) for o in opts], 'right': opts.index(right)}


def noun(kind, n):
    return P.NOUN[kind][0 if n == 1 else 1]


def counter_pic_unit(form, s=50):
    return 46 if form == 'tf' else (s * 1.18 if form == 'grp' else 44 * 1.18)


# ---------------------------------------------------------------- Add more
def addmore(grade, level, rng):
    sup = level == 'Support'
    n = rng.randint(3, 5) if sup else rng.randint(5, 10)
    a = rng.randint(1, n - 1) if sup else rng.randint(2, n - 1)
    b = n - a
    form = 'tf' if sup and rng.random() < .6 or not sup and rng.random() < .5 else 'grp'
    kind = rng.choice(P.KINDS)
    if form == 'tf':
        pic = P.ten_frame(red=a, yel=b)
        prompt = f'{a} and {b} more. Circle how many now.'
        read = f'First there were {a} red counters. Then {b} more came. How many now? Circle the number.'
    else:
        pic = P.two_groups(kind, a, b)
        prompt = f'{a} {noun(kind, a)}. {b} more. Circle how many now.'
        read = f'First there were {a} {noun(kind, a)}. Then {b} more came. How many now? Circle the number.'
    ans = num_answer(rng, n, [b, n + 1, n - 1, a], 2 if sup else 3)
    return mk('pk_addmore', grade, level, prompt, ans, pic, read, dict(form=form),
              mistakes=f'{b}: counted only the more. {n - 1} or {n + 1}: missed one or counted one twice.',
              say=f'Keep the {a}. Count on: {", ".join(str(a + i) for i in range(1, b + 1))}.',
              stuck=f'Put {a} real counters down. Add {b} more, one at a time. Count them all. Reteach: Add more (PK).',
              ell='Say: "First ___. Then ___ more. Now there are ___ in all." Accept pointing to the numeral.',
              tier2='Real counters on a ten frame: red first, then yellow. Touch each one as you count.',
              steps=[S(f'First there were {a}.', a), S(f'Then {b} more. Count on.', ', '.join(str(a + i) for i in range(1, b + 1))),
                     S(f'Now there are {n} in all. Circle {n}.', n)],
              unit=counter_pic_unit(form))


# ---------------------------------------------------------------- How many did I add
def howadded(grade, level, rng):
    sup = level == 'Support'
    n = rng.randint(3, 5) if sup else rng.randint(4, 10)
    a = rng.randint(1, n - 1)
    b = n - a
    form = 'tf' if sup or rng.random() < .45 else 'panels'
    kind = rng.choice(['cube', 'ball', 'apple', 'duck', 'star'])
    if form == 'tf':
        pic = P.ten_frame(red=a, yel=b)
        prompt = 'Count the yellow. Circle how many were added.'
        read = f'First there were {a} red counters. Now there are {n}. Count the yellow counters. How many were added? Circle the number.'
    else:
        pic = P.panels(kind, a, n, per=3 if n <= 6 else 5)
        prompt = f'First {a}. Now {n}. Circle how many were added.'
        read = f'First there were {a} {noun(kind, a)}. Now there are {n}. How many were added? Circle the number.'
    ans = num_answer(rng, b, [n, a, b + 1, b - 1], 2 if sup else 3)
    return mk('pk_howadded', grade, level, prompt, ans, pic, read, dict(form=form),
              mistakes=f'{n}: counted them all. {a}: counted the first ones.',
              say=f'How many were there first? {a}. Count on to {n}. How many did you count on?',
              stuck=f'Hide {a} cubes under a cloth. Add more until there are {n}. Count the ones you added. Reteach: How many did I add (PK).',
              ell='Say: "First ___. Now ___. ___ were added." Point to the new ones.',
              tier2=f'Show {a} with fingers. Put up more fingers until you have {n}. Count the new fingers.',
              steps=[S(f'First there were {a}.', a), S(f'Now there are {n}. Count on from {a}.', ', '.join(str(a + i) for i in range(1, b + 1))),
                     S(f'{b} were added. Circle {b}.', b)],
              unit=counter_pic_unit(form))


# ---------------------------------------------------------------- Take away
def takeaway(grade, level, rng):
    sup = level == 'Support'
    n = rng.randint(3, 5) if sup else rng.randint(5, 10)
    c = rng.randint(1, n - 1)
    left = n - c
    form = 'grp' if sup or rng.random() < .55 else 'tf'
    kind = rng.choice(['apple', 'cookie', 'fish', 'duck', 'ball'])
    if form == 'tf':
        pic = P.ten_frame(red=n, crossed=c)
        prompt = f'{n} counters. Take away {c}. Circle how many are left.'
        read = f'There are {n} counters. {c} are taken away. How many are left? Circle the number.'
    else:
        pic = P.group(kind, n, s=50, per=5, crossed=c)
        prompt = f'{n} {noun(kind, n)}. Take away {c}. Circle how many are left.'
        read = f'There are {n} {noun(kind, n)}. {c} are taken away. How many are left? Circle the number.'
    ans = num_answer(rng, left, [n, c, left + 1, left - 1], 2 if sup else 3)
    return mk('pk_takeaway', grade, level, prompt, ans, pic, read, dict(form=form),
              mistakes=f'{n}: counted the crossed ones too. {c}: counted the ones taken away.',
              say='Do not count the ones with an X. Count the ones that are left.',
              stuck=f'Put {n} real counters down. Take {c} away and hide them. Count what is left. Reteach: Take away (PK).',
              ell='Say: "First ___. Take away ___. Now there are ___ left." Act it out.',
              tier2=f'Show {n} fingers. Put {c} down. Count the fingers still up.',
              steps=[S(f'First there were {n}.', n), S(f'{c} are taken away.', f'X on {c}'),
                     S(f'Count the ones that are left: {left}. Circle {left}.', left)],
              unit=counter_pic_unit(form))


# ---------------------------------------------------------------- How many did I take away
def howtaken(grade, level, rng):
    sup = level == 'Support'
    n = rng.randint(3, 5) if sup else rng.randint(4, 10)
    m = rng.randint(1, n - 1)
    t = n - m
    form = 'tf' if sup or rng.random() < .45 else 'panels'
    kind = rng.choice(['apple', 'fish', 'duck', 'cookie', 'cube'])
    if form == 'tf':
        pic = P.ten_frame(red=m, empty=t)
        prompt = 'Count the empty circles. Circle how many were taken away.'
        read = f'First there were {n} counters. Now there are {m}. Count the empty circles. How many were taken away? Circle the number.'
    else:
        pic = P.panels(kind, n, m, per=3 if n <= 6 else 5)
        prompt = f'First {n}. Now {m}. Circle how many were taken away.'
        read = f'First there were {n} {noun(kind, n)}. Now there are {m}. How many were taken away? Circle the number.'
    ans = num_answer(rng, t, [m, n, t + 1, t - 1], 2 if sup else 3)
    return mk('pk_howtaken', grade, level, prompt, ans, pic, read, dict(form=form),
              mistakes=f'{m}: counted the ones that are left. {n}: counted the first ones.',
              say=f'First there were {n}. Now there are {m}. How many are gone?',
              stuck=f'Put {n} counters on a ten frame. Take some away to leave {m}. Count the ones you took. Reteach: How many did I take away (PK).',
              ell='Say: "First ___. Now ___. ___ were taken away." Point to the empty places.',
              tier2=f'Show {n} fingers. Put fingers down until {m} are up. Count the fingers you put down.',
              steps=[S(f'First there were {n}.', n), S(f'Now there are {m}.', m),
                     S(f'{t} were taken away. Circle {t}.', t)],
              unit=counter_pic_unit(form))


FN = {'pk_addmore': addmore, 'pk_howadded': howadded, 'pk_takeaway': takeaway, 'pk_howtaken': howtaken}


def make(skill, grade, level, rng, title=''):
    if skill not in FN: raise NotImplementedError(skill)
    return FN[skill](grade, level, rng)


# ---------------------------------------------------------------- solve: count the picture again
def solve(it):
    sk, pic, form = it['skill'], it['picture'], it['calc']['form']
    cl = P.cells(pic)
    if sk == 'pk_addmore':
        v = cl.count('r') + cl.count('y') if form == 'tf' else P.n_kept(pic)
    elif sk == 'pk_howadded':
        if form == 'tf': v = cl.count('y')
        else:
            pc = P.panel_counts(pic); v = pc['now'] - pc['first']
    elif sk == 'pk_takeaway':
        v = cl.count('r') if form == 'tf' else P.n_kept(pic)
    elif sk == 'pk_howtaken':
        if form == 'tf': v = cl.count('e')
        else:
            pc = P.panel_counts(pic); v = pc['first'] - pc['now']
    else:
        raise KeyError(sk)
    nums = [P.num_of(o) for o in it['answer']['options']]
    return nums.index(v) if nums.count(v) == 1 else -1
