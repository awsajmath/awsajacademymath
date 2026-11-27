"""Build the PK-5 unit progression map (unit_map.json + unit_map.md) for the unit-test design (UNIT_TEST_DESIGN.md).

    python3 build_unit_map.py            # run from anywhere; needs Node + Playwright (Chromium) to read index.html

Sources (nothing is typed in by hand except the strand rules below):
  - index.html window.CURRICULUM.grades[g].domains[].coreUnits  the site's units (WRM blocks) and their steps + CCSS
  - index.html PAC.grades[g].units                               the pacing domain units (week ranges, PK block names)
  - index.html window.DOMAIN_TESTS                               the CCSS domain exams (week)
  - lessons/_kit/schedule.json                                   the week of every step (gives each unit its weeks)
  - lessons/index.json                                           built lessons (READY on the site)
  - tests/coverage.json                                          exam items: which problem types each unit must test
A "unit" here = one core unit of one domain of one grade, as on the site's Units tab. "Awsaj supplement lessons"
units are kept (kind = supplement) but are tested with the unit named in test_with.
"""
import json, os, re, subprocess, sys, tempfile
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))          # lessons/_kit
REPO = os.path.abspath(os.path.join(KIT, '..', '..'))
GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
GN = {g: i for i, g in enumerate(GRADES)}

STRANDS = {   # key: (label, sub-strands)
    'counting':      ('Counting & cardinality', []),
    'place_value':   ('Place value (incl. compare, round, negative numbers)', []),
    'add_sub':       ('Addition & subtraction', []),
    'mult_div':      ('Multiplication & division', []),
    'fractions':     ('Fractions', []),
    'decimals':      ('Decimals & percentages', []),
    'algebra':       ('Patterns, algebra & ratio', []),
    'measurement':   ('Measurement', ['length', 'mass_capacity', 'area_perimeter_volume', 'conversion']),
    'money':         ('Money', []),
    'time':          ('Time', []),
    'data':          ('Data & statistics', []),
    'geometry':      ('Geometry', ['shape', 'position']),
}
# strands a unit draws on (cross-strand "comes from" links), besides the earlier units of its own strand
PREREQ = {
    'place_value': ['counting'], 'add_sub': ['place_value', 'counting'], 'mult_div': ['add_sub', 'place_value'],
    'fractions': ['mult_div'], 'decimals': ['place_value', 'fractions'], 'algebra': ['mult_div'],
    'measurement': ['place_value'], 'money': ['add_sub', 'place_value'], 'time': ['counting', 'place_value'],
    'data': ['counting', 'add_sub'], 'geometry': [],
}
SUB_PREREQ = {'area_perimeter_volume': ['mult_div', 'length'], 'conversion': ['mult_div', 'decimals', 'length', 'mass_capacity']}

# supplement units whose nearest core unit is the wrong test (off-grade audit, 27 Nov): G3 Addition and Subtraction
# was all 4-digit (4.NBT.B.4) and is now Enrichment, so the 3-digit word-problem supplement (3.NBT.A.2, W17) is not
# tested with the W11-W14 rounding unit (G3.NBT.1). Restored and adapted (27 Nov): G3 Addition and Subtraction is back
# with 3-digit lessons (G3.NBT.2, W15-W16), so the supplement is tested with it again (nearest same-strand unit).
TEST_WITH_OVERRIDE = {}

# (grade, domain code, unit name regex) -> (strand, sub, secondary strands). First match wins.
RULES = [
    ('PK', 'CC', r'^Match', ('counting', None, ['data'])),
    ('PK', 'CC', r'Numbers 6|Numbers 9', ('counting', None, ['add_sub'])),
    ('PK', 'CC', r'Sharing', ('mult_div', None, ['add_sub'])),
    ('PK', 'CC', r'.', ('counting', None, [])),
    ('PK', 'MD', r'Length, Height & Time', ('measurement', 'length', ['time'])),
    ('PK', 'G', r'Compare Size', ('measurement', 'mass_capacity', ['algebra'])),
    ('PK', 'G', r'Circles & Triangles', ('geometry', 'shape', [])),
    ('PK', 'G', r'Day & Night', ('geometry', 'shape', ['time'])),
    ('PK', 'G', r'Patterns, Position', ('geometry', 'position', ['algebra'])),
    ('PK', 'G', r'Consolidation', ('algebra', None, [])),
    ('PK', 'G', r'3-D Shapes & Patterns', ('geometry', 'shape', ['algebra'])),
    ('K', 'CC', r'within 10$', ('counting', None, [])),
    ('K', 'CC', r'within 20$', ('counting', None, ['place_value'])),
    (None, None, r'Four Operations', ('mult_div', None, ['add_sub'])),
    (None, None, r'Fractions(,| and) Decimals', ('fractions', None, ['decimals'])),
    (None, None, r'Decimals', ('decimals', None, [])),
    (None, None, r'Fractions', ('fractions', None, [])),
    (None, None, r'Negative', ('place_value', None, [])),
    (None, None, r'Place Value', ('place_value', None, [])),
    (None, None, r'Addition and Subtraction|Addition & Subtraction', ('add_sub', None, [])),
    (None, None, r'Multiplication and Division', ('mult_div', None, [])),
    (None, None, r'Ratio', ('algebra', None, ['mult_div'])),
    (None, None, r'Algebra|Projects', ('algebra', None, [])),
    (None, None, r'Converting', ('measurement', 'conversion', [])),
    (None, None, r'Mass', ('measurement', 'mass_capacity', [])),
    (None, None, r'Area|Volume', ('measurement', 'area_perimeter_volume', [])),
    (None, None, r'Length', ('measurement', 'length', [])),
    (None, None, r'Money', ('money', None, [])),
    (None, None, r'Time', ('time', None, [])),
    (None, None, r'Statistics', ('data', None, [])),
    (None, None, r'Position', ('geometry', 'position', [])),
    (None, None, r'Shape', ('geometry', 'shape', [])),
]


def ccss_strand(c):
    """One CCSS code -> (strand, sub). Used for supplement units and to check the rules above."""
    m = re.match(r'^(K|\d)\.([A-Z]+)\.([A-Z])\.(\d+)', c or '')
    if not m: return (None, None)
    g, d, cl, n = m.group(1), m.group(2), m.group(3), int(m.group(4))
    gi = 0 if g == 'K' else int(g)
    if d == 'CC': return ('counting', None)
    if d == 'NBT':
        if gi == 5 and cl == 'A' and n >= 3: return ('decimals', None)
        if gi == 5 and cl == 'B' and n == 7: return ('decimals', None)
        if cl == 'A' and not (gi == 3): return ('place_value', None)
        if gi == 3 and n == 1: return ('place_value', None)
        if gi == 3 and n == 3: return ('mult_div', None)
        if gi == 4 and cl == 'B' and n >= 5: return ('mult_div', None)
        if gi == 5 and cl == 'B': return ('mult_div', None)
        return ('add_sub', None)
    if d == 'OA':
        if gi <= 2: return ('mult_div', None) if (gi == 2 and cl == 'C') else ('add_sub', None)
        if gi == 4 and cl == 'C': return ('algebra', None)
        if gi == 5: return ('algebra', None)
        return ('mult_div', None)
    if d == 'NF': return ('decimals', None) if (gi == 4 and cl == 'C') else ('fractions', None)
    if d == 'MD':
        if gi == 0: return ('data', None) if cl == 'B' else ('measurement', 'length')
        if gi == 1: return {'A': ('measurement', 'length'), 'B': ('time', None)}.get(cl, ('data', None))
        if gi == 2:
            if cl in 'AB': return ('measurement', 'length')
            if cl == 'C': return ('time', None) if n == 7 else ('money', None)
            return ('data', None)
        if gi == 3:
            if cl == 'A': return ('time', None) if n == 1 else ('measurement', 'mass_capacity')
            if cl == 'B': return ('data', None)
            return ('measurement', 'area_perimeter_volume')
        if gi == 4:
            if cl == 'A': return ('measurement', 'area_perimeter_volume') if n == 3 else ('measurement', 'conversion')
            if cl == 'B': return ('data', None)
            return ('geometry', 'shape')
        if gi == 5:
            return {'A': ('measurement', 'conversion'), 'B': ('data', None)}.get(cl, ('measurement', 'area_perimeter_volume'))
    if d == 'G':
        if (gi in (1, 2) and n == 3) or (gi == 3 and n == 2): return ('fractions', None)
        if gi == 2 and n == 2: return ('measurement', 'area_perimeter_volume')
        if (gi == 0 and cl == 'A' and n == 1) or gi == 5 and cl == 'A': return ('geometry', 'position')
        return ('geometry', 'shape')
    return (None, None)


TAGG = {'Rec/PK4': 'PK', 'Y1/KG': 'K', 'Y2/Gr.1': 'G1', 'Y3/Gr.2': 'G2', 'Y4/Gr.3': 'G3', 'Y5/Gr.4': 'G4', 'Y6/Gr.5': 'G5'}


def split_tag(t):
    """'Y4/Gr.3 · Tenths as fractions' (a step copied in from another grade) -> ('G3', 'Tenths as fractions')."""
    a, sep, b = (t or '').partition(' · ')
    return (TAGG[a], b) if sep and a in TAGG else (None, t)


def norm(s):
    s = split_tag(s)[1]
    s = (s or '').lower().replace('&', 'and')
    s = re.sub(r'\s*\([^)]*\)\s*$', '', s)          # "(US: dollars & cents)", "(riyals and dirhams)"
    return re.sub(r'[^a-z0-9]', '', s)


def site_data():
    js = r"""
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.argv[2]);await p.waitForFunction(()=>window.CURRICULUM&&window.DOMAIN_TESTS,null,{timeout:30000});
const r=await p.evaluate(()=>{let pac=null;try{pac=PAC}catch(e){pac=window.PAC||null}
return {cur:window.CURRICULUM.grades,pac:pac&&pac.grades,dt:window.DOMAIN_TESTS}});
require('fs').writeFileSync(process.argv[3],JSON.stringify(r));await b.close();})();
"""
    with tempfile.TemporaryDirectory() as t:
        f, out = os.path.join(t, 'x.js'), os.path.join(t, 'site.json')
        open(f, 'w').write(js)
        subprocess.run(['node', f, os.path.join(REPO, 'index.html'), out], check=True)
        return json.load(open(out))


def classify(g, dom, name, steps):
    for rg, rd, rx, res in RULES:
        if (rg is None or rg == g) and (rd is None or rd == dom) and re.search(rx, name):
            return res
    votes = defaultdict(int)                                   # supplement units: majority of their steps' grade-level CCSS
    for s in steps:
        for c in s['ccss']:
            st = ccss_strand(c)
            if st[0]: votes[st] += 1
    if not votes:
        return {'CC': ('counting', None, []), 'OA': ('add_sub', None, []), 'G': ('geometry', 'shape', [])}.get(dom, ('measurement', None, []))
    best = max(votes, key=votes.get)
    return (best[0], best[1], sorted({k[0] for k in votes if k[0] != best[0]}))


def main():
    S = site_data()
    sched = json.load(open(os.path.join(KIT, 'schedule.json')))['grades']
    built = defaultdict(set)
    for e in json.load(open(os.path.join(REPO, 'lessons', 'index.json')))['lessons']:
        built[e['grade']].add(norm(e['title']))
    cov = json.load(open(os.path.join(HERE, 'coverage.json')))['rows']

    units = []
    for g in GRADES:
        wk = defaultdict(list)
        for w, t, _c in sched.get(g, []):
            wk[norm(t)].append(f'W{int(w):02d}' if not str(w).startswith('W') else w)
        pac = S['pac'].get(g, {}).get('units', {})
        exams = {t['dom']: t for t in S['dt'].get(g, [])}
        for dm in S['cur'][g]['domains']:
            for u in dm['coreUnits']:
                steps = u['steps']
                pr = [v for v in pac.values() if v.get('dom') == dm['code'] and v.get('kind') == 'domain']
                rng = (int(pr[0]['a'][1:]), int(pr[0]['z'][1:])) if pr else None
                weeks, later = unit_weeks([wk.get(norm(s['title']), []) for s in steps], rng)
                strand, sub, sec = classify(g, dm['code'], u['name'], steps)
                supp = 'supplement' in u['name'].lower()
                codes = sorted({c for s in steps for c in s['ccss']})
                gl = '0' if g in ('PK', 'K') else g[1]
                pu = [k for k, v in pac.items() if v.get('dom') == dm['code']]
                ex = exams.get(dm['code'])
                uid = f"{g}.{dm['code']}.{u['num']}"
                units.append(dict(
                    id=uid, grade=g, domain=dm['code'], domain_name=dm['name'], num=u['num'], name=u['name'],
                    kind='supplement' if supp else 'core', strand=strand, sub=sub, also=sec,
                    weeks=[weeks[0], weeks[-1]] if weeks else None, other_weeks=later,
                    steps=len(steps), built=sum(1 for s in steps if norm(s['title']) in built[split_tag(s['title'])[0] or g]),
                    step_titles=[s['title'] for s in steps],
                    ccss_grade=[c for c in codes if c.startswith(('K.' if g in ('PK', 'K') else gl + '.'))],
                    ccss_other=[c for c in codes if not c.startswith(('K.' if g in ('PK', 'K') else gl + '.'))],
                    pacing_unit=(pac[pu[0]]['n'] + f" ({pac[pu[0]].get('a')}-{pac[pu[0]].get('z')})") if pu else None,
                    domain_exam=(f"{ex['n']} test, {ex['wk']}" if ex else None),
                ))
    # supplement units are tested with the core unit of the same grade + domain + strand nearest in time
    for u in units:
        if u['kind'] != 'supplement': continue
        cands = [v for v in units if v['kind'] == 'core' and v['grade'] == u['grade'] and v['domain'] == u['domain']]
        same = [v for v in cands if v['strand'] == u['strand']] or cands
        if u['id'] in TEST_WITH_OVERRIDE:
            u['test_with'] = TEST_WITH_OVERRIDE[u['id']]
        elif same:
            key = lambda v: abs(GN_w(v) - GN_w(u))
            u['test_with'] = min(same, key=key)['id']
        else:
            u['test_with'] = None

    # exam items (coverage.json) that each unit's post-test must mirror: same grade, CCSS overlap
    for u in units:
        u['exam_items'] = []
    for r in cov:
        g = r['grade']
        hits = [u for u in units if u['grade'] == g and set(r['ccss']) & set(u['ccss_grade'] + u['ccss_other'])]
        core = [u for u in hits if u['kind'] == 'core'] or hits
        if not core: continue
        best = max(core, key=lambda u: (u['domain'] == r['domain'], len(set(r['ccss']) & set(u['ccss_grade']))))
        best['exam_items'].append(f"{r['domain']} Q{r['question']}: {r['problem_type']} [{r['answer_format']}]")

    # flows: chain each strand (and sub-strand) through the grades by time; add cross-strand "comes from" links
    order = lambda v: (GN[v['grade']], GN_w(v), v['num'])
    core = [u for u in units if u['kind'] == 'core']
    for u in core:
        u['comes_from'], u['flows_into'] = [], []
    chains = defaultdict(list)
    for u in sorted(core, key=order):
        chains[(u['strand'], u['sub'] if u['strand'] in ('measurement', 'geometry') else None)].append(u)
    for key, ch in chains.items():
        for a, b in zip(ch, ch[1:]):
            a['flows_into'].append(b['id']); b['comes_from'].append(a['id'])
    for u in core:
        pre = list(PREREQ.get(u['strand'], [])) + SUB_PREREQ.get(u['sub'] or '', [])
        for p in pre:
            pool = [v for v in core if (v['strand'] == p or v['sub'] == p) and v is not u and order(v) < order(u)
                    and v['grade'] == u['grade']]
            if not pool:
                pool = [v for v in core if (v['strand'] == p or v['sub'] == p) and GN[v['grade']] == GN[u['grade']] - 1]
            if pool:
                v = max(pool, key=order)
                if v['id'] not in u['comes_from']:
                    u['comes_from'].append(v['id']); v['flows_into'].append(u['id'])

    out = dict(
        about="PK-5 unit progression map for the unit tests (UNIT_TEST_DESIGN.md). One row per site unit (Units tab: "
              "grade > domain > core unit). strand/sub = the maths strand used for the vertical diagnostics; "
              "comes_from / flows_into = unit ids (grade.domain.num): the earlier and later units of the same strand "
              "through the grades, plus the cross-strand units it draws on (PREREQ in build_unit_map.py). "
              "Supplement units are tested with test_with. exam_items = coverage.json items the post-test mirrors.",
        generated_by="lessons/_kit/handoff/team/tests/build_unit_map.py",
        strands={k: dict(label=v[0], subs=v[1]) for k, v in STRANDS.items()},
        units=units,
    )
    json.dump(out, open(os.path.join(HERE, 'unit_map.json'), 'w'), indent=1, ensure_ascii=False)
    open(os.path.join(HERE, 'unit_map.md'), 'w').write(markdown(units))
    print(f"{len(units)} units ({len(core)} core) -> unit_map.json, unit_map.md")
    unk = [u['id'] for u in units if not u['weeks']]
    if unk: print('  no weeks found for:', ', '.join(unk), file=sys.stderr)


def unit_weeks(cands, rng=None):
    """cands: for each step, the weeks a step of that title is on the calendar (titles repeat: '1 more, 1 less').
    rng: the domain's pacing weeks (a, z) as ints, or None (PK). Each step takes its week nearest that range (or the
    unit's median week); returns the unit's main weeks and the weeks of steps taught far away (revisits, enrichment)."""
    cands = [[int(w[1:]) for w in c] for c in cands if c]
    if not cands: return [], []
    f = lambda n: f'W{n:02d}'
    dist = lambda x, lo, hi: 0 if lo <= x <= hi else min(abs(x - lo), abs(x - hi))
    if rng:
        pick = [min(c, key=lambda x: dist(x, *rng)) for c in cands]
        main = sorted(w for w in pick if dist(w, *rng) <= 2)
        if main:
            return [f(w) for w in main], [f(w) for w in sorted(set(pick) - set(main))]
    single = sorted(c[0] for c in cands if len(c) == 1) or sorted(x for c in cands for x in c)
    med = single[len(single) // 2]
    pick = [min(c, key=lambda x: abs(x - med)) for c in cands]
    main = sorted(w for w in pick if abs(w - med) <= 6) or sorted(pick)
    return [f(w) for w in main], [f(w) for w in sorted(set(pick) - set(main))]


def GN_w(u):
    return int(u['weeks'][0][1:]) if u['weeks'] else 99


def markdown(units):
    L = ["# PK-5 unit progression map", "",
         "Made by `build_unit_map.py` from the site (index.html Units tab + pacing), `schedule.json`, `lessons/index.json` and "
         "`coverage.json`. Data: `unit_map.json`. Unit id = grade.domain.unit number (as on the site's Units tab). "
         "Weeks = first and last week of the unit's steps. Built = lessons READY on the site / steps.", ""]
    L += ["## 1. Strand by grade (read across a row to follow a strand PK to G5)", "",
          "| Strand | PK | K | G1 | G2 | G3 | G4 | G5 |", "|---|---|---|---|---|---|---|---|"]
    core = [u for u in units if u['kind'] == 'core']
    rows = []
    for k, (lab, subs) in STRANDS.items():
        for s in (subs or [None]):
            rows.append((k, s, lab + (f": {s.replace('_', ' ')}" if s else '')))
    for k, s, lab in rows:
        cells = []
        for g in GRADES:
            us = [u for u in core if u['grade'] == g and u['strand'] == k and (s is None or u['sub'] == s)]
            al = [u for u in core if u['grade'] == g and k in (u['also'] or []) and u not in us]
            txt = '<br>'.join(f"{u['name']} ({u['weeks'][0] if u['weeks'] else '?'})" for u in sorted(us, key=GN_w))
            if al: txt += ('<br>' if txt else '') + '<br>'.join(f"_also: {u['name']}_" for u in al)
            cells.append(txt or '·')
        L.append(f"| **{lab}** | " + ' | '.join(cells) + ' |')
    L += ["", "## 2. Every unit", "",
          "| Id | Unit | Strand | Weeks | Steps (built) | Grade CCSS | Comes from | Flows into | Exam items to mirror |",
          "|---|---|---|---|---|---|---|---|---|"]
    for g in GRADES:
        for u in sorted([u for u in units if u['grade'] == g], key=lambda u: (GN_w(u), u['domain'])):
            st = u['strand'] + (f"/{u['sub']}" if u['sub'] else '') + (f" (+{', '.join(u['also'])})" if u['also'] else '')
            wk = '-'.join(u['weeks']) if u['weeks'] else '?'
            if u['kind'] == 'supplement':
                L.append(f"| {u['id']} | {u['name']} _(tested with {u.get('test_with')})_ | {st} | {wk} | {u['steps']} ({u['built']}) | "
                         f"{', '.join(u['ccss_grade'])} | | | {len(u['exam_items'])} |")
                continue
            L.append(f"| {u['id']} | {u['name']} | {st} | {wk} | {u['steps']} ({u['built']}) | {', '.join(u['ccss_grade'])} | "
                     f"{', '.join(u['comes_from']) or '·'} | {', '.join(u['flows_into']) or '·'} | {len(u['exam_items'])} |")
    return '\n'.join(L) + '\n'


if __name__ == '__main__':
    main()
