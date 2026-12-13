"""Area model division lessons (Tim, 12 Dec): put the 2 new lessons on the site data. Safe to run again, and safe to
run after patch_site_build3.py (L8, PR 66): it only inserts its own 2 steps.

    python3 lessons/_kit/patch_site_area_div.py          # patches index.html and handoff/scripts/pacing.json
    python3 lessons/_kit/patch_site_area_div.py --dry    # prints what would change, writes nothing

Slots (CCSS pacing; mockups /mnt/project-files/large/area-division/mockups/):
  G4  Divide with an area model (4.NBT.B.6): week 7, the first division lesson, just before Short division, every pacing
      that teaches Short division (review copies are left alone).
  G5  Divide by a 2-digit number with an area model (5.NBT.B.6): week 4, after Division using factors, just before
      Introduction to long division, every pacing that teaches it.
Units tab (CURRICULUM): each joins its NBT unit as an Awsaj-authored (committee) step, before the same lesson.
CCSS map (CCSSMAP): each is listed under its standard, before the same lesson. Same calendar edits to
handoff/scripts/pacing.json; schedule.json rebuilt.
"""
import base64, gzip, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SITE = os.path.join(ROOT, 'index.html')
PJ = os.path.join(HERE, 'handoff', 'scripts', 'pacing.json')
TRACKS = ('standard', 'priority', 'essential')
NOTE = 'Awsaj-authored lesson · area model division (custom CCSS lesson, built in the lesson kit).'

# (grade, new title, block, CCSS, the lesson it goes before, unit domain, unit name)
NEW = [('G4', 'Divide with an area model', 5, '4.NBT.B.6', 'Short division', 'NBT', 'Multiplication and Division B'),
       ('G5', 'Divide by a 2-digit number with an area model', 2, '5.NBT.B.6', 'Introduction to long division', 'NBT', 'Four Operations')]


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
                lst.insert(i, step(title, b, c, lst[i].get('p', 1)))
                ch = True; log.append(f'{g} {w["wk"]} {tr}: + {title}')
                break
    return ch


def patch_curriculum(C, log):
    ch = False
    for g, title, _, c, before, code, uname in NEW:
        dm = next(d for d in C['grades'][g]['domains'] if d['code'] == code)
        u = next(x for x in dm['coreUnits'] if x['name'] == uname)
        if any(s['title'] == title for s in u['steps']): continue
        s = {'num': max(int(x['num']) for x in u['steps']) + 1, 'title': title, 'ccss': [c], 'note': NOTE, 'flag': 'committee'}
        i = next((k for k, x in enumerate(u['steps']) if x['title'] == before), len(u['steps']))
        u['steps'].insert(i, s); ch = True; log.append(f'Units: {g} {uname} + {title}')
    return ch


def patch_ccssmap(M, log):
    ch = False
    for g, title, _, c, before, _, _ in NEW:
        for dm in M['grades'][g]['domains']:
            for r in dm['rows']:
                if r['c'] != c or any(x['t'] == title for x in r['ls']): continue
                k = next((i for i, x in enumerate(r['ls']) if x['t'] == before), len(r['ls']))
                r['ls'].insert(k, {'g': g, 't': title, 'f': 'committee'})
                ch = True; log.append(f'CCSS map: {c} + {title}')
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
