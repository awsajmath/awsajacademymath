import sys,json,glob,re,html,collections
sys.path.insert(0,'/tmp/w'); sys.path.insert(0,'lessons/_kit'); import scanraw, card_text_k3 as C, tools_catalog as T
exec(open('/tmp/w/fixcoll.py').read().split('def raw_tools')[1].split('want=')[0].join(['def raw_tools','']) ) if False else None
src=open('/tmp/w/fixcoll.py').read(); exec('def raw_tools'+src.split('def raw_tools')[1].split('want=')[0])
src2=open('/tmp/w/wordfix.py').read(); exec('def fx'+src2.split('def fx')[1].split("P=")[0])
items={it['mid']:it for it in json.load(open('/tmp/s3/multi/items.json'))}
P='lessons/_kit/card_text_k3.json'; d=json.load(open(P))
BAD=[('dash','[—–]'),('Ring',r'\b[Rr]ings?\b'),('hop',r'\b[Hh]op(s|ped|ping)?\b'),('lots of',r'\b[Ll]ots of\b'),('tick',r'\bticks?\b(?! marks?)'),('sweets',r'\bsweets\b'),('html',r'<[a-z/]')]
want=collections.defaultdict(dict); bad=[]; ok=0; kinds=collections.Counter(); grade=collections.Counter()
for f in sorted(glob.glob('/tmp/s3/multi/edits_*.json')):
    for e in json.load(open(f)):
        it=items.get(e.get('mid')); s=e.get('set') or {}
        if not it or not s: bad.append((f,e.get('mid'),'no item/empty')); continue
        prob=[]
        for k,v in list(s.items()):
            if k in ('concrete','visual'):
                if not isinstance(v,list) or not v: prob.append('empty '+k); continue
                v=[fx(x) for x in v]; s[k]=v
                for x in v:
                    for n,rx in BAD:
                        if re.search(rx,x): prob.append(n+': '+x[:60])
            elif k in ('concrete_tool','visual_tool'):
                if v is None: continue
                if not isinstance(v,list): prob.append('tool shape'); continue
                for t in v:
                    if not isinstance(t,dict) or (t.get('k') not in T.EXISTING and t.get('k') not in {o.get('k') for o in (it.get(k) or []) if isinstance(o,dict)}): prob.append('tool key '+str(t.get('k') if isinstance(t,dict) else t))
            else: prob.append('field '+k)
        if prob: bad.append((f.split('/')[-1],e['mid'],it['slug'],prob)); continue
        ok+=1; grade[it['grade']]+=1
        for k in e.get('kinds',[]): kinds[k]+=1
        for p in it['positions']:
            if p[0]==e['slide']:
                W0=want[it['slug']].setdefault(tuple(p),{}); W0.update(s)
print('ok',ok,'bad',len(bad),dict(kinds),dict(grade))
for b in bad: print(' BAD',b)
clash=[]; groups=0
for slug,W in want.items():
    main=scanraw.scan('origin/main',slug); cur=raw_tools(slug)
    olds={json.dumps(main[p]) for p in W}
    for g in olds:
        old=json.loads(g); ps=[p for p in main if main[p]==old]
        per=collections.defaultdict(list)
        for p in ps:
            des={k:cur[p][k] for k in ('concrete','visual','concrete_tool','visual_tool')}
            if p in W:
                for k,v in W[p].items(): des[k]=[html.escape(html.unescape(x),quote=False) for x in v] if k in ('concrete','visual') else v
            per[p[0]].append(des)
        new=[]
        for sl,ds in per.items():
            if any(json.dumps(x,sort_keys=True)!=json.dumps(ds[0],sort_keys=True) for x in ds): clash.append((slug,sl))
            new.append({'slide':sl,'part':'','old':old,'new':ds[0],'fix':'reused card: fits this slide','fix2':''})
        d[slug]=new+d.get(slug,[]); groups+=1
print('groups',groups,'clashes',clash[:20],len(clash))
if '--write' in sys.argv: json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
