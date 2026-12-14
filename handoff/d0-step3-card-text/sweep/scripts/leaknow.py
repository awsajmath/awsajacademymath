import sys,json,re,html,collections
sys.path.insert(0,'/tmp/w'); sys.path.insert(0,'lessons/_kit'); import card_text_k3 as C
src=open('/tmp/w/verify2.py').read(); exec(src.split('# full scan with tools')[1].split('cache={}')[0])
lsrc=open('/tmp/w/leak.py').read(); exec('pages={}\n'+'def info'+lsrc.split('def info')[1].split('num=')[0])
num=lambda s:set(re.findall(r'\d+(?:[.,/]\d+)?',s))
d=json.load(open('lessons/_kit/card_text_k3.json'))
tot=0; hits=[]
for slug in sorted(d):
    S=scan(slug); I=info(slug)
    for p,r in S.items():
        if p[0]>=len(I) or not I[p[0]]['q']: continue
        tot+=1
        txt=' '.join(r['concrete']+r['visual'])+' '+json.dumps(r['concrete_tool'])+' '+json.dumps(r['visual_tool'])
        leak=num(I[p[0]]['ans'])-num(I[p[0]]['vis'])
        f=sorted(n for n in leak if re.search(r'(?<![\d.,/])'+re.escape(n)+r'(?![\d.,/])',txt))
        if f: hits.append((slug,p,f))
print('question-slide cards',tot,'number hits',len(hits)); print(hits[:15])
json.dump(hits,open('/tmp/w/leaknow.json','w'))
