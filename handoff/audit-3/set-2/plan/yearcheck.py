import json
from year import *
sz=dict(WD); out={}
for G in ['PK','K','G1','G2','G3','G4','G5']:
    T=json.load(open(f'{G}.year.json')); bad=[]; exw={}
    for L in PAC:
        A=[(x['t'],x['k'] if x['t']!='X' else x['d']) for x in rows(G,L)]; P=T['plan'][L]
        F=[(w,x) for w in P for x in P[w]]; B=[]
        for w,x in F:
            if x['t']=='X': exw.setdefault(x['d'],set()).add(w)
            if x['tag'] in('added','moved'): continue
            q=(x['t'],x['k'] if x['t']!='X' else x['d'])
            if not B or B[-1]!=q: B.append(q)
        it=iter(A); 
        if not all(any(a==b for a in it) for b in B): bad.append(L+' order')
        if [b for b in B if b[0]!='L']!=[a for a in A if a[0]!='L']: bad.append(L+' tests')
        have={x['k'] for _,x in F}; lost=[a[1] for a in A if a[0]=='L' and a[1] not in have]
        if lost: bad.append((L,'lost',lost))
        full=[w for w in P if len(P[w])>sz[w]+2]; 
        if full: bad.append((L,'over',[(w,len(P[w])) for w in full]))
        if G!='PK':
            dom=spec(G); ids={z['id']:{nz(i['n']) for i in z['items'] if i['t']=='L'} for z in dom}; ex={x['d']:j for j,(w,x) in enumerate(F) if x['t']=='X'}; first={}
            late=[x['n'] for j,(w,x) in enumerate(F) if x['t']=='L' and x['tag']!='again' and (ds:=[d for d in ids if x['k'] in ids[d] and d in ex]) and j>max(ex[d] for d in ds)]
            if late: bad.append((L,'after its test',late))
        # the change-over after week 14
        live14={x['k']:x['n'] for x in rows(G,L) if x['t']=='L' and x['w']<='W14'}
        l=[x for x in rows(G,L) if x['w']<='W14']; new14={x['k']:x['n'] for w,x in F if w<='W14' and x['t']=='L'}; later={x['k'] for w,x in F if w>'W14' and x['t']=='L' and x['tag']!='again'}
        out[G,L]=dict(live=l[-1]['n'],new=[x['n'] for w,x in F if w<='W14'][-1],rep=[n for k,n in live14.items() if k not in new14 or k in later and k not in new14],miss=[n for k,n in new14.items() if k not in live14],tag={x['n']:x['tag'] for w,x in F if w<='W14'})
    print(G,'OK' if not bad else bad,{d:sorted(v) for d,v in exw.items()})
json.dump({f'{a}|{b}':v for (a,b),v in out.items()},open('jan-change.json','w'),indent=1)
for (G,L),v in out.items():
    print(f"\n{G} {L} | site ends W14 at: {v['live'][:50]} | plan: {v['new'][:50]}\n  REPEAT {len(v['rep'])}: {[n[:44] for n in v['rep']]}\n  MISS {len(v['miss'])}: {[n[:44]+('+' if v['tag'].get(n)=='added' else '*' if v['tag'].get(n)=='moved' else '') for n in v['miss']]}")
