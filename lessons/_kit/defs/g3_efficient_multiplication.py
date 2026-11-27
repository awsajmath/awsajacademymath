"""G3 · Efficient multiplication.
Sources: WRM Y4 Spring Block 1 Step 15 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Numbers are made smaller for Grade 3 (teens × 1-digit and facts to 10 × 10): the same methods
(partition, adjust from a known fact, double, double and halve, ×10 then halve). Pictures are redrawn: counter arrays
split into colored parts or with columns crossed out, speech bubbles and a double-and-halve diagram."""
from lessons import SBOX, BOX, choices, lines, _gd, money_svg
from defs._w07_g3 import arr, talk, dh, chain, row, clock
from defs._yb20 import big, finish, sheet_guide, warm_guide, poly

F_ = lambda *rows: "".join(f'<p class="frame">{r}</p>' for r in rows)

L = dict(
    id="G3_Efficient_multiplication", warm_h=30, check_h=48,
    tools=["counters", "dots", "multchart", "numberline"],
    grade="Grade 3",
    title="Efficient multiplication",
    ican="I can choose an efficient way to multiply and explain why.",
    ccss="3.OA.B.5",
    wrm="WRM Year 4 · Spring Block 1 · Step 15",
    student_intro="In this lesson we will work out a multiplication in different ways. We choose the way with the fewest, easiest steps.",
    warm4=[
        dict(q=big("38 + 54 ="), a="92", slide="38 + 54 = ___", strand="Add and subtract", when="last term", calc=True),
        dict(q=f'What is the 6 worth in 615? Circle.{choices(["6", "60", "600"])}', a="600", slide="What is the 6 worth in 615? 6, 60 or 600?",
             strand="Place value", when="last month"),
        dict(q=f'Count the money.<div class="vis">{money_svg([5, 1], [25, 25], grade="Grade 3")}</div>{big(f"QR {BOX} and {BOX} dh")}', a="QR 6 and 50 dh",
             slide="Count the money: QR 5, QR 1, 25 dh and 25 dh.", strand="Money", when="last term"),
        dict(q=f'Write the time.<div class="vis">{clock(3, 10, r=70)}</div>{big(f"{BOX} : {BOX}")}', a="3:10",
             slide="What time does the clock show?", strand="Time", when="last term"),
    ],
    prereq=[
        dict(q=f'<p class="big">8 × 10 = {SBOX}</p>', a="80", slide="8 × 10 = ___"),
        dict(q=big(f'Double 16 = {BOX}'), calc=False, a="32", slide="Double 16 = ___"),
        dict(q=big(f'2 × {BOX} = 8'), calc=False, a="4", slide="8 = 2 × ___"),
    ],
    intro=dict(
        vocab=[("efficient", "the fewest, easiest steps"), ("partition", "split a number into parts"), ("factor", "a number you multiply")],
        svg=arr(6, 8, rsplit=5, left=[("5", 0, 5), ("1", 5, 6)], top=[("8", 0, 8)]),
        rule="There is more than one way to multiply. Partition, double, or use a fact you know and adjust. Choose the way with the fewest, easiest steps.",
        stem="The most efficient method is ___ because it has fewer, easier steps.",
    ),
    ido=[
        dict(prompt="Work out 6 × 8. Partition 6 into 5 and 1.", svg=arr(6, 8, rsplit=5, left=[("5", 0, 5), ("1", 5, 6)], top=[("8", 0, 8)]),
             work=F_(f"5 × 8 = {BOX}", f"1 × 8 = {BOX}", f"{BOX} + {BOX} = {BOX}"), a="40 + 8 = 48",
             notes="DO: Point to the blue rows. SAY: '6 rows of 8. I split the 6 into 5 and 1.' 5 × 8 = 40 (blue), 1 × 8 = 8 (orange). 'Add the parts: 40 + 8 = 48.' ASK: 'Did the array change?' (No. Same 48 counters.)"),
        dict(prompt="Work out 6 × 8 another way. 8 is 4 and 4.", svg=arr(6, 8, split=4, top=[("4", 0, 4), ("4", 4, 8)], left=[("6", 0, 6)]),
             work=F_(f"6 × 4 = {BOX}", f"Double {BOX} = {BOX}"), a="6 × 4 = 24. Double 24 = 48",
             notes="SAY: '8 is 4 and 4, so 6 × 8 is two lots of 6 × 4.' 6 × 4 = 24 (blue). The orange half is the same: 24. 'Double 24 is 48.' Name it: 'I doubled.'"),
        dict(prompt="Work out 6 × 8 from 6 × 10.", svg=arr(6, 10, cross=2, top=[("10", 0, 10)], left=[("6", 0, 6)]),
             work=F_(f"6 × 10 = {BOX}", f"6 × 2 = {BOX}", f"{BOX} − {BOX} = {BOX}"), a="60 − 12 = 48",
             notes="THINK ALOUD: 'I know 6 × 10 = 60. That is 2 columns too many.' Point to the red frame: 6 × 2 = 12. '60 take away 12 is 48.' ASK: 'Three ways, same answer. Which had the fewest, easiest steps for you?'"),
    ],
    wedo=[
        dict(prompt="Work out 7 × 6. Partition 7 into 5 and 2.", svg=arr(7, 6, rsplit=5, left=[("5", 0, 5), ("2", 5, 7)], top=[("6", 0, 6)]),
             work=F_(f"5 × 6 = {BOX}", f"2 × 6 = {BOX}", f"{BOX} + {BOX} = {BOX}"), a="30 + 12 = 42",
             notes="Partner A says the blue part (5 × 6 = 30), partner B the orange part (2 × 6 = 12). Both add: 42. ASK: 'Why 5 and 2?' (Easy facts.)"),
        dict(prompt="Work out 4 × 9. Use 4 × 10.", svg=arr(4, 10, cross=1, top=[("10", 0, 10)], left=[("4", 0, 4)]),
             work=F_(f"4 × 10 = {BOX}", f"{BOX} − 4 = {BOX}"), a="40 − 4 = 36",
             notes="ASK: 'How many columns too many?' (1.) 'One column of 4.' 40 − 4 = 36. Students write, then show."),
        dict(prompt="Omar and Esther work out 14 × 5. Use both ways.",
             svg=row(talk("Omar", ["10 × 5, then 4 × 5,", "then add."]), talk("Esther", ["14 × 10,", "then halve."]), gap=24),
             work=F_(f"50 + 20 = {BOX}", f"14 × 10 = {BOX}", f"Half of 140 = {BOX}"), a="Omar: 50 + 20 = 70. Esther: 14 × 10 = 140, half is 70.",
             notes="SAY: '× 5 is half of × 10.' 14 tens = 140. Half of 14 tens is 7 tens = 70. ASK: 'Same answer?' (Yes.) 'Which way has fewer steps?' Accept either with a reason."),
        dict(prompt="Halve one number. Double the other. Work out 12 × 5.", svg=dh("12", "5", None, None),
             work=F_(f"So 12 × 5 = {BOX}"), a="12 × 5 = 6 × 10 = 60",
             notes="SAY: 'Halve 12: 6. Double 5: 10. 6 × 10 is easy: 60.' Check on the array if needed: 12 columns of 5 cut in half and stacked make 6 columns of 10."),
    ],
    youdo=[
        dict(stars=1, prompt="Work out 18 × 4. Partition 18 into 10 and 8.", svg=arr(4, 18, split=10, r=8, gap=22, top=[("10", 0, 10), ("8", 10, 18)], left=[("4", 0, 4)]),
             work=F_(f"10 × 4 = {BOX} &nbsp; 8 × 4 = {BOX}", f"{BOX} + {BOX} = {BOX}"), a="40 + 32 = 72"),
        dict(stars=1, prompt="Work out 7 × 9. Use 7 × 10.", svg=arr(7, 10, cross=1, r=9, gap=24, top=[("10", 0, 10)], left=[("7", 0, 7)]),
             work=F_(f"7 × 10 = {BOX}", f"{BOX} − 7 = {BOX}"), a="70 − 7 = 63"),
        dict(stars=1, prompt="Work out 7 × 8. Double, double, double.", svg=chain(["7", None, None, None], ["double", "double", "double"], fs=30, gap=104),
             a="14, 28, 56. So 7 × 8 = 56"),
        dict(stars=2, prompt="Ron and Amir work out 15 × 6. Use both ways. Who has fewer steps?",
             svg=row(talk("Ron", ["10 × 6, then 5 × 6,", "then add."]), talk("Amir", ["15 × 2,", "then × 3."]), gap=24),
             work=big(f"15 × 6 = {BOX}") + choices(["Ron", "Amir"]),
             a="Ron: 60 + 30 = 90. Amir: 30 × 3 = 90. Amir has fewer steps."),
        dict(stars=2, prompt="Tiny works out 21 × 3. What mistake has Tiny made?", svg=talk("Tiny", ["20 × 3 = 60", "60 − 3 = 57", "So 21 × 3 = 57"]),
             work=f'<p class="frame">Tiny should</p>{choices(["add 3", "take away 3"])}<p class="frame">21 × 3 = {BOX}</p>', a="Tiny should add 3 (one more 3). 21 × 3 = 63"),
        dict(stars=2, prompt="Work out 18 × 5. Multiply by 10, then halve.", work=F_(f"18 × 10 = {BOX}", f"Half of 180 = {BOX}"),
             a="180, 90"),
        dict(stars=3, prompt="Use Jack's way to work out 15 × 9.", svg=talk("Jack", ["12 × 9 = 12 × 10 − 12", "120 − 12 = 108"]),
             work=F_(f"15 × 10 = {BOX}", f"{BOX} − 15 = {BOX}"), a="150 − 15 = 135"),
        dict(stars=3, prompt="Work out 16 × 5 two ways. Which way do you like best? Why?",
             work=big(f"50 + 30 = {BOX}") + big(f"8 × 10 = {BOX}") + choices(["partition", "halve and double"]) + '<p class="frame">I like it because</p>' + lines(1),
             a="50 + 30 = 80 and 8 × 10 = 80. Either, with a reason (e.g. halve and double is one easy step)."),
    ],
    exit=[
        dict(wide=True, prompt="Work out 17 × 4. Partition 17 into 10 and 7.", work=F_(f"10 × 4 = {BOX} &nbsp; 7 × 4 = {BOX}", f"{BOX} + {BOX} = {BOX}"),
             a="40 + 28 = 68"),
        dict(wide=True, prompt="Work out 26 × 5. Do 26 × 10, then halve.", work=F_(f"26 × 10 = {BOX}", f"Half of {BOX} = {BOX}"), a="260, half is 130"),
    ],
)

# ---------- Guide D (Y4 Spr B1 Step 15), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 1 · Step 15 · Efficient multiplication"
L["guide_url"] = "https://drive.google.com/file/d/1Sq1Cpj6jpHnAMQOmekcyQSntaMCP-NAd/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A multiplication can be worked out in more than one way; students choose the way with the fewest, easiest steps: “The most efficient method is ___ because it has fewer, easier steps.”</p>
<div class="dnm"><b>Do not miss:</b> same answer, different routes. When you adjust from a fact (6 × 10 − 12), take away the right amount: the extra groups, not 1.</div>
<h4>Key model</h4><p>A counter array: split it (partition), halve it and double (factor), or add columns and cross them out (adjust).</p>
<h4>Avoid</h4><p>Forcing one method for every question. Column multiplication (W18). Doubling AND halving the same number.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: add 2-digit numbers, place value, money in QR, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>× 10 facts: 8 × 10 = 80.</li><li>Doubling: double 16 = 32.</li><li>Factor pairs: 8 = 2 × 4.</li></ul>
<div class="dnm"><b>Gate:</b> if × 10 facts and doubling are not secure, students cannot choose between methods. Secure one reliable method (partition with an array) first, then compare.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>efficient</b> = the fewest, easiest steps</li><li><b>partition</b> = split a number into parts</li><li><b>factor</b> = a number you multiply</li></ul>
<h4>Teacher words</h4><ul><li>“How else could you work this out?”</li><li>“Can you partition, double, or adjust from a fact you know?”</li><li>“Which way has fewer, easier steps?”</li><li>“14 tens is 140. Half of 14 tens is 7 tens: 70.”</li></ul>
<h4>Routine</h4><p>Read it, show it on the array, say the method, solve it, say why it is efficient.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>One fact, 6 × 8, three ways on the array.</li><li>Partition: 5 × 8 + 1 × 8.</li><li>Double: 6 × 4, then double.</li><li>Adjust: 6 × 10 − 6 × 2.</li><li>Ask: “Which had the fewest, easiest steps?”</li></ol>
<h4>Watch for</h4><ul><li><b>6 × 10 − 2 = 58:</b> “2 columns of 6 are gone. Take away 12.”</li><li><b>Adding the factors:</b> “5 × 8 and 1 × 8. Multiply each part, then add.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A works one part, partner B the other; both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Halving both numbers in 12 × 5:</b> “Halve ONE, double the OTHER.”</li><li><b>14 × 10 = 104:</b> “14 tens. Count in tens on the hundred square.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Partition or adjust, which is quicker here?” Use the array.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and a multiplication chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: partition with an array and compare two methods. Leave × 10 then halve and the ★★★ problems until partition is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>17 × 4 = 40 + 28 = 68. Shows: partition and add the parts.</li><li>26 × 5: 260, half is 130. Shows: × 10 then halve.</li></ul>
<h4>Show call</h4><p>Show Sara's work: “7 × 8 = 7 × 10 − 7 = 63.” “What went wrong?” (2 columns of 7 are extra: 70 − 14 = 56.)</p>""",
    "Sheet": sheet_guide("“___ × ___ = ___ + ___ = ___.” “The most efficient method is ___ because it has fewer, easier steps.”", "Counters for arrays, a multiplication chart, a hundred square."),
}
AR = lambda r, c: [{"k": "array", "rows": r, "cols": c}]
MC = lambda c: [{"k": "multchart", "col": c}]
L["warm_guide"] = warm_guide(["add 2-digit numbers", "place value", "money in QR", "time to 5 minutes"],
                             "Read the boxes aloud. Have base ten blocks, plain QR notes and coins, a real clock.")
L["learn_guide"] = _gd(intro="In this lesson we will work out a multiplication in different ways. We choose the way with the fewest, easiest steps.",
    point="Same answer, different routes: an array can be split, halved and doubled, or made bigger and then trimmed, and the total number of counters never changes.",
    ell="Pre-teach 3 words: efficient (fewest steps: show 1 finger vs 3 fingers), partition (split with a hand), factor (point to each number in 6 × 8).",
    student="“The most efficient method is ___ because it has fewer, easier steps.”",
    tier2="Build 6 × 8 with counters. Lay a ruler to split it 5 rows and 1 row; count each part.",
    watch="Students who add the factors (5 + 8). Response: “Multiply each part, then add the parts.”")

finish(L, {
    "prereq": [
        dict(intro="In this problem we multiply by 10.", point="8 tens are 80.", ell="Frame: “8 tens is ___.”",
             tier2="Count in tens on a hundred square.", watch="Writing 18 or 810. Response: “8 groups of 10. Count in tens.”", calc=True,
             stuck="Gate: if × 10 is not secure, practice counting in tens first."),
        dict(intro="In this problem we double 16.", point="Double means 2 groups: 16 + 16 = 32.", ell="Frame: “Double ___ is ___.”",
             tier2="Double 10 and double 6, then add.", watch="Writing 26. Response: “Double the 6 ones too: 12.”"),
        dict(intro="In this problem we find a factor.", point="2 groups of 4 make 8.", ell="Frame: “8 is 2 groups of ___.”",
             tier2="Share 8 counters into 2 rows.", watch="Writing 6 (adds). Response: “2 TIMES what is 8?”", tools=AR(2, 4)),
    ],
    "ido": [
        dict(intro="In this problem we partition 6 into 5 and 1.", point="6 rows of 8 split into 5 rows and 1 row. 40 and 8 make the same 48 counters.",
             steps=["Split the array: 5 rows and 1 row.", "5 × 8 = 40. 1 × 8 = 8.", "Add the parts: 40 + 8 = 48."],
             say="“Can you partition the 6?”", student="“6 × 8 = 40 + 8 = 48.”",
             ell="Point to each colored part as you say it.", tier2="Build the array with counters; slide 1 row apart.",
             watch="Adding 5 + 8. Response: “Multiply each part, then add.”", tools=AR(6, 8)),
        dict(intro="In this problem we double.", point="8 columns is 4 columns twice, so 6 × 8 is double 6 × 4.",
             steps=["Split 8 into 4 and 4.", "6 × 4 = 24.", "Double 24 = 48."],
             say="“How else could you work it out?”", student="“6 × 4 is 24. Double 24 is 48.”",
             ell="Frame: “Double ___ is ___.”", tier2="Cover half the array with paper.",
             watch="Doubling 6 instead. Response: “Which number did we split?”", tools=AR(6, 8)),
        dict(intro="In this problem we adjust from 6 × 10.", point="6 × 10 is 2 columns too many. Take away 2 columns of 6: 60 − 12 = 48.",
             steps=["6 × 10 = 60.", "2 extra columns: 6 × 2 = 12.", "60 − 12 = 48."],
             say="“How many columns too many? How many counters is that?”", student="“60 take away 12 is 48.”",
             ell="Point to the crossed-out columns.", tier2="Build 6 × 10, then remove 2 columns.",
             watch="60 − 2 = 58. Response: “2 columns of 6 are gone: 12.”", tools=AR(6, 10)),
    ],
    "wedo": [
        dict(intro="In this problem we partition 7 into 5 and 2.", point="7 rows split into 5 rows and 2 rows: 30 + 12 = 42.",
             steps=["5 × 6 = 30.", "2 × 6 = 12.", "30 + 12 = 42."],
             ell="Partners: A does 5 × 6, B does 2 × 6.", tier2="Counters in 2 colors.",
             watch="Writing 30 + 2. Response: “2 rows of 6, not 2.”", tools=AR(7, 6)),
        dict(intro="In this problem we adjust from 4 × 10.", point="10 columns is 1 column of 4 too many: 40 − 4 = 36.",
             steps=["4 × 10 = 40.", "Take away 1 column of 4.", "40 − 4 = 36."],
             ell="Frame: “4 × 10 is ___, take away ___.”", tier2="Remove 1 column of counters.",
             watch="40 − 1 = 39. Response: “One column has 4 counters.”", tools=AR(4, 10)),
        dict(intro="In this problem we compare two ways.", point="Omar partitions (50 + 20); Esther does 14 × 10 and halves (140, then 70). Both are 70.",
             steps=["Omar: 10 × 5 = 50, 4 × 5 = 20, 50 + 20 = 70.", "Esther: 14 × 10 = 140, half is 70.", "Same answer."],
             ell="Frame: “___ worked out ___.”", tier2="Do Omar's way with counters first.",
             watch="14 × 10 = 104. Response: “14 tens. Count in tens.”", tools=MC(5)),
        dict(intro="In this problem we halve and double.", point="Halve 12 and double 5: 6 × 10 is the same array turned and cut, so 12 × 5 = 60.",
             steps=["Halve 12: 6.", "Double 5: 10.", "6 × 10 = 60."],
             ell="Frame: “Half of 12 is ___. Double 5 is ___.”", tier2="Fold a 12 by 5 array in half and put the halves side by side.",
             watch="Halving both. Response: “Halve ONE, double the OTHER.”", tools=AR(12, 5)),
    ],
    "youdo": [
        dict(intro="Partition 18 into 10 and 8.", point="18 columns split into 10 and 8: 40 + 32 = 72.",
             steps=["1. 10 × 4 = 40.", "2. 8 × 4 = 32.", "3. 40 + 32 = 72."],
             tell="“Multiply each part. Then add.”", ell="Frame: “10 × 4 is ___. 8 × 4 is ___.”",
             tier2="Use the array; cover one part.", watch="Writing 40 + 8. Response: “8 columns of 4: 32.”", tools=AR(4, 18)),
        dict(intro="Use 7 × 10 to work out 7 × 9.", point="1 column of 7 too many: 70 − 7 = 63.",
             steps=["1. 7 × 10 = 70.", "2. Take away 1 column of 7.", "3. 70 − 7 = 63."],
             tell="“How many in the extra column?”", ell="Frame: “70 take away ___.”",
             tier2="Cross out the column on the array.", watch="70 − 1 = 69. Response: “The column has 7 counters.”", tools=AR(7, 10)),
        dict(intro="Double 3 times to work out 7 × 8.", point="8 is 2 × 2 × 2, so double 7 three times: 14, 28, 56.",
             steps=["1. Double 7: 14.", "2. Double 14: 28.", "3. Double 28: 56."],
             tell="“Double means add it to itself.”", ell="Frame: “Double ___ is ___.”",
             tier2="Use a hundred square to double.", watch="Doubling only twice (28). Response: “× 8 is double 3 times.”", tools=MC(7)),
        dict(intro="Compare Ron's way and Amir's way.", point="Both get 90. Amir's way has fewer steps: 30 × 3.",
             steps=["1. Ron: 60 + 30 = 90.", "2. Amir: 15 × 2 = 30, 30 × 3 = 90.", "3. Write 90.", "4. Circle who has fewer steps."],
             tell="“Count the steps for each.”", ell="Frame: “___ has fewer steps.”",
             tier2="Work Ron's way first with counters.", watch="Different answers. Response: “Same multiplication: the answer must match.”", tools=MC(6)),
        dict(intro="Find Tiny's mistake.", point="21 × 3 is 1 more group of 3 than 20 × 3, so add 3: 63.",
             steps=["1. 20 × 3 = 60.", "2. 21 is 1 MORE group.", "3. Add 3: 63."],
             tell="“Is 21 more or less than 20?”", ell="Frame: “Tiny should ___ 3.”",
             tier2="Build 20 × 3 and add 1 more row of 3.", watch="Choosing take away. Response: “21 groups is more than 20 groups.”", tools=AR(21, 3)),
        dict(intro="Multiply by 10, then halve.", point="× 5 is half of × 10: 18 × 10 = 180, half is 90.",
             steps=["1. 18 × 10 = 180.", "2. Half of 180 = 90.", "3. So 18 × 5 = 90."],
             tell="“× 5 is half of × 10.”", ell="Frame: “Half of ___ is ___.”",
             tier2="Use base ten blocks to halve.", watch="Half of 180 = 40. Response: “Half of 100 is 50, half of 80 is 40: 90.”", tools=MC(5)),
        dict(intro="Use Jack's way for 15 × 9.", point="15 × 9 is 15 × 10 take away 1 group of 15: 150 − 15 = 135.",
             steps=["1. 15 × 10 = 150.", "2. Take away 15.", "3. 150 − 15 = 135."],
             tell="“Take away one group of 15.”", ell="Frame: “150 take away ___.”",
             tier2="Use a number line to jump back 15.", watch="150 − 9 = 141. Response: “The extra group is 15, not 9.”", reveals="Adjusts from a fact with bigger numbers."),
        dict(intro="Work out 16 × 5 two ways and choose.", point="50 + 30 = 80 and 8 × 10 = 80. Any choice with a reason.",
             steps=["1. Partition: 10 × 5 + 6 × 5 = 50 + 30.", "2. Halve and double: 8 × 10.", "3. Circle a way.", "4. Write why."],
             tell="“Same answer both ways. Which was easier?”", ell="Frame: “I like ___ because ___.”",
             tier2="Do one way only; then compare with a partner.", watch="No reason. Response: “Count the steps.”", reveals="Chooses and explains an efficient method."),
    ],
    "exit": [
        dict(intro="Partition 17 into 10 and 7.", point="40 + 28 = 68.", ell="Read the task aloud once.", tier2="No prompting.",
             watch="40 + 7 = 47. Note it for tomorrow.", reveals="Partitions and adds the parts."),
        dict(intro="Multiply by 10, then halve.", point="26 × 10 = 260; half is 130.", ell="Read the task aloud once.", tier2="No prompting.",
             watch="Half of 260 = 103. Note it for tomorrow.", reveals="Uses × 10 then halve for × 5."),
    ],
})
