"""revert every paper/key/pdf/png of a form with no fixed item; report stale cut-outs."""
import json,glob,subprocess,os,sys
sys.path.insert(0,'lessons/_kit')
from tests import choice_fixes as CF
keys=set(CF.FIXES)|set(CF.SPLITS)
revert=[]
for p in sorted(glob.glob('lessons/tests/*/items.json')):
    if subprocess.run(['git','diff','--quiet','old-github/main','--',p]).returncode==0 and not subprocess.run(['git','status','--porcelain',os.path.dirname(p)],capture_output=True,text=True).stdout.strip(): continue
    folder=os.path.dirname(p); d=json.load(open(p))
    if 'versions' not in d: continue
    ids_now=set()
    for vk,v in d['versions'].items():
        for fk,f in v['forms'].items():
            hit=any((it['source_lesson']['id'],it['source_lesson']['problem']) in keys for it in f['items'])
            pngs=[f'{folder}/paper/{it["id"]}.png' for it in f['items']]; ids_now|=set(pngs)
            if not hit: revert+= [f'{folder}/{vk}-{fk}.html',f'{folder}/{vk}-{fk}-key.html',f'{folder}/{vk}-{fk}.pdf',f'{folder}/{vk}-{fk}-key.pdf']+pngs
    stale=[x for x in glob.glob(f'{folder}/paper/*.png') if x not in ids_now]
    if stale: print('STALE',stale)
revert=[r for r in revert if os.path.exists(r) and subprocess.run(['git','cat-file','-e',f'old-github/main:{r}']).returncode==0]
if revert: subprocess.run(['git','checkout','old-github/main','--']+revert,check=True)
print('reverted',len(revert))
