"""Decisions round 4 (Tim, 13 Dec): the three before / after pictures of round 3, changed in the AFTER panels only.
    4-daily-panel-assessments-before-after-v4     the home page Today + This week panel
    5a-pathway-progress-before-after-v4           "This strand at a glance" bars and the pop-up
    5b-pathway-overview-summary-before-after-v4   the summary at the top of a strand page
Run from the repo root:   python3 handoff/mockups/decisions/src/build_v4.py
Mockups only: nothing here is loaded by the site. "Before" is redrawn from origin/main (read-only copy in MAIN).
What Tim asked for after v3, and this draws:
  1. the weekly quiz sits in the same box as the lessons: one more cell in the row, same size and shape, filled with the
     strand color like a lesson, marked with a black circle and a white Q in place of a number
  2. "class" becomes "instructional group", and the group's NAME is the identity (side bar, chips, rows), not the grade.
     Placeholder names: Falcons (grade level, Grade 5, Standard pacing) and Oryx (pathway group on Fractions, now at Grade 4)
Kept from v3: no scores, no names of students, "Given" marks only, CCSS codes on every row, My Teaching gone.
The build fails if an em dash or en dash, or the words "test", "TA", "reteach" or "rung", or a score / percent, is in the
visible text, or if the word "class" is left in an AFTER panel."""
import colorsys, html, json, os, re, shutil, subprocess, sys, time

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(SRC)
ROOT = os.path.abspath(os.path.join(OUT, '..', '..', '..'))
AW = os.path.join(ROOT, 'handoff', 'mockups', 'assess-wiring', 'src')
MAIN = '/home/claude/main-wt' if os.path.isdir('/home/claude/main-wt') else ROOT      # origin/main, read only
COPY = '/mnt/project-files/mockups/decisions'
W = 2560
E = html.escape
PW = json.load(open(os.path.join(MAIN, 'lessons', 'intervention', 'pathways.json')))
FDP = [s for s in PW['strands'] if s['id'] == 'fractions-decimals-percentages'][0]
STRAND = FDP['name']
GN = {'K': 'Kindergarten', 'G1': 'Grade 1', 'G2': 'Grade 2', 'G3': 'Grade 3', 'G4': 'Grade 4', 'G5': 'Grade 5'}
CRIT = {r['grade']: [s for s in r['steps'] if s.get('critical')] for r in FDP['rungs']}      # the Critical path view (the default)
START = 'G3'                                         # the sample class starts this strand at Grade 3
SHOWN = ['G3', 'G4', 'G5']
N_LES = sum(len(CRIT[g]) for g in SHOWN)             # 34

# ---- pathway.js darker(): the strand color made darker until it has 5.5:1 on white (the outline of a block)
def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]; c = [v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4 for v in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
def darker(fill):
    r, g, b = [int(fill[i:i + 2], 16) / 255 for i in (1, 3, 5)]; hh, l, s = colorsys.rgb_to_hls(r, g, b); c = fill
    while (1.05) / (lum(c) + .05) < 5.5 and l > 0:
        l -= .005; c = '#%02X%02X%02X' % tuple(round(v * 255) for v in colorsys.hls_to_rgb(hh, max(l, 0), s))
    return c
SF, ST = '#F6C96A', '#FFF1C9'; SD = darker(SF)       # pathway.js STRAND_COL for this strand: yellow
GVARS = f'--sf:{SF};--sd:{SD};--st:{ST}'

P = {'check': '<path d="M5 12l5 5L20 7"/>', 'home': '<path d="M3 11l9-8 9 8M5 10v10h14V10"/>', 'prev': '<path d="M15 18l-6-6 6-6"/>',
     'info': '<circle cx="12" cy="12" r="9"/><path d="M12 16v-4M12 8h.01"/>', 'bars': '<path d="M4 6h16v4H4zM4 14h7v4H4zM13 14h7v4h-7z"/>',
     'play': '<path d="M5 5a2 2 0 0 1 3.008-1.728l11.997 6.998a2 2 0 0 1 .003 3.458l-12 7A2 2 0 0 1 5 19z"/>',
     'sheet': '<path d="M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8l6 6v12a2 2 0 0 1-2 2z"/><path d="M14 2v6h6M16 13H8M16 17H8"/>',
     'down': '<path d="M6 9l6 6 6-6"/>', 'eyeoff': '<path d="M3 3l18 18M10.6 5.1A10 10 0 0 1 22 12a10 10 0 0 1-2.2 3.3M6.3 6.3A10 10 0 0 0 2 12a10 10 0 0 0 13.4 6.3M9.9 9.9a3 3 0 0 0 4.2 4.2"/>'}
def ic(n, s=20, col='currentColor'):
    return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="{col}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{P[n]}</svg>'

HEAD = '<!doctype html><html lang="en"><head><meta charset="utf-8">\n' + ''.join(f'<link rel="stylesheet" href="{p}">\n' for p in [
    f'{MAIN}/home/fonts.css', f'{MAIN}/home/lessonlist.css', f'{MAIN}/lessons/tests/assess.css', f'{MAIN}/home/home.css',
    f'{MAIN}/lessons/intervention/pathway.css', f'{MAIN}/lessons/intervention/ladder.css', f'{SRC}/4-mock.css', f'{SRC}/v4-mock.css']) + '</head><body>'

def panel(kind, title, sub, body, prop=False):
    cls, hc = ('mk-pb', 'mk-hb') if kind == 'before' else ('mk-pa', 'mk-ha')
    tag = '<span class="v3-prop">Proposal</span>' if prop else ''
    return f'<section class="mk-panel {cls}"><div class="mk-h {hc}">{title}{tag}<small>{sub}</small></div><div class="mk-site">{body}</div></section>'
def two(before, after, notes=''): return f'<div class="v3-two"><div class="v3-col l">{before}{notes}</div><div class="v3-col r v3-after">{after}</div></div>'
def what(items, title='What changes'):
    return f'<div class="mk-what"><h2>{title}</h2><ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul></div>'
GL, PG = 'Falcons', 'Oryx'                          # placeholder instructional group names: grade level group, pathway group
PNOTE = ('<p class="v3-pnote"><b>Proposal.</b> A "Given" mark is saved to the instructional group Progress page (teacher name + PIN), the same place as "taught" marks. '
         'That page is not built yet. <b>The group names "Falcons" and "Oryx" are placeholders.</b></p>')

DONE = []
def write(name, body, title, sub):
    h = HEAD + f'<header class="mk-top"><h1>{title}</h1><p>{sub}</p></header>' + body + '</body></html>'
    txt = re.sub(r'<svg.*?</svg>', ' ', h.split('<body>')[1], flags=re.S); txt = html.unescape(re.sub(r'<[^>]+>', ' ', txt))
    assert chr(0x2014) not in txt and chr(0x2013) not in txt, 'dash in visible text: ' + name
    for bad in ('test', 'tests', 'tested', 'testing', 'reteach', 'reteaching', 'lots of', 'score', 'pass', 'passed', 'fail', 'failed', 'percent',
                'colour', 'recognise', 'programme', 'teaching assistant', 'dirham', 'dirhams', 'rung'):
        hit = re.search(r'\b' + bad + r'\b', txt.lower())
        ok = bad in ('score', 'pass', 'passed', 'fail', 'failed', 'percent') and all(re.search(r'\bno (names?, no )?scores?\b|no scores', txt[max(0, m.start() - 40):m.end() + 5].lower()) for m in re.finditer(r'\b' + bad + r'\b', txt.lower()))
        assert not hit or ok, f'"{bad}" in {name}: ...{txt[max(0, hit.start() - 50):hit.end() + 30]}...'
    assert not re.search(r'\bTAs?\b', txt), 'TA in ' + name
    assert not re.search(r'\d\s*%|\d+\s*/\s*\d+', txt), 'a percent or a score in ' + name
    aft = h.split('<div class="v3-col r v3-after">')[1]
    aft = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<svg.*?</svg>', ' ', aft, flags=re.S)))
    hit = re.search(r'\bclass(es)?\b', aft, flags=re.I)
    assert not hit, f'"class" in the AFTER panel of {name}: ...{aft[max(0, hit.start() - 50):hit.end() + 30]}...'
    assert 'v3' not in txt, 'v3 in the visible text of ' + name
    p = os.path.join(SRC, name + '.html'); open(p, 'w').write(h)
    png = os.path.join(OUT, name + '.png')
    subprocess.run([sys.executable, os.path.join(AW, 'render.py'), p, png, str(W)], check=True, cwd=ROOT)
    DONE.append(png)

Q = '<span class="v3-q">Q</span>'; QS = '<span class="v3-q s">Q</span>'
CK = '✓'

# =====================================================================================================================
# 4. the daily panel: Today + This week (home/home.js)
# =====================================================================================================================
G4L = CRIT['G4']
def head(after):
    if after:
        return ('<div class="hm-head"><p class="hm-k">Good morning</p><h2 class="serif">Today</h2>'
                f'<p class="hm-classline"><span>Today · Tuesday 15 December · Week 14 · My instructional groups: <b>{GL}</b> and <b>{PG}</b></span><u>change</u></p></div>')
    return ('<div class="hm-head"><p class="hm-k">Good morning</p><h2 class="serif">Today</h2>'
            '<p class="hm-classline"><span>Today · Tuesday 15 December · Week 14 · My class: <b>Grade 5</b> · Standard pacing</span><u>change</u></p></div>')
def arow(d, typ, name, links, ccss='', given=None, quiz=False, today=False):
    """home.js AssessRow. given: None = main today (no mark); [] = "Mark given"; ['Falcons'] = "Given ✓ Falcons" """
    lk = ''.join(f'<a>{l}</a>' for l in links)
    g = '' if given is None else (f'<span class="v3-g on">Given {CK}' + ''.join(f'<span class="v3-cls">{c}</span>' for c in given) + '</span>' if given else '<span class="v3-g">Mark given</span>')
    return (f'<li class="hm-arow{" v3-qr" if quiz else ""}"><b class="hm-aday">{"<span class=v3-tdy>today</span>" if today else ""}{d}</b>'
            f'<span class="hm-aname"><small>{Q if quiz else ""}{typ}</small><span>{name}</span>{"<i>" + ccss + "</i>" if ccss else ""}</span><span class="hm-alinks">{lk}</span>{g}</li>')
PK, PS = ['Print', 'Key'], ['Print', 'Slides']
def chip(n, t, tag='', on=False, taught=False):
    return (f'<div class="hm-chipw{" on" if on else ""}{" v3-tt" if taught else ""}"><span class="hm-chip"><b>{CK + " " if taught else ""}Lesson {n}</b> · {E(t)}'
            + (f'<span class="hm-tag">{tag}</span>' if tag else '') + '</span></div>')
def qchip(t):
    h, _, r = t.rpartition('Weekly quiz')
    return f'<div class="hm-chipw v3-qc"><span class="hm-chip">{QS}{h}<b>Weekly quiz</b>{r}</span></div>'
def acts():
    return (f'<div class="hm-tp"><span class="hm-teach">{ic("play", 26, "#fff")}Teach</span><span class="hm-btn hm-partsbig">{ic("sheet", 22)}Parts</span>'
            f'<span class="hm-btn hm-taught">{ic("check")}Mark taught</span><u>Choose another lesson</u><span class="v3-pack">Print today\'s pack<br>(not drawn)</span></div>')
GL_W = ['Multi-step problems', 'Multiply fractions by integers', 'Multiply fractions by fractions', 'Multiplication as scaling']
C_FB = '5.NF.B.4 · 5.NF.B.5 · 5.NF.B.6 · 5.NF.B.7'
C_W14 = '5.NF.A.2 · 5.NF.B.4 · 5.NF.B.5'
C_G3 = '3.NF.A.1 · 3.NF.A.2 · 3.NF.A.3'
C_G4 = '4.NF.A.1 · 4.NF.A.2 · 4.NF.B.3 · 4.NF.B.4'
C_G4W1 = '4.NF.A.1'

def grade_card(after):
    if after:
        asx = ('<div class="hm-todayas"><p class="hm-k">Assessment today</p><ul>' +
               arow('Tue', 'Unit pre-assessment · Standard · first day of the unit', 'Unit: Fractions B', PK, C_FB, [GL]) + '</ul></div>')
        chips = (chip(1, GL_W[0], taught=True) + chip(2, GL_W[1], 'today', True) + chip(3, GL_W[2]) + chip(4, GL_W[3]) + qchip('Weekly quiz · Thu'))
    else:
        asx = ('<div class="hm-todayas"><p class="hm-k">Assessments on this day</p><ul>' +
               arow('Tue', 'Strand assessment, Form B', f'{STRAND} (before Unit: Fractions B)', PK) +
               arow('Tue', 'Unit pre-assessment · Standard', 'Fractions B', PK) + '</ul></div>')
        chips = chip(1, GL_W[0]) + chip(2, GL_W[1], 'today', True) + chip(3, GL_W[2]) + chip(4, GL_W[3])
    big = f'<span class="v4-nm">{GL}</span><small>Instructional group</small>' if after else '<span>G5</span><small>My class</small>'
    return (f'<article class="hm-today"><div class="hm-big" style="background:#8B7FC0;color:#F5F3FB">{big}</div><div class="hm-main">'
            '<p class="hm-k">Grade level pathway</p><p class="hm-track">On track with the calendar</p>'
            '<div class="hm-pills"><span class="hm-pill">Grade 5</span><span class="hm-pill pace">Standard pacing</span><span class="hm-pill now">Week 14 · lesson 2 of 4</span></div>'
            f'<h2 class="hm-title">{GL_W[1]}</h2><p class="hm-sub2"><b>Unit: Fractions B</b> · 5.NF.B.4</p>{acts()}{asx}'
            f'<div class="hm-week"><p class="hm-k">This week</p><div class="hm-chips">{chips}</div></div></div></article>')

def path_card(after):
    L = G4L
    if after:
        k = f'Pathway group · {STRAND}'; small = 'Pathway'
        pills = '<span class="hm-pill">Fractions · Grade 4</span><span class="hm-pill pace">Standard pacing</span><span class="hm-pill now">Grade 4 · week 1 of 6</span><span class="hm-pill now">Week 14 · lesson 2 of 3</span>'
        asx = ('<div class="hm-todayas"><p class="hm-k">Assessment today</p><ul>' +
               arow('Tue', 'Step check · After B · Grade 3 · only for students who missed After A', f'{STRAND}, Grade 3', PK, C_G3, []) + '</ul></div>')
        chips = chip(1, L[0]['title'], taught=True) + chip(2, L[1]['title'], 'today', True) + chip(3, L[2]['title']) + qchip('Review day · Weekly quiz · Thu')
    else:
        k = f'Intervention pathway · {STRAND}'; small = 'Intervention'
        pills = '<span class="hm-pill">Grade 4 Intervention</span><span class="hm-pill pace">Standard pacing</span><span class="hm-pill now">Intervention week 1 of 9</span><span class="hm-pill now">Week 14 · lesson 2 of 2</span>'
        asx = ''; chips = chip(1, L[0]['title']) + chip(2, L[1]['title'], 'today', True)
    big = f'<span class="v4-nm">{PG}</span><small>Instructional group</small>' if after else f'<span>G4</span><small>{small}</small>'
    return (f'<article class="hm-today"><div class="hm-big" style="background:#6B4FBB;color:#fff">{big}</div><div class="hm-main">'
            f'<p class="hm-k">{k}</p><p class="hm-track">On track with the calendar</p><div class="hm-pills">{pills}</div>'
            f'<h2 class="hm-title">{E(L[1]["title"])}</h2><p class="hm-sub2"><b>Unit: {E(L[1]["unit_name"])}</b> · {E(L[1]["ccss"])}</p>{acts()}{asx}'
            f'<div class="hm-week"><p class="hm-k">This week</p><div class="hm-chips">{chips}</div></div></div></article>')

def week_before():
    return ('<section class="hm-assess"><div class="hm-ahead"><p class="hm-k">This week · Week 14</p><span class="hm-sub2">assessments for this class</span><u>Assessment calendar</u></div><ul>' +
            arow('Sun', 'Intervention · Strand assessment, Form A', f'{STRAND} (where to start each student)', PK) +
            arow('Sun', 'Intervention · Intervention pre-assessment', f'{STRAND}, Grade 4 Intervention', PK) +
            arow('Tue', 'Strand assessment, Form B', f'{STRAND} (before Unit: Fractions B)', PK) +
            arow('Tue', 'Unit pre-assessment · Standard', 'Fractions B', PK) + '</ul></section>')
def ask(q, classes, fine):
    lab = ''.join(f'<label class="{"on" if on else ""}"><em>{CK if on else ""}</em><span>{c}</span>{"<small>open now</small>" if now else ""}</label>' for c, on, now in classes)
    return (f'<p class="gb-q">{q}</p><div class="gb-cl">{lab}</div><div class="gb-bt"><span class="gb-sv">Save</span><span class="gb-op">Cancel</span></div>'
            f'<p class="gb-fine">{fine}</p>')
def week_after():
    return ('<section class="hm-assess"><div class="hm-ahead"><p class="hm-k">Assessments this week · Week 14</p><span class="hm-sub2">for my instructional groups: ' + GL + ' and ' + PG + '</span><u>Assessment calendar</u></div>'
            f'<p class="v3-grp gl"><b class="v4-gn">{GL}</b>Grade level · Grade 5 · Standard pacing<small>1 of 2 given</small></p><ul>' +
            arow('Tue', 'Unit pre-assessment · Standard · first day of the unit', 'Unit: Fractions B', PK, C_FB, [GL], today=True) + '</ul>'
            '<div class="v3-ask">' + ask('Given for which instructional group?', [(GL, True, True), (PG, False, False)], 'Tick one or more. Untick a group to undo. Shown after a tap on "Given" or "Mark given".') + '</div><ul>' +
            arow('Thu', 'Weekly quiz · Standard', 'Week 14 quiz', PS, C_W14, [], quiz=True) + '</ul>'
            f'<p class="v3-grp pw"><b class="v4-gn">{PG}</b>Pathway group · {STRAND} · Grade 4<small>1 of 2 given · After B only if needed</small></p><ul>' +
            arow('Sun', 'Step check · Before · Grade 4 · first day', f'{STRAND}, Grade 4', PK, C_G4, [PG]) +
            arow('Tue', 'Step check · After B · Grade 3 · only for students who missed After A', f'{STRAND}, Grade 3', PK, C_G3, [], today=True) +
            arow('Thu', 'Weekly quiz · Pathway · review day', 'Grade 4, week 1 quiz', PS, C_G4W1, [], quiz=True) + '</ul></section>')

def build_4():
    gone = ('<p class="v3-gone"><b>My Teaching is gone.</b> A teacher marks lessons taught and assessments given right here, '
            'and on each pathway\'s progress bars. No separate weekly page.</p>')
    before = panel('before', 'Before (main today)', 'Old assessment types. No weekly quiz for fractions (only place value quizzes are built). Nothing shows what is done.',
                   head(False) + grade_card(False) + path_card(False) + week_before())
    after = panel('after', 'After', 'Each Today card is named for its instructional group. The weekly quiz sits with the lessons, marked by a black circled Q.',
                  PNOTE + gone + head(True) + grade_card(True) + path_card(True) + week_after(), prop=True)
    body = two(before, after, what([
        '<b>New in v4: "class" is now "instructional group", and each group has a name.</b> The side bar of each Today card shows the name big (Falcons, Oryx) with "Instructional group" under it, so it is clear which of today\'s lessons is for which group. The grade moves to a small pill.',
        '<b>New in v4: the weekly quiz sits in the same box as the lessons.</b> In "This week" the quiz chip looks like a lesson chip, with a black circle and a white Q in front of "Weekly quiz · Thu". No separate yellow chip.',
        '<b>The same black circled Q</b> marks the weekly quiz rows in "Assessments this week". The row keeps a light yellow tint (your earlier pick for the weekly quiz card), but the Q is the marker. Its links are Print and Slides.',
        '<b>"Assessments this week" is built into the daily panel.</b> It lists the week under one heading per instructional group, each starting with the group name.',
        '<b>The rebuilt types:</b> unit pre-assessment (first day of the unit), unit post-assessment (last day), Weekly quiz at the end of the week, the CCSS domain assessment at the end of a domain. '
        'On the pathway: placement check once per strand, a step check per grade (Before, After A, After B), and a weekly quiz on the review day. The strand assessment before every unit is gone.',
        '<b>CCSS codes on every row</b>, in small type under the name.',
        '<b>"Mark given"</b> works like "Mark taught". It asks "Given for which instructional group?" (drawn open under the first row). After that the row shows "Given ' + CK + '" with the group name, such as Falcons.',
        '<b>Today\'s card shows today\'s assessment</b> for that instructional group, with the same row and the same mark.',
        '<b>Results stay on paper with the teacher.</b> The site keeps only "given" per instructional group: no names of students, no scores.',
        '<b>My Teaching is removed.</b> Its job (what did this group do this week?) is done by this panel and by each pathway\'s progress (pictures 5a and 5b).',
        'The group names "Falcons" and "Oryx" are placeholders.']))
    write('4-daily-panel-assessments-before-after-v4', body, '4. Daily panel: assessments this week, built in (v4)',
          'Home page, Today + This week · sample: Tuesday of Week 14 · two instructional groups: Falcons (Grade 5, Standard pacing) and Oryx (pathway group on Fractions, at Grade 4)')

# =====================================================================================================================
# 5a. the pathway progress bars: "This strand at a glance" (lessons/intervention/pathway.js)
# =====================================================================================================================
TAUGHT = {'G3': 3, 'G4': 1, 'G5': 0}                 # the pathway group on Tuesday of Week 14
def fold(after):
    more = ' Their step checks and quizzes fold with them.' if after else ''
    return (f'<div class="sg-fold">{ic("eyeoff", 18)}<span><b>Kindergarten, Grade 1 and Grade 2</b> hidden (starting at Grade 3).{more}</span><u>Show</u></div>')
def glance_head(after):
    sub = ('one bar per grade, one block per lesson in order, and each assessment where it happens. Tap a block to open it and mark it.' if after
           else 'one bar per grade, one block per lesson in order. Tap a block to see the lesson and mark it as taught.')
    return (f'<h2><div>This strand at a glance <span>· {sub}</span></div><span class="sg-chips"><span class="v3-sgc">Starting at <b>Grade 3</b>{ic("down", 16)}</span>'
            f'<span class="gb-cc"><i></i>{PG if after else "5A"}</span></span></h2>')
def blk(n, done, cls=''): return f'<span class="gb-c{" done" if done else ""}{cls}">{n}</span>'
def glance_before(open_=('G4', 2)):
    rows = ('<div class="pwg-row pwg-start"><span class="pwg-lab">Start</span><div class="gb-srow"><span class="gb-as k-strand">Strand assessment</span>'
            '<small>before each unit: it shows where each student starts</small></div></div>' + fold(False))
    for g in SHOWN:
        n = len(CRIT[g]); t = TAUGHT[g]
        ls = ''.join(f'<span class="gb-c{" done" if i < t else ""}"' + (' style="box-shadow:0 0 0 2px var(--sd),inset 0 0 0 3.5px #1A1614"' if (g, i + 1) == open_ else '') + f'>{i + 1}</span>' for i in range(n))
        rows += (f'<div class="pwg-row"><span class="pwg-rung"><b>{g}</b><small>{t} of {n} taught</small></span>'
                 f'<div class="gb-line"><span class="gb-as k-pre">Pre</span><div class="gb-ls">{ls}</div><span class="gb-as k-post">Post</span></div></div>')
    key = ('<div class="ll-key gb-key"><span><i class="gb-sw t"></i><b>Taught</b></span><span><i class="gb-sw n"></i><b>Not taught yet</b></span>'
           '<span><i class="gb-sw sa"></i><b>Strand assessment</b></span><span><i class="gb-sw pr"></i><b>Pre</b> first day</span><span><i class="gb-sw po"></i><b>Post</b> last day</span></div>')
    return f'<section class="ll-map pwl-map gb" style="{GVARS}">{glance_head(False)}{rows}{key}</section>'

def ab(kind, done=False, open_=False, due=False):
    c = f'{" done" if done else ""}{" open" if open_ else ""}{" due" if due else ""}'
    if kind == 'bf': return f'<span class="v3-blk bf{c}">Before</span>'
    if kind == 'aa': return f'<span class="v3-blk aa{c}"><b>After</b><b>A</b></span>'
    if kind == 'ab': return f'<span class="v3-blk ab{c}"><b>After B</b><small>if needed</small></span>'
    return f'<span class="gb-c v4-qz{" done" if done else ""}"><span class="v4-qb">Q</span></span>'
GIVEN = {'G3': {'bf', 'q1', 'aa'}, 'G4': {'bf'}, 'G5': set()}
def n_q(g): return len(CRIT[g]) // 3
N_AS = 1 + sum(2 + n_q(g) for g in SHOWN)            # placement + Before + After A + the weekly quizzes (After B is not counted): 18
N_GIVEN = 1 + sum(len(GIVEN[g]) for g in SHOWN)      # 5
def glance_after(open_=True):
    rows = ('<div class="pwg-row pwg-start"><span class="pwg-lab">Start</span><div class="gb-srow"><span class="v3-pc done">Placement check<small>Form A or Form B</small></span>'
            '<small>once per strand, at the start: it shows where each student starts</small></div></div>' + fold(True))
    for g in SHOWN:
        n = len(CRIT[g]); t = TAUGHT[g]; G = GIVEN[g]; nq = n_q(g); ls = ''
        for i in range(n):
            ls += blk(i + 1, i < t, ' now' if (g == 'G4' and i == 1) else '')
            if (i + 1) % 3 == 0: ls += ab('qz', f'q{(i + 1) // 3}' in G)
        gv = len(G)
        rows += (f'<div class="pwg-row"><span class="pwg-rung"><b>{g}</b><small>{t} of {n} taught<br>{gv} of {2 + nq} given</small></span>'
                 f'<div class="gb-line">{ab("bf", "bf" in G)}<div class="gb-ls">{ls}</div>{ab("aa", "aa" in G)}{ab("ab", open_=(open_ and g == "G3"), due=(g == "G3"))}</div></div>')
        if g == 'G3': rows += '<p class="v3-wk">&nbsp;</p>'
    key = ('<div class="v3-key"><div><i class="gb-sw t"></i><b>Taught</b></div><div><i class="gb-sw n"></i><b>Not taught yet</b></div>'
           '<div><span class="v3-pc" style="padding:4px 10px;font-size:13px">Placement check</span>start of the strand</div>'
           f'<div>{ab("bf")}<b>Before</b> step check, first day</div><div>{ab("aa")}<b>After A</b> step check, last day</div>'
           f'<div>{ab("ab")}<b>After B</b> only for students who missed After A</div><div>{ab("qz")}{ab("qz", True)}<b>Weekly quiz</b> on each review day: same box as a lesson, filled when given</div>'
           f'<div>{ab("bf", True)}<b>{CK} Given</b> for this instructional group</div></div>')
    return f'<section class="ll-map pwl-map gb" style="{GVARS}">{glance_head(True)}{rows}{key}</section>'

def pop(kicker, title, body, red=False):
    return (f'<div class="v3-pop{" k-red" if red else ""}" style="{GVARS}"><div class="pwl-ph"><div><small>{kicker}</small><b>{title}</b></div><span class="pwl-x">×</span></div>'
            f'<div class="pwl-pb">{body}</div></div>')
def step(n, t): return f'<p class="v3-step"><b>{n}</b>{t}</p>'
def pops_before():
    L = G4L[1]; k = 'Grade 4 · Lesson 2 of 18'
    a = pop(k, E(L['title']), '<div class="gb-bt"><span class="gb-mk">Mark as taught</span><span class="gb-open">Open lesson</span></div>')
    b = pop(k, E(L['title']), ask('Taught for which class?', [('5A', True, True), ('5B', False, False)], 'Tick one or more. Each class\'s Progress page shows it too.'))
    return (f'<p class="v3-cap">The lesson pop-up (block 2 of G4 is open)</p><div class="v3-pops"><div>{step(1, "Tap a lesson block")}{a}</div><span class="v3-arrow">›</span>'
            f'<div>{step(2, "Tap “Mark as taught”")}{b}</div></div>')
def pops_after():
    k = 'Grade 3 · Step check · after the last lesson'; t = 'Step check: After B'
    top = (f'<p class="v3-pnote2">Only for students who missed After A. They practice the missed key skills first.</p>'
           f'<p class="v3-ccss">CCSS <b>{C_G3}</b></p><div class="v3-links"><span class="as-b as-r">Print</span><span class="as-b as-key">Key</span></div>')
    a = pop(k, t, top + '<div class="gb-bt"><span class="gb-mk v3-mg">Mark as given</span></div>', True)
    b = pop(k, t, top + ask('Given for which instructional group?', [(PG, True, True), (GL, False, False)], 'Tick one or more. Each instructional group\'s Progress page shows it too. Untick a group to undo.'), True)
    return (f'<p class="v3-cap">The assessment pop-up (After B of G3 is open)</p><div class="v3-pops"><div>{step(1, "Tap an assessment block")}{a}</div><span class="v3-arrow">›</span>'
            f'<div>{step(2, "Tap “Mark as given”")}{b}</div></div>')

def build_5a():
    before = panel('before', 'Before (main today)', 'Lessons can be marked taught. Assessments are three plain ends: Strand assessment, Pre and Post. No quiz, no mark.',
                   glance_before() + pops_before())
    after = panel('after', 'After', 'The weekly quiz is one more box in the row of lessons, marked by a black circled Q. Step checks sit at the two ends.',
                  PNOTE + glance_after() + pops_after(), prop=True)
    body = two(before, after, what([
        '<b>New in v4: the weekly quiz sits in the same box as the lessons.</b> It is one more cell in the row, the same size and shape as a lesson box, on each review day (after every 3 lessons). In place of a number it has a black circle with a white Q.',
        '<b>New in v4: the quiz cell takes the strand color exactly like a lesson:</b> strand color when it is given, plain when it is not given yet. This works on yellow strands such as Fractions too: the black circled Q tells the quiz apart, not color.',
        '<b>New in v4: "class" is now "instructional group".</b> The chip beside "Starting at" shows the group name (here Oryx). The pop-ups ask "Given for which instructional group?" and "Taught for which instructional group?".',
        '<b>Placement check</b> replaces the strand assessment on the Start row. It is given once per strand (Form A or Form B).',
        '<b>Each grade bar starts with "Before" and ends with "After A", then "After B".</b> These are the step check for that grade. After B has a dashed outline and the words "if needed".',
        '<b>Given = a green check badge</b> on the corner of a step check, and a filled quiz box, for the group named in the chip at the top right. The grade label counts both: "3 of 3 taught, 3 of 3 given". After B is not counted.',
        '<b>The pop-up mirrors "Mark as taught":</b> name, CCSS codes, Print and Key (Print and Slides for a quiz), then "Mark as given", then a box per instructional group and Save.',
        '<b>"Starting at" works as on main:</b> grades below the start fold into one dashed line, and their step checks and quizzes fold with them. "Show" brings them back faded.',
        'No results are entered here. Papers and results stay with the teacher. The group names "Falcons" and "Oryx" are placeholders.']))
    write('5a-pathway-progress-before-after-v4', body, '5a. Pathway progress: assessments in the bars (v4)',
          f'Strand page, "This strand at a glance" · {STRAND} · Critical path view · instructional group Oryx starts at Grade 3 and is now at Grade 4')

# =====================================================================================================================
# 5b. the overview summary at the top of the strand page
# =====================================================================================================================
def pw_top(after):
    return (f'<div class="pw-switch"><a><b>Grade level pathway</b><small>Switch to: today\'s curriculum, grade by grade</small></a>'
            f'<a aria-current="page"><b>Intervention pathway {CK}</b><small>You are viewing this pathway</small></a></div>'
            f'<nav class="pw-top"><a class="pw-btn">{ic("home")}Awsaj Math</a><a class="pw-btn">{ic("prev")}All strands</a></nav>'
            f'<h1 class="pw-sh sc" style="--sc:#F6C96A;--sc-ink:#1A1614">{ic("bars", 32)} {STRAND}</h1><p class="pw-about">{E(FDP["about"])}</p>')
BANNER = f'<p class="pw-banner">{ic("info")}<span><b>Give the strand assessment.</b> The result tells you where to start each student. <a style="text-decoration:underline">When to give each assessment</a></span></p>'
def fade(t): return f'<div class="mk-fade">{t}</div>'
def crow(name, sup, now, start, at, lt, gv, nxt, quiz):
    bar = lambda a, b, g='': f'<span class="v3-bar {g}"><u style="width:{100 * a / b:.1f}%"></u></span>'
    nx = (f'<div class="v3-next{" q" if quiz else ""}"><div class="l">Next assessment due</div><div class="w">{Q if quiz else ""}{nxt[0]}</div><div class="d">{nxt[1]}</div></div>')
    return (f'<div class="v3-crow"><div class="v3-cname"><b>{name}</b><span class="v4-sup">{sup}</span><small>{"<i></i>open now<br>" if now else ""}Starting at {start}<br>Now at {at}</small></div>'
            f'<div class="v3-cnt"><div class="l">Lessons taught</div><div class="n">{lt} <i>of {N_LES}</i></div>{bar(lt, N_LES)}<small>{start} to Grade 5, Critical path</small></div>'
            f'<div class="v3-cnt"><div class="l">Assessments given</div><div class="n">{gv} <i>of {N_AS}</i></div>{bar(gv, N_AS, "g")}<small>placement check, step checks, weekly quizzes</small></div>{nx}</div>')
def summary():
    return ('<div class="v3-sum"><div class="v3-sumh"><p class="hm-k">My instructional groups on this strand</p><small>taught and given only: no names of students, no scores</small></div>' +
            crow(PG, 'Fractions · Grade 4', True, 'Grade 3', 'Grade 4', sum(TAUGHT.values()), N_GIVEN, ('Weekly quiz · Grade 4, week 1', 'Review day · <b>Thu 17 Dec</b> · Print and Slides'), True) +
            crow(GL, 'Fractions · Grade 3', False, 'Grade 3', 'Grade 3', 3, 3, ('Step check · After A · Grade 3', 'Last day of Grade 3 · <b>Tue 15 Dec</b> (today) · Print and Key'), False) +
            '<p class="v3-sumf">After B is given only to students who missed After A, so it is not counted. Tap an instructional group to show its marks in the bars below. Results stay on paper with the teacher.</p></div>')

def build_5b():
    before = panel('before', 'Before (main today)', 'One yellow line, then the bars. The only count is "taught" per grade, for one class.',
                   f'<div class="pw">{pw_top(False)}{BANNER}{fade("“When to give the assessments” (a fold-out, not drawn)")}<div style="height:12px"></div>{glance_before(open_=None)}'
                   f'{fade("Below: the ladder (Grade 3, Grade 4, Grade 5 cards with their lessons). Not drawn.")}</div>')
    after = panel('after', 'After', 'An overview card: one line per instructional group, by name, with two counts and the next assessment due.',
                  PNOTE + f'<div class="pw">{pw_top(True)}{summary()}{fade("“When to give the assessments” (a fold-out, not drawn)")}<div style="height:12px"></div>{glance_after(open_=False)}'
                  f'{fade("Below: the ladder (Grade 3, Grade 4, Grade 5 cards with their lessons). Not drawn.")}</div>', prop=True)
    body = two(before, after, what([
        '<b>New in v4: "My classes" is now "My instructional groups on this strand",</b> one line per group, with the group\'s name big (Oryx, Falcons). The grade is small supporting text under the name.',
        '<b>New in v4: the weekly quiz sits in the same box as the lessons</b> in the bars below: one more cell in the row, strand color when given, with a black circled Q in place of a number.',
        '<b>New in v4: the same black circled Q</b> marks a weekly quiz under "Next assessment due". The box keeps a light yellow tint, but the Q and the words "Weekly quiz" are the marker. A step check shows plain.',
        '<b>The yellow line "Give the strand assessment" becomes this overview card.</b>',
        '<b>Two counts per group:</b> "Lessons taught 4 of 34" and "Assessments given 5 of 18", each with a bar. They count from the group\'s own starting grade, so folded grades are left out.',
        '<b>Where the group is:</b> "Starting at Grade 3, now at Grade 4", from the same "Starting at" chip as on main.',
        '<b>This card and the bars take over from My Teaching</b> for the pathway: what was taught, what was given, what comes next.',
        '<b>No scores, no names of students.</b> The card only counts marks. Papers and results stay with the teacher.',
        'The group names "Falcons" and "Oryx" are placeholders. Falcons is drawn on this strand too, only to show a second line.']))
    write('5b-pathway-overview-summary-before-after-v4', body, '5b. Pathway overview: the summary at the top of a strand page (v4)',
          f'Strand page top · {STRAND} · instructional groups Oryx and Falcons, both starting at Grade 3 · Tuesday of Week 14')

if __name__ == '__main__':
    which = sys.argv[1:] or ['4', '5a', '5b']
    if '4' in which: build_4()
    if '5a' in which: build_5a()
    if '5b' in which: build_5b()
    if os.path.isdir(os.path.dirname(COPY)) and '--nocopy' not in which:
        os.makedirs(COPY, exist_ok=True)
        for p in DONE:
            dst = os.path.join(COPY, os.path.basename(p)); shutil.copy(p, dst)
