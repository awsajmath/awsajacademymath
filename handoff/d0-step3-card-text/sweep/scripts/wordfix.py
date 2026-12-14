import sys,json,re,html,subprocess
sys.path.insert(0,'/tmp/w'); sys.path.insert(0,'lessons/_kit'); import scanraw, card_text_k3 as C
def fx(x):
    y=re.sub(r'\bMark a tick at\b','Draw a tick mark at',x)
    y=re.sub(r'\bticks\b(?! marks?)','tick marks',y)
    y=re.sub(r'\b(QR \d+) notes\b',r'\1 bills',y); y=re.sub(r'\b(QR \d+) note\b',r'\1 bill',y)
    y=re.sub(r'\bRing\b','Circle',y); y=re.sub(r'\bRings\b','Circles',y)
    y=re.sub(r'\bring\b','circle',y); y=re.sub(r'\brings\b','circles',y)
    return y
P='lessons/_kit/card_text_k3.json'; d=json.load(open(P)); upd=add=0
slugs=sorted(set(json.loads(l)['slug'] for l in open('/tmp/w/now2.jsonl')))
for s in slugs:
    w=scanraw.scan('WT',s)
    bad={p:v for p,v in w.items() if any(fx(x)!=x for x in v['concrete']+v['visual'])}
    if not bad: continue
    m=scanraw.scan('origin/main',s)
    for p,v in bad.items():
        new={k:[fx(x) for x in v[k]] for k in ('concrete','visual')}
        L=d.setdefault(s,[])
        hit=[en for en in L if all(en['old'].get(k,m[p][k])==m[p][k] for k in ('concrete','visual')) and all(en['new'].get(k,en['old'].get(k,m[p][k]))==v[k] for k in ('concrete','visual'))]
        if hit:
            for en in hit:
                for k in ('concrete','visual'):
                    if k in en['new']: en['new'][k]=[fx(x) for x in en['new'][k]]
                    elif en['old'].get(k,m[p][k])!=new[k]: en['new'][k]=new[k]
            upd+=1
        else:
            L.insert(0,{'slide':p[0],'part':'','old':m[p],'new':new,'fix':'sweep: wording (circle, tick marks, bills)','fix2':''}); add+=1
print('updated',upd,'added',add)
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
