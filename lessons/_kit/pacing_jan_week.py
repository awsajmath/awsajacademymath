#!/usr/bin/env python3
"""The first school week of 2027 starts on Monday 4 January, not Sunday 3 January (Ana, 31 Dec 2026: "School starts january
4th"; Sunday 3 January is the PD day). Week 15 keeps its 4 school days: Monday 4 to Thursday 7. No lesson or assessment
changes week, unit or order; each one in week 15 is one day later.

    python3 lessons/_kit/pacing_jan_week.py       # index.html (PACING.weekDates), schedule.json, handoff/scripts/pacing.json
    then:  python3 lessons/_kit/publish.py --write ; node home/build_sequence.js ; python3 lessons/_kit/year_docs.py ;
           node pd/session/book/first_steps.js, and the PD book and slides that read it
Safe to run again."""
import base64, gzip, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lock_pacing as L                                                    # noqa: E402
WK, OLD, NEW = 'W15', '2027-01-03', '2027-01-04'


def move(W, where):
    assert W['end'] == '2027-01-07' and W['days'] == 4 and W['start'] in (OLD, NEW), (where, W)
    was, W['start'] = W['start'], NEW
    print(f'{where}: {WK} {was} -> {NEW} to {W["end"]}, {W["days"]} school days')
    return was != NEW


text = open(L.SITE, encoding='utf-8').read()
m, D = L.load_site(text)
if move(D['PACING']['weekDates'][WK], 'index.html'):
    blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
    open(L.SITE, 'w', encoding='utf-8').write(text[:m.start(2)] + blob + text[m.end(2):])
for f in ('schedule.json', os.path.join('handoff', 'scripts', 'pacing.json')):   # one value changes, the rest of the file stays as it is
    p = os.path.join(HERE, f); s = open(p, encoding='utf-8').read()
    t, n = re.subn(r'("W15":\s*\{\s*"start":\s*")' + OLD, r'\g<1>' + NEW, s)
    assert n == 1 or re.search(r'"W15":\s*\{\s*"start":\s*"' + NEW, s), f
    json.loads(t); open(p, 'w', encoding='utf-8').write(t); print(f, 'changed' if n else 'already done')
