"""Algebra bank, Grade 5 lessons (warmups-all, phase 2 audit). The contract is in bank/__init__.py.

The base module (algebra.py) makes the right question for every Grade 5 algebra lesson. This module keeps those items
and mends four things on the Grade 5 papers:

  parentheses   the Support item, (3 + 4) x 2, had no picture: it now shows 2 rows of 3 blue and 4 orange counters,
             so the parentheses are one row and the x 2 is the number of rows
  formeq     the Support prompt was only "?x + 2 = 8" next to the cubes: it now says "Each cube is x." first
  ratioprob  "For every 1 cows there are 1 sheep" now reads "For every 1 cow there is 1 sheep"
  ratio tables (ratioprob, recipe, proportion): the "x 3" beside the arrows ran off the edge of the picture; the
             picture is widened so the label shows

There is no REVIEW here, so the review questions on every paper still come from the base module.
"""
import re

from . import algebra as base
from . import algebra_pics as P

SKILLS = {}

PLURAL = {'cows': 'cow', 'pens': 'pen', 'pencils': 'pencil', 'red beads': 'red bead', 'blue beads': 'blue bead',
          'boys': 'boy', 'girls': 'girl', 'red counters': 'red counter', 'blue counters': 'blue counter'}


def skill_of(title, grade):
    return base.skill_of(title, grade)


def _one(t):
    """'1 cows' -> '1 cow', 'there are 1 sheep' -> 'there is 1 sheep'."""
    t = re.sub(r'\b1 (' + '|'.join(sorted(PLURAL, key=len, reverse=True)) + r')\b', lambda m: '1 ' + PLURAL[m.group(1)], t)
    return re.sub(r'\b([Tt]here) are 1 ', r'\1 is 1 ', t)


def _pad(pic, px=16):
    """widen a picture's view on both sides (the ratio table's "x k" labels sit just outside it)."""
    m = re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', pic)
    if not m: return pic
    w, h = float(m.group(1)), float(m.group(2))
    pic = pic.replace(m.group(0), f'viewBox="{-px} 0 {w + 2 * px:g} {h:g}"', 1)
    return re.sub(r'width="[0-9.]+"', f'width="{w + 2 * px:g}"', pic, count=1)


def rows_pic(a, b, c, r=11, step=28, gap=14):
    """c rows, each a blue and b orange counters: (a + b) x c."""
    out = ''
    for i in range(c):
        y = 8 + r + i * step
        for j in range(a + b):
            x = 8 + r + j * step + (gap if j >= a else 0)
            col = '#2f6fd1' if j < a else '#f28c28'
            out += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="{P.INK}" stroke-width="1.6"/>'
    return P.wrap(16 + (a + b) * step + gap - (step - 2 * r), 16 + c * step - (step - 2 * r), out)


def make(skill, grade, level, rng, title=''):
    it = base.make(skill, grade, level, rng, title)
    sup = level == 'Support'
    if skill == 'brackets' and sup and not it.get('picture'):
        m = re.match(r'\((\d+) \+ (\d+)\) × (\d+)', it['calc']['expr'])
        if m:
            a, b, c = map(int, m.groups())
            it['picture'] = rows_pic(a, b, c)
            it['min_h_mm'] = base.min_h_mm(it['picture'])
            it['read_aloud'] = it['read_aloud'] + f' Each row is {a} plus {b}. There are {c} rows.'
    if skill == 'formeq' and sup and it['calc'].get('form') == 'cubes_d' and not it['prompt'].startswith('Each cube'):
        it['prompt'] = 'Each cube is x. ' + it['prompt']
    if skill == 'ratioprob':
        it['prompt'] = _one(it['prompt'])
        it['read_aloud'] = _one(it['read_aloud'])
    pic = it.get('picture') or ''
    if pic and 'fill="#e3edf9"' in pic and '<polygon' in pic:          # a ratio table with arrows
        it['picture'] = _pad(pic)
    return it


def solve(it):
    return base.solve(it)
