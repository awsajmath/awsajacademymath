"""L8 build 3 (Tim, 12 Dec: "Build all 4 as shown"): put the 4 new lessons on the site data. Safe to run again.

    python3 lessons/_kit/patch_site_build3.py          # patches index.html and handoff/scripts/pacing.json
    python3 lessons/_kit/patch_site_build3.py --dry    # prints what would change, writes nothing

Slots (handoff L8/build3 README, recommended answers):
  G3  One-step multiplication and division word problems (3.OA.A.3): OA block, just before Factor pairs, every pacing.
  G3  Draw scaled picture and bar graphs (3.MD.B.3): MD block, right after Interpret charts, every pacing.
  G5  Convert customary units of weight and capacity (5.MD.A.1): MD block, right after Convert customary units of
      length, every pacing. It replaces the UK lesson Imperial measures, which leaves the calendar (its folder stays);
      a review copy of Imperial measures (rv) becomes a review copy of the new lesson.
  K   Equal parts (pre-teaches 1.G.A.3; choice 2a): not on the K calendar. A K support pill in the G1 week that teaches
      Equal and unequal parts, and a card in the K "Enrichment (beyond CCSS)" list (window.ENRICH).
Units tab (CURRICULUM): the G3 and G5 lessons join their units as Awsaj-authored (committee) steps. CCSS map (CCSSMAP):
each lesson is listed under its standard. Same calendar edits to handoff/scripts/pacing.json; schedule.json rebuilt.
"""
import base64, gzip, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SITE = os.path.join(ROOT, 'index.html')
PJ = os.path.join(HERE, 'handoff', 'scripts', 'pacing.json')
TRACKS = ('standard', 'priority', 'essential')
NOTE = 'Awsaj-authored lesson · L8 build 3 (custom CCSS lesson, built in the lesson kit).'

WP = 'One-step multiplication and division word problems'
GR = 'Draw scaled picture and bar graphs'
CU = 'Convert customary units of weight and capacity'
EP = 'Equal parts'
IMP = 'Imperial measures'
LEN = 'Convert customary units of length (inches, feet, yards, miles)'


def step(n, b, c):
    return {'s': 'SUP', 'b': b, 'f': 'committee', 'n': n, 'c': c, 'p': 1}


def T(week, tr):
    t = week['t'].get(tr)
    if t is None and tr == 'essential':
        t = week['t'].get('intervention')
    return t


def find(G, tr, title, review=False):
    for w in G['weeks']:
        t = T(w, tr)
        if not t: continue
        for i, s in enumerate(t.get('st') or []):
            if s.get('n') == title and bool(s.get('rv')) == review:
                return w, t, i
    return None


def has(G, tr, title):
    return any(s.get('n') == title for w in G['weeks'] for s in ((T(w, tr) or {}).get('st') or []))


def patch_pacing(P, log):
    ch = False
    g3, g5, g1 = P['grades']['G3'], P['grades']['G5'], P['grades']['G1']
    for tr in TRACKS:
        if not has(g3, tr, WP):
            f = find(g3, tr, 'Factor pairs')
            if f:
                w, t, i = f; t['st'].insert(i, step(WP, 5, ['3.OA.A.3'])); ch = True; log.append(f'G3 {w["wk"]} {tr}: + {WP}')
        if not has(g3, tr, GR):
            f = find(g3, tr, 'Interpret charts')
            if f:
                w, t, i = f; t['st'].insert(i + 1, step(GR, 13, ['3.MD.B.3'])); ch = True; log.append(f'G3 {w["wk"]} {tr}: + {GR}')
        if not has(g5, tr, CU):
            f = find(g5, tr, LEN)
            if f:
                w, t, i = f; t['st'].insert(i + 1, step(CU, 5, ['5.MD.A.1'])); ch = True; log.append(f'G5 {w["wk"]} {tr}: + {CU}')
        f = find(g5, tr, IMP)
        if f:
            w, t, i = f; del t['st'][i]; ch = True; log.append(f'G5 {w["wk"]} {tr}: - {IMP}')
        while True:
            f = find(g5, tr, IMP, review=True)
            if not f: break
            w, t, i = f; old = t['st'][i]
            t['st'][i] = dict(step(CU, 5, ['5.MD.A.1']), rv=old['rv'], **({'x': old['x']} if 'x' in old else {}))
            ch = True; log.append(f'G5 {w["wk"]} {tr}: review {IMP} -> {CU}')
        for w in g1['weeks']:
            t = T(w, tr)
            if not t or not any(s.get('n') == 'Equal and unequal parts' and not s.get('rv') for s in t.get('st') or []): continue
            pl = t.get('pl') or []
            if not pl or any(p.get('name') == EP and p.get('tag') == 'Y1/KG' for p in pl): continue
            k = next((j for j, p in enumerate(pl) if p.get('tag') == 'Y1/KG' and p.get('name', '').startswith('Recognize a half')),
                     max([j + 1 for j, p in enumerate(pl) if p.get('tag') in ('Rec/PK4', 'Y1/KG')] or [0]))
            pl.insert(k, {'tag': 'Y1/KG', 'name': EP, 'd': '', 'color': '#ed7d31'}); ch = True
            log.append(f'G1 {w["wk"]} {tr}: K pill {EP}')
    return ch


def unit(C, g, code, name):
    dm = next(d for d in C['grades'][g]['domains'] if d['code'] == code)
    return next(u for u in dm['coreUnits'] if u['name'] == name)


def add_step(u, title, ccss, before=None):
    if any(s['title'] == title for s in u['steps']): return False
    s = {'num': max(int(x['num']) for x in u['steps']) + 1, 'title': title, 'ccss': ccss, 'note': NOTE, 'flag': 'committee'}
    i = next((k for k, x in enumerate(u['steps']) if x['title'] == before), len(u['steps']))
    u['steps'].insert(i, s); return True


def patch_curriculum(C, log):
    ch = False
    if add_step(unit(C, 'G3', 'OA', 'Multiplication and Division B'), WP, ['3.OA.A.3'], before='Factor pairs'):
        ch = True; log.append(f'Units: G3 OA + {WP}')
    if add_step(unit(C, 'G3', 'MD', 'Awsaj supplement lessons'), GR, ['3.MD.B.3']):
        ch = True; log.append(f'Units: G3 MD + {GR}')
    if add_step(unit(C, 'G5', 'MD', 'Awsaj supplement lessons'), CU, ['5.MD.A.1']):
        ch = True; log.append(f'Units: G5 MD + {CU}')
    return ch


def patch_ccssmap(M, log):
    ch = False
    for g, code, t, gl, f, after in (('G3', '3.OA.A.3', WP, 'G3', 'committee', None), ('G3', '3.MD.B.3', GR, 'G3', 'committee', 'Interpret charts'),
                                     ('G5', '5.MD.A.1', CU, 'G5', 'committee', LEN), ('G1', '1.G.A.3', EP, 'K', 'above', 'BEFORE')):
        for dm in M['grades'][g]['domains']:
            for r in dm['rows']:
                if r['c'] != code or any(x['t'] == t for x in r['ls']): continue
                e = {'g': gl, 't': t, 'f': f}
                if after == 'BEFORE': r['ls'].insert(0, e)
                else:
                    k = next((i + 1 for i, x in enumerate(r['ls']) if x['t'] == after), len(r['ls']))
                    r['ls'].insert(k, e)
                ch = True; log.append(f'CCSS map: {code} + {t}')
    return ch


def patch_enrich(E, log):
    K = E.setdefault('K', [])
    if any(e['t'] == EP for e in K): return False
    K.append({'t': EP, 'c': ['1.G.A.3'], 'why': 'Beyond the Kindergarten CCSS: equal parts of shapes are Grade 1 (1.G.A.3). '
              'Pre-teaches the K half lessons; a support pill for Grade 1 Equal and unequal parts.', 'was': ''})
    K.sort(key=lambda e: e['t'].lower()); log.append(f'Enrichment K + {EP}')
    return True


def main():
    dry = '--dry' in sys.argv
    s = open(SITE, encoding='utf-8').read()
    m = re.search(r'(<script id="__data"[^>]*>)(.*?)(</script>)', s, re.S)
    D = json.loads(gzip.decompress(base64.b64decode(m.group(2).strip())))
    log = []
    ch = patch_pacing(D['PACING'], log)
    ch |= patch_curriculum(D['CURRICULUM'], log)
    ch |= patch_ccssmap(D['CCSSMAP'], log)
    ch |= patch_enrich(D['ENRICH'], log)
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
