"""Every lesson's I Do teaches what the Exit ticket asks (Tim, 25 Dec: "Yes, all 946 lessons"). One I Do problem is replaced
in the lessons that need it, never I Do 1 (unless it is the only one), so no lesson gets longer. Two repairs:

  swap  the I Do problem changes places with a We Do or Extra Practice problem of the same lesson that shows the Exit's skill
  new   the I Do problem is a new one, made like another problem of the lesson (often the Exit), with other numbers

Data: _kit/ido_exit/<slug>.json
  {"id": the lesson's id, "module": its def file, "gap": what no I Do showed,
   "swap": [["ido-1", "youdo-9"]],
   "new": {"ido-1": {as in exit_match.py: "like", "item" (OLD = the problem it is like), "num", "text", "fix", "best", "g3", "g", "steps",
                     "steps_set", "keep", "sections", "materials"}}}

    change(LESSONS)                  lessons.py calls it (after exit_match, before talk_first)
    python3 ido_exit.py [slug ...]   writes them into the built pages in place: slides, notes, Guide, sheet.html, extra.html,
                                     guide3, steps-write, students_say, tier23, materials
Safe to run again: a page keeps the mark <!--ido-exit ...--> and is left as it is.
Afterwards, for the changed sheets: balance_rows.js, fit_cells.js, reprint_text.py --remap, add_keys.py, publish.py --write.
"""
import glob, html as H, json, os, re, sys

B = os.path.dirname(os.path.abspath(__file__))
LES = os.path.dirname(B)
DATA = os.path.join(B, 'ido_exit')
sys.path.insert(0, B)
import exit_match as EM, extra_new as XN

KEEP = ('extra', 'xp_for', 'stars', 'talk')                               # these belong to the place, not to the problem
kind, idx = lambda q: q.split('-')[0], EM.idx


def guide_html(g):
    """the Guide of a new problem from its words: {"intro", "teach", "how": [..], "say", "tier", "watch", "concrete": [..], "visual": [..],
    "words", "best": [tool, tool, tool]}"""
    J = lambda v: H.escape(json.dumps(v, ensure_ascii=False)); ol = lambda v: '<ol>' + ''.join(f'<li>{x}</li>' for x in v) + '</ol>'; b = g['best']
    say = lambda v: v if v.startswith('“') else f'“{v}”'
    return (f'<div class="gtools" data-tools="{J(b[:1])}"></div><h4>Introduce</h4><p>{g["intro"]}</p><h4>Teaching point</h4><p>{g["teach"]}</p>'
            f'<h4>How to do it</h4>{ol(g["how"])}<h4>ELL access</h4><p>Students say: {say(g["say"])}</p><h4>Tier 2-3 access</h4><p>{g["tier"]}</p>'
            f'<h4>Watch for</h4><p>{g["watch"]}</p><details class="gsupport"><summary>Concrete/visual access</summary><div class="gtools" data-tools="{J(b[:2])}"></div>'
            f'<h5>Concrete (hands-on)</h5>{ol(g["concrete"])}<div class="gstool" data-role="concrete" data-best="{J(b[:1])}"></div>'
            f'<h5>Visual</h5>{ol(g["visual"])}<div class="gstool" data-role="visual" data-best="{J(b[1:2] or b[:1])}"></div>'
            f'<h5>Teacher words</h5><p>{say(g["words"])}</p></details><div class="gbest" data-src="best" data-best="{J(b)}"></div>')


def data():
    return {os.path.basename(f)[:-5]: json.load(open(f, encoding='utf-8')) for f in sorted(glob.glob(os.path.join(DATA, '*.json')))}


def move(p, place):
    """problem p at the place of another problem (with that place's flags)"""
    return {**{k: v for k, v in p.items() if k not in KEEP}, **{k: place[k] for k in KEEP if k in place}}


def change(lessons, main=None):
    by = {L.get('id'): L for L in lessons}
    for slug, d in data().items():
        L = by.get(d['id']); m = main if d['module'] == 'lessons' else sys.modules.get('defs.' + d['module'])
        if L is None or m is None or L.get('_ido_exit'): continue
        L['_ido_exit'] = True; ns = m if isinstance(m, dict) else vars(m); was = {k: list(L[k]) for k in ('ido', 'wedo', 'youdo', 'exit')}
        for a, b in d.get('swap', []):
            x, y = L[kind(a)][idx(a)], L[kind(b)][idx(b)]
            L[kind(a)][idx(a)], L[kind(b)][idx(b)] = move(y, x), move(x, y)
        for q, it in d.get('new', {}).items():
            old = was[kind(it.get('like', q))][idx(it.get('like', q))]
            p = eval('(' + it['item'] + ')', dict(ns, OLD=old, AN=EM.answers)); p = move(p, L[kind(q)][idx(q)])
            p['guide'] = guide_html(it['g']) if it.get('g') else it.get('guide') or EM.guide_of(old.get('guide', ''), it); L[kind(q)][idx(q)] = p


# ---------- the pages ----------
def places(t, gp):
    """{problem id: index of its slide}, from the labels of the page"""
    at, out = {}, {}
    for i, m in enumerate(XN.SEC.finditer(t)):
        n = re.search(r'<b class="badge pb">(\d+)</b>', m[0])
        if n: at[XN.bar(m[0]), int(n[1])] = i
        elif m[1] == 'Exit': at['Exit', 1] = at['Exit', 2] = i
    for q, v in gp.items():
        m = re.match(r'(I Do|We Do|You Do|Extra Practice|Exit) (\d+)(?!\d)', v.get('label', ''))
        if m and (m[1], int(m[2])) in at: out[q] = at[m[1], int(m[2])]
    return out


STAR = re.compile(r'(<div class="prompt">)\s*(?:★+\s*)?')
star = lambda label: ''.join(re.findall('★', label))


def body(sec, new, stars):
    """slide `sec` with the problem of slide `new`; the stars of its place"""
    a, c = EM.BODY.search(sec), EM.BODY.search(new); z = STAR.sub(lambda m: m[1] + (stars + ' ' if stars else ''), c[2], count=1)
    js = re.search(r'--js:(clamp\([^)]*\))', sec)
    if js: z = re.sub(r'--js:clamp\([^)]*\)', '--js:' + js[1], z)
    head = sec[:a.start(2)]; css = ''.join(x for x in re.findall(r'<style>.*?</style>', new[:c.start(2)], re.S) if x not in head)
    i = head.index('<div class="bar"'); return head[:i] + css + head[i:] + z + '</section>'      # the styles that the problem needs


def put_cell(sheets, was, q, p, src, grade):
    """problem p at the printed place of q; src = the id whose printed cell it had"""
    import render_sheet2 as R2, render_sheet_weasy as W
    old = next((x[k[0]:k[1]] for x in was.values() for k in [XN.cell_at(x, src)] if k), None) if src else None
    for f in sheets:
        at = XN.cell_at(sheets[f], q)
        if not at: continue
        s = bool(re.search(r'<span class="stars">', sheets[f][at[0]:at[1]]))
        sheets[f] = EM.cell(sheets[f], q, p, kind(q), W, R2, grade, old)
        if not s:
            at = XN.cell_at(sheets[f], q); c = sheets[f][at[0]:at[1]]
            sheets[f] = sheets[f][:at[0]] + re.sub(r'<span class="stars">[^<]*</span>', '', c) + sheets[f][at[1]:]


def materials(slug, pairs, new):
    """the Materials lines, named by slide ("I Do (slide 9)")"""
    f = os.path.join(LES, 'materials', 'problems', slug.split('-')[0] + '.json'); j = json.load(open(f, encoding='utf-8')); e = j['lessons'].get(slug)
    if not e: return
    name = lambda n, bar: f"{'You Do' if bar == 'Extra Practice' else bar} (slide {n + 1})"; P = e['problems']; none = e.setdefault('none', [])
    for (i, bi), (k, bk) in pairs:
        a, b = name(i, bi), name(k, bk); va, vb = P.pop(a, None), P.pop(b, None); na, nb = a in none, b in none
        for q, v, z in ((a, vb, nb), (b, va, na)):
            if q in none: none.remove(q)
            if v is not None: P[q] = v
            elif z: none.append(q)
    for (i, bi), v in new:
        a = name(i, bi); P.pop(a, None)
        if a in none: none.remove(a)
        if v: P[a] = v
        else: none.append(a)
    open(f, 'w', encoding='utf-8').write(json.dumps(j, ensure_ascii=False, separators=(',', ':')) + '\n')


def apply(slug, d, L):
    """write one lesson's change into its built files; [the changed printed pages], or None (nothing to do)"""
    import render_html as R, render_sheet2 as R2, students_say as SS
    page = os.path.join(LES, slug, 'index.html'); t = open(page, encoding='utf-8').read()
    mark = json.dumps({'swap': d.get('swap', []), 'new': sorted(d.get('new', {}))})
    if f'<!--ido-exit {mark}-->' in t: return None
    was_mark = re.search(r'<!--ido-exit (.*?)-->\n?', t)
    if was_mark:                                                     # its swaps are in the page already: only the new problems
        w = json.loads(was_mark[1])
        if w['new'] or w['swap'] != d.get('swap', []): raise ValueError('the page has other changes of ido_exit already')
        t = t.replace(was_mark[0], ''); d = dict(d, swap=[])
    if 'class="talkf"' in t and any('wedo-0' in p for p in d.get('swap', [])): raise ValueError('We Do 1 has its Talk first question already')
    R.GRADE = R2.GRADE = L['grade']; names = ('guideProblems', 'guideSlides', 'guideIntros', 'notes')
    gp, gs, gi, notes = (SS.field(t, n)[2] for n in names); ss = [m[0] for m in XN.SEC.finditer(t)]; bars = [XN.bar(s) for s in ss]; where = places(t, gp)
    gp0, ss0 = json.loads(json.dumps(gp)), list(ss)
    steps_f, g3_f = (os.path.join(LES, k, slug + '.json') for k in ('steps-write', 'guide3'))
    st = json.load(open(steps_f, encoding='utf-8')) if os.path.exists(steps_f) else {}; st0 = json.loads(json.dumps(st))
    g3 = {e['n']: e for e in json.load(open(g3_f, encoding='utf-8'))['slides']} if os.path.exists(g3_f) else {}; g3new, says, tiers = {}, {}, {}
    line = lambda e: {'say': e['say'], 'ask': e['ask'], 'right': e['look_for']['right'], 'mistake': e['look_for']['mistake']}
    sheets = {f: open(os.path.join(LES, slug, f), encoding='utf-8').read() for f in ('sheet.html', 'extra.html') if os.path.exists(os.path.join(LES, slug, f))}; was = dict(sheets)
    prob = lambda q: L[kind(q)][idx(q)]; mats, matn = [], []
    for a, b in d.get('swap', []):
        i, j = where[a], where[b]
        if 'You Do' in (bars[i], bars[j]) or bars[i].startswith('Exit') or bars[j].startswith('Exit'): raise ValueError('a You Do or Exit problem cannot be swapped here')
        la, lb = gp[a]['label'], gp[b]['label']; ss[i], ss[j] = body(ss[i], ss[j], star(la)), body(ss[j], ss[i], star(lb)); va, vb = gp[a], gp[b]
        gp[a] = dict(vb, label=la, sec=va['sec'], html=EM.rekey(vb['html'], b, a)); gp[b] = dict(va, label=lb, sec=vb['sec'], html=EM.rekey(va['html'], a, b))
        gs[i], gs[j] = EM.rekey(gs[j], b, a), EM.rekey(gs[i], a, b); gi[i], gi[j] = gi[j], gi[i]; notes[i], notes[j] = notes[j], notes[i]
        x, y = st.get(a), st.get(b)
        for q, v in ((a, y), (b, x)): st.pop(q, None) if v is None else st.__setitem__(q, v)
        if i + 1 in g3 and j + 1 in g3: g3new[i + 1], g3new[j + 1] = line(g3[j + 1]), line(g3[i + 1])
        put_cell(sheets, was, a, prob(a), b, L['grade']); put_cell(sheets, was, b, prob(b), a, L['grade']); mats.append(((i, bars[i]), (j, bars[j])))
    for q, it in d.get('new', {}).items():
        seen = set(); i = where[q]; p = prob(q); lk = it.get('like', q); w = gp0[lk]
        g = (guide_html(it['g']) if it.get('g') else it.get('page_guide')) or EM.rekey(EM.guide_of(w['html'], it, seen), lk, q); intro = R.student_line(p) if it.get('guide') or it.get('g') else EM.words(EM.sub(w['intro'], it), it, seen)
        S = R.build(dict(L, ido=[p], wedo=L['wedo'][:1]), youdo=[], extra=[], exits=[0]); fresh = next(s['html'] for s in S if XN.bar(s['html']) == 'I Do')
        ss[i] = body(ss[i], fresh, star(gp[q]['label']))
        for a, b in it.get('cell', []):
            if a not in ss[i]: raise ValueError(f'{q}: not on its slide: {a[:60]}')
            ss[i] = ss[i].replace(a, b, 1)
        gp[q] = dict(gp[q], html=g, intro=intro); gs[i] = g; gi[i] = intro; notes[i] = XN.flat(R.teacher_notes(p))
        if lk in st0: st[q] = EM.steps_of(st0[lk], it, seen)
        elif it.get('steps'): st[q] = it['steps']
        else: st.pop(q, None)
        EM.MISS.extend((slug, q, a) for a, _ in it.get('fix', []) if a not in seen)
        if it.get('g3') and i + 1 in g3: g3new[i + 1] = dict(line(g3[i + 1]), **it['g3'])
        k = SS.key(g); sec = SS.sections(g); m = re.search(r'Students say: “(.*?)”', sec.get('ELL access', ''))
        if m: says[k] = m[1]
        if sec.get('Tier 2-3 access'): tiers[k] = sec['Tier 2-3 access']
        put_cell(sheets, was, q, p, None, L['grade'])
        if 'materials' in it: matn.append(((i, bars[i]), it['materials']))
    it = iter(ss); t = XN.SEC.sub(lambda m: next(it), t)
    for name, v in zip(names, (gp, gs, gi, notes)): t = XN.put(t, name, v)
    open(page, 'w', encoding='utf-8').write(t.rstrip('\n') + f'\n<!--ido-exit {mark}-->\n')
    if st != st0: EM.set_steps(steps_f, st)
    if g3new: XN.set_guide3(g3_f, g3new)
    for folder, name, v in (('students_say', 'scripts', says), ('tier23', 'lines', tiers)):
        f = os.path.join(B, folder, slug + '.json')
        if v and os.path.exists(f): XN.edit_json(f, lambda j: j[name].update(v))
    if mats or matn: materials(slug, mats, matn)
    out = [f for f in sheets if sheets[f] != was[f]]
    for f in out: open(os.path.join(LES, slug, f), 'w', encoding='utf-8').write(sheets[f])
    ids = ','.join(sorted({q for p in d.get('swap', []) for q in p} | set(d.get('new', {}))))
    return [os.path.join(LES, slug, f) + '@' + ids for f in out]


def third(slug, d):
    """The Exit's skill is on I Do 3: its slide says so (data-exit-skill), and the 2 and 3 group lessons show I Do 1 and 3 (player/short.js)"""
    if {'ido-1', 'ido-0'} & (set(d.get('new', {})) | {a for a, _ in d.get('swap', [])}): return False
    page = os.path.join(LES, slug, 'index.html'); t = open(page, encoding='utf-8').read(); n = 0
    for m in XN.SEC.finditer(t):
        n += XN.bar(m[0]) == 'I Do'
        if n == 3:
            if 'data-exit-skill' not in m[0][:80]: open(page, 'w', encoding='utf-8').write(t[:m.start()] + m[0].replace('<section data-sec="I Do"', '<section data-sec="I Do" data-exit-skill', 1) + t[m.end():])
            return True
    return False


if __name__ == '__main__':
    from lessons import LESSONS
    byid = {L['id']: L for L in LESSONS}; only = [a for a in sys.argv[1:] if not a.startswith('-')]; pages, done, bad = [], 0, 0
    for slug, d in data().items():
        if only and slug not in only: continue
        try: r = apply(slug, d, byid[d['id']])
        except Exception as e: bad += 1; print('NOT DONE', slug, type(e).__name__, e, flush=True); continue
        third(slug, d)
        if r is not None: done += 1; pages += r
    for m in EM.MISS: print('NOT FOUND', *m)
    print(done, 'lessons written,', bad, 'not done,', len(pages), 'sheets changed')
    if pages: open('/tmp/ido_exit_pages.txt', 'a').write('\n'.join(pages) + '\n')
