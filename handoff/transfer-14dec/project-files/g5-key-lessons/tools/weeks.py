from PIL import Image, ImageDraw, ImageFont
fp='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; fr='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
H1=ImageFont.truetype(fp,34); B=ImageFont.truetype(fp,24); N=ImageFont.truetype(fr,24)
weeks=[('W14',['Multi-step problems','Multiply fractions by integers','Multiply fractions by fractions','Multiplication as scaling'],4,'Solve ratio problems with a ratio table'),
 ('W17',['Decimal and fraction equivalents','Fractions as division','Add and subtract simple fractions (review)','Domain exam · Fractions'],2,'Find a percent of a number with a percent bar'),
 ('W29',['Write and interpret numerical expressions','Add or multiply?','1-step function machines'],3,'Solve one-step equations with a bar model')]
W=1900; rowh=44
Ht=140+sum((len(l)+2)*rowh+60 for _,l,_,_ in weeks)
o=Image.new('RGB',(W,Ht),'white'); d=ImageDraw.Draw(o)
d.text((30,20),'Option A: each key lesson goes right after the G5 lesson it builds on (Standard pacing shown)',font=H1,fill='#222')
d.text((30,80),'BEFORE (today)',font=B,fill='#b71c1c'); d.text((990,80),'AFTER (new lesson in green)',font=B,fill='#1b5e20')
y=130
for wk,l,at,new in weeks:
    for side,x in ((0,30),(1,990)):
        items=list(l)
        if side: items.insert(at,'★ '+new)
        d.rectangle((x,y,x+880,y+(len(items)+1)*rowh+10),outline='#999',width=2)
        d.text((x+14,y+8),wk,font=B,fill='#333')
        for i,t in enumerate(items):
            yy=y+(i+1)*rowh+4
            if t.startswith('★'):
                d.rectangle((x+8,yy-4,x+872,yy+rowh-8),fill='#cdebc4'); d.text((x+20,yy),t,font=B,fill='#1b5e20')
            else: d.text((x+20,yy),t,font=N,fill='#333')
    y+=(len(l)+2)*rowh+60
o.save('/mnt/project-files/g5-key-lessons/week-slots-before-after.png')
