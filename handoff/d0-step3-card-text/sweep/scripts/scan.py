"""Scan all K-3 Concrete/visual cards of a checkout -> jsonl. usage: scan.py ROOT OUT"""
import sys, os, re, json, glob, html
ROOT, OUT = sys.argv[1], sys.argv[2]
sys.path.insert(0, '/home/claude/awsajacademymath/lessons/_kit')
import card_text_k3 as c
CARD = re.compile(r'<details class="gsupport">.*?</details>', re.S)
def txt(s): return html.unescape(re.sub(r'<[^>]+>', ' ', s)).strip()
out = open(OUT, 'w')
for p in sorted(glob.glob(os.path.join(ROOT, 'lessons/*/index.html'))):
    slug = p.split('/')[-2]
    m = re.match(r'(k|g1|g2|g3)-', slug)
    if not m: continue
    t = open(p, encoding='utf-8').read()
    f = c.field(t, 'guideSlides')
    if not f: continue
    for si, s in enumerate(f[2]):
        if not isinstance(s, str): continue
        qs = re.split(r'(?=<div class="gq")', s) if '<div class="gq"' in s else [s]
        qn = 0
        for q in qs:
            for card in CARD.findall(q):
                qn += 1
                rec = {'slug': slug, 'grade': m.group(1).upper(), 'slide': si, 'q': qn}
                for name in ('concrete', 'visual'):
                    sp = c.part_span(card, name)
                    rec[name] = [txt(x) for x in c.items(sp[3])] if sp else []
                    rec[name + '_tool'] = sp[4] if sp else None
                tw = re.search(r'<h5>Teacher words</h5><p>(.*?)</p>', card, re.S)
                rec['teacher'] = txt(tw.group(1)) if tw else ''
                intro = re.search(r'<h4>Introduce</h4><p>(.*?)</p>', q, re.S)
                rec['intro'] = txt(intro.group(1)) if intro else ''
                tp = re.search(r'<h4>Teaching point</h4><p>(.*?)</p>', q, re.S)
                rec['point'] = txt(tp.group(1)) if tp else ''
                out.write(json.dumps(rec, ensure_ascii=False) + '\n')
