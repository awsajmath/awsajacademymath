"""python3 run.py --redo slug.e slug.y2 ...: these problems again, from their changed data.
python3 run.py [slug ...]: build.py over the lessons, one process a grade (the Materials files are one a grade)"""
import collections, gzip, json, os, sys
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.dirname(HERE)]
import build as BU

LES = BU.LES


def grade(g, slugs, redo=None):
    import extra_new as XN, materials_problems as MP
    import lessons as LS
    by = BU.by_folder(LS.LESSONS, slugs); D = BU.data(); f = os.path.join(MP.OUT, g + '.json')
    M = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {'lessons': {}}
    out = {'marks': {}, 'fit': []}; done, bad = {}, []

    def near(s):
        e = M['lessons'].get(s, {}).get('problems', {}); return [v for q, v in e.items() if q.startswith('You Do') or q[:1].isdigit()] or list(e.values())
    def room(s, at):                                               # a new slide `at`: guide3 on disk, and the Materials lines here
        def g3(d):
            for e in d['slides']: e['n'] += 1 if e['n'] >= at else 0
            d['slides'] = sorted(d['slides'] + [{'n': at, 'say': '', 'ask': '', 'look_for': {'right': '', 'mistake': ''}}], key=lambda e: e['n'])
        XN.edit_json(os.path.join(LES, 'guide3', s + '.json'), g3)
        e = M['lessons'].get(s)
        if not e: return
        import re
        new = lambda q: re.sub(r'\(slide (\d+)\)', lambda x: f'(slide {int(x[1]) + (int(x[1]) >= at)})', q)
        e['problems'] = {new(q): v for q, v in e['problems'].items()}
        for k in ('none', 'guessed'):
            if k in e: e[k] = [new(q) for q in e[k]]
    def materials(s, new):
        e = M['lessons'].get(s)
        if not e: return
        for n, v in new.items():
            q = f'You Do (slide {n})'; e['problems'][q] = v
            for k in ('none', 'guessed'):
                if k in e: e[k] = [x for x in e[k] if x != q]
    out.update(near=near, room=room, materials=materials)
    for s in slugs:
        L = by.get(s)
        if L is None: bad.append((s, 'not in the def files')); continue
        try: r = BU.apply(s, D[s], L, out, redo and redo[s])
        except Exception as e:
            bad.append((s, f'{type(e).__name__}: {e}'))
            if os.environ.get('TRACE'): raise
            continue
        if r: done[s] = r
    if done and os.path.exists(f): open(f, 'w', encoding='utf-8').write(json.dumps(M, ensure_ascii=False, separators=(',', ':')) + '\n')
    for x in out.get('no_paper', []): print('  only on a slide:', *x)
    return done, bad, out['marks'], out['fit'], out.get('ready', {})


def main(only, redo=()):
    D = BU.data(); by = collections.defaultdict(list)
    for s in sorted(D):
        if s in {x.rsplit('.', 1)[0] for x in redo} if redo else not only or s in only: by[s.split('-')[0]].append(s)
    A = json.load(open(BU.APPLIED, encoding='utf-8')) if os.path.exists(BU.APPLIED) else {}; marks, fit = {}, []
    ready = json.loads(gzip.decompress(open(BU.READY, 'rb').read())) if os.path.exists(BU.READY) else {}
    again = {}
    for x in redo: s, k = x.rsplit('.', 1); again.setdefault(s, {})[k] = A.get(s, {}).get(k, {}).get('q') or D[s][k]['q']
    with ProcessPoolExecutor(min(4, os.cpu_count() or 1)) as ex:
        for g, (done, bad, m, f, r) in zip(by, ex.map(grade, by, by.values(), [again or None] * len(by))):
            for s, v in done.items(): A[s] = dict(A.get(s, {}), **v) if redo else v
            for s, v in r.items(): ready[s] = sorted([x for x in ready.get(s, []) if x[0] not in {y[0] for y in v}] * bool(redo) + v, key=lambda x: int(x[0][6:]))
            marks.update(m); fit += f; print(g, len(done), 'lessons written')
            for x in bad: print('  NOT DONE', *x)
    json.dump(dict(sorted(A.items())), open(BU.APPLIED, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    open(BU.READY, 'wb').write(gzip.compress(json.dumps(dict(sorted(ready.items())), ensure_ascii=False).encode(), mtime=0))
    for name, v in (('marks', marks), ('fit', fit)): json.dump(v, open(os.path.join('/tmp', f'lc_{name}.json'), 'w'), ensure_ascii=False)


if __name__ == '__main__': a = [a for a in sys.argv[1:] if a[0] != '-']; main(*(([], a) if '--redo' in sys.argv else (a,)))
