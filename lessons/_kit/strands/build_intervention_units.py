#!/usr/bin/env python3
"""Intervention units (HANDOFF_STREAMS section 4.3).

    python3 lessons/_kit/strands/build_intervention_units.py     # writes intervention_units.json

For each grade-level unit U (a Sheet unit in units.json: strand S, length N days at 1x pacing) and each lower grade rung R
of S, the steps to teach at R in N days:
  - N = the number of U's small steps on Standard pacing (1 new step a day); a unit on no pacing uses its step count;
    at least 2 (one intervention step).
  - core steps first (on R's Essential pacing), 2 days per small step (the pacing model), then optional steps while days
    remain;
  - if R's core steps need more than N days, keep the steps nearest the prerequisite chain of U's core steps (fewest
    "requires" edges from U's steps, prereq.json) and list the rest under "next_unit", nearest first.
Taught steps keep the rung's order (prerequisite order). The rungs come from lessons/intervention/build_pathways.py.
Also written: site_units (the site's pacing units, PACING grades[g].units, to the Sheet units they hold) and the strand
test links per strand (paper and key, pre and post; Forms live in the school Drive, so no link). A test file that is not
published yet has ready: false.
Rendered on the unit view of the site (root index.html, "Intervention stream for this unit"), which reads the copy in
lessons/intervention/ (that folder is published to main).
"""
import json, os, sys
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'lessons', 'intervention'))
import strandlib as S
import build_pathways as BP

DAYS_PER_STEP = 2
TEST_DIR = 'lessons/tests'   # Phase 3 output (render_strand_test.py): strand-<slug>/A.pdf (pre), B.pdf (post) and their keys


def tests(slug):
    out = {}
    for t, form in (('pre', 'A'), ('post', 'B')):
        out[t] = {}
        for k, f in (('paper', f'{form}.pdf'), ('key', f'{form}-key.pdf')):
            p = f'{TEST_DIR}/strand-{slug}/{f}'
            out[t][k] = {'href': p, 'ready': os.path.exists(os.path.join(ROOT, p))}
    return out


def main():
    pre = S.jload(os.path.join(HERE, 'prereq.json'))['steps']
    req = {x['step']: x['requires'] for x in pre}
    units = S.units()
    slug_of = {s['name']: s['slug'] for s in units['strands']}
    rungs = BP.build()
    ix = {l['path'].strip('/').split('/')[-1]: l for l in json.load(open(os.path.join(ROOT, 'lessons', 'index.json')))['lessons']}
    ct = S.calendar_tracks()
    title = {x['step']: x['title'] for x in pre}
    out_units = {}
    for u in units['units']:
        uid, g, sslug = u['unit'], u['grade'], u['strand_slug']
        own = [x for x in pre if x['unit'] == uid]
        on_std = [x for x in own if 'standard' in ct.get(g, {}).get(S.norm(x['title']), set())]
        days = max(DAYS_PER_STEP, len(on_std) or len(own))   # at least one intervention step
        core_u = [x['step'] for x in own if 'essential' in ct.get(g, {}).get(S.norm(x['title']), set())] or [x['step'] for x in own]
        # distance from U's core steps down the prerequisite edges
        dist, q = {s: 0 for s in core_u}, deque(core_u)
        while q:
            s = q.popleft()
            for r in req.get(s, []):
                if r not in dist:
                    dist[r] = dist[s] + 1; q.append(r)
        rr = []
        for R in S.GRADES[:S.GN[g]]:
            st = rungs.get((sslug, R)) or []
            if not st:
                continue
            core = [s for s in st if s['kind'] == 'core']
            opt = [s for s in st if s['kind'] == 'optional']
            cap = days // DAYS_PER_STEP
            near = lambda s: (dist.get(s['step'], 99), s['level'])
            if len(core) > cap:
                keep = set(s['step'] for s in sorted(core, key=near)[:cap])
                later = sorted([s for s in core if s['step'] not in keep], key=near) + sorted(opt, key=near)
            else:
                keep = set(s['step'] for s in core) | set(s['step'] for s in sorted(opt, key=near)[:cap - len(core)])
                later = sorted([s for s in opt if s['step'] not in keep], key=near)
            item = lambda s: {'step': s['step'], 'title': s['title'], 'kind': s['kind'],
                              'path': ix[s['step']]['path'] if s['step'] in ix else None}
            taught = [dict(item(s), days=DAYS_PER_STEP) for s in st if s['step'] in keep]
            rr.append({'grade': R, 'days': len(taught) * DAYS_PER_STEP, 'steps': taught,
                       'next_unit': [item(s) for s in later]})
        out_units[uid] = {'grade': g, 'name': u['name'], 'strand': u['strand'], 'strand_slug': sslug, 'weeks': u['weeks'],
                          'days': days, 'steps': [x['step'] for x in own], 'rungs': rr}
    # the site's pacing units -> the Sheet units whose steps they hold (same step list as the site's unit view)
    P = S.site_data()['PACING']['grades']
    by_title = {(x['grade'], S.norm(x['title'])): x['unit'] for x in pre if x['unit']}
    site = {}
    lesson_unit = {}
    for (gg0, t0), uid0 in sorted(by_title.items()):
        gk0 = next((k for k, v in S.GID.items() if v == gg0), gg0)
        lesson_unit.setdefault(gg0, {})[t0] = uid0
    for gk, G in P.items():
        gg = S.GID.get(gk, gk)
        for b, su in (G.get('units') or {}).items():
            seen, cnt = [], {}
            for w in G['weeks']:
                for st in S.track(w, 'standard').get('st', []):
                    if su.get('kind'):
                        inside = S.wk(su['a']) <= S.wk(w['wk']) <= S.wk(su['z']) and (su['kind'] == 'enrich') == (st.get('e') is not None)
                    else:
                        inside = str(st.get('b')) == str(b)
                    uid = by_title.get((st.get('g') or gg, S.norm(st.get('n')))) if inside else None
                    if uid and out_units.get(uid, {}).get('grade') == gg:
                        cnt[uid] = cnt.get(uid, 0) + 1
                        if uid not in seen: seen.append(uid)
            seen.sort(key=lambda x: -cnt[x])   # the Sheet unit holding most of the site unit's lessons first
            if seen:
                site.setdefault(gk, {})[b] = seen
    doc = {
        'about': 'Intervention units (HANDOFF_STREAMS 4.3), built by lessons/_kit/strands/build_intervention_units.py from '
                 'prereq.json, units.json and lessons/intervention/pathways.json: do not hand-edit. For each grade-level unit '
                 '(days = its steps on Standard pacing) and each lower grade rung of its strand: the steps to teach in the same '
                 'number of days, core first at 2 days a step, then optional; overflow under next_unit, nearest the unit\'s '
                 'prerequisite chain first.',
        'days_per_step': DAYS_PER_STEP,
        'strand_tests': {s['slug']: tests(s['slug']) for s in units['strands']},
        'site_units': site,
        # each lesson's Strand Map unit (grade -> normalized title, strandlib.norm -> unit), so the site groups a domain block's
        # lessons by strand (Tim, 30 Nov: domains in teaching order, strands inside)
        'lesson_unit': lesson_unit,
        'units': out_units,
    }
    # the L8 unit map (lock_pacing_tidy.py UNIT, FOLD, RETIRE): lessons from another grade's folder and the lessons the
    # pacing lock added belong to a unit too; prereq.json knows a step's own-grade unit only
    sys.path.insert(0, os.path.join(HERE, '..'))
    import lock_pacing_tidy
    lock_pacing_tidy.patch_built_doc(doc)
    for d in (HERE, os.path.join(ROOT, 'lessons', 'intervention')):   # the site copy: lessons/intervention/ is published to main
        with open(os.path.join(d, 'intervention_units.json'), 'w', encoding='utf-8') as f:
            json.dump(doc, f, ensure_ascii=False, separators=(',', ':'))
            f.write('\n')
    n = sum(len(r['steps']) for u in out_units.values() for r in u['rungs'])
    print(f'{len(out_units)} units, {sum(len(u["rungs"]) for u in out_units.values())} lower rungs, {n} taught steps; '
          f'site units mapped: {sum(len(v) for v in site.values())}')


if __name__ == '__main__':
    main()
