"""New Extra Practice problems (Tim, 23 Dec: "the extra practice can be done now"). 645 Extra Practice problems in 412
lessons were a We Do problem again, word for word: a We Do that did not fit on the student sheet moved to Extra Practice,
but it stayed on its We Do slide too. Each of them now has a problem of its own on the same skill.

Data: _kit/extra_new/<slug>.json  {"module": the def file, "items": [{"for": "wedo-3", "k": which Extra Practice problem
(0 is the first), "item": the problem's source, "guide": its Guide, "steps": its Steps (steps-write), "g3": say, ask and
look for, "frame": the slide's answer lines, where the boxes are for words or signs}]}. "fresh": true = the lesson had no Extra Practice slides (its sheet repeated You Do problems, 24 Dec): the
slides are added after the exit ticket and the sheet gets only the new problems ("h": the part of the page each takes). "more": true = the lesson had only 1 Extra Practice problem, a 3-star one (24 Dec): the new
easier slides are put before it, it gets the last number, and the sheet has them all ("h" as above, the old problem last). Item n becomes the You Do problem number (last You Do + 1 + n), always on Extra Practice (extra=True).

    add_items(LESSONS)      lessons.py calls it, so every later build has the new problems
    python3 extra_new.py            writes them into the built pages in place: the slide and its notes, the Guide, the
                                    Extra Practice sheet (extra.html), guide3, steps-write, students_say, tier23
    python3 extra_new.py --pdf      the same, then prints the changed Extra Practice sheets again
    python3 extra_new.py --check    lists every Extra Practice problem that is still a We Do problem (exit 1 if any)
Safe to run again: a page that has its new problems is left as it is.
"""
import glob, hashlib, html as H, json, os, re, sys

B = os.path.dirname(os.path.abspath(__file__))
LES = os.path.dirname(B)
DATA = os.path.join(B, 'extra_new')
sys.path.insert(0, B)


def data():
    return {os.path.basename(f)[:-5]: json.load(open(f, encoding='utf-8')) for f in sorted(glob.glob(os.path.join(DATA, '*.json')))}


def make(it, ns):
    """the problem of one data item, evaluated with the def file's own helpers"""
    p = eval('(' + it['item'] + ')', dict(ns))
    p.update(extra=True, xp_for=int(it['for'].split('-')[1]), guide=it['guide'])
    return p


def add_items(lessons, main=None):
    """append each lesson's new problems to its You Do list (once)"""
    mods = {}
    for slug, d in data().items(): mods.setdefault(d['module'], []).append((slug, d))
    for name, ds in mods.items():
        m = main if name == 'lessons' else sys.modules.get('defs.' + name)
        if m is None: continue                                     # a def that did not load (being edited)
        ns = m if isinstance(m, dict) else vars(m)
        for slug, d in ds:
            L = next((x for x in lessons if x.get('id') == d['id']), None)
            if L is None or any('xp_for' in p for p in L['youdo']): continue
            L['youdo'] = list(L['youdo']) + [make(it, ns) for it in d['items']]
            for q in d.get('drop', []): del L['exit'][int(q.split('-')[1])]   # an exit problem that was a We Do again: the new one stands for it


# ---------- the pages ----------
SEC = re.compile(r'<section data-sec="([^"]*)"[^>]*>.*?</section>', re.S)


def bar(s):
    m = re.search(r'<div class="bar"[^>]*><span>(.*?)</span>', s); return m.group(1) if m else ''


def xp_label(v, k):
    return re.match(r'Extra Practice %d(?!\d)' % (k + 1), v.get('label', ''))


def core(s):
    """a slide's problem alone: no style, title bar, number, stars or answer line"""
    s = re.sub(r'<style>.*?</style>|<div class="bar".*?</div>|<b class="badge[^>]*>.*?</b>|★+\s*|\sstyle="--js:[^"]*"', '', s, flags=re.S)
    return re.sub(r'\s+', ' ', re.sub(r'<section[^>]*>|<div class="answer.*', '', s, flags=re.S))


def repeats(t):
    ss = [m.group(0) for m in SEC.finditer(t)]
    we = {core(s) for s in ss if bar(s).startswith('We Do')}
    return [k + 1 for k, s in enumerate(x for x in ss if bar(x).startswith('Extra Practice')) if core(s) in we]


def dump(v): return json.dumps(v, ensure_ascii=False)


def put(t, name, v):
    """the page with the value of one window.LESSON field written again"""
    import students_say as SS
    j, e, _ = SS.field(t, name); return t[:j] + dump(v).replace('</', '<\\/') + t[e:]


def size_as(new, old):
    """the new cell's pictures at the printed size of the old cell's (width and height set for the page)"""
    box = [(float(m.group(1)), float(m.group(2))) for m in re.finditer(r'<svg\b[^>]*?style="[^"]*?width:([\d.]+)px;height:([\d.]+)px', old)]
    n = [0]
    def one(m):
        g = m.group(0); vb = re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"', g)
        if not vb or not box: return g
        w, h = box[min(n[0], len(box) - 1)]; n[0] += 1
        k = min(w / float(vb.group(1)), h / float(vb.group(2)))
        st = (f'max-height:none !important;max-width:none !important;width:{float(vb.group(1)) * k:.3f}px;height:{float(vb.group(2)) * k:.3f}px;'
              'min-height:0 !important;margin-left:auto !important;margin-right:auto !important;')
        return re.sub(r'\sstyle="', f' style="{st}', g, count=1) if re.search(r'\sstyle="', g) else g.replace('<svg', f'<svg style="{st}"', 1)
    # only the outer picture gets a size: a set size on a picture inside it prints that part cut or tiny
    d = [0]
    def tag(m):
        if m.group(0) == '</svg>': d[0] -= 1; return m.group(0)
        d[0] += 1; return one(m) if d[0] == 1 and 'data-in' not in m.group(0) else m.group(0)
    return re.sub(r'<svg\b[^>]*>|</svg>', tag, new)


def cell_at(t, q):
    """(start, end) of the cell data-q="q" of a printed page"""
    m = re.search(r'<div data-q="%s"' % re.escape(q), t)
    if not m: return None
    d = 0
    for x in re.finditer(r'<div\b|</div>', t[m.start():]):
        d += 1 if x.group(0) != '</div>' else -1
        if d == 0: return m.start(), m.start() + x.end()


def edit_json(path, f):
    """change a file that is one json.dumps(indent=1)"""
    t = open(path, encoding='utf-8').read(); d = json.loads(t); f(d)
    n = json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if t.endswith('\n') else '')
    if n != t: open(path, 'w', encoding='utf-8').write(n)


SLIDE_END = re.compile(r'</section>(?!.*</section>)', re.S)


def fresh_page(x, ps, hs, keep=()):
    """an Extra Practice page of the new problems: [(problem, its name)] one under the other, in the frame of the old page.
    hs: the part of the page each one takes (they add up to 1). keep: printed cells of the old page that stay, after the new ones."""
    import render_sheet2 as R2, render_sheet_weasy as W
    a = x.index('<div class="pbody fill"'); a = x.index('>', a) + 1; z = x.index('<div class="pfoot">')
    top = float(re.search(r'<div class="pbody fill" style="height:([\d.]+)px', x).group(1))
    title = re.search(r'<div class="bar sec-youdo">.*?</div>', x[a:z], re.S).group(0); out = ''
    for n, (p, q) in enumerate(list(ps) + [(None, c) for c in keep]):
        if p is None:
            c = re.sub(r'<span class="num">\d+', f'<span class="num">{n + 1}', q, count=1)
            c = re.sub(r'max-height:none !important;[^"]*?margin-right:auto !important;', '', c)      # its picture gets a new size below
            if '<svg' in c: c = re.sub(r'<div class="gridpad".*?</div>', '', c)                         # no room for a work grid under a picture
        else:
            c = R2._tag(R2._plain(p, n + 1) if p.get('big') else R2._cell(p, n + 1, 'youdo', p.get('stars')), q)
            c = W._paint_order(W._chrome_borders(R2._cap_minh_cells(R2._paper_minh(c))))
        c = ''.join(s if s.startswith('<') else re.sub(r'(?<![\d/.,])(\d{1,2})/(\d{1,3})(?![\d/])', r'<span class="sfrac"><span class="fn">\1</span><span class="fd">\2</span></span>', s)
                    for s in re.split(r'(<svg.*?</svg>|<[^>]*>)', c, flags=re.S))      # fractions stacked, as on the other sheets
        c = re.sub(r'(?<=\d[a-z]) ([+\u2212]) (?=\d)', '\u00a0\\1\u00a0', c)                # "3k + 5" stays on one line
        h = top * hs[n]; m = re.search(r'<svg\b[^>]*viewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"', c)
        if m:                                                      # the picture fills the room under the words and over the answer line
            w0, h0 = float(m.group(1)), float(m.group(2)); side = 'mstep' in c[:200]; lines = len(re.findall(r'<p class="[^"]*frame', c)) + .85 * len(re.findall(r'<p class="big', c))
            c = c.replace('<div class="vis">', '<div class="vis" style="min-height:0 !important">', 1)
            room = h - 70 - (95 if side else 0) - 66 * lines - (35 if not n else 0) - (15 if 'sfrac' in c[:400] else 0); s = min(room / h0, (290 if side else 640) / w0)
            c = size_as(c, f'<svg style="width:{w0 * s:.3f}px;height:{h0 * s:.3f}px">')
        out += f'<div style="height:{h:.3f}px" data-bi="{n}" class="blk  grow">' + (title if not n else '') + f'<div class="row ">{c}</div></div>'
    return x[:a] + out + '</div>' + x[z:]


def add_steps(path, steps):
    """new problems at the end of a steps-write file; the rest of the file stays as it is, letter for letter"""
    t = open(path, encoding='utf-8').read(); i = t.rstrip().rindex('}'); head = t[:i].rstrip()
    def line(k, v): return f'  {dump(k)}: ' + (json.dumps(v, ensure_ascii=False, indent=1).replace('\n', '\n  ') if isinstance(v, list) and all(isinstance(x, str) for x in v) else dump(v))
    body = ',\n'.join(f' {dump(q)}: {{\n' + ',\n'.join(line(k, v) for k, v in e.items()) + '\n }' for q, e in steps.items())
    n = head + (',' if not head.endswith('{') else '') + '\n' + body + '\n' + t[i:]
    json.loads(n); open(path, 'w', encoding='utf-8').write(n)


def set_guide3(path, new):
    """say, ask and look for of the slides {slide number: line}; the other slides' lines stay as they are"""
    t = open(path, encoding='utf-8').read(); d = json.loads(t)
    more = [n for n in sorted(new) if n > max(e['n'] for e in d['slides'])]          # slides that were added at the end
    if more:
        d['slides'] += [{'n': n, 'say': new[n]['say'], 'ask': new[n]['ask'], 'look_for': {'right': new[n]['right'], 'mistake': new[n]['mistake']}} for n in more]
        t = json.dumps(d, ensure_ascii=False, indent=1) + ('\n' if t.endswith('\n') else ''); new = {n: v for n, v in new.items() if n not in more}
    for e in d['slides']:
        v = new.get(e['n'])
        if not v: continue
        o = json.loads(dump(e)); e.update(say=v['say'], ask=v['ask']); e.setdefault('look_for', {}).update(right=v['right'], mistake=v['mistake'])
        if dump(o) in t: t = t.replace(dump(o), dump(e), 1)
        else: t = None; break
    if t is None:
        for e in d['slides']:
            v = new.get(e['n'])
            if v: e.update(say=v['say'], ask=v['ask']); e.setdefault('look_for', {}).update(right=v['right'], mistake=v['mistake'])
        t = json.dumps(d, ensure_ascii=False, indent=1) + '\n'
    assert json.loads(t) == d; open(path, 'w', encoding='utf-8').write(t)


def make_room(slug, at, m):
    """m new slides come before slide number `at`: that slide and the ones after it move down in guide3 and in the Materials lines"""
    p = os.path.join(LES, 'guide3', slug + '.json')
    def g3(d):
        for e in d['slides']: e['n'] += m if e['n'] >= at else 0
        d['slides'] = sorted(d['slides'] + [{'n': at + i, 'say': '', 'ask': '', 'look_for': {'right': '', 'mistake': ''}} for i in range(m)], key=lambda e: e['n'])
    edit_json(p, g3)
    import materials_problems as MP
    f = os.path.join(MP.OUT, slug.split('-')[0] + '.json'); d = json.load(open(f, encoding='utf-8')); e = d['lessons'].get(slug)
    if not e: return
    def new(q): return re.sub(r'\(slide (\d+)\)', lambda x: f'(slide {int(x[1]) + (m if int(x[1]) >= at else 0)})', q)
    e['problems'] = {new(q): v for q, v in e['problems'].items()}
    for k in ('none', 'guessed'):
        if k in e: e[k] = [new(q) for q in e[k]]
    open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')


def flat(n):
    """a slide note without the marks of a Students say script (| / [ ] *)"""
    return re.sub(r'(Students say: “)(.*?)(”)', lambda m: m[1] + re.sub(r'\s+/\s+', ' ', re.sub(r'[*\[\]]', '', m[2])).replace(' | ', ' ') + m[3], n)


def apply(slug, d, L):
    """write one lesson's new problems into its built files; the list of changed printed pages, or None (nothing to do)"""
    import render_html as R, render_sheet2 as R2, render_sheet_weasy as W, students_say as SS
    page = os.path.join(LES, slug, 'index.html'); t = open(page, encoding='utf-8').read()
    gp, gs, gi, notes = (SS.field(t, n)[2] for n in ('guideProblems', 'guideSlides', 'guideIntros', 'notes'))
    first = next(i for i, p in enumerate(L['youdo']) if 'xp_for' in p)
    if f'youdo-{first}' in gp: return None
    top = max([int(q[6:]) for q in gp if re.fullmatch(r'youdo-\d+', q)] or [-1])
    if top != first - 1: raise ValueError(f'the page has {top + 1} You Do problems, the def file {first}')
    R.GRADE = R2.GRADE = L['grade']
    extra = os.path.join(LES, slug, 'extra.html'); x = open(extra, encoding='utf-8').read() if os.path.exists(extra) else ''; x0 = x
    steps, g3, says, tiers = {}, {}, {}, {}
    if d.get('fresh'):                                              # a lesson with no Extra Practice slides: they come after the exit ticket
        blank = f'<section data-sec="You Do"><div class="bar"><span>Extra Practice</span><small>{H.escape(L["title"], quote=False)}</small></div></section>'
        z = SLIDE_END.search(t).end(); t = t[:z] + ''.join('\n' + blank for _ in d['items']) + t[z:]
        for v in (gs, gi, notes): v += [''] * len(d['items'])
        ps = [(L['youdo'][first + n], f'youdo-{first + n}') for n in range(len(d['items']))]
        x = fresh_page(x, ps, d.get('h') or [1 / len(ps)] * len(ps))
        for name, v in (('extra', 'extra.pdf'), ('extraHtml', 'extra.html')): t = put(t, name, v)
    if d.get('more'):                                               # 1 Extra Practice problem: the new ones come before it
        old = [m for m in SEC.finditer(t) if bar(m.group(0)).startswith('Extra Practice')]; m = len(d['items'])
        if len(old) != 1: raise ValueError(f'{len(old)} Extra Practice slides, not 1')
        i = [s.start() for s in SEC.finditer(t)].index(old[0].start()); s = old[0].group(0)
        blank = f'<section data-sec="You Do">{re.search(r"<div class=.bar.*?</div>", s, re.S).group(0)}</section>\n'
        t = t[:old[0].start()] + blank * m + re.sub(r'(<b class="badge[^>]*>)1</b>', rf'\g<1>{m + 1}</b>', s, count=1) + t[old[0].end():]
        for v in (gs, gi, notes): v[i:i] = [''] * m
        for o in gp.values():
            if xp_label(o, 0): o['label'] = o['label'].replace('Extra Practice 1', f'Extra Practice {m + 1}', 1)
        cells = [x[a:b] for a, b in (cell_at(x, q) for q in re.findall(r'data-q="([^"]+)"', x))]
        ps = [(L['youdo'][first + n], f'youdo-{first + n}') for n in range(m)]
        x = fresh_page(x, ps, d.get('h') or [1 / (m + len(cells))] * (m + len(cells)), cells)
        make_room(slug, i + 1, m)
    ss = list(SEC.finditer(t)); xs = [i for i, m in enumerate(ss) if bar(m.group(0)).startswith('Extra Practice')]
    new = {}
    for n, it in enumerate(d['items']):
        p = L['youdo'][first + n]; q, old = f'youdo-{first + n}', it['for']; k = it['k']; i = xs[k]; was = ss[i].group(0)
        small = re.search(r'<small[^>]*>(.*?)</small>', was)
        s = R.xp_slide(p, k, H.unescape(small.group(1)) if small else L['title'], 'youdo')
        body = s['html'] if isinstance(s, dict) else s
        js = re.search(r'--js:(clamp\([^)]*\))', was)              # the digit boxes keep the size of this lesson's slides
        if js: body = re.sub(r'--js:clamp\([^)]*\)', '--js:' + js.group(1), body)
        if it.get('frame'): body = re.sub(r'(<div class="frame[^"]*">).*?(</div>)', lambda m: m[1] + it['frame'] + m[2], body, count=1, flags=re.S)
        new[i] = body
        g = it['guide'].replace(f'&quot;key&quot;: &quot;{old}&quot;', f'&quot;key&quot;: &quot;{q}&quot;')
        gs[i], gi[i], notes[i] = g, R.student_line(p), flat(R.teacher_notes(p))
        o = gp.get(old)
        if o and xp_label(o, k): o['label'] = f"We Do {int(old[5:]) + 1}"
        gp[q] = {'label': f'Extra Practice {k + 1}' + (' ' + '★' * p['stars'] if d.get('more') and p.get('stars') else ''), 'sec': 'You Do', 'html': g, 'intro': gi[i]}
        steps[q], g3[i + 1] = it['steps'], it['g3']
        key = SS.key(g); sec = SS.sections(g); m = re.search(r'Students say: “(.*?)”', sec.get('ELL access', ''))
        if m: says[key] = m.group(1)
        if sec.get('Tier 2-3 access'): tiers[key] = sec['Tier 2-3 access']
        at = cell_at(x, old)
        if at:
            c = x[at[0]:at[1]]; num = int(re.search(r'<span class="num">(\d+)', c).group(1))
            y = R2._tag(R2._plain(p, num) if p.get('big') else R2._cell(p, num, 'youdo'), q)
            y = W._paint_order(W._chrome_borders(R2._cap_minh_cells(R2._paper_minh(y))))
            x = x[:at[0]] + size_as(y, c) + x[at[1]:]
    for i in sorted(new, reverse=True): t = t[:ss[i].start()] + new[i] + t[ss[i].end():]
    for name, v in (('guideProblems', gp), ('guideSlides', gs), ('guideIntros', gi), ('notes', notes)): t = put(t, name, v)
    open(page, 'w', encoding='utf-8').write(t)
    if x != x0: open(extra, 'w', encoding='utf-8').write(x)
    add_steps(os.path.join(LES, 'steps-write', slug + '.json'), steps)
    set_guide3(os.path.join(LES, 'guide3', slug + '.json'), g3)
    for folder, name, v in (('students_say', 'scripts', says), ('tier23', 'lines', tiers)):
        f = os.path.join(B, folder, slug + '.json')
        if v and os.path.exists(f): edit_json(f, lambda j: j[name].update(v))
    return [extra] if x != x0 else []


def materials(D):
    """the Materials line of each new problem: lessons/materials/problems/<grade>.json, and materials_lines.json (by its hands-on steps)"""
    import materials_problems as MP
    lines = open(MP.LINES, encoding='utf-8').read(); hand = json.loads(lines); pub = {}; n = 0
    for slug, d in D.items():
        t = open(os.path.join(LES, slug, 'index.html'), encoding='utf-8').read(); g = slug.split('-')[0]
        xs = [i + 1 for i, m in enumerate(SEC.finditer(t)) if bar(m.group(0)).startswith('Extra Practice')]
        if g not in pub: pub[g] = json.load(open(os.path.join(MP.OUT, g + '.json'), encoding='utf-8'))
        e = pub[g]['lessons'].get(slug); st = dict(MP.problem_steps(os.path.join(LES, slug, 'index.html')))
        for it in d['items']:
            v = it.get('materials'); q = f"You Do (slide {xs[it['k']]})"
            if v is None or e is None: continue
            e['problems'].pop(q, None)
            for k in ('none', 'guessed'): e[k] = [x for x in e.get(k, []) if x != q]
            if v: e['problems'][q] = v
            else: e['none'].append(q)
            key = hashlib.sha1(st.get(q, '').encode('utf-8')).hexdigest()[:12]
            if q in st and sum(x == st[q] for x in st.values()) == 1: hand['lessons'].setdefault(slug, {})[key] = v; n += 1
    for g, d in pub.items(): open(os.path.join(MP.OUT, g + '.json'), 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
    open(MP.LINES, 'w', encoding='utf-8').write(json.dumps(hand, ensure_ascii=False, separators=(',', ':')) + ('\n' if lines.endswith('\n') else ''))
    return n


def check():
    n = 0
    for f in sorted(glob.glob(os.path.join(LES, '*', 'index.html'))):
        t = open(f, encoding='utf-8').read()
        if 'window.LESSON' not in t: continue
        for k in repeats(t): n += 1; print(os.path.basename(os.path.dirname(f)), 'Extra Practice', k, 'is a We Do problem')
    print(n, 'Extra Practice problem(s) that repeat a We Do problem'); return n


if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    from lessons import LESSONS
    byid = {L['id']: L for L in LESSONS}; only = [a for a in sys.argv[1:] if not a.startswith('-')]
    pages, done, bad = [], 0, 0
    for slug, d in data().items():
        if only and slug not in only: continue
        try: r = apply(slug, d, byid[d['id']])
        except Exception as e: bad += 1; print('NOT DONE', slug, type(e).__name__, e, flush=True); continue
        if r is not None: done += 1; pages += r
    print(done, 'lessons written,', bad, 'not done,', len(pages), 'Extra Practice sheets changed')
    print(materials(data()), 'Materials lines')
    if pages: open(os.path.join('/tmp', 'extra_new_pages.txt'), 'w').write('\n'.join(pages))
    if '--pdf' in sys.argv and pages:
        import fix_box_sums as F
        F.reprint([os.path.relpath(p, F.ROOT) for p in pages])
