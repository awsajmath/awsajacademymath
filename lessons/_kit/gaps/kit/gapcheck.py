# python3 gapcheck.py REF best_fixes_gaps.json : every changed row holds its new tools and no other problem's row changed since REF
from common import *
import subprocess
REF,NAME=sys.argv[1:3]
D=json.load(open(ROOT+'/_kit/'+NAME)); toc=json.load(open(S+'toc_g.json')); ok=bad=0
for slug,F in D.items():
    t=subprocess.run(['git','-C',ROOT,'show',f'{REF}:lessons/{slug}/index.html'],capture_output=True,text=True).stdout; A=json.JSONDecoder().raw_decode(t[t.index('window.LESSON = ')+16:])[0]['guideSlides']; B=lesson(slug)['guideSlides']; own={}; want={f['q']:f for f in F}
    for q,sl,pk in toc[slug]:
        if sl>=len(A): continue
        z=A[sl]; G=[g.start() for g in re.finditer(r'<div class="gq[ "]',z)]+[len(z)]; own.setdefault(note(z[G[pk]:G[pk+1]] if len(G)>2 and 0<=pk<len(G)-1 else z),[]).append(q)
    for x,y in zip(A,B):
        ra,rb=list(ROW.finditer(x)),list(ROW.finditer(y)); assert len(ra)==len(rb)
        for p,r in zip(ra,rb):
            c0,c1=[json.loads(H.unescape(z.group(1))) for z in (p,r)]; w=[q for q in own.get(note(chunk(x,p)),[]) if q in want]; e=list(c0)
            if w:
                f=want[w[0]]
                for c in f.get('add') or []:
                    if len(e)<3 and all(z['k']!=c['k'] for z in e): e.append(c)
                for it in f.get('items') or []:
                    if it['old'] in e: j=e.index(it['old']); e[j:j+1]=[it['new']] if it['new'] else []
            if e!=c1: bad+=1; print('BAD',slug,w)
            elif w: ok+=1
print('rows right',ok,'wrong',bad)
