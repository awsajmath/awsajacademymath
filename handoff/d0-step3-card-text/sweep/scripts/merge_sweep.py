"""merge sweep edits (id-based) into card_text_k3.json.  usage: merge_sweep.py EDITS_GLOB... [--write]"""
import sys, json, glob, gzip, re, html, collections
sys.path.insert(0,'/tmp/w'); sys.path.insert(0,'/home/user/awsajacademymath/lessons/_kit')
import scanraw, tools_catalog as T
R='/home/user/awsajacademymath'; P=R+'/lessons/_kit/card_text_k3.json'
cards=json.load(gzip.open(R+'/handoff/d0-step3-card-text/sweep/cards.json.gz'))
byid={r['id']:r for r in cards}
key=lambda r:(r['slug'],json.dumps(r['concrete']),json.dumps(r['visual']),json.dumps(r['concrete_tool']),json.dumps(r['visual_tool']))
pos=collections.defaultdict(set)
for l in open('/tmp/s3/cards_now.jsonl'):
    r=json.loads(l); pos[key(r)].add((r['slide'],r['q']))
d=json.load(open(P))
BAD=[('em dash','—'),('en dash','–'),('Ring',r'\b[Rr]ing\b'),('hop',r'\b[Hh]op(s|ped|ping)?\b'),('lots of',r'\b[Ll]ots of\b'),('tick',r'\bticks?\b(?! marks?)'),('sweets',r'\bsweets\b'),('colour',r'olour')]
files=[f for a in sys.argv[1:] if a!='--write' for f in sorted(glob.glob(a))]
mainc={}; ok=0; bad=[]; seen={}; slugs=set(); appended=updated=0; kinds=collections.Counter(); per=collections.Counter()
for f in files:
    for e in json.load(open(f)):
        i=e.get('id'); s=e.get('set') or {}
        if i not in byid: bad.append((f,i,'no card')); continue
        if i in seen: bad.append((f,i,'dup with '+seen[i])); continue
        r=byid[i]; slug=r['slug']; prob=[]
        for k in ('concrete','visual'):
            if isinstance(s.get(k),list):
                s[k]=[re.sub(r'\bticks\b','tick marks',re.sub(r'\bMark a tick at\b','Draw a tick mark at',re.sub(r'\b(in a|red) ring\b',r'\1 circle',x))) if isinstance(x,str) else x for x in s[k]]
        for k,v in s.items():
            if k not in ('concrete','visual','concrete_tool','visual_tool'): prob.append('field '+k); continue
            if k in ('concrete','visual'):
                if not isinstance(v,list) or not v or not all(isinstance(x,str) and x.strip() for x in v): prob.append('empty '+k); continue
                for x in v:
                    for nm,rx in BAD:
                        if re.search(rx,x): prob.append(nm+': '+x[:70])
            elif v is not None:
                if not isinstance(v,list) or not v: prob.append('tool shape '+k); continue
                for t in v:
                    if not isinstance(t,dict) or (t.get('k') not in T.EXISTING and t.get('k') not in {o.get('k') for o in (r.get(k) or []) if isinstance(o,dict)}): prob.append('tool key '+str(t.get('k') if isinstance(t,dict) else t))
        if not s: prob.append('empty set')
        if prob: bad.append((f.split('/')[-1],i,slug,prob)); continue
        seen[i]=f.split('/')[-1]
        ns={k:([html.escape(html.unescape(x.strip()),quote=False) for x in v] if k in ('concrete','visual') else v) for k,v in s.items()}
        if slug not in mainc: mainc[slug]=scanraw.scan('origin/main',slug)
        ps=pos.get(key(r))
        if not ps: bad.append((f,i,slug,'no position')); continue
        olds=[]
        for p in sorted(ps):
            m=mainc[slug].get(p)
            if m is None: bad.append((f,i,slug,'no main card at',p)); continue
            if m not in olds: olds.append(m)
        L=d.setdefault(slug,[])
        for m in olds:
            hit=[en for en in L if en['old'].get('concrete',m['concrete'])==m['concrete'] and en['old'].get('visual',m['visual'])==m['visual']]
            if hit:
                for en in hit:
                    en['new'].update(ns); en['fix2']=(e.get('why') or '')[:200]
                    en['fix']=(en.get('fix','')+' | sweep: '+','.join(e.get('kinds',[])))[:300]
                updated+=1
            else:
                L.append({'slide':min(ps)[0],'part':'','old':{'concrete':m['concrete'],'visual':m['visual']},'new':dict(ns),
                          'fix':'sweep: '+','.join(e.get('kinds',[])),'fix2':(e.get('why') or '')[:200]})
                appended+=1
        ok+=1; slugs.add(slug); per[r['grade']]+=1
        for k in e.get('kinds',[]): kinds[k]+=1
print('edits ok',ok,'bad',len(bad),'entries updated',updated,'appended',appended); print(dict(kinds)); print(dict(per))
for b in bad: print(' BAD',b)
if '--write' in sys.argv:
    json.dump(d,open(P,'w'),ensure_ascii=False,indent=1); open('/tmp/w/edited_slugs.txt','w').write('\n'.join(sorted(slugs)))
