# copy of pack.py: weeks may be shared by two domains, weeks lose their free day only when the lessons need it, T rows can be pinned (@W14).
# python3 pack2.py <G> [10,21.3,...]   21.3 = the domain ends after day 3 of week 21; no list = spread by the days Standard needs
import json,sys,math
from collections import OrderedDict
G=sys.argv[1]; D=json.load(open('/tmp/js/data.json'))['PACING']
MAP={'G4':'W32','PK':''}.get(G,'W30'); LAST='W35'
WD=[(k,v['days']-(k==MAP)) for k,v in D['weekDates'].items() if v['days']]
dom=[];pins={}
for l in open(f'/tmp/work/plan/{G}.tsv').read().split('\n'):
    if not l.strip(): continue
    p=l.split('\t')
    if p[0]=='D': dom.append(dict(id=p[1],name=p[2],items=[]))
    elif p[0]=='T' and len(p)>2 and p[2][0]=='@': pins.setdefault(p[2][1:],[]).append(dict(t='T',n=p[1],lv='SPE'))
    elif p[0] in 'TX': dom[-1]['items'].append(dict(t=p[0],n=p[1],lv=p[2] if len(p)>2 else 'SPE'))
    else:
        two=''.join(x[2:] for x in p[3:] if x.startswith('2:')); tag=[x for x in p[3:] if not x.startswith('2:')]
        dom[-1]['items'].append(dict(t='L',n=p[2],lv=p[1],two=two,tag=tag))
REV=[d for d in dom if d['id']=='REV']; dom=[d for d in dom if d['id']!='REV']
def seq(d,L):
    o=[]
    for i in d['items']:
        if L in i['lv']: o+=[i]*(2 if L in i.get('two','') else 1)
    return o
wk=[(w,n-len(pins.get(w,[]))) for w,n in WD if w<=LAST]
need={L:[len(seq(d,L)) for d in dom] for L in 'SPE'}
print('days needed',need,{L:sum(need[L]) for L in need},'days weeks 1 to 35',sum(n for _,n in wk),'with one free day a week',sum(max(0,n-1) for _,n in wk))
days=[w for w,n in wk for _ in range(n)]            # every usable day
def pos(x):
    w,_,d=x.partition('.'); w='W%02d'%int(w); a=[i for i,z in enumerate(days) if z==w]
    return a[int(d)-1]+1 if d else a[-1]+1
if len(sys.argv)>2 and sys.argv[2]: ends=[pos(x) for x in sys.argv[2].split(',')]
else:
    s=0; ends=[]
    for n in need['S']: s+=n; ends.append(round(len(days)*s/sum(need['S'])))
print('domains end',[f"{d['id']} {days[e-1]}.{sum(1 for z in days[:e] if z==days[e-1])}" for d,e in zip(dom,ends)])
plan={L:OrderedDict((w,list(pins.get(w,[]))) for w,_ in WD) for L in 'SPE'}
nofree={}
for L in 'SPE':
    a=0; nf=0
    for d,e in zip(dom,ends):
        q=seq(d,L); ws=OrderedDict()
        for i in range(a,e): ws[days[i]]=ws.get(days[i],0)+1
        full=dict(wk); base={w:(c-1 if e>=len(days) or days[e]!=w else c) for w,c in ws.items()}
        need_=len(q)-sum(base.values())
        if len(q)>e-a: print('!! too many',L,d['id'],len(q),e-a)
        if need_>0:
            c=[w for w in ws if base[w]<ws[w]]; c.sort(key=lambda w:(full[w]==1,)); k=min(need_,len(c)); big=[w for w in c if full[w]>1]
            k2=min(k,len(big)); pick=[big[int((i+.5)*len(big)/k2)] for i in range(k2)] if k2 else []
            pick+=[w for w in c if full[w]==1][:k-k2]
            for w in pick: base[w]+=1
            nf+=k
        tot=sum(base.values()); done=0; acc=0; it=list(base.items())
        for i,(w,c) in enumerate(it):
            acc+=c; upto=len(q) if i==len(it)-1 else math.ceil(len(q)*acc/tot-1e-9) if tot else 0
            if i<len(it)-1 and q and q[-1]['t']=='X': upto=min(upto,len(q)-1)
            plan[L][w]+=q[done:upto]; done=max(done,upto)
        a=e
    for d in REV:
        q=seq(d,L); r=[w for w,_ in WD if w>LAST]
        for i,x in enumerate(q): plan[L][r[int(i*len(r)/len(q))]].append(x)
    nofree[L]=sum(1 for w,n in WD if w<=LAST and n>1 and len(plan[L][w])>=n)
json.dump(dict(G=G,plan=plan,ex={d['id']:days[e-1] for d,e in zip(dom,ends)},MAP=MAP,nofree=nofree),open(f'/tmp/work/plan/{G}.json','w'))
for L in 'SPE':
    les=[i for d in dom for i in d['items'] if i['t']=='L' and L in i['lv']]
    rows=[i for w in plan[L] if w<=LAST for i in plan[L][w] if i['t']=='L']
    print(L,'lessons',len(les),'(+',sum(len(seq(d,L)) for d in REV),'in weeks 36-38)','two-day',sum(L in i['two'] for i in les),'new',sum('new' in ' '.join(i['tag']) for i in les),'no lesson',[w for w,n in WD if w<=LAST and n>1 and not any(i['t']=='L' for i in plan[L][w])],'over',[(w,len(plan[L][w]),n) for w,n in WD if len(plan[L][w])>n],'lesson days a week',round(len(rows)/35,1),'weeks with no free day',nofree[L],'exam',[w for w in plan[L] for i in plan[L][w] if i['t']=='X'])
if len(sys.argv)>3:
    for w in plan['S']:
        print(w); 
        for L in 'SPE': print('  ',L,' | '.join(('['+i['n']+']' if i['t']!='L' else i['n'][:46]+(' *'+','.join(i['tag']) if i['tag'] else '')) for i in plan[L][w]))
