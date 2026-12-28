import json,re,sys
from collections import OrderedDict
D=json.load(open('/tmp/js/data.json'))['PACING']; WD=[(k,v['days']) for k,v in D['weekDates'].items() if v['days']]
# four Kindergarten lessons share two short names on the site; the spec tells them apart
_REN={(6,8):'1 more, 1 less (within 50)',(12,5):'1 more, 1 less (within 100)',(6,5):'Break apart into tens and ones (within 50)',(12,3):'Break apart into tens and ones (within 100)'}
for _w in D['grades']['K']['weeks']:
    for _t in _w['t'].values():
        for _i in _t.get('st',[]): _i['n']=_REN.get((_i.get('b'),_i.get('s')),_i['n'])
def nz(s):
    s=s.lower().replace('partition','break apart').replace('pictogram','picture graph').replace('recognise','recognize').replace('metre','meter').replace('litre','liter').replace('take away','subtract')
    s=re.sub(r'\b(the|a|an|using|with|and|of|to|on|in)\b',' ',s); return re.sub(r'[^a-z0-9]+','',s)
def live(G,t):
    o=OrderedDict((w,[]) for w,_ in WD)
    for w in D['grades'][G]['weeks']:
        if w['wk'] in o: o[w['wk']]=w['t'].get(t,{}).get('st',[])
    return o
def spec(G):
    dom=[]
    for l in open(f'{G}.tsv').read().split('\n'):
        if not l.strip(): continue
        p=l.split('\t')
        if p[0]=='D': dom.append(dict(id=p[1],name=p[2],items=[]))
        elif p[0] in 'TX': dom[-1]['items'].append(dict(t=p[0],n=p[1],lv=next((x for x in p[2:] if x and set(x)<=set('SPE')),'SPE')))
        else:
            two=''.join(x[2:] for x in p[3:] if x.startswith('2:')); tag=' '.join(x for x in p[3:] if not x.startswith('2:'))
            dom[-1]['items'].append(dict(t='L',n=p[2],lv=p[1],two=two,tag=tag))
    return dom
PAC=dict(S='standard',P='priority',E='essential')
if __name__=='__main__':
    for G in sys.argv[1:]:
        dom=spec(G); past={}; print('=======',G,'days W15-35',sum(d for w,d in WD if 'W15'<=w<='W35'),'W15-38',sum(d for w,d in WD if w>='W15'),'weeks',sum(1 for w,d in WD if w>='W15'))
        for L,t in PAC.items():
            lv=live(G,t); past[L]=[i for w in lv if w<='W14' for i in lv[w] if i.get('f') in(None,'committee')]
            ex=[(w,i['d']) for w in lv if w<='W14' for i in lv[w] if i.get('f')=='exam']; T14=[(w,i.get('k'),i.get('d'),i['n'][-28:]) for w in lv if 'W11'<=w<='W14' for i in lv[w] if i.get('f')=='test']
            names={nz(i['n']) for d in dom for i in d['items']}
            print(L,'exams by W14',ex,'| not matched:',[i['n'][:60] for i in past[L] if nz(i['n']) not in names and 'review' not in i['n'].lower()][:12]); 
            if L=='S': print('   tests W11-14',T14)
        for d in dom:
            print('--',d['id'],end=': ')
            r=[]
            for i in d['items']:
                if i['t']!='L': r.append('['+i['n'][:22]+']'); continue
                left=''.join(L for L in i['lv'] if nz(i['n']) not in {nz(x['n']) for x in past[L]})
                if left: r.append(i['n'][:40]+'('+left+(' '+i['tag'][:14] if i['tag'] else '')+')')
            n={L:sum((2 if L in i['two'] else 1) for i in d['items'] if i['t']=='L' and L in i['lv'] and nz(i['n']) not in {nz(x['n']) for x in past[L]}) for L in 'SPE'}
            print(n,' | '.join(r))
