"""Run from lessons/_kit. Lists warm slide texts used by 2+ lessons per grade."""
import sys, io, contextlib, collections, inspect
sys.path.insert(0, '.')
err = io.StringIO()
with contextlib.redirect_stderr(err):
    import lessons
for l in err.getvalue().splitlines():
    print('STDERR', l)
src = {}
import os
for f in sorted(os.listdir('defs')):
    if f.endswith('.py') and not f.startswith('_'):
        pass
by = collections.defaultdict(lambda: collections.defaultdict(list))
mods = {}
for name, m in list(sys.modules.items()):
    if name.startswith('defs.') and hasattr(m, 'L'):
        mods[id(m.L)] = name[5:]
TR = set(open('/tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/variety/tracked.txt').read().split())
for L in lessons.LESSONS:
    g = L['grade']
    f = mods.get(id(L), 'lessons.py')
    if f != 'lessons.py' and f not in TR: continue
    if f == 'lessons.py' and g != 'Grade 1' and g != 'Grade 4': continue
    seen = set()
    for i, row in enumerate(L.get('warm', [])):
        for side in ('low', 'high'):
            t = row[side].get('slide', '')
            if (t) in seen: continue
            seen.add(t)
            by[g][t].append((f, i, side, row.get('domain', L.get('warm_domains', ['?']*4)[i] if i < len(L.get('warm_domains', [])) else '?')))
grades = sys.argv[1:] or ['Kindergarten', 'Grade 1', 'Grade 2', 'Grade 3']
for g in grades:
    items = sorted(((t, v) for t, v in by[g].items() if len(v) > 1), key=lambda x: -len(x[1]))
    print(f'== {g}: {len(items)} repeated texts, max {max([len(v) for t,v in items] or [0])}')
    for t, v in items:
        print(f'  [{len(v)}] {t!r}')
        for f, i, s, d in v:
            print(f'       {f} row{i} {s} {d}')
