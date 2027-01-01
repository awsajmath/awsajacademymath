"""M15 (Tim): add the "Where we are" slide to every published lesson, right after the last Warm-up slide (no Warm-up: after
the Title). Safe to run again, also on a fresh main after other branches land: a lesson that already has
data-sec="Where we are" is left alone, and every number is worked out from where the new slide goes.

    python3 -I lessons/_kit/where_we_are.py              # every lessons/<slug>/index.html
    python3 -I lessons/_kit/where_we_are.py k-find-a-part g3-round-to-the-nearest-10
    python3 -I lessons/_kit/where_we_are.py --dry        # report only, write nothing
    python3 -I lessons/_kit/where_we_are.py --refresh [slugs]   # rebuild slides already there in place (same slide
                                                         # number; new Last/Next cards, note, Guide entry); no shifting

For each lesson, in one pass (the slide's number N = its 1-based place):
 1. index.html: the <section data-sec="Where we are"> (where_we_are_html.slide) after the last Warm-up section;
 2. index.html: one entry at the same place in each per-slide LESSON array: notes (a STUDENTS / SAY / ASK / DO note),
    guideSlides (the Guide's "This problem" note), guideIntros ('');
 3. lessons/guide3/<slug>.json: n + 1 for every n >= N, and a new entry n = N (say, ask, look_for), same file layout;
 4. lessons/index.json: the lesson's "slides" + 1;
 5. lessons/_kit/materials/<slug>.json: "(slide K)" in the problem lists + 1 for K >= N;
    pd/leaders/missions.js: the PD lesson's "#slide=K" links + 1 for K >= N.
Every lesson page also gets <script src="../player/wherewe.js"></script> after nav.js (the PDF view's one-time note).
Keyed another way, so not changed: LESSON.sheetMap and guideProblems (problem keys), lessons/player/paper_matches and
regen_matches.json (problem keys), students_say and tier23 (hash keys), the papers' parts.json (their own decks).
"""
import json
import os
import re
import sys

KIT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, KIT)
import where_we_are_html as WW  # noqa: E402

SITE = WW.SITE
REPO = WW.REPO
TAG = '<script src="../player/wherewe.js"></script>'
NAVJS = '<script src="../player/nav.js"></script>'
PER_SLIDE = ('notes', 'guideSlides', 'guideIntros')          # the LESSON arrays with one entry per slide
SEC_RE = re.compile(r'<section data-sec="([^"]*)"')
LESSON_RE = re.compile(r'^<script>window\.LESSON = (.*);</script>$', re.M)


def add_tag(t):
    if TAG in t or NAVJS not in t: return t
    k = t.index(NAVJS) + len(NAVJS)
    return t[:k] + '\n' + TAG + t[k:]


def place(t):
    """(index of the new slide, 0-based; character offset to insert at) from the sections already there."""
    secs = [(m.group(1), m.start()) for m in SEC_RE.finditer(t)]
    warm = [i for i, (s, _) in enumerate(secs) if s == 'Warm-up']
    after = warm[-1] if warm else next(i for i, (s, _) in enumerate(secs) if s == 'Title')
    if after + 1 < len(secs): return after + 1, secs[after + 1][1], len(secs)
    end = t.index('</section>', secs[after][1]) + len('</section>')
    return after + 1, end + 1, len(secs)                    # (never: a lesson ends with its Exit slides)


def g3_dump(raw, d):
    """the guide3 file in its own layout: one slide per line (most files) or json indent=1"""
    if raw.startswith('{"slug": ') and '\n "slides": [\n  {' in raw:
        s = '{"slug": ' + json.dumps(d['slug'], ensure_ascii=False) + ',\n "slides": [\n' + \
            ',\n'.join('  ' + json.dumps(e, ensure_ascii=False) for e in d['slides']) + '\n ]}'
    else:
        s = json.dumps(d, indent=1, ensure_ascii=False)
    return s + ('\n' if raw.endswith('\n') else '')


def shift_text(raw, pat, n_new):
    """+1 to every number K >= n_new in the matches of pat (group 1 = K)"""
    return re.sub(pat, lambda m: m.group(0)[:m.start(1) - m.start(0)] + str(int(m.group(1)) + 1 if int(m.group(1)) >= n_new else int(m.group(1))) + m.group(0)[m.end(1) - m.start(0):], raw)


def one(slug, dry=False):
    """returns (status, info): status 'added', 'skip' (already there) or 'tag' (only the script tag)"""
    ip = os.path.join(SITE, slug, 'index.html')
    t0 = open(ip, encoding='utf-8').read()
    if 'data-sec="Where we are"' in t0:
        t = add_tag(t0)
        if t != t0 and not dry: open(ip, 'w', encoding='utf-8').write(t)
        return ('tag' if t != t0 else 'skip'), {}
    pos, at, nsec = place(t0)
    N = pos + 1                                              # the new slide's 1-based number
    info = WW.slide(slug)
    t = t0[:at] + info['html'] + '\n' + t0[at:]
    # 2. LESSON's per-slide arrays
    m = LESSON_RE.search(t)
    js = m.group(1)
    L = json.loads(js)
    dump = lambda d, esc='<\\/' in js: json.dumps(d, ensure_ascii=False).replace('</', '<\\/' if esc else '</')   # a page may keep "</" as "<\\/"
    if dump(L) != js and json.dumps(L, ensure_ascii=False) != js.replace('<\\/', '</'): raise ValueError(f'{slug}: LESSON does not round-trip')
    new = {'notes': info['note'], 'guideSlides': info['guide_html'], 'guideIntros': ''}
    for k in PER_SLIDE:
        v = L.get(k)
        if isinstance(v, list):
            if len(v) != nsec: raise ValueError(f'{slug}: LESSON.{k} has {len(v)} entries for {nsec} slides')
            v.insert(pos, new[k])
    other = [k for k, v in L.items() if isinstance(v, list) and len(v) == nsec and k not in PER_SLIDE]
    t = t[:m.start(1)] + dump(L) + t[m.end(1):]
    t = add_tag(t)
    writes = [(ip, t)]
    # 3. guide3
    gp = os.path.join(SITE, 'guide3', slug + '.json'); g3 = False
    if os.path.exists(gp):
        raw = open(gp, encoding='utf-8').read(); d = json.loads(raw)
        for e in d['slides']:
            if isinstance(e, dict) and isinstance(e.get('n'), int) and e['n'] >= N: e['n'] += 1
        e = dict(n=N, **info['g3'])
        k = next((i for i, x in enumerate(d['slides']) if isinstance(x, dict) and x.get('n', 0) > N), len(d['slides']))
        d['slides'].insert(k, e)
        writes.append((gp, g3_dump(raw, d))); g3 = True
    # 5. materials: "(slide K)"
    mp = os.path.join(KIT, 'materials', slug + '.json'); mat = 0
    if os.path.exists(mp):
        raw = open(mp, encoding='utf-8').read()
        nr = shift_text(raw, r'\(slide (\d+)\)', N)
        if nr != raw: writes.append((mp, nr)); mat = sum(1 for a, b in zip(re.findall(r'\(slide (\d+)\)', raw), re.findall(r'\(slide (\d+)\)', nr)) if a != b)
    if not dry:
        for p, s in writes[1:] + writes[:1]:                 # index.html last: a run cut short is finished by the next run
            open(p, 'w', encoding='utf-8').write(s)
    return 'added', dict(N=N, last=info['last'], next=info['next'], where=info['where'], cards=info['n_cards'], g3=g3, mat=mat, other=other)


def refresh(slug, dry=False):
    """rewrite a 'Where we are' slide that is already there: its section, its notes/guideSlides entries, its guide3 entry"""
    ip = os.path.join(SITE, slug, 'index.html')
    t0 = open(ip, encoding='utf-8').read()
    secs = [(m.group(1), m.start()) for m in SEC_RE.finditer(t0)]
    pos = next((i for i, (s, _) in enumerate(secs) if s == 'Where we are'), None)
    if pos is None: return 'none', {}
    a = secs[pos][1]; b = t0.index('</section>', a) + len('</section>')
    if '<section' in t0[a + 8:b]: raise ValueError(f'{slug}: nested section in Where we are')
    info = WW.slide(slug)
    t = t0[:a] + info['html'] + t0[b:]
    m = LESSON_RE.search(t); L = json.loads(m.group(1))
    for k, v in (('notes', info['note']), ('guideSlides', info['guide_html'])):
        if isinstance(L.get(k), list) and len(L[k]) == len(secs): L[k][pos] = v
    t = t[:m.start(1)] + json.dumps(L, ensure_ascii=False) + t[m.end(1):]
    writes = [(ip, t)]
    gp = os.path.join(SITE, 'guide3', slug + '.json')
    if os.path.exists(gp):
        raw = open(gp, encoding='utf-8').read(); d = json.loads(raw)
        for i, e in enumerate(d['slides']):
            if isinstance(e, dict) and e.get('n') == pos + 1: d['slides'][i] = dict(n=pos + 1, **info['g3'])
        writes.append((gp, g3_dump(raw, d)))
    ch = [p for p, s in writes if open(p, encoding='utf-8').read() != s]
    if not dry:
        for p, s in writes: open(p, 'w', encoding='utf-8').write(s)
    return ('refreshed' if ch else 'same'), dict(N=pos + 1, last=info['last'], next=info['next'], where=info['where'], cards=info['n_cards'])


def lessons():
    out = []
    for name in sorted(os.listdir(SITE)):
        p = os.path.join(SITE, name, 'index.html')
        if re.match(r'^(pk|k|g[1-5])-', name) and os.path.exists(p) and '../player/player.js' in open(p, encoding='utf-8').read():
            out.append(name)
    return out


def main(argv):
    dry = '--dry' in argv; argv = [a for a in argv if a != '--dry']
    if '--refresh' in argv:
        argv = [a for a in argv if a != '--refresh']
        from collections import Counter
        res = {s: refresh(s, dry) for s in (argv or lessons())}
        print(f'{"(dry run) " if dry else ""}' + str(dict(Counter(st for st, _ in res.values()))))
        print('  cards:', dict(Counter((v['where'] or 'no sequence', v['cards']) for st, v in res.values() if v)))
        return 0
    todo = argv or lessons()
    added, stats = {}, {'skip': 0, 'tag': 0}
    for s in todo:
        st, info = one(s, dry)
        if st == 'added': added[s] = info
        else: stats[st] += 1
    # 4. lessons/index.json: slides + 1
    xp = os.path.join(SITE, 'index.json'); nidx = 0
    if added:
        raw = open(xp, encoding='utf-8').read(); idx = json.loads(raw)
        for e in idx.get('lessons', []):
            s = (e.get('path') or '').strip('/').split('/')[-1]
            if s in added and isinstance(e.get('slides'), int): e['slides'] += 1; nidx += 1
        out = json.dumps(idx, indent=1, ensure_ascii=False) + ('\n' if raw.endswith('\n') else '')
        if not dry and out != raw: open(xp, 'w', encoding='utf-8').write(out)
    # pd/leaders/missions.js: its PD lesson's #slide= links
    mj = os.path.join(REPO, 'pd', 'leaders', 'missions.js'); pd = 0
    if os.path.exists(mj):
        raw = open(mj, encoding='utf-8').read()
        m = re.search(r"PD_LESSON = '\.\./\.\./lessons/([^/']+)/'", raw)
        if m and m.group(1) in added:
            nr = shift_text(raw, r'#slide=(\d+)', added[m.group(1)]['N'])
            pd = sum(1 for a, b in zip(re.findall(r'#slide=(\d+)', raw), re.findall(r'#slide=(\d+)', nr)) if a != b)
            if not dry and nr != raw: open(mj, 'w', encoding='utf-8').write(nr)
    from collections import Counter
    print(f'{"(dry run) " if dry else ""}added to {len(added)} lessons; already there: {stats["skip"]} (+ script tag only: {stats["tag"]})')
    if added:
        print('  slide number:', dict(Counter(v['N'] for v in added.values())))
        print('  cards:', dict(Counter((v['where'] or 'no sequence', v['cards']) for v in added.values())))
        print('  guide3 files shifted:', sum(v['g3'] for v in added.values()), '· materials "(slide K)" shifted:', sum(v['mat'] for v in added.values()),
              '· index.json entries:', nidx, '· pd missions links:', pd)
        oth = Counter(k for v in added.values() for k in v['other'])
        if oth: print('  other LESSON lists that happen to have one entry per slide (keyed by problem, not shifted):', dict(oth))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
