# Puts before and after side by side: python3 compose.py <shots folder> <out folder>
import sys
from PIL import Image,ImageDraw,ImageFont
S,O=sys.argv[1:3]
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
def im(n): return Image.open(f'{S}/{n}.png').convert('RGB')
def sheet(rows,out):
    W=2000;g=40;cells=[[(l,c,(lambda i:i.resize((W,round(i.height*W/i.width)),Image.LANCZOS))(im(n))) for l,c,n in r] for r in rows]
    hs=[max(i.height for *_,i in r)+80 for r in cells]
    P=Image.new('RGB',(W*2+g*3,sum(hs)+g*(len(rows)+1)),'#F4F1EA');d=ImageDraw.Draw(P);y=g
    for r,h in zip(cells,hs):
        for k,(l,c,i) in enumerate(r):
            x=g+k*(W+g);d.rounded_rectangle([x,y,x+W,y+68],12,fill=c);d.text((x+24,y+14),l,fill='white',font=F(34));P.paste(i,(x,y+80))
        y+=h+g
    P.save(f'{O}/{out}');print(out,P.size)
R,G='#8E1B1B','#1C6430'
for o,n in (('1','color bands'),('2','big number tiles')):
    sheet([[('BEFORE: D12 is open',R,'open-D12-1500-before'),(f'AFTER, option {o}: {n}, D12 is open',G,f'open-D12-1500-{o}')],
           [('BEFORE: this week (D9) is open',R,'this-week-1500-before'),(f'AFTER, option {o}: this week (D9) is open',G,f'this-week-1500-{o}')]],f'option-{o}-before-after.png')
