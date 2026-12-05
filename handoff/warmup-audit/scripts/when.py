import sys,os,json,collections
os.environ['SPACED']='0'
K='/home/user/warmup-wt/lessons/_kit'; sys.path.insert(0,K); os.chdir(K)
import io,contextlib
with contextlib.redirect_stderr(io.StringIO()):
    import lessons, spaced
LS=lessons.LESSONS
W=spaced.week_map(LS)
S=spaced.load_schedule()
print({g:len(v) for g,v in S['grades'].items()})
nowk=sum(1 for v in W.values() if v[1] is None); print('lessons w/o pacing week',nowk,'of',len(LS))
imp=collections.Counter(); tot=collections.Counter(); ex=[]
for L in LS:
    g,wk,_=W[L['id']]
    if wk is None: continue
    for b in L.get('warm4',[]):
        w=b.get('when'); tot[w]+=1
        bad=(w=='last term' and wk<6) or (w=='last month' and wk<3) or (w=='last week' and wk<2)
        if bad:
            imp[w]+=1
            if len(ex)<12: ex.append((L.get('slug') or L['id'],g,wk,w,b.get('strand')))
print('labels impossible for the lesson week',imp,'of',tot)
for e in ex: print(e)
# weeks per grade
for g in S['grades']: print(g, max(s[0] for s in S['grades'][g]))
