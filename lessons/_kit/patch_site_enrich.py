"""Enrichment (beyond CCSS) (Tim, 27 Nov 2026): a lesson beyond the K-5 Common Core stays published (live, READY on
the site) but leaves its grade's calendar, Units tab and unit tests, and is listed under "Enrichment (beyond CCSS)".

    cd lessons/_kit && python3 patch_site_enrich.py ../../index.html             # apply to the site as it is
    cd lessons/_kit && python3 patch_site_enrich.py --rebuild ../../index.html   # derive it again from the defs

--rebuild (restore and adapt, Tim 27 Nov: "as long as it does not add to our CCSS gaps"): the site's PACING, CURRICULUM,
ASSESS and ENRICH (and handoff/scripts/pacing.json) are first taken back to BASE_REV (drafts-w09 before the off-grade
move), RETITLE is applied, and then the move is done again from the defs. A lesson whose L['enrichment'] was removed
(restored and adapted to on-grade numbers) is then simply back in all its calendar slots, Units tab and support pills,
and its review fills are gone. Everything else in the site file is kept as it is now. Only rebuild when no one has
changed those four site data keys by hand since BASE_REV (check the log of index.html since BASE_REV).

Which lessons: every def with L['enrichment'] (True, or the reason as text), e.g. the G5 pie charts (White Rose Year 6,
not in the K-5 CCSS). To move another lesson later: put L['enrichment'] = "why" in its def, add a review lesson for its
grade to REVIEW below if its slots should be filled, run this script, re-render the lesson (render_site.py) and
publish. What the script does (same conventions as patch_site_decimals.py):
  PACING      the step leaves every track (standard, priority, essential) of its grade; each freed slot gets the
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
TRACKS = ('standard', 'priority', 'essential')   # Essential pacing; the old key 'intervention' is still read
MARK = 'enr27'
BASE_REV = '48b50235'           # drafts-w09 before the off-grade move (27 Nov)
# restored and adapted lessons whose title named above-grade content: (grade, old site title) -> new title. Applied to
# the base site data on --rebuild (calendar steps of that grade, support pills, Units tab); the def keeps its old slug.
RETITLE = {
    ('K', 'Add by counting on within 20'): 'Add by counting on within 10',
    ('G1', 'Measure in centimetres'): 'Measure length with cubes',
    ('G3', 'Add two 4-digit numbers - one exchange'): 'Add two 3-digit numbers - one exchange',
    ('G3', 'Add two 4-digit numbers - more than one exchange'): 'Add two 3-digit numbers - more than one exchange',
    ('G3', 'Subtract two 4-digit numbers - one exchange'): 'Subtract two 3-digit numbers - one exchange',
    ('G3', 'Subtract two 4-digit numbers - more than one exchange'): 'Subtract two 3-digit numbers - more than one exchange',
}
# US spelling (teacher review, 28 Nov): built lessons titled "Recognise ..." show "Recognize ..." on the site too. norm()
# reads recognize = recognise, so these also match the UK-spelled pacing steps; the lessons keep their old slugs.
# Applied by --rebuild like the entries above, and once to the site as it is by --us-titles.
US_TITLES = {
    'PK': ['Recognise and name 3-D shapes'],
    'K': ['Recognise a half of a quantity', 'Recognise a half of an object or a shape', 'Recognise a quarter of a quantity',
          'Recognise a quarter of an object or a shape', 'Recognise and name 2D shapes', 'Recognise and name 3D shapes',
          'Recognise coins (dirhams)', 'Recognise equal groups', 'Recognise notes (QR riyals)', 'Recognise numbers as words'],
    'G1': ['Recognise 2D and 3D shapes', 'Recognise a half', 'Recognise a quarter', 'Recognise a third', 'Recognise equal groups',
           'Recognise the equivalence of a half and two quarters', 'Recognise tens and ones', 'Recognise three quarters'],
    'G2': ['Recognise and describe 2D shapes', 'Recognise and describe 3D shapes'],
    'G4': ['Recognise equivalent fractions'],
}
for _g, _ts in US_TITLES.items():
    for _t in _ts: RETITLE.setdefault((_g, _t), _t.replace('Recognise', 'Recognize'))
# US spelling of metric units (curriculum lead, 28 Nov: US spelling everywhere): metre, centimetre, millimetre, kilometre,
# litre, millilitre (and plurals) -> meter, centimeter, millimeter, kilometer, liter, milliliter in every site title, of
# any grade or lesson: calendar steps, support pills, Units tab and support lists, CCSS map, Enrichment list (title and
# reason), READY titles, end-of-block paper notes. A spelling change only: norm() (and the site JS) read meter = metre and
# liter = litre, so every link still matches; the lessons keep their old slugs. White Rose resource names (RESOURCES) and
# White Rose step references are not titles and keep their spelling. Applied by retitle() (so --rebuild too) and --us-titles.
US_METRIC = re.compile(r'\b(centi|milli|kilo|Centi|Milli|Kilo|)(metre|litre|Metre|Litre)(s?)\b')


def us_metric(t):
    """'Equivalent lengths (kilometres and metres)' -> 'Equivalent lengths (kilometers and meters)'."""
    t = US_METRIC.sub(lambda m: m.group(1) + m.group(2)[:-2] + 'er' + m.group(3), t) if t else t
    return us_title(t) if t else t      # and recognize, subitize, visualize (Tim, 4 Dec: every title in US spelling)


import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from us_titles import us_title  # noqa: E402

GRADE_ID = {'PK4': 'PK', 'Kindergarten': 'K', 'Grade 1': 'G1', 'Grade 2': 'G2', 'Grade 3': 'G3', 'Grade 4': 'G4', 'Grade 5': 'G5'}


def norm(t):
    """titles as the site writes them: case, punctuation, US/UK spelling (recognize = recognise, meter = metre)."""
    t = re.sub(r'[^a-z0-9]+', ' ', (t or '').lower()).strip()
    t = re.sub(r'([a-z])iz(e|es|ed|ing)\b', r'\1is\2', t)
    t = re.sub(r'\b(centi|milli|kilo|)meter(s?)\b', r'\1metre\2', t)
    return re.sub(r'\b(milli|)liter(s?)\b', r'\1litre\2', t)


GORD = {'PK': -1, 'K': 0, 'G1': 1, 'G2': 2, 'G3': 3, 'G4': 4, 'G5': 5}

# grade-level CCSS review lessons for the freed slots, in order (title as on the site pacing, source grade or None).
# Each freed slot takes the first lesson of the list that its track teaches BEFORE that week (a review, not a
# preview); a track never gets the same review lesson twice unless the list runs out (then it starts again, logged
# "repeat"). Off-grade audit (27 Nov, qa/OFFGRADE_27nov.md): the lists of enrich_review.json are appended (on-grade
# built lessons of the grade, the grade's domains interleaved in teaching order).
REVIEW = {
    # G5 pie charts out of the enrichment weeks (W36-W38): data and graphing that IS Grade 5 CCSS, both built
    'G5': [('Fraction line plots', None),           # 5.MD.B.2 line plots with fractions (our lesson, the G5 data standard)
           ('The first quadrant', None),            # 5.G.A.2 graph points to show real-world data
           # G5 Circles out (W37 standard; review 6, Tim 27 Nov): the G5 shape standard instead
           ('Classify two-dimensional figures in a hierarchy', None)],   # 5.G.B.3, 5.G.B.4
}
_RJ = os.path.join(HERE, 'enrich_review.json')
if os.path.isfile(_RJ):
    for _g, _ts in json.load(open(_RJ, encoding='utf-8')).items():
        _have = {norm(t) for t, _ in REVIEW.get(_g, [])}
        for _t in _ts:                                   # "title" (this grade's lesson) or ["title", "G2"] (copied in)
            _t, _src = (_t, None) if isinstance(_t, str) else tuple(_t)
            if norm(_t) not in _have: REVIEW.setdefault(_g, []).append((_t, _src)); _have.add(norm(_t))
DNG = 'enrichment: beyond the grade CCSS, do not give'
# White Rose end-of-block papers that test an enrichment lesson: (grade, block) -> new name
RENAME = {
    ('G5', 11): 'Statistics (skip the pie chart questions: pie charts are enrichment, beyond CCSS)',
    ('G5', 12): 'Shape (skip the circle and nets questions: circles and nets are enrichment, beyond CCSS)',
    # off-grade audit, 27 Nov (Tim: "all off grade level material must be moved into enrichment and cannot be tested")
    ('K', 5): 'Addition and subtraction within 20 (skip the questions above 10: within 20 is Grade 1)',
    ('K', 7): 'Length and height (skip the measuring questions: cubes and cm are Grade 1-2)',
    ('K', 9): f'Multiplication and division ({DNG})',
    ('K', 10): f'Fractions ({DNG})',
    ('K', 12): 'Place value within 100 (skip the compare-2-digit-numbers questions: Grade 1)',
    ('K', 13): f'Money ({DNG})',
    ('K', 14): f'Time ({DNG})',
    ('G1', 2): 'Addition and subtraction (skip the subtraction-within-100 questions: Grade 2)',
    ('G1', 3): 'Shape (skip the symmetry questions: Grade 4)',
    ('G1', 4): f'Money ({DNG})',
    ('G1', 5): f'Multiplication and division ({DNG})',
    ('G1', 6): 'Length and height (skip the cm, m and word problem questions: Grade 2)',
    ('G1', 7): f'Mass, capacity and temperature ({DNG})',
    ('G1', 8): 'Fractions (skip the thirds, three quarters and counting in fractions questions)',
    ('G1', 9): 'Time (skip the quarter past, quarter to and 5-minute questions: Grade 2)',
    ('G1', 10): 'Statistics (skip the picture graphs with 2, 5 and 10: Grade 3)',
    ('G2', 4): f'Multiplication and division B ({DNG})',
    ('G2', 5): 'Length and perimeter (skip the perimeter and conversion questions: Grade 3-4)',
    ('G2', 6): f'Fractions A ({DNG})',
    ('G2', 7): f'Mass and capacity ({DNG})',
    ('G2', 8): f'Fractions B ({DNG})',
    ('G2', 10): 'Time (skip the time to the minute and duration questions: Grade 3)',
    ('G2', 11): 'Shape (skip the acute/obtuse, parallel and perpendicular questions: Grade 4)',
    ('G3', 1): 'Place value (skip the numbers to 10,000, round to 1,000 and Roman numeral questions)',
    ('G3', 2): 'Addition and subtraction (skip the 4-digit questions: Grade 4)',
    ('G3', 5): 'Multiplication and division B (skip the 2- and 3-digit by 1-digit and remainder questions: Grade 4)',
    ('G3', 6): 'Length and perimeter (skip the kilometer questions: Grade 4)',
    ('G3', 7): 'Fractions (skip the mixed number and add/subtract fractions questions: Grade 4)',
    ('G3', 12): 'Shape (skip the angle and symmetry questions: Grade 4)',
    ('G3', 13): 'Statistics (skip the line graph questions)',
    ('G3', 14): f'Position and direction ({DNG})',
    ('G4', 1): 'Place value (skip the Roman numeral questions)',
    ('G4', 3): 'Multiplication and division A (skip the square and cube number questions: Grade 6)',
    ('G4', 5): 'Multiplication and division B (skip the 3- and 4-digit by 2-digit questions: Grade 5)',
    ('G4', 9): 'Statistics (skip the line graph questions)',
    ('G4', 11): f'Position and direction ({DNG})',
    ('G4', 13): f'Negative numbers ({DNG})',
    ('G4', 15): f'Volume ({DNG})',
    ('G5', 1): 'Place value (skip the negative number questions: Grade 6)',
    ('G5', 2): 'Addition, subtraction, multiplication and division (skip the square and cube number questions: Grade 6)',
    ('G5', 6): f'Ratio ({DNG})',
    ('G5', 7): f'Algebra ({DNG})',
    ('G5', 10): 'Area, perimeter and volume (skip the triangle and parallelogram area questions: Grade 6)',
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


def real_grade(h, why):
    """the grade where an enrichment lesson's content IS on the CCSS: the lowest grade above its own that its reason names
    ("Money is Grade 2 (2.MD.C.8)" -> 2); 9 when the reason names none (not in the CCSS, e.g. Roman numerals)."""
    own = GORD.get(h, 0)
    gs = [0 if c[0] == 'K' else int(c[0]) for c in re.findall(r'\b(?:K|[1-8])\.[A-Z]{1,3}\.[A-D]\.\d+', why or '')]
    gs = [x for x in gs if x > own]
    return min(gs) if gs else 9


# Units-tab steps with no lesson def that are above the grade (CCSS custom steps): (grade, title)
EXTRA_OUT = {('G1', 'Select money (riyals and dirhams)'), ('G1', 'Find the total (riyals and dirhams)'),
             ('G1', 'Find the difference (riyals and dirhams)')}


def make_leaves(EN):
    """leaves(g, title, src): does this step / pill / Units entry leave grade g? src = the grade of the lesson it names
    (a calendar step: its copied-in grade or g; a support pill: its tag's grade; None: any lesson of that title)."""
    ENR = {}
    for h, items in EN.items():
        for t, why, *_ in items: ENR[(h, norm(t))] = real_grade(h, why)
    OWN = own_lesson_titles()
    EXTRA = {(gg, norm(x)) for gg, x in EXTRA_OUT}
    def leaves(g, t, src=None):
        if (g, t) in EXTRA: return True
        c = [(h, r) for (h, tt), r in ENR.items() if tt == t and (src is None or h == src)]
        if not c: return False
        if any(h == g for h, _ in c): return True                    # the grade's own enrichment lesson
        if src is None and any(t in OWN.get(x, set()) for x in GORD if GORD[x] <= GORD.get(g, 9)): return False
        return any(r > GORD.get(g, 9) for _, r in c)                   # content still above this grade
    return leaves


def tag_grade(tag):
    """support pill tag -> grade id: 'Rec/PK4' PK, 'Y1/KG' K, 'Y3/Gr.2' G2."""
    m = re.search(r'Gr\.?\s*(\d)', tag or '')
    if m: return 'G' + m.group(1)
    if 'KG' in (tag or ''): return 'K'
    if 'PK' in (tag or ''): return 'PK'
    return None


def own_lesson_titles():
    """{grade: titles of that grade's on-grade (not enrichment) lessons}"""
    import lessons
    out = {}
    for L in lessons.LESSONS:
        if not L.get('enrichment'): out.setdefault(GRADE_ID.get(L['grade'], L['grade']), set()).add(norm(L['title']))
    return out


def first_weeks(P, g, tr):
    """{title: first week number} of one track (the original pacing)."""
    fw = {}
    for w in P['grades'][g]['weeks']:
        for s in w['t'].get(tr, {}).get('st', []):
            fw.setdefault(norm(s.get('n')), int(w['wk'][1:]))
    return fw


def patch_pacing(P, EN):
    ORIG = copy.deepcopy(P)
    log, was, codes = [], {}, {}
    leaves = make_leaves(EN)
    for g in P['grades']:
        W = P['grades'][g]['weeks']
        for tr in TRACKS:
            full = []
            for t, src in REVIEW.get(g, []):
                try: full.append(make(ORIG, g, t, src))
                except KeyError: log.append(f'{g}: REVIEW lesson "{t}" is not on the {g} calendar (skipped)')
            full = [s for s in full if not leaves(g, norm(s['n']), s.get('g') or g)]
            fw = first_weeks(ORIG, g, tr)
            used = {norm(s.get('n')) for w in W for s in w['t'].get(tr, {}).get('st', []) if s.get('x') == MARK}
            q = [s for s in full if norm(s['n']) not in used]
            for w in W:
                T = (w['t'].get(tr) or w['t'].get({'essential': 'intervention'}.get(tr, tr)))
                if not T: continue
                wn = int(w['wk'][1:])
                here = {norm(s.get('n')) for s in T.get('st', [])}
                new = []
                for s in T.get('st', []):
                    if s.get('f') in ('exam', 'map') or not leaves(g, norm(s.get('n')), s.get('g') or g) or s.get('x') == MARK:
                        new.append(s); continue
                    k = norm(s['n'])
                    lg = s.get('g') or g                    # the lesson's own grade (a copied-in step names it)
                    was.setdefault((lg, k), []).append(f'{w["wk"]} {tr}' + (f' ({g} calendar, copied in)' if s.get('g') else ''))
                    if s.get('c'): codes.setdefault((lg, k), s['c'])
                    log.append(f'{g} {w["wk"]} {tr}: out "{s["n"]}" (enrichment)')
                    if not q and full:                      # the list ran out: start again (a repeat in this track)
                        q = [copy.deepcopy(x) for x in full]
                        log.append(f'{g} {tr}: REVIEW list used up at {w["wk"]}: repeats from here')
                    if q:
                        # a review: the first lesson this track taught before this week, not already in this week
                        dom = {c.split('.')[1] for c in s.get('c') or [] if c.count('.') >= 2}
                        before = lambda r: fw.get(norm(r['n']), 99) < wn and norm(r['n']) not in here
                        same = lambda r: bool(dom & {c.split('.')[1] for c in r.get('c') or [] if c.count('.') >= 2})
                        pick = next((i for i, r in enumerate(q) if before(r) and same(r)), None)     # same domain first
                        if pick is None: pick = next((i for i, r in enumerate(q) if before(r)), None)
                        if pick is None: pick = next((i for i, r in enumerate(q) if norm(r['n']) not in here), 0)
                        r = q.pop(pick); new.append(r); here.add(norm(r['n']))
                        rep = ' repeat' if norm(r['n']) in used else ''
                        used.add(norm(r['n']))
                        log.append(f'{g} {w["wk"]} {tr}: in  "{r["n"]}" (review{rep})')
                T['st'] = new
                if T.get('pl'):
                    n0 = len(T['pl']); T['pl'] = [p for p in T['pl'] if not leaves(g, norm(p.get('name')), tag_grade(p.get('tag')))]
                    if len(T['pl']) != n0: log.append(f'{g} {w["wk"]} {tr}: {n0 - len(T["pl"])} support pill(s) out')
        for k, u in P['grades'][g].get('units', {}).items():
            pills = u.get('pills') or []
            keep = [p for p in pills if not leaves(g, norm(p.get('name')), tag_grade(p.get('tag')))]
            if len(keep) != len(pills): u['pills'] = keep; log.append(f'{g} unit {k}: {len(pills) - len(keep)} support pill(s) out')
    return log, was, codes


def patch_curriculum(C, EN):
    log, codes = [], {}
    leaves = make_leaves(EN)
    for g in C['grades']:
        for d in C['grades'][g]['domains']:
            for u in d['coreUnits']:
                gone = [s for s in u['steps'] if leaves(g, norm(s['title']))]
                if gone:
                    for s in gone: codes.setdefault(norm(s['title']), s.get('ccss') or [])
                    u['steps'] = [s for s in u['steps'] if s not in gone]
                    log.append(f'Units {g} {d["code"]} {u["name"]}: out ' + ', '.join(f'"{s["title"]}"' for s in gone))
            empty = [u for u in d['coreUnits'] if not u['steps']]
            if empty:                                   # a unit that was all enrichment leaves the Units tab
                d['coreUnits'] = [u for u in d['coreUnits'] if u['steps']]
                log.append(f'Units {g} {d["code"]}: unit(s) now empty, removed: ' + ', '.join(f'"{u["name"]}"' for u in empty))
            n0 = len(d.get('enrich') or [])
            d['enrich'] = [s for s in d.get('enrich') or [] if not leaves(g, norm(s['title']))]
            if len(d['enrich']) != n0: log.append(f'Units {g} {d["code"]} support list: {n0 - len(d["enrich"])} step(s) out')
    return log, codes


def patch_assess(D):
    log = []
    for (g, b), n in RENAME.items():
        for r in D['ASSESS'].get(g, []):
            if r['b'] == b and r['n'] != n: r['n'] = n; log.append(f'ASSESS: {g} B{b} renamed "{n}"')
    return log


def retitle(P=None, C=None, table=None):
    """RETITLE (or table) and US_METRIC on pacing data P (site PACING or pacing.json) and / or CURRICULUM C. Returns the log."""
    R = {(g, norm(o)): n for (g, o), n in (RETITLE if table is None else table).items()}
    log = []
    for g in (P or {}).get('grades', {}):
        for w in P['grades'][g]['weeks']:
            for tr in TRACKS:
                T = (w['t'].get(tr) or w['t'].get({'essential': 'intervention'}.get(tr, tr))) or {}
                for s in T.get('st', []):
                    n = us_metric(R.get((s.get('g') or g, norm(s.get('n')))) or s.get('n'))
                    if n and s['n'] != n: log.append(f'{g} {w["wk"]} {tr}: "{s["n"]}" -> "{n}"'); s['n'] = n
                for pl in T.get('pl') or []:
                    n = us_metric(R.get((tag_grade(pl.get('tag')) or g, norm(pl.get('name')))) or pl.get('name'))
                    if n and pl['name'] != n: log.append(f'{g} {w["wk"]} {tr} pill: "{pl["name"]}" -> "{n}"'); pl['name'] = n
        for u in P['grades'][g].get('units', {}).values():
            for pl in u.get('pills') or []:
                n = us_metric(R.get((tag_grade(pl.get('tag')) or g, norm(pl.get('name')))) or pl.get('name'))
                if n and pl['name'] != n: log.append(f'{g} unit pill: "{pl["name"]}" -> "{n}"'); pl['name'] = n
    for g in (C or {}).get('grades', {}):
        for d in C['grades'][g]['domains']:
            for s in [s for u in d['coreUnits'] for s in u['steps']] + list(d.get('enrich') or []):
                n = us_metric(R.get((g, norm(s.get('title')))) or s.get('title'))
                if n and s['title'] != n: log.append(f'Units {g}: "{s["title"]}" -> "{n}"'); s['title'] = n
    return log


def us_titles(site):
    """US_TITLES and US_METRIC once on the site as it is (calendar steps, support pills, Units tab, the READY list's titles;
    for US_METRIC also the CCSS map, the Enrichment list and the end-of-block paper notes) and on
    handoff/scripts/pacing.json, nothing else; schedule.json rebuilt. Safe to run again."""
    s = open(site, encoding='utf-8').read()
    m = re.search(r'(<script id="__data"[^>]*>)(.*?)(</script>)', s, re.S)
    D = json.loads(gzip.decompress(base64.b64decode(m.group(2).strip())))
    T = {(g, t): t.replace('Recognise', 'Recognize') for g, ts in US_TITLES.items() for t in ts}   # these only
    log = retitle(D['PACING'], D['CURRICULUM'], T)
    for g, ds in (D.get('CCSSMAP') or {}).get('grades', {}).items():       # CCSS map: lesson titles per standard
        for d in ds.get('domains', []):
            for r in d.get('rows', []):
                for l in r.get('ls') or []:
                    n = us_metric(l.get('t'))
                    if n != l.get('t'): log.append(f'CCSS map {g}: "{l["t"]}" -> "{n}"'); l['t'] = n
    for g, es in (D.get('ENRICH') or {}).items():                       # Enrichment list: title and reason
        for e in es:
            for k in ('t', 'why'):
                n = us_metric(e.get(k))
                if n != e.get(k): log.append(f'ENRICH {g} {k}: "{e[k]}" -> "{n}"'); e[k] = n
    for g, rs in (D.get('ASSESS') or {}).items():                       # end-of-block paper notes
        for r in rs:
            n = us_metric(r.get('n'))
            if n != r.get('n'): log.append(f'ASSESS {g}: "{r["n"]}" -> "{n}"'); r['n'] = n
    blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
    s = s[:m.start(2)] + blob + s[m.end(2):]
    R = {(g, norm(o)): n for (g, o), n in T.items()}
    def ready(mm):                                   # CUSTOM_LESSONS: "G1|recognise a third": {... "title": "Recognise a third" ...}
        n = us_metric(R.get((mm.group(2), norm(mm.group(3)))) or mm.group(3))
        if n == mm.group(3): return mm.group(0)
        log.append(f'READY {mm.group(2)}: "{mm.group(3)}" -> "{n}"')
        return mm.group(1) + n + mm.group(4)
    s = re.sub(r'("(PK|K|G\d)\|[^"]*": \{"path": "[^"]*", "sheet": "[^"]*", "title": ")([^"]*)(")', ready, s)
    open(site, 'w', encoding='utf-8').write(s)
    pj = os.path.join(HERE, 'handoff', 'scripts', 'pacing.json')
    P = json.load(open(pj, encoding='utf-8'))
    log2 = retitle(P, None, T)
    json.dump(P, open(pj, 'w', encoding='utf-8'), ensure_ascii=False)
    import spaced
    json.dump(spaced.build_schedule(pj), open(spaced.SCHEDULE, 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
    print('\n'.join(log))
    print(f'site: {len(log)} changes; pacing.json: {len(log2)} changes; schedule.json rebuilt')


def base_file(rel):
    """a file of the repo at BASE_REV."""
    import subprocess
    return subprocess.run(['git', '-C', os.path.join(HERE, '..', '..'), 'show', f'{BASE_REV}:{rel}'], check=True,
                          capture_output=True, text=True).stdout


def main():
    args = [a for a in sys.argv[1:] if a not in ('--rebuild', '--us-titles')]
    rebuild = '--rebuild' in sys.argv[1:]
    site = args[0] if args else os.path.join(HERE, '..', '..', 'index.html')
    if '--us-titles' in sys.argv[1:]: return us_titles(site)
    EN = enrichment_lessons()
    s = open(site, encoding='utf-8').read()
    m = re.search(r'(<script id="__data"[^>]*>)(.*?)(</script>)', s, re.S)
    D = json.loads(gzip.decompress(base64.b64decode(m.group(2).strip())))
    rlog = []
    if rebuild:
        mb = re.search(r'<script id="__data"[^>]*>(.*?)</script>', base_file('index.html'), re.S)
        DB = json.loads(gzip.decompress(base64.b64decode(mb.group(1).strip())))
        for k in ('PACING', 'CURRICULUM', 'ASSESS', 'ENRICH'): D[k] = DB.get(k)
        rlog = retitle(D['PACING'], D['CURRICULUM'])
    log, was, codes = patch_pacing(D['PACING'], EN)
    l2, codes2 = patch_curriculum(D['CURRICULUM'], EN)
    log = rlog + log + l2 + patch_assess(D)
    old = {norm(e['t']): e for g0, es in (D.get('ENRICH') or {}).items() for e in es if g0 in EN and norm(e['t']) in {norm(x[0]) for x in EN[g0]}}
    E = {}
    for g, items in sorted(EN.items()):
        for t, why, dc in items:
            k = norm(t); o = old.get(k, {})
            w = ('Was on the calendar: ' + ', '.join(was[(g, k)]) + '.') if (g, k) in was else o.get('was', '')
            real = [c for c in dict.fromkeys(re.findall(r'\b(?:K|[1-8])\.[A-Z]{1,3}\.[A-D]\.\d+[a-z]?\b', why))
                    if (0 if c[0] == 'K' else int(c[0])) > GORD.get(g, 0)]    # the above-grade codes the reason names
            E.setdefault(g, []).append(dict(t=t, c=real or codes.get((g, k)) or codes2.get(k) or o.get('c') or dc, why=why, was=w))
    if E != D.get('ENRICH'): log.append('ENRICH: ' + '; '.join(f'{g}: ' + ', '.join(e['t'] for e in es) for g, es in E.items()))
    D['ENRICH'] = E
    blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
    s = s[:m.start(2)] + blob + s[m.end(2):]
    open(site, 'w', encoding='utf-8').write(s)
    pj = os.path.join(HERE, 'handoff', 'scripts', 'pacing.json')
    P = json.loads(base_file('lessons/_kit/handoff/scripts/pacing.json')) if rebuild else json.load(open(pj, encoding='utf-8'))
    if rebuild: retitle(P)
    log2, _, _ = patch_pacing(P, EN)
    json.dump(P, open(pj, 'w', encoding='utf-8'), ensure_ascii=False)
    import spaced
    json.dump(spaced.build_schedule(pj), open(spaced.SCHEDULE, 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
    print('\n'.join(log))
    print(f'site: {len(log)} changes; pacing.json: {len(log2)} changes; schedule.json rebuilt')


if __name__ == '__main__':
    main()
