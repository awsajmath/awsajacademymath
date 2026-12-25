"""Measure bank, Grade 1 lessons (warmups-all, Phase 2). The per-grade module for measure at G1 (bank/__init__.py,
PER-GRADE MODULES): skill_of, make and solve for all G1 measure lessons.

bank/measure.py already makes the G1 measure items (money, mass, capacity, length, time), so skill_of, make and solve
hand every lesson to it exactly as before (same skill, same item, same paper), EXCEPT 4 lessons whose base question did
not match the lesson:
  g1picto_draw  Draw picture graphs (2, 5 and 10) (the catalog files it under measure; base gave a kilogram scale):
                1 circle = 2, 5 or 10: how many circles show a number, or circle the row that shows it
  g1picto_read  Interpret picture graphs (2, 5 and 10) (base gave a kilogram scale): a picture graph with a key of 2, 5 or 10:
                how many, how many more, how many in all, the most (bank/stats_draw.py drawings and readers)
  g1meters      Measure in meters (base gave a cm ruler): count the meter sticks under an object, the length to the
                nearest meter on a meter tape, the better unit (cm or m)
  g1thermo      Temperature (base gave a plain scale with no unit): read a thermometer in °C (a mark every 1, 2 or 5,
                labels every 10), or circle the warmer / colder of 2 thermometers drawn the same size and scale
Support: a key of 2 or 10, 3 rows, 2 rows to choose from, fewer meter sticks, a mark every 5 on the thermometer.
REVIEW and review are not defined here, so long-term review of G1 measure content stays with bank/measure.py.
solve() hands base items (item['gmod'] is this module, the skill is a base skill) to measure.solve, and reads the
pictures back for the 4 skills here (symbols x the key, sticks under the object, the tape, the liquid against the scale).
"""
import re

from .. import items as I
from . import measure as base
from . import stats as ST
from . import stats_draw as SD
from . import measure_grade_g1_draw as P

S = ST.S

SKILLS = {
    'g1picto_draw': 'picture graphs with a key of 2, 5 or 10: how many circles show a number, or circle the right row',
    'g1picto_read': 'read a picture graph with a key of 2, 5 or 10: how many, how many more, in all, the most',
    'g1meters': 'measure in meters: count the meter sticks, nearest meter on a tape, cm or m',
    'g1thermo': 'read a thermometer in °C, or circle the warmer or colder one',
}
NEW = {'draw picture graphs (2, 5 and 10)': 'g1picto_draw', 'interpret picture graphs (2, 5 and 10)': 'g1picto_read',
       'measure in meters': 'g1meters', 'temperature': 'g1thermo'}


def skill_of(title, grade):
    t = title.lower().strip()
    if t in NEW: return NEW[t]
    return base.skill_of(title, grade)


def make(skill, grade, level, rng, title=''):
    if skill in GEN: return GEN[skill](grade, level, rng)
    return base.make(skill, grade, level, rng, title)


def mk(skill, g, lv, prompt, answer, pic='', **kw):
    return base.mk(skill, g, lv, prompt, answer, pic, **kw)


def dig(v, unit=None): return base.dig(v, unit)


# ---------------------------------------------------------------- picture graphs with a key of 2, 5 or 10
def picto_read(grade, level, rng):
    sup = level == 'Support'
    n = 3 if sup else 4
    k, c, cats = ST._ctx(rng, n, names_ok=not sup)
    key = rng.choice([2, 10]) if sup else rng.choice([2, 5, 10])
    half = not sup and key != 5 and rng.random() < .3
    hi = 5 if sup else 6
    syms = rng.sample(range(1, hi + 1), n)
    if half:
        i = rng.randrange(n)
        syms[i] = rng.choice([x + .5 for x in range(1, hi) if x + .5 not in syms])
    vals = [int(s * key) for s in syms]
    kind = 'value' if sup else rng.choice(['value', 'more', 'more'] + (['total'] if sum(vals) <= 100 else []) + ['most'])

    def read(i):
        s = syms[i]; full = int(s)
        counts = [str(key * m) for m in range(1, full + 1)] + ([str(vals[i])] if s % 1 else [])
        return S(f'{cats[i]}: {full} circles' + (' and a half' if s % 1 else '') + f'. Count in {key}s.', ', '.join(counts))
    p, ans, q, steps, wrong = ST._question(kind, c, cats, vals, rng, read, c['unit'], key, 'miscounted one circle')
    steps.insert(0, S(f'Read the key: 1 circle = {key}.', str(key)))
    if kind == 'value':
        sy = syms[cats.index(q['a'])]
        wrong.insert(0, (int(sy) if sy % 1 == 0 else None, f'counted the circles, not {key} each'))
    pic = SD.pictogram(cats, syms, key, c['unit'], (c['head'], c['unit'].capitalize()), slots=max(5, int(max(syms) + .99)))
    it = mk('g1picto_read', grade, level, p, ans, pic, calc=dict(q, cats=cats, vals=vals, key=key), min_h=ST._min_h('readpicto', pic, ans),
            mistakes=(ST._mis(ans['value'], wrong) if ans['type'] == 'digits' else 'Picked the row with the most circles drawn small, or counted 1 for each circle.')
            + f' Counted each circle as 1, not {key}.' * (kind != 'value') + (' Read a half circle as a whole one.' if half else ''),
            say=f'Read the key first: 1 circle = {key}. Count in {key}s along the row.',
            stuck=f'If stuck, say or show: skip counting in {key}s on a number track; write {key}, {2 * key}, {3 * key} above the circles (counting in {key}s).',
            ell=f'Point to the key: "1 circle is {key}." Students repeat. Then point to the row in the question.',
            tier2=f'Write the skip count ({key}, {2 * key}, ...) above the circles in the row. A half circle is half of {key}.',
            steps=[(s['text'], s['change']) for s in steps])
    return it


UNITS = ['votes', 'children', 'cars', 'books', 'apples', 'stickers']


def picto_draw(grade, level, rng):
    sup = level == 'Support'
    unit = rng.choice(UNITS)
    key = rng.choice([2, 10]) if sup else rng.choice([2, 5, 10])
    q = 'row' if sup or rng.random() < .5 else 'circles'
    if q == 'circles':
        s = rng.randint(2, 6)
        v = s * key
        p = f'1 circle = {key} {unit}. How many circles show {v} {unit}?'
        return mk('g1picto_draw', grade, level, p, dig(s), calc=dict(q='circles', key=key, target=v),
                  mistakes=base_mis(s, [(v, 'drew one circle for each, not the key'), (s + 1, 'counted one jump too many'), (s - 1, 'counted one jump too few')]),
                  say=f'Each circle is {key}. Count in {key}s to {v}. Count the jumps.',
                  stuck=f'If stuck, say or show: skip counting in {key}s on a number track; stop at {v} and count the jumps (counting in {key}s).',
                  ell=f'Say: "1 circle is {key}." Count in {key}s together on fingers.',
                  tier2=f'Give cubes in towers of {key}. Build {v}, then count the towers.',
                  steps=[(f'1 circle = {key}.', str(key)), (f'Count in {key}s to {v}.', ', '.join(str(key * m) for m in range(1, s + 1))),
                         (f'That is {s} jumps.', str(s)), (f'{s} circles.', str(s))])
    if sup: s = rng.randint(2, 5)
    else: s = rng.choice([x / 2 for x in range(4, 13)] if key == 10 else list(range(2, 7)))
    v = int(s * key)
    opts = [s]
    alts = [int(s), s + .5] if s % 1 else ([s + 1, s - 1] if rng.random() < .5 else [s - 1, s + 1])
    if v <= 8 and not sup: alts.insert(0, v)
    for a in alts:
        if len(opts) < (2 if sup else 3) and a not in opts and a > 0: opts.append(a)
    rng.shuffle(opts)
    slots = max(5, int(max(opts) + .99))
    pics = [SD.symbol_row(o, slots) for o in opts]
    half = s % 1 > 0
    return mk('g1picto_draw', grade, level, f'1 circle = {key} {unit}. Circle the row for {v} {unit}.',
              {'type': 'circle', 'options': pics, 'right': opts.index(s), 'stack': True}, calc=dict(q='row', key=key, target=v), min_h=30, focus=False,
              mistakes='The row with one circle for each: forgot the key. A row with one circle more or less: miscounted, or left out the half.',
              say=f'Each circle is {key}. Count in {key}s as you touch the circles.',
              stuck=f'If stuck, say or show: skip counting in {key}s on a number track; stop at {v} and count the jumps (counting in {key}s).',
              ell=f'Say: "1 circle is {key}." Point to each row and count in {key}s together. Accept pointing.',
              tier2=f'Give cubes in towers of {key}. Build {v}, then match one circle to each tower.',
              steps=[(f'1 circle = {key} {unit}.', str(key)),
                     (f'Count in {key}s to {v}.', ', '.join(str(key * m) for m in range(1, int(s) + 1)) + (f', {v}' if half else '')),
                     (f'That is {int(s)} circles' + (' and a half.' if half else '.'), f'{v} {unit}'), ('Circle that row.', f'{int(s)}{" ½" if half else ""} circles')])


def base_mis(ans, pairs):
    out, seen = [], {str(ans)}
    for v, why in pairs:
        if v is None or v <= 0 or str(v) in seen: continue
        seen.add(str(v)); out.append(f'{v}: {why}.')
    return ' '.join(out)


# ---------------------------------------------------------------- measure in meters
THINGS = ['rope', 'rug', 'table', 'bench', 'mat', 'board']
BIG = ['a classroom', 'a bus', 'a playground', 'a door', 'a wall', 'a swimming pool', 'a rope for jumping', 'a garden']
SMALL = ['a pencil', 'a crayon', 'a spoon', 'a book', 'an eraser', 'a key', 'a leaf', 'a cup']


def meters(grade, level, rng):
    sup = level == 'Support'
    q = 'sticks' if sup else rng.choice(['sticks', 'tape', 'tape', 'unit'])
    name = rng.choice(THINGS)
    teach = dict(say='A meter stick is 1 m long. Count the meter sticks, or read the tape at the end of the object.',
                 stuck='If stuck, say or show: lay real meter sticks end to end along a long table and count them (measuring in meters).',
                 ell='Hold up a meter stick: "1 meter." Students repeat and stretch their arms about 1 m wide.',
                 tier2='Walk a meter stick along a real rug or table. Count each time you move it.')
    if q == 'sticks':
        n = rng.randint(2, 4) if sup else rng.randint(3, 6)
        pic = P.sticks(n, name)
        return mk('g1meters', grade, level, f'How long is the {name}?', dig(n, 'm'), pic, calc=dict(q='sticks'), min_h=20 if n <= 4 else 18,
                  mistakes=base_mis(n, [(n * 100, 'wrote centimeters'), (n + 1, 'counted a stick twice'), (n - 1, 'missed a stick')]),
                  steps=[('Each stick is 1 m.', '1 m'), ('Count the sticks under the ' + name + '.', ', '.join(str(i) for i in range(1, n + 1))),
                         (f'The {name} is {n} m long.', f'{n} m')], **teach)
    if q == 'tape':
        top = rng.randint(4, 6)
        m = rng.randint(2, top - 1)
        L = m * 10 + rng.choice([-2, -1, 1, 2])
        pic = P.tape(L, top, name)
        return mk('g1meters', grade, level, f'About how long is the {name}? Write the nearest meter.', dig(m, 'm'), pic, calc=dict(q='tape'), min_h=22,
                  mistakes=base_mis(m, [(m + 1 if L > m * 10 else m - 1, 'went to the meter on the wrong side, not the nearest'), (m * 100, 'wrote centimeters')]),
                  steps=[('Find where the ' + name + ' ends on the tape.', f'near {m}'), ('Which meter is it closest to?', f'{m} m'),
                         (f'The {name} is about {m} m long.', f'about {m} m')], **teach)
    big = rng.random() < .5
    thing = rng.choice(BIG if big else SMALL)
    opts = ['cm', 'm']
    rng.shuffle(opts)
    return mk('g1meters', grade, level, f'Which unit is better to measure {thing}? Circle it.', {'type': 'circle', 'options': [I.big(o, 36) for o in opts],
              'right': opts.index('m' if big else 'cm')}, calc=dict(q='unit', thing=thing),
              mistakes='Picked m for something small, or cm for something very long.',
              steps=[(f'Is {thing} longer than a meter stick?', 'yes' if big else 'no'), ('Long things: meters. Short things: centimeters.', 'm' if big else 'cm'),
                     (f'Use {"m" if big else "cm"}.', 'm' if big else 'cm')], **teach)


# ---------------------------------------------------------------- temperature
def thermo(grade, level, rng):
    sup = level == 'Support'
    teach = dict(say='Find the top of the red line. Read the scale next to it. Each small mark is worth the same.',
                 stuck='If stuck, say or show: a thermometer is a number line standing up; count the marks from the last number (reading a scale).',
                 ell='Point to the red line: "temperature". Say: "It is ... degrees." Students repeat.',
                 tier2='Lay a ruler across from the top of the red line to the numbers. Count the marks up from the number below.')
    if sup:
        minor = 5
        v = rng.choice([x for x in range(5, 30, 5)])
        pic = P.thermo(v, 30, minor, 10, span=150, fs=28)          # a short one, 0 to 30: smaller numbers
        return mk('g1thermo', grade, level, 'What is the temperature?', dig(v, '°C'), pic, calc=dict(q='read'), min_h=P.THERMO_SHORT_MIN_H,
                  mistakes=base_mis(v, [(v + 5, 'read the next mark'), (v - 5, 'read the mark below'), (v // 5, 'counted the marks in 1s')]),
                  steps=[('Each mark is 5.', '5, 10, 15 …'), ('Find the top of the red line.', ''), ('Count in 5s from 0, or from the 10 below.', f'{v}'),
                         (f'It is {v} °C.', f'{v} °C')], **teach)
    q = rng.choice(['read', 'read', 'cmp'])
    minor = rng.choice([1, 2, 5])
    if q == 'read':
        v = rng.choice([x for x in range(minor, 50, minor) if x % 10])
        pic = P.thermo(v, 50, minor, 10)
        return mk('g1thermo', grade, level, 'What is the temperature?', dig(v, '°C'), pic, calc=dict(q='read'), min_h=P.THERMO_MIN_H,
                  mistakes=base_mis(v, [(v + minor, 'read the next mark'), (v - minor, 'read the mark below'), (v // 10 * 10 + (v % 10) // minor, 'counted the marks in 1s')]),
                  steps=[(f'Between 0 and 10 there are {10 // minor} jumps, so each mark is {minor}.', f'{minor}'), ('Find the top of the red line.', ''),
                         (f'Count on in {minor}s from {v // 10 * 10}.', ', '.join(str(x) for x in range(v // 10 * 10, v + 1, minor))), (f'It is {v} °C.', f'{v} °C')], **teach)
    a, b = rng.sample(range(minor * 2, 50, minor), 2)
    warm = rng.random() < .5
    pics = [P.thermo(a, 50, minor, 10), P.thermo(b, 50, minor, 10)]
    right = (0 if a > b else 1) if warm else (0 if a < b else 1)
    return mk('g1thermo', grade, level, f'Which is {"warmer" if warm else "colder"}? Circle it.', {'type': 'circle', 'options': pics, 'right': right},
              calc=dict(q='cmp', warm=warm), min_h=P.THERMO_MIN_H, focus=False,
              mistakes=f'Picked the {"colder" if warm else "warmer"} one: a higher red line is warmer.',
              steps=[('Read both thermometers.', f'{a} °C and {b} °C'), (f'{"Warmer" if warm else "Colder"} is the {"greater" if warm else "smaller"} number.', str(max(a, b) if warm else min(a, b))),
                     ('Circle it.', ['1st', '2nd'][right])], **teach)


GEN = {'g1picto_draw': picto_draw, 'g1picto_read': picto_read, 'g1meters': meters, 'g1thermo': thermo}


# ---------------------------------------------------------------- solve
BIG_SET, SMALL_SET = set(BIG), set(SMALL)


def solve(it):
    sk, c, a = it['skill'], it['calc'], it['answer']
    if sk not in SKILLS: return base.solve(it)
    pic = it.get('picture') or ''
    if sk == 'g1picto_read':
        data = SD.decode_pictogram(pic)
        ST._check(data, c)
        return ST._answer(c, data)
    if sk == 'g1picto_draw':
        if c['q'] == 'circles':
            if c['target'] % c['key']: raise ValueError('not a whole number of circles')
            return str(c['target'] // c['key'])
        shows = [SD.count_symbols(o) * c['key'] for o in a['options']]
        hits = [i for i, v in enumerate(shows) if abs(v - c['target']) < 1e-9]
        if len(hits) != 1: raise ValueError(f'{len(hits)} rows show {c["target"]}')
        return hits[0]
    if sk == 'g1meters':
        if c['q'] == 'sticks': return str(P.count_sticks(pic))
        if c['q'] == 'tape':
            L = P.read_tape(pic)
            if abs(L - round(L)) > .45 or abs(L - round(L)) < .05: raise ValueError(f'{L:.2f} m is too close to halfway or on a meter')
            return str(int(round(L)))
        want = 'm' if c['thing'] in BIG_SET else 'cm' if c['thing'] in SMALL_SET else None
        return [re.sub(r'<[^>]+>', '', o) for o in a['options']].index(want)
    if sk == 'g1thermo':
        if c['q'] == 'read': return str(P.read_thermo(pic))
        ts = [P.read_thermo(o) for o in a['options']]
        if ts[0] == ts[1]: raise ValueError('the same temperature')
        return ts.index(max(ts) if c['warm'] else min(ts))
    raise KeyError(sk)
