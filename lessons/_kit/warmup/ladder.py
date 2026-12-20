"""The fluency level ladder (Tim, 4 Dec, "Fluency level switch"): Easier / Same / Harder buttons on a paper swap its
Quick facts row (or homework Facts) for the same number of facts from a lower or higher level. Each press moves one level.

One file per grade: lessons/papers/fluency/<grade>.json (format awsaj-fluency/1, agreed with papers-in-player):
  {"format": "awsaj-fluency/1", "grade": "G2", "weeks_per_level": 2,
   "levels": [{"level": 1, "weeks": [1, 2], "name": "...", "stages": [...],
               "items": [...Core facts...], "items_support": [...Support facts...]}, ...],   18 levels, easiest first
   "lessons": {"<slug>": level}}                     the lesson's own level (what Same returns to)
Each level is the interleaved plan's mix for two school weeks (fluency.year_plan: plus and times facts and the
rotating mental skills), every distinct fact of those weeks, in the papers' Quick facts item shape (render._fact_item).
A paper's level is its lesson's Standard week: level = ceil(week / 2), at most 18.

python3 -m warmup.ladder [grade ...]      writes the files and prints the pool sizes (default: every grade).
"""
import json
import os
import sys

from . import catalog as C
from . import fluency as F
from . import mental as M
from . import render as R

OUT = os.path.join(C.ROOT, 'lessons', 'papers', 'fluency')
WPL, NLEV = 2, 18


def level_of_week(week):
    return max(1, min(NLEV, (int(week) + WPL - 1) // WPL))


CAP = {False: 40, True: 24}                          # facts kept per level (Core, Support): plenty for 6 or 4 without repeats


def _pool(g, support, weeks, tag):
    plan, seen, out = F.year_plan(g, support), set(), []
    for w in weeks:
        for d in range(1, 6):
            for paper in ('warm', 'home'):
                for f in plan[(w, d, paper)]:
                    k = f['key']
                    if k in seen: continue
                    seen.add(k)
                    it = R._fact_item(len(out) + 1, f, f'fluency-{g.lower()}-{tag}', 'f')
                    it['id'] = f'fluency-{g.lower()}-{tag}-{len(out) + 1}'
                    it.pop('steps_detail', None)
                    out.append(it)
    # keep the mix: take facts in turn from each strand (plus, times, mental), in plan order, up to the cap
    by = {}
    for it in out: by.setdefault(it['fluency'].get('strand') or it['fluency']['role'], []).append(it)
    mixed, i = [], 0
    while len(mixed) < min(CAP[support], len(out)):
        for v in by.values():
            if i < len(v) and len(mixed) < CAP[support]: mixed.append(v[i])
        i += 1
    for j, it in enumerate(mixed): it['id'] = f'fluency-{g.lower()}-{tag}-{j + 1}'
    return mixed


def ladder(g):
    levels = []
    for k in range(1, NLEV + 1):
        weeks = list(range(WPL * (k - 1) + 1, WPL * k + 1))
        mid = weeks[0]
        names = [F.current(g, st, mid)['name'] if mid <= F.END else 'spaced review' for st in F.strands(g)]
        ment = [dict(M.SKILLS[g])[s] for w in weeks for s in M.skill_group(g, w)]
        stages = sorted({F.current(g, st, w)['id'] for st in F.strands(g) for w in weeks})
        levels.append(dict(level=k, weeks=weeks, name='; '.join(dict.fromkeys(names + ment)), stages=stages,
                           items=_pool(g, False, weeks, f'l{k}'), items_support=_pool(g, True, weeks, f'l{k}s')))
    lessons = {s: level_of_week(C.row(s)['week']) for s in C.slugs(g)}
    return {'format': 'awsaj-fluency/1', 'grade': g, 'weeks_per_level': WPL,
            'about': 'Fluency level ladder (Tim, 4 Dec): Easier / Same / Harder swap the Quick facts row for facts of a '
                     'lower or higher level. Each level is the interleaved plan of two school weeks. Built by '
                     'lessons/_kit/warmup/ladder.py.',
            'levels': levels, 'lessons': lessons}


def main(argv):
    os.makedirs(OUT, exist_ok=True)
    for g in argv or F.GRADES:
        if os.path.exists(os.path.join(OUT, 'ccss', g + '.json')):   # Common Core ladder (20 Dec): built by build_nf_ccss.py
            print(f'{g}: skipped, its ladder is built by lessons/_kit/build_nf_ccss.py'); continue
        L = ladder(g)
        json.dump(L, open(os.path.join(OUT, f'{g}.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        core = [len(x['items']) for x in L['levels']]; sup = [len(x['items_support']) for x in L['levels']]
        print(f'{g}: {len(L["levels"])} levels; Core pool min {min(core)} max {max(core)}; Support pool min {min(sup)} '
              f'max {max(sup)}; {len(L["lessons"])} lessons; {os.path.getsize(os.path.join(OUT, g + ".json")) // 1024} KB')


if __name__ == '__main__':
    main(sys.argv[1:])
