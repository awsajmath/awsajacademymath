import json,re,html,collections,sys
rows=[json.loads(l) for l in open('/tmp/w/now2.jsonl')]
pages={}
def info(slug):
    if slug in pages: return pages[slug]
    t=open(f'lessons/{slug}/index.html',encoding='utf-8').read()
    secs=re.findall(r'<section data-sec="([^"]*)">(.*?)</section>', t, re.S); out=[]
    for sec,s in secs:
        title=html.unescape((re.findall(r'<div class="bar"[^>]*><span>([^<]*)</span>',s) or [''])[0])
        s2=re.sub(r'<style.*?</style>','',s,flags=re.S)
        ans=re.findall(r'data-an="([^"]*)"',s2)+re.findall(r'<div class="answer"[^>]*>(.*?)</div>',s2,re.S)
        vis=re.sub(r'<div class="answer"[^>]*>.*?</div>','',s2,flags=re.S); vis=re.sub(r'<span class="kd ans">[^<]*</span>','',vis)
        vis=html.unescape(re.sub(r'<[^>]+>',' ',vis))
        q=(('answer' not in title.lower()) and (sec in ('Check','You Do','Exit') or 'Extra Practice' in title))
        out.append(dict(sec=sec,title=title,q=q,ans=' '.join(html.unescape(re.sub('<[^>]+>',' ',a)) for a in ans),vis=vis))
    pages[slug]=out; return out
num=lambda s:set(re.findall(r'\d+(?:[.,/]\d+)?',s))
by=collections.defaultdict(list)
for r in rows: by[(r['slug'],json.dumps(r['concrete']),json.dumps(r['visual']),json.dumps(r['concrete_tool']),json.dumps(r['visual_tool']))].append(r)
flag=[]
for k,rs in by.items():
    slug=rs[0]['slug']; I=info(slug); slides=sorted(set(r['slide'] for r in rs))
    txt=' '.join(rs[0]['concrete']+rs[0]['visual'])+' '+json.dumps(rs[0]['concrete_tool'])+' '+json.dumps(rs[0]['visual_tool'])
    hits=[]
    for s in slides:
        if s>=len(I) or not I[s]['q']: continue
        leak=num(I[s]['ans'])-num(I[s]['vis'])
        found=sorted(n for n in leak if re.search(r'(?<![\d.,/])'+re.escape(n)+r'(?![\d.,/])',txt))
        if found: hits.append((s,I[s]['title'][:20],found))
    if hits: flag.append(dict(slug=slug,slides=slides,q=rs[0]['q'],hits=hits,concrete=rs[0]['concrete'],visual=rs[0]['visual'],concrete_tool=rs[0]['concrete_tool'],visual_tool=rs[0]['visual_tool']))
print(len(by),'unique cards;',len(flag),'flagged'); print(collections.Counter(f['slug'][:2] for f in flag))
json.dump(flag,open('/tmp/w/leak_flags.json','w'),ensure_ascii=False)
for f in flag[:3]: print(f['slug'],f['hits'],f['concrete'][:2])
