import json,sys
from collections import OrderedDict
G=sys.argv[1]; D=json.load(open('/tmp/js/data.json'))['PACING']; WD=[(k,v['days']) for k,v in D['weekDates'].items() if v['days']]
MAP={'G4':'W32'}.get(G,'W30')
dom=[]
for l in open(f'/tmp/work/plan/{G}.tsv').read().split('\n'):
    if not l.strip(): continue
    p=l.split('\t')
    if p[0]=='D': dom.append(dict(id=p[1],name=p[2],items=[]))
    elif p[0] in 'TX': dom[-1]['items'].append(dict(t=p[0],n=p[1],lv='SPE'))
    else:
        two=''.join(x[2:] for x in p[3:] if x.startswith('2:')); tag=[x for x in p[3:] if not x.startswith('2:')]
        dom[-1]['items'].append(dict(t='L',n=p[2],lv=p[1],two=two,tag=tag))
# capacity per week for lessons and tests: one day a week stays free (quiz, catch-up); S fills to days-1, P to days-1.. slack is spread
def seq(d,L):
    o=[]
    for i in d['items']:
        if L in i['lv']: o+= [i]*(2 if L in i.get('two','') else 1)
    return o
def cap(L,w,days): return max(0,days-1-(1 if w==MAP else 0)) if days>1 else 0
need={L:[len(seq(d,L)) for d in dom] for L in 'SPE'}
capS=sum(cap('S',w,n) for w,n in WD if w<='W35')
print('days needed',need,{L:sum(need[L]) for L in need},'room weeks 1 to 35 (one day a week free)',capS)
# exam weeks from Standard
ex=[];k=0;c=0
for j in range(len(dom)):
    left=need['S'][j]
    while left>0:
        if c==0: w,n=WD[k]; c=cap('S',w,n); k+=1; 
        t=min(left,c); left-=t; c-=t
    ex.append(k-1)
if len(sys.argv)>2: ex=[int(x)-1 for x in sys.argv[2].split(',')]
print('exam weeks',[WD[e][0] for e in ex])
plan={L:OrderedDict((w,[]) for w,_ in WD) for L in 'SPE'}
import math
for L in 'SPE':
    st=0
    for j,d in enumerate(dom):
        q=seq(d,L); wk=[(w,cap(L,w,n)) for w,n in WD[st:ex[j]+1]]
        # the first week of a domain can share the last week of the one before
        tot=sum(c for _,c in wk); 
        if len(q)>tot: print('!! too many',L,d['id'],len(q),tot)
        done=0; acc=0
        for i,(w,c) in enumerate(wk):
            acc+=c; upto=len(q) if i==len(wk)-1 else math.ceil(len(q)*acc/tot) if tot else 0
            plan[L][w]+=q[done:upto]; done=max(done,upto)
        st=ex[j]+1
json.dump(dict(G=G,plan=plan,ex={d['id']:WD[e][0] for d,e in zip(dom,ex)},MAP=MAP),open(f'/tmp/work/plan/{G}.json','w'))
for L in 'SPE':
    les=[i for d in dom for i in d['items'] if i['t']=='L' and L in i['lv']]
    print(L,'lessons',len(les),'two-day',sum(L in i['two'] for i in les),'new',sum('new' in ' '.join(i['tag']) for i in les),'weeks with no lesson 1-35',[w for w,n in WD if w<='W35' and n>1 and not any(i['t']=='L' for i in plan[L][w])],'per week',round(sum(1 for w in plan[L] for i in plan[L][w] if i['t']=='L')/35,1))
