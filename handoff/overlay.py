# Release 2 fast deploy: live (main) files + release 2's site files, keeping main's list of published lessons.
import os, sys, shutil, subprocess, json
D, R = sys.argv[1], sys.argv[2]          # D: main archive (becomes the deploy copy); R: rel2 archive
main_idx = json.load(open(os.path.join(D, 'lessons/index.json')))['lessons']
live = {l.get('path', '').strip('/').split('/')[-1] or l.get('id') for l in main_idx}
live |= {d for d in os.listdir(os.path.join(D, 'lessons')) if os.path.isdir(os.path.join(D, 'lessons', d))}
copied = skipped = 0; skip_lessons = set()
for root, dirs, files in os.walk(R):
    rel = os.path.relpath(root, R)
    for f in files:
        p = os.path.normpath(os.path.join(rel, f)); parts = p.split(os.sep)
        if p == 'lessons/index.json': continue
        if parts[0] == 'lessons' and len(parts) > 1 and parts[1] == '_kit':
            if not os.path.exists(os.path.join(D, p)): skipped += 1; continue      # only _kit files main already has
        elif parts[0] == 'lessons' and len(parts) > 2:
            d = parts[1]; isles = os.path.exists(os.path.join(R, 'lessons', d, 'sheet.pdf'))
            if isles and d not in live: skip_lessons.add(d); continue               # an unpublished lesson stays off
        elif len(parts) == 1 and not os.path.exists(os.path.join(D, p)) and p not in ('pd-mode.html',):
            skipped += 1; continue                                                   # only root files main already has
        dst = os.path.join(D, p); os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy2(os.path.join(R, p), dst); copied += 1
print('copied', copied, 'skipped _kit/root', skipped, 'unpublished lessons left off', len(skip_lessons))
