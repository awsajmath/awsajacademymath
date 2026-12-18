#!/usr/bin/env python3
"""Write the test-days pacing (lessons/_kit/testdays/plan.js, Tim 17 Dec) into the site's PACING and pacing.json.

    node lessons/_kit/testdays/run.js http://localhost:PORT/ /tmp/td.json    # the plan, from the site as it is now
    python3 lessons/_kit/testdays/apply.py /tmp/td.json                       # writes index.html, pacing.json, schedule.json

Only K-G5. Each week keeps its other fields (exam card, events, pills); its st lists and Priority/Essential support days
come from the plan; the domain block weeks (units a..z) and exam cards are recomputed as base_ten_first.py does.
Run it once on a pacing with no test steps (it refuses a pacing that already has them).
"""
import base64, gzip, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import lock_pacing as L                     # noqa: E402
import base_ten_first as B                  # noqa: E402


def apply(P, plan):
    for g, x in plan.items():
        G = P['grades'][g]
        assert not any(s.get('f') == 'test' for w in G['weeks'] for t in (w.get('t') or {}).values() for s in t.get('st', [])), g + ': already has test days'
        new = {w['wk']: w for w in x['weeks']}
        for w in G['weeks']:
            for tr, t in (w.get('t') or {}).items():
                n = (new[w['wk']]['t'] or {}).get(tr)
                if n is None: continue
                t['st'] = n['st']
                if tr != 'standard': t['sup'] = n['sup']
        B.units(P, g); B.exams(P, g)


def main():
    plan = json.load(open(sys.argv[1]))['out']
    text = open(L.SITE, encoding='utf-8').read(); m, D = L.load_site(text)
    apply(D['PACING'], plan)
    Pj = json.load(open(L.PJ, encoding='utf-8'))
    for g in plan: Pj['grades'][g] = json.loads(json.dumps(D['PACING']['grades'][g]))      # the copy follows the site
    blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
    open(L.SITE, 'w', encoding='utf-8').write(text[:m.start(2)] + blob + text[m.end(2):])
    json.dump(Pj, open(L.PJ, 'w', encoding='utf-8'), ensure_ascii=False)
    import spaced
    json.dump(spaced.build_schedule(L.PJ), open(spaced.SCHEDULE, 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
    for g in plan:
        print(g, ' | '.join(f"{u['dom'] or 'E'} {u['a']}-{u['z']}" for u in sorted(D['PACING']['grades'][g]['units'].values(), key=lambda u: u['a'])))


if __name__ == '__main__':
    main()
