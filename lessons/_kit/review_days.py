#!/usr/bin/env python3
"""Mixed review days on the calendar (audit #44; Tim, 27 Dec 2026: "Yes, two Grade 3 weeks first", then every grade).

    python3 lessons/_kit/review_days.py           # index.html, handoff/scripts/pacing.json, schedule.json, lessons/index.json
    python3 lessons/_kit/review_days.py --check   # exit 1 if a review week still holds repeats, or a pacing breaks the rule
    then:  python3 lessons/_kit/patch_site_lessons.py index.html lessons/index.json ; node home/build_sequence.js ;
           python3 lessons/_kit/publish.py --write

The last weeks of the year used to repeat old lessons. PLAN names the mixed review days (lessons/<grade>-mixed-review-<n>/)
that take the place of the repeats of a week in Standard. Priority gets the first ones, as many as it had repeats, so
Priority stays inside Standard. Essential keeps its own repeats. New lessons, tests and support days do not move.
The days are listed in lessons/index.json under "review_days", not under "lessons": they have no Extra Practice, homework or
warm-up of their own, so the scripts that go over all lessons leave them alone. Safe to run again."""
import base64, gzip, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import lock_pacing as L                                  # noqa: E402

INDEX = os.path.join(ROOT, 'lessons', 'index.json')
MARK = 'mix27'
# grade: {week: the numbers of its mixed review days}
PLAN = {
    'G3': {'W33': [1, 2, 3, 4], 'W34': [5, 6, 7, 8, 9]},
}
repeat = lambda s: s.get('rv') and not L.is_fixed(s) and s.get('x') != MARK
folder = lambda g, n: f'{g.lower()}-mixed-review-{n}'


def codes(g, n):
    """the standards of the day's 4 old lessons, as its slides show them"""
    with open(os.path.join(ROOT, 'lessons', folder(g, n), 'index.html'), encoding='utf-8') as f: t = f.read()
    return re.search(r'"ccss": "([^"]*)", "review": true', t).group(1).split(', ')


def step(g, n): return {'s': 'SUP', 'b': None, 'f': 'committee', 'n': f'Mixed review {n}', 'c': codes(g, n), 'p': 1, 'rv': 1, 'x': MARK}


def patch(P, log):
    for g, weeks in PLAN.items():
        W = {w['wk']: w for w in P['grades'][g]['weeks']}
        for wk, days in weeks.items():
            for tr in ('standard', 'priority'):
                t = L.T(W[wk], tr); st = t.get('st') or []; old = [s for s in st if repeat(s)]
                if not old: continue
                assert tr != 'standard' or len(old) == len(days), (g, wk, len(old), 'repeats', len(days), 'review days')
                assert len(old) <= len(days), (g, wk, tr)
                i = st.index(old[0]); new = [step(g, n) for n in days[:len(old)]]
                t['st'] = [s for s in st[:i] if not repeat(s)] + new + [s for s in st[i:] if not repeat(s)]
                t['sup'] = max(int(t.get('sup') or 0), L.days(P, wk) - len(t['st']))      # a day with no plan is a support day
                log.append(f'{g} {tr} {wk}: ' + ', '.join(s['n'] for s in old) + ' -> ' + ', '.join(s['n'] for s in new))


def check(P):
    bad = []
    for g, weeks in PLAN.items():
        W = {w['wk']: w for w in P['grades'][g]['weeks']}
        for wk, days in weeks.items():
            has = {tr: [s for s in (L.T(W[wk], tr) or {}).get('st') or []] for tr in ('standard', 'priority')}
            nm = {tr: [s['n'] for s in v if s.get('x') == MARK] for tr, v in has.items()}
            if nm['standard'] != [f'Mixed review {n}' for n in days]: bad.append(f'{g} {wk} standard: {nm["standard"]}')
            if not set(nm['priority']) <= set(nm['standard']): bad.append(f'{g} {wk}: Priority has a review day that Standard has not')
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
