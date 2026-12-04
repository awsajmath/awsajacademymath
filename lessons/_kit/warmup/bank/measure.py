"""measure bank: STUB (placeholder until its owner writes it). Contract: bank/__init__.py.
Lesson questions raise NotImplementedError (the scheduler falls back to the pilot generators, flagged 'fallback');
review() uses the pilot's generic generators."""
from .. import items as I

SKILLS = {}
REVIEW = {'time': 'K', 'length': 'PK'}
DOMAIN_NAME = {'time': 'Time', 'length': 'Length'}


def skill_of(title, grade):
    return 'stub'


def make(skill, grade, level, rng, title=''):
    raise NotImplementedError


def review(domain, grade, level, rng):
    it = I.other(domain, grade, level, rng)
    it['fallback'] = True
    return it


def solve(it):
    raise NotImplementedError
