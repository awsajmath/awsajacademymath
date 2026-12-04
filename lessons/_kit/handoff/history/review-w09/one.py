import sys
sys.path.insert(0, '.')
from lessons import LESSONS
import weasyprint, subprocess
lid, out = sys.argv[1], sys.argv[2]
L = [l for l in LESSONS if l['id'] == lid][0]
parts = []
for spec in sys.argv[3:]:
    k, i = spec.split(':')
    p = L['intro'] if k == 'intro' else L[k][int(i)]
    parts.append(f'<div style="border:1px solid #999;margin:4px;padding:4px"><b>{spec}</b> {p.get("prompt","")}{p.get("q","")}<br>{p.get("svg","")}<div>{p.get("work","")}</div></div>')
weasyprint.HTML(string='<html><body style="font-family:DejaVu Sans">' + ''.join(parts) + '</body></html>').write_pdf(out + '.pdf')
subprocess.run(['pdftoppm', '-r', '90', '-png', '-singlefile', out + '.pdf', out])
