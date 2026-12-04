"""Multiplication and Division bank, Grade 1 lessons (warmups-all, phase 2). The contract is in bank/__init__.py.

The base module (muldiv.py) already makes good items for 15 of the 17 G1 lessons (equal groups, arrays, the 2, 5 and
10 times-tables, divide by 2, 5 and 10, doubling and halving, odd and even), so skill_of and make hand those to it.
Two lessons are new here (WRM Year 2 Spring Block 1, CCSS 3.OA.A.1, defs/g1_introduce_the_multiplication_symbol.py and
g1_multiplication_sentences.py):
  mulsymbol    repeated addition written with ×: 5 + 5 + 5 = 3 × 5; which multiplication matches the plates
  mulsentence  a multiplication sentence for equal groups: 4 × 3 = ? from plates; the number of groups; 3 groups of 5
Support: smaller numbers, the plates always drawn, 2 choices. Pictures: muldiv_pics.groups (our own SVG, objects and
plates tagged data-obj and data-grp), so solve() counts the groups and the objects in the picture.
"""
import re

from . import muldiv as base
from . import muldiv_pics as P

SKILLS = {
    'mulsymbol': 'repeated addition as a multiplication (5 + 5 + 5 = 3 × 5); which multiplication matches the plates',
    'mulsentence': 'a multiplication sentence for equal groups: the total, or the number of groups',
}
NEW = {'introduce the multiplication symbol': 'mulsymbol', 'multiplication sentences': 'mulsentence'}
FOOD = ['apple', 'cookie', 'star', 'counter']

mk, S, dig, place, choice, circle_text = base.mk, base.S, base.dig, base.place, base.choice, base.circle_text


def skill_of(title, grade):
    t = title.lower()
    for k, v in NEW.items():
        if k in t: return v
    return base.skill_of(title, grade)


def make(skill, grade, level, rng, title=''):
    if skill == 'mulsymbol': return symbol(grade, level, rng)
    if skill == 'mulsentence': return sentence(grade, level, rng)
    return base.make(skill, grade, level, rng, title)


def _kn(rng, sup, pic=True):
    """k groups of n (k is not n, so k × n and n × k never both appear). Groups of 10 only when nothing is drawn."""
    while True:
        k, n = (rng.randint(2, 4), rng.randint(2, 4)) if sup else (rng.randint(3, 5), rng.choice([2, 3, 4, 5] + ([] if pic else [10])))
        if k != n: return k, n


def _plates(k, n, kind):
    return P.groups([n] * k, kind)


# ---------------------------------------------------------------- introduce the multiplication symbol
def symbol(grade, level, rng):
    sup = level == 'Support'
    v = rng.random()
    k, n = _kn(rng, sup, pic=sup or v < .35)
    kind = rng.choice(FOOD)
    many = P.NOUN[kind][1]
    add = ' + '.join([str(n)] * k)
    if sup and v < .5 or not sup and v < .35:
        right = f'{k} × {n}'
        wrong = [f'{k} + {n}'] if sup else [f'{k} + {n}', f'{n} × {n}']
        opts, ri = place(rng, right, wrong)
        return mk('mulsymbol', grade, level, 'Which matches the picture?', circle_text(opts, ri), _plates(k, n, kind),
                  read=f'{k} plates. {n} {many} on each plate. Which matches the picture? ' + ', '.join(opts).replace('×', 'times').replace('+', 'plus'),
                  mistakes=f'{k} + {n}: added the plates and the {many}.' + ('' if sup else f' {n} × {n}: used the number on a plate twice.'),
                  say=f'× means groups of. {k} groups of {n} is {k} × {n}.',
                  stuck=f'Point to each plate: "1 group, 2 groups ... {k} groups." Then count one plate: {n}. Say "{k} groups of {n}" (equal groups).',
                  ell='Say "groups of" and point to the × sign. Students point and echo.',
                  steps=[('Count the groups (plates).', f'{k} groups'), ('Count one group.', f'{n} in each'),
                         (f'{k} groups of {n} is {k} × {n}.', right)],
                  calc=dict(v='matchpic', opts=opts), focus=True)
    if v < .75:
        it = mk('mulsymbol', grade, level, f'{add} = ? × {n}', dig(k), _plates(k, n, kind) if sup else '',
                read=f'{add.replace("+", "plus")} equals what times {n}?',
                mistakes=f'{n}: wrote the number in each group. {k * n}: wrote the total.',
                say=f'How many {n}s are added? That is the number of groups.',
                stuck=f'Touch each {n} in the addition and count them (equal groups: {k} groups of {n}).',
                ell=f'Say "{k} groups of {n}". Students count the {n}s on their fingers.',
                steps=[(f'Count the {n}s in the addition.', f'{k} of them'), (f'{k} groups of {n}.', f'{k} × {n}'), ('The missing number is ' + str(k) + '.', k)],
                calc=dict(v='addgroups', add=add), focus=sup)
        return it
    if sup:
        return mk('mulsymbol', grade, level, f'{add} = {k} × {n} =', dig(k * n), _plates(k, n, kind),
                  read=f'{add.replace("+", "plus")} equals {k} times {n}. What is the total?',
                  mistakes=f'{k + n}: added {k} and {n}. {k * n - n}: missed a group.',
                  say=f'{k} × {n} is {k} groups of {n}. Count in {n}s.', stuck=f'Count each plate, then count on in {n}s (equal groups).',
                  steps=[(f'{k} × {n} is {k} groups of {n}.', add), (f'Count in {n}s.', ', '.join(str(n * i) for i in range(1, k + 1))),
                         (f'{k} × {n} = {k * n}.', k * n)],
                  calc=dict(v='pic_total', k=k, n=n), focus=True)
    right = add
    wrong = [' + '.join([str(n)] * (k + 1)), f'{k} + {n}']
    opts, ri = place(rng, right, wrong)
    return mk('mulsymbol', grade, level, f'{k} × {n} is the same as', choice(opts, ri),
              read=f'{k} times {n} is the same as which addition?',
              mistakes=f'{wrong[0]}: one {n} too many ({k + 1} groups). {k} + {n}: added the 2 numbers.',
              say=f'{k} × {n}: {k} groups of {n}. Add {n}, {k} times.',
              stuck=f'Draw {k} circles with {n} dots in each. Write the addition under them (equal groups).',
              steps=[(f'{k} × {n} is {k} groups of {n}.', ''), (f'Add {n}, {k} times.', add)],
              calc=dict(v='samesum', k=k, n=n, opts=opts), focus=False)


# ---------------------------------------------------------------- multiplication sentences
def sentence(grade, level, rng):
    sup = level == 'Support'
    k, n = _kn(rng, sup)
    kind = rng.choice(FOOD)
    one, many = P.NOUN[kind]
    v = rng.random()
    if v < (.6 if sup else .45):
        return mk('mulsentence', grade, level, f'{k} × {n} =', dig(k * n), _plates(k, n, kind),
                  read=f'{k} plates of {n} {many}. {k} times {n} equals what?',
                  mistakes=f'{k + n}: added the groups and the number in a group. {k * n - n} or {k * n + n}: missed or counted a group twice.',
                  say=f'{k} groups of {n}. Count in {n}s.', stuck=f'Touch each plate and count on in {n}s (equal groups).',
                  ell=f'Say "{k} groups of {n} is ..." and point to each plate.',
                  steps=[('Count the groups.', f'{k} groups'), ('Count one group.', f'{n} in each'),
                         (f'Count in {n}s.', ', '.join(str(n * i) for i in range(1, k + 1))), (f'{k} × {n} = {k * n}.', k * n)],
                  calc=dict(v='pic_total', k=k, n=n))
    if v < (1 if sup else .75):
        return mk('mulsentence', grade, level, f'? × {n} = {k * n}', dig(k), _plates(k, n, kind),
                  read=f'What times {n} equals {k * n}? Count the plates.',
                  mistakes=f'{n}: wrote the number on a plate. {k * n}: wrote the total.',
                  say='The first number is the number of groups. Count the plates.', stuck='Touch each plate and count: 1 group, 2 groups ... (equal groups).',
                  ell='Say "groups" and point to each plate.',
                  steps=[('Count the plates: the groups.', f'{k} groups'), (f'{n} on each plate.', n), (f'{k} × {n} = {k * n}.', k)],
                  calc=dict(v='pic_groups', n=n))
    k, n = _kn(rng, sup, pic=False)
    return mk('mulsentence', grade, level, f'{k} groups of {n}. {k} × {n} =', dig(k * n),
              read=f'{k} groups of {n}. {k} times {n} equals what?',
              mistakes=f'{k + n}: added. {k * n - n}: one group short.', say=f'{k} groups of {n}: count in {n}s {k} times.',
              stuck=f'Draw {k} circles with {n} dots in each. Count in {n}s (equal groups).',
              steps=[(f'{k} groups of {n}.', ' + '.join([str(n)] * k)), (f'Count in {n}s.', ', '.join(str(n * i) for i in range(1, k + 1))),
                     (f'{k} × {n} = {k * n}.', k * n)],
              calc=dict(v='groupsof'), focus=False)


# ---------------------------------------------------------------- solve: from the picture and the words, not the generator
def _groups(pic):
    cs = base.grp_counts(pic)
    assert cs and len(set(cs)) == 1, 'groups not equal'
    return len(cs), cs[0]


def solve(it):
    c, a, pic = it['calc'], it['answer'], it.get('picture') or ''
    v = c.get('v')
    if it.get('skill') not in SKILLS: return base.solve(it)
    if v == 'matchpic':
        k, n = _groups(pic)
        ok = [i for i, o in enumerate(c['opts']) if re.fullmatch(rf'{k} × {n}', o)]
        return ok[0] if len(ok) == 1 else -1
    if v == 'addgroups':
        terms = [int(x) for x in c['add'].split(' + ')]
        m = re.fullmatch(r'([\d + ]+) = \? × (\d+)', it['prompt'])
        assert m and set(terms) == {int(m.group(2))}
        if pic: assert _groups(pic) == (len(terms), terms[0])
        return str(len(terms))
    if v == 'pic_total':
        k, n = _groups(pic)
        m = re.search(r'(\d+) × (\d+) =$', it['prompt'])
        assert (int(m.group(1)), int(m.group(2))) == (k, n)
        return base._num(base.n_obj(pic))
    if v == 'pic_each':
        k, n = _groups(pic)
        return str(base.n_obj(pic) // k)
    if v == 'pic_groups':
        k, n = _groups(pic)
        m = re.fullmatch(r'\? × (\d+) = (\d+)', it['prompt'])
        assert int(m.group(1)) == n and int(m.group(2)) == base.n_obj(pic)
        return str(k)
    if v == 'samesum':
        k, n = c['k'], c['n']
        ok = [i for i, o in enumerate(a['options']) if o.split(' + ') == [str(n)] * k]
        return ok[0] if len(ok) == 1 else -1
    if v == 'groupsof':
        m = re.fullmatch(r'(\d+) groups of (\d+)\. (\d+) × (\d+) =', it['prompt'])
        a1, b1, a2, b2 = map(int, m.groups())
        assert (a1, b1) == (a2, b2)
        return str(sum([b1] * a1))
    return base.solve(it)
