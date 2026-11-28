#!/usr/bin/env python3
"""Seed lessons/intervention/pathways.json: the Intervention Pathway's strands (PROVISIONAL, to be confirmed by Tim).

    python3 lessons/intervention/build_pathways.py

Each strand is an ordered list of steps (low -> high, PK -> Grade 5). A step is one CCSS standard at one grade, with the
on-grade lessons that teach it (lessons/index.json: the lesson's first CCSS code is of its own grade; PK lessons, which
carry Kindergarten codes, count as on-grade for PK). The strand of a code follows the repo's strand map
(lessons/_kit/handoff/team/tests/unit_map.json) folded into seven strands. The site reads only pathways.json, so the
strands can be edited by hand once they are confirmed; re-running this script overwrites the file.
Schema: {provisional, about, strands: [{id, name, icon, about, steps: [{level, grade, title, ccss, lessons: [lesson id]}]}]}
"""
import base64, gzip, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
GNAME = {'PK': 'PK4', 'K': 'Kindergarten', 'G1': 'Grade 1', 'G2': 'Grade 2', 'G3': 'Grade 3', 'G4': 'Grade 4', 'G5': 'Grade 5'}
STRANDS = [
    ('counting', 'Counting & cardinality', 'dots', 'Counting objects, number names and the count sequence; how many.'),
    ('place_value', 'Place value', 'grid', 'Tens and ones up to millions and decimals: read, write, compare, round.'),
    ('add_sub', 'Addition & subtraction', 'plusminus', 'Joining and separating, number bonds, mental and written methods.'),
    ('mult_div', 'Multiplication & division', 'times', 'Equal groups, arrays, times tables, factors, written methods, expressions.'),
    ('fractions', 'Fractions & decimals', 'bars', 'Equal parts, unit and non-unit fractions, equivalence, operations, decimals.'),
    ('measurement', 'Measurement, money & time', 'ruler', 'Length, mass, capacity, time, money, perimeter, area and volume.'),
    ('geometry_data', 'Geometry & data', 'shape', 'Shapes, angles, position and the coordinate plane; sorting, tables and graphs.'),
]


def strand_of(g, d, c, n):
    """g: K, 1..5; d: domain; c: cluster letter; n: standard number."""
    if d == 'CC':
        return 'counting'
    if d == 'NF':
        return 'fractions'
    if d == 'NBT':
        if g == 'K':
            return 'place_value'
        if g == '1':
            return 'counting' if (c, n) == ('A', 1) else 'add_sub' if c == 'C' else 'place_value'
        if g == '2':
            return 'place_value' if c == 'A' else 'add_sub'
        if g == '3':
            return {1: 'place_value', 2: 'add_sub'}.get(n, 'mult_div')
        if g == '4':
            return 'place_value' if c == 'A' else 'add_sub' if n == 4 else 'mult_div'
        if g == '5':
            return 'place_value' if (c, n) in (('A', 1), ('A', 2)) else 'fractions' if (c, n) in (('A', 3), ('A', 4), ('B', 7)) else 'mult_div'
    if d == 'OA':
        if g in ('K', '1') or (g == '2' and c in 'AB'):
            return 'add_sub'
        return 'mult_div'
    if d == 'G':
        return 'fractions' if (g, c, n) in (('1', 'A', 3), ('2', 'A', 3), ('3', 'A', 2)) else 'geometry_data'
    if d == 'MD':
        data = {('K', 'B'), ('1', 'C'), ('2', 'D'), ('3', 'B'), ('4', 'B'), ('5', 'B')}
        if (g, c) in data or (g, c) == ('4', 'C'):
            return 'geometry_data'
        return 'measurement'
    return None


def wrm_key(w):
    m = re.search(r'(Autumn|Spring|Summer)\s+Block\s+(\d+)\s*·\s*Step\s+(\d+)', w or '')
    return ({'Autumn': 0, 'Spring': 1, 'Summer': 2}[m.group(1)], int(m.group(2)), int(m.group(3))) if m else (9, 0, 0)


def main():
    lessons = json.load(open(os.path.join(ROOT, 'lessons', 'index.json')))['lessons']
    # the CCSS statements, from the site's own data (index.html, __data)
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
        codes = re.findall(r'\b([K1-5])\.(CC|OA|NBT|NF|MD|G)\.([A-Z])\.(\d+)', l.get('ccss') or '')
        if not codes or l['grade'] not in GRADES:
            continue
        g, d, c, n = codes[0]
        n = int(n)
        own = 'K' if l['grade'] == 'PK' else l['grade'].replace('G', '')
        if g != own:
            continue                       # on-grade lessons only
        s = strand_of(g, d, c, n)
        if not s:
            continue
        code = f'{g}.{d}.{c}.{n}'
        steps.setdefault((s, l['grade'], code), []).append(l)
    out = []
    for sid, name, icon, about in STRANDS:
        keys = sorted([k for k in steps if k[0] == sid], key=lambda k: (GRADES.index(k[1]), k[2].split('.')[1], k[2].split('.')[2], int(k[2].split('.')[3])))
        st = []
        for i, k in enumerate(keys):
            t = re.sub(r'\s+', ' ', txt.get(k[2], '')).strip()
            if len(t) > 120:
                t = t[:117].rsplit(' ', 1)[0] + '…'
            ls = sorted(steps[k], key=lambda l: wrm_key(l.get('wrm')))
            st.append({'level': i + 1, 'grade': k[1], 'title': t or k[2], 'ccss': k[2], 'lessons': [l['id'] for l in ls]})
        out.append({'id': sid, 'name': name, 'icon': icon, 'about': about, 'steps': st})
    doc = {
        'provisional': True,
        'about': 'PROVISIONAL - strands to be confirmed by Tim. Intervention Pathway: 7 strands, each an ordered list of steps '
                 '(low -> high, PK -> Grade 5); a step is one CCSS standard at one grade with the on-grade lessons that teach it '
                 '(lesson ids from lessons/index.json). Seeded by lessons/intervention/build_pathways.py from the strand map '
                 '(lessons/_kit/handoff/team/tests/unit_map.json) and the lessons\' CCSS codes; safe to edit by hand.',
        'schema': '{provisional, about, strands: [{id, name, icon, about, steps: [{level, grade, title, ccss, lessons: [lesson id]}]}]}',
        'grades': {g: GNAME[g] for g in GRADES},
        'strands': out,
    }
    with open(os.path.join(HERE, 'pathways.json'), 'w', encoding='utf-8') as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
        f.write('\n')
    for s in out:
        print(f"{s['name']}: {len(s['steps'])} steps, {sum(len(x['lessons']) for x in s['steps'])} lessons")


if __name__ == '__main__':
    main()
