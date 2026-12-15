import re,glob,collections,sys
# per file kind: how problems are numbered. A problem = element with data-q. Look at the first 400 chars after it for a number marker.
kinds=collections.defaultdict(collections.Counter); ex={}
for f in glob.glob('lessons/**/*.html',recursive=True):
    if '/_kit/' in f or '/player/' in f or 'strand-measurement' in f or f.endswith('index.html'): continue
    t=open(f,errors='ignore').read()
    kind=re.sub(r'lessons/(g\d|k|pk\d?)-[^/]+/','<lesson>/',f); kind=re.sub(r'\d+','N',kind)
    for m in re.finditer(r'<[^>]*data-q="[^"]*"[^>]*>',t):
        s=t[m.end():m.end()+500]
        n=re.search(r'class="(num|pn|qn|qnum|badge[^"]*|n|no|wn|wnum|qno|cn|bn)"',s)
        lab=n.group(1) if n else ('plain-digit' if re.match(r'\s*(<[^>]+>\s*)*\d+[.)]?\s',s) else 'none')
        kinds[kind][lab]+=1; ex.setdefault((kind,lab),f)
for k,c in sorted(kinds.items(),key=lambda x:-sum(x[1].values()))[:40]: print(k,dict(c))
print(); [print(k,v) for k,v in ex.items() if k[1]!='num'][:30]
