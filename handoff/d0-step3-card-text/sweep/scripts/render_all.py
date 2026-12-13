"""render every slide that has a K-3 card; player CSS parsed once. usage: render_all.py WORKER NWORKERS"""
import sys, re, os, json, subprocess, weasyprint
W, N = int(sys.argv[1]), int(sys.argv[2])
root = '/home/claude/awsajacademymath'; out = '/tmp/s3/allpng'
need = {}
for l in open('/tmp/s3/cards_now.jsonl'):
    r = json.loads(l); need.setdefault(r['slug'], set()).add(r['slide'])
P = root + '/lessons/player/'
css = [weasyprint.CSS(filename=P + f) for f in ('player.css', 'tools.css', 'tools3d.css', 'toolscol.css', 'nav.css')]
css.append(weasyprint.CSS(string='@page{size:1280px 720px;margin:0} body{margin:0} .answer{display:none!important}'))
tmp = f'/tmp/s3/sweep/tmp_{W}.pdf'
for slug in sorted(need)[W::N]:
    p = os.path.join(root, 'lessons', slug, 'index.html'); t = open(p, encoding='utf-8').read()
    secs = re.findall(r'<section data-sec="[^"]*">.*?</section>', t, re.S)
    inline = ''.join(re.findall(r'<style.*?</style>', t.split('<body', 1)[0], re.S))
    for i in sorted(need[slug]):
        png = f'{out}/{slug}_s{i}.png'
        if i >= len(secs) or os.path.exists(png): continue
        s = secs[i].replace('<section ', '<section class="present" style="display:block;position:relative;width:1280px;height:720px;overflow:hidden;background:#fff" ', 1)
        s = re.sub(r'<div class="answer"[^>]*>.*?</div>', '', s, flags=re.S)
        try:
            doc = weasyprint.HTML(string='<html><head>' + inline + '</head><body>' + s + '</body></html>', base_url=p).render(stylesheets=css)
            doc.copy(doc.pages[:1]).write_pdf(tmp)
            subprocess.run(['pdftoppm', '-png', '-r', '60', '-singlefile', tmp, png[:-4]], check=True)
        except Exception as e: print('ERR', slug, i, e, flush=True)
    print('done', slug, flush=True)
