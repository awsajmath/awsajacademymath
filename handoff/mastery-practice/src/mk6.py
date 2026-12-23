s=open('/tmp/w/mk4_full.py').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("'Look at the bottoms'","'Look'");r("'Change the fraction'","'Change'");r("'Add the tops'","'Add'");r("'Change what you know'","'Change'")
r('.dc.in .dg{margin-top:3.4mm}','.dc.in .dg{margin-top:3.4mm}.dc.in:has(.ex .f) .dg{margin-top:5.6mm}')
r("Find the rest: 9/10","Find: 9/10");r("Find the rest: 8/9","Find: 8/9")
# x2 arrow in the word problem chart
i=s.index("svg(112,fr(36,28,1,2,22");j=s.index("('Write the unit'",i)
s=s[:i]+"""svg(112,fr(62,28,1,2,22,BL,BL,LB)+tx(94,36,'+',22)+fr(126,28,1,4,22,OR,OR,LO)+fr(62,84,2,4,22,BL,BL,LB)+tx(94,92,'+',22)+fr(126,84,1,4,22,OR,OR,LO)+tx(158,92,'=',22)+fr(190,84,3,4,22)+f'<path d="M42 30 C26 46 26 64 40 78" fill="none" stroke="{RE}" stroke-width="2.4"/><path d="M43 82 l-11 -2 l7 -8 z" fill="{RE}"/>'+tx(13,61,'× 2',17,RE))),
 """+s[j:]
# checklist beside the column picture
r("(1,'Ones: 5 × 7 = 35'),(0,'Tens: 5 × 2 = '+L(8)+' tens'),(0,'Add <b class=\"rd\">3</b> tens: '+L(8)+' tens')","(1,'5 × 7 = 35'),(0,'5 × 2 = '+L(7)+' tens'),(0,'+ <b class=\"rd\">3</b> = '+L(7)+' tens')")
r("(0,'Ones: 3 × 6 = '+L(8)),(0,'Tens: 3 × 4 = '+L(8)+' tens'),(0,'Add the tens: '+L(8)+' tens')","(0,'3 × 6 = '+L(9)),(0,'3 × 4 = '+L(7)+' tens'),(0,'+ '+L(5)+' = '+L(7)+' tens')")
r(".pc.h svg{width:42mm;",""".pc.h:has(svg){gap:2.5mm}.pc.h:has(svg) .ck>div{white-space:nowrap}.pc.h svg{width:29mm;""")
# type 3 page: same pattern, no exit ticket on it
i=s.index(" ([half(9,'Noor");j=s.index("],['2/5 + 4/15 ='",i)
s=s[:i]+""" ([half(9,'Noor reads <span class="hb">1/2</span> of a book. Then she reads <span class="ho">3/10</span> of it. <span class="hy">How much in all?</span>',[(1,'Read and color'),(0,'Add: '+L(26)),(0,'Unit: '+L(12)+' of the book')],True),
   half(10,'Hamad walks 2/5 km. Then he walks 7/15 km. How far does he walk in all?',[(0,'Read and color'),(0,'Add: '+L(26)),(0,'Unit: '+L(20))],True)],
  [wd(11,'A jug has 1/3 L of juice. Mariam adds 5/12 L. How much juice is there now?'),wd(12,'Omar paints 1/6 of a wall. Then he paints 7/12 of it. How much does he paint in all?')])"""+s[j:]
i=s.index(" ([half(9,'A school");j=s.index("],['58 × 4 ='",i)
s=s[:i]+""" ([half(9,'A school buys <span class="ho">7 boxes</span>. Each box holds <span class="hb">36 pens</span>. <span class="hy">How many pens in all?</span>',[(1,'Read and color'),(0,'Multiply: 36 × 7 = '+L(16)),(0,'Unit: '+L(16)+' pens')],True),
   half(10,'There are 4 buses. Each bus has 48 seats. How many seats in all?',[(0,'Read and color'),(0,'Multiply: '+L(28)),(0,'Unit: '+L(24))],True)],
  [wd(11,'A ticket costs QR 35. Yusuf buys 6 tickets. How much does Yusuf pay?'),wd(12,'Sara reads 28 pages every day. How many pages does Sara read in 8 days?')])"""+s[j:]
r("+(ex(ex2) if j==len(order)-1 else '')","")
r("1 if j<len(order)-1 else .9","1")
r("    doc(name,P([0,1,2]),cls)","""    slip=f'<div style="flex:1 1 0;display:flex;flex-direction:column"><div class="hdr" style="display:flex;justify-content:space-between;margin:0 0 2mm"><div>Name: <span style="width:78mm">&nbsp;</span></div><div>Date: <span style="width:34mm">&nbsp;</span></div></div>'+bar('sec-mx','Mastery exit ticket',ft+'. On your own.')+grid([eq(i+1,q) for i,q in enumerate(ex2)],1)+SELF+'</div>'
    last=f'<div class="page"><div class="pbody" style="top:36px!important;height:1040px!important">{slip}<div class="cut" style="margin:7mm 0 6mm">✂ cut here: 2 tickets on 1 page</div>{slip}</div></div>'
    doc(name,P([0,1,2])+[last],cls)""")
r("grid(parts[k][0],1)","grid(parts[k][0],1.3 if k==2 else 1)")
r('font:400 11.5pt/1.35 Andika','font:400 11.5pt/1.5 Andika')
r('.dg p .f{','.dg p .hy,.dg p .hb,.dg p .ho{padding:0 .8mm!important;line-height:1.15;display:inline-block}.dg p .f{')
r('“I change 1/2 to 3/6. Then 3/6 + 1/6 = 4/6.”','“Make sixths. 3/6 + 1/6 = 4/6.”')
r('svg{width:29mm;','svg{width:31mm;')
r("three('e4',","""
XA={'e4':[[eq(0,'4/15 + 2/5 ='),eq(0,'3/4 + 3/16 =')],[eq(0,'3/5 + ___ = 14/15'),eq(0,'___ + 1/6 = 11/12')],[wd(0,'Sara uses 1/4 kg of rice. Then Sara uses 5/8 kg. How much rice does Sara use in all?'),wd(0,'Khalid fills 3/10 of a tank. Then he fills 2/5 more. How much of the tank is full?')]],
'e3':[[eq(0,'79 × 8 ='),eq(0,'96 × 9 =')],[wd(0,'Ali says 58 × 4 = 232. Is Ali right? Why?'),wd(0,'Mariam says 73 × 5 = 355. Is Mariam right? Why?')],[wd(0,'One shelf holds 24 books. There are 6 shelves. How many books are there in all?'),wd(0,'One box has 45 eggs. How many eggs are in 3 boxes?')]]}
CSS+='<style>.wk{position:relative;background:#fff;align-items:center;justify-content:center}.wk small{position:absolute;left:3mm;top:2mm;font:400 10.5pt Andika;color:#555}.wk svg{width:50mm;height:auto}</style>'
def two(cells):
    o=[]
    for c in cells:
        m=re.search('<svg.*?</svg>',c,re.S);g=m[0] if m else ''
        o+=[c.replace(g,'') if g else c,f'<div class="pc wk"><small>Work here</small>{g}</div>']
    return o
def renum(ps):
    k=[0]
    def f(m):k[0]+=1;return f'<span class="n">{k[0]}</span>'
    return [re.sub('<span class="n">[0-9]+</span>',f,p) for p in ps]
_three=three
def three(name,ft,g,fs,ch,parts,ex2,cls):
    _three(name,ft,g,fs,ch,parts,ex2,cls)
    a=[];b=[]
    for k in range(3):
        a.append(page(ft,g,2*k+1,bar('sec-m','Mastery Practice',f'Type {k+1} of 3, front: read the chart, then finish it.')+ch[k]+FIN+grid(two(parts[k][0]),1),fs))
        a.append(page(ft,g,2*k+2,bar('sec-m','Mastery Practice',f'Type {k+1} of 3, back: on your own. Show your work.')+'<div style="height:3mm"></div>'+grid(parts[k][1]+XA[name][k],1),fs))
        b.append(page(ft,g,k+1,bar('sec-m','Mastery Practice',f'Type {k+1} of 3: read the chart, finish it, then work on your own.')+ch[k]+FIN+grid(two(parts[k][0][:1]),1.25 if k==2 else 1)+OWN+grid(two(parts[k][1][:1]),1),fs))
    doc(name+'A',renum(a),cls);doc(name+'B',renum(b),cls)
three('e4',""")
exec(compile(s,'mk6','exec'))
from fractions import Fraction as Q
assert Q(9,15)+Q(5,15)==Q(14,15) and Q(9,12)+Q(1,6)==Q(11,12) and Q(1,4)+Q(5,8)==Q(7,8) and 58*4==232 and 73*5==365