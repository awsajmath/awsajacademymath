import sys,json,glob,os
sys.path.insert(0,'lessons/_kit'); sys.argv=['x','--check']
import build_assess_help as B
T=B.table(); mv={}
for folder,form,o,c,fp,_ in B.questions():
    if fp not in T:
        h=json.load(open(f'lessons/tests/help/{folder}.json')).get(o['id']); 
        if not h: print('none',folder,o['id']); continue
        h={k:v for k,v in h.items() if k!='new'}
        cand=[k for k,v in T.items() if v==h]; print(folder,o['id'],fp,cand); mv[cand[0]]=fp
for f in glob.glob('lessons/_kit/assess_help/*.json'):
    if os.path.basename(f).startswith('same'): continue
    t=open(f).read(); n=0
    for a,b in mv.items():
        if t.count(f'"{a}"')==1: t=t.replace(f'"{a}"',f'"{b}"'); n+=1
    if n: json.loads(t); open(f,'w').write(t); print(f,n)
