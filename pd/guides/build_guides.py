# The 10 numbered reference guides, in the home page look (Archivo, Fraunces italic, JetBrains Mono, cream and ink).
# Each guide is a web page (pd/guides/<slug>.html) and a one-page A4 PDF; render_pdfs.js makes the PDFs and the booklet.
# Usage:  python3 pd/guides/build_guides.py && node pd/guides/render_pdfs.js
# Replaces the old lettered quick guides A to G in lessons/pd/guides/ (Tim, 6 Dec: "call them 1 2 3", "make it fun").
import os, html
HERE = os.path.dirname(os.path.abspath(__file__))
DATE = 'December 2026'

# color per guide (home page palette)
COL = {1: '#E86A5C', 2: '#7A9AC2', 3: '#8B7FC0', 4: '#F6C96A', 5: '#9AB88B', 6: '#C291B8', 7: '#7A9AC2', 8: '#E86A5C', 9: '#8B7FC0', 10: '#F2C8A0'}

G = []  # (n, slug, fun name, plain title, subtitle, body html)

def add(n, slug, fun, title, sub, body):
    G.append((n, slug, fun, title, sub, body))

def fig(src, cap, cls=''):
    return f'<figure class="{cls}"><img src="img/{src}" alt="{html.escape(cap)}"><figcaption>{cap}</figcaption></figure>'

# ---------------------------------------------------------------- 1
add(1, 'guide-1-lights-camera-lesson', 'Lights, camera, lesson!', 'A lesson on the board: the parts and the WHY',
 'The site opens on today\'s lesson. One tap on Teach and the lesson is on the board, with the words to say beside it.', f"""
<h2>1. Open today's lesson</h2>
<ul>
<li>The first time, <b>Your path</b> sets up your class in steps: 1 Who you are (your name and every grade you teach), 2 Where we are in the year, 3 Give the strand assessment, 4 Make 1 to 3 groups and choose pathways. It stays on this device only.</li>
<li>No pathway to pick on day one: every class starts on the Grade level pathway, and the strand assessment shows who needs Intervention. At each new domain the path goes back to step 2 (Guide 2).</li>
<li>Then the site opens on <b>Today</b>.</li>
<li>Teach more than one grade? Tap the grade chip beside <b>Today</b> to switch.</li>
<li><b>Teach</b> opens the lesson. <b>Parts</b> opens one part on its own. <b>Stations</b> plans a rotation. <b>Mark taught</b> when you are done.</li>
<li>Another day's lesson: <b>Choose another lesson</b>, or <b>This week</b> under it.</li>
</ul>
{fig('player.jpg', 'The lesson player: the part bar on top, the pen rail on the left, the Guide on the right, the sequence bar at the bottom.')}
<h2>2. The five parts, and WHY</h2>
<table class="grid">
<tr><th>Part</th><th>Why it is there</th></tr>
<tr><td><b class="p" style="color:#E28A2B">Warm-up</b><small>5 min</small></td><td>Retrieval and fluency: four quick boxes from different domains, done alone. The Check slides ask "what do you already know?" so you can go faster or slower.</td></tr>
<tr><td><b class="p" style="color:#1F5FA8">I Do</b><small>10 min</small></td><td>You model with a think-aloud, one small step at a time: picture first, then numbers. Students watch and say. The Learn slide names the one big idea.</td></tr>
<tr><td><b class="p" style="color:#2E7D4F">We Do</b><small>10 min</small></td><td>Guided practice: partly worked problems done together, the help fading each time. You see who has it before they work alone.</td></tr>
<tr><td><b class="p" style="color:#C2412B">You Do</b><small>15 min</small></td><td>Independent practice with stars for challenge. Easier, Same and Harder keep everyone at the right level. Groups and stations happen here.</td></tr>
<tr><td><b class="p" style="color:#4A4A4A">Exit</b><small>5 min</small></td><td>Two short questions: the evidence for tomorrow. Sort the tickets: secure, nearly, not yet.</td></tr>
</table>
<h2>3. The part bar and the timer</h2>
<ul>
<li>One dot per slide. Tap a dot to jump; the ring is where you are.</li>
<li>The timer at the top counts this part against its plan (Grades 3 to 5: 5, 10, 10, 15, 5 minutes). It turns your eye to the clock, not your class to it.</li>
<li><b>Homework</b> and <b>Practice</b> sit at the end of the bar.</li>
</ul>
<h2>4. The Guide: SAY, ASK, LOOK FOR</h2>
<ul>
<li>The best tools for this problem, numbered. Tap one to open it.</li>
<li><b>SAY</b>: the words to model. <b>ASK</b>: the question that makes them think. <b>LOOK FOR</b>: ✓ the right thinking and ✗ the common mistake.</li>
<li>Under them: lines for your class's ELL and Tier 2-3 students, then <b>More help</b>.</li>
<li><b>Aa</b> makes the text bigger; › folds the panel for more board.</li>
</ul>
<div class="tips"><b>On the Promethean.</b> The full screen button is at the bottom of the left rail: it opens the lesson full screen in a new tab. Every other page has it at the lower left. The eye under the Guide shows the answer.</div>
""")

# ---------------------------------------------------------------- 2
add(2, 'guide-2-pick-your-path', 'Pick your path', 'The two pathways, units and rungs',
 'Every unit, each strand: the assessment recommends a stream, and you decide with the grade band teacher leaders.', f"""
<h2>1. Grade level pathway</h2>
<ul>
<li>Where every class starts: the class's own unit, taught to the whole class. Home, then your grade.</li>
<li>Nobody is placed in advance. The pathway is decided <b>per unit and per strand</b>, from the strand assessment at the start of the unit: a student can be Grade level in one strand and Intervention in another.</li>
<li>Pacing: <b>Standard</b> (about 4 new steps a week), <b>Priority</b> (about 3) or <b>Essential</b> (2 grade level lessons a week).</li>
<li>Flex one or two grades up or down for a group or a lesson.</li>
<li>Assessed at grade level and marked on the report card.</li>
</ul>
<h2>2. Intervention pathway</h2>
<ul>
<li>Generally 3 or more grades behind in the unit's strand. K to Grade 2: students who cannot access the current curriculum.</li>
<li>8 strands, each a ladder from PK4 to Grade 5. Same unit length as the class. Taught by the teacher or an instructional assistant. Not marked: the report card comment names the level.</li>
<li><b>Critical path</b>: the power standard steps and the links that lead to them. <b>Full chain</b>: every step.</li>
</ul>
{fig('ladder.jpg', 'A strand ladder: the strand assessment on top, then one rung per grade.')}
<h2>3. A rung, first day to last day</h2>
<ol>
<li><b>Start</b>: the strand assessment, Form A or Form B, taking turns unit to unit.</li>
<li><b>First day</b>: the rung pre-assessment.</li>
<li><b>The lessons</b>, in order (open the row to see them).</li>
<li><b>Last day, STOP</b>: the rung post-assessment.</li>
</ol>
<p>Each rung has a <b>Checklist</b> (0 of 3) to tick as you go.</p>
<h2>4. The sequence bar</h2>
<p>At the foot of every lesson: the units in order, a dot per lesson and a big ring for this one. The diamonds:</p>
<table class="grid">
<tr><td><span class="dia" style="background:#8B7FC0"></span></td><td>Strand assessment</td><td><span class="dia" style="background:#2E9A4F"></span></td><td>Pre-assessment</td></tr>
<tr><td><span class="dia" style="background:#D63A2E"></span></td><td>Post-assessment, STOP</td><td><span class="dia" style="border:2px solid #D63A2E"></span></td><td>CCSS domain assessment</td></tr>
</table>
<h2>5. When the assessment says Intervention</h2>
<table class="grid">
<tr><th>Grade</th><th>The strand assessment says Start at</th></tr>
<tr><td><b>Grade 5</b></td><td>Grade 2 or lower</td></tr>
<tr><td><b>Grade 4</b></td><td>Grade 1 or lower</td></tr>
<tr><td><b>Grade 3</b></td><td>KG or PK4</td></tr>
<tr><td><b>KG to Grade 2</b></td><td>PK4, cannot access the curriculum</td></tr>
<tr><td><b>PK4</b></td><td>Your judgment, with the grade band teacher leaders</td></tr>
</table>
<p class="small">1 or 2 grades behind: the Grade level pathway, with support from the Start at grade.</p>
<h2>6. Three ways to run the class</h2>
<ul>
<li><b>Whole class</b>: nobody recommended for Intervention.</li>
<li><b>Mixed</b>: groups by stream; the teacher and an instructional assistant may each take one (Guide 5).</li>
<li><b>Whole class intervention</b>: 75% or more recommended.</li>
</ul>
<div class="tips"><b>Remember.</b> The assessment recommends; you decide, per unit and per strand. Whole-class teaching is as valid as groups.</div>
""")

# ---------------------------------------------------------------- 3
add(3, 'guide-3-show-what-you-know', 'Show what you know', 'Assessments: what, when and how to give them',
 'Five kinds of assessment, on paper, on the board or online. Today shows the ones due this week.', """
<h2>1. The five kinds</h2>
<table class="grid">
<tr><th>Assessment</th><th>When</th><th>What it checks</th></tr>
<tr><td><b>Strand assessment</b></td><td>Before each unit</td><td>Placement in the unit's strand. Form A and Form B take turns. About 12 minutes.</td></tr>
<tr><td><b>Unit assessment</b></td><td>Pre: first day. Post: last day.</td><td>The unit's lessons in your pacing. About 6 to 10 minutes; the key gives the time.</td></tr>
<tr><td><b>Grade N Intervention assessment</b></td><td>Before and after a rung</td><td>The critical path of that rung. The papers still say "Rung assessment".</td></tr>
<tr><td><b>Weekly quiz</b></td><td>Once a week</td><td>6 or 7 questions, with review. Pilot: Counting and Place Value.</td></tr>
<tr><td><b>CCSS domain assessment</b></td><td>End of each domain</td><td>The red outline diamond on the sequence bar.</td></tr>
</table>
<h2>2. The strand assessment</h2>
<ul>
<li>7 of the 8 strands have one. Operations and Algebra: coming.</li>
<li>Everyone starts at PK4 and climbs: 3 questions per grade; 2 of 3 passes the grade.</li>
<li>It stops after the first grade with 0 or 1 right. On paper, a student may stop when it gets hard.</li>
<li><b>Secure at</b> = the highest grade passed. <b>Start at</b> = the next grade.</li>
</ul>
<h2>3. Unit assessment results</h2>
<ul>
<li>1 point per question. A question with several boxes scores only when every box is right.</li>
<li><b>Secure</b> 80% or more, <b>Developing</b> 50% or more, else <b>Beginning</b>.</li>
</ul>
<h2>4. Where to find them</h2>
<ul>
<li>Home: <b>Today</b> and <b>This week</b>.</li>
<li>Your grade page: the <b>Assessments</b> tab, each paper with its key.</li>
<li>In a lesson: the diamonds on the sequence bar, and an <b>Assessment</b> pill on the day one is due.</li>
<li>On the board: one question per slide. The student view never shows answers; <b>Key slides</b> does.</li>
</ul>
<h2>5. Three ways, one Google Form</h2>
<ul>
<li>The first question: <b>Student online</b>, <b>Teacher entered paper copy</b> or <b>Teacher read aloud</b>.</li>
<li>No sign-in: the student types their ID and name.</li>
<li>Enter every paper copy in the Form, so the record has it (Guide 7).</li>
<li>Weekly quizzes have no Form yet: coming.</li>
</ul>
<div class="tips"><b>Read aloud.</b> Read any question aloud; the script is on the key. Point to the pictures, but do not read out numbers that are only in a picture. No timer, no calculator. The assessment recommends; you decide, with the grade band teacher leaders.</div>
""")

# ---------------------------------------------------------------- 4
add(4, 'guide-4-hot-off-the-press', 'Hot off the press', 'Printing',
 'Tick the parts you want; they open as one document in a new tab, ready to print or save as a PDF.', f"""
<h2>1. Today's pack: the quick way</h2>
<ul>
<li>Home, the Today card: <b>Print today's pack</b>. Tick the parts once (Warm-up, Sheet, Exit ticket, Extra Practice); it remembers them.</li>
<li><b>Print this week's pack</b>: all 5 lessons in one PDF.</li>
</ul>
<h2>2. The print checklist</h2>
<ol>
<li>In a lesson: <b>Print</b> at the top right, or <b>Shift+P</b>. On your grade page: <b>Print</b> on the lesson's row.</li>
<li>Pick a preset: <b>Lesson only</b>, <b>Everything</b>, or <b>Clear</b> (it unticks every part) and tick your own.</li>
<li><b>Student pages</b>: Warm-up, I Do, We Do, You Do, Exit ticket. When the lesson has them: No writing access answer cards and Concrete/visual pages.</li>
<li><b>Teacher wording</b>: <b>Core only</b> or <b>Everything</b>, as <b>Cards</b> (2 per row) or a <b>Table</b> (a row per problem).</li>
<li><b>Open in new tab</b>, then print or save as a PDF.</li>
</ol>
<h2>3. What each tick prints</h2>
<table class="grid">
<tr><th>Tick</th><th>What you get</th></tr>
<tr><td><b>Warm-up / prerequisites</b></td><td>The warm-up and the "what do I already know?" check.</td></tr>
<tr><td><b>Lesson (student sheet)</b></td><td>I Do, We Do, You Do and the exit ticket.</td></tr>
<tr><td><b>Extra Practice</b></td><td>More problems for early finishers or another day.</td></tr>
<tr><td><b>Teacher wording</b></td><td>Every problem with the words to say and the answers: your answer key.</td></tr>
<tr><td><b>Student sheet with my writing</b></td><td>Only in the PDF view: it prints what you wrote there.</td></tr>
</table>
<h2>4. Other things to print</h2>
<table class="grid">
<tr><th>What</th><th>Where</th></tr>
<tr><td><b>Group view</b></td><td><b>Group</b> on the lesson's row: <b>Short</b> or <b>Long</b>.</td></tr>
<tr><td><b>Practice page</b></td><td>A problem's <b>Options</b>, <b>Practice</b>: 8 problems, easy to hard, with a key (Guide 9).</td></tr>
<tr><td><b>Warm-up set</b></td><td>The warm-up slide's bar, <b>Print</b>: Only these problems, or Fill the page.</td></tr>
<tr><td><b>Homework, quizzes, assessments</b></td><td>The paper player: <b>Print</b> or <b>Print key</b>. Homework: <b>HW</b> on the lesson's row.</td></tr>
<tr><td><b>No writing access cards</b></td><td>More (…), <b>Answer cards</b> (Guide 6).</td></tr>
</table>
<div class="tips"><b>Tips.</b> Lesson only is the usual daily pick. Your ticks are remembered on this device, so check them before you print. Today's pack has no homework yet: print it from <b>HW</b>. The Options buttons and your pen never print.</div>
""")

# ---------------------------------------------------------------- 5
add(5, 'guide-5-small-group-big-wins', 'Small group, big wins', 'For instructional assistants: leading a group',
 'You teach one group while the teacher teaches another. The teacher decides the groups; you teach and tell the teacher what you saw.', """
<h2>1. Before</h2>
<ul>
<li>Ask the teacher for your group: its level, stream and lesson. The <b>Group planner</b> at the foot of the grade page shows it as one line, for example "Intervention group A: G2, Instructional assistant".</li>
<li>Open the lesson: your grade, or <b>Intervention pathway</b>, the strand, then the lesson on its ladder.</li>
<li>Print the <b>Group view</b> (<b>Group</b> on the lesson's row): the short script, the model, the key questions and the exit ticket with answers. <b>Short</b> or <b>Long</b>.</li>
<li>Read the <b>Guide</b>: <b>SAY</b>, <b>ASK</b>, <b>LOOK FOR</b>. The class's ELL and Tier 2-3 lines are under them; the rest is under <b>More help</b>.</li>
<li>Get the real materials ready: blocks, counters, ten frames. PK4 to Grade 2: the No writing access cards too.</li>
</ul>
<h2>2. During</h2>
<ol>
<li>Follow the part bar at the top: Warm-up, I Do, We Do, You Do, Exit.</li>
<li>Say the SAY line; ask the ASK question; check against LOOK FOR.</li>
<li>Show, then let them do: concrete, then pictures, then numbers.</li>
<li>Stuck? The problem's <b>Options</b> button: <b>Steps</b> shows it one step at a time; <b>Easier</b> gives a similar, easier problem (Guide 9).</li>
<li>A child who cannot write yet answers the No writing access way: point, tap, hold up a card, build or say (Guide 6).</li>
<li>In a rotation, follow the <b>Stations timer</b> at the top.</li>
</ol>
<h2>3. Stations</h2>
<ul>
<li>New learning happens only at the teacher's table.</li>
<li>Your station: the lesson taught just before today's, with its SAY lines.</li>
<li>About 45 minutes: 3 groups of 15 minutes, or 2 groups of about 22.</li>
</ul>
<h2>4. After</h2>
<ul>
<li>Collect the exit tickets. Sort them: secure, nearly, not yet.</li>
<li>Tell the teacher in a line: who has it, who does not, and the step that was hard.</li>
<li>A problem did not work? <b>Options</b>, <b>Feedback</b> (or <b>K</b>).</li>
</ul>
<h2>5. Good to know</h2>
<ul>
<li>Intervention lessons come from any grade, PK4 to Grade 5, in the same strand. The unit is as long as the class's.</li>
<li>Assessments: read questions aloud, or enter a paper copy in the Form, when the teacher asks (Guide 3).</li>
<li>Report card: Intervention work is not marked; the comment describes the level.</li>
</ul>
<div class="tips"><b>Stuck?</b> Ask your teacher first, then the grade band teacher leaders.</div>
""")

# ---------------------------------------------------------------- 6
add(6, 'guide-6-no-pencil-no-problem', 'No pencil? No problem!', 'No writing access',
 'PK4 to Grade 2. Every problem can also be answered without writing: point, tap, hold up a card, build, sort, match or say.', """
<h2>1. Before the lesson</h2>
<ul>
<li>Each child (or pair) has the laminated master set: number cards 0 to 20, yes / no, true / false, &lt; = &gt;, same / different, more / less / fewer. Grade 1 and 2 also: clocks and fractions, digit and arrow cards.</li>
<li>Print the lesson's answer cards: More (…), <b>Answer cards</b>, or the print checklist's Student pages switch. 6 cards to a page, with cut lines. Keep them in an envelope.</li>
</ul>
<h2>2. In the lesson</h2>
<ol>
<li>Find the purple <b>No writing access</b> strip in the Guide, under <b>More help</b>. It shows the way, the child's prompt and <b>Correct when</b>.</li>
<li>Read the prompt aloud: "Show how many apples on your fingers."</li>
<li>Press <b>On the board</b> on the strip, or <b>W</b>. Big tiles to tap: a right tap gets a green check, a wrong one wobbles. Nothing is scored or saved.</li>
<li>Or the child answers at the table: check it against Correct when. <b>W</b> or Esc closes the board.</li>
</ol>
<h2>3. Several answers, several blanks</h2>
<ul>
<li><b>Find them all</b>: each right tile turns green and the board counts "2 of 3 found".</li>
<li><b>One blank at a time</b>: the board moves on after a right answer.</li>
</ul>
<h2>4. The 7 ways</h2>
<table class="grid">
<tr><th>Way</th><th>The child</th></tr>
<tr><td><b>Point</b></td><td>points to the answer on the page or the board</td></tr>
<tr><td><b>Tap</b></td><td>taps a big tile on the board</td></tr>
<tr><td><b>Hold up</b></td><td>holds up fingers or a card</td></tr>
<tr><td><b>Build</b></td><td>builds it; the tool opens ready</td></tr>
<tr><td><b>Sort</b></td><td>drags (or taps, then taps the place) each card into its group</td></tr>
<tr><td><b>Match</b></td><td>drags each card to its partner</td></tr>
<tr><td><b>Say</b></td><td>says the sentence frame</td></tr>
</table>
<h2>5. You or the instructional assistant</h2>
<ul>
<li>When the board shows "Adult: Right / Try again", watch the child point or listen, then press Right.</li>
<li>Build: use real counters, cubes or coins when you can.</li>
</ul>
<h2>6. Make it easy to find</h2>
<ul>
<li>Settings: turn on <b>No writing access in the Guide</b> to show the strip with every problem. Remembered on this device.</li>
<li>Pin it: More (…), the pin beside <b>No writing access</b> puts the button on the top bar, next to Print.</li>
</ul>
<div class="tips"><b>Tips.</b> Model it once: "Watch me. I show 5 like this." Give a child time before you help. The master cards are on the website under lessons/cards/.</div>
""")

# ---------------------------------------------------------------- 7
add(7, 'guide-7-keep-the-record', 'Keep the record', 'The strand record (Google Sheet)',
 'One Google Sheet per school per year, in the school Drive, kept by the curriculum lead. The Forms fill it in; you type only in the blue entry columns.', """
<h2>1. Before the unit</h2>
<ul>
<li>Run <b>Math record</b>, then <b>Start a unit</b>, for your class: the unit, the start date and the pacing (Standard, Priority or Essential). It saves last unit's decisions and clears them for the new one.</li>
<li>Your <b>grade tab</b> (PK, KG, G1 to G5): one row per student: Student ID (the school ID, or the Qatar ID until it is issued), class, name and support.</li>
</ul>
<h2>2. Day 1: the pre-assessments</h2>
<ol>
<li>Give the strand assessment and the unit pre-assessment on their Google Forms.</li>
<li>The first question: <b>Student online</b>, <b>Teacher entered paper copy</b> or <b>Teacher read aloud</b>.</li>
<li>Students type their ID and name. No sign-in.</li>
<li>Scores arrive on the <b>Strand Tests</b> and <b>Lesson Tests</b> tabs (the Sheet's own tab names). Your grade tab updates by itself.</li>
</ol>
<h2>3. Read your grade tab</h2>
<table class="grid">
<tr><th>Color</th><th>Means</th></tr>
<tr><td><b style="color:#2E7D4F">Green</b></td><td>At or above grade in that strand</td></tr>
<tr><td><b style="color:#B7791F">Amber</b></td><td>1 or 2 grades below</td></tr>
<tr><td><b style="color:#C2412B">Red</b></td><td>3 or more grades below</td></tr>
</table>
<ul>
<li><b>Recommended</b>, from this unit's strand assessment: "Grade level", "Grade level, support from G4", "Intervention, start at G2", "Teacher check" or "Give strand pre-test" (the Sheet's own words).</li>
<li><b>Extra lower-grade check</b> (optional) never changes the grade level score.</li>
</ul>
<h2>4. Decide, then type</h2>
<table class="grid">
<tr><th>Column</th><th>What you type</th></tr>
<tr><td><b>Stream</b></td><td>Grade level or Intervention, decided with the grade band teacher leaders</td></tr>
<tr><td><b>Intervention group</b></td><td>A to D. A group starts at its lowest member's level.</td></tr>
<tr><td><b>Taught by</b></td><td>Teacher or Instructional assistant</td></tr>
</table>
<p>On <b>Unit Plan</b>: the class decision and the pacing.</p>
<h2>5. Plan the groups</h2>
<ul>
<li><b>Groups</b> tab: pick the unit and the class at the top. It gives the planner lines: group, count, start level, level taught, taught by.</li>
<li>Set the same groups in the <b>Group planner</b> at the foot of your grade page. Levels only: names stay in the Sheet.</li>
</ul>
<h2>6. Last day, and the report card</h2>
<ul>
<li>Give the post-assessments the same way. <b>Unit Results</b> shows the gains and the report card line.</li>
<li>Grade level: marked. Intervention: not marked; the comment names the level.</li>
<li><b>Student Report</b>: one student. <b>Summary</b>: by grade and class. Weekly quizzes: coming.</li>
</ul>
<div class="tips"><b>Keep it clean.</b> Type only in the blue entry columns. An ID that does not match shows on <b>ID Check</b>: fix it there or ask the curriculum lead. Rows marked SAMPLE are examples. Student names and results stay in this Sheet, never on the website.</div>
""")

# ---------------------------------------------------------------- 8
PINS = [  # (n, x%, y%) on player.jpg (2000 x 1250)
    (1, 9.2, 3.6), (2, 75, 1.6), (3, 85.5, 1.4), (4, 91.6, 3.6), (5, 9, 10.4), (6, 82.5, 13.4),
    (7, 4.6, 30), (8, 62.5, 40.4), (9, 74.6, 18.4), (10, 83, 33), (11, 83, 68), (12, 73.8, 87.4),
    (13, 80.2, 87.4), (14, 90.3, 87.4), (15, 93.6, 87.4), (16, 4.4, 92.2), (17, 50, 95)]
pins = ''.join(f'<span class="pin" style="left:{x}%;top:{y}%">{n}</span>' for n, x, y in PINS)
add(8, 'guide-8-every-button', 'Every button, explained', 'The lesson player, button by button',
 'One screen, numbered. Find a number on the picture, then read what it does.', f"""
<figure class="pins"><div class="pinwrap"><img src="img/player.jpg" alt="The lesson player with numbered buttons">{pins}</div></figure>
<table class="grid num">
<tr><td>1</td><td><b>Back</b> to Today or the grade page.</td></tr>
<tr><td>2</td><td><b>Stations timer</b>: rotation times for groups.</td></tr>
<tr><td>3</td><td><b>Part timer</b>: this part against its plan.</td></tr>
<tr><td>4</td><td><b>Print</b>: the print checklist (Guide 4).</td></tr>
<tr><td>5</td><td><b>Part bar</b>: a dot per slide; tap to jump.</td></tr>
<tr><td>6</td><td><b>Homework</b> and <b>Practice</b>.</td></tr>
<tr><td>7</td><td><b>Pen rail</b>: pointer, pen, Magic pen, zoom in and out, Focus, undo, redo.</td></tr>
<tr><td>8</td><td><b>Options</b> on each problem (Guide 9).</td></tr>
<tr><td>9</td><td><b>Guide</b> panel; <b>Aa</b> text size; › folds it.</td></tr>
<tr><td>10</td><td>The best <b>tools</b> for this problem.</td></tr>
<tr><td>11</td><td><b>SAY</b>, <b>ASK</b>, <b>LOOK FOR</b>.</td></tr>
<tr><td>12</td><td><b>Slides</b> or the <b>PDF</b> (student sheet).</td></tr>
<tr><td>13</td><td><b>Back</b> and <b>Next</b>, and where you are.</td></tr>
<tr><td>14</td><td><b>Show answer</b> (the eye).</td></tr>
<tr><td>15</td><td><b>More</b> (…): everything else, below.</td></tr>
<tr><td>16</td><td><b>Full screen</b> in a new tab.</td></tr>
<tr><td>17</td><td><b>Sequence bar</b>: the units and lessons (Guide 2).</td></tr>
</table>
<h2>The pen, tapped again</h2>
<p>Tap the pen a second time for its colors, size, see-through, the eraser and <b>Clear</b>. The <b>Magic pen</b> colors a shape you circle; Magic answer (in More) fills an answer box. <b>Focus</b> shows one problem big.</p>
<h2>More (…)</h2>
<table class="grid">
<tr><td><b>Writing</b></td><td>Pointer, Highlight, Color and size, Undo, Clear, Magic answer</td></tr>
<tr><td><b>Lesson</b></td><td>Last and Next problem, Show problem big, Teacher notes, Guide, Extra Practice, Lesson menu, Tools, Tidy tools, "I can" line, "Say it" strip, Problem buttons, Stations timer</td></tr>
<tr><td><b>Other</b></td><td>Print, Settings, Feedback</td></tr>
</table>
<div class="tips"><b>Pin it.</b> Each item in More has a pin: pinned buttons stay in the button row. <b>Reset toolbar</b> puts it back. Pins are kept on this device.</div>
""")

# ---------------------------------------------------------------- 9
add(9, 'guide-9-problem-superpowers', 'Problem superpowers', 'Steps, Easier, Same, Harder and Practice pages',
 'Every problem has one small Options button in its corner. Tap it for a group of helpers, on the slides and in the PDF view.', f"""
{fig('options-regen.jpg', 'Options on an I Do problem: Steps, Easier, Same, Harder, Practice, Feedback.')}
<h2>1. The helpers</h2>
<table class="grid">
<tr><th>Button</th><th>What it does</th><th>Use it when</th></tr>
<tr><td><b>Steps</b></td><td>Shows the working one step at a time. → next step, ← back, Esc closes.</td><td>Modeling in I Do; a student is stuck.</td></tr>
<tr><td><b>Answer</b></td><td>Shows the answer to this box only (warm-up boxes).</td><td>Checking one box, not all four.</td></tr>
<tr><td><b>Easier</b></td><td>A new problem like this one, a step easier, shown big.</td><td>A group needs a way in.</td></tr>
<tr><td><b>Same</b></td><td>A new version: new numbers, same kind.</td><td>"Show me again" or more We Do practice.</td></tr>
<tr><td><b>Harder</b></td><td>A new problem a step harder. Tap again for the next level.</td><td>Early finishers; the stars in You Do.</td></tr>
<tr><td><b>Practice</b></td><td>A page of 8 problems, easy to hard, with a key, in a new tab with Print.</td><td>Homework, a station, another day.</td></tr>
<tr><td><b>Feedback</b></td><td>Tell us what did not work on this problem (or press <b>K</b>).</td><td>Anything wrong or confusing.</td></tr>
</table>
{fig('steps.jpg', 'Steps: the working, one step at a time.', 'half')}
{fig('harder.jpg', 'Harder: a new problem, shown big, with its level.', 'half')}
<h2>2. Good to know</h2>
<ul>
<li>Easier and Harder step one level at a time, shown as "Level n of N". You can write on the big problem with the pen.</li>
<li>Only the helpers a problem has appear: warm-up boxes have Steps, Answer and Feedback.</li>
<li>The warm-up slide's title bar makes a whole new warm-up set, or prints one.</li>
<li>The buttons never print. Gone? More (…), <b>Problem buttons</b> brings them back.</li>
</ul>
<div class="tips"><b>Coach it.</b> Same is the quiet hero: a fresh problem in one tap, so We Do never runs dry. Easier and Harder let the whole class work at once, each at the right level.</div>
""")

# ---------------------------------------------------------------- 10
add(10, 'guide-10-cheat-codes', 'Cheat codes', 'Shortcuts and common mistakes',
 'Keys that save time on the board, and the 12 slips everyone makes once. Letter keys work in lowercase; none work while you type in a box.', """
<h2>1. Keys</h2>
<table class="grid keys">
<tr><td><kbd>→</kbd> <kbd>←</kbd></td><td>Next / last problem (or slide)</td></tr>
<tr><td><kbd>Space</kbd></td><td>Next slide. Hold and drag: move the page</td></tr>
<tr><td><kbd>PgDn</kbd> <kbd>PgUp</kbd></td><td>Next / last slide</td></tr>
<tr><td><kbd>P</kbd> <kbd>H</kbd> <kbd>E</kbd></td><td>Pen, Highlighter, Eraser</td></tr>
<tr><td><kbd>[</kbd> <kbd>]</kbd></td><td>Pen smaller / bigger</td></tr>
<tr><td><kbd>M</kbd> · <kbd>Shift</kbd>+<kbd>M</kbd></td><td>Magic color · Magic answer</td></tr>
<tr><td><kbd>Esc</kbd></td><td>Close a menu or board; back to the pointer</td></tr>
<tr><td><kbd>A</kbd></td><td>Show or hide the answer</td></tr>
<tr><td><kbd>N</kbd></td><td>Teacher notes</td></tr>
<tr><td><kbd>G</kbd></td><td>Open or fold the Guide</td></tr>
<tr><td><kbd>S</kbd></td><td>Slides ↔ PDF</td></tr>
<tr><td><kbd>F</kbd></td><td>Full screen in this tab</td></tr>
<tr><td><kbd>X</kbd></td><td>Extra Practice</td></tr>
<tr><td><kbd>K</kbd></td><td>Feedback</td></tr>
<tr><td><kbd>W</kbd></td><td>No writing access board</td></tr>
<tr><td><kbd>Enter</kbd></td><td>Show the picked You Do problem big</td></tr>
<tr><td><kbd>Shift</kbd>+<kbd>P</kbd></td><td>Print checklist</td></tr>
<tr><td><kbd>Ctrl</kbd>+<kbd>Z</kbd> · <kbd>Ctrl</kbd>+<kbd>Y</kbd></td><td>Undo (brings back a Clear) · Redo</td></tr>
<tr><td><kbd>Ctrl</kbd>+wheel</td><td>Zoom (two fingers on the board)</td></tr>
</table>
<h2>2. Common mistakes</h2>
<ol class="tight">
<li><b>Your writing stays.</b> Ink is saved per lesson in this browser; the next class sees it. Tap Pen again, then Clear.</li>
<li><b>Clear has no "Are you sure?"</b> Ctrl+Z or Undo brings it back.</li>
<li><b>Magic marks are not saved.</b> They vanish on reload.</li>
<li><b>Two Clears.</b> The print checklist's Clear unticks parts; it does not touch your ink.</li>
<li><b>Settings live on one device.</b> Pins, pen size, panel folds, text size, timer plan and print ticks stay in this browser.</li>
<li><b>Caps Lock.</b> With it on, P opens Print instead of the pen, and A, N, G do nothing.</li>
<li><b>Arrows go by problem.</b> On a slide with boxes, → goes to the next box. Space or Next for the next slide.</li>
<li><b>Show answer on a warm-up shows all four.</b> One box only: its Options, Answer.</li>
<li><b>Full screen opens a new tab.</b> The button at the bottom of the left rail does; F makes this tab full screen.</li>
<li><b>Options buttons gone?</b> More, Problem buttons.</li>
<li><b>No writing access hiding?</b> It waits under More help; Settings shows it with every problem.</li>
<li><b>A lesson reopens where you left it.</b> Check you are on the Warm-up before the class arrives.</li>
</ol>
<div class="tips"><b>Assessments on the board.</b> The student view never shows answers; open Key slides to go over them.</div>
""")

G.sort(key=lambda g: g[0])

# ---------------------------------------------------------------- page shell
HEAD = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><link rel="stylesheet" href="guides.css"></head>"""

def page(i, g):
    n, slug, fun, title, sub, body = g
    prev = G[i - 1] if i > 0 else None
    nxt = G[i + 1] if i + 1 < len(G) else None
    nav = ('<a class="nb" href="%s.html">‹ %d</a>' % (prev[1], prev[0]) if prev else '<span class="nb off">‹</span>') + \
          ('<a class="nb" href="%s.html">%d ›</a>' % (nxt[1], nxt[0]) if nxt else '<span class="nb off">›</span>')
    return HEAD.format(title=f'Guide {n}: {fun} | Awsaj Academy Math') + f"""
<body class="guide" style="--gc:{COL[n]}">
<header class="top"><a class="brand" href="index.html"><span class="logo">A</span><span><b>Awsaj Academy Math</b><small class="mono">Reference guides</small></span></a>
<nav>{nav}<a class="btn" href="{slug}.pdf" download>PDF</a><button class="btn" type="button" onclick="print()">Print</button><a class="btn" href="index.html">All guides</a></nav></header>
<main class="sheet">
<div class="hero"><span class="disc">{n}</span><div><p class="mono kick">Guide {n} · {html.escape(title)}</p><h1 class="serif">{html.escape(fun)}</h1><p class="sub">{sub}</p></div></div>
<div class="cols">{body}</div>
<p class="foot mono">Awsaj Academy Math · Guide {n} of {len(G)} · {DATE}</p>
</main>
<script src="../../lessons/player/fullscreen-link.js" defer></script>
<script src="../../lessons/player/sitefb.js" defer></script>
</body></html>"""

def index():
    cards = ''.join(f"""<li style="--gc:{COL[n]}"><a class="card" href="{slug}.html"><span class="disc">{n}</span><span><b class="serif">{html.escape(fun)}</b><small>{html.escape(title)}</small><em>{sub}</em></span></a><a class="pdf mono" href="{slug}.pdf" download>PDF</a></li>"""
                    for n, slug, fun, title, sub, _ in G)
    return HEAD.format(title='Reference guides | Awsaj Academy Math') + f"""
<body class="index">
<header class="top"><a class="brand" href="../../"><span class="logo">A</span><span><b>Awsaj Academy Math</b><small class="mono">Home</small></span></a>
<nav><a class="btn" href="awsaj-math-reference-guides.pdf" download>The booklet (PDF)</a><a class="btn" href="../leaders/">Teacher leader PD</a></nav></header>
<main class="wide">
<p class="mono kick">Reference guides · {DATE}</p>
<h1 class="serif">Ten guides, one page each.</h1>
<p class="sub">Read them here, print one, or download the whole booklet. Start with 1 and 2: the lesson and the pathways.</p>
<ol class="cards">{cards}</ol>
</main>
<script src="../../lessons/player/fullscreen-link.js" defer></script>
<script src="../../lessons/player/sitefb.js" defer></script>
</body></html>"""

for i, g in enumerate(G):
    with open(os.path.join(HERE, g[1] + '.html'), 'w') as f:
        f.write(page(i, g))
with open(os.path.join(HERE, 'index.html'), 'w') as f:
    f.write(index())
with open(os.path.join(HERE, 'guides.json'), 'w') as f:
    import json
    json.dump([[g[0], g[1], g[2], g[3]] for g in G], f, indent=1)
print('wrote', len(G), 'guides + index')
