#!/usr/bin/env python3
"""Put the reviewed Short path (short_path.json) into pathways.json.

    python3 lessons/intervention/install_short_path.py [--dry]

short_path.json: {strand: {grade: [{slug, why, part?}]}}, in teaching order (Intervention pathway audit, 22 Dec 2026).
Run it after build_pathways.py. It can be run again: the result is the same.
- A lesson on the list is on the Short path (`short`: true) of that strand and grade, in the list's order.
- A lesson listed on another grade of the same strand moves there. A lesson of another strand is copied (it stays in its own strand too).
- Every other lesson stays on the Full path, straight after the lesson it followed before.
- Fractions at Grade 4 and Grade 5: every step says its `part` (fractions, then decimals).
"""
import copy, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
FRAC = 'fractions-decimals-percentages'         # Grade 4 and Grade 5: two walks, Fractions then Decimals and Percents
DEC = re.compile(r'decimal|percent|tenths|hundredths|thousandths|\.NF\.C\.|\.NBT\.|\.RP\.', re.I)
GRADES = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5']
GNAME = {'PK': 'PK4', 'K': 'Kindergarten', 'G1': 'Grade 1', 'G2': 'Grade 2', 'G3': 'Grade 3', 'G4': 'Grade 4', 'G5': 'Grade 5'}


def load(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def install(doc, plan, index):
    where = {}
    for s in doc['strands']:
        for r in s['rungs']:
            for x in r['steps']:
                where.setdefault(x['step'], []).append((s['id'], r['grade'], x))

    def step_for(sid, slug):
        """The step's own record: from this strand, else a copy from another strand, else a new one from the lesson index."""
        own = [x for a, _, x in where.get(slug, []) if a == sid]
        if own:
            return own[0]
        if slug in where:
            return copy.deepcopy(where[slug][0][2])
        l = index[slug]
        return dict(step=slug, kind='core', title=l['title'], critical=False, ccss=l.get('ccss') or '', unit=None, unit_name=None,
                    pacings=[], requires=[], chain=[], built=True, lessons=[l['id']])

    for s in doc['strands']:
        P = plan[s['id']]
        listed = {e['slug'] for g in P.values() for e in g}
        old = {r['grade']: r['steps'] for r in s['rungs']}
        rungs = []
        for g in GRADES:
            new = []
            for e in P.get(g, []):
                x = step_for(s['id'], e['slug'])
                x.pop('short', None)
                x.pop('part', None)
                x['short'] = True
                if e.get('part'):
                    x['part'] = e['part']
                new.append(x)
            prev = None                               # Full path only: after the lesson it followed before
            for x in old.get(g, []):
                if x['step'] not in listed:
                    x.pop('short', None)
                    x.pop('part', None)
                    at = next((i + 1 for i, y in enumerate(new) if y['step'] == prev), 0)
                    new.insert(at, x)
                prev = x['step'] if any(y['step'] == x['step'] for y in new) else prev
            if s['id'] == FRAC and g in ('G4', 'G5'):  # every step has a part, and each part is one unbroken walk
                for x in new:
                    x.setdefault('part', 'decimals' if DEC.search(f"{x['title']} {x.get('ccss') or ''}") else 'fractions')
                new.sort(key=lambda x: x['part'] == 'decimals')
            for i, x in enumerate(new):
                x.pop('level', None)
                x['level'] = i + 1
            if new:
                rungs.append({'grade': g, 'name': GNAME[g], 'steps': new})
        s['rungs'] = rungs
        at = {x['step']: i for i, x in enumerate(x for r in rungs for x in r['steps'])}
        for r in rungs:
            for x in r['steps']:
                if not x['lessons'] and x['step'] in index:     # the lesson was built after build_pathways.py ran
                    x['lessons'], x['built'] = [index[x['step']]['id']], True
                for k, way in (('builds_on', 1), ('needed_for', -1)):   # a link that points the wrong way in the new order goes
                    if k in x:
                        x[k] = [l for l in x[k] if l['strand'] != s['id'] or (l['step'] in at and (at[x['step']] - at[l['step']]) * way > 0)]
    return doc


def main():
    p = os.path.join(HERE, 'pathways.json')
    raw = open(p, encoding='utf-8').read()
    doc = install(json.loads(raw), load(os.path.join(HERE, 'short_path.json')),
                  {l['path'].strip('/').split('/')[-1]: l for l in load(os.path.join(ROOT, 'lessons', 'index.json'))['lessons']})
    for s in doc['strands']:
        print(s['id'], {r['grade']: f"{sum(1 for x in r['steps'] if x.get('short'))} short, {len(r['steps'])} full" for r in s['rungs']})
    if '--dry' not in sys.argv:
        with open(p, 'w', encoding='utf-8') as f:
            json.dump(doc, f, ensure_ascii=False, indent=1 if raw.startswith('{\n "') else None)


if __name__ == '__main__':
    main()
