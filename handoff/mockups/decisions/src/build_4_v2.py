"""Decisions 4, 5 and 6, version 2: the same content and picks as build_4.py, redrawn to follow the style guide
(handoff/DESIGN.md, handoff/DESIGN_RULES.md, handoff/SPED_ELL_DECISIONS.md). Run from the repo root:
    python3 handoff/mockups/decisions/src/build_4_v2.py
Writes 4a-...-v2, 4b-...-v2, 5-...-v2 and 6-...-v2 (HTML here, PNG at 2x one folder up). The originals are kept.
Mockups only: nothing here is loaded by the site. The "Before" drawings and the data helpers come from build_4.py.
The build fails if an em dash or en dash, or the words "test", "TA" or "reteach", are in the visible text.
Unit colors: the site's own (index.html maUnitColors, MA_UCOL_HEX; home/lessonlist.css .ll-c0 to .ll-c7). For Grade 5:
Fractions A = ll-c4 #A2346F, Fractions B = ll-c5 #00708A. "Fractions and Decimals" (2 lessons) gets no unit color on
the site (a unit needs 3 lessons), so it is drawn in the neutral slate ll-c7 #4D5B6B."""
import os, re, subprocess, sys, shutil
SRC = os.path.dirname(os.path.abspath(__file__))
# the helpers and the "Before" drawings of version 1 (everything above its last line, which builds version 1)
_v1 = open(os.path.join(SRC, 'build_4.py')).read().rsplit('\nbuild_4(); build_5(); build_6()', 1)[0]
exec(compile(_v1, os.path.join(SRC, 'build_4.py'), 'exec'))

P['users'] = '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/>'
HEAD2 = HEAD.replace('</head>', f'<link rel="stylesheet" href="{ROOT}/lessons/intervention/ladder.css">\n<link rel="stylesheet" href="{SRC}/4-mock-v2.css">\n</head>')
UC = {'Fractions A': 'll-c4', 'Fractions B': 'll-c5', 'Fractions and Decimals': 'll-c7'}      # see the note at the top
FA, FB, FD = 'Fractions A', 'Fractions B', 'Fractions and Decimals'
CK = '✓ '

def write2(name, body, title, sub):
    h = HEAD2 + f'<header class="mk-top"><h1>{title}</h1><p>{sub}</p></header>' + body + '</body></html>'
    txt = re.sub(r'<[^>]+>', ' ', h.split('<body>')[1])
    assert chr(0x2014) not in txt and chr(0x2013) not in txt, 'dash in visible text: ' + name
    for bad in ('test', 'tests', 'reteach', 'reteaching', 'lots of'):
        assert not re.search(r'\b' + bad + r'\b', txt.lower()), bad + ' in ' + name
    assert not re.search(r'\bTAs?\b', txt), 'TA in ' + name
    p = os.path.join(SRC, name + '.html'); open(p, 'w').write(h)
    png = os.path.join(OUT, name + '.png')
    subprocess.run([sys.executable, os.path.join(AW, 'render.py'), p, png, str(W)], check=True, cwd=ROOT)
    if os.path.isdir(os.path.dirname(COPY)): os.makedirs(COPY, exist_ok=True); shutil.copy(png, COPY)

def pill(label, st=''): return f'<span class="hm-pill {st}">{label}</span>'
def given_btn(on, word=True):
    return f'<span class="hm-btn hm-taught mk-g2{" on" if on else ""}">{ic("check", 20)}{"Given" if on else "Mark given"}</span>'

# =====================================================================================================================
# 4a. the Assessment calendar
# =====================================================================================================================
def sw(col): return f'<i class="ll-sw" style="background:{col}"></i>'
def arow2(d, col, typ, name, links, given, due=False):
    lk = ''.join(f'<a>{l}</a>' for l in links)
    return (f'<li class="hm-arow{" due" if due else ""}{" mk-done" if given else ""}"><b class="hm-aday">{"<span class=hm-due>due</span>" if due else ""}{d}</b>'
            f'<span class="hm-aname"><small>{sw(col)}{typ}</small><span>{name}</span></span><span class="hm-alinks">{lk}</span>{given_btn(given)}</li>')
RED = '#B3261E'
def ucol(u): return {'ll-c4': '#A2346F', 'll-c5': '#00708A', 'll-c7': '#4D5B6B'}[UC[u]]
def uname(u): return f'<i style="color:{ucol(u)}">Unit:</i> {u}'

def mark(kind, label, st, u=None):
    """one marker of the at-a-glance strip (lessonlist.css .ll-am) with its status word under it"""
    s = {'ok': f'<span class="mk-st ok">{CK}given</span>', 'due': '<span class="mk-st"><span class="hm-due">due</span></span>',
         'now': '<span class="mk-st now"><i>this week</i></span>', 'no': '<span class="mk-st">not yet</span>'}[st]
    return f'<span class="mk-m {UC[u] if u else ""}"><span class="ll-am k-{kind}">{label}</span>{s}</span>'

def dom_card():
    weeks = ['W12', 'W13', 'W14', 'W15', 'W16', 'W17']; n = sum(len([l for l in WK[w] if not l['review']]) for w in weeks)
    row = lambda cls, lab, cells: f'<div class="mk-g {cls}"><span class="lab">{lab}</span>' + ''.join(f'<span class="c">{c}</span>' for c in cells) + '</div>'
    head = ('<header class="ll-dh" style="background:#DDB9D6"><div class="k">Grade 5 · Domain 3 of the year</div>'
            f'<h1>{DOMAIN}</h1><span class="s">W12 to W17 · 3 units · {n} lessons</span>'
            f'<span class="ll-strands"><span class="ll-strandchip" style="background:#F6C96A;color:#1A1614">Strand 4/8 · {STRAND}</span></span></header>')
    wk = '<div class="mk-g"><span class="lab">Weeks</span>' + ''.join(f'<span class="wh{" now" if w == "W14" else ""}">{w}</span>' for w in weeks) + '</div>'
    bar = lambda u, span: f'<span class="ll-bar {UC[u]}" style="flex:{span} 1 0">Unit: {u}<small>· {nles(u)} lessons</small></span>'
    units = f'<div class="mk-g"><span class="lab">Units</span>{bar(FA, 2)}{bar(FB, 3)}<span class="ll-bar {UC[FD]}" style="flex:1 1 0;font-size:14px;white-space:normal;line-height:1.1">Unit: Fractions and Decimals</span></div>'
    body = (wk + units +
            row('as', 'Domain exam<small>CCSS, same for every pacing</small>', [mark('ccss', 'CCSS pre', 'ok'), '', '', '', '', mark('ccss', 'CCSS post', 'no')]) +
            row('as', 'Unit pre and post<small>Standard pacing</small>', [mark('pre', 'Pre', 'ok', FA), mark('post', 'Post', 'ok'), mark('pre', 'Pre', 'now', FB), '', mark('post', 'Post', 'no'),
                                                                        mark('pre', 'Pre', 'no', FD) + mark('post', 'Post', 'no')]) +
            row('as', 'Weekly quiz<small>end of each week</small>', [mark('pre', 'Weekly quiz', 'ok', FA), mark('pre', 'Weekly quiz', 'due', FA), mark('pre', 'Weekly quiz', 'now', FB),
                                                                    mark('pre', 'Weekly quiz', 'no', FB), mark('pre', 'Weekly quiz', 'no', FB), mark('pre', 'Weekly quiz', 'no', FD)]))
    key = ('<div class="ll-key"><span><span class="mk-st ok" style="margin:0">' + CK + 'given</span></span><span><span class="hm-due" style="margin:0">due</span>its day has passed, not marked</span>'
           '<span><i class="ll-sw" style="background:var(--yellow)"></i>this week</span><span>Pre and Weekly quiz: the unit\'s color</span><span>' + sw(RED) + 'Post and CCSS: red</span>'
           '</div><p class="mk-dev">Marks are kept on this device only. No names, no scores.</p>')
    return (f'<div class="mk-dom">{head}<section class="ll-map"><h2>Assessments in this domain <span>· one marker per assessment</span>'
            '<span class="mk-count">4 <i>of 14 given</i><span class="bar"><u style="width:28.6%"></u></span></span></h2>' + body + key + '</section></div>')

def cal_after2():
    QL = ['Print', 'Slides', 'Key']
    d13 = lesson_day('W13', 'Subtract mixed numbers'); d14 = lesson_day('W14', 'Multiply fractions by integers')
    d17a = lesson_day('W17', 'Decimal and fraction equivalents'); d17b = lesson_day('W17', 'Fractions as division')
    cnt = lambda a, b: f'<small class="mk-cnt" style="color:{"#1F5E3C" if a == b else "#B3261E" if a else "#4F473F"}">{CK if a == b else ""}{a} of {b} given</small>'
    quiz = lambda wk, u, g, due=False: arow2(last_day(wk), ucol(u), f'Weekly quiz · Standard · Unit: {u}', f'Week {wn(wk)} quiz', QL, g, due)
    pre = lambda d, u, g: arow2(d, ucol(u), 'Unit pre-assessment · Standard · Part 1 and Part 2', uname(u), PK, g)
    post = lambda d, u, g: arow2(d, RED, 'Unit post-assessment · Standard · last day', uname(u), PK, g)
    return cal(
        calwk('W12', [arow2(day('W12', 0), RED, 'Domain exam (CCSS) · Pre · day 1 of the domain', DOMAIN, PK, True), pre(day('W12', 1), FA, True), quiz('W12', FA, True)], count=cnt(3, 3)) +
        calwk('W13', [post(d13, FA, True), quiz('W13', FA, False, True)], count=cnt(1, 2)) +
        calwk('W14', [pre(d14, FB, False), quiz('W14', FB, False)], now=True, count=cnt(0, 2)) + SKIP +
        calwk('W17', [pre(d17a, FD, False), post(d17b, FD, False), quiz('W17', FD, False),
                      arow2(last_day('W17'), RED, 'Domain exam (CCSS) · Post · end of the domain', DOMAIN, PK, False)], count=cnt(0, 4)), top=dom_card())

def build_4a():
    body = ('<p class="mk-lead"><b>The site has no page named "Progress".</b> Two live pages show what a class has done: the <b>Assessment calendar</b> (this picture) and '
            '<b>My Teaching</b> (picture 4b). The calendar opens from Today. Sample class: Grade 5, Standard pacing, this week is W14.</p>' +
            panel('before', 'Before (today)', 'A list of papers with links. Nothing shows which ones are done. No weekly quiz for this domain.', cal_before()) +
            panel('after', 'After', 'Each row has one "Given" mark. The domain summary card on top counts them.', cal_after2()) +
            what(['<b>One tap per assessment:</b> "Mark given" turns into a green "' + CK + 'Given". It works like "Mark taught" on a lesson.',
                  '<b>A summary card per domain</b> sits on top, in the look of the domain page: the domain header with its strand pill, then an at-a-glance strip with one marker per assessment (domain exam, each unit\'s pre and post, the weekly quizzes) and a count such as "4 of 14 given".',
                  '<b>Colors follow the site:</b> each unit keeps its own color (Fractions A, Fractions B). The unit pre and the <b>Weekly quiz</b> take the unit\'s color. Post and the CCSS domain exam are red. Every marker also has a word.',
                  'An assessment whose day has passed without a mark shows the red <b>due</b> pill the calendar already uses (here: Week 13 quiz).',
                  'The list follows the new plan: domain exam pre on day 1, unit pre on day 2, a weekly quiz at the end of every week, domain exam post at the end. The strand assessment is gone from every unit (the placement check is given once per strand).',
                  'The marks could share the storage the unit "Checklist" button already uses (ticks kept on this device only), so a tick in one place shows in the other.']))
    write2('4a-progress-calendar-before-after-v2', body, '4a. Assessment calendar: which assessments are given',
           'Grade 5 · D3 Number &amp; Operations: Fractions · W12 to W17 · Standard pacing')

# =====================================================================================================================
# 4b. My Teaching, week W13 (last week: the calendar's "this week" is W14)
# =====================================================================================================================
def tk2(after):
    wk = 'W13'; rows = ''.join(tk_row(i + 2, l, ['Teaching slides', 'Worksheet']) for i, l in enumerate(WK[wk]))
    extra = ''
    if after:
        extra = ('<div class="tk-ah">ASSESSMENTS THIS WEEK · STANDARD PACING</div>'
                 '<div class="tk-row mk-ar"><div class="as-step as-stop"><div class="as-when"><span class="as-num">3</span>Last day · STOP</div>'
                 '<div class="mk-l"><div class="as-what">End of Unit: Fractions A. Unit post-assessment</div>'
                 '<div class="as-btns"><span class="as-b as-r">Unit post-assessment</span><span class="as-b as-sl">Slides</span><span class="as-b as-key">Key</span></div></div>'
                 '<div class="tk-q">Did you give this? · W13</div><div class="tk-bt"><span class="tk-w on">' + CK + 'Given</span></div></div></div>'
                 f'<div class="tk-row mk-ar {UC[FA]}"><div class="as-step as-unit"><div class="as-when"><span class="as-num">Q</span>End of the week · W13</div>'
                 '<div class="mk-l"><div class="as-what">Weekly quiz (Standard)<small>Unit: Fractions A · 3 questions on this week\'s lessons + 2 review questions</small></div>'
                 '<div class="as-btns"><span class="as-b">Week 13 quiz</span><span class="as-b as-sl">Slides</span><span class="as-b as-key">Key</span></div></div>'
                 '<div class="tk-q"><span class="hm-due" style="margin:0">due</span>Did you give this? · W13</div><div class="tk-bt"><span class="tk-w">Given</span></div></div></div>')
    cnt = '<b>3</b>&nbsp;OF 3 PLANNED LESSONS MARKED' + (' · <b style="color:#B3261E">&nbsp;1</b>&nbsp;OF 2 ASSESSMENTS GIVEN' if after else '')
    return (f'<div class="tk"><div class="tk-hd"><div><div class="k">MY TEACHING</div><h2>5A <span>· Grade 5</span></h2></div><span class="tk-set">{ic("gear")}My settings</span></div>'
            f'<div class="tk-wk"><span class="b">← Previous</span><div class="c"><b>{wk}</b><span>{WD[wk]["q"]} · {WD[wk]["start"]} → {WD[wk]["end"]}</span></div><span class="b">Next →</span></div>'
            f'<div class="tk-cnt"><span>{cnt}</span><span class="g">OPEN THE WEEKLY PACING GRID →</span></div>{rows}{extra}'
            '<div class="tk-add">+ TAUGHT SOMETHING ELSE? ADD ANY LESSON TO THIS WEEK</div></div>')

def build_4b():
    body = ('<p class="mk-lead"><b>My Teaching</b> is the signed-in weekly page where a teacher ticks the lessons taught. '
            'Drawn here: week W13, last week for the sample class, when the unit Fractions A ends. (The calendar in picture 4a shows the same class one week on, in W14.)</p>' +
            panel('before', 'Before (today)', 'Lessons only. Assessments are not on this page.', tk2(False)) +
            panel('after', 'After', 'The week\'s assessments sit under the lessons, each with one "Given" button.', tk2(True)) +
            what(['Under the week\'s lessons, a short list <b>"Assessments this week"</b>. Each one is drawn as the site\'s own assessment step: the unit post-assessment is the red <b>Last day · STOP</b> card, '
                  'and the <b>Weekly quiz</b> takes the color of its unit (Fractions A), not yellow.',
                  'Each has one question, <b>"Did you give this?"</b>, and one button. There is no "Part" button and no "What did you use?" list.',
                  'The count line adds <b>"1 of 2 assessments given"</b>. The Week 13 quiz shows the red <b>due</b> pill, because its day has passed.',
                  'A "given" mark is only a week, an assessment and a yes. It holds no student, name, id or score, so the tracker rule stays as it is.']))
    write2('4b-progress-my-teaching-before-after-v2', body, '4b. My Teaching: assessments this week', 'Grade 5 · class 5A · week W13 · Standard pacing')

# =====================================================================================================================
# 5. the pathway summary
# =====================================================================================================================
def my_class2():
    lad = {'K': 'not needed', 'G1': CK + 'placed here, done', 'G2': 'the class is here', 'G3': 'rejoin from here', 'G4': 'within 2 grades', 'G5': 'grade level'}
    rungs = ''.join(f'<span class="pwg-rung pwl-g{g}{" here" if g == NOW else ""}"><b>{GN[g]}</b><small>{lad[g]}</small></span>' for g, _ in RUNGS)
    top = ('<article class="hm-today"><div class="hm-big"><span>' + NOW + '</span><small>Intervention</small></div><div class="hm-main">'
           f'<p class="hm-k">My class on this strand</p><h3>Working at {GN[NOW]}</h3>'
           f'<div class="hm-pills">{pill("Grade 5 class")}{pill("3 grades below grade level", "now")}{pill(f"{GN[NOW]} Intervention · {NOW_N} lessons")}{pill("Standard pacing", "pace")}</div>'
           f'<div class="mk-lad2">{rungs}</div></div></article>')
    strip = ('<div class="as-strip"><div class="as-step as-strand"><div class="as-when"><span class="as-num">1</span>Placement check · once per strand</div>'
             f'<div class="hm-pills">{pill(CK + "Form A given", "mk-ok")}{pill("Form B: not used")}</div><p>Given at the first domain block that uses this strand. It placed the class at Grade 1.</p></div>'
             f'<div class="as-step as-unit pwl-gG2"><div class="as-when"><span class="as-num">2</span>Step check · {GN[NOW]} Intervention</div>'
             f'<div class="hm-pills">{pill(CK + "Before given", "mk-ok")}{pill("After A: next, on the last day", "now")}{pill("After B: only if a student misses")}</div>'
             '<p>Before on the first day, After A on the last day.</p></div></div>')
    stop = ('<div class="as-stopline"><div>Exit bar: 80% overall and every key skill passed (at least 1 of 2 right). '
            '<span>A student who misses redoes only the missed key skills, then takes After B.</span></div>'
            '<div class="as-btns"><span class="as-b as-key as-r" style="color:#B3261E !important;background:#fff">Tally sheet</span></div></div>')
    rej = (f'<p class="pw-banner">{ic("info")}<span><b>Rejoin the grade level pathway when within 2 grades.</b> For a Grade 5 class that is Grade 3 and up, so after {GN[NOW]} Intervention. The teacher decides.</span></p>')
    foot = ('<p class="ll-help">Kept on this device only (My class). No names, no scores. Each student\'s result stays on the tally sheet. '
            '<a style="text-decoration:underline;font-weight:700">Change in My class</a></p>')
    return f'<div class="mk-mc2">{top}<div class="mk-mcb2">{strip}{stop}{rej}{foot}</div></div>'

def today_card2(after):
    S = FDP['rungs'][2]['steps'][1]
    stat = (f'<div class="mk-stat2"><b>Step check</b>{pill(CK + "Before given", "mk-ok")}{pill("After A on the last day")}{pill("3 grades below grade level", "now")}{pill(f"Rejoin after {GN[NOW]} Intervention")}</div>' if after else '')
    return ('<article class="hm-today"><div class="hm-big" style="background:#6B4FBB;color:#fff"><span>' + NOW + '</span><small>Intervention</small></div><div class="hm-main">'
            f'<p class="hm-k">Intervention pathway · {STRAND}</p><p class="hm-track">On track with the calendar</p>'
            f'<div class="hm-pills"><span class="hm-pill">{GN[NOW]} Intervention</span><span class="hm-pill pace">Standard pacing</span><span class="hm-pill now">Intervention week 1 of 1</span><span class="hm-pill now">Week 14 · lesson 2 of 2</span></div>{stat}'
            f'<h2 class="hm-title">{E(S["title"])}</h2><p class="hm-sub2"><b>Unit: {E(S["unit_name"])}</b> · {E(S["ccss"])}</p>'
            f'<div class="hm-tp"><span class="hm-teach">{ic("play", 26, "#fff")}Teach</span><span class="hm-btn hm-partsbig">{ic("sheet", 22)}Parts</span><span class="hm-btn hm-taught">{ic("check")}Mark taught</span></div>'
            '</div></article>')

def build_5v2():
    fade = FADE.replace('Grade 1 ... Grade 5', 'Grade 1 to Grade 5')
    body = ('<h2 class="mk-sec">A. The top of the strand page<small>lessons/intervention/fractions-decimals-percentages/</small></h2>' +
            panel('before', 'Before (today)', 'A title and one yellow line. Nothing about where the class is.', f'<div class="pw">{pw_top()}{BANNER}{fade}</div>') +
            panel('after', 'After', 'A "My class on this strand" card under the title.', f'<div class="pw">{pw_top()}{my_class2()}{fade}</div>') +
            what(['The yellow line "Give the strand assessment" becomes a <b>summary card</b>: the grade the class is working at (big, like the Today card), how many grades below grade level, and a small ladder from Kindergarten to Grade 5 in the grade colors of the page.',
                  '<b>Placement check</b> (violet, like the strand assessment): given or not, which form, and where it placed the class.',
                  '<b>Step check</b> for the current grade: Before, After A and After B as three pills (given, next, only if needed). Each pill has a word; "given" also has a check mark.',
                  '<b>Exit bar</b> on the red STOP line, in plain words: 80% overall and every key skill passed.',
                  '<b>Rejoin line:</b> when the class is within 2 grades, the card says to go back to the grade level pathway.',
                  'The card reads the strand and grade from My class on this device. If My class has no pathway for this strand, the card shows one line instead: "Set this strand and grade in My class to see your summary here."']) +
            '<h2 class="mk-sec">B. The pathway card on Today<small>The same class, the same day</small></h2>' +
            panel('before', 'Before (today)', 'Grade, pacing, week and lesson. No assessment status.', today_card2(False)) +
            panel('after', 'After', 'One status line under the pills.', today_card2(True)) +
            what(['One status line with a violet edge: the step check status, grades below, and when the class rejoins. It uses the same pills as the card above and links to the summary card on the strand page.']))
    write2('5-pathway-summary-before-after-v2', body, '5. Pathway summary: the status at the top of each pathway',
           f'Strand: {STRAND} · a Grade 5 class placed at Grade 1, now working at Grade 2')

# =====================================================================================================================
# 6. where do results live?
# =====================================================================================================================
def build_6v2():
    head = ('<div class="as-when"><span class="as-num">3</span>Last day · STOP</div><div class="as-what">End of Unit: Fractions A. Unit post-assessment (Standard)</div>')
    card = lambda inner: f'<div class="mk-card2"><div class="as-step as-stop">{head}{inner}</div></div>'
    facts = lambda rows: '<ul class="mk-facts">' + ''.join(f'<li><b>{k}</b>{v}</li>' for k, v in rows) + '</ul>'
    a = ('<div class="mk-opt mk-oa"><div class="mk-oh">Option A: mark "Given". Teachers keep the paper results<span class="mk-pick">Tim\'s choice</span></div><div class="mk-ob2">' +
         card(given_btn(True) + '<div class="as-btns"><span class="as-b as-key">Print</span><span class="as-b as-key">Key</span></div>'
              '<p class="mk-line">Paper for now. The teacher keeps the marked papers and results. If Google Forms are used later, their results go to a spreadsheet, and this row could get a link to it.</p>') +
         facts([('What the site keeps', 'Given or not given, per assessment. On this device.'),
                ('Why', 'Keeps the "no student data" rule. One tap, the same as "Mark taught".'),
                ('The catch', 'The site cannot show who passed. The teacher\'s own paper record has that.')]) + '</div></div>')
    b = ('<div class="mk-opt mk-ob"><div class="mk-oh">Option B: a class tally on this device<small>A count only, no names</small></div><div class="mk-ob2">' +
         card(given_btn(True) + '<div class="mk-tal2">Passed: <span class="hm-btn">−</span><span class="v">7</span><span class="hm-btn">+</span> of 10</div>'
              '<p class="mk-line">The teacher sets the count from the key or the tally sheet, with the big − and + buttons.</p>') +
         facts([('What the site keeps', 'Given, plus "7 of 10 passed" per assessment. On this device only.'),
                ('Why', 'The summary can say "ready to move up" or "rejoin" from a real count.'),
                ('The catch', 'One more thing to enter after every assessment. In a class of 10, "1 did not pass" can point to one child. It must never be sent to the tracker.')]) + '</div></div>')
    c = ('<div class="mk-opt mk-oc"><div class="mk-oh">Option C: each student\'s result on the site<small>Changes the rule</small></div><div class="mk-ob2">' +
         card('<table class="mk-tb"><tr><th>Student</th><th>Score</th><th>Key skills</th></tr>'
              '<tr><td>Student A</td><td>9 / 10</td><td class="ok">' + CK + 'all passed</td></tr><tr><td>Student B</td><td>8 / 10</td><td class="ok">' + CK + 'all passed</td></tr>'
              '<tr><td>Student C</td><td>6 / 10</td><td class="no">✕ 1 missed</td></tr><tr><td colspan="3" style="color:#4F473F">7 more rows (sample names only)</td></tr></table>'
              '<p class="mk-stamp">Breaks "no logins and no student data"</p>') +
         facts([('What the site keeps', 'A name and a score for every student, for every assessment.'),
                ('Why', 'Everything in one place: who redoes which key skill, who takes After B.'),
                ('The catch', 'The tracker refuses any field named student, name, id or score. It needs logins, a new database and a privacy review.')]) + '</div></div>')
    body = ('<p class="mk-lead"><b>The rule today:</b> the site keeps no student data. My class holds only a grade, pacings, a strand and grade, a week and five switches. '
            'The assessments are given on paper for now, and teachers keep the results. The same assessment is drawn three ways.</p>'
            f'<div class="mk-opts">{a}{b}{c}</div>'
            '<div class="mk-ask"><b>Tim\'s choice (13 Dec): Option A.</b> Paper for now, teachers keep the results, the site only marks Given. Google Forms are not used yet; if they are, their results go to a spreadsheet.</div>')
    write2('6-assessment-results-options-v2', body, '6. Decision: where do assessment results live?', 'The same assessment under each option · Grade 5, Unit: Fractions A, unit post-assessment')

if __name__ == '__main__':
    build_4a(); build_4b(); build_5v2(); build_6v2()
