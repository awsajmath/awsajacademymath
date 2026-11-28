#!/usr/bin/env python3
"""Build the Intervention pathway data and its static pages.

    python3 lessons/intervention/build_pathways.py

Writes lessons/intervention/pathways.json and the static pages lessons/intervention/index.html (all 7 strands) and
lessons/intervention/<strand-slug>/index.html (one ladder). The site's home page reads the same JSON.

The 7 strands are final (Tim). Each strand is a ladder of rungs, one per grade PK..G5. A rung lists that grade's steps in
the strand: core steps first (the grade's own Common Core standards, in CCSS order), then optional steps (lessons taught in
that grade whose standard belongs to another grade). A step is one standard with the lessons that teach it (lesson ids from
lessons/index.json). The step lists are a DRAFT: the prerequisite chains are built in a later phase.
Schema: {draft, draft_note, about, schema, grades, strands: [{id, name, icon, about, rungs: [{grade, name, steps:
[{level, kind: core|optional, title, ccss, lessons: [lesson id]}]}]}]}
"""
import base64, gzip, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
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
CPV, ADD, MUL, FRA, MEA, GEO, DAT = [s[0] for s in STRANDS]


def strand_of(g, d, c, n):
    """g: K, 1..6; d: domain; c: cluster letter; n: standard number."""
    if d == 'CC':
        return CPV
    if d in ('NF', 'RP'):
        return FRA
    if d == 'NS':
        return CPV
    if d == 'EE':
        return MUL
    if d == 'SP':
        return DAT
    if d == 'NBT':
        if g in ('K', '1'):
            return ADD if (g, c) == ('1', 'C') else CPV
        if g == '2':
            return CPV if c == 'A' else ADD
        if g == '3':
            return {1: CPV, 2: ADD}.get(n, MUL)
        if g == '4':
            return CPV if c == 'A' else ADD if n == 4 else MUL
        if g == '5':
            return CPV if (c, n) in (('A', 1), ('A', 2)) else FRA if (c, n) in (('A', 3), ('A', 4), ('B', 7)) else MUL
    if d == 'OA':
        return ADD if g in ('K', '1') or (g == '2' and c in 'AB') else MUL
    if d == 'G':
        return FRA if (g, c, n) in (('1', 'A', 3), ('2', 'A', 3), ('3', 'A', 2)) else GEO
    if d == 'MD':
        if (g, c) in {('K', 'B'), ('1', 'C'), ('2', 'D'), ('3', 'B'), ('4', 'B'), ('5', 'B')}:
            return DAT
        return GEO if (g, c) == ('4', 'C') else MEA
    return None


def wrm_key(w):
    m = re.search(r'(Autumn|Spring|Summer)\s+Block\s+(\d+)\s*·\s*Step\s+(\d+)', w or '')
    return ({'Autumn': 0, 'Spring': 1, 'Summer': 2}[m.group(1)], int(m.group(2)), int(m.group(3))) if m else (9, 0, 0)


def code_key(code):
    g, d, c, n = code.split('.')
    return ('K123456'.index(g), d, c, int(n))


def short(t, k=120):
    t = re.sub(r'\s+', ' ', t or '').strip().replace('—', ', ')
    return t if len(t) <= k else t[:k - 3].rsplit(' ', 1)[0] + '…'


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


def main():
    lessons = json.load(open(os.path.join(ROOT, 'lessons', 'index.json')))['lessons']
    html = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    blob = re.search(r'<script id="__data" type="application/octet-stream">(.*?)</script>', html, re.S).group(1)
    data = json.loads(gzip.decompress(base64.b64decode(blob.strip())))
    txt = {}
    for g in data['CCSSMAP']['grades'].values():
        for dm in g.get('domains', []):
            for r in dm.get('rows', []):
                txt[r['c']] = r.get('txt', '')
    steps = {}
    for l in lessons:
        codes = re.findall(r'\b([K1-6])\.(CC|OA|NBT|NF|MD|G|NS|EE|RP|SP)\.([A-Z])\.(\d+)', l.get('ccss') or '')
        if not codes or l['grade'] not in GRADES:
            continue
        g, d, c, n = codes[0]
        s = strand_of(g, d, c, int(n))
        if not s:
            continue
        own = 'K' if l['grade'] == 'PK' else l['grade'].replace('G', '')
        kind = 'core' if g == own else 'optional'
        steps.setdefault((s, l['grade'], kind, f'{g}.{d}.{c}.{n}'), []).append(l)
    out = []
    for sid, name, icon, about in STRANDS:
        rungs = []
        for gr in GRADES:
            keys = sorted([k for k in steps if k[0] == sid and k[1] == gr], key=lambda k: (k[2] != 'core', code_key(k[3])))
            st = [{'level': i + 1, 'kind': k[2], 'title': short(txt.get(k[3], '')) or k[3], 'ccss': k[3],
                   'lessons': [l['id'] for l in sorted(steps[k], key=lambda l: wrm_key(l.get('wrm')))]} for i, k in enumerate(keys)]
            if st:
                rungs.append({'grade': gr, 'name': GNAME[gr], 'steps': st})
        out.append({'id': sid, 'name': name, 'icon': icon, 'about': about, 'rungs': rungs})
    doc = {
        'draft': True,
        'draft_note': 'Chains being built: the step lists are a draft until the prerequisite chains are built in a later phase.',
        'about': 'Intervention pathway: 7 strands (final). Each strand is a ladder of rungs by grade, PK to Grade 5; each rung lists '
                 'that grade\'s steps in the strand, core steps first (the grade\'s own standards in CCSS order), then optional steps '
                 '(lessons taught in that grade whose standard belongs to another grade). Lesson ids are from lessons/index.json. '
                 'Built by lessons/intervention/build_pathways.py; safe to edit by hand.',
        'schema': '{draft, draft_note, about, grades, strands: [{id, name, icon, about, rungs: [{grade, name, steps: [{level, kind: core|optional, title, ccss, lessons: [lesson id]}]}]}]}',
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
