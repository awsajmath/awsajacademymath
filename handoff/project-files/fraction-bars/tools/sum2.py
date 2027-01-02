import json,collections,re,pickle,random
D={}
for f in('disp1.jsonl','disp2.jsonl','disp3.jsonl'):
    for l in open('/tmp/w/'+f):
        r=json.loads(l)
        if r.get('err'): print('ERR',r); continue
        for x in r['R']: D[r['slug'],x['q']]=x
R={}
for f in('cand2.json','cand5.json'):
    for k,v in json.load(open('/tmp/w/'+f)).items():
        for r in v: R.setdefault((r[0],r[1]),(k,r))
kind=collections.defaultdict(list); miss=0
for key,(k,r) in R.items():
    x=D.get(key)
    if not x or 'err' in x: miss+=1; continue
    if x['cpa']: kind['zz tool picture covers it'].append(key); continue
    c=' '.join(x['cls']); P=r[3]; A=r[4]; fr=re.search(r'\d+\s*[⁄/]\s*\d+',P+' '+A)
    fused=False
    m=re.search(r'(?:(\d+)\s+)?(\d+)\s*[⁄/]\s*(\d+)',A)
    if m: f=m.group(2)+m.group(3); fused=any(re.search(r'(?<!\d)'+f+r'(?!\d)',t.replace(',','')) for t in x['t'])
    if 'ps-groups' in c: kind['1 dots '+('fraction' if fr else 'whole')].append((key,r,x))
    elif 'ps-count' in c: kind['2 count dots'].append((key,r,x))
    elif 'ps-chips' in c or 'ps-eq' in c:
        kind['3 answer without its line' if fused else '4 numbers apart in boxes' if r[6] and r[0] and k!='chips-fused' and fr else '5 boxes ok?'].append((key,r,x))
    else: kind['6 '+(c or 'none')].append((key,r,x))
print('missing',miss)
for k,v in sorted(kind.items()):
    print('##',k,len(v),'lessons',len({(a[0] if isinstance(a[0],str) else a[0][0]) for a in v}))
    if k[0]=='z': continue
    random.seed(4)
    for key,r,x in random.sample(v,min(7,len(v))): print('    ',key,r[3][:70],'|',r[4],'|',x['t'][:9])
pickle.dump(dict(kind),open('kind.pkl','wb'))
