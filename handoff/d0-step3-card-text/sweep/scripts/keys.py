import re,json,glob,collections,sys
K={}
for l in open('/tmp/s3/sweep/TOOL_KEYS.md'):
    m=re.match(r'- (\w+): (.*)',l)
    if not m: continue
    parts=m.group(2).split(' | ')
    keys=set(re.findall(r'\b([a-zA-Z][a-zA-Z0-9_]*)\b', parts[1] if len(parts)>2 else ''))
    ex=parts[-1] if len(parts)>2 else ''
    keys|=set(re.findall(r'"(\w+)":',ex))
    K[m.group(1)]=keys
def unknown(t):
    k=t.get('k'); ks=K.get(k)
    if ks is None: return []
    if 'as' in ks and len(ks)<6:  # "as barchart"
        for o in ks:
            if o in K and o!=k: ks=ks|K[o]
    return [x for x in t if x!='k' and x not in ks]
if __name__=='__main__':
    c=collections.Counter()
    for f in sorted(glob.glob(sys.argv[1])):
        for e in json.load(open(f)):
            for n in ('concrete_tool','visual_tool'):
                for t in (e.get('set',{}).get(n) or []):
                    for u in unknown(t): c[(t['k'],u)]+=1
    print(sum(c.values()), c.most_common(40))
