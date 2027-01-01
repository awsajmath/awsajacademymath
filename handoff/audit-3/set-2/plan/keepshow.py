import json,sys,datetime,html,warnings; warnings.filterwarnings('ignore')
import weasyprint,pymupdf
WD=json.load(open('/tmp/js/data.json'))['PACING']['weekDates']; fonts=open('/home/claude/awsajacademymath/home/fonts.css').read()
dt=lambda s:datetime.date.fromisoformat(s).strftime('%-d %b')
DN=dict(CC='Counting',NBT='Base Ten',MD='Measurement',G='Geometry',OA='Operations',NF='Fractions')
for G in sys.argv[1:]:
    T=json.load(open(f'{G}.keep.json')); P=T['plan']; name={'K':'Kindergarten','PK':'PK4'}.get(G,'Grade '+G[-1]); rows='';q=''
    for w,v in WD.items():
        if w<'W15' or not v['days']: continue
        if v['q']!=q: q=v['q']; rows+=f'<tr class="q"><td colspan="4">{q.replace("Q","Quarter ")}</td></tr>'
        c=''
        for L in 'SPE':
            o=[];pv=None;n=len(P[L][w])
            for i in P[L][w]:
                if i['t']=='L' and i['n']==pv and o: o[-1]=o[-1].replace('</p>',' <b>(2 days)</b></p>'); continue
                pv=i['n']; g=i['tag']; k={'X':'x','T':'t'}.get(i['t'],{'added':'n','moved':'m'}.get(g,'')); nm=i['n'] if i['t']!='X' else 'Domain test: '+DN[i['d']]
                o.append(f'<p class="{k}">{html.escape(nm)}{" <i>added</i>" if g=="added" else " <i>moved</i>" if g=="moved" else " <i>again</i>" if g=="again" else ""}</p>')
            if w==T['MAP']: o.insert(0,'<p class="t">MAP test</p>'); n+=1
            if w>T['end'] and n<v['days']-1: o.append('<p class="t">Review</p>')
            c+=f'<td>{"".join(o) or ("<p class=t>1 school day</p>" if v["days"]==1 else "<p class=t>Catch-up</p>")}</td>'
        rows+=f'<tr><th>{int(w[1:])}<small>{dt(v["start"])}</small></th>{c}</tr>'
    css='@page{size:A4;margin:9mm}body{font:8.4pt/1.25 Archivo,sans-serif;color:#1A1614}h1{font-size:15pt;margin:0}.s{margin:1mm 0 2.5mm;font-size:9.2pt}table{border-collapse:collapse;width:100%}th,td{border:.6pt solid #C9BFAE;padding:1mm 1.3mm;vertical-align:top;text-align:left;width:30%}th{width:10%;font-size:10pt;background:#F5EDDD}th small{display:block;font-weight:400;font-size:7pt}thead th{background:#1A1614;color:#F6C96A;font-size:9.5pt}tr{break-inside:avoid}p{margin:0 0 .5mm}.t{color:#6B6158;font-style:italic}.x{font-weight:700;background:#1A1614;color:#fff;padding:.4mm 1mm}.n{background:#DDEFD9}.m{background:#FFE9B0}i{font-size:7pt}.q td{background:#F6C96A;font-weight:700;width:auto}'
    W=T.get('wks',{}); wk=lambda d:' or '.join(map(str,W[d])); mv=[f"{DN[d]} from week {wk(d)} to week {int(b[1:])}" for d,b in T['new'] if W and W[d]!=[int(b[1:])]]; st=[f"{DN[d]} in week {int(b[1:])}" for d,b in T['new'] if W and W[d]==[int(b[1:])]]
    note='<b>No domain test moves.</b> The lessons already fill the year.' if T['same'] else ('<b>Domain tests that move:</b> '+', '.join(mv)+'.' if mv else '<b>No domain test moves.</b>')+(' <b>Tests that stay:</b> '+', '.join(st)+'.' if st else '')
    H=f'<style>{fonts}</style><style>{css}</style><h1>{name}: the plan from January</h1><p class="s">{note} The order of the domains, units and tests is the same as on the site. Weeks 1 to 14 stay as they are. No mixed review. <span class="n">Green: added, a lesson the site has that was not on this pacing.</span> <span class="m">Yellow: moved before its test.</span></p><table><thead><tr><th>Week</th><th>Standard</th><th>Priority</th><th>Essential</th></tr></thead>{rows}</table>'
    out=f'/mnt/project-files/audit-3-fixes/january-only/plan-{name.lower().replace(" ","-")}.pdf'; weasyprint.HTML(string=H).write_pdf(out); d=pymupdf.open(out); print(out.split('/')[-1],len(d))
    for k in range(min(2,len(d))): d[k].get_pixmap(dpi=62).save(f'jan_{G}_{k}.png')
