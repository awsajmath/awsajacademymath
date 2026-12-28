# Whole-year plans, weeks 1 to 38, in the order of the site (Tim, 27 Dec 23:38). python3 year.py
import json,math,difflib
from collections import OrderedDict
from jan import *
CFG={'K':dict(end='W35'),'G1':dict(end='W35'),'G2':dict(end='W35'),'G3':dict(end='W35'),'G4':dict(end='W37',hold=1),'G5':dict(end='W33')}
MAP='W30'; GOAL=dict(S=4.3,P=4.0,E=3.7); AFTER=.65
HEAVY=['word problem','problem','across','convert','missing','fraction','area','perimeter','divide','multipl','time','compare','interpret','draw','subtract','add','order','measure','']
REN={('K',6,8):'1 more, 1 less (within 50)',('K',12,5):'1 more, 1 less (within 100)',('K',6,5):'Break apart into tens and ones (within 50)',('K',12,3):'Break apart into tens and ones (within 100)'}
isrev=lambda i:'review' in i['n'].lower()
def like(a,b): return a==b or (len(a)>17 and a[:16]==b[:16] and 'within' not in a) or difflib.SequenceMatcher(None,a,b).ratio()>.86
def norm(G,i): return dict(t={'test':'T','exam':'X'}.get(i.get('f'),'L'),n=REN.get((G,i.get('b'),i.get('s')),i['n']).replace(' · ',': ').replace('Strand placement assessment','Strand assessment'),d=i.get('d',''),tag='')
def rows(G,L):
    out=[]
    for w,v in live(G,PAC[L]).items():
        for i in v:
            if i.get('f')=='map' or isrev(i): continue
            x=norm(G,i); x['k']=nz(x['n']); x['w']=w; out.append(x)
    return out
def run(G):
    c=CFG[G]; dom=spec(G); order=[]; wks={}; seg={}; left={}; log={}
    ids={z['id']:[nz(i['n']) for i in z['items'] if i['t']=='L'] for z in dom}
    def dof(k,cur=None):
        ex=[d for d in ids if k in ids[d]] or [d for d in ids if any(like(k,q) for q in ids[d])]
        return cur if cur in ex else ex[0] if ex else None
    for L in PAC:
        S=OrderedDict(); cur=[]; seen=set(); drop=[]
        for x in rows(G,L):
            if x['t']=='L':
                if x['k'] in seen: x['tag']='again'
                seen.add(x['k'])
            cur.append(x)
            if x['t']=='X': S[x['d']]=cur; cur=[]; wks.setdefault(x['d'],set()).add(int(x['w'][1:]))
        order=order or list(S); assert order==list(S); last=order[-1]; T=[]
        for d in S:
            for x in list(S[d]):
                if x['tag']=='again' and dof(x['k'],d)!=d: S[d].remove(x); drop.append(x['n'])
        base={d:[id(x) for x in S[d]] for d in S}
        def put(d,item):
            sp=next(z for z in dom if z['id']==d)['items']; lst=S[d]; at=next((j for j,z in enumerate(sp) if z['t']=='L' and nz(z['n'])==item['k']),None)
            if at is None: at=next((j for j,z in enumerate(sp) if z['t']=='L' and like(nz(z['n']),item['k'])),None)
            find=lambda z:[j for j,x in enumerate(lst) if x['t']=='L' and x['tag']!='again' and like(x['k'],nz(z['n']))]
            pos=None
            if at is not None:
                for z in reversed(sp[:at]):
                    if z['t']=='L':
                        h=find(z)
                        if h: pos=h[-1]+1
                        break
                if pos is None:
                    for z in sp[at+1:]:
                        h=find(z) if z['t']=='L' else []
                        if h: pos=h[0]; break
                if pos is None:
                    for z in reversed(sp[:at]):
                        h=find(z) if z['t']=='L' else []
                        if h: pos=h[-1]+1; break
            if pos is None: pos=next(j for j,x in enumerate(lst) if x['t']=='X'); print('  no neighbour',G,L,item['n'])
            tests=[j for j in range(pos) if lst[j]['t']=='T']
            if tests and 'post' in lst[tests[-1]]['n']: pos=tests[-1]
            lst.insert(pos,item)
        moved=[]
        for x in cur:
            if x['t']=='T':
                j=next(j for j,y in enumerate(S[last]) if y['t']=='X'); S[last].insert(j+1,x); base[last].insert(base[last].index(id(S[last][j]))+1,id(x)); continue
            if x['tag']=='again': drop.append(x['n']); continue
            e=dof(x['k'])
            if e in S: x['tag']='moved'; moved.append((x['n'],x['w'],e)); put(e,x)
            else: T.append(x)
        for d in order:
            for x in list(S[d]):
                if x['t']!='L' or x['tag'] in('moved','again'): continue
                e=dof(x['k'],d)
                if e in S and order.index(e)<order.index(d): S[d].remove(x); base[d].remove(id(x)); x['tag']='moved'; moved.append((x['n'],x['w'],e)); put(e,x)
        have={x['k'] for d in S for x in S[d]}|{x['k'] for x in T}; was=set(have); added=[]
        for z in dom:
            for i in z['items']:
                k=nz(i['n'])
                if i['t']!='L' or L not in i['lv'] or k in have: continue
                if 'new' not in i['tag'] and 'add' not in i['tag'] and any(like(k,q) for q in was): continue
                m=[q for q in was if like(k,q)]
                if m and len(k)>18 and 'half' not in k and 'quarter' not in k: print('  near',G,L,i['n'],m)
                x=dict(t='L',n=i['n'],d=z['id'],k=k,tag='added',w=''); have.add(k); added.append(i['n'])
                if z['id'] in S: put(z['id'],x)
                else: T.append(x)
        for d in S:
            pos={id(x):j for j,x in enumerate(S[d])}; p=[pos[q] for q in base[d]]; assert p==sorted(p)
        seg[L]=S; left[L]=T; log[L]=dict(drop=drop,moved=moved,added=added)
    W=[(w,d-(w==MAP)) for w,d in WD if w<=c['end']]; days=[w for w,n in W for _ in range(n)]
    need={d:max(sum(1.25 if x['t']=='L' and L=='S' else 1 for x in seg[L][d]) for L in PAC) for d in order}
    cum=[0]
    for w in days: cum.append(cum[-1]+(AFTER if w>MAP else 1))
    tot=sum(need.values()); ends={}; s=0; a=0
    for n,d in enumerate(order):
        s+=need[d]; e=len(days) if n==len(order)-1 else min(range(len(cum)),key=lambda j:abs(cum[j]-cum[-1]*s/tot))
        e=max(e,a+max(sum(1 for x in seg[L][d] if x['tag']!='again') for L in PAC)); ends[d]=e; a=e
    if not c.get('hold'):
        fw={w:next(j for j,z in enumerate(days) if z==w) for w in set(days)}
        for n,d in enumerate(order[:-1]):
            w=days[ends[d]-1]
            if days.count(w)==1 or (n+1<len(order) and w==days[ends[order[n+1]]-1]): ends[d]=fw[w]
    if c.get('hold'): ends={d:max(i for i,w in enumerate(days) if int(w[1:])<=max(wks[d]))+1 for d in order}
    assert a<=len(days),(G,a,len(days))
    plan={L:OrderedDict((w,[]) for w,_ in WD) for L in PAC}
    for L in PAC:
        a=0; two={nz(i['n']) for z in dom for i in z['items'] if i['t']=='L' and L in i['two']}
        for d in order:
            e=ends[d]; q=seg[L][d]; n=e-a
            for x in reversed(list(q)):
                if len(q)>n and x['tag']=='again': q.remove(x); log[L]['drop'].append(x['n'])
            room=min(n,round(GOAL[L]*n/5+.4))-len(q); al=[x for x in q if x['t']=='L' and x['tag']!='again']
            for h in ['2']+HEAVY:
                for x in al:
                    if room>0 and not x.get('two') and (x['k'] in two if h=='2' else h in x['n'].lower()): x['two']=1; room-=1
            q=[x for x in q for _ in range(2 if x.get('two') else 1)]; m=len(q)
            
            for j,x in enumerate(q):
                t=cum[a]+(cum[e]-cum[a])*(j+1)/m; plan[L][days[next(z for z in range(a,e) if cum[z+1]>=t-1e-9)]].append(x)
            a=e
        T=left[L]
        if T:
            g6=[x for x in T if dof(x['k'])=='G6']; rest=[x for x in T if x not in g6]
            for q,r in ((g6,[w for w,_ in WD if c['end']<w<='W35']),(rest,['W36','W37','W38'])):
                q=[x for x in q for _ in range(2 if q is g6 else 1)]
                for i,x in enumerate(q): plan[L][r[int(i*len(r)/len(q))]].append(x)
    ws=[w for w,n in WD if w<='W35']; size=dict(WD)
    les=lambda v:[x for x in v if x['t']=='L']
    for L in PAC:
        P=plan[L]
        for rnd in range(3):
            for j,w in enumerate(ws):
                if size[w]<2 or les(P[w]): continue
                nx=ws[j+1] if j+1<len(ws) else None; pv=ws[j-1] if j else None
                if pv and size[pv]<2 and not P[pv]: pv=ws[j-2]
                if nx and size[nx]>1 and P[nx] and P[nx][0]['t']=='L' and len(les(P[nx]))>1: P[w].append(P[nx].pop(0))
                elif pv and P[pv] and P[pv][-1]['t']=='L' and len(les(P[pv]))>1: P[w].insert(0,P[pv].pop())
                elif nx and P[nx] and len(les(P[nx]))>1:
                    h=next(i for i,x in enumerate(P[nx]) if x['t']=='L')
                    if not any(x['t']=='X' for x in P[nx][:h]): P[w]+=P[nx][:h+1]; P[nx]=P[nx][h+1:]
    new=[(d,days[ends[d]-1]) for d in order]
    print('==',G,'live',{d:sorted(v) for d,v in wks.items()},'new',new)
    for L in PAC:
        al=[x for w in plan[L] for x in plan[L][w] if x['t']=='L']; g=log[L]
        print('  ',L,'lessons',len({id(x) for x in al if x['tag']!='again'}),'days',len(al),'again',sum(x['tag']=='again' for x in al),'| no lesson:',[w for w,n in WD if w<='W35' and n>1 and not any(x['t']=='L' for x in plan[L][w])],'| 1 only:',[w[1:] for w,n in WD if w<=c['end'] and n>3 and len({x['n'] for x in plan[L][w] if x['t']=='L'})==1])
        print('      added',len(g['added']),[n[:30] for n in g['added']][:40] if L!='P' else '','\n      moved',[(n[:32],w,d) for n,w,d in g['moved']],'\n      drop',[n[:24] for n in g['drop']],'left',[x['n'][:26] for x in left[L]])
    return dict(G=G,plan=plan,wks={d:sorted(v) for d,v in wks.items()},new=new,MAP=MAP,end=c['end'],log=log)
def pk():
    plan={}; sz=dict(WD)
    for L in PAC:
        P=OrderedDict((w,[]) for w,_ in WD)
        for x in rows('PK',L): P[x['w']].append(x)
        for x in reversed(P['W24'][1:]): P['W25'].insert(0,x)
        P['W24']=P['W24'][:1]
        while len(P['W27'])>3: P['W28'].insert(0,P['W27'].pop())
        if not P['W26']: P['W26'].append(P['W27'].pop(0) if len(P['W25'])<2 or len(P['W27'])>1 else P['W25'].pop())
        for w in P:
            if P[w] and len(P[w])<=2 and sz[w]>3 and L!='S':
                P[w]=[x for x in P[w] for _ in range(2)]
        plan[L]=P; print('PK',L,' '.join(f"{w[1:]}:{len({id(x) for x in v})}" for w,v in P.items()))
    return dict(G='PK',plan=plan,wks={},new=[],MAP='',end='W37',log={})
if __name__=='__main__':
    import sys
    json.dump(pk(),open('PK.year.json','w'))
    for G in sys.argv[1:] or CFG: json.dump(run(G),open(f'{G}.year.json','w'))
