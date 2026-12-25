from kit import *
from g1 import blocks,B
import itertools as I
G=dict(g='Grade 2',cls='g2',near=False)
# 1 place value
N=sorted([(h,t,4-h-t) for h in range(5) for t in range(5-h)],reverse=True); assert len(N)==15
bh=['Hundreds','Tens','Ones','Number']; val=lambda w:100*w[0]+10*w[1]+w[2]
add(**G,id='g2-place-value',unit='Place Value',std='2.NBT.A.1',ask='Use 4 blocks. What numbers can you make?',pic=side(label(blocks(1,0,0,7),'100'),label(blocks(0,1,0,7),'10'),label(blocks(0,0,1,7),'1')),**tb(bh,(2,1,1,211),3,7),more='Make the greatest number. Make the least number.',moreP=table(bh,[],[['']*4]*2),
 say='“____ hundreds, ____ tens and ____ ones make ____.”',need='Base ten blocks: 4 hundreds, 4 tens and 4 ones, or drawings of them.',answers=lst([f'{val(w)}' for w in N],5),count='15 numbers. A good goal is 8.',moreA='Greatest: 400 (4 hundreds). Least: 4 (4 ones).',
 stuck='“Use 2 hundreds. You have 2 more blocks. What can they be?”',ask2='“Change 1 ten block for 1 hundred block. How much greater is the number?”',watch='Leaving out the zero. 3 hundreds and 1 one is 301, not 31.',saya='“3 hundreds, 0 tens and 1 one make 301.”')
# 2 add to 100
Ns=[15,20,25,30,35,40,45,50]; W=[c for c in I.combinations(Ns,3) if sum(c)==100]; W4=[c for c in I.combinations(Ns,4) if sum(c)==100]
assert (20,35,45) in W
wc='<div class="cards wide2">'+''.join(f'<span>{n}</span>' for n in Ns)+'</div>'
add(**G,id='g2-addition-subtraction',unit='Addition and Subtraction',std='2.NBT.B.6',ask='Pick 3 different cards. Make 100. Find different ways.',pic=wc,slide=eq((20,35,45),t=100)+eq(('','',''),t=100)*3,paper=eq((20,35,45),t=100)+eq(('','',''),t=100)*4,more='Now pick 4 different cards. Make 100.',moreP=eq(('','','',''),t=100),
 say='“____ and ____ and ____ make 100.”',need='Paper to add. Base ten blocks help.',answers='<div class="two">'+''.join(eq(c,'red',100) for c in W)+'</div>',count=f'{len(W)} ways. The cards can be in any order.',moreA=f'{len(W4)} ways: '+', '.join(' + '.join(map(str,c)) for c in W4)+'.',
 stuck='“Pick 50. How many more to make 100? Find 2 cards that make 50.”',ask2='“Your cards end in 5, 5 and 0. What do 5 and 5 make?”',watch='Using 1 card that ends in 5. You need 0 or 2 of them to make 100.',saya='“15 and 35 and 50 make 100.”')
# 3 ruler
def ruler(pen=None,n=15,c=42):
    o='' 
    if pen: a,b=pen; x,y=a*c+20,b*c+20; o+=f'<path d="M{x} 6h{y-x-26}l26 14-26 14h-{y-x-26}z" fill="#F6C453" stroke="#222" stroke-width="2.5"/>'
    o+=f'<rect x="2" y="46" width="{n*c+36}" height="58" fill="#FFF8E1" stroke="#222" stroke-width="2.5"/>'
    for i in range(n*2+1): o+=f'<path d="M{20+i*c/2} 46v{20 if i%2==0 else 11}" stroke="#222" stroke-width="{2.5 if i%2==0 else 1.3}"/>'
    for i in range(n+1): o+=f'<text x="{20+i*c}" y="90" text-anchor="middle" font-size="19" font-weight="700">{i}</text>'
    return svg(n*c+40,108,o)
rl=[(a,a+7) for a in range(9)]; rh=['Start','Stop','Length']
add(**G,id='g2-length',unit='Length and Perimeter',std='2.MD.A.1',ask='A pencil is 7 cm long. Where can it start and stop on the ruler?',sub='Start on a number.',pic=ruler((3,10)),**tb(rh,(3,10,'7 cm'),3,8,['','','7 cm']),more='Now the pencil is 9 cm long.',moreP=table(rh,[],[['','','9 cm']]*2),
 say='“It starts at ____ and stops at ____. It is 7 cm long.”',need='A ruler that shows 0 to 15 cm. A paper strip 7 cm long to slide.',answers=ans(rh,[(*w,'7 cm') for w in rl]),count='9 places on this ruler.',moreA='7 places: 0 to 9, 1 to 10, 2 to 11, 3 to 12, 4 to 13, 5 to 14 and 6 to 15.',
 stuck='“Put the pencil at 0. Where does it stop? Now slide it 1 cm.”',ask2='“Stop take away start. What do you get every time?”',watch='Reading only the stop number. A pencil from 3 to 10 is 7 cm, not 10 cm.',saya='“It starts at 5 and stops at 12. It is 7 cm long.”')
# 4 approved sample
M=[(a,b,20-10*a-5*b) for a in range(2,-1,-1) for b in range(4,-1,-1) if 20-10*a-5*b>=0]; assert len(M)==9
mh=['QR 10','QR 5','QR 1','Total']
add(**G,id='g2-money',unit='Money',std='2.MD.C.8',ask='Make QR 20. Find as many ways as you can.',pic=NOTES,**tb(mh,(1,2,0,'QR 20'),3,6,['','','','QR 20']),more='Now make QR 20 with 8 notes.',moreP=table(mh,[],[('','','','QR 20')]),say='“I know I found them all because ____.”',
 need='Play notes: 2 of QR 10, 4 of QR 5, 20 of QR 1.',answers=ans(['QR 10','QR 5','QR 1','Notes in all'],[(*w,sum(w)) for w in M]),count='9 ways.',moreA='1 way: 3 notes of QR 5 and 5 notes of QR 1. 15 + 5 = 20.',stuck='“Use 1 note of QR 10. How much more do you need?”',
 ask2='“Can you change one QR 5 note for QR 1 notes?”',watch='Counting the notes, not the money. 1 note of QR 10 is 10, not 1.',saya='“I know I found them all because I went in order: 2 tens, then 1 ten, then no tens.”')
assert [w for w in M if sum(w)==8]==[(0,3,5)]
# 5 time
C=[0,1,2,3,5]; ti=sorted((h,10*a+b) for h,a,b in I.permutations(C,3) if h and b in(0,5)); near=min(ti,key=lambda t:abs(t[0]*60+t[1]-180)); assert near==(3,5) and (2,50) in ti,(near,ti)
fm=lambda t:f'{t[0]}:{t[1]:02d}'
dg=lambda t='   ':f'<div class="rowx">{dbox(t[0])}<b class="op">:</b><span class="jb"><i>{t[1].strip()}</i><i>{t[2].strip()}</i></span></div>'
add(**G,id='g2-time',unit='Time',std='2.MD.C.7',ask='Use 3 cards. Make times that end in 0 or 5.',sub='Find different times.',pic=cards(C),slide=side(clock(1,25,170),'<div class="col">'+dg('125')+dg()*2+'</div>','<div class="col">'+dg()*3+'</div>'),paper=side(clock(1,25,150),dg('125'))+'<div class="cols2 gap">'+dg()*10+'</div>',
 more='Which time is closest to 3 o’clock?',moreP=side(dg(),clock(None,0,110)),say='“It is ____ minutes past ____.”',need='Number cards 0, 1, 2, 3, 5. A play clock to check.',answers=lst([fm(t) for t in ti],5),count=f'{len(ti)} times. A good goal is 8.',moreA='3:05. It is only 5 minutes after 3 o’clock. 2:50 is 10 minutes before.',
 stuck='“Put 5 at the end. Now pick the hour.”',ask2='“You made 1:25. Where is the long hand?”',watch='The long hand on 25 minutes points to 5, not to 25. Count by fives.',saya='“It is 25 minutes past 1.”')
# 6 statistics
S=[(c,c+3,9-2*c) for c in range(5)]; assert all(sum(s)==12 for s in S)
nm=['Cats','Dogs','Fish']; bg=lambda v=None,h=210:bargraph(v,nm,10,1,260,h)
add(**G,id='g2-statistics',unit='Statistics',std='2.MD.D.10',ask='12 students pick a pet. Dogs get 3 more than cats. Make different graphs.',pic='',slide=side(bg((3,6,3)),bg(),bg()),paper='<div class="cols2 gap">'+bg((3,6,3))+bg()*3+'</div>',more='Dogs and fish get the same.',moreP=table(nm+['Total'],[],[('','','',12)]),
 say='“____ students pick dogs. ____ students pick cats. That is 3 more.”',need='12 cubes to move. A ruler and a crayon.',answers=ans(nm+['Total'],[(*s,12) for s in S]),count='5 ways.',moreA='2 cats, 5 dogs and 5 fish. 2 + 5 + 5 = 12.',stuck='“Give cats 2. How many do dogs get? How many students are left for fish?”',
 ask2='“Give cats 1 more. What must you do to dogs? What happens to fish?”',watch='3 dogs, not 3 more dogs than cats. Compare the two bars.',saya='“5 students pick dogs. 2 students pick cats. That is 3 more.”')
# 7 shape
sh=[('3 sides',[(1,0),(1,3),(4,3)]),('4 sides',[(1,0),(4,0),(4,3),(1,3)]),('5 sides',[(1,3),(1,1),(2.5,0),(4,1),(4,3)]),('6 sides',[(1,0),(2,0),(2,2),(4,2),(4,3),(1,3)])]
dgd=lambda i,on,c=40,k='#1F4E8C':label(dotgrid(5,3,c,[sh[i][1]] if on else [],k),sh[i][0])
add(**G,id='g2-shape',unit='Shape',std='2.G.A.1',ask='Draw shapes with a right angle. Use 3, 4, 5 and 6 sides.',sub='A right angle is a square corner.',pic='',slide='<div class="cols2 gap">'+dgd(0,1,34)+''.join(dgd(i,0,34) for i in(1,2,3))+'</div>',paper='<div class="cols2 gap">'+dgd(0,1,46)+''.join(dgd(i,0,46) for i in(1,2,3))+dgd(1,0,46)+dgd(2,0,46)+'</div>',
 more='Draw a shape with 4 sides and only 2 right angles.',moreP=dotgrid(5,3,36),say='“My shape has ____ sides and ____ right angles.”',need='A ruler. The corner of a paper to check each right angle.',answers='<div class="cards" style="gap:16px">'+''.join(dgd(i,1,22,'#C62828') for i in range(4))+'</div>',
 count='There are many ways. Here is one for each number of sides.',moreA='Many ways. Draw a line across the top, a longer line across the bottom, and make 1 side go straight up. That side has the 2 right angles.',stuck='“Put the corner of the paper on a dot. Draw the 2 sides. Now close the shape.”',
 ask2='“Can a shape with 3 sides have 2 right angles? Try it.”',watch='Shapes that are not closed, and sides that are not straight.',saya='“My shape has 6 sides and 5 right angles.”')
# 8 equal shares
def cut(lab,c=26,cols=('#fff',)*4,sw='#222'):
    n=len(lab); o=''.join(f'<rect x="{x*c+3}" y="{y*c+3}" width="{c}" height="{c}" fill="{cols[lab[y][x]]}" stroke="#b9c8da" stroke-width="1.2"/>' for y in range(4) for x in range(4))
    for y in range(4):
        for x in range(4):
            if x<3 and lab[y][x]!=lab[y][x+1]: o+=f'<path d="M{(x+1)*c+3} {y*c+3}v{c}" stroke="{sw}" stroke-width="4" stroke-linecap="round"/>'
            if y<3 and lab[y][x]!=lab[y+1][x]: o+=f'<path d="M{x*c+3} {(y+1)*c+3}h{c}" stroke="{sw}" stroke-width="4" stroke-linecap="round"/>'
    return svg(4*c+6,4*c+6,o+f'<rect x="3" y="3" width="{4*c}" height="{4*c}" fill="none" stroke="{sw}" stroke-width="4"/>')
def lab(s): r=[[int(c) for c in l] for l in s.split()]; assert all(sum(l.count(k) for l in r)==4 for k in range(4)); return r
Lb=[lab(x) for x in('0123 0123 0123 0123','0000 1111 2222 3333','0011 0011 2233 2233','0001 0221 0321 3331'.replace('0221 0321','0221 0321'),'0011 0011 2222 3333')] if 0 else [lab(x) for x in('0123 0123 0123 0123','0000 1111 2222 3333','0011 0011 2233 2233','0111 0001 2333 2223','0123 0123 0123 0123'[:0] or '0001 0111 2223 2333')]
mix=lab('0011 0011 2222 3333'); no=[[0]*4]*4; Q=['#7FB0E3','#F6C453','#8CC68A','#F0A6A6']
add(**G,id='g2-fractions-a',unit='Fractions A',std='2.G.A.3',ask='Cut the square into 4 equal parts. Find different ways.',sub='Draw on the lines.',pic='',slide=side(cut(Lb[0],36,Q),*[cut(no,36)]*3),paper='<div class="cols3">'+cut(Lb[0],38,Q)+cut(no,38)*8+'</div>',more='Make 4 equal parts. The parts are not all the same shape.',moreP=side(cut(no,28),cut(no,28)),
 say='“Each part is one ____ of the square.”',need='4 crayons. Square paper to fold.',answers='<div class="cards" style="gap:22px">'+''.join(cut(l,20,Q) for l in Lb)+'</div>',count='There are many ways. Check: each part has 4 small squares.',moreA='Many ways. For example: 2 big squares on top and 2 long strips below. Each part still has 4 small squares.<span style="display:block;margin-top:8px">'+cut(mix,18,Q)+'</span>',
 stuck='“There are 16 small squares. Share them into 4 parts. How many in each part?”',ask2='“These 2 parts look different. Are they equal? Count the small squares.”',watch='4 parts that are not equal. Count the small squares in every part.',saya='“Each part is one fourth of the square.”')
# 9 arrays
ar=lambda n:[(r,n//r) for r in range(1,n+1) if n%r==0]
def arr(r,c,s=30): return svg(c*s+4,r*s+4,''.join(f'<circle cx="{x*s+s/2+2}" cy="{y*s+s/2+2}" r="{s*.36}" fill="#1F4E8C"/>' for x in range(c) for y in range(r)))
rw=['Rows','In each row','Total']
add(**G,id='g2-multiplication',unit='Multiplication and Division A',std='2.OA.C.4',ask='Put 12 counters in equal rows. Find different ways.',pic='',slide=side(label(arr(3,4,40),'3 rows of 4'),table(rw,[(3,4,12)],[('','',12)]*3)),paper=side(label(arr(3,4,30),'3 rows of 4'),cells(12,6,26))+table(rw,[(3,4,12)],[('','',12)]*5),more='Now use 16 counters. Which way makes a square?',moreP='<div class="rowx"><span class="ln"></span><b>rows of</b><span class="ln"></span></div>',
 say='“____ rows of ____ make 12.”',need='16 counters for each pair.',answers=ans(rw,[(*a,12) for a in ar(12)]),count='6 ways.',moreA='4 rows of 4. The other ways are 1 row of 16, 2 rows of 8, 8 rows of 2 and 16 rows of 1.',stuck='“Make 2 rows. Put 1 counter in each row, then 1 more in each, until you use all 12.”',
 ask2='“Turn your picture. 3 rows of 4 is now 4 rows of what?”',watch='Rows that are not equal, like 5, 5 and 2.',saya='“2 rows of 6 make 12.”')
# 10 bus
oh=['At first','Get on','Get off','Now']
bus=svg(190,86,'<rect x="4" y="6" width="180" height="58" rx="10" fill="#F6C453" stroke="#222" stroke-width="3"/>'+''.join(f'<rect x="{16+i*33}" y="16" width="25" height="20" rx="3" fill="#E3EEFA" stroke="#222" stroke-width="2"/>' for i in range(5))+''.join(f'<circle cx="{x}" cy="68" r="14" fill="#444" stroke="#222" stroke-width="2"/>' for x in(46,142)))
add(**G,id='g2-operations',unit='Operations and Algebra',std='2.OA.A.1',ask='20 people are on a bus. Some get on. Some get off. Now there are 25.',sub='How many get on? How many get off? Find different ways.',pic=bus,**tb(oh,(20,8,3,25),3,6,[20,'','',25]),more='15 people get on or off in all. Find the way.',moreP=table(oh,[],[(20,'','',25)]),
 say='“____ get on and ____ get off. Now there are 25.”',need='A number line from 0 to 50, or counters.',answers=ans(oh,[(20,k+5,k,25) for k in range(1,9)]),count='There are many ways. The number that get on is always 5 more than the number that get off.',moreA='10 get on and 5 get off. 10 + 5 = 15 people, and 20 + 10 − 5 = 25.',
 stuck='“10 people get on. How many are on the bus? Now how many must get off to leave 25?”',ask2='“1 more person gets on. What must happen to keep 25?”',watch='Only 5 get on and 0 get off. The story says some people get off.',saya='“12 get on and 7 get off. Now there are 25.”')
if __name__=='__main__': print(len(W),W,W4,len(ti)); write('g2')
