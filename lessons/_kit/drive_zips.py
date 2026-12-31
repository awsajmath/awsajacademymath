#!/usr/bin/env python3
"""Packs the staged Drive folder into 8 zip files for an upload in the browser.
python3 lessons/_kit/drive_zips.py /tmp/stage /tmp/parts
Part 1 makes the main folder, parts 2 to 7 are one grade folder each, part 8 is the folders 05 to 09 (use Folder upload for each)."""
import os,sys,zipfile
from concurrent.futures import ThreadPoolExecutor
S,O=sys.argv[1],sys.argv[2]; os.makedirs(O,exist_ok=True)
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import drive_export as de
R=de.ROOT_NAME; P={}
for d,_,fs in os.walk(S):
    for f in fs:
        p=os.path.join(d,f); r=os.path.relpath(p,S); x=r.split('/')
        if x[0]==de.LESSONS_TOP and x[1]!='00 PK4': P.setdefault('%d - %s lessons.zip'%(int(x[1][:2])+1,x[1][3:]),[]).append((p,'/'.join(x[1:])))
        elif x[0] in (de.QUIZ_TOP,de.FLUENCY_TOP,de.FAMILY_TOP,de.CHALLENGE_TOP,de.MATERIALS_TOP): P.setdefault('8 - Other papers.zip',[]).append((p,r))
        else: P.setdefault('1 - Send first.zip',[]).append((p,R+'/'+r))
def w(k):
    with zipfile.ZipFile(os.path.join(O,k),'w',zipfile.ZIP_STORED) as z:
        for p,r in sorted(P[k],key=lambda t:t[1]): z.write(p,r)
with ThreadPoolExecutor(4) as e: list(e.map(w,P))
for k in sorted(P):
    q=os.path.join(O,k); z=zipfile.ZipFile(q); assert len(z.namelist())==len(P[k]); print(k,len(P[k]),round(os.path.getsize(q)/1e6),'MB')
print(sum(map(len,P.values())))
