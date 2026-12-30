#!/usr/bin/env python3
"""Build the 45-minute interactive PD: the deck (index.html), the presenter's run sheet (run-sheet.html) and the pair page
(../index.html). Edit SLIDES here, then: python3 pd/session/deck/build.py
The first assessment and first lesson of each grade come from first-steps.json (read from the school calendar for a date);
replace that file and build again if the PD date changes. Activities 0 to 8 match the PD book (pd/session/book)."""
import html, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
FS = json.load(open(os.path.join(HERE, 'first-steps.json'), encoding='utf-8'))
SITE = 'https://awsajmath.cultivatingthedigital.org'
E = html.escape
COL = {'PK4': '#F2C8A0', 'K': '#F6C96A', '1': '#E86A5C', '2': '#9AB88B', '3': '#7A9AC2', '4': '#C291B8', '5': '#8B7FC0', 'Int': '#7FBFB4'}
SHORT = {'PK4': 'PK4', 'Kindergarten': 'K', 'Grade 1': '1', 'Grade 2': '2', 'Grade 3': '3', 'Grade 4': '4', 'Grade 5': '5'}
# (name, minutes); the sum is 45
PARTS = [('Welcome', 3), ('Pathways', 6), ('Make your groups', 7), ('Your first assessment', 6), ('Your first lesson', 11),
         ('Lesson and group options', 4), ('Number Fluency', 4), ('Help and feedback', 2), ('Ready check', 2)]
assert sum(m for _, m in PARTS) == 45

# what the grade pickers and the pair page show
DATA = [{'k': SHORT[g['grade']], 'name': g['grade'],
         'tests': [{'t': a['name'].replace(' strand assessment, Form A', ''), 'paper': a['paper'], 'key': a['paper'].replace('.pdf', '-key.pdf')} for a in g['assessments']],
         'less': [{'p': p, 't': g['first'][p]['title'], 'u': g['first'][p]['link']} for p in ('Standard', 'Priority', 'Essential')]} for g in FS['grades']]
IV = [{'s': s, 'g': [{'k': SHORT[k], 't': v['title'], 'u': v['link']} for k, v in r.items()]} for s, r in FS['intervention'].items()]
DJS = 'window.PD_DATA=' + json.dumps({'grades': DATA, 'iv': IV, 'col': COL}, ensure_ascii=False).replace('</', '<\\/') + ';'

def shot(name, w, marks=(), crop=None, alt=''):
    """a screenshot w px wide with numbered rings; marks: (label, x, y, width, height) in the 1366-wide page; crop: (x, y, w, h)"""
    x, y, cw, ch = crop or (0, 0, 1366, 768); k = w / cw
    m = ''.join(f'<i class="ring" style="left:{(a - x) * k - 5:.0f}px;top:{(b - y) * k - 5:.0f}px;width:{c * k + 10:.0f}px;height:{d * k + 10:.0f}px"></i>'
                f'<i class="mk" style="left:{(a - x) * k - 6:.0f}px;top:{(b - y) * k - 6:.0f}px">{n}</i>' for n, a, b, c, d in marks)
    return (f'<figure class="shot" style="width:{w}px;height:{ch * k:.0f}px"><div class="clip"><img src="../img/deck-{name}.jpg" alt="{E(alt)}" '
            f'style="width:{1366 * k:.0f}px;left:{-x * k:.0f}px;top:{-y * k:.0f}px"></div>{m}</figure>')

def steps(rows): return '<ol class="steps">' + ''.join(f'<li><i class="n">{i}</i><span>{t}</span></li>' for i, t in enumerate(rows, 1)) + '</ol>'
def go(path, label): return f'<a class="go" href="../../../{path}" data-site="{path}" target="_blank" rel="noopener">{label}</a>'
def two(l, r): return f'<div class="split"><div class="col">{l}</div>{r}</div>'

S = []
def slide(part, title, em, body, secs=0, who='', notes='', cut='', team=False, cls=''):
    S.append(dict(part=part, title=title, em=em, body=body, secs=secs, who=who, notes=notes, cut=cut, team=team, cls=cls))

# ---------------------------------------------------------------- 0 Welcome
slide(0, 'Ready to', 'teach', '<p class="lead">45 minutes. One computer for each pair. Sit with your grade level team.</p>', cls='cover',
      notes='Have this on the board as people sit down. Seat grade level teams together and put one computer between two people. Books on the tables.')
slide(0, 'Leave with 3 things', 'ready to use',
      '<div class="three"><div class="b3 y"><b>1</b><h2>Your groups</h2><p>1 to 3 groups, each on a pathway, saved on the site.</p></div>'
      '<div class="b3 k"><b>2</b><h2>Your first assessment</h2><p>Chosen, opened, with the key and a day.</p></div>'
      '<div class="b3 g"><b>3</b><h2>Your first lesson</h2><p>Opened, and one We Do already taught.</p></div></div>'
      '<p class="tip"><b>How we work:</b> one partner drives (mouse and keys). The other reads the book and says what to do. <b>Swap at every new activity.</b></p>',
      notes='Say: "Everything you do today is real. You will use it with your students." Point to the 3 things. Explain driver and reader.')
slide(0, 'Open the site', 'every pair', two(
      steps([f'Open <b>awsajmath.cultivatingthedigital.org</b>', 'On <b>Home</b>, find the yellow bar: <b>Set up my groups</b>. Do not tap it yet.',
             'Open the <b>pair page</b> in a second tab: <b>/pd/session/</b> after the same address. It has the links for your grade.', 'Tap your grade there.'])
      + '<p class="tip">Your groups are saved in the browser you use. Use the same address each time.</p>',
      shot('home', 800, [('1', 40, 85, 1286, 74)], alt='Home, with the yellow Set up my groups bar at the top')), secs=90, who='Pairs', team=True,
      notes='Walk around. Each pair needs two tabs: the site and the pair page. If the network is slow, start with the site only.', cut='Skip the pair page and use the book.')
# ---------------------------------------------------------------- 1 Pathways
slide(1, 'Two pathways', 'one class',
      '<div class="paths"><div class="pw"><h2>Grade level pathway</h2><p>Your grade, unit by unit, at one of 3 paces.</p><div class="pc"><span><b>Standard</b>every lesson</span><span><b>Priority</b>a shorter path</span><span><b>Essential</b>the shortest path</span></div>'
      '<p class="sm">All 3 finish each domain together.</p></div>'
      '<div class="pw iv"><h2>Intervention pathway</h2><p>8 strands. Each one climbs from PK4 to Grade 5.</p><div class="pc"><span><b>Short path</b>the fewest lessons</span><span><b>Full path</b>every lesson</span></div>'
      '<p class="sm">The strand assessment shows where a group starts.</p></div></div>'
      '<div class="rule"><b>A good fit for Intervention:</b> more than 2 years behind <b>and</b> cannot access grade level lessons, even with help.</div>'
      '<p class="gorow">' + go('index.html', 'Show Home on the board') + '</p>',
      notes='One minute. Show both panels on Home: Grade level on top, Intervention below. Read the yellow rule aloud together.')
STU = [('Amal', 'Grade 4', 'On grade level. Finishes work fast.', 0, 'Grade level, Standard pace. Give Extra Practice or Advanced Practice.'),
       ('Yousef', 'Grade 3', 'New to English. Understands with pictures.', 0, 'Grade level, Standard pace. Use the Support tab.'),
       ('Noor', 'Grade 5', 'Strand assessment: Grade 2 in fractions. Cannot do Grade 5 fraction lessons, even with help.', 2, 'Intervention: the Fractions strand, from Grade 2.'),
       ('Hamad', 'Grade 5', 'Strand assessment: Grade 3 in fractions. Keeps up in Grade 5 lessons with help.', 1, 'Grade level, Priority pace. Low, but can access it.')]
slide(1, 'Which pathway?', 'sort 4 students', '<div class="sort">' + ''.join(
      f'<div class="stu" data-a="{a}"><b>{n}, {g}</b><p>{t}</p><div class="ch">' + ''.join(f'<button type="button" data-i="{i}">{c}</button>' for i, c in enumerate(('Standard pace', 'Shorter pace', 'Intervention'))) +
      f'</div><small>{why}</small></div>' for n, g, t, a, why in STU) + '</div>', secs=210, who='Pairs first, then compare with your team', team=True,
      notes='Pairs sort for 2 minutes, then compare with their team. Ask one team for each student and tap their answer: green is right, red means look again. Only Noor is a good fit for Intervention.',
      cut='Do Noor and Hamad only. They show the difference.')
# ---------------------------------------------------------------- 2 Groups
slide(2, '4 short steps', 'to your groups', two(
      steps(['<b>Who you are:</b> your name and your grades.', '<b>Where we are</b> in the year. The site fills this in.', '<b>Give the strand assessment.</b> You do this with students later. Today, just look.',
             '<b>Make 1 to 3 groups</b> and choose a pathway for each.']) + '<p class="tip">No student names, ever. The site keeps group names only.</p>',
      shot('set4', 800, [('4', 76, 338, 677, 430)], alt='Step 4 of the set-up: two groups, one on each pathway')),
      notes='Do it once on the board, quickly, with a pretend group. Point at the 4 numbered steps along the top of the screen.')
slide(2, 'Make your groups', 'your real class', two(
      steps(['On <b>Home</b>, tap <b>Start</b>.', 'Do steps 1 and 2. At step 3, tap <b>Make my groups now</b>.', '<b>Add a group.</b> Give it a name. Choose the <b>pathway</b>, then the <b>pace</b> or the <b>strand</b>.',
             'Add a second group if you need one.', 'Tap <b>Save and start teaching</b>.']) + '<p class="tip">Teaching together? Make the groups you share. Not sure yet? One group, Grade level, Standard. You can change it any time.</p>',
      shot('set1', 700, [('1', 88, 411, 712, 124)], alt='Step 1 of the set-up: name and grades')), secs=270, who='Pairs', team=True,
      notes='Walk around. Teams talk to each other: same grade, same pace? Early finishers help the next pair. Groups can change after the strand assessment, so today is a first try.', cut='Make one group only.')
slide(2, 'Check it', 'My Teaching', two(
      steps(['Tap <b>My Teaching</b>. Find your group names.', 'Find your <b>Upcoming assessment</b> and, below it, <b>today’s lesson</b>.', 'Tap <b>Use on another computer</b>, then <b>Email it to myself</b>. Now your partner can have the groups too.'])
      + '<p class="tip"><b>Thumbs up</b> when both of you can see your groups.</p>',
      shot('mt', 760, [('1', 116, 518, 1136, 127), ('2', 223, 721, 573, 166), ('3', 891, 352, 189, 40)], crop=(80, 110, 1210, 860), alt='My Teaching: the groups, the next assessment and the link for another computer')), secs=75, who='Pairs', team=True,
      notes='The groups live on that one computer. The link carries them to the other partner, or to the classroom computer.')
# ---------------------------------------------------------------- 3 Assessment
QS = [('Strand assessment, before a strand is first taught', 0), ('Unit pre and post assessments', 1), ('Domain assessment, at the end of a domain', 0), ('Weekly quiz', 1)]
slide(3, 'Required or suggested?', 'stand up for required', '<div class="rs">' + ''.join(
      f'<div class="rq" data-a="{a}"><b>{t}</b><span class="ch"><button type="button" data-i="0">Required</button><button type="button" data-i="1">Suggested</button></span></div>' for t, a in QS) +
      '</div><p class="tip">Intervention groups also take the <b>strand retest (Form B)</b> at the end of the domain. That one is required too.</p>', secs=45, who='Everyone',
      notes='Read each one. People stand for required, sit for suggested. Then tap the answer.')
slide(3, 'Your first assessment', 'tap your grade', '<div class="pick" data-pick="tests"></div>'
      '<div class="rule sm2"><b>How to read it:</b> 3 questions for each grade, PK4 to Grade 5. Missed a grade = 0 or 1 right. <b>2 missed grades in a row? Stop.</b> Start at the first of the two.</div>',
      notes='Ask each team to say theirs before you tap it. Grade 3 also has a domain assessment soon: My Teaching shows the day. Say: the stop rule is a guide. If you are not sure, try the next grade too.')
slide(3, 'Get it ready', 'paper, key, day', two(
      steps(['Open your <b>paper</b> from the pair page, or from <b>Assessments</b>.', 'Find the <b>first question for your grade</b>. Try it together.', 'Open the <b>key</b>. Check your answer.',
             '<b>Print</b> it or <b>show</b> it on the board? Choose.', 'In the book, write: <b>which day, who gives it, who marks it</b>.']),
      shot('set3', 760, [('4', 103, 648, 351, 47)], crop=(70, 330, 1230, 438), alt='The strand assessment buttons: Paper, On the board, Key and Assign')), secs=210, who='Pairs', team=True,
      notes='This is the part they take back to class. Look at each pair’s plan: day, who gives it, who marks it. Teams should agree on one day.', cut='Skip step 2.')
# ---------------------------------------------------------------- 4 Lesson
slide(4, 'Your first lesson', 'tap your grade', '<div class="pick" data-pick="less"></div><p class="note">In an Intervention group? Your first lesson depends on the strand and the starting grade. The pair page has a list.</p>',
      notes='30 seconds. Every pair opens its own lesson now, at the pace of its group. My Teaching always shows the next lesson and its day.', secs=45, who='Pairs')
HOT = [('1', 'Lesson parts', 'Warm-up to Exit, then the extras. Tap one to jump there.', 5, 68, 990, 36), ('2', 'Guide', 'What to say, ask and look for on this slide.', 937, 172, 427, 575), ('3', 'Show me', 'The problem, one step at a time.', 942, 236, 203, 36),
       ('4', 'Best tools', 'The tools picked for this problem.', 942, 290, 412, 48), ('5', 'The + on a problem', 'An easier one, the same kind, or a harder one.', 697, 549, 214, 90), ('6', 'Show answer', 'Hidden until you tap.', 1147, 719, 159, 44)]
slide(4, 'One screen', '6 things to know', '<div class="map"><div class="hs">' + ''.join(f'<button type="button" class="ht" data-h="{n}"><i class="n">{n}</i><span><b>{t}</b><em>{d}</em></span></button>' for n, t, d, *_ in HOT) + '</div>' +
      shot('regen', 960, [(n, x, y, w, h) for n, _, _, x, y, w, h in HOT], alt='The lesson player, a Grade 2 You Do slide').replace('<i class="ring"', '<i class="ring" data-r') + '</div>', secs=60, who='Everyone',
      notes='Tap each number. Ask the room what they think it does before you tap. Do not explain more than one sentence each: they try it next.')
slide(4, 'Tool hunt', 'on your own first lesson', two(
      '<div class="hunt">' + ''.join(f'<label><input type="checkbox"><i class="n">{i}</i><span>{t}</span></label>' for i, t in enumerate((
      'Go to a <b>We Do</b>. Read the <b>SAY</b> line in the Guide to your partner.', 'Tap <b>Show me</b>. Tap <b>Next step</b> to the end. How many steps?', 'Open <b>Best tool 1</b>. Move something. Close it.',
      'Find <b>Class echo</b>. Say it together.', 'Tap the <b>+</b> on a problem. Make it <b>Harder</b>, then <b>Easier</b>.', 'Tap <b>Show answer</b>. Tap <b>Clear</b>.'), 1)) + '</div>',
      '<div class="side"><p class="tip"><b>No + on the problem?</b> Try the next slide. Some problems do not have it.<br><br><b>Grade 3, Standard or Priority:</b> open <b>Factor pairs</b> from the pair page for number 5.</p>'
      '<p class="tip w"><b>Done early?</b> Open the <b>Support</b> tab. Find one idea for a student who is new to English.</p></div>'), secs=240, who='Pairs', team=True,
      notes='Swap drivers after number 3. Tap each line on the board as most pairs finish it.', cut='Do 1, 2 and 5.')
slide(4, 'Teach one We Do', 'your partner is the class', two(
      steps(['Pick one <b>We Do</b> slide in your first lesson.', '<b>Say</b> the SAY line. <b>Ask</b> the ASK line.', 'Your partner answers as a student. Make one mistake!', 'Use <b>Class echo</b>. Then <b>Show answer</b>.', '<b>Swap.</b> The other partner teaches the next one.']).replace('class="steps"', 'class="steps big"'),
      shot('regen', 440, crop=(937, 172, 427, 440), alt='The Guide: SAY, ASK, LOOK FOR, CLASS ECHO and COMMON MISTAKE') + '<div class="side nar"><div class="talk"><span>Tell your partner</span><b>“I liked how you ____.”</b><b>“Next time, try ____.”</b></div><p class="tip w">Look at <b>Common mistake</b> in the Guide. It tells you what students often do.</p></div>'), secs=240, who='Pairs', team=True,
      notes='2 minutes each. Call the swap at 2:00. Ask one pair to teach theirs to the room only if there is time.', cut='One partner teaches, then talk.')
# ---------------------------------------------------------------- 5 Options
OPT = [('Three students finish early and need a stretch.', ('Extra Practice', 'Advanced Practice', 'Homework'), 1, 'Advanced Practice: harder work, on their own.'),
       ('Six students need more of the same.', ('Extra Practice', 'Advanced Practice', 'Show answer'), 0, 'Extra Practice: more problems of the same kind.'),
       ('You want to teach half the class at a time.', ('Whole class', '2 groups', 'Homework'), 1, '2 groups: tap it at the top left of the lesson.'),
       ('You want only the We Do on paper.', ('Resources', 'Print', 'Finish'), 1, 'Print: the part on your screen is already checked.')]
slide(5, 'What would you tap?', '4 classrooms', '<div class="opts">' + ''.join(
      f'<div class="op" data-a="{a}"><b>{q}</b><span class="ch">' + ''.join(f'<button type="button" data-i="{i}">{c}</button>' for i, c in enumerate(cs)) + f'</span><small>{w}</small></div>' for q, cs, a, w in OPT) + '</div>', secs=90, who='Teams',
      notes='Teams answer out loud. Tap their choice.')
slide(5, 'Show or Print', 'the same 2 buttons everywhere', '<div class="pair2">' + shot('groups', 700, [('1', 64, 69, 63, 34), ('2', 8, 112, 332, 158)], crop=(0, 0, 780, 470), alt='Tapping 2 groups opens Show or Print') +
      shot('print', 700, [('3', 18, 100, 360, 640)], crop=(0, 0, 1366, 768), alt='The Print screen: choose, see the pages, print') + '</div>' +
      '<p class="tip"><b>Try it:</b> tap <b>2 groups</b>, <b>3 groups</b>, <b>Extra Practice</b> or <b>Homework</b>. Each asks <b>Show</b> or <b>Print</b>. Tap Print and look at the pages. Then close it.</p>', secs=120, who='Pairs', team=True,
      notes='They look, they do not print today. Point out: Choose, See the pages, Print. The answer key switch is on the right.', cut='Show it on the board only.')
# ---------------------------------------------------------------- 6 Number Fluency
slide(6, 'Run one drill', '2 minutes a day', two(
      steps(['Open <b>Number Fluency</b>. Tap your grade.', 'Tap <b>Settings</b>. Turn on <b>Class goal and confetti</b>.', 'Tap <b>Start: 10 problems</b>. Pick <b>5 s</b>. Write the answers on paper.', 'Tap <b>Show the answer</b>. Thumbs up? Tap <b>Most got it</b>. If not, tap <b>Not yet</b>.'])
      + '<p class="tip"><b>Did you make the goal?</b> Your whole team cheers.</p>',
      shot('nfset', 760, [('2', 700, 520, 652, 50), ('3', 97, 675, 1258, 80)], alt='Number Fluency settings with the class goal turned on')), secs=225, who='Teams, one computer', team=True,
      notes='One computer for each team this time. One person is the teacher, the rest are the class. Sound on. The class goal stays off until a teacher turns it on.', cut='Run one drill on the board with everyone.')
# ---------------------------------------------------------------- 7 Help and feedback
slide(7, 'Stuck? Tell us', 'send one real note', '<div class="pair2">' + shot('help', 640, [('1', 948, 4, 412, 758)], alt='Help opens on the right with steps for this page') + shot('fbl', 640, [('2', 403, 8, 560, 750)], alt='Feedback on one problem in a lesson') + '</div>' +
      '<div class="two2"><p class="tip"><b>1 Help</b> is on every page. Tap <b>Show me this page</b>.</p><p class="tip"><b>2 Feedback</b> is on every page and every problem. Each pair sends <b>one real note</b> now: something wrong, or an idea.</p></div>', secs=100, who='Pairs', team=True,
      notes='This is the first year. We fix what teachers tell us. The name is optional. Real notes only, please: each one is read.')
# ---------------------------------------------------------------- 8 Ready check
slide(8, 'Ready check', 'are we ready?', '<div class="board" id="board"></div><div class="exit"><b>Exit ticket, in your book:</b><span>1. My first assessment is on ____.</span><span>2. One thing I will try this week.</span><span>3. One question I still have.</span></div>', secs=90, who='Teams',
      notes='The board shows what each team stamped. Teams with a gap finish it now or name who will help them. Collect the exit tickets.')
slide(8, 'Coming next', 'lessons in Google Drive', '<div class="soon"><b>Every lesson and assessment, as a PDF, in our school Drive.</b><p>Both pathways. The folders are being filled now. We will show you how to find a lesson when they are ready.</p></div><p class="lead">Until then, everything is on the site. Thank you!</p>',
      notes='Close here. When the lessons are in the Drive, this slide becomes a short activity: find your first lesson in the Drive.')

# ---------------------------------------------------------------- page
def render():
    out = []; tm = [0] * 9
    for i, s in enumerate(S):
        p = s['part']; nm, mn = PARTS[p]
        tag = f'<span class="act"><i>{p}</i>{E(nm)}</span>'
        t = f'<button type="button" class="chip" data-secs="{s["secs"]}" title="Start or reset the timer (T)">{s["secs"] // 60}:{s["secs"] % 60:02d}</button>' if s['secs'] else ''
        who = f'<span class="who">{E(s["who"])}</span>' if s['who'] else ''
        team = f'<div class="team" data-act="{p}"><span>Team done? Tap it.</span></div>' if s['team'] else ''
        note = f'<aside class="notes"><b>Say and do</b><p>{E(s["notes"])}</p>' + (f'<b>Short of time</b><p>{E(s["cut"])}</p>' if s['cut'] else '') + '</aside>'
        if s['cls'] == 'cover':
            out.append(f'<section class="slide cover" data-p="0"><div class="cv"><p class="k">Elementary Math · professional learning</p><h1>{s["title"]} <em>{s["em"]}</em></h1>{s["body"]}<div class="sw">' + ''.join(f'<i style="background:{c}">{k}</i>' for k, c in COL.items()) + f'</div></div>{note}</section>')
            continue
        out.append(f'<section class="slide" data-p="{p}"><header>{tag}<span class="r">{who}{t}</span></header><h1>{s["title"]} <em>{s["em"]}</em></h1><div class="body">{s["body"]}</div>{team}{note}</section>')
    return '\n'.join(out)

FIX = render().replace('>Int</i>', '>Intervention</i>')
nav = '<nav id="bar"><button type="button" id="back">Back</button><div id="dots">' + ''.join(f'<button type="button" data-go="{i}" title="{E(n)}, {m} min"><i>{i}</i><span>{E(n)}</span></button>' for i, (n, m) in enumerate(PARTS)) + '</div><span id="num"></span><button type="button" id="nb" title="Presenter notes (N)">Notes</button><button type="button" id="next">Next</button></nav>'
open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8').write(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ready to teach · 45-minute PD · Elementary Math</title>
<!-- MADE BY build.py: edit that, not this. Arrows or Page Up / Down move, T timer, N presenter notes, #N opens slide N. -->
<link rel="stylesheet" href="deck.css"></head><body>
<div id="deck">
{FIX}
{nav}
</div>
<script>{DJS}</script><script src="deck.js"></script></body></html>
''')

rows = ''; t = 0
for p, (n, m) in enumerate(PARTS):
    ss = [(i, s) for i, s in enumerate(S, 1) if s['part'] == p]
    rows += f'<tr class="p"><td>{t} to {t + m}</td><td colspan="3"><b>{p}. {E(n)}</b> · {m} min</td></tr>'
    for i, s in ss:
        rows += f'<tr><td>Slide {i}' + (f'<br>{s["secs"] // 60}:{s["secs"] % 60:02d}' if s['secs'] else '') + f'</td><td><b>{E(re.sub("<[^>]+>", "", s["title"] + ": " + s["em"] if s["part"] or i > 1 else s["title"] + " " + s["em"]))}</b><br>{E(s["who"])}</td><td>{E(s["notes"])}</td><td>{E(s["cut"])}</td></tr>'
    t += m
    used = sum(s['secs'] for _, s in ss)
    assert used <= m * 60, (n, used, m * 60)
open(os.path.join(HERE, 'run-sheet.html'), 'w', encoding='utf-8').write(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Run sheet · 45-minute PD</title><!-- MADE BY build.py --><style>
@font-face{{font-family:Archivo;font-weight:100 900;src:url(../../fonts/Archivo-normal.woff2)}}
@page{{size:A4;margin:12mm}}body{{font:13px/1.35 Archivo,sans-serif;color:#1A1614;max-width:190mm;margin:10mm auto}}h1{{font-size:26px;margin:0 0 4px}}
table{{border-collapse:collapse;width:100%}}td,th{{border-bottom:1px solid #D6CDBD;padding:5px 6px;vertical-align:top;text-align:left}}td:first-child{{white-space:nowrap;width:18mm}}td:nth-child(2){{width:42mm}}td:nth-child(4){{width:36mm;color:#6B6158}}
.p td{{background:#F6C96A;border-bottom:2px solid #1A1614}}tr{{break-inside:avoid}}li{{margin:2px 0}}@media print{{body{{margin:0}}}}</style></head><body>
<h1>Run sheet: Ready to teach</h1><p>45 minutes. One computer for each pair, grade level teams together. Open the slides from PD mode (<b>pd-mode.html</b>), so Alt+S switches between the slides and the site.</p>
<ul><li><b>Before:</b> a PD book for each person, paper for the drill, sound on, one computer for each pair signed in and online.</li>
<li><b>Links:</b> the site is {SITE.replace("https://", "")}. The pair page is {SITE.replace("https://", "")}/pd/session/</li>
<li><b>Keys:</b> arrows move, T starts the timer, N shows these notes on the slide.</li></ul>
<table><tr><th>Time</th><th>Slide</th><th>Say and do</th><th>Short of time</th></tr>{rows}</table></body></html>
''')
print(len(S), 'slides;', sum(s['secs'] for s in S) // 60, 'min of timers inside 45')

# ---------------------------------------------------------------- the pair page: one grade, the real links, 9 short tasks
TASKS = [('Welcome', ['Open the site in another tab.', 'Tap your grade above.'], 'index.html', 'Open the site'),
 ('Pathways', ['Sort the 4 students in your book: Amal, Yousef, Noor and Hamad.', 'Compare with your grade level team.'], '', ''),
 ('Make your groups', ['Home: tap Start. Make 1 to 3 groups. Tap Save and start teaching.', 'My Teaching: find your groups.', 'Tap Use on another computer, then Email it to myself.'], 'index.html', 'Open Home'),
 ('Your first assessment', ['Open the paper. Find the first question for your grade.', 'Open the key.', 'In your book: which day, who gives it, who marks it.'], 'tests', ''),
 ('Your first lesson', ['Open your lesson, at the pace of your group.', 'Tool hunt: Guide, Show me, Best tool 1, Class echo, the + on a problem, Show answer.', 'Teach one We Do to your partner. Then swap.'], 'less', ''),
 ('Lesson and group options', ['In your lesson, tap 2 groups. Look at Show and Print.', 'Tap Extra Practice and Advanced Practice. What is different?'], '', ''),
 ('Number Fluency', ['Settings: turn on Class goal and confetti.', 'Start: 10 problems. Run one drill with your team.'], 'number-fluency.html', 'Open Number Fluency'),
 ('Help and feedback', ['Tap Help, then Show me this page.', 'Send one real note with Feedback.'], '', ''),
 ('Ready check', ['We both have our groups.', 'Our first assessment has a day.', 'We opened our first lesson.', 'Write your exit ticket in the book.'], '', '')]
assert [t[0] for t in TASKS] == [p[0] for p in PARTS]
cards = ''.join(f'<section class="t" data-t="{i}"><h2><i>{i}</i>{E(n)}<small>{PARTS[i][1]} min</small></h2>' + ''.join(f'<label><input type="checkbox" data-c="{i}.{j}"><span>{E(x)}</span></label>' for j, x in enumerate(xs)) +
    (f'<div class="links" data-l="{u}"></div>' if u in ('tests', 'less') else f'<div class="links"><a href="../../{u}" target="awsajsite">{l}</a></div>' if u else '') + '</section>' for i, (n, xs, u, l) in enumerate(TASKS))
open(os.path.join(HERE, '..', 'index.html'), 'w', encoding='utf-8').write(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Pair page · 45-minute PD · Elementary Math</title>
<!-- MADE BY deck/build.py: edit that, not this. One computer for two teachers: their grade, their links, their tasks. Ticks stay on this computer. -->
<style>
@font-face{{font-family:Archivo;font-weight:100 900;src:url(../fonts/Archivo-normal.woff2)}}@font-face{{font-family:Fraunces;font-style:italic;font-weight:100 900;src:url(../fonts/Fraunces-italic.woff2)}}
*{{box-sizing:border-box}}body{{margin:0;background:#FBF7EF;color:#1A1614;font:18px/1.35 Archivo,system-ui,sans-serif}}a:focus-visible,button:focus-visible,input:focus-visible{{outline:4px solid #1F4E8C;outline-offset:2px}}
.top{{background:#F6C96A;border-bottom:4px solid #1A1614;padding:20px max(16px,calc(50vw - 560px))}}h1{{margin:0;font-size:42px;letter-spacing:-.02em;line-height:1.1}}h1 em{{font:italic 500 38px Fraunces}}.top p{{margin:6px 0 14px}}
.gs{{display:flex;gap:10px;flex-wrap:wrap}}.gs button{{font:900 24px Archivo;color:inherit;min-width:62px;height:56px;padding:0 14px;border:3px solid #1A1614;border-radius:14px;cursor:pointer}}.gs button[aria-pressed=true]{{box-shadow:0 0 0 4px #F6C96A,0 0 0 8px #1A1614}}
main{{max-width:1152px;margin:0 auto;padding:22px 16px 60px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:18px;align-items:start}}
.t{{background:#fff;border:3px solid #1A1614;border-radius:18px;overflow:hidden;padding-bottom:12px}}.t h2{{margin:0 0 8px;background:#1A1614;color:#fff;font-size:21px;padding:10px 14px;display:flex;gap:12px;align-items:center}}.t h2 i{{font-style:normal;background:#F6C96A;color:#1A1614;border-radius:50%;width:34px;height:34px;display:grid;place-items:center;flex:none}}.t h2 small{{margin-left:auto;font-size:15px;font-weight:500;white-space:nowrap}}
.t.done h2{{background:#1B6130}}label{{display:flex;gap:12px;padding:8px 14px;cursor:pointer}}label input{{width:24px;height:24px;flex:none;accent-color:#1B6130;margin:0}}
.links{{display:grid;gap:8px;padding:8px 14px}}.links a{{background:#1A1614;color:#fff;text-decoration:none;font-weight:700;border-radius:12px;padding:11px 14px}}.links a.k{{background:#5B3AA6}}.links b{{font-size:16px}}.links p{{margin:0;color:#3B322A}}.links select{{font:inherit;padding:10px;border:3px solid #1A1614;border-radius:12px;background:#fff;width:100%}}
</style></head><body>
<div class="top"><h1>Pair page <em>ready to teach</em></h1><p>One drives, one reads. <b>Swap at every new number.</b> First, tap your grade.</p><div class="gs" id="gs"></div></div><main>{cards}</main>
<script>{DJS}</script><script>
(function(){{var D=window.PD_DATA,K='awsaj_pd_pair',o={{}};try{{o=JSON.parse(localStorage.getItem(K))||{{}}}}catch(e){{}}
var $=function(s,r){{return [].slice.call((r||document).querySelectorAll(s))}},esc=function(t){{var d=document.createElement('i');d.textContent=t;return d.innerHTML}},save=function(){{try{{localStorage.setItem(K,JSON.stringify(o))}}catch(e){{}}}};
var a=function(u,l,c){{return '<a class="'+(c||'')+'" target="awsajsite" href="../../'+u+'">'+esc(l)+'</a>'}},gs=document.getElementById('gs'),nm=function(k){{return /^\\d/.test(k)?'Grade '+k:k==='K'?'Kindergarten':k}};
gs.innerHTML=D.grades.map(function(g){{return '<button type="button" data-g="'+g.k+'" style="background:'+D.col[g.k]+'">'+g.k+'</button>'}}).join('')+'<button type="button" data-g="Int" style="background:'+D.col.Int+'">Intervention</button>';
function iv(){{var s=D.iv[o.s||0];return '<select aria-label="Strand" id="st">'+D.iv.map(function(x,i){{return '<option value="'+i+'"'+(i==(o.s||0)?' selected':'')+'>'+esc(x.s)+'</option>'}}).join('')+'</select><b>Starting grade:</b>'+s.g.map(function(x){{return a(x.u,nm(x.k)+': '+x.t)}}).join('')}}
function draw(){{$('[data-g]').forEach(function(b){{b.setAttribute('aria-pressed',b.dataset.g===o.g)}});var g=D.grades.find(function(x){{return x.k===o.g}}),T=$('[data-l=tests]')[0],L=$('[data-l=less]')[0];
if(o.g==='Int'){{T.innerHTML='<p>Give the strand assessment for your group’s strand. Find it on the Assessments page, under Intervention pathway.</p>'+a('index.html','Open the site');L.innerHTML=iv()}}
else if(!g)T.innerHTML=L.innerHTML='<p>Tap your grade at the top.</p>';
else{{T.innerHTML=g.tests.map(function(t){{return '<b>'+esc(t.t)+', Form A</b>'+a(t.paper,'Paper')+a(t.key,'Key','k')}}).join('');L.innerHTML=g.less.map(function(l){{return a(l.u,l.p+': '+l.t)}}).join('')}}
$('input').forEach(function(i){{i.checked=!!(o.c||{{}})[i.dataset.c]}});$('.t').forEach(function(t){{t.classList.toggle('done',$('input',t).every(function(i){{return i.checked}}))}})}}
document.addEventListener('click',function(e){{var b=e.target.closest('[data-g]');if(b){{o.g=b.dataset.g;save();draw()}}}});
document.addEventListener('change',function(e){{if(e.target.id==='st')o.s=+e.target.value;else if(e.target.dataset.c){{o.c=o.c||{{}};o.c[e.target.dataset.c]=e.target.checked}}save();draw()}});draw()}})();
</script><script src="../../lessons/player/fullscreen-link.js"></script><script src="../../lessons/player/sitefb.js" defer></script></body></html>
''')
