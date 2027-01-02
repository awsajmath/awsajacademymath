from PIL import Image, ImageDraw, ImageFont
P='/tmp/nf/proto/'
F=lambda s,b=1: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
rows=[('pk','Pre-K skill',10,6,8),('k','Kindergarten skill',40,8,12),('g2p','Grade 2 skill',39,12,21),('g4','Grade 4 skill',39,18,24)]
W,H=560,792; im=Image.new('RGB',(3*(W+30)*2+90,2*(H+130)+110),'#F4F1EA'); d=ImageDraw.Draw(im)
d.text((40,26),'How big is "times bigger"? Before, choice 1 and choice 2 (same scale)',font=F(38),fill='#1A1614')
for i,(k,t,a,b,c) in enumerate(rows):
  x=40+(i%2)*(3*(W+30)+20); y=100+(i//2)*(H+130); d.text((x,y),t,font=F(28),fill='#1A1614')
  for j,(f,l,col) in enumerate(((k+'-before',f'BEFORE: {a} problems','#8A1C1C'),(k+'-after',f'1. Wider and taller: {b}','#1B6130'),(k+'-afterB',f'2. By area: {c}','#1F4E8C'))):
    X=x+j*(W+20); d.rounded_rectangle((X,y+42,X+W,y+84),10,fill=col); d.text((X+14,y+51),l,font=F(22),fill='#fff')
    s=Image.open(P+f+'.png').convert('RGB').resize((W,H),Image.LANCZOS); im.paste(s,(X,y+92)); d.rectangle((X-2,y+90,X+W+1,y+92+H+1),outline='#55606C',width=2)
im.save('/mnt/project-files/fluency-redesign/box-size-before-after.png')
