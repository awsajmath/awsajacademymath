"""Check that units.json (Sheet Units tab) and strand_map.json (Sheet Strand Map tab) agree (HANDOFF_STREAMS 2.1, 2.2).

    python3 lessons/_kit/strands/build_strand_map.py      # exit 1 on any error; warnings do not fail

Errors: a strand name or slug not in the 8; a duplicate unit id; a unit whose grade does not match its id; bad weeks;
'count' not equal to the rows; Strand Map not exactly 8 strands x 7 grades; a cell with no unit and no 'No unit at this grade' note; a cell naming a unit that does not exist;
a cell unit of another grade or strand without a 'No own unit' borrow note; a unit with no Strand Map cell of its own.
Warnings: the handoff's count (96) differs from the Sheet; a Sheet unit with no site unit (unit_map.json) of that id.
"""
import re, sys
import strandlib as S

STRANDS = [('Counting and Place Value', 'counting-place-value'), ('Addition and Subtraction', 'addition-subtraction'),
           ('Multiplication and Division', 'multiplication-division-operations'),
           ('Fractions, Decimals and Percentages', 'fractions-decimals-percentages'), ('Measurement', 'measurement'),
           ('Geometry', 'geometry'), ('Statistics and Data', 'statistics-data'),
           ('Operations and Algebra', 'operations-algebra')]   # 8th strand (Tim, 4 Dec); strand 3 renamed, slug kept
NO_UNIT = 'No unit at this grade'   # a cell with no unit must say so (Operations and Algebra has no K or Grade 1 level)
HANDOFF_COUNT = 96


def check():
    err, warn = [], []
    U = S.units(); SM = S.jload(f'{S.HERE}/strand_map.json')
    names = dict(STRANDS)
    if [(s['name'], s['slug']) for s in U['strands']] != STRANDS: err.append('units.json strands differ from the 8 strands (HANDOFF_STREAMS section 2, plus Operations and Algebra, 4 Dec)')
    if U.get('count') != len(U['units']): err.append(f"units.json count {U.get('count')} != {len(U['units'])} rows")
    if len(U['units']) != HANDOFF_COUNT:
        warn.append(f"Sheet has {len(U['units'])} units, the handoff says {HANDOFF_COUNT} (the Sheet is the source of truth)")
    ids = {}
    for u in U['units']:
        if u['unit'] in ids: err.append(f"duplicate unit {u['unit']}")
        ids[u['unit']] = u
        if not u['unit'].startswith(u['grade'] + '.'): err.append(f"{u['unit']}: grade {u['grade']}")
        if names.get(u['strand']) != u['strand_slug']: err.append(f"{u['unit']}: strand {u['strand']!r} / slug {u['strand_slug']!r}")
        a, z = S.wk(u['start']), S.wk(u['end'])
        if not a or not z or a > z or u['weeks'] != f"{u['start']} to {u['end']}": err.append(f"{u['unit']}: weeks {u['weeks']!r}")
        for c in u['ccss']:
            if not re.match(r'^(K|\d)\.[A-Z]{1,3}\.[A-D]\.\d+(\.[A-D])?$', c): err.append(f"{u['unit']}: CCSS {c!r} not in Grade.Domain.Cluster.Standard form")
    cells = SM['cells']
    seen = {(c['strand'], c['grade']) for c in cells}
    want = {(n, g) for n, _ in STRANDS for g in S.GRADES}
    if len(cells) != len(want) or seen != want: err.append(f"strand_map.json: {len(cells)} cells; missing {sorted(want - seen)}; extra {sorted(seen - want)}")
    covered = set()
    for c in cells:
        borrow = c.get('note', '').startswith('No own unit')
        if not c['units'] and not c.get('note', '').startswith(NO_UNIT): err.append(f"{c['strand']} {c['grade']}: no units")
        for x in c['units']:
            u = ids.get(x)
            if not u: err.append(f"{c['strand']} {c['grade']}: unit {x} not in units.json"); continue
            if (u['strand'], u['grade']) != (c['strand'], c['grade']):
                if not borrow: err.append(f"{c['strand']} {c['grade']}: {x} is {u['strand']} {u['grade']} and the cell has no borrow note")
            else: covered.add(x)
        if c.get('status') not in ('To build', 'Built (pilot)'): warn.append(f"{c['strand']} {c['grade']}: status {c.get('status')!r}")
    for x, u in ids.items():
        if x not in covered: err.append(f"{x} ({u['strand']} {u['grade']}) is in no Strand Map cell of its own strand and grade")
    site = {x['id'] for x in S.unit_map()['units']}
    for x, u in ids.items():
        if x not in site: warn.append(f"{x} {u['name']}: no site unit with this id yet (unit_map.json)")
    return err, warn


if __name__ == '__main__':
    e, w = check()
    for x in w: print('warning:', x)
    for x in e: print('ERROR:', x)
    print(f'build_strand_map: {len(e)} errors, {len(w)} warnings')
    sys.exit(1 if e else 0)
