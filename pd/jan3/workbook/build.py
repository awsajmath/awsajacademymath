#!/usr/bin/env python3
"""January 3 PD participant workbook: writes workbook.html (all pages) from the content below.
Render with render.js (A4 PDF, one PDF per guide sheet too). Version 2 (21 Dec 2026): the new site. Screenshots:
../img/v2-*.png (capture script: /tmp/pd2/cap.js) and a few older ../img/wb-*.png (paper only); onboarding guides ../img/ob-*.jpg. Words: short plain sentences, "assessment", "instructional assistant", no em dashes."""
import os, html
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, '..', 'img')
SIZE = {}
def size(f):
    if f not in SIZE: SIZE[f] = Image.open(os.path.join(IMG, f)).size
    return SIZE[f]

def shot(f, crop=(0, 0, 100, 100), marks=(), boxes=(), w=None, cap='', style=''):
    """A screenshot cropped to crop=(x, y, w, h) in % of the picture, with blue circled markers [(n, x, y)] and blue
    boxes [(x, y, w, h)], all in % of the whole picture."""
    W, H = size(f); cx, cy, cw, ch = crop
    ar = (cw * W) / (ch * H)
    img = (f'<img class="src" src="../img/{f}" alt="" style="width:{100 / cw * 100:.3f}%;'
           f'left:{-cx / cw * 100:.3f}%;top:{-cy / ch * 100:.3f}%">')
    bx = ''.join(f'<i class="bx" style="left:{(x - cx) / cw * 100:.2f}%;top:{(y - cy) / ch * 100:.2f}%;'
                 f'width:{bw / cw * 100:.2f}%;height:{bh / ch * 100:.2f}%"></i>' for x, y, bw, bh in boxes)
    mk = ''.join(f'<b class="mk" style="left:{(x - cx) / cw * 100:.2f}%;top:{(y - cy) / ch * 100:.2f}%">{n}</b>'
                 for n, x, y in marks)
    st = f'aspect-ratio:{ar:.4f};' + (f'width:{w};' if w else '') + style
    return f'<div class="shot" style="{st}">{img}{bx}{mk}</div>' + (f'<p class="cap">{cap}</p>' if cap else '')

def m(n): return f'<span class="m">{n}</span>'
def onscreen(items):
    return '<ul class="onscreen">' + ''.join(f'<li>{m(n)}<span><b>{t}</b> {d}</span></li>' for n, t, d in items) + '</ul>'
def tip(t): return f'<div class="tip"><b>TIP</b>{t}</div>'
def why(t): return f'<div class="why"><b>WHY</b>{t}</div>'
TRIED = '<div class="tried"><i></i>I have tried this on the site</div>'
def lines(n): return ''.join('<div class="wl"></div>' for _ in range(n))
def find(n, t, k='PAIRS · 2 MIN', nl=1):
    lab = 'Find it.'
    if t.startswith('Find it race. '):
        lab, t = 'Find it race.', t[14:]
    return (f'<div class="find"><div class="fh">{m(n)}<div class="ft"><b>{lab}</b> {t}</div>'
            f'<div class="tag">{k}</div></div>{lines(nl)}</div>')
OPEN = [0]
def guess(q, opts, kind='GUESS FIRST'):
    OPEN[0] += 1; kind = f'{OPEN[0]} · {kind}'
    o = ''.join(f'<span class="ch"><span class="l">{l}</span>{t}</span>' for l, t in opts)
    return f'<div class="open"><span class="ot">{kind}</span><div class="oq"><b>{q}</b><br>{o}</div></div>'
def truefalse(items):
    OPEN[0] += 1
    rows = ''.join(f'<span>{m(chr(65 + i))} {t}</span><span class="tfb"><span>True</span><span>False</span></span>'
                   for i, t in enumerate(items))
    return (f'<div class="open" style="align-items:flex-start"><span class="ot">{OPEN[0]} · TRUE OR FALSE</span><div class="oq" style="flex:1">'
            f'<div class="tf">{rows}</div></div></div>').replace('<span class="m">', '<span class="m" style="width:18px;height:18px;font-size:10px">')
def talk(items):
    OPEN[0] += 1
    rows = ''.join(f'<div style="display:flex;gap:8px;align-items:flex-end;margin:3px 0"><span style="flex:0 0 auto">{m(i + 1)} {t}</span><div class="wl" style="flex:1;margin:0"></div></div>' for i, t in enumerate(items))
    return (f'<div class="open" style="align-items:flex-start"><span class="ot">{OPEN[0]} · TALK AT YOUR TABLE</span><div class="oq" style="flex:1">'
            f'{rows}</div></div>').replace('<span class="m">', '<span class="m" style="width:18px;height:18px;font-size:10px">')
def notes(n, label='My notes and questions'):
    return f'<div class="notes"><div class="lab">{label}</div>' + ''.join('<div class="nl"></div>' for _ in range(n)) + '</div>'


# ------------------------------------------------------------------------------------------------ v2 (21 Dec): the new site
# Screenshots: ../img/v2-*.png (3200 px wide captures at 2x, so 1600 x 900 "page px"; v2-mt-tall is 1600 x 1500).
# shotp() takes page px. Onboarding guides: ../img/ob-*.jpg (poster + checklist, captured from guides.html?print=...).
def shotp(f, region=None, marks=(), boxes=(), w=None, cap='', style=''):
    W, H = size(f); W, H = W / 2, H / 2
    x0, y0, x1, y1 = region or (0, 0, W, H)
    pc = lambda x, y: (x / W * 100, y / H * 100)
    crop = (x0 / W * 100, y0 / H * 100, (x1 - x0) / W * 100, (y1 - y0) / H * 100)
    mk = [(n,) + pc(x, y) for n, x, y in marks]
    bx = [pc(a, b) + ((c - a) / W * 100, (d - b) / H * 100) for a, b, c, d in boxes]
    return shot(f, crop, mk, bx, w=w, cap=cap, style=style)

PAGES = []
def page(body, pid='', cls='', foot=True, g=''):
    PAGES.append((pid, cls, body, foot, g))

def head(part, title, sub, sq=None, h2=None):
    h = f'<div class="kick">{part}</div><h1>{title}</h1><p class="sub">{sub}</p><hr class="rule">'
    if h2: h += f'<h2><span class="sq">{sq}</span>{h2}</h2>'
    return h
def rq(req): return f'<span class="rq{" req" if req else ""}">{"Required" if req else "Suggested"}</span>'

# page numbers used in the text (checked against PAGES at the end)
PG = dict(p1=3, p2=4, p3=6, p4=7, p5=8, p6=9, p7=12, p8=14, p9=14, guides=15, gassess=15, ggroups=17, gunits=19,
          glesson=21, gplayer=22, gtools=23, grun=24, gteach=25, gstart=26, answers=27, exit=28)

# ------------------------------------------------------------------------------------------------ cover
page('''<div class="kick">Elementary Math · Professional learning · 2026-27</div>
<h1>Teaching<br>Elementary Math<br><i>with the</i> site</h1>
<p class="lede">Participant workbook for teachers and instructional assistants. Keep it beside you today and in your first weeks.</p>
<p class="date">SUNDAY · JANUARY 3, 2027 · TWO SESSIONS</p>
<div class="sw"><span style="background:#F2C8A0"></span><span style="background:#F6C96A"></span><span style="background:#E86A5C"></span><span style="background:#9AB88B"></span><span style="background:#7A9AC2"></span><span style="background:#C291B8"></span><span style="background:#8B7FC0"></span></div>
<div class="fields"><div>NAME</div><div>GRADES I TEACH</div><div>ROLE</div></div>''', 'cover', 'cover', foot=False)

# ------------------------------------------------------------------------------------------------ today
AG = [('1', 'The curriculum', 'Why we built it. The site. Log in from Ma3loomat', '10', PG['p1']),
      ('2', 'Pathways', 'Grade level and Intervention. Deciding on groups. Sort the students', '9', PG['p2']),
      ('3', 'Assessments', 'The strand assessment. Required and suggested', '12', PG['p3']),
      ('4', 'Lesson structure', 'Five parts and the extras. Your questions', '11 + 3', PG['p4']),
      ('5', 'How to teach a lesson', 'Watch, spot it, try it', '9', PG['p5']),
      ('6', 'The player and tools', 'The screen you teach from. Six tools, one try each', '12', PG['p6']),
      ('7', 'Groups and My Teaching', 'Make your groups on your laptop. My Teaching', '12', PG['p7']),
      ('8', 'Number Fluency', '2 minutes a day. Try one drill', '6', PG['p8']),
      ('9', 'Feedback and close', 'Send one note. Exit ticket', '6', PG['p9'])]
SEP = '<tr><td colspan="4" style="background:#FBF7EF;font:600 10px JetBrains Mono;letter-spacing:.14em;color:var(--ink3)">{}</td></tr>'
rows = ''.join(f'<tr><td>{m(n)}</td><td><b>{t}</b><br><span style="color:var(--ink3)">{d}</span></td><td class="mono">{mi} min</td><td class="mono">p. {pg}</td></tr>'
               + (SEP.format('LUNCH · THEN SESSION 2 · 45 MINUTES · HANDS-ON, ON THE SITE') if n == '4' else '')
               for n, t, d, mi, pg in AG)
page(head('Today', 'Two sessions, nine parts', 'Session 1 is the big picture, with paper on the table. Session 2 is hands-on, on the site, in pairs.') + f'''
<table><tr><th></th><th>Part</th><th>Time</th><th>Page</th></tr>
{SEP.format('SESSION 1 · 45 MINUTES · THE BIG PICTURE')}{rows}</table>
<div class="cols">
<div><div class="lab">How this workbook works</div>
<ul class="onscreen">
<li>{m(1)}<span><b>Blue circles on a picture</b> match the list "On the screen" beside it.</span></li>
<li><span class="m" style="background:var(--ink);border-radius:5px">G</span><span><b>Guess first or True or false</b> opens most parts. Vote, then we check on the site.</span></li>
<li>{m(1)}<span><b>Find it race</b> tasks have a blue number and lines to write on. Do them with your partner. They match the races on the screen.</span></li>
</ul>
{tip(f'The answers are on page {PG["answers"]}. Try first, then check.')}
</div>
<div><div class="lab">Work with your partner</div>
<p>Sit with your own instructional assistant at your grade table. One laptop for the two of you is fine.</p>
<p>The guide sheets (pages {PG["guides"]} to {PG["gstart"]}) are for later. Keep them by your desk. Three of them are the site's own Guides: a poster and a checklist each.</p>
<p>The last page is your exit ticket. Tear it off and hand it in at the door.</p>
<div class="lab">In your pack</div>
<p>This workbook · one shared lesson, Grade 3: Understand the denominators of unit fractions (student sheet, plus the teacher wording for the I Do and We Do; the header says Grade 2 because Grades 2 and 3 share it) · the Measurement strand assessment, Form A.</p>
</div></div>''', 'agenda')

# ------------------------------------------------------------------------------------------------ part 1 (page 3: the deck says "workbook, page 3")
page(head('Part 1 · The curriculum', 'One site, <i>everything in one place</i>',
          'Every lesson, sheet and assessment for PK4 to Grade 5 is on one site. Home shows your groups today, then every grade and strand.') +
     talk(['What do <b>you</b> want from a math curriculum?', 'What gets in the way of teaching math well at our school?', 'What do your students need most in math?']) +
     '<div style="display:grid;grid-template-columns:60% 1fr;gap:12px;align-items:start">' +
     '<div>' + shotp('v2-home.png', (0, 0, 1600, 620), [(1, 1370, 38), (2, 480, 108), (3, 1562, 164), (4, 1346, 245), (5, 560, 245), (5, 330, 452)]) + '<div style="height:5px"></div>' + shotp('v2-lessonpop.png', (446, 192, 1406, 446), [(3, 690, 424)]) + '</div>' +
     '<div><div class="lab" style="margin-top:0">On the screen</div>' +
     onscreen([(1, 'Top bar', 'My Teaching, Assessments, Number Fluency, the Grade level | Intervention switch, the grade pills, More.'),
               (2, 'Your groups today', 'Each group and its lesson. <b>Open all groups</b> shows the steps and the Upcoming assessment.'),
               (3, 'Lesson', 'Opens the PDF, Slides, practice and help.'),
               (4, 'Guides and How this works', 'Three short guides, and a tour of each page.'),
               (5, 'Two pathways', 'Grade level: the grade cards. Intervention: 8 strand cards.')]) + '</div></div>' +
     '<div class="cols"><div><div class="lab" style="margin-top:0">What it is</div><p>The site follows the school calendar: this is Week 15. Each grade has its own color.</p>'
     '<div class="lab">How to use it</div><ol><li>Open the site from Ma3loomat (box on the right).</li><li>First time? On Home, tap <b>Start</b> beside Set up my groups. Type your name, tap your grades. No password.</li><li>Tap a grade pill in the top bar to open that grade.</li></ol>' +
     tip('Your set-up stays on this computer. There is no student data on the site.') + TRIED + '</div>'
     '<div class="ph"><div style="display:flex;justify-content:space-between;align-items:center;gap:6px;margin-bottom:5px"><b style="font-size:13.5px">Log in from Ma3loomat</b></div>'
     '<ol style="margin-top:5px;font-size:12px"><li>Sign in to your school Google account.</li><li>Open Ma3loomat, Elementary:<br><b style="font-size:11px">sites.google.com/edi.qfschools.qa/<br>ma3loomat/elementary</b></li><li>Top menu: <b>Elementary</b>, then <b>Elementary Math</b>. Our site opens inside Ma3loomat.</li></ol><img src="../img/ma3loomat.png" style="width:100%;border:1px solid var(--line2);border-radius:5px;display:block;margin-top:6px" alt=""></div></div>' +
     find(1, 'Find it race. Open a grade you teach (the grade pills in the top bar). Find the unit you teach this week. Write its name.', 'RACE · 2 MIN') + notes(2), 'p1')

# ------------------------------------------------------------------------------------------------ part 2 (a)
page(head('Part 2 · Pathways', 'Two pathways',
          'Every group is on the Grade level pathway or the Intervention pathway. The Grade level | Intervention switch is in the top bar.') +
     guess('How many strands does the Intervention pathway have?', [('A', '4 strands'), ('B', '8 strands'), ('C', '12 strands')]) +
     '<h2><span class="sq">A</span>Grade level pathway</h2>' +
     shotp('v2-grade3.png', (150, 112, 1450, 655), [(1, 1150, 152), (2, 885, 222), (3, 240, 330), (4, 825, 576)]) +
     '<div class="cols" style="margin-top:6px"><div>' +
     onscreen([(1, 'Pacing', 'Standard: every lesson, about 3 to 4 a week. Priority: a shorter path, about 3. Essential: the shortest path, about 2 to 3.'),
               (2, 'Countdown', 'School days before the domain assessment.'),
               (3, 'Teach | Plan the year', 'The lessons, or the whole year at a glance.'),
               (4, 'This week', 'The year strip. The unit you teach now is marked.')]) +
     '<p style="margin-top:4px">All three paces finish each domain together.</p></div><div>'
     '<h2 style="margin-top:0"><span class="sq">B</span>Intervention pathway</h2>' +
     shotp('v2-home-start.png', (45, 436, 612, 562), [(5, 214, 496)]) +
     onscreen([(5, '8 strands', 'Counting and Place Value to Operations and Algebra. Each one has steps from PK4 to Grade 5, a short path and a full path.')]) +
     '<p>The strand assessment shows each student\'s starting grade. An Intervention group is taught until the grade level group finishes its domain. Then it takes both tests: the strand retest (Form B) and the domain assessment.</p></div></div>' +
     why('Students who need more time get the same domain, with fewer new lessons.') + TRIED +
     find(2, 'Find it race. Find the Intervention pathway. Find the Fractions strand. How many lessons are in its short path?', 'RACE · 2 MIN'), 'p2')

# ------------------------------------------------------------------------------------------------ part 2 (b)
SORT = [('Amal, Grade 4', 'On grade level. Finishes work fast.'),
        ('Yousef, Grade 3', 'New to English. Understands with pictures.'),
        ('Noor, Grade 5', 'Strand assessment: Grade 2 in fractions. Cannot do the Grade 5 fraction lessons, even with help.'),
        ('Hamad, Grade 5', 'Strand assessment: Grade 3 in fractions. Keeps up in Grade 5 lessons with help.')]
cards = ''.join(f'<div class="sort"><h4>{n}</h4><p style="margin:2px 0 0">{d}</p><div class="opts"><span>Standard pace</span><span>Shorter pace</span><span>Intervention group</span></div><div class="wl" style="margin:6px 0 0"></div></div>' for n, d in SORT)
page(head('Part 2 · Pathways', 'Deciding on groups, <i>then sort the students</i>',
          'Give the strand assessment first. Then look at your class as a whole.') +
     '<div class="msg"><div class="lab" style="color:#F4C76A;margin-top:0">Deciding on groups</div>'
     '<ol style="margin:0 0 4px">'
     '<li>Give the <b>strand assessment</b> first.</li>'
     '<li>Look for <b>natural groups</b>. Think about <b>class dynamics</b>.</li>'
     '<li><b>1 to 3 groups</b> is generally best. Whole class is fine when it works. Groups and pathways can change any time.</li></ol>'
     '<p style="margin:0"><b>Intervention is a good fit</b> for students more than 2 years behind <b>and</b> who cannot access the grade level curriculum. Low but can access it? Generally stay on grade level.</p></div>'
     '<h2 style="margin-top:10px"><span class="sq">S</span>Sort the students</h2><p class="sub" style="margin-top:-3px">Four made-up students. Circle one for each. Then compare with your table.</p>' +
     f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:9px">{cards}</div>' +
     '<div class="cols"><div><div class="lab">Where to set it</div><p>Home, <b>Set up my groups</b>, step 4: <b>Make 1 to 3 groups and choose pathways</b>. Later: My Teaching, <b>My groups</b>. You do this in Part 7.</p></div>'
     '<div>' + tip('Language is not a math gap. An English learner with grade level math stays on grade level, with the ELL supports.') + '</div></div>' +
     '<div class="find" style="border-style:dashed"><div class="fh"><span class="m" style="background:var(--ink)">T</span><div class="ft"><b>Turn and talk</b> (end of Part 4). A student in your class is two grades behind in fractions. Which pathway, and why?</div><div class="tag">PAIRS · 3 MIN</div></div>' + lines(2) + '</div>' +
     notes(3), 'p2b')

# ------------------------------------------------------------------------------------------------ part 3
AS = [('wb-as-unit.png', 1, 'Unit assessment', False, 'Pre and post. One for each pace.'),
      ('wb-as-quiz.png', 2, 'Weekly quiz', False, 'Every week, on the review day. 5 questions.'),
      ('wb-as-rung.png', 3, 'Step check', False, 'Intervention. Before and after a step.'),
      ('wb-as-domain.png', 4, 'Domain assessment', True, 'End of each domain. All paces.')]
th = ''.join(f'<figure><img src="../img/{f}" alt=""><figcaption><b>{m(n)}{t}</b>{rq(r)} {d}</figcaption></figure>' for f, n, t, r, d in AS)
page(head('Part 3 · Assessments', 'When to <i>assess</i>',
          'Two assessments are required. The rest are suggested: use what helps. All are on the site with the paper and a key.') +
     guess('How long is a weekly quiz?', [('A', '2 questions'), ('B', 'about 5 questions'), ('C', '20 questions')]) +
     '<div style="display:grid;grid-template-columns:40mm 1fr;gap:12px;align-items:start">'
     '<div><img src="../img/wb-as-strand.png" style="width:100%;border:1px solid var(--line2);border-radius:5px;display:block" alt="">'
     '<p class="cap" style="font-size:11.5px;color:var(--ink)"><b>5 The strand assessment.</b> You hold Measurement, Form A.</p></div>'
     '<div><div class="lab" style="margin-top:0">The strand assessment</div><ul>'
     '<li>One strand, PK4 to Grade 5 on one paper: 3 questions for each grade.</li>'
     '<li><b>Required</b> before a strand is first taught (often day 1 of a domain).</li>'
     '<li><b>Intervention groups:</b> Form B again, the day before the domain assessment (required).</li>'
     '<li>The result, with your class dynamics, helps you make groups.</li></ul>'
     '<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:6px">'
     '<div class="gsec" style="margin:0;border-color:var(--ink);background:#FBF7EF"><h3>' + rq(True) + 'Two each domain</h3><p style="margin:0">The <b>strand assessment</b> before a strand is first taught. The <b>domain assessment</b> at the end of each domain. <b>Intervention groups</b> also take the strand retest (Form B) then.</p></div>'
     '<div class="gsec" style="margin:0"><h3>' + rq(False) + 'Use what helps</h3><p style="margin:0">Unit pre and post assessments, weekly quizzes, step checks. Skip any of them.</p></div></div>'
     '<p style="margin-top:5px"><b>Every assessment has its own day.</b> It does not count as a lesson day.</p></div></div>'
     f'<div class="thumbs" style="margin-top:6px">{th}</div>'
     '<div style="display:grid;grid-template-columns:76mm 1fr;gap:12px;margin-top:6px;align-items:start">' +
     shotp('v2-assess.png', (305, 262, 1265, 830), [(1, 325, 294), (2, 325, 347), (3, 325, 405), (4, 325, 702)]) +
     '<div>' + onscreen([(1, 'Rule', 'Required: the strand assessment and the domain assessment. Intervention groups: the strand retest too.'),
                         (2, 'Assessment names', 'Every name on one list.'),
                         (3, 'One page per grade', 'Every grade level assessment, in order.'),
                         (4, 'One page per strand', 'Below: the Intervention pathway.')]) +
     tip('My Teaching shows each group\'s <b>Upcoming assessment</b>: Print Paper, Show On the board, Check Key. Then press <b>Mark given</b>.') + '</div></div>' +
     find(3, 'Find it race. On your printed strand assessment: find the first Grade 2 question. What is its number?', 'RACE · 2 MIN'), 'p3')

# ------------------------------------------------------------------------------------------------ part 4
PARTS = [('Warm-up', '#D9731A', 'Review. What do we already know?'),
         ('I Do', '#1F5FA8', 'I show. Students watch and echo.'),
         ('We Do', '#2E7D32', 'We do it together.'),
         ('You Do', '#C0392B', 'Students do it on their own.'),
         ('Exit', '#4A4F5A', 'Exit ticket. Did we get it?')]
pb = ''.join(f'<div style="background:{c}">{n}<small>{d}</small></div>' for n, c, d in PARTS)
page(head('Part 4 · Lesson structure', 'Five parts, <i>every lesson</i>',
          'Every lesson in every grade has the same five parts, in the same order. Then the extras.') +
     truefalse(['Students do the You Do on their own.', 'Every student does the Extra Practice.', 'The Warm-up teaches the new idea.']) +
     f'<div class="partbarv">{pb}</div>' +
     shotp('v2-player.png', (0, 56, 860, 136), [(1, 75, 118), (2, 745, 118)]) + '<div style="height:4px"></div>' + shotp('v2-player.png', (740, 56, 1600, 136), [(3, 1000, 118), (4, 1200, 118), (5, 1394, 118), (6, 1490, 118)]) +
     '<div class="cols"><div><div class="lab">What it is</div><p>The <b>lesson parts row</b> shows the five parts, with one dot for each slide. The printed student sheet has the same parts.</p>'
     '<div class="lab">How to use it</div><ol><li>Tap a part name to jump to it.</li><li>Teach in order. Keep the Exit, every day.</li><li>The Lesson clock shows the minutes for the part you are on.</li></ol>'
     '<table style="margin-top:4px"><tr><th>Grade</th><th>Warm</th><th>I</th><th>We</th><th>You</th><th>Exit</th></tr>'
     '<tr><td>PK4</td><td>4</td><td>5</td><td>7</td><td>6</td><td>3</td></tr><tr><td>K</td><td>5</td><td>6</td><td>8</td><td>8</td><td>3</td></tr>'
     '<tr><td>1-2</td><td>5</td><td>8</td><td>10</td><td>12</td><td>5</td></tr><tr><td>3-5</td><td>5</td><td>10</td><td>10</td><td>15</td><td>5</td></tr></table>'
     '<p class="cap">Minutes for each part (the Lesson clock\'s plan; you can change it).</p></div><div><div class="lab">On the screen</div>' +
     onscreen([(1, 'Lesson parts row', 'Warm-up, I Do, We Do, You Do, Exit.'),
               (2, 'Extra Practice', 'More problems, after the Exit. For early finishers or another day.'),
               (3, 'Homework', 'Its own slides and a sheet to take home.'),
               (4, 'Finish lesson', 'Marks the lesson Taught for your group.'),
               (5, 'Stations timer', 'Groups rotate on a timer.'),
               (6, 'Lesson clock', 'The part you are on, and its minutes.')]) +
     '<p><b>More resources</b> (Resources, top bar): White Rose files, pre-teach, Twinkl, MW4K, IXL.</p>' +
     tip('The same order every day. Students know what comes next.') +
     why('A steady routine lowers the load for ELL and SPED students.') + TRIED + '</div></div>' +
     '<div class="find"><div class="fh">' + m(4) + '<div class="ft"><b>Find it race</b> on your printed lesson. First pair to finish stands up.</div><div class="tag">RACE · 2 MIN</div></div>'
     '<ol style="margin:4px 0 0 35px;font-size:13.4px"><li>Circle the first We Do problem. Tell your table how you knew.</li><li>Box the "Check: what do I already know?" questions.</li><li>Star the first ★★★ problem.</li><li>Find the Exit ticket. What page is it on? ______</li></ol></div>', 'p4')

# ------------------------------------------------------------------------------------------------ part 5
page(head('Part 5 · How to teach a lesson', 'Watch, <i>spot it</i>, try it',
          'Tim teaches one I Do and one We Do from the lesson you hold (Grade 3, unit fractions). You are the students. Then one pair at each table teaches the next We Do.') +
     guess('In the Guide, who says the SAY line?', [('A', 'the teacher'), ('B', 'the students'), ('C', 'the instructional assistant')]) +
     '<div style="display:grid;grid-template-columns:86mm 1fr;gap:14px">' +
     '<div>' + shot('wb-tw.png', (1, 9, 51, 72), [(1, 4.4, 22.0), (2, 4.4, 41.8), (3, 4.4, 55.0), (4, 4.4, 61.0), (5, 4.4, 68.8)]) +
     '<p class="cap">Your teacher wording (Print, For the teacher). I Do 1 of the lesson you hold.</p></div><div><div class="lab" style="margin-top:0">On the page</div>' +
     onscreen([(1, 'Point', 'The one idea of this problem.'),
               (2, 'Say', 'Your words. Then what students say back.'),
               (3, 'Watch for', 'The common mistake, and what to say.'),
               (4, 'ELL access', 'The sentence the class echoes.'),
               (5, 'Tier 2-3 access', 'A smaller step for students who need it.')]) +
     '<div class="lab">Spot it: check what you see Tim do</div>'
     '<div class="check"><span></span><span></span><span class="mono">I DO</span><span class="mono">WE DO</span>'
     '<span>' + m('S') + '</span><span><b>Say</b> the teacher words</span><i></i><i></i>'
     '<span>' + m('A') + '</span><span><b>Ask</b> one question</span><i></i><i></i>'
     '<span>' + m('E') + '</span><span><b>Class echo</b> the sentence</span><i></i><i></i>'
     '<span>' + m('L') + '</span><span><b>Look for</b> the answer and the mistake</span><i></i><i></i></div>' +
     tip('On the screen the Guide shows the same words: Say, Ask, Look for. You do not need the paper while you teach.') +
     why('Short, same-every-time teacher talk keeps the math clear for English learners.') + TRIED + '</div></div>' +
     find(5, 'Find it race. On your printed teacher wording: find the first SAY line in the We Do. Read it to your partner. Write it here.', 'RACE · 2 MIN', nl=2) +
     '<div class="find" style="border-style:dashed"><div class="fh"><span class="m" style="background:var(--ink)">T</span><div class="ft"><b>Try it.</b> One pair at each table teaches the next We Do. One partner says, one partner asks. The table is the class.</div><div class="tag">PAIRS · 3 MIN</div></div></div>' +
     notes(3), 'p5')

# ------------------------------------------------------------------------------------------------ part 6 (player)
page(head('Part 6 · The player and tools', 'The lesson player',
          'The page you teach from on the board. Every lesson in every grade looks the same.') +
     truefalse(['The Guide changes with every slide.', 'The Support tab is for students to read.', 'You can write on the slide with the pen.']) +
     shotp('v2-player.png', None, [(1, 232, 36), (2, 838, 36), (3, 40, 98), (4, 1228, 100), (5, 36, 168), (6, 1165, 152), (7, 1345, 36), (8, 262, 872)]) +
     '<div class="cols"><div><div class="lab">What it is</div><p>The slide is big on the left. The Guide on the right tells you what to say for this problem.</p>'
     '<div class="lab">How to use it</div><ol><li>On Home, tap <b>Lesson</b> beside your group, then <b>Slides</b>. (Or Slides on My Teaching.)</li><li>Use <b>Next</b> (or the arrow key) to move one slide.</li><li>Read the Guide as you teach.</li><li>Tap <b>Show answer</b> after students try.</li><li>At the end, tap <b>Finish lesson</b>.</li></ol>'
     '<p>The first time you open a lesson, a 4-step tour shows the screen.</p>' + why('The same screen every day means less to learn and more time to teach.') + TRIED + '</div><div><div class="lab">On the screen</div>' +
     onscreen([(1, 'Lesson | Number Fluency', 'Switch any time. Both keep their place.'),
               (2, 'Slides · PDF · Both', 'The slides, the student sheet, or both side by side.'),
               (3, 'Lesson parts row', 'Warm-up to Exit, then the extras.'),
               (4, 'Finish lesson', 'Marks it Taught for your group in My Teaching.'),
               (5, 'Pens (left rail)', 'Pointer, Pen, Magic, Board, Zoom, Focus, Undo, Redo, Full screen.'),
               (6, 'Guide, Support, Tools', 'What to say, the supports, and every tool.'),
               (7, 'How this works', 'A map of every button. More: Looks, Print, Settings, Feedback.'),
               (8, 'Bottom bar', 'Unit button, Back, Next, Clear, Show answer.')]) + '</div></div>' +
     find(6, 'Find it race. In your own lesson: find the Lesson clock. How many minutes is one lesson?', 'RACE · 2 MIN'), 'p6')

# ------------------------------------------------------------------------------------------------ part 6 (tools, two pages)
def tool(n, name, what, tryit, img):
    return (f'<div class="tool"><div>{img}</div><div><h3>{m(n)}{name}</h3><p>{what}</p>'
            f'<p class="try">Try it: {tryit}</p><div class="wl"></div><div class="tried" style="margin-top:5px"><i></i>Done</div></div></div>')
page(head('Part 6 · The player and tools', 'Six tools, <i>one try each</i>',
          'Tim shows a tool on the board. You try it in your own lesson. About 2 minutes each. There are many more features than we can show today: as you teach, try one new button each week.') +
     tool(1, 'Best tools', 'The tools picked for this problem: top of the Guide, or the Tools tab. One tap opens the tool, already set up.',
          'open Best tool 1 on a We Do problem. What opened?',
          shotp('v2-wedo.png', (1140, 255, 1600, 575), [(1, 1158, 300)])) +
     tool(2, 'Steps', 'In the Guide, under STEPS. Tap the arrows: it walks the problem one step at a time.',
          'tap the arrows. How many steps?',
          shotp('v2-steps.png', (1160, 395, 1600, 707), [(2, 1340, 457)])) +
     tool(3, 'Pen and Magic', 'On the left rail, under PENS. The pen writes on the slide. Magic colors a part of a picture, a number, a box or a word with one tap.',
          'color one part of a picture with Magic. Then Undo.',
          shotp('v2-magic.png', (0, 115, 1135, 750), [(3, 36, 262)])) +
     notes(2), 'p7')
page(head('Part 6 · The player and tools', 'Six tools, <i>one try each</i>', f'Three more. The Tools guide sheet (page {PG["gtools"]}) lists the rest.') +
     tool(4, 'Class echo', 'You say the sentence. The class echoes it. The answers fill in with Show answer. It is in Best tools on many problems.',
          'say the class echo with your partner.',
          shotp('v2-echo.png', (100, 470, 700, 775), [(4, 120, 700)])) +
     tool(5, 'Support tab', 'Next to the Guide. Concrete first, then ELL access, Tier 2-3 access and No writing access, for the problem on screen.',
          'what does Concrete say for this slide?',
          shotp('v2-support.png', (1155, 120, 1600, 432), [(5, 1240, 150)])) +
     tool(6, 'Stations timer', 'The timer chip in the lesson parts row. 1, 2 or 3 groups rotate: lesson with the teacher, independent practice, small group with the instructional assistant.',
          'set 3 groups, 15 minutes each.',
          shotp('v2-timer.png', (1150, 60, 1600, 400), [(6, 1238, 86)])) +
     '<div class="find">' + '<div class="fh">' + m('+') + '<div class="ft"><b>Try it.</b> Open <b>More</b> (top right). Pick a Look: Light, Dark or Soft lavender. Name two buttons you can pin to the left rail.</div><div class="tag">PAIRS · 2 MIN</div></div>' + lines(1) + '</div>' +
     notes(2), 'p7b')

# ------------------------------------------------------------------------------------------------ part 7 (two pages)
page(head('Part 7 · Groups and My Teaching', 'Make your groups, <i>then My Teaching</i>',
          'Pairs do the real set-up on a laptop: Set up my groups, steps 1 to 4. Then open My Teaching.') +
     guess('Where does My Teaching save your groups?', [('A', 'on this computer'), ('B', 'in Ma3loomat'), ('C', 'on paper')]) +
     '<h2><span class="sq">A</span>Make your groups: tap Start on Home</h2>' +
     shotp('v2-home-start.png', (30, 84, 1570, 172), [(5, 1300, 128)]) + '<div style="height:4px"></div>' + shotp('v2-setup1.png', (0, 48, 1600, 318), [(1, 260, 200), (2, 499, 200), (3, 740, 200), (4, 979, 200)]) +
     '<div class="cols" style="margin-top:6px"><div>' +
     onscreen([(1, 'Who you are', 'Your name, the grades you teach.'), (2, 'Where we are in the year', 'The week, from the school calendar.'),
               (3, 'Give the strand assessment', 'Before you make groups.'), (4, 'Make 1 to 3 groups and choose pathways', 'Name each group. Pick its pathway and pace.'),
               (5, 'Start', 'Opens step 1. Stuck? Tap <b>Guides</b> on Home.')]) + '</div><div>'
     '<div class="find" style="margin-top:0"><div class="fh">' + m('P') + '<div class="ft"><b>Pairs.</b> Tap <b>Start</b>. Do steps 1 to 4 on your laptop. Then open <b>My Teaching</b> in the top bar.</div><div class="tag">PAIRS · 6 MIN</div></div>'
     '<p style="margin:4px 0 0 35px;font-size:12.5px">Group names, not student names. Steps 5 and 6 (Teach the unit, Unit and domain assessments) come later.</p>' + lines(1) + '</div>' +
     tip('Groups and pathways can change any time: My Teaching, <b>My groups</b>.') + '</div></div>'
     '<h2 style="margin-top:6px"><span class="sq">B</span>My Teaching</h2>'
     '<div style="display:grid;grid-template-columns:62mm 1fr;gap:13px;align-items:start">' +
     shotp('v2-mt-tall.png', (233, 140, 1373, 1447), [(1, 900, 190), (2, 943, 437), (3, 980, 627), (4, 357, 891), (5, 387, 1412)]) +
     '<div>' + onscreen([(1, 'Soonest assessment', 'For all your groups.'),
                         (2, 'My groups', 'Change groups. <b>Use on another computer</b> makes a link.'),
                         (3, 'Group band', 'Each group, with its Your path step. Fold or pin a band.'),
                         (4, 'Upcoming assessment', 'Print the Paper, Show it on the board, Check with the Key.'),
                         (5, 'Taught | Skip', 'After each lesson. The next one moves up.')]) +
     '<p>Below each band: Coming up, This week, and the lessons to the end of the domain.</p>' +
     why('One page for each group: what to teach today, and what is coming.') + TRIED + '</div></div>', 'p8')

MV = [(1, 'Open today\'s lesson', 'My Teaching: today\'s lesson is the big tile.', None),
      (2, 'Teach it', 'Tap Slides. The lesson opens on the board.', None),
      (3, 'Taught or Skip', 'When you finish: Taught, or Skip. The next lesson moves up.', None),
      (4, 'Weekly quiz', 'On the review day. It catches gaps early.', False),
      (5, 'End of the unit', 'Unit post assessment on the last lesson day.', False),
      (6, 'End of the domain', 'Domain assessment. Then the next domain, back to Your path step 2.', True)]
mvc = ''.join(f'<div class="card"><h4 style="display:flex;gap:6px;align-items:center">{m(n)}{t}</h4>' + (rq(r) + ' ' if r is not None else '') + f'<span style="font-size:12px">{d}</span></div>' for n, t, d, r in MV)
page(head('Part 7 · Groups and My Teaching', 'Moving through units, <i>running groups</i>',
          'The same six steps for every unit. Then three ways to run a lesson.') +
     f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px">{mvc}</div>'
     '<div class="msg" style="margin-top:8px"><b>Intervention groups.</b> Teach the lessons in order. Teach until the grade level group finishes its domain, then give both tests: the strand retest (Form B) and the domain assessment. All groups on Intervention? Follow that strand\'s Intervention schedule.</div>'
     '<h2 style="margin-top:10px"><span class="sq">R</span>Running groups: three ways</h2>'
     '<div class="cols3">'
     '<div class="gsec" style="margin:0"><h3>' + m(1) + 'Whole class</h3><p style="margin:0">The full lesson, everyone together. The instructional assistant sits with students who need it, with Concrete tools.</p></div>'
     '<div class="gsec" style="margin:0"><h3>' + m(2) + 'Two groups</h3><p style="margin:0">Short lesson: two parts, about 20 minutes each. Teacher: Teach at the board. Instructional assistant: Review at a table.</p></div>'
     '<div class="gsec" style="margin:0"><h3>' + m(3) + 'Three groups</h3><p style="margin:0">Review (instructional assistant), Teach (teacher), Practice (on their own). 15 minutes each. The Stations timer runs the rounds.</p></div></div>'
     '<div style="display:grid;grid-template-columns:1.1fr 1fr;gap:12px;margin-top:8px;align-items:start">' +
     shotp('v2-lmenu.png', (1200, 300, 1590, 540), [('S', 1218, 505)]) +
     f'<div><p style="margin:0"><b>Short lesson:</b> in the lesson, <b>More</b>, <b>Lesson menu</b>, then <b>Short lesson</b>. Pick 2 or 3 groups and what Review does. The Running groups guide sheet (page {PG["grun"]}) has every step.</p></div></div>' +
     '<div class="msg" style="margin-top:8px;background:var(--blue-t);color:var(--ink)"><b style="color:var(--blue)">Your judgment.</b> 1 to 3 groups is generally best. Whole class is fine when it works. Intervention is a good fit for students more than 2 years behind and who cannot access grade level.</div>' +
     find(7, 'Find it race. On My Teaching: find the Upcoming assessment for your group. What is it, and when?', 'RACE · 2 MIN') +
     notes(3), 'p8b')

# ------------------------------------------------------------------------------------------------ part 8 + part 9 (one page)
page(head('Part 8 · Number Fluency', 'Number Fluency, <i>2 minutes a day</i>',
          'Fast facts every day, with the whole class. Open it from the top bar, or in a lesson with the Lesson | Number Fluency switch.') +
     '<div style="display:grid;grid-template-columns:96mm 1fr;gap:12px;align-items:start">' +
     shotp('v2-nf.png', (40, 25, 1500, 900), [(1, 930, 140), (2, 925, 520), (3, 140, 670), (4, 600, 670), (5, 1060, 670)]) +
     '<div>' + onscreen([(1, 'Your groups', 'Each group starts at its own grade and level.'),
                         (2, 'Grade and level', 'Common Core facts, in order.'),
                         (3, 'Run a drill', 'On the board, step by step.'),
                         (4, 'Print practice', 'Sheets with answer keys. Number of the Day.'),
                         (5, 'Follow the ladder', '18 levels per grade, about 2 school weeks each.')]) + '</div></div>'
     '<div class="find"><div class="fh">' + m('T') + '<div class="ft"><b>Try it: one drill.</b> <b>1</b> Open Number Fluency in the top bar. <b>2</b> Tap your group chip: it sets the grade and level. <b>3</b> Run a drill: which facts, which drill, how long, how many. Start.<br><b>Done early?</b> Which level is your group on? Level ____</div><div class="tag">PAIRS · 4 MIN</div></div></div>'
     '<div class="kick" style="margin-top:12px">Part 9 · Feedback and close</div><h1 style="font-size:26px">Tell us <i>what to fix</i></h1>'
     '<p class="sub">This is a pilot: expect errors. Every problem, tool and page has a Feedback button. Your notes decide what we fix next.</p>' +
     truefalse(['Feedback needs your name.', 'You can send feedback about one problem.', 'You can only send feedback from the home page.']) +
     '<div style="display:grid;grid-template-columns:52mm 1fr;gap:12px;align-items:start">' +
     shotp('v2-fb.png', (569, 200, 1034, 690), [(1, 585, 300), (2, 585, 390), (3, 585, 480), (4, 950, 657)]) +
     '<div>' + onscreen([(1, 'Something wrong?', 'Pick any that fit.'),
                         (2, 'What works, or an idea', 'Tell us what to keep, too.'),
                         (3, 'Your note', 'Be specific. Your name is optional.'),
                         (4, 'Send', 'It goes to the site team.')]) +
     '<p><b>Where:</b> site pages, Feedback at the bottom right. In a lesson: the speech bubble on a problem, or Feedback in More. Then choose <b>This problem</b>, <b>This slide</b> or <b>General</b>.</p></div></div>' +
     find(8, 'Send one real feedback note. Every pair sends one. What did you send?', 'SEND · 3 MIN', nl=1) + notes(2), 'p9')

# ------------------------------------------------------------------------------------------------ guide sheets: the 3 onboarding guides (site Guides), poster then checklist
OB = [('guide-assessments', 'assess', 'When to give assessments', 3), ('guide-groups', 'groups', 'Keep your groups working', 1),
      ('guide-units', 'units', 'Move through a unit', 2)]
for gid, k, title, n in OB:
    page(f'<img class="obrot" src="../img/ob-{k}-poster.jpg" alt=""><img class="obflat" src="../img/ob-{k}-poster.jpg" alt="">',
         gid, 'gsheet obpage obpos', g=gid)
    page(f'<img class="obchk" src="../img/ob-{k}-check.jpg" alt="">', gid + '-2', 'gsheet obpage', g=gid)

def gpage(gid, title, sub, body):
    page(f'<div class="guide"><span class="kick">Guide sheet</span></div><h1 style="margin-top:6px">{title}</h1><p class="sub">{sub}</p><hr class="rule">' + body, gid, 'gsheet', g=gid)

gpage('guide-lesson', 'Lesson structure', 'Every lesson, every grade: the same five parts in the same order, then the extras.',
      f'<div class="partbarv">{pb}</div>'
      '<table style="margin-top:6px"><tr><th>Part</th><th>Who does the math</th><th>The student sheet</th></tr>'
      '<tr><td><b style="color:#D9731A">Warm-up</b></td><td>Students, quickly. Then the Check.</td><td>Warm-up 1 to 4. "Check: what do I already know?"</td></tr>'
      '<tr><td><b style="color:#1F5FA8">I Do</b></td><td>You show and think aloud.</td><td>Key words, the Rule, "Say it". "Watch. Then write it with me."</td></tr>'
      '<tr><td><b style="color:#2E7D32">We Do</b></td><td>Together. Partners help.</td><td>"Work with your partner."</td></tr>'
      '<tr><td><b style="color:#C0392B">You Do</b></td><td>Students alone. You and the instructional assistant walk around.</td><td>★ start here, ★★ next, ★★★ challenge.</td></tr>'
      '<tr><td><b style="color:#4A4F5A">Exit</b></td><td>Every student, every day.</td><td>The exit ticket, last page.</td></tr></table>'
      '<div class="cols"><div class="gsec"><h3>' + m(1) + 'Minutes for each part</h3><table><tr><th>Grade</th><th>Warm</th><th>I</th><th>We</th><th>You</th><th>Exit</th><th>All</th></tr>'
      '<tr><td>PK4</td><td>4</td><td>5</td><td>7</td><td>6</td><td>3</td><td>25</td></tr><tr><td>K</td><td>5</td><td>6</td><td>8</td><td>8</td><td>3</td><td>30</td></tr>'
      '<tr><td>1-2</td><td>5</td><td>8</td><td>10</td><td>12</td><td>5</td><td>40</td></tr><tr><td>3-5</td><td>5</td><td>10</td><td>10</td><td>15</td><td>5</td><td>45</td></tr></table>'
      '<p class="cap">The Lesson clock\'s plan. Tap the clock (end of the lesson parts row) for Pause and Plan.</p></div>'
      '<div class="gsec"><h3>' + m(2) + 'The extras</h3><ul><li><b>Extra Practice:</b> more problems for early finishers or another day. After the Exit in the lesson parts row.</li><li><b>Homework:</b> its own slides (lesson parts row), and a sheet to take home.</li><li><b>More resources:</b> White Rose files, pre-teach for the instructional assistant, Twinkl, MW4K, IXL, PD videos (Resources, top bar).</li></ul></div></div>'
      '<div class="gsec"><h3>' + m(3) + 'Printing</h3><p><b>Home:</b> Lesson, then PDF or Print, for each group today. <b>My Teaching:</b> the same, and Print Paper for each Upcoming assessment. <b>In the player:</b> Print (top bar) opens the print checklist: for students (student sheet, cards and manipulatives) or for the teacher (teacher wording, materials list). Print what is checked opens one document.</p></div>' +
      tip('Keep the Exit, every day. If time is short, cut You Do problems, not the Exit.'))

gpage('guide-player', 'The player', 'The screen you teach from. Every button, by place.',
      shotp('v2-player.png', None, [(1, 232, 36), (2, 40, 98), (3, 36, 168), (4, 1165, 152), (5, 262, 872), (6, 1560, 36)], w='100%') +
      '<div class="cols"><div>'
      '<div class="gsec"><h3>' + m(1) + 'Top bar</h3><p>Back to the website · SHOW <b>Lesson | Number Fluency</b> · the lesson title · VIEW <b>Slides / PDF / Both</b> · TOOLS <b>Resources</b>, <b>Print</b>, <b>How this works</b>, <b>More</b>.</p></div>'
      '<div class="gsec"><h3>' + m(2) + 'Lesson parts row</h3><p>Warm-up, I Do, We Do, You Do, Exit, Extra Practice, one dot for each slide. Then <b>Homework</b>, <b>Finish lesson</b>, the <b>Stations timer</b> and the <b>Lesson clock</b>. Tap a name to jump.</p></div>'
      '<div class="gsec"><h3>' + m(3) + 'Left rail</h3><p>PENS: Pointer, Pen, Magic, Board · ZOOM: In, Out, Focus · UNDO: Undo, Redo · Full screen.</p></div></div><div>'
      '<div class="gsec"><h3>' + m(4) + 'Guide, Support, Tools</h3><p><b>Guide:</b> Best tools, Materials, Teach it (This problem, Point, Say, Ask, Steps, Look for, Watch for, Class echo). <b>Support:</b> Concrete/visual, ELL access, Tier 2-3 access, No writing access. <b>Tools:</b> the best tools, then All tools. <b>Aa</b> text size. Fold the panel with the arrow.</p></div>'
      '<div class="gsec"><h3>' + m(5) + 'Bottom bar</h3><p><b>Unit</b> button (every lesson in the unit) · Back · Next · Clear · Show answer.</p></div>'
      '<div class="gsec"><h3>' + m(6) + 'More</h3><p>Looks: Light, Dark, Soft lavender · Highlight, Color and size, Magic answer · Show problem big, Extra Practice, No writing access, <b>Lesson menu</b> (Short lesson, Whole guide, Print checklist), Tools, "I can" line, Class echo always on, Stations timer · Print, Settings, Feedback, Replay the tour. Pin any button to the left rail.</p></div></div></div>' +
      tip('There is more than this sheet shows. Tap How this works for a map of every button. Feedback: the speech bubble at the corner of any problem.'))

gpage('guide-tools', 'Tools', 'The six tools from today, and the rest. All tools are set up for the problem on screen.',
      '<table><tr><th></th><th>Tool</th><th>Where</th><th>What it does</th></tr>' +
      ''.join(f'<tr><td>{m(n)}</td><td><b>{t}</b></td><td>{w}</td><td>{d}</td></tr>' for n, t, w, d in [
          (1, 'Best tools', 'Top of the Guide', 'The best tools for this problem. One tap opens it, set up.'),
          (2, 'Steps', 'In the Guide, STEPS', 'The problem one step at a time. Tap the arrows.'),
          (3, 'Pen and Magic', 'Left rail, PENS', 'Write on the slide. Tap a part of a picture, number, box or word to color it.'),
          (4, 'Class echo', 'Best tools, or More', 'The sentence the class says back. Answers fill in with Show answer.'),
          (5, 'Support tab', 'Next to the Guide', 'Concrete/visual, ELL, Tier 2-3, No writing access, for this problem.'),
          (6, 'Stations timer', 'Lesson parts row', '1, 2 or 3 groups, 1 to 45 minutes (15 by default). Sound and Repeat.')]) + '</table>'
      '<div class="lab" style="margin-top:10px">And the rest</div><table>' +
      ''.join(f'<tr><td><b>{t}</b></td><td>{d}</td></tr>' for t, d in [
          ('Easier, Same, Harder', 'The + at the corner of a problem: a new problem a step easier, the same kind with new numbers, or a step harder.'),
          ('Practice page', 'In the + menu: problems like this one, easy to hard, with a key, to print.'),
          ('Show answer / Magic answer', 'Show answer (bottom bar) shows the answer on screen. Magic answer (More) reveals one answer box with a tap.'),
          ('Board', 'Left rail: a blank whiteboard with the same pens.'),
          ('Highlight, Color and size', 'In More, under Writing.'),
          ('Zoom and Focus', 'Left rail. Focus zooms to the problem; tap again for the whole slide.'),
          ('All tools', 'Tools tab, next to Support: rulers, number lines, ten frames, counters and more.'),
          ('No writing access', 'In More. Answer cards and the no-pencil way to answer.'),
          ('"I can" line', 'In More. The lesson goal under the slide title.'),
          ('Text size (Aa)', 'Makes the side panel text bigger or smaller.'),
          ('Slides / PDF / Both', 'Top bar: the student sheet in the player, with the same pens, or both side by side.'),
          ('Looks', 'In More: Light, Dark, Soft lavender. Number Fluency follows it.'),
          ('Resources', 'Top bar: White Rose files, Twinkl, MW4K, IXL, PD videos, standards.')]) + '</table>' +
      tip('Rest the pointer on any button for a short explanation. Pin the buttons you use most from More to the left rail.'))

gpage('guide-run', 'Running groups', 'Three ways to run a lesson. When you use groups, the Short lesson sets them up for you.',
      '<div class="gsec"><h3>' + m(1) + 'Whole class</h3><p>The full lesson, everyone together. '
      'The instructional assistant sits with students who need it and uses Concrete tools and the Support tab. 1 to 3 groups is generally best; whole class is fine when it works.</p></div>'
      '<div class="cols" style="margin-top:0"><div class="gsec"><h3>' + m(2) + 'Two groups, about 20 minutes each</h3><ul>'
      '<li>One after the other (one adult), or side by side and swap.</li><li><b>Teacher:</b> Teach at the board (Learn, I Do, We Do, You Do, Exit ticket).</li>'
      '<li><b>Instructional assistant:</b> Review at a table, from the folded pages.</li><li>Option D (Teach + Practice): generally best one after the other, so no group practices before it is taught.</li></ul></div>'
      '<div class="gsec"><h3>' + m(3) + 'Three groups, 15 minutes each</h3><table><tr><th>Group</th><th>Who</th><th>What</th></tr>'
      '<tr><td><b style="color:#D9731A">Review</b></td><td>Instructional assistant</td><td>Folded pages at a table: warm-up, yesterday\'s practice.</td></tr>'
      '<tr><td><b style="color:#1F5FA8">Teach</b></td><td>Teacher</td><td>9 slides at the board.</td></tr>'
      '<tr><td><b style="color:#2E7D32">Practice</b></td><td>On their own</td><td>The practice sheet. Nothing new.</td></tr></table>'
      '<p style="margin-top:4px">The <b>Stations timer</b> runs the rounds: 3 groups, 15 minutes, Repeat on.</p></div></div>'
      '<div class="cols" style="margin-top:0"><div class="gsec"><h3>' + m(4) + 'Set it up</h3><ol>'
      '<li>In the lesson: <b>More</b>, <b>Lesson menu</b>, then <b>Short lesson</b>.</li><li>Pick 2 groups or 3 groups.</li><li>Pick what Review does (right).</li>'
      '<li><b>Print</b>: one student packet, one adult set with the folded pages.</li><li>Start the Stations timer.</li></ol>' +
      shotp('v2-short.png', (165, 95, 880, 175)) + '</div>'
      '<div class="gsec"><h3>' + m(5) + 'What Review does</h3><ul>'
      '<li><b>A Review + Teach</b> (default): warm-up, then yesterday\'s practice.</li><li><b>B Get ready + Teach:</b> warm-up, Check slides, problems from 2 grades below.</li>'
      '<li><b>C Mixed:</b> a bit of both.</li><li><b>D Teach + Practice:</b> teach first, then practice today\'s lesson.</li><li><b>My setup:</b> check off each part yourself and save it.</li></ul></div></div>'
      '<div class="gsec" style="background:#F6F8FC;border-color:var(--blue)"><h3>' + m('!') + 'Who goes in which group</h3><p style="margin:0">Give the strand assessment first. Look for natural groups and think about class dynamics. Make 1 to 3 groups in My Teaching, <b>My groups</b>, and change them any time. Intervention is a good fit for students more than 2 years behind <b>and</b> who cannot access grade level.</p></div>' +
      tip('What you do not reach goes home as homework and comes back in tomorrow\'s Review. Only what was taught goes home.'))

gpage('guide-teach', 'How to teach', 'Each part of the lesson: what the teacher does, what the instructional assistant does, and what to use in the Guide.',
      '<table><tr><th>Part</th><th>Teacher</th><th>Instructional assistant</th><th>In the Guide</th></tr>'
      '<tr><td><b style="color:#D9731A">Warm-up</b></td><td>Students start at once. Then the Check: what do I already know?</td><td>Sits with students who need a start. Notes who gets the Check wrong.</td><td>Show answer after they try.</td></tr>'
      '<tr><td><b style="color:#1F5FA8">I Do</b></td><td>You show and think aloud. Use the SAY words. Students watch.</td><td>Sits by students who need it. Builds the same model with Concrete tools.</td><td>Point · Say · Teacher words · Best tools</td></tr>'
      '<tr><td><b style="color:#2E7D32">We Do</b></td><td>Together. Ask the ASK line. Partners help each other.</td><td>Checks partners. Listens for the Watch for mistake.</td><td>Ask · Look for · Watch for · Class echo</td></tr>'
      '<tr><td><b style="color:#C0392B">You Do</b></td><td>Students work alone: ★ start, ★★ next, ★★★ challenge. Walk around.</td><td>Walks the other side, or runs a group with the Stations timer.</td><td>Support tab: ELL, Tier 2-3, Concrete/visual, No writing access</td></tr>'
      '<tr><td><b style="color:#4A4F5A">Exit</b></td><td>Every student, every day.</td><td>Collects the exit tickets. Sorts: got it, nearly, not yet.</td><td>Use the sort to plan tomorrow. Then Finish lesson.</td></tr></table>'
      '<div class="cols"><div class="gsec"><h3>' + m(1) + 'Teacher talk</h3><ul>'
      '<li><b>Say:</b> your words. Short and the same every time.</li><li><b>Ask:</b> one question. Wait. Then a partner answers.</li>'
      '<li><b>Class echo:</b> you say a short line, the class says it back.</li><li><b>Look for / Watch for:</b> the right answer, and the common mistake with what to say.</li></ul></div>'
      '<div class="gsec"><h3>' + m(2) + 'Watch, spot it, try it</h3><ul>'
      '<li>Before a new lesson, read the teacher wording once (Print, For the teacher).</li>'
      '<li>Teach from the screen: the Guide shows the same words.</li>'
      '<li>Plan with your instructional assistant: who sits where, who runs which group.</li>'
      '<li>Short on time? Cut You Do problems, and keep the Exit.</li></ul></div></div>' +
      tip('ELL and SPED: fewer words, the same words, and a picture or a tool for every idea.'))

gpage('guide-start', 'Getting started and feedback', 'Get to the site, set up once, teach today. Tell us what to fix.',
      '<div class="cols" style="margin-top:0"><div class="gsec"><h3>' + m(1) + 'Get to the site</h3><ol>'
      '<li>Sign in to your school Google account.</li><li>Open Ma3loomat: <b>sites.google.com/edi.qfschools.qa/ma3loomat/elementary</b></li>'
      '<li>Top menu: <b>Elementary</b>, then <b>Elementary Math</b>.</li></ol></div>'
      '<div class="gsec"><h3>' + m(2) + 'Set up once: tap Start on Home</h3><ol>'
      '<li><b>Who you are:</b> your name, the grades you teach. No password.</li><li><b>Where we are in the year.</b></li>'
      '<li><b>Give the strand assessment.</b></li><li><b>Make 1 to 3 groups and choose pathways.</b></li></ol>'
      '<p style="margin:0">Saved on this computer only. No student names. My Teaching, <b>Use on another computer</b> makes a link.</p></div></div>'
      '<div class="cols"><div class="gsec"><h3>' + m(3) + 'Teach today</h3><ol>'
      '<li><b>Home</b>, Your groups today: tap <b>Lesson</b> beside your group.</li><li>Tap <b>Slides</b> to open it in the player, or <b>PDF</b> for the student sheet.</li>'
      '<li>At the end: <b>Finish lesson</b>, or <b>Taught</b> on My Teaching.</li><li>Full screen (left rail, or F) for the board.</li></ol></div>'
      '<div class="gsec"><h3>' + m(4) + 'Feedback</h3><ul>'
      '<li><b>On a problem:</b> the speech bubble at its corner.</li><li><b>In a lesson:</b> More, then Feedback.</li>'
      '<li><b>On any other page:</b> Feedback, bottom right.</li><li>Your name is optional. Be specific: what should change?</li></ul></div></div>'
      '<div class="gsec"><h3>' + m(5) + 'Stuck?</h3><p><b>Guides</b> (on Home): Keep your groups working, Move through a unit, When to give assessments. <b>How this works</b> on every page lights up each part in turn.</p></div>'
      '<div class="gsec"><h3>' + m(6) + 'This is a pilot</h3><p>Expect errors and problems. Every note helps: the curriculum grows with your feedback. '
      'The player has many more features than we showed today, so experiment as you teach: try one new button each week.</p></div>' +
      tip('Keep this sheet by your computer for the first weeks.'))

# ------------------------------------------------------------------------------------------------ answers
FA = [('PK4', 'Numbers 6, 7 and 8; Doubles'), ('K', 'Mass and Volume'), ('Grade 1', 'Length and Height'),
      ('Grade 2', 'Length and Perimeter'), ('Grade 3', 'Operations and Algebra'), ('Grade 4', 'Fractions A'), ('Grade 5', 'Fractions B')]
page(head('Answers', 'Answers', 'Try first, then check. Ask Tim about anything that does not match your screen.') +
     '<div class="ans"><div class="cols" style="margin-top:0"><div>'
     '<h3>' + m('?') + 'Guess first and True or false</h3><table>'
     '<tr><td><b>1</b></td><td>Open questions: no right answers.</td></tr>'
     '<tr><td><b>2</b></td><td>B: 8 strands</td></tr>'
     '<tr><td><b>3</b></td><td>B: about 5 questions, about 8 minutes. Questions 1 to 3: this week. 4 and 5: review. Suggested.</td></tr>'
     '<tr><td><b>4</b></td><td>A True · B False: an extra, after the Exit · C False: the Warm-up reviews; the I Do teaches the new idea</td></tr>'
     '<tr><td><b>5</b></td><td>A: the teacher. Students say the line in quotes back. ASK: the teacher asks it.</td></tr>'
     '<tr><td><b>6</b></td><td>A True · B False: it is for you (Concrete first, ELL, Tier 2-3, No writing access) · C True: Pen and Magic, left rail</td></tr>'
     '<tr><td><b>7</b></td><td>A: on this computer only. No student names: only group names and what is taught. Use on another computer makes a link.</td></tr>'
     '<tr><td><b>8</b></td><td>A False: your name is optional · B True · C False: it is on the site pages and in every lesson</td></tr></table>'
     '<h3>' + m('S') + 'Sort the students (Part 2)</h3><table>'
     '<tr><td><b>Amal</b></td><td>Grade level, Standard pace. Give Extra Practice.</td></tr>'
     '<tr><td><b>Yousef</b></td><td>Grade level, Standard pace. Use the Support tab: ELL and Concrete. Language is not a math gap.</td></tr>'
     '<tr><td><b>Noor</b></td><td>More than 2 years behind and cannot access it: Intervention group, Fractions strand, from Grade 2.</td></tr>'
     '<tr><td><b>Hamad</b></td><td>Low but can access it: generally stays on grade level, Priority pace.</td></tr></table>'
     '<p class="cap">Three of the four stay on grade level. These are recommendations: your judgment and your class decide.</p>'
     '<h3>' + m('T') + 'Turn and talk (Part 4)</h3><p style="font-size:11.8px;margin:0">Look at the strand assessment and your class first. Two grades behind is not more than 2 years: if the student can access the lesson with support, grade level is generally a good fit, maybe a shorter pace. More than 2 years behind and cannot access it? An Intervention group on the Fractions strand, from their starting grade.</p>'
     '</div><div><h3>' + m(1) + 'Find it race: this week\'s unit (Week 15)</h3><table>' +
     ''.join(f'<tr><td style="white-space:nowrap"><b>{g}</b></td><td>{t}</td></tr>' for g, t in FA) + '</table>'
     '<p class="cap">The This week tag on the year strip marks it ("now").</p>'
     '<h3>' + m(2) + 'to ' + m(8) + ' Find it</h3><table>'
     '<tr><td><b>2</b></td><td>61 lessons in the short path (128 in the full path). The short path is the shortest way up the strand.</td></tr>'
     '<tr><td><b>3</b></td><td>Question 10. PK4 1-3, K 4-6, Grade 1 7-9, Grade 2 10-12, Grade 3 13-15, Grade 4 16-18, Grade 5 19-21.</td></tr>'
     '<tr><td><b>4</b></td><td>The first problem after the green We Do bar ("Work with your partner"). On the site, We Do is green in the lesson parts row too. The Check is on page 1 after the Warm-up. The Exit ticket is on the last page.</td></tr>'
     '<tr><td><b>5</b></td><td>We Do 2: "2 parts: halves. 3 parts: thirds. 4 parts: fourths." We Do 1 has no SAY line. Every lesson puts SAY in the same place.</td></tr>'
     '<tr><td><b>6</b></td><td>PK4 25 minutes, K 30, Grades 1-2 40, Grades 3-5 45. On a part, the clock shows that part, for example We Do 10 min.</td></tr>'
     '<tr><td><b>+</b></td><td>More: Looks (Light, Dark, Soft lavender). Any button with a pin, for example Highlight, Magic answer, Extra Practice, Tools, Stations timer, Class echo always on, Feedback.</td></tr>'
     '<tr><td><b>7</b></td><td>In your group\'s band: Upcoming assessment. Its name, Required or Suggested, and the day. Example: Tigers, End of unit assessment, Wed 6 Jan, suggested.</td></tr>'
     '<tr><td><b>Try</b></td><td>Number Fluency: the level is on your group chip, for example Tigers, Grade 3, Level 8.</td></tr>'
     '<tr><td><b>8</b></td><td>Your own note. Site pages: Feedback, bottom right. In a lesson: the speech bubble on the problem, or Feedback in More.</td></tr></table>'
     '</div></div></div>', 'answers')

# ------------------------------------------------------------------------------------------------ exit ticket
page('<div class="kick">Last page · tear off · hand in at the door</div><h1>Exit ticket</h1>'
     '<div class="cols" style="grid-template-columns:2fr 1fr;margin:0 0 6px"><div style="display:flex;gap:10px"><div class="wl" style="flex:2;margin:0"></div></div><div></div></div>'
     '<p class="cap" style="margin:-2px 0 10px">Name · grades you teach · teacher or instructional assistant (optional)</p>'
     '<div style="display:flex;gap:10px;align-items:flex-start;margin:6px 0">' + m(1).replace('class="m"', 'class="m" style="width:32px;height:32px;font-size:16px"') + '<div style="flex:1"><b style="font-size:16px">One thing I will do this week:</b>' + lines(3).replace('class="wl"', 'class="wl" style="margin-left:0;height:28px"') + '</div></div>'
     '<div style="display:flex;gap:10px;align-items:flex-start;margin:14px 0 6px">' + m(2).replace('class="m"', 'class="m" style="width:32px;height:32px;font-size:16px"') + '<div style="flex:1"><b style="font-size:16px">One question I still have:</b>' + lines(3).replace('class="wl"', 'class="wl" style="margin-left:0;height:28px"') + '</div></div>'
     '<div style="display:flex;gap:10px;align-items:flex-start;margin:14px 0 6px">' + m(3).replace('class="m"', 'class="m" style="width:32px;height:32px;font-size:16px"') + '<div style="flex:1"><b style="font-size:16px">How ready do I feel to teach my first lesson?</b>'
     '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:10px">' +
     ''.join(f'<div style="border:2px solid var(--ink);border-radius:10px;padding:12px 6px;text-align:center;font:600 15px Archivo"><span style="font:700 22px Fraunces;display:block">{n}</span>{t}</div>' for n, t in [(1, 'Not yet'), (2, 'A little'), (3, 'Mostly'), (4, 'Ready')]) +
     '</div></div></div>'
     '<div class="msg" style="margin-top:18px;background:var(--blue-t);color:var(--ink)"><b style="color:var(--blue);font-size:15px">Next step, before your first lesson:</b><br>'
     '<span style="font-size:15px">With your instructional assistant: finish Set up my groups, steps 1 to 4, open your first lesson from My Teaching, and play the I Do once.</span></div>'
     '<div class="tried" style="margin-top:12px;font-size:14px"><i></i>Done with my instructional assistant on: ________________</div>'
     '<div style="margin-top:auto;text-align:center;font:400 italic 22px Fraunces;color:var(--blue)">Thank you. Have a great first week.</div>', 'exit')

# ------------------------------------------------------------------------------------------------ write
ids = [p[0] for p in PAGES]
for k, v in PG.items():
    pid = {'p1': 'p1', 'p2': 'p2', 'p3': 'p3', 'p4': 'p4', 'p5': 'p5', 'p6': 'p6', 'p7': 'p8', 'p8': 'p9', 'p9': 'p9', 'guides': 'guide-assessments',
           'gassess': 'guide-assessments', 'ggroups': 'guide-groups', 'gunits': 'guide-units', 'glesson': 'guide-lesson', 'gplayer': 'guide-player',
           'gtools': 'guide-tools', 'grun': 'guide-run', 'gteach': 'guide-teach', 'gstart': 'guide-start', 'answers': 'answers', 'exit': 'exit'}[k]
    assert ids.index(pid) + 1 == v, (k, v, ids.index(pid) + 1)
out = ['<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Teaching Elementary Math with the site · Workbook · January 3</title>'
       '<link rel="stylesheet" href="workbook.css"></head><body>']
n = 0
for pid, cls, body, foot, g in PAGES:
    n += 1
    ft = (f'<div class="foot"><span><b>Elementary Math</b> · Math PD · January 3</span><span class="pn" data-pn="{n}">{n}</span></div>' if foot else '')
    out.append(f'<section class="page {cls}" id="{pid}" data-n="{n}"' + (f' data-g="{g}"' if g else '') + f'>{body}{ft}</section>')
out.append('''<script>
// ?solo=<guide id>: that guide sheet alone (an onboarding guide is 2 pages: the poster, landscape, then the checklist);
// its page number becomes "Guide sheet"
const q=new URLSearchParams(location.search).get('solo');
if(q){document.body.classList.add('solo');document.querySelectorAll('.page[data-g="'+q+'"]').forEach(p=>{p.classList.add('on');const pn=p.querySelector('.pn');if(pn)pn.textContent='Guide sheet';});}
</script></body></html>''')
open(os.path.join(HERE, 'workbook.html'), 'w').write('\n'.join(out))
print(n, 'pages')
