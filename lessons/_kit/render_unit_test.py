"""Curriculum unit tests in three versions, one per pacing track (Tim, 28 Nov; UNIT_TEST_DESIGN.md "Tim's decisions,
28 Nov"; scale plan: handoff/team/tests/UNIT3_SCALE.md).

    python3 render_unit_test.py                    # every unit with a bank in tests/banks/
    python3 render_unit_test.py G2.NBT.1 K.NBT.1   # some units
    python3 render_unit_test.py --check-only       # gate only (no PDFs)
    python3 render_unit_test.py --plan G3.OA.1     # print each track's lessons of a unit (to write its bank)
    python3 render_unit_test.py --stub G3.OA.1     # write tests/banks/G3_OA_1.py with one empty entry per lesson

A unit test covers exactly the lessons the track taught in the unit by its test week (tests/tracks.py reads the
pacing calendar in index.html: intervention 2, priority 3, standard = "normal" 4 lessons a week). Items come from a
bank, tests/banks/<unit>.py: BANK = {lesson title: [Q(ccss, prompt, ...), ...]}, items written from that lesson's
You Do / exit ticket skill with new numbers. Per lesson the test takes 2 items when the track has few lessons
(K 4 or fewer, G1-G2 6, G3-G5 8), else 1.

Output: lessons/tests/<grade>-<unit slug>/{normal,priority,intervention}.pdf + .html, and -key.pdf + -key.html
(answers in red on the same page plan, then a table: answer, CCSS, teaching lesson id and week = reteach, common
wrong answers, and a class record). The student pages are the lesson-sheet look (render_sheet2 cells: big type, one
problem per cell, answer boxes sized from the answer, stacked fractions, pictures), with the CCSS code on every
problem.

Gate (FAIL = that test is not printed):
  item       render_test.check_content's item rules: valid CCSS, nothing above the grade, decimals / percent rules,
             language (12 words, a command verb), no US money words, no slash fractions, an answer, no domain-exam
             item repeated
  alignment  every item sits under a lesson the track taught in the unit by its test week, that lesson is a published,
             on-grade, non-enrichment lesson of the unit (or its test_with supplements); the item's code is one of
             that lesson's codes (lesson def or calendar), not above the grade, and in the school's standards list
             (window.CURRICULUM.standards); every lesson the track taught has an item
  layout     check_test_layout.py (check_layout.check_sheet rules on the printed boxes, the page cap, the key on the
             same page plan, one cell per item)
Report: lessons/tests/ALIGNMENT.md (per unit and track: lesson -> week -> codes -> items; then the pilot pre-tests).
"""
import os, re, sys, json, glob, time, importlib.util, html as H

B = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, B)
import render_test as RT
import render_sheet2 as R2
import render_html as RH
from tests import items as IT
from tests import tracks as T

BANKS = os.path.join(B, 'tests', 'banks')
OUT = os.path.join(RT.SITE, 'tests')
PER_LESSON_2 = {'K': 4, 'G1': 6, 'G2': 6, 'G3': 8, 'G4': 8, 'G5': 8}   # 2 items per lesson when the track has this many or fewer
PAGE_CAP = {'K': 5, 'G1': 5, 'G2': 5, 'G3': 4, 'G4': 4, 'G5': 4}   # K-G2 keep the big type (never shrink): a 16+ lesson unit runs to 5
DESIGN_PAGES = {'K': 3, 'G1': 3, 'G2': 3, 'G3': 3, 'G4': 3, 'G5': 3}
TRACK_COLOR = {'intervention': '#b5473a', 'priority': '#c98a12', 'standard': '#1f5fa8'}

CSS3 = """
.qh > .ccss { float: right; font: 700 8.5pt Andika, sans-serif; color: #3d4752; background: #eef2f7; border: 0.8px solid #9aa6b2;
  border-radius: 1.5mm; padding: 0.2mm 1.4mm; margin: 0.3mm 0 0.5mm 3mm; line-height: 1.3; white-space: nowrap; }
.title .trk { display: inline-block; font: 700 9pt Lexend, sans-serif; color: #fff; border-radius: 3mm; padding: 0.3mm 2.5mm;
  margin-left: 2.5mm; vertical-align: middle; }
"""


# ------------------------------------------------------------------ banks
def load_banks():
    out = {}
    for p in sorted(glob.glob(os.path.join(BANKS, '*.py'))):
        if os.path.basename(p).startswith('_'): continue
        spec = importlib.util.spec_from_file_location('bank_' + os.path.basename(p)[:-3], p)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        out[m.UNIT] = {T.norm(k): (k, v) for k, v in m.BANK.items()}
    return out


def per_lesson(g, n):
    return 2 if n <= PER_LESSON_2[g] else 1


def track_items(uid, bank, tr, by):
    """the items of one track's test: for each lesson it taught (calendar order), the first k items of its bank entry."""
    g = uid.split('.')[0]
    ls = by[tr]; k = per_lesson(g, len(ls))
    its = []
    for l in ls:
        _t, items = bank.get(T.norm(l.title), (None, []))
        for it in items[:k]:
            it = dict(it, skill=l.title, lesson=l.L['id'], week=l.week, lesson_codes=l.codes, lesson_slug=T.lesson_slug(l.L))
            its.append(it)
    return its, k


def pseudo_unit(uid, its):
    """a render_test unit dict (synthetic skills = the lessons) so check_content's item rules run unchanged."""
    sk = {}
    for it in its: sk.setdefault(it['skill'], dict(id=it['skill'], name=it['skill'], steps=[it['skill']], ccss=it['ccss']))
    return dict(unit=uid, name=T.unit_map()[uid]['name'], skills=list(sk.values()), pre=[], post=its, diag=[])


# ------------------------------------------------------------------ gate
ITEM_RULES = {'ccss', 'off-grade', 'language', 'key', 'exam', 'skill'}


def gate(uid, tr, its, by, tw, k, bank, units):
    F = []
    def add(level, where, rule, msg): F.append(dict(level=level, where=where, rule=rule, msg=msg))
    g = uid.split('.')[0]; gn = RT.GRADE_NUM[g]
    name = f'{uid} {T.TRACK_FILE[tr]}'
    U = pseudo_unit(uid, its)
    for f in RT.check_content(U, units):
        if f['rule'] == 'off-grade' and f['level'] == 'WARN' and 'is below' in f['msg']: continue   # a lesson's own review code
        if f['rule'] in ITEM_RULES and ' post ' in f['where'] + ' ':
            F.append(dict(f, where=f['where'].replace(f'{uid} post', name)))
    std = RT.school_standards()
    taught = {T.norm(l.title): l for l in by[tr]}
    for i, it in enumerate(its):
        w = f'{name} {i + 1}'
        l = taught.get(T.norm(it['skill']))
        if not l: add('FAIL', w, 'alignment', f'"{it["skill"]}" is not a lesson {tr} taught in {uid} by W{tw[tr]:02d}'); continue
        L = l.L
        if L.get('enrichment'): add('FAIL', w, 'alignment', f'{L["id"]} is an enrichment lesson: never tested')
        if not l.published: add('FAIL', w, 'alignment', f'{L["id"]} is not published')
        if l.week > tw[tr]: add('FAIL', w, 'alignment', f'{L["id"]} is taught in W{l.week:02d}, after the test (W{tw[tr]:02d})')
        lb = {RT.base_code(c) for c in l.codes}
        lb |= {RT.base_code(m.group(1)) for c in l.codes for m in [re.match(r'^([KG1-5]\.[A-Z]+\.[A-Z]\.\d+) \(readiness', c)] if m}   # 'K.CC.B.4 (readiness)': the lesson's own code
        for c in RT.codes_of(U, it, units):
            if RT.base_code(c) not in lb and c not in l.codes:
                add('FAIL', w, 'alignment', f'{c} is not one of the lesson\'s codes ({", ".join(l.codes) or "none"})')
            cg = RT.code_grade(c)
            if cg > gn: add('FAIL', w, 'alignment', f'{c} is above {g}')
            cgk = RT.GKEY.get(cg)
            if cgk and RT.base_code(c) not in std.get(cgk, set()) and c not in std.get(cgk, set()):
                add('FAIL', w, 'alignment', f'{c} is not in the school standards list for {cgk}')
    have = {T.norm(it['skill']) for it in its}
    for l in by[tr]:
        n = sum(1 for it in its if T.norm(it['skill']) == T.norm(l.title))
        if not n: add('FAIL', name, 'alignment', f'lesson "{l.title}" ({l.L["id"]}, W{l.week:02d}) has no item (add it to tests/banks)')
        elif n < k: add('WARN', name, 'alignment', f'lesson "{l.title}" has {n} item(s), the test takes {k} per lesson')
    taught_any = {T.norm(l.title) for t in T.TRACKS for l in by[t]}
    if tr == 'standard':
        for n, (title, _v) in bank.items():
            if n not in taught_any: add('WARN', uid, 'alignment', f'bank entry "{title}" is not a lesson any track taught by its test week (unused)')
    return F


# ------------------------------------------------------------------ HTML (render_test.build_html, one part, CCSS on every cell)
def cell(it, n, idx, key=False):
    c = RT.item_cell(it, n, idx, key, '')
    tag = it['ccss'].replace(' ', ' · ')
    c = c.replace('<div class="qh">', f'<div class="qh"><span class="ccss">{tag}</span>', 1)
    if key: c = re.sub(r'(<span class="num">[^<]*</span>)', lambda m: m.group(1) + f'<span class="ktag">{it["lesson"]}</span>', c, count=1)
    return c


def build_html(uid, tr, its, key=False):
    g = uid.split('.')[0]; G_ = RT.GRADE_NAME[g]; um = T.unit_map()[uid]
    R2.GRADE = G_; R2.MSTEP_COMPACT = False
    css = re.sub(r'@page\s*\{.*?\}\s*\}', '', RT.RS.css(R2.STYLE), flags=re.S)
    chip = f'<span class="gchip" style="background:{RT.GRADE_COLOR[g]}">{G_}</span>'
    trk = f'<span class="trk" style="background:{TRACK_COLOR[tr]}">{T.TRACK_NAME[tr]}</span>'
    title = f'Unit test: {H.escape(um["name"])}'
    head = (f'<div class="hdr"><div>Name: <span style="width:70mm">&nbsp;</span></div><div>Class: <span style="width:22mm">&nbsp;</span></div>'
            f'<div>Date: <span style="width:30mm">&nbsp;</span></div></div>'
            f'<div class="title" style="border-bottom-color:{RT.GRADE_COLOR[g]}">{chip}{title}{" · ANSWER KEY" if key else ""}{trk}'
            f'<small>{G_} · {uid} · Awsaj Academy</small></div>')
    foot = f'<span>{G_} · {uid} {H.escape(um["name"])} · Unit test · {T.TRACK_NAME[tr]} · Awsaj Academy</span>'
    blocks = []
    def blk(inner, grow=False):
        inner = R2._num_space(inner, G_, 1, 180)
        inner = RH.stack_fracs(R2.flatten_svgs(R2.flexcells(inner)))
        inner = R2._cap_minh(inner)
        blocks.append(f'<div class="blk{" grow" if grow else ""}">{inner}</div>')
    tot = sum(it.get('points', 1) for it in its)
    ra = ('<span class="ra">Teacher reads every item aloud.</span>' if g in RT.READ_ALOUD
          else '<span class="ra">You may ask for any item to be read aloud.</span>')
    blk(f'<div class="scorestrip"><span class="sc"><b>Score</b> <span class="sbox"></span>/ {tot}</span>{ra}</div>')
    cells = [cell(it, i + 1, i, key) for i, it in enumerate(its)]
    rs = RT.rows_of(cells, G_)
    if key: rs = [RT.fill_block(r, its) for r in rs]
    bar = f'<div class="bar sec-new">{H.escape(um["name"])}<span class="hint">Show what you know.</span></div>'
    blk(bar + rs[0], grow=True)
    for r in rs[1:]: blk(r, grow=True)
    style = css + R2.LAYOUT_CSS + R2.GRADE_CSS + RH.FRAC_CSS + R2.FRAC_SHEET_CSS + RT.TEST_CSS + CSS3
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{style}</style></head><body class="{RT._grade_body(g)}">'
            f'<template id="headTpl">{head}</template><template id="footTpl">{foot}</template>'
            f'<div id="pages"></div><div id="pool">{"".join(blocks)}</div><script>{R2.PAGINATE_JS}</script></body></html>')


def notes_html(uid, tr, its, tw, by):
    g = uid.split('.')[0]; um = T.unit_map()[uid]
    rows = []
    for n, it in enumerate(its, 1):
        wrong = '<br>'.join(f'<b>{H.escape(H.unescape(a))}</b>: {H.escape(b)}' for a, b in (it.get('wrong') or [])) or '·'
        right = 'The answer shown.' + (' 1 point only when every box is right.' if len(it.get('keys') or []) + len(it.get('circle') or []) > 1 else '')
        link = f'<a href="../../{it["lesson_slug"]}/">{H.escape(it["skill"])}</a>'
        rows.append(f'<tr><td class="n">{n}</td><td class="ans">{RH.stack_fracs(H.escape(H.unescape(str(it.get("a", "")))))}</td>'
                    f'<td>{it["ccss"]}</td><td><code style="word-break:break-all">{it["lesson"]}</code><br>W{it["week"]:02d} · {link}</td><td>{right}</td><td>{wrong}</td></tr>')
    head = ('<tr><th style="width:7mm">#</th><th style="width:36mm">Answer</th><th style="width:24mm">CCSS</th>'
            '<th style="width:70mm">Teaching lesson (reteach)</th><th style="width:40mm">Counts as right</th><th>Common wrong answer: what it means</th></tr>')
    ra = 'Read every item aloud (K-G2: always). ' if g in RT.READ_ALOUD else 'Read any item aloud when a student asks. '
    lead = (f'<p class="lead"><b>{T.TRACK_NAME[tr]} track</b> ({T.TRACK_PACE[tr]} lessons a week): this test covers the '
            f'{len(by[tr])} lessons of {uid} this track taught by W{tw[tr]:02d}, and nothing else. Give it in W{tw[tr]:02d}, after the '
            f'last of them. {ra}No timer, no calculator. 1 point per item; an item with 2 or more boxes scores 1 only when every box '
            f'is right. 80%+ secure, 50-79% developing, under 50% reteach (the lesson in the reteach column).</p>')
    title = f'Unit test: {H.escape(um["name"])} · {T.TRACK_NAME[tr]} · Key'
    cols = ''.join(f'<th>{n}</th>' for n in range(1, len(its) + 1))
    body = ''.join(f'<tr><td class="nm"></td>{"<td></td>" * (len(its) + 2)}</tr>' for _ in range(20))
    rec = (f'<div class="pg"><h1>{title}: class record<small>1 point per item. Band: 80% and up secure, 50-79% developing, '
           f'under 50% reteach.</small></h1><table class="rec"><tr><th class="nm">Student (first name or number)</th>{cols}'
           f'<th>Total<br>/ {len(its)}</th><th>Band</th></tr>{body}</table></div>')
    return f'<h1>{title}<small>{RT.GRADE_NAME[g]} · {uid} · answers, CCSS and reteach lessons</small></h1>{lead}<table class="kt">{head}{"".join(rows)}</table>{rec}'


def build_track(uid, tr, its, tw, by, fc, report):
    g = uid.split('.')[0]
    slug = RT.slug(dict(unit=uid))
    d = os.path.join(OUT, slug); os.makedirs(d, exist_ok=True)
    f = T.TRACK_FILE[tr]
    sh = build_html(uid, tr, its); kh = build_html(uid, tr, its, key=True)
    pdf = os.path.join(d, f'{f}.pdf'); kpdf = os.path.join(d, f'{f}-key-answers.pdf')
    rep, krep, doc, kdoc = RT.print_pair(sh, kh, PAGE_CAP[g], pdf, kpdf, fc, DESIGN_PAGES[g])
    npdf = os.path.join(d, f'{f}-key-notes.pdf')
    ndoc = RT.render_notes(notes_html(uid, tr, its, tw, by), npdf, fc)
    RT.merge_pdfs([kpdf, npdf], os.path.join(d, f'{f}-key.pdf'))
    os.replace(os.path.join(d, f'{f}-key-answers.html'), os.path.join(d, f'{f}-key.html'))
    RT.append_notes_to_html(os.path.join(d, f'{f}-key.html'), ndoc)
    os.remove(kpdf); os.remove(npdf)
    report.append(dict(unit=uid, test=f, pdf=pdf, html=sh, pages=rep['pages'], cap=PAGE_CAP[g], design=DESIGN_PAGES[g], rep=rep,
                       doc=doc, kdoc=kdoc, items=len(its), grade=RT.GRADE_NAME[g], its=its))
    return {f: f'{slug}/{f}.pdf', f + '_html': f'{slug}/{f}.html', f + '_key': f'{slug}/{f}-key.pdf', f + '_key_html': f'{slug}/{f}-key.html'}


# ------------------------------------------------------------------ report + index
def alignment_md(plans, path):
    out = ['# Unit test alignment', '',
           'Built by `lessons/_kit/render_unit_test.py` (Tim, 28 Nov: one unit test per unit in three versions, '
           'intervention / priority / normal; each covers only the lessons that track taught). Per unit and track: the '
           'lessons the pacing calendar (index.html PACING) gives that track in the unit by its test week -> week -> the '
           'lesson\'s codes -> the test items (number and printed CCSS code). Enrichment lessons are never taught here '
           'and never tested. The pilot pre-tests and the diagnostic follow at the end (render_test.py).', '']
    for uid, P in plans.items():
        um = T.unit_map()[uid]
        out += [f'## {uid} {um["name"]} ({um["weeks"][0]}-{um["weeks"][1]})', '']
        out.append('| Track | Lessons | Items | Test week |'); out.append('|---|---|---|---|')
        for tr in T.TRACKS:
            out.append(f'| {T.TRACK_NAME[tr]} | {len(P["by"][tr])} | {len(P["its"][tr])} | W{P["tw"][tr]:02d} |')
        out.append('')
        for tr in T.TRACKS:
            out += [f'### {T.TRACK_NAME[tr]}', '', '| Lesson | Id | Week | Lesson codes | Items |', '|---|---|---|---|---|']
            for l in P['by'][tr]:
                its = [f'{i + 1} ({it["ccss"]})' for i, it in enumerate(P['its'][tr]) if T.norm(it['skill']) == T.norm(l.title)]
                out.append(f'| {l.title} | `{l.L["id"]}` | W{l.week:02d} | {", ".join(l.codes)} | {", ".join(its) or "**none**"} |')
            out.append('')
        if P['odd']: out += ['Calendar notes:', ''] + [f'- {n}' for n in P['odd']] + ['']
    tmp = path + '.pilot'
    RT.write_alignment(RT.all_units(), tmp)
    pilot = open(tmp, encoding='utf-8').read().split('\n', 1)[1]
    os.remove(tmp)
    out += ['---', '', '# Pilot pre-tests and diagnostic (render_test.py, 27 Nov)', pilot]
    open(path, 'w', encoding='utf-8').write('\n'.join(out) + '\n')


def write_index(files, plans, summary):
    p = os.path.join(OUT, 'index.json')
    data = json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}
    data['unit_tests'] = dict(
        about='Curriculum unit tests, one per unit in three versions (Tim, 28 Nov). Built by lessons/_kit/render_unit_test.py.',
        generated=time.strftime('%Y-%m-%d'), layout=summary,
        units=[dict(unit=uid, name=T.unit_map()[uid]['name'], files=files.get(uid, {}),
                    tracks={T.TRACK_FILE[tr]: dict(lessons=[l.L['id'] for l in P['by'][tr]], items=len(P['its'][tr]), test_week=f'W{P["tw"][tr]:02d}')
                            for tr in T.TRACKS}) for uid, P in plans.items()])
    json.dump(data, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    tr_rows = []
    for u in data['unit_tests']['units']:
        g = u['unit'].split('.')[0]; f = u['files']
        cells = ''.join(
            (f'<td class="files"><a href="{f[t]}">Test</a><a href="{f[t + "_key"]}">Key</a><br><span class="muted">'
             f'{u["tracks"][t]["items"]} items · {len(u["tracks"][t]["lessons"])} lessons · {u["tracks"][t]["test_week"]}</span></td>')
            if t in f else '<td class="muted">no test</td>' for t in ('intervention', 'priority', 'normal'))
        tr_rows.append(f'<tr><td><span class="g" style="background:{RT.GRADE_COLOR[g]}">{g}</span></td><td><b>{H.escape(u["name"])}</b>'
                       f'<br><span class="muted">{u["unit"]}</span></td>{cells}</tr>')
    page = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>Unit Tests by Track</title><meta name="robots" content="noindex"><style>{RT.PILOT_CSS}</style></head><body><main>'
            f'<h1>Unit tests: three versions per unit</h1><p class="sub">Intervention (2 lessons a week), priority (3) and normal (4): each '
            f'version covers only the lessons that track taught in the unit. CCSS code on every problem; keys name the teaching lesson '
            f'(reteach). Built {data["unit_tests"]["generated"]}. Layout: {H.escape(summary)}.</p><div class="wrap"><table><tr><th>Grade</th>'
            f'<th>Unit</th><th>Intervention</th><th>Priority</th><th>Normal</th></tr>{"".join(tr_rows)}</table></div>'
            f'<p class="muted">Alignment report: <a href="ALIGNMENT.md">ALIGNMENT.md</a>. Pre-tests and the diagnostic: <a href="pilot.html">pilot page</a>.</p>'
            f'</main></body></html>')
    open(os.path.join(OUT, 'unit-tests.html'), 'w', encoding='utf-8').write(page)


def write_report():
    """ALIGNMENT.md for every bank (called by render_test.py too, so a pre-test run never drops the unit test tables)."""
    banks = load_banks(); plans = {}
    for uid in sorted(banks, key=lambda u: (RT.GRADE_NUM[u.split('.')[0]], u)):
        by, tw, _ = T.lessons_by_track(uid)
        plans[uid] = dict(by=by, tw=tw, odd=T.oddities(uid), its={tr: track_items(uid, banks[uid], tr, by)[0] for tr in T.TRACKS})
    path = os.path.join(OUT, 'ALIGNMENT.md')
    alignment_md(plans, path)
    return path


def plan(uid):
    by, tw, _sk = T.lessons_by_track(uid)
    print(f'{uid} {T.unit_map()[uid]["name"]}')
    for tr in T.TRACKS:
        print(f'  {T.TRACK_NAME[tr]}: {len(by[tr])} lessons, test W{tw[tr]:02d}')
        for l in by[tr]: print(f'    W{l.week:02d}  {l.L["id"]:<40} {l.title}  [{", ".join(l.codes)}]')
    for n in T.oddities(uid): print('  !', n)


def stub(uid):
    by, tw, _ = T.lessons_by_track(uid)
    seen, ls = set(), []
    for tr in ('standard', 'priority', 'intervention'):
        for l in by[tr]:
            if T.norm(l.title) not in seen: seen.add(T.norm(l.title)); ls.append(l)
    p = os.path.join(BANKS, uid.replace('.', '_') + '.py')
    if os.path.exists(p): print('exists:', p); return
    lines = [f'"""{uid} {T.unit_map()[uid]["name"]}: unit test bank (see UNIT3_SCALE.md). One entry per lesson; items from the',
             'lesson\'s You Do / exit ticket skill with NEW numbers; ccss = one of the lesson\'s codes, on or below the grade."""',
             'from tests.items import Q, B, BS, BW, ch, frame, big, frac, b10, ten_frames, counters, nline, round_line, pvchart, numbers_row',
             '', f'UNIT = "{uid}"', '', 'BANK = {']
    for l in sorted(ls, key=lambda l: l.week):
        lines.append(f'    # {l.L["id"]} (W{l.week:02d}) codes: {", ".join(l.codes)}')
        for kind in ('youdo', 'exit'):                         # the lesson's own skill, to match (never copy its numbers)
            for pr in (l.L.get(kind) or [])[:2]:
                s = ' '.join(str(pr.get(x, '')) for x in ('prompt', 'work', 'a'))
                s = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'<svg.*?</svg>', '[picture]', s, flags=re.S))).strip()
                lines.append(f'    #   {kind}: {H.unescape(s)[:110]}')
        lines.append(f'    {json.dumps(l.title, ensure_ascii=False)}: [')
        lines.append('    ],')
    lines.append('}')
    open(p, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print('wrote', p)


BANDS = {'K-G2': ('K', 'G1', 'G2'), 'G3-G5': ('G3', 'G4', 'G5')}


def unit_list(band=None):
    """every unit that gets a unit test (not PK: observation cards; not a supplement tested with another unit), by band,
    with its lesson count per track and whether its bank exists."""
    banks = {os.path.basename(p)[:-3] for p in glob.glob(os.path.join(BANKS, '*.py'))}
    gs = BANDS.get(band) or ('K', 'G1', 'G2', 'G3', 'G4', 'G5')
    rows = [u for u in T.unit_map().values() if u['grade'] in gs and not u.get('test_with') and u.get('weeks')]
    rows.sort(key=lambda u: (RT.GRADE_NUM[u['grade']], int(u['weeks'][0][1:]), u['id']))
    for u in rows:
        by, tw, _ = T.lessons_by_track(u['id'])
        cnt = ' / '.join(f'{len(by[t])}' for t in T.TRACKS)
        has = 'bank' if u['id'].replace('.', '_') in banks else '----'
        print(f'{has}  {u["id"]:<10} {u["weeks"][0]}-{u["weeks"][1]}  lessons I/P/N {cnt:<12} {u["name"]}')
    print(len(rows), 'units')


def main(argv):
    args = list(argv)
    if '--list' in args: unit_list((args[args.index('--list') + 1:] or [None])[0]); return 0
    if '--plan' in args: [plan(u) for u in args[args.index('--plan') + 1:]]; return 0
    if '--stub' in args: [stub(u) for u in args[args.index('--stub') + 1:]]; return 0
    check_only = '--check-only' in args
    args = [a for a in args if not a.startswith('--')]
    banks = load_banks(); units = RT.all_units()
    want = args or sorted(banks, key=lambda u: (RT.GRADE_NUM[u.split('.')[0]], u))
    plans, allF, ok = {}, [], []
    print('Unit test gate (alignment + items)')
    for uid in want:
        by, tw, _ = T.lessons_by_track(uid)
        P = dict(by=by, tw=tw, its={}, odd=T.oddities(uid))
        for tr in T.TRACKS:
            its, k = track_items(uid, banks[uid], tr, by)
            P['its'][tr] = its
            if not by[tr]:
                print(f'SKIP  {uid} {T.TRACK_FILE[tr]:<12} no lesson of the unit on this track by W{tw[tr]:02d}: no test'); continue
            F = gate(uid, tr, its, by, tw, k, banks[uid], units)
            nf = sum(f['level'] == 'FAIL' for f in F)
            print(f"{'FAIL' if nf else 'PASS'}  {uid} {T.TRACK_FILE[tr]:<12} {len(by[tr]):2d} lessons, {len(its):2d} items, test W{tw[tr]:02d}"
                  f"  ({nf} FAIL, {len(F) - nf} WARN)")
            RT.print_findings(F); allF += F
            if not nf: ok.append((uid, tr))
        plans[uid] = P
    if not args:
        alignment_md(plans, os.path.join(OUT, 'ALIGNMENT.md')); print('alignment report:', os.path.join(OUT, 'ALIGNMENT.md'))
    if check_only: return 1 if any(f['level'] == 'FAIL' for f in allF) else 0
    from weasyprint.text.fonts import FontConfiguration
    fc = FontConfiguration()
    report, files = [], {}
    for uid, tr in ok:
        t0 = time.time()
        files.setdefault(uid, {}).update(build_track(uid, tr, plans[uid]['its'][tr], plans[uid]['tw'], plans[uid]['by'], fc, report))
        print(f'built {uid} {T.TRACK_FILE[tr]} in {time.time() - t0:.0f}s', flush=True)
    import check_test_layout as CL
    res = CL.check_all(report)
    print(CL.report_text(res))
    if not args: write_index(files, plans, CL.summary(res))
    return 1 if (any(f['level'] == 'FAIL' for f in allF) or CL.n_fail(res)) else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
