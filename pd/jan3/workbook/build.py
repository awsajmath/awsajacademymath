#!/usr/bin/env python3
"""January 3 PD participant workbook: writes workbook.html (all pages) from the content below.
Render with render.js (A4 PDF, one PDF per guide sheet too). Screenshots: ../img/wb-*.png (taken from the current site
by /tmp capture scripts; see README.md). Words: short plain sentences, "assessment", "instructional assistant", no em dashes."""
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

PAGES = []
def page(body, pid='', cls='', foot=True):
    PAGES.append((pid, cls, body, foot))

def head(part, title, sub, sq=None, h2=None):
    h = f'<div class="kick">{part}</div><h1>{title}</h1><p class="sub">{sub}</p><hr class="rule">'
    if h2: h += f'<h2><span class="sq">{sq}</span>{h2}</h2>'
    return h

# ------------------------------------------------------------------------------------------------ cover
page('''<div class="kick">Awsaj Academy · Professional learning · 2026-27</div>
<h1>Teaching<br>Awsaj Math<br><i>with the</i> Awsaj site</h1>
<p class="lede">Participant workbook for teachers and instructional assistants. Keep it beside you today and in your first weeks.</p>
<p class="date">SUNDAY · JANUARY 3, 2027 · TWO SESSIONS</p>
<div class="sw"><span style="background:#F2C8A0"></span><span style="background:#F6C96A"></span><span style="background:#E86A5C"></span><span style="background:#9AB88B"></span><span style="background:#7A9AC2"></span><span style="background:#C291B8"></span><span style="background:#8B7FC0"></span></div>
<div class="fields"><div>NAME</div><div>GRADES I TEACH</div><div>ROLE</div></div>''', 'cover', 'cover', foot=False)

# ------------------------------------------------------------------------------------------------ today
AG = [('1', 'The curriculum', 'The site, Today, log in from Ma3loomat', '5', 3),
      ('2', 'Pathways', 'Grade level and intervention. Sort the students', '10', 4),
      ('3', 'Assessments', 'The strand assessment and four more kinds', '15', 6),
      ('4', 'Lesson structure', 'Five parts and the extras. Find it race', '12 + 3', 7),
      ('5', 'How to teach a lesson', 'Watch, spot it, try it', '10', 8),
      ('6', 'The player', 'The screen you teach from', '10', 9),
      ('7', 'Tools', 'Six tools, one try each', '12', 10),
      ('8', 'Groups + Progress', 'Your class set-up. The Progress page', '8', 12),
      ('9', 'Feedback + close', 'Send one note. Exit ticket', '5', 13)]
rows = ''.join(f'<tr><td>{m(n)}</td><td><b>{t}</b><br><span style="color:var(--ink3)">{d}</span></td><td class="mono">{mi} min</td><td class="mono">p. {pg}</td></tr>'
               + ('<tr><td colspan="4" style="background:#FBF7EF;font:600 10px JetBrains Mono;letter-spacing:.14em;color:var(--ink3)">LUNCH · THEN SESSION 2: HANDS-ON, ON THE SITE</td></tr>' if n == '4' else '')
               for n, t, d, mi, pg in AG)
page(head('Today', 'Two sessions, nine parts', 'Session 1 is the big picture, with paper on the table. Session 2 is hands-on, on the site, in pairs.') + f'''
<table><tr><th></th><th>Part</th><th>Time</th><th>Page</th></tr>
<tr><td colspan="4" style="background:#FBF7EF;font:600 10px JetBrains Mono;letter-spacing:.14em;color:var(--ink3)">SESSION 1 · 45 MINUTES · THE BIG PICTURE</td></tr>{rows}</table>
<div class="cols">
<div><div class="lab">How this workbook works</div>
<ul class="onscreen">
<li>{m(1)}<span><b>Blue circles on a picture</b> match the list "On the screen" beside it.</span></li>
<li><span class="m" style="background:var(--ink);border-radius:5px">G</span><span><b>Guess first or True or false</b> opens each part. Vote, then we check on the site.</span></li>
<li>{m(1)}<span><b>Find it race</b> tasks have a blue number and lines to write on. Do them with your partner. They match the races on the screen.</span></li>
</ul>
{tip('The answers are on page 23. Try first, then check.')}
</div>
<div><div class="lab">Work with your partner</div>
<p>Sit with your own instructional assistant (IA) at your grade table. One laptop for the two of you is fine.</p>
<p>The guide sheets (pages 14 to 22) are for later. Keep them by your desk.</p>
<p>The last page is your exit ticket. Tear it off and hand it in at the door.</p>
<div class="lab">In your pack</div>
<p>This workbook · one shared lesson, Grade 3 Week 15: Understand the denominators of unit fractions (student sheet, plus the teacher wording for the I Do and We Do; the header says Grade 2 because Grades 2 and 3 share it) · the Measurement strand assessment, Form A.</p>
</div></div>''', 'agenda')

# ------------------------------------------------------------------------------------------------ part 1
page(head('Part 1 · The curriculum', 'The Awsaj site and <i>Today</i>',
          'Every lesson for PK4 to Grade 5 is on one site. Today opens on your lesson for this week.') +
     talk(['What do <b>you</b> want from a math curriculum?', 'What gets in the way of teaching math well here at Awsaj?', 'What do your students need most in math?']) +
     '<div style="display:grid;grid-template-columns:58% 1fr;gap:13px;align-items:start">' +
     shot('wb-today.png', (0, 0, 82, 88), [(1, 26.4, 10.4), (2, 61.0, 10.4), (3, 11.8, 31.6), (4, 40.6, 31.6), (5, 68.6, 32.0), (6, 11.0, 74.6), (7, 35.6, 23.4)]) +
     '<div><div class="lab" style="margin-top:0">On the screen</div>' +
     onscreen([(1, 'Grades', 'PK4 to Grade 5. Each grade has its own color.'),
               (2, 'Two pathways', 'Grade level, or Intervention.'),
               (3, 'Teach', 'Opens today\'s lesson in the player.'),
               (4, 'Parts and Stations', 'The lesson parts, and the station rotation.'),
               (5, 'Print today\'s pack', 'Warm-up, sheet, exit ticket and homework in one PDF.'),
               (6, 'This week', 'Every lesson this week, in order.'),
               (7, 'Week chip', 'Week 15, lesson 1 of 4.')]) + '</div></div>' +
     '<div class="cols"><div><div class="lab" style="margin-top:0">What it is</div><p>The site has every lesson, sheet and assessment. It follows the school calendar: this is Week 15.</p>'
     '<div class="lab">How to use it</div><ol><li>Open the site from Ma3loomat (box on the right).</li><li>Type your name. Tap the grades you teach.</li><li>Today shows this week\'s lessons. Tap <b>Teach</b>.</li></ol>' +
     tip('Your set-up stays on this device. There is no student data on the site.') +
     why('One site, one calendar: every class in a grade teaches the same week.') + TRIED + '</div>'
     '<div class="ph"><div style="display:flex;justify-content:space-between;align-items:center;gap:6px;margin-bottom:5px"><b style="font-size:13.5px">Log in from Ma3loomat</b></div>'
     '<ol style="margin-top:5px;font-size:12px"><li>Sign in to your school Google account.</li><li>Open Ma3loomat, Elementary:<br><b style="font-size:11px">sites.google.com/edi.qfschools.qa/<br>ma3loomat/elementary</b></li><li>Top menu: <b>Elementary</b>, then <b>Elementary Math</b>. Our site opens inside Ma3loomat.</li></ol><img src="../img/ma3loomat.png" style="width:100%;border:1px solid var(--line2);border-radius:5px;display:block;margin-top:6px" alt=""></div></div>' +
     find(1, 'Find it race. Open your grade. Find the unit you teach this week. Write its name. Then find your first lesson.', 'RACE · 2 MIN') + notes(3), 'p1')

# ------------------------------------------------------------------------------------------------ part 2 (a)
page(head('Part 2 · Pathways', 'Two pathways',
          'Every student is on the grade level pathway or the intervention pathway. The switch is in the top bar.') +
     guess('How many strands does the Intervention pathway have?', [('A', '4 strands'), ('B', '8 strands'), ('C', '12 strands')]) +
     '<h2><span class="sq">A</span>Grade level pathway</h2>' +
     shot('wb-grade1.png', (0, 0, 100, 34), [(1, 66.0, 5.4)]) + '<div style="height:5px"></div>' + shot('wb-grade1.png', (0, 76, 100, 24), [(2, 21.0, 88.6), (3, 40.6, 88.6), (4, 60.8, 88.6)]) +
     '<div class="cols" style="margin-top:6px"><div>' +
     onscreen([(1, 'This week', 'The domain you teach now. Grade 1: Measurement and Data.'),
               (2, 'Standard', 'Every lesson. About 4 new lessons a week.'),
               (3, 'Priority', 'About 3 new lessons a week.'),
               (4, 'Essential', 'About 2 new lessons a week.')]) +
     '<p style="margin-top:4px">All three paces finish the domain together. A class or group can move up or down when it needs to.</p></div><div>'
     '<h2 style="margin-top:0"><span class="sq">B</span>Intervention pathway</h2>' +
     shot('wb-int.png', (0, 8, 62, 54), [(5, 1.6, 10.2), (6, 51.0, 10.2), (6, 1.6, 55.6)], boxes=[(50.3, 11.1, 11.4, 15.2)]) +
     onscreen([(5, '8 strands', 'Counting and Place Value to Operations and Algebra.'),
               (6, 'A ladder', 'One rung for each grade, PK4 to Grade 5. The strand assessment shows where a student starts.')]) +
     '<p>An intervention group ends when that topic ends in the grade calendar.</p></div></div>' +
     tip('Switch pathways with the two buttons at the top of every page.') +
     why('Students who need more time get the same domain, with fewer new steps.') + TRIED +
     find(2, 'Find it race. Open the Intervention pathway. Find the Fractions strand. How many critical lessons does it have?', 'RACE · 2 MIN'), 'p2')

# ------------------------------------------------------------------------------------------------ part 2 (b)
SORT = [('Amal, Grade 4', 'On grade level. Finishes work fast.'),
        ('Yousef, Grade 3', 'New to English. Understands the math with pictures.'),
        ('Noor, Grade 5', 'Strand assessment: secure only at Grade 2 in fractions. Cannot do the Grade 5 fractions work, even with help.'),
        ('Hamad, Grade 2', 'Needs extra time. Keeps up with support from the IA.')]
cards = ''.join(f'<div class="sort"><h4>{n}</h4><p style="margin:2px 0 0">{d}</p><div class="opts"><span>Whole group</span><span>Standard</span><span>Priority</span><span>Essential</span><span>Intervention group</span></div><div class="wl" style="margin:6px 0 0"></div></div>' for n, d in SORT)
page(head('Part 2 · Pathways', 'Which pathway? <i>Sort the students</i>',
          'Four made-up students. Circle your choice for each. Then compare with your table.') +
     f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:9px">{cards}</div>' +
     '<div class="msg" style="margin-top:10px"><div class="lab" style="color:#F4C76A;margin-top:0">How we decide</div>'
     '<ul style="margin:0"><li><b>Whole group first.</b> Whole-group teaching is preferred where possible. Each student gets more teaching time.</li>'
     '<li>We weigh <b>strand assessment results</b> together with your <b>class dynamics</b>.</li>'
     '<li>The site gives <b>recommendations</b>. You make the call: <b>teacher judgement</b>.</li>'
     '<li>Start a new group <b>only if</b> students are low <b>and</b> cannot access the curriculum at that pathway level.</li></ul></div>' +
     '<div class="cols"><div><div class="lab">Where to set it</div><p>Today, then <b>change</b>, opens <b>My class</b>. Pick the pacing for your class. Add an intervention group there if you have one (Part 8).</p></div>'
     '<div>' + tip('Language is not a math gap. An English learner with grade level math stays in the whole group, with the ELL supports.') + '</div></div>' +
     '<div class="find" style="border-style:dashed"><div class="fh"><span class="m" style="background:var(--ink)">T</span><div class="ft"><b>Turn and talk.</b> A student in your class is two grades behind in fractions. Which pathway, and why?</div><div class="tag">PAIRS · 3 MIN</div></div>' + lines(2) + '</div>' +
     notes(4), 'p2b')

# ------------------------------------------------------------------------------------------------ part 3
AS = [('wb-as-unit.png', 1, 'Unit assessment', 'Pre on the unit\'s first day. Post on its last day. One version for each pace.'),
      ('wb-as-quiz.png', 2, 'Weekly quiz', 'End of each week. About 5 questions. You read every question aloud.'),
      ('wb-as-rung.png', 3, 'Rung assessment', 'Intervention. "Step check" Before on the first day of a rung, After on the last day.'),
      ('wb-as-domain.png', 4, 'Domain assessment', 'Day 1 of a domain (pre) and the end of the domain (post).')]
th = ''.join(f'<figure><img src="../img/{f}" alt=""><figcaption><b>{m(n)}{t}</b>{d}</figcaption></figure>' for f, n, t, d in AS)
page(head('Part 3 · Assessments', 'Five kinds of assessment',
          'All are on the site, ready to print, each with a key. Real Grade 1 Measurement examples.') +
     guess('How long is a weekly quiz?', [('A', '2 questions'), ('B', 'about 5 questions'), ('C', '20 questions')]) +
     '<div style="display:grid;grid-template-columns:44mm 1fr;gap:12px;align-items:start">'
     '<div><img src="../img/wb-as-strand.png" style="width:100%;border:1px solid var(--line2);border-radius:5px;display:block" alt="">'
     '<p class="cap" style="font-size:11.5px;color:var(--ink)"><b>5 The strand assessment</b> (you hold Form A). The site calls it the <b>Strand placement test</b>.</p></div>'
     '<div><div class="lab" style="margin-top:0">The strand assessment</div><ul>'
     '<li>Day 1 of each domain. Optional again after the domain exam. Form A or Form B.</li><li>PK4 to Grade 5 on one paper: 3 questions for each grade.</li>'
     '<li>The result shows the grade where each student starts.</li><li>Every student in a grade takes it at the same time.</li></ul>'
     '<div class="lab">Where to find them</div>' +
     shot('wb-g1w15.png', (0, 0, 100, 61), [(4, 13.0, 12.5), (5, 13.0, 44.8), (1, 55.5, 44.8)]) +
     '<p class="cap">Grade 1, Week 15 on the Lessons tab: domain (4), strand (5) and unit (1) assessments. Each has Print and Key. The weekly quiz is at the end of the week.</p></div></div>'
     f'<div class="thumbs" style="margin-top:8px">{th}</div>' +
     '<div class="cols" style="margin-top:4px"><div>' + tip('Today and This week list the assessments due for your class. Press Mark given after you give one.') + '</div><div>' +
     why('Small, regular checks show who needs re-teaching before the domain assessment.') + TRIED + '</div></div>' +
     find(3, 'Find it race. On your printed strand assessment: find the first Grade 2 question. What is its number?', 'RACE · 2 MIN'), 'p3')

# ------------------------------------------------------------------------------------------------ part 4
PARTS = [('Warm-up', '#D9731A', 'Review and the Check: "what do I already know?"'),
         ('I Do', '#1F5FA8', 'You show. Students watch, then write it with you.'),
         ('We Do', '#2E7D32', 'We solve together. Partners help.'),
         ('You Do', '#C0392B', 'Students work alone. ★ start, ★★ next, ★★★ challenge.'),
         ('Exit', '#4A4F5A', 'The last check. Every student, every day.')]
pb = ''.join(f'<div style="background:{c}">{n}<small>{d}</small></div>' for n, c, d in PARTS)
page(head('Part 4 · Lesson structure', 'Five parts, <i>every lesson</i>',
          'Every lesson in every grade has the same five parts, in the same order. Then the extras.') +
     truefalse(['Students do the You Do on their own.', 'Extra Practice is a part every student must do.', 'The Warm-up teaches the new idea.']) +
     f'<div class="partbarv">{pb}</div>' +
     shot('wb-player.png', (0, 0, 100, 15), [(1, 15.6, 9.0), (2, 73.9, 9.0), (3, 90.0, 7.5), (4, 85.0, 2.0), (5, 72.4, 2.0)]) +
     '<div class="cols"><div><div class="lab">What it is</div><p>The part bar shows the five parts with one dot for each slide. The printed student sheet has the same parts.</p>'
     '<div class="lab">How to use it</div><ol><li>Tap a part name to jump to it.</li><li>Teach in order. Do not skip the Exit.</li><li>The timer chip shows the minutes for each part.</li></ol>'
     '<table style="margin-top:4px"><tr><th>Grade</th><th>Warm</th><th>I</th><th>We</th><th>You</th><th>Exit</th></tr>'
     '<tr><td>PK4</td><td>4</td><td>5</td><td>7</td><td>6</td><td>3</td></tr><tr><td>K</td><td>5</td><td>6</td><td>8</td><td>8</td><td>3</td></tr>'
     '<tr><td>1-2</td><td>5</td><td>8</td><td>10</td><td>12</td><td>5</td></tr><tr><td>3-5</td><td>5</td><td>10</td><td>10</td><td>15</td><td>5</td></tr></table>'
     '<p class="cap">Minutes for each part (the player\'s plan; you can change it).</p></div><div><div class="lab">On the screen</div>' +
     onscreen([(1, 'Part bar', 'Warm-up, I Do, We Do, You Do, Exit.'),
               (2, 'Extra Practice', 'More problems for early finishers or another day.'),
               (3, 'Homework', 'Its own slides and a sheet to take home.'),
               (4, 'Resources', 'More resources: White Rose files, Twinkl, IXL, PD videos.'),
               (5, 'Timer chip', 'The part now, and its minutes.')]) +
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
     '<div class="lab">Spot it: tick what you see Tim do</div>'
     '<div class="check"><span></span><span></span><span class="mono">I DO</span><span class="mono">WE DO</span>'
     '<span>' + m('S') + '</span><span><b>Say</b> the teacher words</span><i></i><i></i>'
     '<span>' + m('A') + '</span><span><b>Ask</b> one question</span><i></i><i></i>'
     '<span>' + m('E') + '</span><span><b>Class echo</b> the sentence</span><i></i><i></i>'
     '<span>' + m('L') + '</span><span><b>Look for</b> the answer and the mistake</span><i></i><i></i></div>' +
     tip('On the screen the Guide shows the same words: Say, Ask, Look for. You do not need the paper while you teach.') +
     why('Short, same-every-time teacher talk keeps the math clear for English learners.') + TRIED + '</div></div>' +
     find(5, 'Find it race. On your printed teacher wording: find the first SAY line in the We Do. Read it to your partner. Write it here.', 'RACE · 2 MIN', nl=2) +
     '<div class="find" style="border-style:dashed"><div class="fh"><span class="m" style="background:var(--ink)">T</span><div class="ft"><b>Try it.</b> One pair at each table teaches the next We Do. One partner says, one partner asks. The table is the class.</div><div class="tag">PAIRS · 4 MIN</div></div></div>' +
     notes(3), 'p5')

# ------------------------------------------------------------------------------------------------ part 6
page(head('Part 6 · The player', 'The lesson player',
          'The page you teach from on the board. Every lesson in every grade looks the same.') +
     truefalse(['The Guide changes with every slide.', 'The Support tab is for students to read.', 'You can write on the slide with the pen.']) +
     shot('wb-player.png', (0, 0, 100, 100), [(1, 44.0, 10.6), (2, 4.3, 30.0), (3, 71.2, 13.0), (4, 81.5, 13.0), (5, 82.4, 3.6), (6, 47.0, 94.2), (7, 90.3, 86.8)]) +
     '<div class="cols"><div><div class="lab">What it is</div><p>The slide is big on the left. The Guide on the right tells you what to say for this problem.</p>'
     '<div class="lab">How to use it</div><ol><li>On Today, tap <b>Teach</b>.</li><li>Use <b>Next</b> (or the arrow key) to move one slide.</li><li>Read the Guide as you teach.</li><li>Tap <b>Show answer</b> (A) after students try.</li></ol>' + tip('Keep the Guide open. It changes with every slide.') + why('The same screen every day means less to learn and more time to teach.') + TRIED + '</div><div><div class="lab">On the screen</div>' +
     onscreen([(1, 'Part bar', 'One dot for each slide.'),
               (2, 'Pen rail', 'Pointer, pen, Magic pen, board, zoom, undo. Slides or PDF.'),
               (3, 'Guide', 'Best tools, then Say, Ask, Look for.'),
               (4, 'Support', 'Concrete/visual, ELL, Tier 2-3, No writing access.'),
               (5, 'Resources and Print', 'More files. Sheets and teacher wording.'),
               (6, 'Lesson map', 'Every lesson in the unit. The ring is this lesson.'),
               (7, 'Bottom bar', 'Back, Next, Clear, Show answer, More.')]) + '</div></div>' +
     find(6, 'Find it race. In your own lesson: find the lesson timer. How many minutes is one lesson?', 'RACE · 2 MIN'), 'p6')

# ------------------------------------------------------------------------------------------------ part 7 (two pages)
def tool(n, name, what, tryit, img):
    return (f'<div class="tool"><div>{img}</div><div><h3>{m(n)}{name}</h3><p>{what}</p>'
            f'<p class="try">Try it: {tryit}</p><div class="wl"></div><div class="tried" style="margin-top:5px"><i></i>Done</div></div></div>')
page(head('Part 7 · Tools', 'Six tools, <i>one try each</i>',
          'Tim shows a tool on the board. You try it in your own lesson. About 2 minutes each. There are many more features than we can show today: as you teach, experiment and try a new one each week.') +
     guess('With 3 groups, how long is each Stations timer round?', [('A', '10 minutes'), ('B', '15 minutes'), ('C', '20 minutes')]) +
     tool(1, 'Best tools', 'The 3 tools picked for this problem, at the top of the Guide. One tap opens the tool, already set up.',
          'open Best tool 1 on a We Do problem. What opened?',
          shot('wb-best.png', (0, 8, 100, 50), [(1, 69.5, 38.5)], boxes=[(71.3, 35.5, 23.0, 7.2)])) +
     tool(2, 'Steps (Show me)', 'Tap the <b>+</b> at the corner of a problem, then <b>Show me</b>. It walks the problem one step at a time. Easier, Same and Harder make a new problem.',
          'play Steps on a We Do problem. How many steps?',
          shot('wb-steps.png', (2, 12, 66, 62), [(2, 5.0, 66.0)])) +
     tool(3, 'Pen and Magic color', 'The pen writes on the slide. The Magic pen colors a part of a picture, a number, a box or a word with one tap.',
          'color one part of a picture with the Magic pen. Then undo.',
          shot('wb-magic.png', (0, 13, 70, 62), [(3, 3.6, 27.0)])) +
     notes(2), 'p7')
page(head('Part 7 · Tools', 'Six tools, <i>one try each</i>', 'Three more. The Tools guide sheet (page 18) lists the rest.') +
     tool(4, 'Class echo', 'You say the sentence. The class echoes it. The answers fill in with Show answer. It is Best tool 3 on many problems.',
          'say the class echo with your partner.',
          shot('wb-echo.png', (0, 20, 100, 72), [(4, 4.5, 81.0), (4, 74.0, 38.8)])) +
     tool(5, 'Support tab', 'Beside the Guide. Concrete/visual first, then ELL access, Tier 2-3 access and No writing access, for the problem on screen.',
          'what does Concrete say for this slide?',
          shot('wb-support.png', (52, 12, 48, 58), [(5, 80.5, 14.5)])) +
     tool(6, 'Stations timer', 'The clock at the top. 1, 2 or 3 groups rotate: lesson with the teacher, independent practice, small group with the IA.',
          'set 3 groups, 15 minutes each.',
          shot('wb-timer.png', (48, 0, 52, 62), [(6, 70.5, 4.0)])) +
     '<div class="find">' + '<div class="fh">' + m('+') + '<div class="ft"><b>Try it.</b> Find the <b>More</b> button on the bottom bar. Name two other tools you can pin to the toolbar.</div><div class="tag">PAIRS · 2 MIN</div></div>' + lines(1) + '</div>' +
     notes(2), 'p7b')

# ------------------------------------------------------------------------------------------------ part 8
page(head('Part 8 · Groups + Progress', 'Your class and <i>your groups</i>',
          'Set up your class once. Then the site opens on the right lessons for you.') +
     guess('Where does the Progress page save your groups?', [('A', 'on this computer'), ('B', 'in Ma3loomat'), ('C', 'on paper')]) +
     '<h2><span class="sq">A</span>Today: My class</h2>' +
     '<div style="display:grid;grid-template-columns:74mm 1fr;gap:13px">' + shot('wb-myclass.png', (68, 0, 32, 100), [(1, 69.8, 27.5), (2, 69.8, 42.6), (3, 69.8, 58.2), (4, 69.8, 75.2), (5, 93.0, 96.3)]) +
     '<div>' + onscreen([(1, 'Grades I teach', 'Tap every grade you teach.'),
                         (2, 'Pacing', 'Standard, Priority or Essential for your class.'),
                         (3, 'Intervention pathway', 'The strand and starting rung of an intervention group.'),
                         (4, 'I teach', 'Grade level, Grade level with an intervention group, or Intervention only.'),
                         (5, 'Done', 'Saved as you go.')]) +
     '<p>Below: <b>Groups in my class</b> (ELL, Tier 2-3) shows those support lines in the Guide. <b>Another device</b> gives a link with the same set-up.</p>' + tip('Open it from Today: tap <b>change</b> at the top right.') + '</div></div>'
     '<h2 style="margin-top:6px"><span class="sq">B</span>The Progress page <span style="font:600 10px JetBrains Mono;letter-spacing:.12em;color:var(--blue);background:var(--blue-t);border-radius:5px;padding:2px 7px">COMING SOON</span></h2>' +
     '<div style="display:grid;grid-template-columns:1.25fr 1fr;gap:12px">' + shot('wb-progress-design.png', (0, 0, 100, 60), [(6, 3.0, 11.5), (7, 49.0, 22.0), (8, 95.0, 4.5)]) +
     '<div>' + onscreen([(6, 'One card for each group', 'Its pathway, pace and domain or strand.'),
                         (7, 'This week', 'Teach and Mark taught for each lesson.'),
                         (8, 'My groups', 'Name your groups and pick their pathway.')]) +
     '<p class="cap">The final design. It works in your browser only.</p>' + TRIED + '</div></div>' +
     find(7, 'Find it race. On the Progress page: find the Teach button for your group\'s next lesson. Where is it? (Not open yet? Point to it in the picture.)', 'RACE · 2 MIN'), 'p8')

# ------------------------------------------------------------------------------------------------ part 9
page(head('Part 9 · Feedback + close', 'Tell us <i>what to fix</i>',
          'This is a pilot: expect errors and problems. Feedback buttons are everywhere, and the curriculum grows with your notes. Every pair sends one real note today.') +
     truefalse(['Feedback needs your name.', 'You can send feedback about one problem.', 'You can only send feedback from the home page.']) +
     '<div style="display:grid;grid-template-columns:92mm 1fr;gap:13px"><div>' + shot('wb-feedback.png', (31, 9, 38, 82), [(1, 32.2, 17.0), (2, 32.2, 22.2), (3, 32.2, 37.6), (4, 32.2, 55.5), (5, 67.6, 84.0)]) + '</div><div>' +
     '<div class="lab" style="margin-top:0">On the screen</div>' +
     onscreen([(1, 'Feedback on', 'This problem, This slide, or General.'),
               (2, 'Where', 'The grade, lesson, slide and problem fill in by themselves.'),
               (3, 'What kind?', 'Too hard, Too easy, Wrong answer, Confusing wording, Picture, Layout, Love it.'),
               (4, 'Your note', 'Say what should change. Be specific.'),
               (5, 'Send', 'It goes to the site team.')]) +
     '<div class="lab">Where to find it</div><p>In a lesson: the speech bubble at the corner of a problem, or More, then Feedback (key K). On other pages: <b>Feedback</b> at the bottom right.</p>' +
     tip('No internet? The note waits on your device and sends later.') + why('You see the lesson with real students. We fix what you tell us.') + TRIED + '</div></div>' +
     find(8, 'Send one real feedback note from your own lesson. Every pair sends one. What did you send?', 'PAIRS · 3 MIN', nl=2) +
     '<div class="find" style="border-style:dashed"><div class="fh"><span class="m" style="background:var(--ink)">T</span><div class="ft"><b>Turn and talk.</b> What will you and your IA do before your first lesson this week?</div><div class="tag">PAIRS · 2 MIN</div></div>' + lines(2) + '</div>' +
     notes(3), 'p9')

# ------------------------------------------------------------------------------------------------ guide sheets
def gpage(gid, title, sub, body):
    page(f'<div class="guide"><span class="kick">Guide sheet</span></div><h1 style="margin-top:6px">{title}</h1><p class="sub">{sub}</p><hr class="rule">' + body, gid, 'gsheet')

gpage('guide-pathways', 'Pathways', 'Two pathways. Every student is on one of them. You decide, with the strand assessment and your class.',
      '<div class="gsec"><h3>' + m('A') + 'Grade level pathway</h3><p>Your grade\'s lessons, domain by domain, on the school calendar. Three paces:</p>'
      '<table><tr><th>Pace</th><th>New lessons</th><th>For</th></tr>'
      '<tr><td><b>Standard</b></td><td>about 4 a week</td><td>Every lesson. Students working at grade level.</td></tr>'
      '<tr><td><b>Priority</b></td><td>about 3 a week</td><td>Keeps the key standards. The other days are support blocks.</td></tr>'
      '<tr><td><b>Essential</b></td><td>about 2 a week</td><td>Fewest new steps, more practice.</td></tr></table>'
      '<p style="margin-top:4px">All three finish each domain together. A class or group can move up toward Standard when secure, or down when struggling, in any week.</p>'
      '<p><b>Where:</b> a grade page, Lessons tab, open a domain: the Standard, Priority and Essential pacing tabs.</p></div>'
      '<div class="gsec"><h3>' + m('B') + 'Intervention pathway</h3><ul>'
      '<li><b>8 strands:</b> Counting and Place Value, Addition and Subtraction, Multiplication and Division, Fractions, Decimals and Percentages, Measurement, Geometry, Statistics and Data, Operations and Algebra.</li>'
      '<li>Each strand is a <b>ladder</b>: one rung for each grade, PK4 to Grade 5.</li>'
      '<li><b>Start:</b> the strand assessment (Strand placement test, Form A or B) shows the grade where each student starts.</li>'
      '<li><b>Each rung:</b> step check Before on the first day, a weekly quiz on review days, After on the last day.</li>'
      '<li><b>End:</b> the group ends when that topic ends in the grade calendar.</li></ul>'
      '<p><b>Where:</b> Intervention pathway at the top of any page. Pick a strand to see its ladder.</p></div>'
      '<div class="gsec" style="background:#F6F8FC;border-color:var(--blue)"><h3>' + m('!') + 'How to decide</h3><ol>'
      '<li><b>Whole group first.</b> It is preferred where possible: more teaching time for each student.</li>'
      '<li>Look at the strand assessment results <b>and</b> your class dynamics together.</li>'
      '<li>The site makes recommendations. <b>You decide</b> (teacher judgement).</li>'
      '<li>Start a new group <b>only if</b> students are low <b>and</b> cannot access the curriculum at that pathway level.</li>'
      '<li>Language is not a math gap: English learners use the ELL supports in the whole group.</li></ol></div>'
      '<div class="gsec"><h3>' + m('C') + 'Set it on the site</h3><p>Today, tap <b>change</b> to open My class. Pick your pacing. Under Intervention pathway pick the strand and the starting rung of your group. Under I teach pick Grade level, Grade level with an intervention group, or Intervention only.</p></div>')

gpage('guide-assessments', 'Assessments', 'What to give, when, and where to find it. Every assessment has Print and Key on the site.',
      '<table><tr><th>Assessment</th><th>When</th><th>What it tells you</th></tr>'
      '<tr><td><b>Strand assessment</b><br><span class="cap">site name: Strand placement test, Form A / B</span></td><td>Day 1 of each domain; optional again after the domain exam. Every student in a grade at the same time.</td><td>The grade where each student starts. PK4 to Grade 5 on one paper, 3 questions for each grade. Read any question aloud.</td></tr>'
      '<tr><td><b>Domain assessment</b><br><span class="cap">CCSS domain pre / post</span></td><td>Day 1 of a domain (pre). End of the domain (post).</td><td>What the class knows before, and what it learned. Domain exams count for the semester report.</td></tr>'
      '<tr><td><b>Unit assessment</b><br><span class="cap">pre and post</span></td><td>Unit\'s first day (day 2 if the domain assessment is day 1). Post on the unit\'s last day.</td><td>Who needs re-teaching. The version matches the pace: Standard, Priority or Essential.</td></tr>'
      '<tr><td><b>Weekly quiz</b></td><td>End of each week.</td><td>About 5 questions. You read every question. Quick check of the week.</td></tr>'
      '<tr><td><b>Rung assessment</b><br><span class="cap">step check, intervention</span></td><td>Before: first day of a rung. After A: last day. After B: only for students who missed After A.</td><td>If an intervention student is ready for the next rung.</td></tr></table>'
      '<div class="cols"><div class="gsec"><h3>' + m(1) + 'Where to find them</h3><ul><li><b>Today:</b> Assessments this week, with Print, Key and Mark given.</li><li><b>Grade page, Lessons tab:</b> each one sits in its week, in teaching order.</li><li><b>Grade page, Assessments tab:</b> the domain exams.</li><li><b>Intervention pathway:</b> the strand ladder, with the Strand placement test and step checks.</li></ul></div>'
      '<div class="gsec"><h3>' + m(2) + 'Giving one</h3><ol><li>Print it (Print). Print the Key for you.</li><li>Read questions aloud when the paper says so.</li><li>Mark it with the Key.</li><li>Press <b>Mark given</b> on Today.</li><li>Use the results to plan groups and re-teaching.</li></ol></div></div>'
      '<div class="thumbs" style="grid-template-columns:repeat(5,1fr)">' +
      ''.join(f'<figure><img src="../img/{f}" alt=""><figcaption><b>{t}</b></figcaption></figure>' for f, t in
              [('wb-as-strand.png', 'Strand'), ('wb-as-domain.png', 'Domain'), ('wb-as-unit.png', 'Unit'), ('wb-as-quiz.png', 'Weekly quiz'), ('wb-as-rung.png', 'Rung')]) + '</div>' +
      tip('Use "assessment" with students and families. Results help us teach; they are not a grade on the student.'))

gpage('guide-lesson', 'Lesson structure', 'Every lesson, every grade: the same five parts in the same order, then the extras.',
      f'<div class="partbarv">{pb}</div>'
      '<table style="margin-top:6px"><tr><th>Part</th><th>Who does the math</th><th>The student sheet</th></tr>'
      '<tr><td><b style="color:#D9731A">Warm-up</b></td><td>Students, quickly. Then the Check.</td><td>Warm-up 1 to 4. "Check: what do I already know?"</td></tr>'
      '<tr><td><b style="color:#1F5FA8">I Do</b></td><td>You show and think aloud.</td><td>Key words, the Rule, "Say it". "Watch. Then write it with me."</td></tr>'
      '<tr><td><b style="color:#2E7D32">We Do</b></td><td>Together. Partners help.</td><td>"Work with your partner."</td></tr>'
      '<tr><td><b style="color:#C0392B">You Do</b></td><td>Students alone. You and the IA walk around.</td><td>★ start here, ★★ next, ★★★ challenge.</td></tr>'
      '<tr><td><b style="color:#4A4F5A">Exit</b></td><td>Every student, every day.</td><td>The exit ticket, last page.</td></tr></table>'
      '<div class="cols"><div class="gsec"><h3>' + m(1) + 'Minutes for each part</h3><table><tr><th>Grade</th><th>Warm</th><th>I</th><th>We</th><th>You</th><th>Exit</th><th>All</th></tr>'
      '<tr><td>PK4</td><td>4</td><td>5</td><td>7</td><td>6</td><td>3</td><td>25</td></tr><tr><td>K</td><td>5</td><td>6</td><td>8</td><td>8</td><td>3</td><td>30</td></tr>'
      '<tr><td>1-2</td><td>5</td><td>8</td><td>10</td><td>12</td><td>5</td><td>40</td></tr><tr><td>3-5</td><td>5</td><td>10</td><td>10</td><td>15</td><td>5</td><td>45</td></tr></table>'
      '<p class="cap">The player\'s plan. Tap the timer chip to pause or change it.</p></div>'
      '<div class="gsec"><h3>' + m(2) + 'The extras</h3><ul><li><b>Extra Practice:</b> more problems for early finishers or another day. Last part on the part bar.</li><li><b>Homework:</b> its own slides, and a sheet to take home.</li><li><b>More resources:</b> White Rose files, pre-teach for the IA, Twinkl, MW4K, IXL, PD videos (Resources button).</li></ul></div></div>'
      '<div class="gsec"><h3>' + m(3) + 'Printing</h3><p><b>Today:</b> Print today\'s pack (warm-up, sheet, exit ticket, homework) or this week\'s pack. <b>In the player:</b> Print, For students (student sheet, cards and manipulatives) or For the teacher (teacher wording, materials list). Print what is ticked opens one document.</p></div>' +
      tip('Do not skip the Exit. If time is short, cut You Do problems, not the Exit.'))

gpage('guide-player', 'The player', 'The screen you teach from. Every button, by place.',
      shot('wb-player.png', (0, 0, 100, 100), [(1, 33.5, 3.6), (2, 31.0, 10.6), (3, 4.3, 30.0), (4, 76.0, 13.0), (5, 72.3, 92.0), (6, 47.0, 94.2)], w='100%') +
      '<div class="cols"><div>'
      '<div class="gsec"><h3>' + m(1) + 'Top bar</h3><p>Back · lesson title · Stations timer · lesson timer chip (Pause and Plan) · Resources · Print (Shift P).</p></div>'
      '<div class="gsec"><h3>' + m(2) + 'Part bar</h3><p>Warm-up, I Do, We Do, You Do, Exit, Extra Practice. One dot for each slide. Homework on the right. Tap a name to jump.</p></div>'
      '<div class="gsec"><h3>' + m(3) + 'Pen rail (left)</h3><p>Pointer (Esc) · Pen (P) · Magic pen (M) · Board · Zoom in, out · Focus · Undo, Redo · <b>Slides</b> or <b>PDF</b> (S: the student sheet, with the same pens) · Full screen.</p></div></div><div>'
      '<div class="gsec"><h3>' + m(4) + 'Guide and Support</h3><p><b>Guide:</b> Best tools, Materials, Teach it (This problem, Point, Say, Ask, Steps, Look for, Watch for, Class echo). <b>Support:</b> Concrete/visual, ELL access, Tier 2-3 access, No writing access. <b>Aa</b> text size. Fold the panel with the arrow.</p></div>'
      '<div class="gsec"><h3>' + m(5) + 'Bottom bar</h3><p>Back (←) · Next (→) · Clear · Show answer (A) · <b>More</b>: highlighter, colors, Magic answer, Extra Practice, No writing access, Tools, Stations timer, Class echo always on, Print, Settings, Feedback. Pin any button to the toolbar.</p></div>'
      '<div class="gsec"><h3>' + m(6) + 'Lesson map</h3><p>Every lesson in the unit, and the units around it. The big ring is this lesson. Diamonds are assessments.</p></div></div></div>' +
      tip('There is more than this sheet shows. Experiment as you teach. Feedback: key K, or the speech bubble at the corner of any problem.'))

gpage('guide-tools', 'Tools', 'The six tools from today, and the rest. All tools are set up for the problem on screen.',
      '<table><tr><th></th><th>Tool</th><th>Where</th><th>What it does</th></tr>' +
      ''.join(f'<tr><td>{m(n)}</td><td><b>{t}</b></td><td>{w}</td><td>{d}</td></tr>' for n, t, w, d in [
          (1, 'Best tools', 'Top of the Guide', 'The 3 best tools for this problem. One tap opens it, set up.'),
          (2, 'Steps (Show me)', '+ at a problem\'s corner', 'The problem one step at a time. See all steps at the end.'),
          (3, 'Pen and Magic color', 'Pen rail', 'Write on the slide. Tap a part of a picture, number, box or word to color it.'),
          (4, 'Class echo', 'Best tools, or More', 'The sentence the class says back. Answers fill in with Show answer.'),
          (5, 'Support tab', 'Beside the Guide', 'Concrete/visual, ELL, Tier 2-3, No writing access, for this problem.'),
          (6, 'Stations timer', 'Clock in the top bar', '1, 2 or 3 groups, 1 to 45 minutes (15 by default). Sound and Repeat.')]) + '</table>'
      '<div class="lab" style="margin-top:10px">And the rest</div><table>' +
      ''.join(f'<tr><td><b>{t}</b></td><td>{d}</td></tr>' for t, d in [
          ('Easier, Same, Harder', 'In the + menu of a problem: a new problem a step easier, the same kind with new numbers, or a step harder.'),
          ('Practice page', 'In the + menu: 8 problems like this one, easy to hard, with a key, to print.'),
          ('Show answer / Magic answer', 'Show answer (A) shows the answer on screen. Magic answer reveals one answer box with a tap.'),
          ('Board', 'A blank whiteboard with the same pens (pen rail).'),
          ('Highlighter and eraser', 'In More, under Writing (H and E).'),
          ('Zoom and Focus', 'Pen rail. Focus zooms to the problem; tap again for the whole slide.'),
          ('All tools', 'Every tool for this problem: rulers, number lines, ten frames, counters and more.'),
          ('No writing access', 'In More. Answer cards and the no-pencil way to answer.'),
          ('"I can" line', 'In More. The lesson goal under the slide title.'),
          ('Text size (Aa)', 'Makes the Guide and Support text bigger or smaller.'),
          ('PDF view', 'Pen rail, PDF (S): the student sheet in the player, with the same pens.'),
          ('Resources', 'Top bar: White Rose files, Twinkl, MW4K, IXL, PD videos, standards.')]) + '</table>' +
      tip('Rest the pointer on any button for a short explanation. Pin the tools you use most from More.'))

gpage('guide-groups', 'Groups + Progress', 'Set up your class once. Groups follow Tim\'s rule: whole group first.',
      '<div class="gsec"><h3>' + m(1) + 'My class, step by step</h3><ol>'
      '<li>On Today, tap <b>change</b> (top right). My class opens.</li><li><b>Your name</b> and <b>Grades I teach</b>.</li>'
      '<li><b>Grade level pathway: pacing</b>: Standard, Priority or Essential.</li>'
      '<li><b>Intervention pathway</b>: only if you have an intervention group. Pick the strand and the rung it starts on.</li>'
      '<li><b>I teach</b>: Grade level, Grade level with an intervention group, or Intervention only.</li>'
      '<li><b>Groups in my class</b>: ELL and Tier 2-3. The Guide then shows those support lines.</li>'
      '<li><b>Assessments included</b>: what Today and This week list.</li><li><b>Another device</b>: copy the link to use the same set-up on another computer.</li></ol>'
      '<p>Everything is saved on this device as you go. No student data.</p></div>'
      '<div class="gsec" style="background:#F6F8FC;border-color:var(--blue)"><h3>' + m('!') + 'Before you make a group</h3><ul>'
      '<li>Whole-group learning is preferred where possible.</li><li>Weigh strand assessment results with your class dynamics.</li>'
      '<li>The site recommends. You decide.</li><li>A new group only if students are low <b>and</b> cannot access the curriculum at that pathway level.</li></ul></div>'
      '<div class="gsec"><h3>' + m(2) + 'Stations with your IA</h3><p>Stations timer (top bar, or Stations on Today): with 3 groups, each round is 15 minutes. Lesson with the teacher, independent practice, small group with the instructional assistant.</p></div>'
      '<div class="gsec"><h3>' + m(3) + 'The Progress page <span style="font:600 9.5px JetBrains Mono;letter-spacing:.12em;color:var(--blue);background:var(--blue-t);border-radius:5px;padding:2px 6px">COMING SOON</span></h3>'
      '<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">' + shot('wb-progress-design.png', (0, 0, 100, 60)) +
      '<ul><li>Opens from <b>My Teaching</b>. Works in your browser only.</li><li>One card for each group: its pathway, pace, and domain or strand.</li>'
      '<li>This week: <b>Teach</b> and <b>Mark taught</b> for each lesson.</li><li>Lessons to the end of the domain, and the calendar.</li>'
      '<li>Assessment days that do not move. A strand ends when that topic ends in the calendar.</li></ul></div></div>')

gpage('guide-run', 'Running groups', 'Whole class first. When you do need groups, the Short lesson sets them up for you.',
      '<div class="gsec" style="border-color:#2E7D32;background:#F3F8F1"><h3>' + m(1) + 'Whole class (preferred)</h3><p>The full lesson, everyone together. More teaching time for every student. '
      'The IA sits with students who need it and uses Concrete tools and the Support tab. Start a group only when students are low <b>and</b> cannot access the curriculum at that pathway level.</p></div>'
      '<div class="cols" style="margin-top:0"><div class="gsec"><h3>' + m(2) + 'Two groups, about 20 minutes each</h3><ul>'
      '<li>One after the other (one adult), or side by side and swap.</li><li><b>Teacher:</b> Teach at the board (Learn, I Do, We Do, You Do 1, Exit).</li>'
      '<li><b>IA:</b> Review at a table, from the folded pages.</li><li>Option D (Teach + Practice): best one after the other, so no group practices before it is taught.</li></ul></div>'
      '<div class="gsec"><h3>' + m(3) + 'Three groups, 15 minutes each</h3><table><tr><th>Group</th><th>Who</th><th>What</th></tr>'
      '<tr><td><b style="color:#D9731A">Review</b></td><td>IA</td><td>Folded pages at a table: warm-up, yesterday\'s practice.</td></tr>'
      '<tr><td><b style="color:#1F5FA8">Teach</b></td><td>Teacher</td><td>9 slides at the board.</td></tr>'
      '<tr><td><b style="color:#2E7D32">Practice</b></td><td>On their own</td><td>The practice sheet. Nothing new: Get it, Answer, Check.</td></tr></table>'
      '<p style="margin-top:4px">The <b>Stations timer</b> runs the rounds: 3 groups, 15 minutes, Repeat on.</p></div></div>'
      '<div class="cols" style="margin-top:0"><div class="gsec"><h3>' + m(4) + 'Set it up</h3><ol>'
      '<li>In the lesson: <b>Lesson</b> menu, then <b>Short lesson</b>.</li><li>Pick 2 or 3 groups.</li><li>Pick what Review does (right).</li>'
      '<li><b>Print</b>: one student packet, one adult set with the folded pages.</li><li>Start the Stations timer.</li></ol></div>'
      '<div class="gsec"><h3>' + m(5) + 'What Review does</h3><ul>'
      '<li><b>A Review + Teach</b> (default): warm-up, then yesterday\'s practice.</li><li><b>B Get ready + Teach:</b> warm-up, Check slides, problems from 2 grades below.</li>'
      '<li><b>C Mixed:</b> a bit of both.</li><li><b>D Teach + Practice:</b> teach first, then practice today\'s lesson.</li><li><b>My setup:</b> tick each part yourself and save it.</li></ul></div></div>' +
      tip('What you do not reach goes home as homework and comes back in tomorrow\'s Review. Only what was taught goes home.'))

gpage('guide-teach', 'How to teach', 'Each part of the lesson: what the teacher does, what the IA does, and what to use in the Guide.',
      '<table><tr><th>Part</th><th>Teacher</th><th>Instructional assistant</th><th>In the Guide</th></tr>'
      '<tr><td><b style="color:#D9731A">Warm-up</b></td><td>Students start at once. Then the Check: what do I already know?</td><td>Sits with students who need a start. Notes who gets the Check wrong.</td><td>Show answer (A) after they try.</td></tr>'
      '<tr><td><b style="color:#1F5FA8">I Do</b></td><td>You show and think aloud. Use the SAY words. Students watch.</td><td>Sits by students who need it. Builds the same model with Concrete tools.</td><td>Point · Say · Teacher words · Best tools</td></tr>'
      '<tr><td><b style="color:#2E7D32">We Do</b></td><td>Together. Ask the ASK line. Partners help each other.</td><td>Checks partners. Listens for the Watch for mistake.</td><td>Ask · Look for · Watch for · Class echo</td></tr>'
      '<tr><td><b style="color:#C0392B">You Do</b></td><td>Students work alone: ★ start, ★★ next, ★★★ challenge. Walk around.</td><td>Walks the other side, or runs a group with the Stations timer.</td><td>Support tab: ELL, Tier 2-3, Concrete/visual, No writing access</td></tr>'
      '<tr><td><b style="color:#4A4F5A">Exit</b></td><td>Every student, every day. Never cut it.</td><td>Collects the exit tickets. Sorts: got it, nearly, not yet.</td><td>Use the sort to plan tomorrow.</td></tr></table>'
      '<div class="cols"><div class="gsec"><h3>' + m(1) + 'Teacher talk</h3><ul>'
      '<li><b>Say:</b> your words. Short and the same every time.</li><li><b>Ask:</b> one question. Wait. Then a partner answers.</li>'
      '<li><b>Class echo:</b> you say a short line, the class says it back.</li><li><b>Look for / Watch for:</b> the right answer, and the common mistake with what to say.</li></ul></div>'
      '<div class="gsec"><h3>' + m(2) + 'Watch, spot it, try it</h3><ul>'
      '<li>Before a new lesson, read the teacher wording once (Print, For the teacher).</li>'
      '<li>Teach from the screen: the Guide shows the same words.</li>'
      '<li>Plan with your IA: who sits where, who runs which group.</li>'
      '<li>Short on time? Cut You Do problems, never the Exit.</li></ul></div></div>' +
      tip('ELL and SPED: fewer words, the same words, and a picture or a tool for every idea.'))

gpage('guide-start', 'Getting started + feedback', 'Get to the site, set up once, teach today. Tell us what to fix.',
      '<div class="cols" style="margin-top:0"><div class="gsec"><h3>' + m(1) + 'Get to the site</h3><ol>'
      '<li>Sign in to your school Google account.</li><li>Open Ma3loomat: <b>sites.google.com/edi.qfschools.qa/ma3loomat/elementary</b></li>'
      '<li>Top menu: <b>Elementary</b>, then <b>Elementary Math</b>.</li></ol></div>'
      '<div class="gsec"><h3>' + m(2) + 'Set up once</h3><ol>'
      '<li>Type your name. Tap the grades you teach. No password.</li><li>Your set-up stays on this computer. No student data on the site.</li>'
      '<li>Use the same computer each day.</li></ol></div></div>'
      '<div class="cols"><div class="gsec"><h3>' + m(3) + 'Teach today</h3><ol>'
      '<li><b>Today</b> shows this week\'s lessons.</li><li>Tap <b>Teach</b> to open the lesson in the player.</li>'
      '<li><b>Print today\'s pack</b>: warm-up, sheet, exit ticket and homework in one PDF.</li><li><b>F</b> or the full screen button for the board.</li></ol></div>'
      '<div class="gsec"><h3>' + m(4) + 'Feedback</h3><ul>'
      '<li><b>On a problem:</b> the speech bubble at its corner.</li><li><b>In a lesson:</b> More, then Feedback (key K).</li>'
      '<li><b>On any other page:</b> Feedback, bottom right.</li><li>Your name is optional. Be specific: what should change?</li></ul></div></div>'
      '<div class="gsec"><h3>' + m(5) + 'This is a pilot</h3><p>Expect errors and problems. Every note helps: the curriculum grows with your feedback. '
      'The player has many more features than we showed today, so experiment as you teach: try one new button each week.</p></div>' +
      tip('Keep this sheet by your computer for the first weeks.'))

# ------------------------------------------------------------------------------------------------ answers
FA = [('PK4', 'No PK4 lesson on the Week 15 calendar. Use the K lesson today: Sort objects.'),
      ('K', 'Place Value within 10: Sort objects (a review lesson)'), ('Grade 1', 'Length and Height: Measure length using objects'),
      ('Grade 2', 'Length and Perimeter: Measure and estimate in inches and feet'),
      ('Grade 3', 'Fractions: Understand the denominators of unit fractions'), ('Grade 4', 'Fractions B: Use fractions as operators'),
      ('Grade 5', 'Fractions B: Divide a whole number by a unit fraction')]
page(head('Answers', 'Answers', 'Try first, then check. Ask Tim about anything that does not match your screen.') +
     '<div class="ans"><div class="cols" style="margin-top:0"><div>'
     '<h3>' + m('?') + 'Guess first and True or false</h3><table>'
     '<tr><td><b>1</b></td><td>Open questions: no right answers.</td></tr>'
     '<tr><td><b>2</b></td><td>B: 8 strands</td></tr>'
     '<tr><td><b>3</b></td><td>B: about 5 questions, about 8 minutes. Questions 1 to 3: this week. 4 and 5: review.</td></tr>'
     '<tr><td><b>4</b></td><td>A True · B False: an extra, after the Exit · C False: the Warm-up reviews; the I Do teaches the new idea</td></tr>'
     '<tr><td><b>5</b></td><td>A: the teacher. Students say the line in quotes back. ASK: the teacher asks it.</td></tr>'
     '<tr><td><b>6</b></td><td>A True · B False: it is for you (concrete, ELL, Tier 2-3, no writing access) · C True</td></tr>'
     '<tr><td><b>7</b></td><td>B: 15 minutes (2 groups: about 22)</td></tr>'
     '<tr><td><b>8</b></td><td>A: in this browser, on this computer. Use the same computer each day.</td></tr>'
     '<tr><td><b>9</b></td><td>A False: your name is optional · B True · C False: it is on the site pages and in every lesson</td></tr></table>'
     '<h3>' + m('S') + 'Sort the students (Part 2)</h3><table>'
     '<tr><td><b>Amal</b></td><td>Whole group, Standard.</td></tr>'
     '<tr><td><b>Yousef</b></td><td>Whole group. Use ELL access and the Support tab. Language is not a math gap.</td></tr>'
     '<tr><td><b>Noor</b></td><td>Intervention group: Fractions strand, from the Grade 3 rung. She is low and cannot access Grade 5 fractions.</td></tr>'
     '<tr><td><b>Hamad</b></td><td>Keep in whole group, with Tier 2-3 access and the IA. Priority only if the whole class needs more time.</td></tr></table>'
     '<p class="cap">These are recommendations. Your judgement and your class decide.</p>'
     '</div><div><h3>' + m(1) + 'Find it race: this week\'s unit and first lesson</h3><table>' +
     ''.join(f'<tr><td style="white-space:nowrap"><b>{g}</b></td><td>{t}</td></tr>' for g, t in FA) + '</table>'
     '<h3>' + m(2) + 'to ' + m(8) + ' Find it</h3><table>'
     '<tr><td><b>2</b></td><td>61 critical lessons (128 in the full chain). The critical lessons are the shortest way up the strand.</td></tr>'
     '<tr><td><b>3</b></td><td>Question 10. PK4 1-3, K 4-6, Grade 1 7-9, Grade 2 10-12, Grade 3 13-15, Grade 4 16-18, Grade 5 19-21.</td></tr>'
     '<tr><td><b>4</b></td><td>The first problem after the green We Do bar ("Work with your partner"). The Check is on page 1 after the Warm-up. The Exit ticket is on the last page (page 5).</td></tr>'
     '<tr><td><b>5</b></td><td>We Do 2: "2 parts: halves. 3 parts: thirds. 4 parts: fourths." Every lesson puts SAY in the same place.</td></tr>'
     '<tr><td><b>6</b></td><td>PK4 25 minutes, K 30, Grades 1-2 40, Grades 3-5 45. The timer also shows the part you are on.</td></tr>'
     '<tr><td><b>+</b></td><td>More: highlighter, Magic answer, Extra Practice, No writing access, Tools, Stations timer, Class echo always on, "I can" line, Print, Feedback.</td></tr>'
     '<tr><td><b>7</b></td><td>Under Today\'s lessons: the black Teach button.</td></tr>'
     '<tr><td><b>8</b></td><td>Your own note. Site pages: Feedback, bottom right. In a lesson: the speech bubble on the problem.</td></tr></table>'
     '</div></div></div>', 'answers')

# ------------------------------------------------------------------------------------------------ exit ticket
page('<div class="kick">Last page · tear off · hand in at the door</div><h1>Exit ticket</h1>'
     '<div class="cols" style="grid-template-columns:2fr 1fr;margin:0 0 6px"><div style="display:flex;gap:10px"><div class="wl" style="flex:2;margin:0"></div></div><div></div></div>'
     '<p class="cap" style="margin:-2px 0 10px">Name · grades you teach · teacher or IA (optional)</p>'
     '<div style="display:flex;gap:10px;align-items:flex-start;margin:6px 0">' + m(1).replace('class="m"', 'class="m" style="width:32px;height:32px;font-size:16px"') + '<div style="flex:1"><b style="font-size:16px">One thing I will do this week:</b>' + lines(3).replace('margin-left:35px', '') .replace('class="wl"', 'class="wl" style="margin-left:0;height:28px"') + '</div></div>'
     '<div style="display:flex;gap:10px;align-items:flex-start;margin:14px 0 6px">' + m(2).replace('class="m"', 'class="m" style="width:32px;height:32px;font-size:16px"') + '<div style="flex:1"><b style="font-size:16px">One question I still have:</b>' + lines(3).replace('class="wl"', 'class="wl" style="margin-left:0;height:28px"') + '</div></div>'
     '<div style="display:flex;gap:10px;align-items:flex-start;margin:14px 0 6px">' + m(3).replace('class="m"', 'class="m" style="width:32px;height:32px;font-size:16px"') + '<div style="flex:1"><b style="font-size:16px">How ready do I feel to teach my first lesson?</b>'
     '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:10px">' +
     ''.join(f'<div style="border:2px solid var(--ink);border-radius:10px;padding:12px 6px;text-align:center;font:600 15px Archivo"><span style="font:700 22px Fraunces;display:block">{n}</span>{t}</div>' for n, t in [(1, 'Not yet'), (2, 'A little'), (3, 'Mostly'), (4, 'Ready')]) +
     '</div></div></div>'
     '<div class="msg" style="margin-top:18px;background:var(--blue-t);color:var(--ink)"><b style="color:var(--blue);font-size:15px">Next step, before your first lesson:</b><br>'
     '<span style="font-size:15px">With your IA, open your first lesson on the site. Play the I Do once. Set up your groups.</span></div>'
     '<div class="tried" style="margin-top:12px;font-size:14px"><i></i>Done with my IA on: ________________</div>'
     '<div style="margin-top:auto;text-align:center;font:400 italic 22px Fraunces;color:var(--blue)">Thank you. Have a great first week.</div>', 'exit')

# ------------------------------------------------------------------------------------------------ write
out = ['<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Teaching Awsaj Math with the Awsaj site · Workbook · January 3</title>'
       '<link rel="stylesheet" href="workbook.css"></head><body>']
n = 0
for pid, cls, body, foot in PAGES:
    n += 1
    ft = (f'<div class="foot"><span><b>Awsaj Academy</b> · Math PD · January 3</span><span class="pn" data-pn="{n}">{n}</span></div>' if foot else '')
    out.append(f'<section class="page {cls}" id="{pid}" data-n="{n}">{body}{ft}</section>')
out.append('''<script>
// ?solo=<page id>: that page alone (the guide sheets print alone too); its page number becomes "Guide sheet"
const q=new URLSearchParams(location.search).get('solo');
if(q){document.body.classList.add('solo');const p=document.getElementById(q);if(p){p.classList.add('on');const pn=p.querySelector('.pn');if(pn)pn.textContent='Guide sheet';}}
</script></body></html>''')
open(os.path.join(HERE, 'workbook.html'), 'w').write('\n'.join(out))
print(n, 'pages')
