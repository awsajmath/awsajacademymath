#!/usr/bin/env python3
"""The end of this school year (audit 3.0, item 6 of the owner's list, 29 Dec 2026). Runs after pacing_january.py.

    python3 lessons/_kit/calendar_june.py            # patches index.html, pacing.json and schedule.json
    python3 lessons/_kit/calendar_june.py --dry      # the same, writes nothing
    python3 lessons/_kit/calendar_june.py --check    # exit 1 if the calendar does not hold these changes
    then: node home/build_sequence.js, lessons/_kit/build_calendar.js, publish.py --write

1. Weeks 36 to 38, Kindergarten to Grade 5: a week with fewer than 4 planned days gets mixed review days up to 4, and keeps
   the rest as support days. With too few days for that, the weeks share them. A review day comes only when the pacing has taught its 4 old lessons (review_days.pick).
2. Grade 4 Priority: the 3 big multiplying and dividing lessons go from week 38 into their own domain, Base Ten (weeks 8 to 10),
   before its test, in the order of Standard (Ana, 29 Dec 2026: "within their proper domain"). The first fractions lessons of
   week 10 go to week 11 and 12, on free days. Those weeks are over this school year, so the 3 lessons come again as
   review days in week 26: before area (week 27), MAP (week 30) and the word problems (weeks 34 to 37).
   Grade 2 Priority, the same way (Ana, 29 Dec 2026): the 3 place value lessons go from weeks 36 to 38 into Base Ten, weeks 1 to 4,
   on its 3 free days and in the order of Standard. This school year they come again as review days in weeks 26 and 27, before MAP.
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
G2_MOVE = ('Find 1, 10 or 100 more or less', 'Count in 50s', 'Order numbers to 1,000')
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
    w = {k: L.T(week(P, 'G4', k), 'priority') for k in ('W08', 'W09', 'W10', 'W11', 'W12', 'W26', 'W38')}
    late = [s for s in w['W38']['st'] if s['n'] in G4_MOVE]
    if not late: return
    assert len(late) == 3 and w['W26']['sup'] >= 3, 'Grade 4 Priority: not the January plan'
    big, two, div = sorted(late, key=lambda s: G4_MOVE.index(s['n']))
    a, b, c, d, e = (w[k]['st'] for k in ('W08', 'W09', 'W10', 'W11', 'W12'))
    area, frac = a[4], c[1:4]
    assert area['n'].endswith('(area model)') and frac[2]['n'] == 'Recognize equivalent fractions' and c[4].get('f') == 'exam', 'Grade 4 Priority: weeks 8 to 12'
    w['W08']['st'] = a[:4] + [big]
    w['W09']['st'] = [area, two] + b[:3]
    w['W10']['st'] = [div] + b[3:] + [c[0], c[4]]                  # the unit test, the fractions strand and unit tests, the domain test
    w['W11']['st'] = d[:1] + frac + d[1:2]
    w['W12']['st'] = d[2:] + e
    w['W38']['st'] = [s for s in w['W38']['st'] if s not in late]
    w['W26']['st'] = w['W26']['st'] + [dict(copy.deepcopy(s), rv=1) for s in (big, two, div)]      # this school year weeks 8 to 10 are over
    for k in w:
        free(P, 'G4', k, 'priority'); assert len(w[k]['st']) <= L.days(P, k), k
    log.append('G4 priority W38 -> W08, W09, W10, and again as a review in W26: ' + ', '.join(s['n'] for s in (big, two, div)))


def grade2(P, log):
    w = {k: L.T(week(P, 'G2', k), 'priority') for k in ('W01', 'W02', 'W03', 'W04', 'W26', 'W27', 'W36', 'W37', 'W38')}
    late = {s['n']: s for k in WEEKS for s in w[k]['st'] if s['n'] in G2_MOVE}
    if not late: return
    assert len(late) == 3 and w['W26']['sup'] >= 2 and w['W27']['sup'] >= 1, 'Grade 2 Priority: not the January plan'
    more, fifty, order = (late[n] for n in G2_MOVE)
    a, b, c, d = (w[k]['st'] for k in ('W01', 'W02', 'W03', 'W04'))
    assert [s['n'] for s in c] == ['Hundreds, tens and ones', 'Compare numbers to 1,000', 'Count in 2s, 5s and 10s', 'Number line to 100'] and b[0]['n'] == 'Hundreds', 'Grade 2 Priority: weeks 1 to 4'
    w['W01']['st'] = a + b[:1]
    w['W02']['st'] = b[1:] + c[:1]
    w['W03']['st'] = [more, c[1], order, c[2], fifty]
    w['W04']['st'] = c[3:] + d
    for k in WEEKS: w[k]['st'] = [s for s in w[k]['st'] if s['n'] not in G2_MOVE and s.get('x') != R.MARK]      # review() fills them again
    again = [dict(copy.deepcopy(s), rv=1) for s in (more, fifty, order)]
    for s in (more, fifty, order): s.pop('x', None); s['p'] = 1                # part of the unit now, not an extra
    w['W26']['st'] = w['W26']['st'] + again[:2]; w['W27']['st'] = again[2:] + w['W27']['st']
    for k in w:
        free(P, 'G2', k, 'priority'); assert len(w[k]['st']) <= L.days(P, k), k
    log.append('G2 priority W36, W37, W38 -> W01 to W04, and again as a review in W26 and W27: ' + ', '.join(G2_MOVE))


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
    log = []; pre_k(P, log); grade4(P, log); grade2(P, log); review(P, log); return log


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
