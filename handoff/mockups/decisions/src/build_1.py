"""Decision 1: where the weekly quiz sits on the pacing timeline (index.html, the week-by-week list).
Builds static HTML (1-*.html) and PNGs at 2x. Run from the repo root:
    python3 handoff/mockups/decisions/src/build_1.py
Mockups only: nothing here is loaded by the site. Markup and class names are copied from index.html
(MaGradeLessons: unitCard, row, stopCard, the .ll-wk rail), home/lessonlist.css and lessons/tests/assess.css."""
import json, os, subprocess, sys, html, shutil

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(SRC)
ROOT = os.path.abspath(os.path.join(OUT, '..', '..', '..'))
AW = os.path.join(ROOT, 'handoff', 'mockups', 'assess-wiring', 'src')
COPY = '/mnt/project-files/mockups/decisions'
W = 1300
E = html.escape
D = json.load(open(os.path.join(AW, 'sample_g5_nf.json')))
WK = {w['wk']: [l for l in w['standard'] if l.get('ccss')] for w in D['weeks']}
UNIT = 'Fractions A'
UNIT_N = sum(1 for ls in WK.values() for l in ls if l['unit'] == UNIT and not l['review'])
def plural(n, w): return f'{n} {w}' + ('' if n == 1 else 's')
def wn(wk): return str(int(wk[1:]))

# the lesson buttons' icons: index.html MA_P (sheet, play, print, group), drawn as MaIc does (24 box, stroke 2, 18 px)
MA_P = {
 'sheet': '<path d="M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"/><path d="M14 2v5a1 1 0 0 0 1 1h5"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>',
 'play': '<path d="M5 5a2 2 0 0 1 3.008-1.728l11.997 6.998a2 2 0 0 1 .003 3.458l-12 7A2 2 0 0 1 5 19z"/>',
 'print': '<path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><path d="M6 9V3a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v6"/><rect x="6" y="14" width="12" height="8" rx="1"/>',
 'group': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>'}
def ic(n, col='#1A1614', s=18):
    return (f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="{col}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{MA_P[n]}</svg>')

HEAD = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<link rel="stylesheet" href="{ROOT}/home/fonts.css">
<link rel="stylesheet" href="{ROOT}/home/lessonlist.css">
<link rel="stylesheet" href="{ROOT}/lessons/tests/assess.css">
<link rel="stylesheet" href="{SRC}/1-mock.css">
</head><body>'''

def b(label, cls=''): return f'<a class="as-b {cls}">{label}</a>'
def step(num, kind, when, what, btns):
    return (f'<div class="as-step as-{kind}"><div class="as-when"><span class="as-num">{num}</span>{when}</div>'
            f'<div class="as-what">{what}</div><div class="as-btns">{btns}</div></div>')

# ---- today's pieces, as index.html draws them
def lesson(l):
    meta = f'<i>Unit: {E(l["unit"])}</i> · ' + ' · '.join(l['ccss'])
    return (f'<div class="ll-ls ll-c0"><div class="t"><b>{E(l["name"])}</b><small>{meta}</small></div><div class="ll-lb">'
            f'<a class="ll-b">{ic("sheet")}Sheet</a><a class="ll-b pri">{ic("play", "#FBF7EF")}Slides</a><a class="ll-b">{ic("print")}Print</a>'
            f'<a class="ll-b">{ic("group")}Group</a><a class="ll-b">{ic("sheet")}HW</a></div></div>')
def unit_card():
    strip = ('<div class="as-strip mk-2">' +
             step(1, 'strand', 'Before the unit', 'Strand assessment', b('Form A', 'as-v') + b('Form B', 'as-v') + b('Form A key', 'as-key') + b('Form B key', 'as-key')) +
             step(2, 'unit', 'First day · W12', 'Unit pre-assessment', b('Unit pre-assessment') + b('Slides', 'as-sl') + b('Key', 'as-key') + b('Key slides', 'as-sl')) + '</div>')
    return (f'<div class="ll-ub ll-c0"><div class="k">Unit 1 of 3 starts<span class="as-ck" style="margin-left:auto">Checklist <b>0/4</b></span></div>'
            f'<h2><span>Unit: </span>{UNIT}</h2><div class="s"><b>{plural(UNIT_N, "lesson")}</b> · W12 to W13</div>{strip}</div>')
def stop_card():
    return ('<div class="ll-ue ll-c0"><div class="as-strip mk-1">' +
            step(3, 'stop', 'Last day · STOP', f'End of Unit: {UNIT}. Unit post-assessment',
                 b('Unit post-assessment', 'as-r') + b('Slides', 'as-sl') + b('Key', 'as-key') + b('Key slides', 'as-sl')) + '</div></div>')
def week(wk, items, rail_extra='', cls=''):
    return (f'<section class="ll-wk {cls}"><div class="rail"><b class="mono">{wk}</b><small>{plural(len(WK[wk]), "lesson")}</small>{rail_extra}</div>'
            f'<div class="ll-items">{"".join(items)}</div></section>')

# ---- proposed pieces
def qsub(wk):
    n = len(WK[wk])
    return f'{plural(n, "question")} on this week\'s {"lesson" if n == 1 else "lessons"} + 2 review questions'
def quiz_btns(wk):   # the same button family as every assessment today: filled = the paper, dashed = slides, outline = key
    return b(f'Week {wn(wk)} quiz', 'mk-q') + b('Slides', 'as-sl') + b('Key', 'as-key') + b('Key slides', 'as-sl')
def quiz_card(wk):
    return ('<div class="ll-ue mk-wq"><div class="as-strip mk-1"><div class="as-step mk-quiz">'
            f'<div class="as-when"><span class="as-num">Q</span>End of the week · {wk}</div>'
            f'<div class="as-what">Weekly quiz (Standard)<small>{qsub(wk)}</small></div>'
            f'<div class="as-btns">{quiz_btns(wk)}</div></div></div></div>')
def rail_btn(wk, open_=False):
    return f'<a class="mk-railq{" open" if open_ else ""}">Week {wn(wk)}<br>quiz</a>'
def quiz_pop(wk):
    return (f'<div class="mk-pop"><div class="pwl-ph"><div><small>End of the week · {wk}</small><b>Weekly quiz (Standard)</b></div><span class="pwl-x">×</span></div>'
            f'<div class="pwl-pb"><p class="gl-when">Give it on the last day of {wk}. About 10 minutes.</p><p class="gl-note">{qsub(wk)}.</p>'
            f'<div class="gl-btns">{quiz_btns(wk)}</div></div></div>')

def timeline(opt):
    w12 = [unit_card()] + [lesson(l) for l in WK['W12']]
    w13 = [lesson(l) for l in WK['W13']] + [stop_card()]
    if opt == 'a': w12.append(quiz_card('W12')); w13.append(quiz_card('W13'))
    if opt == 'b':
        return ('<div class="ll-tl mk-anchor">' + week('W12', w12, rail_btn('W12'), 'mk-hasq') +
                '<div class="mk-anchor">' + week('W13', w13, rail_btn('W13', True), 'mk-hasq') + quiz_pop('W13') + '</div></div>')
    return '<div class="ll-tl">' + week('W12', w12) + week('W13', w13) + '</div>'

PANELS = {
 'before': ('mk-pb', 'mk-hb', 'Before (today)', '<small>The week list has lessons and unit assessments. No weekly quiz.</small>', ''),
 'a': ('mk-pa', 'mk-ha', 'Option A: card at the end of each week <span class="mk-pick">my pick</span>', '',
       '<p class="mk-note"><span class="mk-new">New</span> A yellow <b>Weekly quiz</b> card is the last item of every week, after the week\'s lessons (and after the STOP card when a unit ends that week). One tap opens the quiz, its slides or its key.</p>'),
 'b': ('mk-po', 'mk-ho', 'Option B: button on the week label', '',
       '<p class="mk-note"><span class="mk-new">New</span> A yellow <b>Week 12 quiz</b> button sits under the week label on the left. A tap opens a small pop-up with the quiz, its slides and its key (shown open here for W13). The list itself stays as it is today.</p>'),
}
def panel(k):
    cls, hc, title, sub, note = PANELS[k]
    return f'<section class="mk-panel {cls}"><div class="mk-h {hc}">{title}{sub}</div><div class="mk-site">{note}{timeline(k)}</div></section>'

# ---- the quiz when it opens: one printed page, 7 mm blue circled question numbers
def fr(n, d): return f'<span class="fr"><b>{n}</b><b>{d}</b></span>'
def qbox(n, title, eq): return (f'<div class="mk-qbox"><span class="mk-qn">{n}</span><p class="mk-qt">{title}</p><div class="mk-eq">{eq} = <span class="mk-ans"></span></div></div>')
def sheet():
    return ('<div class="mk-sheet"><div class="hd"><h3>Week 13 quiz<small>Grade 5 · Fractions A · Standard pacing · W13</small></h3>'
            '<span class="nm">Name<i></i>Date<i class="d"></i></span></div>'
            '<h4>This week</h4><div class="mk-qrow">' +
            qbox(1, 'Add.', fr(2, 3) + ' + ' + fr(1, 4)) + qbox(2, 'Add.', '1' + fr(1, 2) + ' + 2' + fr(1, 4)) + qbox(3, 'Subtract.', '3' + fr(3, 4) + ' − 1' + fr(1, 2)) +
            '</div><h4 class="rv">Review</h4><div class="mk-qrow mk-rvrow">' +
            qbox(4, 'Add.', fr(3, 8) + ' + ' + fr(2, 8)) + qbox(5, 'Subtract.', fr(5, 6) + ' − ' + fr(1, 6)) +
            '</div><div class="mk-score"><span><b>This week</b><i></i>/ 3</span><span><b>Review</b><i></i>/ 2</span><span>Put up your hand. I can read a question to you.</span></div></div>')
def opened():
    return ('<section class="mk-panel mk-pq"><div class="mk-h mk-hq">When the quiz opens<small>The same in Option A and Option B</small></div><div class="mk-site"><div class="mk-open">' + sheet() +
            '<div class="mk-say"><h3>One printed page: Week 13 quiz</h3><ul>'
            '<li>1 question for each lesson taught this week (3 in W13), then a 2-question Review from earlier weeks.</li>'
            '<li>Every question number is a 7 mm blue circle, like every printed assessment now.</li>'
            '<li>The buttons match every other assessment on the site: filled opens the paper, dashed opens the slides (one question per slide), outline opens the key.</li></ul>'
            f'<div class="as-step mk-quiz" style="border-radius:12px;border:1px solid var(--q-line);border-left:6px solid var(--q)"><div class="as-btns">{quiz_btns("W13")}</div></div>'
            '<h3 style="margin-top:18px">Side by side</h3><table class="mk-cmp"><tr><th></th><th>Option A: card</th><th>Option B: week label button</th></tr>'
            '<tr><td><b>Taps to the paper</b></td><td>1</td><td>2 (button, then pop-up)</td></tr>'
            '<tr><td><b>Words on screen</b></td><td>"Weekly quiz", the week, how many questions</td><td>"Week 13 quiz" only, until tapped</td></tr>'
            '<tr><td><b>Room it takes</b></td><td>One more row per week (about 75 px)</td><td>None in the list</td></tr>'
            '<tr><td><b>Order</b></td><td>In teaching order, after the last lesson</td><td>At the top of the week, beside the first lesson</td></tr>'
            '<tr><td><b>On a phone</b></td><td>Same card, full width</td><td>The week label moves above the lessons, so the button sits before them</td></tr></table>'
            '<p class="mk-rec"><b>My pick: Option A.</b> The quiz is written in words, in order, in the same list as the lessons, so an instructional assistant meets it at the right moment and opens it with one tap.</p>'
            '</div></div></div></section>')

def write(name, body, title, sub):
    h = HEAD + f'<header class="mk-top"><h1>{title}</h1><p>{sub}</p></header>' + body + '</body></html>'
    assert chr(0x2014) not in h and chr(0x2013) not in h
    for bad in ('test', 'intervention', 'reteach'):   # words never shown (class names and paths aside)
        import re
        txt = re.sub(r'<[^>]+>', ' ', h.split('<body>')[1]).lower()
        assert not re.search(r'\b' + bad + r'\b', txt), bad
    p = os.path.join(SRC, name + '.html'); open(p, 'w').write(h)
    png = os.path.join(OUT, name + '.png')
    subprocess.run([sys.executable, os.path.join(AW, 'render.py'), p, png, str(W)], check=True, cwd=ROOT)
    if os.path.isdir(os.path.dirname(COPY)): os.makedirs(COPY, exist_ok=True); shutil.copy(png, COPY)

SUB = 'Pacing timeline, week by week · Grade 5 · D3 Number &amp; Operations: Fractions · W12 and W13 · Standard pacing'
write('1-weekly-quiz-spot', panel('before') + panel('a') + panel('b') + opened(), 'Decision 1: where does the weekly quiz sit?', SUB)
write('1a-weekly-quiz-card', panel('a'), 'Decision 1, Option A: weekly quiz card at the end of each week', SUB)
write('1b-weekly-quiz-week-label', panel('b'), 'Decision 1, Option B: weekly quiz button on the week label', SUB)
