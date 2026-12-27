import sys; sys.path.insert(0,'/tmp/work')
from ba import *
import os
def two(p,i,box=None): 
    a,b=pg(p,i,1),pg(p,i,0); s=lambda im:im.crop(box) if box else im
    return s(a),s(b)
os.chdir('/home/claude/awsajacademymath')
pair('1-grade-1-answers-off-the-paper','1. Grade 1 papers no longer print the answers (10 papers)',*two('lessons/g1-count-sides-on-2d-shapes/sheet.pdf',0,(40,300,880,760)))
def bp(f):
    import pymupdf
    for i in range(len(pymupdf.open(f))):
        a,b=pg(f,i,1,60),pg(f,i,0,60); bb=diffbox(a,b)
        if bb and (bb[2]-bb[0])*(bb[3]-bb[1])>9000: return i
for n,(name,t,f) in enumerate((('2-boxes-off-the-words','2. Boxes no longer cover the words (11 pages)','lessons/g2-tell-the-time-to-the-minute/sheet.pdf'),('3-angles-you-can-see','3. The angle pictures are big enough to read','lessons/g4-classify-angles/sheet.pdf'),('4-triangle-matches-its-labels','4. The triangle matches its labels (Geometry strand test)','lessons/tests/strand-geometry/B.pdf'),('5-answer-key-shows-every-digit','5. The Decimals key shows the whole answer (6 keys)','lessons/tests/g5-decimals/essential-post-key.pdf'))):
    i=bp(f); print(f,i); pair(name,t,*[x.resize((x.width*7//10,x.height*7//10)) for x in two(f,i)])
