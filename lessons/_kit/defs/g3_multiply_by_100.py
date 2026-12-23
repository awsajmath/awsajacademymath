"""G3 · Multiply by 100.
Sources: WRM Year 4 Spring Block 1 (Multiplication and division B) Step 4 teaching slides, worksheet, TA pre-teach,
answers and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: hundreds flats, bars of 100s, plain
QR 100 notes, Th | H | T | O charts with counters before and after × 100 (each counter moves 2 columns left).
× 100 is × 10 and × 10 again. Never "add two zeros" (Guide D and lessons/README.md): the digits move 2 places to the
left and 0s hold the tens and ones places. Test formats practised: circle all that apply, compare with < > =,
missing numbers, a word problem."""
from defs._yb20 import BOX, choices, finish, sheet_guide, warm_guide, _gd, big, fr, xeq, pvx, strip, flats
from defs._w07_g3 import clock
from lessons import money_svg, notes_svg

C4 = ("Th", "H", "T", "O")
PV = lambda n: [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": str(n)}]
MC = lambda c: [{"k": "multchart", "col": c}]
CMP = lambda a, b: xeq([a, "o", b], fs=34, write=True)

L = dict(
    id="G3_Multiply_by_100", warm_h=30, check_h=48,
    tools=["pvchart", "pv100", "multchart", "coins"],
    grade="Grade 3",
    title="Multiply by 100",
    ican="I can multiply by 100 and use place value to explain it.",
    ccss="3.NBT.A.3",
    wrm="WRM Year 4 · Spring Block 1 · Step 4",
    student_intro="In this lesson we will multiply by 100. Each digit moves 2 places to the left.",
    warm4=[
        dict(q=big("9 × 6 ="), a="54", slide="9 × 6 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=big("34 × 10 ="), a="340", slide="34 × 10 = ___", strand="Multiply", when="last week", calc=True),
        dict(q=f'Count the money.<div class="vis">{money_svg([5, 5], [50], grade="Grade 2")}</div>{big(f"QR {BOX} and {BOX} dh")}', a="QR 10 and 50 dh",
             slide="Count the money: QR 5, QR 5 and 50 dh.", strand="Money", when="last month"),
        dict(q=f'Write the time.<div class="vis">{clock(2, 50, r=70)}</div>{big(f"{BOX} : {BOX}")}', a="2:50",
             slide="What time does the clock show?", strand="Time", when="last term"),
    ],
    prereq=[
        dict(q=f'Count in 100s.<div class="vis">{flats(4, s=6)}</div>{big("4 hundreds = " + BOX)}', a="400", slide="4 hundreds = ___"),
        dict(q=big(f"10 × 10 = {BOX}"), a="100", slide="10 × 10 = ___", calc=True),
        dict(q=f'What is the 3 worth in 1,350? Circle.{choices(["3", "30", "300"])}', a="300", slide="What is the 3 worth in 1,350?"),
    ],
    intro=dict(
        vocab=[("multiply", "make equal groups and find the total"), ("hundreds", "groups of 100"), ("place value", "what a digit is worth in its place")],
        svg=pvx(14, 100, cols=C4),
        rule="× 100 makes a number 100 times bigger. It is × 10, then × 10 again. Each digit moves 2 places to the left. 0s hold the tens and ones places.",
        stem="___ ones become ___ hundreds. ___ × 100 = ___.",
    ),
    ido=[
        dict(prompt="Count the hundreds. Complete.", svg=flats(4), work=big(f"4 × 100 = {BOX}"), a="400", calc=False),
        dict(prompt="Use the place value chart. Work out 14 × 100.", svg=pvx(14, 100, cols=C4), work=big(f"14 × 100 = {BOX}"), a="1,400", calc=False),
        dict(prompt="There are 7 boxes of 100 crayons. Circle all the ways to find the total.", svg=strip([100] * 7, cw=64),
             work=choices(["100 + 7", "100 × 7", "7 + 100", "7 × 100"]), a="100 × 7 and 7 × 100 (700 crayons)"),
    ],
    wedo=[
        dict(prompt="Complete. What do you notice?", svg="", work=big(f"5 × 1 = {BOX}") + big(f"5 × 10 = {BOX}") + big(f"5 × 100 = {BOX}"), a="5, 50, 500", calc=False),
        dict(prompt="Draw the counters after × 100. Complete.", svg=pvx(29, 100, cols=C4, after=False), work=big(f"29 × 100 = {BOX}"), a="2,900", calc=False),
        dict(prompt="Sara has 6 notes. How much money does she have?", svg=notes_svg([100] * 6, w=96, h=54), work=big(f"QR {BOX}"), a="QR 600"),
        dict(prompt="Compare. Write the sign in the circle.", svg="", work=CMP("45 × 100", "45 × 10"), a="45 × 100 > 45 × 10 (4,500 > 450)"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg="", work=big(f"2 × 100 = {BOX}") + big(f"100 × 8 = {BOX}"), a="200, 800", calc=False),
        dict(stars=1, prompt="Use the place value chart. Work out 32 × 100.", svg=pvx(32, 100, cols=C4), work=big(f"32 × 100 = {BOX}"), a="3,200", calc=False),
        dict(stars=1, multistep=False, prompt="A shop has 8 boxes. Each box has 100 pencils. How many pencils?", svg="", work=big(f"{BOX} pencils"), a="800 pencils"),
        dict(stars=2, prompt="Write the missing numbers.", svg="", work=big(f"{BOX} × 100 = 6,500") + big(f"100 × {BOX} = 3,000"), a="65, 30"),
        dict(stars=2, prompt="Compare. Write the sign in the circle.", svg="", work=CMP("36 × 100", "100 × 36") + CMP("30 × 10", "3 × 100"), a="= and ="),
        dict(stars=2, prompt="Complete.", svg="", work=big(f"9 × 100 = {BOX}") + big(f"12 × 100 = {BOX}"), a="900, 1,200", calc=False),
        dict(stars=3, prompt="Khadija thinks of an even 2-digit number. She multiplies it by 100. The answer is between 3,450 and 3,750. Circle her number.",
             svg="", work=choices(["34", "35", "36", "38"]), a="36 (36 × 100 = 3,600)"),
        dict(stars=3, multistep=True, work="", prompt="Eman has 17 hundreds. Rashid has 15 hundreds and 8 tens. Who has the bigger number? How much bigger?",
             svg="", a="Eman: 1,700. Rashid: 1,580. Eman by 120."),
    ],
    exit=[
        dict(prompt="Work out 27 × 100.", svg="", work=big(f"27 × 100 = {BOX}"), a="2,700", calc=False),
        dict(prompt="Compare. Write the sign in the circle.", svg="", work=CMP("60 × 100", "600 × 10"), a="= (6,000 = 6,000)"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 1 · Step 4 · Multiply by 100"
L["guide_url"] = "https://drive.google.com/file/d/1IQYiueu20JA6RnhEMCfs6PmF-CkzSCjx/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>× 100 makes a number 100 times bigger: × 10 and × 10 again, so every digit moves 2 places to the left and 0s hold the tens and ones: “___ ones become ___ hundreds.”</p>
<div class="dnm"><b>Do not miss:</b> show it on the place value chart: every counter moves 2 columns left. Never teach “add two zeros” as the rule.</div>
<h4>Key model</h4><p>Th | H | T | O chart with counters before and after × 100; hundreds flats; QR 100 notes.</p>
<h4>Avoid</h4><p>“Add two zeros.” Shifting only one column (that is × 10).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, × 10 (last week), money in QR, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>4 hundreds = 400.</li><li>10 × 10 = 100.</li><li>The 3 in 1,350 is worth 300.</li></ul>
<div class="dnm"><b>Gate:</b> if × 10 on the chart is not secure, review yesterday's lesson first: move each counter 1 column left.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>multiply</b> = equal groups, find the total</li><li><b>hundreds</b> = groups of 100</li><li><b>place value</b> = what a digit is worth in its place</li></ul>
<h4>Teacher words</h4><ul><li>“Each 1 becomes a 100. Each 10 becomes a 1,000.”</li><li>“× 100 is × 10, then × 10 again.”</li><li>“Every digit moves 2 places to the left.”</li></ul>
<h4>Routine</h4><p>Build it, move every counter 2 columns left, read the new number, write the sentence.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>4 × 100 with flats: 4 hundreds = 400.</li><li>14 × 100 on the chart: 1 ten becomes 1 thousand, 4 ones become 4 hundreds: 1,400.</li><li>7 boxes of 100: 100 × 7 and 7 × 100 both work.</li></ol>
<h4>Watch for</h4><ul><li><b>Moves 1 column only:</b> “That is × 10. × 100 is 2 columns.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A moves the counters, B says “___ ones become ___ hundreds”. Swap.</p>
<h4>Watch for</h4><ul><li><b>Choosing 7 + 100:</b> “7 GROUPS of 100.”</li><li><b>45 × 100 &lt; 45 × 10:</b> “× 100 is 10 times bigger than × 10.”</li></ul>
<h4>If stuck</h4><p>× 10 first on the chart, then × 10 again.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Place value charts and counters on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: × 100 on the chart and 1-digit × 100. Leave the ★★★ problems until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>27 × 100 = 2,700. Shows: × 100 by place value.</li><li>60 × 100 = 600 × 10 (both 6,000). Shows: works out both sides, not “× 100 is always bigger”.</li></ul>
<h4>Show call</h4><p>Majid says, “23 × 100 = 230.” “What did Majid do?” (× 10, 1 column. × 100 moves 2 columns: 2,300.)</p>""",
    "Sheet": sheet_guide("“___ ones become ___ hundreds.” “___ × 100 = ___.” “× 100 is × 10, then × 10 again.”",
                         "Place value charts (Th H T O) and counters, base ten flats, plain QR 100 notes."),
}
L["warm_guide"] = warm_guide(["multiply facts", "× 10", "money in QR", "time to 5 minutes"],
                             "Read the boxes aloud. Have a multiplication chart, a place value chart, plain QR notes and 50 dh coins, a real clock.")
L["learn_guide"] = _gd(intro="In this lesson we will multiply by 100. Each digit moves 2 places to the left.",
    point="100 is 10 × 10, so × 100 makes every one a hundred and every ten a thousand: each digit moves 2 places to the left.",
    ell="Pre-teach 3 words. Point to the columns: “ones, tens, hundreds, thousands”. Chorus: “Each 1 becomes a 100.”",
    student="“___ ones become ___ hundreds. ___ × 100 = ___.”",
    tier2="Build 14 with counters. Do × 10 (swap each counter), then × 10 again. Read 1,400.",
    watch="Students who say “add two zeros”. Response: “Show me on the chart. How many places does each digit move?”")

_NOTES = {
    "prereq": [
        dict(intro="In this problem we count hundreds.", point="4 hundreds are 400.", ell="Frame: “4 hundreds is ___.”",
             tier2="Count the flats in 100s.", watch="Writing 4 or 40. Response: “Each flat is 100.”", tools=[{"k": "pv100"}],
             stuck="Gate: if counting in hundreds is not secure, count flats first."),
        dict(intro="In this problem we multiply 10 by 10.", point="10 tens are 100.", ell="Frame: “10 tens is ___.”",
             tier2="Count 10 rods in tens.", watch="Writing 20. Response: “10 GROUPS of 10.”", tools=MC(10), calc=True),
        dict(intro="In this problem we find the value of a digit.", point="The 3 is in the hundreds place: 300.", ell="Frame: “The 3 is worth ___.”",
             tier2="Put 1,350 in a place value chart.", watch="Circling 30. Response: “Which column is it in?”", tools=PV(1350)),
    ],
    "ido": [
        dict(intro="In this problem we count 4 hundreds.", point="4 × 100 is 4 groups of 100: 4 hundreds = 400.",
             steps=["Count the flats: 4.", "Each flat is 100.", "4 hundreds = 400."],
             say="“4 groups of 100. How many?”", student="“4 × 100 = 400.”",
             ell="Count the flats in 100s with students.", tier2="Real hundreds flats.",
             watch="Writing 104 (adds). Response: “4 GROUPS of 100.”", tools=[{"k": "pv100"}]),
        dict(intro="In this problem we use a place value chart.", point="Every counter becomes 100 times bigger: 1 ten becomes 1 thousand, 4 ones become 4 hundreds. 0s hold the tens and ones: 1,400.",
             steps=["Build 14: 1 ten, 4 ones.", "× 100: move every counter 2 columns left.", "Read: 1 thousand, 4 hundreds, 0 tens, 0 ones = 1,400."],
             say="“× 100 is × 10, then × 10 again.”", student="“4 ones become 4 hundreds. 14 × 100 = 1,400.”",
             ell="Point to each column as you say its name.", tier2="Do × 10 first (140), then × 10 again (1,400).",
             watch="Writing 140 (1 column). Response: “That is × 10. Move again.”", tools=PV(14)),
        dict(intro="In this problem we choose the calculations.", point="7 groups of 100 can be written 7 × 100 or 100 × 7: both are 700.",
             steps=["Count the boxes: 7.", "Each box has 100.", "Circle 100 × 7 and 7 × 100."],
             say="“Equal groups: add or multiply?”", student="“7 × 100 = 700.”",
             ell="Frame: “There are 7 groups of ___.”", tier2="Count the bar in 100s.",
             watch="Circling 100 + 7. Response: “7 GROUPS of 100, not 100 and 7 more.”", tools=MC(10)),
    ],
    "wedo": [
        dict(intro="In this problem we find a pattern.", point="× 1, × 10, × 100: the 5 moves 1 place each time: 5, 50, 500.",
             steps=["5 × 1 = 5.", "5 × 10 = 50.", "5 × 100 = 500."],
             ell="Partners: A reads, B writes. Frame: “I notice ___.”", tier2="Show 5 on a chart; move it 1, then 2 columns.",
             watch="Writing 5,000. Response: “× 100 is 2 places, not 3.”", tools=PV(5)),
        dict(intro="In this problem we draw counters after × 100.", point="2 tens become 2 thousands, 9 ones become 9 hundreds: 2,900.",
             steps=["Look at 29: 2 tens, 9 ones.", "Draw 2 thousands and 9 hundreds.", "Write 2,900."],
             ell="Frame: “___ ones become ___ hundreds.”", tier2="Move real counters 2 columns.",
             watch="Drawing 2 hundreds and 9 tens (× 10). Response: “× 100: 2 columns.”", tools=PV(29)),
        dict(intro="In this problem we count QR 100 notes.", point="6 notes of QR 100: 6 × 100 = QR 600.",
             steps=["Count the notes: 6.", "Each is QR 100.", "6 × 100 = 600."],
             ell="Frame: “Sara has QR ___.”", tier2="Count the notes in 100s.",
             watch="Writing QR 106. Response: “6 GROUPS of 100.”", tools=[{"k": "coins", "bills": [100, 100, 100, 100, 100, 100]}]),
        dict(intro="In this problem we compare.", point="× 100 is 10 times bigger than × 10: 4,500 > 450.",
             steps=["45 × 100 = 4,500.", "45 × 10 = 450.", "Write >."],
             ell="Frame: “___ is greater than ___.”", tier2="Work out both on the chart.",
             watch="Writing &lt;. Response: “Which is bigger: 4,500 or 450?”", tools=PV(45)),
    ],
    "youdo": [
        dict(intro="Multiply by 100.", point="A 1-digit number × 100 is that many hundreds: 8 × 100 = 8 hundreds = 800.",
             steps=["1. Say the hundreds: 2 hundreds.", "2. Write 200.", "3. Do 100 × 8 the same way."],
             tell="“100 × 8 is the same as 8 × 100.”", ell="Frame: “___ hundreds is ___.”",
             tier2="Count flats in 100s.", watch="Writing 108. Response: “8 GROUPS of 100.”", tools=[{"k": "pv100"}]),
        dict(intro="Use the chart for 32 × 100.", point="3 tens become 3 thousands, 2 ones become 2 hundreds: 3,200.",
             steps=["1. Look at 32 on the top chart.", "2. Look at the bottom chart.", "3. Read 3,200."],
             tell="“Every counter moved 2 columns left.”", ell="Frame: “32 × 100 = ___.”",
             tier2="Move counters on a chart.", watch="Writing 320. Response: “That is × 10. Move 2 columns.”", tools=PV(32)),
        dict(intro="Solve the word problem.", point="8 boxes of 100: 8 × 100 = 800 pencils.",
             steps=["1. Find the groups: 8 boxes.", "2. Each has 100.", "3. 8 × 100 = 800."],
             tell="“Equal groups: multiply.”", ell="Pre-teach “each”. Frame: “There are ___ pencils.”",
             tier2="Draw 8 bars of 100.", watch="Writing 108. Response: “8 GROUPS of 100.”", tools=MC(10)),
        dict(intro="Find the missing numbers.", point="Go back 2 places: 6,500 is 65 × 100; 3,000 is 100 × 30.",
             steps=["1. What × 100 makes 6,500?", "2. Move each digit 2 places right: 65.", "3. Do 3,000 the same way: 30."],
             tell="“Check: does 65 × 100 make 6,500?”", ell="Frame: “___ × 100 = 6,500.”",
             tier2="Use a place value chart backward.", watch="Writing 650. Response: “Check: 650 × 100 is much bigger.”", tools=PV(6500)),
        dict(intro="Compare with &lt;, &gt; or =.", point="36 × 100 and 100 × 36 are the same. 30 × 10 = 300 and 3 × 100 = 300.",
             steps=["1. Work out each side.", "2. Compare.", "3. Write =."],
             tell="“Work out both sides first.”", ell="Frame: “___ is equal to ___.”",
             tier2="Use the chart for each side.", watch="Writing > for 30 × 10. Response: “Work them out: 300 and 300.”", tools=PV(36)),
        dict(intro="Multiply by 100.", point="9 hundreds = 900. 12 hundreds = 1,200.",
             steps=["1. 9 × 100: 9 hundreds.", "2. 12 × 100: 12 hundreds.", "3. 12 hundreds = 1,200."],
             tell="“12 hundreds is 1 thousand 2 hundreds.”", ell="Frame: “___ hundreds is ___.”",
             tier2="Use the chart.", watch="Writing 120. Response: “× 100: 2 places.”", tools=PV(12)),
        dict(intro="Find Khadija's number.", point="The answer must be 3,600 (between 3,450 and 3,750): 36 × 100. 36 is even.",
             steps=["1. Try each: 34 × 100 = 3,400.", "2. 35 is odd.", "3. 36 × 100 = 3,600: between. Circle 36."],
             tell="“Even numbers end in 0, 2, 4, 6, 8.”", ell="Pre-teach “between” and “even”.",
             tier2="Write each × 100 answer under the card.", watch="Circling 38 (3,800). Response: “Is 3,800 less than 3,750?”",
             reveals="Uses × 100 and reasons with a range.", tools=PV(3600) + [{"k": "numberline", "from": 3400, "to": 3800, "step": 50, "marks": [3450, 3750], "labels": [3400, 3600, 3800]}]),
        dict(intro="Solve the two-step problem.", point="Eman: 1,700. Rashid: 1,500 + 80 = 1,580. 1,700 − 1,580 = 120.",
             steps=["1. Eman: 17 × 100 = 1,700.", "2. Rashid: 1,500 + 80 = 1,580.", "3. Compare: Eman is bigger.", "4. 1,700 − 1,580 = 120."],
             tell="“Make each number first.”", ell="Frame: “___ has the bigger number by ___.”",
             tier2="Build both numbers with place value counters.", watch="Comparing 17 and 15 only. Response: “Rashid also has 8 tens.”",
             reveals="Solves a two-step problem with hundreds.", tools=PV(1700) + PV(1580) + [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Eman", "value": 1700}, {"label": "Rashid", "value": 1580}], "diff": "?", "answer": 120}]),
    ],
    "exit": [
        dict(intro="In this problem we multiply by 100.", point="× 100: every digit moves 2 places to the left. 2 tens become 2 thousands, 7 ones become 7 hundreds: 2,700.",
             steps=["Build 27: 2 tens, 7 ones.", "Move every digit 2 places left.", "Write 2,700."], ell="Read the task aloud once.", tier2="Place value chart allowed.",
             watch="Writing 270. Note it for tomorrow.", reveals="× 100 by place value.", tools=PV(27)),
        dict(intro="In this problem we compare.", point="Work out both sides: 60 × 100 = 6,000 and 600 × 10 = 6,000. They are equal.",
             steps=["60 × 100 = 6,000.", "600 × 10 = 6,000.", "Write =."], ell="Read the task aloud once.", tier2="No prompting.",
             watch="Writing &gt; (thinks × 100 always wins). Note it for tomorrow.", reveals="Works out both sides before comparing.", tools=PV(6000)),
    ],
}

# Visual / concrete support card for every problem (27 Nov), in the order of the lists above.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)


def _X(n, ideas):
    """support for n × 100 on the place value chart."""
    t, o = divmod(n, 10)
    con = [f"Build {n} with counters on a Th H T O mat: {t} in the tens, {o} in the ones." if t else f"Build {n}: {o} counters in the ones.",
           "× 10: slide every counter 1 column left.", "× 10 again: slide every counter 1 more column left.", f"Read the number: {n * 100:,}."]
    vis_ = ["Draw a Th H T O chart.", f"Write {n} in it.", "Draw arrows 2 columns to the left.", "Write 0 in the tens and ones."]
    return S(con, vis_, "“× 100 is × 10, then × 10 again. Every digit moves 2 places to the left.”", ideas, PV(n))


_SUP = {
    "prereq": [
        S(["Count 4 hundred flats: 100, 200, 300, 400."], ["Draw 4 squares. Write 100 in each.", "Count in 100s."], "“Each flat is 100.”", "Count in 100s on fingers.", [{"k": "pv100"}]),
        S(["Lay out 10 ten rods.", "Count in 10s to 100."], ["Draw 10 rods.", "Count in 10s."], "“10 groups of 10 is 100.”", "Put the 10 rods on a hundred flat.", MC(10)),
        S(["Build 1,350 on a place value chart with counters.", "Point to the 3: it is in the hundreds."], ["Write 1,350 in a Th H T O chart.", "Read the column of the 3."],
          "“The place tells the value: 3 hundreds is 300.”", "Cover the other digits.", PV(1350)),
    ],
    "ido": [
        S(["Count 4 flats in 100s: 400."], ["Draw 4 squares of 100.", "Count in 100s."], "“4 groups of 100 is 4 hundreds.”", "Say “4 hundreds” then write 400.", [{"k": "pv100"}]),
        _X(14, "Do × 10 first (140), then × 10 again (1,400)."),
        S(["Put out 7 bags of 100 (or 7 flats).", "Count in 100s: 700."], ["Draw 7 bars. Write 100 on each.", "Write 7 × 100 and 100 × 7."],
          "“7 groups of 100: multiply. Both orders give 700.”", "Ask: “Is 100 + 7 seven groups?”", [{"k": "equalgroups", "groups": 7, "each": 100, "total": 700}]),
    ],
    "wedo": [
        S(["Put 1 counter in the ones: 5 × 1 = 5.", "Slide it to the tens: 50.", "Slide it to the hundreds: 500."], ["Write 5, 50, 500 under each other.", "Ring the 5 each time."],
          "“Each × 10 moves the digit 1 place left.”", "Say: “5 ones, 5 tens, 5 hundreds.”", PV(5)),
        _X(29, "Move the 2 tens first, then the 9 ones."),
        S(["Count 6 play QR 100 notes in 100s: 600."], ["Draw 6 notes. Write 100 on each.", "Count in 100s."], "“6 notes of QR 100 is 6 × 100.”", "Count in 1s, then say “hundred” after each.",
          [{"k": "coins", "bills": [100, 100, 100, 100, 100, 100]}]),
        S(["Build 45 on the chart.", "× 10: slide 1 column (450).", "× 100: slide 2 columns (4,500)."], ["Write 450 and 4,500.", "Compare the thousands."],
          "“× 100 is 10 times bigger than × 10.”", "Work out each side first.", PV(45)),
    ],
    "youdo": [
        S(["Count 2 flats: 200. Count 8 flats: 800."], ["Draw the flats.", "Count in 100s."], "“A digit × 100 is that many hundreds.”", "100 × 8 is the same as 8 × 100.", [{"k": "pv100"}]),
        _X(32, "Read the bottom chart: every counter moved 2 columns."),
        S(["Put out 8 boxes of 100 (flats).", "Count in 100s: 800."], ["Draw 8 bars of 100.", "Count in 100s."], "“Equal groups: multiply. 8 × 100.”", "Act it out with 8 cups.",
          [{"k": "equalgroups", "groups": 8, "each": 100, "total": 800}]),
        S(["Build 6,500 on the chart.", "Slide every counter 2 columns right: 65.", "Do 3,000 the same: 30."], ["Write 6,500 in a chart.", "Draw arrows 2 columns right."],
          "“Go back 2 places to undo × 100.”", "Check: 65 × 100 = 6,500?", PV(6500)),
        S(["Build 36 × 100 and 100 × 36 on 2 charts: both 3,600.", "Build 30 × 10 and 3 × 100: both 300."], ["Write the answer under each side.", "Compare the answers."],
          "“Work out both sides, then compare.”", "Do one row at a time.", PV(3600)),
        S(["Count 9 flats: 900.", "Count 12 flats: 10 flats make 1,000, and 2 more: 1,200."], ["Write 9 × 100 and 12 × 100 on a chart.", "Move the digits 2 places."],
          "“12 hundreds is 1 thousand and 2 hundreds.”", "Swap 10 flats for 1 thousand block.", PV(12)),
        S(["Write each card × 100 under it: 3,400, 3,500, 3,600, 3,800.", "Find the one between 3,450 and 3,750.", "Check it is even."],
          ["Draw a number line 3,400 to 3,800.", "Mark 3,450 and 3,750.", "Mark each answer."], "“Between means bigger than the first and smaller than the last.”",
          "Cross out 35 first: it is odd.", PV(3600)),
        S(["Build Eman's 17 hundreds: 1,700.", "Build Rashid's 15 hundreds and 8 tens: 1,580.", "Count on from 1,580 to 1,700: 120."],
          ["Draw 2 bars: Eman 1,700 and Rashid 1,580.", "Find the difference: count on 20, then 100."], "“Make each number first, then compare.”", "Compare the hundreds first.",
          [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Eman", "value": 1700}, {"label": "Rashid", "value": 1580}], "diff": "?", "answer": 120}]),
    ],
    "exit": [
        dict(_X(27, "Exit ticket: support only after the student tries alone.")),
        S(["Build 60 × 100 on a chart: 6,000.", "Build 600 × 10 on a chart: 6,000."], ["Write each answer under its side.", "Same: write =."],
          "“Work out both sides, then compare.”", "Exit ticket: support only after the student tries alone.", PV(6000)),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
finish(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we multiply.", steps=["Read 9 × 6.", "Think 10 × 6 = 60.", "Take away 1 group of 6: 54.", "Write 54."],
        point="9 × 6 is 9 groups of 6: 10 groups take away 1 group.", ell="Frame: “9 × 6 = ___.”", tier2="Give a multiplication chart, 6s column.",
        watch="Writing 15 (9 + 6). Response: “9 groups of 6, not 9 + 6.”", tools=[{"k": "multchart", "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}],
        support=S(["Make 10 rows of 6 counters: 60.", "Take away 1 row: 54."], ["Draw an array: 9 rows of 6.", "Count in 6s."], "“9 is 1 less than 10.”",
                  "Count in 6s on the multiplication chart.", [{"k": "array", "rows": 9, "cols": 6, "showTotal": True}])),
    _gd(intro="In this box we multiply by 10.", steps=["Read 34 × 10.", "Build 34 on a chart.", "Move every digit 1 place left.", "Write 340."],
        point="× 10: every digit moves 1 place to the left. 0 holds the ones place.", ell="Frame: “34 × 10 = ___.”", tier2="Give a place value chart.",
        watch="Writing 3,400 (2 places). Response: “× 10 is 1 place.”", tools=PV(34),
        support=S(["Build 34 with counters.", "Slide each counter 1 column left: 340."], ["Write 34 in a chart.", "Draw arrows 1 column left."], "“× 10 makes each digit 10 times bigger.”",
                  "Do 4 × 10 first.", PV(34))),
    _gd(intro="In this box we count money.", steps=["Count the notes: QR 5 + QR 5 = QR 10.", "Count the coin: 50 dh.", "Write QR 10 and 50 dh."],
        point="Count the notes (riyals) first, then the coins (dirhams).", ell="Frame: “There is QR ___ and ___ dh.”", tier2="Give play notes and coins.",
        watch="Writing QR 60 (adds 50 to the riyals). Response: “50 dh is a coin, not QR 50.”", tools=[{"k": "coins", "bills": [5, 5], "coins": [50], "grade": "Grade 2"}],
        support=S(["Put out 2 play QR 5 notes and a 50 dh coin.", "Count the notes: QR 10.", "Then the coin: 50 dh."], ["Draw the 2 notes and the coin.", "Write QR 10 and 50 dh."],
                  "“Riyals first, then dirhams. 100 dh is QR 1.”", "Count the notes only first.", [{"k": "coins", "bills": [5, 5], "coins": [50], "grade": "Grade 2"}])),
    _gd(intro="In this box we read the time.", steps=["The hour hand is past 2.", "Count the minutes in 5s: 50.", "Write 2:50."],
        point="The short hand shows the hour. The long hand shows the minutes: count in 5s.", ell="Frame: “It is ___ : ___.”", tier2="Give a clock with movable hands.",
        watch="Writing 3:50 (the hour hand is near 3). Response: “The hand has not reached 3 yet.”", tools=[{"k": "clock", "time": "2:50"}],
        support=S(["Set a clock to 2:50.", "Move the long hand from 12 in 5s to 10: 50 minutes."], ["Draw a clock.", "Write 5, 10 ... 50 by the numbers."],
                  "“Count the minutes in 5s.”", "Ask: “Has the hour hand reached 3?”", [{"k": "clock", "time": "2:50"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Multiplying 2-digit numbers by 100 (36 x 100 = 3,600) is Grade 4 (4.NBT.A.1, 4.NBT.B.5); Grade 3 multiplies 1-digit numbers by multiples of 10 (3.NBT.A.3)."

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('ido', 1), ('youdo', 1)], 46, 170)

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
