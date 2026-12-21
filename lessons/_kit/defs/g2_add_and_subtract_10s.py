"""G2 · Add and subtract 10s.
Sources: WRM Y3 Autumn Block 2 Step 3 teaching slides, worksheet and answers, and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn for SPED/ELL: base 10 and place value counters in a Hundreds / Tens / Ones
chart (tens taken away are crossed out), base 10 with extra rods joined by +. No column method: this is place
value reasoning (only the tens digit changes, the step never crosses a hundred)."""
import svg
from lessons import BOX, SBOX, yes_no, choices, _gd, coins_svg
from defs._yb15 import roomy, fr, frs, big, vis, w4, pvc, pvs, side, speech, groups, plus_rods, pick, PV

W4, WARM = w4([
    dict(q=big("8 + 6 = {B}"), a="14", slide="8 + 6 = ___", strand="Add facts", when="fluency", calc=True),
    dict(q=f'Count the money.{vis(coins_svg([10, 10, 5, 1], grade="Grade 2"))}<p class="frame">{BOX} dirhams</p>', a="26 dirhams",
         slide="Count the money: 10 dh, 10 dh, 5 dh, 1 dh. ___ dirhams", strand="Money", when="last term"),
    dict(q=f'Write the time.{vis(svg.clock(3, 30, r=58))}<p class="frame">{BOX} : {BOX}</p>', a="3:30 (half past 3)",
         slide="Write the time. The short hand is between 3 and 4. The long hand is on 6.", strand="Time", when="last month"),
    dict(q=f'How many counters?{vis(groups(4, 3, r=9))}<p class="frame">4 × 3 = {BOX}</p>', a="12",
         slide="4 groups of 3. 4 × 3 = ___", strand="Multiply", when="last week"),
])

L = dict(
    id="G2_Add_and_subtract_10s", warm_h=30, check_h=46,
    tools=["pvchart", "rod", "flat", "cube", "numberline"],
    grade="Grade 2",
    title="Add and subtract 10s",
    ican="I can add and subtract 10s. I know only the tens digit changes.",
    ccss="2.NBT.B.5, 2.NBT.B.8",
    wrm="WRM Year 3 · Autumn Block 2 · Step 3",
    warm_domains=["Add facts", "Money", "Time", "Multiply"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=big("40 = {B} tens"), a="4", slide="40 = ___ tens"),
        dict(q=big("45 + 20 = {B}"), a="65", slide="45 + 20 = ___", calc=True),
        dict(q=f'How many tens?{vis(svg.base10_hto(3, 4, 2, s=5))}{big("342 has {B} tens")}', a="4", slide="342 has ___ tens"),
    ],
    intro=dict(
        vocab=[("tens", "groups of 10: 20 is 2 tens"), ("increase", "go up: 342 + 20 = 362"), ("decrease", "go down: 275 − 30 = 245")],
        svg=pvs(3, 4, 2, kind="b", add=(0, 2, 0)),
        rule="Add or subtract 10s: only the tens digit changes. The hundreds and the ones stay the same.",
        stem="___ tens plus ___ tens is ___ tens.",
    ),
    ido=[
        dict(prompt="Use base 10. Work out 342 + 20.", svg=roomy(pvs(3, 4, 2, kind="b", add=(0, 2, 0))),
             work=fr("342 + 20 = {B}"), a="4 tens plus 2 tens is 6 tens · 342 + 20 = 362",
             notes="DO: Build 342. SAY: “20 is 2 tens.” Put 2 rods in the tens. Count the rods: 6 tens. SAY: “4 tens plus 2 tens is 6 tens. 342 + 20 = 362.” ASK: “Which digits stayed the same?” (3 and 2)."),
        dict(prompt="Use base 10. Work out 275 − 30.", svg=roomy(pvs(2, 7, 5, kind="b", cross=(0, 3, 0))),
             work=fr("275 − 30 = {B}"), a="7 tens minus 3 tens is 4 tens · 275 − 30 = 245",
             notes="THINK ALOUD: “30 is 3 tens. I take away 3 rods.” Cross out 3 rods. “7 tens minus 3 tens is 4 tens. 275 − 30 = 245.” Point: the 2 hundreds and 5 ones did not move."),
    ],
    wedo=[
        dict(prompt="Tariq says 153 − 50 = 13. Is Tariq correct?", svg=roomy(pvs(1, 5, 3, kind="b", cross=(0, 5, 0))),
             work=yes_no() + fr("153 − 50 = {B}"), a="No · 0 tens · 153 − 50 = 103",
             notes="ASK: “What is left in the hundreds?” (1 flat). “In the tens?” (0). “In the ones?” (3). SAY: “1 hundred, 0 tens, 3 ones is 103. The 0 holds the tens place. Tariq took away the hundred too.”"),
        dict(prompt="1. Work out 687 − 60. 2. Circle: do the tens increase or decrease?", svg=roomy(pvs(6, 8, 7)),
             work=fr("687 − 60 = {B}") + choices(["increase", "decrease"]), a="627 · decrease (by 6 tens)",
             notes="ASK: “Subtract: will the tens go up or down?” (down). “60 is how many tens?” (6). Partners say: “The tens digit will decrease by 6.” Then 8 tens minus 6 tens is 2 tens: 627."),
        dict(prompt="1. Work out 504 + 90. 2. Circle: do the tens increase or decrease?", svg=roomy(pvs(5, 0, 4)),
             work=fr("504 + 90 = {B}") + choices(["increase", "decrease"]), a="594 · increase (by 9 tens)",
             notes="ASK: “How many tens are there now?” (0). “90 is 9 tens.” SAY: “0 tens plus 9 tens is 9 tens. 504 + 90 = 594.” Check: hundreds and ones stay 5 and 4."),
        dict(wide=True, prompt="Use the place value chart. Complete.", svg=roomy(pvs(7, 4, 2)),
             work=frs("742 + 30 = {B}", "742 − 20 = {B}"), a="772 · 722",
             notes="Partners: A moves the 10 counters, B writes. ASK each time: “How many tens are you adding or subtracting?” Point: both answers start with 7 and end with 2."),
    ],
    youdo=[
        dict(stars=1, prompt="Use base 10. Complete.", svg=plus_rods(1, 4, 6, 3, s=8), work=fr("146 + 30 = {B}"), a="176"),
        dict(stars=1, prompt="Use the place value chart. Complete.", svg=roomy(pvs(4, 1, 2)), work=frs("412 + 40 = {B}", "412 − 10 = {B}"), a="452 · 402"),
        dict(stars=1, prompt="Eman makes this number. Eman takes away 4 tens. Complete.", svg=roomy(pvs(4, 6, 3, kind="b")),
             work=fr("{B} − 40 = {B}"), a="463 · 463 − 40 = 423"),
        dict(stars=2, prompt="Khawla says 487 − 50 = 482. Is Khawla correct?", svg=speech("Khawla", "487 − 50 = 482", 230),
             work=yes_no() + fr("487 − 50 = {B}"), a="No · 437 (50 is 5 tens, not 5 ones)"),
        dict(stars=2, wide=True, prompt="Find the missing numbers.", work=frs("{B} − 40 = 255", "487 − {B} = 417"), a="295 · 70"),
        dict(stars=2, prompt="Circle the answer to 282 − 30.", work=big("282 − 30") + choices(["279", "252", "182"]),
             a="252"),
        dict(stars=3, prompt="Complete. Look at the tens.", work=frs("736 − 30 = {B}", "60 + 927 = {B}"), a="706 · 987"),
        dict(stars=3, wide=True, prompt="Mona has 257 riyals. Mona gets 20 riyals. Then Mona spends 40 riyals. How many riyals now?",
             work=fr("1. 257 + 20 = {B}") + fr("2. {B} − 40 = {B} riyals"), a="277 · 277 − 40 = 237 riyals"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=frs("523 + 40 = {B}", "368 − 50 = {B}"), a="563 · 318"),
        dict(wide=True, prompt="1. Complete. 2. Circle the digits that stay the same.", work=fr("694 − 70 = {B}") + choices(["hundreds and ones", "tens"]),
             a="624 · hundreds and ones"),
    ],
)
L["student_intro"] = "In this lesson we will add and subtract 10s. We will see that only the tens digit changes."

# ---------- Guide D (Y3 Aut B2 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 3 · Add and subtract 10s"
L["guide_url"] = "https://drive.google.com/file/d/1PKgmTb6xCTJP7DswPFnRhTGR1rE-MDbG/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Adding or subtracting 10s changes only the tens digit of a 3-digit number: “4 tens plus 2 tens is 6 tens.”</p>
<div class="dnm"><b>Do not miss:</b> read the amount as tens first (“20 is 2 tens”). The hundreds and ones stay the same. This step never crosses a hundred.</div>
<h4>Key model</h4><p>Base 10 on a Hundreds / Tens / Ones chart: add or take away rods in the tens only.</p>
<h4>Avoid</h4><p>The column method and counting on in ones. Keep it place value thinking.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add facts, money, time, multiply.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>40 is 4 tens.</li><li>Add 10s within 100: 45 + 20.</li><li>The tens digit of 342.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot add or subtract 10s within 100, stay there. Run the instructional assistant pre-teach first: make 45, add 2 tens; make 42, take 2 tens.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>tens</b> = groups of 10: 20 is 2 tens</li><li><b>increase</b> = go up</li><li><b>decrease</b> = go down</li></ul>
<h4>Teacher words</h4><ul><li>“How many tens are you adding or subtracting?”</li><li>“Show me on the chart. Change the tens.”</li><li>“Which digits stayed the same? Which changed?”</li></ul>
<h4>Routine</h4><p>Read it, build it, change the tens, say the stem, check which digits stayed. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read the amount as tens: “20 is 2 tens.”</li><li>Build the number with base 10 on the chart.</li><li>Add or take away rods in the tens only.</li><li>Say the stem: “___ tens plus ___ tens is ___ tens.”</li><li>Check: which digits stayed the same?</li><li>We Do starts with Tariq's 13: a 0 holds the tens place (103).</li></ol>
<h4>Watch for</h4><ul><li><b>Takes away the hundred too (153 − 50 = 13):</b> “Hundreds stay. What is left in each place?”</li><li><b>Adds 2, not 20:</b> “Say it as tens first: 20 is 2 tens.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says “increase” or “decrease” and by how many tens. Partner B moves the 10 counters and writes. Swap.</p>
<h4>Watch for</h4><ul><li><b>Changes the hundreds or ones (230 + 20 = 430 or 232):</b> “Only the tens change. Point to them.”</li><li><b>0 tens (504 + 90):</b> “0 tens plus 9 tens is 9 tens.”</li></ul>
<h4>If stuck</h4><p>Drop to 2 digits on the chart (45 + 20), then go back to the 3-digit number.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and a place value chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: add and subtract 10s with base 10 (★ and ★★ Khawla). Leave the missing numbers, 0 tens and the two-step money problem until the model is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>523 + 40 = 563 and 368 − 50 = 318. Shows: adds and subtracts 10s; only the tens change.</li><li>694 − 70 = 624; the hundreds and ones stay the same. Shows: names the place that changes.</li></ul>
<h4>Show call</h4><p>Show 153 − 50 with Tariq's “13”. “Is Tariq right? Show me on the chart. What did Tariq do wrong?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ tens plus ___ tens is ___ tens.” “The tens digit will increase / decrease by ___.” “The hundreds and ones stay the same.”</p><h4>Support</h4><p>Base 10, 100 / 10 / 1 counters and a place value chart on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Help: make 10 (8 + 2 + 4); count coins from the biggest; a clock to move the hands; counters for 4 groups of 3.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: tens, increase, decrease.",
    point="20 is 2 tens. Adding 2 tens puts 2 more rods in the tens, so only the tens digit changes.",
    say="“Which digits stayed the same? Why?”",
    ell="Pre-teach 3 words only. Gesture: hand up for “increase”, hand down for “decrease”. Point to the rods: “tens”.",
    student="“___ tens plus ___ tens is ___ tens.” Rehearse: choral, partner, on your own.",
    tier2="Model before procedure: build 342 with base 10 and add 2 rods before writing anything. Keep the chart on the board all lesson.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we say 40 as tens.", steps=["Count in tens to 40: 10, 20, 30, 40.", "Count the tens: 4.", "Write 4."],
        tools=[{"k": "bundles", "tens": 4, "ones": 0}],
        point="Unitise: 40 is 4 tens.", say="“How many tens make 40?”",
        ell="Frame: “40 is ___ tens.” Show 4 fingers for 4 rods.", tier2="Count 4 rods in tens.",
        watch="Writing 40 again. Response: “How many rods? Each rod is 1 ten.”"),
    _gd(intro="In this problem we add 2 tens to 45.", steps=["Read 20 as 2 tens.", "Count on in tens: 55, 65.", "Write 65."],
        tools=[{"k": "numberline", "from": 40, "to": 70, "step": 1, "labels": [45, 55, 65], "jumps": [[45, 55, "+10"], [55, 65, "+10"]]}, PV(45)],
        point="Add 10s within 100: only the tens change.", say="“45 and 2 more tens?”",
        ell="Frame: “4 tens plus 2 tens is ___ tens.”", tier2="Make 45 with base 10, add 2 rods.",
        watch="Writing 47 (adds 2 ones). Response: “20 is 2 tens, not 2 ones.”",
        stuck="Gate: if this is not secure, run the instructional assistant pre-teach (make 45, add 2 tens) first."),
    _gd(intro="In this problem we find the tens in 342.", steps=["Point to the rods.", "Count them: 4.", "Write 4."],
        tools=[PV(342)],
        point="The tens digit of a 3-digit number.", say="“Which digit tells the tens?”",
        ell="Frame: “342 has ___ tens.” Point to each rod as you count.", tier2="Cover the flats and the cubes. Count only the rods.",
        watch="Writing 3 or 2. Response: “That is the hundreds (or the ones). Find the rods.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we add 20 to 342 with base 10.",
        steps=["Build 342.", "Say: “20 is 2 tens.”", "Put 2 rods in the tens.", "Say: “4 tens plus 2 tens is 6 tens.”", "Write 362."],
        tools=[PV(342), {"k": "numberline", "from": 340, "to": 370, "step": 10, "labels": "all", "jumps": [[342, 352, "+10"], [352, 362, "+10"]]}],
        point="Adding 10s changes only the tens: the rods go up, the flats and cubes stay.", say="“How many tens are you adding? Which digits stayed the same?”",
        student="“4 tens plus 2 tens is 6 tens. 342 + 20 = 362.”",
        ell="Point to the tens column, count the rods, then say the stem. Frame: “The hundreds and ones stay the same.”",
        tier2="Students move real rods onto the chart. Cover the hundreds and ones: only the tens change.",
        watch="Writing 344 (adds 2 ones). Response: “20 is 2 tens. Put 2 rods, not 2 cubes.”"),
    _gd(intro="In this problem we subtract 30 from 275 with base 10.",
        steps=["Build 275.", "Say: “30 is 3 tens.”", "Take away 3 rods.", "Say: “7 tens minus 3 tens is 4 tens.”", "Write 245."],
        tools=[PV(275)],
        point="Subtracting 10s changes only the tens: 7 tens become 4 tens.", say="“Will the tens increase or decrease? By how much?”",
        student="“7 tens minus 3 tens is 4 tens. 275 − 30 = 245.”",
        ell="Gesture “decrease”: hand down. Frame: “7 tens minus 3 tens is ___ tens.”",
        tier2="Students cross out or remove 3 rods, then count the rods left.",
        watch="Writing 272 (takes 3 ones). Response: “30 is 3 tens. Take rods, not cubes.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we check Tariq's answer to 153 − 50.",
        steps=["Build 153.", "Take away 5 rods: 0 tens left.", "Read each place: 1 hundred, 0 tens, 3 ones.", "Write 103. Tariq is not correct."],
        tools=[PV(153)],
        point="The hundreds stay. 0 tens is written as 0: it holds the tens place.", say="“Is Tariq right? What is left in each place?”",
        student="“5 tens minus 5 tens is 0 tens. The answer is 103.”",
        ell="Frame: “Tariq is not correct because ___.” Point to each place as you read it.",
        tier2="Build it and count: 1 flat, 0 rods, 3 cubes. Forced choice: “Is it 13 or 103?”",
        watch="Agreeing with 13 (drops the hundred). Response: “Is the flat still there? Then the hundreds digit is 1.”"),
    _gd(intro="In this problem we subtract 60 from 687. We say how the tens change.",
        steps=["Subtract, so the tens decrease.", "60 is 6 tens.", "8 tens minus 6 tens is 2 tens.", "Write 627."],
        tools=[PV(687)],
        point="Subtract 10s: the tens digit decreases by the number of tens.", say="“Will the tens increase or decrease? By how much?”",
        student="“The tens digit will decrease by 6. 687 − 60 = 627.”",
        ell="Gesture hand down for decrease. Partners say the frame together, then alone.",
        tier2="Forced choice first: “increase or decrease?” Then take 6 ten counters away.",
        watch="Writing 681 (takes 6 ones). Response: “60 is 6 tens. Which place?”"),
    _gd(intro="In this problem we add 90 to 504. There are 0 tens.",
        steps=["Add, so the tens increase.", "90 is 9 tens.", "0 tens plus 9 tens is 9 tens.", "Write 594."],
        tools=[PV(504)],
        point="0 tens plus 9 tens is 9 tens; the 0 is replaced by 9.", say="“How many tens now? How many after?”",
        student="“The tens digit will increase by 9. 504 + 90 = 594.”",
        ell="Frame: “0 tens plus 9 tens is ___ tens.” Point to the empty tens place.",
        tier2="Put 9 ten counters in the empty tens place.",
        watch="Writing 1,404 or 5,094. Response: “3 places only. Put the 9 tens in the tens place.”"),
    _gd(intro="In this problem we add and subtract 10s from 742.",
        steps=["742 + 30: add 3 ten counters. 772.", "742 − 20: take 2 ten counters. 722.", "Check: both answers start with 7 and end with 2."],
        tools=[PV(742)],
        point="Only the tens digit changes; the hundreds and ones stay 7 and 2.", say="“How many tens are you adding or subtracting?”",
        student="“4 tens plus 3 tens is 7 tens.”",
        ell="Partners: A says “add” or “subtract”, B moves the counters. Frame: “The tens digit is ___.”",
        tier2="One sentence at a time. Rebuild 742 before each one.",
        watch="Changing the 7 or the 2. Response: “Only the tens change. Point to the tens.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we add 3 tens to 146.",
        steps=["Count the new rods: 3.", "Say: “4 tens plus 3 tens is 7 tens.”", "Write 176."],
        tools=[PV(146)],
        point="Adding rods changes only the tens digit.", tell="“Each rod is 10. Only the tens change.”",
        ell="Frame: “4 tens plus 3 tens is ___ tens.”", tier2="Build 146 and add 3 real rods.",
        watch="Writing 149. Response: “A rod is 10, not 1.”"),
    _gd(intro="In this problem we add and subtract 10s from 412.",
        steps=["412 + 40: 1 ten plus 4 tens is 5 tens. 452.", "412 − 10: 1 ten minus 1 ten is 0 tens.", "Write 0 in the tens place: 402."],
        tools=[PV(412)],
        point="Add or subtract tens; the other digits stay.", tell="“Look at the sign. Plus: the tens go up. Minus: the tens go down.”",
        ell="Read each sentence aloud first. Frame: “___ tens plus ___ tens is ___ tens.”", tier2="One sentence at a time. Move the 10 counters on a real chart.",
        watch="412 − 10 = 42 (drops the 0). Response: “4 hundreds are still there. 0 tens holds the place: 402.”"),
    _gd(intro="In this problem we read Eman's number and take away 4 tens.",
        steps=["Count: 4 hundreds, 6 tens, 3 ones. Write 463.", "Write 463 − 40.", "6 tens minus 4 tens is 2 tens.", "Write 423."],
        tools=[PV(463)],
        point="Read the model, then subtract tens.", tell="“4 tens is 40. Write 40 in the subtraction.”",
        ell="Pre-teach “takes away”. Frame: “Eman has ___. 4 tens is ___.”", tier2="Cross out 4 rods on the picture first.",
        watch="Writing 463 − 4. Response: “4 tens is 40.”"),
    _gd(intro="In this problem we check Khawla's answer to 487 − 50.",
        steps=["50 is 5 tens.", "8 tens minus 5 tens is 3 tens.", "Write 437.", "Circle No: Khawla took 5 ones."],
        tools=[PV(487)],
        point="★★ 50 is 5 tens, not 5 ones.", tell="“Say the amount as tens first. Then find Khawla's mistake.”",
        ell="Frame: “Khawla is not correct. 50 is ___ tens.”", tier2="Build 487 and take 5 rods.",
        watch="Agreeing with 482. Response: “Did Khawla take rods or cubes?”",
        reveals="Whether the student isolates the tens place."),
    _gd(intro="In this problem we find the missing numbers.",
        steps=["___ − 40 = 255: add back 4 tens. 295.", "Check: 295 − 40 = 255.", "487 − ___ = 417: the tens went from 8 to 1. 70."],
        tools=[PV(255), PV(487)],
        point="★★ Missing numbers: compare the tens digits, or undo the step.", tell="“Look at the tens digits. How much did they change?”",
        ell="Frame: “The tens went from ___ to ___.”", tier2="Build the number you know and add or take rods.",
        watch="Answering 7 for 487 − ___ = 417. Response: “7 tens. Write it as 70.”",
        reveals="Uses the inverse and the size of the tens change."),
    _gd(intro="In this problem we circle the answer to 282 − 30.",
        steps=["30 is 3 tens.", "8 tens minus 3 tens is 5 tens.", "The hundreds and ones stay: 2 and 2.", "Circle 252."],
        tools=[PV(282)],
        point="★★ Check each choice: only the tens digit should change.", tell="“Look for the answer where only the tens digit changed.”",
        ell="Frame: “I circle ___ because only the tens changed.”", tier2="Build 282 with counters, take 3 tens, then match.",
        watch="Circling 279 (counted back 3 ones) or 182 (took a hundred). Response: “30 is 3 tens. Which place changes?”",
        reveals="Spots the ones error and the hundreds error."),
    _gd(intro="In this problem we add and subtract 10s. Look out for 0 tens.",
        steps=["736 − 30: 3 tens minus 3 tens is 0 tens.", "Write 0 in the tens place: 706.", "60 + 927: 2 tens plus 6 tens is 8 tens. 987."],
        tools=[PV(736), PV(927)],
        point="★★★ 0 tens: the 0 holds the tens place.", tell="“If no tens are left, write 0 in the tens place.”",
        ell="Frame: “There are 0 tens, so I write 0.”", tier2="Build 736, take 3 rods, read each place.",
        watch="736 − 30 = 76. Response: “Is the hundred still there? 7 hundreds, 0 tens, 6 ones.”",
        reveals="Understands 0 as a placeholder. Skip if overloaded."),
    _gd(intro="In this problem we solve a money story in 2 steps.",
        steps=["Step 1: Mona gets 20. 257 + 20 = 277.", "Step 2: Mona spends 40. 277 − 40 = 237.", "Write 237 riyals."],
        tools=[PV(257), {"k": "coins", "bills": [10, 10, 10, 10], "coins": []}],
        point="★★★ Two steps: add tens, then subtract tens.", tell="“Gets means add. Take away: subtract the money spent. Do step 1 first.”",
        ell="Pre-teach “gets” (hand in) and “spends” (hand out). Frame: “Mona has ___ riyals.”", tier2="Act it out with QR 10 notes next to 257 on the chart.",
        watch="Subtracting first and losing track. Response: “Step 1, then step 2.”",
        reveals="Applies tens in a 2-step story. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we add 40 and subtract 50.",
        steps=["523 + 40: 2 tens plus 4 tens is 6 tens. 563.", "368 − 50: 6 tens minus 5 tens is 1 ten. 318."],
        tools=[PV(523), PV(368)],
        point="Add and subtract 10s; only the tens change.", ell="Read both aloud. Frame: “___ tens plus ___ tens.”",
        tier2="Allow base 10 or the place value chart.", watch="368 − 50 = 363. Response: “50 is 5 tens.”",
        reveals="Adds and subtracts 10s; only the tens change."),
    _gd(intro="In this problem we subtract 70 and say what stays the same.",
        steps=["70 is 7 tens.", "9 tens minus 7 tens is 2 tens. 624.", "Circle hundreds and ones."],
        tools=[PV(694)],
        point="Name the places that stay the same.", ell="Point to each place and say its name.",
        tier2="Allow base 10.", watch="Circling tens. Response: “Which digits are the same in 694 and 624?”",
        reveals="Isolates the tens; avoids the ones error."),
]): p["guide"] = g


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; wording and tools for each warm-up box
from defs._g2gap import S, close_gaps, PV, BUN, NLJ, TF, CLK, ARR, EQG  # noqa: E402

close_gaps(L, {
    "prereq": [
        S(["Count out 40 cubes. Snap them into towers of 10.", "Count the towers: 4."], ["Draw 4 sticks of 10.", "Count the sticks: 4 tens."],
          "“40 is 4 tens and 0 ones.”", [BUN(40)]),
        S(["Build 45: 4 rods, 5 cubes.", "Add 2 rods. Count: 6 rods, 5 cubes."], ["Draw 45 as sticks and dots.", "Draw 2 more sticks. 65."],
          "“Add tens: only the tens change.”", [BUN(45), NLJ(40, 70, 1, [[45, 55, "+10"], [55, 65, "+10"]], labels=[45, 55, 65])]),
        S(["Build 342 with base 10.", "Point to the rods. Count them: 4."], ["Draw the H T O chart.", "Write 3, 4, 2 in the columns. Ring T."],
          "“The tens digit tells how many tens.”", [PV(342)]),
    ],
    "ido": [
        S(["Build 342. Add 2 rods.", "Count: 3 flats, 6 rods, 2 cubes: 362."], ["Draw the H T O chart.", "Draw 2 more tens in T."],
          "“4 tens and 2 tens is 6 tens.”", [PV(342), NLJ(340, 370, 10, [[342, 352, "+10"], [352, 362, "+10"]])]),
        S(["Build 275. Take away 3 rods.", "Count: 2 flats, 4 rods, 5 cubes: 245."], ["Draw 275 on the chart.", "Cross out 3 tens."],
          "“7 tens take away 3 tens is 4 tens.”", [PV(275), NLJ(240, 280, 10, [[275, 245, "−30"]], labels=[245, 275])]),
    ],
    "wedo": [
        S(["Build 153. Take away 5 rods.", "0 rods left. 1 flat, 3 cubes: 103."], ["Draw 153 on the chart.", "Cross out 5 tens. Write 0 in T."],
          "“0 tens: write a 0. 103, not 13.”", [PV(153)]),
        S(["Build 687. Take away 6 rods.", "2 rods left: 627."], ["Draw 687. Cross out 6 tens.", "Fewer tens: decrease."],
          "“Take away: the tens go down.”", [PV(687), NLJ(620, 690, 10, [[687, 627, "−60"]], labels=[627, 687])]),
        S(["Build 504: no rods. Add 9 rods.", "5 flats, 9 rods, 4 cubes: 594."], ["Draw 504. Draw 9 tens in T.", "More tens: increase."],
          "“Add: the tens go up.”", [PV(504), NLJ(500, 600, 10, [[504, 594, "+90"]], labels=[504, 594])]),
        S(["Build 742. Add 3 rods: 772.", "Build 742 again. Take 2 rods: 722."], ["Draw 742 twice.", "Add 3 tens on one. Cross out 2 tens on the other."],
          "“Only the tens digit changes.”", [PV(742)]),
    ],
    "youdo": [
        S(["Build 146. Add 3 rods.", "Count: 1 flat, 7 rods, 6 cubes: 176."], ["Draw 146. Draw 3 more tens."],
          "“4 tens and 3 tens is 7 tens.”", [PV(146)]),
        S(["Build 412. Add 4 rods: 452.", "Build 412. Take 1 rod: 402."], ["Draw 412 twice.", "Add 4 tens. Cross out 1 ten."],
          "“1 ten take away 1 ten is 0 tens: 402.”", [PV(412)]),
        S(["Build 463. Take away 4 rods.", "2 rods left: 423."], ["Draw 463. Cross out 4 tens."],
          "“4 tens are 40.”", [PV(463)]),
        S(["Build 487. Take away 5 rods, not 5 cubes.", "3 rods left: 437."], ["Draw 487. Cross out 5 tens.", "Ring the ones: still 7."],
          "“50 is 5 tens. The ones stay the same.”", [PV(487)]),
        S(["Build 255. Add 4 rods back: 295.", "Build 487. Take rods until 417. Count them: 7."], ["Draw 255 and 4 more tens.", "Draw 487 and 417. Count the tens between."],
          "“Undo the take away: add it back.”", [PV(255), PV(487)]),
        S(["Build 282. Take away 3 rods.", "Count: 2 flats, 5 rods, 2 cubes: 252."], ["Draw 282. Cross out 3 tens."],
          "“30 is 3 tens. Take away tens.”", [PV(282)]),
        S(["Build 736. Take 3 rods: 0 rods left: 706.", "Build 927. Add 6 rods: 987."], ["Draw both on the chart.", "Change only the T column."],
          "“Look at the tens column.”", [PV(736), PV(927)]),
        S(["Put out 257 riyals. Add 2 tens: 277.", "Take away 4 tens: 237."], ["Draw a line: 257, 277, 237.", "Jump +20, then back −40."],
          "“Gets means add. Take away: the money spent goes.”", [PV(257), NLJ(230, 280, 10, [[257, 277, "+20"], [277, 237, "−40"]], labels=[237, 257, 277])]),
    ],
    "exit": [
        S(["Build 523. Add 4 rods: 563.", "Build 368. Take 5 rods: 318."], ["Draw both. Change the tens."],
          "“Add or take away tens.”", [PV(523), PV(368)]),
        S(["Build 694. Take away 7 rods.", "Look: the flats and cubes did not move."], ["Write 694 and 624.", "Ring the digits that are the same."],
          "“Which digits did not change?”", [PV(694)]),
    ],
}, [
    dict(intro="In this box we add 8 + 6.", steps=["Take 2 from 6 to make 10 with 8.", "10 + 4 = 14."],
         point="Make 10 first: 8 + 2 = 10, then 4 more.", ell="Frame: “8 + 6 = ___.”", tier2="Use 2 ten frames.",
         watch="Writing 13. Response: “Count on from 8: 9, 10, 11, 12, 13, 14.”", tools=[TF(8, 6)],
         support=S(["Put 8 counters in a ten frame and 6 in another.", "Move 2 over: 10 and 4."], ["Draw 2 ten frames. Move 2 dots."],
                   "“8 and 2 make 10. 10 and 4 is 14.”", [TF(8, 6)])),
    dict(intro="In this box we count the money.", steps=["Start with the biggest coin: 10, 20.", "Count on 5: 25.", "Count on 1: 26."],
         point="Count the biggest coins first, then count on.", ell="Frame: “There are ___ dirhams.”", tier2="Touch each coin as you count.",
         watch="Counting 4 coins as 4. Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [10, 10, 5, 1]}],
         support=S(["Use play coins: 10, 10, 5, 1.", "Count on: 10, 20, 25, 26."], ["Draw the coins. Write the running total under each."],
                   "“Count the value, not the coins.”", [{"k": "coins", "coins": [10, 10, 5, 1]}])),
    dict(intro="In this box we read half past.", steps=["The long hand is on 6: half past.", "The short hand is past 3.", "Write 3:30."],
         point="The long hand on 6 means 30 minutes: half past.", ell="Frame: “It is half past ___.”", tier2="Move the hands on a clock.",
         watch="Writing 4:30. Response: “The short hand has not reached 4 yet.”", tools=[CLK("3:30")],
         support=S(["Set a clock to 3:00. Move the long hand half way round.", "The short hand moves half way to 4."], ["Draw a clock. Shade the half the long hand moved."],
                   "“Half way round is 30 minutes.”", [CLK("3:30")])),
    dict(intro="In this box we find 4 groups of 3.", steps=["4 groups. 3 in each group.", "Count in 3s: 3, 6, 9, 12.", "Write 12."],
         point="4 × 3 means 4 groups of 3.", ell="Frame: “4 groups of 3 is ___.”", tier2="Make 4 groups of 3 cubes.",
         watch="Writing 7 (adds). Response: “4 groups. Count all the counters.”", tools=[EQG(4, 3)],
         support=S(["Put 3 cubes on each of 4 plates.", "Count in 3s: 12."], ["Draw 4 circles. Draw 3 dots in each."],
                   "“4 threes is 12.”", [EQG(4, 3), ARR(4, 3)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Base-ten rods first (only the tens change), then the place value chart, then jumps of 10.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "count2": 6, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [8, 6], "answer": 14}, {"k": "rekenrek", "beads": 20, "show": 14}],
        [{"k": "coins", "coins": [10, 10, 5, 1]}, {"k": "numberline", "from": 10, "to": 26, "step": 1, "labels": [10, 20, 25, 26], "jumps": [[10, 20, "+10"], [20, 25, "+5"], [25, 26, "+1"]]}],
        [{"k": "clock", "time": "3:30"}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
        [{"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "numberline", "from": 0, "to": 12, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"]]}],
    ],
    "prereq": [
        [{"k": "base10", "a": 40, "op": "show"}, {"k": "pvchart", "digits": 40}, {"k": "bundles", "tens": 4, "ones": 0}],
        [{"k": "base10", "a": 45, "b": 20, "op": "+"}, {"k": "pvchart", "digits": 45, "show": "hidden"}, {"k": "numberline", "from": 40, "to": 70, "step": 1, "labels": [45, 55, 65], "jumps": [[45, 55, "+10"], [55, 65, "+10"]]}],
        [{"k": "base10", "a": 342, "op": "show"}, {"k": "pvchart", "digits": 342, "show": "hidden"}],
    ],
    "ido": [
        [{"k": "base10", "a": 342, "b": 20, "op": "+"}, {"k": "pvchart", "digits": 342, "show": "hidden"}, {"k": "numberline", "from": 340, "to": 370, "step": 10, "labels": "all", "jumps": [[342, 352, "+10"], [352, 362, "+10"]]}],
        [{"k": "base10", "a": 275, "b": 30, "op": "-"}, {"k": "pvchart", "digits": 275, "show": "hidden"}, {"k": "numberline", "from": 240, "to": 280, "step": 10, "labels": [245, 275], "jumps": [[275, 245, "−30"]]}],
    ],
    "wedo": [
        [{"k": "base10", "a": 153, "b": 50, "op": "-"}, {"k": "pvchart", "digits": 153, "show": "hidden"}, {"k": "numberline", "from": 100, "to": 160, "step": 10, "labels": [100, 103, 153, 160], "jumps": [[153, 103, "−50"]]}],
        [{"k": "base10", "a": 687, "b": 60, "op": "-"}, {"k": "pvchart", "digits": 687, "show": "hidden"}, {"k": "numberline", "from": 620, "to": 690, "step": 10, "labels": [627, 687], "jumps": [[687, 627, "−60"]]}],
        [{"k": "base10", "a": 504, "b": 90, "op": "+"}, {"k": "pvchart", "digits": 504, "show": "hidden"}, {"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": [504, 594], "jumps": [[504, 594, "+90"]]}],
        [{"k": "pvchart", "digits": 742, "show": "hidden"}, {"k": "base10", "a": 742, "op": "show"}],
    ],
    "youdo": [
        [{"k": "base10", "a": 146, "op": "show"}, {"k": "pvchart", "digits": 146, "show": "hidden"}],
        [{"k": "pvchart", "digits": 412, "show": "hidden"}, {"k": "base10", "a": 412, "op": "show"}],
        [{"k": "base10", "a": 463, "op": "show"}, {"k": "pvchart", "digits": 463, "show": "hidden"}],
        [{"k": "base10", "a": 487, "b": 50, "op": "-"}, {"k": "pvchart", "digits": 487, "show": "hidden"}, {"k": "numberline", "from": 430, "to": 490, "step": 10, "labels": [430, 437, 487, 490], "jumps": [[487, 437, "−50"]]}],
        [{"k": "base10", "a": 255, "op": "show"}, {"k": "pvchart", "digits": 255, "show": "hidden"}],
        [{"k": "base10", "a": 282, "b": 30, "op": "-"}, {"k": "pvchart", "digits": 282, "show": "hidden"}, {"k": "numberline", "from": 252, "to": 282, "step": 1, "labels": [252, 282], "jumps": [[282, 252, "−30"]]}],
        [{"k": "base10", "a": 736, "op": "show"}, {"k": "pvchart", "digits": 736, "show": "hidden"}],
        [{"k": "base10", "a": 257, "op": "show"}, {"k": "pvchart", "digits": 257, "show": "hidden"}, {"k": "numberline", "from": 230, "to": 280, "step": 10, "labels": [237, 257, 277], "jumps": [[257, 277, "+20"], [277, 237, "−40"]]}],
    ],
    "exit": [
        [{"k": "base10", "a": 523, "op": "show"}, {"k": "pvchart", "digits": 523, "show": "hidden"}],
        [{"k": "base10", "a": 694, "op": "show"}, {"k": "pvchart", "digits": 694, "show": "hidden"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 8, "count2": 6, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [8, 6], "answer": 14}),
        ({"k": "coins", "coins": [10, 10, 5, 1]}, {"k": "numberline", "from": 10, "to": 26, "step": 1, "labels": [10, 20, 25, 26], "jumps": [[10, 20, "+10"], [20, 25, "+5"], [25, 26, "+1"]]}),
        ({"k": "clock", "time": "3:30"}, {"k": "fractioncircles", "den": 4, "shaded": 2}),
        ({"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 40, "op": "show"}, {"k": "pvchart", "digits": 40}], {"k": "bundles", "tens": 4, "ones": 0}),
        ([{"k": "base10", "a": 45, "b": 20, "op": "+"}, {"k": "pvchart", "digits": 45}], {"k": "bundles", "tens": 4, "ones": 5}),
        ([{"k": "base10", "a": 342, "op": "show"}, {"k": "pvchart", "digits": 342}], {"k": "pvchart", "digits": 342, "show": "hidden"}),
    ],
    "ido": [
        ([{"k": "base10", "a": 342, "b": 20, "op": "+"}, {"k": "pvchart", "digits": 342}], {"k": "pvchart", "digits": 342, "show": "hidden"}),
        ([{"k": "base10", "a": 275, "b": 30, "op": "-"}, {"k": "pvchart", "digits": 275}], {"k": "pvchart", "digits": 275, "show": "hidden"}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 153, "b": 50, "op": "-"}, {"k": "pvchart", "digits": 153}], {"k": "pvchart", "digits": 153, "show": "hidden"}),
        ([{"k": "base10", "a": 687, "b": 60, "op": "-"}, {"k": "pvchart", "digits": 687}], {"k": "pvchart", "digits": 687}),
        ([{"k": "base10", "a": 504, "b": 90, "op": "+"}, {"k": "pvchart", "digits": 504}], {"k": "pvchart", "digits": 504}),
        ([{"k": "base10", "a": 742, "op": "show"}, {"k": "pvchart", "digits": 742}], {"k": "pvchart", "digits": 742}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 146, "op": "show"}, {"k": "pvchart", "digits": 146}], {"k": "pvchart", "digits": 146}),
        ([{"k": "base10", "a": 412, "op": "show"}, {"k": "pvchart", "digits": 412}], {"k": "pvchart", "digits": 412}),
        ([{"k": "base10", "a": 463, "op": "show"}, {"k": "pvchart", "digits": 463}], {"k": "pvchart", "digits": 463}),
        ([{"k": "base10", "a": 487, "b": 50, "op": "-"}, {"k": "pvchart", "digits": 487}], {"k": "pvchart", "digits": 487}),
        ([{"k": "base10", "a": 255, "op": "show"}, {"k": "pvchart", "digits": 255}], {"k": "pvchart", "digits": 255}),
        ([{"k": "base10", "a": 282, "b": 30, "op": "-"}, {"k": "pvchart", "digits": 282}], {"k": "pvchart", "digits": 282}),
        ([{"k": "base10", "a": 736, "op": "show"}, {"k": "pvchart", "digits": 736}], {"k": "pvchart", "digits": 736, "show": "hidden"}),
        ({"k": "coins", "bills": [10, 10, 10, 10], "coins": []}, {"k": "numberline", "from": 230, "to": 280, "step": 10, "labels": [237, 257, 277], "jumps": [[257, 277, "+20"], [277, 237, "−40"]]}),
    ],
    "exit": [
        ([{"k": "base10", "a": 523, "op": "show"}, {"k": "pvchart", "digits": 523}], {"k": "pvchart", "digits": 523}),
        ([{"k": "base10", "a": 694, "op": "show"}, {"k": "pvchart", "digits": 694}], {"k": "pvchart", "digits": 694}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 6 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'tenframe', 'count': 8, 'count2': 6, 'frames': 2}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['16 dirhams', '26 dirhams', '36 dirhams'], answer='26 dirhams', correct_when='Points to or taps 26 dirhams: 26 dirhams', tool={'k': 'coins', 'coins': [10, 10, 5, 1]}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['2:30', '3:30', '4:30'], answer='3:30', correct_when='Points to or taps 3:30: 3:30 (half past 3)', tool={'k': 'clock', 'time': '3:30'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 3 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'total': 12}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'base10', 'a': 40, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 + 20 with your number cards.', choices=[64, 65, 66], answer=65, correct_when='Shows 65 (the number cards): 65', tool={'k': 'base10', 'a': 45, 'b': 20, 'op': '+'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'base10', 'a': 342, 'op': 'show'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 342 + 20 with your number cards.', choices=[361, 362, 363], answer=362, correct_when='Shows 362 (number cards, arrow cards or base ten): 4 tens plus 2 tens is 6 tens · 342 + 20 = 362', tool={'k': 'base10', 'a': 342, 'b': 20, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 275 − 30 with your number cards.', choices=[244, 245, 246], answer=245, correct_when='Shows 245 (number cards, arrow cards or base ten): 7 tens minus 3 tens is 4 tens · 275 − 30 = 245', tool={'k': 'base10', 'a': 275, 'b': 30, 'op': '-'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tariq correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No · 0 tens · 153 − 50 = 103', tool={'k': 'base10', 'a': 153, 'b': 50, 'op': '-'}),
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[626, 627, 628], answer=627, correct_when='Points to or taps 627: 627 · decrease (by 6 tens)', tool={'k': 'base10', 'a': 687, 'b': 60, 'op': '-'}),
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[593, 594, 595], answer=594, correct_when='Points to or taps 594: 594 · increase (by 9 tens)', tool={'k': 'base10', 'a': 504, 'b': 90, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 742 + 30 with your number cards.', choices=[771, 772, 773], answer=772, correct_when='Shows 772 (number cards, arrow cards or base ten): 772 · 722', tool={'k': 'pvchart', 'digits': 742, 'show': 'hidden'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 146 + 30 with your number cards.', choices=[175, 176, 177], answer=176, correct_when='Shows 176 (number cards, arrow cards or base ten): 176', tool={'k': 'base10', 'a': 146, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 412 + 40 with your number cards.', choices=[451, 452, 453], answer=452, correct_when='Shows 452 (number cards, arrow cards or base ten): 452 · 402', tool={'k': 'pvchart', 'digits': 412, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[422, 423, 424], answer=423, correct_when='Shows 423 after the steps: 463 · 463 − 40 = 423', tool={'k': 'base10', 'a': 463, 'op': 'show'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Khawla correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No · 437 (50 is 5 tens, not 5 ones)', tool={'k': 'base10', 'a': 487, 'b': 50, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [294, 295, 296], 'answer': 295, 'card': 'number'}, {'prompt': '295 and ___.', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 295 · 70', tool={'k': 'base10', 'a': 255, 'op': 'show'}),
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[251, 252, 253], answer=252, correct_when='Points to or taps 252: 252', tool={'k': 'base10', 'a': 282, 'b': 30, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 736 − 30 with your number cards.', choices=[705, 706, 707], answer=706, correct_when='Shows 706 (number cards, arrow cards or base ten): 706 · 987', tool={'k': 'base10', 'a': 736, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 257 + 20 with your number cards.', choices=[276, 277, 278], answer=277, correct_when='Shows 277 (number cards, arrow cards or base ten): 277 · 277 − 40 = 237 riyals', tool={'k': 'base10', 'a': 257, 'op': 'show'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 523 + 40 with your number cards.', choices=[562, 563, 564], answer=563, correct_when='Shows 563 (number cards, arrow cards or base ten): 563 · 318', tool={'k': 'base10', 'a': 523, 'op': 'show'}),
        dict(mode='point', prompt='Point to the digits that stay the same.', correct_when='Points to 624 · hundreds and ones', tool={'k': 'base10', 'a': 694, 'op': 'show'}),
    ],
})
