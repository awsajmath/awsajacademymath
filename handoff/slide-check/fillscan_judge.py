# python3 handoff/slide-check/fillscan_judge.py OUT.json...   prints the filled drawings whose numbers, read by place, differ from the key: look at each on its slide
import json,re,sys
bad=[];n=0;L=0;multi=0
for f in sorted(sys.argv[1:]):
    for k,v in json.load(open(f)).items():
        L+=1
        if isinstance(v,dict): print('ERR',k,v);continue
        for r in v:
            red=[t for t in r['red'] if t[1]>0]
            if len(red)<2: continue
            multi+=1
            # reading order: lines, then columns inside a line (a fraction = one column, top number first)
            Y=sorted(red,key=lambda t:t[2]);lines=[]
            hs=[x['h'] for x in r['f'] if x['w']] or [30];h=max(hs)*2.3
            for t in Y:
                if lines and t[2]-lines[-1][0][2]<h: lines[-1].append(t)
                else: lines.append([t])
            seq=[]
            for l in lines:
                cols=[]
                for t in sorted(l,key=lambda t:t[1]):
                    if cols and abs(t[1]-cols[-1][0][1])<10: cols[-1].append(t)
                    else: cols.append([t])
                for c in cols: seq+=[x[0] for x in sorted(c,key=lambda t:t[2])]
            num=lambda s:re.findall(r'\d+|[<>=]',s.replace(',',''))
            a=''.join(num(' '.join(seq)));b=''.join(num(r['key']))
            if not b or re.search(r'fifths|eighths|sevenths|thirds|sixths|ninths|tenths',r['key']) or a in ''.join(num(r['q'])): continue
            if a and a not in b: bad.append((k,r['n'],r['i'],r['key'][:70],' '.join(seq),r['q'][:60]))
print(L,'lessons',multi,'multi','bad',len(bad))
for b in bad: print(b)
