from kit import *
import itertools as I
G=dict(g='Grade 1',cls='g1',near=False)
B='#7FB0E3'
def blocks(h,t,o,c=9):
    """base ten blocks: hundreds, tens, ones"""
    s='';x=2
    def sq(x,y,w,k=1): return f'<rect x="{x}" y="{y}" width="{w}" height="{w}" fill="{B}" stroke="#1F4E8C" stroke-width="1.3"/>'
    for _ in range(h): s+=''.join(sq(x+i*c,2+j*c,c) for i in range(10) for j in range(10)); x+=10*c+12
    for _ in range(t): s+=''.join(sq(x,2+j*c,c) for j in range(10)); x+=c+8
    x+=4
    for k in range(o): s+=sq(x+(k//5)*(c+5),2+c*10-(k%5+1)*(c+4)+4,c)
    x+=((o+4)//5)*(c+5)
    return svg(x+2,10*c+6,s)
if __name__=='__main__':
    # 1 tens and ones
    W=[(t,42-10*t) for t in range(4,-1,-1)]
    add(**G,id='g1-place-value',unit='Place Value',std='1.NBT.B.2',ask='Make 42 with tens and ones. Find different ways.',pic=blocks(0,4,2,10),**tb(['Tens','Ones','Number'],(4,2,42),2,4,['','',42]),more='Now make 56.',moreP=table(['Tens','Ones','Number'],[],[['','',56]]*2),
     say='“____ tens and ____ ones make 42.”',need='Tens rods and ones cubes: 4 rods and 42 cubes, or sticks tied in tens.',answers=ans(['Tens','Ones','Number'],[(*w,42) for w in W]),count='5 ways.',moreA='6 ways: 5 tens and 6 ones, 4 and 16, 3 and 26, 2 and 36, 1 and 46, 0 and 56.',
     stuck='“Change 1 ten for 10 ones. How many tens now? How many ones?”',ask2='“You changed 1 ten. Is the number still 42?”',watch='Taking away a ten but not adding 10 ones. 3 tens and 2 ones is 32.',saya='“3 tens and 12 ones make 42.”')
    # 2 approved sample
    A=[c for c in I.combinations(range(1,10),3) if sum(c)==12]; A4=[c for c in I.combinations(range(1,10),4) if sum(c)==12]; assert len(A)==7 and len(A4)==2
    add(**G,id='g1-addition-subtraction',unit='Addition and Subtraction',std='1.OA.A.2',ask='Pick 3 different cards. Make 12. Find as many ways as you can.',pic=cards(range(1,10)),
     slide='<div class="side"><div>'+eq((2,4,6))+eq(('','',''))*2+'</div>'+ten12()+'</div>',paper='<div class="side"><div>'+eq((2,4,6))+eq(('','',''))*4+'</div>'+ten12()+'</div>',more='Now pick 4 different cards. Make 12.',moreP=eq(('','','','')),say='“____ and ____ and ____ make 12.”',
     need='Number cards 1 to 9 (or paper squares) and 12 counters.',answers='<div class="two">'+''.join(eq(c,'red') for c in A)+'</div>',count='7 ways. 2 + 4 + 6 and 6 + 4 + 2 are the same way.',moreA='2 ways: '+' and '.join(' + '.join(map(str,c))+' = 12' for c in A4)+'.',
     stuck='“Pick 9. How many more to make 12?” Then find 2 cards that make 3.',ask2='“Keep one card. What other 2 cards can you use?”',watch='The same card used 2 times, like 4 + 4 + 4. The cards must be different.',saya='“3 and 4 and 5 make 12.”')
    # 3 join squares
    def norm(s): x=min(a for a,b in s); y=min(b for a,b in s); return tuple(sorted((a-x,b-y) for a,b in s))
    def canon(s):
        o=[]
        for f in (1,-1):
            t=[(a*f,b) for a,b in s]
            for _ in range(4): t=[(b,-a) for a,b in t]; o.append(norm(t))
        return min(o)
    P=[{((0,0),)}]
    for n in range(4): P.append({canon(set(s)|{(a+d,b+e)}) for s in P[-1] for a,b in s for d,e in((1,0),(-1,0),(0,1),(0,-1)) if (a+d,b+e) not in s})
    F4,F5=sorted(P[3]),sorted(P[4]); assert len(F4)==5 and len(F5)==12
    def shp(s,c,k=B): w,h=max(a for a,b in s)+1,max(b for a,b in s)+1; return svg(w*c+4,h*c+4,''.join(f'<rect x="{a*c+2}" y="{b*c+2}" width="{c}" height="{c}" fill="{k}" stroke="#222" stroke-width="2.5"/>' for a,b in s))
    add(**G,id='g1-shape',unit='Shape',std='1.G.A.2',ask='Join 4 squares. Make different shapes.',sub='The sides must match.',pic='<div class="cards" style="gap:26px;align-items:flex-end">'+label(shp([(0,0),(1,0)],28),'✓ sides match')+label(svg(74,60,''.join(f'<rect x="{x}" y="{y}" width="28" height="28" fill="{B}" stroke="#222" stroke-width="2.5"/>' for x,y in((8,2),(36,16)))),'✗ sides do not match')+'</div>',
     slide=side(cells(5,4,36,[(1,1),(2,1),(3,1),(3,2)]),cells(5,4,36),cells(5,4,36)),paper='<div class="cols2 gap">'+cells(5,4,34,[(1,1),(2,1),(3,1),(3,2)])+cells(5,4,34)*5+'</div>',more='Now join 5 squares.',moreP=side(*[cells(5,3,28)]*3),
     say='“My shape has ____ squares.”',need='4 paper squares or square tiles for each student (5 for Go further). A crayon.',answers='<div class="cards" style="gap:30px">'+''.join(shp(s,20,'#F0A6A6') for s in F4)+'</div>',count='5 shapes. A shape that is turned or flipped is the same shape.',
     moreA='12 shapes. A good goal is 4.<span style="display:flex;flex-wrap:wrap;gap:14px;align-items:center;margin-top:8px">'+''.join(shp(s,11,'#F0A6A6') for s in F5)+'</span>',
     stuck='“Put 3 squares in a row. Where can the last square go?”',ask2='“Turn your shape. Is it new, or is it the same shape?”',watch='Squares that touch only at a corner, or only part of a side.',saya='“My shape has 4 squares.”')
    # 4 half
    H=[(x,0) for x in range(4)]
    k=lambda on=():cells(4,2,44,on)
    n4,n2=len(list(I.combinations(range(8),4))),len(list(I.combinations(range(8),2))); assert (n4,n2)==(70,28)
    pics=[[(0,0),(1,0),(0,1),(1,1)],[(0,0),(2,0),(1,1),(3,1)],[(0,0),(0,1),(3,0),(3,1)],[(1,0),(2,0),(1,1),(2,1)]]
    add(**G,id='g1-fractions',unit='Fractions',std='1.G.A.3',ask='Color half of the squares. Find different ways.',pic='',slide='<div class="cols2 gap">'+k(H)+k()*3+'</div>',paper='<div class="cols2 gap">'+k(H)+k()*7+'</div>',more='Now color one quarter of the squares.',moreP=side(k(),k()),
     say='“Half is blue and half is ____.”',need='A crayon. Two-color counters help.',answers='<div class="cards" style="gap:22px">'+''.join(cells(4,2,24,p,'#F0A6A6') for p in pics)+'</div>',count=f'There are many ways ({n4}). Check: 4 squares have color and 4 squares are white.',
     moreA='2 squares have color and 6 are white. Any 2 squares are right.',stuck='“There are 8 squares. Share them into 2 equal groups. How many in 1 group?”',ask2='“Move 1 blue square. Is it still half?”',watch='Thinking half must be the top or one side. The colored squares can be anywhere.',saya='“Half is blue and half is white.”')
    # 5 trains
    L=[(a,b,c) for a in range(6) for b in range(4) for c in range(3) if 2*a+3*b+4*c==10]; assert len(L)==5
    M=[(a,b,c) for a in range(5) for b in range(5) for c in range(5) if a+b+c==4 and 2*a+3*b+4*c==12]; assert len(M)==3
    CO={2:'#F6C453',3:'#8CC68A',4:'#C39BD3'}
    def rods(l,n,c=36):
        x=0;o=''.join(f'<rect x="{i*c+3}" y="3" width="{c}" height="{c}" fill="#fff" stroke="#8aa4c2" stroke-width="1.5"/>' for i in range(n))
        for r in l: o+=f'<rect x="{x*c+3}" y="3" width="{r*c}" height="{c}" fill="{CO[r]}" stroke="#222" stroke-width="3"/>'+''.join(f'<path d="M{(x+i)*c+3} 3v{c}" stroke="#222" stroke-width="1" stroke-dasharray="4 4"/>' for i in range(1,r))+f'<text x="{(x+r/2)*c+3}" y="{c/2+4}" text-anchor="middle" dominant-baseline="central" font-size="{c*.55:.0f}" font-weight="700">{r}</text>'; x+=r
        return svg(n*c+6,c+6,o)
    ex=lambda w:[4]*w[2]+[3]*w[1]+[2]*w[0]
    add(**G,id='g1-length',unit='Length and Height',std='1.MD.A.2',ask='Make a train 10 cubes long. Find different ways.',sub='You can use a rod more than 1 time.',pic='<div class="cards" style="gap:26px">'+''.join(rods([r],r,30) for r in(2,3,4))+'</div>',
     slide='<div class="col">'+rods([4,3,3],10,42)+rods([],10,42)*3+'</div>',paper='<div class="col">'+rods([4,3,3],10,46)+rods([],10,46)*5+'</div>',more='Use 4 rods. Make a train 12 cubes long.',moreP=rods([],12,42),say='“My train is 10 cubes long. I used ____ rods.”',
     need='Yellow, green and purple crayons. Linking cubes joined in 2s, 3s and 4s help.',answers='<div class="col" style="gap:7px">'+''.join(rods(ex(w),10,24) for w in L)+'</div>',count='5 ways. The rods can be in any order.',moreA='3 ways: 3 + 3 + 3 + 3, or 4 + 3 + 3 + 2, or 4 + 4 + 2 + 2.',
     stuck='“Start with a 4 rod. How many more cubes do you need to get to 10?”',ask2='“Can you change one 4 rod for two 2 rods?”',watch='Gaps between the rods, or a train that is longer than 10.',saya='“My train is 10 cubes long. I used 5 rods.”')
    # 6 time
    ts=['2:30','3:00','3:30','4:00','4:30','5:00','5:30']; ck=lambda h=None,m=0,t='',s=134:f'<div class="lab">{clock(h,m,s)}<span class="ln an" style="height:40px">{t}</span></div>'
    add(**G,id='g1-time',unit='Time',std='1.MD.B.3',ask='It is after 2 o’clock. It is before 6 o’clock. What time can it be?',sub='Use o’clock or half past.',pic='',slide=side(ck(3,30,'3:30',150),ck(s=150),ck(s=150)),paper='<div class="cols2 gap">'+ck(3,30,'3:30')+ck()*3+'</div>',
     more='The 2 hands make a straight line. What time is it?',moreP=side(clock(None,0,120),'<span class="ln x" style="width:140px"></span>'),say='“It can be ____.”',need='A play clock.',answers=lst(ts,4),count='7 times.',moreA='6 o’clock (6:00). The long hand is on 12 and the short hand is on 6.',
     stuck='“Put the clock at 2 o’clock. Move the long hand halfway around. What time is it now?”',ask2='“The long hand is on 6. Where is the short hand?”',watch='The short hand right on a number at half past. At 3:30 it is halfway between 3 and 4.',saya='“It can be half past 4.”')
    # 7 graph
    V=[(a,b,10-a-b) for a in range(1,9) for b in range(1,9) if 1<=10-a-b<a and b<a]; assert len(V)==11 and [v for v in V if v[1]==v[2]+2]==[(6,3,1)]
    def blk(v=(0,0,0),c=30,n=8):
        o='';nm=['Apples','Bananas','Grapes']
        for i in range(3):
            for j in range(n): o+=f'<rect x="{i*(c+34)+20}" y="{(n-1-j)*c*.8+2:.1f}" width="{c+10}" height="{c*.8:.1f}" fill="{B if j<v[i] else "#fff"}" stroke="#555" stroke-width="1.8"/>'
            o+=f'<text x="{i*(c+34)+20+(c+10)/2}" y="{n*c*.8+20:.0f}" text-anchor="middle" font-size="14" font-weight="700">{nm[i]}</text>'
        return svg(3*(c+34)+10,int(n*c*.8)+28,o)
    add(**G,id='g1-statistics',unit='Statistics',std='1.MD.C.4',ask='10 students pick a fruit. Apples get the most. Make different graphs.',sub='Every fruit gets 1 or more.',pic='',slide=side(blk((5,2,3)),blk(),blk()),paper='<div class="cols2 gap">'+blk((5,2,3))+blk()*3+'</div>',
     more='Bananas get 2 more than grapes.',moreP=blk(c=25),say='“____ students pick apples. That is the most.”',need='10 cubes to move. A crayon.',answers=ans(['Apples','Bananas','Grapes','Total'],[(*v,10) for v in sorted(V)]),count='11 ways.',moreA='6 apples, 3 bananas and 1 grapes. 6 + 3 + 1 = 10.',
     stuck='“Give apples 6. How many students are left? Share them.”',ask2='“Count all the boxes. Are there 10?”',watch='Two fruits that both have the most, like 4, 4 and 2. Apples must have more than each other fruit.',saya='“7 students pick apples. That is the most.”')
    write('g1')
