import json,sys,re,os,glob
from collections import OrderedDict,defaultdict
R='/home/claude/awsajacademymath/'
D=json.load(open('/tmp/js/data.json')); P=D['PACING']; WD=P['weekDates']
G=sys.argv[1]
g=P['grades'][G]
print('grade keys',g.keys()); 
rows={}
for t in('standard','priority','essential'):
    L=[]
    for w in g['weeks']:
        for i in w['t'].get(t,{}).get('st',[]): L.append((w['wk'],i))
    rows[t]=L
keys=set(k for t in rows for _,i in rows[t] for k in i); print(keys)
from collections import Counter
for t in rows:
    print(t,Counter(i.get('f','lesson') for _,i in rows[t]))
if len(sys.argv)>2:
    for t in rows:
        print('=====',t)
        cur=OrderedDict()
        for w,i in rows[t]:
            f=i.get('f'); 
            s=(f'[{i.get("k")}:{i.get("d","")}]' if f=='test' else f'<{f}:{i["n"][:30]}>' if f else ('' if i.get('p')==0 else f'p{i.get("p")}')+i['n'][:44]+' ('+','.join(c.split('.',1)[1] if c[0].isdigit() else c for c in i.get('c',[]))+')')
            cur.setdefault(w,[]).append(s)
        for w in WD:
            print(w,WD[w]['start'][5:],WD[w]['days'],' | '.join(cur.get(w,[])))
