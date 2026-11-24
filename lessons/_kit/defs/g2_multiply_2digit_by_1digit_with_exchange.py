"""G2 · Multiply a 2-digit number by a 1-digit number - with exchange (support block).
Sources: WRM Y3 Spring Block 1 Step 5 teaching slides, worksheet, answers, TA pre-teach and TA worksheet, true or
false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: a Tens, Ones chart with
one row of place value counters for each group, a partition tree (tens and ones), labeled jars and digit cards.
Method as WRM: partition into tens and ones, multiply each part, add the parts; exchange 10 ones for 1 ten."""
import svg
from lessons import yes_no, _gd, coins_svg
from defs._yb03 import eq, eqs, calc, picks, W, to_chart as _tc, split_tree, jars, pv3, shown, _w


def to_chart(*a, **k):
    return shown(_tc(*a, **k))


L = dict(
    id="G2_Multiply_a_2digit_number_by_a_1digit_number_with_exchange", warm_h=30, check_h=48,
    tools=["pvchart", "equalgroups", "partwhole", "multchart", "array"],
    grade="Grade 2",
    title="Multiply a 2-digit number by a 1-digit number - with exchange",
    ican="I can multiply a 2-digit number by a 1-digit number. I can exchange 10 ones for 1 ten.",
    ccss="3.OA.B.5, 4.NBT.B.5",
    wrm="WRM Year 3 · Spring Block 1 · Step 5",
    warm_domains=["Add", "Place value", "Money", "Time"],
    prereq=[
        dict(q=calc("4 × 3"), a="12", slide="4 × 3 = ___", calc=True),
        dict(q=calc("4 × 30"), a="120", slide="4 × 30 = ___", calc=True),
        dict(q=calc("23 × 2"), a="46", slide="23 × 2 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("multiply", "equal groups (×)"), ("partition", "split into tens and ones"), ("exchange", "swap 10 ones for 1 ten")],
        svg=to_chart(3, 2, 6),
        rule="26 × 3: partition 26 into 20 and 6. 6 × 3 = 18. 20 × 3 = 60. 60 + 18 = 78. 18 ones: exchange 10 ones for 1 ten.",
        stem="___ × ___ = ___. ___ × ___ = ___. ___ + ___ = ___.",
    ),
    ido=[
        dict(wide=True, multistep=False, prompt="Each shelf has 24 rolls. There are 4 shelves. Find how many rolls.",
             svg=svg.side_by_side(to_chart(4, 2, 4), split_tree(24, 20, 4), gap=40),
             work=eqs("4 × 4 = {B}{SP}20 × 4 = {B}", "{B} + {B} = {B}"), a="4 × 4 = 16, 20 × 4 = 80, 80 + 16 = 96 rolls",
             notes="DO: Partition 24 into 20 and 4. SAY: '4 rows of 4 ones: 16 ones. 4 rows of 2 tens: 8 tens, 80.' ASK: '16 ones. Can we exchange?' (10 ones for 1 ten.) SAY: '80 + 16 = 96.'"),
        dict(wide=True, prompt="Work out 26 × 3.", svg=to_chart(3, 2, 6),
             work=eqs("6 × 3 = {B}{SP}20 × 3 = {B}", "{B} + {B} = {B}"), a="6 × 3 = 18, 20 × 3 = 60, 60 + 18 = 78",
             notes="THINK ALOUD: 'Ones first: 3 rows of 6 ones is 18 ones. That is more than 9, so I exchange 10 ones for 1 ten: 1 ten and 8 ones.' 'Tens: 3 rows of 2 tens is 6 tens, 60.' SAY: '60 + 18 = 78.'"),
    ],
    wedo=[
        dict(wide=True, prompt="Work out 4 × 15.", svg=to_chart(4, 1, 5),
             work=eqs("4 × 5 = {B}{SP}4 × 10 = {B}", "{B} + {B} = {B}"), a="4 × 5 = 20, 4 × 10 = 40, 40 + 20 = 60",
             notes="ASK: 'How many ones in all?' (20.) 'Exchange: 20 ones is 2 tens.' 'How many tens?' (4 + 2 = 6.) SAY: '4 × 15 = 60.'"),
        dict(wide=True, prompt="Write the multiplication shown.", svg=to_chart(5, 3, 2),
             work=eq("{B} × {B} = {B}"), a="32 × 5 = 160",
             notes="ASK: 'What number is in each row?' (32.) 'How many rows?' (5.) Partners: '5 × 2 = 10, 5 × 30 = 150, 150 + 10 = 160.'"),
        dict(prompt="Use the partition to work out 14 × 4.", svg=split_tree(14, 10, 4),
             work=eqs("10 × 4 = {B}", "4 × 4 = {B}", "14 × 4 = {B}"), a="40 · 16 · 56",
             notes="SAY: '14 is 10 and 4.' Multiply each part by 4: 40 and 16. ASK: 'How do we join the parts?' (Add: 40 + 16 = 56.)"),
        dict(prompt="Tiny says 25 × 3 = 615. Is Tiny correct?",
             svg=svg.speech("Tiny", "25 × 3 = 615", 220), work=yes_no() + eq("25 × 3 = {B}"), a="No. 15 ones must be exchanged: 60 + 15 = 75",
             notes="ASK: 'What is 5 × 3?' (15.) '20 × 3?' (60.) SAY: 'Tiny wrote 6 and 15 side by side. We add the parts: 60 + 15 = 75.'"),
    ],
    youdo=[
        dict(stars=1, wide=True, multistep=False, prompt="There are 23 marbles in each jar. There are 5 jars. Find how many marbles.",
             svg=jars(5, "23"), work=eqs("5 × 3 = {B}{SP}5 × 20 = {B}", "{B} + {B} = {B}"), a="5 × 3 = 15, 5 × 20 = 100, 100 + 15 = 115 marbles"),
        dict(stars=1, prompt="Work out 3 × 24.", svg=to_chart(3, 2, 4), work=eqs("3 × 4 = {B}", "3 × 20 = {B}", "3 × 24 = {B}"), a="12 · 60 · 72"),
        dict(stars=1, prompt="Work out 35 × 4.", svg=to_chart(4, 3, 5), work=eqs("4 × 5 = {B}", "4 × 30 = {B}", "35 × 4 = {B}"), a="20 · 120 · 140"),
        dict(stars=2, prompt="Work out.", work=calc("3 × 17"), calc=True, a="51"),
        dict(stars=2, prompt="Work out.", work=calc("34 × 4"), calc=True, a="136"),
        dict(stars=2, prompt="Work out.", work=calc("25 × 5"), calc=True, a="125"),
        dict(stars=3, prompt="Find the missing number.", work=eq("22 × {B} = 88"), a="4"),
        dict(stars=3, wide=True, prompt="Use 3 of the digit cards. Make a 2-digit × 1-digit multiplication. Work it out.",
             svg=svg.digit_cards([1, 2, 5]), work=eq("{B}{B} × {B} = {B}"),
             a="Many answers, e.g. 25 × 1 = 25, 12 × 5 = 60, 15 × 2 = 30, 21 × 5 = 105, 51 × 2 = 102, 52 × 1 = 52"),
    ],
    exit=[
        dict(wide=True, prompt="Work out 27 × 3.", work=eqs("7 × 3 = {B}{SP}20 × 3 = {B}", "27 × 3 = {B}"), a="21 · 60 · 81"),
        dict(wide=True, prompt="Work out.", work=calc("45 × 3"), calc=True, a="135"),
    ],
)

L["warm4"] = [
    W(calc("45 + 8"), "53", "45 + 8 = ___", "Add", "fluency", calc=True),
    W(f'Write the number.<div class="vis">{shown(pv3(4, 0, 6, r=15))}</div>' + eq("{B}"), "406", "Write the number: 4 hundreds, 0 tens, 6 ones. ___", "Place value", "last month"),
    W(f'Count the money.<div class="vis">{coins_svg([50, 25, 5], grade="Grade 2")}</div>' + eq("{B} dirhams"), "80 dirhams",
      "Count the money: 50 dh, 25 dh, 5 dh. ___ dirhams", "Money", "last term"),
    W(f'Write the time.<div class="vis">{svg.clock(2, 30)}</div>' + picks("half past 2", "2 o’clock"), "half past 2",
      "Write the time. Half past 2 or 2 o’clock?", "Time", "last week"),
]
L["student_intro"] = "In this lesson we will multiply a 2-digit number by a 1-digit number. We will exchange 10 ones for 1 ten."

# ---------- Guide D (Y3 Spr B1 Step 5), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 1 · Step 5 · Multiply a 2-digit number by a 1-digit number - with exchange"
L["guide_url"] = "https://drive.google.com/file/d/1YsucYXiBWLFcvZomXOr8yOaXcoO7CB_w/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Partition the 2-digit number into tens and ones, multiply each part, then add; when there are 10 or more ones, exchange 10 ones for 1 ten: “___ × ___ = ___. ___ × ___ = ___. ___ + ___ = ___.”</p>
<div class="dnm"><b>Do not miss:</b> multiply BOTH parts, then ADD the parts (25 × 3 is 60 + 15 = 75, not 615).</div>
<h4>Key model</h4><p>A Tens, Ones chart with one row of counters for each group, and the partition tree.</p>
<h4>Avoid</h4><p>“Carry” (say exchange). Rushing to a written method before the chart.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, place value, money, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>4 × 3 = 12.</li><li>4 × 30 = 120.</li><li>23 × 2 = 46 (no exchange).</li></ul>
<div class="dnm"><b>Gate:</b> students need the 2, 3, 4, 5 and 10 times tables and × 10s (4 × 30). If not, run the TA pre-teach first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>multiply</b> = equal groups (×)</li><li><b>partition</b> = split into tens and ones</li><li><b>exchange</b> = swap 10 ones for 1 ten</li></ul>
<h4>Teacher words</h4><ul><li>“Partition the number. Multiply the ones. Multiply the tens.”</li><li>“Do we have 10 or more ones? Exchange 10 ones for 1 ten.”</li><li>“How do we join the parts?”</li></ul>
<h4>Routine</h4><p>Build it, partition, multiply the ones, multiply the tens, exchange, add.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Build each group as a row in the chart.</li><li>Ones × the number; tens × the number.</li><li>Exchange 10 ones for 1 ten.</li><li>Add the parts.</li></ol>
<h4>Watch for</h4><ul><li><b>Multiplying only the ones:</b> “Every row has tens too.”</li><li><b>Writing 18 ones as 18 in the ones place:</b> “Exchange 10 ones for 1 ten.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A multiplies the ones, partner B the tens; together they add.</p>
<h4>Watch for</h4><ul><li><b>615 for 25 × 3:</b> “Add the parts: 60 + 15.”</li><li><b>Reading the chart rows as the number:</b> “What is in one row?”</li></ul>
<h4>If stuck</h4><p>Build it with place value counters and exchange for real.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters, a Tens, Ones chart and a multiplication chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: the marbles, the chart problems and one bare calculation. Leave the missing number and digit cards until the method is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>27 × 3: 21, 60, 81. Shows: multiplies both parts and adds.</li><li>45 × 3 = 135. Shows: exchange in the ones and in the tens.</li></ul>
<h4>Show call</h4><p>Show 18 × 4. “Partition, multiply, add. Where do we exchange?” (32 ones: 3 tens 2 ones; 40 + 32 = 72.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ ones × ___ = ___ ones.” “___ tens × ___ = ___ tens.” “I exchange 10 ones for 1 ten.”</p><h4>Support</h4><p>Place value counters, a Tens, Ones chart and a multiplication chart.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have base 10, play dirham coins (1, 5, 10, 25, 50 dh) and a clock on the table.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: multiply, partition, exchange.",
    point="26 × 3 is 3 groups of 26. Each group has 2 tens and 6 ones, so we multiply the tens and the ones and add them.",
    ell="Pre-teach 3 words only. Gesture “partition”: hands pulling apart. “Exchange”: swap 10 red counters for 1 yellow.",
    student="“6 × 3 = 18. 20 × 3 = 60. 60 + 18 = 78.” Rehearse: choral, partner, on your own.",
    tier2="Model first: build 3 rows of 26 with counters; exchange 10 ones for 1 ten for real.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find 4 × 3.", steps=["4 groups of 3.", "Count in 3s: 3, 6, 9, 12.", "Write 12."],
        tools=[{"k": "multchart", "col": 3, "hit": [4, 3]}], point="A times-table fact we use for the ones.", say="“4 groups of 3?”",
        ell="Frame: “4 groups of 3 is ___.”", tier2="Count in 3s on fingers.", watch="Writing 7. Response: “Times means groups.”",
        stuck="Gate: if the facts are not secure, run the TA pre-teach first."),
    _gd(intro="In this problem we find 4 × 30.", steps=["30 is 3 tens.", "4 × 3 tens = 12 tens.", "12 tens = 120."],
        tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 120}], point="4 × 3 tens = 12 tens = 120.", say="“How many tens?”",
        ell="Frame: “4 × 3 tens is ___ tens.”", tier2="Use 10 counters: 4 rows of 3 tens.", watch="Writing 12. Response: “12 tens. What is that worth?”"),
    _gd(intro="In this problem we find 23 × 2.", steps=["3 × 2 = 6.", "20 × 2 = 40.", "40 + 6 = 46."],
        tools=[{"k": "pvchart", "digits": 46}], point="Multiply the tens and the ones, then add (no exchange).", say="“Partition 23.”",
        ell="Frame: “20 × 2 is ___. 3 × 2 is ___.”", tier2="Build 2 rows of 23.", watch="Writing 43 (only the ones doubled). Response: “Double the tens too.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem there are 4 shelves of 24 rolls.",
        steps=["Partition 24 into 20 and 4.", "Ones: 4 × 4 = 16.", "Tens: 20 × 4 = 80.", "Add: 80 + 16 = 96."],
        tools=[{"k": "equalgroups", "groups": 4, "each": 24, "total": "?", "answer": 96}, {"k": "pvchart", "digits": 96}],
        point="Each shelf is a row of 2 tens and 4 ones, so 4 shelves give 4 lots of each part.", say="“How many ones in all? Can we exchange?”",
        student="“4 × 4 = 16. 20 × 4 = 80. 80 + 16 = 96.”",
        ell="Point to one row: “one shelf, 24.” Frame: “4 × 4 is ___.”", tier2="Build 4 rows of 24 with counters.",
        watch="Writing 84 (multiplying only the ones). Response: “Every row has 2 tens too.”"),
    _gd(intro="In this problem we work out 26 × 3.",
        steps=["Ones: 6 × 3 = 18.", "18 ones: exchange 10 ones for 1 ten.", "Tens: 20 × 3 = 60.", "Add: 60 + 18 = 78."],
        tools=[{"k": "pvchart", "digits": 78}, {"k": "multchart", "col": 3, "hit": [6, 3]}],
        point="18 ones is more than 9, so 10 ones become 1 ten; the value does not change.", say="“Do we have 10 or more ones?”",
        student="“6 × 3 = 18. 20 × 3 = 60. 60 + 18 = 78.”",
        ell="Gesture “exchange”: swap 10 red counters for 1 yellow.", tier2="Exchange real counters on a chart.",
        watch="Writing 618. Response: “Add the parts: 60 + 18.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we work out 4 × 15.",
        steps=["Ones: 4 × 5 = 20.", "20 ones = 2 tens.", "Tens: 4 × 10 = 40.", "Add: 40 + 20 = 60."],
        tools=[{"k": "pvchart", "digits": 60}], point="20 ones exchange for 2 tens, so the ones place becomes 0.", say="“How many tens after the exchange?”",
        student="“4 × 15 = 60.”", ell="Frame: “20 ones is ___ tens.”", tier2="Exchange real counters.",
        watch="Writing 420. Response: “Add the parts: 40 + 20.”"),
    _gd(intro="In this problem we write the multiplication from the chart.",
        steps=["One row: 3 tens and 2 ones, 32.", "Count the rows: 5.", "5 × 2 = 10. 5 × 30 = 150.", "150 + 10 = 160. Write 32 × 5 = 160."],
        tools=[{"k": "pvchart", "digits": 160}], point="One row is one group; the number of rows is how many groups.", say="“What is in one row?”",
        student="“32 × 5 = 160.”", ell="Frame: “There are ___ rows of ___.”", tier2="Cover all rows but one.",
        watch="Writing 5 × 5. Response: “What number is in one row?”"),
    _gd(intro="In this problem we use a partition tree.",
        steps=["14 is 10 and 4.", "10 × 4 = 40.", "4 × 4 = 16.", "40 + 16 = 56."],
        tools=[{"k": "partwhole", "whole": 14, "parts": [10, 4]}, {"k": "multchart", "col": 4, "hit": [4, 4]}],
        point="4 groups of 14 is 4 groups of 10 and 4 groups of 4, so we multiply each part, then add.", say="“How do we join the parts?”",
        student="“10 × 4 = 40. 4 × 4 = 16. 14 × 4 = 56.”", ell="Frame: “14 is ___ and ___.”", tier2="Build 4 rows of 14.",
        watch="Writing 44 (40 + 4). Response: “Multiply the 4 ones by 4 too.”"),
    _gd(intro="In this problem we check Tiny's answer.",
        steps=["5 × 3 = 15.", "20 × 3 = 60.", "Add: 60 + 15 = 75.", "Tiny wrote 6 and 15 side by side. Circle No."],
        tools=[{"k": "pvchart", "digits": 75}], point="The parts are added, not written side by side; 15 ones is 1 ten and 5 ones.", say="“How do we join 60 and 15?”",
        student="“Tiny is not correct. 25 × 3 = 75.”", ell="Pre-teach “correct”. Frame: “Tiny is not correct because ___.”", tier2="Build 3 rows of 25.",
        watch="Agreeing with Tiny. Response: “Is 615 close to 3 groups of 25?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem there are 5 jars of 23 marbles.", steps=["5 × 3 = 15.", "5 × 20 = 100.", "100 + 15 = 115."],
        tools=[{"k": "equalgroups", "groups": 5, "each": 23, "total": "?", "answer": 115}], point="Multiply the ones and the tens, then add.",
        tell="“Each jar has 2 tens and 3 ones.”", ell="Frame: “5 × 3 is ___.”", tier2="Build 5 rows of 23.",
        watch="Writing 1015. Response: “Add 100 and 15.”"),
    _gd(intro="In this problem we work out 3 × 24.", steps=["3 × 4 = 12.", "3 × 20 = 60.", "60 + 12 = 72."],
        tools=[{"k": "pvchart", "digits": 72}], point="12 ones: exchange 10 ones for 1 ten.", tell="“Multiply the ones first.”",
        ell="Frame: “3 × 4 is ___.”", tier2="Use the chart and counters.", watch="Writing 612. Response: “Add the parts.”"),
    _gd(intro="In this problem we work out 35 × 4.", steps=["4 × 5 = 20.", "4 × 30 = 120.", "120 + 20 = 140."],
        tools=[{"k": "pvchart", "digits": 140}], point="Tens can make a hundred: 12 tens = 120.", tell="“12 tens is 1 hundred and 2 tens.”",
        ell="Frame: “4 × 30 is ___.”", tier2="Use the chart and counters.", watch="Writing 1220. Response: “Add 120 and 20.”"),
    _gd(intro="In this problem we work out 3 × 17 on the grid.", steps=["Partition: 10 and 7.", "7 × 3 = 21.", "10 × 3 = 30.", "30 + 21 = 51."],
        tools=[{"k": "pvchart", "digits": 51}, {"k": "multchart", "col": 3, "hit": [7, 3]}], point="★★ Partition, multiply, add.",
        tell="“Write the parts on the grid first.”", ell="Frame: “7 × 3 is ___.”", tier2="Use a partition tree.",
        watch="Writing 321. Response: “Add the parts.”"),
    _gd(intro="In this problem we work out 34 × 4 on the grid.", steps=["Partition: 30 and 4.", "4 × 4 = 16.", "30 × 4 = 120.", "120 + 16 = 136."],
        tools=[{"k": "pvchart", "digits": 136}], point="★★ Exchange in the ones and in the tens.", tell="“Line up ones under ones.”",
        ell="Frame: “30 × 4 is ___.”", tier2="Use a partition tree.", watch="Writing 1216. Response: “Add 120 and 16.”"),
    _gd(intro="In this problem we work out 25 × 5 on the grid.", steps=["Partition: 20 and 5.", "5 × 5 = 25.", "20 × 5 = 100.", "100 + 25 = 125."],
        tools=[{"k": "pvchart", "digits": 125}], point="★★ Partition, multiply, add.", tell="“25 ones: exchange 20 ones for 2 tens.”",
        ell="Frame: “20 × 5 is ___.”", tier2="Count in 5s for 5 × 5.", watch="Writing 10025. Response: “Add the parts.”"),
    _gd(intro="In this problem we find the missing number.", steps=["22 × ? = 88.", "Ones: 2 × 4 = 8.", "Tens: 20 × 4 = 80.", "Write 4."],
        tools=[{"k": "multchart", "col": 2}], point="★★★ Think about each part: 2 ones × ? = 8 ones.", tell="“Look at the ones first.”",
        ell="Frame: “22 × ___ = 88.”", tier2="Try 2, 3, 4 with counters.", watch="Writing 66. Response: “Find the number we multiply by.”",
        reveals="Reasons about the parts. Skip if overloaded."),
    _gd(intro="In this problem we make our own multiplication.", steps=["Make a 2-digit number.", "Use the last card to multiply.", "Partition, multiply, add."],
        tools=[{"k": "pvchart", "digits": 105}], point="★★★ Choose, then use the method.", tell="“Use each card only once.”",
        ell="Frame: “I made ___ × ___.”", tier2="Try 12 × 5 first.", watch="Using a card twice. Response: “Each card once.”",
        reveals="Applies the method to any 2-digit × 1-digit. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we work out 27 × 3.", steps=["7 × 3 = 21.", "20 × 3 = 60.", "60 + 21 = 81."],
        tools=[{"k": "pvchart", "digits": 81}], point="Multiply both parts and add.", ell="Read the prompt aloud.", tier2="Allow counters.",
        watch="Writing 621. Response: “Add the parts.”", reveals="Multiplies both parts and adds."),
    _gd(intro="In this problem we work out 45 × 3.", steps=["5 × 3 = 15.", "40 × 3 = 120.", "120 + 15 = 135."],
        tools=[{"k": "pvchart", "digits": 135}], point="Exchange in the ones and the tens.", ell="Frame: “45 × 3 is ___.”", tier2="Allow a partition tree.",
        watch="Writing 1215. Response: “Add 120 and 15.”", reveals="Exchanges in both places."),
]): p["guide"] = g
