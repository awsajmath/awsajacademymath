import json,re,collections,random,sys
TOK=re.compile(r'(\d+)\s*[⁄/]\s*(\d+)|(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)')
def toks(s):
    w=set()
    for m in TOK.finditer(s):
        if m.group(3): w.add(float(m.group(3).replace(',','')))
    return w
FR=re.compile(r'\d+\s*[⁄/]\s*\d+')
out=collections.defaultdict(list); tot=0; types=collections.Counter()
for l in open(sys.argv[1] if len(sys.argv)>1 else '/tmp/w/main.jsonl'):
    r=json.loads(l)
    for x in r.get('L',[]):
        if not x or 'mk' not in x or x['mk'] is None: continue
        P=x['prompt'] or ''; txt=P+' ; '+str(x['answer'] or '')+' ; '+' ; '.join(x['steps']); W=toks(txt)
        ps=x['parts'] if x['mk']=='parts' else [x['parts']]
        for i,p in enumerate(q for q in ps if q):
            v=p.get('vis') or p.get('kind'); N=None
            if v=='groups': N=[p['g'],p['each'],p['total'] if p.get('total') else p['r']]; op=p['op']
            elif v in('column','shift','eq') and p.get('a') is not None and p.get('r') is not None:
                N=[p['a'],p.get('b',p.get('k')),p['r']]; op=p.get('op')
            elif v=='hops': 
                h=p.get('hops') or []
                if not h: continue
                N=[p['start'],h[-1]['to']]; op='hops'
                if p['start']==0 and p.get('groups') or p.get('skip'): N=[h[0]['size'],h[-1]['to']]
            elif v=='count': N=[p.get('n')]; op='count'
            elif v=='chips' and p.get('list'): N=p['list']; op='chips'
            elif v=='arr': N=[p.get('r'),p.get('c')]; op='arr'
            elif v=='pv' and p.get('list'): N=p['list']; op='pv'
            else: continue
            types[v]+=1
            N=[n for n in N if isinstance(n,(int,float))]
            miss=[n for n in N if not any(abs(n-w)<1e-6 for w in W)]
            if miss:
                fr=bool(FR.search(txt)); dec=bool(re.search(r'\d\.\d',P))
                out[f"{v}{'-fr' if fr else '-dec' if dec else ''}"].append((r['slug'],x['q'],x['from'],P[:90],str(x['answer'])[:25],op,N,miss,' ; '.join(x['steps'])[:170]))
print(types)
if __name__=='__main__':
    random.seed(3)
    for k,v in sorted(out.items(),key=lambda t:-len(t[1])):
        print('=====',k,len(v),'in',len({a[0] for a in v}))
        for a in random.sample(v,min(9,len(v))): print('  ',a)
    json.dump(out,open('/tmp/w/cand2.json','w'))
