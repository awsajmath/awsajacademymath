# python3 picksheet.py ar.jsonl > sheetlist.txt : per grade, per Steps kind, one sample problem (no hits if possible, 3-8 steps)
import json, sys, collections
best = {}
for l in open(sys.argv[1]):
    r = json.loads(l)
    if r.get('vw') != 1366 or not r.get('opened') or not r.get('vis'): continue
    g = r['slug'].split('-')[0]; k = (g, r['vis'])
    score = (len(r.get('hits', [])) > 0, abs((r.get('M') or 0) - 5), r['slug'], r['q'])
    if k not in best or score < best[k][0]: best[k] = (score, r)
order = ['pk', 'k', 'g1', 'g2', 'g3', 'g4', 'g5']
for g in order:
    for (gg, v), (_, r) in sorted(best.items()):
        if gg == g: print(g, v, r['slug'], r['q'])
