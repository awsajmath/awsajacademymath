"""Mirror of the record template Sheet changes for the 8th strand (Tim, 4 Dec), applied to the repo's copies of the
Sheet's Units tab (lessons/_kit/strands/units.json) and Strand Map tab (strand_map.json). Safe to run again.

    python3 handoff/ops-algebra-strand/sheet_mirror.py      # edits both files, writes SHEET_CHANGES.md next to this file

The Sheet is the source of truth: the same changes must be made in the Sheet (listed in SHEET_CHANGES.md), or the next
export overwrites these files. Week windows come from the patched pacing (pacing_moves.json, Standard pacing).
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
UJ = os.path.join(ROOT, 'lessons', '_kit', 'strands', 'units.json')
SM = os.path.join(ROOT, 'lessons', '_kit', 'strands', 'strand_map.json')
OLD = ('Multiplication, Division, Operations', 'multiplication-division-operations')
MD = 'Multiplication and Division'            # strand 3, new name, same slug
OA = ('Operations and Algebra', 'operations-algebra')
SHIFT = {'G2': (13, 1, 30), 'G3': (7, 1, 30), 'G4': (11, 1, 32), 'G5': (13, 2, 30)}   # grade: (OA assessment week before,
# weeks moved up, last domain week before); units in the Enrichment weeks do not move
NEW_UNITS = [   # unit, grade, name, ccss (the moved steps' own-grade codes)
    ('G2.OA.4', 'G2', 'Operations and Algebra', ['2.OA.A.1']),
    ('G3.OA.4', 'G3', 'Operations and Algebra', ['3.OA.B.5', '3.OA.D.8', '3.OA.D.9']),
    ('G4.OA.3', 'G4', 'Operations and Algebra', ['4.OA.A.3', '4.OA.C.5']),
]
RENAME = {'G5.OA.2': ('Operations and Algebra', ['5.OA.A.1', '5.OA.A.2', '5.OA.B.3'])}
TO_OA = ['PK.G.7', 'G5.OA.1', 'G5.OA.2', 'G5.OA.3']
NO_UNIT = 'No unit at this grade: the strand has no Kindergarten or Grade 1 level (Tim, 4 Dec)'


def W(n): return 'W%02d' % n
def wn(w): return int(w[1:])


def block_weeks():
    """{grade: (first, last)} of the new block, and the Standard week of G5 "Add or multiply?" """
    L = json.load(open(os.path.join(HERE, 'pacing_moves.json'), encoding='utf-8'))['site']
    out, ratio = {}, None
    for r in L:
        for g, v in r.items():
            u = [x for x in v['units'].values() if x.startswith('Operations and Algebra:')][0]
            a, z = re.findall(r'W\d+', u)
            out[g] = (a, z)
            for m in v['tracks']['standard']['moved']:
                if m['n'] == 'Add or multiply?': ratio = m['to']
    return out, ratio


CK = os.path.join(ROOT, 'lessons', '_kit', 'strands', 'ccss_k5.json')
OA_HOME = ['3.OA.B.5', '3.OA.D.8', '3.OA.D.9', '4.OA.A.3', '4.OA.C.5', '5.OA.A.1', '5.OA.A.2', '5.OA.B.3']


def ccss_homes(log):
    """ccss_k5.json (each standard's home strand; not a Sheet tab): strand 3 renamed, the operations and algebra
    standards (and their sub-standards) homed in the 8th strand."""
    C = json.load(open(CK, encoding='utf-8'))
    if any(r.get('strand') == OA[0] for r in C['standards']):
        print('ccss_k5.json: already done'); return
    for r in C['standards']:
        base = '.'.join(r['code'].split('.')[:4])
        if base in OA_HOME:
            r['strand'] = OA[0]
            if r.get('note', '').startswith(OLD[0]) or OLD[0] in r.get('note', ''): r['note'] = r['note'].replace(OLD[0], OA[0])
        elif r.get('strand') == OLD[0]:
            r['strand'] = MD
            if OLD[0] in r.get('note', ''): r['note'] = r['note'].replace(OLD[0], MD)
    C['about'] = C['about'].replace('the 7-strand home', 'the 8-strand home').replace(
        "(Tim's strands, HANDOFF_STREAMS section 2)", "(Tim's strands, HANDOFF_STREAMS section 2; Operations and Algebra added 4 Dec)")
    json.dump(C, open(CK, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    log.append(f'ccss_k5.json (repo only, not a Sheet tab): {", ".join(OA_HOME)} homed in {OA[0]}; the rest of strand 3 renamed {MD}')


def main():
    U = json.load(open(UJ, encoding='utf-8'))
    S = json.load(open(SM, encoding='utf-8'))
    log = []
    if any(s['slug'] == OA[1] for s in U['strands']):
        print('units.json: already done')
    else:
        bw, ratio = block_weeks()
        for s in U['strands']:
            if s['slug'] == OLD[1]: s['name'] = MD
        U['strands'].append({'name': OA[0], 'slug': OA[1]})
        log.append(f'Strands: rename "{OLD[0]}" to "{MD}" (slug {OLD[1]} kept); add "{OA[0]}" ({OA[1]}) as strand 8')
        ids = {u['unit'] for u in U['units']}
        for u in U['units']:
            if u['strand'] == OLD[0]: u['strand'] = MD
            g = u['grade']
            if g in SHIFT and u['unit'] not in TO_OA:
                E, s, Z = SHIFT[g]
                if wn(u['start']) > E and wn(u['end']) <= Z:
                    a, z = W(wn(u['start']) - s), W(wn(u['end']) - s)
                    log.append(f"{u['unit']} {u['name']}: weeks {u['weeks']} -> {a} to {z} (moved up {s} with its domain)")
                    u['start'], u['end'], u['weeks'] = a, z, f'{a} to {z}'
            if u['unit'] in TO_OA:
                u['strand'], u['strand_slug'] = OA
                log.append(f"{u['unit']} {u['name']}: strand -> {OA[0]}")
            if u['unit'] in RENAME:
                n, cc = RENAME[u['unit']]
                a, z = bw[g]
                log.append(f"{u['unit']}: name \"{u['name']}\" -> \"{n}\"; weeks {u['weeks']} -> {a} to {z}; CCSS + {', '.join(c for c in cc if c not in u['ccss'])}")
                u['name'] = n; u['ccss'] = sorted(set(u['ccss']) | set(cc)); u['start'], u['end'], u['weeks'] = a, z, f'{a} to {z}'
            if u['unit'] == 'G5.OA.1' and ratio:
                log.append(f"G5.OA.1 Ratio: weeks {u['weeks']} -> {ratio} to {ratio} (Add or multiply?, in the new block)")
                u['start'], u['end'], u['weeks'] = ratio, ratio, f'{ratio} to {ratio}'
        for uid, g, n, cc in NEW_UNITS:
            if uid in ids: continue
            a, z = bw[g]
            row = {'unit': uid, 'grade': g, 'strand': OA[0], 'strand_slug': OA[1], 'name': n,
                   'weeks': f'{a} to {z}', 'start': a, 'end': z, 'ccss': cc}
            last = max(i for i, u in enumerate(U['units']) if u['grade'] == g)
            U['units'].insert(last + 1, row)
            log.append(f'New unit {uid} ({g}) "{n}", {a} to {z}, CCSS {", ".join(cc)}, strand {OA[0]}')
        U['count'] = len(U['units'])
        json.dump(U, open(UJ, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    # Strand Map: rename strand 3's cells, take the moved units out, add the 8th strand's 7 cells
    if any(c['strand'] == OA[0] for c in S['cells']):
        print('strand_map.json: already done')
    else:
        mv = set(TO_OA)
        for c in S['cells']:
            if c['strand'] == OLD[0]:
                c['strand'] = MD
                gone = [x for x in c['units'] if x in mv]
                c['units'] = [x for x in c['units'] if x not in mv]
                if gone: log.append(f'Strand Map, {MD} {c["grade"]}: units {", ".join(gone)} move to {OA[0]}')
        cells = {'PK': ['PK.G.7'], 'K': [], 'G1': [], 'G2': ['G2.OA.4'], 'G3': ['G3.OA.4'], 'G4': ['G4.OA.3'],
                 'G5': ['G5.OA.2', 'G5.OA.1', 'G5.OA.3']}
        for g, us in cells.items():
            S['cells'].append({'strand': OA[0], 'grade': g, 'units': us, 'note': '' if us else NO_UNIT, 'status': 'To build'})
            log.append(f'Strand Map, {OA[0]} {g}: ' + (', '.join(us) if us else 'no unit (' + NO_UNIT + ')'))
        json.dump(S, open(SM, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    clog = []
    ccss_homes(clog)
    if clog:
        print('\n'.join(clog))
        p = os.path.join(HERE, 'SHEET_CHANGES.md')
        if os.path.exists(p) and clog[0] not in open(p, encoding='utf-8').read():
            open(p, 'a', encoding='utf-8').write(f'- {clog[0]}\n')
    if log:
        md = ['# Record template Sheet: changes for the 8th strand', '',
              'Made in the repo copies (`lessons/_kit/strands/units.json`, `strand_map.json`) by `sheet_mirror.py`.',
              '**The same changes must be made in the record template Sheet** (Units tab and Strand Map tab), or the next',
              'export overwrites them. This session has no access to the Sheet.', ''] + [f'- {x}' for x in log]
        open(os.path.join(HERE, 'SHEET_CHANGES.md'), 'w', encoding='utf-8').write('\n'.join(md) + '\n')
        print('\n'.join(log))


if __name__ == '__main__':
    main()
