"""Off-Common Core calendar spots (Tim, 21 Dec 2026; thread "Fix 3 off-Common Core calendar spots").

    python3 lessons/_kit/ccss_calendar_spots.py          # patches index.html, handoff/scripts/pacing.json (+ schedule.json)
    python3 lessons/_kit/ccss_calendar_spots.py --dry    # prints the change list, writes nothing
    then:  node home/build_sequence.js
           python3 lessons/_kit/testdays/sync_domain_tests.py
           python3 lessons/_kit/handoff/team/tests/build_unit_map.py   (before re-rendering unit tests)

Tim's decisions:
  - G1 (card 1, 21 Dec): the 3 Grade 2 lessons (two-digit + two-digit, 2.NBT.B.5; they were tagged 1.NBT.C.4) leave the
    Grade 1 calendar on all pacings, review copies too, and join the Grade 1 Enrichment list. Each freed day becomes a
    support (catch-up) block. Lesson folders are kept.
  - G3 (card 2, 21 Dec): the 11 and 12 times-table lessons (tagged 3.OA.C.7, which stops at 10 x 10) do the same: off
    the Grade 3 calendar, onto the Grade 3 Enrichment list, freed days become support (catch-up) blocks.
  - G4: no change (its calendar stops at hundredths; the 3-place decimal lessons sit in the Grade 5 calendar, on grade).
Uses the lock_pacing.py machinery (REMOVE = every copy leaves; the freed day becomes a support block). Safe to run again.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lock_pacing as L                                  # noqa: E402
from us_titles import cl_norm                            # noqa: E402

# (grade, calendar title, codes it really teaches, why)
SPOTS = [
    ('G1', 'Add two 2-digit numbers (not across a 10)', ['2.NBT.B.5'],
     'Adding two 2-digit numbers is Grade 2 (2.NBT.B.5). Grade 1 adds a 2-digit number and a 1-digit number or a multiple of 10 (1.NBT.C.4).'),
    ('G1', 'Add two 2-digit numbers (across a 10)', ['2.NBT.B.5'],
     'Adding two 2-digit numbers is Grade 2 (2.NBT.B.5). Grade 1 adds a 2-digit number and a 1-digit number or a multiple of 10 (1.NBT.C.4).'),
    ('G1', 'Mixed addition and subtraction', ['2.NBT.B.5'],
     'Adding and subtracting two 2-digit numbers (45 + 16, 72 - 46) is Grade 2 (2.NBT.B.5).'),
    ('G3', '11 times-table and division facts', [],
     'Common Core Grade 3 stops at 10 x 10 (3.OA.C.7); the 11 times table is not in any grade of Common Core.'),
    ('G3', '12 times-table and division facts', [],
     'Common Core Grade 3 stops at 10 x 10 (3.OA.C.7); the 12 times table is not in any grade of Common Core.'),
]
MARK = 'CCSS spots 21 Dec'


def was(P, g, title):
    hits = []
    for w in P['grades'][g]['weeks']:
        for tr in L.TRACKS:
            for st in (L.T(w, tr) or {}).get('st') or []:
                if not L.is_fixed(st) and cl_norm(st.get('n') or '') == cl_norm(title) and not st.get('rv'):
                    hits.append(f'{w["wk"]} {tr}')
    return ('Was on the calendar: ' + ', '.join(hits) + '.') if hits else ''


def patch_enrich(D, log):
    for g, title, codes, why in SPOTS:
        Lst = D['ENRICH'].setdefault(g, [])
        if any(cl_norm(e['t']) == cl_norm(title) for e in Lst): continue
        Lst.append({'t': title, 'c': codes, 'why': f'Beyond the {L.GNAME[g]} CCSS: {why}', 'was': was(D['PACING'], g, title)})
        Lst.sort(key=lambda e: e['t'].lower()); log.append(f'Enrichment {g} + {title}')


def patch_ccssmap(M, log):
    """The lessons no longer count as covering their old own-grade code in the CCSS map."""
    for g, title, codes, why in SPOTS:
        for dm in M['grades'][g]['domains']:
            for r in dm['rows']:
                n = len(r['ls'])
                r['ls'] = [x for x in r['ls'] if not (cl_norm(x['t']) == cl_norm(title) and x.get('g') in (None, g))]
                if len(r['ls']) != n: log.append(f'CCSS map {g}: {r["c"]} - {title}')


def main():
    L.REMOVE = [(g, t, None, 'CCSS', why.split('. ')[0]) for g, t, c, why in SPOTS]
    L.REPLACE, L.ADD, L.ESSENTIAL, L.ENRICH = [], [], [], []
    L.MARK = MARK
    dry = '--dry' in sys.argv
    # Enrichment "was" lines and the CCSS map read the calendar BEFORE the lessons leave it
    text = open(L.SITE, encoding='utf-8').read()
    m, D = L.load_site(text)
    log = []
    patch_enrich(D, log); patch_ccssmap(D['CCSSMAP'], log)
    for x in log: print(x)
    if not dry and log:
        import base64, gzip
        blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
        open(L.SITE, 'w', encoding='utf-8').write(text[:m.start(2)] + blob + text[m.end(2):])
    L.main()                                               # calendar (all pacings, review copies), Units tab note, pacing.json


if __name__ == '__main__':
    main()
