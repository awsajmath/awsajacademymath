"""Enrichment (beyond CCSS) (Tim, 27 Nov 2026): a lesson beyond the K-5 Common Core stays published (live, READY on
the site) but leaves its grade's calendar, Units tab and unit tests, and is listed under "Enrichment (beyond CCSS)".

    cd lessons/_kit && python3 patch_site_enrich.py ../../index.html

Which lessons: every def with L['enrichment'] (True, or the reason as text), e.g. the G5 pie charts (White Rose Year 6,
not in the K-5 CCSS). To move another lesson later: put L['enrichment'] = "why" in its def, add a review lesson for its
grade to REVIEW below if its slots should be filled, run this script, re-render the lesson (render_site.py) and
publish. What the script does (same conventions as patch_site_decimals.py):
  PACING      the step leaves every track (standard, priority, intervention) of its grade; each freed slot gets the
              next lesson in REVIEW[grade] (a grade-level CCSS review lesson, marked rv; tag x = MARK). Support pills
              with the title go too. Same edits to handoff/scripts/pacing.json; schedule.json rebuilt.
  CURRICULUM  the step leaves the Units tab (core units and support lists).
  ASSESS      the grade's White Rose end-of-block paper says which questions to skip (RENAME below).
  ENRICH      window.ENRICH[grade] = [{t, c, why, was}] in the site data: the "Enrichment (beyond CCSS)" list at the end
              of the grade's Weekly Pacing and Units tabs (drawn by patch_site_lessons.py, with the READY menu).
Safe to run again: a step that is already gone is not found, nothing is added twice, and "was" (the old weeks) is kept.
"""
import base64, copy, gzip, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
TRACKS = ('standard', 'priority', 'intervention')
MARK = 'enr27'
GRADE_ID = {'PK4': 'PK', 'Kindergarten': 'K', 'Grade 1': 'G1', 'Grade 2': 'G2', 'Grade 3': 'G3', 'Grade 4': 'G4', 'Grade 5': 'G5'}


def norm(t):
    return re.sub(r'[^a-z0-9]+', ' ', (t or '').lower()).strip()


# grade-level CCSS review lessons for the freed slots, in order (title as on the site pacing, source grade or None)
REVIEW = {
    # G5 pie charts out of the enrichment weeks (W36-W38): data and graphing that IS Grade 5 CCSS, both built
    'G5': [('Fraction line plots', None),           # 5.MD.B.2 line plots with fractions (Awsaj lesson, the G5 data standard)
           ('The first quadrant', None),            # 5.G.A.2 graph points to show real-world data
           # G5 Circles out (W37 standard; review 6, Tim 27 Nov): the G5 shape standard instead
           ('Classify two-dimensional figures in a hierarchy', None)],   # 5.G.B.3, 5.G.B.4
}
# White Rose end-of-block papers that test an enrichment lesson: (grade, block) -> new name
RENAME = {
    ('G5', 11): 'Statistics (skip the pie chart questions: pie charts are enrichment, beyond CCSS)',
    ('G5', 12): 'Shape (skip the circle questions: circles are enrichment, beyond CCSS)',
}


def enrichment_lessons():
    """{grade: [(title, reason, def ccss codes)]} from the defs (L['enrichment'])."""
    import lessons
    out = {}
    for L in lessons.LESSONS:
        e = L.get('enrichment')
        if not e: continue
        g = GRADE_ID.get(L['grade'], L['grade'])
        why = e if isinstance(e, str) else 'Beyond CCSS: not on the grade calendar or unit tests.'
        out.setdefault(g, []).append((L['title'], why, [c.strip() for c in (L.get('ccss') or '').split(',') if c.strip()]))
    return out


def find_step(P, grade, title):
    k = norm(title)
    for tr in TRACKS:
        for w in P['grades'][grade]['weeks']:
            for s in w['t'].get(tr, {}).get('st', []):
                if norm(s.get('n')) == k and not s.get('g') and s.get('x') != MARK:
                    return s
    raise KeyError(f'{grade}: no step "{title}"')


def make(P, home, title, src):
    g = src or home
    s = copy.deepcopy(find_step(P, g, title))
    s.pop('e', None); s.pop('g', None)
    if g != home: s['g'] = g
    s['rv'] = 1
    s['x'] = MARK
    return s


def patch_pacing(P, EN):
    ORIG = copy.deepcopy(P)
    log, was, codes = [], {}, {}
    for g, items in EN.items():
        out = {norm(t) for t, *_ in items}
        W = P['grades'][g]['weeks']
        for tr in TRACKS:
            q = [make(ORIG, g, t, src) for t, src in REVIEW.get(g, [])]
            used = {norm(s.get('n')) for w in W for s in w['t'].get(tr, {}).get('st', []) if s.get('x') == MARK}
            q = [s for s in q if norm(s['n']) not in used]
            for w in W:
                T = w['t'].get(tr)
                if not T: continue
                new = []
                for s in T.get('st', []):
                    if s.get('f') in ('exam', 'map') or norm(s.get('n')) not in out or s.get('x') == MARK:
                        new.append(s); continue
                    k = norm(s['n'])
                    was.setdefault(k, []).append(f'{w["wk"]} {tr}')
                    if s.get('c'): codes.setdefault(k, s['c'])
                    log.append(f'{g} {w["wk"]} {tr}: out "{s["n"]}" (enrichment)')
                    if q:
                        r = q.pop(0); new.append(r)
                        log.append(f'{g} {w["wk"]} {tr}: in  "{r["n"]}" (review)')
                T['st'] = new
                if T.get('pl'):
                    n0 = len(T['pl']); T['pl'] = [p for p in T['pl'] if norm(p.get('name')) not in out]
                    if len(T['pl']) != n0: log.append(f'{g} {w["wk"]} {tr}: {n0 - len(T["pl"])} support pill(s) out')
        for k, u in P['grades'][g].get('units', {}).items():
            pills = u.get('pills') or []
            keep = [p for p in pills if norm(p.get('name')) not in out]
            if len(keep) != len(pills): u['pills'] = keep; log.append(f'{g} unit {k}: {len(pills) - len(keep)} support pill(s) out')
    return log, was, codes


def patch_curriculum(C, EN):
    log, codes = [], {}
    for g, items in EN.items():
        out = {norm(t) for t, *_ in items}
        for d in C['grades'][g]['domains']:
            for u in d['coreUnits']:
                gone = [s for s in u['steps'] if norm(s['title']) in out]
                if gone:
                    for s in gone: codes.setdefault(norm(s['title']), s.get('ccss') or [])
                    u['steps'] = [s for s in u['steps'] if s not in gone]
                    log.append(f'Units {g} {d["code"]} {u["name"]}: out ' + ', '.join(f'"{s["title"]}"' for s in gone))
            n0 = len(d.get('enrich') or [])
            d['enrich'] = [s for s in d.get('enrich') or [] if norm(s['title']) not in out]
            if len(d['enrich']) != n0: log.append(f'Units {g} {d["code"]} support list: {n0 - len(d["enrich"])} step(s) out')
    return log, codes


def patch_assess(D):
    log = []
    for (g, b), n in RENAME.items():
        for r in D['ASSESS'].get(g, []):
            if r['b'] == b and r['n'] != n: r['n'] = n; log.append(f'ASSESS: {g} B{b} renamed "{n}"')
    return log


def main():
    site = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', 'index.html')
    EN = enrichment_lessons()
    s = open(site, encoding='utf-8').read()
    m = re.search(r'(<script id="__data"[^>]*>)(.*?)(</script>)', s, re.S)
    D = json.loads(gzip.decompress(base64.b64decode(m.group(2).strip())))
    log, was, codes = patch_pacing(D['PACING'], EN)
    l2, codes2 = patch_curriculum(D['CURRICULUM'], EN)
    log += l2 + patch_assess(D)
    old = {norm(e['t']): e for es in (D.get('ENRICH') or {}).values() for e in es}
    E = {}
    for g, items in sorted(EN.items()):
        for t, why, dc in items:
            k = norm(t); o = old.get(k, {})
            w = ('Was on the calendar: ' + ', '.join(was[k]) + '.') if k in was else o.get('was', '')
            E.setdefault(g, []).append(dict(t=t, c=codes.get(k) or codes2.get(k) or o.get('c') or dc, why=why, was=w))
    if E != D.get('ENRICH'): log.append('ENRICH: ' + '; '.join(f'{g}: ' + ', '.join(e['t'] for e in es) for g, es in E.items()))
    D['ENRICH'] = E
    blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
    s = s[:m.start(2)] + blob + s[m.end(2):]
    open(site, 'w', encoding='utf-8').write(s)
    pj = os.path.join(HERE, 'handoff', 'scripts', 'pacing.json')
    P = json.load(open(pj, encoding='utf-8'))
    log2, _, _ = patch_pacing(P, EN)
    json.dump(P, open(pj, 'w', encoding='utf-8'), ensure_ascii=False)
    import spaced
    json.dump(spaced.build_schedule(pj), open(spaced.SCHEDULE, 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
    print('\n'.join(log))
    print(f'site: {len(log)} changes; pacing.json: {len(log2)} changes; schedule.json rebuilt')


if __name__ == '__main__':
    main()
