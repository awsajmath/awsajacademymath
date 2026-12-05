"""Fractions bank, Kindergarten lessons (warmups-all, Phase 2, per-grade module). Contract: bank/__init__.py.

The 8 K lessons (lessons/_kit/defs/k_*.py): recognize and find a half, and a quarter, of an object or a shape (2 or 4
EQUAL parts; one of them shaded) and of a quantity (shared into 2 or 4 equal groups; how many in one group).
Kindergarten children barely read: the picture carries the question, the words are few, and the instructional
assistant reads each one aloud. Core has 3 pictures to choose from (or loose objects to share); Support has 2 (or
the objects already shared onto plates) and smaller amounts.

Every choice of one question is the same shape at the same size, so the parts can be compared. Pictures are our own
(addsub_grade_k_pics.py cut_shape and row, muldiv_pics.py plates). solve() measures the drawn parts (their areas) or
counts the objects on each plate, and works the answer out again.
"""
import re

from .. import items as I
from . import addsub_grade_k_pics as KP
from . import muldiv_pics as MP

SKILLS = {
    'k_rechalfshape': 'circle the shape cut in half (2 equal parts)',
    'k_findhalfshape': 'circle the shape with half shaded',
    'k_recquartershape': 'circle the shape cut into quarters (4 equal parts)',
    'k_findquartershape': 'circle the shape with a quarter shaded',
    'k_rechalfqty': 'circle the plates that show a half (2 equal groups)',
    'k_findhalfqty': 'half of an amount (share into 2 equal groups)',
    'k_recquarterqty': 'circle the plates that show quarters (4 equal groups)',
    'k_findquarterqty': 'a quarter of an amount (share into 4 equal groups)',
}
TITLES = {'recognize a half of an object or a shape': 'k_rechalfshape', 'recognise a half of an object or a shape': 'k_rechalfshape',
          'find a half of an object or a shape': 'k_findhalfshape',
          'recognise a quarter of an object or a shape': 'k_recquartershape', 'recognize a quarter of an object or a shape': 'k_recquartershape',
          'find a quarter of an object or a shape': 'k_findquartershape',
          'recognise a half of a quantity': 'k_rechalfqty', 'recognize a half of a quantity': 'k_rechalfqty',
          'find a half of a quantity': 'k_findhalfqty',
          'recognise a quarter of a quantity': 'k_recquarterqty', 'recognize a quarter of a quantity': 'k_recquarterqty',
          'find a quarter of a quantity': 'k_findquarterqty'}
READ = 'The instructional assistant reads the question aloud and points to each picture.'
KINDS = ['apple', 'cookie', 'star']


def skill_of(title, grade):
    t = title.lower().strip()
    if t in TITLES: return TITLES[t]
    raise NotImplementedError(f'fdp K: {title!r}')


def S(text, change=''): return {'text': text, 'change': str(change)}


def mk(skill, level, prompt, answer, pic='', read=None, mistakes='', say='', stuck='', ell='', tier2='', calc=None, steps=None, min_h=None):
    it = I.item(skill, 'K', level, prompt, answer, pic, bool(pic), read or prompt, mistakes, say, stuck, calc)
    it['teacher'].update(ell=READ + ' ' + ell, tier2=tier2 or 'Fold paper shapes, or share real objects onto plates, then answer.')
    it['steps'] = steps or []
    if pic: it['min_h_mm'] = KP.minh(pic) if 'data-minh' in pic else (min_h or 24)
    elif min_h: it['min_h_mm'] = min_h
    return it


def circle(opts, right):
    return {'type': 'circle', 'options': opts, 'right': right}


def place(rng, opts, right=0):
    order = list(range(len(opts))); rng.shuffle(order)
    return [opts[i] for i in order], order.index(right)


def obj_minh(svg_s, s):
    m = re.search(r'viewBox="[-0-9.]+ [-0-9.]+ [0-9.]+ ([0-9.]+)"', svg_s)
    return int(max(16, min(40, round(5 * float(m.group(1)) / s)))) if m else 24


# ---------------------------------------------------------------- halves and quarters of a shape
def shapes(skill, level, rng):
    s = level == 'Support'
    d = 2 if 'half' in skill else 4
    find = skill.startswith('k_find')
    kind = rng.choice(['rect', 'square', 'circle'] if d == 2 else ['rect', 'square'])
    k = 1 if find else 0
    W, H = (150, 100) if kind == 'rect' else (110, 110)
    right = KP.cut_shape(kind, d, k, True, W, H)
    wrong = [KP.cut_shape(kind, d, k, False, W, H)]                     # the same number of parts, not equal
    if not s:
        other = 4 if d == 2 else 2
        if kind == 'circle' and other == 4: other_pic = KP.cut_shape(kind, 4, k, True, W, H)
        else: other_pic = KP.cut_shape(kind, other, k, True, W, H)
        wrong.append(other_pic)                                        # equal parts, but the wrong number of them
    opts, r = place(rng, [right] + wrong)
    word = 'half' if d == 2 else 'a quarter'
    parts = 'halves' if d == 2 else 'quarters'
    prompt = (('Circle the one half shaded.' if d == 2 else 'Circle the one with a quarter shaded.') if find else f'Circle the {"shape cut in half" if d == 2 else "shape cut into quarters"}.')
    read = (f'Circle the shape with {word} shaded: 1 of {d} equal parts.' if find else
            f'Circle the shape cut into {parts}: {d} equal parts.')
    return mk(skill, level, prompt, circle(opts, r), '', read=read,
              mistakes=f'{d} parts that are not the same size: {parts} must be equal.' + ('' if s else f' {2 if d == 4 else 4} parts: counted the parts wrong.'),
              say=f'{parts.capitalize()}: {d} equal parts. Are the parts the same size?',
              stuck='Cut out paper shapes and fold them. Do the parts match?', ell=f'Say "equal: the same size". Point to each part. Say "{parts}".',
              calc=dict(v='cut', d=d, k=k), min_h=26 if s else 30,
              steps=[S(f'{parts.capitalize()}: {d} equal parts.', d), S('Count the parts. Are they the same size?'),
                     S(f'Circle {word} shaded.' if find else f'Circle the shape cut into {parts}.')])


# ---------------------------------------------------------------- halves and quarters of a quantity
def plates(sizes, kind):
    return MP.groups(sizes, kind, s=40, cell=(2, max(1, -(-max(sizes) // 2))), frame=True)


def rec_qty(skill, level, rng):
    s = level == 'Support'
    d = 2 if 'half' in skill else 4
    kind = rng.choice(KINDS)
    if d == 2:
        q = rng.randint(2, 3) if s else rng.randint(2, 5)
        right = [q, q]; wrong = [[q - 1, q + 1]]
        if not s: wrong.append([q, q + 1] if rng.random() < .5 else [q + 1, q - 1 if q > 2 else q + 2])
    else:
        q = rng.choice([1, 2]) if not s else 2
        right = [q] * 4
        wrong = [[q + 1, q, q, q - 1] if q > 1 else [2, 1, 1, 0]]
        if not s: wrong.append([2 * q, 2 * q])
    sets = [right] + [w for w in wrong if sorted(w) != sorted(right)]
    opts, r = place(rng, [plates(x, kind) for x in sets])
    parts = 'halves' if d == 2 else 'quarters'
    return mk(skill, level, f'Circle the {parts}.', circle(opts, r), '',
              read=f'Circle the picture where the {KP.NOUN[kind][1]} are shared into {d} equal groups: {parts}.',
              mistakes='Picked plates that do not have the same number.' + ('' if s else f' Or the wrong number of plates ({2 if d == 4 else 4} and {d}).'),
              say=f'{parts.capitalize()}: {d} plates with the same number on each. Count each plate.',
              stuck=f'Share real counters onto {d} plates, one at a time, until all are shared.',
              ell=f'Say "same" and "equal". Count each plate with the student.',
              calc=dict(v='plates', d=d), min_h=max(obj_minh(o, 44) for o in opts),
              steps=[S('Count the plates.', d), S('Count each plate. Are they the same?'), S(f'Circle the {parts}.')])


def find_qty(skill, level, rng):
    s = level == 'Support'
    d = 2 if 'half' in skill else 4
    kind = rng.choice(KINDS)
    q = (rng.randint(1, 3) if s else rng.randint(2, 5)) if d == 2 else (rng.choice([1, 2]) if s else 2)
    n = d * q
    word = 'Half' if d == 2 else 'A quarter'
    if s:
        pic = MP.groups([q] * d, kind, s=40)
        calc, mh = dict(v='shared', d=d), obj_minh(pic, 40)
        read = f'{n} {KP.NOUN[kind][1]} are shared into {d} equal groups. {word} of {n} is how many?'
    else:
        pic = KP.row(n, kind, s=44)
        calc, mh = dict(v='loose', d=d), None
        read = f'Share {n} {KP.NOUN[kind][1]} into {d} equal groups. {word} of {n} is how many?'
    it = mk(skill, level, f'{word} of {n} =', I._digits(q), pic, read=read,
            mistakes=f'{n}: counted them all. {n - 2 if d == 2 else n // 2}: {"took away 2" if d == 2 else "found half, not a quarter"}.',
            say=f'Share them into {d} equal groups. How many in 1 group?', stuck=f'Deal real counters onto {d} plates: one each, again and again.',
            ell=f'Act it out: "share", "equal". Count 1 group.', calc=calc,
            steps=[S(f'Share {n} into {d} equal groups.', f'{n} into {d}'), S('Count 1 group.', q), S(f'{word} of {n} is {q}.', q)])
    if mh: it['min_h_mm'] = mh
    return it


MAKERS = {'k_rechalfshape': shapes, 'k_findhalfshape': shapes, 'k_recquartershape': shapes, 'k_findquartershape': shapes,
          'k_rechalfqty': rec_qty, 'k_recquarterqty': rec_qty, 'k_findhalfqty': find_qty, 'k_findquarterqty': find_qty}


def make(skill, grade, level, rng, title=''):
    if skill not in MAKERS: raise NotImplementedError(f'fdp K skill {skill}')
    return MAKERS[skill](skill, level, rng)


# ---------------------------------------------------------------- solve: measure the parts, count the plates
def _plates(o):
    return [len(re.findall(r'data-obj="', p)) for p in re.split(r'data-grp="', o)[1:]]


def solve(it):
    c, a, pic = it['calc'], it['answer'], it.get('picture', '') or ''
    v = c['v']
    if v == 'cut':
        good = []
        for i, o in enumerate(a['options']):
            ps = KP.parts_of(o)
            if len(ps) == c['d'] and KP.equal_parts(ps) and sum(sh for sh, _ in ps) == c['k']: good.append(i)
        if len(good) != 1: raise ValueError(f'{len(good)} options fit')
        return good[0]
    if v == 'plates':
        good = [i for i, o in enumerate(a['options']) if len(_plates(o)) == c['d'] and len(set(_plates(o))) == 1]
        if len(good) != 1: raise ValueError(f'{len(good)} options fit')
        return good[0]
    if v == 'shared':
        g = _plates(pic)
        if len(g) != c['d'] or len(set(g)) != 1: raise ValueError('not shared equally')
        return str(g[0])
    if v == 'loose':
        n = KP.count(pic)
        if n % c['d']: raise ValueError('does not share equally')
        return str(n // c['d'])
    raise KeyError(v)
