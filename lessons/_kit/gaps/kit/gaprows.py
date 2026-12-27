# python3 gaprows.py OUT.json ROWS.json LIST.json.. : the rows of build.js --rows -> records for best_fixes_gaps.json (needs toc_g.json in this folder: toc2.js)
from common import *
def build(res,toc,have=None):
    out=have or {}; prob=[]; n=collections.Counter()
    for x in res:
        pass
        slug,q=x['slug'],x['q']; L=lesson(slug) if slug!=build.last else build.L; build.last,build.L=slug,L
        GS=L['guideSlides']; T={k:(u,v) for k,u,v in toc.get(slug,[])}
        if q not in T: prob.append((slug,q,'gone')); continue
        sl,pk=T[q]; s=GS[sl]; G=[z.start() for z in re.finditer(r'<div class="gq[ "]',s)]+[len(s)]
        lo,hi=(G[pk],G[pk+1]) if len(G)>2 and 0<=pk<len(G)-1 else (0,len(s)); m=ROW.search(s,lo,hi)
        if not m: prob.append((slug,q,'no row')); continue
        cur=json.loads(H.unescape(m.group(1))); items=[]; used=[]; err=None
        for o,nw in x['items']:
            c=next((c for i,c in enumerate(cur) if c['k']==o and i not in used),None)
            if c is None: err=o; break
            used.append(cur.index(c)); items.append({'old':c,'new':{'k':nw} if nw else None}); n['swapped' if nw else 'off']+=1
        if err: prob.append((slug,q,'row changed',[c['k'] for c in cur],err)); continue
        new=[{'k':k} for k in x['add'] if all(c['k']!=k for c in cur)]; hid=len(cur)+len(new)-3
        # a tool that the check keeps off the row (3 are written, 2 are seen): the new one takes its place
        if hid>0 and new:
            seen=set(x.get('tools') or []); h=[c for i,c in enumerate(cur) if c['k'] not in seen and i not in used]
            for c in h[:len(new)]: items.append({'old':c,'new':new.pop(0)}); n['took a hidden place']+=1
            if len(cur)+len(new)>3: prob.append((slug,q,'no room',[c['k'] for c in cur],[c['k'] for c in new])); new=new[:max(0,3-len(cur))]
        n['added']+=len(new)
        if not items and not new: continue
        me=note(s[lo:hi]); seen=set(); E=ends(GS)
        for s2,m2 in E:
            if note(chunk(s2,m2))!=me or json.loads(H.unescape(m2.group(1)))!=cur: continue
            for w in (120,300,700,1500,3000):
                pre,post=s2[max(0,m2.start()-w):m2.start()],s2[m2.end():m2.end()+w]
                hit={note(chunk(z2,mm)) for z2,mm in E if z2.endswith(pre,0,mm.start()) and z2.startswith(post,mm.end())}
                if hit<={me}: break
            if (pre,post) in seen: continue
            seen.add((pre,post)); f={'q':q,'pre':pre,'post':post}
            if new: f['add']=new
            if items: f['items']=items
            out.setdefault(slug,[]).append(f)
        if not seen: prob.append((slug,q,'no copy'))
    return out,prob,n
build.last=None
if __name__=='__main__':
    O=sys.argv[1]; toc=json.load(open(S+'toc_g.json')); res=json.load(open(sys.argv[2])); T={(p['slug'],p['q']):p['tools'] for f in sys.argv[3:] for p in json.load(open(f))}
    for x in res: x['tools']=T.get((x['slug'],x['q']))
    res=[x for x in res if x['tools'] is not None]; res.sort(key=lambda x:x['slug'])
    out,prob,n=build(res,toc); json.dump(out,open(O,'w'),ensure_ascii=False,indent=1); print(len(res),'rows',dict(n)); print(len(prob),prob[:25])
