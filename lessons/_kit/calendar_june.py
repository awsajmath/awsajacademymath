#!/usr/bin/env python3
"""The end of this school year (audit 3.0, item 6 of the owner's list, 29 Dec 2026). Runs after pacing_january.py.

    python3 lessons/_kit/calendar_june.py            # patches index.html, pacing.json and schedule.json
    python3 lessons/_kit/calendar_june.py --dry      # the same, writes nothing
    python3 lessons/_kit/calendar_june.py --check    # exit 1 if the calendar does not hold these three changes
    then: node home/build_sequence.js, lessons/_kit/build_calendar.js, publish.py --write

1. Weeks 36 to 38, Kindergarten to Grade 5: a week with fewer than 4 planned days gets mixed review days up to 4, and keeps
   the rest as support days. With too few days for that, the weeks share them. A review day comes only when the pacing has taught its 4 old lessons (review_days.pick).
2. Grade 4 Priority: the 3 big multiplying and dividing lessons go from week 38 to the free days of week 26, before area
   (week 27), MAP (week 30) and the word problems (weeks 34 to 37). No other lesson moves.
3. Pre-K: the last lessons were dated after the last school day (week 39). They are in week 38, on its free days.
Safe to run again."""
import copy, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lock_pacing as L                                                    # noqa: E402
import review_days as R                                                    # noqa: E402
from pacing_25dec import save                                              # noqa: E402

WEEKS, FULL = ('W36', 'W37', 'W38'), 4
GRADES = ('K', 'G1', 'G2', 'G3', 'G4', 'G5')
G4_MOVE = ('Multiply up to a 4-digit number by a 1-digit number', 'Multiply a 2-digit number by a 2-digit number', 'Divide a 4-digit number by a 1-digit number')
week = lambda P, g, wk: next(w for w in P['grades'][g]['weeks'] if w['wk'] == wk)


def free(P, g, wk, tr):
    t = L.T(week(P, g, wk), tr); t['sup'] = max(0, L.days(P, wk) - len(t['st']) - (2 if g == 'PK' and wk == 'W38' else 0))


def pre_k(P, log):
    a, z = week(P, 'PK', 'W38'), week(P, 'PK', 'W39')
    for tr in L.TRACKS:
        A, Z = L.T(a, tr), L.T(z, tr)
        if not Z['st']: continue
        assert len(Z['st']) <= A['sup'], ('PK', tr, 'no room in week 38')
        log.append(f'PK {tr} W39 -> W38: ' + ', '.join(s['n'] for s in Z['st']))
        A['st'] = A['st'] + Z['st']; A['ev'] = (A.get('ev') or []) + (Z.get('ev') or []); Z['st'] = []; Z['ev'] = []; Z['sup'] = 0
        free(P, 'PK', 'W38', tr)
    for u in P['grades']['PK']['units'].values():
        for k in 'az':
            if u.get(k) == 'W39': u[k] = 'W38'


def grade4(P, log):
    a, z = (L.T(week(P, 'G4', wk), 'priority') for wk in ('W26', 'W38'))
    move = [s for s in z['st'] if s['n'] in G4_MOVE]
    if not move: return
    assert len(move) == 3 and len(move) <= a['sup'], 'Grade 4 Priority: no room in week 26'
    z['st'] = [s for s in z['st'] if s not in move]; a['st'] = a['st'] + [dict(s, mv=1) for s in move]
    free(P, 'G4', 'W26', 'priority'); free(P, 'G4', 'W38', 'priority')
    log.append('G4 priority W38 -> W26: ' + ', '.join(s['n'] for s in move))


def share(room, n):
    """n review days over the weeks, one each in turn, never more than a week's room: few days still reach the last week"""
    got = [0] * len(room)
    while n and got != room:
        for i, r in enumerate(room):
            if n and got[i] < r: got[i] += 1; n -= 1
    return got


def review(P, log):
    for g in GRADES:
        have = sorted(n for d in R.PLAN[g].values() for n in d)
        for tr in L.TRACKS:
            W = P['grades'][g]['weeks']; june = [w for w in W if w['wk'] in WEEKS]
            if any(s.get('x') == R.MARK for w in june for s in L.T(w, tr)['st']): continue
            taught = {R.plain(s['n']) for w in W if w['wk'] < WEEKS[0] for s in (L.T(w, tr) or {}).get('st') or []}
            fits = lambda n, k: all(R.plain(x) in k for x in R.old_lessons(g, n))
            every = taught | {R.plain(s['n']) for w in june for s in L.T(w, tr)['st']}
            left = [n for n in have if fits(n, every)]
            room = share([max(0, FULL - len(L.T(w, tr)['st'])) for w in june], len(left))
            for w, k in zip(june, room):
                t = L.T(w, tr); taught |= {R.plain(s['n']) for s in t['st']}
                days = [n for n in left if fits(n, taught)][:k]      # the lowest numbers first, so the days run in order
                if not days: continue
                left = [n for n in left if n not in days]
                t['st'] = t['st'] + [R.step(g, n) for n in days]; free(P, g, w['wk'], tr)
                log.append(f"{g} {tr} {w['wk']}: + " + ', '.join(f'Mixed review {n}' for n in days))


def patch(P):
    log = []; pre_k(P, log); grade4(P, log); review(P, log); return log


def check(P):
    bad = [f'not done: {x}' for x in patch(copy.deepcopy(P))]
    for g in GRADES:
        for tr in L.TRACKS:
            seen = set()
            for w in P['grades'][g]['weeks']:
                st = (L.T(w, tr) or {}).get('st') or []
                for s in st:                                         # in the week's own order
                    if s.get('x') == R.MARK: bad += [f"{g} {tr} {w['wk']}: {s['n']} asks for \"{x}\", not taught yet" for x in R.old_lessons(g, int(s['n'].split()[-1])) if R.plain(x) not in seen]
                    seen.add(R.plain(s['n']))
                if w['wk'] in WEEKS and not st: bad.append(f"{g} {tr} {w['wk']}: empty week")
    return bad


def main():
    text = open(L.SITE, encoding='utf-8').read(); m, D = L.load_site(text)
    if '--check' in sys.argv:
        bad = check(D['PACING']); print('\n'.join(bad) or 'end of the year: all right'); sys.exit(bool(bad))
    log = patch(D['PACING']); bad = check(D['PACING']); print('\n'.join(log + bad) or 'no change')
    if log and not bad and '--dry' not in sys.argv: save(text, m, D)
    sys.exit(bool(bad))


if __name__ == '__main__':
    main()
