"""home/hw_index.json: each lesson's homework paper (Core), from lessons/papers/<slug>/parts.json, so the lesson rows'
HW button needs no request per lesson (and no 404 for lessons without papers). Run after papers change:
    python3 home/build_hw_index.py"""
import glob, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = {}
for f in sorted(glob.glob(os.path.join(ROOT, 'lessons', 'papers', '*', 'parts.json'))):
    try: pj = json.load(open(f, encoding='utf-8'))
    except Exception: continue
    for pt in pj.get('parts') or []:
        src = (pt.get('levels') or {}).get('core') if pt.get('key') == 'homework' else None
        if src and os.path.exists(os.path.join(ROOT, src)): out[os.path.basename(os.path.dirname(f))] = src
json.dump({'about': 'Built by home/build_hw_index.py from lessons/papers/*/parts.json: lesson folder -> homework paper (Core).', 'hw': out},
          open(os.path.join(ROOT, 'home', 'hw_index.json'), 'w'), indent=0)
print(len(out), 'lessons with homework')
