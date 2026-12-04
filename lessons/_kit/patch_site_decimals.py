"""Decimals start where the CCSS starts them (Tim, 27 Nov 2026): rewrite the site's calendar, units and
assessment lists in index.html (the gzipped __data block) and the pacing copy in handoff/scripts/pacing.json.

    cd lessons/_kit && python3 patch_site_decimals.py ../../index.html          # then: python3 -c "import spaced, json; ..."

CCSS: G3 no decimals (fractions only, 3.NF); G4 decimal notation for tenths and hundredths only (4.NF.C.5-7, money
and measures 4.MD.A.2); G5 decimals to thousandths and operations to hundredths (5.NBT.A.1-4, 5.NBT.B.7);
percentages are G6 (6.RP.A.3c), not in K-G5. What this script does (all three pacing tracks):
  G3  every decimal step (WRM Y4 blocks 8 and 9, "Write money using decimals") leaves the calendar; the freed slots get
      G3 CCSS review lessons (3.OA fluency, 3.NF, 3.MD), marked rv (review). Units tab: Decimals A/B units and the
      money step leave Grade 3. The lesson files stay (defs/g3_*.py), not linked.
  G4  thousandths, decimal rounding, decimal + - x / (WRM Y5 summer block 12) and percentages leave the calendar.
      Decimals are introduced from fractions with denominators 10 and 100: the G3 tenths/hundredths lessons are
      copied in (g = G3) before the G4 decimal lessons, then compare/order (G3), halves and quarters, money.
      Freed enrichment weeks (W33-W36) get G4 CCSS review lessons. Support pills for decimal lessons before W17 go.
  G5  percentage lessons and "Pie charts with percentages" leave the calendar (files kept); the freed weeks
      (W35-W37) get the G4 decimal add/subtract lessons G4 no longer teaches (copied in, g = G4, 5.NBT.B.7/A.2).
      Percentage support pills go.
Safe to run again: a step that is already gone is not found, and nothing is added twice.
"""
import base64, copy, gzip, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TRACKS = ('standard', 'priority', 'essential')   # Essential pacing; the old key 'intervention' is still read
MARK = 'dec27'          # tag on every step this script adds, so a second run finds them


def norm(t):
    return re.sub(r'[^a-z0-9]+', ' ', (t or '').lower()).strip()


# ---------------------------------------------------------------- what leaves each grade
G3_OUT = lambda s: (s.get('b') in (8, 9) and not s.get('g')) or norm(s.get('n')) == 'write money using decimals'
G4_OUT_TITLES = {norm(t) for t in [
    'Thousandths as fractions', 'Thousandths as decimals', 'Thousandths on a place value chart',
    'Order and compare decimals (same number of decimal places)', 'Order and compare any decimals with up to 3 decimal places',
    'Round to the nearest whole number', 'Round to 1 decimal place',
    'Understand percentages', 'Percentages as fractions', 'Percentages as decimals', 'Equivalent fractions, decimals and percentages']}


def G4_OUT(s):
    if s.get('g'): return False
    if norm(s.get('n')) in G4_OUT_TITLES: return True
    return s.get('b') == 12            # WRM Y5 summer block 12: decimal + - x / (5.NBT.A.2, 5.NBT.B.7)


G5_OUT = lambda s: (not s.get('g')) and ((s.get('b') == 9 and s.get('s') in (3, 4, 5, 6, 7, 8, 9))
                                         or norm(s.get('n')) == 'pie charts with percentages')

# ---------------------------------------------------------------- what comes in
# (title, source grade or None) looked up in the site's own pacing so block, step and standards are the real ones
G3_REVIEW = [  # G3 CCSS that needs more time (tests/gaps_by_lesson.md, coverage.json "not covered" / "partly")
    ('6 times-table and division facts', None), ('7 times-table and division facts', None),
    ('9 times-table and division facts', None), ('Factor pairs', None),
    ('Two-step word problems with the four operations', None), ('Fractions on a number line', 'G2'),
    ('Equivalent fractions on a number line', None), ('Equivalent fraction families', None),
    ('Compare and order non-unit fractions', 'G2'), ('Understand improper fractions', None),
    ('Count squares', None), ('Area as multiplication', None), ('Distributive and additive area', None),
    ('Perimeter of regular polygons', None), ('Hours, minutes and seconds', None), ('Add and subtract mass', 'G2'),
    ('Interpret charts', None), ('Comparison, sum and difference', None),
    ('Build a line plot from inch measurements', None), ('12 times-table and division facts', None),
    ('Multiply by 1 and 0', None), ('Perimeter of a rectangle', None), ('Convert between analogue and digital times', None),
]
G4_REVIEW = [  # G4 CCSS that needs more time (domain-test gaps: 4.NBT.A.2-3, 4.NBT.B.4-6, 4.NF.B.4, 4.NF.C.7, 4.MD, 4.G)
    ('Read and write numbers to 1,000,000', None), ('Compare and order numbers to 1,000,000', None),
    ('Round within 1,000,000', None), ('Add whole numbers with more than four digits', None),
    ('Subtract whole numbers with more than four digits', None), ('Multiply up to a 4-digit number by a 1-digit number', None),
    ('Multiply a 2-digit number by a 2-digit number', None), ('Divide a 4-digit number by a 1-digit number', None),
    ('Multiply a non-unit fraction by an integer', None), ('Compare decimals', 'G3'),
    ('Measurement word problems: distance, time, mass, money and capacity', None), ('Area of rectangles', None),
    ('Classify angles', None), ('Measure angles up to 180°', None), ('Divide with remainders', None),
    ('Perimeter of rectangles', None),
]
# G4 decimals: tenths and hundredths, introduced from fractions with denominators 10 and 100 (G3 lessons copied in)
G4_DEC = {  # standard track, weeks W17-W20, in teaching order (kept G4 steps by title, G3 ones copied in)
    'W17': [('Fraction of an amount', None), ('Find the whole', None), ('Use fractions as operators', None),
            ('Tenths as fractions', 'G3'), ('Tenths as decimals', 'G3')],
    'W18': [('Tenths on a place value chart', 'G3'), ('Tenths on a number line', 'G3'), ('Hundredths as fractions', 'G3'),
            ('Hundredths as decimals', 'G3'), ('Hundredths on a place value chart', 'G3')],
    'W19': [('Decimals up to 2 decimal places', None), ('Equivalent fractions and decimals (tenths)', None),
            ('Equivalent fractions and decimals (hundredths)', None), ('Add tenths and hundredths (rename tenths as hundredths)', None),
            ('Equivalent fractions and decimals', None)],
    'W20': [('Halves and quarters as decimals', 'G3'), ('Compare decimals', 'G3'), ('Order decimals', 'G3'),
            ('Write money using decimals', 'G3')],
}
G4_DEC_QUEUE = [('Hundredths as decimals', 'G3'), ('Compare decimals', 'G3'), ('Order decimals', 'G3'),   # priority and
                ('Write money using decimals', 'G3'), ('Halves and quarters as decimals', 'G3')]         # essential tracks
G5_IN = [  # what G4 no longer teaches, copied into G5 (5.NBT.B.7, 5.NBT.A.2)
    ('Use known facts to add and subtract decimals within 1', 'G4'), ('Complements to 1', 'G4'),
    ('Add and subtract decimals across 1', 'G4'), ('Add decimals with different numbers of decimal places', 'G4'),
    ('Subtract decimals with different numbers of decimal places', 'G4'),
    ('Efficient strategies for adding and subtracting decimals', 'G4'), ('Decimal sequences', 'G4'),
    ('Multiply and divide decimals - missing values', 'G4'),
]
# the standards these steps carry in their new grade
NEW_CODES = {
    'tenths as fractions': ['4.NF.C.6'], 'tenths as decimals': ['4.NF.C.6'], 'tenths on a place value chart': ['4.NF.C.6'],
    'tenths on a number line': ['4.NF.C.6'], 'hundredths as fractions': ['4.NF.C.5', '4.NF.C.6'],
    'hundredths as decimals': ['4.NF.C.6'], 'hundredths on a place value chart': ['4.NF.C.6'],
    'halves and quarters as decimals': ['4.NF.C.6'], 'compare decimals': ['4.NF.C.7'], 'order decimals': ['4.NF.C.7'],
    'write money using decimals': ['4.MD.A.2', '4.NF.C.6'],
    'use known facts to add and subtract decimals within 1': ['5.NBT.B.7'], 'complements to 1': ['5.NBT.B.7'],
    'add and subtract decimals across 1': ['5.NBT.B.7'], 'add decimals with different numbers of decimal places': ['5.NBT.B.7'],
    'subtract decimals with different numbers of decimal places': ['5.NBT.B.7'],
    'efficient strategies for adding and subtracting decimals': ['5.NBT.B.7'], 'decimal sequences': ['5.NBT.B.7', '5.OA.B.3'],
    'multiply and divide decimals missing values': ['5.NBT.A.2'],
}


def find_step(P, grade, title):
    """The step as it stands on that grade's standard track (or any track), so b/s/c are the site's own."""
    k = norm(title)
    for tr in TRACKS:
        for w in P['grades'][grade]['weeks']:
            for s in w['t'].get(tr, {}).get('st', []):
                if norm(s.get('n')) == k and not s.get('g'):
                    return s
    for w in P['grades'][grade]['weeks']:          # copied-in step on that grade (e.g. G3 "Tenths on a number line" in G4)
        for s in w['t'].get('standard', {}).get('st', []):
            if norm(s.get('n')) == k: return s
    for G in P['grades'].values():                 # second run: the step now lives only as a copy in another grade
        for w in G['weeks']:
            for tr in TRACKS:
                for s in w['t'].get(tr, {}).get('st', []):
                    if norm(s.get('n')) == k and s.get('g') == grade: return s
    raise KeyError(f'{grade}: no step "{title}"')


def make(P, home, title, src, review=False, ORIG=None):
    """A step for grade `home`: the lesson `title` of grade src (None = home), copied in (g) or as review (rv)."""
    g = src or home
    s = copy.deepcopy(find_step(ORIG or P, g, title))
    s.pop('e', None); s.pop('rv', None); s.pop('g', None)
    if g != home: s['g'] = g
    if norm(title) in NEW_CODES: s['c'] = list(NEW_CODES[norm(title)])
    if review: s['rv'] = 1
    s['x'] = MARK
    return s


def is_ours(s): return s.get('x') == MARK


def patch_pacing(P):
    ORIG = copy.deepcopy(P)
    log = []
    W = lambda g: P['grades'][g]['weeks']

    def replace(g, out, queue_items, weeks=None, review=False):
        for tr in TRACKS:
            q = [make(P, g, t, src, review, ORIG) for t, src in queue_items]
            used = {(norm(s.get('n')), s.get('g')) for w in W(g) for s in w['t'].get(tr, {}).get('st', []) if is_ours(s)}
            q = [s for s in q if (norm(s['n']), s.get('g')) not in used]
            for w in W(g):
                if weeks and w['wk'] not in weeks: continue
                T = (w['t'].get(tr) or w['t'].get({'essential': 'intervention'}.get(tr, tr)))
                if not T: continue
                new = []
                for s in T.get('st', []):
                    if s.get('f') in ('exam', 'map') or not out(s):
                        new.append(s); continue
                    log.append(f'{g} {w["wk"]} {tr}: out "{s["n"]}"')
                    if q:
                        r = q.pop(0); new.append(r)
                        log.append(f'{g} {w["wk"]} {tr}: in  "{r["n"]}"' + (f' (copied in from {r["g"]})' if r.get('g') else '') + (' (review)' if r.get('rv') else ''))
                T['st'] = new

    # G3: decimals out, review in
    replace('G3', G3_OUT, G3_REVIEW, review=True)
    # G4 W17-W20 standard: the new decimal sequence
    for w in W('G4'):
        if w['wk'] in G4_DEC:
            T = w['t']['standard']
            if any(is_ours(s) for s in T['st']): continue          # already done
            keep = [s for s in T['st'] if s.get('f') in ('exam', 'map')]
            new = [make(P, 'G4', t, src, False, ORIG) if src else copy.deepcopy(find_step(ORIG, 'G4', t)) for t, src in G4_DEC[w['wk']]]
            if not any(is_ours(s) for s in new): new[-1]['x'] = MARK
            names = {norm(x['n']) for x in new}
            for s in T['st']:
                if s.get('f') not in ('exam', 'map') and norm(s['n']) not in names: log.append(f'G4 {w["wk"]} standard: out "{s["n"]}"')
            had = {norm(x['n']) for x in T['st']}
            for s in new:
                if norm(s['n']) not in had: log.append(f'G4 {w["wk"]} standard: in  "{s["n"]}"' + (f' (copied in from {s["g"]})' if s.get('g') else ''))
            T['st'] = keep + new
    # G4 other tracks, W17-W21: decimals out, G3 tenths/hundredths lessons in
    for tr in ('priority', 'essential'):
        q = [make(P, 'G4', t, src, False, ORIG) for t, src in G4_DEC_QUEUE]
        have = {norm(s['n']) for w in W('G4') for s in w['t'].get(tr, {}).get('st', [])}
        q = [s for s in q if norm(s['n']) not in have]
        for w in W('G4'):
            if not ('W17' <= w['wk'] <= 'W21'): continue
            T = (w['t'].get(tr) or w['t'].get({'essential': 'intervention'}.get(tr, tr)))
            if not T: continue
            new = []
            for s in T['st']:
                if s.get('f') in ('exam', 'map') or not G4_OUT(s): new.append(s); continue
                log.append(f'G4 {w["wk"]} {tr}: out "{s["n"]}"')
                if q:
                    r = q.pop(0); new.append(r); log.append(f'G4 {w["wk"]} {tr}: in  "{r["n"]}" (copied in from G3)')
            T['st'] = new
    # G4 later weeks (W22+): decimal ops, rounding out; G4 review in
    replace('G4', G4_OUT, G4_REVIEW, weeks={w['wk'] for w in W('G4') if w['wk'] >= 'W22'}, review=True)
    # G5: percentages out, G4 decimal + - lessons in
    replace('G5', G5_OUT, G5_IN)

    # support pills: G4 decimal pills before W17 (decimals not yet taught) and every percentage pill in G4/G5
    PCT = re.compile(r'percent', re.I)
    DEC = re.compile(r'decimal|tenth|hundredth|thousandth', re.I)
    for g in ('G4', 'G5'):
        for w in W(g):
            for tr in TRACKS:
                T = (w['t'].get(tr) or w['t'].get({'essential': 'intervention'}.get(tr, tr)))
                if not T or not T.get('pl'): continue
                before = len(T['pl'])
                T['pl'] = [p for p in T['pl'] if not (PCT.search(p['name']) or (g == 'G4' and w['wk'] < 'W17' and DEC.search(p['name'])))]
                if len(T['pl']) != before: log.append(f'{g} {w["wk"]} {tr}: {before - len(T["pl"])} support pill(s) out')
        for k, u in P['grades'][g]['units'].items():
            pills = u.get('pills') or []
            pre = (g == 'G4' and k in ('1', '2'))            # G4 NBT (W01-W08) and OA (W08-W11) units come before decimals
            keep = [p for p in pills if not (PCT.search(p['name']) or (pre and DEC.search(p['name'])))]
            if len(keep) != len(pills): log.append(f'{g} unit {k}: {len(pills) - len(keep)} support pill(s) out'); u['pills'] = keep
    return log


# ---------------------------------------------------------------- Units tab (CURRICULUM) and assessments
TAG = {'G3': 'Y4/Gr.3', 'G4': 'Y5/Gr.4'}


def patch_curriculum(C, P):
    log = []
    dom = lambda g, code: next(d for d in C['grades'][g]['domains'] if d['code'] == code)
    unit = lambda g, code, name: next((u for u in dom(g, code)['coreUnits'] if u['name'] == name), None)

    # G3: Decimals A and B leave the units; the money unit loses "Write money using decimals"
    nf = dom('G3', 'NF')
    out = [u for u in nf['coreUnits'] if u['name'] in ('Decimals A', 'Decimals B')]
    if out:
        nf['coreUnits'] = [u for u in nf['coreUnits'] if u not in out]
        log.append('Units G3 NF: removed units ' + ', '.join(f'"{u["name"]}" ({len(u["steps"])} steps)' for u in out))
    money = unit('G3', 'MD', 'Money')
    if money:
        n0 = len(money['steps'])
        money['steps'] = [s for s in money['steps'] if norm(s['title']) != 'write money using decimals']
        for s in money['steps']:
            if 'No decimals in Grade 3' not in s['note']:
                s['note'] = (s['note'] + ' ' if s['note'] else '') + 'No decimals in Grade 3 (CCSS): write amounts as QR ___ and ___ dh; decimal notation starts in Grade 4 (4.MD.A.2).'
        if len(money['steps']) != n0: log.append('Units G3 MD Money: removed "Write money using decimals" (now taught in Grade 4)')
    for d in C['grades']['G3']['domains']:
        n0 = len(d.get('enrich') or [])
        d['enrich'] = [s for s in d.get('enrich') or [] if not re.search(r'decimal|tenth|hundredth|percent', s['title'], re.I)]
        if len(d['enrich']) != n0: log.append(f'Units G3 {d["code"]} enrichment: {n0 - len(d["enrich"])} decimal step(s) out')

    # G4 NF unit 3: tenths and hundredths only, introduced from fractions (G3 lessons copied in); no thousandths, rounding, percentages
    u = unit('G4', 'NF', 'Decimals and Percentages') or unit('G4', 'NF', 'Decimals (tenths and hundredths)')
    if u and u['name'] == 'Decimals and Percentages':
        kept = [s for s in u['steps'] if norm(s['title']) not in G4_OUT_TITLES]
        gone = [s['title'] for s in u['steps'] if s not in kept]
        note = 'Copied in from Grade 3 (White Rose Year 4). CCSS 4.NF.C: decimals start in Grade 4, from fractions with denominators 10 and 100.'
        add = []
        for t in ['Tenths as fractions', 'Tenths as decimals', 'Tenths on a place value chart', 'Tenths on a number line',
                  'Hundredths as fractions', 'Hundredths as decimals', 'Hundredths on a place value chart']:
            add.append(dict(title=f'{TAG["G3"]} · {t}', ccss=NEW_CODES[norm(t)], note=note, flag='native'))
        tail = [dict(title=f'{TAG["G3"]} · {t}', ccss=NEW_CODES[norm(t)], note=note, flag='native')
                for t in ['Halves and quarters as decimals', 'Compare decimals', 'Order decimals', 'Write money using decimals']]
        for s in kept:
            s['note'] = re.sub(r'\s*$', '', s['note'])
        steps = add + kept + tail
        for i, s in enumerate(steps, 1): s['num'] = i
        u['steps'] = steps
        u['name'] = 'Decimals (tenths and hundredths)'
        log.append(f'Units G4 NF: "Decimals and Percentages" -> "Decimals (tenths and hundredths)": out {gone}; in 11 Grade 3 lessons')
    nbt = dom('G4', 'NBT')
    dec = next((x for x in nbt['coreUnits'] if x['name'] == 'Decimals'), None)
    if dec:
        nbt['coreUnits'] = [x for x in nbt['coreUnits'] if x is not dec]
        log.append(f'Units G4 NBT: removed unit "Decimals" ({len(dec["steps"])} steps: decimal + - x / is 5.NBT; the add/subtract lessons are copied into Grade 5)')
    for d in C['grades']['G4']['domains']:
        n0 = len(d.get('enrich') or [])
        d['enrich'] = [s for s in d.get('enrich') or [] if not re.search(r'percent|thousandth', s['title'], re.I)]
        if len(d['enrich']) != n0: log.append(f'Units G4 {d["code"]} enrichment: {n0 - len(d["enrich"])} step(s) out')

    # G5: percentages leave; the G4 decimal add/subtract lessons come in (Decimals unit)
    u5 = unit('G5', 'NF', 'Fractions, Decimals and Percentages')
    if u5:
        n0 = len(u5['steps'])
        u5['steps'] = [s for s in u5['steps'] if not re.search(r'percent', s['title'], re.I)]
        u5['name'] = 'Fractions and Decimals'
        log.append(f'Units G5 NF: "Fractions, Decimals and Percentages" -> "Fractions and Decimals": {n0 - len(u5["steps"])} percentage steps out')
    st = unit('G5', 'MD', 'Statistics')
    if st and any(norm(s['title']) == 'pie charts with percentages' for s in st['steps']):
        st['steps'] = [s for s in st['steps'] if norm(s['title']) != 'pie charts with percentages']
        log.append('Units G5 MD Statistics: "Pie charts with percentages" out')
    d5 = unit('G5', 'NBT', 'Decimals')
    if d5 and not any(s['title'].startswith(TAG['G4']) for s in d5['steps']):
        n = max(s['num'] for s in d5['steps'])
        for t, _ in G5_IN:
            n += 1
            d5['steps'].append(dict(num=n, title=f'{TAG["G4"]} · {t}', ccss=NEW_CODES[norm(t)], flag='native',
                                    note='Copied in from Grade 4 (White Rose Year 5). Decimal + and - is 5.NBT.B.7 (Grade 5), so Grade 4 no longer teaches it.'))
        log.append(f'Units G5 NBT Decimals: in {len(G5_IN)} Grade 4 decimal lessons')
    for d in C['grades']['G5']['domains']:
        n0 = len(d.get('enrich') or [])
        d['enrich'] = [s for s in d.get('enrich') or [] if not re.search(r'percent', s['title'], re.I)]
        if len(d['enrich']) != n0: log.append(f'Units G5 {d["code"]} enrichment: {n0 - len(d["enrich"])} percentage step(s) out')
    return log


def patch_assess(D):
    """End-of-block papers follow the lessons: G3 decimal papers move to G4, G4 decimal + - paper to G5."""
    log = []
    A = D['ASSESS']
    def move(src, dst, b, name):
        row = next((r for r in A[src] if r['b'] == b), None)
        if not row: return
        A[src] = [r for r in A[src] if r is not row]
        row = dict(row, b=f'{TAG[src].split("/")[0]}·{b}', n=name)
        A[dst].append(row)
        log.append(f'ASSESS: {src} B{b} -> {dst} "{name}"')
    move('G3', 'G4', 8, 'Decimals A (Grade 3 paper, now taught in Grade 4: skip the divide by 10 and 100 questions)')
    move('G3', 'G4', 9, 'Decimals B (Grade 3 paper, now taught in Grade 4: skip partitioning and rounding questions)')
    move('G4', 'G5', 12, 'Decimals: add and subtract (Grade 4 paper, now taught in Grade 5)')
    for g, b, n in [('G3', 10, 'Money (White Rose paper uses decimals: Grade 3 writes QR ___ and ___ dh, decimals start in Grade 4)'),
                    ('G4', 7, 'Decimals and percentages (skip the thousandths, rounding and percentage questions: Grade 4 is tenths and hundredths)'),
                    ('G5', 9, 'Fractions, decimals and percentages (skip the percentage questions: percentages are Grade 6)')]:
        for r in A[g]:
            if r['b'] == b and r['n'] != n: r['n'] = n; log.append(f'ASSESS: {g} B{b} renamed "{n}"')
    return log


def main():
    site = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', 'index.html')
    s = open(site, encoding='utf-8').read()
    m = re.search(r'(<script id="__data"[^>]*>)(.*?)(</script>)', s, re.S)
    D = json.loads(gzip.decompress(base64.b64decode(m.group(2).strip())))
    log = patch_pacing(D['PACING']) + patch_curriculum(D['CURRICULUM'], D['PACING']) + patch_assess(D)
    blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
    s = s[:m.start(2)] + blob + s[m.end(2):]
    open(site, 'w', encoding='utf-8').write(s)
    # the pacing copy the kit reads (spaced.py builds schedule.json from it)
    pj = os.path.join(HERE, 'handoff', 'scripts', 'pacing.json')
    P = json.load(open(pj, encoding='utf-8'))
    log2 = patch_pacing(P)
    json.dump(P, open(pj, 'w', encoding='utf-8'), ensure_ascii=False)
    import spaced
    json.dump(spaced.build_schedule(pj), open(spaced.SCHEDULE, 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
    print('\n'.join(log))
    print(f'site: {len(log)} changes; pacing.json: {len(log2)} changes; schedule.json rebuilt')


if __name__ == '__main__':
    main()
