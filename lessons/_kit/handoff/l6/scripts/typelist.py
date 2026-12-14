import re,json,glob,html,os,sys
R=sys.argv[1]
LP=sys.argv[2] if len(sys.argv)>2 else None
XP=re.compile(sys.argv[3],re.I) if len(sys.argv)>3 else None
pat=re.compile(r'\b(make|making|makes|to) 10\b.{0,60}(\+|−|-|add|subtract|left|more|rest)|back to 10|bridg|fill the ten frame first|across (a |the )?10\b',re.I)
lpat0=re.compile(r'(add|subtract)\w* (by making|across) (a )?10\b(?! ?0)|making 10 to|bridg|back to 10',re.I)
out=[]
lpat=re.compile(LP,re.I) if LP else lpat0
for f in sorted(glob.glob(R+'/lessons/*/index.html')):
    slug=f.split('/')[-2]
    if not re.match(r'(k|g[1-5])-',slug): continue
    s=open(f).read()
    m=re.search(r'window\.LESSON = (\{.*?\});\s*</script>',s,re.S)
    if not m: continue
    try: L=json.loads(m.group(1))
    except Exception: continue
    secs=re.findall(r'<section data-sec="([^"]+)">(.*?)</section>',s,re.S)
    gs=L.get('guideSlides',[])
    lesson_hit=bool(lpat.search(L.get('title',''))) and not (XP and XP.search(L.get('title','')))
    for i,(sec,body) in enumerate(secs):
        if sec in('Title','Where we are'): continue
        g=gs[i] if i<len(gs) else ''
        gqs=re.findall(r'<div class="gq">(.*?)(?=<div class="gq">|$)',g,re.S) or ([g] if '<h4>' in g else [])
        for gq in gqs:
            h=re.search(r'<div class="gqh">(.*?)</div>',gq); h=html.unescape(re.sub('<[^>]+>','',h.group(1))) if h else ''
            how=re.search(r'<h4>How to do it</h4><ol>(.*?)</ol>',gq,re.S); how=html.unescape(re.sub('<[^>]+>',' ',how.group(1))) if how else ''
            intro=re.search(r'<h4>Introduce</h4><p>(.*?)</p>',gq,re.S); intro=html.unescape(re.sub('<[^>]+>','',intro.group(1))) if intro else ''
            tp=re.search(r'<h4>Teaching point</h4><p>(.*?)</p>',gq,re.S); tp=html.unescape(re.sub('<[^>]+>','',tp.group(1))) if tp else ''
            txt=intro+' '+tp+' '+how
            if lesson_hit and sec not in('Warm-up','Check'):
                out.append((slug,i+1,sec,h,' '.join(intro.split())[:110]))
print('| lesson | slide | part | problem (guide Introduce line) |\n|---|---|---|---|')
for o in out: print('| %s | %d | %s | %s |'%(o[0],o[1],o[3] or o[2],o[4].replace('|','/')))
print('\n%d problems in %d lessons'%(len(out),len({o[0] for o in out})),file=sys.stderr)
