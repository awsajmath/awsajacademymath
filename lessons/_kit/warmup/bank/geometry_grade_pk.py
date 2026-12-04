"""Geometry bank, Pre-K 4 lessons (warmups-all, phase 2). Contract: bank/__init__.py.

The 35 PK lessons of the bank (WRM Reception shape, space and pattern steps; CCSS K.G readiness). The 19 shape and
position lessons (2D shapes, 3D shapes, position words) are made by geometry_grade_pk_shapes.py: bank/geometry.py
asked most of them only "Circle the circle" or "Circle the cube", with 3 choices on Support too. This module writes
the other 16, from each lesson's own questions (lessons/_kit/defs/pk_*.py):
  patterns   what comes next, what goes in the gap, circle the pattern, the pattern with a rule, the part that
             repeats, beads on a necklace (AB in the simple lessons; ABB, AAB and ABC in Core of the later ones);
  maps       what is next to the house, follow the path to its end (or the place it passes first), the model that
             matches the map;
  building   the shape next to, above, below or between; the tower with a shape on top (at the bottom, in the middle);
             the copy of a scene that is the same.
Four-year-olds do not read: every question is a picture and pictures to circle, and the instructional assistant reads
the prompt aloud. Support: 2 choices, AB patterns, fewer places; Core: 3 choices (at most).

solve() reads the answer again from the PICTURE (geometry_grade_pk_draw.py tags every shape, place, path point and
block) with its own rules: the pattern's repeat found from the shapes shown, the place beside the house on the map,
the end of the path, the order of the places, the shapes' positions, the blocks' levels.
Long-term review of PK content stays with bank/geometry.py (this module defines no REVIEW).
"""
import itertools
import math
import re

from .. import items as I
from . import geometry as base
from . import geometry_grade_pk_draw as D
from . import geometry_grade_pk_shapes as SH

SKILLS = {
    'pk_pnext': 'a repeating pattern of shapes: circle what comes next (PK)',
    'pk_pgap': 'a repeating pattern with a gap: circle what goes in the gap (PK)',
    'pk_pfind': 'circle the row that is a pattern (the others have no repeat) (PK)',
    'pk_prule': 'circle the pattern with the rule the teacher says (star, circle ...) (PK)',
    'pk_punit': 'circle the part of the pattern that repeats (PK)',
    'pk_pbeads': 'beads on a necklace: circle the next bead (PK)',
    'pk_mapnext': 'a map: circle the place next to the house (PK)',
    'pk_mappath': 'a map with a path: circle where the path ends, or what it passes first (PK)',
    'pk_mapmodel': 'circle the model that matches the map (PK)',
    'pk_shapepos': 'circle the shape next to, above, below or between (PK)',
    'pk_tower': 'circle the tower with a shape on top, at the bottom or in the middle (PK)',
    'pk_samescene': 'circle the copy of the scene that is the same (PK)',
}
TITLES = {
    'Explore simple patterns': 'pk_pfind', 'Copy and continue simple patterns': 'pk_pnext',
    'Create simple patterns': 'pk_pgap', 'Copy and continue patterns': 'pk_pnext',
    'Identify more complex patterns': 'pk_punit', 'Patterns in the environment': 'pk_pbeads',
    'Identify units of repeating patterns': 'pk_punit', 'Explore own pattern rules': 'pk_pfind',
    'Create own pattern rules': 'pk_prule', 'Explore mapping': 'pk_mapnext',
    'Create own maps from familiar places': 'pk_mappath', 'Create own maps and plans from story situations': 'pk_mappath',
    'Represent maps with models': 'pk_mapmodel', 'Explain shape arrangements': 'pk_shapepos',
    'Give instructions to build': 'pk_tower', 'Replicate and build scenes and constructions': 'pk_samescene',
}
SKILLS.update(SH.SKILLS)                        # the 19 shape and position lessons
TITLES.update(SH.TITLES)
SIMPLE = ('Explore simple patterns', 'Copy and continue simple patterns', 'Create simple patterns')   # AB only
MIN_H = {'pk_pnext': 16, 'pk_pgap': 16, 'pk_pfind': 30, 'pk_prule': 30, 'pk_punit': 18, 'pk_pbeads': 16,
         'pk_mapnext': 34, 'pk_mappath': 30, 'pk_mapmodel': 26, 'pk_shapepos': 22, 'pk_tower': 30, 'pk_samescene': 22}
UNITS = {'AB': [0, 1], 'AAB': [0, 0, 1], 'ABB': [0, 1, 1], 'ABC': [0, 1, 2]}


def skill_of(title, grade):
    if title in TITLES: return TITLES[title]
    return base.skill_of(title, grade)          # the 19 lessons bank/geometry.py makes (raises for anything else)


def make(skill, grade, level, rng, title=''):
    if skill in FN: return FN[skill](grade, level, rng, title)
    if skill in SH.FN: return SH.FN[skill](grade, level, rng, title)
    return base.make(skill, grade, level, rng, title)


# ---------------------------------------------------------------- helpers
def S(text, change=''):
    return {'text': text, 'change': str(change)}


def mk(skill, grade, level, prompt, answer, pic, read, calc, mistakes, say, stuck, ell, tier2, steps):
    it = I.item(skill, grade, level, prompt, answer, pic, bool(pic), read, mistakes, say, stuck, calc)
    it['teacher'].update(ell=ell, tier2=tier2)
    it['steps'] = steps
    it['min_h_mm'] = MIN_H[skill]
    return it


def circle(opts, right):
    return {'type': 'circle', 'options': opts, 'right': right}


def order(rng, right, wrongs):
    xs = [right] + list(wrongs)
    rng.shuffle(xs)
    return xs, xs.index(right)


def words(seq):
    return ', '.join(seq)


def periodic(seq, pmax=3):
    """the smallest repeat (1 to pmax) that the whole sequence follows, with at least 2 full repeats; else None."""
    for p in range(1, pmax + 1):
        if len(seq) >= 2 * p and all(seq[i] == seq[i % p] for i in range(len(seq))): return p
    return None


def unit_kind(title, level, rng):
    if level == 'Support' or title in SIMPLE: return 'AB'
    return rng.choice(['AB', 'ABB', 'AAB', 'ABC'])


def pattern_tokens(rng, u):
    n = len(set(UNITS[u]))
    return rng.sample(D.TOKENS, n)


def unit_seq(u, toks):
    return [toks[i] for i in UNITS[u]]


PT_SAY = 'Say the pattern out loud. Point to each shape. Find the part that repeats.'
PT_ELL = 'Say each shape name and point. Children say it with you: "circle, square, circle, square". Accept pointing.'


# ---------------------------------------------------------------- patterns
def pnext(grade, level, rng, title, beads=False):
    sup = level == 'Support'
    u = unit_kind(title, level, rng) if not beads or not sup else 'AB'
    toks = pattern_tokens(rng, u)
    unit = unit_seq(u, toks)
    shown = rng.choice([6, 7]) if not sup else rng.choice([5, 6])
    seq = [unit[i % len(unit)] for i in range(shown)]
    nxt = unit[shown % len(unit)]
    others = [t for t in toks if t != nxt]
    extra = [t for t in D.TOKENS if t not in toks]
    wrongs = (others[:1] if sup else (others + extra)[:2])
    opts, right = order(rng, nxt, wrongs)
    sk = 'pk_pbeads' if beads else 'pk_pnext'
    pic = D.row(seq, blank_at=shown, beads=beads)
    what = 'bead' if beads else 'shape'
    prompt = 'Circle the next bead.' if beads else 'Circle what comes next.'
    read = ('Look at the beads on the necklace. ' if beads else 'Look at the pattern. ') + f'Say it: {words(seq)}. What comes next? Circle it.'
    return mk(sk, grade, level, prompt, circle([D.one(o) for o in opts], right), pic, read, dict(blank='end'),
              mistakes=f'The {seq[-1]}: copied the last {what} again. ' + ('Another shape: did not use the part that repeats.' if not sup else ''),
              say=PT_SAY, stuck=f'Build the pattern with real {"beads" if beads else "shapes or cubes"}. Say it together and add the next one. Reteach: {title} (PK).',
              ell=PT_ELL, tier2='Cover all but the part that repeats. Say it, then say what comes after.',
              steps=[S(f'The part that repeats: {words(unit)}.', words(unit)), S(f'Say the pattern: {words(seq)} ...', ''),
                     S(f'Next is the {nxt}. Circle it.', nxt)])


def pgap(grade, level, rng, title):
    sup = level == 'Support'
    u = unit_kind(title, level, rng)
    toks = pattern_tokens(rng, u)
    unit = unit_seq(u, toks)
    n = 7
    gap = rng.randint(1, n - 2)
    full = [unit[i % len(unit)] for i in range(n)]
    want = full[gap]
    seq = [None if i == gap else k for i, k in enumerate(full)]
    others = [t for t in toks if t != want]
    extra = [t for t in D.TOKENS if t not in toks]
    opts, right = order(rng, want, others[:1] if sup else (others + extra)[:2])
    return mk('pk_pgap', grade, level, 'Circle what goes in the gap.', circle([D.one(o) for o in opts], right), D.row(seq),
              f'Look at the pattern. One shape is missing. What goes in the empty box? Circle it.', dict(blank='gap'),
              mistakes=f'The shape next to the gap: copied a neighbor.',
              say=PT_SAY + ' Say "gap" at the empty box.', stuck=f'Make the pattern with real shapes. Leave a gap. Say it and fill the gap. Reteach: {title} (PK).',
              ell=PT_ELL, tier2='Say the pattern with the student, one shape at a time, and stop at the gap.',
              steps=[S(f'The part that repeats: {words(unit)}.', words(unit)), S('Say the pattern up to the gap.', words(full[:gap])),
                     S(f'The gap is the {want}. Circle it.', want)])


def _not_pattern(rng, toks, n, avoid):
    for _ in range(200):
        s = [rng.choice(toks) for _ in range(n)]
        looks = any(all(s[i] == s[i - p] for i in range(p, n)) for p in range(1, 5))      # no repeat, not even part of one
        if len(set(s)) == len(toks) and not looks and s not in avoid: return s
    raise RuntimeError('no row')


def pfind(grade, level, rng, title):
    sup = level == 'Support'
    u = unit_kind(title, level, rng)
    toks = pattern_tokens(rng, u)
    unit = unit_seq(u, toks)
    good = [unit[i % len(unit)] for i in range(6)]
    bad = []
    for _ in range(1 if sup else 2): bad.append(_not_pattern(rng, toks, 6, [good] + bad))
    rows, right = order(rng, good, bad)
    return mk('pk_pfind', grade, level, 'Circle the pattern.', circle([D.row(r, s=40, gap=8) for r in rows], right), '',
              'Look at each row. Which row is a pattern? It repeats again and again. Circle it.', {},
              mistakes='A row with the same shapes but no part that repeats.',
              say='A pattern repeats again and again. Say each row out loud. Which one repeats?',
              stuck=f'Build each row with real shapes. Say them together. Find the part that repeats. Reteach: {title} (PK).',
              ell='Say "pattern: again and again". Say each row with the student.', tier2='Cover the rows. Show one row at a time.',
              steps=[S('Say each row out loud.', ''), S(f'This row repeats: {words(unit)}, {words(unit)} ...', words(unit)), S('Circle it.', '')])


def prule(grade, level, rng, title):
    sup = level == 'Support'
    u = 'AB' if sup else rng.choice(['AB', 'AAB', 'ABB'])
    toks = pattern_tokens(rng, u)
    rule = unit_seq(u, toks)
    good = [rule[i % len(rule)] for i in range(6)]
    cands = []
    other = rng.choice([t for t in D.TOKENS if t not in toks])
    swap1 = [other if k == toks[1] else k for k in rule]                   # one shape of the rule changed
    for alt in ([swap1, [toks[0], toks[0], toks[1]] if u == 'AB' else [toks[0], toks[1]],
                 [toks[1], toks[0], toks[0]] if u != 'ABB' else [toks[0], toks[0], toks[1]]]):
        r = [alt[i % len(alt)] for i in range(6)]
        rot = any(r == [rule[(i + j) % len(rule)] for i in range(6)] for j in range(len(rule)))
        if not rot and r != good and r not in cands: cands.append(r)
    bad = cands[:1] if sup else cands[:2]
    rows, right = order(rng, good, bad)
    return mk('pk_prule', grade, level, f'Circle the pattern: {words(rule)}.', circle([D.row(r, s=40, gap=8) for r in rows], right), '',
              f'The rule is {words(rule)}. Circle the pattern with this rule.', dict(rule=rule),
              mistakes='A pattern with another rule: check every shape of the part that repeats.',
              say=f'Say the rule: {words(rule)}. Find the row that says it again and again.',
              stuck=f'Make the rule with real shapes, then make it again and again. Reteach: {title} (PK).',
              ell='Point to each shape as you say the rule. Children copy with their fingers.', tier2='Put the rule (real shapes) next to each row and compare.',
              steps=[S(f'The rule: {words(rule)}.', words(rule)), S('Look for it again and again in each row.', ''), S('Circle that row.', '')])


def punit(grade, level, rng, title):
    sup = level == 'Support'
    u = unit_kind(title, level, rng)
    toks = pattern_tokens(rng, u)
    unit = unit_seq(u, toks)
    seq = [unit[i % len(unit)] for i in range(6)]
    A, B = toks[0], toks[1]
    C = toks[2] if len(toks) > 2 else None
    pool = {'AB': [[A, A], [A, B, B], [B, B]], 'AAB': [[A, B], [A, B, B], [B, A, B]],
            'ABB': [[A, B], [A, A, B], [B, A, A]], 'ABC': [[A, B], [A, C, B], [B, A, C]]}[u]
    rots = [[unit[(i + j) % len(unit)] for i in range(len(unit))] for j in range(len(unit))]
    bad = [w for w in pool if w not in rots][:1 if sup else 2]
    opts, right = order(rng, unit, bad)
    return mk('pk_punit', grade, level, 'Circle the part that repeats.', circle([D.row(o, s=46, gap=8) for o in opts], right), D.row(seq),
              f'Look at the pattern: {words(seq)}. Which part repeats again and again? Circle it.', {},
              mistakes='Only part of the repeat, or a repeat that does not start at the start.',
              say='Find where the pattern starts again. The part before it repeats.',
              stuck=f'Build the pattern with cubes. Break it where it starts again. Reteach: {title} (PK).',
              ell='Say "repeat: again". Clap on the first shape of each repeat.', tier2='Draw a loop round the first repeat with a finger.',
              steps=[S('Say the pattern.', words(seq)), S('Find where it starts again.', ''), S(f'The repeat is {words(unit)}. Circle it.', words(unit))])


# ---------------------------------------------------------------- maps
def mapnext(grade, level, rng, title):
    sup = level == 'Support'
    if sup:
        ks = rng.sample([k for k in D.PLACES if k != 'house'], 2)
        top = ['house'] + ks if rng.random() < .5 else ks[::-1] + ['house']
        pic = D.map_grid(top)
        h = top.index('house')
        nb = top[1]
        far = top[2 - h]
        opts, right = order(rng, nb, [far])
    else:
        ks = rng.sample([k for k in D.PLACES if k != 'house'], 5)
        r, c = rng.randrange(2), rng.choice([0, 2])
        here = [None, None, None]; here[c] = 'house'
        rest = iter(ks)
        here = [k or next(rest) for k in here]
        there = list(rest)
        top, bottom = (here, there) if r == 0 else (there, here)
        pic = D.map_grid(top, bottom)
        nb = here[1]
        far_same = here[2 - c]
        across = there[c]
        diag = [k for i, k in enumerate(there) if i != c]
        opts, right = order(rng, nb, [far_same, rng.choice(diag)])
        assert across not in opts
    return mk('pk_mapnext', grade, level, 'Circle what is next to the house.', circle([D.place_one(o) for o in opts], right), pic,
              'Look at the map. Find the house. What is next to the house? Circle it.', {},
              mistakes='A place on the map that is not beside the house (further along, or across the road).',
              say='Put your finger on the house. What is right beside it?',
              stuck=f'Make the map with toys on the floor. Stand by the house and touch what is next to it. Reteach: {title} (PK).',
              ell='Say "next to: right beside". Put 2 things next to each other.', tier2='Cover the rest of the map. Show the house and the 2 places beside it.',
              steps=[S('Find the house on the map.', 'house'), S('Look right beside it.', ''), S(f'Next to the house: {D.PLACE_WORD[nb]}. Circle it.', nb)])


def mappath(grade, level, rng, title):
    sup = level == 'Support'
    n = 2 if sup else 3
    places = rng.sample(D.PLACES, n)
    left = rng.random() < .5
    first = (not sup) and 'familiar' in title.lower() and rng.random() < .5
    if first:
        end = n - 1 if left else 0
        want = places[0] if left else places[-1]
        prompt, read = 'Circle what the path passes first.', 'Look at the map. The child walks on the path. What does the path pass first? Circle it.'
    else:
        end = rng.randrange(n)
        want = places[end]
        prompt, read = 'Follow the path. Circle where it ends.', 'Look at the map. Put your finger on the child. Follow the path. Where does it end? Circle it.'
    pic = D.map_path(places, end, from_left=left)
    opts, right = order(rng, want, [k for k in places if k != want])
    return mk('pk_mappath', grade, level, prompt, circle([D.place_one(o) for o in opts], right), pic, read, dict(ask='first' if first else 'end'),
              mistakes='The first place on the road, or the last one: did not follow the path to its end.' if not first else 'The place where the path ends: the path passes the others first.',
              say='Start at the child. Move your finger along the path, slowly.',
              stuck=f'Lay a string path between toys on the floor. Walk along it and name each place. Reteach: {title} (PK).',
              ell='Say "start", "path", "end". Walk it with your fingers together.', tier2='Trace the path with a crayon first.',
              steps=[S('Start at the child.', ''), S('Follow the path with your finger.', ''),
                     S(f'{"It passes" if first else "It ends at"} {D.PLACE_WORD[want]} {"first" if first else ""}. Circle it.'.replace('  ', ' ').replace(' .', '.'), want)])


def mapmodel(grade, level, rng, title):
    sup = level == 'Support'
    places = rng.sample(D.PLACES, 3)
    perms = [[places[1], places[0], places[2]], [places[0], places[2], places[1]], [places[2], places[1], places[0]]]
    rng.shuffle(perms)
    rows, right = order(rng, places, perms[:1 if sup else 2])
    return mk('pk_mapmodel', grade, level, 'Circle the model that matches the map.', circle([D.board(r, model=True) for r in rows], right),
              D.board(places), 'Look at the map. Look at the models. Which model matches the map? Circle it.', {},
              mistakes='A model with the same things in another order.',
              say='What is first on the map? Is it first on the model too? Check each one.',
              stuck=f'Put toys on a tray to match the map, one at a time, left to right. Reteach: {title} (PK).',
              ell='Name each thing on the map. Point to it on each model.', tier2='Cover the models. Show one model at a time.',
              steps=[S('Name the things on the map, in order.', words(places)), S('Check each model in the same order.', ''), S('Circle the model that matches.', '')])


# ---------------------------------------------------------------- position words and building
def shapepos(grade, level, rng, title):
    sup = level == 'Support'
    rel = rng.choice(['next to', 'above'] if sup else ['next to', 'above', 'below', 'between'])
    ks = rng.sample(D.TOKENS, 4)
    ref, a, b, c = ks
    if rel == 'next to':
        cells = [ref, a, b] if rng.random() < .5 else [b, a, ref]
        want, vertical = a, False
    elif rel in ('above', 'below'):
        cells = [a, ref, b]
        want, vertical = (a if rel == 'above' else b), True
    else:
        cells = [ref, a, ref, b] if rng.random() < .5 else [b, ref, a, ref]
        want, vertical = a, False
    wrong = [k for k in (b, a, c) if k != want]
    opts, right = order(rng, want, wrong[:1] if sup else wrong[:2])
    ref_w = f'the 2 {ref}s' if rel == 'between' else f'the {ref}'
    return mk('pk_shapepos', grade, level, f'Circle the shape {rel} {ref_w}.', circle([D.one(o) for o in opts], right),
              D.arrangement(cells, vertical), f'Look at the shapes. Find {ref_w}. Which shape is {rel} {ref_w}? Circle it.',
              dict(rel=rel, ref=ref),
              mistakes={'next to': 'The shape at the other end: it is not beside it.', 'above': 'The shape below: mixed up above and below.',
                        'below': 'The shape above: mixed up above and below.', 'between': 'The shape at the end: it is not in the middle of the 2.'}[rel],
              say=f'Find {ref_w} first. Then look {rel} {"them" if rel == "between" else "it"}.',
              stuck=f'Put real shapes in the same places. Say the position word and point. Reteach: {title} (PK).',
              ell=f'Act out "{rel}" with 2 blocks. Accept pointing.', tier2='Cover the other shapes. Show the shape and its neighbors.',
              steps=[S(f'Find {ref_w}.', ref), S(f'Look {rel} {"them" if rel == "between" else "it"}.', rel), S(f'It is the {want}. Circle it.', want)])


WHERE = {'on top': 2, 'in the middle': 1, 'at the bottom': 0}


def towerq(grade, level, rng, title):
    sup = level == 'Support'
    where = 'on top' if sup else rng.choice(list(WHERE))
    lv = WHERE[where]
    ks = ['square', 'circle', 'triangle']
    k = rng.choice(ks)
    perms = [list(p) for p in itertools.permutations(ks)]
    good = [p for p in perms if p[lv] == k]
    bad = [p for p in perms if p[lv] != k]
    right_t = rng.choice(good)
    rng.shuffle(bad)
    picked = bad[:1 if sup else 2]
    towers, right = order(rng, right_t, picked)
    return mk('pk_tower', grade, level, f'Circle the tower with the {k} {where}.', circle([D.tower(t) for t in towers], right), '',
              f'Look at the towers. Which tower has the {k} {where}? Circle it.', dict(k=k, where=where),
              mistakes={'on top': 'A tower with the shape at the bottom or in the middle.', 'at the bottom': 'A tower with the shape on top.',
                        'in the middle': 'A tower with the shape on top or at the bottom.'}[where],
              say=f'Look at each tower. Where is the {k}? Is it {where}?',
              stuck=f'Build the towers with real blocks. Say "on top", "in the middle", "at the bottom" as you build. Reteach: {title} (PK).',
              ell=f'Point: top, middle, bottom. Children copy and say "{where}".', tier2='Give the student 3 real blocks to build each tower first.',
              steps=[S(f'Find the {k} in each tower.', k), S(f'Is it {where}?', where), S('Circle that tower.', '')])


def samescene(grade, level, rng, title):
    sup = level == 'Support'
    things = rng.sample(D.PLACES, 3)
    swap = [things[1], things[0], things[2]] if rng.random() < .5 else [things[0], things[2], things[1]]
    other = rng.choice([k for k in D.PLACES if k not in things])
    changed = list(things); changed[rng.randrange(3)] = other
    opts, right = order(rng, things, [swap] if sup else [swap, changed])
    return mk('pk_samescene', grade, level, 'Circle the copy that is the same.', circle([D.scene(o) for o in opts], right), D.scene(things),
              'Look at the picture at the top. Which copy is the same? Circle it.', {},
              mistakes='A copy with the same things in another order, or with one thing changed.',
              say='Check each thing in order: first, next, last. Is it the same?',
              stuck=f'Copy the picture with real toys, one at a time, left to right. Reteach: {title} (PK).',
              ell='Say "the same" and "different". Name each thing with the student.', tier2='Cover the copies. Check one copy at a time.',
              steps=[S('Name the things in the picture, in order.', words(things)), S('Check each copy in the same order.', ''), S('Circle the copy that is the same.', '')])


FN = {'pk_pnext': pnext, 'pk_pgap': pgap, 'pk_pfind': pfind, 'pk_prule': prule, 'pk_punit': punit,
      'pk_pbeads': lambda g, l, r, t: pnext(g, l, r, t, beads=True), 'pk_mapnext': mapnext, 'pk_mappath': mappath,
      'pk_mapmodel': mapmodel, 'pk_shapepos': shapepos, 'pk_tower': towerq, 'pk_samescene': samescene}


# ---------------------------------------------------------------- solve: read the picture again
def _ks(s):
    """the pattern row: shapes left to right (None for an empty box)."""
    return [m.group(1) or None for m in re.finditer(r'<g data-(?:k="([a-z]+)"|blank="1")>', s or '')]


def _places(s):
    return [(m.group(1), float(m.group(2)), float(m.group(3))) for m in re.finditer(r'<g data-p="([a-z]+)" data-cx="([-\d.]+)" data-cy="([-\d.]+)">', s or '')]


def _order(s):
    return [k for k, x, y in sorted(_places(s), key=lambda p: p[1])]


def _index(vals, want):
    hits = [i for i, v in enumerate(vals) if v == want]
    return hits[0] if len(hits) == 1 else -1


def _fill(seq, i):
    """the shape at position i of a repeating pattern, from the shapes that are shown (smallest repeat that fits)."""
    for p in range(1, 4):
        known = {}
        ok = True
        for j, k in enumerate(seq):
            if k is None: continue
            if known.setdefault(j % p, k) != k: ok = False; break
        if ok and (i % p) in known and len([k for k in seq if k]) >= 2 * p: return known[i % p]
    return None


def solve(it):
    sk = it['skill']
    if sk in SH.FN: return SH.solve(it)
    if sk not in FN: return base.solve(it)
    pic, opts = it.get('picture', ''), it['answer']['options']
    if sk in ('pk_pnext', 'pk_pbeads', 'pk_pgap'):
        seq = _ks(pic)
        i = seq.index(None)
        return _index([_ks(o)[0] for o in opts], _fill(seq, i))
    if sk == 'pk_pfind':
        return _index([periodic(_ks(o)) is not None for o in opts], True)
    if sk == 'pk_prule':
        rule = it['calc']['rule']
        return _index([_ks(o) == [rule[i % len(rule)] for i in range(len(_ks(o)))] and len(_ks(o)) >= 2 * len(rule) for o in opts], True)
    if sk == 'pk_punit':
        seq = _ks(pic)
        p = periodic(seq)
        return _index([_ks(o) for o in opts], seq[:p])
    if sk == 'pk_mapnext':
        P = _places(pic)
        hx, hy = next((x, y) for k, x, y in P if k == 'house')
        same = [(abs(x - hx), k) for k, x, y in P if k != 'house' and abs(y - hy) < 1]
        d0 = min(d for d, k in same)
        near = [k for d, k in same if d == d0]
        return _index([_order(o)[0] for o in opts], near[0] if len(near) == 1 else None)
    if sk == 'pk_mappath':
        pts = [tuple(map(float, q.split(','))) for q in re.search(r'class="route" points="([^"]+)"', pic).group(1).split()]
        P = _places(pic)
        if it['calc']['ask'] == 'end':
            ex, ey = pts[-1]
            want = min(P, key=lambda p: math.hypot(p[1] - ex, p[2] - ey))[0]
        else:                                              # the first place the path goes by: walk it in small steps
            walk = []
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                n = max(1, int(math.hypot(x2 - x1, y2 - y1) // 4))
                walk += [(x1 + (x2 - x1) * t / n, y1 + (y2 - y1) * t / n) for t in range(n)]
            when = {k: min(range(len(walk)), key=lambda i: math.hypot(walk[i][0] - x, walk[i][1] - y)) for k, x, y in P}
            want = min(when, key=when.get)
        return _index([_order(o)[0] for o in opts], want)
    if sk in ('pk_mapmodel', 'pk_samescene'):
        return _index([_order(o) for o in opts], _order(pic))
    if sk == 'pk_shapepos':
        c = it['calc']
        S_ = [(m.group(1), float(m.group(2)), float(m.group(3))) for m in re.finditer(r'<g data-s="([a-z]+)" data-cx="([-\d.]+)" data-cy="([-\d.]+)">', pic)]
        vertical = len({x for k, x, y in S_}) == 1
        S_.sort(key=lambda t: t[2] if vertical else t[1])
        names = [k for k, x, y in S_]
        refs = [i for i, k in enumerate(names) if k == c['ref']]
        if c['rel'] == 'between':
            want = names[refs[0] + 1] if len(refs) == 2 and refs[1] - refs[0] == 2 else None
        elif c['rel'] == 'next to':
            i = refs[0]; nb = [names[j] for j in (i - 1, i + 1) if 0 <= j < len(names)]
            want = nb[0] if len(nb) == 1 else None
        else:
            i = refs[0]; want = names[i - 1] if c['rel'] == 'above' else names[i + 1]
        return _index([_ks(o)[0] for o in opts], want)
    if sk == 'pk_tower':
        c = it['calc']
        def lvl(o):
            return {m.group(1): int(m.group(2)) for m in re.finditer(r'data-b="([a-z]+)" data-lv="(\d)"', o)}
        top = {'on top': 'max', 'at the bottom': 'min', 'in the middle': 'mid'}[c['where']]
        def ok(o):
            L = lvl(o); vals = sorted(L.values())
            target = vals[-1] if top == 'max' else vals[0] if top == 'min' else vals[len(vals) // 2]
            return L.get(c['k']) == target
        return _index([ok(o) for o in opts], True)
    raise KeyError(sk)
