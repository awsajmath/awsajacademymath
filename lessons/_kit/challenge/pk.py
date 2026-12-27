from kit import *
from k import tenf,bx,op,rowx,box,text,dotgrid,B,DK
import itertools as I
G=dict(g='Pre-K',cls='pk',near=True)
YEL='#F6C453'
crs=lambda *c:'<div class="cards cr">'+''.join(map(crayon,c))+'</div>'
def shape(k,x,y,s,c): return (f'<circle cx="{x}" cy="{y}" r="{s}" fill="{c}" stroke="#222" stroke-width="2.5"/>' if k=='c' else f'<rect x="{x-s*.9:.1f}" y="{y-s*.9:.1f}" width="{1.8*s:.1f}" height="{1.8*s:.1f}" fill="{c}" stroke="#222" stroke-width="2.5"/>')
def ring(its=(),w=190,h=116):
    return svg(w+6,h+6,f'<rect x="3" y="3" width="{w}" height="{h}" rx="44" fill="#fff" stroke="#6A4C93" stroke-width="3.5"/>'+''.join(shape(k,w/2+3-60+i*40,h/2+3,{'b':18,'s':10}[z],{'r':RED,'b':BLUE}[c]) for i,(k,z,c) in enumerate(its)))
IT=[(k,z,c) for c in 'rb' for k in 'cq' for z in 'bs']; IT=[(k,z,c) for k,z,c in IT]
by=lambda i:[[t for t in IT if t[i]==v] for v in sorted({t[i] for t in IT},reverse=True)]
allit=svg(8*48+10,48,''.join(shape(k,28+i*48,24,{'b':18,'s':10}[z],{'r':RED,'b':BLUE}[c]) for i,(k,z,c) in enumerate(IT)))
def row(cs,n=8,s=52,sizes=None,empty=True): return svg(n*s+4,s+2,''.join(f'<circle cx="{i*s+s/2+2}" cy="{s/2}" r="{(sizes[i] if sizes and i<len(sizes) else s*.4):.1f}" fill="{cs[i] if i<len(cs) else "#fff"}" stroke="{"#222" if i<len(cs) else "#888"}" stroke-width="2.5"/>' for i in range(n if empty else len(cs))))
def base(n=8,s=52): return svg(n*s+4,s+2,f'<path d="M2 {s}H{n*s+2}" stroke="#222" stroke-width="3"/>')
def glass(l=0,s=1,red=None): 
    o=f'<path d="M12 {128-l*18}h76v{l*18}h-76z" fill="#8EC5F0"/>' if l else ''
    o+=''.join(f'<path d="M12 {128-j*18}h18" stroke="#777" stroke-width="2"/>' for j in range(1,7))+'<path d="M12 6v122h76V6" fill="none" stroke="#222" stroke-width="4" stroke-linejoin="round"/>'
    return svg(100,136,o)
def tower(ls,n=8,c=22,k=B,w=None):
    return svg(len(ls)*(c+22)+8,n*c+6,''.join(f'<rect x="{i*(c+22)+12}" y="{(n-1-j)*c+2}" width="{c}" height="{c}" fill="{k if j<l else "#fff"}" stroke="{"#222" if j<l else "#9aa9ba"}" stroke-width="{2 if j<l else 1.3}"/>' for i,l in enumerate(ls) for j in range(n-1,-1,-1)))
def boxd(pts=(),s=112): return box(s,s,''.join(f'<circle cx="{x*s+2}" cy="{y*s+2}" r="10" fill="{DK}"/>' for x,y in pts))
def die(n=0,s=84):
    PI={0:[],1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]}
    return svg(s+6,s+6,f'<rect x="3" y="3" width="{s}" height="{s}" rx="14" fill="#fff" stroke="#222" stroke-width="3.5"/>'+''.join(f'<circle cx="{3+s*(.25+.25*(i%3))}" cy="{3+s*(.25+.25*(i//3))}" r="{s*.09}" fill="{DK}"/>' for i in PI[n]))
bird=lambda x,y:f'<g transform="translate({x} {y})"><path d="M14 2l18-8-4 14z" fill="#5C9BD1" stroke="#222" stroke-width="2"/><ellipse cx="0" cy="4" rx="17" ry="12" fill="#7FB0E3" stroke="#222" stroke-width="2.2"/><circle cx="-13" cy="-7" r="9" fill="#7FB0E3" stroke="#222" stroke-width="2.2"/><path d="M-21-8l-9 3 9 3z" fill="{YEL}" stroke="#222" stroke-width="1.6"/><circle cx="-15" cy="-9" r="1.8" fill="#222"/><path d="M-3 2q8 9 14-1" fill="none" stroke="#222" stroke-width="2"/></g>'
def tri(ts,c=30,w=5,h=3,k=(RED,BLUE,GREEN,YEL)):
    P=lambda p:(p[0]*c+12,p[1]*c+12); o=''.join(poly([P(p) for p in t],k[i%4]+'99') for i,t in enumerate(ts))
    return svg(w*c+24,h*c+24,o+''.join(f'<circle cx="{x*c+12}" cy="{y*c+12}" r="3" fill="#555"/>' for x in range(w+1) for y in range(h+1)))
def plates(n=0,each=0,w=360,h=104):
    r=min(46,h/2-5,w/max(n,1)/2-5); return box(w,h,''.join(f'<circle cx="{2+w/n*(i+.5):.1f}" cy="{h/2+2}" r="{r:.1f}" fill="#E3EEFA" stroke="#222" stroke-width="2.5"/>'+''.join(f'<circle cx="{2+w/n*(i+.5)+(j%3-(min(each,3)-1)/2)*min(24,r*.55):.1f}" cy="{h/2+2+(0 if each<=3 else (j//3-.5)*24):.1f}" r="{min(10,r*.32):.1f}" fill="#C99B63" stroke="#222" stroke-width="2"/>' for j in range(each)) for i in range(n)) if n else '')
cook=lambda n:svg(n*36+4,38,''.join(f'<circle cx="{i*36+20}" cy="19" r="14" fill="#C99B63" stroke="#222" stroke-width="2.5"/><circle cx="{i*36+16}" cy="15" r="2" fill="#5B3A1E"/><circle cx="{i*36+24}" cy="22" r="2" fill="#5B3A1E"/>' for i in range(n)))
def mapp(path=(),c=40,tree=True,k='#C62828'):
    n=4;o=''.join(f'<rect x="{x*c+36}" y="{y*c+36}" width="{c}" height="{c}" fill="#fff" stroke="#8aa4c2" stroke-width="2"/>' for x in range(n) for y in range(n))
    X=lambda p:(p[0]*c+36+c/2,p[1]*c+36+c/2)
    if tree: x,y=X((2,1)); o+=f'<rect x="{x-3}" y="{y+2}" width="6" height="13" fill="#8A5A2B"/><circle cx="{x}" cy="{y-5}" r="10" fill="#5FAE5F" stroke="#222" stroke-width="1.8"/>'
    x,y=X((0,0)); o+=f'<path d="M{x-11} {y+12}v-13l11-11 11 11v13z" fill="{YEL}" stroke="#222" stroke-width="2.2"/>'
    x,y=X((3,3)); o+=f'<rect x="{x-13}" y="{y-8}" width="26" height="20" fill="#F0A6A6" stroke="#222" stroke-width="2.2"/><path d="M{x} {y-8}v-9h9v5h-9" fill="{RED}" stroke="#222" stroke-width="1.8"/><rect x="{x-3}" y="{y+2}" width="6" height="10" fill="#222"/>'
    if path: o+='<path d="M'+'L'.join(f'{X(p)[0]:.0f} {X(p)[1]:.0f}' for p in path)+f'" fill="none" stroke="{k}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" opacity=".8"/>'
    return svg(n*c+40,n*c+40,o).replace(f'viewBox="0 0 {n*c+40} {n*c+40}" width="{n*c+40}" height="{n*c+40}"',f'viewBox="32 32 {n*c+8} {n*c+8}" width="{n*c+8}" height="{n*c+8}"')
two=lambda x:'<div class="cols2 gap">'+x+'</div>'
col=lambda *x:'<div class="col">'+''.join(x)+'</div>'
def main():
    # 1 sort
    srt=lambda i=None:side(*[ring(g) for g in by(i)]) if i is not None else side(ring(),ring())
    add(**G,id='pk-sort',unit='Match, Sort &amp; Compare',std='K.MD.B.3',ask='Sort the shapes into 2 groups. Find different ways.',pic=allit,slide=col(srt(2),srt()),paper=srt(2)+srt()*2,more='Now make 4 groups.',moreP=side(*[ring(w=130,h=84)]*4),say='“These are all ____.”',need='Red and blue blocks: big and small, circles and squares. Read the words out loud.',
     answers=''.join(side(f'<b style="width:70px">{n}</b>',*[ring(g,176,58) for g in by(i)]) for n,i in(('Color',2),('Shape',0),('Size',1))),count='3 ways: by color, by shape and by size.',moreA='Use 2 rules together. For example: big red, small red, big blue and small blue.',
     stuck='Hold up a big red circle and a small red circle. “How are they the same?”',ask2='“You sorted by color. Can you sort them another way?”',watch='A group with things that do not belong, or changing the rule in the middle.',saya='“These are all big.”')
    # 2 big small pattern
    bs=lambda s:row([B]*len(s),sizes=[21 if c=='B' else 10 for c in s])
    add(**G,id='pk-size-patterns',unit='Compare Size, Mass &amp; Capacity; Patterns',std='K.MD.A.2',ask='Make a pattern with big and small. Make a new one each time.',pic='',slide=col(bs('BSBSBSBS'),base(),base()),paper=bs('BSBSBSBS')+base()*4,more='Use big, small and very small.',moreP=base(),say='“Big, small, ____, ____.”',need='Big and small counters or blocks to put on the lines.',
     answers=col(*[bs(x) for x in('BBSBBSBB','BSSBSSBS','BBSSBBSS')]).replace('class="col"','class="col mini"'),count='There are many ways. Check: the same part comes again and again.',moreA='Many ways. For example: big, small, very small, big, small, very small.',stuck='“Say it with me: big, small, big, small. What comes next?”',ask2='“Which part comes again and again?”',watch='A line of big and small things with no part that comes again.',saya='“Big, small, small, big, small, small.”')
    # 3 numbers 1 2 3
    D3=[[(.25,.25),(.5,.5),(.75,.75)],[(.2,.5),(.5,.5),(.8,.5)],[(.5,.25),(.25,.72),(.75,.72)],[(.25,.25),(.75,.25),(.75,.75)]]
    add(**G,id='pk-numbers-1-to-3',unit='Numbers 1, 2 &amp; 3',std='K.CC.B.5',ask='Draw 3 dots in each box. Make each box look different.',pic='',slide=side(boxd(D3[0]),boxd(),boxd(),boxd()),paper='<div class="cols3">'+boxd(D3[0],150)+boxd(s=150)*5+'</div>',more='Draw 1 more dot in one box. How many now?',moreP=bx(),say='“I see ____ dots.”',need='3 counters for each student to move first.',
     answers=side(*[boxd(d,96) for d in D3]),count='There are many ways. Check: every box has 3 dots.',moreA='4 dots.',stuck='“Put down 3 counters. Move 1. Are there still 3?”',ask2='“This box looks different. Is it still 3? How do you know?”',watch='Thinking that dots far apart are more. Moving dots does not change how many.',saya='“I see 3 dots.”')
    # 4 circles triangles
    TR=[[(1,0),(0,3),(3,3)],[(0,0),(5,1),(0,2)],[(0,0),(2,3),(5,3)],[(2,1),(1,2),(3,2)]]
    g=lambda t=None,c=36,k=DK:dotgrid(5,3,c,[t] if t else [],k)
    add(**G,id='pk-triangles',unit='Circles &amp; Triangles; Position',std='K.G.A.2',ask='Draw triangles. Make each one look different.',pic='',slide=two(g(TR[0],32)+g(c=32)*3),paper=two(g(TR[0],46)+g(c=46)*5),more='Draw a small triangle inside a big triangle.',moreP=dotgrid(6,4,30),say='“It is a triangle because it has ____ sides.”',need='A crayon. Sticks or straws to make triangles first.',
     answers=side(*[g(t,20,'#C62828') for t in TR]),count='There are many ways. Check: 3 straight sides, 3 corners, and no gaps.',moreA='Many ways. The small triangle does not go outside the big one.',stuck='“Pick 3 dots. Join them with 3 straight lines.”',ask2='“Turn your paper. Is it still a triangle?”',watch='Curved sides or gaps. Also, thinking a triangle must point up.',saya='“It is a triangle because it has 3 sides.”')
    # 5 approved sample
    W5=[(a,5-a) for a in range(1,5)]
    add(**G,id='pk-numbers-4-and-5',unit='Numbers 4 &amp; 5',std='K.OA.A.3',ask='Make 5 with 2 colors. Find different ways.',pic=crs(RED,BLUE),slide=''.join([frow(R(1,4),(1,4),27)]+[frow([],r=27)]*2),paper=''.join([frow(R(1,4),(1,4),31)]+[frow([],r=31)]*3),more='Now use 3 colors.',moreP=dots([],31),say='“____ and ____ make 5.”',need='Red and blue crayons, and 1 more color. Or 5 two-color counters. Read the words out loud.',
     answers='<div class="two">'+''.join(frow(R(*w),w,13,'red') for w in W5)+'</div>',count='4 ways, if both colors are used. The dots can be in any order.',moreA='6 ways: 1, 1, 3 and 1, 2, 2, with the colors changed around. Any one is right.',stuck='Color 1 dot red. “How many are left?” Color those blue. Then try 2 red.',ask2='“You have 2 red and 3 blue. What if you change one blue to red?”',watch='The same way again: 2 red and 3 blue in a new order is still 2 and 3.',saya='“2 and 3 make 5.”')
    # 6 rectangles
    rc=lambda w=0,h=0,c=30,k=B:cells(6,4,c,[(x+1,y+1) for x in range(w) for y in range(h)],k)
    add(**G,id='pk-four-sides',unit='Shapes with 4 Sides; Day &amp; Night',std='K.G.B.6',ask='Put squares together. Make different rectangles.',pic='',slide=two(rc(3,2)+rc()*3),paper=two(rc(3,2,42)+rc(c=42)*5),more='Now make a big square.',moreP=rc(c=30),say='“My rectangle has ____ sides.”',need='Square tiles or paper squares. A crayon.',answers=side(rc(4,1,20,'#F0A6A6'),rc(1,3,20,'#F0A6A6'),rc(4,2,20,'#F0A6A6'),rc(4,3,20,'#F0A6A6')),count='There are many ways. Check: 4 straight sides, no holes and no steps.',
     moreA='2 rows of 2 squares or 3 rows of 3 squares (4 rows of 4 fits too). A square is a special rectangle.',stuck='“Put 2 squares side by side. Now add 1 more. Is it a rectangle?”',ask2='“How many sides does it have? How many corners?”',watch='Shapes with steps, like an L. An L has more than 4 sides.',saya='“My rectangle has 4 sides.”')
    # 7 hide
    cup=lambda n='':f'<span class="cupw">{svg(96,84,"<path d=%sM16 4h64l12 76H4z%s fill=%s#E07B39%s stroke=%s#222%s stroke-width=%s3%s/>".replace("%s",chr(34)))}{bx(n)}</span>'
    hd=lambda n=None:rowx(dots([DK]*(n or 0),18,6) if n is not None else dots([],18,6),bx('' if n is None else n),op('and'),cup('' if n is None else 5-n))
    add(**G,id='pk-numbers-0-to-5',unit='Numbers 0 to 5',std='K.OA.A.3',ask='There are 5 counters. How many can hide in the cup?',sub='Find different ways.',pic='',slide=hd(3)+hd()*2,paper=hd(3)+hd()*4,more='Now use 6 counters.',moreP=rowx(dots([],18,6,6),bx(),op('and'),cup()),say='“I see ____. ____ hide.”',need='5 counters and a cup for each pair (6 for Go further).',
     answers=ans(['I see','Hide in the cup'],[(n,5-n) for n in range(5,-1,-1)]),count='6 ways. 0 can hide, and all 5 can hide.',moreA='7 ways: see 6 and 0 hide, 5 and 1, 4 and 2, 3 and 3, 2 and 4, 1 and 5, 0 and 6.',stuck='Show 5 counters. Put 1 in the cup. “How many do you see? How many hide?”',ask2='“You see 0. How many hide?”',watch='Counting only the ones you can see. There are always 5 in all.',saya='“I see 1. 4 hide.”')
    # 8 mass capacity
    add(**G,id='pk-mass-capacity',unit='Mass &amp; Capacity',std='K.MD.A.2',ask='Color the water. Make each glass have more water than this one.',pic='',slide=side(label(glass(2),'this one'),*[label(glass(),'&nbsp;')]*3),paper=side(label(glass(2),'this one'),label(glass(4),'more'))+side(*[glass()]*3),more='Make a glass with less water than this one.',moreP=glass(),say='“This glass has ____ water.”',need='A blue crayon. Real cups and water, sand or rice.',
     answers=side(*[glass(n) for n in(3,4,5,6)]),count='4 ways that stop on a line: line 3, 4, 5 or 6. Any amount over line 2 is right.',moreA='1 line of water, or no water (empty).',stuck='Pour water into a real cup. “Is this more or less than that cup?”',ask2='“Which glass has the most water?”',watch='A new glass with the same amount. The same is not more.',saya='“This glass has more water.”')
    # 9 numbers 6 7 8
    d2=lambda t,a=None,b=None:rowx(die(a or 0,66),die(b or 0,66),bx(a or ''),op('and'),bx(b or ''),op(f'make {t}'))
    P=lambda t:[(a,t-a) for a in range(6,0,-1) if a>=t-a and 1<=t-a<=6]; assert P(7)==[(6,1),(5,2),(4,3)] and P(8)==[(6,2),(5,3),(4,4)]
    add(**G,id='pk-numbers-6-to-8',unit='Numbers 6, 7 &amp; 8; Doubles',std='K.OA.A.3',ask='Draw dots on 2 dice. Make 7. Find different ways.',pic='',slide=d2(7,6,1)+d2(7)*2,paper=d2(7,6,1)+d2(7)*3,more='Now make 8. Can you use the same dots on both dice?',moreP=d2(8),say='“____ and ____ make 7.”',need='2 dice for each pair and 8 counters.',answers=lst([f'{a} and {b}' for a,b in P(7)],3),count='3 ways. 6 and 1 is the same way as 1 and 6.',moreA='4 and 4. The other ways to make 8 are 6 and 2, and 5 and 3.',
     stuck='“Put 7 counters down. Move some to this die and the rest to that die.”',ask2='“This die has 1 less dot. What must the other die have?”',watch='More than 6 dots on 1 die. A die stops at 6.',saya='“4 and 3 make 7.”')
    # 10 height
    tw=lambda *l:tower(l)
    add(**G,id='pk-length-height',unit='Length, Height &amp; Time',std='K.MD.A.2',ask='Color 3 towers. Go from short to tall. Find different ways.',pic='',slide=side(tw(2,4,7),tw(0,0,0),tw(0,0,0)),paper=two(tw(2,4,7)+tw(0,0,0)*3),more='Make each tower 1 cube taller than the one before.',moreP=tower([0]*3,6),say='“This tower is the ____.”',need='Linking cubes. A crayon.',answers=side(*[tower(l,8,11,'#F0A6A6') for l in((1,2,3),(2,5,8),(3,4,6))]),count='There are many ways. Check: each tower is taller than the one before.',
     moreA='Many ways. For example: 1, 2, 3 or 4, 5, 6. It looks like stairs.',stuck='“Make a tower with 2 cubes. Make the next one taller.”',ask2='“Can you put a tower in the middle? How tall can it be?”',watch='Two towers that are the same height.',saya='“This tower is the tallest.”')
    # 11 ten
    tf=lambda a=None:rowx(tenf((R(a,10-a)) if a else (),s=40),bx(a or '','red1'),op('and'),bx(10-a if a else '','blue1'))
    add(**G,id='pk-numbers-9-and-10',unit='Numbers 9 &amp; 10; Bonds to 10',std='K.OA.A.4',ask='Fill the frame with 2 colors. Make 10 in different ways.',pic=crs(RED,BLUE),slide=tf(4)+tf()*2,paper=tf(4)+tf()*3,more='Now use 3 colors.',moreP=rowx(tenf(s=32),*[bx()]*3),say='“____ and ____ make 10.”',need='Red and blue crayons, and 1 more color. Or 10 two-color counters.',answers=lst([f'{a} and {10-a}' for a in range(1,10)],3),count='9 ways, if both colors are used.',
     moreA='Many ways. For example: 2, 3 and 5, or 4, 4 and 2. The 3 numbers make 10.',stuck='“Color the top row red. How many? Color the bottom row blue. How many?”',ask2='“Change 1 blue dot to red. What are your numbers now?”',watch='Empty boxes in the frame. All 10 boxes must be full.',saya='“7 and 3 make 10.”')
    # 12 solids
    sph=svg(92,92,f'<circle cx="46" cy="46" r="40" fill="{B}" stroke="#222" stroke-width="3"/><path d="M6 46q40 20 80 0" fill="none" stroke="#222" stroke-width="2"/>')
    cub=svg(98,92,f'<path d="M6 28h58v58H6z" fill="{B}" stroke="#222" stroke-width="3"/><path d="M6 28L30 6h58L64 28zM64 28L88 6v58L64 86z" fill="#CFE0F3" stroke="#222" stroke-width="3" stroke-linejoin="round"/>')
    cyl=svg(80,92,f'<path d="M6 18v56q34 22 68 0V18" fill="{B}" stroke="#222" stroke-width="3"/><ellipse cx="40" cy="18" rx="34" ry="12" fill="#CFE0F3" stroke="#222" stroke-width="3"/>')
    so=lambda h:side(*[f'<div class="lab">{s}<b>{n}</b>{box(180,h)}</div>' for s,n in((sph,'sphere'),(cub,'cube'),(cyl,'cylinder'))])
    add(**G,id='pk-3d-shapes',unit='3-D Shapes &amp; Patterns',std='K.G.A.1',ask='Look around. Find things with these shapes. Draw them.',pic='',slide=so(86),paper=so(360),more='Which shapes can roll?',moreP=side(sph,cub,cyl),say='“The ____ looks like a ____.”',need='A ball, a block and a can to hold. Take a walk in the classroom or hall.',answers='<p class="r">Sphere: a ball, an orange, a marble, a globe.<br>Cube: a block, a die, a square box, an ice cube.<br>Cylinder: a can, a cup with straight sides, a glue stick, a pipe.</p>',
     count='There are many answers. Here are some.',moreA='The sphere and the cylinder can roll. The cube slides.',stuck='Hold up a ball. “What else looks like this?”',ask2='“Push it. Does it roll or slide? Why?”',watch='Flat shapes, like a paper circle. A sphere is not flat.',saya='“The can looks like a cylinder.”')
    # 13 beyond 10. The owner (27 Dec): students say or build the numbers on these 2 pages. They do not write them.
    said=lambda x,y,on:f'<circle cx="{x}" cy="{y}" r="17" fill="{YEL if on else "#fff"}" stroke="#222" stroke-width="3"/>'+(f'<path d="M{x-8} {y}l6 7 11-14" fill="none" stroke="#222" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>' if on else '')
    hop=lambda x,y,w=46:f'<path d="M{x} {y}q{w/2} -26 {w} 0" fill="none" stroke="{RED}" stroke-width="3"/><path d="M{x+w-9} {y-8}l9 8 1-12" fill="none" stroke="{RED}" stroke-width="3" stroke-linejoin="round"/>'
    def trk(a=None,go=3):
        o=''.join(f'<rect x="{i*46+2}" y="26" width="46" height="46" fill="{YEL+"88" if a and min(a,a+go)<=10+i<=max(a,a+go) else "#FFF8E1"}" stroke="#222" stroke-width="2.5"/>'+text(i*46+25,50,10+i,23) for i in range(11))
        if a: o+=''.join(hop((a-10+i)*46+25,24) for i in range(go))
        return svg(570,76,o+said(545,49,a))
    add(**G,id='pk-beyond-10',unit='Numbers Beyond 10 (to 20 &amp; Beyond)',std='K.CC.A.2',ask='Pick a number. Say the next 3 numbers.',sub='Start at a new number each time. Color a circle each time.',pic='',slide=trk(12)+trk()*2,paper=trk(12)+trk()*4,more='Now count back 3. Point and say.',moreP=trk(),say='“I start at ____. I stop at ____.”',need='1 counter to jump on the track. Students point and say the numbers. They do not write.',answers=lst([', '.join(str(a+i) for i in range(4)) for a in range(10,18)],2),
     count='8 ways on this track. Start at 10, 11, 12, 13, 14, 15, 16 or 17.',moreA='Many ways. For example: 18, 17, 16, 15.',stuck='“Put your finger on 10. Jump 1. What number is it?”',ask2='“You start at 17. Where do you stop? What if you start at 18?”',watch='Counting the first number as 1 jump. Start at 12, then jump to 13.',saya='“I start at 14. I stop at 17.”')
    # 14 birds
    br=lambda x,w:f'<path d="M{x} 62H{x+w}" stroke="#8A5A2B" stroke-width="6" stroke-linecap="round"/>'
    def bk(n=0,sign='+'):
        o=br(4,170)+''.join(bird(38+i*54,42) for i in range(3))
        if sign=='+': o+=text(204,44,'+',34)+br(234,274)+''.join(f'<circle cx="{262+i*36}" cy="44" r="14" fill="{RED}" stroke="#222" stroke-width="2.5"/>' for i in range(n))
        return svg(570,76,o+said(545,44,n))
    add(**G,id='pk-add-subtract',unit='Addition &amp; Subtraction',std='K.OA.A.1',ask='There are 3 birds. More birds come. How many can there be?',sub='Put counters on the branch. Say how many. Color a circle each time.',pic='',slide=bk(2)+bk()*2,paper=bk(2)+bk()*4,more='There are 3 birds. Some fly away. Say how many are left.',moreP=svg(180,76,br(4,170)+''.join(bird(38+i*54,42) for i in range(3))),say='“3 and ____ more is ____.”',need='10 counters to be the birds. Students build and say the numbers. They do not write.',answers=lst([f'3 + {n} = {3+n}' for n in range(1,8)],3),count='There are many ways. These go up to 10.',
     moreA='3 − 1 = 2, 3 − 2 = 1 or 3 − 3 = 0.',stuck='“Put down 3 counters. 1 more bird comes. How many now?”',ask2='“1 more bird comes. How does the number change?”',watch='Starting to count at 1 every time. Say 3, then count on.',saya='“3 and 4 more is 7.”')
    # 15 triangles together
    J=[[[(1,1),(3,1),(1,3)],[(3,1),(3,3),(1,3)]],[[(0,3),(2,1),(2,3)],[(2,1),(2,3),(4,3)]],[[(0,3),(2,1),(2,3)],[(2,1),(4,1),(2,3)]]]
    area=lambda t:abs((t[1][0]-t[0][0])*(t[2][1]-t[0][1])-(t[2][0]-t[0][0])*(t[1][1]-t[0][1]))/2
    assert all(area(t)==2 for j in J for t in j)
    add(**G,id='pk-compose-shapes',unit='Compose &amp; Decompose Shapes',std='K.G.B.6',ask='Put 2 triangles together. Make different shapes.',sub='Put the long sides together, or 2 short sides.',pic=side(tri([[(0,2),(2,0),(2,2)]],34,2,2),tri([[(0,0),(2,0),(0,2)]],34,2,2,(BLUE,))),slide=side(tri(J[0],34),tri([],34),tri([],34)),paper=two(tri(J[0],48)+tri([],48)*3),more='Now use 4 triangles.',moreP=dotgrid(7,4,28),say='“I made a ____.”',
     need='4 paper triangles for each student. Cut 2 paper squares from corner to corner.',answers=side(*[label(tri(j,22),n) for j,n in zip(J,('a square','a big triangle','a parallelogram'))]),count='3 shapes, if the sides match. A shape that is turned is the same shape.',moreA='Many ways. For example: a big square, a long rectangle, or a big triangle.',stuck='“Put the 2 long sides together. What do you see?”',ask2='“Turn 1 triangle over. Can you make a new shape?”',
     watch='Triangles on top of each other, or touching only at a corner.',saya='“I made a square.”')
    # 16 sharing
    sh=[(n,6//n) for n in(1,2,3,6)]
    add(**G,id='pk-sharing',unit='Sharing &amp; Grouping; Doubles',std='K.CC.B.5',ask='Share 6 cookies. Every plate gets the same. How many plates can you use?',pic=cook(6),slide=side(plates(2,3,300),plates(w=300)),paper=plates(2,3,440,118)+plates(w=440,h=118)*2,more='Now share 8 cookies.',moreP=plates(w=420,h=96),say='“Every plate gets ____.”',need='8 counters and 8 paper plates or circles.',answers='<div class="two">'+''.join(label(plates(n,e,250,66),f'{n} plate{"s" if n>1 else ""}, {e} on each') for n,e in sh)+'</div>',count='4 ways: 1, 2, 3 or 6 plates.',
     moreA='1 plate with 8, 2 plates with 4 each, 4 plates with 2 each, or 8 plates with 1 each.',stuck='“Use 2 plates. Give 1 cookie to each plate. Do it again until there are none left.”',ask2='“Try 4 plates. Does every plate get the same?”',watch='Plates that are not the same, like 4 and 2.',saya='“Every plate gets 2.”')
    # 17 map
    P1=[(0,0),(1,0),(2,0),(3,0),(3,1),(3,2),(3,3)]; P2=[(0,0),(0,1),(0,2),(0,3),(1,3),(2,3),(3,3)]; P3=[(0,0),(1,0),(1,1),(2,1),(2,2),(3,2),(3,3)]; P4=[(0,0),(0,1),(1,1),(1,2),(2,2),(2,3),(3,3)]
    add(**G,id='pk-maps',unit='Patterns, Position &amp; Maps',std='K.G.A.1',ask='Go from the house to the school. Draw different ways to go.',pic='',slide=side(mapp(P1),mapp(),mapp()),paper=two(mapp(P1,56)+mapp(c=56)*3),more='Now go past the tree.',moreP=mapp(c=36),say='“I go ____. Then I go ____.”',need='A crayon. A toy to move on the map first.',answers=side(*[mapp(p,36) for p in(P1,P2,P4,P3)]),count='There are many ways. Any path with no jumps is right.',moreA='Many ways. The path goes through the box with the tree, like the last picture.',
     stuck='“Put your finger on the house. Go right. Now go down.”',ask2='“Tell a friend how to go. Can your friend draw your path?”',watch='Jumping over boxes, or going from corner to corner.',saya='“I go right. Then I go down.”')
    # 18 patterns
    c3={'r':RED,'b':BLUE,'g':GREEN}; pt_=lambda s:row([c3[x] for x in s])
    add(**G,id='pk-patterns',unit='Consolidation: Patterns &amp; Relationships',std='K.MD.B.3',ask='Start with red, blue. What can come next? Make different patterns.',pic=crs(RED,BLUE,GREEN),slide=pt_('rbrbrbrb')+pt_('rb')*2,paper=pt_('rbrbrbrb')+pt_('rb')*4,more='Start with red, red, blue.',moreP=pt_('rrb'),say='“Red, blue, ____. Then it starts again.”',need='Red, blue and green crayons. Blocks or beads to make it first.',
     answers=col(*[pt_(x) for x in('rbbrbbrb','rbgrbgrb','rbgbrbgb','rbbgrbbg')]).replace('class="col"','class="col mini"'),count='There are many ways. Check: the same part comes again and again.',moreA='Many ways. For example: red, red, blue, red, red, blue. Or: red, red, blue, green, and again.',stuck='“Say the colors: red, blue. Now pick green. Start again: red, blue, green.”',ask2='“Which part comes again? Put a circle around it.”',watch='Colors with no part that comes again.',saya='“Red, blue, green. Then it starts again.”')
if __name__=='__main__': main(); assert len(T)==18; write('pk')
