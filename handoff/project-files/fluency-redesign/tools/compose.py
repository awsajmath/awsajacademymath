from PIL import Image, ImageDraw, ImageFont
import glob
P='/tmp/nf/proto/'; O='/mnt/project-files/fluency-redesign/'
F=lambda s,b=1: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
def op(n,w): i=Image.open(P+n+'.png').convert('RGB'); return i.resize((w,round(i.height*w/i.width)),Image.LANCZOS)
RED='#8A1C1C'; GR='#1B6130'; BL='#1F4E8C'
def bar(d,x,y,w,t,c): d.rounded_rectangle((x,y,x+w,y+58),12,fill=c); d.text((x+20,y+13),t,font=F(27),fill='#fff')
def fr(im,d,i,x,y): im.paste(i,(x,y)); d.rectangle((x-2,y-2,x+i.width+1,y+i.height+1),outline='#55606C',width=2)
def two(case,out,title,skill):
  a,b,c=op(f'scr-{case}-before1',1000),op(f'scr-{case}-before2',1000),op(f'scr-{case}-A',2000)
  im=Image.new('RGB',(3140,1440),'#F4F1EA'); d=ImageDraw.Draw(im); d.text((40,28),title,font=F(40),fill='#1A1614'); d.text((40,84),skill,font=F(26,0),fill='#333')
  bar(d,40,140,1000,'BEFORE: two screens, gray pages',RED); fr(im,d,a,40,214); fr(im,d,b,40,830)
  bar(d,1090,140,2000,'AFTER: one screen, only pages that work',GR); fr(im,d,c,1090,214); im.save(O+out)
two('pk','screens-A-prek-skill.png','Design A: everything on one screen','A Pre-K skill opened from a Grade 5 lesson: Count the dots (6 to 10)')
two('g2','screens-A-grade-2-skill.png','Design A: everything on one screen','A Grade 2 skill: Add and subtract two 2-digit numbers')
a,b=op('scr-g2-before1',1000),op('scr-g2-before2',1000); B=[op('scr-g2-B%d'%i,1000) for i in (1,2,3)]
im=Image.new('RGB',(3140,1440),'#F4F1EA'); d=ImageDraw.Draw(im); d.text((40,28),'Design B: one question at a time, three steps',font=F(40),fill='#1A1614'); d.text((40,84),'A Grade 2 skill: Add and subtract two 2-digit numbers',font=F(26,0),fill='#333')
bar(d,40,140,1000,'BEFORE: two screens, gray pages',RED); fr(im,d,a,40,214); fr(im,d,b,40,830)
bar(d,1090,140,2010,'AFTER: three screens, one choice on each',GR); fr(im,d,B[0],1090,214); fr(im,d,B[1],2100,214); fr(im,d,B[2],1090,830); im.save(O+'screens-B-grade-2-skill.png')
# sheets
info=[('pk','Pre-K skill, opened in a Grade 5 lesson','3.5 times'),('k','Kindergarten skill, opened in a Grade 5 lesson','3 times'),('g1','Grade 1: Add and subtract within 20','2.5 times'),('g2s','Grade 2: Stacked','2.5 times'),('g3','Grade 3: 3s and 6s','2.5 times'),('g4','Grade 4: Use × facts','2 times'),('g4w','Grade 4: Room to work','2 times'),('g5','Grade 5: Multiples of 10','same size')]
N={'pk':(10,6),'k':(40,8),'g1':(52,12),'g2s':(56,12),'g3':(52,12),'g4':(39,18),'g4w':(8,6),'g5':(26,24)}
for part,ks in (('1',info[:4]),('2',info[4:])):
  W=700;H=990; im=Image.new('RGB',(2*(2*W+100)+40,2*(H+150)+110),'#F4F1EA'); d=ImageDraw.Draw(im); d.text((40,28),'Practice sheets, before and after (same scale)',font=F(40),fill='#1A1614')
  for n,(k,t,s) in enumerate(ks):
    x=40+(n%2)*(2*W+100); y=100+(n//2)*(H+150); d.text((x,y),f'{t} · box {s}',font=F(30),fill='#1A1614')
    for j,v in enumerate(('before','after')):
      X=x+j*(W+20); d.rounded_rectangle((X,y+46,X+W,y+92),10,fill=(RED,GR)[j]); d.text((X+16,y+55),('BEFORE' if j==0 else 'AFTER')+f': {N[k][j]} problems',font=F(24),fill='#fff'); fr(im,d,op(f'{k}-{v}',W),X,y+102)
  im.save(O+f'sheets-before-after-{part}.png')
