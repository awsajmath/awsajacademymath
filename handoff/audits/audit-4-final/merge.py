import csv,glob,os,collections
R='/mnt/project-files/audit-4-final';D=[d for d in sorted(os.listdir(R)) if os.path.exists(f'{R}/{d}/scores.csv')]
S=collections.defaultdict(lambda:collections.defaultdict(list));F=[]
for d in D:
    for r in csv.DictReader(open(f'{R}/{d}/scores.csv')):
        v=r['score'].strip()
        if v.replace('.','').isdigit(): S[r['part'].split(' (Help')[0].split(' (Feedback')[0].strip()][r['area'].strip()].append(float(v))
    for r in csv.DictReader(open(f'{R}/{d}/findings.csv')): r['folder']=d;F.append(r)
P={}
for p in sorted(S,key=lambda x:(not x[0].isdigit(),int(x.split()[0]) if x[0].isdigit() else 0,x)):
    a={k:sum(v)/len(v) for k,v in S[p].items()};P[p]=sum(a.values())/len(a);print(f'{P[p]:.2f} {p}',{k:round(x,2) for k,x in a.items()})
n=[v for p,v in P.items() if p[0].isdigit()];print('site',len(n),sum(n)/len(n))
c=collections.Counter((r['folder'],r['severity'].strip()) for r in F)
for d in D: print(d,{s:c[d,s] for s in('serious','medium','small')})
print({s:sum(c[d,s] for d in D) for s in('serious','medium','small')},len(F))
k=['id','folder','place','fault','should_be','severity','count','how_counted','how_seen','evidence','suggested_fix','sunday_or_monday']
F.sort(key=lambda r:['serious','medium','small'].index(r['severity'].strip()))
w=csv.DictWriter(open(f'{R}/all-faults.csv','w',newline=''),k,extrasaction='ignore');w.writeheader();w.writerows(F)
