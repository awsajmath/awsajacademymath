import sys, io, contextlib, re
sys.path.insert(0, '.')
with contextlib.redirect_stderr(io.StringIO()):
    import lessons
mods = {id(m.L): n[5:] for n, m in sys.modules.items() if n.startswith('defs.') and hasattr(m, 'L')}
def desc(svgt):
    out = []
    for m in re.finditer(r'<(circle|rect|polygon|line)([^>]*)/>', svgt):
        t, at = m.groups(); a = dict(re.findall(r'(\w[\w-]*)="([^"]*)"', at))
        if t == 'circle': out.append(f"circle r{a['r']}")
        elif t == 'line': out.append(f"line{int(float(a['x2'])-float(a['x1']))}")
        elif t == 'rect':
            if a.get('fill') == '#9ecbe8': out.append('cube')
            elif a.get('fill') == '#f2c300': out.append(f"pencil{int(float(a['width']))+18}")
            else: out.append(f"rect{a['width']}x{a['height']}")
        elif t == 'polygon':
            if a.get('fill') == '#f4d9a6': continue
            pts = [tuple(map(float, p.split(','))) for p in a['points'].split()]
            xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
            out.append(f"tri{int(max(xs)-min(xs))}x{int(max(ys)-min(ys))}{'v' if ys[0]==ys[1] else ''}")
    # compress cubes into towers
    s = ' '.join(out)
    return s
for L in lessons.LESSONS:
    if L['grade'] != 'Kindergarten': continue
    f = mods.get(id(L))
    for i, r in enumerate(L['warm'][2:4]):
        for sd in ('low', 'high'):
            q = r[sd]['q']; m = re.search(r'<svg.*?</svg>', q, re.S)
            d = desc(m.group(0)) if m else '-'
            if 'cube' in d:
                # tower heights: group rect x
                xs = re.findall(r'<rect x="([\d.]+)"[^>]*fill="#9ecbe8"', m.group(0))
                from collections import Counter; c = Counter(xs); d = 'towers ' + str([c[x] for x in sorted(c, key=float)])
            print(f"{f:40s} {sd:4s} {r[sd]['slide']:48s} | {r[sd]['a']:32s} | {d}")
