#!/usr/bin/env python3
"""Two pacing corrections from the full audit (Tim, 25 Dec 2026).

    python3 lessons/_kit/pacing_25dec.py          # patches index.html and handoff/scripts/pacing.json
    python3 lessons/_kit/pacing_25dec.py --dry    # prints the change list, writes nothing
    then:  python3 lessons/_kit/assess/sequence.py ; node home/build_sequence.js ; the quizzes and unit tests of the
           changed weeks ; quiz_names.py ; publish.py --write

1. Grade 1 Essential teaches tens and ones first (Tim's card, "Grade 1 now, then every grade"). The 4 lessons the 16 Dec
   trim (even_pacing.py) took off come back, copied from Standard, at the start of Base Ten. Weeks 1 to 6 hold the same
   lessons as before plus these 4, about 2 to 3 a week; week 6 was empty. The unit's tests move with its last lesson.
   Weeks 7 on do not change, so the Geometry lessons are still taught before the Geometry domain assessment.
2. A "review" of a lesson the pacing never taught is not a review. Its rv mark goes, so the page says "New lesson" and the
   weekly quiz asks about it. (Priority and Essential: the first copy was trimmed, the late one stayed.)
Safe to run again. even_pacing.py must not be run after it: it would trim the 4 lessons again.
"""
import base64, copy, gzip, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lock_pacing as L                                  # noqa: E402

BACK = ['Numbers to 20', 'Recognize tens and ones', 'Use a place value chart', 'Break apart numbers to 100']
STRAND, PRE, POST = 'strand', 'upre', 'upost'
# week: the steps in order; a test is (kind, unit)
G1_ESS = {
    'W01': [(STRAND, 'G1.NBT.1'), (PRE, 'G1.NBT.1'), 'Numbers to 20', 'Recognize tens and ones'],
    'W02': ['Use a place value chart', 'Break apart numbers to 100', 'Write numbers to 100 in words'],
    'W03': ['10s on the number line to 100', 'Compare numbers', 'Order objects and numbers'],
    'W04': ['Count in 2s, 5s and 10s', 'Count on to 120', (POST, 'G1.NBT.1'), (STRAND, 'G1.OA.1')],
    'W05': [(PRE, 'G1.OA.1'), 'Bonds to 100 (tens)', 'Add across a 10'],
    'W06': ['10 more, 10 less', 'Add and subtract 10s'],
}


def g1_essential(P, log):
    W = {w['wk']: w for w in P['grades']['G1']['weeks']}
    pool = {}
    for wk in G1_ESS:
        for s in W[wk]['t']['essential'].get('st', []):
            pool[(s.get('k'), s.get('u')) if s.get('f') == 'test' else s['n']] = s
    if all(n in pool for n in BACK): return
    for w in P['grades']['G1']['weeks']:
        for s in w['t']['standard'].get('st', []):
            if s.get('n') in BACK and s['n'] not in pool and not s.get('rv'): pool[s['n']] = copy.deepcopy(s)
    want = [x for v in G1_ESS.values() for x in v]
    assert set(want) == set(pool), (set(want) ^ set(pool))
    for wk, v in G1_ESS.items():
        t = W[wk]['t']['essential']
        t['st'] = [pool[x] for x in v]
        t['sup'] = max(0, L.days(P, wk) - len(v))
        log.append(f'G1 essential {wk}: ' + ' | '.join(s['n'] for s in t['st']) + f' (+{t["sup"]} support)')


def not_a_review(P, log):
    for g, G in P['grades'].items():
        for tr in L.TRACKS:
            seen = set()
            for w in G['weeks']:
                for s in (L.T(w, tr) or {}).get('st', []):
                    if L.is_fixed(s) or not s.get('n'): continue
                    if s.get('rv') and s['n'] not in seen:
                        del s['rv']; log.append(f'{g} {tr} {w["wk"]}: "{s["n"]}" is a new lesson, not a review')
                    seen.add(s['n'])


def main():
    dry = '--dry' in sys.argv
    text = open(L.SITE, encoding='utf-8').read(); m, D = L.load_site(text)
    log = []; P = D['PACING']
    g1_essential(P, log); not_a_review(P, log)
    print(len(log), 'changes'); print('\n'.join('  ' + x for x in log))
    if dry or not log: return
    Pj = json.load(open(L.PJ, encoding='utf-8'))
    for g in ('G1', 'G2', 'G3', 'G4', 'G5'): Pj['grades'][g] = json.loads(json.dumps(P['grades'][g]))      # the copy follows the site
    blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
    open(L.SITE, 'w', encoding='utf-8').write(text[:m.start(2)] + blob + text[m.end(2):])
    json.dump(Pj, open(L.PJ, 'w', encoding='utf-8'), ensure_ascii=False)


if __name__ == '__main__':
    main()
