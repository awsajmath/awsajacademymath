import re
from fractions import Fraction as Q
OUT='/home/claude/awsajacademymath/tmp_mock/'
NAVY='#14325C'
CSS='''<style>
body{background:#fff}.page{position:relative}
.pbody{position:absolute!important;left:11mm;right:11mm;top:127px;height:950px!important;display:flex!important;flex-direction:column}.pfoot{position:absolute;bottom:5mm;left:11mm}
.pn{position:absolute;right:11mm;top:4mm;width:13mm;height:13mm;border-radius:50%;background:#2f6db3;color:#fff;font:700 17pt/13mm Lexend;text-align:center}
.phead .hdr{padding-right:18mm;margin-top:4mm}
.bar{margin:0!important}.bar.sec-m{background:#14325C;border-color:#14325C;color:#fff}.bar.sec-mx{background:#444;border-color:#444}
.f{display:inline-flex;flex-direction:column;text-align:center;line-height:1.08;vertical-align:middle;margin:0 .5mm}.f b{padding:0 1.2mm}.f b:first-child{border-bottom:2px solid currentColor;padding-bottom:.5mm}
.ac{border:2px solid #14325C;background:#F3F7FC;margin-top:2mm;padding:2mm 2.5mm 2.5mm;flex:none}
.ah{display:flex;align-items:center;gap:3mm;font:700 13pt Lexend;color:#14325C}.ah small{font:700 8.5pt Lexend;letter-spacing:.05em;background:#14325C;color:#fff;border-radius:1mm;padding:.6mm 2mm}
.ex{margin:1.5mm 0 0;font:700 13pt/1.35 Andika}
.st{display:grid;gap:2.5mm;margin-top:1.8mm}.st>div{background:#fff;border:1px solid #9DB4D3;border-radius:1.5mm;padding:1.8mm 2mm 2mm;display:flex;flex-direction:column}
.st p{margin:0;font:700 11.5pt/1.3 Andika;display:flex;gap:1.8mm;align-items:flex-start}
.st i{flex:none;font:700 10.5pt/6mm Lexend;width:6mm;height:6mm;border-radius:50%;background:#F6C96A;color:#111;text-align:center}
.st .m{flex:1;display:flex;align-items:center;justify-content:center;font:700 15pt Andika;color:#0D47A1;padding-top:1.5mm;text-align:center;white-space:nowrap}
.k{color:#111}
.pg{display:grid;grid-template-columns:1fr 1fr;border:1px solid #1f4e8c;margin-top:2.2mm;min-height:0}
.pc{border:.5px solid #1f4e8c;padding:3.5mm;display:flex;gap:4mm;min-height:0;min-width:0}
.n{flex:none;width:10mm;height:10mm;border-radius:50%;background:#1f4e8c;color:#fff;font:700 14pt/10mm Lexend;text-align:center}
.e{display:flex;align-items:center;gap:2.6mm;font:700 24pt Andika;white-space:nowrap;align-self:flex-start}
.bl{display:inline-block;width:20mm;border-bottom:2px solid #111;height:9mm}
.w{flex:1;display:flex;flex-direction:column;font:700 14pt/1.45 Andika}.w .f{font-size:12pt}.w .an{margin-top:auto;font:400 13pt Andika;display:flex;align-items:flex-end;gap:2mm}.w .an u{flex:1;border-bottom:1.5px solid #111;height:7mm;text-decoration:none}
.self{font:12pt Andika;margin-top:1.8mm}.self i{display:inline-block;width:5.5mm;height:5.5mm;border:1.2px solid #111;vertical-align:-1mm;margin:0 2mm 0 0}.self span{margin-right:10mm}
table.c{border-collapse:collapse;font:700 16pt/1.12 Andika;margin:0 auto}table.c td{width:7mm;text-align:center;padding:0}table.c tr.l td{border-bottom:2px solid #111}table.c .r{font-size:10pt;color:#C0392B;line-height:1}
</style>'''
def T(s):
    s=re.sub(r'(\d+)/(\d+)',lambda m:f'<span class="f"><b>{m[1]}</b><b>{m[2]}</b></span>',s)
    return s.replace('___','<span class="bl"></span>')
def page(title,g,n,blocks,small):
    return f'<div class="page"><span class="pn">{n}</span><div class="phead"><div class="hdr"><div>Name: <span style="width:78mm">&nbsp;</span></div><div>Date: <span style="width:34mm">&nbsp;</span></div></div><div class="title">{title}: Mastery Practice<small>{g} · Awsaj Academy</small></div></div><div class="pbody">{blocks}</div><div class="pfoot"><span>{small}</span></div></div>'
def bar(c,t,h):return f'<div class="bar {c}">{t}<span class="hint">{h}</span></div>'
def chart(name,ex,steps):
    return f'<div class="ac"><div class="ah"><small>ANCHOR CHART</small>{name}</div><div class="ex">Example: {T(ex)}</div><div class="st" style="grid-template-columns:repeat({len(steps)},1fr)">'+''.join(f'<div><p><i>{i+1}</i><span>{a}</span></p><div class="m"><span>{T(b)}</span></div></div>' for i,(a,b) in enumerate(steps))+'</div></div>'
def grid(cells,flex=1):return f'<div class="pg" style="flex:{flex} 1 0;grid-auto-rows:1fr">'+''.join(cells)+'</div>'
def eq(n,s):return f'<div class="pc"><span class="n">{n}</span><div class="e">{T(s)}</div></div>'
def wd(n,s,u=None):return f'<div class="pc"><span class="n">{n}</span><div class="w"><div>{T(s)}</div>'+(f'<div class="an">Answer: <u></u> {u}</div>' if u else '')+'</div></div>'
SELF='<div class="self"><span><i></i>I can do this on my own.</span><span><i></i>I need more practice.</span></div>'
CUT='<div class="cut" style="margin:2mm 0 1mm">✂ cut here</div>'
def ex(x):return CUT+bar('sec-mx','Mastery exit ticket','On your own. Do not look at the chart.')+grid([eq(i+1,s) for i,s in enumerate(x)],.8)+SELF
def doc(name,pages,cls):open(OUT+name+'.html','w').write(f'<!doctype html><meta charset=utf-8><link rel=stylesheet href="../lessons/styles/sheet-b72c1d9f7f.css">{CSS}<body class="{cls}">'+''.join(pages))
B1=bar('sec-m','Mastery Practice','Look at the steps. Then work on your own.')

ft='Add fractions within 1';fs='Grade 4 · 4.NF.B.3 · Awsaj Academy'
C1=chart('Add fractions','1/2 + 1/6',[('Make the denominators the same.','1/2 = 3/6'),('Write the new sum.','3/6 + 1/6'),('Add the numerators. Keep the denominator.','3/6 + 1/6 = 4/6')])
C2=chart('Find the missing fraction','1/4 + ___ = 8/12'.replace('___','<span class="bl" style="width:11mm;height:5mm"></span>'),[('Make the denominators the same.','1/4 = 3/12'),('Subtract the part you know.','8/12 − 3/12 = 5/12'),('Check. Add the parts.','3/12 + 5/12 = 8/12')])
C3=chart('Solve a word problem','Ali drinks 1/2 L of water. Then he drinks 1/4 L. How much does he drink in all?',[('Write the sum.','1/2 + 1/4'),('Solve it.','2/4 + 1/4 = 3/4'),('Write the answer with its unit.','3/4 L')])
fr=['1/2 + 3/8 =','1/3 + 2/9 =','1/5 + 3/10 =','2/3 + 1/12 =','4/15 + 2/5 =','3/4 + 3/16 =']
fx=['2/5 + 4/15 =','5/16 + 1/2 =']
W4=[('Noor reads 1/2 of a book. Then she reads 3/10 of it. How much does she read in all?','of the book'),('Hamad walks 2/5 km. Then he walks 7/15 km. How far does he walk in all?','km'),('A jug has 1/3 L of juice. Mariam adds 5/12 L. How much juice is there now?','L'),('Omar paints 1/6 of a wall. Then he paints 7/12 of it. How much does he paint in all?','of the wall')]
for q,_ in W4:
    a,b=re.findall(r'\d+/\d+',q);assert Q(a)+Q(b)<1
doc('fr2',[page(ft,'Grade 4',1,B1+C1+grid([eq(i+1,s) for i,s in enumerate(fr[:4])],2)+C2+grid([eq(5,'1/2 + ___ = 9/10'),eq(6,'___ + 1/3 = 8/9')],1),fs),
 page(ft,'Grade 4',2,B1+C3+grid([wd(7+i,*w) for i,w in enumerate(W4)],2.3)+ex(fx),fs)],'g4')
def col(top,x,ans,car=''):
    t=lambda s,c='',r='':f'<tr class="{c}">'+''.join(f'<td class="{r}">{d if d!="_" else "&nbsp;"}</td>' for d in s)+'</tr>'
    return '<table class="c k">'+t('__'+top)+t('×__'+x,'l')+t(ans)+(t(car,'','r') if car else '')+'</table>'
mt='Multiply a 2-digit number by a 1-digit number';ms='Grade 3 · 3.NBT.A.3 · 4.NBT.B.5 · Awsaj Academy'
M1=chart('Multiply with the short method','43 × 7',[('Multiply the ones: 7&nbsp;×&nbsp;3&nbsp;=&nbsp;21. Write 1. Exchange for 2 tens.',col('43','7','___1','__2_')),('Multiply the tens: 7&nbsp;×&nbsp;4&nbsp;=&nbsp;28. Add 2 tens. Write 30.',col('43','7','_301','__2_')),('Check. Estimate with tens.','40 × 7 = 280<br>301 is close.')])
M2=chart('Is it right?','Omar says 26 × 4 = 84. Is Omar right?',[('Solve it yourself.','26 × 4 = 104'),('Compare.','104 is not 84'),('Say yes or no. Say why.','<span style="white-space:normal;font-size:12pt;line-height:1.3">No. Omar did not add the 2 tens.</span>')])
M3=chart('Solve a word problem','There are 5 bags. Each bag has 23 dates. How many dates are there in all?',[('Write the multiplication.','23 × 5'),('Solve it.','23 × 5 = 115'),('Write the answer with its unit.','115 dates')])
m=['46 × 3 =','27 × 5 =','63 × 4 =','38 × 7 =','79 × 8 =','96 × 9 =']
W3=[('One box holds 36 pens. A school buys 7 boxes. How many pens are there in all?','pens'),('One bus has 48 seats. There are 4 buses. How many seats are there in all?','seats'),('A ticket costs QR 35. Yusuf buys 6 tickets. How much does Yusuf pay?','riyals'),('Sara reads 28 pages every day. How many pages does Sara read in 8 days?','pages')]
doc('mu2',[page(mt,'Grade 3',1,B1+M1+grid([eq(i+1,s) for i,s in enumerate(m[:4])],2)+M2+grid([wd(5,'Ali says 37 × 6 = 182. Is Ali right? Why?'),wd(6,'Huda says 45 × 3 = 135. Is Huda right? Why?')],1),ms),
 page(mt,'Grade 3',2,B1+M3+grid([wd(7+i,*w) for i,w in enumerate(W3)],2.3)+ex(['58 × 4 =','74 × 6 =']),ms)],'g3')
open(OUT+'chart.html','w').write(f'<!doctype html><meta charset=utf-8><link rel=stylesheet href="../lessons/styles/sheet-b72c1d9f7f.css">{CSS}<body class="g4"><div id=c style="width:128mm">{C1}</div>')
assert Q(1,2)+Q(1,6)==Q(4,6) and Q(1,4)+Q(5,12)==Q(8,12) and Q(1,2)+Q(1,4)==Q(3,4) and Q(1,2)+Q(4,10)==Q(9,10) and Q(5,9)+Q(1,3)==Q(8,9)
for s in fr+fx:
    a,b=re.findall(r'\d+/\d+',s);assert Q(a)+Q(b)<1
assert 43*7==301 and 26*4==104 and 37*6==222 and 45*3==135 and 23*5==115 and 36*7==252 and 48*4==192
