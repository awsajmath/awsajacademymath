"""Code -> intervention strand, by counting the lessons tagged with each code on each strand path
(home/sequence-intervention.json) using the tags in home/std_index.json. Writes lessons/_kit/tracker/code_strand.json."""
import json, collections, os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
si = json.load(open(f'{R}/home/std_index.json'))
seq = json.load(open(f'{R}/home/sequence-intervention.json'))
cnt = collections.defaultdict(collections.Counter)   # code -> strand -> n
pk = collections.defaultdict(collections.Counter)    # strand -> PK codes
for sk, s in seq['strands'].items():
    for it in s['items']:
        if it.get('k') != 'l': continue
        slug = seq['L'][it['l']][0].strip('/').split('/')[-1]
        t = si['t'].get(slug)
        if not t: continue
        for code in t[0] + t[1] + t[2]:
            cnt[code][sk] += 1
        if it.get('g') == 'PK':
            for code in t[0]: pk[sk][code] += 1
out = {'code': {c: v.most_common(1)[0][0] for c, v in cnt.items()},
       'split': {c: dict(v) for c, v in cnt.items() if len(v) > 1},
       'pk': {s: dict(v) for s, v in pk.items()},
       'names': {k: s['name'] for k, s in seq['strands'].items()},
       'order': list(seq['strands'])}
json.dump(out, open(f'{R}/lessons/_kit/tracker/code_strand.json', 'w'), indent=1)
miss = [c for c in list(si['cc']) + list(si['ee']) if c not in out['code']]
print('mapped', len(out['code']), 'split', len(out['split']), 'unmapped', len(miss), miss)
