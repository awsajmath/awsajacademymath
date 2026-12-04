import re, sys
sys.path.insert(0, '.')
from spec import SPEC
D = '/home/claude/awsajacademymath/lessons/_kit/defs/'

def esc(t):  # a Python double-quoted string literal
    assert '"' not in t or True
    return '"' + t.replace('\\', '\\\\').replace('"', '\\"') + '"'

def side(t):
    q, a, sl = t
    assert "'" not in q.replace("o'clock", "") , q
    qq = "f'" + q + "'" if "o'clock" not in q else 'f"' + q.replace('"', "'") + '"'
    return f'dict(q={qq}, a={esc(a)}, slide={esc(sl)})'

for fn, sp in SPEC.items():
    p = D + fn
    src = open(p).read()
    m = re.search(r'(    warm_domains=)\[[^\]]*\](,\n    warm=\[\n)(.*?)(\n    \],\n    prereq=\[)', src, re.S)
    assert m, fn
    lines = m.group(3).split('\n')
    assert len(lines) == 8, (fn, len(lines))
    old = [(lines[2*i], lines[2*i+1]) for i in range(4)]
    for lo, hi in old:
        assert lo.startswith('        dict(low=dict(') and lo.endswith('),'), (fn, lo)
        assert hi.startswith('             high=dict(') and hi.endswith(')),'), (fn, hi)
    new = []
    for row in sp['rows']:
        if isinstance(row, int):
            new += list(old[row]); continue
        if 'keep_low' in row:
            lo = old[row['keep_low']][0]
        else:
            lo = '        dict(low=' + side(row['low']) + ','
        hi = '             high=' + side(row['high']) + '),'
        new += [lo, hi]
    doms = '[' + ', '.join(esc(d) for d in sp['domains']) + ']'
    src = src[:m.start()] + m.group(1) + doms + m.group(2) + '\n'.join(new) + m.group(4) + src[m.end():]
    # guide Rotate line
    src, n = re.subn(r'(4 minutes\. Rotate: )[^.]*(\.</p>)', lambda k: k.group(1) + sp['rotate'] + k.group(2), src)
    assert n == 1, (fn, 'rotate', n)
    src, n = re.subn(r'(L\["warm_guide"\] = _gd\(point="Warm-up is review, not new learning\. Students choose one side\.", tier2=")[^"]*("\))',
                     lambda k: k.group(1) + sp['tier2'] + k.group(2), src)
    assert n == 1, (fn, 'tier2', n)
    open(p, 'w').write(src)
    print('ok', fn)
