import json,os,re,glob
D='/mnt/project-files/large/L5/write-it/nb/'
bad=[];tot=0;allq={}
for f in sorted(glob.glob(D+'*.json')):
    s=os.path.basename(f)[:-5];d=json.load(open(f));allq[s]=d
    for q,e in d.items():
        tot+=1
        for k in ['goal','steps','why','say','answer']:
            if k not in e or not e[k]: bad.append((s,q,'missing '+k))
        st=e.get('steps',[])
        if not (2<=len(st)<=6): bad.append((s,q,'nsteps %d'%len(st)))
        if st and not st[-1].startswith('So'): bad.append((s,q,'no So'))
        if not re.match(r'We (find|decide):',e.get('goal','')): bad.append((s,q,'goal'))
        say=e.get('say',[])
        if isinstance(say,str): bad.append((s,q,'say str'))
        elif not (2<=len(say)<=4): bad.append((s,q,'nsay %d'%len(say)))
        txt=' '.join(st+[e.get('why',''),e.get('answer','')]+(say if isinstance(say,list) else [say]))
        for w in ['lots of','hop','sweets','treble','£','pence','maths']:
            if w in txt.lower(): bad.append((s,q,'word '+w))
        # arithmetic: a op b = c
        for m in re.finditer(r'(?<![\d/])(\d+)\s*([+−\-×])\s*(\d+)\s*=\s*(\d+)(?![\d/])',txt):
            a,o,b,c=int(m[1]),m[2],int(m[3]),int(m[4])
            v={'+':a+b,'−':a-b,'-':a-b,'×':a*b}[o]
            if v!=c: bad.append((s,q,'math '+m[0]))
        for m in re.finditer(r'(?<![\d/+−×-]\s)(?<![\d/])(\d+)\s*=\s*(\d+)\s*([+−-])\s*(\d+)(?![\d/])',txt):
            c,a,o,b=int(m[1]),int(m[2]),m[3],int(m[4])
            v=a+b if o=='+' else a-b
            if v!=c: bad.append((s,q,'math '+m[0]))
print(tot,'entries');[print(*x) for x in bad]
json.dump(allq,open('/tmp/l5work/nb-merged.json','w'),ensure_ascii=False)
