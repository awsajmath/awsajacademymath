import sys,json,gzip,glob,html,collections,re
sys.path.insert(0,'/tmp/w'); sys.path.insert(0,'lessons/_kit'); import scanraw, card_text_k3 as C
cards=json.load(gzip.open('handoff/d0-step3-card-text/sweep/cards.json.gz')); byid={r['id']:r for r in cards}
key=lambda r:(r['slug'],json.dumps(r['concrete']),json.dumps(r['visual']),json.dumps(r['concrete_tool']),json.dumps(r['visual_tool']))
pos=collections.defaultdict(set)
for l in open('/tmp/s3/cards_now.jsonl'):
    r=json.loads(l); pos[key(r)].add((r['slide'],r['q']))
E={}
for f in sorted(glob.glob('/tmp/s3/sweep/edits_*.json'))+sorted(glob.glob('handoff/d0-step3-card-text/sweep/edits/edits_0*.json'))+['handoff/d0-step3-card-text/sweep/edits/edits_10.json']:
    for e in json.load(open(f)): E.setdefault(e['id'],e)
# full scan with tools
def scan(slug):
    out={}
    t=open(f'lessons/{slug}/index.html',encoding='utf-8').read(); f=C.field(t,'guideSlides')
    for si,s in enumerate(f[2]):
        if not isinstance(s,str): continue
        qs=re.split(r'(?=<div class="gq")', s) if '<div class="gq"' in s else [s]; qn=0
        for q in qs:
            for card in C.CARD.findall(q):
                qn+=1; rec={}
                for n in ('concrete','visual'):
                    sp=C.part_span(card,n); rec[n]=[html.unescape(re.sub('<[^>]+>','',x)).strip() for x in C.items(sp[3])] if sp else []
                    rec[n+'_tool']=sp[4] if sp else None
                out[(si,qn)]=rec
    return out
cache={}; bad=[]; n=0
norm=lambda v:[html.unescape(x).strip() for x in v]
for i,e in E.items():
    r=byid[i]; s=r['slug']
    if s not in cache: cache[s]=scan(s)
    for p in pos[key(r)]:
        n+=1; w=cache[s].get(p)
        for k in ('concrete','visual'):
            exp=e['set'].get(k,r[k])
            if w is None or norm(w[k])!=norm(exp): bad.append((i,s,p,k)); break
print('positions',n,'mismatch',len(bad)); print(bad[:10])
