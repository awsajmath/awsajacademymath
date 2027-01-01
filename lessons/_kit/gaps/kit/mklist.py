# mklist.py PREFIX N scanfiles.. : lists for the helpers from the scans; skips places a click shows to have steps, done problems, and (SKIP=file) lessons
import json,sys,os,re,glob,collections
pre,N,files=sys.argv[1],int(sys.argv[2]),sys.argv[3:]; skip=set(open(os.environ['SKIP']).read().split()) if os.environ.get('SKIP') else set(); only=set(open(os.environ['ONLY']).read().split()) if os.environ.get('ONLY') else None
has={(r['slug'],r['q'],r['k']) for f in glob.glob('ck*.out') for r in map(json.loads,open(f)) if r.get('has')}
done={tuple(p.split('|')) for f in glob.glob('w/*.json') if '-shot' not in f for p in [y['slug']+'|'+y['q'] for y in json.load(open(f))]}
out=[]; n=collections.Counter(); al=set()
for f in files:
    for l in open(f):
        r=json.loads(l); 
        if r['slug'] in skip or r['slug'] in al or only is not None and r['slug'] not in only: continue
        if r.get('fail'): print('FAIL',r['slug']); continue
        al.add(r['slug'])
        for p in r['bad']:
            if (r['slug'],p['q']) in done: continue
            need=[t for t in p['tools'] if t.get('none') and t['k']!='sharemat' and (r['slug'],p['q'],t['k']) not in has]; plus=max(0,3-len(p['tools']))
            if not need and not plus: continue
            n['need']+=len(need); n['plus']+=plus; n[p['q'].split('-')[0]]+=1
            out.append(dict(slug=r['slug'],q=p['q'],words=p['words'],text=p['text'],key=p['key'],tools=[t['k'] for t in p['tools']],need=[[t['k'],t['cfg']] for t in need],keep=[[t['k'],(t.get('end') or [''])[-1]] for t in p['tools'] if t not in need],plus=plus))
print(len(al),'lessons',len(out),'problems',dict(n))
if N:
    by=collections.OrderedDict()
    for x in sorted(out,key=lambda x:x['slug']): by.setdefault(x['slug'],[]).append(x)
    P=[[]]
    for s,L in by.items():
        if len(P[-1])>=len(out)/N and len(P)<N: P.append([])
        P[-1]+=L
    cl=lambda t,m:re.sub(r'\s+',' ',str(t or '')).strip()[:m]
    for i,p in enumerate(P):
        nm=f'{pre}{i+1}'; json.dump(p,open(f'w/{nm}.json','w'),ensure_ascii=False)
        with open(f'w/{nm}.txt','w') as o:
            for x in p:
                pic='' if cl(x['text'],400)==cl(x['words'],400) or len(cl(x['text'],400))<=len(cl(x['words'],400)) else ' | PIC: '+cl(x['text'],400)[len(cl(x['words'],400)) if cl(x['text'],400).startswith(cl(x['words'],400)) else 0:][:160]
                o.write(f"{x['slug']}|{x['q']} :: {cl(x['words'],330)}{pic} | K: {cl(x['key'],200)} | HAS: {'; '.join(k+' ('+cl(re.sub('Class echo.*','',e or ''),130)+')' for k,e in x['keep'])} | NEED: {' '.join(k for k,_ in x['need'])}{' +'+str(x['plus']) if x['plus'] else ''}\n")
        print(nm,len(p),os.path.getsize(f'w/{nm}.txt'))
