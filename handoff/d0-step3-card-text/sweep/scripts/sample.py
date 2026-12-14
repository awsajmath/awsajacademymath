import json, random, re, collections, os, subprocess, html
R='/home/claude/awsajacademymath'
d=json.load(open(R+'/lessons/_kit/card_text_k3.json'))
def cat(fix):
    f=fix.lower()
    for k,rx in [('floor',r'floor'),('k_draw',r'k_draw|look not draw|point to slide|draw a choice'),('big4',r'big4|place value counter|4-digit'),('fold',r'fold|fraction strip'),('loose',r'loose|pile|>30|over 30|ten rods|cube sticks|printed array'),('toy',r'toy|story'),('tool',r'tool')]:
        if re.search(rx,f): return k
    return 'other'
pool=collections.defaultdict(list)
for slug,L in sorted(d.items()):
    g=slug.split('-')[0].upper()
    for e in L: pool[(g,cat(e.get('fix','')))].append((slug,e))
rng=random.Random(20261213)
print({k:len(v) for k,v in sorted(pool.items())})
# about 60: 15 per grade spread over that grade's categories (largest first), no two from one lesson
sample=[]
for g in ['K','G1','G2','G3']:
    cats=sorted([k for k in pool if k[0]==g], key=lambda k:-len(pool[k]))
    per={k:1 for k in cats}; left=15-len(cats)
    tot=sum(len(pool[k]) for k in cats)
    for k in cats:
        extra=round(left*len(pool[k])/tot); per[k]+=extra
    used=set()
    for k in cats:
        cand=pool[k][:]; rng.shuffle(cand); n=0
        for slug,e in cand:
            if slug in used: continue
            used.add(slug); sample.append(dict(grade=g,cat=k[1],slug=slug,**e)); n+=1
            if n>=per[k]: break
print(len(sample), collections.Counter((s['grade'],s['cat']) for s in sample))
json.dump(sample,open('/tmp/s3/sample.json','w'),indent=1,ensure_ascii=False)
