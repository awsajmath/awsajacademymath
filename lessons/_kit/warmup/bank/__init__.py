"""Item banks: one module per strand, each written by ONE owner (warmups-all, Tim 4 Dec). The scheduler asks a lesson's
bank for its questions and asks the OTHER banks for long-term review cards.

Banks (catalog.BANKS): cpv, addsub, muldiv, fdp, measure, geometry, stats, algebra -> bank/<name>.py.

THE CONTRACT. A bank module defines:

  SKILLS = {skill: 'one line: what it asks'}
  def skill_of(title, grade) -> skill          the skill for one of this bank's lessons (by its title)
  def make(skill, grade, level, rng, title='') -> item
        a question at the lesson's grade. level 'Core' or 'Support' (Support: smaller numbers, a picture that shows
        the numbers, fewer words). rng is a seeded random.Random: use ONLY it, so papers are stable.
  REVIEW = {domain: 'PK' | 'K' | ...}          long-term review domains this bank offers and the lowest grade of content
  DOMAIN_NAME = {domain: 'Time', ...}
  def review(domain, grade, level, rng) -> item   a quick review question on grade-`grade` content (an earlier year)
  def solve(item) -> answer                     recompute the answer from item['calc'] with code that does NOT reuse the
        generator's own result: returns the 'value' (digits/fraction/time: the string as printed), the 'right' index
        (choice/circle) or the sign. verify.py compares it with item['answer'].

An item is items.item(...) plus 'calc' (the numbers the answer is worked from, JSON-able). Answer shapes:
  {'type': 'digits', 'value': '362', 'unit': 'cm', 'prefix': '$'}  one joined box; ',' '.' ':' are drawn on the
        divider line ('7:45' for a time, '3.25' for a decimal); unit/prefix optional, printed beside the box
  {'type': 'fraction', 'value': '3/4'}         two stacked joined boxes with a fraction bar ('1 3/4' for a mixed number)
  {'type': 'choice', 'options': [...], 'right': 0}  A, B, C list: answers to work out
  {'type': 'circle', 'options': [svg or text], 'right': 1, 'stack': False}  circle in place: the choices ARE the question
  {'type': 'sign', 'value': '>', 'left': 532, 'right_n': 523}
Pictures: inline SVG strings with width and height; draw with this repo's code (svg.py, pictures.py, items.py helpers or
your own), never a copied White Rose or Corbett image, never K5 Learning art; fingers only from
handoff/mockups/hands/hands.js. Choice and circle options that are pictures of the same kind of thing (fraction bars,
pencils, clocks) must be drawn at the SAME size and scale so they can be compared.

Print sizes (Tim, 4 Dec): every paper fits ONE page at the minimum sizes (answer boxes 1.2 cm, text 14 pt, clocks 4.5 cm).
  item['min_h_mm'] = the smallest height in mm the picture can print at and still be read (a clock 45, a number line
  with 3.5 mm labels about 18, a bar chart about 40); the one-page fit in scheduler.py keeps every picture at least this
  big and swaps the lowest-priority card when a page would not fit. Clocks: ONLY lessons/_kit/clock.py clock_svg(h, m,
  key=...) (hour hand blue and short, minute hand red and long); key=True only on PK4 to G2 Support papers.

A bank that has not been written yet falls back to the pilot's generic generators (items.other), marked
item['fallback'] = True; verify.py counts these.
"""
import importlib

from .. import catalog as C
from .. import items as I

_CACHE = {}


def get(name):
    if name not in _CACHE:
        try:
            _CACHE[name] = importlib.import_module(f'{__name__}.{name}')
        except ModuleNotFoundError:
            _CACHE[name] = None
    return _CACHE[name]


def _legacy(bank, grade, level, rng):
    dom = {'addsub': 'addsub', 'muldiv': 'array', 'fdp': 'half', 'measure': 'time', 'geometry': 'shape',
           'stats': 'addsub', 'algebra': 'addsub', 'cpv': 'addsub'}[bank]
    if dom not in I.domains_for(grade): dom = I.domains_for(grade)[0] if I.domains_for(grade) else 'length'
    it = I.other(dom, grade, level, rng)
    it['fallback'] = True
    return it


def lesson_item(slug, level, rng, title=None, grade=None):
    """A question on one lesson's own content (its bank, its skill)."""
    r = C.row(slug)
    title, grade = title or r['title'], grade or r['grade']
    B = get(r['bank'])
    try:
        if B is None: raise NotImplementedError
        it = B.make(B.skill_of(title, grade), grade, level, rng, title)
    except NotImplementedError:
        it = _legacy(r['bank'], grade, level, rng)
    it.setdefault('bank', r['bank'])
    return it


def review_domains(grade, exclude_banks=()):
    """[(bank, domain)] that can review content of `grade`, banks in catalog order."""
    from .. import items as _I
    out = []
    for b in C.BANKS:
        if b in exclude_banks: continue
        B = get(b)
        if B is None or not getattr(B, 'REVIEW', None): continue
        for d, g0 in B.REVIEW.items():
            if _I.G_ORDER.index(g0) <= _I.G_ORDER.index(grade): out.append((b, d))
    return out


def review_item(bank, domain, grade, level, rng):
    B = get(bank)
    try:
        it = B.review(domain, grade, level, rng)
    except NotImplementedError:
        it = _legacy(bank, grade, level, rng)
    it.setdefault('bank', bank)
    it.setdefault('domain', domain)
    return it


def domain_name(bank, domain):
    B = get(bank)
    return (getattr(B, 'DOMAIN_NAME', {}) or {}).get(domain, C.BANK_NAME[bank])
