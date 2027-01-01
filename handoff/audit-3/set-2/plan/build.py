# compact plan -> <G>.tsv; checks titles and nesting against today's calendar and writes the "move" tags itself
import sys,json,re
from collections import OrderedDict
G=sys.argv[1]; P=json.load(open('/tmp/js/data.json'))['PACING']; g=P['grades'][G]
sys.path.insert(0,'/tmp/work'); from lib import IX
TT={'S':'standard','P':'priority','E':'essential'}
first={};ex={};pos=0
for L,t in TT.items():
    pos=0
    for w in g['weeks']:
        for i in w['t'].get(t,{}).get('st',[]):
            pos+=1
            if i.get('f')=='exam': ex[L,i['d']]=pos
            elif i.get('f') not in('test','map') and 'Mixed review' not in i['n']: first.setdefault((L,i['n']),(pos,w['wk']))
built=set(l['title'] for l in IX); out=[]; seen={}; dom=None; miss=set(n for _,n in first)
for l in open(f'{G}.src').read().split('\n'):
    if not l.strip(): continue
    if l[0]=='#': i,n=l[1:].split('|'); dom=i; out.append(f'D\t{i}\t{n}'); continue
    if l[0]=='*': out.append('T\t'+l[1:].replace('|','\t')); continue
    if l=='X': out.append('X\tDomain assessment'); continue
    lv,r=l.split(' ',1); a=r.split(' ;'); n=a[0].strip(); tags=[x.strip() for x in a[1:]]
    if G!='PK' and n in seen: print('TWICE',n)
    seen[n]=1; miss.discard(n)
    now=''.join(L for L in 'SPE' if (L,n) in first)
    if n not in built: print('NOT BUILT/TITLE?',n)
    if now=='' and not any('new' in t for t in tags): print('no new tag',n)
    if set(now)-set(lv): print('LOST for',set(now)-set(lv),n)
    if lv not in('SPE','SP','S'): print('nesting',lv,n)
    add=''.join(L for L in lv if L not in now)
    if now and add: tags.insert(0,'add '+add)
    mv=[(L,first[L,n][1]) for L in now if (L,dom) in ex and first[L,n][0]>ex[L,dom]]
    if mv:
        wk=dict(mv); w=wk.get('P',mv[0][1]); tags.insert(0,'move '+''.join(L for L,_ in mv)+':'+w); print('move',n,mv)
    out.append('\t'.join(['L',lv,n]+tags))
if miss: print('MISSING',miss)
open(f'{G}.tsv','w').write('\n'.join(out)+'\n')
