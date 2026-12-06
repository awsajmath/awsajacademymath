import json,re,collections,sys
d=json.load(open('all.json')); e=json.load(open('engine.json'))
IDI=re.compile(r"\b(piece of cake|carry|borrow|flip it|easy peasy|knock|chop|bump|by heart|in a row|on the dot|give it a go|have a go|ballpark|chunk|bridge|jump the hump|friendly number|nice number|magic|trick|bump|flip|borrow|carry)\b",re.I)
def wc(s): return len(re.findall(r"[A-Za-z0-9][\w'’.,/×÷+−=-]*",s))
def sentences(s): return [x for x in re.split(r'(?<=[.?!])\s+',s.strip()) if x]
def eq_only(s): return not re.search(r'[A-Za-z]{3,}',re.sub(r'(?i)\b(is|the|so|and)\b','',s))
def acts(s):
    n=len(sentences(s))
    n+=len(re.findall(r',\s*then\b|\bthen\b|\band (write|count|add|take|move|circle|draw|put|find|say|read|check|cross|ring|colour|color|subtract|multiply|divide|make|share|start)\b',s,re.I))
    return n
rows=[]
for r in d:
    for sl in r['slides']:
        for i,h in enumerate(sl['how']): rows.append(('guide',r['slug'],r['grade'],sl['label'],h))
    for p in r['paper_steps']:
        for h in p['steps']: rows.append(('paper',r['slug'],r['grade'],p['file'],h))
for o in e:
    for s in o.get('steps',[]): rows.append(('engine',o['type'],'',str(o['params'].get('grade','')),s['text']))
stat=collections.defaultdict(collections.Counter); ex=collections.defaultdict(list)
for src,slug,g,lab,h in rows:
    h=re.sub(r'^\s*(\d+[.)]|[A-Z]:)\s*','',h)
    S=stat[src]; S['n']+=1
    w=wc(h)
    if w>8: S['over8']+=1; ex[(src,'over8')].append((slug,h))
    if acts(h)>1: S['multi']+=1; ex[(src,'multi')].append((slug,h))
    if eq_only(h): S['eqonly']+=1; ex[(src,'eqonly')].append((slug,h))
    if IDI.search(h): S['idiom']+=1; ex[(src,'idiom:'+IDI.search(h).group(0).lower())].append((slug,h))
    if re.search(r'\b(why|because|how do you know|explain)\b',h,re.I): S['why']+=1
for src,S in stat.items(): print(src,dict(S), {k:round(100*v/S['n']) for k,v in S.items() if k!='n'})
import random; random.seed(1)
for k,v in sorted(ex.items()):
    print('##',k,len(v)); 
    for x in random.sample(v,min(4,len(v))): print('   ',x[0],'|',x[1][:140])
json.dump(rows,open('steprows.json','w'))
