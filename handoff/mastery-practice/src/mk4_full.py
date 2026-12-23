CSS4='<style>\n.sh{display:flex;align-items:center;gap:2.5mm;font:700 12.5pt Lexend;margin-top:2.4mm;color:#14325C}.sh small{font:400 11pt Andika;color:#333}\n.hd{display:flex;flex-direction:column;flex:1;min-width:0}.hd .top{font:700 17pt/1.3 Andika}.hd .top .f{font-size:16pt}.hd .top.q{font-size:13pt;line-height:1.4}.hd .top.q .f{font-size:11.5pt}\n.ck{display:grid;gap:1.6mm;margin-top:1.6mm}.ck>div{display:flex;gap:2.2mm;align-items:center;font:400 13pt/1.25 Andika}.ck .f{font-size:12pt}\n.ck i{flex:none;width:6mm;height:6mm;border:1.5px solid #111;border-radius:1mm;font:700 14pt/5.4mm Lexend;text-align:center;color:#fff;background:#fff}.ck .d i{background:#2E7D32;border-color:#2E7D32}.ck .d{color:#0D47A1}\n.ln{display:inline-block;border-bottom:1.6px solid #111;height:6mm;vertical-align:-1mm}\n.pc.h{background:#FFFDF3}.pc.h svg{width:42mm;flex:none;height:auto;align-self:flex-start}\n</style>'
import re
src=open('/tmp/w/mk2.py').read()
exec(src[:src.index("ft='Add fractions within 1'")])      # page, bar, grid, eq, wd, ex, doc, CSS, T
BL,OR,RE,YE,GR='#1565C0','#C2560A','#C0392B','#FFE45C','#2E7D32'
LB,LO='#CFE3FA','#FFDDBD'
CSS+='''<style>
.dc{border:2px solid #14325C;background:#F3F7FC;margin-top:2mm;padding:2.2mm 2.6mm;flex:none}
.dc .ah{font-size:14pt}.dc{position:relative}.dc .ex{font-size:14pt;margin-top:1.2mm}.exl{font:700 9pt Lexend;color:#555;letter-spacing:.04em;text-transform:uppercase;margin-right:1mm}.dc.in .ex{position:absolute;right:3mm;top:1mm;margin:0}.dc.in .dg{margin-top:3.4mm}
.dg{display:grid;grid-template-columns:repeat(3,1fr);gap:2.4mm;margin-top:1.8mm}
.dg>div{background:#fff;border:1.2px solid #9DB4D3;border-radius:1.5mm;padding:1.8mm 2mm;display:flex;flex-direction:column}
.dg h4{margin:0;font:700 12.5pt/7mm Lexend;display:flex;gap:2mm;align-items:center}.dg h4 i{font:700 11.5pt/7mm Lexend;width:7mm;height:7mm;border-radius:50%;background:#F6C96A;text-align:center;flex:none}
.dg p{margin:1mm 0 0;font:400 11.5pt/1.35 Andika}.dg p .f{font-size:10pt}.dg svg{width:100%;height:auto;margin-top:auto;display:block;overflow:visible}
.hy{background:#FFE45C;border-radius:1mm;padding:0 1mm;font-weight:700}.hb{background:#CFE3FA;color:#0D47A1;border-radius:1mm;padding:0 1mm;font-weight:700}.ho{background:#FFDDBD;color:#8A3B00;border-radius:1mm;padding:0 1mm;font-weight:700}.rd{color:#C0392B;font-weight:700}
.wo{display:flex;gap:4mm;margin-top:1.8mm;font:400 11.5pt/1.35 Andika}.wo>div{flex:1;border-radius:1.5mm;padding:1.2mm 2.4mm}.wo .x{background:#FDE9E7;border-left:4px solid #C0392B}.wo .s{background:#E7F3E8;border-left:4px solid #2E7D32}.wo b{font-weight:700}.wo .f{font-size:10pt}
</style>'''
def tx(x,y,s,z=26,c='#111',a='middle',w=700):return f'<text x="{x}" y="{y}" font-family="Andika" font-size="{z}" font-weight="{w}" text-anchor="{a}" fill="{c}">{s}</text>'
def hl(x,y,w,h,c=YE):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{c}"/>'
def fr(x,y,a,b,z=26,ca='#111',cb='#111',ha=None,hb=None):
    w=z*.62*max(len(str(a)),len(str(b)))+8;o=''
    if ha:o+=hl(x-w/2,y-z*1.12,w,z*1.02,ha)
    if hb:o+=hl(x-w/2,y+z*.12,w,z*1.02,hb)
    return o+f'<line x1="{x-w/2}" x2="{x+w/2}" y1="{y}" y2="{y}" stroke="#111" stroke-width="2.4"/>'+tx(x,y-z*.26,a,z,ca)+tx(x,y+z*.95,b,z,cb)
def arc(x1,x2,y,up,lab,c=RE):
    d=-1 if up else 1;my=y+d*17
    return f'<path d="M{x1} {y} Q{(x1+x2)/2} {y+d*30} {x2} {y}" fill="none" stroke="{c}" stroke-width="2.4"/><path d="M{x2+1} {y} l-9 {d*2} l6 {d*8} z" fill="{c}"/>'+tx((x1+x2)/2,my+(-5 if up else 18),lab,16,c)
def bar_(x,y,w,h,n,cols):
    return ''.join(f'<rect x="{x+i*w/n}" y="{y}" width="{w/n}" height="{h}" fill="{cols[i] if i<len(cols) else "#fff"}" stroke="#222" stroke-width="1.5"/>' for i in range(n))
def svg(h,b,w=220):return f'<svg viewBox="0 0 {w} {h}">{b}</svg>'
def deep(name,exm,cards,bad,say):
    return f'<div class="dc {"in" if len(exm)<75 else ""}"><div class="ah"><small>ANCHOR CHART</small>{name}</div><div class="ex"><span class="exl">Example</span> {T(exm)}</div><div class="dg">'+''.join(f'<div><h4><i>{i+1}</i>{t}</h4><p>{T(p)}</p>{v}</div>' for i,(t,p,v) in enumerate(cards))+f'</div><div class="wo"><div class="x"><b>Watch out:</b> {T(bad)}</div><div class="s"><b>Say it:</b> {T(say)}</div></div></div>'
B6,O_=[BL],['#F08A35']
b=lambda n:['#5AA2E8']*n
o=lambda n:['#F2A45C']*n
# ---- Grade 4
A1=deep('Add fractions','1/2 + 1/6',[
 ('Look at the bottoms','The <b>denominators</b> must be <span class="hy">the same</span>. 2 <span class="rd">× 3</span> = 6, so change 1/2.',
  svg(150,fr(70,34,1,2,28,BL,BL,None,YE)+tx(110,44,'+',26)+fr(150,34,1,6,28,OR,OR,None,YE)+bar_(20,80,180,24,2,b(1))+bar_(20,112,180,24,6,o(1)))),
 ('Change the fraction','Multiply top <b>and</b> bottom by <span class="rd">3</span>. The blue amount stays the same.',
  svg(150,fr(58,52,1,2,26,BL,BL)+tx(110,61,'=',26)+fr(162,52,3,6,26,BL,BL,LB,YE)+arc(68,152,22,True,'× 3')+arc(68,152,82,False,'× 3')+bar_(20,126,180,24,6,b(3)))),
 ('Add the tops','<span class="hb">3 parts</span> and <span class="ho">1 part</span> make 4 parts. They are still sixths: <span class="hy">6 stays 6</span>.',
  svg(150,fr(36,48,3,6,28,BL,BL,LB,YE)+tx(73,58,'+',26)+fr(110,48,1,6,28,OR,OR,LO,YE)+tx(147,58,'=',26)+fr(184,48,4,6,28,'#111','#111',None,YE)+bar_(20,116,180,24,6,b(3)+o(1))+tx(110,108,'3 + 1 = 4',17,'#0D47A1')))],
 'Do not add the denominators. 1/2 + 1/6 is <b>not</b> 2/8.','“I change 1/2 to 3/6. Then 3/6 + 1/6 = 4/6.”')
A2=deep('Find the missing fraction','1/4 + <span class="ho">&nbsp;?&nbsp;</span> = 8/12',[
 ('Change what you know','We need <span class="hy">twelfths</span>. 4 <span class="rd">× 3</span> = 12. Multiply top and bottom by 3.',
  svg(112,fr(58,52,1,4,26,BL,BL)+tx(110,61,'=',26)+fr(162,52,3,12,26,BL,BL,LB,YE)+arc(68,148,22,True,'× 3')+arc(68,148,82,False,'× 3'))),
 ('Find the rest','The whole is 8 parts. We have <span class="hb">3 parts</span>. <span class="ho">5 parts</span> are missing.',
  svg(112,bar_(5,8,210,26,12,b(3)+o(5))+tx(31,27,'3',17,'#fff')+tx(101,27,'?',17,'#fff')+fr(38,72,8,12,24)+tx(74,80,'−',24)+fr(110,72,3,12,24,BL,BL,LB)+tx(146,80,'=',24)+fr(182,72,5,12,24,OR,OR,LO))),
 ('Check','Add the two parts. Do you get 8/12? <b style="color:#2E7D32">Yes ✓</b>',
  svg(112,fr(36,56,3,12,26,BL,BL,LB)+tx(73,65,'+',26)+fr(110,56,5,12,26,OR,OR,LO)+tx(147,65,'=',26)+fr(184,56,8,12,26)))],
 'Do not write 8/12 − 1/4 = 7/8. Make the denominators the same first.','“I have 3/12. I need 5/12 more to make 8/12.”')
A3=deep('Solve a word problem','Ali drinks <span class="hb">1/2 L</span> of water. Then he drinks <span class="ho">1/4 L</span>. <span class="hy">How much does he drink in all?</span>',[
 ('Read and color','Color the <span class="hb">first amount</span> and the <span class="ho">second amount</span>. Mark <span class="hy">the question</span>. Draw a bar.',
  svg(112,'<rect x="10" y="40" width="130" height="38" fill="#CFE3FA" stroke="#222" stroke-width="1.6"/><rect x="140" y="40" width="65" height="38" fill="#FFDDBD" stroke="#222" stroke-width="1.6"/>'+fr(75,58,1,2,15,BL)+fr(172,58,1,4,15,OR)+'<path d="M10 32 v-7 h195 v7" fill="none" stroke="#111" stroke-width="1.8"/>'+hl(97,2,22,20)+tx(108,19,'?',19))),
 ('Add','We put 2 amounts <b>together</b>, so we add. Change 1/2: top and bottom <span class="rd">× 2</span>.',
  svg(112,fr(36,28,1,2,22,BL,BL,LB)+tx(68,36,'+',22)+fr(100,28,1,4,22,OR,OR,LO)+fr(36,84,2,4,22,BL,BL,LB)+tx(68,92,'+',22)+fr(100,84,1,4,22,OR,OR,LO)+tx(132,92,'=',22)+fr(166,84,3,4,22)+f'<path d="M14 34 C2 48 2 62 12 76" fill="none" stroke="{RE}" stroke-width="2.2"/><path d="M14 80 l-9 -4 l7 -6 z" fill="{RE}"/>'+tx(178,36,'× 2',17,RE))),
 ('Write the unit','The question asks for water, so write <span class="hy">L</span>. 3/4 is more than 1/2, so it makes sense. <b style="color:#2E7D32">✓</b>',
  svg(112,fr(88,54,3,4,32)+hl(116,38,28,32)+tx(130,65,'L',30)))],
 'Do not stop at the number. 3/4 of what? Write 3/4 <b>L</b>.','“1/2 L and 1/4 L make 3/4 L in all.”')
# ---- Grade 3
TT,OO='#FBE9A9','#F8CFCA'
def cg(rows,x=48,y=6,s=34,cols=3,hlc=(),fz=25):
    out='';names=['H','T','O'];fc=['#D6ECD0',TT,OO]
    for c in range(cols):
        out+=f'<rect x="{x+c*s}" y="{y}" width="{s}" height="18" fill="{fc[c]}" stroke="#777" stroke-width="1"/>'+tx(x+c*s+s/2,y+14,names[c],13)
        if c in hlc:out+=f'<rect x="{x+c*s}" y="{y+18}" width="{s}" height="{len(rows)*27}" fill="{fc[c]}" opacity=".55"/>'
    for r,row in enumerate(rows):
        yy=y+18+r*27+22
        for c,d in enumerate(row):
            if d==' ':continue
            col='#111'
            if isinstance(d,tuple):d,col=d
            out+=tx(x+c*s+s/2,yy,d,fz,col)
    out+=tx(x-12,y+18+27+22,'×',22)+f'<line x1="{x-20}" x2="{x+cols*s}" y1="{y+18+54}" y2="{y+18+54}" stroke="#111" stroke-width="2.4"/>'
    return out
def arr(x1,y1,x2,y2,c=RE):
    import math
    t=math.atan2(y2-y1,x2-x1);p=lambda k:(x2-9*math.cos(t+k),y2-9*math.sin(t+k))
    (a,b_),(c_,d)=p(.45),p(-.45)
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="2.4"/><path d="M{x2} {y2} L{a} {b_} L{c_} {d} z" fill="{c}"/>'
def under(x,d):return tx(x,122,d,16,RE)
R2='#B3261E'
G1=deep('Multiply with the short method','43 × 7',[
 ('Multiply the ones','<span class="ho" style="background:#F8CFCA;color:#7A1C12">7 × 3 = 21</span>. 21 is 2 tens and 1 one. Write the <b>1</b> in the ones. Put the <span class="rd">2 tens</span> under the tens.',
  svg(128,cg([' 43','  7',[' ',' ','1']],hlc=(2,))+'<path d="M145 72 Q176 60 148 40" fill="none" stroke="#C0392B" stroke-width="2.4"/><path d="M145 38 l11 1 l-6 8 z" fill="#C0392B"/>'+under(99,'2')+tx(182,93,'<tspan fill="#C0392B">2</tspan>1',20)+arr(168,88,148,91))),
 ('Multiply the tens','<span class="hy" style="background:#FBE9A9">7 × 4 tens = 28 tens</span>. Add the <span class="rd">2 tens</span>: 28 + 2 = 30 tens. Write <b>30</b>.',
  svg(128,cg([' 43','  7',['3','0','1']],hlc=(1,))+arr(122,56,108,44)+under(99,'2')+tx(186,58,'28 + <tspan fill="'+RE+'">2</tspan>',17)+tx(186,78,'= 30',17))),
 ('Check: estimate','43 is close to <span class="hy">40</span>. 301 is close to 280, so it makes sense. <b style="color:#2E7D32">✓</b>',
  svg(128,tx(110,48,'40 × 7 = 280',25,'#0D47A1')+tx(110,92,'43 × 7 = 301',25)))],
 'Do not forget the 2 tens. 28 + <b>2</b> = 30.','“7 times 3 is 21. 7 times 4 tens is 28 tens. Add 2 tens.”')
G2=deep('Is it right?','Omar says 26 × 4 = 84. Is Omar right?',[
 ('Solve it yourself','4 × 6 = 24. Write 4, put <span class="rd">2 tens</span> under the tens. 4 × 2 tens = 8 tens. 8 + <span class="rd">2</span> = 10 tens.',
  svg(128,cg([' 26','  4',['1','0','4']])+under(99,'2'))),
 ('Compare each digit','The <span class="ho" style="background:#F8CFCA;color:#7A1C12">ones</span> match. The <span class="hy" style="background:#FBE9A9">tens</span> do not match.',
  svg(128,hl(96,14,30,96,TT)+hl(128,14,28,96,OO)+tx(46,48,'Omar',18)+tx(46,96,'Me',18)+tx(111,50,'8',28)+tx(142,50,'4',28)+tx(80,98,'1',28)+tx(111,98,'0',28)+tx(142,98,'4',28)+tx(180,72,'✗',26,RE))),
 ('Say why','Find the step that went wrong. Omar wrote 8 tens. He did not add the <span class="rd">2 tens</span>.',
  svg(128,'<rect x="6" y="20" width="208" height="92" rx="8" fill="#FFF8DC" stroke="#999"/>'+tx(110,46,'No. 26 × 4 = 104.',18,'#0D47A1')+tx(110,72,'Omar forgot to add',18,'#0D47A1')+tx(110,97,'the 2 tens.',18,'#0D47A1')))],
 'Do not only write “no”. Show the right answer and say why.','“Omar is not right, because he forgot the 2 tens.”')
G3=deep('Solve a word problem','There are <span class="ho">5 bags</span>. Each bag has <span class="hb">23 dates</span>. <span class="hy">How many dates are there in all?</span>',[
 ('Read and color','Color the <span class="ho">groups</span> and <span class="hb">how many in each group</span>. Draw a bar: 5 equal parts.',
  svg(128,''.join(f'<rect x="{10+i*40}" y="52" width="40" height="34" fill="#CFE3FA" stroke="#222" stroke-width="1.6"/>'+tx(30+i*40,75,'23',19,BL) for i in range(5))+'<path d="M10 44 v-7 h200 v7" fill="none" stroke="#111" stroke-width="1.8"/>'+hl(99,12,22,20)+tx(110,29,'?',19)+tx(110,112,'5 bags',17,OR))),
 ('Multiply','The groups are equal, so we multiply. 5 × 3 = 15. 5 × 2 tens = 10 tens. 10 + <span class="rd">1</span> = 11 tens.',
  svg(128,cg([' 23','  5',['1','1','5']])+under(99,'1'))),
 ('Write the unit','The question asks for <span class="hy">dates</span>. 20 × 5 = 100, and 115 is close. <b style="color:#2E7D32">✓</b>',
  svg(128,hl(108,42,76,34)+tx(70,70,'115',30)+tx(146,69,'dates',26)))],
 'Do not add 23 + 5. There are 5 <b>groups</b> of 23.','“5 bags of 23 dates make 115 dates in all.”')

CSS+=CSS4
def L(w):return f'<span class="ln" style="width:{w}mm"></span>'
def half(n,top,ck,q=False,pic=''):
    return f'<div class="pc h"><span class="n">{n}</span><div class="hd"><div class="top {"q" if q else ""}">{T(top)}</div><div class="ck">'+''.join(f'<div class="{"d" if d else ""}"><i>{"✓" if d else ""}</i><span>{T(t)}</span></div>' for d,t in ck)+f'</div></div>{pic}</div>'
def sh(a,b):return f'<div class="sh">{a}<small>{b}</small></div>'
FIN=sh('Finish it','Some steps are done. Do the next step. Check it off ✓')
OWN=sh('On your own','Use the same steps.')
BX=lambda k,n:bar('sec-m','Mastery Practice',f'Type {k} of {n}: read the chart, finish it, then work on your own.')
def three(name,ft,g,fs,ch,parts,ex2,cls):
    P=lambda order:[page(ft,g,j+1,BX(j+1,len(order))+ch[k]+FIN+grid(parts[k][0],1)+OWN+grid(parts[k][1],1 if j<len(order)-1 else .9)+(ex(ex2) if j==len(order)-1 else ''),fs) for j,k in enumerate(order)]
    doc(name,P([0,1,2]),cls)
    for i,c in enumerate(ch):open(OUT+f'{name}c{i}.html','w').write(f'<!doctype html><meta charset=utf-8><link rel=stylesheet href="../lessons/styles/sheet-b72c1d9f7f.css">{CSS}<body class="{cls}"><div style="width:188mm">{c}</div>')
three('e4','Add fractions within 1','Grade 4','Grade 4 · 4.NF.B.3 · Awsaj Academy',[A1,A2,A3],[
 ([half(1,'1/3 + 2/9',[(1,'Look: 3 <b class="rd">× 3</b> = 9'),(1,'Change: 1/3 = 3/9'),(0,'Add: 3/9 + 2/9 = '+L(14))]),
   half(2,'1/5 + 3/10',[(1,'Look: 5 <b class="rd">× 2</b> = 10'),(0,'Change: 1/5 = '+L(14)),(0,'Add: '+L(12)+' + 3/10 = '+L(12))])],[eq(3,'1/2 + 3/8 ='),eq(4,'2/3 + 1/12 =')]),
 ([half(5,'1/2 + ? = 9/10',[(1,'Change: 1/2 = 5/10'),(0,'Find the rest: 9/10 − 5/10 = '+L(12)),(0,'Check: 5/10 + '+L(12)+' = 9/10')]),
   half(6,'? + 1/3 = 8/9',[(0,'Change: 1/3 = '+L(14)),(0,'Find the rest: 8/9 − '+L(12)+' = '+L(12)),(0,'Check')])],[eq(7,'1/4 + ___ = 7/8'),eq(8,'___ + 2/5 = 11/15')]),
 ([half(9,'Noor reads <span class="hb">1/2</span> of a book. Then she reads <span class="ho">3/10</span> of it. <span class="hy">How much in all?</span>',[(1,'Read and color'),(0,'Add: 1/2 + 3/10 = '+L(20)),(0,'Write the unit: '+L(12)+' of the book')],True)],
  [wd(10,'Hamad walks 2/5 km. Then he walks 7/15 km. How far does he walk in all?'),wd(11,'A jug has 1/3 L of juice. Mariam adds 5/12 L. How much juice is there now?')])],['2/5 + 4/15 =','5/16 + 1/2 ='],'g4')
three('e3','Multiply a 2-digit number by a 1-digit number','Grade 3','Grade 3 · 3.NBT.A.3 · 4.NBT.B.5 · Awsaj Academy',[G1,G2,G3],[
 ([half(1,'27 × 5',[(1,'Ones: 5 × 7 = 35'),(0,'Tens: 5 × 2 = '+L(8)+' tens'),(0,'Add <b class="rd">3</b> tens: '+L(8)+' tens')],False,svg(126,cg([' 27','  5',[' ',' ','5']],x=34)+under(85,'3'),140)),
   half(2,'46 × 3',[(0,'Ones: 3 × 6 = '+L(8)),(0,'Tens: 3 × 4 = '+L(8)+' tens'),(0,'Add the tens: '+L(8)+' tens')],False,svg(126,cg([' 46','  3',['   ']],x=34),140))],[eq(3,'63 × 4 ='),eq(4,'38 × 7 =')]),
 ([half(5,'Ali says 37 × 6 = 182. Is Ali right?',[(1,'Solve: 37 × 6 = 222'),(0,'Compare: the '+L(14)+' do not match.'),(0,'Say why: '+L(42))],True),
   half(6,'Huda says 45 × 3 = 135. Is Huda right?',[(0,'Solve: 45 × 3 = '+L(16)),(0,'Compare'),(0,'Say why: '+L(42))],True)],[wd(7,'Noor says 52 × 6 = 302. Is Noor right? Why?'),wd(8,'Hamad says 64 × 3 = 192. Is Hamad right? Why?')]),
 ([half(9,'A school buys <span class="ho">7 boxes</span>. Each box holds <span class="hb">36 pens</span>. <span class="hy">How many pens are there in all?</span>',[(1,'Read and color'),(0,'Multiply: 36 × 7 = '+L(20)),(0,'Write the unit: '+L(16)+' pens')],True)],
  [wd(10,'One bus has 48 seats. There are 4 buses. How many seats are there in all?'),wd(11,'A ticket costs QR 35. Yusuf buys 6 tickets. How much does Yusuf pay?')])],['58 × 4 =','74 × 6 ='],'g3')
from fractions import Fraction as Q
assert Q(1,3)+Q(2,9)==Q(5,9) and Q(1,4)+Q(5,8)==Q(7,8) and Q(5,15)+Q(2,5)==Q(11,15) and Q(5,10)+Q(4,10)==Q(9,10) and 27*5==135 and 46*3==138 and 37*6==222 and 52*6==312 and 64*3==192 and 45*3==135
