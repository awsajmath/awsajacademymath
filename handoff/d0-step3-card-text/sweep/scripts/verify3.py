import sys,json,glob,html,re
sys.path.insert(0,'/tmp/w'); sys.path.insert(0,'lessons/_kit'); import card_text_k3 as C
src=open('/tmp/w/verify2.py').read()
exec(src.split('# full scan with tools')[1].split('cache={}')[0])
exec('def fx'+src.split('def fx')[1].split('norm=')[0])
norm=lambda v:[fx(html.unescape(x).strip()) for x in v]
items={it['mid']:it for it in json.load(open('/tmp/s3/multi/items.json'))}
cache={}; bad=[]; n=0
for f in sorted(glob.glob('/tmp/s3/multi/edits_*.json')):
    for e in json.load(open(f)):
        it=items[e['mid']]; s=it['slug']
        if s not in cache: cache[s]=scan(s)
        for p in it['positions']:
            if p[0]!=e['slide']: continue
            n+=1; w=cache[s].get(tuple(p))
            for k in ('concrete','visual'):
                if k in e['set'] and (w is None or norm(w[k])!=norm(e['set'][k])): bad.append((e['mid'],s,p,k)); break
print('positions',n,'mismatch',len(bad)); print(bad[:10])
