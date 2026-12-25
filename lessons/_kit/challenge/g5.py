from kit import *
import itertools as I
from fractions import Fraction as Fr
G=dict(g='Grade 5',cls='g5')
B='#7FB0E3'
# 1 place value
PL=['Millions','Hundred thousands','Ten thousands','Thousands','Hundreds','Tens','Ones']
N=sorted({10**a+10**b for a in range(7) for b in range(a+1)},reverse=True); assert len(N)==28
dt=lambda n:'<span class="pdots">'+'<i></i>'*n+'</span>'
row=lambda n:[dt(int(c)) if c!='0' else '' for c in f'{n:07d}']+[f'{n:,}']
add(**G,near=False,id='g5-place-value',unit='Place Value',std='5.NBT.A.1',ask='Put 2 counters on the chart. What numbers can you make?',pic='',
 slide=table(PL+['Number'],[row(1000100)],[['']*8]*3,'pv'),paper=table(PL+['Number'],[row(1000100)],[['']*8]*9,'pv'),more='Make 2 numbers. One is 10 times the other.',moreP=table(PL+['Number'],[],[['']*8]*2,'pv'),
 say='“____ is 10 times ____.”',need='2 counters for each student.',answers=lst([f'{n:,}' for n in N],4),count='28 numbers. A good goal is 10.',moreA='Many ways. Move both counters 1 place to the left. For example, 1,100 is 10 times 110.',
 stuck='“Put both counters in the ones. What number is it? Now move 1 counter.”',ask2='“Move 1 counter 1 place to the left. How does the number change?”',watch='Leaving out the zeros: 1 million and 1 hundred is 1,000,100, not 1,100.',saya='“2,000 is 10 times 200.”')
# 2 multiply
Q={}
for p in I.permutations([2,3,4,5]):
    a,b=10*p[0]+p[1],10*p[2]+p[3]
    if a>b: Q[(a,b)]=a*b
assert len(Q)==12 and max(Q.values())==2236 and Q[(52,43)]==2236
j2=lambda n='':'<span class="jb">'+''.join(f'<i>{c.strip()}</i>' for c in str(n).ljust(2))+'</span>'
mm=lambda a='',b='',t='':f'<div class="eq">{j2(a)}<b>×</b>{j2(b)}<b>=</b><span class="ln an">{t}</span></div>'
add(**G,near=False,id='g5-four-operations',unit='Four Operations',std='5.NBT.B.5',ask='Use all 4 cards. Multiply 2 numbers. Find different answers.',pic=cards([2,3,4,5]),
 slide='<div>'+mm(35,24,840)+mm()*3+'</div>',paper='<div class="cols2">'+mm(35,24,840)+mm()*9+'</div>',more='What is the greatest answer you can make?',moreP=mm(),say='“____ times ____ is ____.”',need='Number cards 2, 3, 4, 5. Paper to work out each answer.',
 answers=lst([f'{a} × {b} = {v:,}' for (a,b),v in sorted(Q.items(),key=lambda x:x[1])],3),count='12 ways. 35 × 24 and 24 × 35 are the same way.',moreA='52 × 43 = 2,236. Put the 2 greatest cards in the tens.',
 stuck='“Which 2 cards will you put in the tens? Try 30 times 20 first.”',ask2='“Swap the 2 ones cards. Does the answer get greater or less?”',watch='Multiplying only tens by tens and ones by ones. 35 × 24 has 4 parts.',saya='“52 times 43 is 2,236.”')
# 3 decimals
D=[('0.4','9'),('0.6','6'),('0.9','4'),('1.2','3'),('1.8','2'),('0.3','12'),('0.5','7.2'),('1.5','2.4'),('0.8','4.5')]
assert all(Fr(a)*Fr(b)==Fr('3.6') for a,b in D)
dm=lambda a='',b='':f'<div class="rowx"><span class="ln an">{a}</span><b class="op">×</b><span class="ln an">{b}</span><b>= 3.6</b></div>'
add(**G,near=False,id='g5-decimals',unit='Decimals',std='5.NBT.B.7',ask='The answer is 3.6. What can the multiplication be?',sub='Use a decimal every time. Find different ways.',pic=nline(0,36,1,6,w=700,fmt=lambda v:f'{v/10:g}',hops=[(k*6,k*6+6) for k in range(6)]),
 slide='<div class="cols2 gap">'+dm('0.6','6')+dm()*5+'</div>',paper='<div class="cols2 gap big3">'+dm('0.6','6')+dm()*9+'</div>',more='Use 2 decimals.',moreP=dm(),say='“____ times ____ is 3 and 6 tenths.”',need='A number line or a hundredths grid.',
 answers=lst([f'{a} × {b} = 3.6' for a,b in D],3),count='There are many ways. Here are some.',moreA='Many ways. For example, 1.5 × 2.4 = 3.6 and 0.8 × 4.5 = 3.6.',stuck='“What times what is 36? Now make one of them 10 times less.”',
 ask2='“You know 0.6 × 6. Double one number. What must you do to the other?”',watch='The decimal point in the wrong place: 0.6 × 0.6 is 0.36, not 3.6.',saya='“4 tenths times 9 is 3 and 6 tenths.”')
# 4 fraction tiles
V=[(a,b,c,d) for a in range(3) for b in range(4) for c in range(5) for d in range(7) if Fr(a,2)+Fr(b,3)+Fr(c,4)+Fr(d,6)==1 and sum(x>0 for x in(a,b,c,d))>1]; assert len(V)==7
CO={2:'#F6C453',3:'#8CC68A',4:B,6:'#F0A6A6'}
def tiles(l,W=520,h=46):
    x=2;o=''
    for d in l: w=W/d; o+=f'<rect x="{x:.1f}" y="2" width="{w:.1f}" height="{h}" fill="{CO[d]}" stroke="#222" stroke-width="2.5"/><text x="{x+w/2:.1f}" y="{h/2+3}" text-anchor="middle" dominant-baseline="central" font-size="19" font-weight="700">1/{d}</text>'; x+=w
    return svg(W+4,h+4,o)
one=lambda W=520:svg(W+4,42,f'<rect x="2" y="2" width="{W}" height="38" fill="#fff" stroke="#222" stroke-width="2.5"/><text x="{W/2}" y="22" text-anchor="middle" dominant-baseline="central" font-size="20" font-weight="700">1 whole</text>')
FH=[fr(1,k,'t w') for k in(2,3,4,6)]+['Total']
add(**G,near=False,id='g5-fractions-a',unit='Fractions A',std='5.NF.A.1',ask='Use fraction tiles to make 1 whole. Use 2 or more kinds.',sub='Find different ways.',pic='<div class="cards" style="gap:18px">'+''.join(tiles([d],130*2 if 0 else 330,40).replace('viewBox="0 0 334 44" width="334"',f'viewBox="0 0 {330/d+4:.0f} 44" width="{330/d+4:.0f}"') for d in(2,3,4,6))+'</div>',
 slide='<div>'+one()+tiles([2,4,4])+'</div>'+table(FH,[(1,0,2,0,1)],[('','','','',1)]*2),paper='<div>'+one()+tiles([2,4,4])+'</div>'+table(FH,[(1,0,2,0,1)],[('','','','',1)]*6),
 more='Use exactly 3 tiles. They are all different.',moreP='<div class="rowx">'+'<b class="op">+</b>'.join([fr()]*3)+'<b class="op">= 1</b></div>',say='“____ and ____ make 1 whole.”',need='Fraction tiles or strips: halves, thirds, fourths and sixths.',
 answers=ans(['1/2','1/3','1/4','1/6','Tiles in all'],[(*w,sum(w)) for w in sorted(V,key=sum)]),count='7 ways.',moreA='1/2 + 1/3 + 1/6 = 1. In sixths: 3/6 + 2/6 + 1/6 = 6/6.',
 stuck='“Start with 1 half. How many sixths fill the other half?”',ask2='“Change all the tiles to twelfths. Do they make 12 twelfths?”',watch='Adding the bottom numbers: 1/2 + 1/4 + 1/4 is not 3/10.',saya='“1 half and 2 fourths make 1 whole.”')
# 5 multiply fractions
E=[((1,2),(1,2)),((3,4),(1,3)),((2,3),(3,8)),((5,6),(3,10)),((2,5),(5,8)),((3,5),(5,12)),((1,2),(2,4)),((2,8),(3,3))][:6]
assert all(Fr(*a)*Fr(*b)==Fr(1,4) for a,b in E)
fm=lambda a=('',''),b=('',''):f'<div class="rowx">{fr(*a)}<b class="op">×</b>{fr(*b)}<b class="op">=</b>{fr(1,4,"t")}</div>'
sq=svg(174,174,f'<rect x="2" y="2" width="85" height="85" fill="{B}"/><path d="M2 2h170v170H2zM87 2v170M2 87h170" fill="none" stroke="#222" stroke-width="3"/>')
add(**G,near=False,id='g5-fractions-b',unit='Fractions B',std='5.NF.B.4',ask=f'Multiply 2 fractions. Make {fr(1,4,"t")}. Find different ways.',pic='',slide=side(label(sq,'half of a half'),'<div class="col">'+fm((1,2),(1,2))+fm()*2+'</div>'),
 paper=side(label(sq,'half of a half'),fm((1,2),(1,2)))+'<div class="cols2 gap">'+fm()*6+'</div>',more=f'Use {fr(3,4,"t")} as one of the fractions.',moreP=fm((3,4)),say='“____ times ____ is 1 fourth.”',need='Paper to fold helps.',
 answers='<div class="lst" style="grid-template-columns:repeat(3,auto);gap:10px 34px">'+''.join(f'<span class="rowx">{fr(*a)}×{fr(*b)}={fr(1,4)}</span>' for a,b in E)+'</div>',count='There are many ways. Check: the bottom answer is 4 times the top answer. 3/4 × 1/3 = 3/12.',
 moreA='3/4 × 1/3 = 3/12 = 1/4. Fractions equal to 1/3, like 2/6, are right too.',stuck='“1 fourth is the same as 2 eighths. Can you make 2 eighths?”',ask2='“What fractions are equal to 1 fourth? Pick one and find what makes it.”',
 watch='Adding: 1/8 + 1/8 is 1/4, but 1/8 × 1/8 is not.',saya='“3 fourths times 1 third is 1 fourth.”')
# 6 fraction as division
X=[(3*k,2*k) for k in range(1,9)]
add(**G,near=False,id='g5-fractions-and-decimals',unit='Fractions and Decimals',std='5.NF.B.3',ask='The answer is 1.5. What can the division be?',sub='Find different ways. Write each one as a fraction.',pic='<div class="cards" style="gap:12px">'+label(bar(2,[B,B],150,38)+'','')+label(bar(2,[B],150,38),'')+'</div>',
 **tb(['Divide','Fraction','Decimal'],('3 ÷ 2',fr(3,2,'t'),'1.5'),2,6,['','','1.5'],'tall'),more='Now the answer is 0.75.',moreP=table(['Divide','Fraction','Decimal'],[],[('','','0.75')]*2,'tall'),say='“____ divided by ____ is 1 and 5 tenths.”',need='Paper strips to share.',
 answers=ans(['Divide','Fraction','Decimal'],[(f'{a} ÷ {b}',f'{a}/{b}','1.5') for a,b in X]),count='There are many ways. Multiply 3 and 2 by the same number.',moreA='3 ÷ 4 = 0.75. So 6 ÷ 8, 9 ÷ 12 and 12 ÷ 16 are right too.',
 stuck='“Share 3 pizzas with 2 people. How much does each person get? Now share 6 pizzas.”',ask2='“Double both numbers. Is the answer the same?”',watch='Turning the numbers around: 2 ÷ 3 is less than 1.',saya='“6 divided by 4 is 1 and 5 tenths.”')
# 7 ratio
cups=lambda r,b:'<div class="cups">'+''.join(svg(30,34,f'<path d="M3 3h24l-4 28H7z" fill="{c}" stroke="#222" stroke-width="2.5"/>') for c in ['#E57373']*r+[B]*b)+'</div>'
add(**G,near=True,id='g5-ratio',unit='Ratio',std='5.NF.B.5',ask='Purple paint is 2 cups of red and 3 cups of blue. Make more of the same purple.',sub='Find different ways.',pic=label(cups(2,3),'2 red and 3 blue'),
 **tb(['Red','Blue','Cups in all'],(2,3,5),3,6),more='You need 30 cups in all. How much red and blue?',moreP=table(['Red','Blue','Cups in all'],[],[('','',30)]),say='“For every 2 red, I need ____ blue.”',need='Red and blue counters.',
 answers=ans(['Red','Blue','Cups in all'],[(2*k,3*k,5*k) for k in range(1,9)]),count='There are many ways. Multiply 2 and 3 by the same number. 1 red and 1 1/2 blue is right too.',moreA='12 red and 18 blue. 30 cups is 6 times 5 cups.',
 stuck='“Make the paint 2 times. How much red? How much blue?”',ask2='“Is 4 red and 5 blue the same purple? Why not?”',watch='Adding the same number to both: 2 + 2 = 4 and 3 + 2 = 5. That purple has too much red.',saya='“For every 2 red, I need 3 blue.”')
# 8 walk 3 km
W=[(a,b,c) for a in range(7) for b in range(5) for c in range(3) if 500*a+750*b+1500*c==3000]; assert len(W)==6
km=['500 m','750 m','1.5 km','Total']
paths='<div class="cards" style="gap:26px">'+''.join(label(svg(w,34,f'<path d="M6 17H{w-6}" stroke="{c}" stroke-width="10" stroke-linecap="round"/><circle cx="8" cy="17" r="7" fill="#222"/><circle cx="{w-8}" cy="17" r="7" fill="#222"/>'),t) for w,c,t in((90,'#3E8E41','500 m'),(135,'#C98A00','750 m'),(270,'#2E6FB7','1.5 km')))+'</div>'
add(**G,near=False,id='g5-units',unit='Converting Units',std='5.MD.A.1',ask='Walk exactly 3 kilometers on these paths. Find different ways.',sub='You can walk a path more than 1 time. 1 km = 1,000 m',pic=paths,**tb(km,(2,0,'1 + ?',''),0,0),
 more='Use exactly 4 paths.',moreP=table(km,[],[('','','','3 km')]*2),say='“____ meters is 3 kilometers.”',need='A number line from 0 to 3,000 meters.',
 answers=ans(['500 m','750 m','1.5 km','Paths in all'],[(*w,sum(w)) for w in sorted(W,key=sum)]),count='6 ways.',moreA='2 ways: 4 of the 750 m path, or 3 of the 500 m path and 1 of the 1.5 km path.',
 stuck='“Change 1.5 km to meters. How many more meters do you need to get to 3,000?”',ask2='“Can you change two 750 m paths for one 1.5 km path?”',watch='Adding 500 and 1.5 without changing to the same unit.',saya='“1,500 and 1,500 meters is 3 kilometers.”')
T[-1].update(tb(km,(6,0,0,'3 km'),3,5,['','','','3 km'])); assert sum(sum(w)==4 for w in W)==2
# 9 volume sample (approved)
box=lambda v:[(a,b,v//a//b) for a in range(1,v+1) for b in range(a,v+1) if v%(a*b)==0 and v//a//b>=b]
A5,A6=box(24),box(36); assert len(A5)==6 and len(A6)==8; vh=['Length','Width','Height','Volume']
add(**G,near=False,id='g5-volume',unit='Area, Perimeter and Volume',std='5.MD.C.5',ask='Use 24 cubes. Make different boxes. Find as many as you can.',pic='',slide=side(prism(4,3,2,62),table(vh,[(4,3,2,24)],[('','','',24)]*3)),
 paper=side(prism(4,3,2,48),'<div class="cap">4 long, 3 wide, 2 high<br><b>4 × 3 × 2 = 24 cubes</b></div>')+table(vh,[(4,3,2,24)],[('','','',24)]*5),more='Now use 36 cubes.',moreP=table(vh,[],[('','','',36)]*2),
 say='“The volume is 24 cubes because ____ × ____ × ____ = 24.”',need='24 cubes for each pair (36 for Go further).',answers=ans(vh,[(*sorted(b,reverse=True),24) for b in A5]),count='6 boxes. A box that is turned is the same box: 4 × 3 × 2 and 2 × 3 × 4.',
 moreA='8 boxes: '+', '.join(' × '.join(map(str,sorted(b,reverse=True))) for b in A6)+'.',stuck='“Make 1 layer with 12 cubes. How many layers do you need?”',ask2='“The height is 1. What can the length and width be?”',watch='Adding 4 + 3 + 2. Volume is length × width × height.',saya='“The volume is 24 cubes because 6 × 2 × 2 = 24.”')
# 10 coordinates
def rect(ar,c=(1,1),n=10): return [(w,ar//w) for w in range(1,n+1) if ar%w==0 and c[0]+w<=n and c[1]+ar//w<=n]
R=rect(12); assert R==[(2,6),(3,4),(4,3),(6,2)] and rect(16)==[(2,8),(4,4),(8,2)]
cor=lambda w,h:(f'({1+w}, 1)',f'({1+w}, {1+h})',f'(1, {1+h})')
ch=['Corner 1','Corner 2','Corner 3','Corner 4']
add(**G,near=False,id='g5-position',unit='Position and Direction',std='5.G.A.2',ask='Draw rectangles with an area of 12. Start at (1,&nbsp;1) every time.',sub='Write the 4 corners. Find different ways.',pic='',slide=side(coord(10,38,[(1,1,6,2)],pts=[(1,1)]),table(ch,[('(1, 1)',*cor(6,2))],[('(1, 1)','','','')]*3,'nar2')),
 paper=coord(10,36,[(1,1,6,2)],pts=[(1,1)])+table(ch,[('(1, 1)',*cor(6,2))],[('(1, 1)','','','')]*3),more='Now make an area of 16.',moreP=table(ch,[],[('(1, 1)','','','')]*3),say='“Go right ____ and up ____ to get to the corner.”',need='A ruler and 4 crayons.',
 answers=ans(['Right','Up']+ch[1:],[(w,h,*cor(w,h)) for w,h in R]),count='4 rectangles that fit on this graph.',moreA='3 ways: right 2 and up 8, right 4 and up 4, right 8 and up 2.',
 stuck='“Go right 3 from (1, 1). How many squares up do you need for 12?”',ask2='“Corners 1 and 2 have the same second number. Why?”',watch='Mixing up the order: (7, 3) is right 7 and up 3. (3, 7) is a different point.',saya='“Go right 4 and up 3 to get to the corner.”')
# 11 names
dg=[[(1,1),(5,1),(5,3),(1,3)]]
rows=[('Square','quadrilateral, parallelogram, rectangle, rhombus, square'),('Rectangle','quadrilateral, parallelogram, rectangle'),('Rhombus','quadrilateral, parallelogram, rhombus'),('Parallelogram','quadrilateral, parallelogram'),('Trapezoid','quadrilateral, trapezoid'),('Kite','quadrilateral, kite')]
add(**G,near=False,id='g5-shape',unit='Shape',std='5.G.B.3',ask='Draw different shapes with 4 sides. Write every name that fits.',pic='<div class="names">'+''.join(f'<span>{n}</span>' for n in('quadrilateral','parallelogram','rectangle','rhombus','square','trapezoid'))+'</div>',
 slide=side(dotgrid(11,7,38,dg),'<div class="cap nm"><b>My shape:</b><br>quadrilateral<br>parallelogram<br>rectangle</div>'),paper=side(dotgrid(6,4,36,dg),'<div class="cap nm">quadrilateral<br>parallelogram<br>rectangle</div>')+side(dotgrid(6,4,36),'<div class="nl">'+'<span class="ln w2"></span>'*4+'</div>')*3,
 more='Which shape has the most names?',moreP='<div class="rowx"><span class="ln x"></span></div>',say='“A ____ is also a ____ because it has ____.”',need='A ruler. A geoboard helps.',answers=ans(['Shape','Names that fit'],rows,'wide'),
 count='Any shape with 4 sides works. These are the names for each kind.',moreA='A square. It has 5 names from the list: quadrilateral, parallelogram, rectangle, rhombus and square.',stuck='“Look at the sides. Are they parallel? Are they equal? Now look at the angles.”',
 ask2='“Is every square a rectangle? Is every rectangle a square?”',watch='Giving a shape only 1 name. If your class says a trapezoid has at least 1 pair of parallel sides, then every parallelogram is a trapezoid too.',saya='“A square is also a rectangle because it has 4 right angles.”')
# 12 expressions
P={}
for a,b,c in I.permutations([2,3,4]):
    for o in I.product('+-*',repeat=2):
        for e in (f'({a} {o[0]} {b}) {o[1]} {c}',f'{a} {o[0]} ({b} {o[1]} {c})'):
            v=eval(e); neg=eval(e[1:6]) if e[0]=='(' else eval(e[5:10])
            if v>=0 and neg>=0: P.setdefault(v,e)
assert sorted(P)==[1,2,3,4,5,6,9,10,11,14,18,20,24],sorted(P)
nice=lambda e:e.replace('*','×').replace('-','−')
ex=lambda t='',v='':f'<div class="rowx"><span class="ln e2 an">{t}</span><b class="op">=</b><span class="ln an s2">{v}</span></div>'
add(**G,near=False,id='g5-operations',unit='Operations and Algebra',std='5.OA.A.1',ask='Use 2, 3 and 4 one time each. Get different answers.',sub='Use ( ) and + − ×.',pic=cards([2,3,4])+'',slide='<div class="cols2 gap">'+ex('(2 + 3) × 4',20)+ex()*5+'</div>',paper='<div class="cols2 gap">'+ex('(2 + 3) × 4',20)+ex()*9+'</div>',
 more='What is the greatest answer you can make?',moreP=ex(),say='“First I ____. Then I ____.”',need='Number cards 2, 3 and 4.',answers=lst([f'{nice(P[v])} = {v}' for v in sorted(P)],3),count='13 different answers with + − ×. Here is one way for each.',moreA='24. 2 × 3 × 4 = 24.',
 stuck='“Do 2 + 3 first. Put ( ) around it. Now use the 4.”',ask2='“Move the ( ). Does the answer change? Try 2 + (3 × 4).”',watch='Going left to right without looking: 2 + 3 × 4 is 14, not 20.',saya='“First I add 2 and 3. Then I multiply by 4.”')
if __name__=='__main__': write('g5')
