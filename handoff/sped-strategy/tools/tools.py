import re,json,os,html,collections
R='../spa'; out={}
for slug in sorted(os.listdir(R+'/lessons')):
    p=f'{R}/lessons/{slug}/index.html'
    if not re.match(r'(pk|k|g[1-5])-',slug) or not os.path.exists(p): continue
    s=open(p,encoding='utf-8').read(); i=s.find('window.LESSON = ')
    d,_=json.JSONDecoder().raw_decode(s[i+16:])
    per=[]
    for gs in d.get('guideSlides',[]):
        lab=re.search(r'class="gqh">(.*?)</div>',gs or '')
        lab=lab.group(1) if lab else ''
        m=re.search(r'class="gtools" data-tools="([^"]*)"',gs or '')
        ks=[]
        if m:
            try: ks=[t.get('k') for t in json.loads(html.unescape(m.group(1)))]
            except: pass
        per.append((lab,ks))
    out[slug]=per
json.dump(out,open('tools.json','w'))
