"""Strand tests (placement), Phase 3 of HANDOFF_STREAMS (5.1, 5.2, 5.4-5.6; Tim 28 Nov).

    python3 render_strand_test.py                 # every strand, Forms A and B
    python3 render_strand_test.py measurement     # some strands (by slug)
    python3 render_strand_test.py --check-only    # the item gate only

Items: tests/strand_items.json (built by tests/strand_items_build.py from Claude Duet's Sheet, with the reviewed
fixes). Every item is a real lesson problem drawn with that lesson's own picture helper (tests/strand_render.py: the
helper call is evaluated in the source lesson's def module), with new numbers.

Output per strand, lessons/tests/strand-<slug>/:
    A.html + A.pdf, B.html + B.pdf    the paper test: every grade PK..G5 in order, one section per grade headed by the
                                      grade, 3 items each, the lesson-sheet look (large SPED format: big type, one
                                      problem per cell, answer boxes sized from the answer, stacked fractions,
                                      pictures). No CCSS on the student page (Tim asked for it on lesson tests only).
    A-key.html + A-key.pdf, B-key...  the answers in red on the same page plan (CCSS on each cell), then the teacher
                                      pages: answer, every accepted form, CCSS, source lesson (link) and problem, and
                                      the read-aloud script for each item; how to score (2 of 3 passes a grade, stop
                                      after a grade with 0 or 1 right: the scorer applies it, not the paper) and a
                                      class record
    items.json                        blank items and keys only, for the Forms generator (Apps Script Forms.gs)
Gate: the item gate (tests/strand_check.py: answers recomputed, accept forms, kind, CCSS on-grade and in the strand,
source lesson and picture, parallel forms, language), the ladder check (tests/strand_ladders.py) and the layout check
(check_test_layout.py, the test layout gate). FAIL = that strand is not printed.
"""
import os, re, sys, json, time, html as H, io, contextlib

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import render_test as RT
import render_sheet2 as R2
import render_html as RH
from tests import items as IT
from tests import strand_check as CK
from tests import strand_ladders as SL
from tests import placement as P

OUT = os.path.join(RT.SITE, 'tests')
ITEMS = os.path.join(B, 'tests', 'strand_items.json')
SCALE = 'Grade 3'                 # one type size for the whole booklet (every grade section is in one document)
PAGE_CAP = 10
DESIGN_PAGES = 8
WIDE_AR = 3.0                     # a picture this much wider than tall takes the full width (it would be tiny in a half cell)
GNAME = {'PK': 'PK4', 'K': 'Kindergarten', 'G1': 'Grade 1', 'G2': 'Grade 2', 'G3': 'Grade 3', 'G4': 'Grade 4', 'G5': 'Grade 5'}
FORM_NAME = {'A': 'Form A', 'B': 'Form B'}   # students alternate Form A and Form B from unit to unit (curriculum lead, 28 Nov)
CSS4 = """
.bar.sec-grade { color: #111; border-width: 0; }
.bar .gdot { display: inline-block; font: 700 9pt Lexend, sans-serif; margin-left: 3mm; color: #333; }
.scorestrip .sc { margin-right: 2.2mm; } .scorestrip .sbox { width: 8mm; }
.cell > .vis, .cell > .pw > .vis { align-items: center; } .cell > .vis { margin-top: 0; } .cell > .gapb { flex: 0 1 auto; min-height: 0; }
"""


def load_items():
    return json.load(open(ITEMS, encoding='utf-8'))['items']


def picture(it):
    import svg as _svg
    R = it['render']
    if not R.get('svg'): return None
    M = sys.modules['defs.' + (R.get('mod') or it['def_module'])]
    ns = dict(vars(M)); ns.setdefault('svg', _svg)
    if R.get('pre'): exec(R['pre'], ns)
    return eval(R['svg'], ns)


def work_html(it):
    R = it['render']; A = it['answer']
    ns = dict(B=IT.B, BS=IT.BS, BW=IT.BW, ch=IT.ch, frame=IT.frame, big=IT.big, frac=IT.frac, A=A)
    if R.get('work'):
        if R['work'] == 'LET()':
            return IT.frame(*sum(([IT.B(x), ', '] for x in A.split(', ')), [])[:-1])
        return eval(R['work'], ns)
    if R.get('incircle'): return ''
    if it['kind'] == 'choice':
        return IT.ch(*[H.escape(c) for c in it['choices']], right=it['choices'].index(A))
    return IT.frame(IT.B(A))


def to_test_item(it, n):
    """a render_test item (prompt, svg, work, keys) for one strand item."""
    work = work_html(it)
    pic = picture(it)
    if pic and it['render'].get('minh'):           # a chart that the packer would shrink past reading: a minimum height (mm)
        head, rest = pic.split('>', 1)
        pic = (re.sub(r'\sstyle="', f' style="min-height:{it["render"]["minh"]}mm;', head, count=1) if ' style="' in head
               else head + f' style="min-height:{it["render"]["minh"]}mm"') + '>' + rest
    t = IT.I('', 'new', H.escape(it['prompt']), work, pic, ccss=' '.join(it['ccss']))
    if it['render'].get('calc'): t['calc'] = True; t['a'] = it['answer']
    if it['render'].get('incircle') or not (t['keys'] or t['circle']): t['a'] = it['answer']
    svg_ = t.get('svg') or ''
    m = re.search(r'width="([\d.]+)"[^>]*height="([\d.]+)"', svg_[:400])
    if it['render'].get('wide') or (m and float(m.group(1)) / float(m.group(2)) >= WIDE_AR): t['wide'] = True
    if t.get('wide') and svg_.startswith('<svg'): t['svg'] = svg_.replace('<svg', '<svg data-wide="1"', 1)
    t.update(id=it['id'], grade=it['grade'], src=it)
    return t


def _cap_minh(html):
    """R2._cap_minh (a min-height never makes a picture wider than a half cell), but a full-width item's picture may
    be as wide as the full cell (165 mm)."""
    return re.sub(r'<svg\b[^>]*>', lambda m: R2._cap_minh(m.group(0), 165 if 'data-wide="1"' in m.group(0) else 80), html)


def build_html(slug, strand, form, ladder, key=False):
    G_ = SCALE
    R2.GRADE = G_; R2.MSTEP_COMPACT = False
    css = re.sub(r'@page\s*\{.*?\}\s*\}', '', RT.RS.css(R2.STYLE), flags=re.S)
    title = f'Strand assessment: {H.escape(strand)}'
    head = (f'<div class="hdr"><div>Name: <span style="width:70mm">&nbsp;</span></div><div>Class: <span style="width:22mm">&nbsp;</span></div>'
            f'<div>Date: <span style="width:30mm">&nbsp;</span></div></div>'
            f'<div class="title" style="border-bottom-color:#1f4e8c">{title}{" · ANSWER KEY" if key else ""}'
            f'<small>{FORM_NAME[form]} · PK4 to Grade 5 · Awsaj Academy</small></div>')
    foot = f'<span>Strand assessment · {H.escape(strand)} · {FORM_NAME[form]} · Awsaj Academy</span>'
    blocks = []
    def blk(inner, grow=False):
        inner = R2._num_space(inner, G_, 1, 180)
        inner = RH.stack_fracs(R2.flatten_svgs(R2.flexcells(inner)))
        inner = _cap_minh(inner)
        blocks.append(f'<div class="blk{" grow" if grow else ""}">{inner}</div>')
    sc = ''.join(f'<span class="sc"><b>{g}</b> <span class="sbox"></span>/ 3</span>' for g in SL.GRADES)
    blk(f'<div class="scorestrip">{sc}<span class="ra">Read any item aloud.</span></div>')
    allits, n = [], 0
    for r in ladder:
        g = r['grade']; col = RT.GRADE_COLOR[g]
        cells = []
        for it in r['items']:
            t = r['_its'][it['id']]
            tag = f'{" · ".join(it["ccss"])}' if key else ''
            cells.append(RT.item_cell(t, n + 1, n, key, tag)); allits.append(t); n += 1
        rs = RT.rows_of(cells, G_)
        if key: rs = [RT.fill_block(x, allits) for x in rs]
        hint = 'Stop after this grade if 0 or 1 are right.' if key else '3 questions.'
        bar = f'<div class="bar sec-grade" style="background:{col}">{GNAME[g]}<span class="hint">{hint}</span></div>'
        blk(bar + rs[0], grow=True)
        for x in rs[1:]: blk(x, grow=True)
    style = css + R2.LAYOUT_CSS + R2.GRADE_CSS + RH.FRAC_CSS + R2.FRAC_SHEET_CSS + RT.TEST_CSS + CSS4
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{style}</style></head><body class="fillg {R2.GRADE_SCALE[G_]}">'
            f'<template id="headTpl">{head}</template><template id="footTpl">{foot}</template>'
            f'<div id="pages"></div><div id="pool">{"".join(blocks)}</div><script>{R2.PAGINATE_JS}</script></body></html>'), allits


def notes_html(strand, form, ladder):
    rows = []
    n = 0
    for r in ladder:
        for it in r['items']:
            n += 1
            acc = ' · '.join(H.escape(a) for a in it['accept'])
            link = f'<a href="{it["lesson_url"]}">{H.escape(it["source_title"])}</a> ({H.escape(it["source_problem"])})'
            rows.append(f'<tr><td class="n">{n}</td><td>{r["grade"]}</td><td class="ans">{RH.stack_fracs(H.escape(it["answer"]))}</td>'
                        f'<td>{RH.stack_fracs(acc)}</td><td>{"<br>".join(it["ccss"])}</td><td>{link}</td>'
                        f'<td>{H.escape(it["read_aloud"])}</td></tr>')
    head = ('<tr><th style="width:7mm">#</th><th style="width:9mm">Grade</th><th style="width:26mm">Answer</th>'
            '<th style="width:50mm">Counts as right (every form)</th><th style="width:20mm">CCSS</th>'
            '<th style="width:52mm">Source lesson (problem)</th><th>Read-aloud script</th></tr>')
    lead = (f'<p class="lead"><b>{FORM_NAME[form]}.</b> Give the strand test on Day 1 of each unit; alternate Form A and '
            f'Form B from unit to unit. Every student starts at PK4 and climbs. A grade is passed with '
            f'<b>2 of 3</b> right. <b>Stop rule:</b> the scorer (the Google Form, the record Sheet or you) stops after the first '
            f'grade with 0 or 1 right; the paper shows every grade, and a student may stop when it gets hard. '
            f'<b>Secure at</b> = the highest grade passed from PK4 up; <b>Start at</b> = the next grade. Enter every paper '
            f'copy in the Google Form ("Teacher entered paper copy"). Read any item aloud (the script is below); no timer, '
            f'no calculator. About 12 minutes.</p>')
    cols = ''.join(f'<th>{g}<br>/ 3</th>' for g in SL.GRADES)
    body = ''.join(f'<tr><td class="nm"></td>{"<td></td>" * (len(SL.GRADES) + 2)}</tr>' for _ in range(20))
    rec = (f'<div class="pg"><h1>Strand assessment: {H.escape(strand)} · {FORM_NAME[form]}: class record<small>Right out of 3 '
           f'per grade; stop after a grade with 0 or 1 right. Use student numbers or first names only.</small></h1>'
           f'<table class="rec"><tr><th class="nm">Student (first name or number)</th>{cols}<th>Secure at</th><th>Start at</th></tr>{body}</table></div>')
    return (f'<h1>Strand assessment: {H.escape(strand)} · {FORM_NAME[form]} · Key<small>answers, every accepted form, CCSS, '
            f'source lessons and the read-aloud script</small></h1>{lead}<table class="kt">{head}{"".join(rows)}</table>{rec}')


IMG_W = 800                       # Form picture width in px (Google Forms shows an image up to about 740 px)
IMG_MAX_H = 900


def _svg_mm(svg_, w_mm=170.0, max_h=250.0):
    """the svg with its root width/height set in mm (the picture fills a 170 mm page column, never taller than 250 mm)."""
    m = re.search(r'viewBox="\s*[-\d.]+[ ,]+[-\d.]+[ ,]+([\d.]+)[ ,]+([\d.]+)"', svg_[:600])
    if m: vw, vh = float(m.group(1)), float(m.group(2))
    else:
        m = re.search(r'width="([\d.]+)[^"]*"[^>]*height="([\d.]+)', svg_[:600]); vw, vh = float(m.group(1)), float(m.group(2))
    w, h = w_mm, w_mm * vh / vw
    if h > max_h: w, h = w * max_h / h, max_h
    head, rest = svg_.split('>', 1)
    head = re.sub(r'\s(width|height)="[^"]*"', '', head)
    return f'{head} width="{w:.1f}mm" height="{h:.1f}mm">{rest}'


def export_pngs(slug, items, d, fc):
    """every item's picture as a PNG for the Google Form: img/<item id>.png, white background, cropped to the picture,
    IMG_W px wide (a tall picture is capped at IMG_MAX_H px high). Returns {item id: site-relative path or None}."""
    import subprocess, tempfile, glob
    from PIL import Image, ImageChops
    from weasyprint import HTML
    its = [it for it in items if it['strand_slug'] == slug]
    pics = [(it, picture(it)) for it in its]
    pics = [(it, s) for it, s in pics if s]
    out = {it['id']: None for it in its}
    idir = os.path.join(d, 'img'); os.makedirs(idir, exist_ok=True)
    for f in glob.glob(os.path.join(idir, '*.png')): os.remove(f)
    css = ('@page { size: 190mm 270mm; margin: 10mm; } body { margin: 0; background: #fff; font-family: Lexend, sans-serif; } '
           '.p { page-break-after: always; } svg { display: block; }')
    body = ''.join(f'<div class="p">{RH.stack_fracs(_svg_mm(RT.RW._paint_order(s)))}</div>' for _, s in pics)   # white-outlined labels as on paper
    with tempfile.TemporaryDirectory() as tmp:
        pdf = os.path.join(tmp, 'p.pdf')
        HTML(string=f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>',
             base_url=B).write_pdf(pdf, font_config=fc)
        subprocess.run(['pdftoppm', '-r', '160', '-png', pdf, os.path.join(tmp, 'p')], check=True)
        pages = sorted(glob.glob(os.path.join(tmp, 'p-*.png')), key=lambda x: int(re.search(r'-(\d+)\.png$', x).group(1)))
        assert len(pages) == len(pics), f'{len(pages)} pages for {len(pics)} pictures'
        for (it, _), pg in zip(pics, pages):
            im = Image.open(pg).convert('RGB')
            bb = ImageChops.difference(im, Image.new('RGB', im.size, (255, 255, 255))).getbbox()
            if bb: im = im.crop(bb)
            pad = 24
            c = Image.new('RGB', (im.width + 2 * pad, im.height + 2 * pad), (255, 255, 255)); c.paste(im, (pad, pad)); im = c
            k = min(IMG_W / im.width, IMG_MAX_H / im.height)
            im = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)
            im.save(os.path.join(idir, f'{it["id"]}.png'), optimize=True)
            out[it['id']] = f'lessons/tests/strand-{slug}/img/{it["id"]}.png'
    return out


def forms_json(slug, strand, items, images=None):
    out = dict(about='Strand assessment items for the Forms generator (apps-script/Forms.gs): blank items and keys only. One '
                     'section per grade, PK4 up; 3 items each; pass 2 of 3; the stop rule is applied by the scorer. Students '
                     'alternate Form A and Form B from unit to unit. Per item: form_prompt = the Form question title (a Draw / '
                     'Shade item or a paper sentence frame is a real question with one typed answer); help = the read-aloud '
                     'line (the Form help text); image = the item picture as a PNG (path from the repository root; null when '
                     'the item has no picture); answer / accept = the key for the Form question. paper = paths relative to '
                     'lessons/tests.',
               strand=strand, slug=slug, pass_mark=P.PASS, grades=SL.GRADES, normalize=['strip', 'lowercase', 'collapse_spaces',
               'remove_commas_in_numbers', 'unicode_fractions', 'units_long_or_short', 'money_QR_either_side'],
               paper={f: f'strand-{slug}/{f}.pdf' for f in 'AB'}, forms={})
    for f in 'AB':
        secs = []
        for r in SL.rungs(items, slug, f):
            secs.append(dict(grade=r['grade'], title=GNAME[r['grade']], items=[
                dict(id=it['id'], n=it['item'], ccss=it['ccss'], prompt=it['prompt'], form_prompt=it['gform']['prompt'],
                     help=it['gform']['help'], kind=it['kind'], choices=it['choices'],
                     answer=it['answer'], accept=it['accept'], read_aloud=it['read_aloud'], picture=it['picture'],
                     image=(images or {}).get(it['id']), source_lesson=it['source_lesson']) for it in r['items']]))
        out['forms'][f] = dict(name=FORM_NAME[f], sections=secs)
    return out


def build_strand(slug, items, fc, report):
    strand = next(it['strand'] for it in items if it['strand_slug'] == slug)
    d = os.path.join(OUT, f'strand-{slug}'); os.makedirs(d, exist_ok=True)
    files = {}
    for form in 'AB':
        ladder = SL.rungs(items, slug, form)
        k = 0
        for r in ladder:
            r['_its'] = {}
            for it in r['items']:
                r['_its'][it['id']] = to_test_item(it, k); k += 1
        sh, its = build_html(slug, strand, form, ladder)
        kh, _ = build_html(slug, strand, form, ladder, key=True)
        pdf = os.path.join(d, f'{form}.pdf'); kpdf = os.path.join(d, f'{form}-key-answers.pdf')
        rep, krep, doc, kdoc = RT.print_pair(sh, kh, PAGE_CAP, pdf, kpdf, fc, DESIGN_PAGES)
        npdf = os.path.join(d, f'{form}-key-notes.pdf')
        ndoc = RT.render_notes(notes_html(strand, form, ladder), npdf, fc)
        RT.merge_pdfs([kpdf, npdf], os.path.join(d, f'{form}-key.pdf'))
        os.replace(os.path.join(d, f'{form}-key-answers.html'), os.path.join(d, f'{form}-key.html'))
        RT.append_notes_to_html(os.path.join(d, f'{form}-key.html'), ndoc)
        os.remove(kpdf); os.remove(npdf)
        import assessment_space as AS              # Tim, 6 Dec: each picture centred in its box when there is room
        for x in (f'{form}.html', f'{form}-key.html'): AS.one(os.path.join(d, x), fc, pdf=True)
        report.append(dict(unit=f'strand-{slug}', test=form, pdf=pdf, html=sh, pages=rep['pages'], cap=PAGE_CAP, design=DESIGN_PAGES,
                           rep=rep, doc=doc, kdoc=kdoc, items=len(its), grade=SCALE, its=its))
        files[form] = f'strand-{slug}/{form}.pdf'; files[form + '_key'] = f'strand-{slug}/{form}-key.pdf'
        files[form + '_html'] = f'strand-{slug}/{form}.html'; files[form + '_key_html'] = f'strand-{slug}/{form}-key.html'
        files[form + '_pages'] = rep['pages']
    images = export_pngs(slug, items, d, fc)
    files['images'] = f'strand-{slug}/img/'; files['image_count'] = sum(1 for v in images.values() if v)
    json.dump(forms_json(slug, strand, items, images), open(os.path.join(d, 'items.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    files['items'] = f'strand-{slug}/items.json'
    return strand, files


def write_index(done, summary):
    """merge the built strands into tests/index.json strand_tests (a one-strand run keeps the other strands' entries)."""
    p = os.path.join(OUT, 'index.json')
    data = json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}
    old = {s['slug']: s for s in (data.get('strand_tests') or {}).get('strands', [])}
    lay = dict((data.get('strand_tests') or {}).get('layout_by_strand') or {})
    for s_ in done: lay[s_] = summary
    for s_, (n, f) in done.items(): old[s_] = dict(slug=s_, strand=n, files=f)
    U = json.load(open(os.path.join(B, 'strands', 'units.json'), encoding='utf-8'))
    order = [s['slug'] for s in U['strands']]
    units = {}                                     # strand -> grade -> unit ids (the site links each rung's unit tests)
    for u in U['units']: units.setdefault(u['strand_slug'], {}).setdefault(u['grade'], []).append(u['unit'])
    done = {s_: (old[s_]['strand'], old[s_]['files']) for s_ in order if s_ in old}
    data['strand_tests'] = dict(layout_by_strand=lay,about='Strand assessments (placement), one per strand, Forms A and B (alternate them from unit to unit), PK4 to Grade 5, 3 items '
                                      'per grade. Built by lessons/_kit/render_strand_test.py from lessons/_kit/tests/strand_items.json. units: '
                                      'the Strand Map units of each strand by grade (units.json), for the unit assessment links on '
                                      'the Intervention strand pages.',
                                generated=time.strftime('%Y-%m-%d'), units=units,
                                strands=[dict(slug=s, strand=n, files=f) for s, (n, f) in done.items()])
    json.dump(data, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)


def main(argv):
    check_only = '--check-only' in argv
    want = [a for a in argv if not a.startswith('--')]
    with contextlib.redirect_stderr(io.StringIO()):
        import lessons  # noqa: F401
    items = load_items()
    F = CK.check(items)
    nf = sum(f['level'] == 'FAIL' for f in F)
    print(f'Item gate: {CK.summary(F)}')
    for f in F:
        if f['level'] == 'FAIL': print(f"  FAIL {f['rule']:<9} {f['where']:<16} {f['msg']}")
    LF = SL.check(items)
    print(f'Ladder check: {"PASS" if not LF else "FAIL"} (7 rungs PK..G5, 3 items each, no code above its rung)')
    for x in LF: print('  FAIL', x)
    if check_only: return 1 if (nf or LF) else 0
    slugs = [s for s in dict.fromkeys(it['strand_slug'] for it in items) if not want or s in want]
    bad = {f['where'].split('-')[0] for f in F if f['level'] == 'FAIL'}
    from weasyprint.text.fonts import FontConfiguration
    fc = FontConfiguration()
    report, done = [], {}
    for slug in slugs:
        code = next(it['key'][:3] for it in items if it['strand_slug'] == slug)
        if code in bad: print(f'SKIP strand-{slug}: item gate FAIL'); continue
        t0 = time.time()
        done[slug] = build_strand(slug, items, fc, report)
        print(f'built strand-{slug} in {time.time() - t0:.0f}s ({done[slug][1]["A_pages"]} / {done[slug][1]["B_pages"]} pages)', flush=True)
    import check_test_layout as CL
    res = CL.check_all(report)
    print(CL.report_text(res))
    print('Next: python3 lessons/_kit/paper_cutouts.py 8977  (puts the paper cut-out of each question on its Form item)')
    if done: write_index(done, CL.summary(res))
    return 1 if (nf or LF or CL.n_fail(res)) else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
