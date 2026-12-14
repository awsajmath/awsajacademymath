import json, glob, re, sys, collections
sys.path.insert(0,'/home/claude/awsajacademymath/lessons/_kit'); import tools_catalog as T
P='/home/claude/awsajacademymath/lessons/_kit/card_text_k3.json'
d=json.load(open(P))
files=sorted(glob.glob('/tmp/s3/kpic/edits_*.json'))+['/tmp/s3/fix2c/edits.json']
ok=0; bad=[]; seen={}; slugs=set()
BADRX=[('em dash','—'),('en dash','–'),('hop',r'\b[Hh]op(s|ped|ping)?\b'),('lots of',r'\b[Ll]ots of\b'),('colour',r'olour'),('sweets',r'\bsweets\b')]
for f in files:
    for e in json.load(open(f)):
        slug,ei=e['slug'],e['ei']; s=e.get('set',{})
        if slug not in d or ei>=len(d[slug]): bad.append((f,slug,ei,'no entry')); continue
        en=d[slug][ei]
        if 'slide' in e and e['slide']!=en['slide']: bad.append((f,slug,ei,'slide mismatch')); continue
        prob=[]
        for k,v in s.items():
            if k not in ('visual','concrete','visual_tool','concrete_tool'): prob.append('field '+k); continue
            if k in ('visual','concrete'):
                if not isinstance(v,list) or not v or not all(isinstance(x,str) and x.strip() for x in v): prob.append('empty '+k)
                for x in v:
                    for nm,rx in BADRX:
                        if re.search(rx,x): prob.append(nm+': '+x[:60])
            else:
                if v is not None:
                    for t in v:
                        if t.get('k') not in T.EXISTING: prob.append('tool '+str(t.get('k')))
        if prob: bad.append((f.split('/')[-1],slug,ei,prob)); continue
        if (slug,ei) in seen: bad.append((f,slug,ei,'dup with '+seen[(slug,ei)]))
        seen[(slug,ei)]=f.split('/')[-1]
        en['new'].update(s); en.setdefault('fix2','')
        en['fix2']=(e.get('why') or '')[:200]; ok+=1; slugs.add(slug)
print('applied',ok,'bad',len(bad))
for b in bad: print(' ',b)
if '--write' in sys.argv:
    json.dump(d,open(P,'w'),ensure_ascii=False,indent=1); open('/tmp/s3/edited_slugs.txt','w').write('\n'.join(sorted(slugs)))
