"""G3 · Add and subtract 1s, 10s, 100s and 1,000s.
Sources: WRM Y4 Autumn Block 2 (Addition and subtraction) Step 1 teaching slides, worksheet, TA pre-teach,
answers and its Guide D teaching guide (Curriculum Hub). Mental, not the column method. Pictures are redrawn:
the Th | H | T | O chart with place value counters (change the counters in one place only) and an open number
line with the jump split into place value parts when it crosses the next hundred or thousand."""
from lessons import BOX, SBOX, choices, _gd
from defs._g3_place_value import pv4, fmt
from defs._cc_b2 import finish
from defs.g3_add_up_to_two_4_digit_numbers_no_exchange import jline, big, fr, PV, pvc
from defs._g4_fractions_b import fbars, R, C2

NL = lambda a, b, jumps, step=10: {"k": "numberline", "from": a, "to": b, "step": step, "labels": "ends", "jumps": jumps}

L = dict(
    id="G3_Add_and_subtract_1s_10s_100s_and_1000s", warm_h=30, check_h=48,
    tools=["pvchart", "numberline", "pv1", "pv10", "pv100"],
    grade="Grade 3",
    title="Add and subtract 1s, 10s, 100s and 1,000s",
    ican="I can add and subtract ones, tens, hundreds and thousands in my head.",
    ccss="3.NBT.A.2",
    wrm="WRM Year 4 · Autumn Block 2 · Step 1",
    student_intro="In this lesson we will add and subtract ones, tens, hundreds and thousands. We find which digit changes.",
    warm4=[
        dict(q=big("7 × 3 ="), a="21", slide="7 × 3 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=big("36 ÷ 9 ="), a="4", slide="36 ÷ 9 = ___", strand="Divide", when="last term", calc=True),
        dict(q=f'Circle the <b>greater</b> fraction.<div class="vis">{fbars([R(5, 3, nb=1, lab=(3, 5)), R(8, 3, nb=1, fill=C2, lab=(3, 8))], unit=220, h=40, gap=12, fs=28, bgap=10)}</div>', a="3/5",
             slide="Circle the greater fraction: 3/5 or 3/8.", strand="Fractions", when="last month"),
        dict(q=f'Round 462 to the nearest 100.{big(BOX)}', a="500", slide="Round 462 to the nearest 100.",
             strand="Rounding", when="last week"),
    ],
    prereq=[
        dict(q=big(f"627 + 30 = {BOX}"), a="657", slide="627 + 30 = ___"),
        dict(q=f'Write the number.<div class="vis">{pv4(1, 3, 4, 0, cw=84)}</div>{fr(BOX + BOX[:0])}', a="1,340", slide="What number is on the chart?"),
        dict(q=big(f"5,830 = 5,000 + 800 + {BOX}"), a="30", slide="5,830 = 5,000 + 800 + ___"),
    ],
    intro=dict(
        vocab=[("place value", "what a digit is worth from its place"),
               ("digit", "0 to 9, one symbol in a number"),
               ("exchange", "swap 10 of one place for 1 of the next place")],
        svg=pv4(6, 3, 4, 7, cw=96),
        rule="Find the place you add or subtract. Change only that digit. If it passes 9 or goes below 0, exchange.",
        stem="I add ___ tens. The tens digit goes up by ___.",
    ),
    ido=[
        dict(prompt="This is 6,347. Add 2 thousands.", svg=pv4(6, 3, 4, 7), work=big(f"6,347 + 2,000 = {BOX}"), a="8,347"),
        dict(wide=True, prompt="Add 4,745 + 500. Split the jump.", svg=jline([4745, 5045, 5245], ["+300", "+200"], boxes=(2,)),
             work=big(f"4,745 + 500 = {BOX}"), a="5,245 (4,745 + 300 = 5,045, then + 200 = 5,245)"),
        dict(prompt="This is 8,039. Subtract 3 tens.", svg=pv4(8, 0, 3, 9), work=big(f"8,039 − 30 = {BOX}"), a="8,009"),
    ],
    wedo=[
        dict(prompt="This is 5,378. Add 2 hundreds.", svg=pv4(5, 3, 7, 8), work=big(f"5,378 + 200 = {BOX}"), a="5,578"),
        dict(prompt="Work it out.", work=big(f"6,058 + 30 = {BOX}") + big(f"6,058 + 50 = {BOX}"),
             a="6,088 · 6,108"),
        dict(wide=True, prompt="Subtract 4,745 − 70. Split the jump.", svg=jline([4675, 4705, 4745], ["−30", "−40"], boxes=(0,)),
             work=big(f"4,745 − 70 = {BOX}"), a="4,675 (4,745 − 40 = 4,705, then − 30 = 4,675)"),
        dict(prompt="Noor says, “I take 10 away from 2,562 again and again. Only the tens digit changes.” Is Noor correct?",
             work=choices(["Yes", "No"]) + big(f"2,562 − 70 = {BOX}"),
             a="No. 2,562 − 70 = 2,492: the hundreds digit changes too."),
    ],
    youdo=[
        dict(stars=1, prompt="This is 3,425. Add 3 ones.", svg=pv4(3, 4, 2, 5), work=big(f"3,425 + 3 = {BOX}"), a="3,428"),
        dict(stars=1, prompt="Work it out.", work=big(f"5,378 + 20 = {BOX}") + big(f"5,378 + 2,000 = {BOX}"), a="5,398 · 7,378"),
        dict(stars=1, prompt="Work it out.", work=big(f"5,378 − 60 = {BOX}") + big(f"5,378 − 300 = {BOX}"), a="5,318 · 5,078"),
        dict(stars=2, prompt="Add 100 to each number. Circle the numbers where the thousands digit changes.",
             work=choices(["2,450", "3,928", "4,180", "5,905", "972"]), a="3,928 (4,028), 5,905 (6,005) and 972 (1,072)"),
        dict(stars=2, prompt="Ali has QR 1,342. He gets QR 500 more. How much money does Ali have now?",
             work=fr(f"QR {BOX}"), a="QR 1,842"),
        dict(stars=2, prompt="Find the missing numbers.", work=big(f"6,951 − {BOX} = 6,921") + big(f"1,706 + {BOX} = 1,766"), a="30 · 60"),
        dict(stars=3, wide=True, prompt="Add 3,812 + 1,400. Add 1,000. Then add 400.", svg=jline([3812, 4812, 5212], ["+1,000", "+400"], boxes=(1, 2)),
             work=big(f"3,812 + 1,400 = {BOX}"), a="5,212 (3,812 + 1,000 = 4,812, then + 400 = 5,212)"),
        dict(stars=3, prompt="1. Work it out. 2. Circle the places that change.", work=big(f"4,958 + 50 = {BOX}") + choices(["thousands", "hundreds", "tens", "ones"]),
             a="5,008: the thousands, hundreds and tens change."),
    ],
    exit=[
        dict(prompt="Work it out.", work=big(f"3,825 + 400 = {BOX}"), a="4,225"),
        dict(prompt="Work it out.", work=big(f"3,825 − 50 = {BOX}"), a="3,775"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 2 · Step 1 · Add and subtract 1s, 10s, 100s and 1,000s"
L["guide_url"] = "https://drive.google.com/file/d/1GISJILOcZT0RJc81-SGjRgdWFIbYqSgm/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Adding or subtracting ones, tens, hundreds or thousands changes the digit in that one place, unless it passes the next hundred or thousand: “I add ___ tens. The tens digit goes up by ___.”</p>
<div class="dnm"><b>Do not miss:</b> say the value, not the digit (“3 tens”, not “3”). When a place passes 9 (4,958 + 50), an exchange changes the next place too. This is mental: no column method today.</div>
<h4>Key model</h4><p>The Th | H | T | O chart with place value counters: add or take counters in one place only. Then an open number line, the jump split into place value parts.</p>
<h4>Avoid</h4><p>The column method (next lesson). Saying a change “never” affects the next place.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Rotate: multiply, divide, fractions, rounding.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Add tens to a 3-digit number: 627 + 30.</li><li>Read a 4-digit number on the chart: 1,340.</li><li>Partition: 5,830 = 5,000 + 800 + 30.</li></ul>
<div class="dnm"><b>Gate:</b> if 627 + 30 is not secure, run the TA pre-teach: 627 + 3 tens on the chart, and 410 − 50 with an exchange.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>place value</b> = what a digit is worth from its place</li><li><b>digit</b> = 0 to 9, one symbol in a number</li><li><b>exchange</b> = swap 10 of one place for 1 of the next place</li></ul>
<h4>Teacher words</h4><ul><li>“Which place am I changing?”</li><li>“Will the tens digit go up or down? By how much?”</li><li>“Which digits stay the same? Why?”</li><li>“Did we pass the next hundred? What happens then?”</li></ul>
<h4>Routine</h4><p>Read the number, name the place, move counters in that place, say the stem, write the new number.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>6,347 + 2,000 on the chart: only the thousands change.</li><li>4,745 + 500 on a number line: + 300 to 5,045, then + 200.</li><li>8,039 − 30: “3 tens take away 3 tens is 0 tens”; the 0 holds the place.</li></ol>
<h4>Watch for</h4><ul><li><b>Changing the wrong place:</b> “Point to the hundreds. Take 3 hundreds from there only.”</li><li><b>Saying “3” for 3 tens:</b> chorus “3 tens is 30”.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A names the place; partner B moves the counters and says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>The tens pass 9 (6,058 + 50):</b> “10 tens make 1 hundred. Exchange.”</li><li><b>Noor:</b> “Keep taking 10: does the hundreds digit change at 2,500?”</li></ul>
<h4>If stuck</h4><p>Use a 3-digit number (627 + 30) first, then go back to 4 digits.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Place value charts and counters on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: add and subtract on the chart and say which digit changes. Leave the number line problems and 4,958 + 50 until the chart is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3,825 + 400 = 4,225. Shows: adds hundreds; the hundreds pass 9.</li><li>3,825 − 50 = 3,775. Shows: subtracts tens with an exchange.</li></ul>
<h4>Show call</h4><p>True or false: “Adding 100 to 1,950 changes the thousands digit.” (True: 2,050.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I add ___ tens. The tens digit goes up by ___.” “The ones stay the same because I added tens.”</p><h4>Support</h4><p>A Th | H | T | O chart, place value counters and blank number lines.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Review, not today's lesson. Rotate: multiply, divide, fractions, rounding.",
    ell="Point to the key word in each box: “greater”, “nearest”.",
    tier2="Read the boxes aloud. Have a multiplication chart, fraction strips and a number line to 1,000.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = _gd(intro="In this lesson we will add and subtract ones, tens, hundreds and thousands. We find which digit changes.",
    point="Adding tens only adds counters to the tens, so the other digits stay the same, until 10 tens make a hundred.",
    ell="Pre-teach place value, digit, exchange. Say the value: “add 3 tens”, not “add 3”.",
    student="“I add ___ tens. The tens digit goes up by ___.” Choral, partner, alone.",
    tier2="Concrete first: real counters on a printed chart. Move counters in one place only.",
    watch="Students who change the wrong digit. Response: “Which place did we add? Point to it.”")

finish(L, {
    "prereq": [
        dict(intro="In this problem we add 3 tens to 627.", point="Only the tens digit changes: 2 tens and 3 tens is 5 tens.",
             steps=["Find the tens digit: 2.", "Add 3 tens: 5 tens.", "Write 657."],
             ell="Frame: “I add 3 tens. The tens digit goes up by 3.”", tier2="Counters on a H T O chart.",
             watch="Writing 927 (adding to the hundreds). Response: “30 is 3 tens. Which place?”", tools=[PV(627)],
             stuck="Gate: run the TA pre-teach first."),
        dict(intro="In this problem we read the number on the chart.", point="1 thousand, 3 hundreds, 4 tens, 0 ones: 1,340.",
             steps=["Count the thousands: 1.", "Hundreds: 3. Tens: 4.", "Ones: none, write 0."],
             ell="Point and name each place.", tier2="Count the counters in each place aloud.",
             watch="Writing 134. Response: “No ones? Write 0 to hold the place.”", tools=[PV(1340)]),
        dict(intro="In this problem we partition 5,830.", point="The 3 is in the tens: 30.",
             steps=["5,000 is the thousands.", "800 is the hundreds.", "The 3 tens is 30."],
             ell="Frame: “The 3 is worth ___.”", tier2="Write 5,830 in a place value chart.",
             watch="Writing 3. Response: “3 tens. What is it worth?”", tools=[PV(5830)]),
    ],
    "ido": [
        dict(intro="In this problem we add 2 thousands to 6,347.", point="Add counters in the thousands only: 8,347.",
             steps=["Point to the thousands: 6.", "Add 2 thousand counters: 8.", "The other digits stay the same.", "Read 8,347."],
             say="“Which place am I changing? The thousands.”", student="“I add 2 thousands. The thousands digit goes up by 2.”",
             ell="Gesture “up” with a hand.", tier2="Move 2 real counters into the thousands.",
             watch="Writing 6,349 (adding to the ones). Response: “2,000 is 2 thousands.”", tools=[PV(6347)]),
        dict(intro="In this problem we add 500 to 4,745 on a number line.", point="The jump passes 5,000, so split it: + 300 to 5,045, then + 200.",
             steps=["Start at 4,745.", "Jump + 300 to 5,045.", "Jump + 200 to 5,245.", "300 + 200 = 500."],
             say="“How far to 5,000? Then how much more?”", student="“4,745 add 500 is 5,245.”",
             ell="Point to each jump as you say it.", tier2="Write the two jumps first: 300 and 200.",
             watch="Writing 4,245 (only the hundreds digit 7 + 5 = 12, the 1 lost). Response: “7 hundreds and 5 hundreds is 12 hundreds. Exchange 10 hundreds.”",
             tools=[NL(4700, 5300, [[4745, 5045, "+300"], [5045, 5245, "+200"]], step=100)]),
        dict(intro="In this problem we subtract 3 tens from 8,039.", point="3 tens take away 3 tens is 0 tens: 8,009.",
             steps=["Point to the tens: 3.", "Take away 3 tens.", "0 tens: write 0.", "Read 8,009."],
             say="“3 tens take away 3 tens is 0 tens.”", student="“The tens digit goes down by 3. It is 0.”",
             ell="Gesture “down”. Frame: “The ___ digit goes down by ___.”", tier2="Take 3 real counters out.",
             watch="Writing 809 (no placeholder). Response: “No tens? Write 0 to hold the place.”", tools=[PV(8039)]),
    ],
    "wedo": [
        dict(intro="In this problem we add 2 hundreds to 5,378.", point="Only the hundreds change: 5,578.",
             steps=["Find the hundreds: 3.", "Add 2 hundreds: 5.", "Read 5,578."],
             ell="Partners: A names the place, B says the stem.", tier2="Counters on the chart.",
             watch="Writing 7,378. Response: “200 is 2 hundreds, not 2 thousands.”", tools=[PV(5378)]),
        dict(intro="In this problem we add tens to 6,058.", point="5 tens and 3 tens is 8 tens. 5 tens and 5 tens is 10 tens: exchange for 1 hundred.",
             steps=["6,058 + 30: tens 5 + 3 = 8: 6,088.", "6,058 + 50: tens 5 + 5 = 10 tens.", "Exchange 10 tens for 1 hundred: 6,108."],
             ell="Chorus: “The tens digit goes up by ___.” Then: “I can exchange 10 tens for 1 hundred.”", tier2="Count on in tens from 6,058 with counters.",
             watch="Writing 6,0108 for 6,058 + 50. Response: “10 tens is 1 hundred. Exchange.”", tools=[PV(6058)]),
        dict(intro="In this problem we subtract 70 from 4,745 on a number line.", point="Split the jump back: − 40 to 4,705, then − 30 to 4,675.",
             steps=["Start at 4,745.", "Jump − 40 to 4,705.", "Jump − 30 to 4,675.", "40 + 30 = 70."],
             ell="Frame: “4,745 take away 70 is ___.”", tier2="Write the two jumps first: 40 and 30.",
             watch="Writing 4,775 (adding). Response: “Subtract: do we jump left or right?”",
             tools=[NL(4600, 4800, [[4745, 4705, "−40"], [4705, 4675, "−30"]])]),
        dict(intro="In this problem we check Noor.", point="Keep taking 10: at 2,500 the hundreds change (2,562 − 70 = 2,492).",
             steps=["Count back in tens: 2,552, 2,542 ... 2,502, 2,492.", "Look at the hundreds: 5 then 4.", "Circle No."],
             say="“Does the hundreds digit change?”", student="“No. The hundreds change at 2,492.”",
             ell="Frame: “Noor is not correct because ___.”", tier2="Count back in tens on a number line.",
             watch="Agreeing with Noor. Response: “Count back past 2,500. What happens?”", tools=[PV(2562)],
             reveals="Whether the student sees an exchange across a hundred."),
    ],
    "youdo": [
        dict(intro="In this problem we add 3 ones to 3,425.", point="Only the ones change: 3,428.",
             steps=["1. Find the ones: 5.", "2. Add 3: 8.", "3. Write 3,428."],
             tell="“3 is 3 ones. Change the ones only.”", ell="Frame: “The ones digit goes up by 3.”",
             tier2="Add 3 counters.", watch="Writing 6,425. Response: “Which place is 3?”", tools=[PV(3425)]),
        dict(intro="In this problem we add 20 and 2,000 to 5,378.", point="20 changes the tens. 2,000 changes the thousands.",
             steps=["1. 20 is 2 tens: tens 7 + 2 = 9.", "2. 2,000 is 2 thousands: 5 + 2 = 7.", "3. Write 5,398 and 7,378."],
             tell="“Say the value first: 2 tens or 2 thousands?”", ell="Frame: “I add ___. The ___ digit goes up by ___.”",
             tier2="Use the chart from the We Do.", watch="Mixing the places. Response: “Count the zeros: 20 or 2,000?”", tools=[PV(5378)]),
        dict(intro="In this problem we subtract 60 and 300 from 5,378.", point="60 changes the tens. 300 changes the hundreds.",
             steps=["1. 60 is 6 tens: 7 − 6 = 1.", "2. 300 is 3 hundreds: 3 − 3 = 0.", "3. Write 5,318 and 5,078."],
             tell="“The 0 holds the place in 5,078.”", ell="Frame: “The ___ digit goes down by ___.”",
             tier2="Take away counters on the chart.", watch="Writing 578. Response: “No hundreds? Write 0.”", tools=[PV(5378)]),
        dict(intro="In this problem we add 100 and find when the thousands change.", point="The thousands change when the hundreds digit is 9.",
             steps=["1. Look at each hundreds digit.", "2. Is it 9? Then 10 hundreds make 1 thousand.", "3. Circle 3,928, 5,905 and 972."],
             tell="“Look for a 9 in the hundreds.”", ell="Frame: “The hundreds digit is 9, so ___.”",
             tier2="Add 100 to one number at a time on the chart.", watch="Missing 972. Response: “972 + 100 = 1,072. Is there a thousand now?”",
             tools=[PV(3928)], reveals="Sees the exchange from hundreds to thousands."),
        dict(intro="In this problem we find how much money Ali has.", point="Add 5 hundreds: QR 1,842.",
             steps=["1. 500 is 5 hundreds.", "2. Hundreds: 3 + 5 = 8.", "3. Write QR 1,842."],
             tell="“Gets more: add.”", ell="Pre-teach “gets more”. Frame: “Ali has QR ___.”",
             tier2="Play QR 100 notes.", watch="Writing QR 6,342. Response: “500 is 5 hundreds.”", tools=[PV(1342)]),
        dict(intro="In this problem we find the missing numbers.", point="Compare the digits: the tens change by 3, then by 6.",
             steps=["1. 6,951 and 6,921: the tens go from 5 to 2.", "2. That is 3 tens: 30.", "3. 1,706 and 1,766: the tens go from 0 to 6: 60."],
             tell="“Find the digit that changed.”", ell="Frame: “The ___ digit changed by ___.”",
             tier2="Write both numbers in a chart, one above the other.", watch="Writing 3 not 30. Response: “3 tens is worth 30.”",
             tools=[PV(6951)]),
        dict(intro="In this problem we add 1,400 in two jumps.", point="Add 1,000, then 400: 4,812, then 5,212.",
             steps=["1. 3,812 + 1,000 = 4,812.", "2. 4,812 + 400 = 5,212.", "3. Write 5,212."],
             tell="“Thousands first. Then hundreds.”", ell="Frame: “I add 1,000. Then I add 400.”",
             tier2="Counters: add 1 thousand, then 4 hundreds.", watch="Writing 4,212. Response: “8 hundreds and 4 hundreds is 12 hundreds. Exchange.”",
             tools=[NL(3800, 5300, [[3812, 4812, "+1,000"], [4812, 5212, "+400"]], step=100)], reveals="Splits a jump by place value."),
        dict(intro="In this problem we add 50 to 4,958 and find the places that change.", point="5 tens and 5 tens make 10 tens: exchange. 5,008.",
             steps=["1. Tens: 5 + 5 = 10 tens.", "2. Exchange 10 tens for 1 hundred: 10 hundreds.", "3. Exchange 10 hundreds for 1 thousand.", "4. 5,008: thousands, hundreds, tens change."],
             tell="“Watch for 10. Then exchange.”", ell="Frame: “I can exchange ___ for ___.”",
             tier2="Counters on the chart; exchange with real counters.", watch="Writing 4,9108 or 4,908. Response: “10 tens: exchange for 1 hundred.”",
             tools=[PV(4958)], reveals="Understands a chain of exchanges."),
    ],
    "exit": [
        dict(intro="In this problem we add 400 to 3,825.", point="8 hundreds and 4 hundreds is 12 hundreds: 4,225.",
             ell="Read the problem aloud once.", tier2="Allow a chart and counters.",
             watch="Writing 3,225 or 7,825. Note it.", reveals="Adds hundreds across a thousand.", tools=[PV(3825)]),
        dict(intro="In this problem we subtract 50 from 3,825.", point="2 tens take away 5 tens needs an exchange: 3,775.",
             ell="Point to “−”: subtract.", tier2="Allow a chart and counters.",
             watch="Writing 3,875 or 3,325. Note it.", reveals="Subtracts tens with an exchange.", tools=[PV(3825)]),
    ],
})
