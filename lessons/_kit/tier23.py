"""Tier 2-3 lines (Tim, 11 Dec, D0-2): change the task or teach the prerequisite first; never repeat the concrete steps.
Data: lessons/_kit/tier23/<slug>.json {"slug": ..., "lines": {"<key>": "<line>"}}; keys as in students_say.py.
    python3 lessons/_kit/tier23.py apply [<slug> ...]
    python3 lessons/_kit/tier23.py check [<slug> ...]   every problem has a line; form checks
"""
import glob, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import students_say as S

DATA = os.path.join(S.KIT, 'tier23')


def write_blocks(s, ln):
    parts, last, done = [], 0, 0
    for a, b, blk in S.blocks(s):
        k = S.key(blk)
        if ln.get(k):
            new = html.escape(ln[k], quote=False)
            blk2 = re.sub(r'(<h4>Tier 2-3 access</h4>)<p>(.*?)</p>', lambda m: f'{m.group(1)}<p>{new}</p>', blk, count=1, flags=re.S)
            done += blk2 != blk; blk = blk2
        parts.append(s[last:a]); parts.append(blk); last = b
    parts.append(s[last:])
    return ''.join(parts), done


def apply(slug):
    ln = json.load(open(os.path.join(DATA, slug + '.json'), encoding='utf-8'))['lines']
    p = os.path.join(S.ROOT, 'lessons', slug, 'index.html'); t = open(p, encoding='utf-8').read(); done = 0
    for name in ('guideProblems', 'guideSlides'):
        fl = S.field(t, name)
        if not fl: continue
        j, e, v = fl
        if isinstance(v, list):
            nv = []
            for x in v:
                if isinstance(x, str): x, d = write_blocks(x, ln); done += d
                nv.append(x)
        else:
            nv = {}
            for k, o in v.items():
                o = dict(o)
                if isinstance(o.get('html'), str): o['html'], d = write_blocks(o['html'], ln); done += d
                nv[k] = o
        if nv != v: t = t[:j] + json.dumps(nv, ensure_ascii=False) + t[e:]
    open(p, 'w', encoding='utf-8').write(t)
    return done


def form_errors(t):
    e = []
    if '—' in t: e.append('em dash')
    if re.search(r'\b(swap|regroup|minus|colour|centre|metre|litre)\b', t, re.I): e.append('house word / US spelling')
    if len(t) > 170: e.append('too long (170 characters)')
    if not re.match(r'(Smaller|Fewer|Give the|Choice of|Prerequisite first|Pair it|Pattern first|Exit|Assessment|Partly done|Say it first|Act it out|Point)', t):
        e.append('should start with how the task changes (Smaller:, Fewer:, Give the first step:, Choice of 2:, Prerequisite first:, Pair it:, ...)')
    return e


def check(slugs):
    bad = 0
    for s in slugs:
        f = os.path.join(DATA, s + '.json'); ln = json.load(open(f))['lines'] if os.path.exists(f) else {}
        for pr in S.problems(s):
            v = ln.get(pr['key']); errs = form_errors(v) if v else ['no line']
            if errs: bad += 1; print(f"{s} {pr['key']} s{pr['slides'][0]} {pr['label']}: {'; '.join(errs)}")
    print('problems with a fault:', bad); return bad


if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'check': sys.exit(1 if check(a[1:] or sorted(os.path.basename(f)[:-5] for f in glob.glob(os.path.join(DATA, '*.json')))) else 0)
    if not a or a[0] != 'apply': print(__doc__); sys.exit()
    for s in a[1:] or sorted(os.path.basename(f)[:-5] for f in glob.glob(os.path.join(DATA, '*.json'))):
        print(s, apply(s), 'blocks written')
