from kit import *
import itertools as I
G=dict(g='Grade 4',cls='g4',near=False)
yl=lambda *a:'<div class="hexes">'+''.join(a)+'</div>'
# 1 place value sample (approved)
A4=[n for n in (int(''.join(p)) for p in I.permutations('24579')) if 45000<=n<55000]; c4=min(A4,key=lambda n:abs(n-50000)); assert len(A4)==30 and c4==49752
add(**G,id='g4-place-value',unit='Place Value',std='4.NBT.A.3',ask='Use all 5 cards. Make numbers that round to 50,000.',sub='Round to the nearest 10,000.',pic=cards([2,4,5,7,9])+line(),
 slide='<div class="n5">'+f'<div>{num5(47529)}</div>'+f'<div>{num5()}</div>'*5+'</div>',paper='<div class="n5">'+f'<div>{num5(47529)}</div>'+f'<div>{num5()}</div>'*9+'</div>',
 more='Which of your numbers is closest to 50,000?',moreP=f'<div class="n5 one"><div>{num5()}</div></div>',say='“____ rounds to 50,000 because it is between 45,000 and 55,000.”',need='Digit cards 2, 4, 5, 7, 9 (or paper squares).',
 answers='<div class="nums">'+''.join(f'<div><b>Starts with {p}</b>'+''.join(f'<span>{n:,}</span>' for n in sorted(A4) if n//1000==p)+'</div>' for p in (45,47,49,52,54))+'</div>',count='30 numbers: 6 for each start. A good goal is 10.',
 moreA=f'{c4:,}. It is only {50000-c4} away from 50,000.',stuck='“Look at the first 2 cards. Is 47 thousand in the yellow part of the line?”',ask2='“You used 47 first. How many numbers can you make that start with 47?”',
 watch='Only using numbers that start with 5. 47,529 is less than 50,000 and still rounds up to it. 57,249 rounds to 60,000.',saya='“52,479 rounds to 50,000 because it is between 45,000 and 55,000.”')
# 2 add to 9,999
W=[(int(''.join(map(str,p[:4]))),int(''.join(map(str,p[4:])))) for p in I.permutations(range(1,9)) ]; W=[w for w in W if w[0]+w[1]==9999 and w[0]>w[1]]; assert len(W)==192
best=min(W,key=lambda w:w[0]-w[1]); assert best==(5123,4876),best
def n4(n=''): s=str(n).ljust(4); return f'<span class="jb"><i>{s[0].strip()}</i></span><b class="cm">,</b><span class="jb">'+''.join(f'<i>{c.strip()}</i>' for c in s[1:])+'</span>'
co=lambda a='',b='':f'<div class="colsum"><div>{n4(a)}</div><div><b class="op">+</b>{n4(b)}</div><hr><b class="tot">9,999</b></div>'
add(**G,id='g4-addition',unit='Addition and Subtraction',std='4.NBT.B.4',ask='Use all 8 cards. Add 2 numbers to make 9,999. Find different ways.',pic=cards(range(1,9)),
 slide=yl(co(3174,6825)[:0],co(6825,3174),co(),co()),paper=yl(co(6825,3174),co(),co(),co()),more='Which 2 numbers are closest to each other?',moreP=f'<div class="rowx"><div>{n4()}</div>and<div>{n4()}</div></div>',
 say='“____ plus ____ is 9,999.”',need='Number cards 1 to 8 (or paper squares).',answers=lst([f'{a:,} + {b:,}' for a,b in [(5123,4876),(8765,1234),(7531,2468),(6825,3174),(5387,4612),(8264,1735)]],2),
 count='There are many ways: 192. In every place, the 2 digits make 9: 1 and 8, 2 and 7, 3 and 6, 4 and 5.',moreA=f'5,123 and 4,876. They are only {5123-4876} apart.',
 stuck='“Look at the ones. Which 2 cards make 9?”',ask2='“Swap the 2 ones cards. Is the sum still 9,999?”',watch='Cards that make 19 in one place. No place needs regrouping here.',saya='“5,387 plus 4,612 is 9,999.”')
assert all(a+b==9999 and len(set(str(a)+str(b)))==8 for a,b in [(5123,4876),(8765,1234),(7531,2468),(6825,3174),(5387,4612),(8264,1735)])
# 3 factors
fac=lambda n:[d for d in range(1,n+1) if n%d==0]; F4=[n for n in range(1,31) if len(fac(n))==4]; assert F4==[6,8,10,14,15,21,22,26,27]; mx=max(len(fac(n)) for n in range(1,31)); M=[n for n in range(1,31) if len(fac(n))==mx]; assert M==[24,30]
hund=svg(10*44+4,3*36+4,''.join(f'<rect x="{(i%10)*44+2}" y="{i//10*36+2}" width="44" height="36" fill="{"#F9E3A8" if i==5 else "#fff"}" stroke="#222" stroke-width="1.6"/><text x="{(i%10)*44+24}" y="{i//10*36+21}" text-anchor="middle" dominant-baseline="central" font-size="19" font-weight="700">{i+1}</text>' for i in range(30)))
add(**G,id='g4-multiplication-a',unit='Multiplication and Division A',std='4.OA.B.4',ask='Find numbers that have exactly 4 factors.',sub='Use the numbers 1 to 30.',pic=hund,**tb(['Number','Factors'],(6,'1, 2, 3, 6'),2,6,cls='wide'),
 more='Which 2 numbers have the most factors?',moreP='<div class="rowx"><span class="ln"></span>and<span class="ln"></span></div>',say='“____ has 4 factors: ____, ____, ____ and ____.”',need='A multiplication chart, if the student needs it.',
 answers=ans(['Number','Factors'],[(n,', '.join(map(str,fac(n)))) for n in F4]),count='9 numbers.',moreA=f'24 and 30. Each has {mx} factors. 24: {", ".join(map(str,fac(24)))}. 30: {", ".join(map(str,fac(30)))}.',
 stuck='“Try 10. What times what makes 10? Find all the pairs.”',ask2='“Multiply 2 different prime numbers. How many factors does the answer have?”',watch='Forgetting 1 and the number itself. 7 has only 2 factors: 1 and 7.',saya='“15 has 4 factors: 1, 3, 5 and 15.”')
# 4 multiply
L=[2,3,4,6,8]; Q=sorted([((10*a+b),c,(10*a+b)*c) for a,b,c in I.permutations(L,3) if 100<(10*a+b)*c<200],key=lambda x:x[2]); assert len(Q)==22
mm=lambda a='',b='',c='',t='':'<div class="eq">'+f'<span class="jb"><i>{a}</i><i>{b}</i></span><b>×</b>{dbox(c)}<b>=</b><span class="jb">'+''.join(f'<i>{x}</i>' for x in (list(str(t)) if t else ['']*3))+'</span></div>'
add(**G,id='g4-multiplication-b',unit='Multiplication and Division B',std='4.NBT.B.5',ask='Pick 3 cards. Multiply. Get answers between 100 and 200.',pic=cards(L),slide='<div>'+mm(2,6,4,104)+mm()*3+'</div>',paper='<div class="cols2">'+mm(2,6,4,104)+mm()*9+'</div>',
 more='Which answer is closest to 200?',moreP=mm(),say='“____ times ____ is ____.”',need='Number cards 2, 3, 4, 6, 8. Paper to work out each answer.',answers=lst([f'{a} × {b} = {c}' for a,b,c in Q],3),count='22 ways. A good goal is 8.',
 moreA=f'192. It is 8 away. There are 3 ways: '+', '.join(f'{a} × {b}' for a,b,c in Q if c==192)+'.',stuck='“Try 30 times 4 in your head. Is it between 100 and 200?”',ask2='“Move the cards. Is 32 × 6 the same as 36 × 2?”',watch='Not regrouping: 26 × 4 is 104, not 824.',saya='“48 times 3 is 144.”')
assert sum(c==192 for *_,c in Q)==3 and Q[-1][2]==192
# 5 decompose 7/8
def parts(n,m=None):
    m=m or n
    if n==0: yield (); return
    for k in range(min(n,m),0,-1):
        for r in parts(n-k,k): yield (k,)+r
P=[p for p in parts(7) if len(p)>1]; assert len(P)==14
B='#7FB0E3';Y='#F6C453';Gn='#8CC68A'
f8=lambda k:fr(k,8); sm=lambda p:'<b class="op">+</b>'.join(fr(k,8) for k in p)
eq7=lambda n,p=None:f'<div class="rowx">{fr(7,8)}<b class="op">=</b>'+(sm(p) if p else '<b class="op">+</b>'.join(fr('',8) for _ in range(n)))+'</div>'
add(**G,id='g4-fractions-a',unit='Fractions A',std='4.NF.B.3',ask='Break 7/8 into parts. Find different ways.'.replace('7/8',fr(7,8,'t')),pic=label(bar(8,[B]*4+[Y]*2+[Gn],560,52),''),
 slide=eq7(3,(4,2,1))+'<div class="hexes">'+eq7(2)+eq7(3)+'</div>',paper=eq7(3,(4,2,1))+'<div class="cols2 gap">'+eq7(2)*3+eq7(3)*3+'</div>'+eq7(4),
 more='Use only one kind of part. All the parts are the same.',moreP='<div class="x100">'+bar(8,[],560,46)+'</div>',say='“7 eighths is ____ eighths and ____ eighths.”',need='3 crayons. Fraction strips help.',
 answers=lst([' + '.join(f'{k}/8' for k in p) for p in P],2),count='14 ways. The parts can be in any order.',moreA='1/8 + 1/8 + 1/8 + 1/8 + 1/8 + 1/8 + 1/8. That is seven parts of 1/8.',
 stuck='“Color 7 parts of the bar. Use 2 colors. How many of each color?”',ask2='“Can you break 4/8 into 2 smaller parts?”',watch='Adding the bottom numbers. 4/8 + 3/8 is 7/8, not 7/16.',saya='“7 eighths is 5 eighths and 2 eighths.”')
# 6 fraction of
E12=[('1/2',24),('1/3',36),('1/4',48),('1/5',60),('2/3',18),('3/4',16),('2/5',30),('3/5',20),('4/5',15),('6/8',16)]
assert all(int(a.split('/')[0])*n==12*int(a.split('/')[1]) for a,n in E12)
of=lambda a='',b='',n='':f'<div class="rowx">{fr(a,b)} of <span class="jb"><i>{str(n)[:1]}</i><i>{str(n)[1:]}</i></span> = 12</div>'
def grp(n,k,on): return svg(n*46+6,30*k+8,''.join(f'<rect x="{i*46+4}" y="4" width="40" height="{30*k}" rx="8" fill="{"#D8E8F8" if i<on else "#fff"}" stroke="#222" stroke-width="2.5"/>'+''.join(f'<circle cx="{i*46+24}" cy="{19+30*j}" r="9" fill="#1F4E8C"/>' for j in range(k)) for i in range(n)))
add(**G,id='g4-fractions-b',unit='Fractions B',std='4.NF.B.4',ask='The answer is 12. What fraction of what number is it?',sub='Find different ways.',pic='',
 slide=side(label(grp(3,6,2),'2 thirds of 18 is 12'),'<div class="col">'+of(2,3,18)+of()*2+'</div>'),paper=side(label(grp(3,6,2),'2 thirds of 18 is 12'),of(2,3,18))+'<div class="cols2 gap">'+of()*8+'</div>',
 more='Use a fraction with 3 on top.',moreP=of(3),say='“____ of ____ is 12.”',need='30 counters help.',answers=lst([f'{a} of {n} = 12' for a,n in E12],3),count='There are many ways. Here are some.',
 moreA='3/4 of 16, 3/5 of 20, 3/6 of 24, 3/8 of 32 and more.',stuck='“12 is half of what number?”',ask2='“12 is 1 part of 3. How many are in all 3 parts?”',watch='1/3 of 12, which is 4. Here 12 is the answer.',saya='“3 fourths of 16 is 12.”')
# 7 decimals
D=sorted(int(f'{a}{b}') for a,b in I.permutations('34567',2) if 40<int(a+b)<60); assert D==[43,45,46,47,53,54,56,57]
dd=lambda a='',b='':f'<div class="rowx"><b class="op">0.</b><span class="jb"><i>{a}</i><i>{b}</i></span></div>'
add(**G,id='g4-decimals',unit='Decimals (tenths and hundredths)',std='4.NF.C.7',ask='Pick 2 cards. Make decimals between 0.4 and 0.6.',pic=cards([3,4,5,6,7])+nline(30,70,1,10,hi=(40,60),fmt=lambda v:f'0.{v//10}',bold=50),
 slide='<div class="n5 four">'+dd(4,3)+dd()*5+'</div>',paper='<div class="n5 four">'+dd(4,3)+dd()*8+'</div>',more='Which 2 decimals are closest to 0.5?',moreP=f'<div class="rowx">{dd()} and {dd()}</div>',
 say='“____ is greater than 0.4 and less than 0.6.”',need='Number cards 3, 4, 5, 6, 7. A hundredths grid helps.',answers=lst([f'0.{n}' for n in D],4),count='8 decimals.',moreA='0.47 and 0.53. Each one is 0.03 away from 0.5.',
 stuck='“What can the first card be if the number is more than 0.4?”',ask2='“Which is greater, 0.5 or 0.47? How do you know?”',watch='Thinking 0.47 is greater than 0.5 because 47 is greater than 5. 0.5 is 0.50.',saya='“0.54 is greater than 0.4 and less than 0.6.”')
# 8 angles
V=[(a,b,c,d) for a in range(7) for b in range(5) for c in range(4) for d in range(3) if 30*a+45*b+60*c+90*d==180]; assert len(V)==11
def wedge(a,s=70,f='#D8E8F8',rot=0,t=True):
    x=lambda q,r:(r*math.cos(math.radians(q)),-r*math.sin(math.radians(q))); (u,v),(p,q)=x(rot,s),x(rot+a,s); m=x(rot+a/2,s*.62); return f'<path d="M0 0L{u:.1f} {v:.1f}A{s} {s} 0 0 0 {p:.1f} {q:.1f}Z" fill="{f}" stroke="#222" stroke-width="3" stroke-linejoin="round"/>'+(f'<text x="{m[0]:.1f}" y="{m[1]:.1f}" text-anchor="middle" dominant-baseline="central" font-size="{17 if a>30 else 14}" font-weight="700">{a}°</text>' if t else '')
def sector(l,s=100):
    o='';r=0
    for a,c in zip(l,['#F6C453','#8CC68A','#D8E8F8','#F0A6A6']*2): o+=wedge(a,s,c,r); r+=a
    return f'<svg viewBox="{-s-8} {-s-6} {2*s+16} {s+14}" width="{2*s+16}" height="{s+14}">{o}<path d="M{-s-4} 0H{s+4}" stroke="#222" stroke-width="4"/></svg>'
pcs='<div class="cards" style="gap:26px">'+''.join(f'<svg viewBox="-6 -76 84 84" width="84" height="84">{wedge(a)}</svg>' for a in(30,45,60,90))+'</div>'
add(**G,id='g4-shape',unit='Shape',std='4.MD.C.7',ask='Make a straight line with these angles. Find different ways.',sub='A straight line is 180°. You can use an angle more than 1 time.',pic=pcs,
 slide=side(sector((90,60,30),120),table(['30°','45°','60°','90°','Total'],[(1,0,1,1,'180°')],[['','','','','180°']]*2)),paper=side(sector((90,60,30),120),sector([],120))+table(['30°','45°','60°','90°','Total'],[(1,0,1,1,'180°')],[['','','','','180°']]*6),
 more='Use exactly 3 angles.',moreP=table(['30°','45°','60°','90°','Total'],[],[['','','','','180°']]*2),say='“____ and ____ and ____ make 180 degrees.”',need='A protractor and a ruler, or cut-out angles.',
 answers=ans(['30°','45°','60°','90°','Angles in all'],[(*w,sum(w)) for w in sorted(V,key=sum)]),count='11 ways.',moreA='3 ways: 90 + 60 + 30, 90 + 45 + 45, and 60 + 60 + 60.',
 stuck='“Start with 90°. How many more degrees do you need?”',ask2='“Can you change one 60° angle for two 30° angles?”',watch='Stopping at 90°. That is a right angle, not a straight line.',saya='“60 and 60 and 60 make 180 degrees.”')
assert sum(sum(w)==3 for w in V)==3
# 9 symmetry
half=[(2,1),(2,2),(1,2),(0,3)]; full=half+[(5-x,y) for x,y in half]
sy=lambda on,c=32:cells(6,5,c,on,axis=3)
exs=[[(2,0),(2,1),(2,2),(2,3)],[(2,1),(1,1),(1,2),(1,3)],[(0,0),(1,1),(2,2),(1,3)]]; mir=lambda h:h+[(5-x,y) for x,y in h]
add(**G,id='g4-position',unit='Position and Direction',std='4.G.A.3',ask='Color 8 squares. Make both sides match.',sub='The red line is the line of symmetry. Make each one different.',pic='',slide=yl(*([sy(full,40)]+[sy([],40)]*2)),paper='<div class="cols2 gap big2">'+sy(full,36)+sy([],36)*5+'</div>',
 more='Color 8 squares. Make 2 lines of symmetry.',moreP=cells(6,6,28),say='“My picture has a line of symmetry because both sides ____.”',need='A crayon. A small mirror helps.',answers=yl(*[cells(6,5,22,mir(h),'#F0A6A6',3) for h in exs]),
 count='There are many ways. Check: 4 squares on each side, the same distance from the red line.',moreA='Many ways. For example, color the 8 squares of a plus sign shape: 2 up, 2 down, 2 left, 2 right around the middle 4 squares.',
 stuck='“Color 1 square next to the red line. Now color its match on the other side.”',ask2='“This square is 2 away from the line. Where is its match?”',watch='Sliding the picture across instead of flipping it.',saya='“My picture has a line of symmetry because both sides match.”')
# 10 area
R=[(36//w,w) for w in range(1,7) if 36%w==0]; assert len(R)==5
add(**G,id='g4-perimeter',unit='Perimeter and Area',std='4.MD.A.3',ask='A garden has an area of 36 square meters. What size can it be?',sub='Find as many rectangles as you can.',pic='',
 slide=side(grid(14,6,27,[(1,1,12,3)]),table(['Length','Width','Perimeter'],[(12,3,30)],[('','','')]*3)),paper=grid(20,11,30,[(1,1,12,3)])+table(['Length','Width','Area','Perimeter'],[(12,3,36,30)],[('','',36,'')]*5),
 more='Which garden needs the shortest fence?',moreP='<div class="hexes"><span class="ln"></span><b class="wd">by</b><span class="ln"></span></div>',say='“The area is the same, but the perimeter is ____.”',need='A ruler and grid paper. The 36 by 1 garden does not fit on the grid, so write it in the table.',
 answers=ans(['Length','Width','Area','Perimeter'],[(a,b,36,2*(a+b)) for a,b in R]),count='5 rectangles with whole-number sides. 12 by 3 and 3 by 12 are the same rectangle.',moreA='6 by 6. The fence is 24 meters.',
 stuck='“What times what makes 36?”',ask2='“The garden gets closer to a square. What happens to the perimeter?”',watch='Adding only 2 sides. 12 + 3 is 15, but the perimeter is 30.',saya='“The area is the same, but the perimeter is different.”')
# 11 two-way table
Tt=[(g,18-g,14-g,16-(18-g)) for g in range(0,19) if min(18-g,14-g,16-(18-g))>=0]; assert len(Tt)==13
def two(v=None,cls=''):
    a,b,c,d=v or ('',)*4; k='ex' if v else ''
    return f'<table class="{cls}"><tr><th></th><th>Bus</th><th>Car</th><th>Total</th></tr><tr><th>Grade 3</th><td class="{k}">{a}</td><td class="{k}">{c}</td><td><b>14</b></td></tr><tr><th>Grade 4</th><td class="{k}">{b}</td><td class="{k}">{d}</td><td><b>16</b></td></tr><tr><th>Total</th><td><b>18</b></td><td><b>12</b></td><td><b>30</b></td></tr></table>'
add(**G,id='g4-statistics',unit='Statistics',std='4.OA.A.3',ask='30 students come to school. Fill in the table. Find different ways.',pic='',slide=side(two((10,8,4,8)),two()),paper=two((10,8,4,8))+two()+two(),
 more='The same number of Grade 3 and Grade 4 students take the bus.',moreP=two(),say='“____ Grade 3 students take the bus, so ____ take a car.”',need='30 counters help.',
 answers=ans(['Grade 3 bus','Grade 4 bus','Grade 3 car','Grade 4 car'],Tt,'nar'),count='13 ways.',moreA='9 and 9 on the bus. Then 5 Grade 3 students and 7 Grade 4 students take a car.',
 stuck='“Try 6 Grade 3 students on the bus. How many Grade 3 students are left?”',ask2='“Move 1 Grade 3 student from the bus to a car. What else must change?”',watch='Rows that add up but columns that do not. Check both ways.',saya='“6 Grade 3 students take the bus, so 8 take a car.”')
assert (9,9,5,7) in Tt and (10,8,4,8) in Tt
# 12 kilogram
K=[(a,b,c) for a in range(11) for b in range(6) for c in range(3) if 100*a+200*b+500*c==1000]; assert len(K)==10
wt=lambda g,s:f'<svg viewBox="0 0 {s} {s*1.05:.0f}" width="{s}" height="{s*1.05:.0f}"><rect x="{s*.36:.0f}" y="3" width="{s*.28:.0f}" height="{s*.2:.0f}" rx="5" fill="#9aa3ad" stroke="#222" stroke-width="3"/><path d="M{s*.2:.0f} {s*.24:.0f}H{s*.8:.0f}L{s-4} {s-2}H4Z" fill="#CBD3DB" stroke="#222" stroke-width="3" stroke-linejoin="round"/><text x="{s/2}" y="{s*.7:.0f}" text-anchor="middle" font-size="19" font-weight="700">{g} g</text></svg>'
kh=['500 g','200 g','100 g','Total']
add(**G,id='g4-units',unit='Converting Units',std='4.MD.A.1',ask='Use the weights to make 1 kilogram. Find different ways.',sub='1 kilogram (kg) = 1,000 grams (g)',pic='<div class="cards" style="align-items:flex-end;gap:26px">'+wt(500,104)+wt(200,96)+wt(100,90)+'</div>',
 **tb(kh,(1,2,1,'1 kg'),3,7,['','','','1 kg']),more='Use exactly 6 weights.',moreP=table(kh,[],[('','','','1 kg')]),say='“____ grams is 1 kilogram.”',need='Real weights and a balance, if you have them.',
 answers=ans(['500 g','200 g','100 g','Weights in all'],[(c,b,a,a+b+c) for a,b,c in sorted(K,key=sum)]),count='10 ways.',moreA=f'{sum(sum(k)==6 for k in K)} ways: '+', or '.join(' and '.join(f'{n} of {t}' for n,t in((c,"500 g"),(b,"200 g"),(a,"100 g")) if n) for a,b,c in K if a+b+c==6)+'.',
 stuck='“Use 1 weight of 500 grams. How many more grams do you need?”',ask2='“Can you change one 200 g weight for 100 g weights?”',watch='Making 100 grams or 10,000 grams. 1 kilogram is 1,000 grams.',saya='“500 and 500 grams is 1 kilogram.”')
# 13 patterns
Ru=[(d,list(range(2,21,d))) for d in range(1,19) if 18%d==0]; assert len(Ru)==6
seq=lambda l:', '.join(map(str,l)) if len(l)<11 else '2, 3, 4, 5, … 19, 20'
add(**G,id='g4-operations',unit='Operations and Algebra',std='4.OA.C.5',ask='Start at 2. Add the same number each time. Land on 20.',sub='Find different rules.',pic=nline(0,20,1,2,hops=[(2,5),(5,8),(8,11),(11,14),(14,17),(17,20)],w=700),
 **tb(['Rule','Pattern'],('Add 3','2, 5, 8, 11, 14, 17, 20'),2,5,cls='wide pat'),more='Start at 3. Land on 27.',moreP=table(['Rule','Pattern'],[],[('','')]*2,'wide pat'),say='“The rule is add ____. I land on 20.”',need='A number line.',
 answers=ans(['Rule','Pattern'],[(f'Add {d}',seq(l)) for d,l in Ru]),count='6 rules.',moreA='8 rules: add '+', '.join(str(d) for d in range(1,25) if 24%d==0)+'.',
 stuck='“How far is it from 2 to 20? Which numbers go into 18?”',ask2='“Which rule makes every number even?”',watch='Rules that jump over 20, like add 4: 2, 6, 10, 14, 18, 22.',saya='“The rule is add 6. I land on 20.”')
if __name__=='__main__': write('g4')
