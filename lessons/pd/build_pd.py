#!/usr/bin/env python3
"""Professional development pages (HANDOFF_STREAMS 1.2): /lessons/pd/ and one short guide per topic.

    python3 lessons/pd/build_pd.py

DRAFT TEXT: the curriculum lead's Claude Duet is drafting these guides as Google Docs. When the Docs are ready, their text
replaces the text below (edit GUIDES, rebuild). Written for teachers and instructional assistants. No em dashes.
"""
import json, html, os

HERE = os.path.dirname(os.path.abspath(__file__))
NOTE = '<!-- DRAFT: the curriculum lead\'s Google Docs (drafted with Claude Duet) will replace this text. Edit lessons/pd/build_pd.py and rebuild. -->'

GUIDES = [
    ('streams', 'The new curriculum and the two streams', 'What we teach, and the two ways a student can be taught each unit.', [
        ('The curriculum', ['Every grade follows White Rose units, matched to the Common Core standards.',
                            'Each unit belongs to one of 8 strands, such as Counting and Place Value, Measurement or Operations and Algebra.',
                            'Each strand is a ladder from PK4 to Grade 5. Every small step has a chain of earlier steps it builds on.']),
        ('Grade level stream', ['Most students. The class learns the grade\'s unit.',
                                'You may use a lower grade lesson for a group or a student when needed. The student stays on the Grade level stream.',
                                'Assessments are always at grade level. Report cards are marked as normal.']),
        ('Intervention stream', ['For students far behind in the strand: generally 3 or more grades behind, or in the lower grades, students who cannot access the grade\'s work at all.',
                                 'They learn lower grade steps in the same strand, starting where the strand assessment places them.',
                                 'The intervention unit is the same length as the grade level unit. Core steps come first.',
                                 'Intervention work is not marked on the report card. The comment says what they are learning.']),
        ('Who decides', ['The strand pre-assessment recommends a stream. The teacher decides, per unit, at the start of the unit.',
                         'Talk to your grade band teacher leaders when you are not sure.',
                         'On the site: each unit shows "Intervention stream for this unit", and the Intervention pathway shows every strand ladder.']),
    ]),
    ('pacings', 'Three pacings: Standard, Priority and Essential', 'Three speeds through the same grade level steps.', [
        ('The three pacings', ['Standard pacing: about 4 new steps a week.',
                               'Priority pacing: about 3 new steps a week, the priority standards.',
                               'Essential pacing: 2 new steps a week, the steps every student must have.']),
        ('What they share', ['All three are the Grade level stream. They teach grade level steps.',
                             'Essential pacing steps are new to the students: they have not been taught before.',
                             'The days a pacing does not use for new steps become support blocks: extend a step, an instructional assistant pre-teach, or review.']),
        ('Moving between them', ['Move a class up towards Standard when they are secure.',
                                 'Move down to Priority or Essential when they are struggling, in any week.',
                                 'The unit assessment comes in a version for each pacing. Each covers only the lessons that pacing taught.']),
    ]),
    ('lessons', 'How lessons work', 'One lesson, 45 minutes, for the whole class or for groups.', [
        ('The parts', ['Warm-up, then the model (I do), together (we do), on your own (you do), and an exit ticket.',
                       'Each slide has teacher notes. The Lesson menu has the whole guide, the sheet and the tools.']),
        ('Groups are one option', ['Whole class is fine: three groups is one option, not a requirement.',
                                   'Use the group planner on the unit page: 1 to 4 groups, each with a level, a stream and who teaches it.',
                                   'A group is described only by level, stream and teacher, for example "Intervention group A: G2, Instructional assistant".']),
        ('Group view', ['Every lesson has a Group view: one page for the adult leading one group.',
                        'It shows the level, the small step, the model, the key questions, the exit ticket and a short script.',
                        'Open it from the Lesson menu or the Group button on the lesson list. Print it, or show it on the Promethean board.']),
        ('Instructional assistants', ['Instructional assistants can lead any group with the Group view.',
                                      'Teacher and instructional assistant swap groups when it helps the students.']),
    ]),
    ('assessments', 'The assessments', 'Two kinds of assessment, each before and after the unit.', [
        ('Strand assessment', ['Placement in a strand. It starts at PK4 for every student and stops after 2 missed grades in a row (0 or 1 right). Start at the first of the two.',
                         'Pre-assessment at the start of the unit recommends a stream and a starting rung. Post-assessment at the end.']),
        ('Lesson assessment', ['The unit\'s steps, about 8 minutes. Pre and post.',
                         'Grade level stream: always at grade level. Intervention stream: at the level taught.']),
        ('Three ways to take an assessment', ['Student online: the student fills in the Google Form.',
                                       'Paper: the student writes on paper; you enter the answers in the same Form as "Teacher entered paper copy".',
                                       'Read aloud: read each question from the script on the key, and enter the answers in the Form.',
                                       'Every paper assessment is also entered in the Form. The Forms are in the school Drive.']),
    ]),
    ('record', 'Using the record', 'The school\'s record Sheet in the school Drive.', [
        ('Where it lives', ['One record per school per year, with a tab for each grade, in the school Drive.',
                            'The website holds lessons, blank assessments and keys. It never holds student results.']),
        ('What you do', ['Form results arrive in the record by themselves.',
                         'Read the recommendation for each student, then type your decision: the stream, the group and who teaches it.',
                         'The record suggests groups from the strand scores. You can change them.']),
        ('Printouts', ['Any real Form result can be printed from the record when you need it.']),
    ]),
    ('promethean', 'Lesson flow on the Promethean board', '45 minutes of math, shown on the board.', [
        ('The flow', ['5 minutes: launch, warm-up on the board.',
                      '36 minutes: teach the model, then practice. Whole class, or rotations: 2 of 18 minutes, 3 of 12 or 4 of 9.',
                      '4 minutes: exit ticket.']),
        ('On the board', ['Open the lesson and press F for full screen.',
                          'Use the arrows to move through slides. A shows the answer. N shows the teacher notes.',
                          'Open a tool from the Lesson menu: it can sit beside the slide.',
                          'Each group leader can show their Group view on a screen or on paper.']),
        ('Print it', ['The one-page lesson flow is ready to print for every classroom.']),
    ]),
]

CSS = '''
:root{--bg:#F7F3EC;--paper:#fff;--ink:#1A1614;--ink2:#4F473F;--line:#E0D8CC;--note:#FFF4DC}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.5 "Segoe UI",system-ui,sans-serif}
main{max-width:980px;margin:0 auto;padding:16px}
nav{display:flex;gap:8px;flex-wrap:wrap}
a.b{display:inline-flex;align-items:center;min-height:48px;padding:0 14px;border-radius:12px;border:1px solid var(--line);background:var(--paper);color:var(--ink);text-decoration:none;font-weight:600}
h1{font-size:32px;margin:14px 0 4px} h2{font-size:22px;margin:0 0 6px} .sub{color:var(--ink2);margin:0 0 12px}
section{background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:12px 16px;margin:0 0 12px}
ul{margin:0;padding-left:22px} li{margin:3px 0}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px}
.tile{display:block;padding:16px;border-radius:16px;border:1px solid var(--line);background:var(--paper);color:var(--ink);text-decoration:none;min-height:110px}
.tile b{display:block;font-size:20px;margin-bottom:4px} .tile span{color:var(--ink2);font-size:16px}
.who{background:var(--note);border-radius:12px;padding:10px 14px;margin:8px 0 14px}
@media print{nav{display:none} body{background:#fff}}
'''


def page(title, body, up=''):
    return (f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            f'<title>{html.escape(title)}</title>\n<link rel="stylesheet" href="{up}pd.css">\n</head>\n<body>\n{NOTE}\n<main>\n'
            f'<nav><a class="b" href="{up}../../index.html">Elementary Math</a>{"" if not up and title.startswith("Professional") else f"<a class=b href=index.html>All PD guides</a>"}<a class="b" href="{up}../../pd-mode.html" title="The PD slides and the site, each keeping its place">PD mode: slides + site</a></nav>\n'
            f'{body}\n</main>\n<script src="../player/fullscreen-link.js"></script>\n<script src="../player/sitefb.js" defer></script>\n</body>\n</html>\n')


FLOW = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Lesson flow: 45 minutes</title>
<style>
*{box-sizing:border-box} body{margin:0;font:20px/1.4 "Segoe UI",system-ui,sans-serif;color:#1A1614;background:#fff}
main{max-width:900px;margin:0 auto;padding:20px} h1{font-size:34px;margin:0 0 4px} .sub{color:#4F473F;margin:0 0 14px}
.row{display:grid;grid-template-columns:120px 1fr;gap:14px;border:2px solid #1A1614;border-radius:14px;padding:12px 16px;margin:0 0 10px}
.min{font-size:30px;font-weight:800} h2{font-size:22px;margin:0 0 4px} ul{margin:0;padding-left:20px}
table{border-collapse:collapse;width:100%;font-size:17px;margin:6px 0 0} td,th{border:1px solid #BDB3A4;padding:4px 8px;text-align:left}
.bar{margin:0 0 12px} .bar a,.bar button{font:inherit;font-size:17px;min-height:48px;padding:0 16px;border-radius:12px;border:1px solid #BDB3A4;background:#fff;color:#1A1614;text-decoration:none;display:inline-flex;align-items:center;cursor:pointer}
@media print{@page{size:A4 portrait;margin:12mm} .bar{display:none} body{font-size:13pt} main{padding:0} h1{font-size:22pt} .min{font-size:20pt} .row{padding:8px 12px;margin-bottom:7px}}
</style>
</head>
<body>
''' + NOTE + '''
<main>
<div class="bar"><a href="index.html">All PD guides</a> <button onclick="print()">Print this page</button></div>
<h1>Lesson flow: 45 minutes of math</h1>
<p class="sub">For teachers and instructional assistants. Whole class or groups: three groups is one option, not a requirement.</p>
<div class="row"><div class="min">5 min</div><div><h2>Launch</h2><ul><li>Warm-up on the Promethean board.</li><li>Say the "I can" sentence together.</li></ul></div></div>
<div class="row"><div class="min">36 min</div><div><h2>Teach and practice</h2><ul><li>Model (I do), together (we do), on your own (you do).</li><li>Groups: each adult uses the lesson's Group view.</li></ul>
<table><tr><th>Groups</th><th>How the 36 minutes run</th></tr><tr><td>Whole class</td><td>One group, 36 minutes</td></tr><tr><td>2 groups</td><td>2 rotations of 18 minutes</td></tr><tr><td>3 groups</td><td>3 rotations of 12 minutes</td></tr><tr><td>4 groups</td><td>4 rotations of 9 minutes</td></tr></table></div></div>
<div class="row"><div class="min">4 min</div><div><h2>Exit ticket</h2><ul><li>Two short questions from the lesson.</li><li>Sort the tickets: secure, nearly, not yet.</li></ul></div></div>
<div class="row"><div class="min">Board</div><div><h2>Promethean keys</h2><ul><li>F full screen · arrows move · A shows the answer · N shows the notes.</li><li>Lesson menu: tools, Group view, the sheet.</li></ul></div></div>
</main>
<script src="../player/fullscreen-link.js"></script>
<script src="../player/sitefb.js" defer></script>
</body>
</html>
'''


def main():
    with open(os.path.join(HERE, 'pd.css'), 'w', encoding='utf-8') as f:
        f.write(CSS.lstrip())
    tiles = ''.join(f'<a class="tile" href="{slug}.html" data-guide="{slug}"><b>{html.escape(t)}</b><span>{html.escape(sub)}</span></a>' for slug, t, sub, _ in GUIDES)
    tiles += '<a class="tile" href="lesson-flow.html" data-guide="lesson-flow"><b>Printable: the 45-minute lesson flow</b><span>One page for every classroom.</span></a>'
    # the numbered reference guides (pd/guides/, Tim 6 Dec: "call them 1 2 3", "make it fun") replace quick guides a to g
    RG = json.load(open(os.path.join(HERE, '..', '..', 'pd', 'guides', 'guides.json'), encoding='utf-8'))
    rtiles = ''.join(f'<a class="tile" href="../../pd/guides/{slug}.html" data-ref="{n}"><b>{n}. {html.escape(fun)}</b><span>{html.escape(t)} · web page and PDF</span></a>' for n, slug, fun, t in RG)
    deck = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../pd/session/deck/index.html'), encoding='utf-8').read().split('<section class="slide')[1:]
    s2 = next(i for i, x in enumerate(deck, 1) if x.startswith(' cover" data-s="2"'))  # Session 2 opens on its own cover
    idx = ('<h1>Professional development</h1><p class="sub">Short guides for teachers and instructional assistants. '
           'The curriculum lead runs the PD sessions; these pages are what the sessions point to.</p>'
           '<div class="tiles" style="margin-top:18px"><a class="tile" href="../../pd-mode.html" data-pd="session" style="background:#F6C96A;border-color:#1A1614">'
           '<b>Jan 3 PD Live: Presenter</b><span>Session 1: pathways, paces, groups, the lesson player and your first assessment. The slides, the site and the live view.</span></a>'
           f'<a class="tile" href="../../pd-mode.html?ds={s2}" data-pd="session2" style="background:#F6C96A;border-color:#1A1614">'
           '<b>Jan 3 PD Live: Presenter, Session 2</b><span>Your first lesson, tools, supports, options and Number Fluency.</span></a>'
           '<a class="tile" href="../../pd/session/" data-pd="pair"><b>Pair page</b><span>For each pair: your grade, your first assessment, your first lesson and 9 short tasks.</span></a>'
           '<a class="tile" href="../../pd/book/" data-pd="mybook"><b>Jan 3 PD Live: Teacher</b><span>My PD book, on the computer. Tap or type your answers, switch to the site, and download the PDF with your notes. Two books on one computer.</span></a>'
           '<a class="tile" href="../../pd/session/book/book.pdf" target="_blank" rel="noopener" data-pd="book"><b>Jan 3 PD Static: Teacher</b><span>The PD book, to print: both sessions, a ready page for your grade, and guides to keep. PDF, 36 pages, A4.</span></a>'
           '<a class="tile" href="../../pd/session/deck/slides.pdf" target="_blank" rel="noopener" data-pd="slidespdf"><b>Jan 3 PD Static: Presenter</b><span>The slides as a PDF: all 35, one on each page. Save it on the presenter’s computer before the day.</span></a>'
           '<a class="tile" href="../../pd/session/deck/run-sheet.html" data-pd="runsheet"><b>Run sheet</b><span>For the presenter: what to say on each slide, and what to skip. Prints on A4.</span></a>'
           '<a class="tile" href="../../pd/leaders/" data-pd="leaders" style="background:#FDEDEA;border-color:#E86A5C">'
           '<b>Teacher leader PD: Lesson Player Pro</b><span>45 minutes of hands-on missions on your own laptop, with badges. The presenter screen: add ?board to the link.</span></a></div>'
           '<h2 style="margin-top:22px">Reference guides: one page each, to read, print or keep</h2>'
           '<p class="sub"><a class="b" href="../../pd/guides/awsaj-math-reference-guides.pdf" target="_blank" rel="noopener"><b>All 10 guides in one PDF</b>&nbsp;(11 pages, with contents)</a> '
           '<a class="b" href="../../pd/guides/">All guides on the web</a></p>'
           f'<div class="tiles">{rtiles}</div>'
           '<h2 style="margin-top:22px">Guides on the website</h2>'
           f'<div class="tiles">{tiles}</div>')
    with open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(page('Professional development', idx))
    for slug, t, sub, secs in GUIDES:
        body = (f'<h1>{html.escape(t)}</h1><p class="sub">{html.escape(sub)}</p><p class="who">For teachers and instructional assistants.</p>'
                + ''.join(f'<section><h2>{html.escape(h)}</h2><ul>' + ''.join(f'<li>{html.escape(x)}</li>' for x in items) + '</ul></section>' for h, items in secs))
        with open(os.path.join(HERE, slug + '.html'), 'w', encoding='utf-8') as f:
            f.write(page(t, body))
    with open(os.path.join(HERE, 'lesson-flow.html'), 'w', encoding='utf-8') as f:
        f.write(FLOW)
    print(f'{len(GUIDES)} guides, index and lesson flow written')


if __name__ == '__main__':
    main()
