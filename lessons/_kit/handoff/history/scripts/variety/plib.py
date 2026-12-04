D = '/home/claude/awsajacademymath/lessons/_kit/defs/'
LOG = []

def _p(f):
    return f if f.startswith('/') else D + f + '.py'

def sub(f, old, new, n=1):
    p = _p(f); s = open(p).read()
    c = s.count(old)
    assert c == n, (f, old[:80], c)
    s = s.replace(old, new)
    open(p, 'w').write(s)
    LOG.append((f, 'sub', old[:60]))

def row(f, anchor, low=None, high=None):
    """Replace the low and/or high side of the 2-line warm row that holds anchor."""
    p = _p(f); lines = open(p).read().split('\n')
    idx = [i for i, l in enumerate(lines) if anchor in l]
    assert len(idx) == 1, (f, anchor, idx)
    i = idx[0]
    if lines[i].lstrip().startswith('high=dict('):
        i -= 1
    assert lines[i].startswith('        dict(low=dict(') and lines[i].endswith('),'), (f, lines[i])
    assert lines[i + 1].startswith('             high=dict(') and lines[i + 1].endswith(')),'), (f, lines[i + 1])
    if low is not None:
        lines[i] = '        dict(low=dict(' + low + '),'
    if high is not None:
        lines[i + 1] = '             high=dict(' + high + ')),'
    open(p, 'w').write('\n'.join(lines))
    LOG.append((f, 'row', anchor))
