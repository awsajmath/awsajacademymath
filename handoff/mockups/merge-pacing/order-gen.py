import sys,json,collections
sys.path.insert(0,'/mnt/project-files/base-ten-first/src')
import sim2
D=sim2.D; CUR=D['CURRICULUM']['grades']
NAMES={'CC':'Counting & Cardinality','NBT':'Number & Operations in Base Ten','OA':'Operations & Algebraic Thinking','NF':'Number & Operations: Fractions','MD':'Measurement & Data','G':'Geometry'}
SUPP=lambda u:u.startswith('Awsaj supplement')
out={}
for g in ['K','G1','G2','G3','G4','G5']:
    ud={};ua={}
    for d in CUR[g]['domains']:
        for u in d.get('coreUnits',[]):
            for s in u['steps']:
                ud.setdefault((d['code'],s['title']),u['name']); ua.setdefault(s['title'],u['name'])
    o,other,end=sim2.plan(g,'A')
    doms=collections.OrderedDict(); last={}; exams={}; en_extra=0
    for n,s in o:
        if s.get('f')=='map': continue
        d=sim2.dom(g,s)
        if s.get('f')=='exam': exams[d]=n; continue
        if d is None or d not in NAMES: en_extra+=1; continue
        un=ud.get((d,s['n']))
        if un and SUPP(un): un=None
        if not un: un=last.get(d)
        if not un:
            cu=[u['name'] for x in CUR[g]['domains'] if x['code']==d for u in x.get('coreUnits',[]) if not SUPP(u['name'])]
            un=cu[0] if cu else 'Lessons'
        last[d]=un
        D_=doms.setdefault(d,{'units':collections.OrderedDict(),'w':[],'n':0})
        D_['w'].append(n); D_['n']+=1; D_['units'].setdefault(un,[]).append(n)
    en=en_extra
    for w in D['PACING']['grades'][g]['weeks']:
        k=int(w['wk'][1:])
        if k>end: en+=len([s for s in (sim2.L.T(w,'standard') or {}).get('st',[]) if s.get('f') not in('map','exam')])
    res=[]
    for d,v in doms.items():
        ws=v['w']+([exams[d]] if d in exams else [])
        us=sorted(v['units'].items(),key=lambda x:min(x[1]))
        res.append({'k':d,'n':NAMES[d],'w1':min(ws),'w2':max(ws),'l':v['n'],'ex':exams.get(d),'u':[[u,min(x),max(x),len(x)] for u,x in us]})
    res.append({'k':'E','n':'Enrichment lessons','w1':end+1,'w2':38,'l':en,'u':[['After the spring MAP window',end+1,38,en]]})
    out[g]=res
json.dump(out,open('/tmp/g345/data.json','w'))
for g,r in out.items():
    print(g)
    for d in r: print(' ',d['k'],d['w1'],d['w2'],d['l'],'ex',d.get('ex'),[(u[0],u[1],u[2],u[3]) for u in d['u']])
