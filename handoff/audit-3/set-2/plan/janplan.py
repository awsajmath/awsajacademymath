import sys,json,math,datetime,html
from collections import OrderedDict
from jan import *
# blocks in order; 'end': last week of lessons; into: finished domain -> {title start: (block, before title start or None=end)}; X block ids get the domain test
CFG={
'K':dict(order=['MD','OA','G'],end='W35',MAP='W30',before={'OA':'W29'}),
'G1':dict(order=['OA','MD'],end='W35',MAP='W30',before={'OA':'W29'},into={'Add two 2-digit':('OA','Mixed addition')}),
'G2':dict(order=['MD','OA','G'],end='W35',MAP='W30',before={'OA':'W29'},into={'Apply number bonds':('OA','Solve one-step'),'Make connections':('OA','Solve one-step')}),
'G3':dict(order=['OA','NBT','NF','MD','G'],end='W35',MAP='W30'),
'G4':dict(order=['NF','OA','G','MD'],end='W37',MAP='W32',before={'OA':'W31'},into={'Multiply up to a 4':('OA','Solve problems with mult'),'Multiply a 2-digit number by a 2':('OA','Solve problems with mult'),'Divide a 4-digit':('OA','Solve problems with mult')}),
'G5':dict(order=['NF','DEC','OA','MD','G'],end='W35',MAP='W30',before={'OA':'W29'}),
'PK':dict(order=[str(i) for i in range(9,19)],end='W35',MAP=''),
}
def run(G):
    c=CFG[G]; dom=spec(G); lv={L:live(G,t) for L,t in PAC.items()}
    tk=lambda n:nz(n.replace('placement ','').replace('·',':').split(':')[0])[:9]+nz(n.replace('·',':').split(':')[-1])
    wk={L:{} for L in PAC}; exw={}
    for L in PAC:
        for w in lv[L]:
            for i in lv[L][w]:
                if i.get('f') in(None,'committee'): wk[L].setdefault(nz(i['n']),w)
                if i.get('f')=='exam': exw.setdefault(i['d'],w)
                if i.get('f')=='test' and w<='W14': wk[L][('T',tk(i['n']))]=w
    import difflib
    AL={L:{} for L in PAC}
    for L in PAC:
        ks=[k for k in wk[L] if isinstance(k,str)]; own={nz(i['n']) for d in dom for i in d['items']}
        for d in dom:
            for i in d['items']:
                n=nz(i['n'])
                if i['t']=='L' and L in i['lv'] and n not in wk[L]:
                    c2=[k for k in ks if k not in own and (k[:16]==n[:16] or difflib.SequenceMatcher(None,k,n).ratio()>.82)]
                    if c2: wk[L][n]=wk[L][c2[0]]; AL[L][n]=c2[0]
    print('alias',G,{k:v for L in AL for k,v in AL[L].items()})
    past=lambda L,i: wk[L].get(nz(i['n']),'W99')<='W14' if i['t']=='L' else ('T',tk(i['n'])) in wk[L]
    B=OrderedDict((k,[]) for k in c['order']); rest=[]; names={}
    for d in dom:
        names[d['id']]=d['name']; done=d['id'] in exw and exw[d['id']]<='W14'
        last=max([k for k,i in enumerate(d['items']) if i['t']=='L' and past('S',i)] or [-1])
        for k,i in enumerate(d['items']):
            lvl=''.join(L for L in i['lv'] if not past(L,i))
            if i['t']=='T' and (done or k<last and k>=0): 
                continue
            if i['t']=='X' and done or not lvl or i['n']=='Review': continue
            it=dict(i,lv=lvl,dom=d['id'])
            tags={}
            for L in lvl:
                if i['t']!='L': continue
                w=wk[L].get(nz(i['n']))
                tags[L]='added' if not w else 'moved' if d['id'] in exw and not done and w>exw[d['id']] else ''
            it['tags']=tags
            if d['id'] in B: B[d['id']].append(it)
            elif d['id']=='NBT' and 'DEC' in B and any(z in i['n'].lower() for z in('decimal','thousandth','nearest whole','complement')): it['dom']='DEC'; B['DEC'].append(it)
            else: rest.append(it)
    for k,(b,bef) in c.get('into',{}).items():
        for it in [x for x in rest if x['n'].startswith(k)]:
            rest.remove(it); L=B[b]; at=next((q for q,x in enumerate(L) if bef and x['n'].startswith(bef)),len(L)); L.insert(at,it)
    names['DEC']='Decimals (lessons that came after the test)'
    seq=lambda b,L:[i for i in B[b] if L in i['lv'] for _ in range(2 if i['t']=='L' and L in i.get('two','') else 1)]
    HEAVY=['word problem','problem','across','convert','missing','fraction','decimal','area','perimeter','divide','multipl','two-step','time','compare','draw','interpret','subtract','add','order','measure','count','shape','']
    nw=sum(1 for w,d in WD if 'W15'<=w<=c['end'])
    for L,goal in dict(S=2.6,P=2.5,E=2.3).items():
        al=[i for b in B for i in B[b] if i['t']=='L' and L in i['lv']]; have=sum(2 if L in i.get('two','') else 1 for i in al); room=int(goal*nw)-have; tst=max(0,0)
        for h in HEAVY:
            for i in al:
                if room>0 and L not in i['two'] and h in i['n'].lower() and (L!='S' or h): i['two']+=L; room-=1
    W=[(w,d-(w==c['MAP'])) for w,d in WD if 'W15'<=w<=c['end']]
    days=[w for w,n in W for _ in range(n)]
    need={b:max(len(seq(b,L)) for L in 'SPE') for b in B}; tot=sum(need.values())
    # block ends: by need, a block with a latest week is pulled in
    ends=[];s=0
    for b in B: s+=need[b]; ends.append(round(len(days)*s/tot))
    for k,b in enumerate(B):
        if b in c.get('before',{}):
            m=max(i for i,w in enumerate(days) if w<=c['before'][b])+1
            if ends[k]>m:
                f=m/ends[k]; ends[:k+1]=[round(e*f) for e in ends[:k+1]]
    plan={L:OrderedDict((w,[]) for w,_ in WD if w>='W15') for L in 'SPE'}; over=[]
    full=dict(W); nf={}
    for L in 'SPE':
        a=0; nf[L]=0
        for b,e in zip(B,ends):
            q=seq(b,L); ws=OrderedDict()
            for i in range(a,e): ws[days[i]]=ws.get(days[i],0)+1
            base={w:(n-1 if (e>=len(days) or days[e]!=w) and n>1 else n) for w,n in ws.items()}
            if len(q)>e-a: over.append((L,b,len(q),e-a))
            miss=len(q)-sum(base.values())
            if miss>0:
                cand=[w for w in ws if base[w]<ws[w]]; m=min(miss,len(cand)); 
                for z in range(m): base[cand[int((z+.5)*len(cand)/m)]]+=1
                nf[L]+=m
            T=sum(base.values()) or 1; done=acc=0; its=list(base.items())
            for i,(w,n) in enumerate(its):
                acc+=n; up=len(q) if i==len(its)-1 else math.ceil(len(q)*acc/T-1e-9)
                if i<len(its)-1 and q and q[-1]['t']=='X': up=min(up,len(q)-1)
                plan[L][w]+=q[done:up]; done=max(done,up)
            a=e
        r=[w for w in plan[L] if w>c['end']]
        if r:
            q=[i for i in rest if L in i['lv'] for _ in range(2 if L in i.get('two','') else 1)]
            for i,x in enumerate(q): plan[L][r[min(len(r)-1,int(i*len(r)/max(len(q),1)))]].append(x)
    exn={b:days[e-1] for b,e in zip(B,ends)}
    print('==',G,'ends',exn,'over',over); 
    st={}
    for L in 'SPE':
        ls={i['n'] for w in plan[L] for i in plan[L][w] if i['t']=='L'}; no=[w for w,n in WD if 'W15'<=w<=c['end'] and n>1 and not any(i['t']=='L' for i in plan[L][w])]
        l1={i['n'] for w in plan[L] if w>c['end'] for i in plan[L][w]}
        nowleft=len({k for k,w in wk[L].items() if isinstance(k,str) and w>='W15' and 'mixedreview' not in k})
        st[L]=dict(plan=len(ls),now=nowleft,added=sum(1 for w in plan[L] for i in {x['n']:x for x in plan[L][w]}.values() if i['t']=='L' and i['tags'].get(L)=='added'),two=sum(1 for i in {i['n']:i for w in plan[L] for i in plan[L][w]}.values() if L in i.get('two','')),end=len(l1),none=no,nf=nf[L],perweek=round(sum(1 for w in plan[L] if w<=c['end'] for i in plan[L][w] if i['t']=='L')/len({w for w in plan[L] if w<=c['end']}),1)); print('  ',L,st[L])
    mv={}
    for L in 'PSE':
        for w in plan[L]:
            for i in plan[L][w]:
                if i['t']=='L' and i['tags'].get(L)=='moved' and (L,i['n']) not in mv: mv[L,i['n']]=(wk[L][nz(i['n'])],w)
    print('   moved',{L+':'+n:v for (L,n),v in mv.items()}); print('   rest',[(i['n'],i['lv'],i['tags']) for i in rest])
    return dict(G=G,plan=plan,ex=exn,names=names,MAP=c['MAP'],end=c['end'],exw=exw,st=st)
if __name__=='__main__':
    for G in sys.argv[1:] or CFG: json.dump(run(G),open(f'{G}.jan.json','w'))
