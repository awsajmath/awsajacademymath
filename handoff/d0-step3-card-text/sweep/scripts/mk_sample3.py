import sys,json,glob,html,re,random,collections
sys.path.insert(0,'/tmp/w'); sys.path.insert(0,'lessons/_kit'); import card_text_k3 as C
src=open('/tmp/w/verify2.py').read(); exec(src.split('# full scan with tools')[1].split('cache={}')[0])
lsrc=open('/tmp/w/leak.py').read(); exec('pages={}\n'+'def info'+lsrc.split('def info')[1].split('num=')[0])
d=json.load(open('lessons/_kit/card_text_k3.json'))
prev=set()
for f in glob.glob('/tmp/s3/review*/sample*.json'):
    for it in json.load(open(f)): prev.add(it.get('slug'))
multi=collections.defaultdict(set)
items={it['mid']:it for it in json.load(open('/tmp/s3/multi/items.json'))}
for f in glob.glob('/tmp/s3/multi/edits_*.json'):
    for e in json.load(open(f)):
        it=items[e['mid']]
        for p in it['positions']:
            if p[0]==e['slide']: multi[it['slug']].add(tuple(p))
rng=random.Random(20261216)
slugs=sorted(d); rng.shuffle(slugs)
want={'q':6,'t':5,'m':4}; got=collections.defaultdict(list); used=set()
key=lambda r:json.dumps([r['concrete'],r['visual'],r['concrete_tool'],r['visual_tool']])
for slug in slugs:
    g=slug.split('-')[0].upper()
    if slug in prev or slug in used: continue
    S=scan(slug); I=info(slug)
    pos=[p for p in S if S[p]['concrete'] or S[p]['visual']]
    if not pos: continue
    cats=[c for c in ('m','q','t') if sum(1 for x in got[g] if x['cat']==c)<want[c]]
    for c in cats:
        if c=='m': cand=[p for p in pos if p in multi[slug]]
        elif c=='q': cand=[p for p in pos if p[0]<len(I) and I[p[0]]['q']]
        else: cand=[p for p in pos if p[0]<len(I) and not I[p[0]]['q'] and 'answer' not in I[p[0]]['title'].lower()]
        if not cand: continue
        p=rng.choice(sorted(cand)); r=S[p]; k=key(r)
        sl=[p[0]]+sorted({q[0] for q in S if key(S[q])==k and q[0]!=p[0]})
        live=[S[q] for q in sorted(S) if q[0]==p[0]]
        got[g].append(dict(cat=c,id=f'{slug}|{p[0]}|{p[1]}',slug=slug,slide=p[0],section=I[p[0]]['sec'],
          all_slides=[dict(n=n,title=I[n]['title'],section=I[n]['sec'],question_slide=I[n]['q']) for n in sl],
          slide_text=re.sub(r'\s+',' ',I[p[0]]['vis']).strip()[:600],hidden_answer=re.sub(r'\s+',' ',I[p[0]]['ans']).strip()[:200],
          old='(see new; this sample judges the card as it reads now)',new=r,fix='K-3 card sweep, answer pass and reused-card pass',live_cards=live,
          png=f'/tmp/s3/review3/png/{slug}_s{p[0]}.png'))
        used.add(slug); break
    if all(len(got[g])>=15 for g in ('K','G1','G2','G3')): break
for g,L in got.items():
    json.dump(L,open(f'/tmp/s3/review3/sample_{g}.json','w'),indent=1,ensure_ascii=False)
    print(g,len(L),collections.Counter(x['cat'] for x in L))
