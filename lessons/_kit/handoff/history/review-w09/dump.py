import sys, html
sys.path.insert(0, '.')
from lessons import LESSONS
out = sys.argv[1]
for L in LESSONS:
    if L['id'] not in sys.argv[2:]: continue
    h = ['<html><head><meta charset="utf-8"><style>body{font-family:DejaVu Sans;font-size:11pt} .p{border:1px solid #aaa;margin:6px;padding:6px;page-break-inside:avoid} svg{max-width:100%;height:auto} .a{color:#b00}</style></head><body>']
    h.append(f"<h2>{L['id']}</h2>")
    def emit(k, i, p):
        h.append(f'<div class="p"><b>{k}[{i}]</b> {"★"*p.get("stars",0)} {p.get("prompt","")} {p.get("q","")}<div>{p.get("svg","")}</div><div>{p.get("work","")}</div><div class="a">A: {html.escape(str(p.get("a","")))}</div></div>')
    for i, w in enumerate(L['warm']):
        emit('warm.low', i, w['low']); emit('warm.high', i, w['high'])
    for k in ('prereq', 'ido', 'wedo', 'youdo', 'exit'):
        for i, p in enumerate(L[k]): emit(k, i, p)
    it = L['intro']; h.append(f'<div class="p"><b>intro</b>{it.get("svg","")}{it.get("img","")}</div>')
    h.append('</body></html>')
    open(f"{out}/{L['id']}.html", 'w').write('\n'.join(h))
