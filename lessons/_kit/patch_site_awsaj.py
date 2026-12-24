"""Add the AWSAJ pill to the paperclip popup. Safe to run again after editing the list.

    python3 patch_site_awsaj.py ../../index.html ../../awsaj/index.json

Every lesson in awsaj/index.json (matched by grade + title, the same loose matching as the
customized lessons: case, punctuation, "#27 " in front and so on are ignored) gets an AWSAJ box in
its paperclip popup, right under the ▶ READY box: a maroon AWSAJ pill, who sent the resources
(Grade 1 team, KG team) and one big button per resource. Resources are links: Google Drive files
(teachers open them with their school Google account) or pages in this repository (awsaj/...).
Run it after patch_site_lessons.py and after any rebuild of index.html.
"""
import json, re, sys
site, idx = sys.argv[1], sys.argv[2]
L = json.load(open(idx, encoding='utf-8'))['lessons']
# must match clNorm in the site (patch_site_lessons.py)
norm = lambda t: re.sub(r'([a-z])iz(e|es|ed|ing)\b', r'\1is\2', re.sub(r'[^a-z0-9]+', ' ', re.sub(r'(\d)\s*-\s*d\b', r'\1d', t.lower()).replace('&', ' and ')).strip())
reg = {}
for x in L:
    reg.setdefault(f"{x['grade']}|{norm(x['title'])}", []).append({'from': x.get('from', ''), 'items': x['items']})

s = open(site, encoding='utf-8').read()
TAG = '<script id="__app" type="text/plain">'
a0 = s.index(TAG) + len(TAG); a1 = s.index('</script>', a0); app = s[a0:a1]
assert '/*CL_LOOKUP*/' in app, 'run patch_site_lessons.py first (needs clNorm, clTail, clHead)'

CODE = ('/*AWSAJ_RES*/const AWSAJ_RES=' + json.dumps(reg, ensure_ascii=False) + ';'
        'function awsajFor(gid,title){if(!gid||!title)return null;let t=String(title);const i=t.indexOf(" · ");'
        'if(i>0&&RES_TAG_GRADE[t.slice(0,i)]){gid=RES_TAG_GRADE[t.slice(0,i)];t=t.slice(i+3);}if(RES_TAG_GRADE[gid])gid=RES_TAG_GRADE[gid];'
        'const k=clNorm(t);for(const x of[k,clTail(k),clHead(k),clTail(clHead(k))]){const r=AWSAJ_RES[gid+"|"+x];if(r)return r;}return null;}'
        'function AwsajBox({list}){const ext=u=>/^https?:/.test(u);'
        'return React.createElement("div",{"data-awsaj":"1",style:{margin:"8px 0 4px",padding:"9px 10px",borderRadius:8,background:"#FBF1F4",border:"1px solid #D9A3B3"}},'
        'React.createElement("div",{style:{display:"flex",alignItems:"center",gap:7,flexWrap:"wrap",marginBottom:7}},'
        'React.createElement("span",{className:"mono",style:{display:"inline-block",fontSize:9.5,fontWeight:700,letterSpacing:"0.14em",lineHeight:1,padding:"5px 10px",borderRadius:999,background:"#8A1538",color:"#fff"}},"AWSAJ"),'
        'React.createElement("span",{style:{fontSize:11,color:"#6B1F35"}},"From the "+list.map(g=>g.from).filter(Boolean).join(" and "))),'
        'React.createElement("div",{style:{display:"flex",flexDirection:"column",gap:5}},list.flatMap(g=>g.items).map((it,i)=>React.createElement("a",{key:i,href:it.u,target:"_blank",rel:"noopener noreferrer",title:it.s||it.l,'
        'onClick:e=>e.stopPropagation(),style:{display:"flex",alignItems:"center",gap:9,padding:"7px 10px",borderRadius:7,textDecoration:"none",background:"#fff",color:"#6B1F35",border:"1px solid #8A1538"}},'
        'React.createElement("span",{style:{fontSize:18,lineHeight:1,flex:"none",width:22,textAlign:"center"}},it.i||"📎"),'
        'React.createElement("span",{style:{display:"flex",flexDirection:"column",minWidth:0}},React.createElement("span",{style:{fontSize:12.5,fontWeight:700,lineHeight:1.25}},it.l),'
        'it.s&&React.createElement("span",{style:{fontSize:10.5,color:"#7A5A63",lineHeight:1.3,marginTop:1}},it.s))))),'
        'list.some(g=>g.items.some(it=>/drive\\.google\\.com/.test(it.u)))&&React.createElement("div",{style:{fontSize:10.5,color:"#7A5A63",marginTop:6,lineHeight:1.35}},"Drive files open with your school Google account."));}'
        '/*END_AWSAJ_RES*/')
if '/*AWSAJ_RES*/' in app:
    app = re.sub(r'/\*AWSAJ_RES\*/.*?/\*END_AWSAJ_RES\*/', lambda m: CODE, app, flags=re.S)
else:
    k = app.index('function ResBadge(')
    app = app[:k] + CODE + app[k:]

# ResBadge passes the lesson's School resources to its popup
P = 'React.createElement(ResPanel,{anchor:pop.ref.current,items:items,title:title,'
ADD = 'awsaj:awsajFor(pillTag?RES_TAG_GRADE[pillTag]:gradeId,title),'
if P + ADD not in app:
    assert app.count(P) == 1, 'ResPanel call in ResBadge not found once'
    app = app.replace(P, P + ADD)
# ResPanel shows the box right under the READY box
if 'function ResPanel({awsaj,' not in app:
    assert 'function ResPanel({custom,' in app
    app = app.replace('function ResPanel({custom,', 'function ResPanel({awsaj,custom,', 1)
B = 'custom&&React.createElement(CustomLessonBox,{cl:custom}),'
if B + 'awsaj&&React.createElement(AwsajBox,{list:awsaj}),' not in app:
    assert app.count(B) == 1, 'READY box in ResPanel not found once'
    app = app.replace(B, B + 'awsaj&&React.createElement(AwsajBox,{list:awsaj}),')

open(site, 'w', encoding='utf-8').write(s[:a0] + app + s[a1:])
print(f'AWSAJ resources: {len(reg)} lessons')
