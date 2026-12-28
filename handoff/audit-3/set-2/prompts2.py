import sys,json,os,glob
from multiprocessing import Pool
sys.path.insert(0,'/home/claude/awsajacademymath/lessons/_kit')
import key_slides as KS
A=json.load(open('/tmp/work/prompts.json'))
def f(s):
    o={}
    for x in('sheet','extra'):
        p=f'lessons/{s}/{x}.html'
        if os.path.exists(p):
            try:
                for q,v in KS.paper(open(p).read()).items(): o.setdefault(q,[v[0] if isinstance(v,(list,tuple)) else v,''])
            except Exception as e: pass
    return s,o
L=[os.path.basename(x)[:-5] for x in glob.glob('lessons/steps-write/*.json')]
B=dict(Pool(8).map(f,L,chunksize=8))
W=0;out={}
for s in L:
    m=dict(A.get(s,{})); 
    for q,v in B.get(s,{}).items():
        if q in m and m[q][0]!=v[0] and KS.alike(m[q][0],v[0])<.6: W+=1; m[q]=[v[0],'']
        elif q not in m: m[q]=v
    out[s]=m
json.dump(out,open('/tmp/work/prompts.json.new','w'),ensure_ascii=False); print('replaced',W)
G=[l.split('\t') for l in open('/tmp/work/h/goal_out.tsv').read().split('\n') if l]
old={tuple(l.split('|')[:2]):l.split('|')[2] for l in open('/tmp/work/h/goal.txt').read().split('\n')}
d=[(s,q,g,out[s].get(q,['?'])[0]) for s,q,g in G if out[s].get(q,['?'])[0][:60]!=old[(s,q)][:60]]
print(len(G),'words differ',len(d)); open('/tmp/work/h/recheck.txt','w').write('\n'.join('|'.join((s,q,w[:200],'GOAL '+g)) for s,q,g,w in d))
