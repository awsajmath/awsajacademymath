import json,sys
from collections import OrderedDict
G=sys.argv[1]
P=json.load(open('/tmp/js/data.json'))['PACING']; g=P['grades'][G]
M=OrderedDict()
for t,L in zip(('standard','priority','essential'),'SPE'):
    for w in g['weeks']:
        for i in w['t'].get(t,{}).get('st',[]):
            f=i.get('f')
            if f in('test','exam','map') or 'Mixed review' in i['n']: continue
            M.setdefault((i['n'],i.get('s') if G=='PK' else ''),{}).setdefault(L,[]).append(w['wk'][1:])
for (n,s),v in M.items(): print(n,s or '','|',' '.join(L+','.join(v[L]) for L in v))
