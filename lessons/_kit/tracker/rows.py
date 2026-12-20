"""Rows for the student skills tracker (Tim 17 Dec): every K-5 CCSS standard (top level) and every K-5 EE in
home/std_index.json, each with its intervention strand (code_strand.json + OVERRIDE), grade, words and lessons.
PK4 rows = the K codes that PK4 lessons on each strand are tagged with (Tim's pick: PK4 rows using K codes)."""
import json, os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
H = os.path.dirname(os.path.abspath(__file__))
SI = json.load(open(f'{R}/home/std_index.json'))
CS = json.load(open(f'{H}/code_strand.json'))
ICAN = json.load(open(f'{H}/ican.json')) if os.path.exists(f'{H}/ican.json') else {}
OVERRIDE = {  # strand chosen by the standard's meaning where the lesson count is split or missing
    'K.OA.A.3': 'addition-subtraction', 'K.MD.B.3': 'statistics-data', 'M.EE.K.MD.3': 'statistics-data',
    '2.NBT.A.2': 'counting-place-value', 'M.EE.2.NBT.2': 'counting-place-value',
    '3.OA.D.8': 'operations-algebra', '4.OA.A.3': 'operations-algebra', 'M.EE.4.OA.3': 'operations-algebra',
    '4.OA.C.5': 'operations-algebra', 'M.EE.4.OA.5': 'operations-algebra',
    '5.NBT.A.2': 'counting-place-value', '5.NF.B.5': 'fractions-decimals-percentages',
    '2.MD.B.6': 'measurement', 'M.EE.2.MD.6': 'measurement', '2.G.A.2': 'geometry', 'M.EE.3.G.2': 'geometry',
    '3.NF.A.3': 'fractions-decimals-percentages', 'M.EE.3.NF.3.a': 'fractions-decimals-percentages',
    '4.NBT.B.4': 'addition-subtraction', 'M.EE.4.NBT.4': 'addition-subtraction',
    '2.MD.D.9': 'statistics-data', '3.MD.B.4': 'statistics-data', '4.MD.B.4': 'statistics-data', '5.MD.B.2': 'statistics-data',
    'M.EE.2.MD.9': 'statistics-data', 'M.EE.4.MD.4': 'statistics-data', 'M.EE.5.MD.2': 'statistics-data',
    '2.OA.A.1': 'addition-subtraction', 'M.EE.3.OA.6': 'addition-subtraction', 'M.EE.1.G.3': 'geometry',
    'M.EE.5.NBT.3.a': 'counting-place-value', 'M.EE.5.NBT.2': 'counting-place-value', 'M.EE.5.NBT.4': 'addition-subtraction',
    'M.EE.5.MD.3.a': 'geometry',
    '1.G.A.3': 'fractions-decimals-percentages', '2.G.A.3': 'fractions-decimals-percentages', '3.G.A.2': 'fractions-decimals-percentages',
}
GORD = ['PK', 'K', '1', '2', '3', '4', '5']
GNAME = {'PK': 'PK4', 'K': 'Kindergarten', '1': 'Grade 1', '2': 'Grade 2', '3': 'Grade 3', '4': 'Grade 4', '5': 'Grade 5'}
def nat(c): return [int(x) if x.isdigit() else x.lower() for x in re.split(r'(\d+)', c)]
def grade_of(c):
    p = c.split('.')
    return p[2] if p[0] == 'M' else p[0]
def strand_of(c): return OVERRIDE.get(c) or CS['code'].get(c) or CS['code'].get('.'.join(c.split('.')[:4]))
def lessons(c):
    L = SI['l']; g = grade_of(c); gl = 'K' if g == 'K' else 'G' + g
    ls = [L[i] for i in SI['by'].get(c, [])]
    ls.sort(key=lambda x: (x[1] != gl, GORD.index(x[1].lstrip('G')) if x[1].lstrip('G') in GORD else 9, x[2]))
    return [{'slug': x[0], 'grade': x[1], 'title': x[2]} for x in ls]
def clean(t): return re.sub(r'\s+', ' ', re.sub(r'[*]|(?<=[a-z])\d(?=[ .,*])', '', t)).strip()
def build(kind):
    src = SI['cc'] if kind == 'cc' else SI['ee']
    rows = []
    for c, t in src.items():
        g = grade_of(c)
        if g not in GORD: continue
        if kind == 'cc' and len(c.split('.')) != 4: continue   # top-level standards only
        s = strand_of(c)
        if not s: raise SystemExit('no strand for ' + c)
        rows.append({'code': c, 'grade': g, 'strand': s, 'text': clean(t), 'ican': ICAN.get(c, ''), 'lessons': lessons(c)})
    if kind == 'ee':   # the index splits combined EEs (e.g. EE.3.NF.1-3) into codes with the same words: one row each
        seen = {}
        for r in rows:
            k = (r['grade'], r['strand'], r['text'])
            if k in seen:
                a = seen[k]; a['codes'].append(r['code'])
                a['lessons'] += [l for l in r['lessons'] if l not in a['lessons']]
            else:
                r['codes'] = [r['code']]; seen[k] = r
        rows = list(seen.values())
        for r in rows:
            if len(r['codes']) > 1:
                r['codes'].sort(key=nat); r['code'] = r['codes'][0]
                last = r['codes'][-1].split('.')[4]
                r['code'] = r['codes'][0].rsplit('.', 1)[0] if r['codes'][0].count('.') > 4 else r['codes'][0]
                r['code'] += '-' + last
                r['ican'] = ICAN.get(r['code'], '')
    if kind == 'cc':   # PK4 rows: K codes the strand's PK4 lessons carry
        for s, codes in CS['pk'].items():
            for c in codes:
                if c.startswith('K.') and c in src:
                    rows.append({'code': c, 'grade': 'PK', 'strand': s, 'text': clean(src[c]), 'ican': ICAN.get('PK:' + c, ICAN.get(c, '')),
                                 'lessons': [l for l in lessons(c) if l['grade'] == 'PK']})
    rows.sort(key=lambda r: (CS['order'].index(r['strand']), GORD.index(r['grade']), nat(r['code'])))
    return rows
if __name__ == '__main__':
    import collections
    for k in ('cc', 'ee'):
        rs = build(k); c = collections.Counter((r['strand'], r['grade']) for r in rs)
        print(k, len(rs), 'missing ican', sum(not r['ican'] for r in rs))
        for s in CS['order']: print('  ', s[:22].ljust(22), ' '.join(f"{g}:{c.get((s,g),0)}" for g in GORD))
    json.dump({'cc': build('cc'), 'ee': build('ee')}, open('/tmp/tracker_rows.json', 'w'), indent=1)
