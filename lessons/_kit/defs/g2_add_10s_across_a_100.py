"""G2 · Add 10s across a 100.
Sources: WRM Y3 Autumn Block 2 Step 7 teaching slides, worksheet and answers, and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn for SPED/ELL: a 10s number track across a hundred, base 10 in a compact
Hundreds / Tens / Ones chart (the tens added in a dashed blue ring: 10 tens make 1 hundred), and empty number lines
with two jumps (to the next hundred, then the rest). Mental and number line work: no column method."""
import svg
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._yb15 import roomy, fr, frs, big, vis, w4, pvs, enl, track, halves, nl_tool, PV

W4, WARM = w4([
    dict(q=big("7 + 9 = {B}"), a="16", slide="7 + 9 = ___", strand="Add facts", when="fluency", calc=True),
    dict(q=f'Circle the part that is shaded.{vis(halves(1, 2, w=180, h=80))}{choices(["1 half", "1 quarter"])}', a="1 half",
         slide="Is 1 half or 1 quarter shaded?", strand="Fractions", when="last term"),
    dict(q=f'Write the time.{vis(svg.clock(9, 0, r=58))}<p class="frame">{BOX} o’clock</p>', a="9 o’clock",
         slide="Write the time. The long hand is on 12. The short hand is on 9.", strand="Time", when="last month"),
    dict(q=f'Count in 3s.{vis(track(["12", "15", "18", ""], w=70, h=60, fs=28))}', a="21", slide="Count in 3s: 12, 15, 18, ___", strand="Multiply", when="last week"),
])

TRACK = dict(w=70, h=54, fs=24)

L = dict(
    id="G2_Add_10s_across_a_100", warm_h=30, check_h=46,
    tools=["numberline", "pvchart", "rod", "flat", "partwhole"],
    grade="Grade 2",
    title="Add 10s across a 100",
    ican="I can add 10s across a 100. I jump past the next hundred first.",
    ccss="2.NBT.B.7",
    wrm="WRM Year 3 · Autumn Block 2 · Step 7",
    warm_domains=["Add facts", "Fractions", "Time", "Multiply"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=big("100 − 70 = {B}"), a="30", slide="100 − 70 = ___", calc=True),
        dict(q=f'Count in 10s.{vis(track(["280", "290", "", ""], w=74, h=62, fs=26))}', a="300, 310", slide="Count in 10s: 280, 290, ___, ___"),
        dict(q=f'Complete.{vis(svg.part_whole(50, [20, None], r=30))}', a="30", slide="50 is 20 and ___"),
    ],
    intro=dict(
        vocab=[("multiple", "100, 200, 300 are multiples of 100"), ("partition", "split a number: 60 = 30 + 30"), ("count on", "start at a number and keep going: 270, 280, 290")],
        svg=enl([270, 300, 330], jumps=[(270, 300, "+30"), (300, 330, "+30")], Wd=520),
        rule="Jump in tens to the next hundred, or just past it. Then add the rest of the tens. 10 tens make 1 hundred, so the hundreds digit changes too.",
        stem="I add ___ to get to ___. Then I add ___ more.",
    ),
    ido=[
        dict(wide=True, prompt="Count on 6 tens from 270.", svg=track(["270", "280", "290", "300", "310", "320", "330"], **TRACK),
             work=fr("270 + 60 = {B}"), a="270 + 60 = 330",
             notes="DO: Finger on 270. Count on 6 tens: 280, 290, 300, 310, 320, 330. Hold up a finger for each ten. SAY: “We went past 300. The hundreds digit changed from 2 to 3.” ASK: “Which digits changed?” (hundreds and tens)."),
        dict(wide=True, prompt="Jump past the next hundred. Work out 583 + 50.", svg=enl([583, 603, 633], jumps=[(583, 603, "+20"), (603, 633, "+30")], Wd=560),
             work=fr("583 + 50 = {B}"), a="50 = 20 + 30 · 583 + 20 = 603 · 603 + 30 = 633",
             notes="THINK ALOUD: “I want to jump past the hundred. 583 needs 2 tens to get past 600: 603. 50 is 20 and 30, so 30 is left. 603 + 30 = 633.” Point to the two jumps. ASK: “Why did I split 50 into 20 and 30?”"),
    ],
    wedo=[
        dict(prompt="Use base 10. Work out 380 + 50.", svg=roomy(pvs(3, 8, 0, kind="b", add=(0, 5, 0))), work=fr("= {B}"),
             a="13 tens = 1 hundred 3 tens · 380 + 50 = 430",
             notes="ASK: “How many tens now?” (8 + 5 = 13). SAY: “10 tens make 1 hundred. Swap 10 rods for 1 flat.” Count: 4 hundreds, 3 tens. “380 + 50 = 430. The hundreds changed too.”"),
        dict(prompt="How many tens from 250 to 300?", svg=track(["250", "260", "270", "280", "290", "300"], w=54, h=48, fs=20), work=fr("{B} tens"), a="5 tens (250 + 50 = 300)",
             notes="ASK: “How many tens from 250 to 300?” Count on: 260, 270, 280, 290, 300. 5 tens. SAY: “250 + 50 = 300. I know 5 + 5 = 10, so 50 + 50 = 100.”"),
        dict(prompt="Find the missing number. 465 + ___ = 525. Add the jumps.", svg=enl([465, 505, 525], jumps=[(465, 505, "+40"), (505, 525, "+20")], Wd=400),
             work=fr("= {B}"), a="+40 to 505 · +20 to 525 · 465 + 60 = 525",
             notes="SAY: “From 465, jump past 500: 4 tens to 505. Then 505 to 525 is 2 tens.” ASK: “How many tens altogether?” (6). Write 60. Check: 465 + 60 = 525."),
        dict(prompt="Amir says: “When I add 5 tens, only the tens digit changes.” 1. Find 271 + 50. 2. Is Amir always correct?",
             work=fr("= {B}") + choices(["Yes", "No"]), a="321 · No: the hundreds changed too",
             notes="ASK: “7 tens plus 5 tens?” (12 tens). SAY: “10 tens make 1 hundred. 321: the hundreds changed.” Then 712 + 50 = 762: only the tens. “Amir is sometimes correct.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Use base 10. Work out 261 + 50.", svg=roomy(pvs(2, 6, 1, kind="b", add=(0, 5, 0))), work=fr("= {B}"), a="11 tens · 311"),
        dict(stars=1, prompt="Count in 10s: 470, 480, 490. Circle the next number.", svg=track(["470", "480", "490", "?"], w=62, h=50, fs=22),
             work=choices(["491", "500", "4100"]), a="500"),
        dict(stars=1, prompt="Use the number line. Work out 560 + 90.", svg=enl([560, 600, 650], jumps=[(560, 600, "+40"), (600, 650, None)], boxes=[650], Wd=400),
             work="", a="+50 · 650"),
        dict(stars=2, prompt="Use the number line. Work out 384 + 60.", svg=enl([384, 404, 444], jumps=[(384, 404, None), (404, 444, None)], boxes=[404, 444], Wd=400),
             work="", a="+20 to 404 · +40 to 444 · 444"),
        dict(stars=2, prompt="Use the place value chart. Work out 452 + 70.", svg=roomy(pvs(4, 5, 2, add=(0, 7, 0))), work=fr("= {B}"), a="12 tens · 522"),
        dict(stars=2, prompt="610 + ___ = 700. Circle the missing number.", work=big("610 + ___ = 700") + choices(["9", "90", "100"]), a="90"),
        dict(stars=3, prompt="772 + ?0 = 812. Circle the missing digit.", work=big("772 + ?0 = 812") + choices(["3", "4", "5"]), a="4 (772 + 40 = 812)"),
        dict(stars=3, prompt="A tank has 175 liters of water. Ali pours in 40 liters. Then Sara pours in 50 liters. How many liters now? 1. Add 40. 2. Add 50.",
             work=fr("1. {B}") + fr("2. {B} liters"), a="215 · 215 + 50 = 265 liters"),
    ],
    exit=[
        dict(wide=True, prompt="Work out 376 + 50. Fill in the jumps and the numbers.", work=vis(enl([376, 406, 426], jumps=[(376, 406, None), (406, 426, None)], boxes=[406, 426], Wd=600)),
             a="+30 to 406 · +20 to 426 · 426"),
        dict(wide=True, prompt="1. Complete. 2. Circle the digits that changed.", work=fr("568 + 70 = {B}") + choices(["only the tens", "the tens and the hundreds"]),
             a="638 · the tens and the hundreds"),
    ],
)
L["student_intro"] = "In this lesson we will add 10s across a 100. We will jump past the next hundred first."

# ---------- Guide D (Y3 Aut B2 Step 7), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 7 · Add 10s across a 100"
L["guide_url"] = "https://drive.google.com/file/d/1dkJPxm3XCGeXgXKjQbk5dxkH7QKumy2s/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Adding tens can cross a hundred, so the hundreds digit changes too; jump to the next hundred (or just past it) first, then add the rest: “I add ___ to get to ___. Then I add ___ more.”</p>
<div class="dnm"><b>Do not miss:</b> 10 tens make 1 hundred. Partition the tens so the first jump lands just past the hundred (60 = 30 + 30: 270 to 300 to 330). Keep the ones (278 + 60 = 338).</div>
<h4>Key model</h4><p>A number line with two jumps, backed by base 10 (10 rods swap for 1 flat).</p>
<h4>Avoid</h4><p>The column method. Thinking “adding tens only changes the tens”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add facts, fractions, time, multiply.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Bonds to 100 in tens: 70 + 30.</li><li>Count in 10s past a hundred: 290, 300, 310.</li><li>Partition a multiple of 10: 50 = 20 + 30.</li></ul>
<div class="dnm"><b>Gate:</b> if bonds to 100 are not automatic, students cannot see the jump to the next hundred. Run the instructional assistant pre-teach first (bonds to 10, then bonds to 100 with base 10).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>multiple</b> = 100, 200, 300 are multiples of 100</li><li><b>partition</b> = split a number: 60 = 30 + 30</li><li><b>count on</b> = start at a number and keep going</li></ul>
<h4>Teacher words</h4><ul><li>“What is the next hundred after 270?”</li><li>“How many tens get us there? How many are left?”</li><li>“What changed: just the tens, or the hundreds too?”</li></ul>
<h4>Routine</h4><p>Read it, model the two jumps, say the stem, solve it, say what changed. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count on in 10s past a hundred on a track (270 to 330).</li><li>Find the next hundred.</li><li>Partition the tens so the first jump crosses it (50 = 20 + 30).</li><li>Jump, then add the rest.</li><li>Say which digits changed.</li></ol>
<h4>Watch for</h4><ul><li><b>Stops at the hundred (270 + 60 = 300):</b> “How many tens are still to add?”</li><li><b>Hundreds digit not changed (330 written as 230):</b> “10 tens make 1 hundred.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the first jump (“+ 20 to 603”), partner B says the rest (“+ 30 to 633”). Swap.</p>
<h4>Watch for</h4><ul><li><b>Wrong split (50 = 10 + 40 from 583):</b> “What must the first jump be to get past 600?”</li><li><b>Agrees with Amir:</b> “Check 271 + 50. Did the hundreds change?”</li></ul>
<h4>If stuck</h4><p>Give the first jump (270 + 30 = 300), then ask “How many tens are left?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and blank number lines on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: jump to the next hundred, then add the rest, on a number line. Leave the ★★★ missing digit and tank problems until one method is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>376 + 50: + 30 to 406, + 20 to 426. Shows: bridges the hundred on a line.</li><li>568 + 70 = 638; the tens and the hundreds changed. Shows: knows the hundreds digit changes too.</li></ul>
<h4>Show call</h4><p>Show Amir's claim. “Always, sometimes or never true? Prove it with 271 + 50 and 712 + 50.” (Sometimes: 321, 762.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The next hundred is ___.” “I add ___ to get to ___. Then I add ___ more.” “10 tens make 1 hundred, so the hundreds digit changes.”</p><h4>Support</h4><p>Base 10, a 10s track and blank number lines on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Help: make 10 (9 + 1 + 6); fold a paper strip; a clock to move the hands; count in 3s on fingers.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: multiple, partition, count on.",
    point="Adding tens can go past a hundred. 10 tens make 1 hundred, so the hundreds digit changes too.",
    say="“What is the next hundred? How many tens to get there?”",
    ell="Pre-teach 3 words only. Point to 100, 200, 300 on a line: “multiples of 100”. Split a rod pile in two: “partition”.",
    student="“I add ___ to get to ___. Then I add ___ more.” Rehearse: choral, partner, on your own.",
    tier2="Model before procedure: count rods past 10 tens and swap them for a flat. Keep a 10s track on the board all lesson.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find 100 − 70. It is the bond to 100.", steps=["I know 7 + 3 = 10.", "So 70 + 30 = 100.", "100 − 70 = 30. Write 30."],
        tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[70, 100, "+30"]]}],
        point="Bonds to 100 in tens come from bonds to 10.", say="“7 + what makes 10? So 70 + what makes 100?”",
        ell="Frame: “70 and ___ make 100.”", tier2="Use 10 rods: 7 rods and 3 more make 10 rods, 1 hundred.",
        watch="Writing 3. Response: “3 tens. Write 30.”",
        stuck="Gate: if bonds to 100 are not automatic, run the instructional assistant pre-teach first."),
    _gd(intro="In this problem we count in 10s past 300.", steps=["Read 280, 290.", "10 more: 300.", "10 more: 310."],
        tools=[{"k": "numbertrack", "from": 270, "to": 320, "hide": [300, 310]}, {"k": "numberline", "from": 270, "to": 320, "step": 10, "labels": [280, 290]}],
        point="Count in 10s across a hundred.", say="“What comes after 290?”",
        ell="Frame: “10 more than 290 is ___.”", tier2="Count rods aloud: 28 tens, 29 tens, 30 tens.",
        watch="Writing 2,100 or 200. Response: “290 and 10 more. 29 tens and 1 ten is 30 tens: 300.”"),
    _gd(intro="In this problem we partition 50.", steps=["The whole is 50. One part is 20.", "50 − 20 = 30.", "Write 30."],
        tools=[{"k": "partwhole", "whole": 50, "parts": [20, "?"]}],
        point="Partition a multiple of 10 into two parts.", say="“50 is 20 and what?”",
        ell="Frame: “50 is 20 and ___.”", tier2="5 rods: move 2 rods away, count the rest.",
        watch="Writing 70 (adds). Response: “The whole is 50. The parts are smaller.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we count on 6 tens from 270.",
        steps=["Finger on 270.", "Count on 6 tens: 280, 290, 300, 310, 320, 330.", "Write 330.", "Say: “We went past 300. The hundreds digit changed.”"],
        tools=[{"k": "numbertrack", "from": 270, "to": 330}, nl_tool(270, 330, [(270, 280), (280, 290), (290, 300), (300, 310), (310, 320), (320, 330)])],
        point="Adding tens can cross a hundred, so the hundreds digit changes too.", say="“We passed 300. Which digits changed?”",
        student="“270 + 60 = 330. The hundreds and the tens changed.”",
        ell="Hold up a finger for each ten. Frame: “After 290 comes ___.”",
        tier2="Count rods aloud. At 300, swap 10 rods for a flat.",
        watch="Stopping at 300. Response: “That is 3 tens. We add 6 tens. Keep counting.”"),
    _gd(intro="In this problem we jump past the next hundred to work out 583 + 50.",
        steps=["The next hundred is 600.", "Partition 50: 20 and 30.", "Jump + 20: 603.", "Jump + 30: 633."],
        tools=[nl_tool(580, 640, [(583, 603), (603, 633)], labels=[583, 603, 633]), {"k": "partwhole", "whole": 50, "parts": [20, 30]}],
        point="Partition the tens so the first jump goes just past the hundred.", say="“How many tens to get past 600? How many are left?”",
        student="“I add 20 to get to 603. Then I add 30 more.”",
        ell="Point to 600 on the line. Frame: “The next hundred is ___.”",
        tier2="Give the first jump (+ 20). Ask only “How many are left?”",
        watch="Splitting 50 as 10 + 40 (lands on 593). Response: “Did we get past 600? We need 2 tens.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we add 5 tens to 380 with base 10.",
        steps=["8 tens plus 5 tens is 13 tens.", "10 tens make 1 hundred: swap 10 rods for 1 flat.", "Now 4 hundreds and 3 tens.", "Write 430."],
        tools=[PV(380), nl_tool(380, 430, [(380, 400), (400, 430)])],
        point="10 tens make 1 hundred, so the hundreds digit changes.", say="“Do ten tens make a hundred? Show me.”",
        student="“13 tens is 1 hundred and 3 tens. 380 + 50 = 430.”",
        ell="Frame: “10 tens make ___ hundred.” Act out the swap.",
        tier2="Students swap 10 real rods for a flat.",
        watch="Writing 3130 or 330. Response: “13 tens: swap 10 tens for 1 hundred.”"),
    _gd(intro="In this problem we find how many tens from 250 to 300.",
        steps=["Count on in tens from 250: 260, 270, 280, 290, 300.", "Count the tens: 5.", "Write 5 in the box: 5 tens."],
        tools=[nl_tool(250, 300, [(250, 260), (260, 270), (270, 280), (280, 290), (290, 300)])],
        point="Bonds to the next hundred: 5 tens and 5 tens make 10 tens.", say="“How many tens from 250 to 300?”",
        student="“250 + 50 = 300.”",
        ell="Frame: “From 250 to 300 is ___ tens.”", tier2="Fingers: one for each ten counted.",
        watch="Writing 50 in the tens box. Response: “Count the jumps. 5 jumps of 10 is 5 tens. Write 5.”"),
    _gd(intro="In this problem we find the missing number with two jumps.",
        steps=["From 465, get past 500: + 40 to 505.", "From 505 to 525: + 20.", "Add the jumps: 40 + 20 = 60.", "Write 60."],
        tools=[nl_tool(460, 530, [(465, 505), (505, 525)], labels=[465, 505, 525])],
        point="Two jumps: to just past the hundred, then the rest.", say="“How many to get past 500? Then how many more?”",
        student="“I add 40 to get to 505. Then I add 20 more. 60.”",
        ell="Frame: “I add ___ to get to ___.” Point to each jump.",
        tier2="Count on in tens on the line with a finger.",
        watch="Writing 40 (forgets the second jump). Response: “We are at 505. Is that 525?”"),
    _gd(intro="In this problem we test Amir's idea with 271 + 50.",
        steps=["7 tens plus 5 tens is 12 tens.", "10 tens make 1 hundred: 3 hundreds, 2 tens.", "Write 321.", "The hundreds changed. Circle No."],
        tools=[PV(271), nl_tool(270, 330, [(271, 301), (301, 321)], labels=[271, 301, 321])],
        point="Adding tens sometimes crosses a hundred; then the hundreds change too.", say="“Did only the tens change? Prove it.”",
        student="“No. 271 + 50 = 321. The hundreds changed too.”",
        ell="Frame: “Amir is not always correct because ___.”",
        tier2="Build 271 and add 5 ten counters. Swap 10 tens.",
        watch="Writing 221 (keeps the 2 hundreds). Response: “12 tens. Swap 10 tens for 1 hundred.”",
        reveals="Sees that the hundreds digit can change."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we add 5 tens to 261 with base 10.",
        steps=["6 tens plus 5 tens is 11 tens.", "Swap 10 tens for 1 hundred.", "3 hundreds, 1 ten, 1 one.", "Write 311."],
        tools=[PV(261), nl_tool(260, 320, [(261, 301), (301, 311)], labels=[261, 301, 311])],
        point="11 tens is 1 hundred and 1 ten, so the hundreds digit changes.", tell="“Count the tens. 10 or more? Swap for a hundred.”",
        ell="Frame: “10 tens make ___ hundred.”", tier2="Swap 10 real rods for a flat.",
        watch="Writing 2111 or 211. Response: “11 tens: 1 hundred and 1 ten.”"),
    _gd(intro="In this problem we count in 10s past 500.",
        steps=["Read 470, 480, 490.", "10 more than 490.", "49 tens and 1 ten is 50 tens: 500.", "Circle 500."],
        tools=[{"k": "numbertrack", "from": 470, "to": 510, "hide": [500]}],
        point="Count in 10s across a hundred: after 490 comes 500.", tell="“Add 1 ten, not 1 one.”",
        ell="Frame: “10 more than 490 is ___.”", tier2="Count with base 10 rods; swap 10 rods at 500.",
        watch="Circling 491 (adds 1) or 4100. Response: “Count in 10s: 490, then a new hundred.”"),
    _gd(intro="In this problem we jump past 600 to work out 560 + 90.",
        steps=["The first jump is + 40: 560 to 600.", "90 is 40 and 50.", "Jump + 50: 650.", "Write 650."],
        tools=[nl_tool(560, 660, [(560, 600), (600, 650)])],
        point="Partition 90 so the first jump lands on 600.", tell="“The first jump gets to the hundred. How much is left?”",
        ell="Frame: “I add 40 to get to 600. Then I add ___ more.”", tier2="Part-whole: 90 = 40 + ___.",
        watch="Writing 600 (stops). Response: “We added 40. 50 more to go.”"),
    _gd(intro="In this problem we jump past 400 to work out 384 + 60.",
        steps=["384 needs 2 tens to get past 400: 404.", "60 is 20 and 40.", "Jump + 40: 444.", "Write 444."],
        tools=[nl_tool(380, 450, [(384, 404), (404, 444)], labels=[384, 404, 444])],
        point="★★ With ones, jump to the number just past the hundred (404), then the rest.", tell="“Keep the 4 ones in every number.”",
        ell="Frame: “I add ___ to get to ___. Then I add ___ more.”", tier2="Give the first jump + 20.",
        watch="Writing 440 (drops the ones). Response: “384 has 4 ones. Where did they go?”",
        reveals="Bridges with ones."),
    _gd(intro="In this problem we add 7 tens to 452.",
        steps=["5 tens plus 7 tens is 12 tens.", "Swap 10 tens for 1 hundred.", "5 hundreds, 2 tens, 2 ones.", "Write 522."],
        tools=[PV(452), nl_tool(450, 530, [(452, 502), (502, 522)], labels=[452, 502, 522])],
        point="★★ The tens make 10 or more, so the hundreds digit goes up by 1.", tell="“Did the tens make 10 or more? Then the hundreds go up.”",
        ell="Frame: “___ tens is 1 hundred and ___ tens.”", tier2="Use a number line: jump to the next hundred first.",
        watch="Writing 422 (hundreds not changed). Response: “12 tens. Swap 10 tens for 1 hundred.”",
        reveals="Exchanges tens for a hundred mentally."),
    _gd(intro="In this problem we find how many tens from 610 to 700.",
        steps=["1 ten and how many tens make 10 tens? 9.", "9 tens is 90.", "Check: 610 + 90 = 700. Circle 90."],
        tools=[nl_tool(610, 700, [(610, 700)])],
        point="★★ Bond to the next hundred: 1 ten and 9 tens make 10 tens.", tell="“How many tens to the next hundred? Use your bonds to 10.”",
        ell="Frame: “From 610 to 700 is ___ tens.”", tier2="I know 1 + 9 = 10, so 10 + 90 = 100.",
        watch="Circling 9 or 100. Response: “9 tens is 90. Check: 610 + 90.”"),
    _gd(intro="In this problem we find a missing digit.",
        steps=["Try each choice: 772 + 30 = 802.", "772 + 40 = 812. That is it.", "Circle 4."],
        tools=[nl_tool(770, 820, [(772, 802), (802, 812)], labels=[772, 802, 812])],
        point="★★★ Test each choice by adding the tens.", tell="“Try each digit. Which one makes 812?”",
        ell="Frame: “772 + ___0 = 812.”", tier2="Count on in tens from 772 on a line.",
        watch="Circling 3 or 5. Response: “Check it: add the tens and look.”",
        reveals="Reasons about tens across a hundred. Skip if overloaded."),
    _gd(intro="In this problem we solve a water story in 2 steps.",
        steps=["Step 1: Ali pours 40. 175 + 40 = 215. Write 215.", "Step 2: Sara pours 50. 215 + 50 = 265.", "Write 265 liters."],
        tools=[nl_tool(170, 270, [(175, 215), (215, 265)], labels=[175, 215, 265])],
        point="★★★ Add tens twice; the first crosses 200.", tell="“Pours in means add. Do step 1 first.”",
        ell="Pre-teach “pours in” (add water) and “liters”. Frame: “The tank has ___ liters.”", tier2="Number line: jump + 40, then + 50.",
        watch="175 + 40 = 115 or 255. Response: “7 tens plus 4 tens is 11 tens: 1 hundred and 1 ten.”",
        reveals="Applies tens across a hundred. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we jump past 400 to work out 376 + 50.",
        steps=["376 needs 3 tens to get past 400: 406.", "50 is 30 and 20.", "Jump + 20: 426."],
        tools=[nl_tool(370, 430, [(376, 406), (406, 426)], labels=[376, 406, 426])],
        point="Bridge the hundred on a line.", ell="Read it aloud. Frame: “I add ___ to get to ___.”",
        tier2="Allow base 10 or a 10s track.", watch="Writing 326 or 420. Response: “Did the hundreds change? Where are the 6 ones?”",
        reveals="Can bridge the next hundred on a line."),
    _gd(intro="In this problem we add 70 and say which digits changed.",
        steps=["6 tens plus 7 tens is 13 tens.", "1 hundred and 3 tens: 638.", "Circle the tens and the hundreds."],
        tools=[PV(568)],
        point="Adding tens across a hundred changes the hundreds digit too.", ell="Point to each place and say its name.",
        tier2="Allow base 10.", watch="Circling only the tens. Response: “Compare 568 and 638. Is the 5 still there?”",
        reveals="Knows the hundreds digit changes too."),
]): p["guide"] = g


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; wording and tools for each warm-up box
from defs._g2gap import S, close_gaps, PV, BUN, NLJ, TRK, PWT, TF, CLK, FBAR, HUND  # noqa: E402

close_gaps(L, {
    "prereq": [
        S(["Lay out 10 rods: that is 100.", "Take away 7 rods. Count what is left: 3 rods, 30."], ["Draw a bar of 10 tens.", "Cross out 7 tens. 3 tens are left."],
          "“7 and 3 make 10, so 70 and 30 make 100.”", [NLJ(0, 100, 10, [[70, 100, "+30"]]), BUN(100)]),
        S(["Put out 28 rods. Add 1 rod at a time: 29, 30 tens.", "Swap 10 rods for 1 flat at 300."], ["Draw a 10s track 280 to 310.", "Write each new number in the next box."],
          "“10 more each time. After 290 comes 300.”", [TRK(270, 320, [300, 310])]),
        S(["Hold 5 rods. Move 2 rods to one side.", "Count the other side: 3 rods, 30."], ["Draw a part-whole: 50 at the top, 20 in one part.", "Draw rods: 5 rods, cross out 2."],
          "“The parts make the whole. 20 and 30 make 50.”", [PWT(50, [20, "?"]), BUN(50)]),
    ],
    "ido": [
        S(["Build 270: 2 flats, 7 rods.", "Add 6 rods, one at a time. At 10 rods, swap them for a flat.", "Now 3 flats, 3 rods: 330."], ["Draw a 10s track from 270.", "Jump 6 times: 280 ... 330. Ring 300."],
          "“We passed 300. The hundreds changed too.”", [PV(270), TRK(270, 330)]),
        S(["Build 583 with base 10.", "Add 2 rods: 10 rods, swap for a flat: 603.", "Add 3 more rods: 633."], ["Draw an empty line: 583, 600, 633.", "Jump +20 just past 600, then +30."],
          "“Get past the hundred first. Then add the rest.”", [PV(583), NLJ(580, 640, 10, [[583, 603, "+20"], [603, 633, "+30"]], labels=[583, 603, 633])]),
    ],
    "wedo": [
        S(["Build 380: 3 flats, 8 rods. Add 5 rods.", "13 rods: swap 10 rods for 1 flat.", "4 flats, 3 rods: 430."], ["Draw the H T O chart.", "Ring 10 tens and draw an arrow to the hundreds."],
          "“10 tens make 1 hundred.”", [PV(380), NLJ(380, 430, 10, [[380, 400, "+20"], [400, 430, "+30"]])]),
        S(["Put out 25 rods. Add rods until you have 30 rods (3 hundreds).", "Count the rods you added: 5."], ["Draw a 10s track 250 to 300.", "Count the jumps: 5 tens."],
          "“5 tens and 5 tens make 10 tens.”", [NLJ(250, 300, 10, [[250, 260, ""], [260, 270, ""], [270, 280, ""], [280, 290, ""], [290, 300, ""]])]),
        S(["Build 465. Add rods until you reach 525.", "Count the rods you added: 6 rods, 60."], ["Draw a line: 465, 505, 525.", "Jump +40, then +20. Add the jumps."],
          "“The jumps together are the missing number.”", [NLJ(460, 530, 10, [[465, 505, "+40"], [505, 525, "+20"]], labels=[465, 505, 525])]),
        S(["Build 271. Add 5 rods: 12 rods.", "Swap 10 rods for a flat: 321. The flats changed."], ["Draw 271 + 50 on a line: past 300.", "Ring the hundreds digit: 2 became 3."],
          "“Did the hundreds change? Then Amir is not always right.”", [PV(271), NLJ(270, 330, 10, [[271, 301, "+30"], [301, 321, "+20"]], labels=[271, 301, 321])]),
    ],
    "youdo": [
        S(["Build 261. Add 5 rods: 11 rods.", "Swap 10 rods for 1 flat: 311."], ["Draw the H T O chart with 261.", "Draw 5 more tens. Ring 10 tens."],
          "“11 tens is 1 hundred and 1 ten.”", [PV(261), NLJ(260, 320, 10, [[261, 301, "+40"], [301, 311, "+10"]], labels=[261, 301, 311])]),
        S(["Build 490: 4 flats, 9 rods. Add 1 rod.", "10 rods: swap for a flat: 500."], ["Draw the track 470, 480, 490.", "Jump 1 ten to the next box."],
          "“10 more than 490. 49 tens and 1 ten is 50 tens.”", [TRK(470, 510, [500])]),
        S(["Build 560. Add 4 rods: swap 10 for a flat: 600.", "Add 5 more rods: 650."], ["Draw the line 560 to 600 to 650.", "Write +40 and +50 over the jumps."],
          "“90 is 40 and 50.”", [PV(560), NLJ(560, 660, 10, [[560, 600, "+40"], [600, 650, "+50"]])]),
        S(["Build 384. Add 2 rods: 404.", "Add 4 more rods: 444."], ["Draw the line 384, 404, 444.", "Jump +20, then +40."],
          "“Keep the 4 ones. 60 is 20 and 40.”", [PV(384), NLJ(380, 450, 10, [[384, 404, "+20"], [404, 444, "+40"]], labels=[384, 404, 444])]),
        S(["Build 452 on the chart. Add 7 tens: 12 tens.", "Swap 10 tens for 1 hundred: 522."], ["Draw counters in the T column: 5 + 7.", "Ring 10. Draw an arrow to H."],
          "“12 tens: the hundreds go up by 1.”", [PV(452), NLJ(450, 530, 10, [[452, 502, "+50"], [502, 522, "+20"]], labels=[452, 502, 522])]),
        S(["Build 610: 6 flats, 1 rod.", "Add rods until 7 flats. Count them: 9 rods, 90."], ["Draw a line 610 to 700.", "Count the tens: 9."],
          "“1 ten and 9 tens make 10 tens.”", [PV(610), NLJ(610, 700, 10, [[610, 700, "+90"]])]),
        S(["Build 772. Add rods one at a time.", "Stop at 812. Count the rods: 4."], ["Draw a line 772 to 812.", "Jump in tens: 782, 792, 802, 812."],
          "“Try it. Which digit lands on 812?”", [PV(772), NLJ(770, 820, 10, [[772, 802, "+30"], [802, 812, "+10"]], labels=[772, 802, 812])]),
        S(["Build 175. Add 4 rods: 215.", "Add 5 more rods: 265."], ["Draw a line 175, 215, 265.", "Jump +40, then +50."],
          "“Pours in means add. One step at a time.”", [PV(175), NLJ(170, 270, 10, [[175, 215, "+40"], [215, 265, "+50"]], labels=[175, 215, 265])]),
    ],
    "exit": [
        S(["Build 376. Add 3 rods: 406.", "Add 2 more rods: 426."], ["Draw a line 376, 406, 426.", "Jump +30, then +20."],
          "“Get past 400 first.”", [PV(376), NLJ(370, 430, 10, [[376, 406, "+30"], [406, 426, "+20"]], labels=[376, 406, 426])]),
        S(["Build 568. Add 7 rods: 13 rods.", "Swap 10 rods for a flat: 638."], ["Write 568 and 638 one under the other.", "Ring the digits that changed."],
          "“Which digits are new?”", [PV(568)]),
    ],
}, [
    dict(intro="In this box we add 7 + 9.", steps=["Start at 9.", "Take 1 from 7 to make 10.", "10 + 6 = 16."],
         point="Make 10 first: 9 + 1 = 10, then 6 more is 16.", ell="Frame: “7 + 9 = ___.”", tier2="Use 2 ten frames.",
         watch="Writing 15. Response: “Count on from 9 on fingers.”", tools=[TF(9, 7)],
         support=S(["Put 9 counters in one ten frame, 7 in another.", "Move 1 counter to fill the frame: 10 and 6."], ["Draw 2 ten frames. Move 1 dot over."],
                   "“9 and 1 make 10. 10 and 6 is 16.”", [TF(9, 7)])),
    dict(intro="In this box we name the shaded part.", steps=["Count the equal parts: 2.", "1 part is shaded.", "Circle 1 half."],
         point="2 equal parts are halves.", ell="Frame: “1 of 2 equal parts is 1 half.”", tier2="Fold a paper strip in 2.",
         watch="Circling 1 quarter. Response: “How many equal parts? 2 parts are halves.”", tools=[FBAR(2, 1)],
         support=S(["Fold a paper strip in half. Color 1 part."], ["Draw a bar. Split it in 2. Shade 1."], "“2 equal parts: halves.”", [FBAR(2, 1)])),
    dict(intro="In this box we read an o'clock time.", steps=["The long hand is on 12: o'clock.", "The short hand is on 9.", "Write 9 o'clock."],
         point="The short hand tells the hour. The long hand on 12 means o'clock.", ell="Frame: “It is ___ o'clock.”", tier2="Move the hands on a clock.",
         watch="Writing 12 o'clock. Response: “Which hand is short? Read that one.”", tools=[CLK("9:00")],
         support=S(["Set a clock: long hand on 12, short hand on 9."], ["Draw a clock. Color the short hand."], "“Short hand: the hour.”", [CLK("9:00")])),
    dict(intro="In this box we count in 3s.", steps=["12, 15, 18.", "3 more than 18.", "Write 21."],
         point="Each number is 3 more.", ell="Frame: “3 more than 18 is ___.”", tier2="Count on 3 on fingers from 18.",
         watch="Writing 19 (counts 1). Response: “Count in 3s: 3 jumps.”", tools=[NLJ(12, 21, 1, [[12, 15, "+3"], [15, 18, "+3"], [18, 21, "+3"]])],
         support=S(["Make towers of 3 cubes: 4, 5, 6, 7 towers.", "Count: 12, 15, 18, 21."], ["Draw a number line. Jump 3 each time."],
                   "“Add 3 each time.”", [HUND([3, 6, 9, 12, 15, 18, 21])])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Base-ten blocks first (10 rods become a flat across the hundred), then the place value chart, then the number line jumping to the next hundred.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 9, "count2": 7, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [7, 9], "answer": 16}, {"k": "rekenrek", "beads": 20, "show": 16}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractioncircles", "den": 2, "shaded": 1}],
        [{"k": "clock", "time": "9:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [9]}],
        [{"k": "numberline", "from": 12, "to": 21, "step": 1, "labels": "all", "jumps": [[12, 15, "+3"], [15, 18, "+3"], [18, 21, "+3"]]}, {"k": "hundred", "shade": [3, 6, 9, 12, 15, 18, 21]}, {"k": "base10", "a": 12, "b": 9, "op": "+"}],
    ],
    "prereq": [
        [{"k": "base10", "a": 100, "b": 70, "op": "-"}, {"k": "pvchart", "digits": 70}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[70, 100, "+30"]]}],
        [{"k": "numberline", "from": 270, "to": 320, "step": 10, "labels": [280, 290]}, {"k": "numbertrack", "from": 270, "to": 320, "hide": [300, 310]}],
        [{"k": "base10", "a": 50, "op": "show"}, {"k": "pvchart", "digits": 50}, {"k": "partwhole", "whole": 50, "parts": [20, "?"]}],
    ],
    "ido": [
        [{"k": "base10", "a": 270, "b": 60, "op": "+"}, {"k": "pvchart", "digits": 270}, {"k": "numberline", "from": 270, "to": 330, "step": 10, "labels": [270, 280, 290, 300, 310, 320, 330], "jumps": [[270, 280, "+10"], [280, 290, "+10"], [290, 300, "+10"], [300, 310, "+10"], [310, 320, "+10"], [320, 330, "+10"]]}],
        [{"k": "numberline", "from": 580, "to": 640, "step": 10, "labels": [583, 603, 633], "jumps": [[583, 603, "+20"], [603, 633, "+30"]]}, {"k": "base10", "a": 583, "b": 50, "op": "+"}, {"k": "pvchart", "digits": 583}],
    ],
    "wedo": [
        [{"k": "base10", "a": 380, "b": 50, "op": "+"}, {"k": "pvchart", "digits": 380, "show": "hidden"}, {"k": "numberline", "from": 380, "to": 430, "step": 10, "labels": [380, 400, 430], "jumps": [[380, 400, "+20"], [400, 430, "+30"]]}],
        [{"k": "base10", "a": 250, "b": 50, "op": "+"}, {"k": "pvchart", "digits": 250}, {"k": "numberline", "from": 250, "to": 300, "step": 10, "labels": [250, 260, 270, 280, 290, 300], "jumps": [[250, 260, "+10"], [260, 270, "+10"], [270, 280, "+10"], [280, 290, "+10"], [290, 300, "+10"]]}],
        [{"k": "numberline", "from": 460, "to": 530, "step": 10, "labels": [465, 505, 525], "jumps": [[465, 505, "+40"], [505, 525, "+20"]]}, {"k": "base10", "a": 465, "b": 60, "op": "+"}, {"k": "pvchart", "digits": 465}],
        [{"k": "base10", "a": 271, "b": 50, "op": "+"}, {"k": "pvchart", "digits": 271, "show": "hidden"}, {"k": "numberline", "from": 270, "to": 330, "step": 10, "labels": [271, 301, 321], "jumps": [[271, 301, "+30"], [301, 321, "+20"]]}],
    ],
    "youdo": [
        [{"k": "base10", "a": 261, "b": 50, "op": "+"}, {"k": "pvchart", "digits": 261, "show": "hidden"}, {"k": "numberline", "from": 260, "to": 320, "step": 10, "labels": [261, 301, 311], "jumps": [[261, 301, "+40"], [301, 311, "+10"]]}],
        [{"k": "numberline", "from": 470, "to": 510, "step": 1, "labels": "all", "marks": [500]}, {"k": "numbertrack", "from": 470, "to": 510, "hide": [500]}],
        [{"k": "numberline", "from": 560, "to": 660, "step": 10, "labels": [560, 600, 650, 660], "jumps": [[560, 600, "+40"], [600, 650, "+50"]]}, {"k": "base10", "a": 560, "b": 90, "op": "+"}, {"k": "pvchart", "digits": 560}],
        [{"k": "numberline", "from": 380, "to": 450, "step": 10, "labels": [384, 404, 444], "jumps": [[384, 404, "+20"], [404, 444, "+40"]]}, {"k": "base10", "a": 384, "b": 60, "op": "+"}, {"k": "pvchart", "digits": 384}],
        [{"k": "pvchart", "digits": 452, "show": "hidden"}, {"k": "base10", "a": 452, "b": 70, "op": "+"}, {"k": "numberline", "from": 450, "to": 530, "step": 10, "labels": [452, 502, 522], "jumps": [[452, 502, "+50"], [502, 522, "+20"]]}],
        [{"k": "base10", "a": 610, "b": 90, "op": "+"}, {"k": "pvchart", "digits": 610}, {"k": "numberline", "from": 610, "to": 700, "step": 10, "labels": [610, 700], "jumps": [[610, 700, "+90"]]}],
        [{"k": "base10", "a": 772, "b": 40, "op": "+"}, {"k": "pvchart", "digits": 772}, {"k": "numberline", "from": 770, "to": 820, "step": 10, "labels": [772, 802, 812], "jumps": [[772, 802, "+30"], [802, 812, "+10"]]}],
        [{"k": "base10", "a": 175, "b": 90, "op": "+"}, {"k": "pvchart", "digits": 175}, {"k": "numberline", "from": 170, "to": 270, "step": 10, "labels": [175, 215, 265], "jumps": [[175, 215, "+40"], [215, 265, "+50"]]}],
    ],
    "exit": [
        [{"k": "numberline", "from": 370, "to": 430, "step": 10, "labels": [376, 406, 426], "jumps": [[376, 406, "+30"], [406, 426, "+20"]]}, {"k": "base10", "a": 376, "b": 50, "op": "+"}, {"k": "pvchart", "digits": 376}],
        [{"k": "base10", "a": 568, "op": "show"}, {"k": "pvchart", "digits": 568, "show": "hidden"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 9, "count2": 7, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [7, 9], "answer": 16}),
        ([{"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1, "line": True}, {"k": "fractioncircles", "den": 2, "shaded": 1}], {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "clock", "time": "9:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [9]}),
        ([{"k": "base10", "a": 12, "b": 9, "op": "+"}, {"k": "bundles", "tens": 1, "ones": 2}], {"k": "numberline", "from": 12, "to": 21, "step": 1, "labels": "all", "jumps": [[12, 15, "+3"], [15, 18, "+3"], [18, 21, "+3"]]}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 100, "b": 70, "op": "-"}, {"k": "pvchart", "digits": 100}], {"k": "bundles", "tens": 10, "ones": 0}),
        ({"k": "numbertrack", "from": 270, "to": 320, "hide": [300, 310]}, {"k": "numberline", "from": 270, "to": 320, "step": 10, "labels": [280, 290]}),
        ([{"k": "base10", "a": 50, "op": "show"}, {"k": "bundles", "tens": 5, "ones": 0}], {"k": "partwhole", "whole": 50, "parts": [20, "?"]}),
    ],
    "ido": [
        ([{"k": "base10", "a": 270, "b": 60, "op": "+"}, {"k": "pvchart", "digits": 270}], {"k": "numbertrack", "from": 270, "to": 330}),
        ([{"k": "base10", "a": 583, "b": 50, "op": "+"}, {"k": "pvchart", "digits": 583}], {"k": "numberline", "from": 580, "to": 640, "step": 10, "labels": [583, 603, 633], "jumps": [[583, 603, "+20"], [603, 633, "+30"]]}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 380, "b": 50, "op": "+"}, {"k": "pvchart", "digits": 380}], {"k": "pvchart", "digits": 380, "show": "hidden"}),
        ([{"k": "base10", "a": 250, "b": 50, "op": "+"}, {"k": "pvchart", "digits": 250}], {"k": "numberline", "from": 250, "to": 300, "step": 10, "labels": [250, 260, 270, 280, 290, 300], "jumps": [[250, 260, "+10"], [260, 270, "+10"], [270, 280, "+10"], [280, 290, "+10"], [290, 300, "+10"]]}),
        ([{"k": "base10", "a": 465, "b": 60, "op": "+"}, {"k": "pvchart", "digits": 465}], {"k": "numberline", "from": 460, "to": 530, "step": 10, "labels": [465, 505, 525], "jumps": [[465, 505, "+40"], [505, 525, "+20"]]}),
        ([{"k": "base10", "a": 271, "b": 50, "op": "+"}, {"k": "pvchart", "digits": 271}], {"k": "numberline", "from": 270, "to": 330, "step": 10, "labels": [271, 301, 321], "jumps": [[271, 301, "+30"], [301, 321, "+20"]]}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 261, "b": 50, "op": "+"}, {"k": "pvchart", "digits": 261}], {"k": "pvchart", "digits": 261, "show": "hidden"}),
        ({"k": "numbertrack", "from": 470, "to": 510, "hide": [500]}, {"k": "numberline", "from": 470, "to": 510, "step": 1, "labels": "all", "marks": [500]}),
        ([{"k": "base10", "a": 560, "b": 90, "op": "+"}, {"k": "pvchart", "digits": 560}], {"k": "numberline", "from": 560, "to": 660, "step": 10, "labels": [560, 600, 650, 660], "jumps": [[560, 600, "+40"], [600, 650, "+50"]]}),
        ([{"k": "base10", "a": 384, "b": 60, "op": "+"}, {"k": "pvchart", "digits": 384}], {"k": "numberline", "from": 380, "to": 450, "step": 10, "labels": [384, 404, 444], "jumps": [[384, 404, "+20"], [404, 444, "+40"]]}),
        ([{"k": "base10", "a": 452, "b": 70, "op": "+"}, {"k": "pvchart", "digits": 452}], {"k": "pvchart", "digits": 452, "show": "hidden"}),
        ([{"k": "base10", "a": 610, "b": 90, "op": "+"}, {"k": "pvchart", "digits": 610}], {"k": "numberline", "from": 610, "to": 700, "step": 10, "labels": [610, 700], "jumps": [[610, 700, "+90"]]}),
        ([{"k": "base10", "a": 772, "b": 40, "op": "+"}, {"k": "pvchart", "digits": 772}], {"k": "numberline", "from": 770, "to": 820, "step": 10, "labels": [772, 802, 812], "jumps": [[772, 802, "+30"], [802, 812, "+10"]]}),
        ([{"k": "base10", "a": 175, "b": 90, "op": "+"}, {"k": "pvchart", "digits": 175}], {"k": "numberline", "from": 170, "to": 270, "step": 10, "labels": [175, 215, 265], "jumps": [[175, 215, "+40"], [215, 265, "+50"]]}),
    ],
    "exit": [
        ([{"k": "base10", "a": 376, "b": 50, "op": "+"}, {"k": "pvchart", "digits": 376}], {"k": "numberline", "from": 370, "to": 430, "step": 10, "labels": [376, 406, 426], "jumps": [[376, 406, "+30"], [406, 426, "+20"]]}),
        ([{"k": "base10", "a": 568, "op": "show"}, {"k": "pvchart", "digits": 568}], {"k": "pvchart", "digits": 568}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 + 9 with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'tenframe', 'count': 9, 'count2': 7, 'frames': 2}),
        dict(mode='hold_up', card='word', prompt='Show the card: 1 half or 1 quarter?', choices=['1 half', '1 quarter'], answer='1 half', correct_when='Shows 1 half: 1 half', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=["8 o'clock", "9 o'clock", "10 o'clock"], answer="9 o'clock", correct_when="Points to or taps 9 o'clock: 9 o'clock", tool={'k': 'clock', 'time': '9:00'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 21, 22], answer=21, correct_when='Shows 21 (the number cards): 21', tool={'k': 'numberline', 'from': 12, 'to': 21, 'step': 1, 'labels': 'all', 'jumps': [[12, 15, '+3'], [15, 18, '+3'], [18, 21, '+3']]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 100 − 70 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'base10', 'a': 100, 'b': 70, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [299, 300, 301], 'answer': 300, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [309, 310, 311], 'answer': 310, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 300, 310', tool={'k': 'numberline', 'from': 270, 'to': 320, 'step': 10, 'labels': [280, 290]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'base10', 'a': 50, 'op': 'show'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 270 + 60 with your number cards.', choices=[320, 330, 340], answer=330, correct_when='Shows 330 (number cards, arrow cards or base ten): 270 + 60 = 330', tool={'k': 'base10', 'a': 270, 'b': 60, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 583 + 50 with your number cards.', choices=[632, 633, 634], answer=633, correct_when='Shows 633 (number cards, arrow cards or base ten): 50 = 20 + 30 · 583 + 20 = 603 · 603 + 30 = 633', tool={'k': 'numberline', 'from': 580, 'to': 640, 'step': 10, 'labels': [583, 603, 633], 'jumps': [[583, 603, '+20'], [603, 633, '+30']]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 380 + 50 with your number cards.', choices=[420, 430, 440], answer=430, correct_when='Shows 430 (number cards, arrow cards or base ten): 13 tens = 1 hundred 3 tens · 380 + 50 = 430', tool={'k': 'base10', 'a': 380, 'b': 50, 'op': '+'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many tens from 250 to 300 on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 tens (fingers or the 5 card): 5 tens (250 + 50 = 300)', tool={'k': 'base10', 'a': 250, 'b': 50, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): +40 to 505 · +20 to 525 · 465 + 60 = 525', tool={'k': 'numberline', 'from': 460, 'to': 530, 'step': 10, 'labels': [465, 505, 525], 'jumps': [[465, 505, '+40'], [505, 525, '+20']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 271 + 50 with your number cards.', choices=[320, 321, 322], answer=321, correct_when='Shows 321 (number cards, arrow cards or base ten): 321 · No: the hundreds changed too', tool={'k': 'base10', 'a': 271, 'b': 50, 'op': '+'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 261 + 50 with your number cards.', choices=[310, 311, 312], answer=311, correct_when='Shows 311 (number cards, arrow cards or base ten): 11 tens · 311', tool={'k': 'base10', 'a': 261, 'b': 50, 'op': '+'}),
        dict(mode='tap', card='number', prompt='Count in 10s: 470, 480, 490, and point to the next number.', choices=[499, 500, 501], answer=500, correct_when='Points to or taps 500: 500', tool={'k': 'numberline', 'from': 470, 'to': 510, 'step': 1, 'labels': 'all', 'marks': [500]}),
        dict(mode='tap', card='number', prompt='Point to the answer to 560 + 90.', choices=[640, 650, 660], answer=650, correct_when='Points to or taps 650: +50 · 650', tool={'k': 'numberline', 'from': 560, 'to': 660, 'step': 10, 'labels': [560, 600, 650, 660], 'jumps': [[560, 600, '+40'], [600, 650, '+50']]}),
        dict(mode='tap', card='number', prompt='Point to the answer to 384 + 60.', choices=[443, 444, 445], answer=444, correct_when='Points to or taps 444: +20 to 404 · +40 to 444 · 444', tool={'k': 'numberline', 'from': 380, 'to': 450, 'step': 10, 'labels': [384, 404, 444], 'jumps': [[384, 404, '+20'], [404, 444, '+40']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 452 + 70 with your number cards.', choices=[521, 522, 523], answer=522, correct_when='Shows 522 (number cards, arrow cards or base ten): 12 tens · 522', tool={'k': 'pvchart', 'digits': 452, 'show': 'hidden'}),
        dict(mode='tap', card='number', prompt='Point to the missing number: 610 + ___ = 700.', choices=[80, 90, 100], answer=90, correct_when='Points to or taps 90: 90', tool={'k': 'base10', 'a': 610, 'b': 90, 'op': '+'}),
        dict(mode='say', prompt='Tell me the missing digit.', frame='The missing digit is ___.', correct_when='Says them (or holds up the digit cards): 4 (772 + 40 = 812)', tool={'k': 'base10', 'a': 772, 'b': 40, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to part 1 with your number cards.', choices=[214, 215, 216], answer=215, correct_when='Shows 215 (number cards, arrow cards or base ten): 215 · 215 + 50 = 265 liters', tool={'k': 'base10', 'a': 175, 'b': 90, 'op': '+'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 376 + 50 with your number cards.', choices=[425, 426, 427], answer=426, correct_when='Shows 426 (number cards, arrow cards or base ten): +30 to 406 · +20 to 426 · 426', tool={'k': 'numberline', 'from': 370, 'to': 430, 'step': 10, 'labels': [376, 406, 426], 'jumps': [[376, 406, '+30'], [406, 426, '+20']]}),
        dict(mode='point', prompt='Point to the digits that changed.', correct_when='Points to 638 · the tens and the hundreds', tool={'k': 'base10', 'a': 568, 'op': 'show'}),
    ],
})
