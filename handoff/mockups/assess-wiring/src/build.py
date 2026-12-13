"""Builds the pacing timeline mockups (static HTML, then PNG through render.py).
Run from the repo root:  python3 handoff/mockups/assess-wiring/src/build.py
Mockups only: nothing here is loaded by the site."""
import json, os, subprocess, sys, html

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(SRC)
ROOT = os.path.abspath(os.path.join(OUT, '..', '..', '..'))
W = 2860
D = json.load(open(os.path.join(SRC, 'sample_g5_nf.json')))
E = html.escape
STRAND = 'Fractions, Decimals and Percentages'
DOMAIN = D['name']

# ---- the Standard rows of the block, in order (the exam event is not a lesson row)
ROWS = []
for wk in D['weeks']:
    for l in wk['standard']:
        if l['ccss'] is None:
            continue
        other = l['review'] or not l['unit']
        ROWS.append(dict(wk=wk['wk'], name=l['name'].replace(' - ', ': '), ccss=l['ccss'], unit=l['unit'], other=other,
                         why='Review' if l['review'] else ('Not in a unit yet' if not l['unit'] else '')))
N = len(ROWS)
UNITS = ['Fractions A', 'Fractions B', 'Fractions and Decimals']
UC = {u: i for i, u in enumerate(UNITS)}
WEEKS = [w['wk'] for w in D['weeks']]
def uidx(u): return [j for j, r in enumerate(ROWS) if r['unit'] == u and not r['other']]
def wkrows(wk): return [j for j, r in enumerate(ROWS) if r['wk'] == wk]
def wkrange(js): a, z = ROWS[js[0]]['wk'], ROWS[js[-1]]['wk']; return a if a == z else a + ' to ' + z
def plural(n, w): return f'{n} {w}' + ('' if n == 1 else 's')
def wn(wk): return str(int(wk[1:]))

HEAD = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<link rel="stylesheet" href="{ROOT}/home/fonts.css">
<link rel="stylesheet" href="{ROOT}/home/lessonlist.css">
<link rel="stylesheet" href="{ROOT}/lessons/tests/assess.css">
<link rel="stylesheet" href="{SRC}/mock.css">
</head><body>'''

def page(name, title, sub, before, after, changes, after_title='After (proposed)', note=''):
    lis = ''.join(f'<li>{c}</li>' for c in changes)
    h = (HEAD + f'<header class="mk-top"><h1>{title}</h1><p>{sub}</p></header>'
         f'<div class="mk-cols"><section class="mk-col"><div class="mk-h mk-hb">Before (today)</div><div class="mk-site">{before}</div></section>'
         f'<section class="mk-col"><div class="mk-h mk-ha">{after_title}</div><div class="mk-site">{after}</div></section></div>'
         f'<section class="mk-ch"><h2>What changes</h2><ul>{lis}</ul>{note}</section></body></html>')
    assert chr(0x2014) not in h and chr(0x2013) not in h
    p = os.path.join(SRC, name + '.html'); open(p, 'w').write(h)
    subprocess.run([sys.executable, os.path.join(SRC, 'render.py'), p, os.path.join(OUT, name + '.png'), str(W)], check=True, cwd=ROOT)

# ---------------------------------------------------------------- shared pieces
def dh():
    return (f'<header class="ll-dh" style="background:#DDB9D6"><div class="k">Domain 3 of 6 · Common Core domain</div><h1>{E(DOMAIN)}</h1>'
            f'<span class="s">W12 to W17 · 3 units · {N} lessons · Standard pacing</span>'
            f'<span class="ll-strands"><span class="ll-strandchip" style="background:#9A7D0A">Strand 4/8 · {STRAND}</span></span></header>')

def b(label, cls=''): return f'<a class="as-b {cls}">{label}</a>'
def paper_btns(label, color=''):
    """filled = paper, dashed = slides, outline = key, then Print: the family look"""
    return b(label, color) + b('Slides', 'as-sl') + b('Key', 'as-key') + b('Key slides', 'as-sl') + b('Print', 'as-key mk-pr')
def step(num, kind, when, what, btns, extra=''):
    return (f'<div class="as-step as-{kind}"><div class="as-when"><span class="as-num">{num}</span>{when}</div>'
            f'<div class="as-what">{what}</div>{extra}<div class="as-btns">{btns}</div></div>')

def lesson(j):
    r = ROWS[j]
    if r['other']:
        meta = f'<span class="ll-why">{r["why"]}</span>' + ' · '.join(r['ccss'])
        cls = 'll-ls o'
    else:
        meta = f'<i>Unit: {E(r["unit"])}</i> · ' + ' · '.join(r['ccss'])
        cls = f'll-ls ll-c{UC[r["unit"]]}'
    return (f'<div class="{cls}"><div class="t"><b>{E(r["name"])}</b><small>{meta}</small></div><div class="ll-lb">'
            '<a class="ll-b">Sheet</a><a class="ll-b pri">Slides</a><a class="ll-b">Print</a><a class="ll-b">Group</a><a class="ll-b">HW</a></div></div>')
def more(n): return f'<div class="mk-more">+{n} more {"lesson" if n == 1 else "lessons"} (not shown in this mockup)</div>'
def gap(txt): return f'<div class="mk-gap"><span>{txt}</span></div>'

def week(wk, items, n, notes='', rail_extra='', cls=''):
    nt = f'<br>{notes}' if notes else ''
    return (f'<section class="ll-wk {cls}"><div class="rail"><b class="mono">{wk}</b><small>{plural(n, "lesson")}{nt}</small>{rail_extra}</div>'
            f'<div class="ll-items">{"".join(items)}</div></section>')

# ---- today's cards
def unit_card_before(u):
    js = uidx(u); k = UC[u] + 1; wk = ROWS[js[0]]['wk']
    strip = ('<div class="as-strip mk-2">' +
             step(1, 'strand', 'Before the unit', 'Strand assessment', b('Form A', 'as-v') + b('Form B', 'as-v') + b('Form A key', 'as-key') + b('Form B key', 'as-key')) +
             step(2, 'unit', f'First day · {wk}', 'Unit pre-assessment', b('Unit pre-assessment') + b('Slides', 'as-sl') + b('Key', 'as-key') + b('Key slides', 'as-sl')) + '</div>')
    return (f'<div class="ll-ub ll-c{UC[u]}"><div class="k">Unit {k} of 3 starts<span class="as-ck" style="margin-left:auto">Checklist <b>0/4</b></span></div>'
            f'<h2><span>Unit: </span>{E(u)}</h2><div class="s"><b>{plural(len(js), "lesson")}</b> · {wkrange(js)}</div>{strip}</div>')
def stop_before(u):
    return (f'<div class="ll-ue ll-c{UC[u]}"><div class="as-strip mk-1">' +
            step(3, 'stop', 'Last day · STOP', f'End of Unit: {E(u)}. Unit post-assessment', b('Unit post-assessment', 'as-r') + b('Slides', 'as-sl') + b('Key', 'as-key') + b('Key slides', 'as-sl')) + '</div></div>')

# ---- proposed cards
def exam_card(kind, wk):
    pre = kind == 'pre'
    when = f'Day 1 · {wk} · Block D3 starts' if pre else f'Last day of the block · {wk} · STOP'
    sub = 'One paper for the whole domain, the same for Standard, Priority and Essential. With CCSS codes.'
    place = (f'<div class="mk-place"><b>Placement check: given in D1.</b> {STRAND} was first used in block D1 this year, so it is not given again here.</div>' if pre else '')
    return (f'<div class="mk-exam"><div class="mk-row"><div class="mk-tx"><div class="as-when"><span class="mk-badge">D3</span>{when}</div>'
            f'<div class="as-what">Domain exam: {"pre" if pre else "post"} <span>· {E(DOMAIN)}</span></div><div class="mk-sub">{sub}</div></div>'
            f'<div class="as-btns">{paper_btns("Paper", "as-r")}</div></div>{place}</div>')
def unit_card_after(u, first):
    js = uidx(u); k = UC[u] + 1; wk = ROWS[js[0]]['wk']
    when = f'Day 2 · {wk}' if first else f'First day of the unit · {wk}'
    parts = ('<div class="mk-parts"><div><b>Part 1 · Key skills</b>This unit\'s 2 to 4 key skills, starting 3 grades below (Grade 2) and climbing. Stop after 2 grades missed in a row.</div>'
             f'<div><b>Part 2 · This unit\'s lessons</b>The {plural(len(js), "lesson")} of this unit on Standard pacing.</div></div>'
             '<div class="mk-how"><b>How:</b> whole class on paper from Grade 2 up. Small group read-aloud for PK to Grade 1.</div>')
    strip = ('<div class="as-strip mk-1">' + step(1, 'unit', when, 'Unit pre-assessment (Standard)', paper_btns('Paper'), parts) + '</div>')
    return (f'<div class="ll-ub ll-c{UC[u]}"><div class="k">Unit {k} of 3 starts<span class="as-ck" style="margin-left:auto">Checklist <b>0/{2 + len(set(ROWS[j]["wk"] for j in js))}</b></span></div>'
            f'<h2><span>Unit: </span>{E(u)}</h2><div class="s"><b>{plural(len(js), "lesson")}</b> · {wkrange(js)}</div>{strip}</div>')
def stop_after(u):
    return (f'<div class="ll-ue ll-c{UC[u]}"><div class="as-strip mk-1">' +
            step(2, 'stop', 'Last day of the unit · STOP', f'End of Unit: {E(u)}. Unit post-assessment (Standard)', paper_btns('Paper', 'as-r')) + '</div></div>')
def quiz_card(wk):
    n = len([j for j in wkrows(wk) if not ROWS[j]['why'] == 'Review'])
    return (f'<div class="mk-quiz"><div class="mk-tx"><div class="as-when"><span class="mk-qb">Q</span>End of week · {wk}</div>'
            f'<div class="as-what">Week {wn(wk)} quiz (Standard) <span>· {plural(n, "question")} on this week\'s new {"lesson" if n == 1 else "lessons"} + 2 review questions</span></div></div>'
            f'<div class="as-btns">{b("Quiz", "mk-q")}{b("Slides", "as-sl")}{b("Key", "as-key")}{b("Key slides", "as-sl")}{b("Print", "as-key mk-pr")}</div></div>')

# ---------------------------------------------------------------- the week lists
def list_before(weeks=('W12', 'W13', 'W17'), note=True):
    o = []
    if 'W12' in weeks:
        o.append(week('W12', [unit_card_before('Fractions A'), lesson(0)], 1, 'Unit 1 begins'))
    if 'W13' in weeks:
        o.append(week('W13', [lesson(1), lesson(2), more(1), stop_before('Fractions A')], 3, 'Unit 1 ends'))
    if 'W17' in weeks:
        o.append(gap('W14 to W16 are not shown (Unit 2 of 3: Fractions B)'))
        o.append(week('W17', [unit_card_before('Fractions and Decimals'), lesson(15), lesson(16), lesson(17), stop_before('Fractions and Decimals')], 3, 'Unit 3 begins, Unit 3 ends'))
        if note:
            o.append('<p class="mk-ann">Today the domain exam (the "CCSS assessment") is not in this list. It is a Google Drive link in the At a glance grid and in the Checklist only. Weekly quizzes are not on the site.</p>')
    return '<div class="ll-tl">' + ''.join(o) + '</div>'

def list_after(weeks=('W12', 'W13', 'W17'), quiz='card'):
    def q(wk): return [quiz_card(wk)] if quiz == 'card' else []
    def rail(wk): return (f'<a class="mk-railq">Week {wn(wk)}<br>quiz</a>' if quiz == 'rail' else '')
    cls = 'mk-hasq' if quiz == 'rail' else ''
    o = []
    if 'W12' in weeks:
        o.append(week('W12', [exam_card('pre', 'W12'), unit_card_after('Fractions A', True), lesson(0)] + q('W12'), 1, 'Domain exam: pre<br>Unit 1 begins', rail('W12'), cls))
    if 'W13' in weeks:
        o.append(week('W13', [lesson(1), lesson(2), more(1), stop_after('Fractions A')] + q('W13'), 3, 'Unit 1 ends', rail('W13'), cls))
    if 'W17' in weeks:
        o.append(gap('W14 to W16 are not shown (Unit 2 of 3: Fractions B, with a weekly quiz at the end of each week)'))
        o.append(week('W17', [unit_card_after('Fractions and Decimals', False), lesson(15), lesson(16), lesson(17), stop_after('Fractions and Decimals')] + q('W17') + [exam_card('post', 'W17')],
                      3, 'Unit 3 begins, Unit 3 ends<br>Domain exam: post', rail('W17'), cls))
    return '<div class="ll-tl">' + ''.join(o) + '</div>'

# ---------------------------------------------------------------- 1. the At a glance grid
def glance(after):
    off = 3 if after else 2          # the grid column of lesson 0
    col = lambda j: j + off
    c = []
    for wk in WEEKS:
        js = wkrows(wk); c.append(f'<span class="wh mono" style="grid-row:1;grid-column:{col(js[0])} / {col(js[-1]) + 1}">{wk}</span>')
    if after:
        c.append('<span class="wh mk-wh" style="grid-row:1;grid-column:2">Day 1</span>')
        c.append(f'<span class="wh mk-wh" style="grid-row:1;grid-column:{col(N)}">End</span>')
    c.append('<span class="lab" style="grid-row:2">Lessons</span>')
    for j, r in enumerate(ROWS):
        cl = 'll-tick' if r['other'] else f'll-tick u ll-c{UC[r["unit"]]}'
        c.append(f'<span class="{cl}" style="grid-row:2;grid-column:{col(j)}"></span>')
    c.append('<span class="lab" style="grid-row:3">Units</span>')
    for u in UNITS:
        js = uidx(u)
        c.append(f'<span class="ll-bar ll-c{UC[u]}" style="grid-row:3;grid-column:{col(js[0])} / {col(js[-1]) + 1}">Unit: {E(u)}<small>· {plural(len(js), "lesson")}</small></span>')
    c.append('<span class="lab" style="grid-row:4">Assessments</span>')
    for u in UNITS:
        js = uidx(u); to = N - 1 if u == UNITS[-1] else js[-1]
        if after:
            s = f'<span class="ll-am k-pre">{"Pre · day 2" if u == UNITS[0] else "Pre"}</span>'
        else:
            s = f'<span class="ll-am k-strand">{"S" if u == UNITS[-1] else "Strand"}</span><span class="ll-am k-pre">Pre</span>'
        c.append(f'<div class="ll-asr ll-c{UC[u]}" style="grid-row:4;grid-column:{col(js[0])} / {col(to) + 1}"><span class="s">{s}</span><span class="e"><span class="ll-am k-post">Post</span></span></div>')
    if after:
        c.append('<div class="ll-asr ll-asx" style="grid-row:4;grid-column:2"><span class="ll-am k-ccss mk-ex">Domain exam<br>Pre</span></div>')
        c.append(f'<div class="ll-asr ll-asx" style="grid-row:4;grid-column:{col(N)}"><span class="ll-am k-ccss mk-ex mk-exp">Domain exam<br>Post</span></div>')
        c.append('<span class="lab" style="grid-row:5">Weekly quiz</span>')
        for wk in WEEKS:
            js = wkrows(wk)
            c.append(f'<div class="mk-qr" style="grid-row:5;grid-column:{col(js[0])} / {col(js[-1]) + 1}"><span class="ll-am mk-qm">{wk}<br>quiz</span></div>')
    else:
        c.append(f'<div class="ll-asr ll-asx" style="grid-row:4;grid-column:{col(N)}"><span class="ll-am k-ccss">CCSS</span></div>')
    orow = 6 if after else 5
    c.append(f'<span class="lab" style="grid-row:{orow}">Other lessons</span>')
    for j, r in enumerate(ROWS):
        if r['other']:
            c.append(f'<span class="ll-dot" style="grid-row:{orow};grid-column:{col(j)}"><span>{r["why"]}</span></span>')
    cols = f'110px {"auto " if after else ""}repeat({N}, minmax(0, 1fr)) auto'
    sw = '<i class="ll-sw" style="background:linear-gradient(90deg,#0F7C7A 0%,#0F7C7A 33%,#B0500A 33%,#B0500A 67%,#1F5FAD 67%,#1F5FAD 100%)"></i>'
    key = (f'<span><i class="ll-sw" style="background:#9A7D0A"></i>Strand 4/8 · {STRAND}: the math strand these units belong to (one of 8, PK4 to Grade 5)</span>'
           f'<span>{sw}Unit: a set of lessons with its own pre-assessment and post-assessment; each unit has its own color</span>')
    if after:
        key += ('<p class="ll-kp">Assessments, in teaching order: <b>Domain exam Pre</b> day 1 of the block; <b>Pre</b> unit pre-assessment (day 2 in the first unit, because the domain exam takes day 1); '
                '<b>W12 quiz</b> weekly quiz, end of each teaching week; <b>Post</b> unit post-assessment, last day of the unit; <b>Domain exam Post</b> end of the block</p>'
                f'<span class="mk-pnote"><i></i>Placement check: given in D1 ({STRAND}). Not repeated in this block.</span>')
    else:
        key += '<p class="ll-kp">Assessments: <b>Strand</b> (or S) strand assessment, before the unit; <b>Pre</b> unit pre-assessment, first day; <b>Post</b> unit post-assessment, last day; <b>CCSS</b> the domain\'s CCSS assessment</p>'
    key += '<span><i class="ll-sw" style="border:2px dashed #6B6158"></i>Other lesson: a review, the end of an earlier unit, an early start on a later one, or a lesson not in a unit yet</span>'
    return ('<section class="ll-map"><h2>This domain at a glance <span>· one square per lesson; one unit ends before the next begins. Tap a square, a unit, a box or an assessment to open it.</span></h2>'
            f'<div class="ll-grid" style="grid-template-columns:{cols}">{"".join(c)}</div><div class="ll-key">{key}</div></section>')

first_use = ('<div class="mk-inset"><b>How the Placement check looks in the first block that uses a strand</b> (for this strand that was D1, earlier this year):'
             '<div class="mk-insrow"><span class="ll-am k-ccss mk-ex">Domain exam<br>Pre</span><span class="ll-am k-strand mk-ex">Placement<br>check</span><span class="ll-am k-pre">Pre · day 2</span>'
             '<span class="mk-arrow">then lessons, weekly quizzes, Post, Domain exam Post</span></div></div>')

def m1():
    page('1-timeline-glance-before-after', 'Pacing timeline · At a glance grid',
         f'Grade 5 · D3 {E(DOMAIN)} · W12 to W17 · Standard pacing',
         dh() + glance(False), dh() + glance(True) + first_use,
         ['<b>Domain exam</b> (red, was "CCSS") now shows twice: <b>Pre</b> in its own first column (day 1 of the block) and <b>Post</b> in the last column (end of the block).',
          '<b>Strand assessment</b> buttons are gone from every unit. It is now the <b>Placement check</b> (violet), given once per strand, in the first block that uses the strand. '
          f'{STRAND} was first used in D1, so this block shows only a small grey note: "Placement check: given in D1".',
          '<b>Unit pre-assessment</b> (the unit\'s color) moves to <b>day 2</b> in the first unit, because the domain exam pre takes day 1. Later units keep Pre on their first day.',
          '<b>New row: Weekly quiz.</b> One marker at the end of each week (W12 quiz to W17 quiz). Color: amber, the site\'s yellow #F6C96A with dark text, so it is not mixed up with teal, violet or red.',
          '<b>Unit Post</b> stays where it is (last day of each unit, red outline with the stop square). Every marker is still a 50 px button that opens its pop-up with Paper, Slides, Key, Key slides and Print.'])

def m2():
    page('2-timeline-weeks-before-after', 'Pacing timeline · Week by week list',
         f'Grade 5 · D3 {E(DOMAIN)} · W12, W13 and the block end (W17) · Standard pacing',
         list_before(), list_after(),
         ['<b>New block start card (red), day 1:</b> "Domain exam: pre" with Paper, Slides, Key, Key slides and Print. Today the domain exam is only a Drive link in the grid and the Checklist.',
          '<b>Unit start card:</b> the violet "Before the unit · Strand assessment" step is gone. The placement check is given once per strand; here a grey line says it was given in D1.',
          '<b>Unit pre-assessment moves to day 2</b> and says what is inside: Part 1 (key skills, from 3 grades below) and Part 2 (this unit\'s lessons), with one line on how to give it.',
          '<b>New small amber card at the end of each week:</b> "End of week · Week 12 quiz (Standard)", after the week\'s last lesson and after a unit STOP card if the unit ends that week.',
          '<b>W17:</b> the unit STOP card, then the Week 17 quiz, then a new block end card (red) "Domain exam: post".',
          'Every assessment keeps the same button family: filled = paper, dashed = Slides or Key slides, outline = Key and Print. The pacing name (Standard) is on each unit paper and quiz.'])

# ---------------------------------------------------------------- 3. the "When to give the assessments" box
def trow(label, btns): return f'<div class="mk-trow"><b>{label}</b>{"".join(f"<a>{x}</a>" for x in btns)}</div>'
def when_before():
    return ('<section class="mk-when"><h3><span class="mk-info">i</span>When to give the assessments</h3>'
            '<p><b>Grade level pathway: </b>Day 1: the unit pre-assessment, in the version that matches the student\'s pacing (Standard, Priority or Essential). '
            'Last day: the unit post-assessment, in the same version, and at the end of the domain the CCSS assessment.</p>'
            + ''.join(trow(f'{u} · {v}', ['Pre-assessment', 'Pre key', 'Post-assessment', 'Post key']) for u in UNITS[:1] for v in ('Standard', 'Priority', 'Essential'))
            + '<p class="mk-sm">(the same three rows for Fractions B and for Fractions and Decimals)</p>'
            '<p><b>Intervention pathway: </b>Day 1: the strand assessment for this unit\'s strand (alternate Form A and Form B from unit to unit), then the rung pre-assessment at the grade where the strand assessment places the student. '
            'Last day: the rung post-assessment.</p>'
            + trow(f'{STRAND} strand assessment', ['Form A', 'Form B', 'Form A key', 'Form B key'])
            + f'<p class="mk-sm">Rung assessments: on the <u>{STRAND} strand page</u>, on each grade rung.</p></section>')
def wrow(kind, when, what, small=''):
    sm = f'<small>{small}</small>' if small else ''
    return f'<div class="mk-wr mk-w-{kind}"><div class="w">{when}</div><div class="t"><b>{what}</b>{sm}</div></div>'
def when_after():
    g = [wrow('r', 'Day 1 of the block', 'Domain exam: pre', 'One paper per domain, the same for Standard, Priority and Essential.'),
         wrow('v', 'First block that uses a strand', 'Placement check (Form A or Form B)', 'Once per strand each year, not before every unit. It shows where each student starts.'),
         wrow('t', 'Day 2', 'Unit pre-assessment, in the class\'s pacing', 'Part 1: key skills, from 3 grades below. Part 2: this unit\'s lessons. Whole class on paper from Grade 2 up; small group read-aloud for PK to Grade 1.'),
         wrow('y', 'End of each week', 'Weekly quiz ("Week 12 quiz"), in the class\'s pacing', '1 question per new lesson that week, plus 2 review questions.'),
         wrow('t', 'Last day of the unit · STOP', 'Unit post-assessment, in the same pacing'),
         wrow('r', 'End of the block · STOP', 'Domain exam: post', 'The same domain, taken again.')]
    p = [wrow('v', 'Once per strand', 'Placement check (Form A or Form B)', 'A student 3 or more grades below generally goes to the pathway (the teacher decides). The student rejoins grade level when within 2 grades.'),
         wrow('t', 'First day of the grade rung', 'Step check: Before'),
         wrow('y', 'Each week, on review day', 'Review day quiz', 'The week\'s 3 new lessons, 2 questions each.'),
         wrow('t', 'Last day of the grade rung · STOP', 'Step check: After A'),
         wrow('t', 'Only for a student who missed', 'Step check: After B', 'Redo only the missed key skills, then take Form B.'),
         wrow('k', 'Exit bar', '80% overall and every key skill passed', 'A key skill is passed with at least 1 of its 2 questions right. Each key has a tally sheet for this.')]
    return ('<section class="mk-when"><h3><span class="mk-info">i</span>When to give the assessments</h3>'
            '<div class="mk-w2"><div><h4>Grade level pathway <span>in teaching order</span></h4>' + ''.join(g) + '</div>'
            '<div><h4>The pathway <span>for a student placed 3 or more grades below</span></h4>' + ''.join(p) + '</div></div>'
            '<details class="mk-files"><summary>The assessment files for this block (papers, keys, slides)</summary></details></section>')
def m3():
    page('3-timeline-when-box-before-after', 'Pacing timeline · "When to give the assessments" box',
         f'Grade 5 · D3 {E(DOMAIN)} · the box under the week list',
         when_before(), when_after(),
         ['Two long sentences become <b>two short lists in teaching order</b>, one line per assessment: WHEN in capitals, then WHAT, with the same color stripes as the cards (red domain exam, violet placement check, teal unit and step checks, amber quizzes).',
          '<b>Grade level pathway, new order:</b> day 1 domain exam pre; placement check only in the first block that uses a strand; day 2 unit pre (Part 1 + Part 2); weekly quiz at the end of each week; unit post on the unit\'s last day; domain exam post at the end of the block.',
          '<b>The pathway, new order:</b> placement check once per strand; step check Before on the rung\'s first day; review day quiz each week; step check After A on the last day; After B only for a student who missed; exit bar 80% and every key skill.',
          '<b>New names:</b> strand assessment is now placement check, rung pre and post are now step check Before and After, CCSS assessment is now domain exam. "Alternate Form A and Form B from unit to unit" is gone.',
          'The long rows of file links fold into one closed line ("The assessment files for this block"), because every card in the list above already has its own buttons.'])

# ---------------------------------------------------------------- 4. where the weekly quiz sits
def m4(opt):
    two = ('W12', 'W13')
    if opt == 'a':
        page('4a-weekly-quiz-option-card', 'Where the weekly quiz sits · Option A: a small card at the end of each week',
             f'Grade 5 · D3 {E(DOMAIN)} · W12 and W13 · Standard pacing', list_before(two, False), list_after(two, 'card'),
             ['A small amber card closes each week in the list: "End of week · W12 · Week 12 quiz (Standard)" with Quiz, Slides, Key, Key slides and Print.',
              'It sits in teaching order, after the week\'s last lesson (and after the unit STOP card when a unit ends that week), so an adult reading down the list meets it at the right moment.',
              'One tap opens the paper. The words say which week and which pacing, so nobody has to know what a button on the side means.',
              'Cost: one more row per week (about 70 px), six rows in this block.'],
             'After · Option A (recommended)',
             '<p class="mk-rec"><b>Recommended: Option A.</b> It needs the fewest taps (one tap to the paper, key or slides, no pop-up), it adds only one thin row per week, and it is the easiest for an instructional assistant because the quiz is written in words, in order, in the same list as the lessons.</p>')
    else:
        pop = ('<div class="mk-popwrap"><p class="mk-ann">A tap on the rail button opens this pop-up (second tap needed to reach the paper):</p>'
               '<div class="mk-pop"><small>END OF WEEK · W12</small><b>Week 12 quiz (Standard)</b>'
               f'<div class="as-btns">{b("Quiz", "mk-q")}{b("Slides", "as-sl")}{b("Key", "as-key")}{b("Key slides", "as-sl")}{b("Print", "as-key mk-pr")}</div></div></div>')
        page('4b-weekly-quiz-option-rail', 'Where the weekly quiz sits · Option B: a Quiz button on the week rail',
             f'Grade 5 · D3 {E(DOMAIN)} · W12 and W13 · Standard pacing', list_before(two, False), list_after(two, 'rail') + pop,
             ['An amber "Week 12 quiz" button sits on the week rail, at the bottom of the W12 column (the end of the week). Nothing is added inside the list.',
              'The list stays as short as it is today, plus the domain exam card.',
              'A tap opens a pop-up with Quiz, Slides, Key, Key slides and Print, so the paper is two taps away.',
              'Risks: the rail is narrow (96 px), the button is outside the reading line of the lessons, and on a phone the rail folds to a line above the week, so the quiz would show before the lessons, not after.'],
             'After · Option B',
             '<p class="mk-rec"><b>Not recommended.</b> Option B has the least clutter, but it needs two taps and is easy to miss. <b>Option A is recommended</b>: fewest taps, only one thin row per week, and easiest for an instructional assistant, who reads down the list and finds the quiz in words at the end of the week.</p>')

if __name__ == '__main__':
    which = sys.argv[1:] or ['1', '2', '3', '4a', '4b']
    if '1' in which: m1()
    if '2' in which: m2()
    if '3' in which: m3()
    if '4a' in which: m4('a')
    if '4b' in which: m4('b')
