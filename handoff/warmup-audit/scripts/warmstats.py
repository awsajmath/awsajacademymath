import sys,os,re,json,collections
os.environ['SPACED']='0'
K='/home/user/warmup-wt/lessons/_kit'; sys.path.insert(0,K); os.chdir(K)
import io,contextlib
with contextlib.redirect_stderr(io.StringIO()) as e:
    import lessons
LS=lessons.LESSONS
tag=re.compile(r'<[^>]+>')
def txt(h): return re.sub(r'\s+',' ',tag.sub(' ',re.sub(r'<svg.*?</svg>','[PIC]',h or '',flags=re.S))).strip()
by=collections.defaultdict(list)
out=[]
for L in LS:
    g=L.get('grade'); w=L.get('warm',[]); p=L.get('prereq',[])
    wt=[]
    for r in w:
        for s in ('low','high'):
            if isinstance(r,dict) and s in r: wt.append(txt(r[s].get('q','')))
    words=[len(re.findall(r'[A-Za-z]+',t)) for t in wt]
    pics=sum('[PIC]' in t for t in wt)
    out.append(dict(id=L['id'],slug=L.get('slug'),grade=g,title=L.get('title'),rows=len(w),warm4=bool(L.get('warm4')),
      doms=L.get('warm_domains',[]),prereq=len(p),avgwords=round(sum(words)/len(words),1) if words else 0,maxwords=max(words) if words else 0,pics=pics,sides=len(wt),
      sample=wt[:2], pq=[txt(x.get('q',''))[:90] for x in p]))
json.dump(out,open(sys.argv[1],'w'),indent=0)
print('lessons',len(LS)); print('skipped msgs', e.getvalue().count('skipped'))
c=collections.Counter((o['grade'],o['rows'],o['warm4']) for o in out)
for k,v in sorted(c.items(),key=str): print(k,v)
for gr in sorted({o['grade'] for o in out},key=str):
    O=[o for o in out if o['grade']==gr]
    print(gr,len(O),'avgwords',round(sum(o['avgwords'] for o in O)/len(O),1),'maxwords',max(o['maxwords'] for o in O),'pic share',round(sum(o['pics'] for o in O)/max(1,sum(o['sides'] for o in O)),2),'prereq avg',round(sum(o['prereq'] for o in O)/len(O),1))
dc=collections.Counter(tuple(o['doms']) for o in out); print('distinct domain rotations',len(dc)); print(dc.most_common(8))
print('---- warm4')
wc=collections.Counter(); cc=collections.Counter(); st=collections.Counter(); n4=collections.Counter()
W4=[]
for L in LS:
    w4=L.get('warm4') or []
    n4[len(w4)]+=1
    for b in w4:
        wc[b.get('when')]+=1; cc[b.get('calc')]+=1
    W4.append(dict(id=L['id'],slug=L.get('slug'),grade=L.get('grade'),title=L.get('title'),boxes=[dict(when=b.get('when'),strand=b.get('strand'),q=txt(b.get('q',''))[:120],a=str(b.get('a'))[:40]) for b in w4],
       guide=bool(L.get('warm4_guides'))))
print(n4, wc.most_common(20), cc)
json.dump(W4,open(sys.argv[1].replace('.json','4.json'),'w'),indent=0)
