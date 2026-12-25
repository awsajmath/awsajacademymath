#!/usr/bin/env python3
"""The 8 lessons the Common Core audit found missing (Tim, 25 Dec 2026: "add all the 8 missing lessons and add them to
the calendar"), on the calendar, the Units tab and the Common Core map.

    python3 lessons/_kit/pacing_facts20.py          # index.html, handoff/scripts/pacing.json, schedule.json
    python3 lessons/_kit/pacing_facts20.py --dry    # prints the change list, writes nothing
    then the rebuild list of pacing_25dec.py (project memory, pacing-fixes-25dec.md)

Grade 1 (weeks 21 to 24): find the missing number within 20 before missing number problems; the 3 kinds of word problem
one at a time before the mixed word problem lesson. Grade 2 (weeks 4 to 9): number bonds to 20, near doubles, add within
20 and subtract within 20 before adding across a 10 (2.OA.B.2). The 2 bonds and doubles lessons are finished lessons no
calendar used; they are borrowed from Kindergarten, so their rows say g: K. No lesson is dropped: 6 review copies and
some support days make room, and Grade 2 Standard's unit assessment moves from week 9 to week 10, before the domain
assessment. Weeks not named do not change. Safe to run again."""
import base64, copy, gzip, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lock_pacing as L                                  # noqa: E402
from pacing_25dec import EXAM, MAP, POST, PRE, STRAND, tag   # noqa: E402
from patch_site_area_div import step                     # noqa: E402

MISS, JOIN, PUT, MORE = 'Find the missing number within 20', 'Word problems: join and take away', 'Word problems: put together and take apart', 'Word problems: how many more, how many fewer'
B20, NEAR, ADD, SUB = 'Find and make number bonds to 20', 'Near doubles', 'Add within 20: pick a fast way', 'Subtract within 20: think of the add fact'
MIXED, SUB2 = 'Solve one-step word problems within 20 using bar models', 'Subtract two 2-digit numbers (across a 10)'
UNIT1, UNIT2 = 'G1.OA.1', 'G2.NBT.2'
kid = lambda n, s: {'s': s, 'b': 5, 'n': n, 'c': ['2.OA.B.2', '1.OA.C.6'], 'p': 1, 'g': 'K'}
NEW = {'G1': {MISS: step(MISS, 2, '1.OA.D.8', 1), JOIN: step(JOIN, 2, '1.OA.A.1', 1), PUT: step(PUT, 2, '1.OA.A.1', 1), MORE: step(MORE, 2, '1.OA.A.1', 1)},
       'G2': {B20: kid(B20, 3), NEAR: kid(NEAR, 5), ADD: step(ADD, 2, '2.OA.B.2', 1), SUB: step(SUB, 2, '2.OA.B.2', 1)}}
WEEKS = {
    ('G1', 'standard'): {
        'W21': ['Add by counting on within 10', 'Subtraction - counting back', '(R) Add by making 10', 'Add three 1-digit numbers', 'Subtract across 10'],
        'W22': [MISS, 'Compare number sentences', 'Missing number problems', JOIN, PUT],
        'W23': [MORE, MIXED, (POST, UNIT1), '(R) Add and subtract 1s']},
    ('G1', 'priority'): {
        'W21': ['Add by counting on within 10', 'Subtraction - counting back', '(R) Add by making 10', 'Add three 1-digit numbers'],
        'W22': ['Subtract across 10', MISS, 'Compare number sentences', 'Missing number problems'],
        'W23': [JOIN, PUT, MORE, MIXED],
        'W24': [(POST, UNIT1)]},
    ('G1', 'essential'): {
        'W21': ['Fact families - addition and subtraction bonds within 20', 'Add and subtract 1s', 'Add by counting on within 10'],
        'W22': ['(R) Add by making 10', 'Subtract across 10', MISS, 'Compare number sentences'],
        'W23': ['Missing number problems', JOIN, PUT, MORE],
        'W24': [MIXED]},
    ('G2', 'standard'): {
        'W04': [(STRAND, UNIT2), (PRE, UNIT2), B20, NEAR],
        'W05': [ADD, SUB, 'Add and subtract 1s', 'Add and subtract 10s'],
        'W06': ['Add and subtract 100s', 'Spot the pattern', 'Add 1s across a 10', 'Add 10s across a 100', 'Subtract 1s across a 10', 'Subtract 10s across a 100'],
        'W07': ['Make connections', 'Add two numbers (no exchange)', 'Subtract two numbers (no exchange)', 'Add two numbers (across a 10)', 'Add two numbers (across a 100)'],
        'W08': [SUB2, 'Subtract two numbers (across a 10)', 'Subtract two numbers (across a 100)', 'Add 2-digit and 3-digit numbers', 'Subtract a 2-digit number from a 3-digit number'],
        'W09': ['Complements to 100', 'Estimate answers', 'Inverse operations', 'Make decisions', 'Add up to four two-digit numbers'],
        'W10': [(POST, UNIT2), EXAM, (STRAND, 'G2.NBT.1'), 'Number line to 100', 'Number line to 1,000']},
    ('G2', 'priority'): {
        'W05': [(STRAND, UNIT2), (PRE, UNIT2), B20, NEAR],
        'W06': [ADD, SUB, 'Add and subtract 1s', 'Add and subtract 10s', 'Add and subtract 100s'],
        'W07': ['Spot the pattern', 'Add 1s across a 10', 'Subtract 1s across a 10', 'Make connections', 'Add two numbers (no exchange)'],
        'W08': ['Subtract two numbers (no exchange)', 'Add two numbers (across a 10)', SUB2, 'Subtract two numbers (across a 10)', 'Add 2-digit and 3-digit numbers'],
        'W09': ['Subtract a 2-digit number from a 3-digit number', 'Estimate answers', 'Inverse operations', 'Add up to four two-digit numbers', EXAM]},
    ('G2', 'essential'): {
        'W05': [(STRAND, UNIT2), (PRE, UNIT2), 'Apply number bonds within 10', B20],
        'W06': [NEAR, ADD, SUB, 'Add and subtract 1s'],
        'W07': ['Add and subtract 10s', 'Add and subtract 100s', 'Add 1s across a 10', 'Subtract 1s across a 10'],
        'W08': ['Add two numbers (no exchange)', 'Subtract two numbers (no exchange)', 'Add two numbers (across a 10)', SUB2, 'Subtract two numbers (across a 10)']},
}
# Units tab: grade, domain, unit, [title, after]; Common Core map: code, title, after
UNITS = [('G1', 'OA', 'Addition and Subtraction', [(MISS, 'Subtract across 10'), (JOIN, 'Missing number problems'), (PUT, JOIN), (MORE, PUT)]),
         ('G2', 'NBT', 'Addition and Subtraction', [(B20, 'Apply number bonds within 10'), (NEAR, B20), (ADD, NEAR), (SUB, ADD)])]
MAPS = [('G1', '1.OA.D.8', MISS, None), ('G1', '1.OA.A.1', JOIN, 'Find change (riyals and dirhams)'), ('G1', '1.OA.A.1', PUT, JOIN), ('G1', '1.OA.A.1', MORE, PUT),
        ('G2', '2.OA.B.2', B20, 'Apply number bonds within 10'), ('G2', '2.OA.B.2', NEAR, B20), ('G2', '2.OA.B.2', ADD, NEAR), ('G2', '2.OA.B.2', SUB, ADD)]


def calendar(P, log):
    for (g, tr), plan in WEEKS.items():
        W = {w['wk']: w for w in P['grades'][g]['weeks']}
        if all([tag(s) for s in W[wk]['t'][tr].get('st', [])] == v for wk, v in plan.items()): continue
        pool = {}
        for wk in plan:
            for s in W[wk]['t'][tr].get('st', []): pool.setdefault(tag(s), []).append((wk, s))
        for wk, v in plan.items():
            st = []
            for x in v:
                if pool.get(x):
                    own = next((i for i, (w0, _) in enumerate(pool[x]) if w0 == wk), 0); st.append(pool[x].pop(own)[1])
                else: st.append(copy.deepcopy(NEW[g][x])); log.append(f'{g} {tr} {wk}: + "{x}"')
            t = W[wk]['t'][tr]; t['st'] = st; n = max(0, L.days(P, wk) - len(st)); t['sup'] = n
            log.append(f'{g} {tr} {wk}: ' + ' | '.join(s['n'] for s in st) + f' (+{n} support)')
        for x, left in pool.items():
            for wk, s in left:
                assert s.get('rv'), ('a lesson would be dropped', g, tr, wk, x)
                log.append(f'{g} {tr} {wk}: review copy "{s["n"]}" makes room')


def units(C, log):
    for g, d, u, adds in UNITS:
        S = next(x for dm in C['grades'][g]['domains'] if dm['code'] == d for x in dm['coreUnits'] if x['name'] == u)['steps']
        for t, after in adds:
            if any(s['title'] == t for s in S): continue
            i = next(k for k, s in enumerate(S) if s['title'] == after); c = NEW[g][t]
            own = {'flag': 'native'} if c.get('g') else {'note': 'Awsaj-authored lesson · custom CCSS lesson, built in the lesson kit.', 'flag': 'committee'}
            S.insert(i + 1, {'num': max(int(s['num']) for s in S) + 1, 'title': t, 'ccss': list(c['c']), **own}); log.append(f'Units: {g} {u} + {t}')


def ccss(M, log):
    for g, code, t, after in MAPS:
        ls = next(r for dm in M['grades'][g]['domains'] for r in dm['rows'] if r['c'] == code)['ls']
        if any(l['t'] == t for l in ls): continue
        i = next((k + 1 for k, l in enumerate(ls) if l['t'] == after), 0) if after else next(k for k, l in enumerate(ls) if l['g'] == g)
        lg = NEW[g][t].get('g')
        ls.insert(i, {'g': lg or g, 't': t, 'f': 'native' if lg else 'committee'}); log.append(f'CCSS map: {code} + {t}')


def main():
    dry = '--dry' in sys.argv
    text = open(L.SITE, encoding='utf-8').read(); m, D = L.load_site(text)
    log = []; P = D['PACING']
    calendar(P, log); units(D['CURRICULUM'], log); ccss(D['CCSSMAP'], log)
    print(len(log), 'changes'); print('\n'.join('  ' + x for x in log))
    if dry or not log: return
    Pj = json.load(open(L.PJ, encoding='utf-8'))
    for g in ('G1', 'G2'): Pj['grades'][g] = json.loads(json.dumps(P['grades'][g]))
    blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
    open(L.SITE, 'w', encoding='utf-8').write(text[:m.start(2)] + blob + text[m.end(2):])
    json.dump(Pj, open(L.PJ, 'w', encoding='utf-8'), ensure_ascii=False)
    import spaced
    json.dump(spaced.build_schedule(L.PJ), open(spaced.SCHEDULE, 'w', encoding='utf-8'), indent=0, ensure_ascii=False)


if __name__ == '__main__':
    main()
