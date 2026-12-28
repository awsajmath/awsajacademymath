from kit import *
import itertools as I
from fractions import Fraction as Fr
G=dict(g='Grade 3',cls='g3')
# 1 rounding
a=[n for n in range(250,350) if sum(map(int,str(n)))==9]; assert a==[252,261,270,306,315,324,333,342]
def b3(n=''): s=str(n).ljust(3); return '<span class="jb">'+''.join(f'<i>{c.strip()}</i>' for c in s)+'</span>'
R3=lambda ex,n:'<div class="n5 four">'+f'<div>{b3(ex)}</div>'+f'<div>{b3()}</div>'*n+'</div>'
add(**G,id='g3-place-value',unit='Place Value',std='3.NBT.A.1',near=False,ask='Find numbers that round to 300. The digits add up to 9.',sub='Round to the nearest 100.',
 pic=nline(200,400,10,5,w=640,hi=(250,350),bold=300),slide=R3(270,5),paper=R3(270,8),
 more='Which number is closest to 300?',moreP='<div class="n5 one"><div>'+b3()+'</div></div>',say='“____ rounds to 300 because it is closer to 300 than to ____.”',need='A pencil. Base-ten blocks help.',
 answers=lst([f'{n:,}' for n in a],4),count='8 numbers.',moreA='306. It is only 6 away from 300.',
 stuck='“Start with 2 hundreds. Which 2 digits make 7 more?” Then check the yellow part of the line.',ask2='“You have 252. Can you take 1 from the ones and give it to the tens?”',
 watch='Numbers like 243. The digits add up to 9, but 243 rounds to 200.',saya='“270 rounds to 300 because it is closer to 300 than to 200.”')
# 2 add
r={}
for p in I.permutations(range(1,7)):
    x,y=p[0]*100+p[1]*10+p[2],p[3]*100+p[4]*10+p[5]
    if x>y: r.setdefault(x+y,[]).append((x,y))
S=sorted(k for k in r if 500<=k<600); assert S==[507,516,561,570,579,588,597]
col=lambda x='   ',y='   ',t='   ':'<div class="colsum">'+f'{b3(x)}<div>{"<b class=op>+</b>"}{b3(y)}</div><hr>{b3(t)}</div>'
add(**G,id='g3-addition',unit='Addition and Subtraction',std='3.NBT.A.2',near=False,ask='Use all 6 cards. Make 2 numbers. Make sums from 500 to 600.',
 pic=cards(range(1,7)),slide='<div class="hexes">'+col(325,164,'')[:-0 or None].replace('325','325')+col()+col()+'</div>',paper='<div class="hexes">'+(col(425,136,561)+col()*5)+'</div>',
 more='Which sum is closest to 600?',moreP='<div class="n5 one"><div>'+b3()+'</div></div>',say='“____ plus ____ is ____.”',need='Number cards 1 to 6 (or paper squares).',
 answers=lst([f'{x} + {y} = {k}' for k in S for x,y in [r[k][0]]],2),count='7 different sums. There are many ways to make each one. Here is one way for each.',
 moreA=f'597, for example {r[597][0][0]} + {r[597][0][1]}. It is 3 away. The next sum up is 606, and that is 6 away.',
 stuck='“Pick the hundreds first. Which 2 hundreds make 4 or 5 hundreds?”',ask2='“What happens to the sum if you swap 2 of the ones cards?”',
 watch='Swapping ones for ones does not change the sum: 425 + 136 and 426 + 135 are both 561.',saya='“425 plus 136 is 561.”')
T[-1]['slide']='<div class="hexes">'+col(425,136,561)+col()*2+'</div>'
# 3 money
M=[(a,b,c,d) for a in range(3) for b in range(4) for c in range(11) for d in range(3) if 12*a+9*b+3*c+15*d==30]; assert len(M)==12
items='<div class="cards">'+''.join(f'<span class="item">{n}<small>QR {p}</small></span>' for n,p in(('Book',12),('Ball',9),('Pen',3),('Cap',15)))+'</div>'
items=items.replace('<div class="cards">','<div class="cards its">')
add(**G,id='g3-money',unit='Money',std='3.OA.D.8',near=False,ask='Spend exactly QR 30. Find different ways.',sub='You can buy more than 1 of the same thing.',pic=items,
 **tb(['Books','Balls','Pens','Caps','Total'],(1,2,0,0,'QR 30'),3,7,['','','','','QR 30']),
 more='Spend QR 30. Buy exactly 4 things.',moreP=table(['Books','Balls','Pens','Caps','Total'],[],[['','','','','QR 30']]),say='“I bought ____ and ____. I spent QR 30.”',need='Play notes help.',
 answers=ans(['Books','Balls','Pens','Caps','Things in all'],[(*w,sum(w)) for w in sorted(M,key=sum)]),count='12 ways.',
 moreA=f'{sum(sum(w)==4 for w in M)} ways: '+'; '.join(' + '.join(f'{n} {t}{"s" if n>1 else ""}' for n,t in zip(w,('book','ball','pen','cap')) if n) for w in M if sum(w)==4)+'.',
 stuck='“Buy 1 cap. How much money is left?”',ask2='“Can you change 1 ball for some pens?”',watch='Spending less than QR 30. The total must be exactly 30.',saya='“I bought 1 book and 2 balls. I spent QR 30.”')
# 4 arrays
F=[(a,24//a) for a in range(1,25) if 24%a==0]
arr=lambda r,c,s=26:svg(c*s+4,r*s+4,''.join(f'<circle cx="{x*s+s/2+2}" cy="{y*s+s/2+2}" r="{s*.36}" fill="#1F4E8C"/>' for x in range(c) for y in range(r)))
add(**G,id='g3-multiplication-a',unit='Multiplication and Division A',std='3.OA.A.1',near=False,ask='Put 24 dots in equal rows. Find as many ways as you can.',
 pic='',slide=side(label(arr(3,8),'3 rows of 8'),tb(['Rows','In each row','Total'],(3,8,24),3,5,['','',24])['slide']),paper=side(label(arr(3,8),'3 rows of 8'))+tb(['Rows','In each row','Multiply'],(3,8,'3 × 8 = 24'),3,7,['','','= 24'])['paper'],
 more='Now use 36 dots.',moreP=table(['Rows','In each row','Multiply'],[],[['','','= 36']]*2),say='“____ rows of ____ is 24.”',need='24 counters (36 for Go further), or grid paper to draw on.',
 answers=ans(['Rows','In each row','Multiply'],[(a,b,f'{a} × {b} = 24') for a,b in F]),count='8 ways. 3 rows of 8 and 8 rows of 3 look different, but both make 24.',
 moreA='9 ways: '+', '.join(f'{a} × {36//a}' for a in range(1,37) if 36%a==0)+'.',
 stuck='“Make 2 equal rows. How many dots are in each row?”',ask2='“You found 3 × 8. Turn it. What do you see?”',watch='Rows that are not equal, like 5 rows with 4 dots left over.',saya='“4 rows of 6 is 24.”')
# 5 three numbers
tr=lambda v:[c for c in I.combinations_with_replacement(range(1,10),3) if c[0]*c[1]*c[2]==v]; assert len(tr(36))==5 and len(tr(48))==4
mul=lambda c,t:'<div class="eq">'+'<b>×</b>'.join(dbox(x) for x in c)+f'<b>= {t}</b></div>'
add(**G,id='g3-multiplication-b',unit='Multiplication and Division B',std='3.OA.B.5',near=False,ask='Multiply 3 numbers. Make 36.',sub='Use the numbers 1 to 9. You can use a number 2 times.',
 pic=cards(range(1,10)),slide='<div>'+mul((1,4,9),36)+mul(('','',''),36)*2+'</div>',paper='<div>'+mul((1,4,9),36)+mul(('','',''),36)*4+'</div>',
 more='Now make 48.',moreP=mul(('','',''),48)*2,say='“____ times ____ times ____ is 36.”',need='A multiplication chart, if the student needs it.',
 answers='<div class="two">'+''.join(mul(c,36).replace('class="db ','class="db red ') for c in tr(36))+'</div>',count='5 ways. 1 × 4 × 9 and 9 × 4 × 1 are the same way.',
 moreA='4 ways: '+', '.join(' × '.join(map(str,c)) for c in tr(48))+'.',
 stuck='“Which 2 numbers make 36? Now break one of them into 2 numbers.”',ask2='“You know 4 × 9. Can you break apart the 4?”',watch='Adding the 3 numbers. The sign is ×.',saya='“2 times 2 times 9 is 36.”')
# 6 rule
Ru=[('× 4',20),('+ 9',14),('× 2, then + 6',16),('× 3, then + 3',18),('× 5, then − 3',22),('+ 3, then × 2',16)]
f=[lambda x:x*4,lambda x:x+9,lambda x:x*2+6,lambda x:x*3+3,lambda x:x*5-3,lambda x:(x+3)*2]; assert all(q(3)==12 and q(5)==v for q,(_,v) in zip(f,Ru))
mach=lambda a,b:svg(430,110,f'<path d="M10 55H120M310 55H420" stroke="#222" stroke-width="4"/><path d="M106 44l18 11-18 11zM402 44l18 11-18 11z" fill="#222"/><rect x="126" y="12" width="182" height="86" rx="12" fill="#EFE8F7" stroke="#6A4C93" stroke-width="4"/><text x="217" y="66" text-anchor="middle" font-size="32" font-weight="700" fill="#4F3573">Rule?</text><text x="50" y="38" text-anchor="middle" font-size="34" font-weight="700" fill="#1F4E8C">{a}</text><text x="358" y="38" text-anchor="middle" font-size="34" font-weight="700" fill="#1F4E8C">{b}</text>')
add(**G,id='g3-operations',unit='Operations and Algebra',std='3.OA.D.9',near=False,ask='3 goes in. 12 comes out. What can the rule be?',sub='Find different rules. Then put 5 in.',pic=mach(3,12),
 **tb(['Rule','3 goes in','5 goes in'],('× 4',12,20),3,6,['',12,'']),
 more='5 goes in and 20 comes out. Which rule fits both?',moreP='<div class="rowx">Rule <span class="ln w"></span></div>',say='“The rule can be ____.”',need='A pencil. Counters help.',
 answers=ans(['Rule','3 goes in','5 goes in'],[(a,12,b) for a,b in Ru]),count='There are many rules. These are the ones students find most. A rule can have 1 step or 2 steps.',
 moreA='× 4. 3 × 4 = 12 and 5 × 4 = 20.',stuck='“3 plus what is 12?”',ask2='“Can you multiply first, and then add?”',watch='A rule that works for 3 but was not used the same way for 5.',saya='“The rule can be add 9.”')
# 7 fractions
C=[1,2,3,4,6,8]; E=sorted({tuple(sorted([(a,b),(c,d)],key=lambda t:t[1])) for a,b,c,d in I.permutations(C,4) if a<b and c<d and a*d==b*c}); assert len(E)==8,E
tri=[t for t in I.permutations(C,6) if t[0]*t[3]==t[1]*t[2] and t[2]*t[5]==t[3]*t[4] and t[0]<t[1] and t[1]<t[3]<t[5]]; assert tri==[(1,2,3,6,4,8)],tri
feq=lambda a='',b='',c='',d='':f'<div class="rowx">{fr(a,b)}<b class="op">=</b>{fr(c,d)}</div>'
Bl='#7FB0E3'
add(**G,id='g3-fractions',unit='Fractions',std='3.NF.A.3.B',near=False,ask='Pick 4 different cards. Make 2 equal fractions. Find different ways.',
 pic=cards(C),slide=side(feq(1,3,2,6),'<div>'+bar(3,[Bl],300,38)+bar(6,[Bl]*2,300,38)+'</div>')+'<div class="hexes">'+feq()*4+'</div>',
 paper=side(feq(1,3,2,6),'<div>'+bar(3,[Bl],320,40)+bar(6,[Bl]*2,320,40)+'</div>')+'<div class="hexes g2c">'+feq()*6+'</div>',
 more='Use all 6 cards. Make 3 equal fractions.',moreP='<div class="rowx">'+fr()+'<b class="op">=</b>'+fr()+'<b class="op">=</b>'+fr()+'</div>',say='“____ is equal to ____.”',need='Number cards 1, 2, 3, 4, 6, 8. Fraction strips help.',
 answers='<div class="lst" style="grid-template-columns:repeat(4,auto);gap:10px 34px">'+''.join(f'<span class="rowx">{fr(*x)}={fr(*y)}</span>' for x,y in E)+'</div>',count='8 ways, with fractions less than 1.',
 moreA='1/2 = 3/6 = 4/8.',stuck='“Make 1 half. Which other cards make a half?”',ask2='“You have 1/3 = 2/6. What did you do to the 1 and the 3?”',watch='Adding the same number to the top and the bottom. 1/3 is not equal to 2/4.',saya='“1 half is equal to 3 sixths.”')
# 8 area
def hexom():
    s={frozenset([(0,0)])}
    for _ in range(5):
        n=set()
        for sh in s:
            for x,y in sh:
                for d in((1,0),(-1,0),(0,1),(0,-1)):
                    q=(x+d[0],y+d[1])
                    if q not in sh:
                        z=set(sh)|{q}; best=None
                        for _r in range(4):
                            z={(y,-x) for x,y in z}
                            for m in(z,{(-x,y) for x,y in z}):
                                mx,my=min(a for a,b in m),min(b for a,b in m); c=tuple(sorted((a-mx,b-my) for a,b in m)); best=c if best is None or c<best else best
                        n.add(frozenset(best))
        s=n
    return s
assert len(hexom())==35
ex=[(1,1),(2,1),(3,1),(1,2),(1,3),(2,3)]
some=[[(0,0),(1,0),(2,0),(0,1),(1,1),(2,1)],[(4+i,0) for i in range(6)],[(11,0),(11,1),(11,2),(12,2),(13,2),(14,2)],[(0,4),(1,4),(2,4),(1,5),(1,6),(1,7)],[(4,4),(5,4),(5,5),(6,5),(6,6),(7,6)],[(9,5),(10,5),(11,5),(12,5),(10,4),(11,6)]]
add(**G,id='g3-area',unit='Area',std='3.MD.C.6',near=False,ask='Draw shapes with an area of 6 squares. Make each one different.',pic='',
 slide=cells(22,10,30,ex),paper=cells(20,18,29,ex),more='Draw a letter with an area of 10 squares.',moreP=cells(18,6,24),say='“My shape has an area of ____ squares.”',need='A crayon. 6 square tiles help.',
 answers=cells(16,9,22,[q for s in some for q in s],'#F0A6A6'),count='35 different shapes. These are 6 of them. Any 6 squares that touch along full sides are right.',
 moreA='Many letters work. For example: L (6 down and 4 more across), T (5 across and 5 down), U (4 + 4 + 2).',
 stuck='“Color 1 square. Now color a square that touches it.” Stop at 6.',ask2='“Move 1 square. Is the area still 6?”',watch='Squares that only touch at a corner. The same shape turned around is not a new shape.',saya='“My shape has an area of 6 squares.”')
# 9 perimeter sample (approved 25 Dec)
P=[(10-w,w) for w in range(1,6)]
add(**G,id='g3-perimeter',unit='Length and Perimeter',std='3.MD.D.8',near=False,ask='Draw rectangles with a perimeter of 20. Find as many as you can.',pic='',
 slide=side(grid(19,11,27,[(1,1,9,1)]),table(['Length','Width','Area'],[(9,1,9)],[('','','')]*3)),paper=grid(24,10,27,[(1,1,9,1)])+table(['Length','Width','Perimeter','Area'],[(9,1,20,9)],[('','',20,'')]*5),
 more='Which rectangle has the most area?',moreP='<div class="hexes"><span class="ln"></span><b class="wd">by</b><span class="ln"></span></div>',say='“The perimeter is the same, but the area is ____.”',need='A pencil and a ruler. Extra grid paper.',
 answers=grid(23,9,20,[(0,0,5,5),(6,0,6,4),(13,0,7,3),(0,6,8,2),(9,6,9,1)],True)+ans(['Length','Width','Perimeter','Area'],[(a,b,2*(a+b),a*b) for a,b in P]),count='5 rectangles with whole-number sides. 9 by 1 and 1 by 9 are the same rectangle.',
 moreA='5 by 5. The area is 25 square units. A square is a rectangle too.',stuck='“One long side and one short side make half of 20. What is half of 20?”',ask2='“The length goes down by 1. What happens to the width?”',
 watch='Counting squares for the perimeter. Perimeter is the distance around, so count the edges.',saya='“The perimeter is the same, but the area is different.”')
# 10 time
hm=lambda t:f'{t//60}:{t%60:02d}'
add(**G,id='g3-time',unit='Time',std='3.MD.A.1',near=False,ask='A game takes 50 minutes. When can it start and end?',sub='Find different times. Start after 2:00.',
 pic='<div class="cards tm">'+label(clock(2,5,140),'Start 2:05')+'<b class="op">50 minutes</b>'+label(clock(2,55,140),'End 2:55')+'</div>',
 **tb(['Start','End','How long'],('2:05','2:55','50 minutes'),2,6,['','','50 minutes']),
 more='The game ends at 4:00. When does it start?',moreP='<div class="rowx">Start <span class="ln w"></span></div>',say='“It starts at ____ and ends at ____.”',need='A practice clock helps.',
 answers=ans(['Start','End'],[(hm(t),hm(t+50)) for t in(125,130,135,150,165,190)]),count='There are many answers. Add 50 minutes to the start time. Here are some.',
 moreA='3:10. Count back 50 minutes from 4:00.',stuck='“Start at 2:10. Count by tens to 50 minutes.”',ask2='“Can you find a game that starts before 3:00 and ends after 3:00?”',watch='Writing 2:80 for 2:30 and 50 minutes. 60 minutes make a new hour, so it is 3:20.',saya='“It starts at 2:30 and ends at 3:20.”')
# 11 graph
W=[(b+4,b,16-2*b) for b in range(0,9)]; assert all(sum(w)==20 and w[2]>=0 for w in W) and 20-(9+4)-9<0
N=['Apples','Bananas','Oranges']
add(**G,id='g3-statistics',unit='Statistics',std='3.MD.B.3',near=False,ask='20 students pick a fruit. Apples get 4 more than bananas.',sub='Find different ways. Draw a bar graph for one of them.',pic='',
 slide=side(bargraph((10,6,4),N,16,2,330,250),table(['Apples','Bananas','Oranges','Total'],[(10,6,4,20)],[('','','',20)]*3)),
 paper=table(['Apples','Bananas','Oranges','Total'],[(10,6,4,20)],[('','','',20)]*4)+side(label(bargraph((10,6,4),N,16,2,300,220),'10, 6 and 4'),label(bargraph(None,N,16,2,300,220),'Your graph')),
 more='Two fruits get the same number. Find a way.',moreP=table(['Apples','Bananas','Oranges','Total'],[],[('','','',20)]),say='“____ students pick apples. That is 4 more than bananas.”',need='A ruler and a crayon. 20 counters help.',
 answers=ans(['Apples','Bananas','Oranges','Total'],[(*w,20) for w in W]),count='9 ways.',moreA=f'{sum(len(set(w))<3 for w in W)} way: '+'; '.join(f'{a} apples, {b} bananas, {c} oranges' for a,b,c in W if len({a,b,c})<3)+'.',
 stuck='“Try 5 bananas. How many apples? How many students are left?”',ask2='“Take 1 student from bananas and 1 from apples. Where can they go?”',watch='4 apples in all. “4 more” means bananas and 4 more.',saya='“9 students pick apples. That is 4 more than bananas.”')
# 12 shape
q=[[(1,1),(4,1),(4,3),(1,3)]]
allq=[[(0,0),(2,0),(2,2),(0,2)],[(4,0),(7,0),(7,2),(4,2)],[(10,0),(11,2),(10,4),(9,2)],[(13,0),(16,0),(17,2),(14,2)],[(1,4),(3,4),(4,6),(0,6)],[(6,4),(8,5),(6,8),(4+1,5)][:0] or [(7,4),(8,5),(7,8),(6,5)],[(11,5),(15,4),(16,7),(13,6)]]
add(**G,id='g3-shape',unit='Shape',std='3.G.A.1',near=False,ask='Draw shapes with 4 sides. Make each one different.',pic='',slide=dotgrid(20,9,32,q),paper=dotgrid(16,15,38,q),
 more='Draw a shape with 4 equal sides. It is not a square.',moreP=dotgrid(16,4,36),say='“My shape is a ____. It has ____.”',need='A ruler. A geoboard helps.',
 answers=dotgrid(18,8,24,allq,'#C62828'),count='There are many. These are a square, rectangle, rhombus, parallelogram, trapezoid, kite, and a shape with no special name.',
 moreA='A rhombus. For example, go 1 dot across and 2 dots down for every side.',stuck='“Draw a line on the dots. Now draw 3 more lines to get back to the start.”',ask2='“Do any sides have the same length? Do you see right angles?”',
 watch='A shape with a gap, or with 5 sides. A square turned on its corner is still a square.',saya='“My shape is a trapezoid. It has 1 pair of parallel sides.”')
if __name__=='__main__': write('g3')
