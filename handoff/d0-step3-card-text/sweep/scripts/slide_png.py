"""render one slide of a lesson to PNG (approximate: weasyprint, no JS). usage: slide_png.py ROOT SLUG IDX OUT.png"""
import sys, re, os, weasyprint, subprocess
root, slug, idx, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
p = os.path.join(root, 'lessons', slug, 'index.html'); t = open(p, encoding='utf-8').read()
head = t.split('<body', 1)[0]
head = re.sub(r'<script.*?</script>', '', head, flags=re.S)
secs = re.findall(r'<section data-sec="[^"]*">.*?</section>', t, re.S)
s = secs[idx].replace('<section ', '<section class="present" style="display:block;position:relative;width:1280px;height:720px;overflow:hidden;background:#fff" ', 1)
s = re.sub(r'<div class="answer"[^>]*>.*?</div>', '', s, flags=re.S)
html = head + '<style>@page{size:1280px 720px;margin:0} body{margin:0} .answer{display:none!important}</style></head><body>' + s + '</body></html>'
pdf = out[:-4] + '.pdf'
weasyprint.HTML(string=html, base_url=p).write_pdf(pdf)
subprocess.run(['pdftoppm', '-png', '-r', '60', '-singlefile', pdf, out[:-4]], check=True); os.remove(pdf)
