"""Multiplication and Division bank, Kindergarten lessons (warmups-all, Phase 2, per-grade module). Contract:
bank/__init__.py.

The 9 K lessons (lessons/_kit/defs/k_*.py): add equal groups (count in 2s, 5s and 10s), recognize equal groups,
make arrays, make equal groups by grouping and by sharing, count in 10s to 50 and back, make doubles, near doubles,
and related facts (the 4 facts of a fact family). Five of them use the base bank's own questions (muldiv.py: equal
groups on plates, circle the equal groups, arrays, sharing onto plates, circling groups), called here with
Kindergarten numbers (within 10 on Support, up to 20 on Core; the 5s and 10s lesson to 30). Count in 10s, make
doubles, near doubles and related facts are new skills here.

Kindergarten children barely read: the picture carries the question, the words are few, and the instructional
assistant reads each one aloud. solve() works the answer out again from the picture (objects, groups, plates, rows
and frames are tagged in the SVG) and item['calc'], with the base bank's solve for the base questions.
"""
import re

from . import muldiv as base
from . import muldiv_pics as MP
from . import addsub_grade_k_pics as KP

SKILLS = {
    'k_addgroups': 'add equal groups: 2 + 2 + 2 (count in 2s, 5s or 10s)',
    'k_equalgroups': 'circle the equal groups; how many in all?',
    'k_arrays': 'an array: how many counters? how many rows?',
    'k_grouping': 'circle groups of 2 (or 3): how many groups?',
    'k_sharing': 'share onto plates: how many on each plate?',
    'k_count10': 'count in 10s to 50 and back (ten frames, number tracks)',
    'k_makedouble': 'make a double: the same again, how many in all?',
    'k_neardouble': 'near doubles: double 3 is 6, so 3 + 4 is 1 more',
    'k_related': 'related facts: 2 add and 2 subtract facts for 2 parts and a whole',
}
TITLES = {'Add equal groups': 'k_addgroups', 'Recognise equal groups': 'k_equalgroups', 'Recognize equal groups': 'k_equalgroups',
          'Make arrays': 'k_arrays', 'Make equal groups - grouping': 'k_grouping', 'Make equal groups - sharing': 'k_sharing',
          'Count in 10s': 'k_count10', 'Make doubles': 'k_makedouble', 'Near doubles': 'k_neardouble', 'Related facts': 'k_related'}
FOOD = ['apple', 'cookie', 'star']
MINUS, NBSP = '−', ' '
READ = 'The instructional assistant reads the question aloud and points to the picture.'


def skill_of(title, grade):
    if title in TITLES: return TITLES[title]
    raise NotImplementedError(f'muldiv K: {title!r}')


def ns(t): return t.replace(' ', NBSP)


def obj_minh(svg_s, s=38):
    """objects-only drawings (plates, arrays, frames): the print height that keeps each object about 5 mm across
    (the base's rule is for labels, which these drawings do not have)."""
    m = re.search(r'viewBox="[-0-9.]+ [-0-9.]+ [0-9.]+ ([0-9.]+)"', svg_s)
    return int(max(16, min(45, round(5 * float(m.group(1)) / s)))) if m else 24


def _k(it, skill, read=None):
    """a base item made ours: the K skill name, read aloud, Kindergarten wording for the instructional assistant."""
    it['skill'] = skill
    if read: it['read_aloud'] = read
    it['teacher']['ell'] = READ + ' ' + (it['teacher'].get('ell') or '')
    pic, opts = it.get('picture') or '', it['answer'].get('options') or []
    if pic and '<text' not in pic: it['min_h_mm'] = obj_minh(pic)
    elif opts and all(str(o).lstrip().startswith('<svg') for o in opts):
        it['min_h_mm'] = max(obj_minh(o, 44) for o in opts)
    return it


def mk(skill, level, prompt, answer, pic='', read=None, calc=None, min_h=False, **kw):
    it = base.mk(skill, 'K', level, prompt, answer, pic, read=read, calc=calc, **kw)
    it['teacher']['ell'] = READ + ' ' + it['teacher']['ell']
    if pic and 'data-minh' in pic: it['min_h_mm'] = KP.minh(pic)
    elif pic and min_h: it['min_h_mm'] = obj_minh(pic, 40)
    return it


# ---------------------------------------------------------------- the base's questions, with K numbers
def addgroups(skill, level, rng):
    s = level == 'Support'
    n = 2 if s else rng.choice([2, 2, 5, 10])
    k = rng.randint(2, 4) if n == 2 else rng.randint(2, 3)
    if s and rng.random() < .4: n, k = 3, rng.randint(2, 3)
    prompt = ns(' + '.join([str(n)] * k) + ' =')
    if n == 10:
        it = base._frames_count('K', level, s, rng, 10, k, skill)
        it['prompt'] = prompt
    else:
        it = base._groups_count('K', level, s, rng, k, n, rng.choice(FOOD), prompt=prompt, skill=skill)
    return _k(it, skill, read=f'{k} groups of {n}. Add the groups: ' + ' plus '.join([str(n)] * k) + '. Count in ' + str(n) + 's.')


def equalgroups(skill, level, rng):
    s = level == 'Support'
    if rng.random() < .65:
        it = base._circle_equal('K', level, s, rng, rng.choice(FOOD), skill=skill)
        return _k(it, skill, read='Look at the plates. Circle the picture where every plate has the same number.')
    k, n = (2, rng.randint(2, 3)) if s else (rng.randint(2, 3), rng.randint(2, 4))
    it = base._groups_count('K', level, s, rng, k, n, rng.choice(FOOD), skill=skill)
    return _k(it, skill, read=f'{k} equal groups. How many in all?')


def arrays(skill, level, rng):
    s = level == 'Support'
    r, c = (2, rng.randint(2, 3)) if s else (rng.randint(2, 3), rng.randint(2, 5))
    if not s and rng.random() < .35:
        it = mk(skill, level, 'How many rows?', base.dig(r), MP.array(r, c),
                read='An array has rows. A row goes across. How many rows?',
                mistakes=f'{c}: counted the counters in a row (or the columns).', say='A row goes across, like a line of children.',
                stuck='Run a finger along each row and count the rows.', steps=[('A row goes across.', '→'), ('Count the rows.', r)],
                calc=dict(v='linkarr'))
        return it
    it = base._array_count('K', level, s, rng, r, c, skill)
    return _k(it, skill, read=f'{r} rows of {c}. How many counters?')


def grouping(skill, level, rng):
    s = level == 'Support'
    g = 2 if s else rng.choice([2, 2, 3])
    q = rng.randint(2, 3) if s else rng.randint(2, 4 if g == 2 else 3)
    n = g * q
    pic = base._loose_svg(n, g)
    it = mk(skill, level, f'Circle groups of {g}. How many groups?', base.dig(q), pic,
            read=f'Circle groups of {g}. How many groups?',
            mistakes=f'{g}: wrote the group size. {n}: counted the counters.', say=f'Circle {g}, then {g} more, until none are left.',
            stuck=f'Move real counters into groups of {g}. Count the groups.',
            steps=[(f'Circle {g} at a time.', f'groups of {g}'), ('Count the circles.', f'{q} groups')], calc=dict(v='group', g=g))
    it['min_h_mm'] = obj_minh(pic)
    return it


def sharing(skill, level, rng):
    s = level == 'Support'
    k = 2 if s else rng.randint(2, 3)
    q = rng.randint(2, 3) if s else rng.randint(2, 4)
    n = k * q
    return mk(skill, level, 'How many on each plate?', base.dig(q), MP.share(n, k),
              read=f'Share {n} counters onto {k} plates. Give one to each plate, again and again. How many on each plate?',
              mistakes=f'{k}: wrote the number of plates. {n}: counted all the counters.', say='Give 1 to each plate, then again, until none are left.',
              stuck=f'Deal real counters onto {k} plates: one each, again and again.',
              steps=[(f'{k} plates.', k), ('Give 1 to each plate, again and again.', n), (f'Each plate gets {q}.', q)], calc=dict(v='share'),
              min_h=True)


# ---------------------------------------------------------------- new K skills
def count10(skill, level, rng):
    s = level == 'Support'
    v = rng.random()
    if s and v < .5 or not s and v < .3:
        k = rng.randint(2, 3) if s else rng.randint(2, 5)
        it = base._frames_count('K', level, s, rng, 10, k, skill)
        return _k(it, skill, read='Each ten frame is full: 10. Count in 10s. How many counters?')
    back = not s and v < .7
    if back:
        top = rng.randint(4, 5) * 10
        cells = [str(top - 10 * i) for i in range(3)] + ['']
        shown = [top, top - 10, top - 20]
        read = f'Count back in 10s. {top}, {top - 10}, {top - 20}. What comes next?'
    else:
        st = 10 * (rng.randint(1, 2) if not s else 1)
        cells = [str(st + 10 * i) for i in range(3)] + ['']
        shown = [st, st + 10, st + 20]
        read = f'Count in 10s. {st}, {st + 10}, {st + 20}. What comes next?'
    nxt = shown[2] + (shown[1] - shown[0])
    return mk(skill, level, 'Count back in 10s.' if back else 'Count in 10s.', base.dig(nxt), MP.track(cells), read=read,
              mistakes=f'{shown[2] + (1 if not back else -1)}: counted in 1s. {shown[2]}: copied the last number.',
              say='Each jump is 10: the tens digit goes ' + ('down 1.' if back else 'up 1.'), stuck='Count the full ten frames or bead string in 10s together.',
              steps=[('Each step is 10.', '−10' if back else '+10'), ('The next number.', nxt)], calc=dict(v='seq', shown=shown))


def makedouble(skill, level, rng):
    s = level == 'Support'
    n = rng.randint(1, 3) if s else rng.randint(2, 5)
    pic = KP.five_frames(n, 0)
    return mk(skill, level, 'Same again. How many in all?', base.dig(2 * n), pic,
              read=f'{n} counters on the top frame. Make the same again on the bottom frame. How many in all?',
              mistakes=f'{n}: did not double. {n + 1}: added 1, not {n}.', say=f'Draw {n} on the empty frame. Count them all.',
              stuck=f'Put {n} counters on the top frame and {n} on the bottom. Count all.',
              steps=[('Count the top frame.', n), ('Make the same again.', f'{n} and {n}'), ('Count them all.', f'{n} + {n} = {2 * n}')],
              calc=dict(v='kdouble'))


def neardouble(skill, level, rng):
    s = level == 'Support'
    n = rng.randint(1, 3) if s else rng.randint(2, 5)
    if s:
        pic = KP.two_rows(n, n + 1, 'red', 'yellow', s=42, labels=False)
        return mk(skill, level, ns(f'{n} + {n + 1} ='), base.dig(2 * n + 1), pic,
                  read=f'{n} plus {n + 1}. That is double {n} and 1 more. How many in all?',
                  mistakes=f'{2 * n}: forgot the 1 more. {2 * n + 2}: doubled {n + 1}.', say=f'Double {n} is {2 * n}. 1 more is {2 * n + 1}.',
                  stuck='Match the 2 rows. Count the pairs, then the 1 extra.', calc=dict(v='kall'),
                  steps=[(f'Double {n}.', f'{n} + {n} = {2 * n}'), ('1 more.', f'{2 * n} + 1 = {2 * n + 1}')])
    first = rng.random() < .5
    a, b = (n, n + 1) if first else (n + 1, n)
    return mk(skill, level, ns(f'Double {n} is {2 * n}.') + ' ' + ns(f'{a} + {b} ='), base.dig(2 * n + 1), '',
              read=f'Double {n} is {2 * n}. So {a} plus {b} equals what?',
              mistakes=f'{2 * n}: forgot the 1 more. {2 * n + 2}: 1 too many.', say=f'{a} + {b} is double {n} and 1 more.',
              stuck=f'Show {n} fingers on each hand, then 1 more.', calc=dict(v='near', a=a, b=b, n=n),
              steps=[(f'Double {n}.', f'{n} + {n} = {2 * n}'), ('1 more.', f'{2 * n} + 1 = {2 * n + 1}')])


def related(skill, level, rng):
    s = level == 'Support'
    w = rng.randint(3, 6) if s else rng.randint(6, 14)
    a = rng.randint(1, min(w - 1, 9)); b = w - a
    if b > 9: a, b = w - 9, 9
    if s:
        pic = KP.part_whole(w, a, b)
        if rng.random() < .5: prompt, r, read = ns(f'{w} {MINUS} {a} ='), b, f'{w} minus {a} equals what? Use the model.'
        else: prompt, r, read = ns(f'{b} + {a} ='), w, f'{b} plus {a} equals what? Use the model.'
        return mk(skill, level, prompt, base.dig(r), pic, read=read,
                  mistakes=f'{w + a}: added for a subtraction.' if r == b else f'{w - a}: took away.', say='The 3 numbers of the model make all the facts.',
                  stuck='Cover one part of the model with a finger.', calc=dict(v='kfact', expr=prompt),
                  steps=[('The whole and the parts.', f'{w}: {a} and {b}'), ('The fact.', f'{prompt.replace(NBSP, " ")} {r}')])
    kind = rng.choice(['sub_b', 'sub_a', 'swap'])
    if kind == 'swap': q, r = f'{b} + {a} =', w
    elif kind == 'sub_b': q, r = f'{w} {MINUS} {b} =', a
    else: q, r = f'{w} {MINUS} {a} =', b
    prompt = ns(f'{a} + {b} = {w}.') + ' ' + ns(q)
    return mk(skill, level, prompt, base.dig(r), '', read=f'{a} plus {b} is {w}. ' + q.replace('+', 'plus').replace(MINUS, 'minus').replace('=', 'equals what?'),
              mistakes=f'{w}: wrote the whole. {w + a}: added.', say='Same 3 numbers: 2 parts and a whole. The whole comes first in a subtraction.',
              stuck='Part-whole model or ten frames: cover a part.', calc=dict(v='kfact', expr=q, fact=[a, b, w]),
              steps=[('The fact family.', f'{a}, {b}, {w}'), ('The related fact.', f'{q} {r}')])


MAKERS = {'k_addgroups': addgroups, 'k_equalgroups': equalgroups, 'k_arrays': arrays, 'k_grouping': grouping,
          'k_sharing': sharing, 'k_count10': count10, 'k_makedouble': makedouble, 'k_neardouble': neardouble,
          'k_related': related}


def make(skill, grade, level, rng, title=''):
    if skill not in MAKERS: raise NotImplementedError(f'muldiv K skill {skill}')
    return MAKERS[skill](skill, level, rng)


# ---------------------------------------------------------------- solve
def solve(it):
    c, pic = it['calc'], it.get('picture', '') or ''
    v = c['v']
    if v == 'kdouble':
        top = len(re.findall(r'data-frame="0"', pic))
        if len(re.findall(r'data-frame="1"', pic)): raise ValueError('the bottom frame is not empty')
        return str(2 * top)
    if v == 'kall': return str(KP.count(pic))
    if v == 'near':
        if c['a'] + c['b'] != 2 * c['n'] + 1 or abs(c['a'] - c['b']) != 1: raise ValueError('not a near double')
        return str(c['n'] + c['n'] + 1)
    if v == 'kfact':
        m = re.fullmatch(r'(\d+) ([+−]) (\d+) =', c['expr'].replace(NBSP, ' '))
        x, op, y = int(m.group(1)), m.group(2), int(m.group(3))
        r = x + y if op == '+' else x - y
        if c.get('fact'):
            a, b, w = c['fact']
            if a + b != w or sorted([x, y, r]) != sorted([a, b, w]): raise ValueError('not a related fact')
        if pic:
            whole, parts = KP.pw_values(pic)
            if sorted([x, y, r]) != sorted([int(whole)] + [int(p) for p in parts]): raise ValueError('not the model\'s numbers')
        return str(r)
    if v == 'count':                                         # equal groups to add: the groups must be equal
        g = [len(re.findall(r'data-obj="', p)) for p in re.split(r'data-grp="', pic)[1:]]
        if g and len(set(g)) != 1: raise ValueError('the groups are not equal')
    return base.solve(it)
