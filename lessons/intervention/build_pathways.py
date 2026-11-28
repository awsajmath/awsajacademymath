#!/usr/bin/env python3
"""Build the Intervention pathway data and its static pages.

    python3 lessons/intervention/build_pathways.py

Writes lessons/intervention/pathways.json and the static pages lessons/intervention/index.html (all 7 strands) and
lessons/intervention/<strand-slug>/index.html (one ladder). The site's home page reads the same JSON.

The 7 strands are final (Tim). Each strand is a ladder of rungs, one per grade PK..G5, built from the prerequisite
chains (lessons/_kit/strands/prereq.json) and the Sheet units (strands/units.json): see build() for the rules.
lessons/_kit/strands/build_intervention_units.py reads pathways.json to build intervention units.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SDIR = os.path.join(ROOT, 'lessons', '_kit', 'strands')
GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
GNAME = {'PK': 'PK4', 'K': 'Kindergarten', 'G1': 'Grade 1', 'G2': 'Grade 2', 'G3': 'Grade 3', 'G4': 'Grade 4', 'G5': 'Grade 5'}
STRANDS = [
    ('counting-place-value', 'Counting and Place Value', 'dots', 'Counting, number names and how many; tens and ones up to millions: read, write, compare, round.'),
    ('addition-subtraction', 'Addition and Subtraction', 'plusminus', 'Joining and separating, number bonds, mental and written methods.'),
    ('multiplication-division-operations', 'Multiplication, Division, Operations', 'times', 'Equal groups, arrays, times tables, factors, written methods, expressions and patterns.'),
    ('fractions-decimals-percentages', 'Fractions, Decimals and Percentages', 'bars', 'Equal parts, unit and non-unit fractions, equivalence, operations, decimals and percentages.'),
    ('measurement', 'Measurement', 'ruler', 'Length, mass, capacity, money, time, perimeter, area and volume.'),
    ('geometry', 'Geometry', 'shape', 'Shapes, angles, position and the coordinate plane.'),
    ('statistics-data', 'Statistics and Data', 'chart', 'Sorting and classifying, tally charts, tables, pictograms, bar charts and line plots.'),
]
PAGE = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="{up}pathway.css">
</head>
<body data-strand="{slug}" data-up="{up}">
<main id="pw"><p class="pw-load">Loading the Intervention pathway…</p></main>
<script src="{up}pathway.js"></script>
</body>
</html>
'''


def build():
    """Rungs from the prerequisite chains (strands/prereq.json) and the Sheet units (strands/units.json).

    Every published small step sits on the rung of its own grade in its unit's strand (a lesson with no CCSS code is
    placed by its unit, like every other step). Core = the step is on the grade's Essential pacing (the steps a student
    must have); optional = on Standard or Priority pacing only, or on no pacing (WRM block siblings, Leftovers).
    Order in a rung: core first, then optional; within each, prerequisite (calendar then WRM) order.
    """
    sys.path.insert(0, SDIR)
    import strandlib as S
    pre = S.jload(os.path.join(SDIR, 'prereq.json'))['steps']
    U = {u['unit']: u for u in S.units()['units']}
    slug_of = {s['name']: s['slug'] for s in S.units()['strands']}
    sl = {l['slug']: l for l in S.site_lessons()}
    ix = {l['path'].strip('/').split('/')[-1] for l in json.load(open(os.path.join(ROOT, 'lessons', 'index.json')))['lessons']}
    ct = S.calendar_tracks()
    pw = S.power_steps()      # critical path (Tim, 28 Nov): the power standards highlighted on the pacing guide
    pos = {x['step']: i for i, x in enumerate(pre)}          # prereq.json order = unit (calendar) then WRM order
    by = {}
    for x in pre:
        l = sl.get(x['step'])
        if x['grade'] not in GRADES or not x.get('strand'):
            continue
        tracks = sorted(ct.get(x['grade'], {}).get(S.norm(l['title'] if l else x['title']), set()))
        u = U.get(x['unit']) if x['unit'] else None
        by.setdefault((slug_of[x['strand']], x['grade']), []).append(dict(
            step=x['step'], kind='core' if 'essential' in tracks else 'optional', title=x['title'],
            critical=S.norm(l['title'] if l else x['title']) in pw.get(x['grade'], set()),
            ccss=', '.join(x['ccss']), unit=x['unit'], unit_name=u['name'] if u else None, pacings=tracks,
            requires=x['requires'], chain=x['chain'], built=x['step'] in ix, lessons=[l['id']] if l else []))
    rungs = {}
    for k, st in by.items():   # prereq.json order is unit (calendar) then WRM step, so each step follows the steps it requires
        st.sort(key=lambda s: pos[s['step']])     # prerequisite order: the critical path and the full chain read the same way
        if not any(x['critical'] for x in st):   # no power standards marked for this grade (PK4): its Essential pacing steps
            for x in st: x['critical'] = x['kind'] == 'core'; x['critical_from'] = 'essential'
        for i, s in enumerate(st):
            s['level'] = i + 1
        rungs[k] = st
    return rungs


def main():
    rungs = build()
    out = []
    for sid, name, icon, about in STRANDS:
        rr = [{'grade': gr, 'name': GNAME[gr], 'steps': rungs[(sid, gr)]} for gr in GRADES if rungs.get((sid, gr))]
        out.append({'id': sid, 'name': name, 'icon': icon, 'about': about, 'rungs': rr})
    doc = {
        'draft': False,
        'about': 'Intervention pathway: 7 strands (final). Each strand is a ladder of rungs by grade, PK to Grade 5. Every published '
                 'small step sits on the rung of its own grade in its unit\'s strand (strands/units.json; steps with no CCSS code are '
                 'placed by their unit). Core steps first (on the grade\'s Essential pacing), then optional steps (Standard or Priority '
                 'pacing only, or on no pacing); within each, prerequisite order from strands/prereq.json. Lesson ids are from '
                 'lessons/index.json. Built by lessons/intervention/build_pathways.py: do not hand-edit.',
        'schema': '{draft, about, grades, strands: [{id, name, icon, about, rungs: [{grade, name, steps: [{level, step, kind: core|optional, critical (power standard), '
                  'title, ccss, unit, unit_name, pacings, requires, chain, built, lessons: [lesson id]}]}]}]}',
        'grades': GNAME,
        'strands': out,
    }
    with open(os.path.join(HERE, 'pathways.json'), 'w', encoding='utf-8') as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
        f.write('\n')
    # static pages: /lessons/intervention/ and /lessons/intervention/<slug>/
    with open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(PAGE.format(title='Intervention pathway', slug='', up=''))
    for sid, name, *_ in STRANDS:
        os.makedirs(os.path.join(HERE, sid), exist_ok=True)
        with open(os.path.join(HERE, sid, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(PAGE.format(title=name + ' · Intervention pathway', slug=sid, up='../'))
    for s in out:
        n = sum(len(r['steps']) for r in s['rungs'])
        print(f"{s['name']}: {len(s['rungs'])} rungs, {n} steps, {sum(len(x['lessons']) for r in s['rungs'] for x in r['steps'])} lessons")


if __name__ == '__main__':
    main()
