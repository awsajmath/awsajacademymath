#!/usr/bin/env python3
"""The word files of a lesson written with defs/_facts20.py: the written Steps (steps-write), the Class echo
(students_say), the Tier 2-3 lines (tier23) and the teacher notes of the slides (guide3), all from the lesson's own
problem records, so the numbers always match the slides. Run it after render_site.py.

  python3 lessons/_kit/new_lesson_parts.py G1_Find_the_missing_number_within_20 [--fp fp.json]

--fp: {problem key: fingerprint} read from the live page (AwsajGaps.fp); a picture is only shown when its fingerprint
matches the problem on the slide. Without it the fingerprints already in the file are kept."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); LES = os.path.dirname(HERE)
sys.path[:0] = [HERE, os.path.join(LES, 'guide3')]
SEC = dict(prereq='pre', ido='ido', wedo='wedo', youdo='youdo', exit='exit')


def load(did):
    """only this lesson and the helpers (all 950 defs take half a minute)."""
    real = os.listdir
    os.listdir = lambda p='.': [f for f in real(p) if f.startswith('_') or f[:-3].lower() == did.lower()] if str(p).endswith('defs') else real(p)
    try: import lessons as M
    finally: os.listdir = real
    return next(L for L in M.LESSONS if L['id'] == did)


def main(did, fpf=None):
    L = load(did); R = L['_recs']; W = L['_warm']
    from render_site import slug
    s = slug(L); dump = lambda o, f: json.dump(o, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    FP = json.load(open(fpf)) if fpf else {}
    # written Steps
    f = f'{LES}/steps-write/{s}.json'; old = json.load(open(f)) if os.path.exists(f) else {}
    out = {}
    def put(q, st):
        st = dict(st); pics = st.pop('pics', None)
        if pics:
            fp = FP.get(q) or (old.get(q, {}).get('pic') or {}).get('fp', '')
            st['pic'] = {'fp': fp, 'first': True, **({'make': pics['make']} if pics.get('make') else {}), 'see': pics['see'], **({'w': pics['w']} if 'w' in pics else {})}
            if 'keep' in pics: st['keep'] = pics['keep']
        out[q] = st
    for i, st in enumerate(W['steps']): put(f'warm-{i}', st)
    for sec, k in SEC.items():
        for i, r in enumerate(R[sec]): put(f'{k}-{i}', r['steps'])
    dump(out, f)
    # Class echo and Tier 2-3: the key of a problem comes from its page; its first sentence says which problem it is
    lines = [json.loads(x) for x in subprocess.run([sys.executable, f'{HERE}/students_say.py', 'dump', s], capture_output=True, text=True).stdout.splitlines()]
    by = {}
    norm = lambda t: re.sub(r'\W+', '', re.sub(r'<[^>]+>', '', t)).lower()
    for w, e, t in zip(L['warm4'], W['echo'], W['tier']): by[norm(re.search(r'<h4>Introduce</h4><p>(.*?)</p>', str(w['guide'])).group(1))] = (e, t, None)
    lg = norm(re.search(r'<h4>Introduce</h4><p>(.*?)</p>', str(L['learn_guide'])).group(1)); by[lg] = (L['_learn']['echo'], L['_learn']['tier'], 'learn')
    for sec in SEC:
        for r in R[sec]:
            k = norm(r['note']['intro']); assert k not in by, ('2 problems with the same first sentence', r['note']['intro']); by[k] = (r['echo'], r['tier'], r)
    sc, tr, at = {}, {}, {}
    for pr in lines:
        e, t, r = by.pop(norm(pr['intro'])); sc[pr['key']], tr[pr['key']] = e, t
        if isinstance(r, dict): at[pr['slides'][0]] = r
    assert not by, by
    dump({'slug': s, 'scripts': sc}, f'{HERE}/students_say/{s}.json'); dump({'slug': s, 'lines': tr}, f'{HERE}/tier23/{s}.json')
    # teacher notes of the slides
    import check_guide3 as CG
    G = L['_g3']; sl = CG.read_slides(s); notes = []
    for n, x in enumerate(sl, 1):
        ans = ' · '.join(f'{a}: {b}' for a, b in x['answers']) if len(x['answers']) > 1 else None
        nm = x.get('title') or x.get('name') or ''
        if n == 1: a = G['title']
        elif n == 2: a = (*G['warm'][:2], ans, G['warm'][2])
        elif n == 3: a = (*G['warmcheck'][:2], ans, G['warmcheck'][2])
        elif n == 4:
            import where_we_are_html as WW
            try: g = WW.slide(s)['g3']
            except Exception: g = dict(say='Look at where we are in the unit.', ask='What did we learn last lesson?', look_for=dict(right='Names the last lesson.', mistake='Names today’s lesson, not last lesson.'))
            notes.append({'n': n, **g}); continue
        elif n == 5: a = (*G['pre'][:2], ans, G['pre'][2])
        elif n == 6: a = (*G['precheck'][:2], ans, G['precheck'][2])
        elif n == 7: a = G['learn']
        elif n in at:
            r = at[n]; a = (*r['g3'][:2], r['g3'][2] or r['prob']['a'], r['g3'][3])
        else: a = (*G['youcheck'][:2], ans, G['youcheck'][2])
        right = a[2] or ''
        notes.append({'n': n, 'say': a[0], 'ask': a[1], 'look_for': {'right': right, 'mistake': a[3]}})
    dump({'slug': s, 'slides': notes}, f'{LES}/guide3/{s}.json')
    for t in ('students_say', 'tier23'): print(subprocess.run([sys.executable, f'{HERE}/{t}.py', 'apply', s], capture_output=True, text=True).stdout.strip()[-200:])
    print(s, len(out), 'steps', len(sc), 'echoes', len(notes), 'slide notes')


if __name__ == '__main__':
    a = sys.argv[1:]; fp = None
    if '--fp' in a: i = a.index('--fp'); fp = a[i + 1]; del a[i:i + 2]
    for d in a: main(d, fp)
