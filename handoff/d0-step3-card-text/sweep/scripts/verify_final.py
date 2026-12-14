import sys,json,glob,html,collections,re
sys.path.insert(0,'/tmp/w'); sys.path.insert(0,'lessons/_kit'); import scanraw, card_text_k3 as C, tools_catalog as T
src=open('/tmp/w/fixcoll.py').read(); exec('def raw_tools'+src.split('def raw_tools')[1].split('want=')[0])
src2=open('/tmp/w/wordfix.py').read(); exec('def fx'+src2.split('def fx')[1].split("P=")[0])
items={it['fid']:it for it in json.load(open('/tmp/s3/final/items.json'))}
ALL={}
for f in sorted(glob.glob('/tmp/s3/final/edits_*.json')):
    for e in json.load(open(f)): ALL.setdefault(e['fid'],{}).update(e['set'])
cache={}; mism=[]; n=0
for fid,s in ALL.items():
    it=items[fid]; slug=it['slug']
    if slug not in cache: cache[slug]=raw_tools(slug)
    cur=cache[slug]
    for p in it['positions']:
        p=tuple(p); n+=1
        if p not in cur: mism.append((fid,slug,p,'missing')); continue
        for k,v in s.items():
            want=[html.unescape(fx(x)) for x in v] if k in ('concrete','visual') else v
            got=[html.unescape(x) for x in cur[p][k]] if k in ('concrete','visual') and cur[p][k] else cur[p][k]
            if json.dumps(want,sort_keys=True)!=json.dumps(got,sort_keys=True): mism.append((fid,slug,p,k)); break
print(n,'positions;',len(mism),'mismatches'); print(mism[:15])
