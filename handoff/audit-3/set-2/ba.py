import pymupdf,subprocess,io
from PIL import Image,ImageDraw,ImageFont,ImageChops
OUT='/mnt/project-files/audit-3-fixes/'
F=lambda z:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',z)
def pg(f,i,old,dpi=110):
    d=pymupdf.open(stream=subprocess.run(['git','show','6b2c26af:'+f],capture_output=True).stdout) if old else pymupdf.open(f)
    return Image.open(io.BytesIO(d[i].get_pixmap(dpi=dpi).tobytes('png'))).convert('RGB')
def pair(name,title,a,b):
    h=max(a.height,b.height); W=a.width+b.width+60; o=Image.new('RGB',(W,h+130),'white'); d=ImageDraw.Draw(o)
    d.text((20,14),title,font=F(30),fill='#222'); d.text((20,68),'Before',font=F(34),fill='#c62828'); d.text((a.width+60,68),'After',font=F(34),fill='#2e7d32')
    o.paste(a,(0,122)); o.paste(b,(a.width+60,122)); d.line((a.width+30,68,a.width+30,h+130),fill='#999',width=3); o.save(OUT+name+'.png',optimize=True); print(name,o.size)
def diffbox(a,b):
    return ImageChops.difference(a,b).convert('L').point(lambda v:255 if v>60 else 0).getbbox()
if __name__=='__main__':
    for f in ('g1-divide-by-10','g1-count-money-pounds-and-pence','g1-count-sides-on-2d-shapes'):
        p=f'lessons/{f}/sheet.pdf'
        for i in range(len(pymupdf.open(p))):
            a,b=pg(p,i,1),pg(p,i,0); bb=diffbox(a,b)
            if bb: print(f,i,bb,a.size)
