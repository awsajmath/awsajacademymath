"""G3 · Multiply by 10.
Sources: WRM Year 4 Spring Block 1 (Multiplication and division B) Step 3 teaching slides, worksheet, TA pre-teach,
answers and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: tens rods, bars of 10s, H | T | O
charts with counters before and after × 10 (each counter moves 1 column left), and column (vertical) layouts.
CCSS test items added (NBT test Q9 to Q12, 3.NBT.A.3): a multiple of 10 × a 1-digit number in a column and in a
row ("8 × 2 = 16, so 80 × 2 = 16 tens"), and word problems (7 books × 40 pages; 30 m 6 times).
Never "add a zero" (Guide D and lessons/README.md): the digits move 1 place to the left and 0 holds the ones place."""
from defs._yb20 import BOX, choices, finish, sheet_guide, warm_guide, _gd, big, fr, pvx, vcol, strip, tens_rods, track
from defs._pic_size import paper as _paper
_pvx = pvx
pvx = lambda *a, **k: _paper(_pvx(*a, **k), 46, 150)   # picture fixes G3 (pattern 7): counters big enough to count on paper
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
        dict(q=f'Count the money.<div class="vis">{money_svg([5, 1], [50, 10])}</div>{big(f"QR {BOX} and {BOX} dh")}', a="QR 6 and 60 dh",
             slide="Count the money: QR 5, QR 1, 50 dh and 10 dh.", strand="Money", when="last term"),
        dict(q=f'Write the time.<div class="vis">{clock(11, 35, r=70)}</div>{big(f"{BOX} : {BOX}")}', a="11:35",
             slide="What time does the clock show?", strand="Time", when="last term"),
    ],
    prereq=[
        dict(q=f'Count in 10s.<div class="vis">{tens_rods(5, s=12)}</div>{big("5 tens = " + BOX)}', a="50", slide="5 tens = ___"),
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
        dict(prompt="Dalal says, “45 × 10 = 4,500.” Is Dalal right?", svg="", work=choices(["Yes", "No"]) + big(f"45 × 10 = {BOX}"), a="No. 45 × 10 = 450."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg="", work=big(f"4 × 10 = {BOX}") + big(f"10 × 6 = {BOX}") + big(f"9 × 10 = {BOX}"), a="40, 60, 90"),
        dict(stars=1, prompt="Use the place value chart. Work out 31 × 10.", svg=pvx(31, 10), work=big(f"31 × 10 = {BOX}"), a="310", calc=False),
        dict(stars=1, prompt="Complete. Use a fact you know.", svg="", work=big(f"80 × 2 = {BOX}") + big(f"30 × 9 = {BOX}"), a="160, 270"),
        dict(stars=2, prompt="Multiply.", svg=vcol("60", "5", heads="HTO"), work="", a="300"),
        dict(stars=2, prompt="Write the missing numbers.", svg="", work=big(f"{BOX} × 10 = 140") + big(f"10 × {BOX} = 670"), a="14, 67"),
        dict(stars=2, multistep=False, prompt="Omar reads 7 books. Each book has 40 pages. How many pages does Omar read?", svg="", work=big(f"{BOX} pages"), a="280 pages"),
        dict(stars=3, prompt="Sara runs 30 m. She runs it 6 times. How many meters does she run?", svg="", work=big(f"{BOX} m"), a="180 m"),
        dict(stars=3, multistep=True, work="", prompt="Eman walks 60 m to school. Bilal walks 10 times as far. How much farther does Bilal walk than Eman?",
             svg="", a="600 − 60 = 540 m"),
    ],
    exit=[
        dict(prompt="Work out 26 × 10.", svg="", work=big(f"26 × 10 = {BOX}"), a="260", calc=True),
        dict(prompt="Work out 50 × 4.", svg="", work=big(f"50 × 4 = {BOX}"), a="200", calc=True),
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
<div class="dnm"><b>Gate:</b> if students cannot read tens and ones on a place value chart, build 2-digit numbers with base ten first (instructional assistant pre-teach).</div>""",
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
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>26 × 10 = 260. Shows: × 10 by place value.</li><li>50 × 4 = 200. Shows: uses a tens fact (5 × 4 = 20 tens).</li></ul>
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

# Visual / concrete support card for every problem, warm-up guides with tools (26 Nov).
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
X10 = lambda n: S([f"Build {n} with place value counters.", "Swap each 1 for a 10 and each 10 for a 100.", f"Read the new number: {n * 10}."],
                  ["Draw an H T O chart.", f"Draw {n} on the top chart.", "Draw each counter 1 column left on the bottom chart."],
                  "“× 10: each 1 becomes a 10, each 10 becomes a 100. 0 holds the ones place.”", "Start with a 1-digit number: 3 × 10.", PV(n))
TF_ = lambda a, b: S([f"Make {b} groups of {a // 10} ten rods.", f"Count the rods: {a // 10 * b} tens.", f"Swap 10 rods for a hundred flat: {a * b}."],
                     [f"Write the fact: {a // 10} × {b} = {a // 10 * b}.", f"Write “tens” after it: {a // 10 * b} tens = {a * b}."],
                     f"“{a // 10} × {b} = {a // 10 * b}, so {a // 10} tens × {b} = {a // 10 * b} tens.”", "Use the multiplication chart for the small fact.", COL(a, b))
SUP = {
    "prereq": [S(["Count 5 ten rods in 10s: 10, 20, 30, 40, 50."], ["Draw 5 rods. Write 10 on each."], "“5 tens is 50.”", "Count 5 bundles of 10 straws.", [{"k": "bundles", "tens": 5, "ones": 0}]),
               S(["Count bundles of 10 straws: 40, 50. Add 1 more bundle: 60."], ["Draw a number line in 10s. Jump 10 from 50."], "“10 more each time.”", "Move down 1 row on a hundred square.",
                 [{"k": "numberline", "from": 0, "to": 100, "step": 10, "jumps": [[40, 50, "+10"], [50, 60, "+10"]]}]),
               S(["Build 142 with base 10: 1 flat, 4 rods, 2 cubes.", "The 4 is 4 rods: 40."], ["Write 142 in a place value chart.", "Point to the tens column."], "“The 4 is in the tens place: 4 tens.”",
                 "Read each digit with its place.", PV(142))],
    "ido": [S(["Count 5 ten rods: 10, 20, 30, 40, 50."], ["Draw 5 bars of 10.", "Count in 10s."], "“5 × 10 is 5 groups of 10.”", "Count on fingers in 10s.", [{"k": "bundles", "tens": 5, "ones": 0}]),
            X10(23), TF_(40, 3)],
    "wedo": [S(["Count 7 ten rods: 70."], ["Draw 7 parts of 10.", "Count in 10s."], "“7 groups of 10 is 70.”", "Count on fingers in 10s.", [{"k": "bundles", "tens": 7, "ones": 0}]),
             X10(35), TF_(70, 6),
             S(["Build 45 with counters.", "Swap each 1 for a 10, each 10 for a 100: 450.", "4,500 needs 2 moves: that is × 100."], ["Draw 45 and 450 in charts.", "Draw arrows 1 column left."],
               "“× 10 moves each digit 1 place, not 2.”", "Compare 45 × 10 and 45 × 100.", PV(45))],
    "youdo": [S(["Count 4 rods, then 6 rods, then 9 rods, in 10s."], ["Draw the rods for each one."], "“A number × 10 is that many tens.”", "10 × 6 is the same as 6 × 10.", [{"k": "bundles", "tens": 4, "ones": 0}]),
              TF_(80, 2),
              S(["Make 7 groups of 4 ten rods: 28 tens.", "Swap 20 rods for 2 hundred flats: 280."], ["Draw 7 bars of 40.", "Write 7 × 4 = 28, so 7 × 40 = 280."],
                "“7 books of 40 pages: 7 × 4 tens = 28 tens.”", "Count in 40s: 40, 80, 120 ...", COL(40, 7)),
              TF_(60, 5), X10(31),
              S(["Build 140 with counters: 1 hundred, 4 tens.", "Move each counter 1 column right: 1 ten, 4 ones = 14."], ["Draw 140 in a chart.", "Draw each digit 1 column right."],
                "“To undo × 10, move each digit 1 place right.”", "Check: 14 × 10 = 140?", PV(140)),
              S(["Make 6 groups of 3 ten rods: 18 tens.", "18 tens = 180."], ["Draw 6 bars of 30.", "Write 6 × 3 = 18, so 6 × 30 = 180."], "“6 times 3 tens is 18 tens.”",
                "Count in 30s: 30, 60, 90 ...", COL(30, 6)),
              S(["Make Eman's 60 with 6 rods.", "Bilal walks 10 times as far: swap each rod for a hundred flat: 600.", "Take 60 from 600: 540."], ["Draw 1 bar for Eman (60) and a long bar for Bilal (600).", "Find the difference."],
                "“Step 1: × 10. Step 2: how much farther: subtract.”", "Use a number line from 60 to 600.", [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Bilal", "value": 600}, {"label": "Eman", "value": 60}], "diff": "?", "answer": 540, "unit": "m"}])],
    "exit": [X10(26), TF_(50, 4)],
}

_NOTES = {
    "prereq": [
        dict(intro="In this problem we count tens.", point="Each rod is 1 ten, so 5 rods are 5 tens: 50.", steps=["Count the rods: 5.", "Count in 10s: 50."], ell="Frame: “5 tens is ___.”",
             tier2="Count the rods in 10s: 10, 20, 30, 40, 50.", watch="Writing 5. Response: “Each rod is 10.”", tools=[{"k": "bundles", "tens": 5, "ones": 0}],
             stuck="Gate: if counting in tens is not secure, count rods first."),
        dict(intro="In this problem we count in 10s.", point="Each step is 1 more ten: 4 tens, 5 tens, 6 tens. 60.", steps=["Say 40, 50.", "1 more ten: 60."], ell="Choral count in 10s.",
             tier2="Hundred square: move down 1 row.", watch="Writing 51. Response: “10 more, not 1 more.”", tools=[{"k": "hundred", "multiples": 10}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [40, 50]}]),
        dict(intro="In this problem we find the value of a digit.", point="The 4 is in the tens place: 4 tens = 40.", steps=["Find the place of the 4: tens.", "4 tens is 40.", "Circle 40."], ell="Frame: “The 4 is worth ___.”",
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
        dict(intro="In this problem we check Dalal's answer.", point="× 10 moves each digit 1 place, not 2: 45 × 10 = 450.",
             steps=["Put 45 in a chart.", "Move each digit 1 place left.", "Read 450. Circle No."],
             ell="Frame: “Dalal is wrong. 45 × 10 = ___.”", tier2="Build 45 with counters and swap.",
             watch="Agreeing with Dalal. Response: “4,500 is 45 × 100. How many places for × 10?”", tools=PV(45)),
    ],
    "youdo": [
        dict(intro="Multiply by 10.", point="A 1-digit number × 10 is that many tens.",
             steps=["Say the tens: 4 tens.", "Write 40.", "Do the next two."],
             tell="“10 × 6 is the same as 6 × 10.”", ell="Frame: “___ tens is ___.”",
             tier2="Count in 10s on fingers.", watch="Writing 14. Response: “4 GROUPS of 10.”", tools=MC(10)),
        dict(intro="Use the chart for 31 × 10.", point="3 tens become 3 hundreds, 1 one becomes 1 ten: 310.",
             steps=["Look at 31 on the top chart.", "Look at the bottom chart.", "Read 310."],
             tell="“Every counter moved 1 column left.”", ell="Frame: “31 × 10 = ___.”",
             tier2="Move counters on a chart.", watch="Writing 301. Response: “Where did the 1 one go? It became 1 ten.”", tools=PV(31)),
        dict(intro="Use a fact you know.", point="8 × 2 = 16, so 80 × 2 = 16 tens = 160. 3 × 9 = 27, so 30 × 9 = 270.",
             steps=["Cover the 0: 8 × 2 = 16.", "It is 16 tens.", "Write 160. Do 30 × 9 the same way."],
             tell="“Find the small fact first.”", ell="Frame: “8 × 2 = 16, so 80 × 2 = ___.”",
             tier2="Multiplication chart.", watch="Writing 16. Response: “16 TENS.”", tools=MC(2)),
        dict(intro="Multiply in a column.", point="6 tens × 5 = 30 tens = 300.",
             steps=["Ones: 0 × 5 = 0.", "Tens: 6 × 5 = 30 tens.", "Write 300."],
             tell="“Start with the ones.”", ell="Frame: “6 × 5 = 30, so 60 × 5 = ___.”",
             tier2="Base ten rods.", watch="Writing 30. Response: “30 TENS.”", tools=COL(60, 5)),
        dict(intro="Find the missing numbers.", point="× 10 moves each digit 1 place left, so go back 1 place: 140 is 14 × 10.",
             steps=["What × 10 makes 140?", "Move each digit 1 place right: 14.", "Do 670 the same way: 67."],
             tell="“Check: does 14 × 10 make 140?”", ell="Frame: “___ × 10 = 140.”",
             tier2="Use a place value chart backward.", watch="Writing 1,400. Response: “Check it: 1,400 × 10 is bigger.”", tools=PV(140)),
        dict(intro="Solve the word problem.", point="7 books of 40 pages: 7 × 40 = 7 × 4 tens = 28 tens = 280.",
             steps=["Find the groups: 7 books.", "Each has 40 pages.", "7 × 4 = 28, so 7 × 40 = 280."],
             tell="“Equal groups: multiply.”", ell="Pre-teach “each”. Frame: “Omar reads ___ pages.”",
             tier2="Draw 7 bars of 40.", watch="Writing 47 (adds). Response: “7 GROUPS of 40.”", tools=COL(40, 7)),
        dict(intro="Solve the word problem.", point="30 m, 6 times: 6 × 3 tens = 18 tens = 180 m.",
             steps=["6 groups of 30.", "6 × 3 = 18.", "18 tens = 180 m."],
             tell="“Write the unit: m.”", ell="Frame: “Sara runs ___ m.”",
             tier2="Draw 6 bars of 30.", watch="Writing 36. Response: “6 GROUPS of 30.”", reveals="Uses tens facts in context.", tools=COL(30, 6)),
        dict(intro="Solve the two-step problem.", point="Bilal walks 60 × 10 = 600 m. Then compare: 600 − 60 = 540 m farther.",
             steps=["Bilal: 60 × 10 = 600 m.", "Compare: 600 − 60.", "540 m farther."],
             tell="“Two steps: multiply, then subtract.”", ell="Pre-teach “10 times as far” and “farther”.",
             tier2="Draw a bar for Eman and 10 bars for Bilal.", watch="Stopping at 600. Response: “How much FARTHER? Subtract.”",
             reveals="Solves a two-step problem with × 10.", tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "Bilal", "value": 600}, {"label": "Eman", "value": 60}], "diff": "?", "answer": 540, "unit": "m"}]),
    ],
    "exit": [
        dict(intro="In this problem we multiply 26 by 10.", point="Every digit moves 1 place to the left: 2 tens become 2 hundreds, 6 ones become 6 tens, 0 holds the ones: 260.",
             steps=["2 tens become 2 hundreds.", "6 ones become 6 tens.", "0 holds the ones: 260."], ell="Read the task aloud once.", tier2="Place value chart allowed.",
             watch="Writing 2,600 or 206. Note it for tomorrow.", reveals="× 10 by place value.", tools=PV(26), calc=True),
        dict(intro="In this problem we use a fact we know.", point="50 is 5 tens. 5 × 4 = 20, so 5 tens × 4 = 20 tens = 200.",
             steps=["Cover the 0: 5 × 4 = 20.", "It is 20 tens: 200."], ell="Read the task aloud once.", tier2="No prompting.",
             watch="Writing 20. Note it for tomorrow.", reveals="Uses a tens fact.", tools=COL(50, 4), calc=True),
    ],
}
for _sec, _ss in SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
finish(L, _NOTES)

# keep the CCSS test items (NBT Q10 row form, Q11 word problem) early in You Do so they stay on the main sheet
_yd = L["youdo"]
L["youdo"] = [_yd[0], _yd[2], _yd[5], _yd[3], _yd[1], _yd[4], _yd[6], _yd[7]]
for p_, st in zip(L["youdo"], (1, 1, 1, 2, 2, 2, 3, 3)): p_["stars"] = st

L["warm4_guides"] = [
    _gd(intro="In this box we multiply.", steps=["Read 6 × 8.", "5 × 8 = 40, add 1 more 8.", "Write 48."], point="6 × 8 is 6 groups of 8: 5 groups is 40, 1 more group is 48.",
        ell="Frame: “6 × 8 = ___.”", tier2="Give a multiplication chart.", watch="Writing 14 (6 + 8). Response: “6 groups of 8.”",
        tools=[{"k": "multchart", "col": 8, "hit": [6, 8]}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}],
        support=S(["Make 6 rows of 8 counters.", "Count in 8s: 8, 16 ... 48."], ["Draw 6 rows of 8 dots.", "Ring 5 rows: 40. Add 1 row: 48."], "“5 eights and 1 more eight.”",
                  "Double 3 × 8 = 24.", [{"k": "array", "rows": 6, "cols": 8, "showTotal": True}])),
    _gd(intro="In this box we add 3-digit numbers.", steps=["Ones: 2 + 6 = 8.", "Tens: 7 + 5 = 12 tens. Exchange 10 tens for 1 hundred.", "Hundreds: 4 + 1 + 1 = 6.", "Write 628."],
        point="12 tens is 1 hundred and 2 tens, so we exchange.", ell="Frame: “472 + 156 = ___.”", tier2="Give base 10.", watch="Writing 5,128. Response: “12 tens: exchange 10 tens for a hundred.”",
        tools=[{"k": "column", "op": "+", "a": 472, "b": 156}],
        support=S(["Make 472 and 156 with base 10.", "Put the ones, tens and hundreds together.", "Exchange 10 tens for 1 hundred."], ["Jump + 100, + 50, + 6 on a number line from 472."],
                  "“Ten tens make 1 hundred.”", "Add the ones first. Then the tens and hundreds.", [{"k": "column", "op": "+", "a": 472, "b": 156}])),
    _gd(intro="In this box we count money.", steps=["Count the notes: QR 5 + QR 1 = QR 6.", "Count the coins: 50 dh + 10 dh = 60 dh.", "Write QR 6 and 60 dh."],
        point="Count the riyals first, then the dirhams.", ell="Frame: “QR ___ and ___ dh.”", tier2="Give play notes and coins.",
        watch="Writing QR 66. Response: “Notes are riyals. Coins are dirhams.”", tools=[{"k": "coins", "bills": [5, 1], "coins": [50, 10], "total": True}],
        support=S(["Put down QR 5 and QR 1: QR 6.", "Add 50 dh and 10 dh: 60 dh."], ["Draw the notes and coins.", "Write the riyals, then the dirhams."], "“Riyals first, then dirhams.”",
                  "Count the notes alone first.", [{"k": "coins", "bills": [5, 1], "coins": [50, 10]}])),
    _gd(intro="In this box we tell the time.", steps=["The short hand is past 11: 11.", "The long hand is on 7: count in 5s to 35.", "Write 11:35."],
        point="Count the minutes in 5s to the long hand; the short hand shows the hour it has passed.", ell="Frame: “It is ___.”", tier2="Give a geared clock.",
        watch="Writing 7:55 (swaps the hands). Response: “The short hand shows the hour.”", tools=[{"k": "clock", "time": "11:35"}],
        support=S(["Set a geared clock to 11:00.", "Turn the long hand to 7, counting in 5s: 35."], ["Write 5, 10, 15 ... around the clock face."], "“Count in 5s for the minutes.”",
                  "Do 11:30 first.", [{"k": "clock", "time": "11:35"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "countingstick", "step": 8, "ask": [6]}, {"k": "multchart", "col": 8, "hit": [6, 8]}],
        [{"k": "base10", "a": 472, "b": 156, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 472, "b": 156}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 472}],
        [{"k": "coins", "bills": [5, 1], "coins": [50, 10], "total": True}, {"k": "numberline", "from": 0, "to": 700, "step": 100, "labels": "ends", "jumps": [[0, 500, "+500"], [500, 600, "+100"], [600, 650, "+50"], [650, 660, "+10"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 700, "step": 100, "label": "dh"}, "pairs": [["QR 6 and 60 dh", "?"]], "answers": [660]}],
        [{"k": "clock", "time": "11:35"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 35, "show": "?", "answer": 35}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [7]}],
    ],
    "prereq": [
        [{"k": "base10", "a": 50, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 0}],
        [{"k": "countingstick", "step": 10}, {"k": "hundred", "multiples": 10}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [40, 50]}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "142"}, {"k": "base10", "a": 142, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 142, "split": True}],
    ],
    "ido": [
        [{"k": "countingstick", "step": 10}, {"k": "multchart", "col": 10}, {"k": "hundred", "end": 100, "multiples": 10}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "23"}, {"k": "pvslide", "n": 23, "op": "×", "by": 10}, {"k": "base10", "a": 23, "op": "show", "cols": ["T", "O"]}],
        [{"k": "equalgroups", "groups": 3, "each": 40, "total": "?", "answer": 120}, {"k": "column", "op": "x", "a": "40", "b": "3", "mode": "steps"}, {"k": "areamodel", "a": 40, "b": 3, "split": "place"}],
    ],
    "wedo": [
        [{"k": "countingstick", "step": 10}, {"k": "multchart", "col": 10}, {"k": "hundred", "end": 100, "multiples": 10}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "35"}, {"k": "pvslide", "n": "35", "op": "×", "by": 10}, {"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}],
        [{"k": "equalgroups", "groups": 6, "each": 70, "total": "?", "answer": 420}, {"k": "column", "op": "x", "a": "70", "b": "6", "mode": "steps"}, {"k": "areamodel", "a": 70, "b": 6, "split": "place"}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "45"}, {"k": "pvslide", "n": 45, "op": "×", "by": 10}, {"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}],
    ],
    "youdo": [
        [{"k": "countingstick", "step": 10}, {"k": "multchart", "col": 10}, {"k": "hundred", "end": 100, "multiples": 10}],
        [{"k": "countingstick", "step": 2}, {"k": "multchart", "col": 2}, {"k": "hundred", "end": 100, "multiples": 2}],
        [{"k": "equalgroups", "groups": 7, "each": 40, "total": "?", "answer": 280}, {"k": "column", "op": "x", "a": "40", "b": "7", "mode": "steps"}, {"k": "areamodel", "a": 40, "b": 7, "split": "place"}],
        [{"k": "equalgroups", "groups": 5, "each": 60, "total": "?", "answer": 300}, {"k": "column", "op": "x", "a": "60", "b": "5", "mode": "steps"}, {"k": "areamodel", "a": 60, "b": 5, "split": "place"}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "31"}, {"k": "pvslide", "n": 31, "op": "×", "by": 10}, {"k": "base10", "a": 31, "op": "show", "cols": ["T", "O"]}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "140"}, {"k": "base10", "a": 140, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 140, "split": True}],
        [{"k": "equalgroups", "groups": 6, "each": 30, "total": "?", "answer": 180}, {"k": "column", "op": "x", "a": "30", "b": "6", "mode": "steps"}, {"k": "areamodel", "a": 30, "b": 6, "split": "place"}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Bilal", "value": 600}, {"label": "Eman", "value": 60}], "diff": "?", "answer": 540, "unit": "m"}, {"k": "barbuilder", "story": "Eman walks 60 m to school. Bilal walks 10 times as far. How much farther does Bilal walk than Eman?", "target": {"mode": "compare", "bars": [{"label": "Bilal", "value": 600}, {"label": "Eman", "value": 60}], "diff": "?", "answer": 540, "unit": "m"}}, {"k": "column", "op": "-", "a": 600, "b": 60, "mode": "steps"}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "26"}, {"k": "pvslide", "n": 26, "op": "×", "by": 10}, {"k": "base10", "a": 26, "op": "show", "cols": ["T", "O"]}],
        [{"k": "equalgroups", "groups": 4, "each": 50, "total": "?", "answer": 200}, {"k": "column", "op": "x", "a": "50", "b": "4", "mode": "steps"}, {"k": "areamodel", "a": 50, "b": 4, "split": "place"}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}),
        ({"k": "column", "op": "+", "a": 472, "b": 156}, {"k": "base10", "a": 472, "b": 156, "op": "+", "cols": ["H", "T", "O"]}),
        ({"k": "coins", "bills": [5, 1], "coins": [50, 10], "total": True}, {"k": "numberline", "from": 0, "to": 700, "step": 100, "labels": "ends", "jumps": [[0, 500, "+500"], [500, 600, "+100"], [600, 650, "+50"], [650, 660, "+10"]], "label": "dh"}),
        ({"k": "clock", "time": "11:35"}, {"k": "clock", "time": "11:35"}),
    ],
    "prereq": [
        ({"k": "base10", "a": 50, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 0}),
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "jumps": [[40, 50, "+10"], [50, 60, "+10"]]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [40, 50]}),
        ({"k": "base10", "a": 142, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "142"}),
    ],
    "ido": [
        ({"k": "base10", "a": 50, "op": "show", "cols": ["T", "O"]}, {"k": "countingstick", "step": 10}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "23"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "23"}),
        ({"k": "equalgroups", "groups": 3, "each": 40, "total": "?", "answer": 120}, {"k": "column", "op": "x", "a": "40", "b": "3", "mode": "steps"}),
    ],
    "wedo": [
        ({"k": "base10", "a": 70, "op": "show", "cols": ["T", "O"]}, {"k": "countingstick", "step": 10}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "35"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "35"}),
        ({"k": "equalgroups", "groups": 6, "each": 70, "total": "?", "answer": 420}, {"k": "column", "op": "x", "a": "70", "b": "6", "mode": "steps"}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "45"}, {"k": "pvslide", "n": 45, "op": "×", "by": 10}),
    ],
    "youdo": [
        ({"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}, {"k": "countingstick", "step": 10}),
        ({"k": "column", "op": "x", "a": "40", "b": "7", "mode": "steps"}, {"k": "countingstick", "step": 2}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "140"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "140"}),
        ({"k": "equalgroups", "groups": 5, "each": 60, "total": "?", "answer": 300}, {"k": "column", "op": "x", "a": "60", "b": "5", "mode": "steps"}),
        ({"k": "base10", "a": 31, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "31"}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "140"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "140"}),
        ({"k": "equalgroups", "groups": 6, "each": 30, "total": "?", "answer": 180}, {"k": "barmodel", "mode": "equal", "total": "?", "groups": 6, "each": 30, "answer": 180}),
        ({"k": "base10", "a": 600, "b": 60, "op": "-", "cols": ["H", "T", "O"]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Bilal", "value": 600}, {"label": "Eman", "value": 60}], "diff": "?", "answer": 540, "unit": "m"}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": "26"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "26"}),
        ({"k": "equalgroups", "groups": 4, "each": 50, "total": "?", "answer": 200}, {"k": "column", "op": "x", "a": "50", "b": "4", "mode": "steps"}),
    ],
})

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)

# ---------- L3 word problems (Tim, 11 Dec): Read, Circle, Draw, Write, Solve; a Times as many bar for step 1 ----------
import defs._wordprob as WP  # noqa: E402
WP.rcdws(L, {}, {("youdo", 7): dict(steps=WP.two("g3", "60 m and 10 times", "Times as many", "60 × 10 = 600", "Compare", "600 − 60 = 540", "Point to the gap."))})
WP.put_pic(L["youdo"][7], WP.bar_svg("Times as many", 10, 60, "?", ("Eman", "Bilal")))
