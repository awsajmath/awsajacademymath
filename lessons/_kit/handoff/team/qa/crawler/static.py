import json, os, sys, re
from pypdf import PdfReader
root = sys.argv[1]; out = sys.argv[2]
L = os.path.join(root, 'lessons')
idx = json.load(open(os.path.join(L, 'index.json')))['lessons']
res = {'lessons': {}, 'index_without_folder': [], 'folder_not_in_index': [], 'dupe_ids': [], 'dupe_paths': []}
paths = [e['path'] for e in idx]; ids = [e['id'] for e in idx]
res['dupe_ids'] = sorted({i for i in ids if ids.count(i) > 1}); res['dupe_paths'] = sorted({p for p in paths if paths.count(p) > 1})
folders = sorted(d for d in os.listdir(L) if os.path.isdir(os.path.join(L, d)) and not d.startswith(('_', '.')) and d not in ('player',))
infolder = {p.strip('/').split('/')[-1] for p in paths}
res['folder_not_in_index'] = [f for f in folders if f not in infolder]
for e in idx:
    d = os.path.join(root, e['path']); slug = e['path'].strip('/').split('/')[-1]
    r = {'id': e['id'], 'grade': e.get('grade'), 'title': e.get('title'), 'problems': [], 'pdfpages': {}}
    if not os.path.isdir(d):
        res['index_without_folder'].append(e['path']); r['problems'].append('folder missing'); res['lessons'][slug] = r; continue
    for f in ['index.html', 'sheet.pdf', 'extra.pdf', 'sheet.html', 'extra.html']:
        p = os.path.join(d, f)
        if not os.path.exists(p): r['problems'].append(f'missing {f}')
        elif os.path.getsize(p) == 0: r['problems'].append(f'empty {f}')
        elif f.endswith('.pdf'):
            try: r['pdfpages'][f] = len(PdfReader(p).pages)
            except Exception as ex: r['problems'].append(f'bad pdf {f}: {ex}')
    for k in ('sheet', 'extra'):
        if e.get(k):
            p = os.path.join(root, e[k])
            if not os.path.exists(p): r['problems'].append(f'index.json {k} path missing: {e[k]}')
    if 'extra' not in e and os.path.exists(os.path.join(d, 'extra.pdf')): r['problems'].append('extra.pdf exists but index.json has no "extra" (no Extra Practice button on site)')
    # img refs in index.html
    try:
        h = open(os.path.join(d, 'index.html'), encoding='utf-8').read()
        for m in set(re.findall(r'(?:src|href)="([^"#:]+)"', h)):
            if m.startswith(('http', 'data', 'mailto')): continue
            if not os.path.exists(os.path.normpath(os.path.join(d, m))): r['problems'].append(f'broken ref in index.html: {m}')
        if 'player/nav.js' not in h: r['problems'].append('index.html does not load player/nav.js')
    except FileNotFoundError: pass
    res['lessons'][slug] = r
json.dump(res, open(out, 'w'), indent=1)
print(len(idx), 'entries;', sum(1 for r in res['lessons'].values() if r['problems']), 'with problems;', 'idx w/o folder', len(res['index_without_folder']), 'folder w/o idx', res['folder_not_in_index'], 'dupes', res['dupe_ids'], res['dupe_paths'])
from collections import Counter
print(Counter(re.sub(r': .*', '', p) for r in res['lessons'].values() for p in r['problems']).most_common(20))
