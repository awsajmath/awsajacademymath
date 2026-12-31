#!/usr/bin/env python3
"""The PD book for Session 1 and Session 2 (3 January 2027; each person has a book, two share a computer; no timings in it): writes book.html. Then: node render.js -> book.pdf.
It follows the presentation in pd/session/deck: activities 0 to 8, one computer for each pair, grade teams at a table.
first-steps.json: the first assessment and the first lesson of each grade, read from the site's calendar for one day.
When the PD date changes, make it again (first_steps.js), then the pictures (capture.js), then this file and render.js.
The look and the helpers come from the older book (pd/jan3/workbook), which stays as it was."""
import os, json
from marks import mark
from tabs import tabs, nav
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
def pm(n): return f'<span class="m p">{n}</span>'   # a number that stands on a picture: red, like the mark
def onscreen(items):
    return '<ul class="onscreen">' + ''.join(f'<li>{pm(n)}<span><b>{t}</b> {d}</span></li>' for n, t, d in items) + '</ul>'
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
PG = dict(a1=3, a1b=4, a2=5, a4=6, a3=7, a3b=8, s2=9, a4b=10, a4t=11, a4s=12, a4c=13, a5=14, a5b=15, a6=16, a7=17, a8=18, pk=19, k=20, g1=21, g2=22, g3=23, g4=24, g5=25, iv=26,
          teach=27, player=28, support=29, groups=30, when=31, start=32, plan=33, answers=34, notes=35, exit=36)

def act(n, title, sub, part=''):   # the lesson player's first look (2b) is the page id a4
    ses = 1 if n < 4 else 2
    return (f'<div class="kick">Activity {n}{part}</div><div class="act"><span class="n">{n}{part}</span><h1{" class=long" if len(title) > 24 else ""}>{title}</h1><span class="t s{ses}">Session {ses}</span></div>'
            f'<p class="sub" style="margin-top:6px;max-width:none">{sub}</p>')
def roles(d, g, both='Write in your own book.'):
    return (f'<div class="two" style="grid-template-columns:1fr 1fr 1fr"><div class="role d"><b>Partner A · on the computer</b>{d}</div>'
            f'<div class="role g"><b>Partner B · reads the steps</b>{g}</div><div class="role"><b>Both of you</b>{both}</div></div>')
def pick(opts): return '<span class="opts" style="display:flex;gap:4px;flex-wrap:wrap">' + ''.join(f'<span class="pk">{o}</span>' for o in opts) + '</span>'
def steps(items): return '<ul class="steps">' + ''.join(f'<li>{m(i + 1)}<span>{t}</span><i class="bxk"></i></li>' for i, t in enumerate(items)) + '</ul>'
def early(t): return f'<div class="card2" style="border-style:dashed;padding:7px 12px"><b>Done early?</b> {t}</div>'
def done(t): return f'<div class="done"><i></i><span><b>We are ready when:</b> {t}</span></div>'
def ln(*labs): return ''.join(f'<div class="ln"><span>{l}</span><i></i></div>' for l in labs)
def row(*labs): return '<div style="display:flex;gap:14px">' + ''.join(f'<div class="ln" style="flex:{f}"><span>{l}</span><i></i></div>' for l, f in labs) + '</div>'
def team(t): return f'<div class="find" style="border-style:dashed"><div class="fh"><span class="m" style="background:var(--ink)">T</span><div class="ft"><b>With your grade team.</b> {t}</div></div></div>'

# ---------------------------------------------------------------- cover
page('cover', '''<div class="art"></div><div class="kick">Elementary Math · Professional learning · January 3, 2027</div>
<h1>Ready to teach<br>Elementary Math<br><i>with the</i> site</h1>
<p class="lede">Your own book for Session 1 and Session 2, and for your first weeks. You leave with your first assessment and your first lesson ready, and you know when to make your real groups.</p>
<div class="fields" style="grid-template-columns:1fr 1fr"><div>MY NAME</div><div>MY PARTNER, IF YOU HAVE ONE</div><div>GRADES I TEACH</div><div>MY GRADE TEAM</div></div>''', 'cover', foot=False)

DELBOX = (322, 538, 1104, 620)
# ---------------------------------------------------------------- today
AG = [(0, 'Welcome', 'Open the site', '2'), (1, 'Pathways', 'Sort 4 students, choose a pace, think of your own class', f'{PG["a1"]}, {PG["a1b"]}'), (2, 'How to make groups', 'The order, practice groups, a first look at the lesson player', f'{PG["a2"]}, {PG["a4"]}'),
      (3, 'Your first assessment', 'Open it, check the key, set the day, find a starting grade', f'{PG["a3"]}, {PG["a3b"]}'), (4, 'Your first lesson', 'Tool hunt, one tool, one support, then teach a We Do', f'{PG["a4b"]} to {PG["a4c"]}'),
      (5, 'Your first lesson, your way', 'Whole class, 2 or 3 groups, and what to print', f'{PG["a5"]}, {PG["a5b"]}'), (6, 'Number Fluency', 'Run one drill with thumbs', PG['a6']),
      (7, 'Help and feedback', 'Find help, send one real note', PG['a7']), (8, 'Ready check', 'Delete your practice groups, tick list, exit ticket', f'{PG["a8"]}, {PG["exit"]}')]
def agenda(ses): return ('<table><tr><th style="width:6%"></th><th style="width:31%">Activity</th><th>What you do</th><th style="width:13%">Page</th></tr>' +
     ''.join(f'<tr><td>{m(n)}</td><td><b>{t}</b></td><td>{d}</td><td class="mono">{pg}</td></tr>' for n, t, d, pg in AG if (n < 4) == (ses == 1)) + '</table>')
def seshead(n, t): return f'<h2 style="margin:8px 0 2px"><span class="act" style="display:inline-flex"><span class="t s{n}" style="margin:0">Session {n}</span></span>{t}</h2>'
GP = [('PK4', 'pk', '#F2C8A0'), ('K', 'k', '#F6C96A'), ('1', 'g1', '#E86A5C'), ('2', 'g2', '#9AB88B'), ('3', 'g3', '#7A9AC2'), ('4', 'g4', '#C291B8'), ('5', 'g5', '#8B7FC0'), ('Intervention', 'iv', '#fff')]
page('today', '<div class="kick">Session 1 and Session 2</div><h1>Practice today, <i>ready on Monday</i></h1>'
     '<p class="sub">Two people, one computer, a book each. Sit with your grade level team. Think of your own class. <b>Your groups today are practice.</b> Real groups come after the strand assessment.</p><hr class="rule">' +
     seshead(1, 'Who are my students, and where do they start?') + agenda(1) + seshead(2, 'How do I teach my first lesson?') + agenda(2) +
     '<div class="card2"><h2>' + m(0) + 'Welcome: open the site</h2><div class="cols" style="margin-top:0;grid-template-columns:1.25fr 1fr"><div>' +
     steps(['Open <b>Ma3loomat</b>. Tap <b>Elementary</b>, then <b>Elementary Math</b>.', 'In the yellow bar at the top, tap <b>My PD book</b>. It opens in its own tab. Write your names and tap your team.<br><b>Paper book?</b> Tap <b>My PD book</b> too, and write on paper.', 'Tap <b>Pair page</b> at the top, then your grade. Tap <b>Site</b> to see Home.']) +
     '</div><div>' + shotp(P('home-start'), (0, 0, 1600, 580), [(1, 290, 60), (2, 480, 60), (3, 1040, 60), (4, 1497, 95)]) +
     '<p class="cap" style="font-size:11.5px"><span class="m p">1</span> My Teaching <span class="m p">2</span> Assessments <span class="m p">3</span> Grades <br><span class="m p">4</span> Start: you use this in Activity 2</p></div></div><p style="font-size:12.6px;margin:6px 0 0"><b>Always start from Ma3loomat</b>, in the same browser, and work in the site&rsquo;s own tab. Groups made inside the Ma3loomat page may not show there. <b>Ma3loomat does not open?</b> Type <b>awsajmath.cultivatingthedigital.org</b>. For the pair page, add <b>/pd/session/</b> at the end.</p></div>'
     '<div class="cols"><div><div class="lab">How pairs work</div>'
     '<p><b>Partner A</b> is on the computer. <b>Partner B</b> reads the steps out loud. <b>You both fill in your own book</b>, on the computer or on paper. <b>Change over at every new activity.</b></p>'
     f'<p><b>No partner?</b> Do both parts yourself. Join a pair for pages {PG["a4c"]} and {PG["a6"]}.</p><p>Tick each step. Done early? Help the pair beside you.</p></div>'
     '<div><div class="lab">Your grade page</div><p>Pages ' + f'{PG["pk"]} to {PG["iv"]}' + ' have your own first assessment and first lesson. Find yours now and remember its number.</p>'
     '<div style="display:flex;flex-wrap:wrap;gap:5px">' + ''.join(f'<span style="background:{c};border:1.5px solid var(--ink);border-radius:8px;padding:2px 6px;font:700 12px Archivo;color:var(--ink)">{g} · p. {PG[k]}</span>' for g, k, c in GP) + '</div><p class="tagkey"></p></div></div>'
     + done('Home is open, and you have found your grade page.'))

# ---------------------------------------------------------------- 1 pathways
SORT = [('Amal, Grade 4', 'On grade level. Finishes work fast.'), ('Yousef, Grade 3', 'New to English. Understands with pictures.'),
        ('Noor, Grade 5', 'Strand assessment: Grade 2 in fractions. Cannot do the Grade 5 fraction lessons, even with help.'),
        ('Hamad, Grade 5', 'Strand assessment: Grade 3 in fractions. Keeps up in Grade 5 lessons with help.')]
cards = ''.join(f'<div class="sort"><h4>{m(chr(65 + i))} {n}</h4><p style="margin:3px 0 0">{d}</p><div class="opts"><span>Grade level</span><span>Intervention</span></div><div class="ln"><span>Because</span><i></i></div></div>' for i, (n, d) in enumerate(SORT))
page('a1', act(1, 'Two pathways', 'Every group is on one of two pathways. The switch is in the top bar of the site.', 'a') +
     '<div class="two" style="align-items:start"><div class="gsec" style="margin:0"><h3>Grade level pathway</h3>' + shotp(P('grade'), (830, 128, 1585, 335), [(1, 1365, 235)]) +
     '<p style="margin-top:5px">The lessons of your grade, at one of three paces: <b>Standard</b>, <b>Priority</b> or <b>Essential</b> ' + pm(1) + '. You choose a pace on the next page.</p><p style="margin:3px 0 0"><b>A good fit</b> for students who can access the grade level lessons, even if they are low.</p></div>'
     '<div class="gsec" style="margin:0"><h3>Intervention pathway</h3>' + shotp(P('home'), (30, 480, 800, 675), [(2, 395, 572)]) +
     '<p style="margin-top:5px">8 strands ' + pm(2) + ', each with steps from PK4 to Grade 5. A group starts at its own grade.</p><p style="margin:0"><b>A good fit</b> for students more than 2 years behind <b>and</b> who cannot access the grade level lessons.</p>'
     '</div></div>'
     '<h2 style="margin-top:6px"><span class="sq">S</span>Sort the students</h2><p style="margin:-2px 0 6px">Four made-up students. Decide alone first. Choose a pathway for each and write why. Then compare with your partner and your grade team.</p>'
     f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:9px">{cards}</div>' +
     '<div class="card2" style="margin-top:8px"><h2><span class="sq">3</span>Three paths in Intervention</h2><p style="margin:0">Choose from the strand assessment. <b>Catch-up path:</b> a short version of each lesson, for 1 or 2 grades behind. <b>Short path:</b> whole lessons, the key ones only, for 3 or more grades behind. <b>Full path:</b> every lesson, after a step check that is not passed yet.</p><p style="margin:4px 0 0">So a student who is 1 or 2 years behind, and cannot do the grade level lessons even with help, has a place too: the Catch-up path. Decide with your grade team.</p></div>' +
     tip('Language is not a math gap. A student who is new to English and has grade level math stays on grade level, with the ELL supports.') +
     team('Where did you disagree? What would you want to know about that student?') +
     done(f'you can say why Noor and Hamad are on different pathways. Answers: page {PG["answers"]}.'))

# ---------------------------------------------------------------- 1b pace, 1c own class
PACE = [('Standard', 'Every lesson', 'is ready for a new step most days.', '#DCE8F6'), ('Priority', 'The important lessons, with more days to practice', 'can do the lessons, but needs more time.', '#FFF0C9'), ('Essential', 'Only the most important lessons, with the most practice', 'needs a lot of help and more time on the main ideas.', '#DDEFE0')]
WK = [('Standard', ['Subtract two mixed numbers', 'Subtract from a mixed number: break the whole', 'Subtract from a mixed number', 'Add tenths and hundredths']), ('Priority', ['Subtract two fractions', '', 'Add two mixed numbers', 'Subtract fractions']), ('Essential', ['Add two mixed numbers', '', 'Subtract two mixed numbers', ''])]
P3 = ['Standard', 'Priority', 'Essential']
page('a1b', act(1, 'Choose a pace', 'All three paces teach the same grade. The number of new lessons is different.', 'b') +
     '<table class="fill"><tr><th style="width:15%">Pace</th><th>What it teaches</th><th style="width:42%">A good fit when the group</th></tr>' +
     ''.join(f'<tr><td class="c" style="background:{c}">{a}</td><td>{b}</td><td>{f}</td></tr>' for a, b, f, c in PACE) + '</table>'
     '<h2 style="margin-top:9px"><span class="sq">4</span>One week, three paces: Grade 4 in January</h2><table class="fill tight" style="border-width:1.5px;font-size:11.8px"><tr><th style="width:15%"></th><th>Day 1</th><th>Day 2</th><th>Day 3</th><th>Day 4</th></tr>' +
     ''.join(f'<tr><td class="c" style="background:{PACE[i][3]}">{a}</td>' + ''.join(f'<td style="width:21%;height:32px">{d}</td>' if d else '<td style="color:var(--ink3);background:#F3F1EC;height:32px"><i>Practice or catch up</i></td>' for d in ds) + '</tr>' for i, (a, ds) in enumerate(WK)) + '</table>'
     '<p style="margin:5px 0 0"><b>All three finish each domain together.</b> You can change the pace in any week: move up when the group is secure, and down when it is struggling.</p>'
     '<div class="card2"><h2><span class="sq">?</span>Find it on the site</h2><div class="cols" style="margin-top:0;align-items:center;grid-template-columns:1fr 78mm"><div><p style="margin:0">Tap your grade in the top bar. Look at the top right ' + pm(1) + '. How many lessons does each pace have in this domain?</p>' + row(('Standard', 1), ('Priority', 1), ('Essential', 1)) + '</div><div>' + shotp(P('grade'), (985, 128, 1585, 262), [(1, 1390, 196)]) + '</div></div></div>'
     '<h2 style="margin-top:9px"><span class="sq">!</span>Which pace? Choose one</h2><table style="font-size:13px">' +
     ''.join(f'<tr><td style="width:4%">{m(chr(65 + i))}</td><td>{t}</td><td style="width:39%">{pick(P3)}</td></tr>' for i, t in enumerate(['A group is on grade level and ready for a new step most days.', 'A group can do the lessons, but needs extra days to practice.', 'A group needs a lot of help. You want the main ideas to stick.', 'A Priority group has been secure for weeks.'])) + '</table>'
     '<h2 style="margin-top:9px"><span class="m" style="width:27px;height:27px;font-size:13px">1c</span>Your own class</h2><p style="margin:-2px 0 5px">Think of 3 of your students. Write what you know about their math. <b>No names and no initials.</b></p>'
     '<table class="fill"><tr><th style="width:12%"></th><th>What I know about their math</th><th style="width:47%">I would start with</th></tr>' + ''.join(f'<tr><td class="c">Student {i}</td><td style="height:46px"></td><td>{pick(P3 + ["Intervention"])}</td></tr>' for i in (1, 2, 3)) + '</table>' +
     done(f'you can say why you chose a pace. Answers: page {PG["answers"]}.'))

# ---------------------------------------------------------------- 2 groups
ORDER = ['See where we are in the year', 'Give the strand assessment, Form A', 'Mark it. Find each starting grade', 'Make 1 to 3 groups', 'Teach the first lesson', 'Give the domain assessment']
ORDER_MIX = (3, 0, 5, 2, 4, 1)
def order(mix=False): return ('<div class="ordg" style="display:grid;grid-template-columns:repeat(6,1fr);gap:6px;margin-top:5px">' + ''.join('<div style="border:2px solid var(--ink);border-radius:9px;padding:5px 6px 6px;font-size:12px;line-height:1.25;background:#fff">' + ('<i class="ordbox" style="display:block;width:24px;height:22px;border:2px solid var(--ink);border-radius:5px"></i>' if mix else m(i + 1)) + f'<div style="margin-top:3px">{ORDER[i]}</div></div>' for i in (ORDER_MIX if mix else range(6))) + '</div>')
AGAIN = '<b>New domain or strand?</b> Assess again, then make new groups.'
page('a2', act(2, 'How to make groups', 'Today is practice. Real groups come after the strand assessment.') +
     '<h2 style="margin-top:2px"><span class="sq">O</span>How groups are made: put it in order</h2><p style="margin:-3px 0 0;font-size:13px">Number the steps from 1 to 6. ' + AGAIN + '</p>' + order(True) +
     roles('Do the steps on the site.', 'Read each step out loud. Tick it.', 'Make one group each. Change over after the first.') +
     '<div style="display:grid;grid-template-columns:1fr 92mm;gap:12px;align-items:start"><div>' +
     steps(['On Home, tap <b>Start</b>.', 'Type your name. Tap your grades, then <b>Next</b>.', 'Check the week. Tap <b>Next</b>.',
            'See your strand assessment. On a real day, stop here and give it. Today, tap <b>Make my groups now</b>.', 'Tap <b>+ Add a group</b>. Give it a name, a pathway and a pace (page ' + str(PG['a1b']) + '). For Intervention, pick the strand and the starting grade.', 'Tap <b>Save and start teaching</b>. Is it gray? Give every group a name.', 'Tap <b>My Teaching</b>. Find the next assessment and lesson. Open <b>My groups</b>, change one pace, and save.']) +
     '</div><div>' + shotp(P('setup4'), (182, 495, 885, 898), [(1, 322, 517), (2, 668, 517), (3, 630, 592), (4, 409, 822), (5, 674, 861)]) +
     '<p class="cap" style="font-size:11.6px"><span class="m p">1</span> Name <span class="m p">2</span> Pathway <span class="m p">3</span> Pace <span class="m p">4</span> Add a group <span class="m p">5</span> Save</p>'
     '<div class="card2 note"><h2><span class="sq">!</span>Already have real groups on this computer?</h2><p style="margin:0"><b>Keep them.</b> Practice on your partner&rsquo;s computer, or only watch. Practice groups stay until the end of Session 2. You delete them on page ' + str(PG['a8']) + '.</p></div>' + '</div></div>'
     '<h2 style="margin-top:5px"><span class="sq">G</span>Our practice groups</h2><table class="fill"><tr><th style="width:14%"></th><th style="width:24%">Group name</th><th style="width:20%">Pathway</th><th>Pace, or strand and starting grade</th></tr>' +
     ''.join(f'<tr><td class="c">{i}</td><td></td><td>{pick(["Grade level", "Intervention"])}</td><td></td></tr>' for i in ('Partner A', 'Partner B')) + '</table>'
     '<p class="cap" style="font-size:11.6px">Use a group name such as Tigers. Never type student names.</p>' +
     done(f'each of you made a practice group, and you can say the order. Answers: page {PG["answers"]}.'))

# ---------------------------------------------------------------- 2b the lesson player, a first look
page('a4', act(2, 'The lesson player: a first look', 'This is the screen you teach from. Look around first. You teach with it in Session 2.', 'b') +
     shotp(P('player'), None, [(1, 590, 112), (2, 640, 838), (3, 312, 872), (4, 72, 136), (5, 1398, 172), (6, 1375, 838)]) +
     '<div class="cols" style="margin-top:6px"><div>' +
     onscreen([(1, 'Lesson parts', 'Tap one to jump to it.'), (2, 'Back and Next', 'Move one slide.'), (3, 'Slides, PDF, Both', 'PDF is the student sheet.')]) + '</div><div>' +
     onscreen([(4, 'Pens', 'Write and color on the slide. Clear wipes it.'), (5, 'Guide, Support, Tools', 'What to say, help, and tools.'), (6, 'Show answer', 'Tap it after students try.')]) + '</div></div>'
     '<p style="margin:5px 0 0"><b>Also here:</b> Whole class, 2 groups and 3 groups (top left). Print and Help (top right).</p>'
     '<div class="partbarv" style="margin-top:7px">' +
     ''.join(f'<div style="background:{c}">{n}<small>{d}</small></div>' for n, c, d in [('Warm-up', '#D9731A', 'What do we know?'), ('I Do', '#1F5FA8', 'I show.'), ('We Do', '#2E7D32', 'Together.'), ('You Do', '#C0392B', 'On your own.'), ('Exit', '#4A4F5A', 'Did we get it?')]) + '</div>'
     '<h2 style="margin-top:9px"><span class="sq">5</span>Try 5 things in your own first lesson</h2><p style="margin:-2px 0 3px">On the <b>pair page</b>, open your first lesson (number 2b). Do 4 tips open? Read them and tap <b>Next</b>.</p><div class="cols" style="margin-top:0"><div>' +
     steps(['Tap <b>We Do</b> in the lesson parts.', 'At the bottom, tap <b>Next</b>, then <b>Back</b>.', 'Tap <b>PDF</b>, then <b>Both</b>, then <b>Slides</b>. Does a box open? Tap <b>Skip</b>.']) + '</div><div>' +
     steps(['Tap <b>Pen</b>. Draw on the slide. Tap <b>Clear</b>.', 'Tap <b>Back to Home</b>.']).replace(m(2), m(5)).replace(m(1), m(4)) + '</div></div>'
     '<div class="card2"><h2>What did you see?</h2><div class="cols" style="margin-top:0"><div><b>One thing I found</b>' + '<div class="ln"><i></i></div>' * 2 + '</div><div><b>One thing I want to try</b>' + '<div class="ln"><i></i></div>' * 2 + '</div></div></div>' +
     done('both of you have opened your first lesson and come back to Home.'))

# ---------------------------------------------------------------- 3 first assessment
page('a3', act(3, 'Your first assessment', f'Give the strand assessment before you teach a strand for the first time. It shows where each student starts. Yours is named on your grade page (pages {PG["pk"]} to {PG["iv"]}).') +
     '<h2 style="margin-top:8px"><span class="m" style="width:27px;height:27px;font-size:13px">3a</span>Which are required?</h2><table><tr><th>Assessment</th><th>When</th><th></th></tr>'
     '<tr><td><b>Strand assessment</b> (Form A)</td><td>Before a strand is first taught</td><td>' + rq(True) + '</td></tr><tr><td><b>Domain assessment</b></td><td>At the end of each domain, all groups</td><td>' + rq(True) + '</td></tr>'
     '<tr><td><b>Strand retest</b> (Form B)</td><td>Intervention groups, at the end of the domain</td><td>' + rq(True) + '</td></tr><tr><td>Unit assessments, weekly quizzes, step checks</td><td>Use what helps</td><td>' + rq(False) + '</td></tr></table>' +
     roles('Open the assessment and the key.', 'Read each step out loud. Tick it.', 'Fill in card 1 on your grade page, each in your own book.') +
     '<h2 style="margin-top:6px"><span class="m" style="width:27px;height:27px;font-size:13px">3c</span>Get yours ready</h2>' +
     '<div style="display:grid;grid-template-columns:1fr 92mm;gap:12px;align-items:start"><div>' +
     steps(['Tap <b>Assessments</b> in the top bar. Scroll to <b>Intervention pathway, one page per strand</b>. Tap your strand.', 'Open the strand assessment, <b>Form A</b>. Tap <b>Paper</b>.', 'Look at the first page. How many questions are there for each grade?', 'Tap <b>Key</b>. Check one answer together.', 'Choose: <b>Paper</b> (print one for each student) or <b>On the board</b>.', 'Pick the day, and who gives it. Write it on your grade page.']) +
     '</div><div>' + shotp(P('paper'), (0, 0, 1600, 900), [(1, 975, 36), (2, 1090, 36), (3, 1215, 36), (4, 1560, 36)]) +
     '<p class="cap" style="font-size:11.6px"><span class="m p">1</span> Paper <span class="m p">2</span> On the board <span class="m p">3</span> Key <span class="m p">4</span> Print</p></div></div>'
     '<div class="card2"><h2><span class="sq">1</span>What did you find?</h2>' + row(('Questions for each grade', 1), ('Pages to print for each student', 1.3)) + ln('The first question for my grade asks students to', 'A question my students may find hard') + '</div>' +
     team('Agree one day for the whole grade, and who prints.') + why('Two are required in every domain: the strand assessment before you start, and the domain assessment at the end.') + done('card 1 on your grade page is full, and you know where the key is.'))

# ---------------------------------------------------------------- 3b starting grade + Session 1 check
GUIDE = [('Can access the lessons, even if they are low', '<b>Grade level</b>, with support. Priority or Essential gives more time'),
         ('More than 2 grades behind <b>and</b> cannot access the lessons, even with help', '<b>Intervention</b>, Short path'),
         ('1 or 2 grades behind, and cannot access the lessons, even with help', '<b>Intervention</b>, Catch-up path'),
         ('Kindergarten to Grade 2', '<b>Intervention</b> only when the student cannot access the lessons')]
SAMPLE = [('A', [3, 3, 2, 1, 0, None, None]), ('B', [3, 2, 1, 2, 0, 1, None]), ('C', [3, 1, 1, None, None, None, None])]
page('a3b', act(3, 'Where do they start?', 'You marked three strand assessments. Each score is out of 3. Find the starting grade for each student.', 'b') +
     '<div class="card2"><h2><span class="sq">R</span>How to read it</h2><ol style="margin:0;font-size:13.8px"><li>Count the right answers for each grade. <b>0 or 1 right = that grade is missed.</b></li><li>Two missed grades in a row? <b>Stop.</b> Start at <b>the first of the two</b>.</li></ol><p style="margin:3px 0 0;font-size:13px">The stop rule is a guide. A student can miss one grade and pass the next, so use your judgment.</p></div>'
     '<h2 style="margin-top:7px"><span class="sq">!</span>Try three</h2><table class="fill"><tr><th style="width:12%">Student</th>' + ''.join(f'<th style="text-align:center">{g}</th>' for g in ('PK4', 'K', '1', '2', '3', '4', '5')) + '<th style="width:26%">Starting grade</th></tr>' +
     ''.join(f'<tr><td class="c" style="text-align:center">{n}</td>' + ''.join(f'<td style="text-align:center;font-weight:700;font-size:15px;height:25px">{v if v is not None else "&ndash;"}</td>' for v in vs) + '<td></td></tr>' for n, vs in SAMPLE).replace('&ndash;', '<span style="color:var(--ink3);font-weight:400;font-size:11px">not given</span>') + '</table>'
     '<div class="card2"><h2><span class="sq">G</span>Guidelines: from the starting grade to a pathway</h2><table style="font-size:12.6px;line-height:1.3">' + ''.join(f'<tr><td style="width:43%;padding:3px 6px 3px 0">{a}</td><td style="padding:3px 0">{b}</td></tr>' for a, b in GUIDE) + '</table><p style="margin:4px 0 0;font-size:12.6px"><b>More than 2 behind:</b> Grade 5 starts at Grade 2 or lower, Grade 4 at Grade 1 or lower, Grade 3 at K or PK4. <b>These are guidelines. Decide with your grade team.</b></p></div>'
     +     '<div class="card2"><h2><span class="sq">?</span>From results to groups</h2><ol style="margin:0;font-size:13px"><li>Put the marked papers in order of starting grade. Which ones are close together?</li><li>Think about how your students work together. The whole class together is best when it works.</li><li>Make 1 to 3 groups. Choose a pathway for each group.</li></ol><p style="margin:5px 0 0">All three are in <b>Grade 4</b>. A and B keep up with help. C cannot, even with help. Which pathway?</p>' + row(('A', 1), ('B', 1), ('C', 1)) + ln('Two of them could be one group. Who, and why?') + '</div>' +
     '<div class="card2" style="background:#F6F8FC;border-color:var(--blue)"><h2><span class="act" style="display:inline-flex"><span class="t s1" style="margin:0">Session 1</span></span>Check before you go on</h2><table style="font-size:13.4px"><tr><th></th><th style="width:12%">Yes</th><th style="width:30%">Not yet: I need</th></tr>' +
     ''.join(f'<tr><td style="height:26px">{t}</td><td><i class="bxk" style="display:block;width:18px;height:18px;border:2px solid var(--ink);border-radius:4px"></i></td><td></td></tr>' for t in ['I know the order: assess, mark, make groups, teach.', 'My assessment has a day, and someone to give it and mark it.', 'We opened the paper and the key.']) + '</table>' + '</div>' +
     done(f'you have a starting grade for A, B and C. Answers: page {PG["answers"]}.'))

# ---------------------------------------------------------------- Session 2 opener
RECALL = ['A Grade 5 student is two years behind, but keeps up with help. Which pathway?', 'A student misses two grades in a row on the strand assessment. What do you do?', 'What do you do before you make real groups? Write the two steps.']
page('s2', '<div class="kick">Start here</div><div class="act"><h1>Session 2: <i>your first lesson</i></h1><span class="t s2">Session 2</span></div><p class="sub" style="margin-top:6px">In Session 1 you practiced making groups, saw the lesson player and got your first assessment ready. Now you teach.</p><hr class="rule">' + agenda(2) +
     '<div class="card2"><h2><span class="sq">1</span>What do you remember?</h2><p style="margin:0 0 4px">Do not look back. Answer alone, then check with your partner.</p>' + ''.join(f'<div style="display:flex;gap:9px;margin-top:9px;font-size:13.8px">{m(i + 1)}<div style="flex:1">{q}<div style="border-bottom:1px solid #a9a195;height:25px"></div></div></div>' for i, q in enumerate(RECALL)) + '</div>'
     '<div class="card2"><h2><span class="sq">2</span>Get ready to teach</h2>' + steps(['Change over: the other partner starts on the computer.', 'Book not open? Start from <b>Ma3loomat</b> and tap <b>My PD book</b>. Then tap <b>Site</b>: your practice groups from Session 1 are there.', 'Tap <b>Pair page</b>. Tap your grade.', f'Remember the number of your grade page (pages {PG["pk"]} to {PG["iv"]}). You fill in cards 2 and 3 in Activity 5.']) + '</div>' +
     notes(4) + done(f'both of you can see your practice groups on Home. Answers: page {PG["notes"]}.'))

# ---------------------------------------------------------------- 4 tool hunt + teach
HUNT = [('Guide', 'Read the SAY line for this problem out loud.', 'It says:'), ('Show me', 'Tap it, then <b>Next step</b>. How many steps are there?', 'Steps:'),
        ('Class echo', 'One partner says the line. The other echoes it.', 'Key word:'), ('The + on a problem', 'Bottom corner of the problem: <b>Easier</b>, <b>Same</b>, <b>Harder</b>. Tap Easier.', 'What changed:')]
page('a4b', act(4, 'Your first lesson: tool hunt', 'Four things you will use every day. Find each one on We Do 2 of your own first lesson.', 'a') +
     '<ol style="font-size:13.8px;margin-top:0"><li>On the <b>pair page</b>, open your first lesson. (On a school day: Home, <b>Lesson</b>, <b>Slides</b>, <b>Show</b>.)</li><li>Tap <b>We Do</b>. This is We Do 1, where partners talk. Tap <b>Next</b>. Stop at <b>We Do 2</b>.</li></ol>' +
     roles('Find each tool and use it.', 'Read each line of the hunt. Change over after 2.', 'Write what you find, each in your own book.') +
     '<div class="card2 hunt"><h2>Find all 4</h2><table class="fill"><tr><th style="width:5%"></th><th style="width:20%">Find</th><th>Do</th><th style="width:33%">Write</th><th style="width:7%"></th></tr>' +
     ''.join(f'<tr><td>{pm(i + 1)}</td><td><b>{a}</b></td><td>{b}</td><td style="vertical-align:top;color:var(--ink3);font-size:11.5px;height:44px">{c}</td><td><i class="bxk" style="display:block;width:18px;height:18px;border:2px solid var(--ink);border-radius:4px"></i></td></tr>' for i, (a, b, c) in enumerate(HUNT)) + '</table></div>'
     '<div class="two" style="align-items:start">' + '<div>' + shotp(P('showme'), (70, 115, 1130, 850), [(2, 770, 137)]) + '<p class="cap" style="font-size:11.6px"><span class="m p">2</span> Show me: the problem, one step at a time.</p></div>'
     '<div>' + shotp(P('plus'), (640, 575, 1140, 790), [(4, 1072, 757)]) + '<p class="cap" style="font-size:11.6px"><span class="m p">4</span> The + opens Easier, Same, Harder and Practice.</p>'
     '<p style="font-size:12.4px;margin-top:4px"><b>No + on your slide?</b> Some problems have none. Search for another lesson and go to its We Do 2. PK4 to Grade 2: <b>1 more</b>. Grades 3 to 5: <b>Factor pairs</b>.</p></div></div>' +
     early('Tap <b>Full guide</b>. What does it add? Then try the problem, and tap <b>Show answer</b> to check.') + tip('The Guide opens on <b>Must say</b>: the few lines you need. Some lessons take 2 days: <b>Day 2 starts</b> shows where to stop.') + team('Which one will help your students most in this lesson?') + notes(2) + done(f'you have found all 4. Example answers: page {PG["notes"]}.'))

# ---------------------------------------------------------------- 4b play in the tools
page('a4t', act(4, 'Play in the tools', 'A tool can solve the problem step by step, play all the steps, or let a student do them. Try one tool well.', 'b') +
     roles('Open the tool. Do each step.', 'Read the steps. Change over after step 3.', 'Say the next step before you tap.') +
     '<div style="display:grid;grid-template-columns:1fr 92mm;gap:12px;align-items:start"><div>' +
     steps(['On We Do 2, open the <b>Tools</b> tab. Tap <b>1</b> under Best tools.', 'Tap <b>Show me</b>. Before each <b>Next step</b>, ask your partner: &ldquo;What do we do next?&rdquo;', 'Go back to the start. Tap <b>Play steps</b> and watch it all.', 'Tap <b>Try it</b>. Do the steps yourself. When you see <b>Check</b>, make one mistake. What does the tool say?', 'Tap the two arrows for a larger window. Then close the tool with <b>&times;</b>.']) +
     '</div><div>' + shotp(P('tool'), (800, 112, 1600, 790), [(1, 1160, 136), (2, 1268, 278), (3, 1582, 632), (4, 1582, 752), (5, 1031, 172)]) + '</div></div>'
     '<div class="cols" style="margin-top:6px"><div>' + onscreen([(1, 'Tools tab', 'The open tools, and all tools.'), (2, 'Show me or Try it', 'The tool solves it, or the student does.')]) + '</div><div>' + onscreen([(3, 'Next step', 'One step at a time.'), (4, 'Play steps', 'All the steps, with no tapping.'), (5, 'Larger window, close', 'For the whole class to see.')]) + '</div></div>'
     '<h2 style="margin-top:9px"><span class="sq">3</span>Three ways to use a tool</h2><table class="fill"><tr><th style="width:17%">Way</th><th>Good for</th><th style="width:20%;text-align:center">I will use it in lesson 1</th></tr>' +
     ''.join(f'<tr><td class="c">{a}</td><td>{b}</td><td style="height:44px;text-align:center"><i class="bxk" style="display:inline-block;width:18px;height:18px;border:2px solid var(--ink);border-radius:4px"></i></td></tr>' for a, b in [('Show me, then Next step', 'I Do and We Do. Students say the next step before you tap.'), ('Play steps', 'Looking back at the whole problem. A student who missed a step.'), ('Try it', 'We Do and You Do. A student does the steps, and the tool checks.')]) + '</table>' +
     tip('There are two <b>Show me</b> buttons. In the <b>Guide</b>, Show me opens the steps of the problem. In a <b>tool</b>, Show me makes the picture move.') +
     '<div class="card2" style="border-style:dashed"><h2><span class="sq">+</span>Done early?</h2><p style="margin:0">Try Best tool <b>2</b>. Then decide: Show me, Play steps or Try it?</p>' + ln('A student watched, but cannot start alone', 'A student came late and missed the I Do') + '</div>' +
     done(f'you have used Show me, Play steps and Try it in one tool. Answers: page {PG["notes"]}.'))

# ---------------------------------------------------------------- 4c support
SUP = [('Concrete/visual', 'Real objects to use, then a picture. The materials are at the top.'), ('ELL access', 'Class echo: a short line that you say and students say back.'), ('Tier 2-3 access', 'The same problem, made smaller or partly done.'), ('No writing access', 'Point, tap, hold up or say the answer. PK4 to Grade 2: in every part. Grades 3 to 5: on the Homework problems.'), ('If stuck', 'One idea for this problem or this part. Some problems have none.')]
page('a4s', act(4, 'Support for every student', 'The Support tab is beside the Guide. Open it on We Do 2 of your first lesson.', 'c') +
     '<div class="card2"><h2>Choose 2 rows. Write what it says.</h2><table class="fill"><tr><th style="width:18%">In Support</th><th style="width:41%">What it gives you</th><th>What it says (choose 2)</th></tr>' + ''.join(f'<tr><td class="c">{a}</td><td>{b}</td><td style="height:44px"></td></tr>' for a, b in SUP) + '</table></div>'
     '<h2 style="margin-top:10px"><span class="sq">&#9995;</span>Try No writing access</h2><div style="display:grid;grid-template-columns:1fr 80mm;gap:12px;align-items:start"><div>' +
     steps(['PK4 to Grade 2: stay on We Do 2. <b>Grades 3 to 5:</b> tap <b>Homework</b> in the row of lesson parts, then <b>Show</b>.', 'Open <b>Support</b>. Find the purple box ' + pm(1) + '. Read the words to your partner.', 'Tap <b>On the board</b> ' + pm(2) + ', or press <b>W</b>. Tap a wrong answer. Then tap the right one.', 'Close it. Tap <b>Answer cards</b> ' + pm(3) + '. These are cards to print, cut and hold up.']) +
     '</div><div>' + shotp(P('npstrip'), (1165, 478, 1592, 722), [(1, 1388, 538), (2, 1540, 616), (3, 1352, 684)]) + '<div style="height:6px"></div>' + shotp(P('npboard'), (195, 270, 1405, 630)) + '</div></div>'
     '<div class="card2"><h2><span class="sq">!</span>One student I teach</h2><p style="margin:0">Think of one student who needs help to join in. <b>No name.</b> Choose one support for lesson 1.</p>' + ln('This student finds it hard to', 'The support I will use', 'What I will say or put on the desk') + '</div>' +
     early('Write the other rows of the table. Every row is an idea you can use on Monday.') + tip('Supports change <b>how</b> a student joins in. The math goal stays the same.') + done('you have chosen one support for one student in lesson 1.'))

LOOK = ['<b>Said</b> the SAY line', '<b>Asked</b> the ASK question, then waited', 'Used <b>Class echo</b>', 'Used <b>a tool or a support</b>', '<b>Showed the answer</b> after I tried']
page('a4c', act(4, 'Teach one We Do', 'Watch one first. Then teach one real problem from your first lesson. Your partner is the class.', 'd') +
     '<div class="card2 yt" style="padding:7px 12px"><b>Watch first.</b> Your presenter teaches one We Do. Tick what you see: <span style="display:inline-flex;gap:14px;flex-wrap:wrap;margin-top:3px">' + ''.join(f'<span><i class="bxk" style="display:inline-block;width:14px;height:14px;border:2px solid var(--ink);border-radius:3px;vertical-align:-2px"></i> {t}</span>' for t in ['Says the SAY line', 'Asks, then waits', 'Class echo', 'Show answer last']) + '</span></div>'
     
     '<div class="card2" style="border-color:var(--wedo)"><h2 style="color:var(--wedo)"><span class="sq" style="background:var(--wedo)">1</span>Plan it, alone</h2><p style="margin:0"><b>Partner A: We Do 2. Partner B: We Do 3.</b> Read the Guide. Copy only what you need. The rest stays on the screen.</p>' + ln('I will say', 'I will ask', 'The tool or support I will use') + '</div>'
     '<div class="card2" style="border-color:var(--wedo)"><h2 style="color:var(--wedo)"><span class="sq" style="background:var(--wedo)">2</span>Teach it</h2><div class="cols" style="margin-top:0"><div><b>The teacher</b><ol style="margin:2px 0 0"><li>Show the We Do slide.</li><li>Say the SAY line. Ask the ASK line. <b>Wait.</b></li><li>Use Class echo, and one tool or one support.</li><li>Tap <b>Show answer</b> last.</li></ol></div>'
     '<div><b>The class</b><ol style="margin:2px 0 0"><li>Answer as a student. <b>Make the common mistake</b> in the Guide.</li><li>Watch for the 5 things under <b>My partner saw</b>.</li><li>At the end, open your partner&rsquo;s book (on the computer: A or B at the top). Tick what you saw.</li><li>Then change over.</li></ol></div></div></div>'
     '<div class="card2"><h2><span class="sq">3</span>My partner saw</h2><div class="cols" style="margin-top:2px;grid-template-columns:1fr 1.1fr"><div class="check" style="grid-template-columns:1fr auto auto"><span></span><span class="mono">1st</span><span class="mono">2nd</span>' + ''.join(f'<span>{t}</span><i></i><i></i>' for t in LOOK) + '</div>'
     '<div>' + ln('I liked how you') + '<div class="ln"><i></i></div>' + ln('Next time, try') + '<div class="ln"><i></i></div></div></div></div>'
     '<div class="card2" style="background:#FBF7EF"><h2><span class="sq">4</span>Time left? Teach it again</h2><p style="margin:0">Teach the next We Do. Use your partner&rsquo;s note. Your partner ticks the <b>2nd</b> column.</p>' + ln('This time I changed') + '</div>' +
     why('Saying the words out loud once makes the real lesson easier. Your students hear short, clear language.') + team('Tell one other pair the SAY line you liked best.') + done('both of you have taught one We Do.'))

# ---------------------------------------------------------------- 5 options
def tile(t, d): return f'<div class="card"><h4>{t}</h4><span style="font-size:12.4px">{d}</span></div>'
page('a5', act(5, 'Your first lesson, your way', 'Whole class, 2 groups or 3 groups? Look on the site, then choose for lesson 1.') +
     '<div class="cols3" style="margin-top:4px">' + tile('Whole class', 'Everyone together, the full lesson. The instructional assistant sits with students who need help.') + tile('2 groups', 'One group is with you. The other reviews or practices. Then they change.') + tile('3 groups', 'Every group has a turn with you. The others review or practice.') + '</div>'
     '<div style="display:grid;grid-template-columns:92mm 1fr;gap:12px;align-items:start;margin-top:9px"><div>' + shotp(P('who'), (332, 120, 1090, 546)) + '</div><div>' + steps(['In your first lesson, tap <b>3 groups</b>. Tap <b>Show</b>.', 'Tap <b>Who does what</b>. The blue boxes are with you.', 'Now tap <b>2 groups</b>. What changed?', 'Tap <b>Print</b> in the top bar. Look at the pages. Do not print today.']) + '</div></div>'
     '<div class="card2"><h2><span class="sq">1</span>We choose</h2>' + pick(['Whole class', '2 groups', '3 groups']) + ln('Because') + '</div>'
     '<div class="card2"><h2><span class="sq">2</span>Who leads?</h2><p style="margin:0 0 5px"><b>Whole class:</b> fill in card 3 on your grade page. <b>2 or 3 groups:</b> fill in this table.</p><table class="fill"><tr><th style="width:20%">Group</th><th style="width:20%">Who leads</th><th>First</th><th>Then</th><th>Last</th></tr>' + '<tr><td style="height:27px"></td><td></td><td></td><td></td><td></td></tr>' * 3 + '</table></div>'
     '<div class="card2"><h2><span class="sq">3</span>What will we print? Choose all you need</h2>' + pick(['Warm-up', 'I Do', 'We Do', 'You Do', 'Exit', 'Homework', 'Extra Practice', 'Advanced Practice', 'Answer key']) + '<p style="margin:4px 0 0">Then write the copies in card 2 on your grade page.</p></div>'
     '<div class="card2"><h2><span class="sq">!</span>Which button?</h2>' + ln('You want paper for the You Do only', 'Your assistant takes one group today') + '</div>' +
     done(f'you have chosen how you teach lesson 1, and who leads. Answers: page {PG["notes"]}.'))

page('a5b', '<div class="kick">Activity 5 · Done early, or for later</div><div class="act"><h1>Every button <i>of a lesson</i></h1><span class="t s2">Session 2</span></div><p class="sub" style="margin-top:6px;max-width:none">Every lesson has the same buttons, on Home, on My Teaching and on your grade page.</p>'
     '<div style="display:grid;grid-template-columns:1fr 78mm;gap:12px;align-items:start"><div>' + shotp(P('show'), (450, 222, 1405, 525), [(1, 684, 308), (2, 1078, 308), (3, 1292, 354), (4, 730, 418), (5, 1240, 473)]) +
     '</div><div>' + onscreen([(1, 'PDF, Slides, Group, Fluency', 'Teach.'), (2, 'HW, Extra, Advanced', 'Practice.'), (3, 'Assign', 'Send parts to Seesaw or Google Classroom.'), (4, 'More resources, and small grade buttons', 'More practice, and the same skill in lower grades.'), (5, 'Show or Print', 'Each button asks which one you want.')]) + '</div></div>'
     '<div class="cols3" style="margin-top:8px">' + tile('Homework', 'What was taught, to take home.') + tile('Extra Practice', 'More problems on the same skill.') + tile('Advanced Practice', 'Harder work, done alone, for early finishers.') + '</div>'
     '<div class="card2"><h2><span class="sq">!</span>Match two more: which button?</h2>' + ln('A student finishes early and it was easy', 'A student needs the same skill, two grades lower') + '</div>'
     '<div class="cols" style="margin-top:8px"><div>' + shotp(P('print'), (8, 8, 1592, 640), [(1, 150, 48), (2, 560, 48), (3, 1400, 48)]) + '</div><div><b>Print in 3 steps.</b><p style="margin:2px 0"><span class="m p">1</span> Tick the parts. <span class="m p">2</span> See the pages. <span class="m p">3</span> Print, with the answer key after each part or at the end.</p>'
     '<p style="margin:0">Planning a whole week? On Home, tap <b>Get this week ready</b> to print it all at once.</p></div></div>'
     '<div class="card2"><h2><span class="sq">G</span>Plan for one problem</h2>' + ln('A group finishes early. They will', 'A group is stuck, and I am with another group. They will') + '</div>' + notes(5))

# ---------------------------------------------------------------- 6 fluency
page('a6', act(6, 'Number Fluency', 'A short drill of fast facts every day. Open it from the top bar, or with <b>Fluency</b> in a lesson.') +
     roles('You are the teacher. Run the drill.', 'You are the class. Write each answer on paper, or in a paper book.', 'Look at the level. Is it right for your class?') +
     '<div style="display:grid;grid-template-columns:1fr 92mm;gap:12px;align-items:start"><div>' +
     steps(['Tap <b>Number Fluency</b>. Tap your group, or your grade and level.', 'Under Run a drill, tap <b>Settings</b>. Turn on <b>Class goal and confetti</b>. (It starts turned off.) Tap <b>Close</b>.', 'Tap <b>Start today&rsquo;s round</b>. Pick 5 seconds for today. Then <b>Start the round</b>.', 'The class writes the answers. The teacher watches.', 'At the end, tap <b>Show the answer</b>. For each problem: <b>Most got it</b> or <b>Not yet</b>.']) +
     '</div><div>' + shotp(P('nf'), (165, 80, 1445, 895), [(1, 925, 158), (2, 905, 352), (3, 330, 545), (4, 755, 545), (5, 1180, 545)]) +
     '<p class="cap" style="font-size:11.6px"><span class="m p">1</span> Your groups <span class="m p">2</span> Grade and level <span class="m p">3</span> Run a drill <span class="m p">4</span> Print practice <span class="m p">5</span> Follow the ladder</p></div></div>'
     '<h2 style="margin-top:8px"><span class="sq">10</span>My answers</h2><div style="display:grid;grid-template-columns:repeat(5,1fr);gap:7px">' +
     ''.join(f'<div class="abox" style="border:2px solid var(--ink);border-radius:8px;height:50px;padding:4px">{m(i)}</div>' for i in range(1, 11)) + '</div>'
     '<div class="cols" style="align-items:start;grid-template-columns:.78fr 1.22fr"><div>' + shotp(P('nfgoal'), None) + '</div><div><div class="lab" style="margin-top:0">Thumbs up or thumbs down</div><p>The class shows thumbs. You tap once for each problem: did most of the class get it?</p><p>Meet the goal, and there is a bigger celebration at the end. Nothing is saved about students.</p>'
     '<div class="card2" style="margin-top:4px">' + '<h2>We will use it for</h2>' + pick(['Daily drill', 'Warm-up', 'Morning entry work', 'Homework']) + ln('Our first level', 'Our goal') + '</div></div></div>' +
     tip('Use it any time: a <b>warm-up</b>, <b>morning entry work</b> or <b>homework</b>. <b>Print practice</b> has sheets with keys.') + team('When will you use it this week? Done early? Change over and run a second drill.') + done('you have run one round and chosen your level.'))

# ---------------------------------------------------------------- 7 help
page('a7', act(7, 'Help and feedback', 'You do not need to remember it all. Help is on every page, and your notes decide what we fix next.') +
     '<div class="cols" style="align-items:start"><div class="card2" style="margin:0"><h2><span class="sq">?</span>Get help</h2>' + shotp(P('help'), (1165, 0, 1600, 470), [(1, 1545, 125), (2, 1290, 205)], w='72mm', style='margin:0 auto 6px;') +
     onscreen([(1, 'Show me this page', 'Lights up each part of the page.'), (2, 'How do I...', 'Short steps for one job.'), ('+', 'How the curriculum works', 'At the bottom of Help: the big picture, and 3 guides to print.')]) + '</div>'
     '<div class="card2" style="margin:0"><h2><span class="sq">F</span>Send feedback</h2>' + shotp(P('feedback'), (560, 195, 1040, 730), [(1, 706, 277), (2, 766, 367), (3, 652, 457), (4, 985, 620)], w='72mm', style='margin:0 auto 6px;') +
     onscreen([(1, 'Something wrong?', 'Pick any that fit.'), (2, 'What works, or an idea', 'Tell us what to keep.'), (3, 'Your note', 'Say what should change. Your name is optional.'), (4, 'Send', 'It goes to the site team.')]) + '</div></div>'
     '<div class="card2"><h2><span class="sq">W</span>Where is the Feedback button?</h2><table><tr><td><b>On a page of the site</b></td><td>Feedback, bottom right.</td></tr><tr><td><b>On one problem</b></td><td>The speech bubble at the corner of the problem.</td></tr><tr><td><b>In a lesson</b></td><td>More, then Feedback.</td></tr></table></div>'
     '<div class="card2"><h2>Do both now</h2><p style="margin:0"><b>Partner A:</b> open Help and find one answer. <b>Partner B:</b> send one real note about your first lesson. Then write both here.</p>' + ln('We looked up', 'We sent') + '</div>' +
     tip('Never write a student&rsquo;s name in feedback.') + done('one real note is sent.'))

# ---------------------------------------------------------------- 8 ready check + Drive
page('a8', act(8, 'Ready check', 'Delete your practice groups. Then tick what is ready, and write a day beside anything that is not.') +
     '<div class="card2"><h2><span class="sq">D</span>Delete your practice groups</h2><div style="display:grid;grid-template-columns:1fr 92mm;gap:12px;align-items:start"><div>' +
     steps(['Tap <b>My Teaching</b>, then <b>My groups</b>.', 'At the bottom, tap <b>Delete my groups</b>.', 'Read the names. Are they practice? Tap <b>Yes, delete them</b>.']) + '</div><div>' + shotp(P('delgroups'), DELBOX) + '</div></div><p style="margin:4px 0 0;font-size:13px">Home now shows your class with no groups. The next step is the strand assessment. <b>Real groups? Keep them.</b></p></div>' +
     '<div class="card2"><h2>Ready to teach?</h2><table class="fill"><tr><th style="width:7%"></th><th>Tick what is true</th><th style="width:8%">Yes</th><th style="width:19%">Not yet: by</th></tr>' +
     ''.join(f'<tr><td>{m(i + 1)}</td><td>{t}</td><td></td><td></td></tr>' for i, t in enumerate([
         'We can open the site from Ma3loomat, in its own tab.', 'My practice groups are deleted.', 'I know when I make my real groups.', 'Card 1 on our grade page is full: the day, who gives it and who marks it.', 'The assessment papers are printed, or we will show it on the board.',
         'We have opened our first lesson, and each of us taught one We Do.', 'We know who does what: teacher and instructional assistant.', 'We chose whole class, 2 groups or 3 groups.', 'We picked our Number Fluency level.', 'We know where Help and Feedback are.'])) + '</table></div>'
     '<div class="card2"><h2><span class="sq">1</span>Monday</h2>' + ln('The first thing I will do on Monday, January 4', 'I make my real groups on this day, after the strand assessment') + '</div>'
     '<div class="drive"><h2 style="margin:0 0 4px">Find the lessons on Google Drive</h2><p style="margin:0 0 3px">In <b>Shared drives</b>, open the Awsaj Elementary hub, then <b>Math Curriculum PK-5</b>, then <b>Awsaj Math Curriculum 2026-27</b>.</p>'
     '<ol style="margin:0;font-size:13px"><li>Open <b>01 Calendars and pacing</b>, then your grade, then the calendar file. Choose the tab for your pace.</li><li>Find this week. The last column gives the lesson&rsquo;s folder.</li><li>Open that folder in <b>02 Lessons</b>: grade, then unit, then lesson.</li></ol>'
     '<p style="margin:3px 0 0"><b>Intervention:</b> folder 03. <b>Assessments:</b> folder 04. <b>Know the name?</b> Type it in the Drive search box.</p></div>'
     + done(f'every line above has a tick or a day. Then fill in the exit ticket (page {PG["exit"]}).'))

# ---------------------------------------------------------------- grade pages
GC = {'PK4': ('#F2C8A0', '#1A1614'), 'Kindergarten': ('#F6C96A', '#1A1614'), 'Grade 1': ('#E86A5C', '#1A1614'), 'Grade 2': ('#9AB88B', '#0F1C10'), 'Grade 3': ('#7A9AC2', '#1A1614'), 'Grade 4': ('#C291B8', '#1A1614'), 'Grade 5': ('#8B7FC0', '#1A1614')}
KEYS = dict(zip(GC, ['pk', 'k', 'g1', 'g2', 'g3', 'g4', 'g5']))
SL = {'Counting and Place Value': 'counting-place-value', 'Measurement': 'measurement', 'Fractions, Decimals and Percentages': 'fractions-decimals-percentages', 'Statistics and Data': 'statistics-data'}
def band(big, h, sub, c): return f'<div class="gband" style="background:{c[0]};color:{c[1]}"><span class="big">{big}</span><div><div class="kick">Our ready page</div><h1>{h}</h1><p style="margin:3px 0 0;font-size:13px">{sub}</p></div></div>'
NOTE = {'PK4': 'PK4 lessons start again on Sun 10 Jan. Give this one in the first week, from Mon 4 Jan. Then make your groups.',
        'Grade 1': 'Give it before the first Measurement lesson. Then make your groups, before Thu 7 Jan. Statistics and Data comes later, in February.', 'Grade 2': '<b>Given before the holiday?</b> Make your groups from those papers. <b>Not given yet?</b> Give it Mon 4 Jan, make your groups the same day, and teach lesson 1 on Tue 5 Jan. Statistics and Data comes later, from late February.',
        'Grade 3': 'The required <b>domain assessment</b> for Operations and Algebraic Thinking comes first (Thu 7 Jan). Until then, teach the whole class, or keep your groups. Then give this one and make new groups.',
        'Grade 5': 'The required <b>domain assessment</b> for Fractions is on Thu 14 Jan. Until then, teach the whole class, or keep your groups. Then give this one and make new groups. <b>Priority</b> starts Measurement on Thu 7 Jan, so it takes this one first.',
        'Kindergarten': 'Measurement and Data is the domain now. <b>Given before the holiday?</b> Make your groups from those papers. <b>Not given yet?</b> Give it Mon 4 Jan, make your groups the same day, and teach lesson 1 on Tue 5 Jan. The domain assessment is on Tue 26 Jan.', 'Grade 4': 'Fractions is the domain now. <b>Given before the holiday?</b> Make your groups from those papers. <b>Not given yet?</b> Give it Mon 4 Jan, make your groups the same day, and teach lesson 1 on Tue 5 Jan.'}
def planner():
    return ('<div class="card2"><h2>' + m(3) + 'Who does what in lesson 1</h2><table class="fill tight" style="border-width:1.5px"><tr><th style="width:15%">Part</th><th style="width:42%">Teacher</th><th>Instructional assistant</th></tr>' +
            ''.join(f'<tr><td class="c" style="color:{c}">{t}</td><td style="height:19px;padding:2px 8px"></td><td></td></tr>' for t, c in [('Warm-up', '#B85C0E'), ('I Do', '#1F5FA8'), ('We Do', '#2E7D32'), ('You Do', '#C0392B'), ('Exit', '#4A4F5A')]) + '</table></div>')
def give(f):
    if all(f[p]['given'] for p in f): return ''
    ds = [(p, nice(f[p]['give'])) for p in ('Standard', 'Priority', 'Essential')]
    return f'<p style="font-size:13px;margin-top:3px"><b>Give it on:</b> ' + (ds[0][1] if len({d for _, d in ds}) == 1 else ' · '.join(f'{p} {d}' for p, d in ds)) + '</p>'
for g in FS['grades']:
    n = g['grade']; first = g['assessments'][0]; s = first['name'].split(' strand assessment')[0]; f = g['first']
    big = {'PK4': 'PK4', 'Kindergarten': 'K'}.get(n, n[-1])
    rows = ''.join(f'<tr><td class="c">{p}</td><td><b>{f[p]["title"]}</b></td><td class="mono" style="white-space:nowrap">{nice(f[p]["teach"])}</td><td style="text-align:center"><i class="bxk" style="display:inline-block;width:18px;height:18px;border:2px solid var(--ink);border-radius:4px"></i></td></tr>' for p in ('Standard', 'Priority', 'Essential'))
    page(KEYS[n], band(big, 'Our first assessment <i>and first lesson</i>', f'{n} team · card 1 is for Activity 3, cards 2 and 3 for Activity 5. Intervention: page {PG["iv"]}.', GC[n]) +
         '<div class="card2"><h2>' + m(1) + 'Our first assessment</h2><div style="display:grid;grid-template-columns:1fr 38mm;gap:12px;align-items:start"><div>'
         f'<p style="font-size:17px;margin:2px 0"><b>{s}</b></p><p>{rq(True)} Strand assessment, Form A. 3 questions for each grade.</p><p style="font-size:13px">{NOTE[n]}</p>' + give(f) +
         row(('Day', 1), ('Who gives it', 1.4)) + row(('Paper or board', 1.2), ('Copies', .8)) + row(('Who marks it', 1), ('We make our groups on', 1.3)) + '</div>'
         f'<img class="thumb" src="../img/book-a-{SL[s]}.jpg" alt=""></div></div>'
         '<div class="card2"><h2>' + m(2) + 'Our first lesson</h2><p style="margin:0 0 5px">Tick the pace you think fits. You choose again after the assessment. Each pace can start with a different lesson.</p><table class="fill" style="border-width:1.5px"><tr><th style="width:15%">Pace</th><th>Lesson</th><th style="width:15%">First day</th><th style="width:9%">Ours</th></tr>' + rows + '</table>'
         '<div style="display:grid;grid-template-columns:1fr 38mm;gap:12px;align-items:start;margin-top:6px"><div>' + ln('The "I can" line', 'Tool or materials to get ready', 'Sheets to print') + row(('Copies', 1), ('Who prints', 1.6)) + '<p style="font-size:12.4px;margin-top:8px">Your words for We Do 2 or We Do 3 are on page ' + str(PG['a4c']) + '. The common mistake is always in the Guide.</p>' + '</div>'
         f'<div><img class="thumb" src="../img/book-l-{n.replace(" ", "").lower()}.jpg" alt=""><p class="cap">Student sheet, Standard pace</p></div></div></div>' + planner() +
         '<p class="cap" style="margin-top:auto;font-size:11.2px">Students start on Monday, January 4. With no groups yet, Home shows the Standard lesson for your class.</p>')

IV = FS['intervention']; G7 = list(GC)
page('iv', band('+', 'Intervention: our first assessment <i>and first lesson</i>', 'Any grade. Use this page for a group on the Intervention pathway.', ('#5B3FA0', '#fff')) +
     '<div class="card2"><h2>' + m(1) + 'Our first assessment</h2><p>' + rq(True) + 'The strand assessment, Form A, for the strand your grade is teaching. It shows the starting grade. Give it first, then make the group, then teach lesson 1.</p>' +
     row(('Strand', 1.6), ('Day', .8), ('Who gives it', 1)) + row(('Starting grade', 1), ('This group follows the calendar of Grade', 1.6)) + '</div>'
     '<div class="card2"><h2>' + m(2) + 'Our first lesson</h2><p style="margin-bottom:5px">Find your strand and the starting grade. This is lesson 1 on the <b>Short path</b>. Choose yours.</p>'
     '<table class="fill" style="border-width:1.5px;font-size:12px"><tr><th style="width:14%">Starts at</th>' + ''.join(f'<th>{s}</th>' for s in IV) + '</tr>' +
     ''.join(f'<tr><td class="c">{g}</td>' + ''.join(f'<td>{IV[s][g]["title"]}</td>' for s in IV) + '</tr>' for g in G7) + '</table>'
     '<p class="cap" style="font-size:11.4px">These are the 3 strands in use in January. For another strand, tap Intervention in the top bar, then the strand.</p>' + '<p style="margin:5px 0 3px"><b>Guidelines for the path, from the strand assessment.</b> 1 or 2 grades behind: <b>Catch-up path</b>, a short version of each lesson. 3 or more: <b>Short path</b>. After a step check that is not passed yet: <b>Full path</b>. On the Catch-up path the first lesson can be a different one: Home shows it.</p>' + '<div style="display:flex;gap:6px;align-items:center"><b style="font-size:13px">Our path</b>' + pick(['Catch-up', 'Short', 'Full']) + '</div>' + ln('Our first lesson', 'Tool or materials to get ready') + '</div>'
     '<div class="card2"><h2><span class="sq">P</span>How long does the group stay?</h2><div class="cols3">' +
     tile('1 · Teach', 'Teach the lessons in order until the grade level group finishes its domain.') + tile('2 · Assess', 'Give the strand retest (Form B) and the domain assessment. Both are required.') + tile('3 · Look again', 'Stay, or move to grade level. At every new domain, assess again and make new groups.') + '</div></div>' + notes(2))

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
      '<div class="gsec"><h3>' + m(3) + 'The night before</h3><ul><li>Read the Guide for the I Do and the first We Do.</li><li>Open Best tool 1 and try it.</li><li>Print the parts you need. Get the real objects ready.</li><li>Agree with your partner: who sits where, who takes which group.</li></ul></div>' +
      '<div class="gsec"><h3>' + m(4) + 'After the lesson</h3><p style="margin:0">Tap <b>Finish lesson</b>, or <b>Taught</b> on My Teaching. The next lesson moves up. Look at the exit tickets and choose one small thing to go over tomorrow.</p></div>' +
      tip('ELL and SPED: fewer words, the same words, and a picture or a tool for every idea.') + notes(5))

gpage('player', 'The lesson screen', 'Every button, by place.',
      shotp(P('support'), None, [(1, 225, 47), (2, 590, 112), (3, 72, 136), (4, 1250, 172), (5, 100, 852), (6, 1300, 852)]) +
      '<div class="cols"><div><div class="gsec"><h3>' + pm(1) + 'Top bar</h3><p style="margin:0">Back to Home · <b>Lesson | Fluency</b> · Resources · Print · the highlighter button (marks the part on screen to print) · Help · More.</p></div>'
      '<div class="gsec"><h3>' + pm(2) + 'Lesson parts</h3><p style="margin:0">Whole class, 2 groups, 3 groups · Yesterday&rsquo;s HW · Warm-up · I Do · We Do · You Do · Exit · Extra Practice · Advanced Practice · Homework · Finish lesson · Stations timer · Lesson clock.</p></div>'
      '<div class="gsec"><h3>' + pm(3) + 'Pens</h3><p style="margin:0">Pointer · Pen · Highlight · Magic (tap a part of a picture to color it) · Board · Zoom in and out · Focus · Undo · Redo · Full screen.</p></div></div><div>'
      '<div class="gsec"><h3>' + pm(4) + 'Guide, Support, Tools</h3><p style="margin:0"><b>Guide:</b> Show me, Class echo, Best tools, Say, Ask, Look for, Common mistake. <b>Support</b> (shown here): Concrete/visual, ELL access, Tier 2-3 access, If stuck. <b>Tools:</b> all tools. <b>Aa</b> changes the text size.</p></div>'
      '<div class="gsec"><h3>' + pm(5) + 'Bottom left</h3><p style="margin:0"><b>Slides</b>, <b>PDF</b> (the student sheet, with the same pens) or <b>Both</b>, side by side.</p></div>'
      '<div class="gsec"><h3>' + pm(6) + 'Bottom right</h3><p style="margin:0"><b>Clear</b> what you wrote · <b>Show answer</b>. Above them, <b>Unit</b> lists every lesson in the unit.</p></div></div></div>'
      '<div class="gsec"><h3>' + m(7) + 'On each problem</h3><p style="margin:0">Bottom corner: the speech bubble sends feedback about this problem. The <b>+</b> has <b>Easier</b>, <b>Same</b> (new numbers), <b>Harder</b> and <b>Practice</b> (a page of problems like this one, with a key).</p></div>' +
      tip('In More, tap the pin beside a button to keep it on the toolbar. <b>Replay the tour</b> shows the screen again.'))

gpage('support', 'Help for each student', 'What you see, what to open, and what to do. All of it is in the lesson.',
      '<table class="fill"><tr><th style="width:31%">The student</th><th style="width:27%">Open</th><th>Do this</th></tr>' + ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>' for a, b, c in [
          ('is new to English', 'Support: <b>ELL access</b>', 'Say the Class echo line. The class says it back. Point to the picture.'),
          ('does not know how to start', 'Tools: <b>Show me</b>', 'Do the first step together. Ask: &ldquo;What do we do next?&rdquo;'),
          ('missed a step', 'Tools: <b>Play steps</b>', 'Watch it all once. Then the student tells you the steps.'),
          ('can watch, but not do it alone', 'Tools: <b>Try it</b>', 'The student does each step. The tool checks it.'),
          ('needs something to hold', 'Support: <b>Concrete/visual</b>', 'Put the materials on the desk. Follow the steps.'),
          ('finds the numbers too big', 'The <b>+</b> on the problem: <b>Easier</b>', 'Same skill, smaller step. Then go back to the first problem.'),
          ('needs a smaller part', 'Support: <b>Tier 2-3 access</b>', 'Do the smaller or partly done problem first.'),
          ('cannot write yet', 'Support: <b>No writing access</b>', 'The student points, taps, holds up a card or says it. Grades 3 to 5: tap Homework, then Show.'),
          ('has a gap from an earlier grade', 'The <b>small grade buttons</b> in the lesson row', 'Use the same skill in a lower grade.'),
          ('is still stuck', 'Support: <b>If stuck</b>', 'Try the one idea for this problem or this part.'),
          ('finished, and it was easy', '<b>Harder</b>, or <b>Advanced Practice</b>', 'A harder one of the same kind, or a page to do alone.')]) + '</table>' +
      '<div class="cols"><div class="gsec"><h3>' + m(1) + 'Before the lesson</h3><ul><li>Open Support for the first We Do.</li><li>Put the materials on the desk.</li><li>Print answer cards for students who cannot write yet.</li></ul></div>'
      '<div class="gsec"><h3>' + m(2) + 'For the instructional assistant</h3><ul><li>Choose <b>one</b> support for one or two students.</li><li>Use the same short words as the teacher.</li><li>Help less each time. Let the student try first.</li></ul></div></div>' +
      tip('Start with the real problem. Add one support when the student needs it. Take it away when they do not.') + notes(5))

gpage('groups', 'Teaching in groups', 'Whole class, 2 groups or 3 groups. The buttons are at the start of the lesson parts row.',
      '<div class="cols3"><div class="gsec" style="margin:0"><h3>Whole class</h3><p style="margin:0">Everyone together, the full lesson. The instructional assistant sits with students who need help.</p></div><div class="gsec" style="margin:0"><h3>2 groups</h3><p style="margin:0">One group is with you. The other reviews or practices. Then they change.</p></div><div class="gsec" style="margin:0"><h3>3 groups</h3><p style="margin:0">Every group has a turn with you. The site shows how long each turn is.</p></div></div>'
      '<h2 style="margin-top:9px"><span class="sq">O</span>The order, for every domain or strand</h2>' + order() +
      '<h2 style="margin-top:9px"><span class="sq">3</span>Who does what: 3 groups</h2>' + shotp(P('who'), (332, 120, 1090, 546), w='98mm', style='margin:0 auto;') +
      '<div class="cols"><div class="gsec"><h3>' + m(1) + 'Set it up</h3><ol><li>On Home, tap <b>Lesson</b>, then <b>Group</b>.</li><li>Choose 2 groups or 3 groups. Tap <b>Print</b> for the papers.</li><li>Tap <b>Show</b> to open the group lesson.</li><li>Tap <b>Who does what</b>. Leave it on the board while groups move.</li></ol></div>'
      '<div class="gsec"><h3>' + m(2) + 'Who goes in which group</h3><ul><li>Give the strand assessment first, and mark it.</li><li>Put students together whose starting grades are close.</li><li>Think about how they work together.</li><li>Make 1 to 3 groups. Teach the whole class together when you can.</li></ul></div></div>'
      '<h2><span class="sq">P</span>Our group plan</h2><table class="fill"><tr><th style="width:18%">Group</th><th>First</th><th>Second</th><th>Third</th><th style="width:20%">Adult</th></tr>' + '<tr><td></td><td></td><td></td><td></td><td></td></tr>' * 3 + '</table>' +
      tip('New domain or strand? Assess again, then make new groups: My Teaching, then <b>My groups</b>.'))

gpage('when', 'When to assess', 'Every assessment has its own day. My Teaching shows what is coming for each group.',
      '<table style="font-size:13px"><tr><th></th><th>When</th><th>Assessment</th><th></th><th>What it tells you</th></tr>' +
      ''.join(f'<tr><td>{m(i + 1)}</td><td>{a}</td><td><b>{b}</b></td><td>{rq(r)}</td><td>{c}</td></tr>' for i, (a, b, r, c) in enumerate([
          ('Before a strand is first taught', 'Strand assessment, Form A', True, 'Where each student starts'), ('First day of a unit', 'Unit pre-assessment', False, 'What to skip or slow down'), ('End of the week', 'Weekly quiz', False, 'Gaps, early'),
          ('Last lesson day of a unit', 'End of unit assessment', False, 'Did they learn the unit?'), ('End of a domain, all groups', 'Domain assessment', True, 'Did they learn the domain?'), ('End of a domain, Intervention groups', 'Strand retest, Form B', True, 'How much they grew')])) + '</table>'
      '<div class="cols" style="align-items:start"><div>' + shotp(P('myteaching'), (245, 690, 925, 1150), [(1, 545, 720), (2, 477, 829), (3, 612, 829), (4, 744, 829), (5, 489, 904)]) + '</div><div><div class="lab" style="margin-top:0">On My Teaching</div>' +
      onscreen([(1, 'Upcoming assessment', 'The next one for this group, and the day.'), (2, 'Paper', 'Print one for each student.'), (3, 'On the board', 'Show it to the class.'), (4, 'Key', 'Check the answers.'), (5, 'Mark given', 'Tap it when you are done.')]) + '</div></div>'
      '<h2 style="margin-top:10px"><span class="sq">U</span>Move through a unit</h2><div class="cols3" style="gap:8px">' + tile('1 · Open', 'Today&rsquo;s lesson is the big tile on My Teaching.') + tile('2 · Teach', 'Tap Slides, then Show.') + tile('3 · Taught or Skip', 'The next lesson moves up.') + tile('4 · Weekly quiz', 'Skipped in an assessment week.') + tile('5 · End of unit', 'Suggested.') + tile('6 · End of domain', 'Required. Then assess the next strand, and make new groups.') + '</div>'
      '<div class="gsec" style="margin-top:9px"><h3>Tracking scores</h3><p style="margin:0">The site keeps no student data. Download the class tracker for your grade from the <b>Assessments</b> page, keep it on the school Drive, and fill in the scores yourself.</p></div>' + notes(4))

gpage('start', 'Getting started', 'For a new computer, a new partner, or a day when you forget.',
      '<div class="cols" style="margin-top:0"><div class="gsec"><h3>' + m(1) + 'Get to the site</h3><ol><li>Open <b>Ma3loomat</b>, <b>Elementary</b>, <b>Elementary Math</b>.</li><li>Tap <b>Open the site in its own tab</b>.</li><li>Use the same browser each time. Your groups are saved there.</li><li>If Ma3loomat does not open, type <b>awsajmath.cultivatingthedigital.org</b></li></ol></div>'
      '<div class="gsec"><h3>' + m(2) + 'Set up</h3><ol><li>On Home, tap <b>Start</b> or <b>Continue the set-up</b>.</li><li>Your name and grades.</li><li>The week.</li><li>Give the strand assessment and mark it.</li><li>Then 1 to 3 groups. Save.</li></ol></div></div>' +
      shotp(P('home'), (0, 65, 1600, 270), [(1, 26, 112), (2, 545, 146), (3, 1545, 150), (4, 992, 108), (5, 1475, 85)]) +
      '<div class="cols"><div>' + onscreen([(1, 'Your groups', 'Each group and what is next for it.'), (2, 'Lesson', 'Opens every button for today&rsquo;s lesson.'), (3, 'Paper', 'Opens the next assessment.')]) + '</div><div>' + onscreen([(4, 'Get this week ready', 'Prints a whole week at once.'), (5, 'Open Your groups', 'Goes to My Teaching.')]) + '</div></div>'
      '<div class="cols"><div class="gsec"><h3>' + m(3) + 'Teach today</h3><ol><li>Home: tap <b>Lesson</b> beside your group.</li><li>Tap <b>Slides</b>, then <b>Show</b>.</li><li>Tap <b>Full screen</b> for the board.</li><li>At the end: <b>Finish lesson</b>.</li></ol></div>'
      '<div class="gsec"><h3>' + m(4) + 'A different computer?</h3><p style="margin:0">Groups stay on the computer where you made them. On that computer: My Teaching, <b>Use on another computer</b>. Open the link on the new one.</p></div></div>'
      '<div class="cols" style="margin-top:0"><div class="gsec"><h3>' + m(5) + 'Find any lesson</h3><p style="margin:0">Type a word in <b>Search</b> in the top bar, or tap your grade, then the domain and the unit.</p></div><div class="gsec"><h3>' + m(6) + 'Stuck?</h3><p style="margin:0">Tap <b>Help</b> on any page. For something wrong or missing, tap <b>Feedback</b>.</p></div></div>' + notes(5))

# ---------------------------------------------------------------- planner, notes
page('plan', '<div class="kick">After today</div><h1>Our first <i>two weeks</i></h1><p class="sub">Copy the days from your grade page. With groups, My Teaching shows them too. Plan the next week with your partner.</p><hr class="rule">' + ''.join(
     f'<h2 style="margin-top:8px"><span class="sq">{w}</span>Week {w}</h2><table class="fill"><tr><th style="width:15%">Day</th><th>Lesson or assessment</th><th style="width:21%">Groups</th><th style="width:22%">To print or get ready</th></tr>' + ''.join(f'<tr><td class="c">{d}</td><td style="height:55px"></td><td></td><td></td></tr>' for d in ds) + '</table>'
     for w, ds in ((1, ('Mon 4 Jan', 'Tue 5 Jan', 'Wed 6 Jan', 'Thu 7 Jan')), (2, ('Sun 10 Jan', 'Mon 11 Jan', 'Tue 12 Jan', 'Wed 13 Jan', 'Thu 14 Jan')))) +
     '<div class="card2"><h2><span class="sq">+</span>Try one new thing each week</h2><div style="display:flex;flex-wrap:wrap;gap:4px">' + ''.join(f'<span class="pk">{t}</span>' for t in ['Show me', 'Class echo', 'Easier, Same, Harder', 'Magic color', 'Board', '3 groups', 'Stations timer', 'Support tab', 'Both view', 'Practice page', 'Get this week ready', 'Assign']) + '</div>' + row(('Week 1 we try', 1), ('Week 2 we try', 1)) + '</div>' + '<div style="flex:1"></div>')
# ---------------------------------------------------------------- answers
def at(rows): return '<table style="font-size:12.6px">' + ''.join(f'<tr><td style="width:23%"><b>{a}</b></td><td>{b}</td></tr>' for a, b in rows) + '</table>'
def ah(n, t): return f'<h2 style="margin-top:6px"><span class="m" style="width:27px;height:27px;font-size:13px">{n}</span>{t}</h2>'
page('answers', '<div class="kick">Answers</div><h1>Answers: <i>Session 1</i></h1><p class="sub">Try first, then check. These are recommendations: your judgment and your class decide.</p><hr class="rule">' +
     ah(1, 'Sort the students') + at([('A · Amal', '<b>Grade level.</b> Give Advanced Practice when Amal finishes early.'), ('B · Yousef', '<b>Grade level.</b> Use the Support tab. Language is not a math gap.'), ('C · Noor', '<b>Intervention</b>, Fractions, from Grade 2. More than 2 years behind, and cannot access Grade 5 lessons.'), ('D · Hamad', '<b>Grade level.</b> Low, but can access the lessons with help. If that stops: Intervention, on the Catch-up path.')]) +
     ah('1b', 'Which pace?') + at([('A · B · C · D', '<b>Standard</b> · <b>Priority</b> · <b>Essential</b> · Move up to <b>Standard</b>')]) +
     ah(2, 'How groups are made') + '<p style="margin:0;font-size:12.6px">' + ' '.join(f'<b>{i + 1}</b> {t}.' for i, t in enumerate(ORDER)) + '</p>' +
     ah('3b', 'Where do they start?') + at([('Student A', '<b>Grade 2.</b> Grade 2 and Grade 3 are two missed grades in a row.'), ('Student B', '<b>Grade 3.</b> Grade 1 is missed, but Grade 2 is not. Grade 3 and Grade 4 are the two in a row.'), ('Student C', '<b>Kindergarten.</b> Kindergarten and Grade 1 are missed.'), ('In Grade 4', '<b>A and B:</b> 2 grades and 1 grade behind. Grade level, with support, in one group. <b>C:</b> more than 2 behind. Intervention, Short path, because C cannot access the lessons.')]) + notes(9, 'From my grade team'))

page('notes', '<div class="kick">Answers</div><h1>Answers: <i>Session 2</i></h1><hr class="rule">' +
     ah('S2', 'What do you remember?') + at([('1', '<b>Grade level.</b> Intervention is for students more than 2 years behind <b>and</b> who cannot access the lessons.'), ('2', 'Stop. Start at the first of the two missed grades.'), ('3', 'Give the <b>strand assessment</b>. Then <b>mark it</b> and find each starting grade.')]) +
     ah(4, 'Tool hunt') + '<p style="margin:0 0 2px">Yours depend on your lesson. Example: Grade 3, Find the rule in an input-output table, We Do 2.</p>' + at([('Say', '&ldquo;Check add, then check multiply.&rdquo;'), ('Show me', '7 steps'), ('Class echo', 'Key word: rule. &ldquo;A rule must work for every pair.&rdquo;'), ('The +', 'This problem has none. In Factor pairs, Easier changes 28 to a smaller number, such as 12.')]) +
     ah('4b', 'Play in the tools') + at([('After a mistake', '&ldquo;Not yet&rdquo;, with a hint. After a second try: <b>Show this step</b>.'), ('Which way?', 'Cannot start alone: <b>Try it</b>, with step 1 done together. Came late: <b>Play steps</b>, then Try it.')]) +
     ah(5, 'Which button?') + at([('Finished early, easy', 'Advanced (Advanced Practice)'), ('Same skill, lower grade', 'The small grade button beside More resources'), ('Paper, You Do only', 'PDF, then Print. Tick only You Do.'), ('Assistant takes a group', 'Group, then 2 groups or 3 groups')]) + notes(9, 'What I want to remember'))

# ---------------------------------------------------------------- exit ticket
B = 'style="width:32px;height:32px;font-size:16px"'
def big(n, t, body): return f'<div class="exq yt" style="display:flex;gap:10px;align-items:flex-start"><span class="m" {B}>{n}</span><div style="flex:1"><b style="font-size:16px">{t}</b>{body}</div></div>'
L3 = '<div class="wl" style="margin-left:0;height:29px"></div>' * 3
page('exit', '<div class="kick">Last page</div><h1>Exit ticket</h1><p class="sub"><b>On the computer:</b> fill this in, then tap <b>Download my book</b>. <b>On paper:</b> give this page to your presenter.</p>' + row(('Grades I teach', 1), ('Teacher or instructional assistant', 1.5)) +
     big(1, 'My first assessment is on this day. I make my real groups after it.', row(('Day', 1), ('My first lesson', 2))) + big(2, 'One thing I will try this week:', L3) + big(3, 'One question I still have:', L3) +
     big(4, 'How ready do I feel to teach my first lesson?', '<div class="rate" style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:10px">' + ''.join(f'<div style="border:2px solid var(--ink);border-radius:10px;padding:12px 6px;text-align:center;font:600 15px Archivo"><span style="font:700 22px Fraunces;display:block">{n}</span>{t}</div>' for n, t in [(1, 'Not yet'), (2, 'A little'), (3, 'Mostly'), (4, 'Ready')]) + '</div>') +
     big(5, 'What would help me most next?', '<div style="margin-top:6px">' + ''.join(f'<span class="pk" style="font-size:14px;padding:4px 12px;margin:3px">{t}</span>' for t in ['Making groups', 'The lesson screen', 'Tools', 'Teaching in groups', 'Assessments', 'Number Fluency', 'Someone to watch a lesson']) + '</div>') +
     '<div style="margin-top:auto;text-align:center;font:400 italic 22px Fraunces;color:var(--blue)">Thank you. Have a great first week.</div>')

# ---------------------------------------------------------------- write
ids = [p[0] for p in PAGES]
for k, v in PG.items(): assert ids.index(k) + 1 == v, (k, v, ids.index(k) + 1)
assert len(PAGES) % 4 == 0, 'a folded booklet needs a multiple of 4 pages'
out = ['<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Jan 3 PD Static: Teacher</title><link rel="stylesheet" href="book.css"></head><body>']
USED = set()   # the ids of the places to write in (marks.py)
for n, (pid, cls, body, foot) in enumerate(PAGES, 1):
    ft = f'<div class="foot"><span><b>Elementary Math</b> · PD book</span>{nav(pid)}<span class="pn">{n}</span></div>' if foot else f'<div class="foot navonly">{nav(pid)}</div>'
    out.append(f'<section class="page {cls}" id="{pid}" data-n="{n}">{tabs(pid, mark(pid, body, USED))}{ft}</section>')
open(os.path.join(HERE, 'book.html'), 'w').write('\n'.join(out) + '</body></html>\n')
print(len(PAGES), 'pages')
