"""Answer-box rollout for published lessons, one grade at a time (Tim approved 4 Dec: every number answer with a known
answer in the joined digit box, on sheets, slides, assessments and keys). No full render_site.py: that drifts content
(it drops the Tier 2 teacher notes and tool data added after publishing). Instead, for each lesson:

  1. sheet and Extra Practice: printed again (render_sheet_weasy) into a scratch folder. They replace the published ones
     only when every problem is the same one in the same place (the same data-q list) with the same words; else the
     published pages are converted in place (answer_boxes.digits: boxes that already know their number).
  2. slides: each slide section is built again (render_html.build, with the published sheet's plan) and replaces the
     published section only when its words are the same; the lesson's teacher wording, notes and tool data are kept.
     The player page gets the Check labels 5, 6, 7 (the player's own slide fill makes problems fill the slide).
  3. index.html: the sheet positions (sheetMap) follow the new sheet.

    python3 lessons/_kit/rollout_boxes.py [-j N] PREFIX|slug ...     e.g.  -j 4 g4-
Prints one line per lesson and a summary; writes rollout_<prefix>.json in the scratch folder given by $ROLLOUT_TMP.
"""
import difflib
import os, re, sys, io, json, shutil, tempfile, contextlib, multiprocessing as mp

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
SITE = os.path.abspath(os.path.join(B, '..'))


CELL = r'<div data-q="([^"]+)"[^>]*\bclass="[^"]*\bcell\b'


def _qs(html):
    return re.findall(CELL, html or '')


def _words(s):
    """the words of a page part without its boxes, pictures, styles and badges (to tell a box-only change)."""
    s = re.sub(r'<b class="gdp">\.</b>', '.', s)                       # a given decimal's bold point
    s = re.sub(r'<(style|script|svg|template)\b.*?</\1>', ' ', s, flags=re.S)
    s = re.sub(r'<b class="badge[^"]*">[^<]*</b>', ' ', s)
    s = re.sub(r'<span class="(?:num|L)">[^<]*</span>', ' ', s)        # numbers of problems, choice letters (A, B, C)
    s = re.sub(r'<div class="sbelow".*?</div>', ' ', s, flags=re.S)
    s = re.sub(r'<span class="(?:jbox|box dstrip)"[^>]*>(?:<span class="(?:j[dsp]|dc|dsep|dpt)[^"]*"[^>]*>(?:<span class="kd[^"]*">[^<]*</span>|[^<]*)</span>)*</span>', ' ', s)
    s = re.sub(r'<span class="(?:sbox|box)[^"]*"[^>]*>(?:<span class="kan">[^<]*</span>)?</span>', ' ', s)
    s = re.sub(r'<[^>]+>', ' ', s).replace('___', ' ').replace('&nbsp;', ' ')
    return re.sub(r'\s+', ' ', s).strip()


def _cells_words(html):
    body = html[html.find('<body'):]
    ms = list(re.finditer(CELL, body))
    return [(m.group(1), _words(body[m.start():ms[k + 1].start() if k + 1 < len(ms) else len(body)].split('<div class="pfoot">')[0]))
            for k, m in enumerate(ms)]


def one(sl):
    with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
        import render_html as R, render_site as RS, render_sheet_weasy as RW, answer_boxes as AB
        from lessons import LESSONS
    D = os.path.join(SITE, sl)
    L = next((L for L in LESSONS if RS.slug(L) == sl), None)
    if L is None: return sl, {'error': 'no lesson def'}
    rep = {}
    old_sheet = open(os.path.join(D, 'sheet.html'), encoding='utf-8').read()
    xp = os.path.join(D, 'extra.html')
    old_extra = open(xp, encoding='utf-8').read() if os.path.exists(xp) else ''
    # ---- 1. the sheet and Extra Practice (SLIDES_ONLY=1: left as they are)
    slides_only = os.environ.get('SLIDES_ONLY') == '1'
    tmp = tempfile.mkdtemp(prefix='ab_', dir=os.environ.get('ROLLOUT_TMP'))
    try:
        if slides_only: raise StopIteration
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            r = RW.build_pdf(L, os.path.join(tmp, 'sheet.pdf'))
        new_sheet = open(os.path.join(tmp, 'sheet.html'), encoding='utf-8').read()
        new_extra = open(os.path.join(tmp, 'extra.html'), encoding='utf-8').read() if os.path.exists(os.path.join(tmp, 'extra.html')) else ''
        same = (_cells_words(old_sheet) == _cells_words(new_sheet) and _cells_words(old_extra) == _cells_words(new_extra)
                and bool(new_extra) == bool(old_extra))
    except StopIteration:
        same, r = False, None
    except Exception as e:
        same, r = False, None; rep['sheet_error'] = f'{type(e).__name__}: {e}'
    if slides_only:
        rep['sheet'] = 'left as it is'
    elif same:
        for f in ('sheet.html', 'sheet.pdf', 'extra.html', 'extra.pdf'):
            if os.path.exists(os.path.join(tmp, f)): shutil.copy(os.path.join(tmp, f), os.path.join(D, f))
        rep['sheet'] = 're-printed'
    else:
        if r is not None:
            a, b = _cells_words(old_sheet) + _cells_words(old_extra), _cells_words(new_sheet) + _cells_words(new_extra)
            diff = [x for x, y in zip(a, b) if x != y] or (['plan'] if len(a) != len(b) else [])
            rep['sheet_why'] = (diff[0][0] + ': ' + diff[0][1][:80]) if diff and diff[0] != 'plan' else 'the problem plan differs'
        for f, h in (('sheet.html', old_sheet), ('extra.html', old_extra)) if not slides_only else ():
            if not h: continue
            h2 = AB.digits(h)
            if h2 != h:
                open(os.path.join(D, f), 'w', encoding='utf-8').write(h2)
                AB.reprint(os.path.join(D, f))
        rep['sheet'] = 'converted in place'
        r = None
    shutil.rmtree(tmp, ignore_errors=True)
    # ---- 2. the slides
    ip = os.path.join(D, 'index.html'); page = open(ip, encoding='utf-8').read()
    qs = _qs(old_sheet if not same else new_sheet)
    yk = sorted(int(q.split('-')[1]) for q in qs if q.startswith('youdo-'))
    ek = sorted(int(q.split('-')[1]) for q in qs if q.startswith('exit-')) or None
    # the Extra Practice slides, in order: the published guide labels them (it also has the ones only on the slides)
    xl = sorted((int(n), k, int(i)) for k, i, n in re.findall(r'"(wedo|youdo|exit)-(\d+)": \{"label": "Extra Practice (\d+)', page))
    xk = [(k, i) for _, k, i in xl] if xl else [(q.split('-')[0], int(q.split('-')[1])) for q in _qs(old_extra if not same else new_extra)]
    img = os.path.join(D, 'img')
    def visual(p, cls='vis'):                          # render_site's pictures (files in img/, or the redrawn svg)
        if p.get('img'):
            key = p['img'][:-4]
            if (R.REDRAW or p.get('redraw') or key in RS.REDRAW_KEYS) and key in RS.FRESH:
                return f'<div class="{cls}">{RS.FRESH[key]}</div>'
            if not os.path.exists(os.path.join(img, p['img'])):
                os.makedirs(img, exist_ok=True); shutil.copy(os.path.join(B, 'img', p['img']), os.path.join(img, p['img']))
            return f'<div class="{cls}"><img src="img/{p["img"]}" alt=""></div>'
        if p.get('svg'): return f'<div class="{cls}">{p["svg"]}</div>'
        o = R.outer_svg(p.get('q', ''))
        return f'<div class="{cls}">{o}</div>' if o else ''
    R.visual = visual
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        S = R.build(L, yk, xk, ek)
    old = list(re.finditer(r'<section data-sec="[^"]*">.*?</section>', page, re.S))
    rep['slides'] = len(old)
    # pair the built slides with the published ones by part and bar title (the builder can make more You Do slides than
    # a published deck has: those parts stay as published, the slide count never changes)
    key = lambda h: (re.search(r'data-sec="([^"]*)"', h).group(1), (re.search(r'class="bar"[^>]*><span>(.*?)</span>', h) or [0, ''])[1])
    pairs = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [key(m.group(0)) for m in old], [key(x['html']) for x in S], autojunk=False).get_opcodes():
        if op == 'equal': pairs += [(i1 + t, j1 + t) for t in range(i2 - i1)]
    if len(old) != len(S): rep['slides_why'] = f'{len(old)} published slides, {len(S)} built; {len(pairs)} paired'
    yp = re.search(r'Turn to page (\d+)\.', page)
    out, pos, changed, kept = [], 0, 0, []
    for k, j in pairs:
        m = old[k]; h = S[j]['html']
        if yp: h = h.replace('Turn to page 3.', f'Turn to page {yp.group(1)}.')
        out.append(page[pos:m.start()]); pos = m.end()
        if h == m.group(0): out.append(h); continue
        if _words(h) == _words(m.group(0)): out.append(h); changed += 1
        else: out.append(m.group(0)); kept.append(k + 1)
    out.append(page[pos:]); page = ''.join(out)
    if kept: rep['slides_kept'] = kept
    rep['slides_changed'] = changed
    # player page: the fit script; Check labels numbered on from the warm-up; sheet positions
    nw = len(R.warm4(L))
    page = re.sub(r'(gqh\\?">|"label": ")Check ([A-F])(?=<|")', lambda m: f'{m.group(1)}Check {nw + 1 + ord(m.group(2)) - 65}', page)
    if same and r is not None and r.get('map'):
        page = re.sub(r'"sheetMap": \[.*?\](?=, "guideProblems")', lambda m: '"sheetMap": ' + json.dumps(r['map'], ensure_ascii=False), page, count=1, flags=re.S)
    rep['jbox'] = [open(ip, encoding='utf-8').read().count('class="jbox"'), page.count('class="jbox"')]
    if os.environ.get('DRY') != '1': open(ip, 'w', encoding='utf-8').write(page)
    return sl, rep


def fill_from_defs(sl):
    """a published sheet / Extra Practice (converted in place): each cell's plain boxes get their answers from the
    lesson's defs (render_sheet2.annotate_answers), when the cell has exactly the def's boxes, then the joined digit
    boxes; the PDF is printed again. Returns the number of boxes converted."""
    with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
        import render_site as RS, render_html as RH, render_sheet2 as R2, answer_boxes as AB
        from lessons import LESSONS
    L = next((L for L in LESSONS if RS.slug(L) == sl), None)
    if L is None: return sl, 0
    items = {f'warm-{i}': w for i, w in enumerate(RH.warm4(L))}
    for k in ('prereq', 'ido', 'wedo', 'youdo', 'exit'):
        for i, p in enumerate(L[k]): items[f'{"pre" if k == "prereq" else k}-{i}'] = p
    ans = {}
    for q, p in items.items():
        a = R2.annotate_answers(p)
        w = ''.join(str(a.get(k) or '') for k in ('q', 'work') if isinstance(a.get(k), str))
        boxes = re.findall(r'<span class="box[^"]*"(?: data-an="([^"]*)")?', re.sub(r'<svg\b.*?</svg>', '', w, flags=re.S))
        if any(R2.is_strip(x) for x in boxes): ans[q] = [x if R2.is_strip(x) else '' for x in boxes]
    n = 0
    for f in ('sheet.html', 'extra.html'):
        fp = os.path.join(SITE, sl, f)
        if not os.path.exists(fp): continue
        h = open(fp, encoding='utf-8').read()
        h2 = AB.digits(AB.fill_answers(h, ans))
        if h2 != h:
            n += h2.count('class="box dstrip"') - h.count('class="box dstrip"')
            open(fp, 'w', encoding='utf-8').write(h2)
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                AB.reprint(fp)
    return sl, n


if __name__ == '__main__' and sys.argv[1:2] == ['--fill']:
    want = sys.argv[2:]
    for sl, n in mp.Pool(4).imap_unordered(fill_from_defs, want): print(sl, n, flush=True)
    sys.exit(0)

if __name__ == '__main__':
    a = sys.argv[1:]; j = 1
    if '-j' in a: k = a.index('-j'); j = int(a[k + 1]); del a[k:k + 2]
    want = sorted({d for x in a for d in os.listdir(SITE) if (d == x or (x.endswith('-') and d.startswith(x)))
                   and os.path.exists(os.path.join(SITE, d, 'sheet.html'))})
    res = {}
    it = mp.Pool(j, maxtasksperchild=4).imap_unordered(one, want) if j > 1 else map(one, want)
    for sl, rep in it:
        res[sl] = rep; print(sl, json.dumps(rep, ensure_ascii=False), flush=True)
    out = os.path.join(os.environ.get('ROLLOUT_TMP', tempfile.gettempdir()), 'rollout_' + '_'.join(a).strip('-')[:80] + '.json')
    json.dump(res, open(out, 'w'), indent=1, ensure_ascii=False)
    print(len(res), 'lessons;', sum(r.get('sheet') == 're-printed' for r in res.values()), 'sheets re-printed;',
          sum(r.get('sheet') == 'converted in place' for r in res.values()), 'converted in place;',
          sum(r.get('slides_changed', 0) for r in res.values()), 'slides updated;',
          sum(len(r.get('slides_kept', [])) for r in res.values()), 'slides kept (words differ);', out)
