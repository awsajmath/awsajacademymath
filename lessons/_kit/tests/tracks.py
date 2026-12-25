"""Which lessons each pacing track taught in a unit (Tim, 28 Nov: one unit test per unit in three versions,
essential / priority / normal; "I only want the lesson content that they encountered on the assessment").

Source: the site's pacing calendar, index.html <script id="__data"> -> PACING.grades[g].weeks[i].t.{standard,priority,
essential (old key intervention)}.st[] (the same data the Pacing tab and coverage_check.py read). normal = the standard track.

    lessons_by_track(uid) -> {track: [Lesson(title, week, lesson def, published, codes)]}, plus .test_week per track

A track's lessons of a unit = the calendar entries of that track that are steps of the unit (Units tab step_titles,
and the steps of the supplement units tested with it: unit_map test_with), from week 1 up to the track's test week,
leaving out exam / map entries, entries copied in from another grade (g field), enrichment lessons and lessons with
no published page. A lesson taught twice counts once (first week).
Track test week = the unit's last week (or its supplements'), extended week by week while the track still teaches a
step of the unit it has not taught before in the next week (repeats do not extend it), never past the domain exam week of the unit's pacing unit (slower tracks finish
a unit later; their test is given when they finish it).
"""
import base64, gzip, json, os, re
from collections import namedtuple

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.dirname(KIT)
REPO = os.path.dirname(SITE)
TRACKS = ('essential', 'priority', 'standard')   # Essential pacing (HANDOFF_STREAMS 4.6); old data key 'intervention' still read
TRACK_NAME = {'essential': 'Essential', 'priority': 'Priority', 'standard': 'Normal'}
TRACK_FILE = {'essential': 'intervention',   # file names kept so published links still work
              'priority': 'priority', 'standard': 'normal'}
TRACK_PACE = {'essential': 2, 'priority': 3, 'standard': 4}       # lessons per week (Tim, 28 Nov)

Lesson = namedtuple('Lesson', 'title week L published codes')
_P = _UM = _DEFS = None


def norm(t):
    t = re.sub(r'[^a-z0-9]+', ' ', (t or '').lower().replace('recognise', 'recognize')).strip()
    return re.sub(r'\b(centi|milli|kilo|)meters?\b', lambda m: m.group(1) + 'metre' + ('s' if m.group(0).endswith('s') else ''), t)


def pacing():
    global _P
    if _P is None:
        s = open(os.path.join(REPO, 'index.html'), encoding='utf-8').read()
        m = re.search(r'<script id="__data"[^>]*>(.*?)</script>', s, re.S)
        _P = json.loads(gzip.decompress(base64.b64decode(m.group(1).strip())))['PACING']
    return _P


def unit_map():
    global _UM
    if _UM is None:
        _UM = {u['id']: u for u in json.load(open(os.path.join(KIT, 'handoff', 'team', 'tests', 'unit_map.json')))['units']}
    return _UM


def defs():
    global _DEFS
    if _DEFS is None:
        import sys
        if KIT not in sys.path: sys.path.insert(0, KIT)
        import lessons as LS
        gid = {'PK4': 'PK', 'Kindergarten': 'K'}
        _DEFS = {}
        for L in LS.LESSONS:
            g = gid.get(L['grade'], L['grade'].replace('Grade ', 'G'))
            _DEFS.setdefault((g, norm(L['title'])), L)
        for (g, old), (new, folder) in RENAMED.items():
            L = _DEFS.get((g, norm(old)))
            if L: _DEFS.setdefault((g, norm(new)), {**L, 'title': new, 'slug': folder})
    return _DEFS


# lessons the calendar calls by a US name that the lesson's own definition does not have: without this row the unit test
# says "no lesson built" and leaves the lesson out
RENAMED = {
    ('G1', 'Draw pictograms (1-1)'): ('Draw picture graphs (1-1)', 'g1-draw-pictograms-1-1'),
    ('G1', 'Interpret pictograms (1-1)'): ('Interpret picture graphs (1-1)', 'g1-interpret-pictograms-1-1'),
    ('G5', 'Volume of a cuboid'): ('Volume of a rectangular prism', 'g5-volume-of-a-cuboid'),
}

# lessons whose name got US words after their folder was made: the folder (and every link to it) kept the old name.
# Without this row a quiz or test builder says "not published" and leaves the lesson out.
FOLDER = {
    'G1_Flexibly_partition_numbers_to_100': 'g1-flexibly-partition-numbers-to-100',
    'G1_Partition_numbers_to_100': 'g1-partition-numbers-to-100',
    'G2_Divide_2digit_by_1digit_flexible_partitioning': 'g2-divide-a-2-digit-number-by-a-1-digit-number-flexible-partitioning',
    'G2_Flexible_partitioning_of_numbers_to_1000': 'g2-flexible-partitioning-of-numbers-to-1000',
    'G2_Partition_numbers_to_100': 'g2-partition-numbers-to-100',
    'G2_Partition_numbers_to_1000': 'g2-partition-numbers-to-1000',
    'G2_Partition_the_whole': 'g2-partition-the-whole',
    'G3_Calculate_with_money': 'g3-calculate-with-money-us-dollars-cents',
    'G3_Convert_between_pounds_and_pence': 'g3-convert-between-pounds-and-pence',
    'G3_Estimate_with_money': 'g3-estimate-with-money-us-dollars-cents',
    'G3_Flexible_partitioning_of_numbers_to_10000': 'g3-flexible-partitioning-of-numbers-to-10000',
    'G3_Flexibly_partition_decimals': 'g3-flexibly-partition-decimals',
    'G3_Partition_a_mixed_number': 'g3-partition-a-mixed-number',
    'G3_Partition_decimals': 'g3-partition-decimals',
    'G3_Partition_numbers_to_1000': 'g3-partition-numbers-to-1000',
    'G3_Partition_numbers_to_10000': 'g3-partition-numbers-to-10000',
    'G3_Pounds_tens_ones_and_pence': 'g3-pounds-tens-ones-and-pence-us-dollars-cents',
    'G3_Solve_problems_with_money': 'g3-solve-problems-with-money-us-dollars-cents',
    'G4_Calculate_with_timetables': 'g4-calculate-with-timetables',
    'G4_Convert_between_metric_and_imperial_units': 'g4-convert-between-metric-and-imperial-units',
    'G4_Partition_numbers_to_1000000': 'g4-partition-numbers-to-1000000',
    'G4_Read_and_interpret_timetables': 'g4-read-and-interpret-timetables',
    'G5_Area_of_a_right_angled_triangle': 'g5-area-of-a-right-angled-triangle',
    'G5_Imperial_measures': 'g5-imperial-measures',
    'G5_Vertically_opposite_angles': 'g5-vertically-opposite-angles',
    'K_Count_backwards_within_10': 'k-count-backwards-within-10',
    'K_Describe_position_forwards_and_backwards': 'k-describe-position-forwards-and-backwards',
    'K_Partition_into_tens_and_ones': 'k-partition-into-tens-and-ones',
    'K_Unitising': 'k-unitising',
}


def lesson_slug(L):
    if L.get('slug'): return L['slug']
    if L.get('id') in FOLDER: return FOLDER[L['id']]
    gid = {'PK4': 'PK', 'Kindergarten': 'K'}.get(L['grade'], L['grade'].replace('Grade ', 'G'))
    return gid.lower() + '-' + re.sub(r'[^a-z0-9]+', '-', re.sub(r'(\d),(\d)', r'\1\2', L['title'].lower())).strip('-')


def supplements(uid):
    return [u for u in unit_map().values() if u.get('test_with') == uid]


def unit_steps(uid):
    u = unit_map()[uid]
    return {norm(t) for t in u.get('step_titles') or []} | {norm(t) for x in supplements(uid) for t in x.get('step_titles') or []}


def exam_week(uid):
    m = re.search(r'W(\d+)', unit_map()[uid].get('domain_exam') or '')
    return int(m.group(1)) if m else None


def _week_entries(g, tr):
    """[(week number, entry)] of one track of a grade's calendar, in order."""
    out = []
    for w in pacing()['grades'][g]['weeks']:
        wk = int(w['wk'][1:])
        for st in (w['t'].get(tr) or w['t'].get({'essential': 'intervention'}.get(tr, tr)) or {}).get('st', []):
            out.append((wk, st))
    return out


def _unit_entry(st, g, steps):
    return st.get('f') not in ('exam', 'map', 'test') and not (st.get('g') and st.get('g') != g) and norm(st.get('n')) in steps


def lessons_by_track(uid):
    u = unit_map()[uid]; g = u['grade']
    steps = unit_steps(uid)
    w1 = max([int(u['weeks'][1][1:])] + [int(x['weeks'][1][1:]) for x in supplements(uid) if x.get('weeks')])
    ex = exam_week(uid) or 99
    out, tw, skipped = {}, {}, {}
    for tr in sorted(TRACKS, key=lambda x: x != 'standard'):   # Standard first: the slower pacings' test weeks read it
        ents = _week_entries(g, tr)
        t = w1
        before = {norm(st['n']) for wk, st in ents if wk <= t and _unit_entry(st, g, steps)}
        while t + 1 <= ex:                                     # the next week still brings a NEW step of the unit
            nxt = {norm(st['n']) for wk, st in ents if wk == t + 1 and _unit_entry(st, g, steps)}
            if not nxt - before: break
            before |= nxt; t += 1
        # Tim 16 Dec: a capped pacing (Priority 3, Essential 2 a week) can teach a unit lesson after a gap week; the
        # unit assessment then comes after that pacing's LAST new lesson of the unit (never past the domain exam)
        # (only a lesson Standard teaches in this unit: a later unit's lesson that shares a step never moves it)
        stdn = {norm(l.title) for l in out.get('standard', [])}
        late = [wk for wk, st in ents if t < wk <= ex and _unit_entry(st, g, steps) and norm(st['n']) not in before
                and norm(st['n']) in stdn]
        if late and tr != 'standard': t = max(late)
        tw[tr] = t
        seen, ls, sk = set(), [], []
        for wk, st in ents:
            if wk > t or not _unit_entry(st, g, steps): continue
            n = norm(st['n'])
            if n in seen: continue
            seen.add(n)
            L = defs().get((g, n))
            pub = bool(L) and os.path.isfile(os.path.join(SITE, lesson_slug(L), 'index.html'))
            why = None if L else 'no lesson built'
            if L and L.get('enrichment'): why = 'enrichment'
            elif L and not pub: why = 'not published'
            if why: sk.append((st['n'], wk, why)); continue
            codes = [c.strip() for c in (L.get('ccss') or '').split(',') if c.strip()]
            codes += [c for c in st.get('c') or [] if c not in codes]      # the calendar's codes for the step
            ls.append(Lesson(L['title'], wk, L, pub, codes))
        out[tr], skipped[tr] = ls, sk
    out = {k: out[k] for k in TRACKS}; tw = {k: tw[k] for k in TRACKS}; skipped = {k: skipped[k] for k in TRACKS}
    return out, tw, skipped


def oddities(uid):
    """calendar notes for the report: a slower track's lessons not a subset of standard's, a later test week, repeats."""
    by, tw, sk = lessons_by_track(uid)
    u = unit_map()[uid]; w0 = int(u['weeks'][0][1:])
    std = {norm(l.title) for l in by['standard']}
    notes = []
    for tr in ('priority', 'essential'):
        extra = [l.title for l in by[tr] if norm(l.title) not in std]
        if extra: notes.append(f'{tr}: not on the standard track by its test week: ' + '; '.join(extra))
        if tw[tr] != tw['standard']: notes.append(f'{tr}: test week W{tw[tr]:02d} (standard W{tw["standard"]:02d})')
    for tr in TRACKS:
        early = [f'{l.title} (W{l.week:02d})' for l in by[tr] if l.week < w0]
        if early: notes.append(f'{tr}: taught before the unit weeks ({u["weeks"][0]}): ' + '; '.join(early))
        for t, wk, why in sk[tr]: notes.append(f'{tr}: "{t}" (W{wk:02d}) left out: {why}')
        cnt = {}
        for wk, st in _week_entries(u['grade'], tr):
            if wk <= tw[tr] and _unit_entry(st, u['grade'], unit_steps(uid)): cnt.setdefault(st['n'], []).append(wk)
        rep = [f'{n} (W' + ', W'.join(f'{w:02d}' for w in ws) + ')' for n, ws in cnt.items() if len(ws) > 1]
        if rep: notes.append(f'{tr}: on the calendar more than once: ' + '; '.join(rep))
    return notes


if __name__ == '__main__':
    import sys
    for uid in sys.argv[1:]:
        by, tw, _ = lessons_by_track(uid)
        print(uid, unit_map()[uid]['name'], {t: f'{len(by[t])} lessons, test W{tw[t]:02d}' for t in TRACKS})
        for t in TRACKS: print('  ', t[:5], ' | '.join(f'{l.title} W{l.week:02d} {",".join(l.codes)}' for l in by[t]))
        for n in oddities(uid): print('   !', n)
