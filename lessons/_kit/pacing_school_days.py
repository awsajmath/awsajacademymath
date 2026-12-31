#!/usr/bin/env python3
"""The site's weeks follow the school calendar 2026-2027, January to June 2027 (Ana, 31 Dec 2026). A short week was counted
from its first day, so three closed days held lessons. Eid dates are tentative on the school calendar.

  W20  7 to 11 Feb    Tue 9 Feb is National Sports Day: weekDates "off" (closed days inside a week; home/when.js daysOf)
  W25  15 to 18 Mar   Sun 14 Mar is still the Eid break: the week starts on Monday
  W30  19 to 22 Apr   Sun 18 Apr is a PLD day: the week starts on Monday
  PK4  W24 has 1 school day and W27 has 3, but they held up to 3 and 4 lessons. Lessons move EARLIER, never later, in the same
       order, so no weekly quiz asks about a lesson that is not taught yet, and every week keeps a day with no lesson
       where it can.

    python3 lessons/_kit/pacing_school_days.py           # index.html, handoff/scripts/pacing.json, schedule.json
    python3 lessons/_kit/pacing_school_days.py --check   # no lesson on a closed day, no PK4 week over its school days
    then:  python3 lessons/_kit/publish.py --write ; node home/build_sequence.js ; python3 lessons/_kit/year_docs.py
Safe to run again."""
import base64, datetime, gzip, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lock_pacing as L                                                    # noqa: E402
import spaced                                                              # noqa: E402

DATES = {'W20': {'off': ['2027-02-09']}, 'W25': {'start': '2027-03-15'}, 'W30': {'start': '2027-04-19'}}
# closed for students, from the school calendar (first and last day)
CLOSED = [('2027-01-03', '2027-01-03'), ('2027-02-09', '2027-02-09'), ('2027-03-08', '2027-03-14'), ('2027-03-31', '2027-04-03'),
          ('2027-04-18', '2027-04-18'), ('2027-05-16', '2027-05-22'), ('2027-06-25', '2027-08-31')]
# PK4: (pace, from week, to week, how many of its first lessons move), in this order
MOVES = [('standard', 'W22', 'W21', 1), ('standard', 'W23', 'W22', 1), ('standard', 'W24', 'W23', 2), ('standard', 'W27', 'W26', 1),
         ('priority', 'W22', 'W21', 1), ('priority', 'W23', 'W22', 1), ('priority', 'W24', 'W23', 2), ('priority', 'W27', 'W26', 1),
         ('essential', 'W24', 'W23', 1)]
BLOCKS = {'11': ('W20', 'W23'), '12': ('W23', 'W26')}                      # the first and last week of the two blocks after the moves


def school_days(w):
    a, z, out = datetime.date.fromisoformat(w['start']), datetime.date.fromisoformat(w['end']), []
    while a <= z:
        if a.isoformat() not in w.get('off', []): out.append(a.isoformat())
        a += datetime.timedelta(days=1)
    return out[:w['days']]


def patch(P):
    if P['weekDates']['W20'].get('off'): return False
    for k, v in DATES.items(): P['weekDates'][k].update(v)
    W = {w['wk']: w['t'] for w in P['grades']['PK']['weeks']}
    for tr, a, b, n in MOVES:
        x, y = W[a][tr], W[b][tr]
        y['st'] += x['st'][:n]; x['st'] = x['st'][n:]
        print(f'PK4 {tr} {a} -> {b}:', ', '.join(s['n'] for s in y['st'][-n:]))
    for wk in ('W20', 'W21', 'W22', 'W23', 'W24', 'W26', 'W27'):          # no more support days than school days with no lesson
        for t in W[wk].values(): t['sup'] = min(int(t.get('sup') or 0), max(0, P['weekDates'][wk]['days'] - len(t['st'])))
    for b, (a, z) in BLOCKS.items(): P['grades']['PK']['units'][b].update(a=a, z=z)
    return True


def check(P):
    bad = []
    for k, w in P['weekDates'].items():
        if w.get('extra') or w['start'] < '2027': continue
        D = school_days(w)
        if len(D) != w['days']: bad.append(f'{k}: {len(D)} dates for {w["days"]} school days')
        bad += [f'{k}: {d} is a closed day' for d in D for a, z in CLOSED if a <= d <= z]
        for x in P['grades']['PK']['weeks']:
            if x['wk'] == k: bad += [f'PK4 {k} {tr}: {len(t["st"])} lessons, {w["days"]} school days' for tr, t in x['t'].items() if len(t['st']) > w['days']]
    return bad


def main():
    text = open(L.SITE, encoding='utf-8').read(); m, D = L.load_site(text); P = D['PACING']
    if '--check' not in sys.argv and patch(P):
        blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
        with open(L.SITE, 'w', encoding='utf-8') as f: f.write(text[:m.start(2)] + blob + text[m.end(2):])
        with open(L.PJ, encoding='utf-8') as f: Pj = json.load(f)
        Pj['weekDates'] = P['weekDates']; Pj['grades']['PK'] = P['grades']['PK']
        with open(L.PJ, 'w', encoding='utf-8') as f: json.dump(Pj, f, ensure_ascii=False)
        with open(spaced.SCHEDULE, 'w', encoding='utf-8') as f: json.dump(spaced.build_schedule(L.PJ), f, indent=0, ensure_ascii=False)
    bad = check(P); print('\n'.join(bad) or 'school calendar: every lesson week is all right'); sys.exit(bool(bad))


if __name__ == '__main__':
    main()
