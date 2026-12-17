"""One block per CCSS domain, Base Ten first, Operations last (Tim, 15 Dec 2026). K-5, all three pacings; PK untouched.

    python3 lessons/_kit/base_ten_first.py         # patches index.html (PACING), handoff/scripts/pacing.json, schedule.json
    python3 lessons/_kit/base_ten_first.py --dry   # prints the new block order per grade and pacing, writes nothing
    then:  node home/build_sequence.js

Tim's decisions (thread "Start every grade with Base Ten"):
  - each grade shows only its own CCSS domains; every lesson of a domain sits inside that domain's one block;
  - Number & Operations in Base Ten first, Operations & Algebraic Thinking last (K: Counting & Cardinality stays first);
  - Grade 3: Operations 2nd, right after Base Ten (the school's G3 tests put the times tables in OA, and area,
    measurement and the Base Ten test's 30 x 9 items need them); the G3 Base Ten exam is given after the OA block;
    G3 multiply-by-10 lessons (3.NBT.A.3) are the last Base Ten lessons;
  - lessons with no code of their own grade (enrichment) go after the last domain;
  - the review and enrichment weeks after the last domain exam (or MAP window) do not move.
How: per grade and pacing, the lessons, review copies and exams up to that last exam week are put in the new order and
poured back into the same day slots (each week keeps its number of steps). The MAP window keeps its week. Domain block
weeks (units a..z) are recomputed; the late second "Operations and Algebra" block folds into OA. Safe to run again.
"""
import base64, gzip, json, os, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lock_pacing as L                                   # noqa: E402

GN = {'K': 'K', 'G1': '1', 'G2': '2', 'G3': '3', 'G4': '4', 'G5': '5'}
EXN = {'Counting & Cardinality': 'CC', 'Operations & Algebraic Thinking': 'OA', 'Number & Operations in Base Ten': 'NBT',
       'Number & Operations: Fractions': 'NF', 'Measurement & Data': 'MD', 'Geometry': 'G'}
ORDER = {'K': ['CC', 'NBT', 'MD', 'G', 'OA'], 'G1': ['NBT', 'G', 'MD', 'OA'], 'G2': ['NBT', 'MD', 'G', 'OA'],
         'G3': ['NBT', 'OA', 'NF', 'MD', 'G'], 'G4': ['NBT', 'NF', 'G', 'MD', 'OA'], 'G5': ['NBT', 'NF', 'MD', 'G', 'OA']}


def dom(g, s):
    if s.get('f') == 'exam':
        return next((v for k, v in EXN.items() if k in (s.get('n') or '')), None)
    own = [c for c in (s.get('c') or []) if c.split('.')[0] == GN[g]]
    return own[0].split('.')[1] if own else None


def times10(s):
    return any(c.startswith('3.NBT.A.3') for c in s.get('c') or [])


def end_week(G, tr):
    return max(int(w['wk'][1:]) for w in G['weeks'] for s in (L.T(w, tr) or {}).get('st', []) if s.get('f') in ('exam', 'map'))


def reorder(P, g, tr):
    G = P['grades'][g]; end = end_week(G, tr)
    slots, items = [], []
    for wi, w in enumerate(G['weeks']):
        t = L.T(w, tr)
        if t is None or int(w['wk'][1:]) > end: continue
        for s in t.get('st', []):
            if s.get('f') == 'map': continue
            slots.append(wi); items.append(s)
    groups, ex, other = defaultdict(list), {}, []
    for s in items:
        d = dom(g, s)
        if s.get('f') == 'exam' and d: ex[d] = s
        elif d in ORDER[g] and s.get('e') is None: groups[d].append(s)
        else: other.append(s)
    if g == 'G3':
        groups['NBT'] = [s for s in groups['NBT'] if not times10(s)] + [s for s in groups['NBT'] if times10(s)]
    seq = []
    for d in ORDER[g]:
        seq += groups[d]
        if d in ex and not (g == 'G3' and d == 'NBT'): seq.append(ex[d])
        if g == 'G3' and d == 'OA' and 'NBT' in ex: seq.append(ex['NBT'])
    seq += other
    assert len(seq) == len(slots), (g, tr, len(seq), len(slots))
    new = defaultdict(list)
    for wi, s in zip(slots, seq): new[wi].append(s)
    for wi, w in enumerate(G['weeks']):
        t = L.T(w, tr)
        if t is None or int(w['wk'][1:]) > end: continue
        t['st'] = new[wi] + [s for s in t.get('st', []) if s.get('f') == 'map']
    return end


def units(P, g):
    """Domain block weeks from the Standard pacing; the second OA block folds into the first."""
    G = P['grades'][g]; first, last = {}, {}
    for w in G['weeks']:
        n = int(w['wk'][1:])
        for s in (L.T(w, 'standard') or {}).get('st', []):
            d = dom(g, s)
            if d is None or (s.get('rv') and s.get('f') != 'exam') or s.get('e') is not None: continue
            if g == 'G3' and d == 'NBT' and s.get('f') == 'exam': continue   # given after the OA block
            if n > end_week(G, 'standard'): continue
            first.setdefault(d, n); last[d] = n
    U = G['units']; seen = set()
    for k in list(U):
        u = U[k]
        if u.get('kind') != 'domain': continue
        if u['dom'] in seen:                      # the late "Operations and Algebra" block: fold into OA
            del U[k]; continue
        seen.add(u['dom'])
        if u['dom'] in first:
            u['a'], u['z'] = 'W%02d' % first[u['dom']], 'W%02d' % last[u['dom']]
            if u['n'] == 'Operations and Algebra': u['n'] = 'Operations & Algebraic Thinking'
    e = U.get('E')
    if e:
        e['a'] = 'W%02d' % (max(last.values()) + 1 if last else 30)


def exams(P, g):
    """The week's exam card (w['exam']: the domain test link the home page lists) follows its exam step (Standard)."""
    G = P['grades'][g]; cards = {}
    for w in G['weeks']:
        if w.get('exam'): c = w.pop('exam'); cards[c.get('dom')] = c
    for w in G['weeks']:
        for s in (L.T(w, 'standard') or {}).get('st', []):
            d = dom(g, s)
            if s.get('f') == 'exam' and d in cards:
                c = cards.pop(d); q = (P['weekDates'].get(w['wk']) or {}).get('q', 'Q1')
                c['sem'] = 'S1' if q in ('Q1', 'Q2') else 'S2'; w['exam'] = c
    for d, c in cards.items(): print('NOTE', g, 'exam card with no exam step:', d)


def patch(P):
    for g in ORDER:
        for tr in L.TRACKS: reorder(P, g, tr)
        units(P, g); exams(P, g)


def summary(P):
    for g in ORDER:
        U = sorted((u for u in P['grades'][g]['units'].values()), key=lambda u: u['a'])
        print(g, ' | '.join(f"{u['dom'] or 'E'} {u['a']}-{u['z']}" for u in U))


def main():
    dry = '--dry' in sys.argv
    text = open(L.SITE, encoding='utf-8').read()
    m, D = L.load_site(text)
    patch(D['PACING']); summary(D['PACING'])
    Pj = json.load(open(L.PJ, encoding='utf-8')); patch(Pj)
    if dry: print('dry run: nothing written'); return
    blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
    open(L.SITE, 'w', encoding='utf-8').write(text[:m.start(2)] + blob + text[m.end(2):])
    json.dump(Pj, open(L.PJ, 'w', encoding='utf-8'), ensure_ascii=False)
    import spaced
    json.dump(spaced.build_schedule(L.PJ), open(spaced.SCHEDULE, 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
    print('patched index.html, pacing.json, schedule.json')


if __name__ == '__main__':
    main()
