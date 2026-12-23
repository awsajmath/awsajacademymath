#!/usr/bin/env python3
"""DOMAIN_TESTS (index.html __data) week = the week of Standard's domain exam step in PACING (18 Dec).

build_unit_map.py reads DOMAIN_TESTS for each unit's domain_exam week, and tests/tracks.py caps a unit test there,
so a stale week leaves a unit with no test. Run after any pacing change, then build_unit_map.py.
"""
import base64, gzip, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import lock_pacing as L                     # noqa: E402
import base_ten_first as B                  # noqa: E402

text = open(L.SITE, encoding='utf-8').read(); m, D = L.load_site(text)
P = D['PACING']; n = 0
for g, lst in D['DOMAIN_TESTS'].items():
    ex = {}
    for w in P['grades'][g]['weeks']:
        for s in (L.T(w, 'standard') or {}).get('st', []):
            if s.get('f') == 'exam': ex[B.dom(g, s)] = w['wk']
    for t in lst:
        wk = ex.get(t['dom'])
        if wk and wk != t['wk']:
            print(g, t['dom'], t['wk'], '->', wk); t['wk'] = wk; n += 1
            q = (P['weekDates'].get(wk) or {}).get('q', 'Q1'); t['sem'] = 'S1' if q in ('Q1', 'Q2') else 'S2'
    lst.sort(key=lambda t: t['wk'])
blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
open(L.SITE, 'w', encoding='utf-8').write(text[:m.start(2)] + blob + text[m.end(2):])
print(n, 'weeks changed')
