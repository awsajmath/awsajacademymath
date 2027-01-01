import json,html,weasyprint,pymupdf
C=json.load(open('jan-change.json')); fonts=open('/home/claude/awsajacademymath/home/fonts.css').read(); N={'PK':'PK4','K':'Kindergarten'}
e=html.escape; r=''
for G in ['PK','K','G1','G2','G3','G4','G5']:
    for L,p in zip('SPE',['Standard','Priority','Essential']):
        v=C[f'{G}|{L}']; f=lambda q:e('; '.join(q)) or 'None'
        r+=f"<tr{' class=g' if L=='S' else ''}><th>{N.get(G,'Grade '+G[-1])}<small>{p}</small></th><td>{e(v['live'])}</td><td>{e(v['new'])}</td><td><b>{len(v['rep'])}</b> {f(v['rep']) if v['rep'] else ''}</td><td><b>{len(v['miss'])}</b> {f(v['miss']) if v['miss'] else ''}</td></tr>"
css='@page{size:A4 landscape;margin:9mm}body{font:8pt/1.25 Archivo,sans-serif;color:#1A1614}h1{font-size:15pt;margin:0}p{margin:1mm 0 2.5mm;font-size:9.2pt}table{border-collapse:collapse;width:100%}th,td{border:.6pt solid #C9BFAE;padding:1mm 1.3mm;vertical-align:top;text-align:left}th{background:#F5EDDD;width:9%}small{display:block;font-weight:400}thead th{background:#1A1614;color:#F6C96A}td:nth-child(2),td:nth-child(3){width:13%}tr{break-inside:avoid}.g th,.g td{border-top:1.6pt solid #1A1614}'
H=f'<style>{fonts}</style><style>{css}</style><h1>If the full plan went on the site in January</h1><p>Classes are at the end of week 14. These are the lessons they would do a second time, and the lessons they would never see.</p><table><thead><tr><th>Grade</th><th>Site, end of week 14</th><th>Plan, end of week 14</th><th>Would repeat after week 14</th><th>Would miss (the plan has them before week 15)</th></tr></thead>{r}</table>'
o='/mnt/project-files/audit-3-fixes/january-change.pdf'; weasyprint.HTML(string=H).write_pdf(o); d=pymupdf.open(o); print(len(d)); d[0].get_pixmap(dpi=80).save('change.png')
