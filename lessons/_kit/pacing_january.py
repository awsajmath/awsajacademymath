#!/usr/bin/env python3
"""The January plans: weeks 15 to 38 of this school year, every grade and pacing (the owner, 27 Dec 2026).

    python3 lessons/_kit/pacing_january.py            # patches index.html, pacing.json and schedule.json
    python3 lessons/_kit/pacing_january.py --dry      # the same, writes nothing
    python3 lessons/_kit/pacing_january.py --check    # exit 1 if the calendar is not the plan
    then: testdays/sync_domain_tests.py, handoff/team/tests/build_unit_map.py, assess/sequence.py, the quizzes and unit
          tests that change, node home/build_sequence.js, publish.py --write

pacing_january.json is the plan the owner approved (made from the audit's *.keep.json lists): one row for each school day,
[kind, name, tag, live week, two]. Kinds: L lesson, T strand or unit test, X domain test (name = the domain).
Tags: added (a lesson the site has that was not on this pacing), moved (it came after its domain test), again (a repeat).
Rules it keeps: weeks 1 to 14 do not change; the order of domains, units, tests and lessons does not change; no mixed review.
A lesson with two days has two steps; the second has "d2" and the page calls it "Day 2".
A moved lesson has "mv". Neither makes a unit of its own on the pages (index.html maGradePlan), so no test is added.
Only for this school year. The whole-year plans come next August. Safe to run again."""
import copy, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lock_pacing as L                                                    # noqa: E402
from pacing_25dec import save                                              # noqa: E402

PLAN = os.path.join(HERE, 'pacing_january.json')
FIRST, MARK = 15, 'jan27'
KIND = {'Strand assessment': 'strand', 'Unit pre-assessment': 'upre', 'Unit post-assessment': 'upost'}
# the plan's name -> the lesson's name on the live site
NAME = {}
# lessons that join after their unit's last assessment (weeks 1 to 14): they keep their own place on the page (step key "lt")
LATE = {('G5', 'Equivalent fractions and simplifying')}
LATER = {('G2', 'priority', 'W26'), ('G2', 'priority', 'W27'), ('G2', 'priority', 'W36'), ('G2', 'priority', 'W37'), ('G2', 'priority', 'W38'), ('PK', 'W38'), ('G4', 'priority', 'W26'), ('G4', 'priority', 'W38')}
wn = lambda w: int(w[1:])
squash = lambda s: re.sub(r'[^a-z0-9]+', '', L.us_sp(s.lower()))
lesson = lambda s: not L.is_fixed(s)


def test_tag(s): return s['k'], squash(s['n'].split(' · ', 1)[1])


class Steps:
    """Finds the calendar step for a plan row: the grade's own step first, then another grade's, then a new one."""
    def __init__(self, text, D):
        self.P = D['PACING']; self.C = L.Ctx(text, D); self.by = {}
        for slug in self.C.idx: self.by.setdefault(squash(self.C.title(slug)), []).append(slug)

    def new(self, g, name):
        for tr in L.TRACKS:
            for w in self.P['grades'][g]['weeks']:
                for s in (L.T(w, tr) or {}).get('st') or []:
                    if lesson(s) and s['n'] == name and not s.get('rv'):
                        s = copy.deepcopy(s); s.pop('ad', None); return s
        order = list(self.P['grades']); at = order.index(g)
        have = sorted(self.by.get(squash(name), []), key=lambda x: (abs(order.index(self.C.grade(x)) - at), self.C.grade(x)))
        assert have, f'{g}: no lesson called "{name}"'
        codes = [c for c in re.split(r',\s*', re.sub(r'\s*\([^)]*\)', '', self.C.idx[have[0]].get('ccss') or '')) if c]
        s = self.C.step(g, have[0], codes); s['x'] = MARK
        return s


def week_steps(F, g, tr, weeks, rows):
    """{week: steps} of one pacing from the plan rows; every live step it uses is used once."""
    live = {w['wk']: (L.T(w, tr) or {}).get('st') or [] for w in weeks}
    pool = [(wk, s) for wk, st in live.items() if wn(wk) >= FIRST for s in st]
    taught = {s['n'] for wk, st in live.items() if wn(wk) < FIRST for s in st if lesson(s)}
    out, last = {}, None

    def take(ok, wk, what):
        hit = [x for x in pool if ok(x[1])]
        assert hit, (g, tr, what)
        x = next((x for x in hit if x[0] == wk), hit[0]); pool.remove(x); return copy.deepcopy(x[1])
    for wk, v in rows.items():
        out[wk] = []
        for kind, name, tag, was, two in v:
            if kind == 'X': s = take(lambda s: s.get('f') == 'exam' and s['d'] == name, was, name); last = None
            elif kind == 'T':
                a, b = name.split(': ', 1)
                s = take(lambda s: s.get('f') == 'test' and test_tag(s) == (KIND[a], squash(b)), was, name); last = None
            else:
                name = NAME.get(name, name)
                if two and last and squash(last['n']) == squash(name) and not last.get('d2'): s = dict(copy.deepcopy(last), d2=1)
                elif tag == 'added':
                    s = F.new(g, name)
                    if (g, name) in LATE: s['lt'] = 1
                else: s = take(lambda s: lesson(s) and s['n'] == name, was, name)
                if tag == 'moved': s.pop('rv', None); s.pop('e', None); s['mv'] = 1      # it is now a lesson of its domain
                if name not in taught: s.pop('rv', None)
                taught.add(name); last = s
            out[wk].append(s)
    return out


def blocks(G, P):
    """the domains' weeks, the test cards and the support lists follow the new weeks"""
    W = G['weeks']; days = lambda w: L.days(P, w['wk'])
    dom = sorted(((k, u) for k, u in G['units'].items() if u.get('kind') == 'domain'), key=lambda x: wn(x[1]['a']))
    old = {k: (wn(u['a']), wn(u['z'])) for k, u in G['units'].items()}
    ex = {u['dom']: [wn(w['wk']) for w in W for tr in L.TRACKS for s in (L.T(w, tr) or {}).get('st') or [] if s.get('f') == 'exam' and s['d'] == u['dom']] for _, u in dom}
    seq = [(k, u) for k, u in dom if old[k][1] >= FIRST]
    for i, (k, u) in enumerate(seq):
        late = max(ex[u['dom']]) != old[k][1] and any(max(ex[v['dom']]) < max(ex[u['dom']]) for _, v in dom[dom.index((k, u)) + 1:])
        if late: continue                                                  # Grade 3 Base Ten: its test comes after the next domain
        u['z'] = f'W{max(ex[u["dom"]]):02d}'
        if i + 1 < len(seq):
            z, nxt = wn(u['z']), seq[i + 1][1]                             # its tests can sit in the week before its first lesson
            after = any(lesson(s) for w in W if wn(w['wk']) == z for tr in L.TRACKS for st in [(L.T(w, tr) or {}).get('st') or []]
                        for s in st[max([j for j, q in enumerate(st) if q.get('f') == 'exam' and q['d'] == u['dom']] or [len(st)]) + 1:])
            nxt['a'] = f'W{z if after else z + 1:02d}'
    E = G['units'].get('E')
    if E: E['a'] = f'W{min(wn(E["z"]), wn(seq[-1][1]["z"]) + 1):02d}'
    # the week's domain test card
    cards = {w['exam']['dom']: w.pop('exam') for w in W if wn(w['wk']) >= FIRST and w.get('exam')}
    for dm, c in cards.items(): next(w for w in W if wn(w['wk']) == max(ex[dm]))['exam'] = c
    # the support lessons of a domain stay with their domain, in the same order
    new = {k: (wn(u['a']), wn(u['z'])) for k, u in G['units'].items()}
    if new == old: return
    order = [k for k, _ in dom] + (['E'] if E else [])
    home = lambda n, R: next((k for k in order if R[k][0] <= n <= R[k][1]), None)
    for tr in L.TRACKS:
        pills = {}
        for w in W:
            if wn(w['wk']) >= FIRST and L.T(w, tr): pills.setdefault(home(wn(w['wk']), old), []).extend(L.T(w, tr).get('pl') or []); L.T(w, tr)['pl'] = []
        for k, v in pills.items():
            into = [w for w in W if wn(w['wk']) >= FIRST and L.T(w, tr) is not None and days(w) > 1 and home(wn(w['wk']), new) == k]
            for i, p in enumerate(v): L.T(into[i * len(into) // len(v)], tr)['pl'].append(p)


def patch(text, D, log):
    P, plan = D['PACING'], json.load(open(PLAN, encoding='utf-8')); F = Steps(text, D)
    ready = {(g, tr): week_steps(F, g, tr, P['grades'][g]['weeks'], {wk: r[tr] for wk, r in X['weeks'].items()}) for g, X in plan.items() for tr in L.TRACKS}
    for g, X in plan.items():
        G = P['grades'][g]
        for w in G['weeks']:
            wk = w['wk']
            if wn(wk) < FIRST or wk not in X['weeks']: continue
            w.pop('map', None)                                             # MAP is for Grades 3 to 5 only, in week 30 (the owner, 28 Dec)
            if X['map'] == wk: w['map'] = 1
            for tr in L.TRACKS:
                t = L.T(w, tr); st = ready[g, tr][wk]
                if X['map'] == wk: st = [{'f': 'map', 'n': 'MAP Growth window (spring)'}] + st
                if t['st'] == st: continue
                log.append(f'{g} {tr} {wk}: ' + ' ; '.join(s['n'] + (' (day 2)' if s.get('d2') else '') for s in st))
                t['st'] = st; t['sup'] = max(0, L.days(P, wk) - len(st))      # a day with no plan is a support day
        if X['end'] == 'W35' or g == 'G5': blocks(G, P)      # Pre-K and Grade 4: no test moves


def rows_of(P, g, tr, wk):
    """a week of the calendar as plan rows: (kind, name)"""
    w = next(w for w in P['grades'][g]['weeks'] if w['wk'] == wk); out = []
    for s in L.T(w, tr)['st']:
        if s.get('f') == 'map': continue
        out.append(('X', s['d']) if s.get('f') == 'exam' else ('T',) + test_tag(s) if s.get('f') == 'test' else ('L', squash(s['n'])))
    return out


def check(P):
    bad, plan = [], json.load(open(PLAN, encoding='utf-8'))
    for g, X in plan.items():
        G = P['grades'][g]
        for wk, r in X['weeks'].items():
            for tr in L.TRACKS:
                if (g, tr, wk) in LATER or (g, wk) in LATER: continue      # changed again by calendar_june.py, which checks them
                want = [('X', n) if k == 'X' else ('T', KIND[n.split(': ')[0]], squash(n.split(': ', 1)[1])) if k == 'T' else ('L', squash(NAME.get(n, n))) for k, n, *_ in r[tr]]
                if [x for x in rows_of(P, g, tr, wk) if not (wk >= 'W36' and x[1].startswith('mixedreview'))] != want: bad.append(f'{g} {tr} {wk}: not the plan')
        for w in G['weeks']:
            for tr in L.TRACKS:
                st = L.T(w, tr)['st']
                if w['wk'] < 'W36' and any(s['n'].startswith('Mixed review') for s in st): bad.append(f'{g} {tr} {w["wk"]}: still has mixed review')
                if any(s.get('f') == 'map' for s in st) != bool(w.get('map')): bad.append(f'{g} {tr} {w["wk"]}: MAP card and MAP step differ')
        for tr in L.TRACKS:
            for u in G['units'].values():
                if u.get('kind') != 'domain': continue
                wks = [wn(w['wk']) for w in G['weeks'] for s in L.T(w, tr)['st'] if s.get('f') == 'exam' and s['d'] == u['dom']]
                if len(wks) != 1: bad.append(f'{g} {tr} {u["dom"]}: {len(wks)} domain tests')
        if [w['wk'] for w in G['weeks'] if w.get('map')] != [X['map']] * bool(X['map']): bad.append(f'{g}: MAP is not in {X["map"] or "no week"}')
    return bad


def main():
    text = open(L.SITE, encoding='utf-8').read(); m, D = L.load_site(text)
    if '--check' in sys.argv:
        bad = check(D['PACING']); print('\n'.join(bad) or 'January plans: all right'); sys.exit(bool(bad))
    if any(s.get('d2') for w in D['PACING']['grades']['G1']['weeks'] for tr in L.TRACKS for s in L.T(w, tr)['st']):
        print('January plans: already in the calendar'); return
    log = []; patch(text, D, log); bad = check(D['PACING'])
    if '--dry' in sys.argv or bad: print('\n'.join(log)); print('\n'.join(bad)); sys.exit(bool(bad))
    save(text, m, D); print(len(log), 'weeks changed')


if __name__ == '__main__':
    main()
