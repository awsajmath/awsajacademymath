#!/usr/bin/env python3
"""Mixed review days on the calendar (audit #44; Tim, 27 Dec 2026: "Yes, two Grade 3 weeks first", then every grade).

    python3 lessons/_kit/review_days.py           # index.html, handoff/scripts/pacing.json, schedule.json, lessons/index.json
    python3 lessons/_kit/review_days.py --check   # exit 1 if a review week still holds repeats, or a pacing breaks the rule
    then:  python3 lessons/_kit/patch_site_lessons.py index.html lessons/index.json ; node home/build_sequence.js ;
           python3 lessons/_kit/publish.py --write

The last weeks of the year used to repeat old lessons. PLAN names the mixed review days (lessons/<grade>-mixed-review-<n>/)
that take the place of the repeats of a week in Standard. Priority gets as many of them as it had repeats (never
more than the week has days left): from this week or an earlier one,
the ones whose old lessons it has taught, so Priority stays inside Standard. Essential keeps its own repeats. New lessons, tests and support days do not move.
The days are listed in lessons/index.json under "review_days", not under "lessons": they have no Extra Practice, homework or
warm-up of their own, so the scripts that go over all lessons leave them alone. Safe to run again."""
import base64, gzip, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import lock_pacing as L                                  # noqa: E402

INDEX = os.path.join(ROOT, 'lessons', 'index.json')
MARK = 'mix27'
run = lambda a, b: list(range(a, b + 1))
# grade: {week: the numbers of its mixed review days}
PLAN = {
    'K': {'W31': run(1, 3), 'W32': run(4, 7), 'W33': run(8, 11), 'W34': run(12, 14), 'W35': run(15, 18), 'W36': run(19, 22)},
    'G1': {'W26': run(1, 3), 'W27': run(4, 5), 'W28': run(6, 9), 'W29': run(10, 13), 'W30': run(14, 15), 'W31': run(16, 19),
           'W33': run(20, 22), 'W34': run(23, 24), 'W36': run(25, 28), 'W37': run(29, 32), 'W38': run(33, 36)},
    'G2': {'W27': run(1, 3), 'W32': run(4, 8), 'W33': run(9, 13), 'W34': run(14, 18), 'W35': run(19, 23), 'W36': run(24, 28),
           'W37': run(29, 33), 'W38': run(34, 37)},
    'G3': {'W33': run(1, 4), 'W34': run(5, 9), 'W35': run(10, 14), 'W36': run(15, 19), 'W37': run(20, 24), 'W38': run(25, 29)},
    'G4': {'W38': run(1, 5)},
    'G5': {'W32': run(1, 1), 'W33': run(2, 5), 'W34': run(6, 9)},
}
repeat = lambda s: s.get('rv') and not L.is_fixed(s) and s.get('x') != MARK
folder = lambda g, n: f'{g.lower()}-mixed-review-{n}'


def codes(g, n):
    """the standards of the day's 4 old lessons, as its slides show them"""
    with open(os.path.join(ROOT, 'lessons', folder(g, n), 'index.html'), encoding='utf-8') as f: t = f.read()
    return re.search(r'"ccss": "([^"]*)", "review": true', t).group(1).split(', ')


def step(g, n): return {'s': 'SUP', 'b': None, 'f': 'committee', 'n': f'Mixed review {n}', 'c': codes(g, n), 'p': 1, 'rv': 1, 'x': MARK}


def old_lessons(g, n):
    with open(os.path.join(ROOT, 'lessons', folder(g, n), 'index.html'), encoding='utf-8') as f: return json.loads(re.search(r'"reviewOf": (\[.*?\])', f.read()).group(1))


plain = lambda t: re.sub(r'\W+', ' ', re.sub(r'^\(R\)\s*', '', t).lower()).strip()


def pick(g, days, k, taught, week=()):
    """the k days with the fewest lessons this pacing has not taught (this week's days first, then the newest), in order"""
    miss = lambda n: sum(plain(x) not in taught for x in old_lessons(g, n))
    return sorted(sorted(days, key=lambda n: (miss(n), n not in week, n if n in week else -n))[:max(0, k)])


def patch(P, log):
    for g, weeks in PLAN.items():
        for w in P['grades'][g]['weeks']:                    # a day whose problems changed: its standards follow
            for s in [s for tr in ('standard', 'priority') for s in (L.T(w, tr) or {}).get('st') or [] if s.get('x') == MARK]:
                c = codes(g, int(s['n'].split()[-1]))
                if s['c'] != c: s['c'] = c; log.append(f"{g} {w['wk']} {s['n']}: {', '.join(c)}")
        W = {w['wk']: w for w in P['grades'][g]['weeks']}
        told = {tr: {} for tr in ('standard', 'priority')}   # week: every lesson this pacing has taught by its end
        for tr in told:
            seen = set()
            for w in P['grades'][g]['weeks']: seen |= {plain(s['n']) for s in (L.T(w, tr) or {}).get('st') or []}; told[tr][w['wk']] = set(seen)
        pool = []                                            # the days up to this week that Priority has not had
        for wk, days in weeks.items():
            pool += days
            for tr in ('standard', 'priority'):
                t = L.T(W[wk], tr); st = t.get('st') or []; old = [s for s in st if repeat(s)]
                if not old: continue
                assert tr != 'standard' or len(old) == len(days), (g, wk, len(old), 'repeats', len(days), 'review days')
                room = L.days(P, wk) - (len(st) - len(old))              # the new lessons of the week keep their days
                new = [step(g, n) for n in (days if tr == 'standard' else pick(g, pool, min(len(old), room), told[tr][wk], days))]
                if tr == 'priority': used = {s['n'] for s in new}; pool = [n for n in pool if f'Mixed review {n}' not in used]
                i = st.index(old[0]) if tr == 'standard' or L.is_fixed(st[-1]) else len(st)      # Priority: after the week's new lessons
                t['st'] = [s for s in st[:i] if not repeat(s)] + new + [s for s in st[i:] if not repeat(s)]
                t['sup'] = max(0, L.days(P, wk) - len(t['st']))      # a day with no plan is a support day
                log.append(f'{g} {tr} {wk}: ' + ', '.join(s['n'] for s in old) + ' -> ' + ', '.join(s['n'] for s in new))


def check(P):
    bad = []
    for g, weeks in PLAN.items():
        W = {w['wk']: w for w in P['grades'][g]['weeks']}; sofar = set()
        for tr in ('standard', 'priority'):                  # a review day holds only lessons the pacing has taught
            seen = set()
            for w in P['grades'][g]['weeks']:
                st = (L.T(w, tr) or {}).get('st') or []; seen |= {plain(s['n']) for s in st}
                bad += [f"{g} {w['wk']} {tr}: {s['n']} asks for \"{x}\", not taught yet" for s in st if s.get('x') == MARK
                        for x in old_lessons(g, int(s['n'].split()[-1])) if plain(x) not in seen]
        for wk, days in weeks.items():
            sofar |= {f'Mixed review {n}' for n in days}
            has = {tr: [s for s in (L.T(W[wk], tr) or {}).get('st') or []] for tr in ('standard', 'priority')}
            nm = {tr: [s['n'] for s in v if s.get('x') == MARK] for tr, v in has.items()}
            if nm['standard'] != [f'Mixed review {n}' for n in days]: bad.append(f'{g} {wk} standard: {nm["standard"]}')
            if not set(nm['priority']) <= sofar: bad.append(f'{g} {wk}: Priority has a review day that Standard has not had')
            bad += [f'{g} {wk} {tr}: still repeats {s["n"]}' for tr, v in has.items() for s in v if repeat(s)]
            for tr in has:
                t = L.T(W[wk], tr); n = len(t.get('st') or []) + int(t.get('sup') or 0)
                if n != L.days(P, wk): bad.append(f'{g} {wk} {tr}: {n} days planned, {L.days(P, wk)} school days')
            bad += [f'{folder(g, n)}: no {f}' for n in days for f in ('index.html', 'sheet.pdf') if not os.path.isfile(os.path.join(ROOT, 'lessons', folder(g, n), f))]
    return bad


def main():
    text = open(L.SITE, encoding='utf-8').read(); m, D = L.load_site(text); P = D['PACING']
    if '--check' in sys.argv:
        bad = check(P); print('\n'.join(bad) or 'mixed review days: all right'); sys.exit(bool(bad))
    log = []; patch(P, log); print('\n'.join(log) or 'calendar: no change')
    if log:
        blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
        with open(L.SITE, 'w', encoding='utf-8') as f: f.write(text[:m.start(2)] + blob + text[m.end(2):])
        with open(L.PJ, encoding='utf-8') as f: Pj = json.load(f)
        for g in PLAN: Pj['grades'][g] = json.loads(json.dumps(P['grades'][g]))       # the copy follows the site
        with open(L.PJ, 'w', encoding='utf-8') as f: json.dump(Pj, f, ensure_ascii=False)
        import spaced
        with open(spaced.SCHEDULE, 'w', encoding='utf-8') as f: json.dump(spaced.build_schedule(L.PJ), f, indent=0, ensure_ascii=False)
    raw = open(INDEX, encoding='utf-8').read(); I = json.loads(raw); have = I.get('review_days')
    I['review_days'] = [{'id': f'{g}_Mixed_review_{n}', 'grade': g, 'title': f'Mixed review {n}', 'path': f'lessons/{folder(g, n)}/',
                         'sheet': f'lessons/{folder(g, n)}/sheet.pdf', 'ccss': ', '.join(codes(g, n)), 'week': int(wk[1:])} for g, w in PLAN.items() for wk, d in w.items() for n in d]
    if I['review_days'] != have:
        ind = re.match(r'\{\n( *)', raw)
        with open(INDEX, 'w', encoding='utf-8') as f: f.write(json.dumps(I, ensure_ascii=False, indent=len(ind.group(1)) if ind else None) + ('\n' if raw.endswith('\n') else ''))
        print('lessons/index.json:', len(I['review_days']), 'review days')


if __name__ == '__main__':
    main()
