import json,re,glob,collections,sys
rows=[]
for f in sorted(glob.glob('/tmp/m18/a*.jsonl')):
    for l in open(f):
        try: rows.append(json.loads(l))
        except: pass
errs=[r for r in rows if 'err' in r]; rows=[r for r in rows if 'err' not in r]
num=lambda s:[float(x.replace(',','')) for x in re.findall(r'\d[\d,]*(?:\.\d+)?',s)]
FR=re.compile(r'(?<![\d/])(\d{1,3})\s*/\s*(\d{1,3})(?![\d/])')
NUMERIC={'numberline','partwhole','barmodel','tenframe','column','numbertrack','equalgroups','array','hundred','rekenrek','bundles','base10','pvchart','countingstick','numrods'}
FRT={'fractionbar','fractionstrips','fractionlines','fractionwall'}
def vals(o):
    out=[]
    if isinstance(o,dict):
        for k,v in o.items():
            if k in('k','label','why','covers','role'): continue
            out+=vals(v)
    elif isinstance(o,list):
        for v in o: out+=vals(v)
    elif isinstance(o,(int,float)) and not isinstance(o,bool): out.append(float(o))
    elif isinstance(o,str): out+=num(o)
    return out
grade=lambda s:s.split('-')[0]
flags=collections.Counter(); bytool=collections.defaultdict(collections.Counter); bygrade=collections.defaultdict(collections.Counter)
ex=collections.defaultdict(list); total=0
for r in rows:
    text=r['text']; ansn=num(r['ans']); giv=[x for x in num(text)]
    fr=set(FR.findall(text)); cmpop=re.search(r'greater|less|smaller|larger|compare|order|[<>+−]',text,re.I)
    for i,t in enumerate(r['tools']):
        total+=1; k=t['t'].get('k'); v=vals(t['t']); fl=[]
        if not t['hasDef']: fl.append('tool missing')
        if not t['demoData']: fl.append('no problem demo (generic steps only)' if t['defSteps'] else 'no demo')
        if giv and not any(any(abs(a-g)<1e-9 for g in giv) for a in v): fl.append("does not load the problem's numbers")
        if ansn and not any(any(abs(a-x)<1e-9 for x in ansn) for a in v) and not any(abs(a-x)<1e-9 for x in ansn for a in [ ]): fl.append('answer not in the set-up (demo cannot land on it)')
        if k in FRT and len(fr)>=2 and cmpop and not (isinstance(t['t'].get('models'),list) and len(t['t']['models'])>=len(fr)): fl.append('loads 1 fraction of several')
        if not giv and k in NUMERIC: fl.append('number tool on a problem with no numbers (may not fit)')
        for f in fl:
            flags[f]+=1; bytool[k][f]+=1; bygrade[grade(r['slug'])][f]+=1
            if len(ex[f])<8: ex[f].append(f"{r['slug']} {r['q']} [{k}]: {text[:70]}")
json.dump({'total':total,'problems':len(rows),'flags':flags,'bytool':bytool,'bygrade':bygrade,'ex':ex,'errs':len(errs)},open('/tmp/m18/summary.json','w'),indent=1)
print(len(rows),total,len(errs)); print(flags.most_common())
