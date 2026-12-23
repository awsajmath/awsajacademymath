"""Data for the Short lesson (lessons/player/short.js, Tim 12 Dec): two small JSON files the player fetches.

    python3 -I lessons/_kit/short_data.py          # writes both files
    python3 -I lessons/_kit/short_data.py --check  # report only

1. lessons/player/shortprev.json: the lesson before each lesson, for "yesterday's practice" (the review part runs the
   previous lesson's You Do problems, a day late).
     {"Standard": {slug: prev}, "Priority": {...}, "Essential": {...}, "pathway": {slug: prev}}
   Pacings: home/sequence.json, each pace in its own order, the neighbour in the same grade (as the "Where we are"
   slide, lessons/_kit/where_we_are_html.py). Pathway: lessons/intervention/pathways.json, the strand's steps rung by
   rung (PK to G5), the step before with a built lesson. Only lessons with a lessons/<slug>/index.html.
2. lessons/player/ladders.json: {slug: [rung slugs, lowest grade first]} from the L8 prerequisite maps
   (/mnt/project-files/large/L8/maps/<strand>.json, "ladder" of each lesson; or --maps DIR). The "Get ready" review
   (options B and C) takes 1 or 2 problems from the rung 2 grades below the lesson.
3. lessons/_kit/assistant/index.json: {"slugs": [...]} the lessons with a key skill / why file,
   lessons/_kit/assistant/<slug>.json {"slug": ..., "lines": {"<problem key, e.g. youdo-3>": "Key skill: ... Why: ..."}}
   (written later; the folded assistant pages show the line under the Class echo lines, nothing when there is none).
"""
import glob
import json
import os
import re
import sys

KIT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.path.join(KIT, '..'))
REPO = os.path.abspath(os.path.join(SITE, '..'))
MAPS = '/mnt/project-files/large/L8/maps'
OUT_PREV = os.path.join(SITE, 'player', 'shortprev.json')
OUT_LAD = os.path.join(SITE, 'player', 'ladders.json')
ASSIST = os.path.join(KIT, 'assistant')


def exists(s): return bool(s) and os.path.exists(os.path.join(SITE, s, 'index.html'))


def slug_of_path(p): return p.split('/')[1] if p and p.startswith('lessons/') else ''


def prev_maps():
    d = json.load(open(os.path.join(REPO, 'home', 'sequence.json'), encoding='utf-8'))
    out = {}
    for pace, P in d['paces'].items():
        seq = [(slug_of_path(d['L'][i['l']][0]), i.get('g', '')) for i in P['items'] if i.get('k') == 'l']
        seq = [(s, g) for s, g in seq if exists(s)]
        m, last = {}, {}
        for s, g in seq:
            if s in m: continue                       # a lesson's first place in the pace
            if last.get(g) and last[g] != s: m[s] = last[g]
            last[g] = s
        out[pace] = m
    # the pathway: lesson ids -> slugs from the lessons' own pages
    ids = {}
    for p in glob.glob(os.path.join(SITE, '*', 'index.html')):
        mm = re.search(r'window\.LESSON = \{"id": "([^"]+)"', open(p, encoding='utf-8').read())
        if mm: ids[mm.group(1)] = os.path.basename(os.path.dirname(p))
    pw = json.load(open(os.path.join(SITE, 'intervention', 'pathways.json'), encoding='utf-8'))
    m = {}
    for st in pw['strands']:
        steps = [x for r in st['rungs'] for x in r['steps'] if x.get('short')]      # the Short path (the default view)
        lastS = None
        for x in steps:
            sl = next((ids[i] for i in (x.get('lessons') or []) if i in ids and exists(ids[i])), None)
            if not sl: continue
            if lastS and sl not in m and lastS != sl: m[sl] = lastS
            lastS = sl
    out['pathway'] = m
    return out


def ladders(maps):
    out = {}
    for f in sorted(glob.glob(os.path.join(maps, '*.json'))):
        d = json.load(open(f, encoding='utf-8'))
        for l in d.get('lessons', []):
            lad = [s for s in (l.get('ladder') or []) if exists(s)]
            if lad and exists(l['slug']): out[l['slug']] = lad
    return dict(sorted(out.items()))


def dump(obj):
    # one entry per line: small diffs when the data changes
    if all(isinstance(v, dict) for v in obj.values()):
        return '{\n' + ',\n'.join(json.dumps(k) + ': {\n' + ',\n'.join(f'  {json.dumps(a)}: {json.dumps(b)}' for a, b in sorted(v.items())) + '\n }' for k, v in obj.items()) + '\n}\n'
    return '{\n' + ',\n'.join(f'{json.dumps(k)}: {json.dumps(v)}' for k, v in obj.items()) + '\n}\n'


def main():
    maps = sys.argv[sys.argv.index('--maps') + 1] if '--maps' in sys.argv else MAPS
    P = prev_maps()
    print('prev:', {k: len(v) for k, v in P.items()})
    if os.path.isdir(maps):
        LAD = ladders(maps)
        print('ladders:', len(LAD))
    else:
        LAD = None
        print('ladders: maps folder not found, ladders.json kept as it is:', maps)
    slugs = sorted(os.path.basename(f)[:-5] for f in glob.glob(os.path.join(ASSIST, '*.json')) if os.path.basename(f) != 'index.json')
    print('assistant key skill files:', len(slugs))
    if '--check' in sys.argv: return
    os.makedirs(ASSIST, exist_ok=True)
    open(os.path.join(ASSIST, 'index.json'), 'w', encoding='utf-8').write(json.dumps({'slugs': slugs}, indent=1) + '\n')
    open(OUT_PREV, 'w', encoding='utf-8').write(dump(P))
    if LAD is not None: open(OUT_LAD, 'w', encoding='utf-8').write(dump(LAD))


if __name__ == '__main__':
    main()
