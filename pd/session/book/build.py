#!/usr/bin/env python3
"""The PD book for the one 45-minute session (30 Dec 2026): writes book.html. Then: node render.js -> book.pdf.
It follows the presentation in pd/session/deck: activities 0 to 8, one computer for each pair, grade teams at a table.
first-steps.json: the first assessment and the first lesson of each grade, read from the site's calendar for one day.
When the PD date changes, make it again (first_steps.js), then the pictures (capture.js), then this file and render.js.
The look and the helpers come from the older book (pd/jan3/workbook), which stays as it was."""
import os, json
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

def rq(req): return f'<span class="rq{" req" if req else ""}">{"Required" if req else "Suggested"}</span>'
PAGES = []
def page(pid, body, cls='', foot=True): PAGES.append((pid, cls, body, foot))
def P(n): return f'book-{n}.jpg'
FS = json.load(open(os.path.join(HERE, 'first-steps.json')))
MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
def nice(d):
    import datetime
    x = datetime.date.fromisoformat(d); return f'{x.strftime("%a")} {x.day} {MON[x.month - 1]}'

# page numbers named in the text (checked at the end)
PG = dict(a1=3, a2=4, a3=5, a4=6, a4b=7, a5=8, a6=9, a7=10, a8=11, pk=12, k=13, g1=14, g2=15, g3=16, g4=17, g5=18, iv=19,
          teach=20, player=21, groups=22, when=23, start=24, plan=25, notes=26, answers=27, exit=28)

def act(n, title, mins, sub):
    return (f'<div class="kick">Activity {n}</div><div class="act"><span class="n">{n}</span><h1>{title}</h1><span class="t">{mins} min</span></div>'
            f'<p class="sub" style="margin-top:6px;max-width:none">{sub}</p>')
def roles(d, g):
    return (f'<div class="two"><div class="role d"><b>Partner A · on the computer</b>{d}</div>'
            f'<div class="role g"><b>Partner B · with this book</b>{g}</div></div>')
def steps(items): return '<ul class="steps">' + ''.join(f'<li>{m(i + 1)}<span>{t}</span><i class="bxk"></i></li>' for i, t in enumerate(items)) + '</ul>'
def done(t): return f'<div class="done"><i></i><span><b>We are ready when:</b> {t}</span></div>'
def ln(*labs): return ''.join(f'<div class="ln"><span>{l}</span><i></i></div>' for l in labs)
def row(*labs): return '<div style="display:flex;gap:14px">' + ''.join(f'<div class="ln" style="flex:{f}"><span>{l}</span><i></i></div>' for l, f in labs) + '</div>'
def team(t): return f'<div class="find" style="border-style:dashed"><div class="fh"><span class="m" style="background:var(--ink)">T</span><div class="ft"><b>With your grade team.</b> {t}</div></div></div>'

# ---------------------------------------------------------------- cover
page('cover', '''<div class="kick">Elementary Math · Professional learning · 2026-27</div>
<h1>Ready to teach<br>Elementary Math<br><i>with the</i> site</h1>
<p class="lede">Your book for the 45-minute session, and for your first weeks. You leave with your groups made, your first assessment ready and your first lesson ready.</p>
<div class="sw"><span style="background:#F2C8A0"></span><span style="background:#F6C96A"></span><span style="background:#E86A5C"></span><span style="background:#9AB88B"></span><span style="background:#7A9AC2"></span><span style="background:#C291B8"></span><span style="background:#8B7FC0"></span></div>
<div class="fields" style="grid-template-columns:1fr 1fr"><div>MY NAME</div><div>MY PARTNER</div><div>GRADES WE TEACH</div><div>DATE</div></div>''', 'cover', foot=False)

# ---------------------------------------------------------------- today
AG = [(0, 'Welcome', 'Open the site', 3, 2), (1, 'Pathways', 'Sort 4 students', 6, PG['a1']), (2, 'Make your groups', '1 to 3 groups, on the site', 7, PG['a2']),
      (3, 'Your first assessment', 'Open it, check the key, set the day', 6, PG['a3']), (4, 'Your first lesson', 'Tool hunt, then teach a We Do', 11, PG['a4']),
      (5, 'Lesson and group options', 'Show or Print, practice, 2 or 3 groups', 4, PG['a5']), (6, 'Number Fluency', 'Run one drill with thumbs', 4, PG['a6']),
      (7, 'Help and feedback', 'Find help, send one real note', 2, PG['a7']), (8, 'Ready check', 'Tick list and exit ticket', 2, PG['a8'])]
assert sum(a[3] for a in AG) == 45
GP = [('PK4', 'pk', '#F2C8A0'), ('K', 'k', '#F6C96A'), ('1', 'g1', '#E86A5C'), ('2', 'g2', '#9AB88B'), ('3', 'g3', '#7A9AC2'), ('4', 'g4', '#C291B8'), ('5', 'g5', '#8B7FC0'), ('Intervention', 'iv', '#fff')]
page('today', '<div class="kick">Today · one session, 45 minutes</div><h1>Everything you make today is <i>real</i></h1>'
     '<p class="sub">Two people, one computer. Sit with your grade level team. Work on your own class, not on an example.</p><hr class="rule">'
     '<table><tr><th></th><th>Activity</th><th>What you do</th><th>Time</th><th>Page</th></tr>' +
     ''.join(f'<tr><td>{m(n)}</td><td><b>{t}</b></td><td>{d}</td><td class="mono">{mi} min</td><td class="mono">p. {pg}</td></tr>' for n, t, d, mi, pg in AG) + '</table>'
     '<div class="card2"><h2>' + m(0) + 'Welcome: open the site (3 min)</h2><div class="cols" style="margin-top:0"><div>' +
     steps(['Sign in to your school Google account.', 'Open Ma3loomat, Elementary:<br><b style="font-size:11.6px">sites.google.com/edi.qfschools.qa/<br>ma3loomat/elementary</b>', 'In the top menu open <b>Elementary</b>, then <b>Elementary Math</b>.', 'In a second tab, open the pair page. It has the links for your grade:<br><b style="font-size:11.6px">awsajmath.cultivatingthedigital.org<br>/pd/session/</b>']) +
     '</div><div>' + shotp(P('home-start'), (0, 0, 1600, 580), [(1, 290, 60), (2, 480, 60), (3, 1040, 60), (4, 1497, 95)]) +
     '<p class="cap" style="font-size:11.5px"><b>1</b> My Teaching <b>2</b> Assessments <b>3</b> Grades <b>4</b> Start: you use this in Activity 2</p></div></div></div>'
     '<div class="cols"><div><div class="lab">How pairs work</div>'
     '<p><b>Partner A</b> is on the computer. <b>Partner B</b> reads the steps in this book and writes. <b>Change over after every activity</b>, so you both use the site.</p>'
     '<p>Tick the box beside each step. Done early? Help the pair beside you.</p></div>'
     '<div><div class="lab">Your grade page</div><p>Pages ' + f'{PG["pk"]} to {PG["iv"]}' + ' have your own first assessment and first lesson. Find yours now and fold the corner.</p>'
     '<div style="display:flex;flex-wrap:wrap;gap:5px">' + ''.join(f'<span style="background:{c};border:1.5px solid var(--ink);border-radius:8px;padding:3px 9px;font:700 13px Archivo;color:var(--ink)">{g} · p. {PG[k]}</span>' for g, k, c in GP) + '</div></div></div>'
     + done('Home is open on your computer, and you have found your grade page.'))

# ---------------------------------------------------------------- 1 pathways
SORT = [('Amal, Grade 4', 'On grade level. Finishes work fast.'), ('Yousef, Grade 3', 'New to English. Understands with pictures.'),
        ('Noor, Grade 5', 'Strand assessment: Grade 2 in fractions. Cannot do the Grade 5 fraction lessons, even with help.'),
        ('Hamad, Grade 5', 'Strand assessment: Grade 3 in fractions. Keeps up in Grade 5 lessons with help.')]
cards = ''.join(f'<div class="sort"><h4>{m(chr(65 + i))} {n}</h4><p style="margin:3px 0 0">{d}</p><div class="opts"><span>Standard</span><span>Priority or Essential</span><span>Intervention</span></div><div class="ln"><span>Because</span><i></i></div></div>' for i, (n, d) in enumerate(SORT))
page('a1', act(1, 'Two pathways', 6, 'Every group is on the Grade level pathway or the Intervention pathway. The switch is in the top bar of the site.') +
     '<div class="two" style="align-items:start"><div class="gsec" style="margin:0"><h3>Grade level pathway</h3>' + shotp(P('grade'), (830, 128, 1585, 335), [(1, 1365, 235)]) +
     '<p style="margin-top:5px">The lessons of your grade, at one of three paces ' + m(1) + ':</p><p style="margin:0"><b>Standard:</b> every lesson.<br><b>Priority:</b> a shorter path.<br><b>Essential:</b> the shortest path.</p><p style="margin:3px 0 0">All three finish each domain together.</p></div>'
     '<div class="gsec" style="margin:0"><h3>Intervention pathway</h3>' + shotp(P('home'), (30, 480, 800, 675), [(2, 395, 572)]) +
     '<p style="margin-top:5px">8 strands ' + m(2) + ', each with steps from PK4 to Grade 5. A group starts at its own grade.</p><p style="margin:0"><b>A good fit</b> for students more than 2 years behind <b>and</b> who cannot access the grade level lessons.</p>'
     '<p style="margin:3px 0 0">The group is taught until the grade level group finishes its domain. Then it takes the strand retest (Form B) and the domain assessment.</p></div></div>'
     '<h2 style="margin-top:6px"><span class="sq">S</span>Sort the students</h2><p style="margin:-2px 0 6px">Four made-up students. Circle one pathway or pace for each, and write why. Then compare with your grade team.</p>'
     f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:9px">{cards}</div>' +
     tip('Language is not a math gap. A student who is new to English and has grade level math stays on grade level, with the ELL supports.') +
     '<div class="card2" style="margin-top:4px"><b>Now your own class.</b> Think of one student for each. Write first letters only, no names.' + row(('Standard', 1), ('Priority or Essential', 1.5), ('Intervention', 1.1)) + '</div>' +
     done(f'you can say why Noor and Hamad are on different pathways. Answers: page {PG["answers"]}.'))

# ---------------------------------------------------------------- 2 groups
page('a2', act(2, 'Make your groups', 7, 'You make 1 to 3 groups for your own class. You can change them any time, so a first guess is fine today.') +
     roles('Do the steps on the site.', 'Read each step. Write the groups in the table below.') +
     '<div style="display:grid;grid-template-columns:1fr 92mm;gap:12px;align-items:start"><div>' +
     steps(['On Home, tap <b>Start</b> beside Set up my groups.', 'Type your name and tap your grades. Tap <b>Next</b>.', 'Check the week. Tap <b>Next</b>.',
            'See your strand assessment. You open it in Activity 3. Tap <b>Make my groups now</b>.', 'Tap <b>+ Add a group</b>. Give it a name, a pathway and a pace. For Intervention, pick the strand and the starting grade.', 'Tap <b>Save and start teaching</b>.']) +
     '</div><div>' + shotp(P('setup4'), (182, 495, 885, 898), [(1, 395, 528), (2, 700, 527), (3, 700, 603), (4, 385, 850), (5, 625, 850)]) +
     '<p class="cap" style="font-size:11.6px"><b>1</b> Name <b>2</b> Pathway <b>3</b> Pace <b>4</b> Add a group <b>5</b> Save</p></div></div>'
     '<h2 style="margin-top:10px"><span class="sq">G</span>Our groups</h2><table class="fill"><tr><th style="width:9%"></th><th style="width:24%">Group name</th><th style="width:22%">Pathway</th><th>Pace, or strand and starting grade</th><th style="width:22%">Adult</th></tr>' +
     ''.join(f'<tr><td class="c">{i}</td><td></td><td>Grade level<br>Intervention</td><td></td><td></td></tr>' for i in (1, 2, 3)) + '</table>'
     '<p class="cap" style="font-size:11.6px">Use a group name such as Tigers. Never type student names: the site keeps group names only.</p>'
     '<div class="card2"><h2><span class="sq">+</span>Take your groups to the other computer</h2><p style="margin:0">Groups are saved on this one computer. Open <b>My Teaching</b>, tap <b>Use on another computer</b>, and send the link to yourself or your partner.</p></div>' +
     team('How many groups did each pair make, and why? Change yours if you hear a good reason.') + why('Whole class is fine when it works. More groups means less time with you.') +
     done('Home shows Your groups, with a lesson or an assessment beside each one.'))

# ---------------------------------------------------------------- 3 first assessment
page('a3', act(3, 'Your first assessment', 6, f'Give the strand assessment before you teach a strand for the first time. It shows where each student starts. Yours is named on your grade page (pages {PG["pk"]} to {PG["iv"]}).') +
     roles('Open the assessment and the key.', 'Turn to your grade page. Fill in card 1.') +
     '<div style="display:grid;grid-template-columns:1fr 92mm;gap:12px;align-items:start"><div>' +
     steps(['Tap <b>Assessments</b> in the top bar. Scroll to <b>Intervention pathway, one page per strand</b>. Tap your strand.', 'Open the strand assessment, <b>Form A</b>. Tap <b>Paper</b>.', 'Look at the first page. How many questions are there for each grade?', 'Tap <b>Key</b>. Check one answer together.', 'Choose: <b>Paper</b> (print one for each student) or <b>On the board</b>.', 'Pick the day, and who gives it. Write it on your grade page.']) +
     '</div><div>' + shotp(P('paper'), (0, 0, 1600, 900), [(1, 975, 36), (2, 1090, 36), (3, 1215, 36), (4, 1560, 36)]) +
     '<p class="cap" style="font-size:11.6px"><b>1</b> Paper <b>2</b> On the board <b>3</b> Key <b>4</b> Print</p></div></div>'
     '<h2 style="margin-top:10px"><span class="sq">R</span>Read the result</h2>'
     '<div class="cols" style="margin-top:0"><div><p>Count the right answers for each grade. <b>0 or 1 right = missed.</b> Two missed grades in a row: stop. The starting place is the first of the two.</p>'
     '<p>The stop rule is a guide. A student can miss one grade and pass the next, so use your judgment.</p></div>'
     '<div class="sort"><h4>Try it: where does this student start?</h4><table style="margin-top:4px"><tr><th>PK4</th><th>K</th><th>1</th><th>2</th><th>3</th><th>4</th></tr><tr><td>3 / 3</td><td>3 / 3</td><td>2 / 3</td><td>1 / 3</td><td>0 / 3</td><td>not given</td></tr></table>' + ln('Starting place') + '</div></div>'
     '<h2 style="margin-top:8px"><span class="sq">W</span>Which are required?</h2><table><tr><th>Assessment</th><th>When</th><th></th></tr>'
     '<tr><td><b>Strand assessment</b> (Form A)</td><td>Before a strand is first taught</td><td>' + rq(True) + '</td></tr><tr><td><b>Domain assessment</b></td><td>At the end of each domain, all groups</td><td>' + rq(True) + '</td></tr>'
     '<tr><td><b>Strand retest</b> (Form B)</td><td>Intervention groups, at the end of the domain</td><td>' + rq(True) + '</td></tr><tr><td>Unit assessments, weekly quizzes, step checks</td><td>Use what helps</td><td>' + rq(False) + '</td></tr></table>' +
     team('Agree one day for the whole grade, and who prints.') + done('card 1 on your grade page is full, and you know where the key is.'))

# ---------------------------------------------------------------- 4 first lesson (the screen)
page('a4', act(4, 'Your first lesson', 11, 'First find your way around the screen (about 5 minutes). Then teach one problem to your partner (about 6 minutes).') +
     '<ol style="font-size:13.8px"><li>On <b>Home</b>, tap <b>Lesson</b> beside your group. Tap <b>Slides</b>, then <b>Show</b>.</li><li>Tap <b>We Do</b> in the row of lesson parts.</li></ol>' +
     shotp(P('player'), None, [(1, 172, 112), (2, 590, 112), (3, 1160, 172), (4, 1250, 172), (5, 1398, 172), (6, 72, 136), (7, 100, 852), (8, 1290, 872), (9, 1345, 47)]) +
     '<div class="cols" style="margin-top:8px"><div>' +
     onscreen([(1, 'Whole class, 2 groups, 3 groups', 'Pick how you teach today.'), (2, 'Lesson parts', 'Warm-up, I Do, We Do, You Do, Exit, then the practice.'), (3, 'Guide', 'What to say and ask for this problem.'),
               (4, 'Support', 'ELL, Tier 2-3, no writing, hands-on help.'), (5, 'Tools', 'Every tool for this problem.')]) + '</div><div>' +
     onscreen([(6, 'Pens', 'Pointer, Pen, Highlight, Magic color, Board, Zoom.'), (7, 'Slides, PDF, Both', 'The slides, the student sheet, or both.'), (8, 'Clear and Show answer', 'Show answer after students try.'), (9, 'Print and Help', 'Print this part, or see how the screen works.')]) + '</div></div>'
     '<h2 style="margin-top:8px"><span class="sq">5</span>Five parts, every lesson</h2><div class="partbarv">' +
     ''.join(f'<div style="background:{c}">{n}<small>{d}</small></div>' for n, c, d in [('Warm-up', '#D9731A', 'What do we know?'), ('I Do', '#1F5FA8', 'I show.'), ('We Do', '#2E7D32', 'Together.'), ('You Do', '#C0392B', 'On your own.'), ('Exit', '#4A4F5A', 'Did we get it?')]) + '</div>'
     '<p style="margin-top:5px">The lesson clock shows the minutes for the part you are on. Some lessons take 2 days: a <b>Day 2 starts</b> mark shows where to stop.</p>' +
     tip('The Guide opens on <b>Must say</b>: the few lines you need. Tap <b>Full guide</b> for more.') + why('The same screen and the same order every day. Students know what comes next.') + notes(2))

# ---------------------------------------------------------------- 4 tool hunt + teach
HUNT = [('Guide', 'Read the SAY line for this problem out loud.', 'It says:'), ('Show me', 'Tap it, then <b>Next step</b>. How many steps are there?', 'Steps:'), ('Best tool 1', 'Open the first tool under Best tools.', 'It is:'),
        ('Class echo', 'One partner says the line. The other echoes it.', 'Key word:'), ('The + on a problem', 'Bottom corner of the problem: <b>Easier</b>, <b>Same</b>, <b>Harder</b>. Tap Easier.', 'What changed:'), ('Show answer', 'Bottom right. Try the problem first, then check.', 'Answer:')]
page('a4b', '<div class="kick">Activity 4 · continued</div><div class="act"><span class="n">4</span><h1>Tool hunt, <i>then teach it</i></h1><span class="t">5 + 6 min</span></div>' +
     roles('Find each tool on a We Do slide of your own lesson.', 'Read the hunt and write what you find.') +
     '<table class="fill"><tr><th style="width:5%"></th><th style="width:20%">Find</th><th>Do</th><th style="width:33%">Write</th><th style="width:7%"></th></tr>' +
     ''.join(f'<tr><td>{m(i + 1)}</td><td><b>{a}</b></td><td>{b}</td><td style="vertical-align:top;color:var(--ink3);font-size:11.5px">{c}</td><td><i class="bxk" style="display:block;width:18px;height:18px;border:2px solid var(--ink);border-radius:4px"></i></td></tr>' for i, (a, b, c) in enumerate(HUNT)) + '</table>'
     '<div class="two" style="align-items:start">' + '<div>' + shotp(P('showme'), (70, 115, 1130, 850), [(2, 1000, 135)]) + '<p class="cap" style="font-size:11.6px"><b>2</b> Show me: the problem, one step at a time.</p></div>'
     '<div>' + shotp(P('plus'), (640, 540, 1140, 790), [(5, 1072, 757)]) + '<p class="cap" style="font-size:11.6px"><b>5</b> The + opens Easier, Same, Harder and Practice.</p>'
     '<p style="font-size:12.4px;margin-top:4px">A few problems have no Easier, Same, Harder. Grade 3 teams: use the lesson <b>Factor pairs</b> for hunt 5.</p></div></div>'
     '<div class="card2" style="border-color:var(--wedo)"><h2 style="color:var(--wedo)"><span class="sq" style="background:var(--wedo)">T</span>Teach one We Do to your partner</h2>'
     '<p>Partner A teaches one We Do problem for 2 minutes. Partner B is the class, then ticks what they saw. Change over and do the next problem.</p>'
     '<div class="cols" style="margin-top:4px"><div class="check" style="grid-template-columns:1fr auto auto"><span></span><span class="mono">A</span><span class="mono">B</span>'
     '<span><b>Said</b> the SAY line</span><i></i><i></i><span><b>Asked</b> the ASK question, then waited</span><i></i><i></i><span><b>Class echo</b> with the class</span><i></i><i></i><span><b>Used</b> Show me or a tool</span><i></i><i></i><span><b>Showed the answer</b> after we tried</span><i></i><i></i></div>'
     '<div>' + ln('One thing that went well', 'One thing to try next time') + '<div class="ln"><i></i></div></div></div></div>' +
     team('Which tool will help your students most in this lesson?') + done('both of you have taught one We Do, and card 2 on your grade page is started.'))

# ---------------------------------------------------------------- 5 options
def tile(t, d): return f'<div class="card"><h4>{t}</h4><span style="font-size:12.4px">{d}</span></div>'
page('a5', act(5, 'Lesson and group options', 4, 'Every lesson has the same buttons, on Home, on My Teaching and on your grade page.') +
     '<div style="display:grid;grid-template-columns:1fr 78mm;gap:12px;align-items:start"><div>' + shotp(P('show'), (450, 222, 1405, 525), [(1, 684, 308), (2, 1078, 308), (3, 1292, 354), (4, 730, 418), (5, 1240, 473)]) +
     '</div><div>' + onscreen([(1, 'PDF, Slides, Group, Fluency', 'Teach.'), (2, 'HW, Extra, Advanced', 'Practice.'), (3, 'Assign', 'Send parts to Seesaw or Google Classroom.'), (4, 'More resources, and small grade buttons', 'More practice, and the same skill in lower grades.'), (5, 'Show or Print', 'Each button asks which one you want.')]) + '</div></div>'
     '<div class="cols3" style="margin-top:8px">' + tile('Homework', 'What was taught, to take home.') + tile('Extra Practice', 'More problems on the same skill.') + tile('Advanced Practice', 'Harder work, done alone, for early finishers.') + '</div>'
     '<h2 style="margin-top:10px"><span class="sq">G</span>Teach in 2 or 3 groups</h2><div style="display:grid;grid-template-columns:96mm 1fr;gap:12px;align-items:start"><div>' + shotp(P('who'), (320, 120, 1090, 560)) + '</div>'
     '<div><p>In the lesson, tap <b>3 groups</b>, then <b>Who does what</b>.</p><p><b>2 groups:</b> 20 minutes each. <b>3 groups:</b> 13 minutes each.</p><p>Every group has a turn with you. The other groups review or practice, alone or with the instructional assistant.</p></div></div>'
     '<div class="card2"><h2><span class="sq">!</span>Match it: which button?</h2><p style="margin:0 0 4px">Write the button for each. Then try one on the site.</p><div style="display:grid;grid-template-columns:1fr">' +
     ln('A student finishes early and it was easy', 'A student needs the same skill, two grades lower', 'You want paper for the You Do only', 'Your assistant takes one group today') + '</div></div>'
     '<div class="cols" style="margin-top:8px"><div>' + shotp(P('print'), (8, 8, 1592, 640), [(1, 150, 48), (2, 560, 48), (3, 1400, 48)]) + '</div><div><b>Print in 3 steps.</b><p style="margin:2px 0"><b>1</b> Tick the parts. <b>2</b> See the pages. <b>3</b> Print, with the answer key after each part or at the end.</p>'
     '<p style="margin:0">Planning a whole week? On Home, tap <b>Get this week ready</b> to print it all at once.</p></div></div>' +
     done('you have opened Show or Print for one part, and chosen whole class, 2 groups or 3 groups for lesson 1.'))

# ---------------------------------------------------------------- 6 fluency
page('a6', act(6, 'Number Fluency', 4, 'About 2 minutes a day of fast facts, with the whole class. Open it from the top bar, or with <b>Fluency</b> in a lesson.') +
     roles('You are the teacher. Run the drill.', 'You are the class. Write each answer below.') +
     '<div style="display:grid;grid-template-columns:1fr 92mm;gap:12px;align-items:start"><div>' +
     steps(['Tap <b>Number Fluency</b>. Tap your group, or your grade and level.', 'Under Run a drill, tap <b>Settings</b>. Turn on <b>Class goal and confetti</b>. (It starts turned off.) Tap <b>Close</b>.', 'Tap <b>Start today&rsquo;s round</b>. Pick 5 seconds for today. Then <b>Start the round</b>.', 'Partner B writes the answers.', 'At the end, tap <b>Show the answer</b>. For each problem: <b>Most got it</b> or <b>Not yet</b>.']) +
     '</div><div>' + shotp(P('nf'), (165, 80, 1445, 895), [(1, 925, 158), (2, 905, 352), (3, 330, 545), (4, 755, 545), (5, 1180, 545)]) +
     '<p class="cap" style="font-size:11.6px"><b>1</b> Your groups <b>2</b> Grade and level <b>3</b> Run a drill <b>4</b> Print practice <b>5</b> Follow the ladder</p></div></div>'
     '<h2 style="margin-top:8px"><span class="sq">10</span>My answers</h2><div style="display:grid;grid-template-columns:repeat(5,1fr);gap:7px">' +
     ''.join(f'<div style="border:2px solid var(--ink);border-radius:8px;height:50px;padding:4px">{m(i)}</div>' for i in range(1, 11)) + '</div>'
     '<div class="cols" style="align-items:start"><div>' + shotp(P('nfgoal'), None) + '</div><div><div class="lab" style="margin-top:0">Thumbs up or thumbs down</div><p>The class shows thumbs. You tap once for each problem: did most of the class get it?</p><p>Meet the goal, and there is a bigger celebration at the end. Nothing is saved about students.</p>'
     '<div class="card2" style="margin-top:4px">' + ln('Our first level', 'Our time each day', 'Our goal') + '</div></div></div>' +
     tip('No screen time? <b>Print practice</b> has sheets with answer keys for the same level.') + team('Does your grade start at the same level? When in the day will you do it?') + done('you have run one round and chosen your level.'))

# ---------------------------------------------------------------- 7 help
page('a7', act(7, 'Help and feedback', 2, 'You do not need to remember it all. Help is on every page, and your notes decide what we fix next.') +
     '<div class="cols" style="align-items:start"><div class="card2" style="margin:0"><h2><span class="sq">?</span>Get help</h2>' + shotp(P('help'), (1165, 0, 1600, 470), [(1, 1545, 125), (2, 1290, 205)], w='72mm', style='margin:0 auto 6px;') +
     onscreen([(1, 'Show me this page', 'Lights up each part of the page.'), (2, 'How do I...', 'Short steps for one job.'), ('+', 'How the curriculum works', 'At the bottom of Help: the big picture, and 3 guides to print.')]) + '</div>'
     '<div class="card2" style="margin:0"><h2><span class="sq">F</span>Send feedback</h2>' + shotp(P('feedback'), (560, 195, 1040, 730), [(1, 585, 235), (2, 585, 325), (3, 585, 415), (4, 1000, 670)], w='72mm', style='margin:0 auto 6px;') +
     onscreen([(1, 'Something wrong?', 'Pick any that fit.'), (2, 'What works, or an idea', 'Tell us what to keep.'), (3, 'Your note', 'Say what should change. Your name is optional.'), (4, 'Send', 'It goes to the site team.')]) + '</div></div>'
     '<div class="card2"><h2><span class="sq">W</span>Where is the Feedback button?</h2><table><tr><td><b>On a page of the site</b></td><td>Feedback, bottom right.</td></tr><tr><td><b>On one problem</b></td><td>The speech bubble at the corner of the problem.</td></tr><tr><td><b>In a lesson</b></td><td>More, then Feedback.</td></tr></table></div>'
     '<div class="find"><div class="fh"><span class="m" style="background:var(--ink)">!</span><div class="ft"><b>Do both now.</b> Partner A: open Help and find one answer. Partner B: send one real note about your first lesson.</div></div>' + ln('We looked up', 'We sent') + '</div>' +
     tip('Never write a student&rsquo;s name in feedback.') + done('one real note is sent.'))

# ---------------------------------------------------------------- 8 ready check + Drive
page('a8', act(8, 'Ready check', 2, 'Tick what is ready. Write a day beside anything that is not.') +
     '<table class="fill"><tr><th style="width:7%"></th><th>Ready to teach?</th><th style="width:12%">Yes</th><th style="width:26%">Not yet: by</th></tr>' +
     ''.join(f'<tr><td>{m(i + 1)}</td><td>{t}</td><td></td><td></td></tr>' for i, t in enumerate([
         'We can open the site from Ma3loomat.', 'Our groups are made, and saved on the computer we teach from.', 'We know our first assessment, its day, and where the key is.', 'The assessment papers are printed, or we will show it on the board.',
         'We have opened our first lesson and taught one We Do.', 'We know who does what: teacher and instructional assistant.', 'We chose whole class, 2 groups or 3 groups.', 'We picked our Number Fluency level.', 'We know where Help and Feedback are.'])) + '</table>'
     '<div class="card2"><h2><span class="sq">1</span>Our first week</h2>' + row(('Assessment day', 1), ('Who gives it', 1)) + row(('Lesson 1 day', 1), ('Who prints', 1)) + ln('The first thing we will do tomorrow') + '</div>'
     '<div class="drive"><div class="kick">Coming soon</div><h2 style="margin:3px 0 4px">Find the lessons on Google Drive</h2><p style="margin:0">The lesson papers and assessments are being loaded onto the school Google Drive. When they are ready, you will get the steps for this box. Until then, print from the site.</p>' + ln('The folder', 'My grade&rsquo;s folder') + '</div>' + notes(5) + '<div style="height:8px"></div>'
     + done(f'every line above has a tick or a day. Then fill in the exit ticket (page {PG["exit"]}).'))

# ---------------------------------------------------------------- grade pages
GC = {'PK4': ('#F2C8A0', '#1A1614'), 'Kindergarten': ('#F6C96A', '#1A1614'), 'Grade 1': ('#E86A5C', '#fff'), 'Grade 2': ('#9AB88B', '#0F1C10'), 'Grade 3': ('#7A9AC2', '#fff'), 'Grade 4': ('#C291B8', '#1A1614'), 'Grade 5': ('#8B7FC0', '#fff')}
KEYS = dict(zip(GC, ['pk', 'k', 'g1', 'g2', 'g3', 'g4', 'g5']))
SL = {'Counting and Place Value': 'counting-place-value', 'Measurement': 'measurement', 'Fractions, Decimals and Percentages': 'fractions-decimals-percentages', 'Statistics and Data': 'statistics-data'}
def band(big, h, sub, c): return f'<div class="gband" style="background:{c[0]};color:{c[1]}"><span class="big">{big}</span><div><div class="kick">Our ready page</div><h1>{h}</h1><p style="margin:3px 0 0;font-size:13px">{sub}</p></div></div>'
NOTE = {'PK4': 'PK4 lessons start again on Sun 10 Jan. Use the first week for the assessment.',
        'Grade 1': 'Statistics and Data comes later, in February. Give Measurement first.', 'Grade 2': 'Statistics and Data comes later, from late February. Give Measurement first, if your class has not taken it.',
        'Grade 3': 'Two assessments are close together: the required <b>domain assessment</b> for Operations and Algebraic Thinking is on Wed 6 Jan. Then give this one, before Fractions starts.',
        'Grade 5': 'The required <b>domain assessment</b> for Fractions is on Thu 14 Jan. Then Measurement starts.',
        'Kindergarten': 'Measurement and Data is the domain now. If your class has not taken this, give it first. The domain assessment is on Tue 26 Jan.', 'Grade 4': 'Fractions is the domain now. If your class has not taken this, give it first.'}
def planner():
    return ('<div class="card2"><h2>' + m(3) + 'Who does what in lesson 1</h2><table class="fill tight" style="border-width:1.5px"><tr><th style="width:15%">Part</th><th style="width:42%">Teacher</th><th>Instructional assistant</th></tr>' +
            ''.join(f'<tr><td class="c" style="color:{c}">{t}</td><td style="height:19px;padding:2px 8px"></td><td></td></tr>' for t, c in [('Warm-up', '#B85C0E'), ('I Do', '#1F5FA8'), ('We Do', '#2E7D32'), ('You Do', '#C0392B'), ('Exit', '#4A4F5A')]) + '</table></div>')
for g in FS['grades']:
    n = g['grade']; first = g['assessments'][0]; s = first['name'].split(' strand assessment')[0]; f = g['first']
    big = {'PK4': 'PK4', 'Kindergarten': 'K'}.get(n, n[-1])
    rows = ''.join(f'<tr><td class="c">{p}</td><td><b>{f[p]["title"]}</b></td><td class="mono" style="white-space:nowrap">{nice(f[p]["day"])}</td><td style="text-align:center"><i class="bxk" style="display:inline-block;width:18px;height:18px;border:2px solid var(--ink);border-radius:4px"></i></td></tr>' for p in ('Standard', 'Priority', 'Essential'))
    page(KEYS[n], band(big, 'Our first assessment <i>and first lesson</i>', f'{n} team · fill this in during Activities 3 and 4. Intervention groups: page {PG["iv"]}.', GC[n]) +
         '<div class="card2"><h2>' + m(1) + 'Our first assessment</h2><div style="display:grid;grid-template-columns:1fr 38mm;gap:12px;align-items:start"><div>'
         f'<p style="font-size:17px;margin:2px 0"><b>{s}</b></p><p>{rq(True)} Strand assessment, Form A. 3 questions for each grade, PK4 to Grade 5.</p><p style="font-size:13px">{NOTE[n]}</p>' +
         row(('Day', 1), ('Who gives it', 1.4)) + row(('Paper or board', 1.2), ('Copies', .8)) + ln('Who marks it') + '</div>'
         f'<img class="thumb" src="../img/book-a-{SL[s]}.jpg" alt=""></div></div>'
         '<div class="card2"><h2>' + m(2) + 'Our first lesson</h2><p style="margin:0 0 5px">Tick the pace of your group. Each pace can start with a different lesson.</p><table class="fill" style="border-width:1.5px"><tr><th style="width:15%">Pace</th><th>Lesson</th><th style="width:15%">Calendar</th><th style="width:9%">Ours</th></tr>' + rows + '</table>'
         '<div style="display:grid;grid-template-columns:1fr 38mm;gap:12px;align-items:start;margin-top:6px"><div>' + ln('The "I can" line', 'SAY line of We Do 1', 'The common mistake to watch for', 'Tool or materials to get ready') + row(('Groups today', 1), ('Sheets to print', 1)) + '</div>'
         f'<div><img class="thumb" src="../img/book-l-{n.replace(" ", "").lower()}.jpg" alt=""><p class="cap">Student sheet, Standard pace</p></div></div></div>' + planner() +
         '<p class="cap" style="margin-top:auto;font-size:11.2px">From the site&rsquo;s school calendar for the week of Sunday, January 3, 2027. If you start on another day, teach the lesson that Home shows beside your group.</p>')

IV = FS['intervention']; G7 = list(GC)
page('iv', band('+', 'Intervention: our first assessment <i>and first lesson</i>', 'Any grade. Use this page for a group on the Intervention pathway.', ('#5B3FA0', '#fff')) +
     '<div class="card2"><h2>' + m(1) + 'Our first assessment</h2><p>' + rq(True) + 'The strand assessment, Form A, for the strand your grade is teaching. It shows the starting grade. Give it before lesson 1.</p>' +
     row(('Strand', 1.6), ('Day', .8), ('Who gives it', 1)) + row(('Starting grade', 1), ('This group follows the calendar of Grade', 1.6)) + '</div>'
     '<div class="card2"><h2>' + m(2) + 'Our first lesson</h2><p style="margin-bottom:5px">Find your strand and the starting grade. This is lesson 1 on the short path. Circle yours.</p>'
     '<table class="fill" style="border-width:1.5px;font-size:12px"><tr><th style="width:14%">Starts at</th>' + ''.join(f'<th>{s}</th>' for s in IV) + '</tr>' +
     ''.join(f'<tr><td class="c">{g}</td>' + ''.join(f'<td>{IV[s][g]["title"]}</td>' for s in IV) + '</tr>' for g in G7) + '</table>'
     '<p class="cap" style="font-size:11.4px">These are the 3 strands in use in January. For another strand, tap Intervention in the top bar, then the strand.</p>' + ln('SAY line of We Do 1', 'Tool or materials to get ready') + '</div>'
     '<div class="card2"><h2><span class="sq">P</span>How long does the group stay?</h2><div class="cols3">' +
     tile('1 · Teach', 'Teach the lessons in order until the grade level group finishes its domain.') + tile('2 · Assess', 'Give the strand retest (Form B) and the domain assessment. Both are required.') + tile('3 · Look again', 'Stay, or move to grade level. Check your groups at every new domain.') + '</div></div>' + notes(4))

# ---------------------------------------------------------------- guide sheets
def gpage(pid, title, sub, body): page(pid, f'<div class="guide"><span class="kick">Keep by your desk</span></div><h1 style="margin-top:6px">{title}</h1><p class="sub">{sub}</p><hr class="rule">' + body, 'gsheet')
gpage('teach', 'How to teach a lesson', 'What the teacher does, what the instructional assistant does, and what to use on the screen.',
      '<table style="font-size:13px"><tr><th>Part</th><th>Teacher</th><th>Instructional assistant</th><th>On the screen</th></tr>'
      '<tr><td><b style="color:#D9731A">Warm-up</b></td><td>Students start at once. Then the Check: what do I already know?</td><td>Sits with students who need a start. Notes who misses the Check.</td><td>Show answer, after they try</td></tr>'
      '<tr><td><b style="color:#1F5FA8">I Do</b></td><td>Show and think aloud. Use the SAY words. Students watch.</td><td>Builds the same model with real objects, beside students who need it.</td><td>Guide · Show me · Best tools</td></tr>'
      '<tr><td><b style="color:#2E7D32">We Do</b></td><td>Work together. Ask the ASK line and wait. Partners help.</td><td>Checks partners. Listens for the common mistake.</td><td>Class echo · Best tools</td></tr>'
      '<tr><td><b style="color:#C0392B">You Do</b></td><td>Students work alone: ★ start, ★★ next, ★★★ challenge. Walk around.</td><td>Walks the other side, or takes a group.</td><td>Support · Easier, Same, Harder</td></tr>'
      '<tr><td><b style="color:#4A4F5A">Exit</b></td><td>Every student, every day.</td><td>Collects and sorts: got it, nearly, not yet.</td><td>Finish lesson</td></tr></table>'
      '<div class="cols"><div class="gsec"><h3>' + m(1) + 'The words in the Guide</h3><ul><li><b>Say:</b> your words, short and the same every time.</li><li><b>Ask:</b> one question. Wait. Then a partner answers.</li><li><b>Look for:</b> the right answer.</li><li><b>Class echo:</b> you say a short line, the class says it back.</li><li><b>Common mistake:</b> what to watch for, and what to say.</li></ul></div>'
      '<div class="gsec"><h3>' + m(2) + 'If time is short</h3><ul><li>Cut You Do problems. Keep the Exit.</li><li>The Warm-up says &ldquo;If you have time&rdquo;. I Do, We Do, You Do and Exit are the core.</li><li>If you see <b>Day 2 starts</b>, stop there and go on tomorrow.</li><li>Send home only what was taught.</li></ul></div></div>'
      '<div class="gsec"><h3>' + m(3) + 'The night before (10 minutes)</h3><ul><li>Read the Guide for the I Do and the first We Do.</li><li>Open Best tool 1 and try it.</li><li>Print the parts you need. Get the real objects ready.</li><li>Agree with your partner: who sits where, who takes which group.</li></ul></div>' +
      '<div class="gsec"><h3>' + m(4) + 'After the lesson</h3><p style="margin:0">Tap <b>Finish lesson</b>, or <b>Taught</b> on My Teaching. The next lesson moves up. Look at the exit tickets and choose one small thing to go over tomorrow.</p></div>' +
      tip('ELL and SPED: fewer words, the same words, and a picture or a tool for every idea.') + notes(5))

gpage('player', 'The lesson screen', 'Every button, by place.',
      shotp(P('support'), None, [(1, 225, 47), (2, 590, 112), (3, 72, 136), (4, 1250, 172), (5, 100, 852), (6, 1300, 852)]) +
      '<div class="cols"><div><div class="gsec"><h3>' + m(1) + 'Top bar</h3><p style="margin:0">Back to Home · <b>Lesson | Fluency</b> · Resources · Print · the highlighter button (marks the part on screen to print) · Help · More.</p></div>'
      '<div class="gsec"><h3>' + m(2) + 'Lesson parts</h3><p style="margin:0">Whole class, 2 groups, 3 groups · Yesterday&rsquo;s HW · Warm-up · I Do · We Do · You Do · Exit · Extra Practice · Advanced Practice · Homework · Finish lesson · Stations timer · Lesson clock.</p></div>'
      '<div class="gsec"><h3>' + m(3) + 'Pens</h3><p style="margin:0">Pointer · Pen · Highlight · Magic (tap a part of a picture to color it) · Board · Zoom in and out · Focus · Undo · Redo · Full screen.</p></div></div><div>'
      '<div class="gsec"><h3>' + m(4) + 'Guide, Support, Tools</h3><p style="margin:0"><b>Guide:</b> Show me, Class echo, Best tools, Say, Ask, Look for, Common mistake. <b>Support</b> (shown here): Concrete/visual, ELL access, Tier 2-3 access, If stuck. <b>Tools:</b> all tools. <b>Aa</b> changes the text size.</p></div>'
      '<div class="gsec"><h3>' + m(5) + 'Bottom left</h3><p style="margin:0"><b>Slides</b>, <b>PDF</b> (the student sheet, with the same pens) or <b>Both</b>, side by side.</p></div>'
      '<div class="gsec"><h3>' + m(6) + 'Bottom right</h3><p style="margin:0"><b>Clear</b> what you wrote · <b>Show answer</b>. Above them, <b>Unit</b> lists every lesson in the unit.</p></div></div></div>'
      '<div class="gsec"><h3>' + m(7) + 'On each problem</h3><p style="margin:0">Bottom corner: the speech bubble sends feedback about this problem. The <b>+</b> has <b>Easier</b>, <b>Same</b> (new numbers), <b>Harder</b> and <b>Practice</b> (a page of problems like this one, with a key).</p></div>' +
      tip('In More, tap the pin beside a button to keep it on the toolbar. <b>Replay the tour</b> shows the screen again.'))

gpage('groups', 'Teaching in groups', 'Whole class, 2 groups or 3 groups. The buttons are at the start of the lesson parts row.',
      '<div class="cols3"><div class="gsec" style="margin:0"><h3>Whole class</h3><p style="margin:0">Everyone together, the full lesson. The instructional assistant sits with students who need help.</p></div><div class="gsec" style="margin:0"><h3>2 groups</h3><p style="margin:0">20 minutes each. One group is with you. The other reviews or practices.</p></div><div class="gsec" style="margin:0"><h3>3 groups</h3><p style="margin:0">13 minutes each, with 2 minutes to move. Every group has a turn with you.</p></div></div>'
      '<h2 style="margin-top:10px"><span class="sq">3</span>Who does what: 3 groups</h2>' + shotp(P('who'), (320, 120, 1090, 560), w='136mm', style='margin:0 auto;') +
      '<div class="cols"><div class="gsec"><h3>' + m(1) + 'Set it up</h3><ol><li>On Home, tap <b>Lesson</b>, then <b>Group</b>.</li><li>Choose 2 groups or 3 groups. Tap <b>Print</b> for the papers.</li><li>Tap <b>Show</b> to open the group lesson.</li><li>Tap <b>Who does what</b>. Leave it on the board while groups move.</li></ol></div>'
      '<div class="gsec"><h3>' + m(2) + 'Who goes in which group</h3><ul><li>Look at the strand assessment first.</li><li>Look for students who start close together.</li><li>Think about how they work together.</li><li>1 to 3 groups is generally best.</li></ul></div></div>'
      '<h2><span class="sq">P</span>Our group plan</h2><table class="fill"><tr><th style="width:18%">Group</th><th>First</th><th>Second</th><th>Third</th><th style="width:20%">Adult</th></tr>' + '<tr><td></td><td></td><td></td><td></td><td></td></tr>' * 3 + '</table>' +
      tip('Groups can change any time: My Teaching, then <b>My groups</b>.'))

gpage('when', 'When to assess', 'Every assessment has its own day. My Teaching shows what is coming for each group.',
      '<table style="font-size:13px"><tr><th></th><th>When</th><th>Assessment</th><th></th><th>What it tells you</th></tr>' +
      ''.join(f'<tr><td>{m(i + 1)}</td><td>{a}</td><td><b>{b}</b></td><td>{rq(r)}</td><td>{c}</td></tr>' for i, (a, b, r, c) in enumerate([
          ('Before a strand is first taught', 'Strand assessment, Form A', True, 'Where each student starts'), ('First day of a unit', 'Unit pre-assessment', False, 'What to skip or slow down'), ('End of the week', 'Weekly quiz', False, 'Gaps, early'),
          ('Last lesson day of a unit', 'End of unit assessment', False, 'Did they learn the unit?'), ('End of a domain, all groups', 'Domain assessment', True, 'Did they learn the domain?'), ('End of a domain, Intervention groups', 'Strand retest, Form B', True, 'How much they grew')])) + '</table>'
      '<div class="cols" style="align-items:start"><div>' + shotp(P('myteaching'), (245, 690, 925, 1150), [(1, 545, 720), (2, 477, 829), (3, 612, 829), (4, 744, 829), (5, 489, 904)]) + '</div><div><div class="lab" style="margin-top:0">On My Teaching</div>' +
      onscreen([(1, 'Upcoming assessment', 'The next one for this group, and the day.'), (2, 'Paper', 'Print one for each student.'), (3, 'On the board', 'Show it to the class.'), (4, 'Key', 'Check the answers.'), (5, 'Mark given', 'Tap it when you are done.')]) + '</div></div>'
      '<h2 style="margin-top:10px"><span class="sq">U</span>Move through a unit</h2><div class="cols3" style="gap:8px">' + tile('1 · Open', 'Today&rsquo;s lesson is the big tile on My Teaching.') + tile('2 · Teach', 'Tap Slides, then Show.') + tile('3 · Taught or Skip', 'The next lesson moves up.') + tile('4 · Weekly quiz', 'Skipped in an assessment week.') + tile('5 · End of unit', 'Suggested.') + tile('6 · End of domain', 'Required. Then check your groups again.') + '</div>'
      '<div class="gsec" style="margin-top:9px"><h3>Tracking scores</h3><p style="margin:0">The site keeps no student data. Download the class tracker for your grade from the <b>Assessments</b> page, keep it on the school Drive, and fill in the scores yourself.</p></div>' + notes(4))

gpage('start', 'Getting started', 'For a new computer, a new partner, or a day when you forget.',
      '<div class="cols" style="margin-top:0"><div class="gsec"><h3>' + m(1) + 'Get to the site</h3><ol><li>Sign in to your school Google account.</li><li>Open <b>sites.google.com/edi.qfschools.qa/ma3loomat/elementary</b></li><li>Open Elementary, then Elementary Math.</li></ol></div>'
      '<div class="gsec"><h3>' + m(2) + 'Set up once</h3><ol><li>On Home, tap <b>Start</b>.</li><li>Your name and grades.</li><li>The week.</li><li>The strand assessment.</li><li>1 to 3 groups. Save.</li></ol></div></div>' +
      shotp(P('home'), (0, 65, 1600, 270), [(1, 90, 130), (2, 490, 188), (3, 1505, 150), (4, 863, 110), (5, 1475, 85)]) +
      '<div class="cols"><div>' + onscreen([(1, 'Your groups', 'Each group and what is next for it.'), (2, 'Lesson', 'Opens every button for today&rsquo;s lesson.'), (3, 'Paper', 'Opens the next assessment.')]) + '</div><div>' + onscreen([(4, 'Get this week ready', 'Prints a whole week at once.'), (5, 'Open Your groups', 'Goes to My Teaching.')]) + '</div></div>'
      '<div class="cols"><div class="gsec"><h3>' + m(3) + 'Teach today</h3><ol><li>Home: tap <b>Lesson</b> beside your group.</li><li>Tap <b>Slides</b>, then <b>Show</b>.</li><li>Tap <b>Full screen</b> for the board.</li><li>At the end: <b>Finish lesson</b>.</li></ol></div>'
      '<div class="gsec"><h3>' + m(4) + 'A different computer?</h3><p style="margin:0">Groups stay on the computer where you made them. On that computer: My Teaching, <b>Use on another computer</b>. Open the link on the new one.</p></div></div>'
      '<div class="cols" style="margin-top:0"><div class="gsec"><h3>' + m(5) + 'Find any lesson</h3><p style="margin:0">Type a word in <b>Search</b> in the top bar, or tap your grade, then the domain and the unit.</p></div><div class="gsec"><h3>' + m(6) + 'Stuck?</h3><p style="margin:0">Tap <b>Help</b> on any page. For something wrong or missing, tap <b>Feedback</b>.</p></div></div>' + notes(5))

# ---------------------------------------------------------------- planner, notes
page('plan', '<div class="kick">After today</div><h1>Our first <i>two weeks</i></h1><p class="sub">Copy the days from My Teaching. Plan with your partner for 10 minutes each week.</p><hr class="rule">' + ''.join(
     f'<h2 style="margin-top:8px"><span class="sq">{w}</span>Week {w}</h2><table class="fill"><tr><th style="width:12%">Day</th><th>Lesson or assessment</th><th style="width:22%">Groups</th><th style="width:22%">To print or get ready</th></tr>' + ''.join(f'<tr><td class="c">{d}</td><td style="height:43px"></td><td></td><td></td></tr>' for d in ('Sun', 'Mon', 'Tue', 'Wed', 'Thu')) + '</table>' for w in (1, 2)) +
     '<div class="card2"><h2><span class="sq">+</span>Try one new thing each week</h2><div style="display:flex;flex-wrap:wrap;gap:4px">' + ''.join(f'<span class="pk">{t}</span>' for t in ['Show me', 'Class echo', 'Easier, Same, Harder', 'Magic color', 'Board', '3 groups', 'Stations timer', 'Support tab', 'Both view', 'Practice page', 'Get this week ready', 'Assign']) + '</div>' + row(('Week 1 we try', 1), ('Week 2 we try', 1)) + '</div>' + '<div style="flex:1"></div>')
page('notes', '<div class="kick">Notes</div><h1>What we want <i>to remember</i></h1><hr class="rule"><div class="lab">From our grade team</div>' + '<div class="nl" style="border-bottom:1px solid #cfc8bb;height:27px"></div>' * 13 + '<div class="lab" style="margin-top:16px">Questions to ask</div>' + '<div class="nl" style="border-bottom:1px solid #cfc8bb;height:27px"></div>' * 10)

# ---------------------------------------------------------------- answers
page('answers', '<div class="kick">Answers</div><h1>Answers</h1><p class="sub">Try first, then check.</p><hr class="rule">'
     '<h2>' + m(1) + 'Sort the students</h2><table style="font-size:13px"><tr><td><b>A · Amal</b></td><td>Grade level, <b>Standard</b>. Give Extra or Advanced Practice.</td></tr><tr><td><b>B · Yousef</b></td><td>Grade level, <b>Standard</b>. Use the Support tab: ELL and Concrete/visual. Language is not a math gap.</td></tr>'
     '<tr><td><b>C · Noor</b></td><td><b>Intervention</b>, Fractions, from Grade 2. More than 2 years behind, and cannot access Grade 5 lessons.</td></tr><tr><td><b>D · Hamad</b></td><td>Grade level, <b>Priority</b>. Low, but can access the lessons with help.</td></tr></table><p class="cap" style="font-size:12px">These are recommendations. Your judgment and your class decide.</p>'
     '<h2 style="margin-top:12px">' + m(3) + 'The strand assessment</h2><table style="font-size:13px"><tr><td><b>Questions for each grade</b></td><td>3</td></tr><tr><td><b>Where the student starts</b></td><td><b>Grade 2.</b> Grade 2 (1 of 3) and Grade 3 (0 of 3) are two missed grades in a row. Start at the first of the two.</td></tr></table>'
     '<h2 style="margin-top:12px">' + m(4) + 'Tool hunt</h2><p>Your answers depend on your lesson. Example: Grade 3, Find the rule in an input-output table, We Do 1.</p><table style="font-size:13px"><tr><td><b>Say</b></td><td>&ldquo;Talk to your partner about who is right and why.&rdquo;</td></tr><tr><td><b>Show me</b></td><td>7 steps</td></tr><tr><td><b>Best tool 1</b></td><td>Rule table</td></tr><tr><td><b>Class echo</b></td><td>&ldquo;Each output is more than its input, by the same amount.&rdquo;</td></tr><tr><td><b>Show answer</b></td><td>The rule is add 10. The missing output is 19. Lulwa is right.</td></tr></table>'
     '<h2 style="margin-top:12px">' + m(5) + 'Which button?</h2><table style="font-size:13px"><tr><td><b>Finished early, and it was easy</b></td><td>Advanced (Advanced Practice)</td></tr><tr><td><b>Same skill, two grades lower</b></td><td>The small grade button beside More resources</td></tr><tr><td><b>Paper for the You Do only</b></td><td>PDF, then Print. Tick only You Do.</td></tr><tr><td><b>The assistant takes a group</b></td><td>Group, then 2 groups or 3 groups</td></tr></table>'
     '<h2 style="margin-top:12px">' + m(7) + 'Feedback</h2><p>Bottom right on the site pages. In a lesson: the speech bubble on a problem, or More, then Feedback.</p>')

# ---------------------------------------------------------------- exit ticket
B = 'style="width:32px;height:32px;font-size:16px"'
def big(n, t, body): return f'<div style="display:flex;gap:10px;align-items:flex-start;margin:15px 0 6px"><span class="m" {B}>{n}</span><div style="flex:1"><b style="font-size:16px">{t}</b>{body}</div></div>'
L3 = '<div class="wl" style="margin-left:0;height:29px"></div>' * 3
page('exit', '<div class="kick">Last page · tear off · hand in at the door</div><h1>Exit ticket</h1>' + row(('Grades I teach', 1), ('Teacher or instructional assistant', 1.5)) +
     big(1, 'My first assessment is on:', row(('Day', 1), ('My first lesson', 2))) + big(2, 'One thing I will try this week:', L3) + big(3, 'One question I still have:', L3) +
     big(4, 'How ready do I feel to teach my first lesson?', '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:10px">' + ''.join(f'<div style="border:2px solid var(--ink);border-radius:10px;padding:12px 6px;text-align:center;font:600 15px Archivo"><span style="font:700 22px Fraunces;display:block">{n}</span>{t}</div>' for n, t in [(1, 'Not yet'), (2, 'A little'), (3, 'Mostly'), (4, 'Ready')]) + '</div>') +
     big(5, 'What would help me most next?', '<div style="margin-top:6px">' + ''.join(f'<span class="pk" style="font-size:14px;padding:4px 12px;margin:3px">{t}</span>' for t in ['Making groups', 'The lesson screen', 'Tools', 'Teaching in groups', 'Assessments', 'Number Fluency', 'Someone to watch a lesson']) + '</div>') +
     '<div style="margin-top:auto;text-align:center;font:400 italic 22px Fraunces;color:var(--blue)">Thank you. Have a great first week.</div>')

# ---------------------------------------------------------------- write
ids = [p[0] for p in PAGES]
for k, v in PG.items(): assert ids.index(k) + 1 == v, (k, v, ids.index(k) + 1)
assert len(PAGES) % 4 == 0, 'a folded booklet needs a multiple of 4 pages'
out = ['<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Ready to teach Elementary Math with the site · PD book</title><link rel="stylesheet" href="book.css"></head><body>']
for n, (pid, cls, body, foot) in enumerate(PAGES, 1):
    ft = f'<div class="foot"><span><b>Elementary Math</b> · PD book</span><span class="pn">{n}</span></div>' if foot else ''
    out.append(f'<section class="page {cls}" id="{pid}" data-n="{n}">{body}{ft}</section>')
open(os.path.join(HERE, 'book.html'), 'w').write('\n'.join(out) + '</body></html>\n')
print(len(PAGES), 'pages')
