from kit import *
import itertools as I
G=dict(g='Kindergarten',cls='k'); B='#7FB0E3'; DK='#1F4E8C'
def tenf(cols=(),r=15,n=10,s=36):
    return svg(5*s+4,n//5*s+4,''.join(f'<rect x="{i%5*s+2}" y="{i//5*s+2}" width="{s}" height="{s}" fill="#fff" stroke="#222" stroke-width="2.5"/>'+(f'<circle cx="{i%5*s+2+s/2}" cy="{i//5*s+2+s/2}" r="{r*s/36:.1f}" fill="{cols[i]}"/>' if i<len(cols) else '') for i in range(n)))
bx=lambda x='',c='':dbox(x,c)
op=lambda t:f'<b class="op">{t}</b>'
rowx=lambda *x:'<div class="rowx">'+''.join(x)+'</div>'
def box(w,h,body=''): return svg(w+4,h+4,f'<rect x="2" y="2" width="{w}" height="{h}" rx="8" fill="#fff" stroke="#222" stroke-width="3"/>'+body)
def text(x,y,t,s=16,c='#222',a='middle'): return f'<text x="{x}" y="{y}" text-anchor="{a}" dominant-baseline="central" font-size="{s}" font-weight="700" fill="{c}">{t}</text>'
E10=[DK]
def bl(x,y,n,s): return ''.join(f'<rect x="{x+i*s}" y="{y}" width="{s}" height="{s}" fill="{B}" stroke="#222" stroke-width="2"/>' for i in range(n))
def main():
    # 1
    r=lambda n=None:rowx(tenf([DK]*(n or 0)),bx(n or ''))
    add(**G,near=False,id='k-within-10',unit='Place Value within 10',std='K.CC.C.7',ask='My number is more than 4. It is less than 9. What can it be?',pic='',slide='<div class="cols2 gap">'+r(6)+r()*3+'</div>',paper='<div class="cols2 gap">'+r(6)+r()*5+'</div>',more='It is more than 4 and less than 6.',moreP=r(),
     say='“____ is more than 4. ____ is less than 9.”',need='10 counters. Number cards 0 to 10. Read the words out loud.',answers=lst([5,6,7,8],4),count='4 numbers: 5, 6, 7 and 8.',moreA='5. It is the only number between 4 and 6.',stuck='“Put 4 counters in the frame. Add 1 more. What number is it now?”',ask2='“Is 9 less than 9? Can you use it?”',watch='Using 4 or 9. More than 4 starts at 5, and less than 9 stops at 8.',saya='“7 is more than 4. 7 is less than 9.”')
    # 2
    t=lambda n=None:'<div class="lab">'+tenf([DK]*10,s=30)+tenf([B]*(n or 0),s=30)+rowx(op('10 and'),bx(n or ''),op('is'),bx(10+n if n else ''))+'</div>'
    add(**G,near=False,id='k-within-20',unit='Place Value within 20',std='K.NBT.A.1',ask='Start with 10. Add some ones. What numbers can you make?',pic='',slide=side(t(3),t(),t()),paper='<div class="cols2 gap">'+t(3)+t()*3+'</div>',more='Make the greatest number with 1 ten.',moreP=rowx(op('10 and'),bx(),op('is'),bx()),
     say='“10 and ____ is ____.”',need='20 counters and 2 ten frames.',answers=lst([f'10 and {n} is {10+n}' for n in range(1,10)],3),count='9 numbers: 11 to 19.',moreA='19. It is 10 and 9.',stuck='“The top frame is full. That is 10. Put 1 counter in the next frame.”',ask2='“Do you need to count the 10 again? Start at 10.”',watch='Turning the digits around: 13 is 1 ten and 3 ones. 31 is a different number.',saya='“10 and 6 is 16.”')
    # 3
    has=[n for n in range(1,51) if '3' in str(n)]; assert len(has)==15 or len(has)==14,has
    def g50(on=(),c=40): return svg(10*c+4,5*c+4,''.join(f'<rect x="{(n-1)%10*c+2}" y="{(n-1)//10*c+2}" width="{c}" height="{c}" fill="{"#F9E3A8" if n in on else "#fff"}" stroke="#222" stroke-width="1.8"/>'+text((n-1)%10*c+2+c/2,(n-1)//10*c+3+c/2,n,c*.45) for n in range(1,51)))
    add(**G,near=True,id='k-within-50',unit='Place Value within 50',std='K.CC.A.1',ask='Find the numbers with a 3 in them. Color them.',pic='',slide=g50([13]),paper=g50([13],52)+rowx(op('I found'),bx(),op('numbers.')),more='Which numbers have 3 tens?',moreP=rowx(*[bx()]*10).replace('class="db','style="width:54px;height:54px;font-size:28px" class="db').replace('rowx"','rowx" style="gap:9px"'),say='“____ has ____ tens and ____ ones.”',need='A yellow crayon. Tens sticks and ones to check.',
     answers=lst(has,7),count=f'{len(has)} numbers.',moreA='30, 31, 32, 33, 34, 35, 36, 37, 38 and 39. They are almost a whole row.',stuck='“Look down the 3 column. What do you see in every number?”',ask2='“Look at 13 and 31. Do they have the same number of tens?”',watch='Missing the row with 3 tens. In 34, the 3 means 3 tens.',saya='“13 has 1 ten and 3 ones.”')
    # 4
    def rods(red=None,w=17,h=88): return svg(10*(w+9)+2,h+4,''.join(''.join(f'<rect x="{i*(w+9)+2}" y="{2+j*h/10:.1f}" width="{w}" height="{h/10:.1f}" fill="{"#fff" if red is None else (RED if i<red else "#6FA3DA")}" stroke="#222" stroke-width="1.2"/>' for j in range(10)) for i in range(10)))
    q=lambda a=None:rowx(rods(a),bx(a*10 if a else '','red1'),op('and'),bx(100-a*10 if a else '','blue1'))
    add(**G,near=False,id='k-within-100',unit='Place Value within 100',std='K.CC.A.1',ask='Here are 10 tens. Use 2 colors. Make 100 in different ways.',pic=f'<div class="cards cr">{crayon(RED)}{crayon(BLUE)}</div>',slide=q(3)+q()*2,paper=q(3)+q()*4,more='Use the same number of red and blue.',moreP=q(),say='“____ and ____ make 100.”',need='Red and blue crayons. 10 tens sticks.',
     answers=lst([f'{10*a} and {100-10*a}' for a in range(1,10)],3),count='9 ways, if both colors are used.',moreA='50 and 50. That is 5 red tens and 5 blue tens.',stuck='“Color 1 ten red. Count by tens: 10. Now color the rest blue. Count: 10, 20, 30…”',ask2='“Change 1 blue ten to red. What are your numbers now?”',watch='Saying 3 and 7. Each stick is 10, so it is 30 and 70.',saya='“30 and 70 make 100.”')
    # 5
    def ln(items,c=46,n=9):
        o=''
        for i,(k,l,nm) in enumerate(items):
            y=i*54+8; o+=''.join(f'<path d="M{70+j*c} {y}v34" stroke="#b9c8da" stroke-width="1.5"/>' for j in range(n+1))+f'<path d="M70 {y+34}h{n*c}" stroke="#b9c8da" stroke-width="1.5"/>'+text(4,y+17,nm,17,'#222','start')
            if l: o+=f'<rect x="70" y="{y+8}" width="{l*c}" height="18" rx="4" fill="{k}" stroke="#222" stroke-width="2"/>'
        return svg(76+n*c,len(items)*54,o)
    ref=[(BLUE,3,'blue'),(RED,8,'red')]
    add(**G,near=False,id='k-length',unit='Length and Height',std='K.MD.A.2',ask='Draw lines longer than blue. They must be shorter than red.',pic='',slide=ln(ref+[(GREEN,6,'1'),('',0,'2'),('',0,'3')]),paper=ln(ref+[(GREEN,6,'1'),('',0,'2'),('',0,'3'),('',0,'4')],50),more='Draw 2 lines. Together they are as long as red.',moreP=ln([('',0,'both')],50),
     say='“My line is longer than ____ and shorter than ____.”',need='Blue, red and green crayons. Linking cubes help.',answers=lst(['4 squares','5 squares','6 squares','7 squares'],4),count='4 lengths that use whole squares. Any line between blue and red is right.',moreA='Any 2 lines that make 8 squares: 1 and 7, 2 and 6, 3 and 5, or 4 and 4.',stuck='“Put your finger at the end of blue. Go a little more. Stop before red ends.”',ask2='“Which of your lines is the longest?”',watch='Lines that do not start at the same place.',saya='“My line is longer than blue and shorter than red.”')
    # 6
    bal=svg(300,150,'<path d="M150 22v100M110 128h80" stroke="#222" stroke-width="7" stroke-linecap="round"/><path d="M50 52L250 14" stroke="#222" stroke-width="6" stroke-linecap="round"/><path d="M50 52l-38 46h76zM250 14l-38 46h76z" fill="none" stroke="#222" stroke-width="2.5"/><path d="M8 98h84q-8 20-42 20t-42-20zM208 60h84q-8 20-42 20t-42-20z" fill="#DCE8F5" stroke="#222" stroke-width="3"/><rect x="22" y="78" width="56" height="20" fill="#D64545" stroke="#222" stroke-width="2.5"/><path d="M28 78v20" stroke="#222" stroke-width="2"/><path d="M222 50h46l14 5-14 5h-46z" fill="#F6C453" stroke="#222" stroke-width="2"/>')
    bw=lambda t,h:f'<div class="lab"><b>{t}</b>{box(300,h)}</div>'
    add(**G,near=False,id='k-mass',unit='Mass and Volume',std='K.MD.A.2',ask='Pick a book. Find things that are lighter. Find things that are heavier.',pic=label(bal,'The pencil is lighter than the book.'),slide=side(bw('Lighter than my book',100),bw('Heavier than my book',100)),paper=side(bw('Lighter than my book',330),bw('Heavier than my book',330)),more='Put 3 things in order. Start with the lightest.',moreP=side(*[box(120,74)]*3),
     say='“The ____ is heavier than the ____.”',need='1 book for each pair, a balance if you have one, and things in the classroom to lift.',answers='<p class="r">Lighter: a pencil, an eraser, a crayon, a spoon, a paper cup.<br>Heavier: a full bag, a chair, a big box of blocks, a full water bottle.</p>',count='There are many answers. Check each one by lifting or with the balance.',moreA='Any 3 things in the right order. For example: an eraser, a book, a chair.',stuck='“Hold the book in one hand. Hold the spoon in the other hand. Which hand goes down?”',ask2='“Find something big that is light. Is the big thing always heavier?”',watch='Thinking that a bigger thing is always heavier. A balloon is big and light.',saya='“The chair is heavier than the book.”')
    # 7
    def pos(b=None,star=0,w=200,h=150,k='#D64545'):
        o='<rect x="72" y="58" width="56" height="42" fill="#C99B63" stroke="#222" stroke-width="3"/><path d="M72 72h56" stroke="#222" stroke-width="2"/>'
        if b: o+=f'<circle cx="{b[0]}" cy="{b[1]}" r="15" fill="{k}" stroke="#222" stroke-width="3"/>'
        return svg(w+4,h+4,f'<rect x="2" y="2" width="{w}" height="{h}" rx="8" fill="#fff" stroke="#222" stroke-width="2.5"/>'+o)
    P=[('above',(100,34)),('below',(100,126)),('next to',(34,80))]
    wd='<div class="names">'+''.join(f'<span>{x}</span>' for x in('above','below','next to'))+'</div>'
    ps=lambda b=None,t='':f'<div class="lab">{pos(b)}<span class="ln an" style="width:150px">{t}</span></div>'
    add(**G,near=False,id='k-position',unit='Position and Direction',std='K.G.A.1',ask='Draw a ball. Put it in a new place each time.',pic=wd,slide=side(ps((100,34),'above'),ps(),ps()),paper='<div class="cols2 gap">'+ps((100,34),'above')+ps()*3+'</div>',more='Draw a ball above the box. Draw a star next to the ball.',moreP=pos(),say='“The ball is ____ the box.”',need='A crayon. A real ball and a box to try it first.',
     answers=side(*[label(pos(b),t) for t,b in P]),count='There are many places. Any place is right if the word matches.',moreA='The ball is over the top of the box. The star is on the left or right side of the ball.',stuck='Put a real ball on top of a real box. “Where is the ball?” Then move it.',ask2='“The ball is next to the box. Can it be on the other side too?”',watch='Mixing up above and below. Point up for above and down for below.',saya='“The ball is next to the box.”')
    # 8 approved sample
    A=[(t,r_,6-3*t-2*r_) for t in range(3) for r_ in range(4) if 6-3*t-2*r_>=0]; A.sort(key=sum); assert len(A)==7
    add(**G,near=False,id='k-shape',unit='Shape',std='K.G.B.6',ask='Fill the hexagon with shapes. Find different ways.',pic=f'<div class="cards pcs">{piece(3)}{piece(2)}{piece(1)}</div>',slide='<div class="hexes">'+hexa([3,3],88)+hexa([],88)*3+'</div>',paper='<div class="hexes">'+hexa([3,3],98)+hexa([],98)*5+'</div>',more='Which way uses the most shapes?',moreP='<div class="hexes">'+dbox()+'<b class="wd">shapes</b></div>',say='“I used ____ shapes.”',
     need='Red, blue and green crayons. Pattern blocks help if you have them. Red is a trapezoid, blue is a rhombus, green is a triangle.',answers='<div class="hexes sm">'+''.join('<div>'+hexa([3]*t+[2]*r_+[1]*g,44)+f'<small>{t+r_+g} shapes</small></div>' for t,r_,g in A)+'</div>',count='7 ways with these 3 shapes. The shapes can be turned.',moreA='6 triangles. That is the most, because the triangle is the smallest shape.',
     stuck='Start with 1 red shape. “What fits in the other half?”',ask2='“Can you change 1 blue shape into 2 green shapes?”',watch='Gaps, or colors that go over the dotted lines. The same shapes turned around are not a new way.',saya='“I used 4 shapes.”')
    # 9 ducks
    duck=lambda x,y,s=1:f'<g transform="translate({x} {y}) scale({s})"><path d="M-17 4q0 13 17 13t19-15q-9 5-19-1l-3-1z" fill="#F6C453" stroke="#222" stroke-width="2.2"/><circle cx="-10" cy="-6" r="9" fill="#F6C453" stroke="#222" stroke-width="2.2"/><path d="M-18-7l-9 3 9 3z" fill="#E07B39" stroke="#222" stroke-width="1.6"/><circle cx="-12" cy="-8" r="1.7" fill="#222"/></g>'
    def pond(a=0,b=0,w=300,h=88):
        o=f'<rect x="2" y="2" width="{w/2}" height="{h}" fill="#CFE4F7" stroke="#222" stroke-width="2.5"/><rect x="{2+w/2}" y="2" width="{w/2}" height="{h}" fill="#D6EBCF" stroke="#222" stroke-width="2.5"/>'
        for x0,n in((0,a),(w/2,b)): o+=''.join(duck(x0+32+i%3*48,24+i//3*42,.85) for i in range(n))
        return svg(w+4,h+4,o)
    d=lambda a='',b='':rowx(pond(a or 0,b or 0),bx(a,'blue1'),op('and'),bx(b,'grn'),op('make 7'))
    add(**G,near=False,id='k-add-subtract-10',unit='Addition and Subtraction within 10',std='K.OA.A.3',ask='There are 7 ducks. Some are in the water. Some are on the grass.',sub='Find different ways.',pic='',slide=d(5,2)+d()*2,paper=d(5,2)+d()*4,more='1 more duck is in the water than on the grass.',moreP=d(),say='“____ in the water and ____ on the grass make 7.”',need='7 counters and blue and green paper to move them.',
     answers=lst([f'{a} and {7-a}' for a in range(6,0,-1)],3),count='6 ways, if some ducks are in each place. Circles are fine for ducks.',moreA='4 in the water and 3 on the grass.',stuck='“Put 7 counters in the water. Move 1 to the grass. How many in each place?”',ask2='“Move 1 more duck. Are there still 7 ducks?”',watch='Drawing 7 in both places. There are 7 ducks in all.',saya='“4 in the water and 3 on the grass make 7.”')
    # 10
    def cross(n=0,k=0,s=34): return svg(5*s+6,2*s+6,''.join(f'<circle cx="{i%5*s+s/2+2}" cy="{i//5*s+s/2+2}" r="{s*.38}" fill="{DK if i<n else "#fff"}" stroke="{"#222" if i<n else "#999"}" stroke-width="2"/>'+(f'<path d="M{i%5*s+6} {i//5*s+6}l{s-8} {s-8}m0-{s-8}l-{s-8} {s-8}" stroke="#D64545" stroke-width="4"/>' if n-k<=i<n else '') for i in range(10)))
    m=lambda a='',b='':rowx(cross(a or 0,b or 0),bx(a),op('−'),bx(b),op('= 4'))
    add(**G,near=False,id='k-add-subtract-20',unit='Addition and Subtraction within 20',std='K.OA.A.2',ask='The answer is 4. What can the subtraction be?',sub='Find different ways.',pic='',slide=m(7,3)+m()*2,paper=m(7,3)+m()*4,more='Start with a number greater than 10.',moreP=rowx(bx(),op('−'),bx(),op('= 4')),say='“____ take away ____ is 4.”',need='10 counters (20 for Go further).',answers=lst([f'{n} − {n-4} = 4' for n in range(4,11)],4),count='7 ways that start with 10 or less.',moreA='Many ways. For example, 11 − 7 = 4 and 12 − 8 = 4.',
     stuck='“Put out 4 counters. Put out 1 more. Now take 1 away. How many are left?”',ask2='“Start with 1 more. How many must you take away now?”',watch='Taking away 4. Here 4 is what is left.',saya='“9 take away 5 is 4.”')
    # 11
    PI={0:[],1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]}
    def dom(a=0,b=0,s=92): return svg(2*s+6,s+6,f'<rect x="3" y="3" width="{2*s}" height="{s}" rx="10" fill="#fff" stroke="#222" stroke-width="3.5"/><path d="M{s+3} 3v{s}" stroke="#222" stroke-width="3"/>'+''.join(f'<circle cx="{3+x0+s*(.24+.26*(i%3)):.1f}" cy="{3+s*(.24+.26*(i//3)):.1f}" r="{s*.09:.1f}" fill="{DK}"/>' for x0,n in((0,a),(s,b)) for i in PI[n]))
    e=lambda n=None:'<div class="lab">'+dom(n or 0,n or 0)+rowx(bx(n or ''),op('+'),bx(n or ''),op('='),bx(2*n if n else ''))+'</div>'
    add(**G,near=False,id='k-multiplication',unit='Multiplication and Division',std='K.OA.A.1',ask='Draw the same dots on both sides. Make different doubles.',pic='',slide=side(e(3),e(),e()),paper='<div class="cols2 gap">'+e(3)+e()*3+'</div>',more='Your double makes 12.',moreP=side(dom(s=74),rowx(bx(),op('+'),bx(),op('= 12'))),say='“Double ____ is ____.”',need='20 counters or a mirror.',answers=lst([f'{n} + {n} = {2*n}' for n in range(1,6)],3),count='5 doubles that make 10 or less.',moreA='6 + 6 = 12.',
     stuck='“Draw 1 dot on this side. Make the other side the same.”',ask2='“Can a double make 7? Try it.”',watch='Two sides that are not the same, like 3 and 4.',saya='“Double 4 is 8.”')
if __name__=='__main__': main(); write('k')
