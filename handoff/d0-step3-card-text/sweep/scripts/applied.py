import sys,json,re,os
sys.path.insert(0,'lessons/_kit'); import card_text_k3 as C
d=json.load(open(C.DATA))
miss=0;tot=0;bad=[]
for slug,ens in d.items():
    t=open(f'lessons/{slug}/index.html',encoding='utf-8').read()
    t=t.encode().decode('unicode_escape','ignore') if False else t
    cards=[]
    f=C.field(t,'guideSlides')
    for x in (f[2] if f else []):
        if isinstance(x,str): cards+=C.CARD.findall(x)
    f=C.field(t,'guideProblems')
    for x in (f[2].values() if f else []):
        h=x.get('html') if isinstance(x,dict) else x
        if isinstance(h,str): cards+=C.CARD.findall(h)
    lists=[]
    for c in cards:
        r={}
        for n in ('concrete','visual'):
            sp=C.part_span(c,n); r[n]=C.items(sp[3]) if sp else []
        lists.append(r)
    for en in ens:
        tot+=1
        want={n:(C.body_html(en['new'][n]) and en['new'][n]) for n in ('concrete','visual') if n in en['new']}
        exp={n:en['new'].get(n,en['old'].get(n)) for n in ('concrete','visual')}
        # compare against html-escaped? items returns raw inner html
        ok=any(all(l[n]==[C.body_html([s])[8:-10] if False else s for s in exp[n]] for n in exp if exp[n] is not None) for l in lists)
        if not ok: miss+=1; bad.append(slug)
print(tot,miss); import collections; print(collections.Counter(bad).most_common(15))
