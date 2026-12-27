# python3 newrows.py PLACES.json FILE.js .. : a Best tools row for problems that had none -> records of best_new_rows.json (the names of the tools, in the order of the hand-written files)
# PLACES: [{slug, q, slide, pk, row}]  slide: the slide of the problem, pk: its place on an answers slide (or null), row: tool names, for a problem whose steps stand in an older file
# A record is known by its lesson and problem: running it again writes it anew. best_fixes_smd.py puts the rows in the pages.
from common import *
import subprocess
KIT=os.path.join(ROOT,'_kit'); NAME=os.path.join(KIT,'best_new_rows.json')
RODS={'pk-compare-length':{'k':'numrods','rods':[7],'trains':[[5,2]]},'pk-explore-length':{'k':'numrods','rods':[9],'trains':[[2,2,2,2,1]]}}   # Number rods opens from numrods with a train
def page(slug):
    t=open(f'{ROOT}/{slug}/index.html',encoding='utf-8').read(); d=json.JSONDecoder(); i=t.index('window.LESSON = ')+16; L=d.raw_decode(t[i:])[0]; j=t.find('"guideProblems": ')
    return L['guideSlides'],{k:v['html'] for k,v in d.raw_decode(t[j+17:])[0].items()} if j>0 else {}
def parts(s): G=[g.start() for g in re.finditer(r'<div class="gq[ "]',s)]+[len(s)]; return [s[a:b] for a,b in zip(G,G[1:])] or [s]
def bare(x): return re.sub(r'<div class="gbest"[^>]*></div>','',x)
def main(places,files):
    js="const {load}=require('%s/gaps/dsl.js');console.log(JSON.stringify(%s.flatMap(f=>load([f])).filter(x=>x.work).map(x=>[x.id,x.k])))"%(KIT,json.dumps(files)); T={}
    for i,k in json.loads(subprocess.run(['node','-e',js],capture_output=True,text=True,check=True).stdout): T.setdefault(i,[]).append(k)
    out=json.load(open(NAME,encoding='utf-8')); bad=[]; n=0; now=None
    for p in sorted(places,key=lambda p:p['slug']):
        slug,q=p['slug'],p['q']; row=p.get('row') or T.get(slug+'|'+q)
        if not row: bad.append((slug,q,'no steps')); continue
        if now!=slug: GS,GP=page(slug); GS=[bare(z) for z in GS]; GP={k:bare(v) for k,v in GP.items()}; now=slug
        s=GS[p['slide']]; me=s if p.get('pk') is None else parts(s)[p['pk']]; k=me.find('<h4>Introduce'); a=me.rfind('<div class="gtools"',0,k); a=k if a<0 else a
        if k<0 or '<h4>' in me[a:k]: bad.append((slug,q,'no Introduce')); continue
        pre=me[a:k]; mine=note(me); all_=[c for z in GS+list(GP.values()) for c in parts(z)]
        for w in (60,100,160,250,400,700,1200,3000):
            post=me[k:k+w]; hit=[c for c in all_ if pre+post in c]
            if all(note(c)==mine for c in hit): break
        else: bad.append((slug,q,'not alone',len(hit)))
        if q in GP and note(GP[q])!=mine: bad.append((slug,q,'the problem note is another text'))
        elif q in GP and pre+post not in GP[q]: bad.append((slug,q,'the problem note starts in another way'))
        L=out.setdefault(slug,[]); L[:]=[f for f in L if f['q']!=q or any(f['pre']+f['post'] in c and note(c)!=mine for c in all_)];   # another problem may have the same name in an older list
        L.append({'q':q,'pre':pre,'post':post,'row':[RODS.get(slug,{'k':x}) if x=='rodtrain' else {'k':x} for x in row[:3]]}); n+=1
    json.dump(out,open(NAME,'w',encoding='utf-8'),ensure_ascii=False,indent=1); print(n,'rows'); [print(*b) for b in bad]
if __name__=='__main__': main(json.load(open(sys.argv[1])),[os.path.abspath(f) for f in sys.argv[2:]])
