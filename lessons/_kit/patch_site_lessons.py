"""Link the customized lessons into the site (index.html). Safe to run again after adding lessons.

    python3 patch_site_lessons.py ../../index.html ../index.json

Adds, for every lesson listed in lessons/index.json (matched by grade + lesson title):
  - a green "▶ READY" badge next to the lesson's paperclip (Units, Weekly Pacing, My Teaching, support pills);
    a click opens a menu: Presentation view (slides) or Student page view (sheet)
  - a "Customized lesson" box at the top of the paperclip popup: ▶ Play slides, 📄 Student sheet, ↓ PDF
"""
import json, re, sys
site, idx = sys.argv[1], sys.argv[2]
L = json.load(open(idx, encoding='utf-8'))['lessons']
norm = lambda t: re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip()
reg = {f"{x['grade']}|{norm(x['title'])}": {'path': x['path'], 'sheet': x['sheet'], 'title': x['title']} for x in L}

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
s = s[:a0] + app + s[a1:]
open(site, 'w', encoding='utf-8').write(s)
print('linked', len(reg), 'customized lessons into', site)
