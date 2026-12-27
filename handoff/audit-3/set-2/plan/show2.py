import json,sys,weasyprint,fitz,html
G=sys.argv[1]; T=json.load(open(f'/tmp/work/plan/{G}.json')); P=T['plan']; WD=json.load(open('/tmp/js/data.json'))['PACING']['weekDates']
import datetime
dt=lambda s:datetime.date.fromisoformat(s).strftime('%-d %b')
name={'K':'Kindergarten','PK':'PK4'}.get(G,'Grade '+G[-1]); note=open(f'/tmp/work/plan/{G}.note').read().strip()
T2=open(f'/tmp/work/plan/{G}.free').read().strip(),('' if G=='PK' else '<span class="m">Yellow: moved before its test.</span>')
rows='';qs=''
for w,v in WD.items():
    if not v['days']: continue
    if v['q']!=qs: qs=v['q']; rows+=f'<tr class="q"><td colspan="4">{qs.replace("Q","Quarter ")}</td></tr>'
    c=''
    for L in 'SPE':
        o=[];prev=None
        for i in P[L][w]:
            t=html.escape(i['n'])
            if i['t']=='L' and i['n']==prev and o: o[-1]=o[-1].replace('</p>',' <b>(2 days)</b></p>'); continue
            prev=i['n']; tg=' '.join(i.get('tag',[])); k='x' if i['t']=='X' else 't' if i['t']=='T' else 'n' if 'new' in tg or ('add' in tg and L in tg.split('add ')[1]) else 'm' if 'move' in tg and L in tg.split('move ')[1].split(':')[0] else ''
            o.append(f'<p class="{k}">{t}{" <i>added</i>" if k=="n" else " <i>moved</i>" if k=="m" else ""}</p>')
        if w==T['MAP']: o.insert(0,'<p class="t">MAP test</p>')
        c+=f'<td>{"".join(o) or ("<p class=t>Review</p>" if w>"W35" else "<p class=t>1 school day</p>" if v["days"]==1 else "<p class=t>Catch-up</p>")}</td>'
    rows+=f'<tr><th>{int(w[1:])}<small>{dt(v["start"])}</small></th>{c}</tr>'
H=f'''<style>@page{{size:A4;margin:9mm}}body{{font:8.2pt/1.25 Archivo,sans-serif;color:#1A1614}}h1{{font-size:15pt;margin:0}}.s{{margin:1mm 0 2.5mm;font-size:9pt}}table{{border-collapse:collapse;width:100%}}th,td{{border:.6pt solid #C9BFAE;padding:1mm 1.3mm;vertical-align:top;text-align:left;width:30%}}th{{width:10%;font-size:10pt;background:#F5EDDD}}th small{{display:block;font-weight:400;font-size:7pt}}thead th{{background:#1A1614;color:#F6C96A;font-size:9.5pt}}tr{{break-inside:avoid}}p{{margin:0 0 .5mm}}.t{{color:#6B6158;font-style:italic}}.x{{font-weight:700;background:#1A1614;color:#fff;padding:.4mm 1mm}}.n{{background:#DDEFD9}}.m{{background:#FFE9B0}}i{{font-size:7pt}}.q td{{background:#F6C96A;font-weight:700;width:auto}}</style><h1>{name}: a plan for the whole year</h1><p class="s">{note} <span class="n">Green: a lesson that is not on this calendar now.</span> {T2[1]} {T2[0]} Lessons only: no mixed review before week 36.</p><table><thead><tr><th>Week</th><th>Standard</th><th>Priority</th><th>Essential</th></tr></thead>{rows}</table>'''
fonts=open('/home/claude/awsajacademymath/home/fonts.css').read()
out=f'/mnt/project-files/audit-3-fixes/plan-{name.lower().replace(" ","-")}.pdf'
weasyprint.HTML(string=f'<style>{fonts}</style>'+H).write_pdf(out); d=fitz.open(out); print(out,len(d)); d[0].get_pixmap(dpi=70).save('/tmp/work/plan/p.png')
