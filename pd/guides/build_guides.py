# The 10 numbered reference guides, in the home page look (Archivo, Fraunces italic, JetBrains Mono, cream and ink).
# Each guide is a web page (pd/guides/<slug>.html) and a one-page A4 PDF; render_pdfs.js makes the PDFs and the booklet.
# Usage:  python3 pd/guides/build_guides.py && node pd/guides/render_pdfs.js
# Replaces the old lettered quick guides A to G in lessons/pd/guides/ (Tim, 6 Dec: "call them 1 2 3", "make it fun").
import os, html
HERE = os.path.dirname(os.path.abspath(__file__))
DATE = 'January 2027'

# color per guide (home page palette)
COL = {1: '#E86A5C', 2: '#7A9AC2', 3: '#8B7FC0', 4: '#F6C96A', 5: '#9AB88B', 6: '#C291B8', 7: '#7A9AC2', 8: '#E86A5C', 9: '#8B7FC0', 10: '#F2C8A0'}

G = []  # (n, slug, fun name, plain title, subtitle, body html)

def add(n, slug, fun, title, sub, body):
    G.append((n, slug, fun, title, sub, body))

def fig(src, cap, cls=''):
    return f'<figure class="{cls}"><img src="img/{src}" alt="{html.escape(cap)}"><figcaption>{cap}</figcaption></figure>'

# ---------------------------------------------------------------- 1
add(1, 'guide-1-lights-camera-lesson', 'Lights, camera, lesson!', 'A lesson on the board: the parts and the WHY',
 'My Teaching shows today\'s lesson for each group. Press Slides and the lesson is on the board, with the words to say beside it.', f"""
<h2>1. Open today's lesson</h2>
<ul>
<li>The first time: on Home, press <b>Set up my groups</b>. It takes four short steps and stays on this computer.</li>
<li>Press <b>My Teaching</b>. Today's lesson is the big tile.</li>
<li><b>Slides</b> opens the lesson on the board. <b>PDF</b> opens the student sheet. <b>Group</b> opens the pages for small groups.</li>
<li>After the lesson press <b>Taught</b>, or press <b>Skip</b>. The next lesson moves up.</li>
<li>Another day's lesson: press your grade at the top, then a domain, a unit and a lesson.</li>
</ul>
{fig('week.jpg', 'My Teaching: today is the big tile, with PDF, Slides and Group. Taught and Skip are under them.')}
<h2>2. The parts, and WHY</h2>
<table class="grid">
<tr><th>Part</th><th>Why it is there</th></tr>
<tr><td><b class="p" style="color:#B85F0C">Warm-up</b><small>if you have time</small></td><td>Four quick boxes to remember earlier work. The check slides ask "What do I already know?"</td></tr>
<tr><td><b class="p" style="color:#1F5FA8">I Do</b></td><td>You show it and say what you think, one small step at a time. Students watch.</td></tr>
<tr><td><b class="p" style="color:#2E7D4F">We Do</b></td><td>You and the class solve it together. You see who is ready to work alone.</td></tr>
<tr><td><b class="p" style="color:#C2412B">You Do</b></td><td>Students work on their sheet. You walk around and help.</td></tr>
<tr><td><b class="p" style="color:#4A4A4A">Exit</b></td><td>A quick check. It shows who needs help tomorrow.</td></tr>
<tr><td><b class="p" style="color:#6A4C93">Then pick one</b></td><td><b>Extra Practice</b>: more problems like today's. <b>Advanced Practice</b>: for students who are ready to work alone.</td></tr>
</table>
<p>Teach the green parts to everyone: I Do, We Do, You Do, Exit. <b>Homework</b> goes home.</p>
<h2>3. The lesson bar and the clock</h2>
<ul>
<li>The bar at the top shows every part and its minutes. Tap a part to go there. Tap it again to pick a slide.</li>
<li>The <b>Lesson clock</b> is a guide, not a rule.</li>
<li><b>Finish</b> shows exit ticket corrections, homework and the next lesson.</li>
</ul>
{fig('player.jpg', 'The lesson: parts on top, pens on the left, the Guide on the right, Back and Next at the bottom.')}
<h2>4. The Guide: SAY, ASK, LOOK FOR</h2>
<ul>
<li><b>Must say</b> is the short version. <b>Full guide</b> has everything.</li>
<li><b>SAY</b>: the words to model. <b>ASK</b>: the question for the class. <b>LOOK FOR</b>: the right answer. <b>COMMON MISTAKE</b>: what may go wrong.</li>
<li><b>Show me</b> solves the problem step by step. <b>Class echo</b>: you say it, the class says it back.</li>
<li><b>Support</b>: help for English learners, small groups and students who cannot write yet. <b>Tools</b>: pictures and models.</li>
</ul>
<div class="tips"><b>On the Promethean.</b> <b>Full screen</b> is at the bottom of the left side. It opens the lesson full screen in a new tab. Ask first, then press <b>Show answer</b>.</div>
""")

# ---------------------------------------------------------------- 2
add(2, 'guide-2-pick-your-path', 'Pick your path', 'The two pathways, strands and steps',
 'Most groups are on the Grade level pathway. The strand assessment helps you decide, and you use your judgment.', f"""
<h2>1. Grade level pathway</h2>
<ul>
<li>Most groups: the lessons for your grade, one domain at a time, one unit after the other.</li>
<li>Pacing: <b>Standard</b> (all lessons, about 4 a week), <b>Priority</b> (the important ones, about 3) or <b>Essential</b> (the most important, about 2).</li>
<li>Students who are low but can access the lessons stay here, with the <b>Support</b> tab.</li>
<li>A lesson's row has support lessons from lower grades: the small grade buttons at the end, such as 1, K and P.</li>
</ul>
<h2>2. Intervention pathway</h2>
<ul>
<li>Only for students more than 2 years behind AND who cannot access the grade level lessons.</li>
<li>8 strands. Each one goes from the first skill to the last, PK4 to Grade 5.</li>
<li>Pick the strand your class is learning now.</li>
</ul>
{fig('ladder.jpg', 'A strand: the strand assessment first, then tap a grade and a unit.')}
<h2>3. The three paths of a strand</h2>
<table class="grid">
<tr><th>Path</th><th>What it is</th><th>For</th></tr>
<tr><td><b>Catch-up path</b></td><td>A short version of each lesson, about 15 minutes</td><td>1 or 2 grades behind</td></tr>
<tr><td><b>Short path</b></td><td>Whole lessons, key ones only</td><td>3 or more grades behind</td></tr>
<tr><td><b>Full path</b></td><td>Every lesson</td><td>After a step check that is not passed yet</td></tr>
</table>
<h2>4. A strand, first day to last day</h2>
<ol>
<li>Give the <b>strand assessment</b> before the strand is first taught. It is required.</li>
<li>Tap the grade it shows, then a unit. Teach the lessons in order.</li>
<li>At the end of a grade, a group that started 3 or more grades behind takes the <b>step check</b>, then goes to the next grade.</li>
<li>Stop when the grade level group finishes its domain. Then give the <b>strand retest (Form B)</b> and the <b>domain assessment</b>. Both are required.</li>
</ol>
<p>If every group is on Intervention, stop when the strand's schedule ends. The <b>countdown</b> at the top shows the school days left.</p>
<h2>5. Where the strand assessment says to start</h2>
<table class="grid">
<tr><th>The student starts at</th><th>Suggested</th></tr>
<tr><td>Their own grade, or 1 or 2 grades below</td><td>Grade level pathway. Help in a small group before the lesson: the <b>Catch-up path</b>.</td></tr>
<tr><td>More than 2 grades below, can access grade level work</td><td>Grade level pathway, with the supports</td></tr>
<tr><td>More than 2 grades below, cannot access grade level work</td><td>Intervention pathway</td></tr>
</table>
<h2>6. Where this lesson is in the unit</h2>
<p>In a lesson, <b>Unit</b> is under the Guide. Press it to see the lessons and the assessments in order.</p>
<h2>7. How many groups?</h2>
<ul>
<li>1 to 3 groups is best. The whole class together is fine when it works.</li>
<li>Look at the results and think about class dynamics. You can change groups and pathways any time.</li>
</ul>
<div class="tips"><b>Remember.</b> The assessment suggests. You decide.</div>
""")

# ---------------------------------------------------------------- 3
add(3, 'guide-3-show-what-you-know', 'Show what you know', 'Assessments: what, when and how to give them',
 'Only a few assessments are required. My Teaching shows the next one for each group.', """
<h2>1. The assessments</h2>
<table class="grid">
<tr><th>Assessment</th><th>When</th><th></th></tr>
<tr><td><b>Strand assessment</b></td><td>Before the strand is first taught. Often day 1 of a domain.</td><td><b>Required</b></td></tr>
<tr><td><b>Domain assessment</b></td><td>At the end of the domain. Version A for everyone, Version B to retake.</td><td><b>Required</b></td></tr>
<tr><td><b>Strand retest (Form B)</b></td><td>At the end of the domain, for Intervention groups.</td><td><b>Required</b> for Intervention</td></tr>
<tr><td><b>Unit pre and post</b></td><td>On the first day and the last lesson day of the unit.</td><td>Suggested</td></tr>
<tr><td><b>Weekly quiz</b></td><td>On the review day. Skipped in an assessment week.</td><td>Suggested</td></tr>
<tr><td><b>Step check</b></td><td>In a strand: before and after each grade.</td><td>Intervention</td></tr>
</table>
<h2>2. The strand assessment</h2>
<ul>
<li>All 8 strands have one: Form A, and Form B for the retest.</li>
<li>3 questions for each grade. Everyone starts at PK4 and goes up.</li>
<li>A grade is missed when 0 or 1 is right. Stop after 2 missed grades in a row.</li>
<li><b>Start at</b> the first of the 2 missed grades. The key shows the first lesson on each path.</li>
</ul>
<h2>3. The results</h2>
<ul>
<li><b>At Target</b> 80% or more, <b>Approaching</b> 60 to 79%, <b>Emerging</b> 59% or less.</li>
<li>The key has the answers, the words to read aloud and what to do next.</li>
</ul>
<h2>4. Where to find them</h2>
<ul>
<li><b>My Teaching</b>: Upcoming assessment, with its date. Press <b>Mark given</b> after you give it.</li>
<li><b>Assessments</b>, at the top of every page: pick your grade, or a strand for Intervention groups.</li>
<li>Your grade page: each assessment sits where you give it.</li>
</ul>
<h2>5. The three buttons</h2>
<table class="grid">
<tr><td><b style="color:#2E7D32">Paper</b></td><td>The pages for students, to print</td></tr>
<tr><td><b>On the board</b></td><td>One question at a time. You can write on it.</td></tr>
<tr><td><b style="color:#6B4FBB">Key</b></td><td>The answers, for you</td></tr>
</table>
<h2>6. After the assessment</h2>
<ul>
<li><b>Reteach</b>, on the assessment's page: tap the questions most students missed. It makes a short page, about 10 minutes.</li>
<li>Write the scores in the <b>class tracker</b> (Guide 7).</li>
<li>Look at your groups again.</li>
</ul>
<div class="tips"><b>Read aloud.</b> You may read any question aloud; the words are on the key. Point to the pictures, but do not read out numbers that are only in a picture.</div>
""")

# ---------------------------------------------------------------- 4
add(4, 'guide-4-hot-off-the-press', 'Hot off the press', 'Printing',
 'Print the whole week once, or one lesson at a time. You see the pages before they print.', """
<h2>1. The whole week: the quick way</h2>
<ol>
<li>On Home, press <b>Get this week ready</b>.</li>
<li>Choose <b>This week</b> or <b>Next week</b>. Check the lessons.</li>
<li>Check what you need: lesson papers, homework, fluency, and your own copy with the words and the keys.</li>
<li>Press <b>Print the student set</b>, then <b>Print the teacher set</b>.</li>
</ol>
<p><b>Save the lessons on this board</b>: they still open if the internet drops.</p>
<h2>2. One lesson</h2>
<ol>
<li>On My Teaching or your grade page: press <b>PDF</b> on the lesson's row, then <b>Print</b>. In a lesson: press <b>Print</b> at the top.</li>
<li><b>1 Choose.</b> Check the parts you want.</li>
<li><b>2 See the pages.</b> Tap a small page to go to it.</li>
<li><b>3 Print.</b> Put the answer key after each part or at the end, or turn it off. Then press the big <b>Print</b> button. <b>Save as PDF</b> is under it.</li>
</ol>
<h2>3. What each check prints</h2>
<table class="grid">
<tr><th>Check</th><th>What you get</th></tr>
<tr><td><b>Lesson PDF</b></td><td>Warm-up, I Do, We Do, You Do and the exit ticket. Check only the parts you need.</td></tr>
<tr><td><b>Lesson slides</b></td><td>The slides on paper</td></tr>
<tr><td><b>Extra Practice</b></td><td>More problems like today's</td></tr>
<tr><td><b>Advanced Practice</b></td><td>For students who are ready to work alone</td></tr>
<tr><td><b>Homework</b></td><td>One page to send home</td></tr>
</table>
<p>Press <b>More: groups, cards, teacher words</b> for:</p>
<table class="grid">
<tr><td><b>Groups</b></td><td>The student packet and the teacher set for 2 or 3 groups</td></tr>
<tr><td><b>Cards and materials</b></td><td>The cards and pieces this lesson needs, and the materials list</td></tr>
<tr><td><b>Teacher words</b></td><td>What to say for every problem</td></tr>
</table>
<h2>4. Other things to print</h2>
<table class="grid">
<tr><th>What</th><th>Where</th></tr>
<tr><td><b>Group pages</b></td><td><b>Group</b> on the lesson's row, then <b>Print</b></td></tr>
<tr><td><b>Homework</b></td><td><b>HW</b> on the lesson's row, then <b>Print</b></td></tr>
<tr><td><b>A practice page</b></td><td>The <b>+</b> on a problem, then <b>Practice</b> (Guide 9)</td></tr>
<tr><td><b>Assessments</b></td><td>The green <b>Paper</b> button (Guide 3)</td></tr>
<tr><td><b>Number Fluency sheets</b></td><td><b>Number Fluency</b>, then <b>Practice sheets</b></td></tr>
</table>
<div class="tips"><b>Tips.</b> In a lesson, <b>Shift+P</b> opens the print window, and the part on your screen is checked for you. Look at the number of pages on the Print button before you press it.</div>
""")

# ---------------------------------------------------------------- 5
add(5, 'guide-5-small-group-big-wins', 'Small group, big wins', 'For instructional assistants: leading a group',
 'You teach one group while the teacher teaches another. The teacher decides the groups; you teach and tell the teacher what you saw.', """
<h2>1. Before</h2>
<ul>
<li>Ask the teacher for your group: its pathway, its grade and its lesson. <b>My Teaching</b> on the teacher's computer shows one band for each group.</li>
<li>Open the lesson: press the grade at the top, or <b>Intervention</b> and the strand. Then the unit and the lesson.</li>
<li>Print the group pages: press <b>Group</b> on the lesson's row, choose 2 or 3 groups, then <b>Print</b>.</li>
<li>Read the <b>Guide</b>: <b>SAY</b>, <b>ASK</b>, <b>LOOK FOR</b>. Then read <b>Support</b> beside it.</li>
<li>Get the materials ready. They are at the top of <b>Support</b>: blocks, counters, ten frames.</li>
</ul>
<h2>2. During</h2>
<ol>
<li>Press <b>2 groups</b> or <b>3 groups</b>, then <b>Show</b>. The bar shows what each group does.</li>
<li>Say the SAY line. Ask the ASK question. Check against LOOK FOR.</li>
<li>Show, then let them do it: objects, then pictures, then numbers.</li>
<li>Stuck? <b>Show me</b> in the Guide solves it one step at a time. The <b>+</b> on the problem gives an <b>Easier</b> one (Guide 9).</li>
<li>A child who cannot write yet can point, tap, hold up a card, build or say the answer (Guide 6).</li>
<li>The <b>Stations timer</b> is beside Finish. The whole class can see it.</li>
</ol>
<h2>3. A Catch-up lesson</h2>
<ul>
<li>About 15 minutes, for an Intervention group: you show 1 or 2 examples, then 3 or 4 problems together, then a 2 question check.</li>
<li>Students do the check alone. Do not help.</li>
<li>Press <b>Finish</b>. <b>Passed</b>: about 8 of every 10 students got both right. If not, press <b>Not yet</b> and teach the full lesson.</li>
</ul>
<h2>4. After</h2>
<ul>
<li>Collect the exit tickets. Sort them: secure, nearly, not yet.</li>
<li>Tell the teacher in a line: who has it, who does not, and the step that was hard.</li>
<li>A problem did not work? Press <b>Feedback</b> on the problem. Do not write student names.</li>
</ul>
<h2>5. Good to know</h2>
<ul>
<li>Intervention lessons come from any grade, PK4 to Grade 5, in the same strand.</li>
<li>Assessments: read questions aloud when the teacher asks (Guide 3).</li>
</ul>
<div class="tips"><b>Stuck?</b> Press <b>Help</b> on any page. Or ask your teacher first, then the grade band teacher leaders.</div>
""")

# ---------------------------------------------------------------- 6
add(6, 'guide-6-no-pencil-no-problem', 'No pencil? No problem!', 'No writing access',
 'For students who cannot write yet. They can answer without writing: point, tap, hold up a card, build, sort, match or say.', """
<h2>1. Before the lesson</h2>
<ul>
<li>Each child (or pair) has the cards: number cards, yes / no, true / false, &lt; = &gt;, same / different, more / less / fewer.</li>
<li>Print the lesson's answer cards: press <b>Print</b>, then <b>More: groups, cards, teacher words</b>, then <b>Answer cards</b>. Keep them in an envelope.</li>
</ul>
<h2>2. In the lesson</h2>
<ol>
<li>Press <b>Support</b>, beside the Guide. Find the purple <b>No writing access</b> box. It shows the way, the child's prompt and <b>Correct when</b>.</li>
<li>Read the prompt aloud: "Show the number with your fingers or a card."</li>
<li>Press <b>On the board</b> in the box, or the <b>W</b> key. Big tiles open for the child to tap. Nothing is scored or saved.</li>
<li>Or the child answers at the table: check it against Correct when. Press ✕ to close the board.</li>
</ol>
<h2>3. The 7 ways</h2>
<table class="grid">
<tr><th>Way</th><th>The child</th></tr>
<tr><td><b>Point</b></td><td>points to the answer on the page or the board</td></tr>
<tr><td><b>Tap</b></td><td>taps a big tile on the board</td></tr>
<tr><td><b>Hold up</b></td><td>holds up fingers or a card</td></tr>
<tr><td><b>Build</b></td><td>builds it with objects, or with the tool on the board</td></tr>
<tr><td><b>Sort</b></td><td>puts each card into its group</td></tr>
<tr><td><b>Match</b></td><td>puts each card with its partner</td></tr>
<tr><td><b>Say</b></td><td>says the sentence</td></tr>
</table>
<h2>4. You or the instructional assistant</h2>
<ul>
<li>Press <b>For the adult</b> on the board to see what is correct.</li>
<li>Build: use real counters, cubes or coins when you can.</li>
</ul>
<h2>5. Make it easy to find</h2>
<ul>
<li>Press <b>More</b>, then the pin beside <b>No writing access</b>. It puts the button on the toolbar. It is saved on this device.</li>
<li>If the button is gray, this problem has no way without writing. Ask the child to say it.</li>
</ul>
<div class="tips"><b>Tips.</b> Show it once: "Watch me. I show 5 like this." Give a child time before you help.</div>
""")

# ---------------------------------------------------------------- 7
add(7, 'guide-7-keep-the-record', 'Keep the record', 'The class tracker (Excel)',
 'One Excel file for your class, for the whole year. You keep it. Nothing goes to the website.', """
<h2>1. Get the file</h2>
<ol>
<li>Press <b>Assessments</b> at the top of any page. Go down to <b>Class tracker</b>.</li>
<li>Press your grade. Every class uses only Intervention? Press <b>Download</b> on <b>Intervention only</b>.</li>
<li>Keep the file on your computer or in the school Drive.</li>
<li>A yellow bar at the top of Excel? Press <b>Enable Editing</b> first.</li>
</ol>
<h2>2. The sheets, in order</h2>
<table class="grid">
<tr><th>Sheet</th><th>When</th><th>What you type</th></tr>
<tr><td><b>Class list</b></td><td>Once</td><td>The pathway and pacing for the class, then the names. Group 1, 2 or 3 only if you have groups.</td></tr>
<tr><td><b>Scores Grade level</b></td><td>After each quiz or assessment</td><td>The points each student got. The points it is out of are already there.</td></tr>
<tr><td><b>Scores Intervention</b></td><td>After each strand assessment or step check</td><td>The same, for Intervention groups</td></tr>
<tr><td><b>Standards CCSS</b> and <b>Standards EE</b></td><td>At the end of a unit</td><td><b>✓</b> on their own, <b>H</b> with help, <b>–</b> not yet</td></tr>
<tr><td><b>Summary</b></td><td>Any time</td><td>Nothing. See the class, each group and each student.</td></tr>
</table>
<h2>3. Which boxes</h2>
<ul>
<li>Cream boxes are for typing.</li>
<li>White and gray boxes fill in by themselves.</li>
</ul>
<h2>4. When something changes</h2>
<ul>
<li><b>A student changes group</b>: change it in the Class list. The scores stay with the student.</li>
<li><b>The pacing changes</b>: type the week it changed and the pacing before it, in the last two boxes of the Class list.</li>
<li><b>A student retakes a domain assessment</b>: type the new score over the old one.</li>
</ul>
<h2>5. One student: the skills tracker</h2>
<p>It is under the class tracker on the Assessments page. It shows which skills a student can do on their own.</p>
<table class="grid">
<tr><td><b>Paper</b></td><td>The CCSS book (PK4 to Grade 5) or the EE book (Essential Elements, K to Grade 5)</td></tr>
<tr><td><b>Excel</b></td><td>A class sheet, or one tab for each student</td></tr>
</table>
<h2>6. What the website saves</h2>
<ul>
<li><b>My Teaching</b> saves your group names and what you marked <b>Taught</b> or <b>Given</b>, on this computer only.</li>
<li>To see your groups on another computer: My Teaching, <b>Use on another computer</b>, <b>Copy the link</b>. Open the link there.</li>
</ul>
<div class="tips"><b>Keep it safe.</b> Student names and scores stay in your own file. Never type a student's name on the website: not in a group name, and not in Feedback.</div>
""")

# ---------------------------------------------------------------- 8
PINS = [  # (n, x%, y%) on player.jpg: each one on the left corner of its button
    (1, 1.6, 2), (2, 12.8, 2), (3, 68.8, 2), (4, 77, 2), (5, 87.2, 2), (6, 93.6, 2), (7, 1.6, 9), (8, 27, 9),
    (9, 76.6, 9), (10, 83.4, 9), (11, 87.2, 9), (12, 1.6, 18.4), (13, 63.2, 81.8), (14, 68.9, 15.6), (15, 74.2, 15.6), (16, 81.6, 15.6),
    (17, 92.3, 15.6), (18, 69, 86.4), (19, 1.6, 93.8), (20, 25.6, 93.8), (21, 76.2, 93.8), (22, 1.6, 87)]
pins = ''.join(f'<span class="pin" style="left:{x}%;top:{y}%">{n}</span>' for n, x, y in PINS)
add(8, 'guide-8-every-button', 'Every button, explained', 'The lesson screen, button by button',
 'One screen, numbered. Find a number on the picture, then read what it does.', f"""
<figure class="pins"><div class="pinwrap"><img src="img/player.jpg" alt="The lesson screen with numbered buttons">{pins}</div></figure>
<table class="grid num">
<tr><td>1</td><td><b>Back to Home</b>, or back to the page you came from.</td></tr>
<tr><td>2</td><td><b>Lesson</b> and <b>Fluency</b>: change between the lesson and Number Fluency.</td></tr>
<tr><td>3</td><td><b>Resources</b>: videos, sheets and links for this lesson.</td></tr>
<tr><td>4</td><td><b>Print</b>: the print window (Guide 4).</td></tr>
<tr><td>5</td><td><b>Help</b>: what each part of the screen is for.</td></tr>
<tr><td>6</td><td><b>More</b>: every other button, and Settings.</td></tr>
<tr><td>7</td><td><b>Whole class</b>, <b>2 groups</b>, <b>3 groups</b>.</td></tr>
<tr><td>8</td><td>The <b>lesson parts</b>, with their minutes. Tap a part to go there.</td></tr>
<tr><td>9</td><td><b>Finish</b>: corrections, homework and the next lesson.</td></tr>
<tr><td>10</td><td><b>Stations timer</b>: a timer for work in groups.</td></tr>
<tr><td>11</td><td><b>Lesson clock</b>: the time for this part.</td></tr>
<tr><td>12</td><td><b>Pens</b>: Pointer, Pen, Highlight, Magic, Board, zoom In and Out, Focus, Undo, Redo.</td></tr>
<tr><td>13</td><td><b>+</b> on a problem: Easier, Same, Harder, Practice (Guide 9). Beside it: Feedback.</td></tr>
<tr><td>14</td><td><b>Guide</b>: what to say, ask and look for.</td></tr>
</table>
<table class="grid num">
<tr><td>15</td><td><b>Support</b>: help for students who need more.</td></tr>
<tr><td>16</td><td><b>Tools</b>: pictures and models, the best ones first.</td></tr>
<tr><td>17</td><td><b>Aa</b> makes the words bigger. <b>›</b> folds the Guide away.</td></tr>
<tr><td>18</td><td><b>Unit</b>: the lessons and assessments in order.</td></tr>
<tr><td>19</td><td><b>Slides</b>, <b>PDF</b> (the student sheet) or <b>Both</b>.</td></tr>
<tr><td>20</td><td><b>Back</b> and <b>Next</b>, and where you are.</td></tr>
<tr><td>21</td><td><b>Clear</b> takes your writing off. <b>Show answer</b> shows the answers.</td></tr>
<tr><td>22</td><td><b>Full screen</b>, in a new tab.</td></tr>
</table>
<h2>More</h2>
<table class="grid">
<tr><td><b>Look</b></td><td>Light, Dark or Soft lavender</td></tr>
<tr><td><b>Writing</b></td><td>Pointer, Highlight, Color and size, Undo, Magic answer</td></tr>
<tr><td><b>Lesson</b></td><td>Last and Next problem, Show problem big, Guide, Extra Practice, No writing access, Lesson menu, Tools, Group lesson, Tidy tools, Stations timer, Problem buttons, "I can" line, Class echo always on</td></tr>
<tr><td><b>Other</b></td><td>Print, Settings, Feedback, Replay the tour</td></tr>
</table>
<div class="tips"><b>Pin it.</b> Most buttons in More have a pin. Press it to put the button on the toolbar. Pins are saved on this device.</div>
""")

# ---------------------------------------------------------------- 9
add(9, 'guide-9-problem-superpowers', 'Problem superpowers', 'Show me, Easier, Same, Harder and Practice',
 'Every problem can be solved step by step, or changed to an easier or harder one.', f"""
{fig('options-regen.jpg', 'Press + in the corner of the slide: Easier, Same, Harder, Practice.')}
<h2>1. The helpers</h2>
<table class="grid">
<tr><th>Button</th><th>What it does</th><th>Use it when</th></tr>
<tr><td><b>Show me</b><small>in the Guide</small></td><td>Solves the problem one step at a time. Press <b>Next step</b>.</td><td>You model, or a student is stuck.</td></tr>
<tr><td><b>Easier</b><small>press +</small></td><td>A new problem like this one, a step easier, shown big.</td><td>A group needs a way in.</td></tr>
<tr><td><b>Same</b><small>press +</small></td><td>New numbers, same kind of problem.</td><td>"Show me again", or more We Do practice.</td></tr>
<tr><td><b>Harder</b><small>press +</small></td><td>A new problem, a step harder. Press again for the next level.</td><td>Students who finish early.</td></tr>
<tr><td><b>Practice</b><small>press +</small></td><td>A page of problems like this one, to print.</td><td>Homework, a station, another day.</td></tr>
<tr><td><b>Feedback</b><small>beside the +</small></td><td>Tell us what did not work on this problem (or press <b>K</b>).</td><td>Anything wrong or hard to understand.</td></tr>
</table>
{fig('steps.jpg', 'Show me: one step at a time.', 'half')}
{fig('harder.jpg', 'Harder: a new problem, with its level.', 'half')}
<h2>2. Show me, step by step</h2>
<ol>
<li>Press <b>Show me</b> in the Guide.</li>
<li>Ask the class: "What do we do next?" Wait.</li>
<li>Press <b>Next step</b>. Say the step together.</li>
<li>Press ✕ to go back to the slide.</li>
</ol>
<h2>3. Good to know</h2>
<ul>
<li>Easier and Harder move one level at a time. The level shows at the top.</li>
<li>You can write on the big problem with the pen. <b>Show answer</b> works there too. <b>Close</b> takes you back.</li>
<li>Some problems have no <b>+</b>, such as the warm-up boxes.</li>
<li>No + on any problem? Press <b>More</b>, then <b>Problem buttons</b>.</li>
<li>These buttons never print.</li>
</ul>
<div class="tips"><b>Try this.</b> Use <b>Same</b> in We Do for one more problem. Use <b>Easier</b> and <b>Harder</b> so the whole class can work at once, each at the right level.</div>
""")

# ---------------------------------------------------------------- 10
add(10, 'guide-10-cheat-codes', 'Cheat codes', 'Shortcuts and common mistakes',
 'Keys that save time on the board, and slips that everyone makes once. Keys do not work while you type in a box.', """
<h2>1. Keys</h2>
<table class="grid keys">
<tr><td><kbd>→</kbd> <kbd>←</kbd></td><td>Next / last problem (or slide)</td></tr>
<tr><td><kbd>Space</kbd></td><td>Next slide. Hold and drag: move the page</td></tr>
<tr><td><kbd>PgDn</kbd> <kbd>PgUp</kbd></td><td>Next / last slide</td></tr>
<tr><td><kbd>P</kbd> <kbd>H</kbd> <kbd>E</kbd></td><td>Pen, Highlight, Eraser</td></tr>
<tr><td><kbd>[</kbd> <kbd>]</kbd></td><td>Pen smaller / bigger</td></tr>
<tr><td><kbd>M</kbd> · <kbd>Shift</kbd>+<kbd>M</kbd></td><td>Magic color · Magic answer</td></tr>
<tr><td><kbd>Esc</kbd></td><td>Close a menu or window; back to the pointer</td></tr>
<tr><td><kbd>A</kbd></td><td>Show or hide the answer</td></tr>
<tr><td><kbd>G</kbd></td><td>Open or fold the Guide</td></tr>
<tr><td><kbd>S</kbd></td><td>Slides or PDF</td></tr>
<tr><td><kbd>F</kbd></td><td>Full screen in this tab</td></tr>
<tr><td><kbd>X</kbd></td><td>Extra Practice</td></tr>
<tr><td><kbd>K</kbd></td><td>Feedback</td></tr>
<tr><td><kbd>W</kbd></td><td>No writing access board</td></tr>
<tr><td><kbd>Enter</kbd></td><td>Show the picked problem big</td></tr>
<tr><td><kbd>Shift</kbd>+<kbd>P</kbd></td><td>The print window</td></tr>
<tr><td><kbd>Ctrl</kbd>+<kbd>Z</kbd> · <kbd>Ctrl</kbd>+<kbd>Y</kbd></td><td>Undo (brings back a Clear) · Redo</td></tr>
<tr><td><kbd>Ctrl</kbd>+wheel</td><td>Zoom (two fingers on the board)</td></tr>
</table>
<h2>2. Common mistakes</h2>
<ol class="tight">
<li><b>Your writing stays.</b> It is saved for each lesson on this computer; the next class sees it. Press <b>Clear</b>.</li>
<li><b>Clear does not ask "Are you sure?"</b> Undo brings it back.</li>
<li><b>Magic marks are not saved.</b> They go when you open the lesson again.</li>
<li><b>Forgot to press Taught?</b> My Teaching stays on the old lesson. Press <b>Taught</b>, or <b>Skip</b>.</li>
<li><b>Settings stay on one computer.</b> So do your groups. To move them: My Teaching, <b>Use on another computer</b>.</li>
<li><b>Caps Lock.</b> With it on, P opens the print window, and A, G and S do nothing.</li>
<li><b>Arrows go by problem.</b> Space goes to the next slide.</li>
<li><b>Show answer on a warm-up shows all four boxes.</b></li>
<li><b>Full screen opens a new tab.</b> The F key makes this tab full screen.</li>
<li><b>No + on the problems?</b> More, Problem buttons.</li>
<li><b>A lesson opens where you left it.</b> Check the slide before the class arrives.</li>
<li><b>The internet may drop.</b> On Home: Get this week ready, <b>Save the lessons on this board</b>.</li>
</ol>
<div class="tips"><b>Lost?</b> Press <b>Help</b> on any page. It lights up each part of the page and shows you how to do a job.</div>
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
    return HEAD.format(title=f'Guide {n}: {fun} | Elementary Math') + f"""
<body class="guide" style="--gc:{COL[n]}">
<header class="top"><a class="brand" href="index.html"><span class="logo">E</span><span><b>Elementary Math</b><small class="mono">Reference guides</small></span></a>
<nav>{nav}<a class="btn" href="{slug}.pdf" download>PDF</a><button class="btn" type="button" onclick="print()">Print</button><a class="btn" href="index.html">All guides</a></nav></header>
<main class="sheet">
<div class="hero"><span class="disc">{n}</span><div><p class="mono kick">Guide {n} · {html.escape(title)}</p><h1 class="serif">{html.escape(fun)}</h1><p class="sub">{sub}</p></div></div>
<div class="cols">{body}</div>
<p class="foot mono">Elementary Math · Guide {n} of {len(G)} · {DATE}</p>
</main>
<script src="../../lessons/player/fullscreen-link.js" defer></script>
<script src="../../lessons/player/sitefb.js" defer></script>
</body></html>"""

def index():
    cards = ''.join(f"""<li style="--gc:{COL[n]}"><a class="card" href="{slug}.html"><span class="disc">{n}</span><span><b class="serif">{html.escape(fun)}</b><small>{html.escape(title)}</small><em>{sub}</em></span></a><a class="pdf mono" href="{slug}.pdf" download>PDF</a></li>"""
                    for n, slug, fun, title, sub, _ in G)
    return HEAD.format(title='Reference guides | Elementary Math') + f"""
<body class="index">
<header class="top"><a class="brand" href="../../"><span class="logo">E</span><span><b>Elementary Math</b><small class="mono">Home</small></span></a>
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
