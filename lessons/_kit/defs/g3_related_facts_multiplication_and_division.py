"""G3 · Related facts - multiplication and division.
Sources: WRM Y4 Spring Block 1 (Multiplication and division B) Step 7 teaching slides, worksheet, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn: one array of place value counters read as ones, then tens,
then hundreds (same picture, bigger counters), and equal rows of ten counters for division.
Built by year batch yb37 in the new design (warm4, intros, tools, calc cells, test formats, work grids)."""
from defs._yb37 import (BOX, _gd, fr, frs, big, calc, Wm, vis, pick, lines, yes_no, mc, tf_rows, choices, ctr_array,
                        arrays_row, warm_guide, big_boxes, finish)
import svg

A3 = lambda v, r=17: ctr_array(3, 5, v, r=r, gap=10)

L = dict(
    id="G3_Related_facts_multiplication_and_division", warm_h=30, check_h=46,
    tools=["array", "counters", "pvchart", "multchart", "grid"],
    grade="Grade 3",
    title="Related facts - multiplication and division",
    ican="I can use a fact I know to find related facts with tens and hundreds.",
    ccss="3.NBT.A.3, 3.OA.B.6",
    wrm="WRM Year 4 · Spring Block 1 · Step 7",
    student_intro="In this lesson we will use a fact we know to find new × and ÷ facts with tens and hundreds.",
    prereq=[
        dict(q=f'4 groups of 10.<br>How many?{big("4 × 10 = {B}")}', a="40", slide="4 × 10 = ___", calc=False),
        dict(q=f'How many hundreds<br>are in 300?{big("{B} hundreds")}', a="3 hundreds", slide="How many hundreds are in 300?"),
        dict(q=f'15 tens is the same as<br>which number? Circle.{choices(["15", "150", "1,500"])}', a="150",
             slide="15 tens is the same as which number: 15, 150 or 1,500?"),
    ],
    intro=dict(
        vocab=[("array", "equal rows and columns"), ("fact family", "the 2 × facts and 2 ÷ facts from one array"),
               ("times the size", "10 times the size: each counter is worth 10, not 1")],
        svg=arrays_row(A3(1, 15), A3(10, 15), labels=["3 × 5 = 15", "3 × 50 = 150"]),
        rule="Same array, bigger counters. 3 × 5 = 15, so 3 × 5 tens = 15 tens = 150. The answer is 10 times the size.",
        stem="I know ___ × ___ = ___, so ___ × ___ tens = ___ tens = ___.",
    ),
    ido=[
        dict(wide=True, prompt="Look at the 3 arrays. Complete the facts.",
             svg=arrays_row(A3(1, 22), A3(10, 22), A3(100, 22), labels=["ones", "tens", "hundreds"], gap=34, fs=28),
             work=frs("3 × 5 = {B}", "3 × 50 = {B}", "3 × 500 = {B}"), a="15. 150. 1,500."),
        dict(prompt="18 tens are shared into 3 equal rows. Complete.",
             svg=ctr_array(3, 6, 10, r=22, ring_rows=True),
             work=frs("18 ÷ 3 = 6", "18 tens ÷ 3 = {B} tens", "180 ÷ 3 = {B}"), a="6 tens. 60."),
        dict(prompt="Write 2 × facts and 2 ÷ facts for the array.",
             svg=ctr_array(4, 3, 10, r=22),
             work=frs("{B} × {B} = 120", "{B} × {B} = 120", "120 ÷ {B} = {B}", "120 ÷ {B} = {B}"),
             a="4 × 30 = 120. 30 × 4 = 120. 120 ÷ 4 = 30. 120 ÷ 30 = 4."),
    ],
    wedo=[
        dict(prompt="I know 4 × 6 = 24. Complete.", work=frs("4 × 6 tens = {B} tens", "4 × 60 = {B}", "4 × 600 = {B}"),
             a="24 tens. 240. 2,400."),
        dict(prompt="I know 36 ÷ 4 = 9. Complete.", work=frs("36 ÷ 4 = {B}", "360 ÷ 4 = {B}", "3,600 ÷ 4 = {B}"), a="9. 90. 900.", calc=False),
        dict(prompt="Tiny says: “12 ÷ 3 = 4, so 12 ÷ 30 = 40.” Is Tiny right? Explain.",
             svg=svg.speech("Tiny", "12 ÷ 30 = 40", 230), work=yes_no() + lines(1),
             a="No. 120 ÷ 3 = 40. 12 ÷ 30 is not 40: only × can swap."),
        dict(prompt="1 bus ticket costs QR 30. How much do 7 tickets cost?", work=fr("7 × 30 = QR {B}"), a="QR 210"),
    ],
    youdo=[
        dict(stars=1, prompt="I know 8 × 7 = 56. Complete.", work=frs("80 × 7 = {B}", "800 × 7 = {B}"), a="560. 5,600.", calc=False),
        dict(stars=1, prompt="I know 21 ÷ 7 = 3. Complete.", work=frs("21 tens ÷ 7 = {B} tens", "210 ÷ 7 = {B}"), a="3 tens. 30."),
        dict(stars=1, prompt="Find the answer.", work=big("5 × 700 = {B}"), calc=False, a="3,500"),
        dict(stars=2, prompt="I know 6 × 4 = 24. Which facts are true? Circle all that apply.",
             work=choices(["60 × 4 = 240", "240 ÷ 6 = 40", "6 × 400 = 240", "2,400 ÷ 4 = 600"]),
             a="60 × 4 = 240. 240 ÷ 6 = 40. 2,400 ÷ 4 = 600. (6 × 400 = 2,400, not 240.)"),
        dict(stars=2, prompt="Circle True or False for each one.", wide=True,
             work=tf_rows("6 × 800 = 8 × 600", "72 ÷ 8 = 720 ÷ 8", "4 × 900 = 9 × 400"), a="True. False. True."),
        dict(stars=2, wide=True, work=True, multistep=True,
             prompt="3 machines make toys. Each machine makes 400 toys. The toys are packed into 6 boxes equally. How many toys are in each box?",
             a="3 × 400 = 1,200 toys. 1,200 ÷ 6 = 200 toys in each box."),
        dict(stars=3, prompt="Teddy finds 9 × 700. Annie finds 7 × 900. Who gets the greater answer? Explain.",
             work=f'<p class="frame">{pick("Teddy", "Annie", "Both the same")}</p>' + lines(1),
             a="Both the same: 9 × 7 = 63, so both are 63 hundreds = 6,300."),
        dict(stars=3, prompt="I know 9 × 3 = 27. Write 4 more facts I know.",
             work=frs("{B} × {B} = {B}", "{B} × {B} = {B}", "{B} ÷ {B} = {B}", "{B} ÷ {B} = {B}"),
             a="For example: 90 × 3 = 270. 9 × 300 = 2,700. 270 ÷ 3 = 90. 2,700 ÷ 9 = 300."),
    ],
    exit=[
        dict(prompt="I know 8 × 6 = 48. Complete.", work=frs("80 × 6 = {B}", "8 × 600 = {B}"), a="480. 4,800.", calc=False),
        dict(prompt="I know 42 ÷ 6 = 7. Complete.", work=fr("420 ÷ 6 = {B}"), a="70", calc=False),
    ],
)


def _sq():
    s, body = 30, ""
    for i in range(4):
        for j in range(6):
            body += f'<rect x="{4 + j * s}" y="{4 + i * s}" width="{s}" height="{s}" fill="#d6ecd0" stroke="#222" stroke-width="2"/>'
    return svg._svg(6 * s + 8, 4 * s + 8, body)


L["warm4"] = [
    calc("7 × 6 =", "42", "Multiply", "fluency"),
    Wm(f'Round each number to the nearest 10. Then estimate.{big("49 + 32 ≈ {B}")}', "80 (50 + 30)",
       "Round to the nearest 10. Estimate 49 + 32.", "Estimate", "last week"),
    Wm(f'Find the area. Each square is 1 square unit.{vis(_sq())}{big("Area = {B} square units")}',
       "24 square units (4 × 6)", "4 rows of 6 squares. Find the area.", "Area", "last month"),
    calc("345 + 428 =", "773", "Add", "last term"),
]

# ---------- Guide D (Y4 Spr B1 Step 7), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 1 · Step 7 · Related facts - multiplication and division"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A table fact we know gives new facts with tens and hundreds: “I know 3 × 5 = 15, so 3 × 5 tens = 15 tens = 150.”</p>
<div class="dnm"><b>Do not miss:</b> same array, bigger counters, so the answer is 10 (or 100) times the size. Division scales the same way: 18 tens ÷ 3 = 6 tens. Only × can swap: 12 ÷ 30 is not 40.</div>
<h4>Key model</h4><p>One array of place value counters read as ones, then tens, then hundreds.</p>
<h4>Avoid</h4><p>“Just add a zero.” Say “15 tens” and “10 times the size”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply facts (fluency), estimate (last week), area (last month), column addition (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>4 × 10 = 40.</li><li>300 ÷ 100 = 3.</li><li>15 tens = 150.</li></ul>
<div class="dnm"><b>Gate:</b> if × and ÷ by 10 and 100 are not secure, this lesson becomes guessing zeros. Reteach on the place value chart with counters first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>array</b> = equal rows and columns</li><li><b>fact family</b> = the 2 × facts and 2 ÷ facts from one array</li><li><b>times the size</b> = each counter is worth 10 (or 100), not 1</li></ul>
<h4>Teacher words</h4><ul><li>“What fact do you already know?”</li><li>“The picture is the same. What changed about the counters?”</li><li>“15 what? 15 tens. What number is that?”</li></ul>
<h4>Routine</h4><p>Say the known fact → build it with ones → swap to tens → swap to hundreds → say the unit → write the number.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>3 × 5 with ones, tens, hundreds: 15, 150, 1,500.</li><li>18 tens ÷ 3 = 6 tens = 60.</li><li>One array of tens gives a fact family: 4 × 30, 30 × 4, 120 ÷ 4, 120 ÷ 30.</li></ol>
<h4>Watch for</h4><ul><li><b>Wrong number of zeros:</b> “Say the unit first: 15 hundreds. What number is that?”</li><li><b>Scaling both numbers:</b> “Only one number is 10 times the size.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says the known fact. B says the stem “so ___ × ___ tens = ___ tens”. Swap.</p>
<h4>Watch for</h4><ul><li><b>12 ÷ 30 = 40 (Tiny):</b> “Share 12 into 30 groups. Is each group 40?” Only × can swap.</li></ul>
<h4>If stuck</h4><p>Go back to the ones fact. Then read the same array as tens.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and a multiplication chart on every desk. The word problem has grid paper: write both steps.</p>
<h4>Skip if overloaded</h4><p>Protect: scale one × fact and one ÷ fact. Leave Teddy and Annie and the 4 facts (★★★) until scaling is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>80 × 6 and 8 × 600: scales a × fact by 10 and 100.</li><li>420 ÷ 6: scales a ÷ fact.</li></ul>
<h4>Show call</h4><p>Show 3 × 400 and 4 × 300 with counters. “Equal or not? How do you know?” (Both are 12 hundreds = 1,200.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I know ___ × ___ = ___, so ___ × ___ tens = ___ tens.” “___ tens ÷ ___ = ___ tens.”</p><h4>Support</h4><p>Place value counters (1, 10, 100), a multiplication chart, grid paper.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for box 1; a 0 to 100 number line for box 2; square tiles for box 3; base 10 blocks for box 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: array, fact family and times the size.",
                       point="The array stays the same; only the counter value changes. So the answer is 10 times the size each time.",
                       ell="Point to a counter and say its value: “one”, “ten”, “hundred”. Students echo. Frame: “I know ___, so I know ___.”",
                       student="“I know 3 × 5 = 15, so 3 × 5 tens = 15 tens = 150.” Choral, partner, alone.",
                       tier2="Build 3 × 5 with 1-counters, then swap each one for a 10-counter, one row at a time.",
                       watch="Students who say “add a zero”. Response: “Say the unit: 15 tens. What number is 15 tens?”")
T = lambda **k: [k]
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we multiply by 10.", point="× 10 makes each one worth 10: 4 ones become 4 tens.", say="“4 tens is what number?”",
        ell="Frame: “4 × 10 = 4 tens = 40.”", tier2="4 ten-counters; count 10, 20, 30, 40.",
        watch="Writing 14 (adding). Response: “4 groups of 10. Count in tens.”", tools=[{"k": "pvchart", "digits": "4", "cols": ["H", "T", "O"]}]),
    _gd(intro="In this problem we find how many hundreds are in 300.", point="300 is 3 hundreds, so 300 ÷ 100 = 3.", say="“Count in hundreds: 100, 200, 300. How many hundreds?”",
        ell="Frame: “There are 3 hundreds in 300.”", tier2="3 hundred-counters; count them.",
        watch="Writing 30. Response: “How many hundreds are in 300? 3.”", tools=[{"k": "pvchart", "digits": "300", "cols": ["H", "T", "O"]}]),
    _gd(intro="In this problem we say 15 tens as a number.", point="15 tens is 150: 10 tens make 100, and 5 more tens make 50.",
        say="“10 tens make 1 hundred. 5 tens more is 50.”", ell="Point to each ten-counter and count in tens.",
        tier2="Count 15 ten-counters in tens: 10, 20, ... 150.", watch="Circling 1,500. Response: “Count the tens: 10, 20, 30 ... It stops at 150.”",
        stuck="Gate: if × and ÷ by 10 and 100 are not secure, reteach them on the chart before the lesson.",
        tools=[{"k": "counters", "n": 15, "rows": 5}]),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we see one array as ones, tens and hundreds.",
        point="Same array, bigger counters: 15 ones, 15 tens, 15 hundreds. Each answer is 10 times the size.",
        steps="1. Say the fact: 3 × 5 = 15. 2. Point: “These are tens. 3 × 5 tens = 15 tens = 150.” 3. Then hundreds: 15 hundreds = 1,500.",
        say="“The picture is the same. What changed about the counters?”", student="“3 × 5 tens = 15 tens, so 3 × 50 = 150.”",
        ell="Point to one counter in each array and name it: one, ten, hundred. Students echo.",
        tier2="Build the ones array, then swap the counters for tens, one row at a time.",
        watch="Writing 1,500 for 3 × 50. Response: “Say the unit first: 15 tens. What is 15 tens?”",
        tools=[{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "pvchart", "digits": "150", "cols": ["Th", "H", "T", "O"]}]),
    _gd(intro="In this problem we share 18 tens into 3 equal rows.",
        point="Division scales too: 18 ÷ 3 = 6, so 18 tens ÷ 3 = 6 tens = 60.",
        steps="1. Say the fact: 18 ÷ 3 = 6. 2. Count one row: 6 tens. 3. 6 tens = 60. 4. Write 180 ÷ 3 = 60.",
        say="“Each row has 6 counters. Each counter is a ten. So each row is 6 tens.”", student="“18 tens ÷ 3 = 6 tens, so 180 ÷ 3 = 60.”",
        ell="Teach “share” with a gesture: deal counters into 3 rows. Frame: “Each row has ___ tens.”",
        tier2="Share 18 real ten-counters into 3 rows.", watch="Writing 6. Response: “6 what? 6 tens. What number is that?”",
        tools=[{"k": "equalgroups", "groups": 3, "each": 6, "total": 18}, {"k": "counters", "n": 18, "rows": 6}]),
    _gd(intro="In this problem we write a fact family from one array.",
        point="One array gives 4 facts: 2 multiplication facts and 2 division facts.",
        steps="1. Count rows (4) and counters in a row (3 tens = 30). 2. 4 × 30 = 120 and 30 × 4 = 120. 3. 120 ÷ 4 = 30 and 120 ÷ 30 = 4.",
        say="“4 rows. Each row is 3 tens, 30. How many in all?”", student="“4 × 30 = 120, so 120 ÷ 4 = 30.”",
        ell="Frame: “There are ___ rows of ___.” Point to the rows, then the columns.",
        tier2="Cover all but one row: “How much is one row?” Then uncover.",
        watch="Writing 120 ÷ 4 = 3. Response: “Each row is 3 tens. What number is 3 tens?”",
        tools=[{"k": "array", "rows": 4, "cols": 3, "showTotal": True}]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we use 4 × 6 = 24 to find bigger facts.", point="4 × 6 tens = 24 tens = 240; 4 × 6 hundreds = 24 hundreds = 2,400.",
        say="“24 tens. Say it as a number.”", ell="Frame: “4 × 6 tens = ___ tens.” Choral, then partners.",
        tier2="Multiplication chart: find 4 × 6 first.", watch="Writing 2,400 for 4 × 60. Response: “60 is 6 tens. 24 tens is 240.”",
        tools=[{"k": "multchart", "hit": [4, 6]}]),
    _gd(intro="In this problem we use 36 ÷ 4 = 9 to find bigger facts.", point="36 tens ÷ 4 = 9 tens = 90; 36 hundreds ÷ 4 = 9 hundreds = 900.",
        say="“360 is 36 tens. Share 36 tens into 4.”", ell="Frame: “36 tens ÷ 4 = ___ tens.”",
        tier2="Write 36 tens above 360 and 36 hundreds above 3,600.", watch="Writing 9 for each. Response: “9 what? Say the unit.”",
        tools=[{"k": "pvchart", "digits": "360", "cols": ["Th", "H", "T", "O"]}]),
    _gd(intro="In this problem we check Tiny's idea.", point="Division does not swap. 12 ÷ 3 = 4 gives 120 ÷ 3 = 40, not 12 ÷ 30.",
        say="“Share 12 into 30 groups. Can each group get 40?”", student="“Tiny is not right because 120 ÷ 3 = 40.”",
        ell="Frame: “Tiny is not right because ___.” Partners rehearse.", tier2="12 counters: try to make 30 groups. It does not work.",
        watch="Agreeing with Tiny. Response: “Check: 40 × 30 = 1,200, not 12.”", tools=[{"k": "counters", "n": 12, "rows": 4}]),
    _gd(intro="In this problem we find the cost of 7 tickets.", point="7 × 3 = 21, so 7 × 3 tens = 21 tens = 210. 7 tickets cost QR 210.",
        say="“What fact helps? 7 × 3.”", ell="Pre-teach “ticket” and “cost”. Frame: “7 tickets cost QR ___.”",
        tier2="7 rows of 3 ten-counters: each row is one ticket.", watch="Writing QR 37 (adding). Response: “7 tickets: 7 groups of 30.”",
        tools=[{"k": "array", "rows": 7, "cols": 3}]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we use 8 × 7 = 56.", point="★ 80 × 7 = 56 tens = 560; 800 × 7 = 56 hundreds = 5,600.",
        steps="1. Say 8 × 7 = 56. 2. 80 is 8 tens, so 56 tens = 560. 3. 800 is 8 hundreds, so 56 hundreds = 5,600.",
        tell="“Look at which number is 10 times the size. Say the unit.”", ell="Frame: “80 × 7 = 56 tens.”",
        tier2="Multiplication chart for 8 × 7.", watch="Writing 5,600 for 80 × 7. Response: “80 is 8 tens. 56 tens is 560.”",
        tools=[{"k": "multchart", "hit": [8, 7]}]),
    _gd(intro="In this problem we use 21 ÷ 7 = 3.", point="★ 21 tens ÷ 7 = 3 tens = 30.",
        steps="1. Say 21 ÷ 7 = 3. 2. 21 tens ÷ 7 = 3 tens. 3. 3 tens = 30.",
        tell="“The answer is tens too.”", ell="Frame: “21 tens ÷ 7 = ___ tens.”", tier2="21 ten-counters in 7 rows.",
        watch="Writing 3 for 210 ÷ 7. Response: “3 what? 3 tens.”", tools=[{"k": "counters", "n": 21, "rows": 7}]),
    _gd(intro="In this problem we find 5 × 700.", point="★ 5 × 7 = 35, so 5 × 7 hundreds = 35 hundreds = 3,500.",
        steps="1. Find the fact: 5 × 7 = 35. 2. 700 is 7 hundreds. 3. 35 hundreds = 3,500.",
        tell="“Find the fact you know first.”", ell="Frame: “5 × 7 hundreds = ___ hundreds.”", tier2="Place value chart with hundreds counters.",
        watch="Writing 350. Response: “35 hundreds. Count the hundreds: 3,500.”", tools=[{"k": "pvchart", "digits": "3500", "cols": ["Th", "H", "T", "O"]}]),
    _gd(intro="In this problem we circle all the true facts.", point="★★ Each true fact scales one number of 6 × 4 = 24. 6 × 400 = 2,400, not 240.",
        steps="1. Read one fact. 2. Which number is 10 or 100 times the size? 3. Is the answer 10 or 100 times the size too? 4. Circle it if yes.",
        tell="“There is more than one answer. Check every card.”", ell="Read each card aloud. Teach “circle all”.",
        tier2="Check one card at a time; cover the others.", watch="Circling 6 × 400 = 240. Response: “400 is 4 hundreds. 24 hundreds is 2,400.”",
        tools=[{"k": "multchart", "hit": [6, 4]}]),
    _gd(intro="In this problem we check if each equation is true.", point="★★ 6 × 800 and 8 × 600 are both 48 hundreds. 72 ÷ 8 = 9 but 720 ÷ 8 = 90.",
        steps="1. Find the fact in each side. 2. Say each side with its unit. 3. Same: True. Not the same: False.",
        tell="“Find the fact first. You do not need to work out every number.”", ell="Teach True = right, False = not right.",
        tier2="Write the unit under each side: “48 hundreds”, “48 hundreds”.", watch="Calling 72 ÷ 8 = 720 ÷ 8 true. Response: “9 and 90 are not the same.”",
        tools=[{"k": "multchart", "hit": [6, 8]}]),
    _gd(intro="In this problem we solve a 2-step word problem.", point="★★ Step 1: 3 × 400 = 1,200 toys. Step 2: 1,200 ÷ 6 = 200 toys in each box.",
        steps="1. Find all the toys: 3 × 4 hundreds = 12 hundreds = 1,200. 2. Share into 6 boxes: 12 hundreds ÷ 6 = 2 hundreds = 200.",
        tell="“There are 2 steps. Write each step on the grid.”", ell="Pre-teach “machine” and “packed”. Frame: “First I ___. Then I ___.”",
        tier2="Draw a bar model on the grid: 3 parts of 400, then the whole in 6 parts.", watch="Stopping at 1,200. Response: “Read the question again: in each box.”",
        tools=[{"k": "barmodel", "mode": "equal", "groups": 3, "each": 400, "total": "?"}]),
    _gd(intro="In this problem we compare 2 answers and explain.", point="★★★ Both use 9 × 7 = 63: 63 hundreds = 6,300. They are the same.",
        steps="1. Find the fact in each: 9 × 7 and 7 × 9. 2. Both are 63 hundreds. 3. Circle “Both the same”. 4. Write why.",
        tell="“Look at the fact inside each one.”", ell="Frame: “They are the same because ___.”", tier2="Show 9 × 7 hundreds and 7 × 9 hundreds as arrays.",
        watch="Choosing Annie because 900 is bigger. Response: “Teddy has more groups. Find both totals.”", reveals="Reasons from the fact, not one number.",
        tools=[{"k": "multchart", "hit": [9, 7]}, {"k": "pvchart", "digits": "6300", "cols": ["Th", "H", "T", "O"]}]),
    _gd(intro="In this problem we write 4 facts from 9 × 3 = 27.", point="★★★ Scale one number by 10 or 100, then use the inverse to write ÷ facts.",
        steps="1. Make a × fact with tens: 90 × 3 = 270. 2. Make one with hundreds: 9 × 300 = 2,700. 3. Write the ÷ facts: 270 ÷ 3 = 90, 2,700 ÷ 9 = 300.",
        tell="“Make one number 10 times the size. Then the answer is 10 times the size.”", ell="Frame: “I know 9 × 3 = 27, so I know ___.”",
        tier2="Start with 90 × 3 together, then students write one more.", watch="Writing 270 ÷ 30 = 9. Response: “Check it: 9 × 30 = 270. Yes! That one is true too.”",
        reveals="Derives facts flexibly, including division. Skip if overloaded.", tools=[{"k": "multchart", "hit": [9, 3]}, {"k": "array", "rows": 3, "cols": 9, "showTotal": True}]),
]): p["guide"] = g
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
SUPX = [
    S(["Build 8 rows of 6 ten counters: 48 tens.", "Count in hundreds: 10 tens make 100. 48 tens = 480.", "Swap for hundred counters: 48 hundreds = 4,800."],
      ["Write 8 × 6 = 48.", "Write “48 tens” and “48 hundreds” under it.", "Write each as a number."], "“Same fact, bigger counters. Say the unit first.”",
      "Exit ticket: support only after the student tries alone.", [{"k": "array", "rows": 8, "cols": 6, "showTotal": True}]),
    S(["Share 42 ten counters into 6 equal rows.", "Count 1 row: 7 tens = 70."], ["Draw 6 rows.", "Share 42 tens: 7 tens in each."], "“42 tens ÷ 6 = 7 tens.”",
      "Exit ticket: support only after the student tries alone.", [{"k": "equalgroups", "groups": 6, "each": 7, "total": 42}]),
]
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we use 8 × 6 = 48.", point="80 is 8 tens, so 80 × 6 = 48 tens = 480. 600 is 6 hundreds, so 8 × 600 = 48 hundreds = 4,800.",
        steps=["Say 8 × 6 = 48.", "80 × 6: 48 tens = 480.", "8 × 600: 48 hundreds = 4,800."], reveals="Scales a × fact by 10 and 100.",
        ell="Read it aloud.", tier2="Allow place value counters.", watch="Writing 4,800 for 80 × 6. Note it; reteach saying the unit.",
        tools=[{"k": "pvchart", "digits": "480", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": "4800", "cols": ["Th", "H", "T", "O"]}],
        support=SUPX[0]),
    _gd(intro="In this problem we use 42 ÷ 6 = 7.", point="420 is 42 tens. 42 tens ÷ 6 = 7 tens = 70.", steps=["Say 42 ÷ 6 = 7.", "420 is 42 tens.", "42 tens ÷ 6 = 7 tens = 70."],
        reveals="Scales a ÷ fact by 10.", ell="Read it aloud. Point to the box.", tier2="Allow place value counters.", watch="Writing 7. Note it; reteach “7 tens”.",
        tools=[{"k": "counters", "n": 42, "rows": 6}], support=SUPX[1]),
]): p["guide"] = g
L["ido"].pop(2)  # the fact family from one array is practised in You Do 8 (4 facts from 9 × 3); 2 I Do keep the sheet at 5 pages
big_boxes(L)
finish(L)

# Visual / concrete support card for every problem (27 Nov), appended to each note (exit cards are in SUPX above).
_SC = lambda a, b, big, ideas, tools: S([f"Build {a} × {b} with 1 counters: {a * b}.", "Swap every counter for a 10 counter: " + f"{a * b} tens = {a * b * 10:,}.",
                                         f"Swap again for 100 counters: {a * b} hundreds = {a * b * 100:,}."],
                                        [f"Draw the array: {a} rows of {b}.", "Write the value on the counters: 1, then 10, then 100.", "Say the unit, then write the number."],
                                        f"“Same array, bigger counters. {a} × {b} = {a * b}, so the answer is {a * b} {big}.”", ideas, tools)
_SUP = {
    "prereq": [
        S(["Count 4 ten rods: 10, 20, 30, 40."], ["Draw 4 rods.", "Count in 10s."], "“4 groups of 10 is 4 tens.”", "Count in 10s on fingers.", [{"k": "bundles", "tens": 4, "ones": 0}]),
        S(["Count 3 hundred flats: 100, 200, 300."], ["Write 300 in a place value chart.", "Read the hundreds digit: 3."], "“300 is 3 hundreds.”", "Count in 100s.",
          [{"k": "pvchart", "digits": "300", "cols": ["H", "T", "O"]}]),
        S(["Count 15 ten rods in 10s.", "Swap 10 rods for 1 flat: 1 hundred and 5 tens = 150."], ["Draw 15 rods.", "Ring 10 of them: 100."], "“10 tens make 100. 5 more tens is 50.”",
          "Count in 10s to 150 with a number line.", [{"k": "bundles", "tens": 15, "ones": 0}]),
    ],
    "ido": [
        _SC(3, 5, "tens for 3 × 50 and 15 hundreds for 3 × 500", "Swap one row at a time.", [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}]),
        S(["Share 18 ten counters into 3 equal rows.", "Count 1 row: 6 tens = 60."], ["Draw 3 rows.", "Deal 18 tens: 6 in each row."], "“18 ÷ 3 = 6, so 18 tens ÷ 3 = 6 tens.”",
          "Do 18 ÷ 3 with 1 counters first.", [{"k": "equalgroups", "groups": 3, "each": 6, "total": 18}]),
    ],
    "wedo": [
        _SC(4, 6, "tens = 240 and 24 hundreds = 2,400", "Find 4 × 6 on the chart first.", [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}]),
        S(["Share 36 ten counters into 4 rows: 9 tens = 90.", "Share 36 hundred counters into 4 rows: 9 hundreds = 900."],
          ["Write 360 as 36 tens and 3,600 as 36 hundreds.", "Divide 36 by 4 each time."], "“36 tens ÷ 4 = 9 tens.”", "Say the unit after each answer.",
          [{"k": "equalgroups", "groups": 4, "each": 9, "total": 36}]),
        S(["Take 12 counters.", "Try to share them into 30 groups: not possible with 40 in each.", "Share 120 (12 tens) into 3 groups: 4 tens = 40 each."],
          ["Write 12 ÷ 3 = 4.", "Write 120 ÷ 3 = 40.", "Check Tiny: 40 × 30 = 1,200, not 12."], "“Only × can swap. For ÷, the total gets bigger.”", "Check with ×: does 40 × 30 make 12?",
          [{"k": "equalgroups", "groups": 3, "each": 40, "total": 120}]),
        S(["Use 7 rows of 3 ten counters (7 tickets of QR 30).", "Count: 21 tens = 210."], ["Draw 7 notes of QR 30 as 3 tens each.", "Write 7 × 3 = 21, so 7 × 30 = 210."],
          "“7 × 3 = 21, so 7 × 3 tens = 21 tens.”", "Count in 30s: 30, 60, 90 ... 210.", [{"k": "array", "rows": 7, "cols": 3, "showTotal": True}]),
    ],
    "youdo": [
        _SC(8, 7, "tens = 560 and 56 hundreds = 5,600", "Find 8 × 7 on the chart first.", [{"k": "multchart", "hit": [8, 7]}]),
        S(["Share 21 ten counters into 7 rows.", "Count 1 row: 3 tens = 30."], ["Draw 7 rows.", "Deal 21 tens: 3 in each."], "“21 tens ÷ 7 = 3 tens.”", "Do 21 ÷ 7 with 1 counters first.",
          [{"k": "equalgroups", "groups": 7, "each": 3, "total": 21}]),
        _SC(5, 7, "hundreds = 3,500", "Count in 700s: 700, 1,400 ... 3,500.", [{"k": "pvchart", "digits": "3500", "cols": ["Th", "H", "T", "O"]}]),
        S(["Build each card with 10 or 100 counters.", "Count the counters and say the unit."], ["Write the unit under each card: 24 tens, 4 tens ...", "Check each card."],
          "“Only one number grows. The answer grows the same.”", "Check one card at a time.", [{"k": "multchart", "hit": [6, 4]}]),
        S(["Build 6 × 8 hundreds and 8 × 6 hundreds: both 48 hundreds.", "Share 72 and 720 into 8: 9 and 90."], ["Write the unit under each side.", "Same unit and number: True."],
          "“Find the fact in each side, then say the unit.”", "Do one row at a time.", [{"k": "multchart", "hit": [6, 8]}]),
        S(["Make 3 groups of 4 hundred counters: 12 hundreds = 1,200.", "Share 12 hundreds into 6 boxes: 2 hundreds each = 200."],
          ["Draw a bar of 3 parts of 400.", "Draw the total 1,200 split into 6 parts."], "“2 steps: find all the toys, then share them.”", "Do step 1 and check it before step 2.",
          [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 400, "total": "?", "answer": 1200}, {"k": "barmodel", "mode": "share", "total": 1200, "groups": 6, "each": "?", "answer": 200}]),
        S(["Build 9 rows of 7 hundred counters, and 7 rows of 9.", "Count both: 63 hundreds = 6,300."], ["Draw both arrays.", "Turn one: it is the same array."],
          "“9 × 7 and 7 × 9 are the same fact. Both are 63 hundreds.”", "Write the fact inside each one first.", [{"k": "array", "rows": 9, "cols": 7, "showTotal": True}]),
        _SC(9, 3, "tens = 270 and 27 hundreds = 2,700", "Write one × fact, then turn it into a ÷ fact.", [{"k": "array", "rows": 9, "cols": 3, "showTotal": True}]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = _p["guide"] + _gd(support=_s)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we multiply.", steps=["Read 7 × 6.", "Think 5 × 6 = 30.", "2 more sixes: 12. 30 + 12 = 42.", "Write 42."],
        point="7 × 6 is 7 groups of 6: 5 groups and 2 more groups.", ell="Frame: “7 × 6 = ___.”", tier2="Give a multiplication chart, 6s column.",
        watch="Writing 13 (7 + 6). Response: “7 groups of 6, not 7 + 6.”", tools=[{"k": "multchart", "hit": [7, 6]}, {"k": "array", "rows": 7, "cols": 6, "showTotal": True}],
        support=S(["Make 7 rows of 6 counters.", "Count 5 rows: 30. 2 more rows: 42."], ["Draw an array: 7 rows of 6.", "Ring 5 rows."], "“5 groups and 2 more groups.”",
                  "Start with 5 × 6 = 30.", [{"k": "array", "rows": 7, "cols": 6, "showTotal": True}])),
    _gd(intro="In this box we estimate.", steps=["Round 49 to the nearest 10: 50.", "Round 32 to the nearest 10: 30.", "Add: 50 + 30 = 80.", "Write 80."],
        point="An estimate is a close answer. We round each number, then add.", ell="Frame: “49 + 32 is about ___.”", tier2="Give a 0 to 100 number line.",
        watch="Writing 81 (the exact answer). Response: “Round first, then add.”", tools=[{"k": "numberline", "from": 20, "to": 60, "step": 1, "labels": [20, 30, 40, 50, 60], "marks": [32, 49]}],
        support=S(["Stand on 49 on a floor number line. Which ten is closer: 40 or 50?", "Do the same for 32."], ["Draw a number line from 20 to 60.", "Mark 32 and 49.", "Circle the closer tens."],
                  "“Round to the closer ten, then add the tens.”", "Round one number at a time.", [{"k": "numberline", "from": 20, "to": 60, "step": 1, "labels": [20, 30, 40, 50, 60], "marks": [32, 49]}])),
    _gd(intro="In this box we find the area.", steps=["Count the rows: 4.", "Count the squares in a row: 6.", "4 × 6 = 24.", "Write 24 square units."],
        point="Area is the number of squares that cover the shape. Rows × squares in a row.", ell="Frame: “The area is ___ square units.”", tier2="Give square tiles.",
        watch="Writing 20 (counts the edge). Response: “Count the squares inside.”", tools=[{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "grid", "rows": 4, "cols": 6}],
        support=S(["Cover the rectangle with 24 square tiles.", "Count in 6s: 6, 12, 18, 24."], ["Put a dot in each square as you count."], "“Area is the squares inside.”",
                  "Count 1 row, then count in 6s.", [{"k": "grid", "rows": 4, "cols": 6}])),
    _gd(intro="In this box we add 3-digit numbers.", steps=["Write 345 + 428 in columns.", "Ones: 5 + 8 = 13. Exchange 10 ones for 1 ten.", "Tens: 4 + 2 + 1 = 7.", "Hundreds: 3 + 4 = 7: 773."],
        point="We exchange 10 ones for 1 ten.", ell="Frame: “345 + 428 = ___.”", tier2="Give base 10 blocks.",
        watch="Writing 7,613 or 763 (no exchange). Response: “13 ones: exchange 10 ones for 1 ten.”", tools=[{"k": "column", "op": "+", "a": 345, "b": 428}],
        support=S(["Make 345 and 428 with base 10.", "Put the ones together: 13. Exchange.", "Count: 773."], ["Draw a number line.", "Jump 400, then 20, then 8 from 345."],
                  "“10 ones make 1 ten.”", "Try 45 + 28 first.", [{"k": "pvchart", "digits": 345}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 7, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [7]}, {"k": "multchart", "hit": [7, 6]}],
        [{"k": "numberline", "from": 20, "to": 60, "step": 1, "labels": [20, 30, 40, 50, 60], "marks": [32, 49]}, {"k": "compare", "a": 32, "b": 49, "towers": True}, {"k": "pvchart", "cols": ["T", "O"], "digits": 32}],
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [4]}, {"k": "multchart", "col": 6, "hit": [4, 6]}],
        [{"k": "base10", "a": 345, "b": 428, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 345, "b": 428}, {"k": "pvchart", "digits": 345}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": "4", "cols": ["H", "T", "O"]}, {"k": "pvslide", "n": 4, "op": "×", "by": 10}, {"k": "base10", "a": 4, "op": "show", "cols": ["T", "O"]}],
        [{"k": "pvchart", "digits": "300", "cols": ["H", "T", "O"]}, {"k": "base10", "a": 300, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 300, "split": True}],
        [{"k": "counters", "n": 15, "rows": 5}, {"k": "array", "rows": 5, "cols": 3, "showTotal": True}],
    ],
    "ido": [
        [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "countingstick", "step": 5, "ask": [3]}, {"k": "multchart", "col": 5, "hit": [3, 5]}],
        [{"k": "equalgroups", "groups": 3, "each": 6, "total": 18}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6}],
    ],
    "wedo": [
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [4]}, {"k": "multchart", "hit": [4, 6]}],
        [{"k": "pvchart", "digits": "360", "cols": ["Th", "H", "T", "O"]}, {"k": "base10", "a": 360, "op": "show", "cols": ["H", "T", "O"]}, {"k": "equalgroups", "groups": 4, "each": 9, "total": 36}],
        [{"k": "counters", "n": 12, "rows": 4}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 40, "total": 120}],
        [{"k": "array", "rows": 7, "cols": 3}, {"k": "countingstick", "step": 3, "ask": [7]}, {"k": "multchart", "col": 3, "hit": [7, 3]}],
    ],
    "youdo": [
        [{"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "multchart", "hit": [8, 7]}],
        [{"k": "counters", "n": 21, "rows": 7}, {"k": "array", "rows": 7, "cols": 3, "showTotal": True}, {"k": "equalgroups", "groups": 7, "each": 3, "total": 21}],
        [{"k": "pvchart", "digits": "3500", "cols": ["Th", "H", "T", "O"]}, {"k": "base10", "a": 3500, "op": "show", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": 3500, "split": True}],
        [{"k": "array", "rows": 6, "cols": 4, "showTotal": True}, {"k": "multchart", "hit": [6, 4]}],
        [{"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "multchart", "hit": [6, 8]}],
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 400, "total": "?"}, {"k": "barbuilder", "story": "3 machines make toys. Each machine makes 400 toys. The toys are packed into 6 boxes equally. How many toys are in each box?", "target": {"mode": "equal", "groups": 3, "each": 400, "total": "?"}}, {"k": "equalgroups", "groups": 3, "each": 400, "total": "?"}],
        [{"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [9]}, {"k": "multchart", "hit": [9, 7]}],
        [{"k": "array", "rows": 3, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9, "ask": [3]}, {"k": "multchart", "hit": [9, 3]}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": "480", "cols": ["Th", "H", "T", "O"]}, {"k": "base10", "a": 480, "op": "show", "cols": ["H", "T", "O"]}, {"k": "equalgroups", "groups": 8, "each": 6, "total": "?", "answer": 48}],
        [{"k": "counters", "n": 42, "rows": 6}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "equalgroups", "groups": 6, "each": 7, "total": 42}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 6, "showTotal": True}, {"k": "array", "rows": 7, "cols": 6, "showTotal": True}),
        ({"k": "numberline", "from": 20, "to": 60, "step": 1, "labels": [20, 30, 40, 50, 60], "marks": [32, 49]}, {"k": "numberline", "from": 20, "to": 60, "step": 1, "labels": [20, 30, 40, 50, 60], "marks": [32, 49]}),
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}),
        ({"k": "pvchart", "digits": 345}, {"k": "base10", "a": 345, "b": 428, "op": "+", "cols": ["H", "T", "O"]}),
    ],
    "prereq": [
        ({"k": "base10", "a": 4, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "digits": "4", "cols": ["H", "T", "O"]}),
        ({"k": "base10", "a": 300, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": "300", "cols": ["H", "T", "O"]}),
        ({"k": "base10", "a": 150, "op": "show", "cols": ["H", "T", "O"]}, {"k": "counters", "n": 15, "rows": 5}),
    ],
    "ido": [
        ({"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}),
        ({"k": "equalgroups", "groups": 3, "each": 6, "total": 18}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}),
    ],
    "wedo": [
        ({"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}),
        ({"k": "equalgroups", "groups": 4, "each": 9, "total": 36}, {"k": "pvchart", "digits": "360", "cols": ["Th", "H", "T", "O"]}),
        ({"k": "equalgroups", "groups": 3, "each": 40, "total": 120}, {"k": "counters", "n": 12, "rows": 4}),
        ({"k": "array", "rows": 7, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3, "ask": [7]}),
    ],
    "youdo": [
        ({"k": "multchart", "hit": [8, 7]}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}),
        ({"k": "equalgroups", "groups": 7, "each": 3, "total": 21}, {"k": "counters", "n": 21, "rows": 7}),
        ({"k": "pvchart", "digits": "3500", "cols": ["Th", "H", "T", "O"]}, {"k": "base10", "a": 3500, "op": "show", "cols": ["Th", "H", "T", "O"]}),
        ({"k": "multchart", "hit": [6, 4]}, {"k": "array", "rows": 6, "cols": 4, "showTotal": True}),
        ({"k": "equalgroups", "groups": 6, "each": 8, "total": "?", "answer": 48}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}),
        ({"k": "equalgroups", "groups": 3, "each": 400, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 400, "total": "?"}),
        ({"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}),
        ({"k": "array", "rows": 9, "cols": 3, "showTotal": True}, {"k": "array", "rows": 3, "cols": 9, "showTotal": True}),
    ],
    "exit": [
        ({"k": "array", "rows": 8, "cols": 6, "showTotal": True}, {"k": "pvchart", "digits": "480", "cols": ["Th", "H", "T", "O"]}),
        ({"k": "equalgroups", "groups": 6, "each": 7, "total": 42}, {"k": "counters", "n": 42, "rows": 6}),
    ],
})
