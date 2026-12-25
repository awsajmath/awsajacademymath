# PD quick guides in the look of the "No writing access: teacher guide" (Tim, 29 Nov): one A4 page each, plus one booklet.
# Usage: python3 build_quick_guides.py guides/quick-guide-f-no-writing-access.pdf  (writes guides/build/; copy the PDFs into guides/ with their web names)
import os, sys, re, weasyprint, pypdf
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = 'file://' + os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'player', 'fonts')) + '/'
OUT = os.path.join(HERE, 'guides', 'build'); os.makedirs(OUT, exist_ok=True)
DATE = 'November 2026'

SIZE = float(os.environ.get('QG_SIZE', '11.2'))
CSS = f"""
@font-face{{font-family:Andika;src:url({FONTS}andika-400.woff)}}
@font-face{{font-family:Andika;font-weight:700;src:url({FONTS}andika-700.woff)}}
@font-face{{font-family:Emo;src:local(Emo);unicode-range:U+1F000-1FAFF,U+2600-27BF,U+2B00-2BFF,U+2190-21FF,U+FE0F,U+200D,U+20E3}}
@page{{size:A4;margin:11mm 12mm 12mm}}
body{{font-family:Andika,Emo,sans-serif;font-size:{SIZE}pt;line-height:1.42;color:#222;margin:0}}
h1{{font-family:Inter,Emo,sans-serif;font-weight:700;color:#4a3a86;font-size:21pt;margin:0 0 4px;line-height:1.15}}
.sub{{margin:0 0 9px;color:#333}}
h2{{font-family:Inter,sans-serif;font-weight:700;color:#4a3a86;font-size:12.5pt;margin:11px 0 6px;padding-bottom:2px;border-bottom:1.2px solid #c9c1e4;break-after:avoid}}
.cols{{column-count:2;column-gap:9mm}}
.blk{{break-inside:avoid}}
ul,ol{{margin:0 0 4px;padding-left:15px}} li{{margin:0 0 4px}} ul li::marker{{color:#766aa3}}
ol li::marker{{font-weight:700}}
b{{font-weight:700}}
kbd{{font-family:Andika,sans-serif;font-size:8.6pt;border:1px solid #9a90c4;border-radius:3px;padding:0 3px;background:#fff}}
table{{border-collapse:collapse;width:100%;margin:2px 0 4px;break-inside:avoid}} tr{{break-inside:avoid}}
td{{vertical-align:top;padding:2px 3px 4px 0}}
td.ic{{width:22px;font-size:12pt}} td.k{{font-weight:700;width:58px;color:#2d2350}}
table.grid td,table.grid th{{border-bottom:1px solid #e4dff3;padding:2px 4px;text-align:left;font-size:9pt}}
table.grid th{{color:#4a3a86;font-family:Inter,sans-serif;font-size:8.6pt}}
.tips{{background:#f3effc;border:1px solid #c9bdf0;border-radius:9px;padding:6px 9px;margin:7px 0;break-inside:avoid}}
.new{{display:inline-block;background:#4a3a86;color:#fff;border-radius:4px;padding:0 4px;font-size:7.6pt;font-weight:700;vertical-align:1px}}
.soon{{display:inline-block;background:#fff;color:#4a3a86;border:1px solid #4a3a86;border-radius:4px;padding:0 4px;font-size:7.6pt;font-weight:700;vertical-align:1px}}
.foot{{position:fixed;bottom:-6mm;left:0;font-size:7.8pt;color:#777}}
.guide{{break-before:page}}
"""

G = []   # (letter, file name, emoji, title, subtitle, body html)

G.append(('b', 'Quick guide b - The two pathways and decision points', '🛤️', 'The two pathways and the decision points',
 'Every unit, each strand: the assessment recommends a stream, and you decide with the grade band teacher leaders.', """
<div class="cols">
<h2>1. Grade level stream</h2>
<ul><li>The default: the class's own White Rose unit, taught to the whole class.</li>
<li>Flex one or two grades up or down for a group or a lesson.</li>
<li>Pacing: <b>Standard</b> (about 4 new steps a week), <b>Priority</b> (about 3) or <b>Essential</b> (2 grade level lessons a week, first teaching).</li>
<li>Assessed at grade level and marked on the report card.</li>
<li>Website: Home, then your grade tile.</li></ul>
<h2>2. Intervention stream</h2>
<ul><li>Generally 3 or more grades behind in the unit's strand. K to Grade 2: students who cannot access the current curriculum.</li>
<li>Lessons from any grade, PK to Grade 5, in the same strand. Same unit length as the class.</li>
<li>Taught by the teacher or an instructional assistant.</li>
<li>Described in the report card comment, not marked.</li>
<li>Website: <b>Intervention pathway</b>: 8 strands, each a ladder from PK to Grade 5.
 <b>Critical path</b> shows the power standard steps and the critical connections that lead to them;
 <b>Full chain</b> shows every step. Each step shows what it <b>builds on</b> and what it is <b>needed for</b>.</li></ul>
<h2>3. Decision points, every unit</h2>
<table><tr><td class="ic">1️⃣</td><td class="k">Day 1</td><td>The strand test and the lesson pre-test.</td></tr>
<tr><td class="ic">💡</td><td class="k">Advice</td><td>The assessment recommends a stream.</td></tr>
<tr><td class="ic">🤝</td><td class="k">Decide</td><td>You decide, with the grade band teacher leaders.</td></tr>
<tr><td class="ic">👩‍🏫</td><td class="k">Teach</td><td>Whole class, or mixed groups.</td></tr>
<tr><td class="ic">🏁</td><td class="k">Last day</td><td>The lesson post-test. It feeds the next decision.</td></tr></table>
<div class="blk"><h2>4. When the test recommends Intervention</h2>
<table class="grid"><tr><th>Grade</th><th>The strand test says Start at</th></tr>
<tr><td><b>Grade 5</b></td><td>Grade 2 or lower</td></tr>
<tr><td><b>Grade 4</b></td><td>Grade 1 or lower</td></tr>
<tr><td><b>Grade 3</b></td><td>KG or PK</td></tr>
<tr><td><b>Grade 2</b></td><td>PK, cannot access the curriculum (start at KG)</td></tr>
<tr><td><b>Grade 1</b></td><td>PK, cannot access the curriculum (start at KG)</td></tr>
<tr><td><b>KG</b></td><td>PK, cannot access the curriculum</td></tr>
<tr><td><b>PK4</b></td><td>Your judgment, with the grade band teacher leaders</td></tr></table>
<p style="margin:2px 0 0;font-size:8.8pt">Start at = the first of 2 missed grades in a row; Secure at = the grade before it. 1 or 2 grades behind means the Grade level stream, with support from the Start at grade.</p></div>
<h2>5. Three ways to run the class</h2>
<table><tr><td class="ic">🏫</td><td class="k">Whole class</td><td>Grade level: nobody recommended for Intervention.</td></tr>
<tr><td class="ic">🔀</td><td class="k">Mixed</td><td>Groups by stream. The teacher and an instructional assistant may each take a group (Group view, quick guide e).</td></tr>
<tr><td class="ic">🧩</td><td class="k">Whole class intervention</td><td>75% or more recommended.</td></tr></table>
<div class="tips"><b>Remember.</b> The assessment recommends; you decide, per unit and per strand. The three-group lesson is one option; whole-class teaching is equally valid.</div>
</div>"""))

G.append(('c', 'Quick guide c - Assessments', '📝', 'Assessments: what, when, and how to take them',
 'Two tests every unit, on paper or online. They are on the website: your grade, then the Assessments tab.', """
<div class="cols">
<h2>1. The strand test</h2>
<ul><li>One for each strand (7 of the 8 strands so far: Operations and Algebra has none yet). Give it at the <b>start of each unit</b>, in both pathways; the Assessments tab says which strand test goes with which unit.</li>
<li>Starts at PK for everyone and goes up to the student's grade. 3 questions per grade; pass a grade with 2 of 3. After a missed grade (0 or 1 right), try the next one; stop after 2 missed grades in a row. About 12 minutes.</li>
<li><b>Form A</b> and <b>Form B</b> take turns, unit to unit, so a student does not see the same questions twice in a row.</li>
<li>Start at = the first of the 2 missed grades. Secure at = the grade before it.</li></ul>
<h2>2. The lesson test</h2>
<ul><li>A test for every unit, PK to Grade 5, on the unit's core steps, at the level taught.</li>
<li>A version for each pacing (Standard, Priority, Essential), covering only the lessons that pacing taught.</li>
<li>About 8 minutes. <b>Secure</b> 80% or more, <b>Developing</b> 50% or more, otherwise <b>Beginning</b>.</li>
<li>Intervention ladder steps have their own short <b>step tests</b>: an optional extra.</li></ul>
<h2>3. When</h2>
<table><tr><td class="ic">1️⃣</td><td class="k">Day 1</td><td>Strand test and lesson pre-test: they make the recommendation.</td></tr>
<tr><td class="ic">📚</td><td class="k">During</td><td>Teach. No tests.</td></tr>
<tr><td class="ic">🏁</td><td class="k">Last day</td><td>Lesson post-test: it feeds the next decision.</td></tr></table>
<h2>4. On paper</h2>
<ul><li>Big, clear pages: one answer box under each picture.</li>
<li>Each test has its answer key next to it on the website.</li>
<li>Read aloud: you may read any question to a student; it is not a reading test.</li></ul>
<h2>5. Online (Google Form)</h2>
<ul><li>The same questions; drawing questions become typed ones: “The bar has 3 equal parts and 2 are shaded. How many more thirds make 1 whole?”</li>
<li>Each question has a read-aloud help line and its picture.</li>
<li>Three ways, one Form: the student answers online; or the student writes on paper and you enter it; or you read aloud and enter it.</li>
<li>No student sign-in: students type their school ID.</li></ul>
<div class="tips"><b>Reading a result.</b> SAMPLE Student C, Grade 5: PK 3/3, KG 3/3, Grade 1 2/3, Grade 2 1/3, Grade 3 0/3 (stop). Secure at Grade 1, Start at Grade 2: 3 grades behind, so the test recommends the Intervention stream from Grade 2. You decide, with the grade band teacher leaders.</div>
</div>"""))

G.append(('a', 'Quick guide a - Navigating a lesson on the board', '🖥️', 'Navigating a lesson on the board',
 'The lesson player (A+): a calm board with the lesson in the middle, the guide on the side and your tools at the bottom.', """
<div class="cols">
<h2>1. Open a lesson in 3 taps</h2>
<ol><li>Home: tap your <b>grade</b> (or <b>Intervention pathway</b>, then a strand).</li>
<li>Tap the unit marked <b>This week</b>.</li>
<li>On the lesson's row: <b>Slides</b> to teach, <b>Sheet</b> for the student sheet in the player, <b>Print</b> for the print checklist, <b>Group</b> for Group view. Press <kbd>F</kbd> for full screen.</li></ol>
<h2>2. Top right</h2>
<table><tr><td class="ic">➕</td><td class="k">Extra</td><td>Extra Practice <kbd>X</kbd></td></tr>
<tr><td class="ic">✋</td><td class="k">No-pencil</td><td>No writing access on the board <kbd>W</kbd> (quick guide f)</td></tr>
<tr><td class="ic">☰</td><td class="k">Lesson</td><td>Everything else: teacher notes <kbd>N</kbd>, print checklist, Group view, tools, full screen, PD mode</td></tr>
<tr><td class="ic">⚙️</td><td class="k">Settings</td><td>Pen size, dark screen, tools with the problem's numbers</td></tr></table>
<h2>3. The side deck</h2>
<table><tr><td class="ic">📖</td><td class="k">Guide</td><td>Best tools, the steps, what you say, Watch for <kbd>G</kbd></td></tr>
<tr><td class="ic">🧩</td><td class="k">Supports</td><td><b>Additional supports</b> for this problem: ELL access, Tier 2-3 access, Concrete/visual access, No writing access</td></tr>
<tr><td class="ic">☰</td><td class="k">Contents</td><td>Jump to any part <kbd>C</kbd></td></tr></table>
<p style="margin:0 0 4px">Tap › to fold the deck into a rail for more board.</p>
<h2>4. The bottom bar</h2>
<ul><li><b>Navigate:</b> ‹ › and <b>Slides | Sheet</b>.</li>
<li><b>Teach:</b> Pointer, Pen, Highlight, Eraser, Color, Reveal, Undo.</li>
<li><b>Best tools:</b> this problem's tools, and All tools.</li>
<li><b>Help us:</b> Feedback on anything that did not work.</li></ul>
<h2>5. Sheet view</h2>
<ul><li>The whole page shows first. Tap a problem to focus on it; <b>Page</b> shows the whole page again.</li>
<li>Left rail: Zoom in, Zoom out, Focus, Page, Page up, Page down.</li></ul>
<h2>6. Tools</h2>
<ul><li>A tool opens blank. To open it with the problem's numbers: Settings, “Open tools with this problem's numbers”.</li>
<li>Tap a part for its bubble of actions. “?” hides a value; the eye shows the answer. <b>A−</b> and <b>A+</b> change the text size.</li>
<li>Dock a tool, float it, or show two tabs side by side (Lesson menu).</li></ul>
<div class="tips"><b>Keys.</b> <kbd>‹</kbd> <kbd>›</kbd> slides · <kbd>G</kbd> Guide · <kbd>C</kbd> Contents · <kbd>N</kbd> notes · <kbd>X</kbd> Extra · <kbd>W</kbd> No writing access · <kbd>Enter</kbd> You Do big · <kbd>Shift</kbd>+<kbd>P</kbd> print · <kbd>F</kbd> full screen.<br>
<b>PD mode</b> (PD slides button, or Lesson menu): the PD slides and the site, each keeping its place; <kbd>Alt</kbd>+<kbd>S</kbd> switches.</div>
</div>"""))

G.append(('d', 'Quick guide d - Printing', '🖨️', 'Printing',
 'Check off the parts you want; they open as one document in a new tab, ready to print or save as a PDF.', """
<div class="cols">
<h2>1. Four steps</h2>
<ol><li>Open the print checklist: <b>Print</b> on the lesson's row on the website, or in the lesson: Lesson menu, <b>Print checklist</b> (<kbd>Shift</kbd>+<kbd>P</kbd>).</li>
<li>Pick a preset: <b>Lesson only</b>, <b>Everything</b>, or <b>Clear</b> and check your own.</li>
<li>Teacher wording layout: <b>Cards</b> (2 per row, portrait) or <b>Table</b> (a row per problem, landscape).</li>
<li><b>Open in new tab</b>, then print or save as a PDF there.</li></ol>
<h2>2. What each check prints</h2>
<table class="grid"><tr><th>Check</th><th>What you get</th></tr>
<tr><td><b>Warm-up / prerequisites</b></td><td>The 4 warm-up boxes and the check.</td></tr>
<tr><td><b>Lesson (student sheet)</b></td><td>I Do, We Do, You Do and the exit ticket.</td></tr>
<tr><td><b>Extra Practice</b></td><td>More problems for early finishers or another day.</td></tr>
<tr><td><b>Teacher wording: Lesson</b></td><td>Every problem with the words to say and the answers: your answer key.</td></tr>
<tr><td><b>Teacher wording: Extra Practice</b></td><td>The same, for Extra Practice.</td></tr></table>
<h2>3. Also in the checklist</h2>
<ul><li><b>Open the PDF:</b> the student sheet or Extra Practice PDF on its own.</li>
<li><b>Student sheet with my writing:</b> the sheet with what you wrote on it in Sheet view.</li></ul>
<h2>4. Group view</h2>
<ul><li>One printable page for the adult leading one group: the short script, the model, the key questions and the exit ticket with answers.</li>
<li><b>Group</b> on the lesson's row, or Lesson menu, Group view.</li></ul>
<h2>5. No writing access cards</h2>
<ul><li>Each Pre-K to Grade 2 lesson has its answer cards: Lesson menu, No writing access cards. 6 cards to a page, with cut lines.</li>
<li>The master sets are on the website (quick guide f).</li></ul>
<div class="tips"><b>Tips.</b> Lesson only is the usual daily pick. Print the teacher wording, or the Group view, for an instructional assistant leading a group.</div>
</div>"""))

G.append(('e', 'Quick guide e - For instructional assistants - leading a group', '🧑‍🏫', 'For instructional assistants: leading a group',
 'In a mixed class you may teach one group while the teacher teaches another. The teacher, with the grade band teacher leaders, decides the groups and the stream; you teach the lesson and tell the teacher what you saw.', """
<div class="cols">
<h2>1. Before</h2>
<ul><li>Check the group planner: your group's level, stream and who teaches (for example: Intervention group A, Grade 2, instructional assistant).</li>
<li>Open the lesson: your grade, or <b>Intervention pathway</b>, the unit's strand, then the step on its ladder.</li>
<li>Print the <b>Group view</b>: one page with the script, the model, the key questions and the exit ticket with answers (quick guide d).</li>
<li>Read the <b>Guide</b> and the <b>Supports</b> tab for each part.</li>
<li>Get the real versions of the best tools ready: blocks, counters, ten frames. Pre-K to Grade 2: the No writing access cards too.</li></ul>
<h2>2. During</h2>
<ol><li>Follow the parts in order: warm-up, check, I Do, We Do, You Do, exit ticket.</li>
<li>Say the teacher wording; listen for the student answers.</li>
<li>Show, then let them do: concrete, then pictorial, then abstract.</li>
<li>You Do: everyone starts at ★ and goes as far as they can.</li>
<li>A child who cannot write yet answers the No writing access way: point, tap, hold up a card, build or say (quick guide f).</li>
<li>In a rotation, each block is about 12 minutes.</li></ol>
<h2>3. After</h2>
<ul><li>Collect the exit tickets.</li>
<li>Tell the teacher in a line: who has it, who doesn't, and the step that was hard.</li>
<li>Send a <b>Feedback</b> note on any problem that didn't work. It goes to the curriculum lead.</li></ul>
<h2>4. Good to know</h2>
<ul><li>Intervention lessons can come from any grade, PK to Grade 5, in the same strand. The unit is the same length as the class's.</li>
<li>Tests: you may read a test aloud, or enter a paper copy in the Form, when the teacher asks.</li>
<li>Report card: Intervention work is not marked; the teacher's comment describes the level.</li></ul>
<div class="tips"><b>Stuck?</b> Ask your teacher first, then the grade band teacher leaders.</div>
</div>"""))

G.append(('g', 'Quick guide g - Using the strand record (Google Sheet)', '📊', 'Using the strand record',
 'One Google Sheet per school per year, in the school Drive, kept by the curriculum lead. The Forms fill it in; you type only in the light blue cells.', """
<div class="cols">
<h2>1. Before the unit</h2>
<ul><li><b>Unit Plan</b> tab: add the unit and its dates, and pick the class's pacing: Standard, Priority or Essential.</li>
<li>Your <b>grade tab</b> (PK, KG, G1 to G5): one row per student: School ID (a new student uses their Qatar ID until the School ID is issued), class, name and support.</li></ul>
<h2>2. Day 1: the pre-tests</h2>
<ol><li>Give the strand test and the lesson pre-test on their Google Form.</li>
<li>The first question asks how it is being taken: <b>Student online</b>, <b>Teacher entered paper copy</b> or <b>Teacher read aloud</b>.</li>
<li>Students type their School ID and name. No sign-in.</li>
<li>Scores arrive on the <b>Strand Tests</b> and <b>Lesson Tests</b> tabs, and your grade tab updates by itself.</li></ol>
<h2>3. Read your grade tab</h2>
<table><tr><td class="ic">🟩</td><td class="k">Green</td><td>At or above grade in that strand.</td></tr>
<tr><td class="ic">🟨</td><td class="k">Amber</td><td>1 or 2 grades below.</td></tr>
<tr><td class="ic">🟥</td><td class="k">Red</td><td>3 or more grades below.</td></tr></table>
<ul><li><b>Recommended</b> shows what this unit's strand pre-test suggests, for example “Grade level, support from G4” or “Intervention, start at G2”.</li>
<li><b>Extra lower-grade check</b> (optional) never replaces the grade-level score.</li></ul>
<h2>4. Decide, then type (light blue cells)</h2>
<table><tr><td class="ic">🛤️</td><td class="k">Stream</td><td>Grade level stream or Intervention stream, decided with the grade band teacher leaders.</td></tr>
<tr><td class="ic">🔤</td><td class="k">Group</td><td>A letter. Nearby Intervention students share a letter; a group starts at its lowest member's level.</td></tr>
<tr><td class="ic">👩‍🏫</td><td class="k">Taught by</td><td>Teacher or instructional assistant.</td></tr></table>
<h2>5. Plan the groups</h2>
<ul><li><b>Groups</b> tab: pick the unit and the class at the top. It gives the planner lines: group, number of students, start level, level taught and who teaches it.</li>
<li>Copy the lines into the website's group planner. Levels only: names stay in this Sheet.</li></ul>
<h2>6. Last day, and the report card</h2>
<ul><li>Give the post-tests the same way. <b>Unit Results</b> keeps every unit; at the next unit the stream, group and taught by move to <b>Stream Decisions</b> and clear for the new unit.</li>
<li><b>Student Report</b>: pick a School ID to see one student's strand levels and units, with the report card line. Grade level units are marked; Intervention units are not marked, and the comment says what the student is learning and at which grade.</li>
<li><b>Summary</b>: by grade and class.</li></ul>
<div class="tips"><b>Keep it clean.</b> Type only in the light blue cells. An ID that does not match a student shows on <b>ID Check</b>: fix it there or ask the curriculum lead. Rows marked SAMPLE are examples. Student names and results stay in this Sheet, never on the website.</div>
</div>"""))

ORDER = ['b', 'c', 'g', 'a', 'f', 'd', 'e']
NAMES = {'b': 'The two pathways and the decision points', 'c': 'Assessments', 'a': 'Navigating a lesson on the board',
         'f': 'No writing access: teacher guide', 'd': 'Printing', 'e': 'For instructional assistants: leading a group', 'g': 'Using the strand record (Google Sheet)'}

def page(letter, emoji, title, sub, body):
    return (f'<h1>{emoji} {title}</h1><p class="sub">{sub}</p>{body}'
            f'<div class="foot">Elementary Math · Quick guide {letter} · Teaching White Rose Maths at every level · {DATE}</div>')

def render(html, path):
    weasyprint.HTML(string=f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{html}</body></html>', base_url=HERE).write_pdf(path)
    return len(pypdf.PdfReader(path).pages)

ok = True
for letter, fname, emoji, title, sub, body in G:
    n = render(page(letter, emoji, title, sub, body), os.path.join(OUT, fname + '.pdf'))
    print(letter, n, 'page(s)'); ok &= n == 1

# the booklet: a cover with the contents, then the guides in teaching order (f is the No-pencil session's own PDF)
F = sys.argv[1]
cover = f"""<h1 style="font-size:26pt;margin-top:30mm">Teaching White Rose Maths at every level</h1>
<p class="sub" style="font-size:12pt">Quick guides for teachers and instructional assistants · Elementary Math · {DATE}</p>
<div class="tips" style="font-size:10.5pt;margin-top:10mm"><b>How to use this booklet.</b> Each guide is one page. Start with the big picture (the two pathways and the assessments), then the lesson on the board, then the supports and printing. The website has everything: your grade, the Intervention pathway, and the PD page.</div>
<h2 style="font-size:14pt;margin-top:12mm">Contents</h2><table class="grid" style="font-size:11pt">"""
pages = {}; p = 2
for L in ORDER: pages[L] = p; p += 1
for i, L in enumerate(ORDER, 1):
    cover += f'<tr><td style="width:24px">{i}</td><td>{NAMES[L]}</td><td style="color:#766aa3">quick guide {L}</td><td style="text-align:right">page {pages[L]}</td></tr>'
cover += '</table>'
render(cover + f'<div class="foot">Elementary Math · PD quick guides · {DATE}</div>', os.path.join(OUT, '_cover.pdf'))
w = pypdf.PdfWriter(); w.append(os.path.join(OUT, '_cover.pdf'))
byL = {g[0]: os.path.join(OUT, g[1] + '.pdf') for g in G}; byL['f'] = F
for L in ORDER: w.append(byL[L])
for L in ORDER: w.add_outline_item(f'{NAMES[L]} (quick guide {L})', pages[L] - 1)
w.write(os.path.join(OUT, 'PD quick guides - all in one (Nov 2026).pdf'))
print('booklet pages', len(pypdf.PdfReader(os.path.join(OUT, 'PD quick guides - all in one (Nov 2026).pdf')).pages), 'all one page:', ok)
