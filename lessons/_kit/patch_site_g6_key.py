"""G5 key lessons with G6 content (Tim 11 Dec; slots picked by Ana 13 Dec, option A: each right after the G5 lesson it
builds on). Puts the 3 new lessons on the site data. NOT RUN YET: run it only after PR 66 (pacing lock) merges, then
re-run where_we_are, patch_site_lessons.py, build_lesson_res.js and the warm-up papers. Safe to run again: it only
inserts its own 3 steps.

    python3 lessons/_kit/patch_site_g6_key.py --dry    # prints what would change, writes nothing
    python3 lessons/_kit/patch_site_g6_key.py          # patches index.html and handoff/scripts/pacing.json

Slots (Standard shown; every pacing that teaches the lesson before it, review copies left alone):
  G5 Solve ratio problems with a ratio table (6.RP.A.3a): right after Multiplication as scaling (W14).
  G5 Find a percent of a number with a percent bar (6.RP.A.3c): right after Fractions as division (W17).
  G5 Solve one-step equations with a bar model (6.EE.B.7): right after 1-step function machines (W29).

Units tab and CCSS map: each joins the unit and standard row of the lesson it follows (added after it).
"""
import base64, gzip, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SITE = os.path.join(ROOT, 'index.html')
PJ = os.path.join(HERE, 'handoff', 'scripts', 'pacing.json')
TRACKS = ('standard', 'priority', 'essential')
NOTE = 'Awsaj-authored key lesson · Grade 6 content taught in Grade 5 for struggling learners (built in the lesson kit).'

# (grade, new title, block, CCSS, the lesson it goes AFTER, unit domain, unit name or None = the unit of that lesson)
NEW = [('G5', 'Solve ratio problems with a ratio table', 1, '6.RP.A.3a', 'Multiplication as scaling', None, None),
       ('G5', 'Find a percent of a number with a percent bar', 1, '6.RP.A.3c', 'Fractions as division', None, None),
       ('G5', 'Solve one-step equations with a bar model', 1, '6.EE.B.7', '1-step function machines', None, None)]


def step(n, b, c, p):
    return {'s': 'SUP', 'b': b, 'f': 'committee', 'n': n, 'c': [c], 'p': p}


def T(week, tr):
    t = week['t'].get(tr)
    if t is None and tr == 'essential':
        t = week['t'].get('intervention')
    return t


def patch_pacing(P, log):
    ch = False
    for g, title, b, c, before, _, _ in NEW:
        G = P['grades'][g]
        for tr in TRACKS:
            if any(s.get('n') == title for w in G['weeks'] for s in ((T(w, tr) or {}).get('st') or [])):
                continue
            for w in G['weeks']:
                t = T(w, tr)
                if not t: continue
                lst = t.get('st') or []
                i = next((k for k, s in enumerate(lst) if s.get('n') == before and not s.get('rv')), None)
                if i is None: continue
                lst.insert(i + 1, step(title, lst[i].get('b', b), c, lst[i].get('p', 1)))
                ch = True; log.append(f'{g} {w["wk"]} {tr}: + {title}')
                break
    return ch


def patch_curriculum(C, log):
    ch = False
    for g, title, _, c, after, _, _ in NEW:
        for dm in C['grades'][g]['domains']:
            for u in dm.get('coreUnits', []):
                k = next((i for i, x in enumerate(u['steps']) if x['title'] == after), None)
                if k is None or any(s['title'] == title for s in u['steps']): continue
                s = {'num': max(int(x['num']) for x in u['steps']) + 1, 'title': title, 'ccss': [c], 'note': NOTE, 'flag': 'committee'}
                u['steps'].insert(k + 1, s); ch = True; log.append(f'Units: {g} {u["name"]} + {title}')
    return ch


def patch_ccssmap(M, log):
    """G6 standards have no G5 row: the lesson is listed beside the lesson it follows, wherever that one is listed."""
    ch = False
    for g, title, _, c, after, _, _ in NEW:
        for dm in M['grades'][g]['domains']:
            for r in dm['rows']:
                k = next((i for i, x in enumerate(r['ls']) if x['t'] == after), None)
                if k is None or any(x['t'] == title for x in r['ls']): continue
                r['ls'].insert(k + 1, {'g': g, 't': title, 'f': 'committee'})
                ch = True; log.append(f'CCSS map: {r["c"]} + {title}')
    return ch


def main():
    dry = '--dry' in sys.argv
    s = open(SITE, encoding='utf-8').read()
    m = re.search(r'(<script id="__data"[^>]*>)(.*?)(</script>)', s, re.S)
    D = json.loads(gzip.decompress(base64.b64decode(m.group(2).strip())))
    log = []
    ch = patch_pacing(D['PACING'], log)
    ch |= patch_curriculum(D['CURRICULUM'], log)
    ch |= patch_ccssmap(D['CCSSMAP'], log)
    P = json.load(open(PJ, encoding='utf-8'))
    log2 = []
    pj = patch_pacing(P, log2)
    print('\n'.join(log)); print('pacing.json:', '; '.join(log2) or 'no change')
    if dry: return
    if ch:
        blob = base64.b64encode(gzip.compress(json.dumps(D, ensure_ascii=False, separators=(',', ':')).encode('utf-8'), 9, mtime=0)).decode()
        open(SITE, 'w', encoding='utf-8').write(s[:m.start(2)] + blob + s[m.end(2):])
    if pj:
        json.dump(P, open(PJ, 'w', encoding='utf-8'), ensure_ascii=False)
        sys.path.insert(0, HERE)
        import spaced
        json.dump(spaced.build_schedule(PJ), open(spaced.SCHEDULE, 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
    print(f'site: {"patched" if ch else "no change"}; pacing.json: {"patched" if pj else "no change"}')


if __name__ == '__main__':
    main()
