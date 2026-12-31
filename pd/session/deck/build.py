#!/usr/bin/env python3
"""Build the interactive PD, Session 1 and Session 2: the deck (index.html), the presenter's run sheet (run-sheet.html) and the pair page
(../index.html). Edit SLIDES here, then: python3 pd/session/deck/build.py
The first assessment and first lesson of each grade come from first-steps.json (read from the school calendar for a date);
replace that file and build again if the PD date changes. Activities 0 to 8 match the PD book (pd/session/book).
Ana, 30 Dec 2026: two 45-minute sessions, labelled Session 1 and Session 2, and no times shown. Minutes are only on the
presenter's run sheet; a timer on a slide shows its minutes only after it is started."""
import html, json, os, re
from datetime import date
HERE = os.path.dirname(os.path.abspath(__file__))
FS = json.load(open(os.path.join(HERE, 'first-steps.json'), encoding='utf-8'))
SITE = 'https://awsajmath.cultivatingthedigital.org'
E = html.escape
COL = {'PK4': '#F2C8A0', 'K': '#F6C96A', '1': '#E86A5C', '2': '#9AB88B', '3': '#7A9AC2', '4': '#C291B8', '5': '#8B7FC0', 'Int': '#7FBFB4'}
SHORT = {'PK4': 'PK4', 'Kindergarten': 'K', 'Grade 1': '1', 'Grade 2': '2', 'Grade 3': '3', 'Grade 4': '4', 'Grade 5': '5'}
# the activities (the numbers of the PD book)
PARTS = ['Welcome', 'Pathways and paces', 'How to make groups', 'Your first assessment', 'Your first lesson', 'Lesson and group options', 'Number Fluency', 'Help and feedback', 'Ready check']
# the run of the two sessions: (id, session, number on the slide, name, minutes); each session is 45 minutes
RUN = [('0', 1, '0', PARTS[0], 4), ('1', 1, '1', PARTS[1], 14), ('2', 1, '2', PARTS[2], 9), ('lp', 1, '2b', 'The lesson player', 5), ('3', 1, '3', PARTS[3], 11), ('c1', 1, '✓', 'Session 1 check', 2),
       ('r2', 2, '↺', 'Welcome back', 3), ('4', 2, '4', PARTS[4], 22), ('5', 2, '5', PARTS[5], 6), ('6', 2, '6', PARTS[6], 4), ('7', 2, '7', PARTS[7], 3), ('8', 2, '8', PARTS[8], 7)]
R = {r[0]: r for r in RUN}
assert all(sum(r[4] for r in RUN if r[1] == n) == 45 for n in (1, 2))
SCHOOL = '2027-01-04'  # the first day with students (Ana): a lesson dated before it is taught on it
NEXT = '2027-01-05'
LATER = ('Statistics and Data', 'Statistics and Data comes later, in February.')  # the same domain as Measurement, but a later strand
# lessons in the domain taught now, at Standard, Priority, Essential: the numbers on each grade page on 3 January 2027
PACE = {'PK4': (10, 10, 8), 'K': (13, 12, 11), 'Grade 1': (18, 14, 12), 'Grade 2': (38, 33, 24), 'Grade 3': (40, 28, 23), 'Grade 4': (42, 32, 23), 'Grade 5': (19, 18, 15)}
def day(d): d = date.fromisoformat(max(d, SCHOOL)); return f'{d:%a} {d.day} {d:%b}'
def give(g):
    """when a grade gives its strand assessment: one day, or a day for each pace"""
    f = g['first']; ds = {p: day(f[p]['give']) for p in f}
    w = ds['Standard'] if len(set(ds.values())) == 1 else ', '.join(f'{p} {d}' for p, d in ds.items())
    if any(f[p]['given'] for p in f):  # its day was before the holiday, and the first lesson is on the first school day
        assert w == day(SCHOOL)
        t = f'On the calendar before the break. Not given yet? Give it {w}, and teach lesson 1 on {day(NEXT)}. Until you have groups, teach it to the whole class.'
    else: t = f'Give it: {w}.'
    return t + (' ' + LATER[1] if any(LATER[0] in a['name'] for a in g['assessments']) else '')

# what the grade pickers and the pair page show
DATA = [{'k': SHORT[g['grade']], 'name': g['grade'], 'gv': give(g),
         'tests': [{'t': a['name'].replace(' strand assessment, Form A', ''), 'paper': a['paper'], 'key': a['paper'].replace('.pdf', '-key.pdf')} for a in g['assessments'] if LATER[0] not in a['name']],
         'less': [{'p': p, 't': g['first'][p]['title'], 'u': g['first'][p]['link'], 'd': day(g['first'][p].get('teach') or g['first'][p]['day'])} for p in ('Standard', 'Priority', 'Essential')]} for g in FS['grades']]
IV = [{'s': s, 'g': [{'k': SHORT[k], 't': v['title'], 'u': v['link']} for k, v in r.items()]} for s, r in FS['intervention'].items()]
DJS = 'window.PD_DATA=' + json.dumps({'grades': DATA, 'iv': IV, 'col': COL, 'acts': ['Welcome', 'Pathways', 'Groups', 'Assessment', 'First lesson', 'Options', 'Fluency', 'Help']}, ensure_ascii=False).replace('</', '<\\/') + ';'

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
GRP = (0, 0, 1366, 474)  # the group row of set-up step 4: the picture is only that part
MT = [('1', 136, 290, 190, 28), ('2', 222, 730, 574, 166), ('3', 767, 369, 116, 39)]  # rings on My Teaching: names, next assessment, My groups
def slide(sec, title, em, body, secs=0, who='', notes='', cut='', team=False, cls='', lab=''):
    """sec: an id of RUN; lab: the activity as the book names it (4b); team: the last slide of an activity a team can tick"""
    S.append(dict(sec=sec, title=title, em=em, body=body, secs=secs, who=who, notes=notes, cut=cut, team=team, cls=cls, lab=lab))

# ---------------------------------------------------------------- the look: pattern blocks (Ana picked look C, 31 Dec)
def tiles(name, W, H, a, off):
    """a floor of pattern blocks (hexagons, trapezoids, rhombuses, triangles) on a triangle grid"""
    C, h, o, V = ['#E86A5C', '#F6C96A', '#9AB88B', '#7A9AC2', '#C291B8', '#7FBFB4'], a * .866, [], lambda pts, c: '<path d="M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + f'Z" fill="{c}"/>'
    for c in range(-1, int(W / (1.5 * a)) + 2):
        for r in range(-1, int(H / (2 * h)) + 2):
            x, y, m, k = c * 1.5 * a + off, r * 2 * h + (h if c % 2 else 0) + h, (c * 2 + r * 3) % 4, c * 5 + r * 2
            P, q, w, e = [(x + a, y), (x + a / 2, y - h), (x - a / 2, y - h), (x - a, y), (x - a / 2, y + h), (x + a / 2, y + h)], C[k % 6], C[(k + 2) % 6], C[(k + 4) % 6]
            if m == 0: o.append(V(P, q))
            elif m == 1: o += [V(P[:4], q), V(P[3:] + P[:1], w)]
            elif m == 2: o += [V([(x, y)] + P[:3], q), V([(x, y)] + P[2:5], w), V([(x, y)] + P[4:] + P[:1], e)]
            else: o += [V([(x, y), P[i], P[(i + 1) % 6]], (q, w, e)[i % 3]) for i in range(6)]
    open(os.path.join(HERE, '..', 'img', name), 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" stroke="#1A1614" stroke-width="4" stroke-linejoin="round">' + ''.join(o) + '</svg>')
tiles('blocks-side.svg', 88, 828, 44, 44); tiles('blocks-cover.svg', 700, 828, 96, 58)

# ---------------------------------------------------------------- SESSION 1
slide('0', 'Ready to', 'teach', '<p class="lead">Pathways, paces, how to make groups, the lesson player and your first assessment.<br>One computer for each pair. A book on the screen for each person. Sit with your grade level team.</p>', cls='cover',
      notes='Tap Live, then Start live, and come back to the slides: the code then shows on slide 3. From there on, tap Start activity at the top of a slide to open that page in every joined book. Have this on the board as people sit down. Seat grade level teams together. One computer between two people. Each person has a book on that computer. If you practised with the pen, tap Clear, then Clear all.')
slide('0', 'Leave with 3 things', 'ready to use',
      '<div class="three"><div class="b3 y"><u>Session 1</u><b>1</b><h2>How to make groups</h2><p>The order, and the steps on the site. You practice today. Real groups come after the strand assessment.</p></div>'
      '<div class="b3 k"><u>Session 1</u><b>2</b><h2>Your first assessment</h2><p>Opened, with the key, a day, and who gives it.</p></div>'
      '<div class="b3 g"><u>Session 2</u><b>3</b><h2>Your first lesson</h2><p>Opened, one We Do taught, one tool and one support chosen.</p></div></div>'
      '<p class="tip"><b>How we work:</b> one partner is on the computer. The other reads the steps. <b>Both answer, each in your own book:</b> tap A or B at the top. Swap at every new number.</p>',
      notes='Say: "Students start on Monday, January 4. You leave today with your first assessment and your first lesson ready. The groups you make today are only practice." Point to the 3 things. Explain how partners work, and that each person keeps their own book.')
slide('0', 'Open the site', 'from Ma3loomat', two(
      steps(['Open <b>Ma3loomat</b>. Tap <b>Elementary</b>, then <b>Elementary Math</b>.', 'In the yellow bar at the top, tap <b>My PD book</b>. It opens in its own tab.',
             'Write your names. Tap your team.<b class="lvc" data-live hidden></b>', 'Tap <b>Pair page</b>: it has your own links. Tap <b>Site</b> to see Home.'])
      + '<p class="tip"><b>On Monday:</b> the same way, then tap <b>Open the site in its own tab</b>. Your groups are saved there.</p><p class="note"><b>Paper book?</b> Do the same steps, and write on paper.</p>',
      shot('ma3', 740, [('1', 455, 325, 246, 56), ('2', 1095, 563, 240, 78)], crop=(0, 0, 1366, 794), alt='The Ma3loomat menu, and the yellow bar with My PD book')), secs=90, who='Pairs', team=True,
      notes=f'Walk around and check three things: the book is in its own tab, the names, and the team. The switch at the top of the book goes between the book, the pair page and the site, like yours. They tap most answers, and they can type. Notes and groups stay on that computer, in the site\'s own tab, so pairs keep the same computer and browser for Session 2. Groups made inside the Ma3loomat page may not show there. Ma3loomat does not open? Type {SITE.replace("https://", "")}/pd/book/ in a new tab. A computer that does not work? Give that pair two paper books.', cut='Skip the pair page for now.')
# ---------------------------------------------------------------- 1 Pathways and paces
slide('1', 'Two pathways', 'first choice',
      '<div class="paths"><div class="pw"><h2>Grade level pathway</h2><p>Your grade, unit by unit. New grade level work, with support for students who need it.</p>'
      '<p class="gl"><b>Then choose the pace:</b></p><ul class="gl"><li><b>Standard:</b> every lesson.</li><li><b>Priority:</b> fewer lessons, more practice.</li><li><b>Essential:</b> the lessons every student must have.</li></ul></div>'
      '<div class="pw iv"><h2>Intervention pathway</h2><p>8 strands. Each one climbs from PK4 to Grade 5. A group starts at its starting grade.</p>'
      '<p class="gl"><b>Then choose the path:</b></p><ul class="gl"><li><b>1 or 2 grades behind:</b> Catch-up path.</li><li><b>More than 2 grades behind:</b> Short path.</li><li><b>Step check not passed:</b> Full path.</li></ul></div></div>'
      '<div class="rule"><b>A good fit for Intervention:</b> cannot access grade level lessons, <b>even with help</b>. How far behind they are tells you the path.</div>'
      '<p class="gorow">' + go('index.html', 'Show Home on the board') + '</p>',
      notes='Show both panels on Home: Grade level on top, Intervention below. Read the yellow rule aloud together. Stress "even with help": a student who is behind but can do the lessons with help stays on grade level. Then the path. 1 or 2 grades behind: Catch-up path. More than 2 grades behind: Short path. Home says "more than 2 years behind" because that is the usual case; the Catch-up path is for students who are 1 or 2 behind and still cannot access the lessons. Decide with your grade level team. The 3 paths are inside Intervention, and the starting grade from the strand assessment tells you which one. Catch-up path: a short version of each lesson. Short path: whole lessons, the key ones only. Full path: every lesson, when the step check at the end of a grade is not passed. These are guidelines: teachers know their class best.')
STU = [('Amal', 'Grade 4', 'On grade level. Finishes work fast.', 0, 'Grade level. Give Advanced Practice.'),
       ('Yousef', 'Grade 3', 'New to English. Understands with pictures.', 0, 'Grade level. English is the need, not the math.'),
       ('Noor', 'Grade 5', 'Starts at Grade 2 in fractions. Cannot do Grade 5 fraction lessons, even with help.', 1, 'Intervention, Short path. More than 2 grades behind, and cannot access the lessons.'),
       ('Hamad', 'Grade 5', 'Starts at Grade 3 in fractions. Keeps up in Grade 5 lessons with help.', 0, 'Grade level. Behind, but can access it with help.')]
slide('1', 'Which pathway?', 'sort 4 students', '<div class="sort">' + ''.join(
      f'<div class="stu" data-a="{a}"><b>{n}, {g}</b><p>{t}</p><div class="ch">' + ''.join(f'<button type="button" data-i="{i}">{c}</button>' for i, c in enumerate(('Grade level', 'Intervention'))) +
      f'</div><small>{why}</small></div>' for n, g, t, a, why in STU) + '</div>', secs=120, who='Pairs first, then your team', lab='1a',
      notes='Pairs decide first, then compare with their team. Ask one team for each student, and ask "Which words made you decide?" before you tap. Only Noor is a good fit for Intervention. Spend your time on Hamad. In the book, people write why only for Noor and Hamad.',
      cut='Do Noor and Hamad only. They show the difference.')
slide('1', '3 paces', 'one grade', two(
      '<div class="pcs"><p><b>Standard</b>every lesson</p><p><b>Priority</b>the priority lessons, more practice days</p><p><b>Essential</b>only the lessons every student must have</p></div>'
      + steps(['Open <b>your grade</b> page. Find the 3 paces, top right.', 'Tap each pace. Look at the lessons below. What does Essential leave out?', '<b>In your book, write the 3 lesson numbers.</b>']),
      shot('pace', 660, [('1', 1176, 148, 148, 94)], crop=(560, 0, 806, 480), alt='The Grade 4 page: Standard 42 lessons, Priority 32, Essential 23'))
      + '<div class="rule sm2"><b>All 3 are grade level</b>, and all 3 finish each domain together. <b>You can change the pace any week.</b></div>',
      secs=120, who='Pairs', lab='1b',
      notes='The numbers are for the domain being taught now. On January 3, Standard, Priority, Essential: ' + '; '.join(f'{k} {a}, {b}, {c}' for k, (a, b, c) in PACE.items()) + '. Ask: "What will you do with the extra days?" They are for practice, pre-teaching and review. In some grades the gap is small, and that is fine.',
      cut='Show Grade 4 on the board. Pairs look at their own page later.')
CASE = [('Ready for a new step most days.', 0, 'Standard: every lesson.'), ('Keeps up, but needs practice days between new steps.', 1, 'Priority: fewer new steps, more practice.'),
        ('Needs a lot of help. Can hold on to the main ideas only.', 2, 'Essential. It is still grade level, not Intervention.'), ('Was on Priority. Now secure on the unit assessment.', 0, 'Move back up to Standard.')]
slide('1', 'Which pace?', '4 groups', '<div class="opts">' + ''.join(
      f'<div class="op" data-a="{a}"><b>Group {n}: {q}</b><span class="ch">' + ''.join(f'<button type="button" data-i="{i}">{c}</button>' for i, c in enumerate(('Standard', 'Priority', 'Essential'))) + f'</span><small>{w}</small></div>' for n, (q, a, w) in enumerate(CASE, 1)) + '</div>',
      secs=60, who='Teams', lab='1b', notes='A pace is for a group, not for one student. Teams hold up 1, 2 or 3 fingers for Standard, Priority or Essential, then you tap. Group 4 matters most: a pace is not for the whole year.', cut='Do Groups 3 and 4.')
slide('1', 'Now your own class', '3 of your students',
      '<div class="three own"><div class="b3 y"><b>1</b><h2>A student who is doing well</h2></div><div class="b3 k"><b>2</b><h2>A student who keeps up with help</h2></div><div class="b3 g"><b>3</b><h2>The student you worry about most</h2></div></div>'
      + '<div class="split"><div class="col">' + steps(['For each one, write in your book: what you see in class, the <b>pathway</b>, the <b>pace</b>.', 'Tell your partner. Your partner asks: <b>“What did you see that shows that?”</b>', 'Same answers? <b>Same group.</b> How many groups would you need: 1, 2 or 3?'])
      + '</div><p class="tip own2"><b>No names and no initials.</b> Write Student 1, 2 and 3. You will use Student 2 or 3 again in Session 2.</p></div>', secs=180, who='On your own, then your partner', team=True, lab='1c',
      notes='One minute of quiet thinking first, without the screen. Then Partner A answers, then Partner B. Then partners talk. Listen for evidence ("needs two examples before starting") and not labels ("is low"). This page of the book is the plan for the practice groups they make next.', cut='Do Student 2 and Student 3 only.')
# ---------------------------------------------------------------- 2 Groups
ORDER = [('See where we are in the year', 'the domain and the strand'), ('Give the strand assessment', 'Form A, to every student'), ('Mark it', 'find each student’s starting grade'),
         ('Make 1 to 3 groups', 'a name, a pathway and a pace'), ('Teach the first lesson', 'to the groups'), ('Give the domain assessment', 'at the end of the domain')]
slide('2', 'How groups are made', 'put it in order', '<div class="ord">' + ''.join(
      f'<button type="button" data-n="{n}"><i>?</i><span><b>{ORDER[n - 1][0]}</b><em>{ORDER[n - 1][1]}</em></span></button>' for n in (4, 1, 6, 3, 5, 2)) + '</div>'
      '<div class="rule"><b>New domain or strand?</b> Start again at 1, with new groups.</div>', secs=60, who='Pairs, then everyone', lab='2a',
      notes='Groups are made after students take the strand assessment, and again for each new domain or strand. Pairs number the six steps first. Then ask the room "What comes first?" and tap the cards in order. A right card gets its number. Ask: "Why can we not make groups before step 3?" Because the starting grades come from the assessment. Until there are groups, teach the whole class. A domain can go on after the break: Grade 3 and Grade 5 finish one now, so their next strand assessment comes later in January. An Intervention group also takes the strand retest, Form B, at the end.',
      cut='Do it together on the board.')
slide('2', 'Practice making groups', 'step 4, on the site', two(
      steps(['On <b>Home</b>, tap <b>Start</b>. Do steps 1 and 2.', 'At step 3, tap <b>Make my groups now</b>. It is only for practice.', 'Tap <b>Add a group</b>. <b>Give it a name.</b> Choose the <b>pathway</b>, then the <b>pace</b> or the <b>strand</b>. Your 3 students in the book help you.',
             'Swap. Your partner adds one more group.', 'Tap <b>Save and start teaching</b>. Gray? A group has no name yet.']),
      '<div class="side wide">' + shot('grp', 620, crop=GRP, alt='Step 4 of the set-up: a group with a name, a pathway, a grade and a pace') + '<p class="rule sm2"><b>Today is practice.</b> Real groups come after the strand assessment.</p>'
      '<p class="tip w"><b>Already have real groups on this computer?</b> Keep them. Practice on your partner’s computer, or only watch.</p></div>'), secs=240, who='Pairs', lab='2a',
      notes='Show Home on the board and point at the 4 steps of the set-up first. On a real day, step 3 comes first: give the strand assessment, mark it, then come back here. Today they skip it to learn the screen. A group name is never a student name. No Start button means that this computer already has groups. Are they real? Leave them alone. Keep the practice groups for now: Session 2 ends with deleting them.', cut='Make one group only.')
slide('2', 'Check it', 'My Teaching', two(
      steps(['Tap <b>My Teaching</b>. Find your group names.', 'Find <b>Upcoming assessment</b> and, below it, <b>the next lesson</b>.', 'Tap <b>My groups</b>. Change one pace. Tap <b>Save</b>. What changed below?'])
      + '<p class="tip"><b>Keep the practice groups for now.</b> You delete them at the end of Session 2.</p>',
      shot('mt', 760, MT, crop=(80, 110, 1210, 860), alt='My Teaching: the group names, the My groups button, the next assessment and the next lesson')), secs=75, who='Pairs', team=True, lab='2a',
      notes='Thumbs up when a pair can see its groups. This is the page they open every morning, once they have real groups. My groups is where they change a pace, and where they delete the groups at the end. If someone asks: groups live on one computer. With real groups, Use on another computer makes a link that carries them to the classroom computer.', cut='Do steps 1 and 2.')
# ---------------------------------------------------------------- 2b The lesson player, a first look (Ana, 31 Dec: introduce it in Session 1)
MAP = [('1', 'Lesson parts', 'Tap one to jump there.', 5, 68, 990, 36), ('2', 'Back and Next', 'One slide at a time.', 345, 718, 350, 45), ('3', 'Slides, PDF, Both', 'The student pages, or both.', 10, 718, 243, 45),
       ('4', 'Pens', 'Write. Clear takes it off.', 3, 112, 64, 252), ('5', 'Guide, Support, Tools', 'Your help for this slide.', 937, 116, 232, 44), ('6', 'Show answer', 'Hidden until you tap.', 1147, 719, 159, 44)]
slide('lp', 'The lesson player', 'a first look', '<div class="map"><div class="hs">' + ''.join(f'<button type="button" class="ht" data-h="{n}"><i class="n">{n}</i><span><b>{t}</b><em>{d}</em></span></button>' for n, t, d, *_ in MAP) + '</div>' +
      shot('regen', 960, [(n, x, y, w, h) for n, _, _, x, y, w, h in MAP], alt='The lesson player, a Grade 2 You Do slide').replace('<i class="ring"', '<i class="ring" data-r') + '</div>', secs=60, who='Everyone', lab='2b',
      notes='This is the screen they teach every lesson from. Tap each number and say one sentence for each. Ask the room about only one or two of them. They try it next. Guide, Support and Tools come back in Session 2.', cut='Show only 1, 2 and 5.')
slide('lp', 'Take a tour', 'of your own first lesson', two(
      '<div class="hunt">' + ''.join(f'<label><input type="checkbox"><i class="n">{i}</i><span>{t}</span></label>' for i, t in enumerate((
      'Open <b>your first lesson</b> from the pair page, number 2b. Do 4 tips open? Read them and tap <b>Next</b>.', 'Lesson parts: tap <b>We Do</b>. Then <b>Next</b> and <b>Back</b>.', 'Tap <b>PDF</b>, then <b>Both</b>, then <b>Slides</b>. Does a box open? Tap <b>Skip</b>.',
      'Tap the <b>Pen</b>. Circle something. Tap <b>Clear</b>.', 'Tap <b>Back to Home</b>.'), 1)) + '</div>',
      '<div class="side"><p class="tip"><b>In your book:</b> one thing I found, and one thing I want to try.</p>'
      '<p class="tip w"><b>Done early?</b> Look at the <b>Guide</b>. What does it tell you to say?</p></div>'), secs=180, who='Pairs', lab='2b',
      notes='The first lesson on a computer opens with 4 short tips. Nothing else works until a pair reads them or taps Skip. A computer that has opened a lesson before shows no tips. In PDF, a box called Start the lesson can open: tap Skip. Only the way around today. The tools, the supports and teaching a We Do come in Session 2. Swap who is on the computer after number 3. If a pair is lost, Back to Home always works.', cut='Do 1, 2 and 5.')
# ---------------------------------------------------------------- 3 Assessment
QS = [('Strand assessment, before a strand is first taught', 0), ('Unit pre and post assessments', 1), ('Domain assessment, at the end of a domain', 0), ('Weekly quiz', 1)]
slide('3', 'Required or suggested?', 'stand up or sit', '<div class="rs">' + ''.join(
      f'<div class="rq" data-a="{a}"><b>{t}</b><span class="ch"><button type="button" data-i="0">Required</button><button type="button" data-i="1">Suggested</button></span></div>' for t, a in QS) +
      '</div><p class="tip">Intervention groups also take the <b>strand retest (Form B)</b> at the end of the domain. That one is required too.</p>', secs=45, who='Everyone', lab='3a',
      notes='Read each one. People stand for required, sit for suggested. Then tap the answer.')
slide('3', 'Your first assessment', 'tap your grade', '<div class="pick" data-pick="tests"></div>'
      '<div class="rule sm2"><b>How to read it:</b> 3 questions for each grade, PK4 to Grade 5. Missed a grade = 0 or 1 right. <b>2 missed grades in a row? Stop.</b> Start at the first of the two.</div>',
      notes='Ask each team to say theirs before you tap it. Read the yellow rule slowly, twice: they use it on the next activity. Some grades had this assessment on the calendar before the break: if they gave it, they bring those results. Grade 3 also has a domain assessment soon: My Teaching shows the day.', lab='3a')
WHERE = [('Student A', (3, 3, 2, 1, 0), ('Grade 1', 'Grade 2', 'Grade 3'), 1, 'Grade 2: missed Grade 2 and Grade 3 in a row.'),
         ('Student B', (3, 2, 1, 2, 0, 1), ('Grade 1', 'Grade 2', 'Grade 3'), 2, 'Grade 3. Grade 1 is one miss alone, so keep going. Review Grade 1 too.'),
         ('Student C', (3, 1, 1), ('PK4', 'Kindergarten', 'Grade 1'), 1, 'Kindergarten: missed K and Grade 1 in a row.')]
slide('3', 'Where do they start?', 'read 3 results', '<div class="wh">' + ''.join(
      f'<div class="op" data-a="{a}"><b>{n}</b><span class="sc">' + ''.join(f'<i>{k}<em>{v}</em></i>' for k, v in zip(('PK4', 'K', 'G1', 'G2', 'G3', 'G4'), sc)) + '</span><span class="ch">' + ''.join(f'<button type="button" data-i="{i}">{c}</button>' for i, c in enumerate(cs)) + f'</span><small>{w}</small></div>'
      for n, sc, cs, a, w in WHERE) + '</div><p class="tip">Each number is <b>right answers out of 3</b>. Missed a grade = 0 or 1. Mark the missed grades in your book first, then find 2 in a row.</p>', secs=120, who='Pairs', lab='3b',
      notes='Do Student A together. Pairs do B and C. Student B is the tricky one: a single miss does not stop you. The rule is a guide. If you are not sure, try the next grade too.', cut='Do Students A and B.')
CH3 = ('Grade level', 'Catch-up', 'Short')
RES = [('Student A starts at Grade 2. Keeps up with help.', CH3, 0, 'Grade level, with support.'), ('Student B starts at Grade 3. Keeps up with help.', CH3, 0, 'Grade level, with support.'),
       ('Student C starts at Kindergarten. Cannot do the lessons.', CH3, 2, 'Intervention, Short path.')]
GUIDE = [('On grade level', 'Grade level pathway.'), ('1 or 2 grades behind', 'Grade level pathway, with support. Priority or Essential gives more time.<br><em>Cannot access the lessons, even with help?</em> Intervention, Catch-up path.'),
         ('More than 2 grades behind', '<em>Can access the lessons with help?</em> Grade level pathway, with support.<br><em>Cannot, even with help?</em> Intervention, Short path.')]
slide('3', 'From results to groups', 'the guidelines', '<div class="gd">' + ''.join(f'<p><b>{a}</b><span>{b}</span></p>' for a, b in GUIDE) + '</div>'
      '<div class="rule sm2"><b>Then make 1 to 3 groups.</b> Put students together whose starting grades are close, and who work well together. Teach the whole class together when you can.</div>'
      '<p class="gq"><b>The same 3 students, in a Grade 4 class.</b> Which pathway?</p><div class="opts">' + ''.join(f'<div class="op" data-a="{a}"><b>{q}</b><span class="ch">' + ''.join(f'<button type="button" data-i="{i}">{c}</button>' for i, c in enumerate(cs)) + f'</span><small>{w}</small></div>' for q, cs, a, w in RES) + '</div>', secs=120, who='Pairs', lab='3b',
      notes='This is the step between the marked papers and the groups. Read the guidelines, then pairs choose a pathway for Students A, B and C from the last slide. They are all in Grade 4. Ask "Which words made you decide?" before you tap. These are guidelines. Teachers decide with their grade team. More than 2 grades behind means: Grade 5 starting at Grade 2 or lower, Grade 4 at Grade 1 or lower, Grade 3 at Kindergarten or PK4. In Kindergarten to Grade 2, use Intervention only when the student cannot access the lessons. The Full path comes later, after a step check that is not passed yet.', cut='Read the guidelines. Do Students A and C.')
slide('3', 'Get yours ready', 'paper, key, day', two(
      steps(['Tap <b>Site</b>, then <b>Assessments</b>. Tap your strand. Open the <b>paper</b>.', 'Find the <b>first question for your grade</b>. Try it together.', 'Open the <b>key</b>. Check your answer.',
             '<b>Print</b> it or <b>show</b> it on the board? Choose.', 'Each in your own book: <b>which day, who gives it, who marks it</b>.']),
      shot('set3', 760, [('4', 103, 648, 351, 47)], crop=(70, 330, 1230, 438), alt='The strand assessment buttons: Paper, On the board, Key and Assign')), secs=210, who='Pairs', team=True, lab='3c',
      notes='This is the part they take back to class. Look at each plan: day, who gives it, who marks it. Teams should agree on one day. Students start on January 4, so no day can be before that.', cut='Skip step 2.')
slide('c1', 'Before you go', 'Session 1 check', '<div class="board" data-acts="0,1,2,3"></div><div class="exit"><b>In your book:</b><span>✓ I know the order: assess, mark, make groups, teach.</span><span>✓ My assessment has a day.</span><span>One question for Session 2: ____</span></div>', secs=60, who='Teams',
      notes='Teams with a gap name who will help them before Session 2. Take 1 question aloud. The others stay in the book for Session 2. Keep the practice groups until the end of Session 2.')
# ---------------------------------------------------------------- SESSION 2
slide('r2', 'Ready to', 'teach', '<p class="lead">Your first lesson: the tools, the supports, and teaching it.</p><p class="tip back2"><b>Same partner, same computer, same browser.</b> Open <b>Ma3loomat</b>, Elementary, Elementary Math. Tap <b>My PD book</b>. Tap <b>Site</b>: are your practice groups there?<b class="lvc" data-live hidden></b></p>', cls='cover',
      notes='Have this on the board as people come back. The books open with the notes of Session 1. No groups on Home? That pair is on another computer or browser, or made them inside the Ma3loomat page. They can go on: their first lesson opens from the pair page. A computer that is new to the live part types the code in the card, or taps Live in the book.')
REC = [('A Grade 5 student starts at Grade 3. Keeps up with help. Which pathway?', ('Grade level', 'Intervention'), 0, 'Grade level: can access it with help.'),
       ('2 missed grades in a row on the strand assessment. What now?', ('Keep going', 'Stop'), 1, 'Stop. Start at the first of the two.'),
       ('When do you make your real groups?', ('Before the strand assessment', 'After the strand assessment'), 1, 'After it, and again for each new domain or strand.')]
slide('r2', 'What do you remember?', 'books closed', '<div class="wh">' + ''.join(
      f'<div class="op" data-a="{a}"><b>{q}</b><span class="ch">' + ''.join(f'<button type="button" data-i="{i}">{c}</button>' for i, c in enumerate(cs)) + f'</span><small>{w}</small></div>' for q, cs, a, w in REC) + '</div>', secs=60, who='Partners',
      notes='Partners tell each other first, then you tap. Then answer 1 or 2 of the questions from the end of Session 1.', cut='Do the first two.')
# ---------------------------------------------------------------- 4 Lesson
slide('4', 'Your first lesson', 'tap your grade', '<div class="pick" data-pick="less"></div><p class="tip"><b>Does your lesson say Mon 4 Jan, and you give the strand assessment that day?</b> Teach the lesson on Tuesday.</p><p class="note"><b>No groups yet?</b> Teach it to the whole class. Find it on your grade page. <b>Intervention group?</b> The strand and the starting grade decide. The pair page has a list.</p>',
      notes='Every pair opens its own lesson now, at the pace they chose in Session 1. The day here is the first day you can teach it. Nobody needs groups to start: the lesson is on the grade page and on the pair page, and the whole class can do it together. Later, when real groups are saved, My Teaching shows the next lesson. If groups are made some days after the assessment, My Teaching starts from that day, so teach this first lesson from the grade page.', secs=30, who='Pairs', lab='4a')
slide('4', 'Tool hunt', 'on your own first lesson', two(
      '<div class="hunt">' + ''.join(f'<label><input type="checkbox"><i class="n">{i}</i><span>{t}</span></label>' for i, t in enumerate((
      '<b>Guide:</b> go to <b>We Do 2</b>. Read the <b>SAY</b> line to your partner.', '<b>Show me:</b> tap it in the Guide. How many steps?', '<b>Class echo:</b> say it together.',
      '<b>The +</b> on the problem: make it <b>Harder</b>, then <b>Easier</b>.'), 1)) + '</div>',
      '<div class="side"><p class="tip"><b>No + on your We Do 2?</b> Some problems do not have it. Open one of these from the pair page and go to We Do 2:<br><b>PK4 to Grade 2:</b> 1 more<br><b>Grades 3 to 5:</b> Factor pairs</p>'
      '<p class="tip w"><b>Done early?</b> Find <b>Common mistake</b> in the Guide. Do your students do that?</p></div>'), secs=180, who='Pairs', lab='4a',
      notes='They know the way around from Session 1. Now they look for what helps them teach. Use We Do 2, not We Do 1: We Do 1 is a partner talk, with the same SAY line in every lesson. Swap who is on the computer after number 2. Tap each line on the board as most pairs finish it.', cut='Do 1 and 4.')
slide('4', 'Show me, Play, Try it', 'inside a tool', two(
      steps(['On We Do 2, tap <b>Best tool 1</b>. It opens with your problem.', '<b>Show me:</b> ask “What comes next?” <b>Then</b> tap <b>Next step</b>.', '<b>Play steps:</b> the tool plays all the steps. Tap <b>Pause</b> to talk.', '<b>Try it:</b> a student does each step. The tool checks it.',
             'In your book: which one for <b>I Do</b>? <b>We Do</b>? A student who is <b>stuck</b>?'])
      + '<p class="tip"><b>Two Show me buttons:</b> in the Guide, you see the steps. In a tool, the picture moves.</p>',
      shot('play', 740, [('2', 676, 216, 141, 50), ('4', 818, 216, 90, 50), ('3', 634, 643, 352, 51)], crop=(70, 150, 985, 575), alt='The Ruler tool with Show me, Try it, Next step and Play steps')), secs=210, who='Pairs', lab='4b',
      notes='One tool only. Best tool 2 is for pairs who finish early. Swap after step 3. Model step 2 first: ask, wait, and only then tap. If you tap first, the tool does the thinking. One good answer: I Do = Show me with Next step. We Do = Try it together. Stuck = Play steps, then Try it. Listen for reasons, not one right answer.', cut='Skip step 5 and talk about it together.')
SUP = [('Concrete/visual', 'needs to touch it or see it'), ('ELL access', 'is new to English and needs words to say'), ('Tier 2-3 access', 'needs a smaller step first'), ('No writing access', 'knows it but cannot write it yet <small>PK4 to 2: every part. Grades 3 to 5: Homework</small>'), ('If stuck', 'has stopped and needs one good question <small>on some slides</small>')]
slide('4', 'Support', 'the right help for one student', two(
      '<div class="sup"><p class="hd">Tap <b>Support</b>, next to Guide. For a student who…</p>' + ''.join(f'<p><b>{a}</b><span>{b}</span></p>' for a, b in SUP) + '</div>'
      + steps(['Go back to <b>Student 2 or 3</b> in your book, from Session 1.', '<b>Choose one support</b> for that student on this slide. Write it in your book, and why.']),
      shot('support', 560, [('1', 1002, 116, 107, 42)], crop=(935, 100, 431, 385), alt='The Support tab: Concrete/visual, ELL access, Tier 2-3 access and No writing access')), secs=120, who='Pairs', lab='4c',
      notes='The support changes with every slide, so teachers do not need to plan it from zero. Push for a match: "Why this one, and not the others?" One support used well is better than five.', cut='Teams choose one support for one student together.')
slide('4', 'No writing access', 'show it without a pencil', two(
      steps(['In <b>Support</b>, go down to <b>No writing access</b>. Tap <b>On the board</b>.', 'Read the line. Your partner answers with <b>fingers, a card, or by pointing</b>.', 'Read <b>Correct when</b> in Support to check it.', '<b>Answer cards:</b> print a set for each student who needs it.'])
      + '<p class="tip"><b>Grades 3 to 5:</b> it is on the Homework problems. In your lesson, tap <b>Homework</b>, <b>Show</b>, then <b>Support</b>.</p>',
      shot('nwboard', 760, crop=(75, 200, 1215, 480), alt='No writing access on the board: hold up 3, 4 or 5')), secs=90, who='Pairs', lab='4c',
      notes='Say why it matters: a student who cannot write yet can still show the math. Every student can use it, not only one. An Intervention group in Grades 3 to 5 that uses a PK4 to Grade 2 lesson has it on every part.', cut='Show it on the board with the whole room holding up fingers.')
slide('4', 'Watch one', 'then teach one', two(
      '<div class="hunt"><p class="lead sm3">Tick what you see and hear:</p>' + ''.join(f'<label><input type="checkbox"><i class="n">{i}</i><span>{t}</span></label>' for i, t in enumerate((
      'Reads the <b>SAY</b> line.', '<b>Asks, then waits.</b> Nobody calls out.', 'Uses <b>one tool or one support</b>.', '<b>Class echo:</b> everyone says it.', '<b>Show answer</b> comes last.'), 1)) + '</div><p class="gorow">' + go('lessons/g2-measure-and-estimate-in-inches-and-feet/', 'Open the lesson on the board') + '</p>',
      shot('wedo', 780, [('1', 942, 340, 412, 37), ('2', 942, 380, 412, 37), ('4', 942, 462, 412, 56), ('5', 1147, 719, 159, 44)], alt='A Grade 2 We Do: find the length of the key')), secs=120, who='Everyone', lab='4d',
      notes='You teach this one: Grade 2, We Do 2, Find the length of the key. Use the Ruler tool. The room is your class. Really wait about 5 seconds after you ask. Practise it once before the PD. Then ask: "What did you see me do before I showed the answer?"', cut='Do not skip this. Make the tool hunt shorter instead.')
slide('4', 'Teach one We Do', 'your partner is the class', two(
      steps(['<b>Plan.</b> Partner A: We Do 2. Partner B: We Do 3. Read the Guide. Choose <b>one tool or one support</b>.', '<b>Teach.</b> Say it. Ask it. <b>Wait.</b> Class echo. Show answer last.', 'Your partner is a student and makes <b>the common mistake</b> in the Guide.', '<b>Feedback.</b> Then swap.']).replace('class="steps"', 'class="steps big"'),
      shot('wedo', 440, crop=(937, 172, 427, 440), alt='The Guide: SAY, ASK, LOOK FOR, CLASS ECHO and COMMON MISTAKE') + '<div class="side nar"><div class="talk"><span>Tell your partner</span><b>“I liked how you ____.”</b><b>“Next time, try ____.”</b></div><p class="tip w"><b>Time left?</b> Teach it again, with the “next time” idea.</p></div>'), secs=120, who='Pairs', team=True, lab='4d',
      notes='The most important activity of the day: 8 minutes in all. Read the Guide first, without the book. Then A writes, then B. Tap the timer three times: once to plan, once for Partner A, once for Partner B. After each turn give one minute for feedback. Listen for the wait after the question. Both partners must teach.', cut='Keep it whole. Shorten activity 5 instead.')
# ---------------------------------------------------------------- 5 Options
OPT = [('Three students finish early and need a stretch.', ('Extra Practice', 'Advanced Practice'), 1, 'Advanced Practice: harder work, on their own.'),
       ('Six students need more of the same.', ('Extra Practice', 'Advanced Practice'), 0, 'Extra Practice: more problems of the same kind.')]
WAY = [('Whole class', 'Everyone together. The assistant sits with students who need help.'), ('2 groups', 'One learns with you. One reviews with the assistant. Then swap. <b>No assistant?</b> They review on their own.'), ('3 groups', 'One with you, one reviews, one practices. Then rotate.')]
slide('5', 'What would you tap?', '2 classrooms', '<div class="opts">' + ''.join(
      f'<div class="op" data-a="{a}"><b>{q}</b><span class="ch">' + ''.join(f'<button type="button" data-i="{i}">{c}</button>' for i, c in enumerate(cs)) + f'</span><small>{w}</small></div>' for q, cs, a, w in OPT) + '</div>'
      + two('<p class="tip"><b>The same 2 buttons everywhere.</b> Tap 2 groups, 3 groups, Extra Practice, Advanced Practice or Homework. Each one asks: <b>Show</b> on the board, or <b>Print</b>?</p>',
            shot('groups', 700, [('1', 64, 69, 63, 34), ('2', 8, 112, 332, 158)], crop=(0, 50, 780, 330), alt='Tapping 2 groups opens Show or Print')), secs=45, who='Teams',
      notes='Teams answer out loud. Tap their choice. Then point at Show and Print: they use both on the next slide.', cut='Go straight to the next slide.')
slide('5', 'Your first lesson', 'your way', two(
      '<div class="sup way">' + ''.join(f'<p><b>{a}</b><span>{b}</span></p>' for a, b in WAY) + '</div>' + steps(['In your lesson, tap your choice. Groups? Tap <b>Show</b>, then <b>Who does what</b>.', 'Tap <b>Print</b>. Look at the pages. Close it.', 'In your book: my choice, and <b>who leads each group</b>.']),
      shot('who', 620, [('1', 886, 69, 80, 34)], crop=(5, 60, 965, 610), alt='Who does what for 3 groups: with you, practice, review')), secs=210, who='Pairs', team=True,
      notes='They look at Print, they do not print today. In the 3 group plan, the group that needs the most help is with the teacher first. For a first week, whole class is a good choice: say so. Teams with an assistant decide who leads each table.', cut='Choose together as a team, and write it.')
# ---------------------------------------------------------------- 6 Number Fluency
slide('6', 'Run one drill', 'every day, a few minutes', two(
      steps(['Open <b>Number Fluency</b>. Tap your grade.', 'Tap <b>Settings</b>. Turn on <b>Class goal and confetti</b>.', 'Tap <b>Start: 10 problems</b>. Pick <b>5 s</b>. Write the answers on paper.', 'Tap <b>Show the answer</b>. Thumbs up? Tap <b>Most got it</b>. If not, tap <b>Not yet</b>.'])
      + '<p class="tip"><b>Use it any time:</b> a warm-up, morning entry work or homework. <b>In your book:</b> when will you use it this week?</p>',
      shot('nfset', 760, [('2', 700, 520, 652, 50), ('3', 97, 675, 1258, 80)], alt='Number Fluency settings with the class goal turned on')), secs=180, who='Teams, one computer', team=True,
      notes='One computer for each team this time. One person is the teacher, the rest are the class. Sound on. The class goal stays off until a teacher turns it on. Then say the other ways to use it: a warm-up before the lesson, morning entry work, or homework. For work on paper, a teacher can print a sheet from the same page. Teams that finish early swap the teacher and run one more.', cut='Run one drill on the board with everyone.')
# ---------------------------------------------------------------- 7 Help and feedback
slide('7', 'Stuck? Tell us', 'send one real note', '<div class="pair2">' + shot('help', 640, [('1', 948, 4, 412, 758)], alt='Help opens on the right with steps for this page') + shot('fbl', 640, [('2', 403, 8, 560, 750)], alt='Feedback on one problem in a lesson') + '</div>' +
      '<div class="two2"><p class="tip"><b>1 Help</b> is on every page. Tap <b>Show me this page</b>.</p><p class="tip"><b>2 Feedback</b> is on every page and every problem. Each pair sends <b>one real note</b> now: something wrong, or an idea.</p></div>', secs=100, who='Pairs', team=True,
      notes='This is the first year. We fix what teachers tell us. The name is optional. Real notes only, please: each one is read. No student names in a note.')
# ---------------------------------------------------------------- 8 Ready check
slide('8', 'Delete your practice groups', 'real ones later', two(
      steps(['Open <b>My Teaching</b>, then <b>My groups</b>.', 'Tap <b>Delete my groups</b>.', 'Read the names. Tap <b>Yes, delete them</b>.', 'Go to <b>Home</b>. The groups are gone. Your class still has its next lesson.'])
      + '<p class="tip w"><b>Real groups on this computer?</b> Keep them. Tap <b>Keep them</b>.</p>',
      '<div class="side wide real"><h2>Your real groups</h2>' + steps(['Give the <b>strand assessment</b>. Mark it.', 'On <b>Home</b>, tap <b>Continue the set-up</b>. Make 1 to 3 groups.', 'Teach the first lesson.']) + '</div>') + '<div class="rule"><b>Real groups come after the strand assessment.</b> New domain or strand? Assess again, then make new groups.</div>', secs=60, who='Pairs',
      notes='Every pair does this now, before the ready check. Ask one person to say the order aloud: assess, mark, make groups, teach. Home then shows the class with no groups, its next lesson and Continue the set-up. So everyone is ready for Monday without groups, and Continue the set-up is where they make the real groups later. Read the names on the question first: it deletes every group on that computer.', cut='Do it on the board, then everyone does it on their computer. Do not skip it.')
PATH = [('02 Lessons', 0), ('04 Grade 3', 1), ('01 Place Value', 2), ('01 Round to the nearest 10', 3)]
slide('8', 'Find your lesson', 'in Google Drive', two(
      steps(['In <b>Shared drives</b>, open the Awsaj Elementary hub, <b>Math Curriculum PK-5</b>, then <b>Awsaj Math Curriculum 2026-27</b>.', 'Open <b>01 Calendars and pacing</b>, your grade, then the calendar. Tap the tab for your pace.',
             'Find the <b>week of January 4</b>. PK4: the week after. <b>The last column gives the lesson’s folder.</b>', 'Open that folder in <b>02 Lessons</b>. The slides, the PDF, the homework and the keys are there.'])
      + '<p class="tip"><b>Know its name?</b> Type it in the Drive search box.</p>',
      '<div class="side wide"><div class="fold"><b class="ex">For example</b>' + ''.join(f'<p style="margin-left:{34 * d}px"><i></i>{n}</p>' for n, d in PATH) + '</div>'
      '<p class="tip w"><b>Intervention?</b> Folder 03. <b>Assessments?</b> Folder 04.</p></div>'), secs=150, who='Pairs',
      notes='Show it once on the board with one grade, then pairs find their own first lesson. The shared drive is called Awsaj Elementary Curriclum Hub: the name is spelled that way. The Drive holds the same lessons and assessments as the site, so teachers can use it when the site is not open. The folder 00 Start here has an index of all the lessons and papers. On January 3, this week means Monday 4 to Thursday 7 January. PK4 starts on Sunday 10 January, so PK4 looks one week later. The day of each first lesson is on the grade page of the book. A pair that cannot open the shared drive watches the board and writes that on its exit ticket.', cut='Show it on the board only. The steps are in the book.')
slide('8', 'Ready check', 'are we ready? Thank you!', '<div class="board" data-acts="0,1,2,3,4,5,6,7"></div><div class="exit"><b>Exit ticket: page 36 of your book.</b><span>1. Fill it in. Some of it is there already.</span><span>2. Tap <b>Download my book</b>.</span><span>3. Then your partner does it too.</span></div>', secs=120, who='Teams',
      notes='The board shows what each team ticked. Tap a box: open that slide, or send that team to the activity. Their books ask: Go there, or Stay here. Tap the name of an activity to send everyone. Teams with a gap finish it now or name who will help them. Each person fills in their own exit ticket (page 36), then taps Download my book. Partner B does it too: the book asks for it. To read the tickets, ask people to send you the PDF. Read them the same day, answer the questions before the first lesson, and give access to anyone who could not open the Drive. Thank everyone and close here.')

# ---------------------------------------------------------------- the page of the PD book that goes with a slide: Start activity (deck.js) opens it in every joined book
PAGE = {('0', 'Open the site'): 'today', ('1', 'Which pathway?'): 'a1', ('1', '3 paces'): 'a1b', ('1', 'Which pace?'): 'a1b', ('1', 'Now your own class'): 'a1b', ('2', 'How groups are made'): 'a2', ('2', 'Practice making groups'): 'a2', ('2', 'Check it'): 'a2',
        ('lp', 'Take a tour'): 'a4', ('3', 'Your first assessment'): 'a3', ('3', 'Where do they start?'): 'a3b', ('3', 'From results to groups'): 'a3b', ('3', 'Get yours ready'): 'a3', ('c1', 'Before you go'): 'a3b', ('r2', 'What do you remember?'): 's2',
        ('4', 'Tool hunt'): 'a4b', ('4', 'Show me, Play, Try it'): 'a4t', ('4', 'Support'): 'a4s', ('4', 'No writing access'): 'a4s', ('4', 'Watch one'): 'a4c', ('4', 'Teach one We Do'): 'a4c', ('5', 'What would you tap?'): 'a5b', ('5', 'Your first lesson'): 'a5',
        ('6', 'Run one drill'): 'a6', ('7', 'Stuck? Tell us'): 'a7', ('8', 'Delete your practice groups'): 'a8', ('8', 'Ready check'): 'exit'}
assert set(PAGE) <= {(s['sec'], s['title']) for s in S}, set(PAGE) - {(s['sec'], s['title']) for s in S}

# ---------------------------------------------------------------- when to go to the site and when to come back (Ana, 31 Dec): (the button to tap, what to do there, the page of the site, what to do back in the book)
ST, PP, HOME, PAIR = 'Tap Site', 'Tap Pair page', 'index.html', 'pd/session/'
CUE = {('0', 'Open the site'): (ST, 'see Home', HOME, 'tick page 2'), ('1', '3 paces'): (ST, 'find the 3 paces', HOME, 'write the 3 numbers'), ('2', 'Practice making groups'): (ST, 'make your groups, tap Save', HOME, 'tick each step'),
       ('2', 'Check it'): (ST, 'change one pace', HOME, 'tick We are ready'), ('lp', 'Take a tour'): (PP, 'open your lesson', PAIR, 'one thing I found'), ('3', 'Get yours ready'): (ST, 'paper and key', HOME, 'write the day'),
       ('4', 'Tool hunt'): (PP, 'open your lesson', PAIR, 'tick what you found'), ('4', 'Show me, Play, Try it'): (ST, 'try one tool', HOME, 'when will I use it?'), ('4', 'Support'): (ST, 'open Support', HOME, 'write one support'),
       ('4', 'No writing access'): (ST, 'try it together', HOME, 'tick each step'), ('4', 'Teach one We Do'): (ST, 'your We Do', HOME, 'tick what you saw'), ('5', 'Your first lesson'): (ST, 'try groups', HOME, 'write my choice'),
       ('6', 'Run one drill'): (ST, 'run one drill', 'number-fluency.html', 'when will I use it?'), ('7', 'Stuck? Tell us'): (ST, 'send one note', HOME, 'tick We are ready'), ('8', 'Delete your practice groups'): (ST, 'delete the groups', HOME, 'tick it'),
       ('8', 'Find your lesson'): ('Open Google Drive', 'find your folder', '', 'tick what you opened')}   # the job, not a step number: the book has steps of its own
assert set(CUE) <= {(s['sec'], s['title']) for s in S}, set(CUE) - {(s['sec'], s['title']) for s in S}
def cue(k):
    if k not in CUE: return ''
    a, w, u, b = CUE[k]; h = f'href="../../../{u}" data-site="{u}"' if u else 'href="https://drive.google.com/drive/shared-drives"'
    return f'<div class="cue"><a {h} target="_blank" rel="noopener"><b>{a}</b><span>{w}</span></a><i>then</i><p><b>Back to My PD book</b><span>{b}</span></p></div>'

# ---------------------------------------------------------------- Go live (Ana, 31 Dec: "I will be walking them through each part on the live site"): the presenter shows it on the site first. (the page of the site, or that page and the button to tap there; the page of the book; what to show, one by one)
G2L, NAV = 'lessons/g2-measure-and-estimate-in-inches-and-feet/', lambda n: f'index.html|[data-nav="{n}"]'; WD2 = '#slide=12&slides'   # We Do 2 is slide 12 of this lesson; the site opens where it was left, so Home is a tap too
LIVE = {('1', 'Two pathways'): (NAV('home'), 'a1', ['Grade level pathway: a button for each grade', 'Intervention pathway: a button for each strand']),
        ('1', '3 paces'): ('index.html|[data-grade="G4"]', 'a1b', ['The 3 paces, top right', 'Tap Priority, then Essential. The number of lessons changes', 'Look at the lessons below. What does Essential leave out?']),
        ('2', 'Practice making groups'): (NAV('home'), 'a2', ['On Home, tap Start', 'Point at the 4 steps. On a real day, the assessment (step 3) comes first', 'Type a name. Tap a grade. Tap Next, then Next again', 'Today: tap Make my groups now', 'Tap Add a group. Give it a name, a pathway, and a pace or a strand', 'Tap Save and start teaching']),
        ('2', 'Check it'): (NAV('track'), 'a2', ['Find the group names', 'Find Upcoming assessment and the next lesson', 'Tap My groups. Change one pace. Tap Save']),
        ('lp', 'The lesson player'): (G2L, 'a4', ['Tips open? Tap Skip. Lesson parts: tap one to jump there', 'Back and Next', 'Slides, PDF, Both', 'Pens: write, then Clear', 'Guide, Support, Tools', 'Show answer']),
        ('3', 'Your first assessment'): (NAV('assess'), 'a3', ['Assessments: a page for each grade and each strand', 'Tap one strand. Open the paper', 'Open the key', 'How to read it: 2 missed grades in a row? Stop']),
        ('4', 'Show me, Play, Try it'): (G2L + WD2, 'a4t', ['In the Guide, tap Best tool 1. It opens on Show me', 'Ask “What comes next?” Then tap Next step', 'Tap Play steps, then Pause', 'Try it: the tool checks each step']),
        ('4', 'Support'): (G2L + WD2, 'a4s', ['Tap Support, next to Guide. Point at each kind of help', 'Go down to No writing access. Tap On the board. Everyone answers with fingers', 'Close it. Read Correct when, in Support']),
        ('4', 'Watch one'): (G2L + WD2, 'a4c', ['Tap Guide. Read the SAY line', 'Ask, then wait', 'Use one tool or one support', 'Class echo: everyone says it', 'Show answer comes last']),
        ('5', 'Your first lesson'): (G2L, 'a5', ['Tap 2 groups or 3 groups, then Show', 'Tap Who does what', 'Tap Print. Look at the pages. Close it']),
        ('6', 'Run one drill'): ('number-fluency.html', 'a6', ['Tap a grade', 'Tap Settings. Turn on Class goal and confetti. Tap Close', 'Tap Start today’s round. Pick 5 seconds. Then Start the round', 'Stop after 2 problems. Say: at the end, Show the answer, then Most got it or Not yet']),
        ('7', 'Stuck? Tell us'): (NAV('home'), 'a7', ['Tap Help, then Show me this page', 'Tap Feedback. Show where to write the note']),
        ('8', 'Delete your practice groups'): (NAV('track'), 'a8', ['Tap My groups', 'Tap Delete my groups', 'Read the names. Tap Yes, delete them', 'Tap Home: the class still has its next lesson'])}
# the seconds a Go live adds to the slide (0: it is the slide's own time). The run sheet shows them
LSEC = {'Two pathways': 45, '3 paces': 45, 'Practice making groups': 90, 'Check it': 30, 'The lesson player': 0, 'Your first assessment': 60, 'Show me, Play, Try it': 45, 'Support': 45, 'Watch one': 0, 'Your first lesson': 60, 'Run one drill': 45, 'Stuck? Tell us': 30, 'Delete your practice groups': 30}
assert {t for _, t in LIVE} == set(LSEC)
assert set(LIVE) <= {(s['sec'], s['title']) for s in S}, set(LIVE) - {(s['sec'], s['title']) for s in S}

# ---------------------------------------------------------------- page
def render():
    out = []
    for s in S:
        _, ses, num, nm, _ = R[s['sec']]
        tag = f'<span class="act"><b class="ses">Session {ses}</b><i>{s["lab"] or num}</i>{E(nm)}</span>'
        t = f'<button type="button" class="chip" data-secs="{s["secs"]}" title="Start or reset the timer (T)">Timer</button>' if s['secs'] else ''
        st = f'<button type="button" class="start" data-start="{PAGE[(s["sec"], s["title"])]}" hidden>Start activity</button>' if (s['sec'], s['title']) in PAGE else ''
        lv = LIVE.get((s['sec'], s['title'])); lv = f'<button type="button" class="live" hidden data-u="{E(lv[0], quote=True)}" data-pg="{lv[1]}" data-pts="{E("|".join(lv[2]), quote=True)}">Go live</button>' if lv else ''
        who = f'<span class="who">{E(s["who"])}</span>' if s['who'] else ''
        team = f'<div class="team" data-act="{s["sec"]}"><span>Team done?</span></div>' if s['team'] else ''
        note = f'<aside class="notes"><b>Say and do</b><p>{E(s["notes"])}</p>' + (f'<b>Short of time</b><p>{E(s["cut"])}</p>' if s['cut'] else '') + '</aside>'
        if s['cls'] == 'cover':
            out.append(f'<section class="slide cover" data-s="{ses}" data-p="{s["sec"]}"><div class="cv"><p class="k">Elementary Math · professional learning</p><p class="sn">Session {ses}</p><h1>{s["title"]} <em>{s["em"]}</em></h1>{s["body"]}<div class="sw">' + ''.join(f'<i style="background:{c}">{k}</i>' for k, c in COL.items()) + f'</div></div>{note}</section>')
            continue
        out.append(f'<section class="slide" data-s="{ses}" data-p="{s["sec"]}"><header>{tag}<span class="r">{who}{lv}{st}{t}</span></header><h1>{s["title"]} <em>{s["em"]}</em></h1><div class="body">{s["body"]}</div>{team}{cue((s['sec'], s['title']))}{note}</section>')
    return '\n'.join(out)

# one tick row for each activity: a second one would take the first tick off again
assert [s['sec'] for s in S if s['team']] == [str(i) for i in range(8)], [s['sec'] for s in S if s['team']]
FIX = render().replace('>Int</i>', '>Intervention</i>')
dots = ''.join(f'<button type="button" class="sl" data-ses="{n}">Session {n}</button>' + ''.join(f'<button type="button" class="dot" data-go="{i}" title="{E(nm)}"><i>{num}</i><span>{E(nm)}</span></button>' for i, ses, num, nm, _ in RUN if ses == n) for n in (1, 2))
nav = f'<nav id="bar"><button type="button" id="back">Back</button><div id="dots">{dots}</div><span id="num"></span><button type="button" id="nb" title="Presenter notes (N)">Notes</button><button type="button" id="next">Next</button></nav>'
open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8').write(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ready to teach · Session 1 and Session 2 · Elementary Math</title>
<!-- MADE BY build.py: edit that, not this. Arrows or Page Up / Down move, T timer, N presenter notes, #N opens slide N. -->
<link rel="stylesheet" href="deck.css"></head><body>
<div id="deck">
{FIX}
{nav}
</div>
<script>{DJS}</script><script src="../live-link.js"></script><script src="deck.js"></script></body></html>
''')

def table(ses):
    rows = ''; t = 0
    for i, n, num, nm, m in RUN:
        if n != ses: continue
        ss = [(k, s) for k, s in enumerate(S, 1) if s['sec'] == i]
        rows += f'<tr class="p"><td>{t} to {t + m}</td><td colspan="3"><b>{num + ". " if num.isdigit() else ""}{E(nm)}</b> · {m} min</td></tr>'
        for k, s in ss:
            ti = f'Session {ses}: ' + s['title'] + ' ' + s['em'] if s['cls'] == 'cover' else (s['lab'] + ' ' if s['lab'] else '') + s['title'] + ': ' + s['em']
            rows += f'<tr><td>Slide {k}' + (f'<br>{s["secs"] // 60}:{s["secs"] % 60:02d}' if s['secs'] else '') + (f'<br><b>Go live {LSEC[s["title"]] // 60}:{LSEC[s["title"]] % 60:02d}</b>' if (s['sec'], s['title']) in LIVE and LSEC[s['title']] else '') + f'</td><td><b>{E(ti)}</b><br>{E(s["who"])}</td><td>{E(s["notes"])}</td><td>{E(s["cut"])}</td></tr>'
        t += m
        used = sum(s['secs'] for _, s in ss)
        liv = sum(LSEC[s['title']] for _, s in ss if (s['sec'], s['title']) in LIVE); more = 480 - next((s['secs'] for _, s in ss if s['title'] == 'Teach one We Do'), 480)   # Teach one takes 8 minutes: its timer runs three times
        print(f'  {num} {nm}: timers {used + more} s, Go live {liv} s, of {m * 60} s'); assert used + more + liv <= m * 60, (nm, used, more, liv, m * 60)
    return f'<table><tr><th>Minutes</th><th>Slide</th><th>Say and do</th><th>Short of time</th></tr>{rows}</table>'
open(os.path.join(HERE, 'run-sheet.html'), 'w', encoding='utf-8').write(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Run sheet · Session 1 and Session 2</title><!-- MADE BY build.py --><style>
@font-face{{font-family:Archivo;font-weight:100 900;src:url(../../fonts/Archivo-normal.woff2)}}
@page{{size:A4;margin:12mm}}body{{font:12.5px/1.3 Archivo,sans-serif;color:#1A1614;max-width:190mm;margin:10mm auto}}h1{{font-size:26px;margin:0 0 4px}}h2{{font-size:21px;margin:14px 0 4px}}.nx{{break-before:page}}
table{{border-collapse:collapse;width:100%}}td,th{{border-bottom:1px solid #D6CDBD;padding:5px 6px;vertical-align:top;text-align:left}}td:first-child{{white-space:nowrap;width:18mm}}td:nth-child(2){{width:42mm}}td:nth-child(4){{width:36mm;color:#6B6158}}
.p td{{background:#F6C96A;border-bottom:2px solid #1A1614}}tr{{break-inside:avoid}}li{{margin:2px 0}}@media print{{body{{margin:0}}}}</style></head><body>
<h1>Run sheet: Ready to teach</h1><p>Two sessions of 45 minutes. The minutes are only on this sheet, for the presenter. The slides, the pair page and the book do not show them. Open the slides from PD mode (<b>pd-mode.html</b>), so Alt+S switches between the slides and the site.</p>
<ul><li><b>Backup:</b> save the PDF copy of the slides (PD page) and the PDF of the PD book on your computer, and print about 5 books. The slides and the book work without each other.</li><li><b>Live:</b> in PD mode, tap <b>Live</b>, then <b>Start live</b>. The code shows on slide 3. People type it when their book opens. <b>Go live</b> flashes on each slide that you show on the site first. Tap it: the right page of the site opens, a line at the top says what to show, one thing at a time, and the books say <b>Look at the board</b>. At the end tap <b>Your turn</b>: the slides come back and the activity starts in every book. <b>Start activity</b>, at the top of a slide, does only that last part. When people then tap Site, the right page of the site opens. A person who is typing gets a button instead. <b>Ready check:</b> tap a box to open that slide, or to send only that team to the activity. Their books ask if they want to go or stay. People can also open any activity themselves: they tap its number at the bottom of the book. Live shows the teams and the whole group, never a name: an activity turns green when 80% of the people are done (tap <b>Green at</b> to change it), and that team lights on the slides too. <b>Answers</b> shows what the group said, once 5 people have answered. Open it after most are done, so that early answers do not lead the others. Read the comments first: tap <b>Show comments</b>, and tap one to take it away. People with a paper book are not in the count, so tap their team on the slide. In Session 2, open PD mode on the same computer: the code is the same. If it says Not connected, go on with the slides and tap the teams yourself. Afterwards tap More, then Save the summary. Everything is deleted after 7 days.</li><li><b>Time for Go live:</b> the first column shows it. In Session 2 it is tight in activity 4: keep each one under a minute. Short of time? Skip Go live on 4b first, then on 5: the steps are on the slide and in the book.</li><li><b>Before:</b> no groups on your own computer (My Teaching, My groups, Delete my groups), or Home has no Start button to show on slide 10. About 5 paper PD books as spares, paper for the drill, sound on, one computer for each pair, online. Practise the model We Do once (Session 2, 4d).</li>
<li><b>Groups:</b> the groups made in the PD are practice. Every pair deletes them at the end of Session 2. Real groups come after the strand assessment, again for each new domain or strand.</li>
<li><b>Partners:</b> one is on the computer, one reads the steps, both answer in their own book on the screen (A or B at the top). They swap at every new number.</li>
<li><b>Links:</b> the site is {SITE.replace("https://", "")}. The PD books are {SITE.replace("https://", "")}/pd/book/ and the button Pair page is there. People reach them from Ma3loomat: Elementary, Elementary Math, then My PD book in the yellow bar. People with a paper book do the same and write on paper.</li>
<li><b>Keys:</b> arrows move, T starts the timer, N shows these notes on the slide.</li></ul>
<h2>Session 1</h2>{table(1)}<h2 class="nx">Session 2</h2>{table(2)}</body></html>
''')
S2 = [s['cls'] == 'cover' for s in S].index(True, 1) + 1
print(len(S), 'slides; Session 2 starts at slide', S2, '; timers', [sum(s['secs'] for s in S if R[s['sec']][1] == n) // 60 for n in (1, 2)], 'of 45 min each')

# ---------------------------------------------------------------- the pair page: one grade, the real links, 9 short tasks
TASKS = [(['Start from Ma3loomat: Elementary, Elementary Math. Work in the site’s own tab.', 'Tap your grade above.'], 'index.html', 'Open the site'),
 (['1a. Grade level or Intervention? Sort Amal, Yousef, Noor and Hamad. Say why for Noor and Hamad.', '1b. Open your grade page. Tap each pace. Write the 3 lesson numbers.', '1c. Your own class: 3 students, a pathway and a pace for each. No names.'], 'index.html', 'Open Home, then tap your grade'),
 (['2a. The order: see where we are in the year, give the strand assessment, mark it, make groups, teach, give the domain assessment. Then again for each new domain or strand.', 'Practice. Home: tap Start. Make 1 to 3 groups, each with a name. Tap Save and start teaching.', 'Real groups on this computer already? Keep them. Practice on your partner’s computer, or only watch.', 'My Teaching: find your groups and the next assessment. Tap My groups. Change one pace. Tap Save.'], 'index.html', 'Open Home'),
 (['3b. Where do they start? Read the 3 results in your book. Then use the guidelines: which pathway for each student?', '3c. Open the paper. Find the first question for your grade.', 'Open the key.', 'Write: which day, who gives it, who marks it.'], 'tests', ''),
 (['4a. Open your lesson, at the pace you chose. Go to We Do 2. Find: Guide, Show me, Class echo, the +.', '4b. Open Best tool 1. Try Show me, Play steps and Try it.', '4c. Open Support. Choose one support for Student 2 or 3.', '4c. Try No writing access with your partner.', '4d. Plan and teach: Partner A We Do 2, Partner B We Do 3.'], 'less', ''),
 (['Your first lesson, your way: whole class, 2 groups or 3 groups. Groups? Tap Show, then Who does what.', 'Write who leads each group.', 'Tap Print. Look at the pages. Close it.'], '', ''),
 (['Settings: turn on Class goal and confetti.', 'Start: 10 problems. Run one drill with your team.', 'Choose when you will use it: a warm-up, morning entry work or homework.'], 'number-fluency.html', 'Open Number Fluency'),
 (['Tap Help, then Show me this page.', 'Send one real note with Feedback.'], '', ''),
 (['Delete your practice groups: My Teaching, My groups, Delete my groups, then Yes, delete them. Real groups come after the strand assessment.', 'Our first assessment has a day.', 'We each taught one We Do.', 'Fill in your own exit ticket in your book. Then tap Download my book.'], 'index.html', 'Open Home')]
assert len(TASKS) == len(PARTS)
TOUR = (['Open your first lesson below. Do 4 tips open? Read them and tap Next.', 'Tap We Do in the lesson parts. Then Next and Back.', 'Tap PDF, then Both, then Slides. Does a box open? Tap Skip.', 'Tap the Pen. Circle something. Tap Clear.', 'Tap Back to Home.'], 'less1', '')
def card(i, xs, u, l):
    return (f'<section class="t" data-t="{i}"><h2><i>{i}</i>{E(PARTS[int(i)] if i.isdigit() else "The lesson player")}</h2>' + ''.join(f'<label><input type="checkbox" data-c="{i}.{j}"><span>{E(x)}</span></label>' for j, x in enumerate(xs)) +
            (f'<div class="links" data-l="{u}"></div>' if u in ('tests', 'less', 'less1') else f'<div class="links"><a href="../../{u}" target="awsajsite">{l}</a></div>' if u else '') + '</section>')
cards = ''.join(f'<h2 class="sh">Session {n}</h2><main>' + ''.join(card(r[2], *(TOUR if r[0] == 'lp' else TASKS[int(r[0])])) for r in RUN if r[1] == n and (r[0].isdigit() or r[0] == 'lp')) + '</main>' for n in (1, 2))
open(os.path.join(HERE, '..', 'index.html'), 'w', encoding='utf-8').write(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Pair page · Session 1 and Session 2 · Elementary Math</title>
<!-- MADE BY deck/build.py: edit that, not this. One computer for two teachers: their grade, their links, their tasks. Ticks stay on this computer. -->
<style>
@font-face{{font-family:Archivo;font-weight:100 900;src:url(../fonts/Archivo-normal.woff2)}}@font-face{{font-family:Fraunces;font-style:italic;font-weight:100 900;src:url(../fonts/Fraunces-italic.woff2)}}
*{{box-sizing:border-box}}body{{margin:0;background:#FBF7EF;color:#1A1614;font:18px/1.35 Archivo,system-ui,sans-serif}}a:focus-visible,button:focus-visible,input:focus-visible{{outline:4px solid #1F4E8C;outline-offset:2px}}
.top{{background:#F6C96A;border-bottom:4px solid #1A1614;padding:20px max(16px,calc(50vw - 560px))}}h1{{margin:0;font-size:42px;letter-spacing:-.02em;line-height:1.1}}h1 em{{font:italic 500 38px Fraunces}}.top p{{margin:6px 0 14px}}
.gs{{display:flex;gap:10px;flex-wrap:wrap}}.gs button{{font:900 24px Archivo;color:inherit;min-width:62px;height:56px;padding:0 14px;border:3px solid #1A1614;border-radius:14px;cursor:pointer}}.gs button[aria-pressed=true]{{box-shadow:0 0 0 4px #F6C96A,0 0 0 8px #1A1614}}
main{{max-width:1152px;margin:0 auto;padding:12px 16px 26px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:18px;align-items:start}}
.t{{background:#fff;border:3px solid #1A1614;border-radius:18px;overflow:hidden;padding-bottom:12px}}.t h2{{margin:0 0 8px;background:#1A1614;color:#fff;font-size:21px;padding:10px 14px;display:flex;gap:12px;align-items:center}}.t h2 i{{font-style:normal;background:#F6C96A;color:#1A1614;border-radius:50%;width:34px;height:34px;display:grid;place-items:center;flex:none}}.sh{{max-width:1152px;margin:22px auto 0;padding:0 16px;font-size:32px;letter-spacing:-.02em}}
.t.done h2{{background:#1B6130}}label{{display:flex;gap:12px;padding:8px 14px;cursor:pointer}}label input{{width:24px;height:24px;flex:none;accent-color:#1B6130;margin:0}}
.links{{display:grid;gap:8px;padding:8px 14px}}.links a{{background:#1A1614;color:#fff;text-decoration:none;font-weight:700;border-radius:12px;padding:11px 14px}}.links a.k{{background:#5B3AA6}}.links b{{font-size:16px}}.links p{{margin:0;color:#3B322A}}.links select{{font:inherit;padding:10px;border:3px solid #1A1614;border-radius:12px;background:#fff;width:100%}}
</style></head><body>
<div class="top"><h1>Pair page <em>ready to teach</em></h1><p>One on the computer, one reads. Both answer, each in your own <a href="../book/" target="_top" data-book>PD book</a>. <b>Swap at every new number.</b> First, tap your grade.</p><div class="gs" id="gs"></div></div>{cards}
<script>{DJS}</script><script>
(function(){{var D=window.PD_DATA,K='awsaj_pd_pair',o={{}};try{{o=JSON.parse(localStorage.getItem(K))||{{}}}}catch(e){{}}
var $=function(s,r){{return [].slice.call((r||document).querySelectorAll(s))}},esc=function(t){{var d=document.createElement('i');d.textContent=t;return d.innerHTML}},save=function(){{try{{localStorage.setItem(K,JSON.stringify(o))}}catch(e){{}}}};
var a=function(u,l,c){{return '<a class="'+(c||'')+'" target="awsajsite" href="../../'+u+'">'+esc(l)+'</a>'}},gs=document.getElementById('gs'),nm=function(k){{return /^\\d/.test(k)?'Grade '+k:k==='K'?'Kindergarten':k}};
gs.innerHTML=D.grades.map(function(g){{return '<button type="button" data-g="'+g.k+'" style="background:'+D.col[g.k]+'">'+g.k+'</button>'}}).join('')+'<button type="button" data-g="Int" style="background:'+D.col.Int+'">Intervention</button>';
function iv(){{var s=D.iv[o.s||0];return '<select aria-label="Strand" id="st">'+D.iv.map(function(x,i){{return '<option value="'+i+'"'+(i==(o.s||0)?' selected':'')+'>'+esc(x.s)+'</option>'}}).join('')+'</select><b>Starting grade:</b>'+s.g.map(function(x){{return a(x.u,nm(x.k)+': '+x.t)}}).join('')+'<b>No + on your We Do 2? Use one of these:</b>'+a('lessons/pk-1-more/','PK4 to Grade 2: 1 more')+a('lessons/g3-factor-pairs/','Grades 3 to 5: Factor pairs')}}
function draw(){{$('[data-g]').forEach(function(b){{b.setAttribute('aria-pressed',b.dataset.g===o.g)}});var g=D.grades.find(function(x){{return x.k===o.g}}),T=$('[data-l=tests]')[0],L=$('[data-l=less]')[0],F=$('[data-l=less1]')[0];
if(o.g==='Int'){{T.innerHTML='<p>Give the strand assessment for your group’s strand. Find it on the Assessments page, under Intervention pathway.</p>'+a('index.html','Open the site');L.innerHTML=iv();F.innerHTML='<p>Find your strand and starting grade under number 4. Or open this one:</p>'+a('lessons/k-measure-length-using-objects/','Measure length using objects')}}
var plus='<b>No + on your We Do 2? Use this one:</b>'+a(/^[345]$/.test(o.g)?'lessons/g3-factor-pairs/':'lessons/pk-1-more/',/^[345]$/.test(o.g)?'Factor pairs':'1 more');
if(o.g==='Int');else if(!g)T.innerHTML=L.innerHTML=F.innerHTML='<p>Tap your grade at the top.</p>';
else{{T.innerHTML='<p><b>'+esc(g.gv)+'</b></p>'+g.tests.map(function(t){{return '<b>'+esc(t.t)+', Form A</b>'+a(t.paper,'Paper')+a(t.key,'Key','k')}}).join('');F.innerHTML=g.less.map(function(l){{return a(l.u,l.p+': '+l.t)}}).join('');L.innerHTML=g.less.map(function(l){{return a(l.u,l.p+': '+l.t+' ('+l.d+')')}}).join('')+plus}}
$('input').forEach(function(i){{i.checked=!!(o.c||{{}})[i.dataset.c]}});$('.t').forEach(function(t){{t.classList.toggle('done',$('input',t).every(function(i){{return i.checked}}))}})}}
document.addEventListener('click',function(e){{var b=e.target.closest('[data-g]');if(b){{o.g=b.dataset.g;save();draw()}}}});
document.addEventListener('change',function(e){{if(e.target.id==='st')o.s=+e.target.value;else if(e.target.dataset.c){{o.c=o.c||{{}};o.c[e.target.dataset.c]=e.target.checked}}save();draw()}});draw()}})();
</script><script src="../../lessons/player/fullscreen-link.js"></script><script src="../../lessons/player/sitefb.js" defer></script></body></html>
''')
