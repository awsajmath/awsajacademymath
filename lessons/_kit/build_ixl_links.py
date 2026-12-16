"""IXL links for every lesson (Tim 16 Dec, thread "Make standards and IXL links work in More resources", Q5: every IXL skill
linked, with prerequisites). Writes home/ixl_links.json, read by the More resources panel (index.html MaMoreRes and
lessons/intervention/pathway.js, through home/stdpop.js AwsajStd.ixl) and copies the first 3 into the player's
lessons/player/res/<slug>.json ("ixl").
Inputs in lessons/_kit/ixl/: ixl_catalog.json (the live IXL list, 2,457 skills PK-G5, fetched 16 Dec 2026),
ixl_map_<grade>.json (each skill of a grade placed on 1-2 lessons of that grade, by hand; "top": the best 4 per lesson),
ixl_borrow_final.json (lessons no same-grade skill fits: hand picks from other grades); home/support_chains.json.
Out: {"g": {grade: ixl grade slug}, "s": {grade: [[name, url slug], ...]}, "l": {lesson slug: {"c": [[grade, i], ...], "p": [...]}}}
  c: this skill (top skills first, then the rest), r: related (other lessons with the same CCSS code and a title word in
  common, nearest grade first), p: prerequisite (the first 2 skills of each support lesson, lower grades). Run after
  lessons/_kit/build_std_index.js.
usage: python3 lessons/_kit/build_ixl_links.py"""
import json, os, glob
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
K = os.path.join(R, 'lessons', '_kit', 'ixl')
GO = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
GS = {'PK': 'pre-k', 'K': 'kindergarten', 'G1': 'grade-1', 'G2': 'grade-2', 'G3': 'grade-3', 'G4': 'grade-4', 'G5': 'grade-5'}
cat = json.load(open(os.path.join(K, 'ixl_catalog.json')))['grades']
c = {}
for g in GO:
    m = json.load(open(os.path.join(K, 'ixl_map_%s.json' % g)))
    per = {}
    for i, v in m['skills'].items():
        for s in v['l']: per.setdefault(s, []).append((0 if v['fit'] == 'close' else 1, int(i)))
    for s, xs in per.items():
        top = [int(i) for i in m['top'].get(s, [])]
        rest = [i for f, i in sorted(xs) if i not in top]
        c[s] = [[g, i] for i in top + rest]
for s, xs in json.load(open(os.path.join(K, 'ixl_borrow_final.json'))).items():
    if xs and s not in c: c[s] = [[g, int(i)] for g, i in xs]
sup = json.load(open(os.path.join(R, 'home', 'support_chains.json')))
STD = json.load(open(os.path.join(R, 'home', 'std_index.json')))
LG = {x[0]: x[1] for x in STD['l']}; LT = {x[0]: x[2] for x in STD['l']}
import re
STOP = set('a an the and of to in on with by for from up numbers number using use within solve problems problem'.split())
tok = lambda t: {w.rstrip('s') for w in re.findall(r'[a-z0-9]+', t.lower()) if w not in STOP and not w.isdigit()}
L = {}
slugs = sorted(os.path.basename(os.path.dirname(f)) for f in glob.glob(os.path.join(R, 'lessons', 'player', 'res', '*.json')))
slugs = sorted(os.path.splitext(os.path.basename(f))[0] for f in glob.glob(os.path.join(R, 'lessons', 'player', 'res', '*.json')))
for s in slugs:
    e = {}
    if c.get(s): e['c'] = c[s]
    p, seen = [], set(map(tuple, c.get(s, [])))
    for g, s2, t in sup.get(s, []):
        for x in c.get(s2, [])[:2]:
            if tuple(x) not in seen: seen.add(tuple(x)); p.append(x)
    if p: e['p'] = p[:6]
    # related (Tim 16 Dec: "appropriate, related, and prerequisites"): the best skills of the other lessons that share a CCSS
    # code and a title word with this one (home/std_index.json), nearest grade first; skills already shown are left out
    g0, T, r = LG.get(s), tok(LT.get(s, '')), []
    cands = {o for cc in STD['t'].get(s, [[]])[0] for i in STD['by'].get(cc, []) for o in [STD['l'][i][0]] if o != s and tok(LT[o]) & T}
    for o in sorted(cands, key=lambda o: (abs(GO.index(LG[o]) - GO.index(g0)) if g0 in GO and LG[o] in GO else 9, -len(tok(LT[o]) & T), o)):
        for x in c.get(o, [])[:2]:
            if tuple(x) not in seen: seen.add(tuple(x)); r.append(x)
    if r: e['r'] = r[:6]
    L[s] = e
out = {'g': GS, 's': {g: [[n, sl] for code, n, sl in cat[g]] for g in GO}, 'l': L}
json.dump(out, open(os.path.join(R, 'home', 'ixl_links.json'), 'w'), separators=(',', ':'), ensure_ascii=False)
# the player's Resources button: the first 3 of this skill
url = lambda g, i: 'https://www.ixl.com/math/%s/%s' % (GS[g], cat[g][i][2])
n = 0
for s in slugs:
    f = os.path.join(R, 'lessons', 'player', 'res', s + '.json'); d = json.load(open(f))
    new = [{'n': cat[g][i][1], 'u': url(g, i)} for g, i in L[s].get('c', [])[:3]]
    if new and new != d.get('ixl'): d['ixl'] = new; json.dump(d, open(f, 'w'), ensure_ascii=False, separators=(',', ':')); n += 1
used = {(g, i) for e in L.values() for k in 'crp' for g, i in e.get(k, [])}
print('lessons', len(L), '| with this-skill IXL', sum(1 for e in L.values() if e.get('c')), '| with related', sum(1 for e in L.values() if e.get('r')), '| with prerequisite', sum(1 for e in L.values() if e.get('p')), '| with none', sum(1 for e in L.values() if not e),
      '| skills linked', len(used), 'of', sum(len(cat[g]) for g in GO), '| player files updated', n)
