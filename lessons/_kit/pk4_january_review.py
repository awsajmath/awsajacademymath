#!/usr/bin/env python3
"""PK4's first week back, 4 to 7 January 2027 (audit 4): three review lessons, the same in every pacing.

Monday is the strand assessment (home/teaching.js backWeek). Tuesday to Thursday repeat lessons taught before the break, so
there is something to teach while the groups are made. Nothing else moves. A review step has "rv": 1 (index.html labels it
Review), "b" is the block of this week (PK4's blocks are read by it, so an earlier block does not run on into January) and "on": its school day in the week, 0 = the first (index.html maStepDay), because Monday has no step of its own.

  python3 lessons/_kit/pk4_january_review.py           writes index.html, pacing.json and schedule.json (safe to run again)
  python3 lessons/_kit/pk4_january_review.py --check   exit 1 if the week is not as below
Then: publish.py --write, node home/build_sequence.js, year_docs.py."""
import base64, gzip, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lock_pacing as L, spaced

WEEK, MARK, BLOCK, TRACKS = 'W15', 'jan5', 9, ('standard', 'priority', 'essential')
LESSONS = [(1, 'Represent 0 to 5', 7), (2, 'Composition', 7), (3, 'Find 6, 7 and 8', 9)]     # school day, lesson, the block that taught it


def steps(P, tr):
    """copies of the steps as they were first taught in this pacing"""
    out = []
    for on, n, b in LESSONS:
        s = next(s for w in P['grades']['PK']['weeks'] if w['wk'] < WEEK for s in w['t'][tr]['st'] if s['n'] == n and s['b'] == b)
        out.append({**{k: s[k] for k in ('s', 'n', 'p', 'b', 'c') if k in s}, 'b': BLOCK, 'rv': 1, 'on': on, 'x': MARK})
    return out


def main():
    text = open(L.SITE, encoding='utf-8').read(); m, D = L.load_site(text); P = D['PACING']
    W = next(w for w in P['grades']['PK']['weeks'] if w['wk'] == WEEK)
    bad = [tr for tr in TRACKS if W['t'][tr]['st'] != steps(P, tr)]
    if '--check' in sys.argv or not bad:
        print('PK4 January review: ' + ('not in ' + ', '.join(bad) if bad else 'all right')); sys.exit(bool(bad))
    for tr in TRACKS:
        t = W['t'][tr]; assert all(s.get('x') == MARK for s in t['st']), (tr, t['st'])
        t['st'] = steps(P, tr); t['sup'] = 0                  # Monday is the strand assessment
        print(f'PK4 {tr} {WEEK}:', ', '.join(s['n'] for s in t['st']))
    blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
    with open(L.SITE, 'w', encoding='utf-8') as f: f.write(text[:m.start(2)] + blob + text[m.end(2):])
    with open(L.PJ, encoding='utf-8') as f: Pj = json.load(f)
    Pj['grades']['PK'] = P['grades']['PK']
    with open(L.PJ, 'w', encoding='utf-8') as f: json.dump(Pj, f, ensure_ascii=False)
    with open(spaced.SCHEDULE, 'w', encoding='utf-8') as f: json.dump(spaced.build_schedule(L.PJ), f, indent=0, ensure_ascii=False)


if __name__ == '__main__':
    main()
