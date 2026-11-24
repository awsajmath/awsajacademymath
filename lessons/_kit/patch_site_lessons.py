"""Link the customized lessons into the site (index.html). Safe to run again after adding lessons.

    python3 patch_site_lessons.py ../../index.html ../index.json

Adds, for every lesson listed in lessons/index.json (matched by grade + lesson title):
  - a green "▶ READY" badge next to the lesson's paperclip (Units, Weekly Pacing, My Teaching, support pills);
    a click opens a menu: Presentation view (slides) or Student page view (sheet)
  - a "Customized lesson" box at the top of the paperclip popup: ▶ Play slides, 📄 Student sheet, ↓ PDF
  - a small green "▶" chip (a link to the lesson's slides) next to the lesson name everywhere else the
    site names a lesson without a paperclip: the support-block chips (Weekly Pacing, Units), the CCSS build
    list (Standards tab, Overview, Common Core page) and the Overview's CCSS summary
  - same title, 2+ lessons in a grade (autumn vs spring "Compare mass"): each pacing row links the lesson whose
    White Rose block/step (from its "wrm") is that row's; a support chip links the one taught last by its week

Matching: grade + title, ignoring case and punctuation ("2-D" = "2D", "&" = "and"); a "#27 " or "S3 " in
front, a trailing step number and "(review)" / "(pre-teach)" are dropped when the exact title has no lesson.
A support chip's tag gives the grade ("Y3/Gr.2" = G2, "Y1/KG" = K, "Rec/PK4" = PK). A lesson built from
another grade's White Rose year (e.g. a G3 lesson from WRM Year 3) is also found under that grade (G2).
"""
import json, re, sys
site, idx = sys.argv[1], sys.argv[2]
L = json.load(open(idx, encoding='utf-8'))['lessons']
# must match clNorm in LOOKUP below
norm = lambda t: re.sub(r'([a-z])iz(e|es|ed|ing)\b', r'\1is\2', re.sub(r'[^a-z0-9]+', ' ', re.sub(r'(\d)\s*-\s*d\b', r'\1d', t.lower()).replace('&', ' and ')).strip())  # US/UK: recognize = recognise
WR_GRADE = {'Reception': 'PK', 'Year 1': 'K', 'Year 2': 'G1', 'Year 3': 'G2', 'Year 4': 'G3', 'Year 5': 'G4', 'Year 6': 'G5'}
TERMS = ['Autumn', 'Spring', 'Summer']
def entry(x):
    e = {'path': x['path'], 'sheet': x['sheet'], 'title': x['title'], 'grade': x['grade']}
    m = re.search(r'WRM (Reception|Year \d) · (Autumn|Spring|Summer) Block (\d+) · Step (\d+)', x.get('wrm') or '')
    if m:  # White Rose position: lets the site tell apart same-title lessons (autumn vs spring "Compare mass")
        e['wg'] = WR_GRADE[m.group(1)]
        e['wb'] = [m.group(2), int(m.group(3)), int(m.group(4))]
    return e
order = lambda e: (TERMS.index(e['wb'][0]), e['wb'][1], e['wb'][2]) if 'wb' in e else (9, 0, 0)
groups = {}
for x in L:
    groups.setdefault(f"{x['grade']}|{norm(x['title'])}", []).append(entry(x))
reg = {}
for k, es in groups.items():
    es = sorted(es, key=lambda e: (order(e), e['path']))
    reg[k] = dict(es[0], alts=es) if len(es) > 1 else es[0]   # 2+ lessons, same title: the site picks by block/step or week
for x in L:  # second key: the grade whose White Rose year the lesson was built from (own-grade keys win)
    m = re.search(r'WRM (Reception|Year \d)', x.get('wrm') or '')
    g = m and WR_GRADE.get(m.group(1))
    if g and g != x['grade']:
        reg.setdefault(f"{g}|{norm(x['title'])}", entry(x))

s = open(site, encoding='utf-8').read()
TAG = '<script id="__app" type="text/plain">'
a0 = s.index(TAG) + len(TAG); a1 = s.index('</script>', a0); app = s[a0:a1]

# READY badge: a click opens a small menu: presentation (slides) or student page (sheet)
READY_FN = ('function ReadyBadge({cl}){const [o,setO]=React.useState(false);const r=React.useRef(null);'
            'React.useEffect(()=>{if(!o)return;const f=e=>{if(r.current&&!r.current.contains(e.target))setO(false);};document.addEventListener("mousedown",f);return()=>document.removeEventListener("mousedown",f);},[o]);'
            'const it={display:"flex",alignItems:"center",gap:7,padding:"8px 11px",fontSize:12.5,fontWeight:700,color:"#1B5E20",textDecoration:"none",whiteSpace:"nowrap",borderRadius:6};'
            'return React.createElement("span",{ref:r,style:{position:"relative",display:"inline-flex"},onClick:e=>e.stopPropagation()},'
            'React.createElement("button",{type:"button",className:"mono",title:"Customized lesson ready: open the slides or the student page",onClick:e=>{e.preventDefault();e.stopPropagation();setO(!o);},'
            'style:{display:"inline-flex",alignItems:"center",fontSize:8.5,fontWeight:700,letterSpacing:"0.06em",lineHeight:1,padding:"3px 6px",borderRadius:4,'
            'color:"#fff",background:"#2E7D32",border:"1px solid #1B5E20",cursor:"pointer",whiteSpace:"nowrap",fontFamily:"inherit"}},"▶ READY ▾"),'
            'o&&React.createElement("span",{role:"menu",style:{position:"absolute",top:"calc(100% + 4px)",left:0,zIndex:9999,background:"#fff",border:"1px solid #81C784",borderRadius:8,'
            'boxShadow:"0 6px 20px rgba(0,0,0,.18)",padding:4,display:"flex",flexDirection:"column",minWidth:190}},'
            'React.createElement("a",{role:"menuitem",href:cl.path+"#slides",target:"_blank",rel:"noreferrer",style:it,onClick:()=>setO(false)},"🖥 Presentation view (slides)"),'
            'React.createElement("a",{role:"menuitem",href:cl.path+"#sheet",target:"_blank",rel:"noreferrer",style:it,onClick:()=>setO(false)},"📄 Student page view (sheet)")));}')
NEW_BADGE = '(()=>{const cl=customLesson(pillTag?RES_TAG_GRADE[pillTag]:gradeId,title);return cl&&React.createElement(ReadyBadge,{cl:cl});})(),'
OLD_BADGE = ('(()=>{const cl=customLesson(pillTag?RES_TAG_GRADE[pillTag]:gradeId,title);return cl&&React.createElement("a",{href:cl.path,target:"_blank",rel:"noreferrer",'
             'onClick:e=>e.stopPropagation(),className:"mono",title:"Customized lesson ready: play the slides and student sheet",'
             'style:{display:"inline-flex",alignItems:"center",fontSize:8.5,fontWeight:700,letterSpacing:"0.06em",lineHeight:1,padding:"3px 6px",borderRadius:4,'
             'color:"#fff",background:"#2E7D32",border:"1px solid #1B5E20",textDecoration:"none",whiteSpace:"nowrap"}},"▶ READY");})(),')

DATA = '/*CUSTOM_LESSONS*/' + json.dumps(reg, ensure_ascii=False) + '/*END_CUSTOM_LESSONS*/'
if '/*CUSTOM_LESSONS*/' in app:
    app = re.sub(r'/\*CUSTOM_LESSONS\*/.*?/\*END_CUSTOM_LESSONS\*/', lambda m: DATA, app, flags=re.S)
    # upgrade an older site: READY opens a menu (slides or student page); Play slides opens the slides
    if 'function ReadyBadge(' not in app:
        k = app.index('function ResBadge(')
        app = app[:k] + READY_FN + app[k:]
    app = app.replace(OLD_BADGE, NEW_BADGE)
    app = app.replace('React.createElement("a",{href:cl.path,target:"_blank",rel:"noreferrer",style:{...b,background:"#2E7D32",color:"#fff"}},"▶ Play slides")',
                      'React.createElement("a",{href:cl.path+"#slides",target:"_blank",rel:"noreferrer",style:{...b,background:"#2E7D32",color:"#fff"}},"▶ Play slides")')
else:
    HELPERS = ('const CUSTOM_LESSONS=' + DATA + ';'
               'const clNorm=t=>(t||"").toLowerCase().replace(/[^a-z0-9]+/g," ").trim();'
               'function customLesson(gid,title){return CUSTOM_LESSONS[gid+"|"+clNorm(title)]||null;}'
               'function CustomLessonBox({cl}){const b={display:"inline-flex",alignItems:"center",gap:5,fontSize:11.5,fontWeight:700,'
               'padding:"6px 10px",borderRadius:6,textDecoration:"none",border:"1px solid #1B5E20"};'
               'return React.createElement("div",{style:{margin:"8px 0 4px",padding:"9px 10px",borderRadius:8,background:"#E8F5E9",border:"1px solid #81C784"}},'
               'React.createElement("div",{className:"mono",style:{fontSize:9,letterSpacing:"0.12em",color:"#1B5E20",fontWeight:700,marginBottom:6}},"CUSTOMIZED LESSON · SPED / ELL"),'
               'React.createElement("div",{style:{display:"flex",gap:6,flexWrap:"wrap"}},'
               'React.createElement("a",{href:cl.path+"#slides",target:"_blank",rel:"noreferrer",style:{...b,background:"#2E7D32",color:"#fff"}},"▶ Play slides"),'
               'React.createElement("a",{href:cl.path+"#sheet",target:"_blank",rel:"noreferrer",style:{...b,background:"#fff",color:"#1B5E20"}},"📄 Student sheet"),'
               'React.createElement("a",{href:cl.sheet,target:"_blank",rel:"noreferrer",style:{...b,background:"#fff",color:"#1B5E20"}},"↓ PDF")),'
               'React.createElement("div",{style:{fontSize:11,color:"#2E5E30",marginTop:6,lineHeight:1.35}},"Slides with pens and maths tools, the student sheet to mark up, Guide D notes on every problem, and a 💬 button to send feedback on any slide or page."));}')
    k = app.index('function ResBadge(')
    app = app[:k] + HELPERS + READY_FN + app[k:]
    # READY badge inside the paperclip wrapper
    W = 'React.createElement("span",{style:{display:"inline-flex",alignItems:"center",gap:4,verticalAlign:"middle"},onMouseEnter:pop.enter,onMouseLeave:pop.leave},'
    k = app.index(W, app.index('function ResBadge(')) + len(W)
    BADGE = NEW_BADGE
    app = app[:k] + BADGE + app[k:]
    # pass the lesson to the popup, and show the box at its top
    P = 'React.createElement(ResPanel,{anchor:pop.ref.current,items:items,title:title,'
    k = app.index(P, app.index('function ResBadge(')) + len(P)
    app = app[:k] + 'custom:customLesson(pillTag?RES_TAG_GRADE[pillTag]:gradeId,title),' + app[k:]
    app = app.replace('function ResPanel({anchor,items,title,subtitle,', 'function ResPanel({custom,anchor,items,title,subtitle,', 1)
    B = 'React.createElement("div",{style:{padding:"4px 13px 12px"}},items.map('
    k = app.index(B, app.index('function ResPanel(')) + len(B) - len('items.map(')
    app = app[:k] + 'custom&&React.createElement(CustomLessonBox,{cl:custom}),' + app[k:]

# ---- lookup with looser matching + the small "▶" chip in every other place that names a lesson ----
LOOKUP = ('/*CL_LOOKUP*/const clNorm=t=>(t||"").toLowerCase().replace(/(\\d)\\s*-\\s*d\\b/g,"$1d").replace(/&/g," and ").replace(/[^a-z0-9]+/g," ").trim().replace(/([a-z])iz(e|es|ed|ing)\\b/g,"$1is$2");'
          'const clTail=x=>x.replace(/ (?:review|pre teach|preteach)$/,"").replace(/ (?:step|part|day|lesson|s) ?\\d+$/,"").replace(/ \\d$/,"");'
          'const clHead=x=>x.replace(/^(?:(?:no|step|lesson|s|b|w|wk) ?)?\\d+ (?:s ?\\d+ )?/,"");'
          'const clCache={};'
          # global block number of each "Term Block n" in a grade, from the White Rose folder names in RES
          'function clBlocks(gid){const c="b|"+gid;if(clCache[c])return clCache[c];const o={};const B=(RES[gid]||{}).b||{};'
          'for(const[n,v]of Object.entries(B)){const m=/(Autumn|Spring|Summer)\\s*-?\\s*Block\\s*(\\d+)/i.exec((v&&v.n)||"");if(m)o[m[1][0].toUpperCase()+m[1].slice(1).toLowerCase()+"|"+parseInt(m[2],10)]=String(n);}return clCache[c]=o;}'
          'function clPos(gid,e){if(!e||!e.wb||e.wg!==gid)return null;const b=clBlocks(gid)[e.wb[0]+"|"+e.wb[1]];return b==null?null:b+"|"+e.wb[2];}'
          # every place a title is taught in a grade's pacing: block|step -> first week
          'function clOcc(gid,k){const c="o|"+gid+"|"+k;if(clCache[c])return clCache[c];const o={};const P=((window.PACING||{}).grades||{})[gid];'
          'for(const w of(P&&P.weeks)||[]){const W=parseInt(String(w.wk).replace(/\\D/g,""),10);for(const tr of["standard","priority","intervention"])for(const st of((w.t||{})[tr]||{}).st||[]){'
          'if(st.b==null||st.s==null||st.s==="SUP"||clNorm(st.n)!==k)continue;const p=st.b+"|"+st.s;if(!(p in o)||W<o[p])o[p]=W;}}return clCache[c]=o;}'
          # 2+ places teach this title: link the lesson for this row (block/step), or for this week (support chips)
          'function clPick(gid,k,r,b,s,wk){const occ=clOcc(gid,k),ps=Object.keys(occ);if(ps.length<2)return r;const C=r.alts||[r];'
          'if(!C.some(e=>clPos(gid,e)))return r;let want=null;if(b!=null&&s!=null)want=b+"|"+s;'
          'else if(wk!=null){const W=parseInt(String(wk).replace(/\\D/g,""),10);let bw=-1,lo=1e9,first=null;'
          'for(const p of ps){if(occ[p]<=W&&occ[p]>bw){bw=occ[p];want=p;}if(occ[p]<lo){lo=occ[p];first=p;}}if(!want)want=first;}'
          'if(!want||!(want in occ))return r;return C.find(e=>clPos(gid,e)===want)||null;}'
          'function customLesson(gid,title,b,s,wk){if(!title)return null;let t=String(title);const i=t.indexOf(" · ");'
          'if(i>0&&RES_TAG_GRADE[t.slice(0,i)]){gid=RES_TAG_GRADE[t.slice(0,i)];t=t.slice(i+3);}'
          'if(gid&&RES_TAG_GRADE[gid])gid=RES_TAG_GRADE[gid];if(!gid)return null;'
          'const k=clNorm(t),hit=x=>(x&&CUSTOM_LESSONS[gid+"|"+x])||null;'
          'for(const x of[k,clTail(k),clHead(k),clTail(clHead(k))]){const r=hit(x);if(r)return clPick(gid,x,r,b,s,wk);}return null;}/*END_CL_LOOKUP*/')
OLD_LOOKUP = ('const clNorm=t=>(t||"").toLowerCase().replace(/[^a-z0-9]+/g," ").trim();'
              'function customLesson(gid,title){return CUSTOM_LESSONS[gid+"|"+clNorm(title)]||null;}')
CHIP = ('/*READY_CHIP*/function ReadyChip({cl,g,t,style}){cl=cl||customLesson(g,t);if(!cl)return null;'
        'return React.createElement("a",{href:cl.path+"#slides",target:"_blank",rel:"noreferrer","data-ready":"1",className:"mono",'
        '"aria-label":"Open the customized lesson: "+cl.title,'
        'title:"Customized lesson ready: "+cl.title+(cl.grade?" ("+cl.grade+")":"")+" · opens the slides (the student sheet is in the same page)",'
        'onClick:e=>e.stopPropagation(),onMouseDown:e=>e.stopPropagation(),'
        'style:{display:"inline-flex",alignItems:"center",justifyContent:"center",flex:"none",fontSize:8.5,fontWeight:700,lineHeight:1,'
        'padding:"3px 5px",borderRadius:4,color:"#fff",background:"#2E7D32",border:"1px solid #1B5E20",textDecoration:"none",'
        'whiteSpace:"nowrap",verticalAlign:"middle",marginLeft:4,cursor:"pointer",...(style||{})}},"▶");}/*END_READY_CHIP*/')
if '/*CL_LOOKUP*/' in app:
    app = re.sub(r'/\*CL_LOOKUP\*/.*?/\*END_CL_LOOKUP\*/', lambda m: LOOKUP, app, flags=re.S)
else:
    assert OLD_LOOKUP in app, 'customLesson lookup not found'
    app = app.replace(OLD_LOOKUP, LOOKUP, 1)
if '/*READY_CHIP*/' in app:
    app = re.sub(r'/\*READY_CHIP\*/.*?/\*END_READY_CHIP\*/', lambda m: CHIP, app, flags=re.S)
else:
    k = app.index('function ResBadge(')
    app = app[:k] + CHIP + app[k:]

def insert(anchor, add, where='after', count=1):
    """put `add` right after (or before) `anchor`; skipped when already there"""
    global app
    new = anchor + add if where == 'after' else add + anchor
    if new in app:
        return
    n = app.count(anchor)
    if n != count:
        print(f'  ! skipped (anchor found {n}x, expected {count}): {anchor[:70]}')
        return
    app = app.replace(anchor, new)

# 0. same-title lessons: ResBadge passes its block/step (and week, for support rows) to the lookup
app = app.replace('customLesson(pillTag?RES_TAG_GRADE[pillTag]:gradeId,title)', 'customLesson(pillTag?RES_TAG_GRADE[pillTag]:gradeId,title,pillTag?null:block,pillTag?null:step,wk)')
app = app.replace('function ResBadge({gradeId,block,step,unitName,pillTag,title,compact,flag,tk})', 'function ResBadge({gradeId,block,step,unitName,pillTag,title,compact,flag,tk,wk})', 1)
app = app.replace('function WeekCell({k,t,TR,grade,setCc})', 'function WeekCell({k,t,TR,grade,setCc,wk})', 1)
insert('React.createElement(WeekCell,{key:k,k:k,t:w.t[k],TR:TR,grade:grade,setCc:setCc', ',wk:w.wk')
insert('React.createElement(ResBadge,{pillTag:sm.tag,title:sm.title,compact:true', ',wk:wk')
insert('pills.map((p,x)=>React.createElement(SupportPill,{key:x,p:p', ',wk:w.wk')
insert('.map((p,i)=>React.createElement(SupportPill,{key:i,p:p', ',wk:u.z')
app = app.replace('function SupportPill({p}){const cl=customLesson(p.lookupTag||p.tag,p.name);', 'function SupportPill({p,wk}){const cl=customLesson(p.lookupTag||p.tag,p.name,null,null,wk);')
# 1. support-block chips (Weekly Pacing support block, Units support blocks): wrap SupportPill
if 'function SupportPillBase({p})' not in app:
    app = app.replace('function SupportPill({p}){', 'function SupportPill({p,wk}){const cl=customLesson(p.lookupTag||p.tag,p.name,null,null,wk);const el=React.createElement(SupportPillBase,{p:p});'
                      'return cl?React.createElement("span",{style:{display:"inline-flex",alignItems:"flex-start"}},el,React.createElement(ReadyChip,{cl:cl,style:{marginLeft:-1,marginRight:4}})):el;}'
                      'function SupportPillBase({p}){', 1)
# 2. CCSS build list rows ("#27 Odd and even numbers"): Standards tab, Overview, Common Core page
insert('React.createElement("span",{style:{fontWeight:600}},r.t),', 'React.createElement(ReadyChip,{g:r.g,t:r.t}),')
# 3. Overview "CCSS SUMMARY": the Awsaj supplement lessons named inline
insert('agg.sups.map((s,i)=>React.createElement("span",{key:i},i>0?" · ":"",s.title," ",', 'React.createElement(ReadyChip,{g:grade.id,t:s.title,style:{marginLeft:0,marginRight:4}}),')

s = s[:a0] + app + s[a1:]
open(site, 'w', encoding='utf-8').write(s)
print('linked', len(reg), 'customized lessons into', site)
