"""The 2 lessons that the Intervention pathway audit found missing (Tim's yes, 23 Dec): put them on the site data and in
the pathway. Safe to run again: it only inserts its own steps.

    python3 lessons/_kit/patch_site_audit_gaps.py          # index.html, handoff/scripts/pacing.json, schedule.json, intervention/*.json
    python3 lessons/_kit/patch_site_audit_gaps.py --dry    # prints what would change, writes nothing

  G1  Compare lengths with a string (1.MD.A.1): straight after Order lengths and heights, every pacing that teaches it.
  G4  Sort shapes by lines and angles (4.G.A.2): straight after Regular and irregular polygons, every pacing that teaches it.
Units tab (CURRICULUM) and CCSS map (CCSSMAP): after the same lesson. Intervention: on the Short path, after the same lesson
(short_path.json, then intervention/install_short_path.py puts it in pathways.json).
Then run patch_site_lessons.py (READY links) and publish.py --write."""
import base64, gzip, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from patch_site_area_div import PJ, ROOT, SITE, TRACKS, T, step

NOTE = 'Awsaj-authored lesson · custom CCSS lesson, built in the lesson kit.'
IV = os.path.join(ROOT, 'lessons', 'intervention')
# title, grade, CCSS, the lesson it goes after, unit domain, unit name, slug, slug it goes after, strand, why (Short path), pathway unit
NEW = [dict(g='G1', n='Compare lengths with a string', c='1.MD.A.1', after='Order lengths and heights', d='MD', u='Length and Height',
            slug='g1-compare-lengths-with-a-string', aslug='g1-order-lengths-and-heights', strand='measurement', unit='G1.MD.2',
            why='1.MD.A.1 asks to compare 2 things with a third one', id='G1_Compare_lengths_with_a_string'),
       dict(g='G4', n='Sort shapes by lines and angles', c='4.G.A.2', after='Regular and irregular polygons', d='G', u='Shape',
            slug='g4-sort-shapes-by-lines-and-angles', aslug='g4-regular-and-irregular-polygons', strand='geometry', unit='G4.G.1',
            why='4.G.A.2 asks to sort by parallel sides and right angles', id='G4_Sort_shapes_by_lines_and_angles')]


def patch_pacing(P, log):
    for x in NEW:
        for tr in TRACKS:
            W = P['grades'][x['g']]['weeks']
            if any(s.get('n') == x['n'] for w in W for s in ((T(w, tr) or {}).get('st') or [])): continue
            for w in W:
                st = (T(w, tr) or {}).get('st') or []
                i = next((k for k, s in enumerate(st) if s.get('n') == x['after'] and not s.get('rv')), None)
                if i is None: continue
                st.insert(i + 1, step(x['n'], st[i].get('b'), x['c'], st[i].get('p', 1)))
                log.append(f"{x['g']} {w['wk']} {tr}: + {x['n']}"); break


def patch_units(C, log):
    for x in NEW:
        dm = next(d for d in C['grades'][x['g']]['domains'] if d['code'] == x['d'])
        S = next(u for u in dm['coreUnits'] if u['name'] == x['u'] and any(s['title'] == x['after'] for s in u['steps']))['steps']
        if any(s['title'] == x['n'] for s in S): continue
        i = next(k for k, s in enumerate(S) if s['title'] == x['after'])
        S.insert(i + 1, {'num': max(int(s['num']) for s in S) + 1, 'title': x['n'], 'ccss': [x['c']], 'note': NOTE, 'flag': 'committee'})
        log.append(f"Units: {x['g']} {x['u']} + {x['n']}")


def patch_map(M, log):
    for x in NEW:
        for dm in M['grades'][x['g']]['domains']:
            for r in dm['rows']:
                if r['c'] != x['c'] or any(l['t'] == x['n'] for l in r['ls']): continue
                i = next((k for k, l in enumerate(r['ls']) if l['t'] == x['after'] and l['g'] == x['g']), len(r['ls']) - 1)
                r['ls'].insert(i + 1, {'g': x['g'], 't': x['n'], 'f': 'committee'}); log.append(f"CCSS map: {x['c']} + {x['n']}")


def dump(p, d, **k):
    with open(p, 'w', encoding='utf-8') as f: json.dump(d, f, ensure_ascii=False, **k)


def patch_pathway(log, dry):
    sp, pp = os.path.join(IV, 'short_path.json'), os.path.join(IV, 'pathways.json')
    raw_s, raw_p = open(sp, encoding='utf-8').read(), open(pp, encoding='utf-8').read()
    S, D = json.loads(raw_s), json.loads(raw_p); ch = False
    for x in NEW:
        L = S[x['strand']][x['g']]
        if not any(e['slug'] == x['slug'] for e in L):
            L.insert(next(k for k, e in enumerate(L) if e['slug'] == x['aslug']) + 1, {'slug': x['slug'], 'why': x['why']}); ch = True
        st = next(s for s in D['strands'] if s['id'] == x['strand'])
        for r in st['rungs']:
            if any(q['step'] == x['slug'] for q in r['steps']): break
            i = next((k for k, q in enumerate(r['steps']) if q['step'] == x['aslug']), None)
            if i is None: continue
            a = r['steps'][i]
            r['steps'].insert(i + 1, dict(step=x['slug'], kind='core', title=x['n'], critical=False, ccss=x['c'], unit=x['unit'], unit_name=x['u'],
                                          pacings=['essential', 'priority', 'standard'], requires=[x['aslug']],
                                          chain=list(a.get('chain') or []), built=True, lessons=[x['id']], short=True))
            log.append(f"Pathway: {x['strand']} {r['grade']} + {x['n']}"); ch = True; break
    if ch and not dry:
        ind = lambda t: len(re.match(r'\{\n( *)', t).group(1)) if t.startswith('{\n') else None
        for p, d, raw in ((sp, S, raw_s), (pp, D, raw_p)):
            with open(p, 'w', encoding='utf-8') as f: f.write(json.dumps(d, ensure_ascii=False, indent=ind(raw)) + ('\n' if raw.endswith('\n') else ''))
        subprocess.run([sys.executable, os.path.join(IV, 'install_short_path.py')], check=True)


def main():
    dry, log, log2 = '--dry' in sys.argv, [], []
    s = open(SITE, encoding='utf-8').read()
    m = re.search(r'(<script id="__data"[^>]*>)(.*?)(</script>)', s, re.S)
    D = json.loads(gzip.decompress(base64.b64decode(m.group(2).strip())))
    patch_pacing(D['PACING'], log); patch_units(D['CURRICULUM'], log); patch_map(D['CCSSMAP'], log)
    P = json.load(open(PJ, encoding='utf-8')); patch_pacing(P, log2)
    if log and not dry:
        blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
        with open(SITE, 'w', encoding='utf-8') as f: f.write(s[:m.start(2)] + blob + s[m.end(2):])
    if log2 and not dry:
        dump(PJ, P)
        import spaced
        dump(spaced.SCHEDULE, spaced.build_schedule(PJ), indent=0)
    patch_pathway(log, dry)
    print('\n'.join(log) or 'site and pathway: no change'); print('pacing.json:', '; '.join(log2) or 'no change')


if __name__ == '__main__':
    main()
