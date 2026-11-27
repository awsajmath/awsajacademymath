"""G3 · Multiply by 10.
Sources: WRM Year 4 Spring Block 1 (Multiplication and division B) Step 3 teaching slides, worksheet, TA pre-teach,
answers and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: tens rods, bars of 10s, H | T | O
charts with counters before and after × 10 (each counter moves 1 column left), and column (vertical) layouts.
CCSS test items added (NBT test Q9 to Q12, 3.NBT.A.3): a multiple of 10 × a 1-digit number in a column and in a
row ("8 × 2 = 16, so 80 × 2 = 16 tens"), and word problems (7 books × 40 pages; 30 m 6 times).
Never "add a zero" (Guide D and lessons/README.md): the digits move 1 place to the left and 0 holds the ones place."""
from defs._yb20 import BOX, choices, finish, sheet_guide, warm_guide, _gd, big, fr, pvx, vcol, strip, tens_rods, track
from defs._w07_g3 import clock
from lessons import money_svg

PV = lambda n: [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": str(n)}]
COL = lambda a, b: [{"k": "column", "op": "×", "a": str(a), "b": str(b), "mode": "steps"}]
MC = lambda c: [{"k": "multchart", "col": c}]

L = dict(
    id="G3_Multiply_by_10", warm_h=30, check_h=48,
    tools=["pvchart", "column", "multchart", "pv10"],
    grade="Grade 3",
    title="Multiply by 10",
    ican="I can multiply by 10 and use place value to explain it.",
    ccss="3.NBT.A.3",
    wrm="WRM Year 4 · Spring Block 1 · Step 3",
    student_intro="In this lesson we will multiply by 10. Each digit moves 1 place to the left.",
    warm4=[
        dict(q=big("6 × 8 ="), a="48", slide="6 × 8 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=big("472 + 156 ="), a="628", slide="472 + 156 = ___", strand="Add and subtract", when="last month", calc=True),
        dict(q=f'Count the money.<div class="vis">{money_svg([5, 1], [50, 10], grade="Grade 3")}</div>{big(f"QR {BOX} and {BOX} dh")}', a="QR 6 and 60 dh",
             slide="Count the money: QR 5, QR 1, 50 dh and 10 dh.", strand="Money", when="last term"),
        dict(q=f'Write the time.<div class="vis">{clock(11, 35, r=70)}</div>{big(f"{BOX} : {BOX}")}', a="11:35",
             slide="What time does the clock show?", strand="Time", when="last term"),
    ],
    prereq=[
        dict(q=f'Count the tens.<div class="vis">{tens_rods(5, s=12)}</div>{big(BOX)}', a="50", slide="5 tens = ___"),
        dict(q=f'Count in 10s.<div class="vis">{track(["40", "50", None], fs=30, ch=84, minw=84)}</div>', a="60", slide="Count in 10s: 40, 50, ___", calc=False),
        dict(q=f'What is the 4 worth in 142? Circle.{choices(["4", "40", "400"])}', a="40", slide="What is the 4 worth in 142?"),
    ],
    intro=dict(
        vocab=[("multiply", "make equal groups and find the total"), ("place value", "what a digit is worth in its place"), ("digit", "0 to 9: numbers are made of digits")],
        svg=pvx(23, 10),
        rule="× 10 makes a number 10 times bigger. Each digit moves 1 place to the left. A 0 holds the ones place.",
        stem="___ ones become ___ tens. ___ × 10 = ___.",
    ),
    ido=[
        dict(prompt="Count the tens. Complete.", svg=tens_rods(5), work=big(f"5 × 10 = {BOX}"), a="50", calc=False),
        dict(prompt="Use the place value chart. Work out 23 × 10.", svg=pvx(23, 10), work=big(f"23 × 10 = {BOX}"), a="230", calc=False),
        dict(prompt="Multiply. Use 4 × 3 = 12.", svg=vcol("40", "3", heads="HTO"), work="", a="120 (4 tens × 3 = 12 tens)"),
    ],
    wedo=[
        dict(prompt="Complete.", svg=strip([10] * 7), work=big(f"7 × 10 = {BOX}"), a="70", calc=False),
        dict(prompt="Draw the counters after × 10. Complete.", svg=pvx(35, 10, after=False), work=big(f"35 × 10 = {BOX}"), a="350", calc=False),
        dict(prompt="Multiply. Use 7 × 6 = 42.", svg=vcol("70", "6", heads="HTO"), work="", a="420 (7 tens × 6 = 42 tens)"),
        dict(prompt="Tiny says, “45 × 10 = 4,500.” Is Tiny right?", svg="", work=choices(["Yes", "No"]) + big(f"45 × 10 = {BOX}"), a="No. 45 × 10 = 450."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg="", work=big(f"4 × 10 = {BOX}") + big(f"10 × 6 = {BOX}") + big(f"9 × 10 = {BOX}"), a="40, 60, 90"),
        dict(stars=1, prompt="Use the place value chart. Work out 31 × 10.", svg=pvx(31, 10), work=big(f"31 × 10 = {BOX}"), a="310", calc=False),
        dict(stars=1, prompt="Complete. Use a fact you know.", svg="", work=big(f"80 × 2 = {BOX}") + big(f"30 × 9 = {BOX}"), a="160, 270"),
        dict(stars=2, prompt="Multiply.", svg=vcol("60", "5", heads="HTO"), work="", a="300"),
        dict(stars=2, prompt="Write the missing numbers.", svg="", work=big(f"{BOX} × 10 = 140") + big(f"10 × {BOX} = 670"), a="14, 67"),
        dict(stars=2, multistep=False, prompt="Omar reads 7 books. Each book has 40 pages. How many pages does Omar read?", svg="", work=big(f"{BOX} pages"), a="280 pages"),
        dict(stars=3, prompt="Sara runs 30 m. She runs it 6 times. How many meters does she run?", svg="", work=big(f"{BOX} m"), a="180 m"),
        dict(stars=3, multistep=True, work="", prompt="Eva walks 60 m to school. Ben walks 10 times as far. How much farther does Ben walk than Eva?",
             svg="", a="600 − 60 = 540 m"),
    ],
    exit=[
        dict(prompt="Work out 26 × 10.", svg="", work=big(f"26 × 10 = {BOX}"), a="260", calc=True),
        dict(prompt="Work out 80 × 2.", svg="", work=big(f"80 × 2 = {BOX}"), a="160", calc=True),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 1 · Step 3 · Multiply by 10"
L["guide_url"] = "https://drive.google.com/file/d/1xoRO_C_U8gvbtBGjf1aUaf5-2kjfdT3P/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>× 10 makes a number 10 times bigger: every digit moves 1 place to the left and a 0 holds the ones place: “___ ones become ___ tens.”</p>
<div class="dnm"><b>Do not miss:</b> show it on the place value chart: every counter moves 1 column left. Never teach “add a zero” as the rule (it breaks for decimals later).</div>
<h4>Key model</h4><p>H | T | O chart with counters before and after × 10; tens rods; a column layout for 40 × 3.</p>
<h4>Avoid</h4><p>“Just add a zero.” Dividing by 10 (next steps).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, add 3-digit numbers, money in QR, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>5 tens = 50.</li><li>Count in 10s: 60.</li><li>The 4 in 142 is worth 40.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot read tens and ones on a place value chart, build 2-digit numbers with base ten first (TA pre-teach).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>multiply</b> = equal groups, find the total</li><li><b>place value</b> = what a digit is worth in its place</li><li><b>digit</b> = 0 to 9</li></ul>
<h4>Teacher words</h4><ul><li>“Each 1 becomes a 10. Each 10 becomes a 100.”</li><li>“Every digit moves 1 place to the left.”</li><li>“What holds the ones place? A 0.”</li></ul>
<h4>Routine</h4><p>Build it, move every counter 1 column left, read the new number, write the sentence.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>5 × 10 with tens rods: 5 tens = 50.</li><li>23 × 10 on the chart: 2 tens become 2 hundreds, 3 ones become 3 tens: 230.</li><li>40 × 3 in a column: 4 tens × 3 = 12 tens = 120.</li></ol>
<h4>Watch for</h4><ul><li><b>Moves only one digit:</b> “EVERY counter moves 1 place left.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A moves the counters, B says “___ ones become ___ tens”. Swap.</p>
<h4>Watch for</h4><ul><li><b>45 × 10 = 4,500:</b> “× 10 moves 1 place, not 2.”</li><li><b>70 × 6 = 42:</b> “7 tens × 6 = 42 tens. What is 42 tens?”</li></ul>
<h4>If stuck</h4><p>Build the number with place value counters and swap each counter for the next one up.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Place value charts and counters on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: × 10 on the chart and multiples of 10 × a 1-digit number. Leave the ★★★ word problems until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>26 × 10 = 260. Shows: × 10 by place value.</li><li>80 × 2 = 160. Shows: uses a tens fact (8 × 2 = 16 tens).</li></ul>
<h4>Show call</h4><p>“True or false: to multiply by 10 you just add a zero.” (It works for whole numbers, but the real reason is that every digit moves 1 place to the left.)</p>""",
    "Sheet": sheet_guide("“___ ones become ___ tens.” “___ × 10 = ___.” “8 × 2 = 16, so 80 × 2 = 16 tens = 160.”",
                         "Place value charts (H T O) and counters, base ten blocks, a multiplication chart."),
}
L["warm_guide"] = warm_guide(["multiply facts", "add 3-digit numbers", "money in QR", "time to 5 minutes"],
                             "Read the boxes aloud. Have a multiplication chart, base ten blocks, plain QR notes and coins, a real clock.")
L["learn_guide"] = _gd(intro="In this lesson we will multiply by 10. Each digit moves 1 place to the left.",
    point="10 ones make 1 ten, so 10 groups of a number turn every one into a ten and every ten into a hundred: each digit moves 1 place to the left.",
    ell="Pre-teach 3 words. Point to the columns: “ones, tens, hundreds”. Chorus: “Each 1 becomes a 10.”",
    student="“___ ones become ___ tens. ___ × 10 = ___.”",
    tier2="Build 23 with counters. Swap each 1 for a 10 and each 10 for a 100. Read the new number: 230.",
    watch="Students who say “add a zero”. Response: “Show me on the chart. Where does each digit go?”")

finish(L, {
    "prereq": [
        dict(intro="In this problem we count tens.", point="5 tens are 50.", ell="Frame: “5 tens is ___.”",
             tier2="Count the rods in 10s: 10, 20, 30, 40, 50.", watch="Writing 5. Response: “Each rod is 10.”", tools=[{"k": "pv10"}],
             stuck="Gate: if counting in tens is not secure, count rods first."),
        dict(intro="In this problem we count in 10s.", point="Each step is 10 more: 60.", ell="Choral count in 10s.",
             tier2="Hundred square: move down 1 row.", watch="Writing 51. Response: “10 more, not 1 more.”", tools=[{"k": "hundred", "multiples": 10}]),
        dict(intro="In this problem we find the value of a digit.", point="The 4 is in the tens place: 4 tens = 40.", ell="Frame: “The 4 is worth ___.”",
             tier2="Put 142 in a place value chart.", watch="Circling 4. Response: “Which column is it in?”", tools=PV(142)),
    ],
    "ido": [
        dict(intro="In this problem we count 5 tens.", point="5 × 10 is 5 groups of 10: 5 tens = 50.",
             steps=["Count the rods: 5.", "Each rod is 10.", "5 tens = 50."],
             say="“5 groups of 10. How many?”", student="“5 × 10 = 50.”",
             ell="Count the rods in 10s with students.", tier2="Real tens rods.",
             watch="Writing 15 (adds). Response: “5 GROUPS of 10.”", tools=MC(10)),
        dict(intro="In this problem we use a place value chart.", point="Every counter becomes 10 times bigger: 2 tens become 2 hundreds, 3 ones become 3 tens. 0 holds the ones place: 230.",
             steps=["Build 23: 2 tens, 3 ones.", "× 10: move every counter 1 column left.", "Read: 2 hundreds, 3 tens, 0 ones = 230."],
             say="“Each 1 becomes a 10. Each 10 becomes a 100.”", student="“3 ones become 3 tens. 23 × 10 = 230.”",
             ell="Point to each column as you say its name.", tier2="Swap real counters: each 1 for a 10, each 10 for a 100.",
             watch="Writing 2,030 or 203. Response: “Move EVERY digit 1 place. What goes in the ones?”", tools=PV(23)),
        dict(intro="In this problem we multiply a multiple of 10 in a column.", point="40 is 4 tens. 4 tens × 3 = 12 tens = 120: the fact 4 × 3 = 12, now in tens.",
             steps=["Ones: 0 × 3 = 0. Write 0.", "Tens: 4 × 3 = 12 tens.", "12 tens = 1 hundred 2 tens: write 12.", "Read 120."],
             say="“4 × 3 = 12, so 4 tens × 3 = 12 tens.”", student="“40 × 3 = 120.”",
             ell="Frame: “___ tens × 3 = ___ tens.”", tier2="4 tens rods, 3 times. Swap 10 rods for a hundred flat.",
             watch="Writing 12 (forgets the 0 ones). Response: “12 tens. How many is 12 tens?”", tools=COL(40, 3)),
    ],
    "wedo": [
        dict(intro="In this problem we use a bar of 10s.", point="7 parts of 10: 7 × 10 = 70.",
             steps=["Count the parts: 7.", "Each part is 10.", "Write 70."],
             ell="Partners count in 10s along the bar.", tier2="Touch each part: 10, 20, 30 ...", watch="Writing 17. Response: “7 GROUPS of 10.”", tools=MC(10)),
        dict(intro="In this problem we draw counters after × 10.", point="3 tens become 3 hundreds, 5 ones become 5 tens: 350.",
             steps=["Look at 35: 3 tens, 5 ones.", "Draw 3 hundreds and 5 tens.", "Write 350."],
             ell="Frame: “___ ones become ___ tens.”", tier2="Move real counters on a chart first.",
             watch="Drawing 3 tens and 5 ones again. Response: “× 10: move 1 column left.”", tools=PV(35)),
        dict(intro="In this problem we multiply 70 × 6 in a column.", point="7 tens × 6 = 42 tens = 420.",
             steps=["Ones: 0 × 6 = 0.", "Tens: 7 × 6 = 42 tens.", "Write 420."],
             ell="Frame: “7 × 6 = 42, so 70 × 6 = ___.”", tier2="Multiplication chart: read down the 6s column to 42.",
             watch="Writing 42. Response: “42 TENS.”", tools=COL(70, 6)),
        dict(intro="In this problem we check Tiny's answer.", point="× 10 moves each digit 1 place, not 2: 45 × 10 = 450.",
             steps=["Put 45 in a chart.", "Move each digit 1 place left.", "Read 450. Circle No."],
             ell="Frame: “Tiny is wrong. 45 × 10 = ___.”", tier2="Build 45 with counters and swap.",
             watch="Agreeing with Tiny. Response: “4,500 is 45 × 100. How many places for × 10?”", tools=PV(45)),
    ],
    "youdo": [
        dict(intro="Multiply by 10.", point="A 1-digit number × 10 is that many tens.",
             steps=["1. Say the tens: 4 tens.", "2. Write 40.", "3. Do the next two."],
             tell="“10 × 6 is the same as 6 × 10.”", ell="Frame: “___ tens is ___.”",
             tier2="Count in 10s on fingers.", watch="Writing 14. Response: “4 GROUPS of 10.”", tools=MC(10)),
        dict(intro="Use the chart for 31 × 10.", point="3 tens become 3 hundreds, 1 one becomes 1 ten: 310.",
             steps=["1. Look at 31 on the top chart.", "2. Look at the bottom chart.", "3. Read 310."],
             tell="“Every counter moved 1 column left.”", ell="Frame: “31 × 10 = ___.”",
             tier2="Move counters on a chart.", watch="Writing 301. Response: “Where did the 1 one go? It became 1 ten.”", tools=PV(31)),
        dict(intro="Use a fact you know.", point="8 × 2 = 16, so 80 × 2 = 16 tens = 160. 3 × 9 = 27, so 30 × 9 = 270.",
             steps=["1. Cover the 0: 8 × 2 = 16.", "2. It is 16 tens.", "3. Write 160. Do 30 × 9 the same way."],
             tell="“Find the small fact first.”", ell="Frame: “8 × 2 = 16, so 80 × 2 = ___.”",
             tier2="Multiplication chart.", watch="Writing 16. Response: “16 TENS.”", tools=MC(2)),
        dict(intro="Multiply in a column.", point="6 tens × 5 = 30 tens = 300.",
             steps=["1. Ones: 0 × 5 = 0.", "2. Tens: 6 × 5 = 30 tens.", "3. Write 300."],
             tell="“Start with the ones.”", ell="Frame: “6 × 5 = 30, so 60 × 5 = ___.”",
             tier2="Base ten rods.", watch="Writing 30. Response: “30 TENS.”", tools=COL(60, 5)),
        dict(intro="Find the missing numbers.", point="× 10 moves each digit 1 place left, so go back 1 place: 140 is 14 × 10.",
             steps=["1. What × 10 makes 140?", "2. Move each digit 1 place right: 14.", "3. Do 670 the same way: 67."],
             tell="“Check: does 14 × 10 make 140?”", ell="Frame: “___ × 10 = 140.”",
             tier2="Use a place value chart backward.", watch="Writing 1,400. Response: “Check it: 1,400 × 10 is bigger.”", tools=PV(140)),
        dict(intro="Solve the word problem.", point="7 books of 40 pages: 7 × 40 = 7 × 4 tens = 28 tens = 280.",
             steps=["1. Find the groups: 7 books.", "2. Each has 40 pages.", "3. 7 × 4 = 28, so 7 × 40 = 280."],
             tell="“Equal groups: multiply.”", ell="Pre-teach “each”. Frame: “Omar reads ___ pages.”",
             tier2="Draw 7 bars of 40.", watch="Writing 47 (adds). Response: “7 GROUPS of 40.”", tools=COL(40, 7)),
        dict(intro="Solve the word problem.", point="30 m, 6 times: 6 × 3 tens = 18 tens = 180 m.",
             steps=["1. 6 groups of 30.", "2. 6 × 3 = 18.", "3. 18 tens = 180 m."],
             tell="“Write the unit: m.”", ell="Frame: “Sara runs ___ m.”",
             tier2="Draw 6 bars of 30.", watch="Writing 36. Response: “6 GROUPS of 30.”", reveals="Uses tens facts in context.", tools=COL(30, 6)),
        dict(intro="Solve the two-step problem.", point="Ben walks 60 × 10 = 600 m. Then compare: 600 − 60 = 540 m farther.",
             steps=["1. Ben: 60 × 10 = 600 m.", "2. Compare: 600 − 60.", "3. 540 m farther."],
             tell="“Two steps: multiply, then subtract.”", ell="Pre-teach “10 times as far” and “farther”.",
             tier2="Draw a bar for Eva and 10 bars for Ben.", watch="Stopping at 600. Response: “How much FARTHER? Subtract.”",
             reveals="Solves a two-step problem with × 10."),
    ],
    "exit": [
        dict(intro="Multiply by 10.", point="26 × 10 = 260.", ell="Read the task aloud once.", tier2="Place value chart allowed.",
             watch="Writing 2,600 or 206. Note it for tomorrow.", reveals="× 10 by place value.", calc=True),
        dict(intro="Use a fact you know.", point="8 × 2 = 16, so 80 × 2 = 16 tens = 160.", ell="Read the task aloud once.", tier2="No prompting.",
             watch="Writing 16. Note it for tomorrow.", reveals="Uses a tens fact.", calc=True),
    ],
})

# keep the CCSS test items (NBT Q10 row form, Q11 word problem) early in You Do so they stay on the main sheet
_yd = L["youdo"]
L["youdo"] = [_yd[0], _yd[2], _yd[5], _yd[3], _yd[1], _yd[4], _yd[6], _yd[7]]
for p_, st in zip(L["youdo"], (1, 1, 1, 2, 2, 2, 3, 3)): p_["stars"] = st
