# January plans that keep the live order of domains, units and tests (Tim, 27 Dec 23:30). python3 keep.py
import json,math,difflib
from collections import OrderedDict
from jan import *
CFG={'K':dict(end='W35'),'G1':dict(end='W35'),'G2':dict(end='W35'),'G3':dict(end='W35',fix={'OA':'W15','NBT':'W16','NF':'W19'}),'G5':dict(end='W29',hold=1,last='W36'),'G4':None,'PK':None}
MAP={'G4':'W32','PK':''}
HEAVY=['word problem','problem','across','convert','missing','fraction','area','perimeter','divide','multipl','time','compare','interpret','draw','subtract','add','order','measure','']
isrev=lambda i:'review' in i['n'].lower()
def norm(i): return dict(t={'test':'T','exam':'X','map':'M'}.get(i.get('f'),'L'),n=i['n'].replace(' · ',': ').replace('Strand placement assessment','Strand assessment').replace('Unit pre-assessment','Unit pre-assessment'),d=i.get('d',''),tag='')
def like(a,b): return a==b or a[:16]==b[:16] or difflib.SequenceMatcher(None,a,b).ratio()>.82
def run(G):
    lvs={L:live(G,t) for L,t in PAC.items()}; res={}; info={}; c=CFG[G]
    if c is None:
        for L in PAC:
            seen=set(); p=OrderedDict()
            for w,d in WD:
                r=[]
                for i in lvs[L][w]:
                    if i.get('f')=='map' or isrev(i): continue
                    x=norm(i); 
                    if x['t']=='L' and nz(i['n']) in seen: x['tag']='again'
                    seen.add(nz(i['n'])); r.append(x)
                if w>='W15': p[w]=[x for x in r if not (x['tag']=='again' and w>'W37')]
            res[L]=p
        ex=[(i['d'],w) for w in lvs['S'] for i in lvs['S'][w] if i.get('f')=='exam' and w>='W15']
        return dict(G=G,plan=res,now=ex,new=ex,MAP=MAP.get(G,'W30'),end='W37',same=True)
    dom=spec(G); order=[]; wks={}; exlive={}; seg={}; left={}; moved={}
    for L in PAC:
        seen=set(); cur=[]; S=OrderedDict(); tail=[]; early=set()
        for w in lvs[L]:
            for i in lvs[L][w]:
                if i.get('f')=='map' or isrev(i): continue
                k=nz(i['n'])
                if w<='W14':
                    if i.get('f') in(None,'committee'): seen.add(k)
                    if i.get('f')=='exam': exlive[i['d']]=w
                    continue
                x=norm(i); x['k']=k; x['w']=w
                if x['t']=='L':
                    if k in seen: x['tag']='again'
                    seen.add(k)
                cur.append(x)
                if x['t']=='X': S[i['d']]=cur; cur=[]; wks.setdefault(i['d'],set()).add(int(w[1:])); exlive[i['d']]=max(w,exlive.get(i['d'],w))
        tail=cur; o=list(S); order=order or o; assert o==order,(G,L,o,order)
        base={d:[id(x) for x in S[d]] for d in S}; T=[]
        allk={x['k'] for d in S for x in S[d]}|seen
        def put(d,item,name):
            sp=next(z for z in dom if z['id']==d)['items']; at=next((j for j,z in enumerate(sp) if z['t']=='L' and like(nz(z['n']),nz(name))),None); lst=S[d]
            pos=None
            if at is not None:
                for z in reversed(sp[:at]):
                    if z['t']!='L': continue
                    h=[j for j,x in enumerate(lst) if x['t']=='L' and like(x['k'],nz(z['n'])) and x['tag']!='again']
                    if h: pos=h[-1]+1; break
                if pos is None:
                    for z in sp[at+1:]:
                        h=[j for j,x in enumerate(lst) if z['t']=='L' and x['t']=='L' and like(x['k'],nz(z['n'])) and x['tag']!='again']
                        if h: pos=h[0]; break
            if pos is None: pos=next(j for j,x in enumerate(lst) if x['t']=='X')
            if item['tag']=='added':
                last=[j for j in range(pos) if lst[j]['t']=='T']
                if last and 'post' in lst[last[-1]]['n']: pos=last[-1]
            if d in c.get('fix',{}): item['w']=lst[pos-1]['w'] if pos else c['fix'][d]
            lst.insert(pos,item)
        dof=lambda k:next((z['id'] for z in dom for i in z['items'] if i['t']=='L' and nz(i['n'])==k),None) or next((z['id'] for z in dom for i in z['items'] if i['t']=='L' and like(nz(i['n']),k)),None)
        # lessons after the last test
        for x in tail:
            if x['t']=='T': S[order[-1]].append(x); base[order[-1]].append(id(x)); continue
            if x['t']!='L' or x['tag']=='again': continue
            d=dof(x['k'])
            w0=x['w']
            if d in S: x['tag']='moved'; put(d,x,x['n']); moved.setdefault(L,[]).append((x['n'],w0,d))
            else: T.append(x)
        # Priority: a lesson in a later domain than its own
        if L=='P':
            for d in list(S):
                for x in list(S[d]):
                    if x['t']=='L' and not x['tag']:
                        e=dof(x['k'])
                        if e in S and order.index(e)<order.index(d): S[d].remove(x); base[d].remove(id(x)); x['tag']='moved'; w0=x['w']; put(e,x,x['n']); moved.setdefault(L,[]).append((x['n'],w0,e))
        # lessons the site has that are not on this pacing
        for z in dom:
            for i in z['items']:
                if i['t']!='L' or L not in i['lv'] or 'new' not in i['tag'] and 'add' not in i['tag'] and any(like(nz(i['n']),k) for k in allk): continue
                k=nz(i['n'])
                if any(like(k,q) if len(k)>18 else k==q for q in allk): continue
                x=dict(t='L',n=i['n'],d=z['id'],k=k,tag='added',w='')
                if z['id'] in S: put(z['id'],x,i['n'])
                else: T.append(x)
        # the live order is kept
        for d in S:
            pos={id(x):j for j,x in enumerate(S[d])}; p=[pos[q] for q in base[d]]; assert p==sorted(p),(G,L,d)
        seg[L]=S; left[L]=T
    # two days
    fix=c.get('fix',{}); W=[(w,d-(w==MAP.get(G,'W30'))) for w,d in WD if 'W15'<=w<=c['end']]
    startfree=max([w for w in fix.values()] or ['W14']); nw=sum(1 for w,_ in W if w>startfree)
    for L,goal in dict(S=2.7,P=2.5,E=2.3).items():
        al=[x for d in order if d not in fix for x in seg[L][d] if x['t']=='L']; room=int(goal*nw)-len(al)
        for h in HEAVY:
            for x in al:
                if room>0 and not x.get('two') and h in x['n'].lower() and x['tag']!='again': x['two']=1; room-=1
    exp=lambda q:[x for x in q for _ in range(2 if x.get('two') else 1)]
    days=[w for w,n in W for _ in range(n)]
    free=[d for d in order if d not in fix]; st=max([i for i,w in enumerate(days) if fix and w<=startfree] or [-1])+1
    need={d:max(len(exp(seg[L][d])) for L in PAC) for d in free}; tot=sum(need.values()); s=0; ends={}
    for d in fix: ends[d]=max(i for i,w in enumerate(days) if w<=fix[d])+1
    for d in free:
        s+=need[d]; e=st+round((len(days)-st)*s/tot); m=max(i for i,w in enumerate(days) if w<=exlive[d])+1 if exlive[d]<=c['end'] else e
        ends[d]=m if c.get('hold') else max(e,m if fix else e)
    plan={L:OrderedDict((w,[]) for w,_ in WD if w>='W15') for L in PAC}; over=[]
    for L in PAC:
        a=0
        for d in order:
            e=ends[d]
            if d in fix:
                for x in seg[L][d]:
                    plan[L][x['w'] or fix[d]].append(x)
                a=max(a,e); continue
            q=exp(seg[L][d]); ws=OrderedDict()
            for i in range(a,e): ws[days[i]]=ws.get(days[i],0)+1
            base={w:(n-1 if (e>=len(days) or days[e]!=w) and n>1 else n) for w,n in ws.items()}
            if len(q)>e-a: over.append((L,d,len(q),e-a))
            miss=len(q)-sum(base.values())
            if miss>0:
                cand=[w for w in ws if base[w]<ws[w]]; m=min(miss,len(cand))
                for z in range(m): base[cand[int((z+.5)*len(cand)/m)]]+=1
            Tt=sum(base.values()) or 1; done=acc=0; its=list(base.items())
            for i,(w,n) in enumerate(its):
                acc+=n; up=len(q) if i==len(its)-1 else min(math.ceil(len(q)*acc/Tt-1e-9),len(q)-min(3,its[-1][1],math.ceil(len(q)/len(its))))
                if i==0 and len(its)>1 and all(x['t']!='L' for x in q[:up]): up=min(up+1,len(q)-1)
                plan[L][w]+=q[done:up]; done=max(done,up)
            a=e
        r=[w for w in plan[L] if c['end']<w<=c.get('last','W38')]; q=left[L]
        if c.get('last'):
            room=int(dict(S=2.7,P=2.5,E=2.3)[L]*len(r))-len(q)
            for x in q:
                if room>0: x['two']=1; room-=1
            q=exp(q)
        for i,x in enumerate(q): plan[L][r[int(i*len(r)/len(q))]].append(x)
    new=[(d,days[ends[d]-1]) for d in order]
    print('==',G,'live',[(d,exlive[d]) for d in order],'new',new,'over',over)
    for L in PAC:
        n=lambda f:len({x['k'] for w in plan[L] for x in plan[L][w] if x['t']=='L' and f(x,w)})
        print('  ',L,'lessons',n(lambda x,w:1),'added',n(lambda x,w:x['tag']=='added'),'again',n(lambda x,w:x['tag']=='again'),'two',n(lambda x,w:x.get('two')),'after end',[x['n'][:34]+('+' if x['tag'] else '') for x in left[L]],'none',[w for w,d in WD if 'W15'<=w<=c['end'] and d>1 and not any(x['t']=='L' for x in plan[L][w])])
    print('   moved',{L:[(n[:36],w,d) for n,w,d in v] for L,v in moved.items()})
    return dict(G=G,plan=plan,wks={d:sorted(v) for d,v in wks.items()},now=[(d,exlive[d]) for d in order],new=new,MAP=MAP.get(G,'W30'),end=c['end'],same=False)
if __name__=='__main__':
    for G in CFG: json.dump(run(G),open(f'{G}.keep.json','w'))
