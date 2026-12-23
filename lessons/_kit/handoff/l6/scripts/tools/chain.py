import json,glob,os,re,sys
bad=0
for f in sorted(glob.glob(sys.argv[1]+'/*.json')):
    d=json.load(open(f))
    for q,e in d.items():
        st=e.get('steps',[]); say=e.get('say',[]); say=say if isinstance(say,list) else [say]
        for t in st+[e.get('why',''),e.get('answer','')]+say:
            for seg in re.split(r'[.:;,]\s|\band\b|\bso\b|\bSo\b',t):
                if seg.count('=')<1: continue
                parts=[p.strip() for p in seg.split('=')]
                vals=[]
                for p in parts:
                    m=re.search(r'([\d\s+−×÷()-]+)$',p); n=re.match(r'^([\d\s+−×÷()-]+)',p)
                    vals.append(p)
                ev=[]
                ok=True
                for p in parts:
                    x=p.replace('−','-').replace('×','*').replace('÷','/')
                    if re.fullmatch(r'[\d\s+\-*/()]+',x) and re.search(r'\d',x):
                        try: ev.append(eval(x))
                        except Exception: ok=False
                    else: ok=False
                if ok and len(set(ev))>1: bad+=1; print(os.path.basename(f),q,'|',seg)
print('chain errors',bad)
