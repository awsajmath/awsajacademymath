"""Link the customized lessons into the site (index.html). Safe to run again after adding lessons.

    python3 patch_site_lessons.py ../../index.html ../index.json

Adds, for every lesson listed in lessons/index.json (matched by grade + lesson title):
  - a green "▶ READY" badge next to the lesson's paperclip (Units, Weekly Pacing, My Teaching, support pills);
    a click opens a popup with 3 big choices: Presentation (slides), Student sheet (PDF), Extra Practice (PDF, if any)
  - a "▶ READY" box FIRST in the paperclip popup (also for support lessons): the same 3 big buttons
  - a small green "▶" chip (opens the same popup) next to the lesson name everywhere else the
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
L = json.load(open(idx, encoding='utf-8')); L = L['lessons'] + L.get('review_days', [])     # the mixed review days open like a lesson (review_days.py)
# must match clNorm in LOOKUP below
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from us_titles import cl_norm as norm, us_title, JS_SP   # US/UK: recognize = recognise, liters = litres (keys are the US form)
WR_GRADE = {'Reception': 'PK', 'Year 1': 'K', 'Year 2': 'G1', 'Year 3': 'G2', 'Year 4': 'G3', 'Year 5': 'G4', 'Year 6': 'G5'}
TERMS = ['Autumn', 'Spring', 'Summer']
def entry(x):
    e = {'path': x['path'], 'sheet': x['sheet'], 'title': us_title(x['title']), 'grade': x['grade']}
    if x.get('extra'):
        e['extra'] = x['extra']            # Extra Practice PDF: a 3rd choice in the READY popup
    ak = x['path'].rstrip('/') + '/answers.pdf'
    if os.path.isfile(os.path.join(os.path.dirname(os.path.abspath(idx)), '..', ak)):
        e['answers'] = ak                  # answer key PDF (12 Dec, area model division lessons): a READY choice too
    if x.get('enrichment'):
        e['enr'] = 1                       # beyond CCSS: listed under "Enrichment (beyond CCSS)", ENRICHMENT tag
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

old = re.search(r'const US_OLD=(\{.*?\});', app)          # new US title -> the title the site's lookup uses as its key
if old:
    old = json.loads(old[1]); reg = {(g + '|' + old.get(k, k)): v for g, k, v in ((*x.split('|', 1), v) for x, v in reg.items())}
DATA = '/*CUSTOM_LESSONS*/' + json.dumps(reg, ensure_ascii=False) + '/*END_CUSTOM_LESSONS*/'
if old and '/*CUSTOM_LESSONS*/' in app:
    # The site's own code has moved on since (US words, bigger letters, 25 Dec): writing the blocks below over it broke the
    # worksheet and resource lookups. A new lesson only needs its line in the list.
    app = re.sub(r'/\*CUSTOM_LESSONS\*/.*?/\*END_CUSTOM_LESSONS\*/', lambda m: DATA, app, flags=re.S)
    open(site, 'w', encoding='utf-8').write(s[:a0] + app + s[a1:]); print('linked', len(reg), 'customized lessons into', site); sys.exit()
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
LOOKUP = ('/*CL_LOOKUP*/' + JS_SP + 'const clNorm=t=>{const x=(t||"").toLowerCase().replace(/(\\d)\\s*-\\s*d\\b/g,"$1d").replace(/&/g," and ").replace(/[^a-z0-9]+/g," ").trim().replace(/ +/g," ");return usSp(x);};'
          'const clTail=x=>x.replace(/ (?:review|pre teach|preteach)$/,"").replace(/ (?:step|part|day|lesson|s) ?\\d+$/,"").replace(/ \\d$/,"");'
          'const clHead=x=>x.replace(/^(?:(?:no|step|lesson|s|b|w|wk) ?)?\\d+ (?:s ?\\d+ )?/,"");'
          'const clCache={};'
          # global block number of each "Term Block n" in a grade, from the White Rose folder names in RES
          'function clBlocks(gid){const c="b|"+gid;if(clCache[c])return clCache[c];const o={};const B=(RES[gid]||{}).b||{};'
          'for(const[n,v]of Object.entries(B)){const m=/(Autumn|Spring|Summer)\\s*-?\\s*Block\\s*(\\d+)/i.exec((v&&v.n)||"");if(m)o[m[1][0].toUpperCase()+m[1].slice(1).toLowerCase()+"|"+parseInt(m[2],10)]=String(n);}return clCache[c]=o;}'
          'function clPos(gid,e){if(!e||!e.wb||e.wg!==gid)return null;const b=clBlocks(gid)[e.wb[0]+"|"+e.wb[1]];return b==null?null:b+"|"+e.wb[2];}'
          # every place a title is taught in a grade's pacing: block|step -> first week
          'function clOcc(gid,k){const c="o|"+gid+"|"+k;if(clCache[c])return clCache[c];const o={};const P=((window.PACING||{}).grades||{})[gid];'
          'for(const w of(P&&P.weeks)||[]){const W=parseInt(String(w.wk).replace(/\\D/g,""),10);for(const tr of["standard","priority","essential"])for(const st of((w.t||{})[tr]||{}).st||[]){'
          'if(st.b==null||st.s==null||st.s==="SUP"||clNorm(st.n)!==k)continue;const p=st.b+"|"+st.s;if(!(p in o)||W<o[p])o[p]=W;}}return clCache[c]=o;}'
          # 2+ built lessons share this title and 2+ places teach it: link the lesson for this row (block/step),
          # or for this week (support chips); a row at a place no built lesson sits gets no link
          'function clPick(gid,k,r,b,s,wk){if(!r.alts)return r;const occ=clOcc(gid,k),ps=Object.keys(occ);if(ps.length<2)return r;const C=r.alts||[r];'
          'if(!C.some(e=>{const p=clPos(gid,e);return p&&(p in occ);}))return r;let want=null;if(b!=null&&s!=null)want=b+"|"+s;'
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
CHIP = ('/*READY_CHIP*/function ReadyChip({cl,g,t,style}){cl=cl||customLesson(g,t);const[o,setO]=React.useState(false);const r=React.useRef(null);'
        'const close=React.useCallback(()=>setO(false),[]);if(!cl)return null;'
        'return React.createElement(React.Fragment,null,React.createElement("button",{ref:r,type:"button","data-ready":"1",className:"mono","aria-haspopup":"dialog","aria-expanded":o,'
        '"aria-label":"Open the customized lesson: "+cl.title,'
        'title:"Customized lesson ready: "+cl.title+(cl.grade?" ("+cl.grade+")":"")+" · Presentation, Student sheet"+(cl.extra?", Extra Practice":""),'
        'onClick:e=>{e.preventDefault();e.stopPropagation();setO(!o);},onMouseDown:e=>e.stopPropagation(),'
        'style:{display:"inline-flex",alignItems:"center",justifyContent:"center",flex:"none",fontSize:8.5,fontWeight:700,lineHeight:1,fontFamily:"inherit",'
        'padding:"3px 5px",borderRadius:4,color:"#fff",background:"#2E7D32",border:"1px solid #1B5E20",textDecoration:"none",'
        'whiteSpace:"nowrap",verticalAlign:"middle",marginLeft:4,cursor:"pointer",...(style||{})}},"▶"),o&&React.createElement(ReadyMenu,{cl:cl,anchor:r.current,onClose:close}));}/*END_READY_CHIP*/')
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
# 3. Overview "CCSS SUMMARY": the Our supplement lessons named inline
insert('agg.sups.map((s,i)=>React.createElement("span",{key:i},i>0?" · ":"",s.title," ",', 'React.createElement(ReadyChip,{g:grade.id,t:s.title,style:{marginLeft:0,marginRight:4}}),')

# ---- READY popup (Tim, 24 Nov): every ▶ READY badge and ▶ chip opens 3 big choices: Presentation (slides),
#      Student sheet (PDF), Extra Practice (PDF, when the lesson has one). Closes on a tap outside or Esc.
#      The paperclip's READY box (first in the list) shows the same 3 buttons.
READY_MENU = (r'''/*READY_MENU*/function readyOpts(cl){const o=[{k:"slides",href:cl.path+"#slides",icon:"🖥",t:"Presentation",s:"The lesson slides, with pens, tools and teacher notes",bg:"#2E7D32",fg:"#fff",bd:"#1B5E20"},'''
              r'''{k:"sheet",href:cl.sheet,icon:"📄",t:"Student sheet",s:"PDF, ready to print",bg:"#fff",fg:"#1B5E20",bd:"#2E7D32"}];'''
              r'''if(cl.extra)o.push({k:"extra",href:cl.extra,icon:"➕",t:"Extra Practice",s:"PDF, more problems for early finishers",bg:"#fff",fg:"#5B2A86",bd:"#8E5BB5"});if(cl.answers)o.push({k:"answers",href:cl.answers,icon:"✅",t:"Answer key",s:"PDF, the student sheet and Extra Practice with every answer filled in",bg:"#fff",fg:"#B71C1C",bd:"#C62828"});o.push({k:"print",href:cl.path+"#print",icon:"🖨",t:"Print…",s:"Check parts: warm-up, lesson, Extra Practice, teacher wording",bg:"#fff",fg:"#7a5400",bd:"#e0a800"});return o;}'''
              r'''function ReadyBtn({o,onPick}){return React.createElement("a",{href:o.href,target:"_blank",rel:"noreferrer","data-ready-opt":o.k,onClick:e=>{e.stopPropagation();if(onPick)onPick();},onMouseDown:e=>e.stopPropagation(),'''
              r'''style:{display:"flex",alignItems:"center",gap:12,padding:"10px 13px",minHeight:58,borderRadius:10,textDecoration:"none",background:o.bg,color:o.fg,border:"2px solid "+o.bd,boxShadow:"0 1px 2px rgba(0,0,0,.08)",textAlign:"left"}},'''
              r'''React.createElement("span",{style:{fontSize:25,lineHeight:1,flex:"none",width:30,textAlign:"center"}},o.icon),'''
              r'''React.createElement("span",{style:{display:"flex",flexDirection:"column",minWidth:0}},React.createElement("span",{style:{fontSize:17,fontWeight:700,lineHeight:1.2}},o.t),'''
              r'''React.createElement("span",{style:{fontSize:12,fontWeight:400,opacity:.85,lineHeight:1.3,marginTop:2}},o.s)));}'''
              r'''function ReadyMenu({cl,anchor,onClose}){const ref=React.useRef(null);const[pos,setPos]=React.useState({left:-9999,top:0});'''
              r'''const place=React.useCallback(()=>{if(!anchor||!ref.current)return;const r=anchor.getBoundingClientRect(),W=ref.current.offsetWidth,H=ref.current.offsetHeight,vw=window.innerWidth,vh=window.innerHeight;'''
              r'''let left=Math.min(Math.max(8,r.left),vw-W-8),top=r.bottom+6;if(top+H>vh-8)top=Math.max(8,r.top-H-6);setPos(p=>p.left===left&&p.top===top?p:{left:left,top:top});},[anchor]);'''
              r'''React.useLayoutEffect(()=>{place();},[place]);'''
              r'''React.useEffect(()=>{const d=e=>{const t=e.target;if(ref.current&&ref.current.contains(t))return;if(anchor&&anchor.contains(t))return;onClose();};'''
              r'''const k=e=>{if(e.key==="Escape"){e.stopPropagation();onClose();}};document.addEventListener("pointerdown",d,true);document.addEventListener("keydown",k,true);'''
              r'''window.addEventListener("resize",place);window.addEventListener("scroll",place,true);return()=>{document.removeEventListener("pointerdown",d,true);document.removeEventListener("keydown",k,true);'''
              r'''window.removeEventListener("resize",place);window.removeEventListener("scroll",place,true);};},[anchor,onClose,place]);'''
              r'''return ReactDOM.createPortal(React.createElement("div",{ref:ref,role:"dialog","aria-label":"Open the customized lesson","data-respanel":"1","data-ready-menu":"1",onClick:e=>e.stopPropagation(),onMouseDown:e=>e.stopPropagation(),'''
              r'''style:{position:"fixed",left:pos.left,top:pos.top,zIndex:10000,width:Math.min(330,window.innerWidth-16),background:"#fff",border:"2px solid #2E7D32",borderRadius:14,boxShadow:"0 10px 32px rgba(0,0,0,.25)",'''
              r'''padding:10,display:"flex",flexDirection:"column",gap:8,textAlign:"left",whiteSpace:"normal",fontWeight:400,letterSpacing:0,textTransform:"none",color:"#1A1614"}},'''
              r'''React.createElement("div",{style:{display:"flex",alignItems:"flex-start",gap:8}},React.createElement("div",{style:{flex:1,minWidth:0}},'''
              r'''React.createElement("div",{className:"mono",style:{fontSize:9.5,letterSpacing:"0.12em",fontWeight:700,color:"#1B5E20"}},"▶ READY"+(cl.grade?" · "+cl.grade:"")+(cl.enr?" · ENRICHMENT (BEYOND CCSS)":"")),'''
              r'''React.createElement("div",{style:{fontSize:14,fontWeight:700,lineHeight:1.25,marginTop:2}},cl.title)),'''
              r'''React.createElement("button",{type:"button",onClick:e=>{e.stopPropagation();onClose();},"aria-label":"Close",style:{border:"1px solid #ccc",background:"#f3f3f3",borderRadius:8,width:36,height:36,fontSize:16,cursor:"pointer",flex:"none",color:"#333"}},"✕")),'''
              r'''readyOpts(cl).map(o=>React.createElement(ReadyBtn,{key:o.k,o:o,onPick:onClose})),'''
              r'''React.createElement("a",{href:cl.path+"#sheet",target:"_blank",rel:"noreferrer",onClick:e=>{e.stopPropagation();onClose();},style:{fontSize:12,color:"#1B5E20",textAlign:"center",padding:"2px 0"}},"✏️ Write on the student sheet in the player")),document.body);}'''
              r'''function ReadyBadge({cl}){const[o,setO]=React.useState(false);const r=React.useRef(null);const close=React.useCallback(()=>setO(false),[]);'''
              r'''return React.createElement("span",{style:{position:"relative",display:"inline-flex"},onClick:e=>e.stopPropagation()},'''
              r'''React.createElement("button",{ref:r,type:"button",className:"mono","data-ready":"1","aria-haspopup":"dialog","aria-expanded":o,title:"Customized lesson ready: Presentation, Student sheet"+(cl.extra?", Extra Practice":""),'''
              r'''onClick:e=>{e.preventDefault();e.stopPropagation();setO(!o);},style:{display:"inline-flex",alignItems:"center",fontSize:8.5,fontWeight:700,letterSpacing:"0.06em",lineHeight:1,padding:"3px 6px",borderRadius:4,'''
              r'''color:"#fff",background:"#2E7D32",border:"1px solid #1B5E20",cursor:"pointer",whiteSpace:"nowrap",fontFamily:"inherit"}},"▶ READY"),o&&React.createElement(ReadyMenu,{cl:cl,anchor:r.current,onClose:close}));}'''
              r'''function CustomLessonBox({cl}){return React.createElement("div",{"data-ready-box":"1",style:{margin:"8px 0 6px",padding:10,borderRadius:10,background:"#E8F5E9",border:"2px solid #2E7D32"}},'''
              r'''React.createElement("div",{className:"mono",style:{fontSize:9.5,letterSpacing:"0.12em",color:"#1B5E20",fontWeight:700,marginBottom:8}},"▶ READY · CUSTOMIZED LESSON (SPED / ELL)"),'''
              r'''React.createElement("div",{style:{display:"flex",flexDirection:"column",gap:6}},readyOpts(cl).map(o=>React.createElement(ReadyBtn,{key:o.k,o:o}))),'''
              r'''React.createElement("a",{href:cl.path+"#sheet",target:"_blank",rel:"noreferrer",style:{display:"block",fontSize:12,color:"#1B5E20",textAlign:"center",marginTop:7}},"✏️ Write on the student sheet in the player (pens, Guide D notes)"));}/*END_READY_MENU*/''')


def drop_fn(src, name):
    """remove the top-level `function name(...){...}` (braces matched, strings skipped)"""
    i = src.find('function ' + name + '(')
    if i < 0:
        return src
    j = src.index('{', src.index(')', i))
    depth, k, q = 0, j, None
    while k < len(src):
        c = src[k]
        if q:
            if c == '\\': k += 1
            elif c == q: q = None
        elif c in '"\'`': q = c
        elif c == '{': depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                return src[:i] + src[k + 1:]
        k += 1
    raise ValueError('unbalanced ' + name)


if '/*READY_MENU*/' in app:
    app = re.sub(r'/\*READY_MENU\*/.*?/\*END_READY_MENU\*/', lambda m: READY_MENU, app, flags=re.S)
else:
    app = drop_fn(drop_fn(app, 'CustomLessonBox'), 'ReadyBadge')
    k = app.index('/*READY_CHIP*/') if '/*READY_CHIP*/' in app else app.index('function ResBadge(')
    app = app[:k] + READY_MENU + app[k:]
# CCSS build rows whose lesson is built (READY): no "still to be made" text; unbuilt ones keep it
_H = 'items[0].build?"CCSS BUILD · LESSON STILL TO BE MADE"'
if _H in app:
    app = app.replace(_H, 'items[0].build?(custom?"CCSS BUILD · READY":"CCSS BUILD · LESSON STILL TO BE MADE")', 1)
insert('React.createElement(ResLessonBlock,{data:d,', 'ready:!!custom,')
if 'function ResLessonBlock({data,title,showHeader,unitName})' in app:
    app = app.replace('function ResLessonBlock({data,title,showHeader,unitName})', 'function ResLessonBlock({data,title,showHeader,unitName,ready})', 1)
_B = 'data.build?"This CCSS lesson is not in White Rose and still needs to be made.'
if _B in app and 'data.build&&ready?' not in app:
    app = app.replace(_B, 'data.build&&ready?"This CCSS lesson is built: open it from the ▶ READY box above (Presentation, Student sheet, Extra Practice). The Twinkl search and the MW4K sheets below are extra practice.":' + _B, 1)
# ... and its note box is green (the READY green) instead of orange
_S = 'color:data.build?"#7A3A06":"var(--ink-2)",background:data.build?"#FFE3C4":"#F1EDE4",border:"1px solid "+(data.build?"#E8A35C":"var(--line)")'
if _S in app:
    app = app.replace(_S, 'color:data.build&&ready?"#1B5E20":data.build?"#7A3A06":"var(--ink-2)",background:data.build&&ready?"#E8F5E9":data.build?"#FFE3C4":"#F1EDE4",'
                      'border:"1px solid "+(data.build&&ready?"#2E7D32":data.build?"#E8A35C":"var(--line)")', 1)
# support-lesson paperclips also show the READY box first
insert('function SupportPillBase({p}){const pop=useResPopover();', 'const clR=customLesson(p.lookupTag||p.tag,p.name);')
insert('React.createElement(ResPanel,{anchor:pop.ref.current,items:items,title:p.name,', 'custom:clR,')
# Esc closes a 📎 paperclip popup or a standard-code popup WITHOUT also leaving the grade page (QA crawl, 24 Nov):
# the App's own Esc (window, bubble) sent the teacher back to the home page whenever they closed a popup with Esc.
_E1 = 'const onKey=e=>{if(e.key==="Escape")close();};'
if _E1 in app:
    app = app.replace(_E1, 'const onKey=e=>{if(e.key==="Escape"){e.stopPropagation();close();}};', 1)
_E2 = 'const k=e=>{if(e.key==="Escape")onClose();};window.addEventListener("keydown",k);return()=>window.removeEventListener("keydown",k);'
if _E2 in app:
    app = app.replace(_E2, 'const k=e=>{if(e.key==="Escape"){e.stopPropagation();onClose();}};window.addEventListener("keydown",k,true);return()=>window.removeEventListener("keydown",k,true);', 1)

# ---- "Enrichment (beyond CCSS)" (Tim, 27 Nov 2026): lessons beyond the K-5 CCSS (e.g. the G5 pie charts, White Rose
#      Year 6) stay published but are off the grade's calendar, Units and unit tests. The grade's Weekly Pacing and Units
#      tabs end with this list. Sources: window.ENRICH[grade] (the site data, written by patch_site_enrich.py from
#      L['enrichment'] in the defs) and every built lesson with "enrichment" in lessons/index.json (CUSTOM_LESSONS .enr).
#      Each card has an ENRICHMENT badge and the ▶ READY menu.
ENRICH_LIST = (r'''/*ENRICH_LIST*/function enrichRows(gid){const out=[],seen=new Set();const E=((window.ENRICH||{})[gid])||[];'''
               r'''for(const e of E){const c0=customLesson(gid,e.t);const cl=c0&&Object.assign({},c0,{enr:1});const k=clNorm(e.t);if(seen.has(k))continue;seen.add(k);out.push({t:e.t,why:e.why||"",c:e.c||[],was:e.was||"",cl:cl});}'''
               r'''for(const[k,v]of Object.entries(CUSTOM_LESSONS)){if(!v||!v.enr||v.grade!==gid||k.split("|")[0]!==gid)continue;const n=clNorm(v.title);if(seen.has(n))continue;seen.add(n);out.push({t:v.title,why:"",c:[],was:"",cl:v});}'''
               r'''return out;}'''
               r'''function EnrichList({grade}){const rows=enrichRows(grade.id);if(!rows.length)return null;'''
               r'''const tag={display:"inline-flex",alignItems:"center",fontSize:8.5,fontWeight:700,letterSpacing:"0.08em",color:"#5B2A86",background:"#EFE6F8",border:"1px solid #C6A9E3",borderRadius:4,padding:"2px 5px",whiteSpace:"nowrap"};'''
               r'''return React.createElement("section",{"data-enrich-list":grade.id,style:{padding:"8px 40px 48px",maxWidth:1240,margin:"0 auto"}},'''
               r'''React.createElement("div",{style:{border:"2px solid #C6A9E3",borderRadius:12,background:"#FBF8FE",padding:"16px 18px"}},'''
               r'''React.createElement("h3",{style:{margin:0,fontSize:18,fontWeight:700,color:"#3A1660"}},"Enrichment (beyond CCSS)"),'''
               r'''React.createElement("p",{style:{margin:"4px 0 12px",fontSize:12.5,color:"var(--ink-2)",lineHeight:1.45}},"Lessons above the K–5 Common Core, kept for extension and early finishers. They are not on the "+grade.name+" calendar, the Units tab or the unit tests."),'''
               r'''React.createElement("div",{style:{display:"flex",flexDirection:"column",gap:8}},rows.map((r,i)=>React.createElement("div",{key:i,"data-enrich-row":"1",style:{display:"flex",alignItems:"center",gap:10,flexWrap:"wrap",background:"#fff",border:"1px solid #E3D6F1",borderRadius:8,padding:"9px 12px"}},'''
               r'''React.createElement("span",{className:"mono",style:tag},"ENRICHMENT"),'''
               r'''React.createElement("span",{style:{fontSize:14,fontWeight:600,flex:"1 1 220px",minWidth:0}},r.t),'''
               r'''r.c.length?React.createElement("span",{className:"mono",style:{fontSize:10,color:"var(--ink-3)"}},r.c.join(" · ")):null,'''
               r'''r.was?React.createElement("span",{style:{fontSize:11,color:"var(--ink-3)"}},r.was):null,'''
               r'''r.cl?React.createElement(ReadyBadge,{cl:r.cl}):React.createElement("span",{className:"mono",style:{fontSize:9,color:"var(--ink-3)"}},"NOT BUILT YET"),'''
               r'''r.why?React.createElement("div",{style:{flexBasis:"100%",fontSize:11.5,color:"var(--ink-2)",lineHeight:1.4}},r.why):null)))));}/*END_ENRICH_LIST*/''')
if '/*ENRICH_LIST*/' in app:
    app = re.sub(r'/\*ENRICH_LIST\*/.*?/\*END_ENRICH_LIST\*/', lambda m: ENRICH_LIST, app, flags=re.S)
else:
    k = app.index('/*READY_MENU*/')
    app = app[:k] + ENRICH_LIST + app[k:]
insert('sub==="weekly"&&React.createElement(GradeWeekly,{grade:grade}),', '(sub==="weekly"||sub==="units")&&React.createElement(EnrichList,{grade:grade}),')

s = s[:a0] + app + s[a1:]
open(site, 'w', encoding='utf-8').write(s)
print('linked', len(reg), 'customized lessons into', site)
