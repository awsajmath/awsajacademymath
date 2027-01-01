"""The challenge tasks: one open task for every unit (Tim, 25 Dec 2026: "Yes, make the rest", "Yes, all 83 are right").
The drawing kit and the page writer. pk.py, k.py and g1.py to g5.py hold the tasks of each grade; closed answer lists are counted
there, with asserts. build.py makes everything the site shows (lessons/challenge/). Change a task here, never in lessons/challenge/.
A task: ask + sub (the student's words), pic, slide and paper (the drawing on the board and on the page), more (Go further), say (the
sentence), then the teacher page: need, answers, count, moreA, stuck, ask2, watch, saya. The student page never says how many ways there are."""
import itertools as I, json, math, os
HERE=os.path.dirname(os.path.abspath(__file__))
F=os.path.normpath(os.path.join(HERE,'../../player/fonts'))+'/'
RED,BLUE,GREEN='#D64545','#2E6FB7','#3E8E41'
# ---------- drawing ----------
def svg(w,h,body,cls='',style=''): return f'<svg class="{cls}" style="{style}" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>'
def dots(cols,r=30,gap=8,n=5):
    s=2*r+gap; b=''.join(f'<circle cx="{r+3+i*s}" cy="{r+3}" r="{r}" fill="{cols[i] if i<len(cols) else "#fff"}" stroke="#222" stroke-width="3"/>' for i in range(n)); return svg(n*s-gap+6,2*r+6,b)
def crayon(c): return svg(92,30,f'<path d="M4 6h58v18H4z" fill="{c}" stroke="#222" stroke-width="2.5"/><path d="M62 6l18 6v6l-18 6z" fill="{c}" stroke="#222" stroke-width="2.5"/><path d="M14 6v18M52 6v18" stroke="#222" stroke-width="2"/>')
H=math.sqrt(3)/2
def pt(i,s): a=math.radians(60*i); return (s*math.cos(a),s*math.sin(a))
def poly(ps,fill,sw=3,extra=''): return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in ps)}" fill="{fill}" stroke="#222" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def hexa(parts,s=80):
    """parts = list of slice counts (3 trapezoid, 2 rhombus, 1 triangle), laid round the center"""
    b=''; i=0
    for k in parts:
        ps=[(0,0)]+[pt(i+j,s) for j in range(k+1)] if k<3 else [pt(i+j,s) for j in range(4)]
        b+=poly(ps,{3:RED,2:BLUE,1:GREEN}[k]); i+=k
    if not parts: b+=''.join(f'<path d="M0 0L{pt(j,s)[0]:.1f} {pt(j,s)[1]:.1f}" stroke="#aaa" stroke-width="2" stroke-dasharray="6 5"/>' for j in range(6))
    b+=poly([pt(j,s) for j in range(6)],'none',4)
    w,h=2*s+8,2*s*H+8; return f'<svg viewBox="{-w/2:.1f} {-h/2:.1f} {w:.1f} {h:.1f}" width="{w:.0f}" height="{h:.0f}">{b}</svg>'
def piece(k,s=62):
    ps=[(0,0)]+[pt(j,s) for j in range(k+1)] if k<3 else [pt(j,s) for j in range(4)]
    xs=[p[0] for p in ps]; ys=[p[1] for p in ps]; x,y=min(xs)-3,min(ys)-3; w,h=max(xs)-x+3,max(ys)-y+3
    return f'<svg viewBox="{x:.1f} {y:.1f} {w:.1f} {h:.1f}" width="{w:.0f}" height="{h:.0f}">{poly(ps,{3:RED,2:BLUE,1:GREEN}[k])}</svg>'
def dbox(d='',cls=''): return f'<span class="db {cls}">{d}</span>'
def num5(n='',cls=''):
    s=str(n).ljust(5); return '<span class="jb '+cls+'">'+''.join(f'<i>{c.strip()}</i>' for c in s[:2])+'</span><b class="cm">,</b><span class="jb '+cls+'">'+''.join(f'<i>{c.strip()}</i>' for c in s[2:])+'</span>'
def cards(l): return '<div class="cards">'+''.join(f'<span>{x}</span>' for x in l)+'</div>'
def note(v,c,bg): return f'<span class="note" style="color:{c};border-color:{c};background:{bg}">QR {v}</span>'
NOTES='<div class="cards">'+note(10,'#B4501E','#F5E7DF')+note(5,'#1F5AA8','#DFE9F5')+note(1,'#4B7B3F','#E8F0E4')+'</div>'
def table(head,rows,blank,cls=''):
    r=''.join('<tr>'+''.join(f'<td class="ex">{c}</td>' for c in x)+'</tr>' for x in rows)
    r+=''.join('<tr>'+''.join(f'<td>{c}</td>' for c in b)+'</tr>' for b in blank)
    return f'<table class="{cls}"><tr>'+''.join(f'<th>{h}</th>' for h in head)+f'</tr>{r}</table>'
def grid(w,h,c,rects,red=False):
    b=''.join(f'<path d="M{x*c+2} 2V{h*c+2}" stroke="#9db4cf" stroke-width="1.2"/>' for x in range(w+1))+''.join(f'<path d="M2 {y*c+2}H{w*c+2}" stroke="#9db4cf" stroke-width="1.2"/>' for y in range(h+1))
    for x,y,a,d in rects:
        k='#C62828' if red else '#1F4E8C'
        b+=f'<rect x="{x*c+2}" y="{y*c+2}" width="{a*c}" height="{d*c}" fill="{k}22" stroke="{k}" stroke-width="3.5"/>'
        b+=f'<text x="{(x+a/2)*c+2}" y="{(y+d/2)*c+2}" text-anchor="middle" dominant-baseline="central" font-size="{min(c*.78,20):.0f}" font-weight="700" fill="{k}">{a} × {d}</text>'
    return svg(w*c+4,h*c+4,b)
def line(w=640,mark=None):
    X=lambda v:40+(v-40000)/20000*(w-80); b=f'<rect x="{X(45000)}" y="34" width="{X(55000)-X(45000)}" height="22" fill="#F9E3A8"/><path d="M20 45H{w-20}" stroke="#222" stroke-width="3"/>'
    for v in range(40000,60001,1000): t=v%5000==0; b+=f'<path d="M{X(v)} {30 if t else 38}V{60 if t else 52}" stroke="#222" stroke-width="{3 if t else 1.5}"/>'
    for v in (40000,45000,50000,55000,60000): b+=f'<text x="{X(v)}" y="82" text-anchor="middle" font-size="17" font-weight="{700 if v==50000 else 400}">{v:,}</text>'
    if mark: b+=f'<path d="M{X(mark)} 28l-7-14h14z" fill="#C62828"/>'
    return svg(w,90,b)
def prism(l,w,h,c=34):
    b=''; dx,dy=c*.5,c*.34; W=l*c+w*dx+6; HH=h*c+w*dy+6; ox,oy=3,HH-3
    P=lambda x,y,z:(ox+x*c+y*dx,oy-z*c-y*dy)
    for x in range(l):
        for z in range(h): b+=poly([P(x,0,z),P(x+1,0,z),P(x+1,0,z+1),P(x,0,z+1)],'#BFD6F0',2)
        for y in range(w): b+=poly([P(x,y,h),P(x+1,y,h),P(x+1,y+1,h),P(x,y+1,h)],'#E3EEFA',2)
    for y in range(w):
        for z in range(h): b+=poly([P(l,y,z),P(l,y+1,z),P(l,y+1,z+1),P(l,y,z+1)],'#8FB4DE',2)
    return svg(round(W),round(HH),b)
def ten12():
    b=''
    for i in range(20):
        x,y=(i%10)//1,0
    for f in range(2):
        for i in range(10):
            x,y=(i%5)*30+2,(i//5)*30+2+f*72; on=f*10+i<12
            b+=f'<rect x="{x}" y="{y}" width="30" height="30" fill="#fff" stroke="#222" stroke-width="2"/>'+(f'<circle cx="{x+15}" cy="{y+15}" r="10" fill="#1F4E8C"/>' if on else '')
    return svg(154,136,b)
eq=lambda c,cls='',t=12:'<div class="eq">'+'<b>+</b>'.join(dbox(x,cls) for x in c)+f'<b>= {t}</b></div>'
def frow(c,n=(None,None),r=30,cls=''):
    return f'<div class="frow">{dots(c,r)}<span class="pair">{dbox("" if n[0] is None else n[0],"red1 "+cls)}<b>and</b>{dbox("" if n[1] is None else n[1],"blue1 "+cls)}</span></div>'
R=lambda a,b:[RED]*a+[BLUE]*b

# ---------- more shapes for the full set ----------
T=[]
def add(**k): T.append(k)
def tb(head,ex,n,m,blank=None,cls=''):
    """the same table for the slide (n empty rows) and the paper (m empty rows)"""
    b=blank or ['']*len(head); return dict(slide=table(head,[ex] if ex else [],[b]*n,cls),paper=table(head,[ex] if ex else [],[b]*m,cls))
def ans(head,rows,cls=''): return table(head,[],rows,'red '+cls)
def fr(a='',b='',cls=''): return f'<span class="fr {cls}"><i>{a}</i><i>{b}</i></span>'
def lst(xs,cols=4): return f'<div class="lst" style="grid-template-columns:repeat({cols},auto)">'+''.join(f'<span>{x}</span>' for x in xs)+'</div>'
def nline(a,b,step,big,w=640,hi=None,labels=None,fmt=str,bold=None,hops=None):
    n=round((b-a)/step); X=lambda v:36+(v-a)/(b-a)*(w-72); top=46 if hops else 12; h=top+58; y=top+20; o=''
    if hi: o+=f'<rect x="{X(hi[0]):.1f}" y="{y-11}" width="{X(hi[1])-X(hi[0]):.1f}" height="22" fill="#F9E3A8"/>'
    o+=f'<path d="M16 {y}H{w-16}" stroke="#222" stroke-width="3"/>'
    for i in range(n+1):
        v=a+i*step; t=i%big==0; o+=f'<path d="M{X(v):.1f} {y-(15 if t else 8)}V{y+(15 if t else 8)}" stroke="#222" stroke-width="{3 if t else 1.5}"/>'
        if t: o+=f'<text x="{X(v):.1f}" y="{y+36}" text-anchor="middle" font-size="18" font-weight="{700 if v==bold else 400}">{fmt(v)}</text>'
    for p,q in (hops or []): m=(X(p)+X(q))/2; o+=f'<path d="M{X(p)+2:.1f} {y-17}Q{m:.1f} {y-52} {X(q)-2:.1f} {y-17}" fill="none" stroke="#1F4E8C" stroke-width="3"/>'
    return svg(w,h,o)
def clock(h,m,s=130,cls='#1F4E8C'):
    c=s/2; R=c-4; p=lambda a,r:(c+r*math.sin(math.radians(a)),c-r*math.cos(math.radians(a))); o=f'<circle cx="{c}" cy="{c}" r="{R}" fill="#fff" stroke="#222" stroke-width="4"/>'
    for i in range(60): (x,y),(u,v)=p(i*6,R-2),p(i*6,R-(9 if i%5==0 else 5)); o+=f'<path d="M{x:.1f} {y:.1f}L{u:.1f} {v:.1f}" stroke="#222" stroke-width="{2.4 if i%5==0 else 1}"/>'
    for i in range(1,13): x,y=p(i*30,R-21); o+=f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" dominant-baseline="central" font-size="{s*.115:.0f}" font-weight="700">{i}</text>'
    if h is not None:
        for a,r,w,k in((h%12*30+m/2,R*.48,6,'#222'),(m*6,R*.72,4,cls)): x,y=p(a,r); o+=f'<path d="M{c} {c}L{x:.1f} {y:.1f}" stroke="{k}" stroke-width="{w}" stroke-linecap="round"/>'
        o+=f'<circle cx="{c}" cy="{c}" r="5" fill="#222"/>'
    return svg(s,s,o)
def bar(n,cols,w=420,h=40,lab=''):
    """a bar in n equal parts; cols = a color for each part from the left"""
    c=w/n; o=''.join(f'<rect x="{2+i*c:.1f}" y="2" width="{c:.1f}" height="{h}" fill="{cols[i] if i<len(cols) else "#fff"}" stroke="#222" stroke-width="2.5"/>'+(f'<text x="{2+(i+.5)*c:.1f}" y="{h/2+3}" text-anchor="middle" dominant-baseline="central" font-size="15" font-weight="700">{lab}</text>' if lab else '') for i in range(n)); return svg(w+4,h+4,o)
def dotgrid(w,h,c,shapes=(),k='#1F4E8C'):
    P=lambda x,y:(x*c+12,y*c+12); o=''.join(poly([P(*p) for p in s],k+'22',3.5).replace('stroke="#222"',f'stroke="{k}"') for s in shapes)
    o+=''.join(f'<circle cx="{P(x,y)[0]}" cy="{P(x,y)[1]}" r="3.4" fill="#555"/>' for x in range(w+1) for y in range(h+1)); return svg(w*c+24,h*c+24,o)
def cells(w,h,c,on=(),k='#7FB0E3',axis=None):
    o=''.join(f'<rect x="{x*c+2}" y="{y*c+2}" width="{c}" height="{c}" fill="{k if (x,y) in on else "#fff"}" stroke="#8aa4c2" stroke-width="1.5"/>' for x in range(w) for y in range(h))
    if axis is not None: o+=f'<path d="M{axis*c+2} -2V{h*c+6}" stroke="#C62828" stroke-width="4" stroke-dasharray="10 7"/>'
    return svg(w*c+4,h*c+4,o)
def coord(n,c,rects=(),k='#1F4E8C',pts=()):
    o=''; X=lambda v:34+v*c; Y=lambda v:14+(n-v)*c
    for i in range(n+1): o+=f'<path d="M{X(i)} {Y(0)}V{Y(n)}M{X(0)} {Y(i)}H{X(n)}" stroke="{"#222" if i==0 else "#b9c8da"}" stroke-width="{3 if i==0 else 1.2}"/><text x="{X(i)}" y="{Y(0)+20}" text-anchor="middle" font-size="14">{i}</text>'+(f'<text x="{X(0)-9}" y="{Y(i)+5}" text-anchor="end" font-size="14">{i}</text>' if i else '')
    for x,y,a,b in rects: o+=f'<rect x="{X(x)}" y="{Y(y+b)}" width="{a*c}" height="{b*c}" fill="{k}22" stroke="{k}" stroke-width="3.5"/>'
    for x,y in pts: o+=f'<circle cx="{X(x)}" cy="{Y(y)}" r="6" fill="#C62828"/>'
    return svg(n*c+50,n*c+40,o)
def bargraph(vals,names,top,step,w=300,h=210,k='#7FB0E3'):
    o=''; Y=lambda v:10+(1-v/top)*(h-20); x0=44; cw=(w-x0-6)/len(names)
    for v in range(0,top+1,step): o+=f'<path d="M{x0} {Y(v):.1f}H{w-4}" stroke="{"#222" if v==0 else "#b9c8da"}" stroke-width="{3 if v==0 else 1.3}"/><text x="{x0-8}" y="{Y(v)+5:.1f}" text-anchor="end" font-size="14">{v}</text>'
    for i,n in enumerate(names):
        if vals and vals[i]: o+=f'<rect x="{x0+i*cw+cw*.2:.1f}" y="{Y(vals[i]):.1f}" width="{cw*.6:.1f}" height="{Y(0)-Y(vals[i]):.1f}" fill="{k}" stroke="#222" stroke-width="2"/>'
        o+=f'<text x="{x0+(i+.5)*cw:.1f}" y="{h+9}" text-anchor="middle" font-size="15" font-weight="700">{n}</text>'
    o+=f'<path d="M{x0} 6V{Y(0)}" stroke="#222" stroke-width="3"/>'; return svg(w,h+16,o)
def side(*x): return '<div class="side">'+''.join(x)+'</div>'
def label(x,t): return f'<div class="lab">{x}<b>{t}</b></div>'
def blankline(n=1,w=''): return ''.join(f'<span class="ln {w}"></span>' for _ in range(n))
# ---------- pages ----------

css=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'style.css')).read().replace('FONTS',F)
stdt=lambda t:('Nearest standard ' if t['near'] else 'Standard ')+t['std']
def slide(t):
    sub=f'<div class="sub">{t["sub"]}</div>' if t.get('sub') else ''
    return f'<section class="slide {t["cls"]}" id="s-{t["id"]}"><div class="bar"><b>Challenge</b><span>{t["unit"]} · {t["g"]}<em class="st">{t["std"]}</em></span></div><div class="in"><h1><i>1</i><span>{t["ask"]}{sub}</span></h1><div class="big">{t["pic"]}<div class="work">{t["slide"]}</div></div></div><div class="foot"><div class="more"><b>Go further</b> {t["more"]}</div><div class="say"><b>Say</b> {t["say"]}</div></div></section>'
def paper(t):
    sub=f'<div class="sub">{t["sub"]}</div>' if t.get('sub') else ''
    return f'''<section class="page {t["cls"]}" id="p-{t["id"]}"><div class="top"><span>Name <u></u></span><span>Date <u class="d"></u></span></div><div class="bar"><b>Challenge</b><span>{t["unit"]} · {t["g"]}</span></div>
<h1><i>1</i><span>{t["ask"]}{sub}</span></h1>{t["pic"]}<div class="work">{t["paper"]}</div><div class="fur"><h2><i>2</i><span><em>Go further</em> {t["more"]}</span></h2>{t["moreP"]}</div><div class="say"><b>Say</b> {t["say"]}</div><div class="pf"><span>{t["g"]} · {t["unit"]} · Challenge</span><b>{stdt(t)}</b><span>© 2027 Cultivating the Digital</span></div></section>'''
def guide(t):
    row=lambda h,x:f'<div class="gr"><b>{h}</b><div>{x}</div></div>'
    return f'''<section class="page guide {t["cls"]}" id="t-{t["id"]}"><div class="bar tb"><b>Teacher answer guide</b><span>{t["unit"]} · {t["g"]}</span></div><div class="q"><i>1</i> {t["ask"]} {t.get("sub","")}</div>
{row("You need",t["need"])}<div class="ans"><h3>{'Some answers' if 'any' in t['count'][:14] else 'All the answers'} <small>{t["count"]}</small></h3>{t["answers"]}</div>
<div class="ans"><h3>Go further <small>{t["more"]}</small></h3><p class="r">{t["moreA"]}</p></div>
{row("If a student is stuck",t["stuck"])}{row("Ask",t["ask2"])}{row("Watch for",t["watch"])}{row("A strong sentence",t["saya"])}
{row("When to use it","Early finishers can come back to it for several days. The whole class can do it in pairs at the end of the unit.")}
<div class="pf"><span>{t["g"]} · {t["unit"]} · Challenge · Teacher page</span><b>{stdt(t)}</b><span>© 2027 Cultivating the Digital</span></div></section>'''
doc=lambda b:f'<!DOCTYPE html><meta charset="utf-8"><style>{css}</style><body>{b}'
ln=lambda h:h.replace('____','<u class="bl"></u>')

FIT="""<script>document.fonts.ready.then(()=>{document.querySelectorAll('.slide').forEach(s=>{const b=s.querySelector('.big'),k=[...b.children].filter(c=>c.offsetHeight||c.getBoundingClientRect().height);b.style.zoom=1;
 for(let z=1.6;z>.5;z-=.03){b.style.zoom=z;if(b.scrollHeight<=b.clientHeight+1&&b.scrollWidth<=b.clientWidth+1&&[...b.querySelectorAll('.side,.cards,table,svg')].every(e=>{const r=e.getBoundingClientRect(),q=b.getBoundingClientRect();return r.left>=q.left-1&&r.right<=q.right+1&&r.bottom<=q.bottom+1&&r.top>=q.top-1}))break}});
 document.querySelectorAll('.page:not(.guide)').forEach(s=>{const b=s.querySelector('.work');for(let z=1.3;z>.5;z-=.03){b.style.zoom=z;const q=b.getBoundingClientRect(),k=[...b.children].map(c=>c.getBoundingClientRect());const h=k.reduce((a,r)=>a+r.height,0)+(k.length+1)*8;if(h<=q.height&&[...b.querySelectorAll('*')].every(e=>{const r=e.getBoundingClientRect();return r.right<=q.right+1&&r.left>=q.left-1}))break}});
 document.body.dataset.ready=1})</script>"""
def write(name):
    """the slides and the papers of one grade, as web pages in build/ (not in git); render.js makes the site's files from them"""
    B=os.path.join(HERE,'build'); os.makedirs(B,exist_ok=True)
    open(os.path.join(B,name+'-slides.html'),'w',encoding='utf-8').write(ln(doc(''.join(map(slide,T))))+FIT); open(os.path.join(B,name+'-papers.html'),'w',encoding='utf-8').write(ln(doc(''.join(paper(t)+guide(t) for t in T)))+FIT)
    json.dump([{k:t[k] for k in ('id','unit','g','std','near','ask')}|{'sub':t.get('sub','')}|{k:t[k] for k in ('say','need','stuck','ask2','watch','more')} for t in T],open(os.path.join(B,name+'.json'),'w',encoding='utf-8'),ensure_ascii=False)
