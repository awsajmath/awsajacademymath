import json
from jan import *
for G in ['PK','K','G1','G2','G3','G4','G5']:
    T=json.load(open(f'{G}.keep.json'))
    for L,t in PAC.items():
        lv=live(G,t); f=lambda n:nz(n.replace('Strand placement assessment','Strand assessment'))
        A=[(f(i['n']) if i.get('f')!='exam' else 'X'+i['d']) for w in lv if w>='W15' for i in lv[w] if i.get('f')!='map' and 'review' not in i['n'].lower()]
        B=[];[B.append(f(i['n']) if i['t']!='X' else 'X'+i['d']) for w in T['plan'][L] for i in T['plan'][L][w] if i['tag'] not in('added','moved') and (not B or B[-1]!=(f(i['n']) if i['t']!='X' else 'X'+i['d']))]
        it=iter(A); ok=all(any(x==y for y in it) for x in B); X=[x for x in B if x[0]=='X' and x[1:].isupper()]; XA=[x for x in A if x[0]=='X' and x[1:].isupper()]
        miss=[x for x in A if x not in B and x not in [f(i['n']) for w in T['plan'][L] for i in T['plan'][L][w]]]
        un=[x for x in B if x.startswith(('unit','strand'))]; UA=[x for x in A if x.startswith(('unit','strand'))]
        print(G,L,'live order kept',ok,'domain tests',X==XA,'unit and strand tests',un==UA,'missing',miss[:4],len(miss))
