import json,glob,os
r=[]
for f in sorted(glob.glob('/tmp/s3/sweep/chunks/chunk_*.json')):
    n=int(f[-7:-5])
    if n<11: continue
    d=json.load(open(f)); miss=sum(1 for it in d for p in it['png'] if not os.path.exists(p))
    if miss==0: r.append(n)
print('ready',r)
