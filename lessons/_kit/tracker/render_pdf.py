"""Paper skills tracker (Tim 17 Dec): one book per standard set (CCSS, EE), one section per strand, PK4/K to G5 rows,
3 dated checks + gold On my own date. Writes lessons/tests/skills-tracker/{ccss,ee}-tracker.pdf and one PDF per strand.
Run: python3 lessons/_kit/tracker/render_pdf.py  (needs node + playwright)."""
import json, os, subprocess, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rows as R
OUT = f'{R.R}/lessons/tests/skills-tracker'
COL = {'counting-place-value': '#7A9AC2', 'addition-subtraction': '#F2C8A0', 'multiplication-division-operations': '#8B7FC0',
       'fractions-decimals-percentages': '#F6C96A', 'measurement': '#9AB88B', 'geometry': '#E86A5C', 'statistics-data': '#7FBFB4',
       'operations-algebra': '#C291B8'}
TXT = {'multiplication-division-operations': '#F5F3FB', 'geometry': '#FFF7F3'}
FONTS = open(f'{R.R}/home/fonts.css').read()
CSS = """%s
@page{size:A4;margin:12mm 11mm 14mm}*{box-sizing:border-box}body{margin:0;font-family:Archivo,sans-serif;color:#1A1614}
.strand{break-before:page}.strand:first-child{break-before:auto}
.top{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px solid #1A1614;padding-bottom:8px}
.cap{font-family:'JetBrains Mono';font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;color:#3B322A;font-weight:600}
h1{font-family:Fraunces;font-style:italic;font-weight:500;font-size:28px;margin:2px 0 0}
.who{display:grid;grid-template-columns:auto 210px;gap:8px 10px;font-size:14px;font-weight:700;align-items:end}
.who span.l{border-bottom:1.5px solid #1A1614;height:20px}
.band{margin:12px 0 6px;padding:8px 14px;border-radius:12px;font-weight:800;font-size:19px;display:flex;justify-content:space-between;align-items:center}
.key{font-size:13px;color:#3B322A;display:flex;gap:14px;margin:4px 0 8px;align-items:center}
.key b{display:inline-flex;width:22px;height:22px;border:1.5px solid #1A1614;border-radius:6px;align-items:center;justify-content:center;font-size:14px;margin-right:4px}
table{width:100%%;border-collapse:collapse}thead{display:table-header-group}
th{font-family:'JetBrains Mono';font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;color:#3B322A;text-align:left;padding:4px 5px;border-bottom:1.5px solid #1A1614;background:#fff}
td{padding:5px 5px;border-bottom:1px solid #E5DED1;vertical-align:middle;font-size:14.5px;line-height:1.22}
tr{break-inside:avoid}tr.g td{background:#F3F1EC;font-weight:800;font-size:12px;padding:4px 8px;font-family:'JetBrains Mono';letter-spacing:.12em;break-after:avoid}
.code{display:inline-block;border-radius:999px;padding:2px 8px;font-size:11px;font-weight:700;border:1.5px solid;white-space:nowrap}
.cc{color:#1F4E8C;border-color:#1F4E8C;background:#EEF3FA}.ee{color:#6B5CA5;border-color:#6B5CA5;background:#F2EFF9}
.box{width:60px;height:38px;border:1.5px solid #6B6158;border-radius:8px;position:relative}
.box:after{content:'date';position:absolute;bottom:2px;left:5px;font-size:8.5px;color:#9A9088}
.own{width:86px;height:38px;border:2px solid #B88A1E;background:#FFF8E3;border-radius:8px;position:relative}
.own:after{content:'date';position:absolute;bottom:2px;left:5px;font-size:8.5px;color:#9A7A2E}
.how{font-size:12px;color:#3B322A;margin:0 0 8px;line-height:1.35;background:#FFF4DC;border:1px solid #E8D2A8;border-radius:10px;padding:6px 10px}
"""
def gname(g, kind):
    if g == 'PK': return 'PK4 (taught from K standards)'
    return R.GNAME[g].upper()
def section(kind, s, rs, i, n):
    name = R.CS['names'][s]
    lab = 'CCSS' if kind == 'cc' else 'EE (Essential Elements)'
    span = 'PK4 to Grade 5' if kind == 'cc' else 'K to Grade 5'
    h = f"""<section class=strand><div class=top><div><div class=cap>{lab} skills tracker · {span}</div><h1>Skills I can do on my own</h1></div>
<div class=who><span>Student</span><span class=l></span><span>Group</span><span class=l></span></div></div>
<div class=band style="background:{COL[s]};color:{TXT.get(s, '#1A1614')}">{html.escape(name)}<span class=cap style="color:inherit">Strand {i} of {n}</span></div>
<div class=key><span><b>✓</b>on my own</span><span><b>H</b>with help</span><span><b>–</b>not yet</span><span style="margin-left:auto">From: unit tests, domain exams, step checks</span></div>
<table><thead><tr><th style="width:116px">Standard</th><th>I can...</th><th style="width:66px">Check 1</th><th style="width:66px">Check 2</th><th style="width:66px">Check 3</th><th style="width:94px">On my own</th></tr></thead><tbody>"""
    g0 = None
    for r in rs:
        if r['grade'] != g0:
            g0 = r['grade']; h += f"<tr class=g><td colspan=6>{gname(g0, kind)}</td></tr>"
        h += (f"<tr><td><span class='code {kind}'>{html.escape(r['code'])}</span></td><td>{html.escape(r['ican'])}</td>"
              "<td><div class=box></div></td><td><div class=box></div></td><td><div class=box></div></td><td><div class=own></div></td></tr>")
    return h + "</tbody></table></section>"
HOW = """<div class=how><b>How to use:</b> after a unit test, domain exam or step check, find the questions for each standard (the code is on every question
and on the key). Write the date and ✓, H or – in the next empty Check box. When the student shows the skill on their own, write the date in the gold box.</div>"""
def doc(kind, strands):
    allr = R.build(kind)
    n = len(R.CS['order'])
    body = ''
    for i, s in enumerate(R.CS['order'], 1):
        if s not in strands: continue
        rs = [r for r in allr if r['strand'] == s]
        if rs: body += section(kind, s, rs, i, n)
    how = HOW if kind == 'cc' else HOW.replace('</div>', ' Each EE matches the CCSS standard with the same grade, domain and number (M.EE.3.NF.1 goes with 3.NF.A.1).</div>')
    body = body.replace('<table>', how + '<table>', 1)
    return f"<!DOCTYPE html><html><head><meta charset=utf-8><style>{CSS % FONTS}</style></head><body>{body}</body></html>"
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    jobs = []
    for kind, stem in (('cc', 'ccss'), ('ee', 'ee')):
        p = f'/tmp/trk-{stem}.html'; open(p, 'w').write(doc(kind, R.CS['order'])); jobs.append((p, f'{OUT}/{stem}-tracker.pdf', stem))
        for s in R.CS['order']:
            p = f'/tmp/trk-{stem}-{s}.html'; open(p, 'w').write(doc(kind, [s])); jobs.append((p, f'{OUT}/{stem}-{s}.pdf', stem))
    js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const pg=await b.newPage();
for(const [src,out,stem] of %s){await pg.goto('file://'+src);await pg.evaluate(()=>document.fonts.ready);
await pg.pdf({path:out,format:'A4',printBackground:true,preferCSSPageSize:true,displayHeaderFooter:true,headerTemplate:'<span></span>',
footerTemplate:'<div style="width:100%%;font-size:8px;color:#6B6158;padding:0 11mm;display:flex;justify-content:space-between;font-family:sans-serif"><span>'+(stem=='ccss'?'CCSS':'EE')+' skills tracker</span><span style="font-size:6pt">© 2027 Cultivating the Digital</span><span>Page <span class=pageNumber></span> of <span class=totalPages></span></span></div>'});}
await b.close()})()""" % json.dumps(jobs)
    open('/tmp/trk-pdf.js', 'w').write(js)
    subprocess.run(['node', '/tmp/trk-pdf.js'], check=True)
    print('wrote', len(jobs), 'PDFs to', OUT)
