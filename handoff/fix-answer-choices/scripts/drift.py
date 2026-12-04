"""compare every items.json item on the worktree with main, matched by (folder, version, form, source lesson, problem,
occurrence); report non-target items whose fields changed (image path and n/id ignored)."""
import json, glob, subprocess, sys, os
sys.path.insert(0, 'lessons/_kit')
from tests import choice_fixes as CF
targets = set(CF.FIXES) | set(CF.SPLITS)
IGN = {'image', 'n', 'id'}
def load(txt):
    d = json.loads(txt); out = {}
    for vk, v in d.get('versions', {}).items():
        for fk, f in v['forms'].items():
            seen = {}
            for it in f['items']:
                s = it.get('source_lesson') or {}
                k = (s.get('id'), s.get('problem'))
                seen[k] = seen.get(k, 0) + 1
                out[(vk, fk, k, seen[k])] = it
    return d, out
bad = 0; renum = []
for p in sorted(glob.glob('lessons/tests/*/items.json')):
    if subprocess.run(['git', 'diff', '--quiet', 'old-github/main', '--', p]).returncode == 0: continue
    old = subprocess.run(['git', 'show', f'old-github/main:{p}'], capture_output=True, text=True).stdout
    d0, a = load(old); d1, b = load(open(p).read())
    for k in sorted(set(a) | set(b), key=str):
        if k[2] in targets: continue
        x, y = a.get(k), b.get(k)
        if x is None or y is None: print('MISSING', p, k); bad += 1; continue
        if x['id'] != y['id']: renum.append((x['id'], y['id']))
        dx = {f for f in set(x) | set(y) if f not in IGN and x.get(f) != y.get(f)}
        if dx: print('CHANGED', p, k, x['id'], sorted(dx)); bad += 1
        if not str(y.get('image', '')).startswith('/lessons/tests/') or '/paper/' not in str(y.get('image')): print('IMG', p, y['id'], y.get('image'))
    # top-level fields other than versions
    for f in set(d0) | set(d1):
        if f != 'versions' and d0.get(f) != d1.get(f): print('TOP', p, f)
    for vk in d0.get('versions', {}):
        v0, v1 = d0['versions'][vk], d1['versions'][vk]
        for f in v0:
            if f not in ('forms', 'gate') and v0[f] != v1.get(f): print('VER', p, vk, f)
print('non-target changes:', bad)
print('renumbered ids:', len(renum))
if '-r' in sys.argv:
    for r in renum: print('  ', r[0], '->', r[1])
