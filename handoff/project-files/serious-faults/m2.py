import sys,json; sys.path.insert(0,'/tmp/w'); from lib2 import *
mk=lambda o:o.get('marks') or []
def put(o,m=None,crop=0,h=0):
    if m is not None: o['marks']=m
    if crop is None: o.pop('crop',None)
    elif crop: o['crop']=crop
    if h: o['h']=h
    return o
def table(T):  # ring by ring: old mark -> new mark
    def f(p,i,j,o):
        if 'marks' in o: o['marks']=[T.get(json.dumps(q[:5]),q) if q[0]=='ring' else q for q in o['marks']]
        return o
    return f
# coins
ed('g1-count-money-pence-us-dollars-cents:exit-1',lambda p,i,j,o:put(o,[["ring",24,39,36,28],["ring",120,31,32,38]]) if mk(o) else o)
# jug
def f(p,i,j,o):
    m=[]
    for q in mk(o):
        if q[0]=='ring': m.append(["ring",244,167,222,26] if q[2]>100 else ["ring",158,10,160,34])
        else: m.append(["path","M400,179.8 L414,179.8 L414,27 L400,27","r"])
    return put(o,m,[120,-4,410,274]) if mk(o) else o
ed('g2-equivalent-capacities-and-volumes-litres-and-millilitres:wedo-0',f)
# grid 8 by 7
c=48.25
def f(p,i,j,o):
    if not mk(o): return o
    X=3+4*c; w=4*c; box=lambda x,n,r,col:["path",f"M{x} 3h{n*c}v{r*c}h-{n*c}z",col]; cx=X+w/2
    if i==0: return put(o,[["fill",X,3,w,c,"y"]]+[["t",X+c*(k+.5),27,str(k+1),"k",30] for k in range(4)]+[box(X,4,1,"b")])
    if i==1: return put(o,[["fill",X,3,w,3*c,"y"],box(X,4,3,"b")]+[["t",cx,3+c*(k+.5),"4","k",30] for k in range(3)])
    if i==2: return put(o,[["fill",X,3,w,3*c,"y"],box(X,4,3,"b"),["t",cx,3+1.5*c,"12","k",30]])
    return put(o,[["fill",3,3,3*c,3*c,"y"],box(3,3,3,"r"),["t",3+1.5*c,3+1.5*c,"3 rows of 3","k",24],["fill",X,3,w,3*c,"y"],box(X,4,3,"b"),["t",cx,3+1.5*c,"3 rows of 4","k",24]])
ed('g2-partition-a-rectangle-into-rows-and-columns-of-squares:youdo-8',f)
# three sets of money
def f(p,i,j,o):
    if 'crop' not in o: return o
    C={(0,664):[0,0,440,179],(682,664):[462,0,232,179],(682,360):[462,0,232,179],(394,264):[270,0,154,179],(0,364):[0,0,232,179]}[(o['crop'][0],o['crop'][2])]
    return put(o,[["path",rr(4,2,222,172),"b"]] if mk(o) else None,C)
ed('g2-pounds-and-pence-us-dollars-cents:youdo-5',f)
# the missing side: the ? is under the step now
for q in('ido-1','youdo-1','youdo-5','youdo-7'):
    def f(p,i,j,o):
        for m in mk(o):
            if m[0]=='ring' and m[2]==106: m[1]={'ido-1':290,'youdo-1':401,'youdo-5':375.7,'youdo-7':428.5}[q]; m[2]=160
            if m[0]=='ring' and m[2]==6: m[1]=207
        return o
    ed('g3-find-missing-lengths-in-rectilinear-shapes:'+q,f)
# tenths
T={(5,2):["ring",30,26,80,112],(104,2):["ring",168,26,80,112],(16,8):["ring",47,28,46,42],(115,8):["ring",185,28,46,42],(203,28):["ring",299,2,104,146],(134,132):["ring",578,2,104,146],(207,132):["ring",717,2,104,146]}
def f(p,i,j,o):
    if not mk(o): return o
    if mk(o)[0][0]=='fill': return put(o,[["t",351,76,"4/10","b",40],["t",630,76,"6/10","b",40],["t",769,76,"7/10","b",40]])
    return put(o,[T[(m[1],m[2])] for m in mk(o)])
ed('g3-tenths-as-fractions:youdo-3',f)
# six frames of hundreds
def f(p,i,j,o):
    m=[]
    for q in mk(o):
        x=(q[1]>138)*240; r=round((q[2]-(1 if q[0]=='ring' else 14 if q[0]=='fill' else 28))/64); y=82*r
        m.append(["ring",2+x,2+y,172,76] if q[0]=='ring' else ["fill",60+x,24+y,56,32,"w"] if q[0]=='fill' else ["t",88+x,40+y,q[3],q[4],q[5]])
    return put(o,m)
ed('g3-thousands:youdo-9',f)
# cartons
def f(p,i,j,o):
    c=o.get('crop')
    if not c: return put(o,[["path","M3,40 H276 V199 H3 Z","r"]])
    if c[0]==52: return put(o,None,[0,36,84,166])
    if c[0]==0: return put(o,[["t",551.4,119,"6","b",40]],[297,86,413,66])
    return put(o,None,[0,36,282,166])
ed('g4-customary-capacity-cups-pints-quarts-and-gallons:wedo-3',f)
# patterns: 7 boxes
def g(last):
    def f(p,i,j,o):
        o['crop']=[-4,0,534,124]
        for m in mk(o):
            if m[0]=='t' : m[2]=85
        if p=='write' and i==3 or p=='write' and i==2: o['marks']=mk(o)+[["t",491,85,last,"b",34]]
        return o
    return f
ed('g4-follow-a-given-rule-to-extend-a-number-pattern:youdo-12',g('42')); ed('g4-follow-a-given-rule-to-extend-a-number-pattern:youdo-7',g('31'))
# line plots: only the table moved
for q,dx in(('exit-0',175),('ido-0',194),('youdo-3',190)):
    def f(p,i,j,o):
        if o.get('crop') and o['crop'][0]<300:
            o['crop']={175:[340,0,230,216],194:[374,8,240,210],190:[366,8,248,210]}[dx]
            if mk(o): o['marks']=[aff(1,dx,1,0)(m) for m in mk(o)]
        return o
    ed('g4-line-plots-with-fractions:'+q,f)
# long multiplication: 64 wide columns, digits written as the steps go
cx=lambda k:82+64*k
D1=lambda k,d,c='k':["t",cx(k),193,d,c,34]; C1=lambda k,d:["t",cx(k),238,d,"k",22]
col=lambda k,n=1:["ring",52+64*k,2,64*n-4,158]; ans=lambda k:["ring",54+64*k,164,56,57]; car=lambda k:["ring",54+64*k,225,56,26]; Q=lambda k:["t",cx(k),193,"?","r",34]
S={0:[],1:[col(3),Q(3)],2:[D1(3,'2'),C1(2,'1'),ans(3),car(2)],3:[D1(3,'2'),C1(2,'1'),col(2),Q(2)],4:[D1(3,'2'),C1(2,'1'),D1(2,'4'),ans(2)],5:[D1(3,'2'),C1(2,'1'),D1(2,'4'),col(0,2),Q(0),Q(1)]}
M='g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number:'
own=lambda m:{"k":"own","marks":m}
b1=S[2][:2]; b2=b1+[D1(2,'4')]; b3=b2+[D1(1,'3')]; b4=b3+[D1(0,'6')]
ed(M+'ido-1',lambda p,i,j,o:put(o,S[i]),[own(b1+[col(3)]),own(b2+[col(2)]),own(b3+[col(1)]),own(b4+[col(0)]),own(b4)])
a0=[D1(4,'0'),C1(3,'2')]; a1=a0+[D1(3,'2')]; a2=a1+[D1(2,'5'),C1(1,'2')]
S2={0:[],1:[col(4),Q(4)],2:a0+[col(3),Q(3)],3:a1+[col(2),Q(2)],4:a2+[ans(2),car(1)],5:a2+[col(1),Q(1)],6:a2+[Q(0),Q(1)]}
c1=a2+[["t",cx(1),193,"7","k",34],["t",cx(0),193,"1","k",34]]
ed(M+'ido-2',lambda p,i,j,o:put(o,S2[i]),[own([]),own(a0+[col(4)]),own(a1+[col(3)]),own(a2+[col(2)]),own(c1+[col(1)]),own(c1)])
# time lines: a table stands on the left now
J1=["t",454,34,"23 min","b",28]; J2=["t",734,34,"35 min","b",28]; q1=["t",454,34,"?","r",28]; q2=["t",734,34,"?","r",28]; r1=["ring",392,12,124,46]; r2=["ring",672,12,124,46]
S3={0:[q1,q2,["ring",296,135.6,92,42],["ring",856,135.6,92,42]],1:[q1,q2,r1],2:[J1,q2,r1],3:[J1,q2,r2],4:[J1,J2,r2],5:[J1,J2]}
ed('g4-read-and-interpret-timetables:ido-2',lambda p,i,j,o:put(o,S3[i]))
ed('g4-read-and-interpret-timetables:wedo-2',lambda p,i,j,o:put(o,[aff(1,284,1,0)(m) for m in mk(o)]))
# thousandths: the first box is drawn big on the right
W=[-6,24,320,320]; B=[352,62,236,220]
S4={('make',0):([["path","M4,34 h30 v300 h-30 Z","r"]],W,0),('make',1):([["path","M4,34 h30 v30 h-30 Z","r"]],W,0),('make',2):([["path","M370,74 h20 v200 h-20 Z","r"]],B,0),('make',3):([],B,200),
 ('see',0):([["ring",-2,28,42,42]],W,0),('see',1):([["path","M4,34 h30 v30 h-30 Z","r"],["path","M370,74 h200 v200 h-200 Z","r"]],[-6,24,606,320],0),('see',2):([["path","M4,34 h30 v300 h-30 Z","r"],["t",60,184,"?","r",30]],W,330),
 ('see',3):([["path","M4,34 h300 v300 h-300 Z","r"]],W,280),('see',4):([["path","M4,34 h300 v300 h-300 Z","r"]],W,280),('see',5):([],B,230)}
ed('g4-thousandths-as-fractions:ido-0',lambda p,i,j,o:put(o,*S4[(p,i)]))
# isosceles triangle
A=aff(520/460,24-121.4*520/460,309.9/274.1,24-8*309.9/274.1)
def f(p,i,j,o):
    m=[]
    for q in mk(o):
        if q[0]=='line' and q[1]==q[3]:
            if q[2]==8: continue
            m.append(["line",284,106,284,332,"r"])
        elif q[0]=='t' and q[3]=='50°': m.append(["t",446,297,"50°","r",28])
        elif q[0]=='t': m.append(["t",284,170,q[3],q[4],q[5]])
        else: m.append(A(q))
    return put(o,m)
ed('g5-angles-in-a-triangle-special-cases:wedo-2',f)
# parallelograms: x0,x1 the base; tl the top left; xh the height; yb the base line; hx,hy base label; ly the height label; sx,sy the slant label; H the height of the picture
G={'ido-1':(80,300.2,259.8,280,197.5,190.1,155.9,109.6,115.6,244),'ido-2':(14,186.5,117.5,152,244,100.2,0,0,138.8,290),'wedo-1':(80,370.9,189.1,239.1,159.5,225.5,120.5,90.5,96.5,205),'wedo-2':(80,372.3,187.7,237.7,176.4,226.1,119.9,99,105,222),
 'youdo-1':(14,332.2,95.8,145.8,195.8,173.1,0,0,114.7,242),'youdo-3':(80,364,196,246,132.4,222,124,77,83,178),'youdo-4':(14,267.3,99.5,149.5,204,140.7,0,0,118.8,250)}
for q,(x0,x1,tl,xh,yb,hx,sx,sy,ly,H) in G.items():
    b=x1-x0; R=lambda z:round(z,1)
    base=["line",x0,yb,x1,yb,"r"]; ht=["line",xh,yb,xh,14,"r"]; rb=["ring",R(hx-46),R(yb+9),92,34 if H-yb>45.5 else H-yb-12]; rh=["ring",xh+6,ly-29,82,40]; xs=["x",sx-66,sy-25,68,30]
    move=[["path",f"M{x0},{yb} L{xh},{yb} L{xh},14 L{tl},14 Z","o"],["path",f"M{x1},{yb} L{R(xh+b)},{yb} L{R(xh+b)},14 L{R(tl+b)},14 Z","o"],["path",f"M{xh},{yb} L{R(xh+b)},{yb} L{R(xh+b)},14 L{xh},14 Z","r"],["arrow",R((x0+2*xh)/3),R(yb-24),R((x0+2*xh)/3+b),R(yb-24),"o"]]
    def f(p,i,j,o):
        if q=='wedo-2':
            m=[]
            for z in mk(o):
                if z[0]=='ring': m.append(["ring",xh-6,yb-26,32,34] if z[1]==286 else rb if z[1]==264 else ["ring",sx-66,sy-29,78,40] if z[1]==104 else rh if z[1]==296 else ["ring",67,228,360,50])
                elif z[0]=='t': m.append(["t",247,253,z[3],"k",30])
                else: m.append(ht)
            return put(o,m,[0,0,494,222 if o['crop'][3]==224 else 284])
        m=[]
        for z in mk(o):
            if z[0]=='line': m.append(base if z[2]==z[4] else ht)
            elif z[0]=='ring': m.append(rb if z[2]==184 else rh)
            elif z[0]=='x': m.append(xs)
            elif z[0]=='t': m.append(["t",*{"ido-2":(268,196),"youdo-4":(228,64)}.get(q,(R(xh+b/2+10),60)),z[3],"r",26])
        if o.get('crop'): return put(o,move+m,[0,0,max(R(xh+b+14),494 if x0==80 else 0),H])
        return put(o,m if 'marks' in o else None)
    ed('g5-area-of-a-parallelogram:'+q,f)
# triangles: x0,x1 base; xh height; yb; slant label centre; picture width and height
G={'ido-1':(14,346.5,134.1,204,281.5,362,250),'wedo-3':(14,299,26.1,204,209.9,315,250),'youdo-2':(14,414,214,164,354,430,210),'youdo-3':(14,414,250.7,180.7,368.7,430,227)}
SL={'ido-1':80.8,'wedo-3':80.8,'youdo-2':68.8,'youdo-3':73.8}
for q,(x0,x1,xh,yb,sx,Wd,H) in G.items():
    corner=["ring",xh-6,yb-24,30,32]
    def f(p,i,j,o):
        m=[]; up=False
        for z in mk(o):
            t=z[0]
            if q=='ido-1' and t=='ring': m.append(corner if z[1]==230 else ["ring",138,211,84,36] if z[1]==154 else ["ring",256 if False else sx-42,52,84,40] if z[1]==276 else ["ring",52,139,78,40] if z[1]==164 else ["ring",10,254,342,38])
            elif q=='ido-1' and t=='t': m.append(["t",181,274,z[3],"k",24])
            elif t=='ring': m.append(corner)
            elif t=='line': m.append(["line",x0,yb,x1,yb,z[5]] if z[2]==z[4] else ["line",xh,yb,xh,14,z[5]])
            elif t=='x': m.append(["x",sx-34,SL[q]-25,68,30])
            elif t=='path': m.append(["path",f"M{x0},{yb} L{x1},{yb} L{x1},14 L{x0},14 Z","b"])
            elif t=='t': m.append(["t",(x0+x1)/2,-12,z[3],z[4],z[5]]); up=True
        if q=='ido-1': o['crop']=[0,0,362,298 if any(z[0]=='t' for z in m) else 250]
        if up: o['crop']=[0,-34,Wd,H+34]
        return put(o,m)
    ed('g5-area-of-any-triangle:'+q,f)
# powers of 10: the three in one row
bx=[(191,'2',125,'10 × 10'),(546,'3',470,'10 × 10 × 10'),(831,'1',778,'10')]
def f(p,i,j,o):
    if p=='see': return put(o,[["ring",bx[[139,169,120].index(z[1])][0]-2,9,54,54] for z in mk(o)],[0,0,890,105],0)
    n=min(i,2)+1; return put(o,[y for x,d,t,w in bx[:n] for y in(["t",x+25,37,d,"b",26],["t",t,136,w,"k",22])],[0,0,890,170])
ed('g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern:wedo-0',f)
# 3 1/5: the boxes of the two number sentences
P={(220.3,28.5):(334.8,102.5),(360.4,28.5):(474.9,102.5),(69.4,141.5):(183.9,212.5),(209.4,141.5):(324,212.5),(314,166):(429.2,237.4),(376,141.5):(489.6,212.5),(197,5):(307,78),(186,118):(296,188)}
def f(p,i,j,o):
    m=[]
    for z in mk(o):
        x,y=P[(z[1],z[2])]; m.append(["ring",x,y,55,49] if z[0]=='ring' else ["t",x,y]+z[3:])
    return put(o,m,[110,72,420,222],190) if m else o
ed('g5-subtract-mixed-numbers:wedo-2',f)
# bags
def f(p,i,j,o):
    if i==0 and p=='see': return put(o,None,None)
    if mk(o): return put(o,[["t",174+130*k,212,'10 20 30 40 ?'.split()[k],"b",26] for k in range(5)],[104,40,660,196])
    return o
ed('k-count-in-10s:youdo-6',f)
# cups: both rows are in one picture now
for q,n,x0,cq,(px,p1,p2),vb in(('ido-1',3,110,138,(22,48,136),[0,-5.9,380,181.9]),('wedo-2',4,156,184,(38,42,130),[0,0,520,176]),('youdo-9',5,146,174,(41,48,136),[0,-6.6,604,182.6])):
    xs=[x0+94*k for k in range(n)]
    L=[["t",px,p1,"1","k",30]]; L2=L+[["t",px,p2,"2","k",30]]
    hide=[["fill",cq-24,104,48,64,"w"]]
    row=lambda y,c:["path",f"M{x0-8} {y}H{xs[-1]+82}V{y+72}H{x0-8}Z",c]
    cup=lambda x:[["fill",x+1,120,54,48,"b"],["path",f"M{x} 113V169H{x+56}V113M{x+56} 126Q{x+78} 126 {x+75} 140Q{x+72} 152 {x+56} 150","k"]]
    cups=hide+[y for x in xs for y in cup(x)]
    cube=lambda x,y:[["fill",x+15,y,26,26,"y"],["fill",x+15,y,26,26,"y"],["path",f"M{x+15} {y}h26v26h-26Z","k"]]
    num=lambda x,y,t,c="k",z=30:["t",x+28,y,str(t),c,z]
    st1=L+[row(16,"b")]; st2=L2+cups+[row(104,"b")]
    cnt=lambda last:L2+cups+[num(xs[-1],54,n)]+[num(x,142,n+k+1) for k,x in enumerate(xs[:-1])]+[num(xs[-1],142,*last)]
    def f(p,i,j,o):
        if j: return None
        k={'make':[L,L2+cups,L2+cups+[z for x in xs for y in(40,128) for z in cube(x,y)]],'see':[None,st1,st2,cnt(("?",)),None],'write':[st1,st2,cnt(("?",)),cnt((2*n,"b"))]}[p][i]
        o.pop('h',None); o.pop('marks',None)
        if (p,i) in(('see',4),('write',3)): o['h']=190
        return put(o,k)
    ed('k-measure-capacity:'+q,f)
# shapes put together, on the outline
C='pk-compose-shapes:'
hx=lambda s:s.replace
def f(p,i,j,o):
    top=["paint","M380 82.5L552 82.5L509 8L423 8Z","r",1]; bot=["paint","M380 82.5L552 82.5L509 157L423 157Z","r",1]
    return put(o,[[],[top],[top,bot,["t",466,48,"1","k",30],["t",466,118,"?","k",30]],[top,bot,["t",466,48,"1","k",30],["t",466,118,"2","b",38]]][i],[-6,-6,570,178])
ed(C+'wedo-2',f)
for q in('ido-0','ido-1','wedo-0'): ed(C+q,lambda p,i,j,o:put(o,[aff(1,414,1,0)(m) for m in mk(o)],[-6,-6,682,236]))
def f(p,i,j,o):
    k=252/285; T=aff(k,400-8*k,(226.2-8)/246.8,8-8*(226.2-8)/246.8)
    hexa=T(["paint","M55.5 172.5L103 254.8L198 254.8L245.5 172.5L198 90.3L103 90.3Z","y",1]); g=[T(["paint",d,"g",1]) for d in("M8 254.8L103 254.8L55.5 172.5Z","M198 254.8L293 254.8L245.5 172.5Z","M103 90.3L198 90.3L150.5 8Z")]
    return put(o,[[],[hexa],[hexa]+g+[T(m) for m in mk(o)],[hexa]+g+[T(m) for m in mk(o)]][i],[-6,-6,682,250])
ed(C+'wedo-1',f)
# stick, stone, stone
gx=[8,280,552]
def grp(g): 
    x=gx[g]; st=[["paint",f"M{x+32} 188h10v46h-10Z","o",1]]
    for d in(84,168): st.append(["paint",f"M{x+d+17} 214C{x+d+14} 198 {x+d+30} 194 {x+d+42} 196C{x+d+58} 198 {x+d+62} 212 {x+d+56} 224C{x+d+46} 232 {x+d+20} 230 {x+d+17} 214Z","w",1])
    return st
rg=lambda g,c:["path",rr(gx[g]-4,176,250,70),c]; qm=lambda g:["t",gx[g]+121,211,"?","k",34]
ed('pk-create-own-pattern-rules:ido-1',lambda p,i,j,o:put(o,[grp(0)+[rg(0,"y"),qm(1),qm(2)],grp(0)+grp(1)+[rg(0,"y"),rg(1,"y"),qm(2)],grp(0)+grp(1)+grp(2)+[rg(k,"b") for k in(0,1,2)]][i],[-2,0,808,262]))
# 9 and 10: only the domino changed
def dom(lim,dots,cd,crop,n):
    def f(p,i,j,o):
        if j==0: return o
        m=[z for z in mk(o) if not(z[0]=='t' and z[1]>lim) and not(z[0] in('paint','path') and float(re.match(r'M([\d.]+)',z[1])[1])>lim)]
        if i:
            for k,(x,y) in enumerate(dots):
                if i==1 and k==n-1: m.append(["t",x,y,"?","k",24]); continue
                m+=[["paint",f"M{x-9} {y}a9 9 0 1 0 18 0a9 9 0 1 0 -18 0Z","y",1],["t",x,y,str(k+1),"b" if k==n-1 else "k",20]]
            if i==2: m.append(["path",rr(*cd),"b"])
        return put(o,m if 'marks' in o else None,crop)
    return f
ed('pk-find-9-and-10:wedo-1',dom(735,[(773,42.5),(817,42.5),(773,90.5),(817,90.5),(855,42.5),(899,42.5),(877,66.5),(855,90.5),(899,90.5)],(743,12.5,186,108),[514,-6,420,142],9))
ed('pk-find-9-and-10:wedo-2',dom(745,[(783,42.5),(827,42.5),(805,66.5),(783,90.5),(827,90.5),(865,42.5),(909,42.5),(887,66.5),(865,90.5),(909,90.5)],(753,12.5,186,108),[468,-6,478,142],10))
# the boat
nx=[387,453,519,585,651]; T3=lambda L,y=82:[["t",x,y,str(k+1),"k",30] for k,x in enumerate(L)]
three=["path",rr(357,6,192,58),"y"]
ed('pk-how-many-did-i-add:wedo-3',lambda p,i,j,o:put(o,[T3([52,118,184]),[three]+T3(nx[:3]),[three]+T3(nx[3:4])+[["t",651,82,"?","k",30]],T3(nx[3:4])+[["t",651,82,"2","b",34],["path",rr(555,6,126,94),"b"]]][i],[-4,-4,720,168]))
# the house
def f(p,i,j,o):
    m=[aff(1,-44.1,1,40)(z) for z in mk(o) if not(z[0]=='path' and z[1].startswith(('M179','M17.0')))]
    if i==3: m+=[["path",rr(413,8,118,116),"b"],["path",rr(252,138,197,118),"b"]]
    return put(o,m,[0,0,640,262])
ed('pk-manipulate-shapes:youdo-2',f)
# the woven band
ed('pk-patterns-in-the-environment:wedo-1',lambda p,i,j,o:put(o,[None,[["oval",x-33,22,66,78] for x in(41,248,455)],[["path",rr(7,18,203,84),"b"],["path",rr(214,18,203,84),"y"],["path",rr(421,18,203,84),"y"]]][i],[-6,-4,652,126]))
# dominoes
N=[["t",x,146,d,"k",38] for x,d in((60,'2'),(170,'3'),(309,'4'),(419,'4'),(558,'1'),(668,'5'))]
ed('pk-play-with-and-build-doubles:youdo-1',lambda p,i,j,o:put(o,[None,N,N+[["path",rr(250,2,228,118),"b"]]][i],[-4,-4,736,176]))
# monkeys, five frames and boxes
mx=[32,73,114,155,196]; my=[36,120]
def f(p,i,j,o):
    num=lambda r,n,last=None:[["t",mx[k],my[r],str(k+1),"k",24] for k in range(n)]+([["t",mx[n],my[r],"?","k",24]] if last else [])
    dots=lambda r,n:[["paint",f"M{277+56*k-18} {38+84*r}a18 18 0 1 0 36 0a18 18 0 1 0 -36 0Z","r",1] for k in range(n)]
    box=lambda r,t,c="k",z=34:["t",586,37+84*r,t,c,z]
    a=num(0,5)+dots(0,5)+[box(0,"5")]; b=a+num(1,2)+dots(1,2)+[box(1,"2")]
    return put(o,[num(0,4,1)+[box(0,"?"),box(1,"?"),box(2,"?")],a+num(1,1,1)+[box(1,"?"),box(2,"?")],b+[box(2,"?"),["path",rr(3,171,222,69),"y"]],b+[box(2,"0","b",44),["path",rr(554,169,64,72),"b"]]][i],[-6,-6,632,256])
ed('pk-represent-0-to-5:wedo-3',f)
# the map
ed('pk-represent-maps-with-models:youdo-2',lambda p,i,j,o:put(o,[None,[["path",rr(48,98,156,78),"y"]],[["path",rr(454,38,114,62),"y"],["path",rr(454,242,108,62),"y"]],[["path",rr(402,199,286,184),"b"]]][i],[-2,-2,694,390]))
# four solids in one row
cu=lambda c:["t",c-5,95,"cube","k",24]; sp=["t",305,93,"sphere","k",22]; rn=lambda c:["ring",c-50,-6,100,137]
def f(p,i,j,o):
    if p=='make': 
        if i==1: o['crop']=[0,-9,122,143]
        if i==2: o['crop']=[0,-9,122,143]
        if i==3: o['crop']=[122,-9,122,143]
        if i: return o
    all4=[0,-9,488,143]
    m={'see':[None,[rn(61),rn(183)],[cu(61),cu(183)],[cu(61),cu(183),rn(305),rn(427)],[cu(61),cu(183)]],'write':[[cu(61),rn(61)],[cu(61),cu(183),rn(183)],[cu(61),cu(183),cu(427),rn(427)],[cu(61),cu(183),cu(427),sp,rn(305)],[cu(61),cu(183),cu(427),sp,["path",rr(255,-6,100,137),"b"]]],'make':[None]}[p][i]
    return put(o,m,all4)
ed('k-sort-3-d-shapes:wedo-0',f)
save()
