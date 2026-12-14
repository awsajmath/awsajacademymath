"""for (slug, main-old) groups where verify finds mismatches: put slide-specific entries first, covering every copy"""
import sys,json,gzip,glob,html,collections,re
sys.path.insert(0,'/tmp/w'); sys.path.insert(0,'lessons/_kit'); import scanraw, card_text_k3 as C
exec(open('/tmp/w/verify.py').read().split("cache={}; bad=[]")[0])   # loads cards, pos, E, scan()
P='lessons/_kit/card_text_k3.json'; d=json.load(open(P))
def raw_tools(slug):
    out={}; t=open(f'lessons/{slug}/index.html',encoding='utf-8').read(); f=C.field(t,'guideSlides')
    for si,s in enumerate(f[2]):
        if not isinstance(s,str): continue
        qs=re.split(r'(?=<div class="gq")', s) if '<div class="gq"' in s else [s]; qn=0
        for q in qs:
            for card in C.CARD.findall(q):
                qn+=1; rec={}
                for n in ('concrete','visual'):
                    sp=C.part_span(card,n); rec[n]=C.items(sp[3]) if sp else []; rec[n+'_tool']=sp[4] if sp else None
                out[(si,qn)]=rec
    return out
want=collections.defaultdict(dict)   # slug -> pos -> desired (concrete, visual, tools) for edited positions
for i,e in E.items():
    r=byid[i]
    for p in pos[key(r)]:
        des={k:e['set'].get(k,r[k]) for k in ('concrete','visual','concrete_tool','visual_tool')}
        want[r['slug']][p]=des
norm=lambda v:[html.unescape(x).strip() for x in v]
mism=[]
for s,W in want.items():
    cur=scan(s)
    for p,des in W.items():
        if norm(cur[p]['concrete'])!=norm(des['concrete']) or norm(cur[p]['visual'])!=norm(des['visual']): mism.append((s,p))
print('mismatch',len(mism))
fixed=0; clash=[]
for s in sorted(set(m[0] for m in mism)):
    main=scanraw.scan('origin/main',s); cur=raw_tools(s)
    groups=set(json.dumps(main[p]) for (ss,p) in mism if ss==s)
    for g in groups:
        old=json.loads(g); ps=[p for p in main if main[p]==old]
        per=collections.defaultdict(list)
        for p in ps:
            if p in want[s]:
                des=dict(want[s][p]); des['concrete']=[html.escape(html.unescape(x),quote=False) for x in des['concrete']]; des['visual']=[html.escape(html.unescape(x),quote=False) for x in des['visual']]
            else: des={k:cur[p][k] for k in ('concrete','visual','concrete_tool','visual_tool')}
            per[p[0]].append(des)
        new=[]
        for sl,ds in per.items():
            if any(json.dumps(x,sort_keys=True)!=json.dumps(ds[0],sort_keys=True) for x in ds): clash.append((s,sl))
            new.append({'slide':sl,'part':'','old':old,'new':ds[0],'fix':'sweep: slide-specific (same old text on several slides)','fix2':''})
        d[s]=new+d[s]; fixed+=1
print('groups fixed',fixed,'same-slide clashes',clash)
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
