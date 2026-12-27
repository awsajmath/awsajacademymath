"""Practice that matches the exit ticket (Tim, 24 Dec: "Make practice match the exit ticket"). Two faults, two repairs:

  new   an exit problem that students had already seen in the lesson, with the same numbers, gets new numbers (same skill)
  swap  a You Do set that never practiced the exit skill gets an Extra Practice problem of the same lesson that does;
        the You Do problem it stands for goes to that place on Extra Practice

Data: _kit/exit_match/<slug>.json
  {"id": the lesson's id, "module": its def file, "swap": [["youdo-2", "youdo-4"]],
   "new": {"exit-0": {"item": the problem's source, (OLD = the old problem) "num": {"32": "48"}, "text": [["old words", "new words"]],
                      "like": another problem whose Guide and Steps it takes, "steps", "g3", "guide": written by hand where the numbers alone do not do it}}}
`num` changes every number of the old problem's Guide, Steps and Class echo at once ("text" goes first). Then, for what is
still wrong: "fix" [[words, words]] on the result, "steps_set" new Steps lines, "best" the Best tools, "keep" the pictures of the Steps (null = none, the
Steps window draws its own), "np" the No pencil line. fixed() tidies what a change of numbers always breaks.

    change(LESSONS)                 lessons.py calls it, so every later build has the new problems
    python3 exit_match.py [slug]    writes them into the built pages in place: slides, notes, Guide, sheet.html, extra.html,
                                    guide3, steps-write, students_say, tier23, materials, papers' exit.json
    python3 exit_match.py --pdf     the same, then prints the changed sheets again
Safe to run again: a page that has its changes is left as it is (exit_match/done is kept in the page: LESSON.exitMatch).
Afterwards: add_keys.py, fit_cells.js --check, player/build_regen_matches.py, show_answers_test.js, build_assess_help.py --check.
"""
import glob, html as H, json, os, re, sys

B = os.path.dirname(os.path.abspath(__file__))
LES = os.path.dirname(B)
DATA = os.path.join(B, 'exit_match')
sys.path.insert(0, B)
import extra_new as XN

NUM = re.compile(r'(?<![\w.,#\\])\d+(?:,\d{3})*(?:\.\d+)?(?![\d])')


def data():
    return {os.path.basename(f)[:-5]: json.load(open(f, encoding='utf-8')) for f in sorted(glob.glob(os.path.join(DATA, '*.json')))}


def idx(q): return int(q.split('-')[1])
def of(L, q): return L[q.split('-')[0]][idx(q)]


def sub(v, d):
    """v (a string, a number, a list or a dict) with the words and the numbers of the new problem"""
    num, text = d.get('num', {}), d.get('text', [])
    if isinstance(v, bool) or v is None: return v
    if isinstance(v, int): return int(num.get(str(v), v)) if re.fullmatch(r'\d+', num.get(str(v), '0')) else v
    if isinstance(v, float): return float(num.get(str(v), v))
    if isinstance(v, list): return [sub(x, d) for x in v]
    if isinstance(v, dict): return {k: sub(x, d) for k, x in v.items()}
    keep = []
    def hold(s): keep.append(s); return '\0%s\0' % chr(0xE000 + len(keep) - 1)
    for a, b in text: v = v.replace(a, hold(b)) if a in v else v
    v = NUM.sub(lambda m: num.get(m.group(0), m.group(0)), v)
    return re.sub('\0(.)\0', lambda m: keep[ord(m.group(1)) - 0xE000], v)


def jumps(v):
    """[[from, to, "+step"], ...] whose jumps no longer have the size of the step: the chain again, from its start to its end"""
    try: rows = [(float(a), float(b), float(re.fullmatch(r'[+−-]?(\d+(?:\.\d+)?)', s)[1])) for a, b, s in v]
    except (TypeError, ValueError): return v
    a, b = rows[0][0], rows[-1][1]; w = rows[0][2]; n = abs(b - a) / w if w else 0
    if len({r[2] for r in rows}) > 1 or all(abs(abs(y - x) - w) < 1e-9 for x, y, _ in rows) or n != int(n) or not 0 < n <= 20: return v
    d = w if b > a else -w; num = lambda x: int(x) if x == int(x) else round(x, 4)
    return [[num(a + d * i), num(a + d * (i + 1)), v[0][2]] for i in range(int(n))]


def fixed(v):
    """what a change of numbers breaks in the data of a picture or a tool: jumps, and two choices that became the same"""
    if isinstance(v, list): return [fixed(x) for x in v]
    if not isinstance(v, dict): return v
    v = {k: fixed(x) for k, x in v.items()}
    if v.get('jumps'): v['jumps'] = jumps(v['jumps'])
    c = v.get('choices')
    if isinstance(c, list) and c and all(isinstance(x, (int, str)) for x in c) and len(set(map(str, c))) < len(c):
        a = v.get('answer'); v['choices'] = [a - 1, a, a + 1] if isinstance(a, int) else list(dict.fromkeys(c))
    return v


SEQ = re.compile(r'(?<![\w.,/$] )(?<![\w.,/])\d+(?:, \d+){2,}(?![\w/]|, ?\d)')


def counts(s):
    """"10, 20, 30, 90": a skip count that lost its middle gets it back"""
    def full(m):
        a = [int(x) for x in m[0].split(', ')]; d = a[0]
        if d < 2 or any(a[i] != d * (i + 1) for i in range(len(a) - 1)) or a[-1] % d or not len(a) < a[-1] / d <= 12: return m[0]
        return ', '.join(str(d * (i + 1)) for i in range(a[-1] // d))
    return SEQ.sub(full, s)


MISS = []                                                          # "fix" words that are nowhere in the problem


def words(s, it, seen=None):
    for a, b in it.get('fix', []):
        if a in s:
            s = s.replace(a, b)
            if seen is not None: seen.add(a)
    return s


def guide_of(g, it, seen=None):
    """a Guide text (words, or the HTML of a page) for the new problem"""
    g = sub(g, dict(it, text=[['Tier 2-3', 'Tier 2-3']] + it.get('text', [])))
    if it.get('np'): g = re.sub(r'(?<=data-np=")[^"]*', lambda m: H.escape(json.dumps(dict(it['np'], **{k: x for k, x in json.loads(H.unescape(m[0])).items() if k == 'key'}), ensure_ascii=False)), g)
    g = words(g, it, seen)
    for name, v in (it.get('sections') or {}).items():             # "Watch for": words, or [a new name, words]
        name2, v = v if isinstance(v, list) else (name, v)
        g = re.sub(rf'<h4>{re.escape(name)}</h4><p>.*?</p>', lambda m: f'<h4>{name2}</h4><p>{v}</p>', g, count=1, flags=re.S)
    def attr(m):
        try: j = json.loads(H.unescape(m[2]))
        except ValueError: return m[0]
        n = fixed(j)
        return m[0] if n == j else f'{m[1]}="{H.escape(json.dumps(n, ensure_ascii=False))}"'
    g = re.sub(r'>[^<]+<', lambda m: counts(m[0]), g)
    g = re.sub(r'(data-[\w-]+)="((?:\{|\[)[^"]*)"', attr, g)
    return best(g, it['best']) if it.get('best') else g            # "best": the Best tools written by hand


def best(g, v): return re.sub(r'data-best="[^"]*"', lambda m: f'data-best="{H.escape(json.dumps(v, ensure_ascii=False))}"', g)


def steps_of(s, it, seen=None):
    """the Steps of the new problem"""
    s = fixed(json.loads(words(json.dumps(sub(s, it), ensure_ascii=False), it, seen))); s.update(it.get('steps_set') or {})
    for k in ('steps', 'say', 'why'):
        if k in s: s[k] = [counts(x) for x in s[k]] if isinstance(s[k], list) else counts(s[k])
    if it.get('steps'): s = dict(it['steps'])
    if 'keep' in it:
        s.pop('pic', None); s.pop('keep', None)
        if it['keep']: s['keep'] = it['keep']
    for k in ('keep', 'pic'):                                      # rings and lines drawn on the old picture have the old places (Steps written by hand were drawn on the new one)
        if k in s and 'keep' not in it and not it.get('steps') and '"own"' in json.dumps(s[k]): del s[k]
    if 'pic' in s: s['pic'].pop('fp', None)
    return s


def answers(work, *vals):
    """the work line with each box's own answer written in it (for answers the box reader cannot tell apart)"""
    it = iter(vals)
    return re.sub(r'(<span class="box[^"]*")(></span>)', lambda m: f'{m[1]} data-an="{next(it)}"{m[2]}', work)


def change(lessons, main=None):
    """the def lists with the swaps and the new exit problems (once)"""
    by = {L.get('id'): L for L in lessons}
    for slug, d in data().items():
        L = by.get(d['id'])
        m = main if d['module'] == 'lessons' else sys.modules.get('defs.' + d['module'])
        if L is None or m is None or L.get('_exit_match'): continue
        L['_exit_match'] = True
        ns = m if isinstance(m, dict) else vars(m); Y = L['youdo']; was = {k: list(L[k]) for k in ('ido', 'wedo', 'youdo', 'exit')}
        for a, b in d.get('swap', []):
            i, j = idx(a), idx(b); A, B = L[a.split('-')[0]], L[b.split('-')[0]]   # an Extra Practice problem can be the lesson's exit-1
            flags = [{k: X[x][k] for k in ('extra', 'xp_for') if k in X[x]} for X, x in ((A, i), (B, j))]
            star = A[i].get('stars'); A[i], B[j] = B[j], A[i]
            if not A[i].get('stars') and star: A[i] = dict(A[i], stars=star)
            for X, x, f in ((A, i, flags[0]), (B, j, flags[1])):     # the place is on the sheet or on Extra Practice, not the problem
                X[x] = {k: v for k, v in X[x].items() if k not in ('extra', 'xp_for')}; X[x].update(f)
        for q, it in d.get('new', {}).items():
            old = of(was, it.get('like', q)); p = eval('(' + it['item'] + ')', dict(ns, OLD=old, AN=answers)); now = of(L, q)
            p.update({k: now[k] for k in ('extra', 'xp_for') if k in now})
            p['guide'] = it.get('guide') or guide_of(old.get('guide', ''), it); L['exit' if q.startswith('exit') else 'youdo'][idx(q)] = p


# ---------- the pages ----------
CELL = re.compile(r'<div class="ecell">.*?(?=<div class="ecell">|</div><div class="tick">)', re.S)
BODY = re.compile(r'(<b class="badge pb">\d+</b>)(.*)(</section>)$', re.S)


def exit_lines(guide, d):
    """the whole-lesson Guide's list of what each Exit problem shows, with the new problems"""
    was = guide.get('Exit', '')
    for q, it in d.get('new', {}).items():
        n = iter(range(99)); k = idx(q)
        if it.get('line'): guide['Exit'] = re.sub(r'<li>.*?</li>', lambda m: f"<li>{it['line']}</li>" if next(n) == k else m[0], guide['Exit'], flags=re.S)
    return guide.get('Exit', '') != was


def rekey(g, a, b): return g.replace(f'&quot;key&quot;: &quot;{a}&quot;', f'&quot;key&quot;: &quot;{b}&quot;')


def places(t, gp):
    """{problem id: index of its slide}, from the labels of the page"""
    out = {}; ss = [m.group(0) for m in XN.SEC.finditer(t)]; at = {}
    for i, s in enumerate(ss):
        m = re.search(r'<b class="badge pb">(\d+)</b>', s)
        if m and XN.bar(s) in ('You Do', 'Extra Practice'): at[XN.bar(s), int(m.group(1))] = i
    ex = next((i for i, s in enumerate(ss) if s.startswith('<section data-sec="Exit"')), None)
    for q, v in gp.items():
        m = re.match(r'(You Do|Extra Practice) (\d+)(?!\d)', v.get('label', ''))
        if m and (m[1], int(m[2])) in at: out[q] = at[m[1], int(m[2])]
        elif re.match(r'Exit \d', v.get('label', '')): out[q] = ex
    return out


def full(c): return ' full' in re.search(r'class="([^"]*)"', c)[1]


def built(q, p, num, kind, wide, R2, G):
    """the printed cell of a new problem, through the same steps as a page of render_sheet2"""
    c = R2.flatten_svgs(R2._tag(R2._plain(p, num) if p.get('big') else R2._cell(p, num, kind), q))
    if wide != full(c): c = re.sub(r' full\b', '', c, count=1) if full(c) else re.sub(r'class="((?:hasgrid |chbot |sidel )?)cell\b', r'class="\1cell full', c, count=1)
    side = R2.side_lines(c) if wide and not p.get('lc') else None        # (a challenge problem: lesson_challenge/fit_lines.js)
    c = R2._num_space(side or R2._answers(c, G, 164 if wide else 84)[0], G, avail=100 if side else 172 if wide else 84, hmax=64 if wide else 60)
    c = R2.RH.stack_fracs(R2.flatten_svgs(R2.flexcells(R2._num_space(c, G, 1, 180))))
    return R2._AB.given_points(R2.left_boxes(c if p.get('lc') else R2.lettered_choices(c), G))


def pictures(c, x):
    """each picture of a cell under its own number on the page x (fit_cells.js finds it by that)"""
    n = [max([int(k) for k in re.findall(r'data-wp="(\d+)"', x)] or [0])]; d = [0]
    def tag(m):
        if m[0] == '</svg>': d[0] -= 1; return m[0]
        d[0] += 1
        if d[0] > 1: return m[0]
        n[0] += 1; return re.sub(r'<svg(?: data-wp="\d+")?', f'<svg data-wp="{n[0]}"', re.sub(r' data-wp="\d+"', '', m[0]), count=1)
    return re.sub(r'<svg\b[^>]*>|</svg>', tag, c)


def cell(x, q, p, kind, W, R2, G, moved=None):
    """a printed page with the cell of problem q written again; moved = the printed cell the problem had before (a problem
    that changed places keeps it when its new place is as wide as the old one)"""
    at = XN.cell_at(x, q)
    if not at: return x
    c = x[at[0]:at[1]]; num = int(re.search(r'<span class="num">(\d+)', c).group(1))
    if moved and full(moved) == full(c):
        y = re.sub(r'data-q="[^"]*"', f'data-q="{q}"', re.sub(r'(<span class="num">)\d+', rf'\g<1>{num}', moved, count=1), count=1)
        star = re.search(r'<span class="stars">[^<]*</span>', c)
        if star and 'class="stars"' not in y: y = re.sub(r'(<span class="num">\d+</span>)', lambda m: m[1] + star[0], y, count=1)
    else:
        y = W._paint_order(W._chrome_borders(R2._cap_minh_cells(R2._paper_minh(built(q, p, num, kind, full(c), R2, G)))))
        y = XN.size_as(y, c)
    return x[:at[0]] + pictures(y, x) + x[at[1]:]


def exit_slide(L, on):
    import render_html as R
    S = R.build(L, youdo=[], extra=[], exits=on)
    return next(s['html'] for s in S if s['html'].startswith('<section data-sec="Exit"'))


def apply(slug, d, L):
    import render_html as R, render_sheet2 as R2, render_sheet_weasy as W, students_say as SS
    page = os.path.join(LES, slug, 'index.html'); t = open(page, encoding='utf-8').read()
    mark = json.dumps({'swap': d.get('swap', []), 'new': sorted(d.get('new', {}))})
    if f'<!--exit-match {mark}-->' in t: return None
    if '<!--exit-match' in t: raise ValueError('the page has other changes of exit_match already')
    R.GRADE = R2.GRADE = L['grade']
    names = ('guideProblems', 'guideSlides', 'guideIntros', 'notes'); gp, gs, gi, notes = (SS.field(t, n)[2] for n in names)
    ss = [m.group(0) for m in XN.SEC.finditer(t)]; where = places(t, gp)
    steps_f = os.path.join(LES, 'steps-write', slug + '.json'); g3_f = os.path.join(LES, 'guide3', slug + '.json')
    st = json.load(open(steps_f, encoding='utf-8')) if os.path.exists(steps_f) else {}
    g3 = {e['n']: e for e in json.load(open(g3_f, encoding='utf-8'))['slides']} if os.path.exists(g3_f) else {}
    st0 = json.dumps(st, ensure_ascii=False); g3new = {}; says, tiers = {}, {}
    sheets = {f: open(os.path.join(LES, slug, f), encoding='utf-8').read() for f in ('sheet.html', 'extra.html') if os.path.exists(os.path.join(LES, slug, f))}
    old = dict(sheets); mat = {}; was_gp, was_st = dict(gp), dict(st)
    line = lambda e: {'say': e['say'], 'ask': e['ask'], 'right': e['look_for']['right'], 'mistake': e['look_for']['mistake']}
    for a, b in d.get('swap', []):
        i, j = where[a], where[b]; A, C = BODY.search(ss[i]), BODY.search(ss[j])
        clamp = [re.search(r'--js:(clamp\([^)]*\))', x) for x in (ss[i], ss[j])]
        fit = lambda body, c: re.sub(r'--js:clamp\([^)]*\)', '--js:' + c.group(1), body) if c else body
        ss[i], ss[j] = ss[i][:A.start(2)] + fit(C[2], clamp[0]) + '</section>', ss[j][:C.start(2)] + fit(A[2], clamp[1]) + '</section>'
        if '★' not in gp[b]['label'] and '★' in gp[a]['label']:       # every You Do problem shows its stars
            ss[i] = ss[i].replace('<div class="prompt">', '<div class="prompt">' + re.sub(r'^\D+\d+\s*', '', gp[a]['label']) + ' ', 1)
        va, vb = gp[a], gp[b]; stars = [re.sub(r'^\D+\d+', '', v['label']) for v in (va, vb)]; stars[1] = stars[1] or stars[0]
        la, lb = (re.match(r'\D+\d+', v['label'])[0] for v in (va, vb))
        gp[a] = dict(vb, label=la + stars[1], html=rekey(vb['html'], b, a)); gp[b] = dict(va, label=lb + stars[0], html=rekey(va['html'], a, b))
        gs[i], gs[j] = rekey(gs[j], b, a), rekey(gs[i], a, b); gi[i], gi[j] = gi[j], gi[i]; notes[i], notes[j] = notes[j], notes[i]
        x, y = st.get(a), st.get(b)
        for q, v in ((a, y), (b, x)):
            if v is None: st.pop(q, None)
            else: st[q] = v
        if i + 1 in g3 and j + 1 in g3: g3new[i + 1], g3new[j + 1] = line(g3[j + 1]), line(g3[i + 1])
        mat.setdefault('swap', []).append((i + 1, j + 1))
        at = {q: next((x[k[0]:k[1]] for x in old.values() for k in [XN.cell_at(x, q)] if k), None) for q in (a, b)}
        for q, r in ((a, b), (b, a)):
            for f in sheets: sheets[f] = cell(sheets[f], q, of(L, q), 'youdo', W, R2, L['grade'], at[r])
    ans = next((i for i, s in enumerate(ss) if XN.bar(s) == 'You Do answers'), None)
    new_y = [q for q in d.get('new', {}) if q.startswith('youdo')]
    if (d.get('swap') or new_y) and ans is not None:                          # the answers of the You Do set, on one slide
        on = sorted((q for q, v in gp.items() if q.startswith('youdo-') and v['label'].startswith('You Do')), key=lambda q: int(re.search(r'\d+', gp[q]['label'])[0]))
        full = R.build(L, youdo=[idx(q) for q in on], extra=[], exits=[0])
        fresh = next(s for s in full if XN.bar(s['html']) == 'You Do answers')
        was = re.findall(r'<li\b.*?</li>', ss[ans], re.S); now = re.findall(r'<li\b.*?</li>', fresh['html'], re.S)
        if len(was) != len(now): raise ValueError('You Do answers: %d lines on the page, %d in the def file' % (len(was), len(now)))
        for q, a, b in zip(on, was, now):
            if q in new_y or any(q in p for p in d.get('swap', [])): ss[ans] = ss[ans].replace(a, b, 1)
        if ans + 1 in g3:
            e = line(g3[ans + 1]); n = 0
            for n, q in enumerate(on, 1):                          # "1: 24 · 2: 8": the answers of the problems that changed
                if q not in new_y and not any(q in p for p in d.get('swap', [])): continue
                a = H.unescape(re.sub(r'</?[a-z][^>]*>', '', L['youdo'][idx(q)]['a'])).strip()
                e['right'] = re.sub(rf'(^|· ){n}: .*?(?= · {n + 1}: |$)', lambda m: f'{m[1]}{n}: {a}', e['right'], count=1)
            e.update(d.get('answers3') or {}); g3new[ans + 1] = e
    for q, it in d.get('new', {}).items():
        seen = set(); i = where[q]; p = of(L, q); v = gp[q]; w = was_gp[it.get('like', q)]
        g = it.get('page_guide') or rekey(guide_of(w['html'], it, seen), it.get('like', q), q); intro = R.student_line(p) if it.get('guide') else words(sub(w['intro'], it), it, seen)
        if XN.bar(ss[i]).startswith('Exit'):
            on = sorted((x for x, w in gp.items() if x.startswith('exit-') and w['label'].startswith('Exit')), key=idx)
            fresh = exit_slide(L, [idx(x) for x in on]); k = on.index(q)
            was, now = CELL.findall(ss[i]), CELL.findall(fresh)
            if len(was) != len(on) or len(now) != len(on): raise ValueError('Exit slide: %d cells, %d in the def file' % (len(was), len(now)))
            js = re.search(r'--js:(clamp\([^)]*\))', was[k]); c = re.sub(r'--js:clamp\([^)]*\)', '--js:' + js.group(1), now[k]) if js else now[k]
            ss[i] = ss[i].replace(was[k], c, 1)
            m = re.search(r'(<div class="answer[^>]*>)(.*?)(</div></section>)$', ss[i], re.S); f = re.search(r'<div class="answer[^>]*>(.*?)</div></section>$', fresh, re.S)
            ss[i] = ss[i][:m.start(2)] + f[1] + ss[i][m.end(2):]
            notes[i] = re.sub(r'(ANSWERS: ).*', lambda m: m[1] + ' | '.join(L['exit'][idx(x)]['a'] for x in on), notes[i], count=1, flags=re.S)
        elif q.startswith('youdo'):
            fresh = next(s['html'] for s in R.build(L, youdo=[idx(q)], extra=[], exits=[0]) if XN.bar(s['html']) == 'You Do'); A, C = BODY.search(ss[i]), BODY.search(fresh)
            ss[i] = ss[i][:A.start(2)] + C[2] + '</section>'; gi[i], notes[i] = intro, XN.flat(R.teacher_notes(p))
        for a, b in it.get('cell', []):                            # a box of the slide that needs its own drawing
            if a not in ss[i]: raise ValueError(f'{q}: not on its slide: {a[:60]}')
            ss[i] = ss[i].replace(a, b, 1)
        if v['html'] in gs[i]: gs[i] = gs[i].replace(v['html'], g, 1)
        elif gs[i]:                                                # an old tool fix changed only the slide's copy: the whole box is new
            m = re.search(rf'(<div class="gqh">{re.escape(re.match(r"[^·★]*", v["label"])[0].strip())}</div>)(.*?)(</div>)(?=<div class="gq">|$)', gs[i], re.S)
            if not m: raise ValueError(f'{q}: its Guide is not on the Guide of its slide')
            gs[i] = gs[i][:m.start(2)] + g + gs[i][m.end(2):]
        gp[q] = dict(v, html=g, intro=intro)
        if it.get('like', q) in was_st: st[q] = steps_of(was_st[it.get('like', q)], it, seen)
        elif it.get('steps'): st[q] = it['steps']
        MISS.extend((slug, q, a) for a, _ in it.get('fix', []) if a not in seen and '&quot;' not in a and H.escape(a) not in seen)
        if i + 1 in g3 and it.get('g3'): g3new[i + 1] = dict(line(g3new.get(i + 1) and {'say': g3new[i + 1]['say'], 'ask': g3new[i + 1]['ask'], 'look_for': g3new[i + 1]} or g3[i + 1]), **it['g3'])
        key = SS.key(g); sec = SS.sections(g); m = re.search(r'Students say: “(.*?)”', sec.get('ELL access', ''))
        if m: says[key] = m.group(1)
        if sec.get('Tier 2-3 access'): tiers[key] = sec['Tier 2-3 access']
        for f in sheets: sheets[f] = cell(sheets[f], q, p, q.split('-')[0], W, R2, L['grade'])
    it = iter(ss); t = XN.SEC.sub(lambda m: next(it), t)
    whole = SS.field(t, 'guide')[2] if any('line' in x for x in d.get('new', {}).values()) else None
    if whole and exit_lines(whole, d): t = XN.put(t, 'guide', whole)
    for name, v in zip(names, (gp, gs, gi, notes)): t = XN.put(t, name, v)
    t = t.rstrip('\n') + f'\n<!--exit-match {mark}-->\n'
    open(page, 'w', encoding='utf-8').write(t); rows(slug, d, was_gp)
    if json.dumps(st, ensure_ascii=False) != st0: set_steps(steps_f, st)
    if g3new: XN.set_guide3(g3_f, g3new)
    for folder, name, v in (('students_say', 'scripts', says), ('tier23', 'lines', tiers)):
        f = os.path.join(B, folder, slug + '.json')
        if v and os.path.exists(f): XN.edit_json(f, lambda j: j[name].update(v))
    for q, it in d.get('new', {}).items():
        if 'materials' in it and not q.startswith('exit'): set_materials(slug, where[q] + 1, it['materials'])   # an exit's: exit_materials()
    if mat: swap_materials(slug, mat['swap'])
    paper = os.path.join(LES, 'papers', slug, 'exit.json')
    if d.get('new') and os.path.exists(paper):                     # the Exit ticket as a paper deck
        new = {x['id']: x for x in R.exit_paper(L, slug)['items']}; want = [f'{L["id"]}-exit-{idx(q) + 1}' for q in d['new'] if q.startswith('exit')]
        XN.edit_json(paper, lambda j: j.update(items=[new[x['id']] if x['id'] in want else x for x in j['items']]))
    out = [os.path.join(LES, slug, f) for f in sheets if sheets[f] != old[f]]
    for f in out: open(f, 'w', encoding='utf-8').write(sheets[os.path.basename(f)])
    return out


GB = re.compile(r'<div class="gbest"[^>]*></div>|<div class="gbest"[^>]*>.*?</div>', re.S)


def rows(slug, d, was_gp, write=True):
    """the Guide of two slides holds each problem once more: the You Do answers (all of it) and the Exit ticket (its Best tools
    row). Both get the problem as it is now. Safe to run again. [(problem, row before, row after)].
    was_gp = the Guide of each problem before the change"""
    import students_say as SS
    page = os.path.join(LES, slug, 'index.html'); t = open(page, encoding='utf-8').read(); mark = '<!--exit-match-rows-->'
    if mark in t: return []
    gp, gs = (SS.field(t, n)[2] for n in ('guideProblems', 'guideSlides')); ss = [m.group(0) for m in XN.SEC.finditer(t)]; out = []
    where = places(t, gp); ans = next((i for i, s in enumerate(ss) if XN.bar(s) == 'You Do answers'), None)
    todo = [(a, gp[b]['html'], b) for a, b in d.get('swap', [])]
    if ans is not None and gs[ans]:
        for a, was, b in todo:
            old = next((x for x in (was, rekey(was, b, a)) if x in gs[ans]), None)
            if old: gs[ans] = gs[ans].replace(old, gp[a]['html'], 1)
            elif gp[a]['html'] not in gs[ans]: print('  not on the answers Guide:', slug, a)
        for q in d.get('new', {}):
            if not q.startswith('youdo') or gp[q]['html'] in gs[ans]: continue
            if was_gp[q]['html'] in gs[ans]: gs[ans] = gs[ans].replace(was_gp[q]['html'], gp[q]['html'], 1)
            else: print('  not on the answers Guide:', slug, q)
    for q, it in d.get('new', {}).items():
        if not q.startswith('exit') or not gs[where[q]]: continue
        g = gs[where[q]]; at = g.index(gp[q]['html']); head = g.rfind('<div class="gqh">', 0, at); m = GB.search(g, head, at)
        if not m: continue
        src = GB.search(gp[it['like']]['html']) if it.get('like') else m
        row = best(m[0], it['best']) if it.get('best') else guide_of(src[0], it) if src else m[0]
        out.append((q, m[0], row)); gs[where[q]] = g[:m.start()] + row + g[m.end():]
    t = XN.put(t, 'guideSlides', gs).rstrip('\n') + '\n' + mark + '\n'
    if write: open(page, 'w', encoding='utf-8').write(t)
    return out


def set_steps(path, st):
    """the changed problems of a steps-write file; the other problems stay as they are, letter for letter"""
    t = open(path, encoding='utf-8').read(); was = json.loads(t)
    line = lambda k, v: f'  {XN.dump(k)}: ' + (json.dumps(v, ensure_ascii=False, indent=1).replace('\n', '\n  ') if isinstance(v, list) and v and all(isinstance(x, str) for x in v) else XN.dump(v))
    gone = {q: v for q, v in st.items() if q not in was}
    for q, v in was.items():
        m = re.search(r'^ "%s": \{\n.*?^ \}' % q, t, re.S | re.M)
        if st.get(q) == v: continue
        if not m: t = json.dumps(st, ensure_ascii=False, indent=1) + '\n'; gone = {}; break
        if q in st: t = t[:m.start()] + f' "{q}": {{\n' + ',\n'.join(line(k, x) for k, x in st[q].items()) + '\n }' + t[m.end():]
        else: t = re.sub(r',(\s*\}\s*)$', r'\1', t[:m.start()] + re.sub(r'^,?\n', '', t[m.end():]))
    open(path, 'w', encoding='utf-8').write(t)
    if gone: XN.add_steps(path, gone)
    assert json.load(open(path, encoding='utf-8')) == st, path


def swap_materials(slug, pairs):
    """lessons/materials/problems/<grade>.json names a problem by its slide: "You Do (slide 17)" """
    f = os.path.join(LES, 'materials', 'problems', slug.split('-')[0] + '.json'); t = open(f, encoding='utf-8').read(); j = json.loads(t)
    e = j['lessons'].get(slug)
    if not e: return
    m = {f'You Do (slide {a})': f'You Do (slide {b})' for p in pairs for a, b in (p, p[::-1])}
    e['problems'] = {m.get(k, k): v for k, v in e['problems'].items()}
    for k in ('none', 'guessed'):
        if k in e: e[k] = [m.get(x, x) for x in e[k]]
    open(f, 'w', encoding='utf-8').write(json.dumps(j, ensure_ascii=False, separators=(',', ':')) + '\n')


def set_materials(slug, n, v):
    """the Materials line of a new You Do problem"""
    f = os.path.join(LES, 'materials', 'problems', slug.split('-')[0] + '.json'); j = json.load(open(f, encoding='utf-8')); e = j['lessons'].get(slug)
    if not e: return
    e['problems'][f'You Do (slide {n})'] = v
    open(f, 'w', encoding='utf-8').write(json.dumps(j, ensure_ascii=False, separators=(',', ':')) + '\n')


def exit_materials():
    """the Materials line of each new exit problem: lessons/materials/problems/<grade>.json ("Exit 1"), and
    materials_lines.json (by its hands-on steps), so a later build keeps it"""
    import hashlib, materials_problems as MP
    lines = open(MP.LINES, encoding='utf-8').read(); hand = json.loads(lines); pub = {}; n = 0
    for slug, d in data().items():
        new = {f'Exit {idx(q) + 1}': it['materials'] for q, it in d.get('new', {}).items() if q.startswith('exit') and 'materials' in it}
        if not new: continue
        g = slug.split('-')[0]
        if g not in pub: pub[g] = json.load(open(os.path.join(MP.OUT, g + '.json'), encoding='utf-8'))
        e = pub[g]['lessons'][slug]; st = dict(MP.problem_steps(os.path.join(LES, slug, 'index.html')))
        for q, v in new.items():
            n += e['problems'].get(q) != v; e['problems'][q] = v
            for k in ('none', 'guessed'): e[k] = [x for x in e.get(k, []) if x != q]
            if q in st and sum(x == st[q] for x in st.values()) == 1: hand['lessons'].setdefault(slug, {})[hashlib.sha1(st[q].encode('utf-8')).hexdigest()[:12]] = v
    for g, d in pub.items(): open(os.path.join(MP.OUT, g + '.json'), 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
    open(MP.LINES, 'w', encoding='utf-8').write(json.dumps(hand, ensure_ascii=False, separators=(',', ':')) + ('\n' if lines.endswith('\n') else ''))
    return n


if __name__ == '__main__':
    from lessons import LESSONS
    byid = {L['id']: L for L in LESSONS}; only = [a for a in sys.argv[1:] if not a.startswith('-')]; pages, done, bad = [], 0, 0
    for slug, d in data().items():
        if only and slug not in only: continue
        try: r = apply(slug, d, byid[d['id']])
        except Exception as e: bad += 1; print('NOT DONE', slug, type(e).__name__, e, flush=True); continue
        if r is not None: done += 1; pages += r
    for m in MISS: print('NOT FOUND', *m)
    print(exit_materials(), 'Materials lines changed')
    print(done, 'lessons written,', bad, 'not done,', len(pages), 'sheets changed')
    if pages: open('/tmp/exit_match_pages.txt', 'a').write('\n'.join(pages) + '\n')
    if '--pdf' in sys.argv and pages:
        import fix_box_sums as F
        F.reprint([os.path.relpath(p, F.ROOT) for p in pages])
