import sys,json,re,html,collections,os
sys.path.insert(0,'/tmp/w'); sys.path.insert(0,'lessons/_kit'); import card_text_k3 as C
src=open('/tmp/w/verify2.py').read(); exec(src.split('# full scan with tools')[1].split('cache={}')[0])
lsrc=open('/tmp/w/leak.py').read(); exec('pages={}\n'+'def info'+lsrc.split('def info')[1].split('num=')[0])
d=json.load(open('lessons/_kit/card_text_k3.json'))
key=lambda r:json.dumps([r['concrete'],r['visual'],r['concrete_tool'],r['visual_tool']],sort_keys=True)
items=[]
for slug in sorted(d):
    S=scan(slug); I=info(slug); grp=collections.defaultdict(list)
    for p,r in S.items():
        if r['concrete'] or r['visual']: grp[key(r)].append(p)
    for k,ps in grp.items():
        ps=sorted(ps); sl=sorted({p[0] for p in ps})
        if not any(n<len(I) and I[n]['q'] for n in sl): continue
        r=S[ps[0]]; q1=[n for n in sl if I[n]['q']][0]
        items.append(dict(fid=len(items),slug=slug,grade=slug.split('-')[0].upper(),
          slides=[dict(n=n,section=I[n]['sec'],title=I[n]['title'],question_slide=I[n]['q'],visible_text=re.sub(r'\s+',' ',I[n]['vis']).strip()[:700],hidden_answer=re.sub(r'\s+',' ',I[n]['ans']).strip()[:300]) for n in sl if n<len(I)],
          png=f'/tmp/s3/allpng/{slug}_s{q1}.png',concrete=r['concrete'],concrete_tool=r['concrete_tool'],visual=r['visual'],visual_tool=r['visual_tool'],positions=[list(p) for p in ps]))
json.dump(items,open('/tmp/s3/final/items.json','w'),ensure_ascii=False)
N=200; n=0
for i in range(0,len(items),N):
    json.dump(items[i:i+N],open(f'/tmp/s3/final/chunks/chunk_{n:02d}.json','w'),ensure_ascii=False,indent=1); n+=1
miss=sum(1 for it in items if not os.path.exists(it['png']))
print(len(items),'items',n,'chunks; missing png',miss, collections.Counter(it['grade'] for it in items))
