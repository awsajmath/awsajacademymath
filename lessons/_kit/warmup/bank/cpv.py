"""Counting and Place Value bank: the pilot's generators (items.cpv) behind the bank contract (bank/__init__.py)."""
from .. import items as I

SKILLS = {'howmany': 'How many? / write the number', 'compose': 'parts of a number in a ten frame',
          'moreless': '1, 10, 100 ... more or less', 'compare': 'circle the greater', 'order': 'circle the smallest',
          'seq': 'what comes next in a count', 'numline': 'the number at the arrow', 'partition': 'a missing part',
          'round': 'round to the nearest 10, 100 ...', 'times10': '× 10, 100, 1,000', 'oddone': 'the one that is different'}
REVIEW = {'placevalue': 'PK'}
DOMAIN_NAME = {'placevalue': 'Place value'}
GRADE_REVIEW = {'PK': 'howmany', 'K': 'howmany', 'G1': 'partition', 'G2': 'compare', 'G3': 'moreless', 'G4': 'round', 'G5': 'round'}


def skill_of(title, grade):
    return I.skill_of(title)


def make(skill, grade, level, rng, title=''):
    return I.cpv(skill, grade, level, I.bound_of(title, grade), rng, title)


def review(domain, grade, level, rng):
    sk = GRADE_REVIEW[grade] if rng.random() < .6 else rng.choice(['howmany', 'compare', 'numline'] if grade not in ('PK', 'K') else ['howmany', 'compare'])
    return I.cpv(sk, grade, level, I.bound_of('', grade), rng, '')


def _num(v): return f'{v:,}' if v >= 1000 else str(v)


def solve(it):
    c, sk = it['calc'], it['skill']
    if sk == 'howmany':
        if 'n' in c: return _num(c['n'])
        if 'digits' in c: return _num(int(c['digits']))
        return _num(c['h'] * 100 + c['t'] * 10 + c['o'])
    if sk == 'compose': return _num(c['a'] + c['b'])
    if sk == 'moreless': return _num(c['n'] + (c['d'] if c['more'] else -c['d']))
    if sk in ('compare', 'order'):
        v = max(c['nums']) if c['want'] == 'max' else min(c['nums'])
        return c['nums'].index(v)
    if sk == 'seq':
        a, b, x = c['shown']; return _num(x + (b - a))
    if sk == 'numline': return _num(c['lo'] + c['index'] * (c['hi'] - c['lo']) // c['ticks'])
    if sk == 'partition': return _num(c['n'] - sum(c['shown']))
    if sk == 'round':
        q, r = divmod(c['v'], c['to']); return _num((q + (1 if 2 * r >= c['to'] else 0)) * c['to'])
    if sk == 'times10': return _num(c['a'] * c['m'])
    if sk == 'oddone':
        k = c['kinds']; return next(i for i, x in enumerate(k) if k.count(x) == 1)
    raise KeyError(sk)
