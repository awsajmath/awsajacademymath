import re,json,os,sys,html
R=sys.argv[1]; out=[]
def txt(h): return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',h or ''))).strip()
def sec(h,name):
    m=re.search(r'<h4>'+re.escape(name)+r'</h4>(.*?)(?=<h4>|<details|$)',h or '',re.S)
    return m.group(1) if m else ''
for slug in sorted(os.listdir(R+'/lessons')):
    if not re.match(r'(pk|k|g[1-5])-',slug): continue
    p=f'{R}/lessons/{slug}/index.html'
    if not os.path.exists(p): continue
    s=open(p,encoding='utf-8').read()
    i=s.find('window.LESSON = ')
    if i<0: continue
    d,_=json.JSONDecoder().raw_decode(s[i+16:])
    g=d.get('guide',{}); T=g.get('Title','')
    dnm=re.search(r'class="dnm">(.*?)</div>',T,re.S)
    rec=dict(slug=slug,grade=d.get('grade'),title=d.get('title'),ccss=d.get('ccss'),
      one=txt(sec(T,'Lesson in one sentence')),key_model=txt(sec(T,'Key model')),avoid=txt(sec(T,'Avoid')),
      dnm=txt(dnm.group(1)) if dnm else '',
      phases={k:txt(v)[:600] for k,v in g.items() if k!='Title'},
      keywords=[k.get('w') for k in d.get('keyWords',[])],slides=[])
    for gs in d.get('guideSlides',[]):
        if not gs: continue
        lab=re.search(r'class="gqh">(.*?)</div>',gs); 
        how=re.findall(r'<li>(.*?)</li>',sec(gs,'How to do it'),re.S)
        rec['slides'].append(dict(label=txt(lab.group(1)) if lab else '',tp=txt(sec(gs,'Teaching point')),
            how=[txt(x) for x in how],ell=txt(sec(gs,'ELL access')),tier=txt(sec(gs,'Tier 2-3 access')),
            watch=txt(sec(gs,'Watch for')),intro=txt(sec(gs,'Introduce')),
            concrete=txt((re.search(r'<h5>Concrete \(hands-on\)</h5>(.*?)<h5',gs,re.S) or [None,''])[1] if re.search(r'<h5>Concrete \(hands-on\)</h5>(.*?)<h5',gs,re.S) else ''),
            visual=bool(re.search(r'data-tools="\[\{',gs)), teacher=txt((re.search(r'<h5>Teacher words</h5>(.*?)(<h5|</details)',gs,re.S) or [None,''])[1]) if re.search(r'<h5>Teacher words</h5>(.*?)(<h5|</details)',gs,re.S) else ''))
    # papers steps
    pd=f'{R}/lessons/papers/{slug}'; ps=[]
    if os.path.isdir(pd):
        for fn in sorted(os.listdir(pd)):
            if not fn.endswith('.json'): continue
            try: pj=json.load(open(pd+'/'+fn))
            except: continue
            def walk(o):
                if isinstance(o,dict):
                    st=o.get('steps_detail') or o.get('steps')
                    if isinstance(st,list) and st:
                        ps.append(dict(file=fn,q=str(o.get('q') or o.get('prompt') or o.get('text') or '')[:200],
                          steps=[(x.get('text') or x.get('do') or '') if isinstance(x,dict) else str(x) for x in st]))
                    for v in o.values(): walk(v)
                elif isinstance(o,list):
                    for v in o: walk(v)
            walk(pj)
    rec['paper_steps']=ps
    out.append(rec)
json.dump(out,open(sys.argv[2],'w'))
print(len(out))
