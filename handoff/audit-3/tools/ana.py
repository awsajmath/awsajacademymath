import json,re,collections,statistics as st
def load(f):
  o={}
  for l in open(f):
    try:r=json.loads(l);o[r['slug']]=r
    except Exception:pass
  return o
S=load('w/steps.jsonl');T=load('w/tools.jsonl')
sec=lambda q:'homework' if q.startswith('hw') else 'lesson'
print('STEPS lessons',len(S),'fail',sum('fail' in r for r in S.values()),'page errors',sum(bool(r['er']) for r in S.values()),collections.Counter(e for r in S.values() for e in r['er']).most_common(4))
for g in('lesson','homework'):
  P=[(s,p) for s,r in S.items() for p in r['p'] if sec(p['q'])==g];n=len(P)
  W=[x for x in P if x[1].get('s')]
  cl=[len(p['s']) for _,p in W]
  def c(name,f):
    h=[(s,p['q']) for s,p in W if f(p)];print('  ',name,len(h),f'{100*len(h)/len(W):.1f}%',h[:5]);return h
  print(g,n,'opened',len(W),'none',n-len(W),'clicks median',st.median(cl),'p90',sorted(cl)[int(.9*len(cl))],'max',max(cl),'>=12',sum(x>=12 for x in cl))
  c('no question at any step',lambda p:not any(x['ask'] or '?' in re.sub(r'Why\?.*','',x['t']) for x in p['s']))
  c('no picture at any step',lambda p:not any(x['n'] for x in p['s']))
  c('some step without picture',lambda p:any(x['n'] for x in p['s']) and not all(x['n'] for x in p['s']))
  c('no Why on last card',lambda p:'Why?' not in ' '.join(x['t'] for x in p['s'][-1:]))
  c('no Why nor echo',lambda p:'Why?' not in ' '.join(x['t'] for x in p['s'][-1:]) and not p['end'].split('|')[-1].strip())
  c('picture never changes, 4+ clicks',lambda p:len(p['s'])>=4 and len({x['h'] for x in p['s'] if x['n']})==1)
  c('? left in last picture',lambda p:bool(re.search(r'(^| )\?( |$)',p['s'][-1]['px'])))
  c('two steps same words',lambda p:len([x['t'] for x in p['s'] if x['t']])-len({re.sub(r'^\d','',x['t']) for x in p['s'] if x['t']})>=1)
  c('raw code',lambda p:'&gt;' in json.dumps(p) or '&lt;' in json.dumps(p))
  c('NaN/undefined/null',lambda p:bool(re.search(r'NaN|undefined|\bnull\b(?!,|})',' '.join(x['t']+x['px'] for x in p['s'])+p['end'])))
  c('buttons cut or covered',lambda p:bool(p.get('cut0') or p.get('cut1')))
  c('stopped (Next does nothing)',lambda p:'stuck' in p and len(p['s'])>3)
  ph=[max(x['ph'] for x in p['s']) for _,p in W if any(x['n'] for x in p['s'])];print('   picture height median',st.median(ph),'under 150:',sum(h<150 for h in ph))
print('TOOLS lessons',len(T),'fail',sum('fail' in r for r in T.values()))
B=collections.Counter();X=collections.Counter();rows=collections.Counter();why=collections.Counter();no=[];first=collections.Counter()
for s,r in T.items():
  for p in r.get('problems',[]):
    M=[t for t in p['tools'] if t['at']!='x'];E=[t for t in p['tools'] if t['at']=='x']
    if p['q'].startswith(('hw','mchart')):continue
    rows[len(M),bool(E)]+=1
    for t in M:B[t.get('is')]+=1
    for t in E:X[t.get('is')]+=1
    for t in M+E:
      if t.get('is')=='none':why[str(t.get('none'))]+=1
    if M:first[M[0].get('is')]+=1
    ok=[t for t in M+E if t.get('is') in('fits','read','word')]
    if not ok:no.append((s,p['q'],p.get('label'),[(t['name'],t.get('is')) for t in M+E]))
print('best',sum(B.values()),B);print('extra',sum(X.values()),X);print('first tool',first);print('none why',why.most_common(8));print('rows',sorted(rows.items()));print('no tool that works it',len(no),'no tool at all',sum(not x[3] for x in no),no[:6])
json.dump(no,open('w/no.json','w'))
