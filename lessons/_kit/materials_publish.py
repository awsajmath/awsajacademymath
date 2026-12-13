#!/usr/bin/env python3
"""Copy the M9 materials lists to the served folder, so the kit page works on the live site.

lessons/_kit is not published (publish.py EXCLUDE), so print.html, printables.js and print/*.pdf live in
lessons/materials/. This writes lessons/materials/lists/<grade>.json (pk, k, g1 ... g5): { slug: lesson } with only
the fields print.html uses. One file per grade keeps the published file count low (Cloudflare limit).
materials_build.py runs this at the end; run it by hand after editing lessons/_kit/materials/<slug>.json.

Run:  python3 -I lessons/_kit/materials_publish.py
"""
import glob, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, 'lessons', '_kit', 'materials')
OUT = os.path.join(ROOT, 'lessons', 'materials', 'lists')
KEEP = ('id', 'item', 'amount', 'class_total', 'type', 'print_instead', 'used_in', 'example', 'sources')


def main():
    os.makedirs(OUT, exist_ok=True)
    by = {}
    for p in sorted(glob.glob(os.path.join(SRC, '*.json'))):
        slug = os.path.basename(p)[:-5]
        if slug == 'index':
            continue
        d = json.load(open(p))
        by.setdefault(slug.split('-')[0], {})[slug] = {
            'title': d['title'], 'grade': d['grade'], 'class_size': d['class_size'],
            'materials': [{k: m.get(k) for k in KEEP} for m in d['materials']],
            'printouts': d.get('printouts') or []}
    for g, lessons in sorted(by.items()):
        with open(os.path.join(OUT, g + '.json'), 'w') as f:
            json.dump(lessons, f, ensure_ascii=False, separators=(',', ':'))
    print('wrote', sum(len(v) for v in by.values()), 'lessons in', len(by), 'files to', OUT)


if __name__ == '__main__':
    main()
