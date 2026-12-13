"""Decisions 4, 5 and 6: how assessments and quizzes show on the progress pages and on the pathway summary,
and where results live. Builds static HTML (4-*.html, 5-*.html, 6-*.html) and PNGs at 2x. Run from the repo root:
    python3 handoff/mockups/decisions/src/build_4.py
Mockups only: nothing here is loaded by the site. "Before" is redrawn from the site's code:
  Assessment calendar and Today card: home/home.js (Calendar, AssessRow, yearAssessments, TodayCard) + home/home.css
  My Teaching: index.html TrackingPage / TrackControls (inline styles copied into 4-mock.css)
  Strand page top: lessons/intervention/pathway.js (switch, top nav, h1, about, banner) + pathway.css
The build fails if an em dash or en dash, or the words "test" / "reteach", are in the visible text."""
import json, math, os, re, subprocess, sys, html, shutil, datetime

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(SRC)
ROOT = os.path.abspath(os.path.join(OUT, '..', '..', '..'))
AW = os.path.join(ROOT, 'handoff', 'mockups', 'assess-wiring', 'src')
COPY = '/mnt/project-files/mockups/decisions'
W = 1300
E = html.escape
D = json.load(open(os.path.join(AW, 'sample_g5_nf.json')))
WD = json.load(open(os.path.join(ROOT, 'lessons', '_kit', 'schedule.json')))['weekDates']
PW = json.load(open(os.path.join(ROOT, 'lessons', 'intervention', 'pathways.json')))
FDP = [s for s in PW['strands'] if s['id'] == 'fractions-decimals-percentages'][0]
WK = {w['wk']: [l for l in w['standard'] if l.get('ccss')] for w in D['weeks']}      # lessons only (the exam event has no ccss)
DOMAIN = D['name'].replace('&', '&amp;')
MON = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
DAYS = 'Mon Tue Wed Thu Fri Sat Sun'.split()

def date(s): return datetime.date.fromisoformat(s)
def fmt(s): d = date(s); return f'{d.day} {MON[d.month - 1]}'
def span(wk): return f'{fmt(WD[wk]["start"])} to {fmt(WD[wk]["end"])}'
def pos_day(pos, n, days): return min(days - 1, math.ceil(pos * days / n)) if n else 0      # home.js posDay
def day(wk, d): return DAYS[(date(WD[wk]['start']) + datetime.timedelta(days=d)).weekday()]  # home.js dayOf
def lesson_day(wk, name): L = WK[wk]; i = [l['name'] for l in L].index(name); return day(wk, pos_day(i, len(L), WD[wk]['days']))
def last_day(wk): return day(wk, WD[wk]['days'] - 1)
def wn(wk): return str(int(wk[1:]))

P = {'check': '<path d="M5 12l5 5L20 7"/>', 'print': '<path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><path d="M6 9V3a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v6"/><rect x="6" y="14" width="12" height="8" rx="1"/>',
     'cal': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>', 'home': '<path d="M3 11l9-8 9 8M5 10v10h14V10"/>', 'prev': '<path d="M15 18l-6-6 6-6"/>',
     'info': '<circle cx="12" cy="12" r="9"/><path d="M12 16v-4M12 8h.01"/>', 'bars': '<path d="M4 6h16v4H4zM4 14h7v4H4zM13 14h7v4h-7z"/>', 'play': '<path d="M5 5a2 2 0 0 1 3.008-1.728l11.997 6.998a2 2 0 0 1 .003 3.458l-12 7A2 2 0 0 1 5 19z"/>',
     'sheet': '<path d="M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8l6 6v12a2 2 0 0 1-2 2z"/><path d="M14 2v6h6M16 13H8M16 17H8"/>', 'gear': '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M19 5l-2 2M7 17l-2 2"/>'}
def ic(n, s=20, col='currentColor'):
    return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="{col}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{P[n]}</svg>'

HEAD = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<link rel="stylesheet" href="{ROOT}/home/fonts.css">
<link rel="stylesheet" href="{ROOT}/home/lessonlist.css">
<link rel="stylesheet" href="{ROOT}/lessons/tests/assess.css">
<link rel="stylesheet" href="{ROOT}/home/home.css">
<link rel="stylesheet" href="{ROOT}/lessons/intervention/pathway.css">
<link rel="stylesheet" href="{SRC}/4-mock.css">
</head><body>'''

def panel(kind, title, sub, body):
    cls, hc = ('mk-pb', 'mk-hb') if kind == 'before' else ('mk-pa', 'mk-ha')
    return f'<section class="mk-panel {cls}"><div class="mk-h {hc}">{title}<small>{sub}</small></div><div class="mk-site">{body}</div></section>'
def what(items, title='What changes'):
    return f'<div class="mk-what"><h2>{title}</h2><ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul></div>'

def write(name, body, title, sub):
    h = HEAD + f'<header class="mk-top"><h1>{title}</h1><p>{sub}</p></header>' + body + '</body></html>'
    txt = re.sub(r'<[^>]+>', ' ', h.split('<body>')[1])
    assert chr(0x2014) not in txt and chr(0x2013) not in txt, 'dash in visible text: ' + name
    for bad in ('test', 'tests', 'reteach', 'lots of'):
        assert not re.search(r'\b' + bad + r'\b', txt.lower()), bad + ' in ' + name
    p = os.path.join(SRC, name + '.html'); open(p, 'w').write(h)
    png = os.path.join(OUT, name + '.png')
    subprocess.run([sys.executable, os.path.join(AW, 'render.py'), p, png, str(W)], check=True, cwd=ROOT)
    if os.path.isdir(os.path.dirname(COPY)): os.makedirs(COPY, exist_ok=True); shutil.copy(png, COPY)

# =====================================================================================================================
# 4. the progress pages
# =====================================================================================================================
STRAND = FDP['name']
def arow(d, typ, name, links, given=None, due=False, res=False):
    """home.js AssessRow; given: None = today's row (no mark), True / False = the proposed mark"""
    lk = ''.join(f'<a>{l}</a>' for l in links)
    g = '' if given is None else f'<span class="mk-giv{" on" if given else ""}">{"✓ Given" if given else "Mark given"}</span>'
    return (f'<li class="hm-arow{" due" if due else ""}{" mk-done" if given else ""}"><b class="hm-aday">{"<span class=hm-due>due</span>" if due else ""}{d}</b>'
            f'<span class="hm-aname"><small>{typ}</small><span>{name}</span></span><span class="hm-alinks">{lk}</span>{g}</li>')
def calwk(wk, rows, now=False, count=''):
    return (f'<section class="hm-calwk{" now" if now else ""}"><div class="hm-calrail"><b class="mono">{wk}</b><small>{"This week · " if now else ""}{span(wk)}</small>{count}</div>'
            f'<ul>{"".join(rows)}</ul></section>')
def cal(body, top=''):
    return ('<div class="hm-cal"><div class="hm-ph">' + ic('cal', 22) + '<b>Assessment calendar</b><span class="hm-sub2" style="margin:0">Grade 5 · Standard pacing</span>'
            f'<span class="hm-btn">{ic("print")}Print</span><span class="hm-x">×</span></div><div class="hm-calb">{top}{body}</div></div>')
SKIP = '<p class="mk-skip">W15 and W16 are not drawn</p>'
PK = ['Print', 'Key']

def cal_before():
    fa, fb, fd = 'Fractions A', 'Fractions B', 'Fractions and Decimals'
    sa = lambda form, u: ('Strand assessment, Form ' + form, f'{STRAND} (before Unit: {u})')
    d12 = lesson_day('W12', 'Add and subtract simple fractions'); d13 = lesson_day('W13', 'Subtract mixed numbers')
    d14 = lesson_day('W14', 'Multiply fractions by integers'); d17a = lesson_day('W17', 'Decimal and fraction equivalents'); d17b = lesson_day('W17', 'Fractions as division')
    return cal(
        calwk('W12', [arow(d12, *sa('A', fa), PK), arow(d12, 'Unit pre-assessment · Standard', fa, PK)]) +
        calwk('W13', [arow(d13, 'Unit post-assessment · Standard', fa, PK)]) +
        calwk('W14', [arow(d14, *sa('B', fb), PK), arow(d14, 'Unit pre-assessment · Standard', fb, PK)], now=True) + SKIP +
        calwk('W17', [arow(d17a, *sa('A', fd), PK), arow(d17a, 'Unit pre-assessment · Standard', fd, PK), arow(d17b, 'Unit post-assessment · Standard', fd, PK),
                      arow(last_day('W17'), 'CCSS domain assessment', D['name'].replace('&', '&amp;'), ['Print'])]))

def nles(u): return sum(1 for ls in WK.values() for l in ls if l['unit'] == u and not l['review'])
def chip(label, st=''): return f'<span class="mk-chip {st}">{label}</span>'
def cal_after():
    fa, fb, fd = 'Fractions A', 'Fractions B', 'Fractions and Decimals'
    QL = ['Print', 'Slides', 'Key']
    d13 = lesson_day('W13', 'Subtract mixed numbers'); d14 = lesson_day('W14', 'Multiply fractions by integers')
    d17a = lesson_day('W17', 'Decimal and fraction equivalents'); d17b = lesson_day('W17', 'Fractions as division')
    cnt = lambda a, b: f'<small style="display:block;margin-top:6px;font-weight:700;color:{"#2E7D52" if a == b else "#B3261E" if a else "#6B6158"}">{a} of {b} given</small>'
    ur = lambda u, s, chips: f'<div class="mk-ur"><span class="u">{u}<small>{s}</small></span>{"".join(chips)}</div>'
    summary = ('<div class="mk-sum"><div class="mk-sumh"><div class="t"><small>D3 · 3 units · W12 to W17</small><b>' + DOMAIN + '</b></div>'
               '<div class="mk-prog"><span class="n">4 <i>of 14 given</i></span><span class="bar"><i style="width:28.6%"></i></span></div></div>' +
               ur('Domain exam', 'the same paper for every pacing', [chip('✓ Pre · W12', 'on'), chip('Post · W17')]) +
               ur('Unit: ' + fa, f'{nles(fa)} lessons · W12 to W13', [chip('✓ Pre', 'on'), chip('✓ Post', 'on')]) +
               ur('Unit: ' + fb, f'{nles(fb)} lessons · W14 to W16', [chip('Pre · this week', 'now'), chip('Post · W16')]) +
               ur('Unit: ' + fd, f'{nles(fd)} lessons · W17', [chip('Pre · W17'), chip('Post · W17')]) +
               ur('Weekly quizzes', 'one at the end of each week', [chip('✓ W12', 'on'), chip('W13 due', 'due'), chip('W14 · this week', 'now'), chip('W15'), chip('W16'), chip('W17')]) +
               '<div class="mk-key"><span>' + chip('✓', 'on') + 'given</span><span>' + chip('due', 'due') + 'its day has passed, not marked</span><span>' + chip('W14', 'now') + 'this week</span><span>' + chip('W16') + 'not yet</span>'
               '<span style="margin-left:auto">Marks are kept on this device only. No names, no scores.</span></div></div>')
    return cal(
        calwk('W12', [arow(day('W12', 0), 'Domain exam · Pre · day 1 of the domain', DOMAIN, PK, True),
                      arow(day('W12', 1), 'Unit pre-assessment · Standard · Part 1 and Part 2', fa, PK, True),
                      arow(last_day('W12'), 'Weekly quiz · Standard', 'Week 12 quiz', QL, True)], count=cnt(3, 3)) +
        calwk('W13', [arow(d13, 'Unit post-assessment · Standard', fa, PK, True),
                      arow(last_day('W13'), 'Weekly quiz · Standard', 'Week 13 quiz', QL, False, due=True)], count=cnt(1, 2)) +
        calwk('W14', [arow(d14, 'Unit pre-assessment · Standard · Part 1 and Part 2', fb, PK, False),
                      arow(last_day('W14'), 'Weekly quiz · Standard', 'Week 14 quiz', QL, False)], now=True, count=cnt(0, 2)) + SKIP +
        calwk('W17', [arow(d17a, 'Unit pre-assessment · Standard · Part 1 and Part 2', fd, PK, False), arow(d17b, 'Unit post-assessment · Standard', fd, PK, False),
                      arow(last_day('W17'), 'Weekly quiz · Standard', 'Week 17 quiz', QL, False),
                      arow(last_day('W17'), 'Domain exam · Post · end of the domain', DOMAIN, PK, False)], count=cnt(0, 4)), top=summary)

# ---- My Teaching (index.html TrackingPage), week W13
PARTS = ['Video', 'Teaching slides', 'Worksheet', 'True or false', 'Reasoning &amp; problem solving', 'Instructional assistant pre-teach']
def tk_row(i, l, used):
    parts = ''.join(f'<span class="{"on" if p in used else ""}">{"✓ " if p in used else ""}{p}</span>' for p in PARTS)
    return (f'<div class="tk-row"><div class="tk-t"><span class="c">B3 · S{i}</span><span class="n">{E(l["name"])}</span><span class="rm">✕ REMOVE</span>'
            f'<span class="op">{ic("play", 18, "#FBF7EF")}Open lesson</span></div><div class="tk-q">Did you teach this? · W13</div>'
            '<div class="tk-bt"><span class="tk-w on">✓ Whole lesson</span><span class="tk-p">Part</span></div>'
            f'<div class="tk-use">WHAT DID YOU USE?</div><div class="tk-parts">{parts}</div></div>')
def tk(after):
    wk = 'W13'; rows = ''.join(tk_row(i + 2, l, ['Teaching slides', 'Worksheet']) for i, l in enumerate(WK[wk]))
    extra = ''
    if after:
        extra = ('<div class="tk-ah">ASSESSMENTS THIS WEEK · STANDARD PACING</div>'
                 '<div class="tk-row mk-as"><div class="tk-t"><span class="n"><small>Unit post-assessment · last day · STOP</small>Unit: Fractions A</span><a class="lk">Print</a><a class="lk">Key</a><a class="lk">Slides</a></div>'
                 '<div class="tk-q">Did you give this? · W13</div><div class="tk-bt"><span class="tk-w on">✓ Given</span></div></div>'
                 '<div class="tk-row mk-qz"><div class="tk-t"><span class="n"><small>Weekly quiz · end of the week</small>Week 13 quiz</span><a class="lk">Print</a><a class="lk">Key</a><a class="lk">Slides</a></div>'
                 '<div class="tk-q">Did you give this? · W13</div><div class="tk-bt"><span class="tk-w">Given</span></div></div>')
    cnt = '<b>3</b>&nbsp;OF 3 PLANNED LESSONS MARKED' + (' · <b style="color:#B3261E">&nbsp;1</b>&nbsp;OF 2 ASSESSMENTS GIVEN' if after else '')
    return (f'<div class="tk"><div class="tk-hd"><div><div class="k">MY TEACHING</div><h2>5A <span>· Grade 5</span></h2></div><span class="tk-set">{ic("gear")}My settings</span></div>'
            f'<div class="tk-wk"><span class="b">← Previous</span><div class="c"><b>{wk}</b><span>{WD[wk]["q"]} · {WD[wk]["start"]} → {WD[wk]["end"]}</span><i>→ THIS WEEK</i></div><span class="b">Next →</span></div>'
            f'<div class="tk-cnt"><span>{cnt}</span><span class="g">OPEN THE WEEKLY PACING GRID →</span></div>{rows}{extra}'
            '<div class="tk-add">+ TAUGHT SOMETHING ELSE? ADD ANY LESSON TO THIS WEEK</div></div>')

def build_4():
    body = ('<p class="mk-lead"><b>The site has no page named "Progress".</b> Two live pages show what a class has done: '
            '<b>A. the Assessment calendar</b> (Today, "Assessment calendar": every assessment for the class, week by week) and '
            '<b>B. My Teaching</b> (the lessons a teacher ticks each week). Both are drawn here. The old lesson check-off list with the small progress bars is still in the code, but no tab opens it today.</p>'
            '<h2 class="mk-sec">A. Assessment calendar<small>Opens from Today. Sample class: Grade 5, Standard pacing, this week is W14.</small></h2>' +
            panel('before', 'Before (today)', 'A list of papers with links. Nothing shows which ones are done. No weekly quiz for this domain.', cal_before()) +
            panel('after', 'After', 'Each row has one "Given" mark. The domain summary on top counts them.', cal_after()) +
            what(['<b>One tap per assessment:</b> "Mark given" turns into a green "✓ Given". It works like "Mark taught" on a lesson.',
                  '<b>A summary card per domain</b> sits on top: one chip per assessment, grouped by unit (domain exam, each unit\'s pre and post, the weekly quizzes), and a count such as "4 of 14 given".',
                  'A paper whose day has passed without a mark shows the red <b>due</b> pill the calendar already uses (here: Week 13 quiz).',
                  'The list itself follows the new plan: domain exam pre on day 1, unit pre on day 2, a weekly quiz at the end of every week, domain exam post at the end. The strand assessment is gone from every unit (the placement check is given once per strand).',
                  'The marks could share the storage the unit "Checklist" button already uses (ticks kept on this device only), so a tick in one place shows in the other.']) +
            '<h2 class="mk-sec">B. My Teaching<small>The signed-in weekly page. Week W13, when the unit Fractions A ends.</small></h2>' +
            panel('before', 'Before (today)', 'Lessons only. Assessments are not on this page.', tk(False)) +
            panel('after', 'After', 'The week\'s assessments sit under the lessons, each with one "Given" button.', tk(True)) +
            what(['Under the week\'s lessons, a short list <b>"Assessments this week"</b>: here the unit post-assessment (red edge, like the STOP card) and the Week 13 quiz (yellow, like the quiz card you picked).',
                  'Each has one question, <b>"Did you give this?"</b>, and one button. There is no "Part" button and no "What did you use?" list.',
                  'The count line adds <b>"1 of 2 assessments given"</b>.',
                  'A "given" mark is only a week, a paper and a yes. It holds no student, name, id or score, so the tracker rule stays as it is.']))
    write('4-progress-page-before-after', body, '4. Progress pages: where the assessments and quizzes show',
          'Grade 5 · D3 Number &amp; Operations: Fractions · W12 to W17 · Standard pacing')

# =====================================================================================================================
# 5. the pathway summary
# =====================================================================================================================
RUNGS = [(r['grade'], len(r['steps'])) for r in FDP['rungs']]      # K 1, G1 9, G2 2, G3 25, G4 51, G5 40
GN = {'K': 'Kindergarten', 'G1': 'Grade 1', 'G2': 'Grade 2', 'G3': 'Grade 3', 'G4': 'Grade 4', 'G5': 'Grade 5'}
NOW = 'G2'; NOW_I = [g for g, _ in RUNGS].index(NOW) + 1; NOW_N = dict(RUNGS)[NOW]
def pw_top():
    return ('<div class="pw-switch"><a><b>Grade level pathway</b><small>Switch to: today\'s curriculum, grade by grade</small></a>'
            '<a aria-current="page"><b>Intervention pathway ✓</b><small>You are viewing this pathway</small></a></div>'
            f'<nav class="pw-top"><a class="pw-btn">{ic("home")}Awsaj Math</a><a class="pw-btn">{ic("prev")}All strands</a></nav>'
            f'<h1 class="pw-sh sc" style="--sc:#F6C96A;--sc-ink:#1A1614">{ic("bars", 32)} {STRAND}</h1><p class="pw-about">{E(FDP["about"])}</p>')
BANNER = f'<p class="pw-banner">{ic("info")}<span><b>Give the strand assessment.</b> The result tells you where to start each student. <a style="text-decoration:underline">When to give each assessment</a></span></p>'
FADE = '<div class="mk-fade">Below: "When to give the assessments", "This strand at a glance", then the ladder (Start, Kindergarten, Grade 1 ... Grade 5). Not drawn.</div>'

def my_class():
    def st(g, n):
        i = [x for x, _ in RUNGS].index(g); cls = '' if g == 'K' else 'done' if i < NOW_I - 1 else 'now' if g == NOW else 'gl' if g == 'G5' else ''
        sm = {'K': 'not needed', 'G1': 'placed here<br>After A given', 'G2': 'the class is here', 'G3': 'within 2 grades:<br>rejoin', 'G4': '', 'G5': 'grade level'}[g]
        return f'<div class="mk-st {cls}"><b>{"✓ " if cls == "done" and g != "K" else ""}{g}</b><small>{sm}</small></div>'
    lad = '<div class="mk-lad">' + ''.join(st(g, n) for g, n in RUNGS) + '</div>'
    r = lambda cls, l, m: f'<div class="mk-r {cls}"><span class="l">{l}</span><span class="m">{m}</span></div>'
    return ('<div class="mk-mc"><div class="mk-mch"><div class="mk-mcb"><span>' + NOW + f'</span><small>Grade rung {NOW_I} of {len(RUNGS)}</small></div>'
            '<div class="mk-mcm"><p class="hm-k">My class on this strand</p>'
            f'<h3>Working at {GN[NOW]}</h3><p class="below">Grade 5 class · <b>3 grades below grade level</b> · {NOW_N} lessons on this rung · Standard pacing</p>{lad}</div></div>'
            '<div class="mk-rows">' +
            r('', 'Placement check', chip('✓ Form A given', 'on') + chip('Form B: not used') + '<small>Given once, at the first domain block that uses this strand. It placed the class at Grade 1.</small>') +
            r('', 'Step check · ' + GN[NOW], chip('✓ Before given', 'on') + chip('After A: next, on the last day', 'now') + chip('After B: only if a student misses') ) +
            r('exit', 'Exit bar', '<b>80% overall and every key skill passed</b> (at least 1 of 2 right). A student who misses redoes only the missed key skills, then takes After B.') +
            r('rej', 'Rejoin', '<b>Rejoin the grade level pathway when within 2 grades.</b> For a Grade 5 class that is Grade 3 and up, so after this rung. The teacher decides.') +
            '</div><p class="mk-foot">Kept on this device only (My class). No names, no scores. Each student\'s result stays on the tally sheet. '
            '<a style="text-decoration:underline;font-weight:700">Change in My class</a></p></div>')

def today_card(after):
    stat = ('<p class="mk-stat"><b>Step check:</b> Before ✓ given · After A on the last day · <b>3 grades below</b>, rejoin after this rung</p>' if after else '')
    return ('<article class="hm-today"><div class="hm-big" style="background:#6B4FBB;color:#fff"><span>' + NOW + '</span><small>Intervention</small></div><div class="hm-main">'
            f'<p class="hm-k">Intervention pathway · {STRAND}</p><p class="hm-track">On track with the calendar</p>'
            f'<div class="hm-pills"><span class="hm-pill">{GN[NOW]} Intervention</span><span class="hm-pill pace">Standard pacing</span><span class="hm-pill now">Intervention week 1 of 1</span><span class="hm-pill now">Week 14 · lesson 2 of 2</span></div>{stat}'
            f'<h2 class="hm-title">{E(FDP["rungs"][2]["steps"][1]["title"])}</h2><p class="hm-sub2"><b>Unit: {E(FDP["rungs"][2]["steps"][1]["unit_name"])}</b> · {E(FDP["rungs"][2]["steps"][1]["ccss"])}</p>'
            f'<div class="hm-tp"><span class="hm-teach">{ic("play", 26, "#fff")}Teach</span><span class="hm-btn hm-partsbig">{ic("sheet", 22)}Parts</span><span class="hm-btn hm-taught">{ic("check")}Mark taught</span></div>'
            '</div></article>')

def build_5():
    body = ('<h2 class="mk-sec">A. The top of the strand page<small>lessons/intervention/fractions-decimals-percentages/</small></h2>' +
            panel('before', 'Before (today)', 'A title and one yellow line. Nothing about where the class is.', f'<div class="pw">{pw_top()}{BANNER}{FADE}</div>') +
            panel('after', 'After', 'A "My class on this strand" card under the title.', f'<div class="pw">{pw_top()}{my_class()}{FADE}</div>') +
            what(['The yellow line "Give the strand assessment" becomes a <b>summary card</b>: the rung the class is on (big, like the Today card), how many grades below grade level, and a small ladder from Kindergarten to Grade 5.',
                  '<b>Placement check:</b> given or not, which form, and where it placed the class.',
                  '<b>Step check for the current rung:</b> Before, After A and After B as three chips (given, next, only if needed).',
                  '<b>Exit bar</b> in plain words: 80% overall and every key skill passed.',
                  '<b>Rejoin line:</b> when the class is within 2 grades, the card says to go back to the grade level pathway.',
                  'The card reads the rung from My class on this device. If My class has no pathway for this strand, the card shows one line instead: "Set this strand and rung in My class to see your summary here."']) +
            '<h2 class="mk-sec">B. The pathway card on Today<small>The same class, the same day</small></h2>' +
            panel('before', 'Before (today)', 'Rung, pacing, week and lesson. No assessment status.', today_card(False)) +
            panel('after', 'After', 'One status line under the pills.', today_card(True)) +
            what(['One violet line: the step check status, grades below, and when the class rejoins. It links to the summary card on the strand page.']))
    write('5-pathway-summary-before-after', body, '5. Pathway summary: the status at the top of each pathway',
          f'Strand: {STRAND} · a Grade 5 class placed at Grade 1, now on the Grade 2 rung')

# =====================================================================================================================
# 6. where do results live?
# =====================================================================================================================
def build_6():
    head = '<p class="ty">Unit post-assessment · Standard</p><p class="nm">Unit: Fractions A</p>'
    facts = lambda rows: '<ul class="mk-facts">' + ''.join(f'<li><b>{k}</b>{v}</li>' for k, v in rows) + '</ul>'
    a = ('<div class="mk-opt mk-oa"><div class="mk-oh">Option A: mark "Given". Scores stay in the Google Form<span class="mk-pick">my pick</span></div><div class="mk-ob2">'
         f'<div class="mk-card">{head}<span class="mk-giv on">✓ Given</span><a class="lk">Print</a><a class="lk">Key</a><a class="lk" style="color:#2E7D52">Open results</a>'
         '<p class="mk-line">"Open results" opens the Google Form\'s response sheet, or the paper tally sheet.</p></div>' +
         facts([('What the site keeps', 'Given or not given, per assessment. On this device.'),
                ('Why', 'Keeps the "no student data" rule. One tap, the same as "Mark taught".'),
                ('The catch', 'The site cannot show who passed. The teacher opens the sheet for that. Each form needs a results link.')]) + '</div></div>')
    b = ('<div class="mk-opt mk-ob"><div class="mk-oh">Option B: a class tally on this device<small>A count only, no names</small></div><div class="mk-ob2">'
         f'<div class="mk-card">{head}<span class="mk-giv on">✓ Given</span>'
         '<div class="mk-tal">Passed: <span class="mk-stp">−</span><span class="mk-val">7</span><span class="mk-stp">+</span> of 10</div>'
         '<p class="mk-line">The teacher types the count from the key or the tally sheet.</p></div>' +
         facts([('What the site keeps', 'Given, plus "7 of 10 passed" per assessment. On this device only.'),
                ('Why', 'The summary can say "ready to move up" or "rejoin" from a real count.'),
                ('The catch', 'One more thing to type after every paper. In a class of 10, "1 did not pass" can point to one child. It must never be sent to the tracker.')]) + '</div></div>')
    c = ('<div class="mk-opt mk-oc"><div class="mk-oh">Option C: each student\'s result on the site<small>Changes the rule</small></div><div class="mk-ob2">'
         f'<div class="mk-card">{head}<table class="mk-tb"><tr><th>Student</th><th>Score</th><th>Key skills</th></tr>'
         '<tr><td>Student A</td><td>9 / 10</td><td class="ok">all passed</td></tr><tr><td>Student B</td><td>8 / 10</td><td class="ok">all passed</td></tr>'
         '<tr><td>Student C</td><td>6 / 10</td><td class="no">1 missed</td></tr><tr><td colspan="3" style="color:#6B6158">7 more rows</td></tr></table>'
         '<p class="mk-stamp">Breaks "no logins and no student data"</p></div>' +
         facts([('What the site keeps', 'A name and a score for every student, for every assessment.'),
                ('Why', 'Everything in one place: who redoes which key skill, who takes After B.'),
                ('The catch', 'The tracker refuses any field named student, name, id or score. It needs logins, a new database and a privacy review.')]) + '</div></div>')
    body = ('<p class="mk-lead"><b>The rule today:</b> the site keeps no student data. My class holds only a grade, pacings, a strand and rung, a week and five switches. '
            'The assessments are given on paper and as Google Forms, so the scores already have a home outside the site. The same row is drawn three ways.</p>'
            f'<div class="mk-opts">{a}{b}{c}</div>'
            '<div class="mk-ask"><b>The one choice:</b> A, B or C? Mockups 4 and 5 are drawn with Option A. Option B could be added later to the step checks only, where the count decides when a class moves up.</div>')
    write('6-assessment-results-options', body, '6. Decision: where do assessment results live?', 'The same assessment row under each option · Grade 5, Unit: Fractions A, unit post-assessment')

build_4(); build_5(); build_6()
