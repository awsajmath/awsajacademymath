"""Publish lessons to the site in the shared-player format.

    python3 render_site.py                 # every lesson in lessons.py
    python3 render_site.py G4_Multiples    # one lesson by id

For each lesson this writes  lessons/<slug>/index.html  (slides + LESSON settings, loads ../player/),
lessons/<slug>/img/ (the pictures it uses), lessons/<slug>/sheet.pdf (the A4 student sheet), and updates
lessons/index.json, the list the site reads to show "Play slides" and the READY badge.

Pictures: WRM crops by default. Put redraw=True on a problem (or list its image key in REDRAW_KEYS)
to use the redrawn picture from FRESH where a crop is not clear enough. REDRAW=1 redraws everything.
"""
import os, re, sys, json, shutil, html as H
B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import render_html as R
import nopencil_cards
import land_papers
from lessons import LESSONS, FRESH

SITE = os.path.abspath(os.path.join(B, '..'))          # the repo's lessons/ folder
GRADE_ID = {'PK4': 'PK', 'Kindergarten': 'K', 'Grade 1': 'G1', 'Grade 2': 'G2', 'Grade 3': 'G3', 'Grade 4': 'G4', 'Grade 5': 'G5'}
REDRAW_KEYS = set()                                   # image keys (file name without .png) to always redraw


def slug(L):
    if L.get('slug'): return L['slug']                 # a fixed slug keeps a live URL when the title changes
    g = GRADE_ID.get(L['grade'], L['grade']).lower()
    return g + '-' + re.sub(r'[^a-z0-9]+', '-', re.sub(r'(\d),(\d)', r'\1\2', L['title'].lower())).strip('-')


def render(L):
    out = os.path.join(SITE, slug(L)); img = os.path.join(out, 'img')
    import best_fixes; best_fixes.apply_lesson(L, slug(L))     # M18 item 6: ★ swaps and drops (best_fixes.json)
    import best_topup; best_topup.apply_lesson(L, slug(L))     # ★ rows topped up to 3 tools (best_topup*.json, Tim 18 Dec)
    import best_fixes_smd; best_fixes_smd.apply_lesson(L, slug(L))   # shape, measure and data tools: set-ups that work the problem (Tim 22 Dec)
    import best_fixes_bar; best_fixes_bar.apply_lesson(L, slug(L))     # Bar model set-ups that did not fit their problem (best_fixes_bar.json, 22 Dec)
    best_fixes_smd.apply_lesson(L, slug(L))            # once more: a tool in each place the Bar model left free (running it twice changes nothing)
    import best_rows_drift; best_rows_drift.apply_lesson(L, slug(L))   # rows that only the built page had (best_rows_drift.json)
    shutil.rmtree(out, ignore_errors=True); os.makedirs(img)
    used = []

    def visual(p, cls='vis'):                          # same as render_html.visual, but files instead of data: URIs
        if p.get('img'):
            key = p['img'][:-4]
            if (R.REDRAW or p.get('redraw') or key in REDRAW_KEYS) and key in FRESH:
                return f'<div class="{cls}">{FRESH[key]}</div>'
            shutil.copy(os.path.join(B, 'img', p['img']), os.path.join(img, p['img'])); used.append(p['img'])
            return f'<div class="{cls}"><img src="img/{p["img"]}" alt=""></div>'
        if p.get('svg'):
            return f'<div class="{cls}">{p["svg"]}</div>'
        o = R.outer_svg(p.get('q', ''))
        return f'<div class="{cls}">{o}</div>' if o else ''
    R.visual = visual
    # student sheet first: it decides which You Do problems fit (at most 5 pages; PK4 2) and which go to
    # extra.pdf, the Extra Practice sheet, which the slides then show at the end
    import render_sheet2
    rep = render_sheet2.build_pdf(L, os.path.join(out, 'sheet.pdf'))
    yk = rep.get('youdo') or list(range(len(L['youdo']))); xk = [tuple(x) for x in rep.get('extra') or []]
    # problems that did not fit the 2-page Extra Practice PDF stay on the Extra Practice slides (never lost)
    xk += [tuple(x) for x in rep.get('dropped') or []]
    if rep.get('dropped'): print('  slides only (Extra Practice PDF full):', [f'{k} {i + 1}' for k, i in rep['dropped']])
    ek = rep.get('exits') or list(range(len(L['exit'])))
    has_extra = bool(xk) and os.path.exists(os.path.join(out, 'extra.pdf'))
    S = R.build(L, yk, xk, ek)
    gid = GRADE_ID.get(L['grade'], L['grade'])
    # per-slide "this problem" Guide D notes, in the same order render_html.build makes the slides
    def joined(items, label):
        return ''.join(f'<div class="gq"><div class="gqh">{label(i, p)}</div>{p["guide"]}</div>' for i, p in enumerate(items) if p.get('guide'))
    NW = 0 if L.get('review') else len(R.warm4(L))                                # Check problems are numbered on from the warm-up (Tim, 4 Dec)
    pre = joined(L['prereq'], lambda i, p: f'Check {NW + 1 + i}')
    rv = bool(L.get('review')); y0 = len(L['wedo']) if rv else 0    # a mixed review day: You Do goes on from the We Do (5 to 8)
    yd = joined([L['youdo'][i] for i in yk], lambda i, p: f'{y0 + i + 1}' if rv else f'{i + 1} · ' + '★' * p.get('stars', 1))
    ex = joined([L['exit'][i] for i in ek], lambda i, p: f'Exit {i + 1}')
    # warm-up: each of the 4 boxes has its own teacher wording and tools (L['warm4_guides'] = 4 _gd(...), or a box's own
    # 'guide'); a box without one falls back to L['warm_guide']
    W4 = [] if rv else R.warm4(L); wg = list(L.get('warm4_guides') or [])
    w4g = [(w.get('guide') or (wg[i] if i < len(wg) else '') or '') for i, w in enumerate(W4)]
    if any(w4g):
        wslide = ''.join(f'<div class="gq"><div class="gqh">Warm-up {i + 1}</div>{g or L.get("warm_guide", "")}</div>' for i, g in enumerate(w4g))
    else:
        wslide = L.get('warm_guide', '')
    per = [''] if rv else ['', wslide, wslide, pre, pre, L.get('learn_guide', '')]
    per += [p.get('guide', '') for p in L['ido']] + [p.get('guide', '') for p in L['wedo']] + [L['youdo'][i].get('guide', '') for i in yk] + ([yd] if rv else [yd, ex]) + [L[k][i].get('guide', '') for k, i in xk]   # one slide per You Do problem (Tim, 4 Dec), then the answers
    # Where we are (M15): render_html.build adds it after the warm-up; its Guide note comes with it ('ww')
    for k, s in enumerate(S):
        if 'ww' in s: per.insert(k, s['ww'])
    assert len(per) == len(S), (len(per), len(S))
    # the student-facing line for each slide's guide (lesson line on the title and Learn slides, the problem's own line on
    # I Do, We Do and Extra Practice slides), shown first in the guide panel (Tim, Q9)
    si = L.get('student_intro', '')
    intros = [si] if rv else [si, '', '', '', '', si]
    intros += [R.student_line(p) for p in L['ido']] + [R.student_line(p) for p in L['wedo']] + [R.student_line(L['youdo'][i]) for i in yk] + ([''] if rv else ['', ''])
    intros += [R.student_line(L[k][i]) for k, i in xk]
    for k, s in enumerate(S):
        if 'ww' in s: intros.insert(k, '')
    per = [R.stack_fracs(x) for x in per]; intros = [R.stack_fracs(x) for x in intros]
    lesson = {'id': L['id'], 'grade': gid, 'gradeName': L['grade'], 'title': L['title'], 'wrm': L.get('wrm', ''),
              'ccss': L.get('ccss', ''), **({'review': True, 'reviewOf': L.get('review_src', [])} if rv else {}), 'enrichment': bool(L.get('enrichment')), 'tools': L.get('tools', ['hundred']), 'notes': [s['notes'] for s in S],
              'guide': {k: R.stack_fracs(v) if isinstance(v, str) else v for k, v in L.get('guide', {}).items()}, 'guideSlides': per, 'guideIntros': intros, 'guideSrc': L.get('guide_src', ''),
              'guideUrl': L.get('guide_url', ''), 'sheet': 'sheet.pdf', 'extra': 'extra.pdf' if has_extra else None,
              # teacher wording layout (Tim, Q9) and Arabic key words (Q10) for the guide panel:
              # studentIntro = the lesson's student-facing line ("In this lesson we will ..."), shown first;
              # keyWords = the Learn words [{w, m, ar, tr}] (Arabic script + English-letter transliteration, key words only)
              'sheetHtml': 'sheet.html' if os.path.exists(os.path.join(out, 'sheet.html')) else None,
              'extraHtml': 'extra.html' if has_extra and os.path.exists(os.path.join(out, 'extra.html')) else None,
              'studentIntro': L.get('student_intro', ''), 'keyWords': R.key_words_text(L),
              # No-pencil answer cards (handoff/team/NOPENCIL.md): the printable cards the lesson's No-pencil ways need
              'cards': 'cards.pdf' if L.get('nopencil') and nopencil_cards.build(L, out) else None,
              'warm4': [{'slide': w['slide'], 'a': w['a'], 'strand': w.get('strand', ''), 'when': w.get('when', ''), 'calc': w['calc']}
                        for w in W4]}
    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{H.escape(L["title"])} · {H.escape(L["grade"])}</title>
<link rel="stylesheet" href="../player/player.css">
<link rel="stylesheet" href="../player/tools.css">
<link rel="stylesheet" href="../player/tools3d.css">
<link rel="stylesheet" href="../player/toolscol.css">
<style>{R.FRAC_CSS}</style>
<link rel="stylesheet" href="../player/nav.css">
</head>
<body>
<div id="wrap"><div id="stage">
{chr(10).join(s["html"] for s in S)}
<div id="paper"></div><div id="manip"></div><canvas id="ink" width="1600" height="900"></canvas>
</div></div>
<script>window.LESSON = {json.dumps(lesson, ensure_ascii=False)};</script>
<script src="../player/vendor/pdf.min.js"></script>
<script src="../player/tools.js"></script>
<script src="../player/tools3d.js"></script>
<script src="../player/toolscol.js"></script>
<script src="../player/player.js"></script>
<script src="../player/nav.js"></script>
<script src="../player/wherewe.js"></script>
</body>
</html>
'''
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(page)
    # the Exit ticket as a paper for the player's part bar (awsaj-paper/1; coordinator, 4 Dec)
    if not rv:                                         # (a mixed review day has no exit ticket)
        pdir = os.path.join(SITE, 'papers', slug(L).rstrip('/').split('/')[-1]); os.makedirs(pdir, exist_ok=True)
        json.dump(R.exit_paper(L, slug(L).rstrip('/').split('/')[-1]), open(os.path.join(pdir, 'exit.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        land_papers.write_parts(slug(L).rstrip('/').split('/')[-1])   # parts.json follows exit.json, so it never goes stale
    # student sheet (built above): planned A4 pages, always full, printed by the built-in builder (render_sheet_weasy.py)
    if rep.get('draft'):                         # no Chrome here: the player shows sheet.html (same layout) until the PDF is printed
        t = render_sheet2.build_html(L).replace(render_sheet2.RS.FONTS, '../player/fonts/')
        open(os.path.join(out, 'sheet.html'), 'w', encoding='utf-8').write(t)
        lesson['sheet'] = 'sheet.html'
    print('  sheet:', rep['pages'], 'pages', '+ extra', rep.get('extraPages', 0), '(overflow on page ' + str(rep['overflow']) + ')' if rep['overflow'] else '')
    ip = os.path.join(out, 'index.html'); t = open(ip, encoding='utf-8').read()
    if rep.get('draft'): t = t.replace('"sheet": "sheet.pdf"', '"sheet": "sheet.html"', 1)
    if rep.get('youdoPage'):                     # the You Do slide names the sheet page where You Do starts
        t = t.replace('Turn to page 3.', f'Turn to page {rep["youdoPage"]}.')
    # sheet view: the Guide D panel follows the problem on screen (positions from the printed sheet + each problem's note)
    # each entry: label, sec, html (the Guide D note) and intro (its student-facing line, from _gd(intro=...), shown first)
    gp = {'warm': {'label': 'Warm-up', 'sec': 'Warm-up', 'html': L.get('warm_guide', ''), 'intro': ''},
          'learn': {'label': 'Learn', 'sec': 'Learn', 'html': L.get('learn_guide', ''), 'intro': L.get('student_intro', ''),
                    'keyWords': R.key_words_text(L)}}
    if rv: gp = {}                                     # no warm-up and no Learn on a review day
    for i, w in enumerate(W4):                         # the 4 warm-up boxes (data-q warm-0 .. warm-3 on the sheet)
        own = w4g[i] if i < len(w4g) else ''
        if own and not w.get('guide'): w = dict(w, guide=own)
        gp[f'warm-{i}'] = {'label': f'Warm-up {i + 1}', 'sec': 'Warm-up', 'html': own or L.get('warm_guide', ''),
                           'intro': R.student_line(w) if own else '', 'strand': w.get('strand', ''), 'when': w.get('when', '')}
    for key, sec, items in (('pre', 'Check', L['prereq']), ('ido', 'I Do', L['ido']), ('wedo', 'We Do', L['wedo']),
                            ('youdo', 'You Do', L['youdo']), ('exit', 'Exit', L['exit'])):
        for i, p in enumerate(items):
            num = y0 + yk.index(i) + 1 if key == 'youdo' and i in yk else ek.index(i) + 1 if key == 'exit' and i in ek else i + 1
            lab = f'Check {NW + 1 + i}' if key == 'pre' else f'{sec} {num}' + (' ' + '★' * p['stars'] if p.get('stars') and not rv else '')
            if (key, i) in xk: lab = f'Extra Practice {xk.index((key, i)) + 1}' + (' ' + '★' * p['stars'] if p.get('stars') else '')
            gp[f'{key}-{i}'] = {'label': lab, 'sec': sec, 'html': p.get('guide', ''), 'intro': R.student_line(p)}
    for v in gp.values():                                  # stacked fractions in the teacher wording too
        v['html'] = R.stack_fracs(v.get('html', '')); v['intro'] = R.stack_fracs(v.get('intro', ''))
    extra = {'sheetMap': rep.get('map', []), 'guideProblems': gp}
    t = t.replace('<script src="../player/vendor/pdf.min.js">',
                  f'<script>Object.assign(window.LESSON, {json.dumps(extra, ensure_ascii=False)});</script>\n<script src="../player/vendor/pdf.min.js">', 1)
    open(ip, 'w', encoding='utf-8').write(t)
    e = {'id': L['id'], 'grade': gid, 'title': L['title'], 'path': 'lessons/' + slug(L) + '/',
         'sheet': 'lessons/' + slug(L) + ('/sheet.html' if rep.get('draft') else '/sheet.pdf'),
         'extra': 'lessons/' + slug(L) + '/extra.pdf' if has_extra else None, 'slides': len(S), 'wrm': L.get('wrm', ''), 'ccss': L.get('ccss', '')}
    if rv: e['review'] = True
    if L.get('enrichment'): e['enrichment'] = True   # beyond CCSS: the site lists it under Enrichment (patch_site_lessons.py)
    return e


def update_index(entries):
    """Merge this run's lessons into lessons/index.json: other builders may be writing it at the same time, so it is
    re-read under a lock right before writing, only these ids change, and it is replaced atomically (temp file + rename)."""
    import fcntl, tempfile
    idx_path = os.path.join(SITE, 'index.json')
    with open(idx_path + '.lock', 'w') as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        try:
            idx = json.load(open(idx_path, encoding='utf-8')) if os.path.exists(idx_path) else {'lessons': []}
            keep = {x['id']: x for x in idx.get('lessons', [])}
            keep.update(entries)
            idx['lessons'] = sorted(keep.values(), key=lambda x: (x['grade'], x['title']))
            fd, tmp = tempfile.mkstemp(dir=SITE, prefix='.index.', suffix='.json')
            with os.fdopen(fd, 'w', encoding='utf-8') as f: json.dump(idx, f, indent=1, ensure_ascii=False)
            os.replace(tmp, idx_path)
        finally:
            fcntl.flock(lk, fcntl.LOCK_UN)
    return len(idx['lessons'])


if __name__ == '__main__':
    want = set(sys.argv[1:])
    mine = {}
    for L in LESSONS:
        if want and L['id'] not in want: continue
        e = render(L)
        if not L.get('review'): mine[e['id']] = e          # a mixed review day is listed by review_days.py
        import fix_box_words as BW, fix_box_sums as BS     # boxes whose answer is a sign, word, fraction ... (box_words.tsv)
        BS.reprint([f for f in BW.main(only=(slug(L),)) if not f.endswith('index.html')])
        import add_keys; add_keys.main([slug(L)])          # answer key block in sheet.html / extra.html (Tim 17 Dec)
        print(e['path'], e['slides'], 'slides')
    n = update_index(mine)
    print('index.json:', n, 'lessons')
