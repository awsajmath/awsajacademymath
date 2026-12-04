import re, json, glob, html, sys
PAIRS=[('heavier','lighter'),('more','fewer'),('longer','shorter'),('taller','shorter'),('greater','less'),('bigger','smaller'),('most','fewest'),('heaviest','lightest'),('longest','shortest'),('tallest','shortest')]
def words(t): return set(re.findall(r"[a-z]+", t.lower()))
def intro_ican(si):
    t=re.sub('<[^>]+>','',si or '').strip()
    t=re.split(r'(?<=[.!?])\s',t)[0]
    m=re.match(r'^\W*in this lesson,? we (?:will|are going to) (.+?)[.!]?\W*$', t, re.I)
    return ('I can '+m.group(1)) if m else ''
stats=dict(lessons=0, withIntro=0, conflict_title=0, conflict_new=0, slides_title=0, slides_new=0)
ex=[]
for f in sorted(glob.glob('*/index.html')):
    s=open(f,encoding='utf-8',errors='ignore').read()
    i=s.find('window.LESSON =')
    if i<0: continue
    try: L,_=json.JSONDecoder().raw_decode(s[s.index('{',i):])
    except Exception: continue
    stats['lessons']+=1
    t=re.search(r'<div class="ican">(.*?)</div>', s, re.S); title=html.unescape(re.sub('<[^>]+>','',t.group(1))) if t else ''
    new=intro_ican(L.get('studentIntro') or L.get('student_intro') or '')
    if new: stats['withIntro']+=1
    secs=re.findall(r'<section data-sec="([^"]+)"[^>]*>(.*?)</section>', s, re.S)
    def conflicts(ic):
        n=0; w=words(ic)
        for sec,body in secs:
            if sec in ('Title',) : continue
            # the question text: the slide's text without the answer values
            body=re.sub(r'<(style|script|template)[^>]*>.*?</\1>','',body,flags=re.S)
            tx=words(html.unescape(re.sub('<[^>]+>',' ',body)))
            for a,b in PAIRS:
                if (a in w and b not in w and b in tx and a not in tx) or (b in w and a not in w and a in tx and b not in tx): n+=1; break
        return n
    ct=conflicts(title); cn=conflicts(new or title)
    stats['slides_title']+=ct; stats['slides_new']+=cn
    if ct: stats['conflict_title']+=1
    if cn: stats['conflict_new']+=1; ex.append((f.split('/')[0], new or title, cn))
print(json.dumps(stats))
for e in ex[:15]: print(e)
