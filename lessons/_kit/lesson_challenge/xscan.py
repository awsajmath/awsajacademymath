"""xscan.py k n list: small boxes or words that lie across the edge of a row (against main)"""
import sys,subprocess,pymupdf as F
def scan(doc):
    out=[]
    for pi,pg in enumerate(doc):
        W=pg.rect.width; E=[]; S=[]
        for d in pg.get_drawings():
            r=d['rect']
            if r.width>W*.38 and r.height>40 and r.width<W*.97: E+=[(r.y1,r.x0,r.x1),(r.y0,r.x0,r.x1)]
            elif r.width>W*.38 and r.height<3 and r.width<W*.97: E.append((r.y0,r.x0,r.x1))
            elif 14<r.width<W*.36 and 9<r.height<90: S.append((r,'box'))
        for b in pg.get_text('dict')['blocks']:
            for l in b.get('lines',()):
                for s in l['spans']:
                    if s['text'].strip(): x=s['bbox']; k=s['size']; S.append((F.Rect(x[0],x[3]-k*1.05,x[2],x[3]-k*.35),s['text'][:14]))
        B=[r for r,w in S if w=='box']
        for r,w in S:
            if w!='box' and any(b.y0+1<r.y1 and b.y1-1>r.y0 and b.x0+1<r.x1 and b.x1-1>r.x0 and (r.y0<b.y0-1 or r.y1>b.y1+1 or r.x0<b.x0-2 or r.x1>b.x1+2) for b in B): out.append((pi+1,'over '+w,round(r.y0),round(r.x0)))
            m=(r.x0+r.x1)/2; t=min(4,r.height*.3)
            if any(r.y0<y-t and r.y1>y+t and a<m<c for y,a,c in E): out.append((pi+1,w,round(r.y0),round(r.x0)))
    return out
def covered(slug, f):
    """a prompt lies under or over something, and did not on the live page: a row got too little room"""
    import re
    n = lambda doc: sum(1 for x in scan(doc) if x[1].startswith('over ') and '=' not in x[1] and len(re.findall('[A-Za-z]', x[1][5:])) >= 8)
    p = f'/lessons/{slug}/{f}'.replace('.html', '.pdf'); root = __file__.split('/lessons/')[0]; now = n(F.open(root + p))
    if not now: return False
    o = subprocess.run(['git', 'show', 'origin/main:' + p[1:]], capture_output=True, cwd=root).stdout
    return now > (n(F.open(stream=o, filetype='pdf')) if o else 0)


if __name__ == '__main__':
    k,n=int(sys.argv[1]),int(sys.argv[2])
    for f in open(sys.argv[3]).read().split()[k::n]:
        p=f[:-5]+'.pdf';rel=p.split('awsajacademymath/')[1]
        c=scan(F.open(p))
        if not c: continue
        o=subprocess.run(['git','show','origin/main:'+rel],capture_output=True,cwd='/home/claude/awsajacademymath').stdout
        c0=scan(F.open(stream=o,filetype='pdf')) if o else []
        if len(c)>len(c0): print(rel[8:],len(c),len(c0),c[:3],flush=True)
