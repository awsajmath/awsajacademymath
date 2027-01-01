import json,re,collections,random
FR=re.compile(r'(\d+)\s*[⁄/]\s*(\d+)')
old={(r[0],r[1]) for v in json.load(open('/tmp/w/cand2.json')).values() for r in v}
out=collections.defaultdict(list)
for l in open('/tmp/w/main.jsonl'):
    r=json.loads(l)
    for x in r['L']:
        if not x or not x.get('mk') or (r['slug'],x['q']) in old: continue
        P=x['prompt'] or ''; A=str(x['answer'] or ''); S=' ; '.join(x['steps']); t=P+' ; '+S+' ; '+A
        rec=lambda k,z:out[k].append((r['slug'],x['q'],x['from'],P[:100],A[:30],k,z,None,S[:200]))
        fa=re.match(r'^\s*(?:=\s*)?(?:\d+\s+)?\d+\s*[⁄/]\s*\d+',A)
        if x['mk']=='count' and (fa or FR.search(P)): rec('count-fr2',x['parts'].get('n'))
        if x['mk']=='chips' and fa: rec('chips-fused',[x['parts'].get('list'),x['parts'].get('ans')])
        if x['mk']=='parts':
            m=FR.sub(' # ',t)
            for p in x['parts']:
                if not p: continue
                if p.get('vis')=='groups':
                    a,b=(p['g'],p['each']); T=p.get('total') or p['r']
                    ns={a,b,T}
                    W={int(n.replace(',','')) for n in re.findall(r'(?<![\d.])\d[\d,]*(?![\d.]*\d)',m) if n.replace(',','').isdigit()}
                    if FR.search(P) and not ns<=W: rec('groups-fr2',[a,b,T])
                    elif not re.search(rf'\b({a}|{b})\s*(×|groups? of|rows? of|x)\s*({a}|{b})\b|\b{T}\s*÷\s*({a}|{b})\b',m): rec('groups-noeq',[a,b,T,p['op']])
for k,v in out.items():
    random.seed(2); print('====',k,len(v),len({a[0] for a in v}))
    for a in random.sample(v,min(8,len(v))): print('  ',a)
json.dump(out,open('/tmp/w/cand4.json','w'))
