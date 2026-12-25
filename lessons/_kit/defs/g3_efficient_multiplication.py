"""G3 · Efficient multiplication.
Sources: WRM Y4 Spring Block 1 Step 15 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Numbers are made smaller for Grade 3 (teens × 1-digit and facts to 10 × 10): the same methods
(break apart, adjust from a known fact, double, double and halve, ×10 then halve). Pictures are redrawn: counter arrays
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
        dict(q=big(f'2 × {BOX} = 8'), calc=False, a="4", slide="2 × ___ = 8"),
    ],
    intro=dict(
        vocab=[("efficient", "the fewest, easiest steps"), ("partition", "split a number into parts"), ("factor", "a number you multiply")],
        svg=arr(6, 8, rsplit=5, left=[("5", 0, 5), ("1", 5, 6)], top=[("8", 0, 8)]),
        rule="There is more than one way to multiply. Break apart, double, or use a fact you know and adjust. Choose the way with the fewest, easiest steps.",
        stem="The most efficient method is ___ because it has fewer, easier steps.",
    ),
    ido=[
        dict(prompt="Work out 6 × 8. Break apart 6 into 5 and 1.", svg=arr(6, 8, rsplit=5, left=[("5", 0, 5), ("1", 5, 6)], top=[("8", 0, 8)]),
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
        dict(prompt="Work out 7 × 6. Break apart 7 into 5 and 2.", svg=arr(7, 6, rsplit=5, left=[("5", 0, 5), ("2", 5, 7)], top=[("6", 0, 6)]),
             work=F_(f"5 × 6 = {BOX}", f"2 × 6 = {BOX}", f"{BOX} + {BOX} = {BOX}"), a="30 + 12 = 42",
             notes="Partner A says the blue part (5 × 6 = 30), partner B the orange part (2 × 6 = 12). Both add: 42. ASK: 'Why 5 and 2?' (Easy facts.)"),
        dict(prompt="Work out 4 × 9. Use 4 × 10.", svg=arr(4, 10, cross=1, top=[("10", 0, 10)], left=[("4", 0, 4)]),
             work=F_(f"4 × 10 = {BOX}", f"{BOX} − 4 = {BOX}"), a="40 − 4 = 36",
             notes="ASK: 'How many columns too many?' (1.) 'One column of 4.' 40 − 4 = 36. Students write, then show."),
        dict(prompt="Omar and Ebtisam work out 14 × 5. Use both ways.",
             svg=row(talk("Omar", ["10 × 5, then 4 × 5,", "then add."]), talk("Ebtisam", ["14 × 10,", "then halve."]), gap=24),
             work=F_(f"50 + 20 = {BOX}", f"14 × 10 = {BOX}", f"Half of 140 = {BOX}"), a="Omar: 50 + 20 = 70. Ebtisam: 14 × 10 = 140, half is 70.",
             notes="SAY: '× 5 is half of × 10.' 14 tens = 140. Half of 14 tens is 7 tens = 70. ASK: 'Same answer?' (Yes.) 'Which way has fewer steps?' Accept either with a reason."),
        dict(prompt="Halve one number. Double the other. Work out 12 × 5.", svg=dh("12", "5", None, None),
             work=F_(f"So 12 × 5 = {BOX}"), a="12 × 5 = 6 × 10 = 60",
             notes="SAY: 'Halve 12: 6. Double 5: 10. 6 × 10 is easy: 60.' Check on the array if needed: 12 columns of 5 cut in half and stacked make 6 columns of 10."),
    ],
    youdo=[
        dict(stars=1, prompt="Work out 18 × 4. Break apart 18 into 10 and 8.", svg=arr(4, 18, split=10, r=8, gap=22, top=[("10", 0, 10), ("8", 10, 18)], left=[("4", 0, 4)]),
             work=F_(f"10 × 4 = {BOX} &nbsp; 8 × 4 = {BOX}", f"{BOX} + {BOX} = {BOX}"), a="40 + 32 = 72"),
        dict(stars=1, prompt="Work out 7 × 9. Use 7 × 10.", svg=arr(7, 10, cross=1, r=9, gap=24, top=[("10", 0, 10)], left=[("7", 0, 7)]),
             work=F_(f"7 × 10 = {BOX}", f"{BOX} − 7 = {BOX}"), a="70 − 7 = 63"),
        dict(stars=1, prompt="Work out 7 × 8. Double, double, double.", svg=chain(["7", None, None, None], ["double", "double", "double"], fs=30, gap=104),
             a="14, 28, 56. So 7 × 8 = 56"),
        dict(stars=2, prompt="Rashid and Amir work out 15 × 6. Use both ways. Who has fewer steps?",
             svg=row(talk("Rashid", ["10 × 6, then 5 × 6,", "then add."]), talk("Amir", ["15 × 2,", "then × 3."]), gap=24),
             work=big(f"15 × 6 = {BOX}") + choices(["Rashid", "Amir"]),
             a="Rashid: 60 + 30 = 90. Amir: 30 × 3 = 90. Amir has fewer steps."),
        dict(stars=2, prompt="Talal works out 21 × 3. What mistake has Talal made?", svg=talk("Talal", ["20 × 3 = 60", "60 − 3 = 57", "So 21 × 3 = 57"]),
             work=f'<p class="frame">Talal should</p>{choices(["add 3", "take away 3"])}<p class="frame">21 × 3 = {BOX}</p>', a="Talal should add 3 (one more 3). 21 × 3 = 63"),
        dict(stars=2, prompt="Work out 18 × 5. Multiply by 10, then halve.", work=F_(f"18 × 10 = {BOX}", f"Half of 180 = {BOX}"),
             a="180, 90"),
        dict(stars=3, prompt="Use Jassim's way to work out 15 × 9.", svg=talk("Jassim", ["12 × 9 = 12 × 10 − 12", "120 − 12 = 108"]),
             work=F_(f"15 × 10 = {BOX}", f"{BOX} − 15 = {BOX}"), a="150 − 15 = 135"),
        dict(stars=3, prompt="Work out 16 × 5 two ways. Which way do you like best? Why?",
             work=big(f"50 + 30 = {BOX}") + big(f"8 × 10 = {BOX}") + choices(["partition", "halve and double"]) + '<p class="frame">I like it because</p>' + lines(1),
             a="50 + 30 = 80 and 8 × 10 = 80. Either, with a reason (e.g. halve and double is one easy step)."),
    ],
    exit=[
        dict(prompt="Work out 17 × 4. Break apart 17 into 10 and 7.", work=F_(f"10 × 4 = {BOX} &nbsp; 7 × 4 = {BOX}", f"{BOX} + {BOX} = {BOX}"),
             a="40 + 28 = 68"),
        dict(prompt="Work out 26 × 5. Do 26 × 10, then halve.", work=F_(f"26 × 10 = {BOX}", f"Half of {BOX} = {BOX}"), a="260, half is 130"),
    ],
)

# ---------- Guide D (Y4 Spr B1 Step 15), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 1 · Step 15 · Efficient multiplication"
L["guide_url"] = "https://drive.google.com/file/d/1Sq1Cpj6jpHnAMQOmekcyQSntaMCP-NAd/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A multiplication can be worked out in more than one way; students choose the way with the fewest, easiest steps: “The most efficient method is ___ because it has fewer, easier steps.”</p>
<div class="dnm"><b>Do not miss:</b> same answer, different routes. When you adjust from a fact (6 × 10 − 12), take away the right amount: the extra groups, not 1.</div>
<h4>Key model</h4><p>A counter array: split it (break apart), halve it and double (factor), or add columns and cross them out (adjust).</p>
<h4>Avoid</h4><p>Forcing one method for every question. Column multiplication (W18). Doubling AND halving the same number.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: add 2-digit numbers, place value, money in QR, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>× 10 facts: 8 × 10 = 80.</li><li>Doubling: double 16 = 32.</li><li>Factor pairs: 8 = 2 × 4.</li></ul>
<div class="dnm"><b>Gate:</b> if × 10 facts and doubling are not secure, students cannot choose between methods. Secure one reliable method (break apart with an array) first, then compare.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>efficient</b> = the fewest, easiest steps</li><li><b>break apart</b> = split a number into parts</li><li><b>factor</b> = a number you multiply</li></ul>
<h4>Teacher words</h4><ul><li>“How else could you work this out?”</li><li>“Can you break apart, double, or adjust from a fact you know?”</li><li>“Which way has fewer, easier steps?”</li><li>“14 tens is 140. Half of 14 tens is 7 tens: 70.”</li></ul>
<h4>Routine</h4><p>Read it, show it on the array, say the method, solve it, say why it is efficient.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>One fact, 6 × 8, three ways on the array.</li><li>Break apart: 5 × 8 + 1 × 8.</li><li>Double: 6 × 4, then double.</li><li>Adjust: 6 × 10 − 6 × 2.</li><li>Ask: “Which had the fewest, easiest steps?”</li></ol>
<h4>Watch for</h4><ul><li><b>6 × 10 − 2 = 58:</b> “2 columns of 6 are gone. Take away 12.”</li><li><b>Adding the factors:</b> “5 × 8 and 1 × 8. Multiply each part, then add.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A works one part, partner B the other; both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Halving both numbers in 12 × 5:</b> “Halve ONE, double the OTHER.”</li><li><b>14 × 10 = 104:</b> “14 tens. Count in tens on the hundred square.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Break apart or adjust, which is quicker here?” Use the array.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and a multiplication chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: break apart with an array and compare two methods. Leave × 10 then halve and the ★★★ problems until break apart is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>17 × 4 = 40 + 28 = 68. Shows: break apart and add the parts.</li><li>26 × 5: 260, half is 130. Shows: × 10 then halve.</li></ul>
<h4>Show call</h4><p>Show Sara's work: “7 × 8 = 7 × 10 − 7 = 63.” “What went wrong?” (2 columns of 7 are extra: 70 − 14 = 56.)</p>""",
    "Sheet": sheet_guide("“___ × ___ = ___ + ___ = ___.” “The most efficient method is ___ because it has fewer, easier steps.”", "Counters for arrays, a multiplication chart, a hundred square."),
}
AR = lambda r, c: [{"k": "array", "rows": r, "cols": c, "showTotal": True}]
SPL = lambda r, c, at, lab=None: dict({"k": "array", "rows": r, "cols": c, "showTotal": True}, **({"split": at} if at else {}), **({"label": lab} if lab else {}))
HALF = lambda t: {"k": "barmodel", "mode": "share", "total": t, "groups": 2, "each": "?", "answer": t // 2}
NLJ = lambda lo, hi, step, jumps, marks=None: dict({"k": "numberline", "from": lo, "to": hi, "step": step, "jumps": jumps}, **({"marks": marks} if marks else {}))
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
MC = lambda c: [{"k": "multchart", "col": c}]
L["warm_guide"] = warm_guide(["add 2-digit numbers", "place value", "money in QR", "time to 5 minutes"],
                             "Read the boxes aloud. Have base ten blocks, plain QR notes and coins, a real clock.")
L["learn_guide"] = _gd(intro="In this lesson we will work out a multiplication in different ways. We choose the way with the fewest, easiest steps.",
    point="Same answer, different routes: an array can be split, halved and doubled, or made bigger and then trimmed, and the total number of counters never changes.",
    ell="Pre-teach 3 words: efficient (fewest steps: show 1 finger vs 3 fingers), break apart (split with a hand), factor (point to each number in 6 × 8).",
    student="“The most efficient method is ___ because it has fewer, easier steps.”",
    tier2="Build 6 × 8 with counters. Lay a ruler to split it 5 rows and 1 row; count each part.",
    watch="Students who add the factors (5 + 8). Response: “Multiply each part, then add the parts.”")

_NOTES = {
    "prereq": [
        dict(intro="In this problem we multiply by 10.", point="8 tens are 80.", ell="Frame: “8 tens is ___.”",
             tier2="Count in tens on a hundred square.", watch="Writing 18 or 810. Response: “8 groups of 10. Count in tens.”", calc=True,
             stuck="Gate: if × 10 is not secure, practice counting in tens first.", tools=MC(10) + [{"k": "bundles", "tens": 8, "ones": 0}]),
        dict(intro="In this problem we double 16.", point="Double means 2 groups: 16 + 16 = 32.", ell="Frame: “Double ___ is ___.”",
             tier2="Double 10 and double 6, then add.", watch="Writing 26. Response: “Double the 6 ones too: 12.”", tools=[{"k": "barmodel", "mode": "equal", "groups": 2, "each": 16, "total": "?", "answer": 32}]),
        dict(intro="In this problem we find a factor.", point="2 groups of 4 make 8.", ell="Frame: “8 is 2 groups of ___.”",
             tier2="Share 8 counters into 2 rows.", watch="Writing 6 (adds). Response: “2 TIMES what is 8?”", tools=AR(2, 4)),
    ],
    "ido": [
        dict(intro="In this problem we break apart 6 into 5 and 1.", point="6 rows of 8 split into 5 rows and 1 row. 40 and 8 make the same 48 counters.",
             steps=["Split the array: 5 rows and 1 row.", "5 × 8 = 40. 1 × 8 = 8.", "Add the parts: 40 + 8 = 48."],
             say="“Can you break apart the 6?”", student="“6 × 8 = 40 + 8 = 48.”",
             ell="Point to each colored part as you say it.", tier2="Build the array with counters; slide 1 row apart.",
             watch="Adding 5 + 8. Response: “Multiply each part, then add.”", tools=[SPL(8, 6, 5, "Array: 6 × 8, split 5 and 1")]),
        dict(intro="In this problem we double.", point="8 columns is 4 columns twice, so 6 × 8 is double 6 × 4.",
             steps=["Split 8 into 4 and 4.", "6 × 4 = 24.", "Double 24 = 48."],
             say="“How else could you work it out?”", student="“6 × 4 is 24. Double 24 is 48.”",
             ell="Frame: “Double ___ is ___.”", tier2="Cover half the array with paper.",
             watch="Doubling 6 instead. Response: “Which number did we split?”", tools=[SPL(6, 8, 4)]),
        dict(intro="In this problem we adjust from 6 × 10.", point="6 × 10 is 2 columns too many. Take away 2 columns of 6: 60 − 12 = 48.",
             steps=["6 × 10 = 60.", "2 extra columns: 6 × 2 = 12.", "60 − 12 = 48."],
             say="“How many columns too many? How many counters is that?”", student="“60 take away 12 is 48.”",
             ell="Point to the crossed-out columns.", tier2="Build 6 × 10, then remove 2 columns.",
             watch="60 − 2 = 58. Response: “2 columns of 6 are gone: 12.”", tools=[SPL(6, 10, 8)]),
    ],
    "wedo": [
        dict(intro="In this problem we break apart 7 into 5 and 2.", point="7 rows split into 5 rows and 2 rows: 30 + 12 = 42.",
             steps=["5 × 6 = 30.", "2 × 6 = 12.", "30 + 12 = 42."],
             ell="Partners: A does 5 × 6, B does 2 × 6.", tier2="Counters in 2 colors.",
             watch="Writing 30 + 2. Response: “2 rows of 6, not 2.”", tools=[SPL(6, 7, 5, "Array: 7 × 6, split 5 and 2")]),
        dict(intro="In this problem we adjust from 4 × 10.", point="10 columns is 1 column of 4 too many: 40 − 4 = 36.",
             steps=["4 × 10 = 40.", "Take away 1 column of 4.", "40 − 4 = 36."],
             ell="Frame: “4 × 10 is ___, take away ___.”", tier2="Remove 1 column of counters.",
             watch="40 − 1 = 39. Response: “One column has 4 counters.”", tools=[SPL(4, 10, 9)]),
        dict(intro="In this problem we compare two ways.", point="Omar breaks apart (50 + 20); Ebtisam does 14 × 10 and halves (140, then 70). Both are 70.",
             steps=["Omar: 10 × 5 = 50, 4 × 5 = 20, 50 + 20 = 70.", "Ebtisam: 14 × 10 = 140, half is 70.", "Same answer."],
             ell="Frame: “___ worked out ___.”", tier2="Do Omar's way with counters first.",
             watch="14 × 10 = 104. Response: “14 tens. Count in tens.”", tools=[SPL(5, 14, 10), HALF(140)]),
        dict(intro="In this problem we halve and double.", point="Halve 12 and double 5: 6 × 10 is the same array turned and cut, so 12 × 5 = 60.",
             steps=["Halve 12: 6.", "Double 5: 10.", "6 × 10 = 60."],
             ell="Frame: “Half of 12 is ___. Double 5 is ___.”", tier2="Fold a 12 by 5 array in half and put the halves side by side.",
             watch="Halving both. Response: “Halve ONE, double the OTHER.”", tools=[SPL(5, 12, 6), SPL(10, 6, 0, "Array: 6 × 10")]),
    ],
    "youdo": [
        dict(intro="Break apart 18 into 10 and 8.", point="18 columns split into 10 and 8: 40 + 32 = 72.",
             steps=["1. 10 × 4 = 40.", "2. 8 × 4 = 32.", "3. 40 + 32 = 72."],
             tell="“Multiply each part. Then add.”", ell="Frame: “10 × 4 is ___. 8 × 4 is ___.”",
             tier2="Use the array; cover one part.", watch="Writing 40 + 8. Response: “8 columns of 4: 32.”", tools=[SPL(4, 18, 10)]),
        dict(intro="Use 7 × 10 to work out 7 × 9.", point="1 column of 7 too many: 70 − 7 = 63.",
             steps=["1. 7 × 10 = 70.", "2. Take away 1 column of 7.", "3. 70 − 7 = 63."],
             tell="“How many in the extra column?”", ell="Frame: “70 take away ___.”",
             tier2="Cross out the column on the array.", watch="70 − 1 = 69. Response: “The column has 7 counters.”", tools=[SPL(7, 10, 9)]),
        dict(intro="Double 3 times to work out 7 × 8.", point="8 is 2 × 2 × 2, so double 7 three times: 14, 28, 56.",
             steps=["1. Double 7: 14.", "2. Double 14: 28.", "3. Double 28: 56."],
             tell="“Double means add it to itself.”", ell="Frame: “Double ___ is ___.”",
             tier2="Use a hundred square to double.", watch="Doubling only twice (28). Response: “× 8 is double 3 times.”", tools=[{"k": "multchart", "col": 8, "hit": [7, 8]}, SPL(7, 8, 4)]),
        dict(intro="Compare Rashid's way and Amir's way.", point="Both get 90. Amir's way has fewer steps: 30 × 3.",
             steps=["1. Rashid: 60 + 30 = 90.", "2. Amir: 15 × 2 = 30, 30 × 3 = 90.", "3. Write 90.", "4. Circle who has fewer steps."],
             tell="“Count the steps for each.”", ell="Frame: “___ has fewer steps.”",
             tier2="Work Rashid's way first with counters.", watch="Different answers. Response: “Same multiplication: the answer must match.”", tools=[SPL(6, 15, 10), MC(6)[0]]),
        dict(intro="Find Talal's mistake.", point="21 × 3 is 1 more group of 3 than 20 × 3, so add 3: 63.",
             steps=["1. 20 × 3 = 60.", "2. 21 is 1 MORE group.", "3. Add 3: 63."],
             tell="“Is 21 more or less than 20?”", ell="Frame: “Talal should ___ 3.”",
             tier2="Build 20 × 3 and add 1 more row of 3.", watch="Choosing take away. Response: “21 groups is more than 20 groups.”", tools=[SPL(3, 21, 20)]),
        dict(intro="Multiply by 10, then halve.", point="× 5 is half of × 10: 18 × 10 = 180, half is 90.",
             steps=["1. 18 × 10 = 180.", "2. Half of 180 = 90.", "3. So 18 × 5 = 90."],
             tell="“× 5 is half of × 10.”", ell="Frame: “Half of ___ is ___.”",
             tier2="Use base ten blocks to halve.", watch="Half of 180 = 40. Response: “Half of 100 is 50, half of 80 is 40: 90.”", tools=[HALF(180), MC(5)[0]]),
        dict(intro="Use Jassim's way for 15 × 9.", point="15 × 9 is 15 × 10 take away 1 group of 15: 150 − 15 = 135.",
             steps=["1. 15 × 10 = 150.", "2. Take away 15.", "3. 150 − 15 = 135."],
             tell="“Take away one group of 15.”", ell="Frame: “150 take away ___.”",
             tier2="Use a number line to jump back 15.", watch="150 − 9 = 141. Response: “The extra group is 15, not 9.”", reveals="Adjusts from a fact with bigger numbers.", tools=[SPL(15, 10, 9, "Array: 15 rows of 10, 1 column extra"), NLJ(130, 150, 5, [[150, 135, "−15"]], [150])]),
        dict(intro="Work out 16 × 5 two ways and choose.", point="50 + 30 = 80 and 8 × 10 = 80. Any choice with a reason.",
             steps=["1. Break apart: 10 × 5 + 6 × 5 = 50 + 30.", "2. Halve and double: 8 × 10.", "3. Circle a way.", "4. Write why."],
             tell="“Same answer both ways. Which was easier?”", ell="Frame: “I like ___ because ___.”",
             tier2="Do one way only; then compare with a partner.", watch="No reason. Response: “Count the steps.”", reveals="Chooses and explains an efficient method.", tools=[SPL(5, 16, 10), SPL(10, 8, 0, "Array: 8 × 10")]),
    ],
    "exit": [
        dict(intro="Break apart 17 into 10 and 7.", point="40 + 28 = 68.", ell="Read the task aloud once.", tier2="No prompting.",
             watch="40 + 7 = 47. Note it for tomorrow.", reveals="Breaks apart and adds the parts.", tools=[SPL(4, 17, 10)]),
        dict(intro="Multiply by 10, then halve.", point="26 × 10 = 260; half is 130.", ell="Read the task aloud once.", tier2="No prompting.",
             watch="Half of 260 = 103. Note it for tomorrow.", reveals="Uses × 10 then halve for × 5.", tools=[HALF(260)]),
    ],
}

# Visual / concrete support card for every problem (26 Nov).
_SUP = {
    "prereq": [
        S(["Take 8 ten rods.", "Count in 10s: 10, 20 ... 80."], ["Draw 8 rods.", "Count in 10s."],
          "“8 × 10 is 8 tens: 80.”", "Count in 10s on a hundred square, down the last column.", MC(10)),
        S(["Make 16 with 1 ten and 6 ones.", "Make 16 again.", "Put the tens together, then the ones: 2 tens and 12 ones is 32."], ["Draw a bar with 2 parts of 16.", "Double 10 is 20. Double 6 is 12.", "20 + 12 = 32."],
          "“Double means 2 groups of the same number.”", "Double 6 first, then double 16.", [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 16, "total": "?", "answer": 32}]),
        S(["Take 8 counters.", "Share them into 2 rows.", "Count 1 row: 4."], ["Draw 2 rows of dots until there are 8.", "Count the dots in 1 row."],
          "“2 × what is 8? 2 rows of 4 make 8.”", "Try 2 × 3 = 6 first: not enough. Then 2 × 4.", AR(2, 4)),
    ],
    "ido": [
        S(["Make 6 rows of 8 counters.", "Slide the last row away: 5 rows and 1 row.", "Count 5 × 8 = 40 and 1 × 8 = 8. Add: 48."],
          ["Draw the array.", "Draw a line after 5 rows.", "Write 40 and 8 on the parts, then add."],
          "“We split the 6 rows into 5 and 1. The counters do not change, so the total is the same.”", "Use 2 colors of counters for the 2 parts.", [SPL(8, 6, 5, "Array: 6 × 8, split 5 and 1")]),
        S(["Make 6 rows of 8 counters.", "Lay a ruler down the middle: 4 and 4.", "Count one half: 24. The other half is the same: 48."],
          ["Draw the array.", "Draw a line after 4 columns.", "Write 24 on each half. Double: 48."],
          "“8 is 4 and 4, so 6 × 8 is 6 × 4 twice.”", "Fold a paper array in half to show the 2 equal halves.", [SPL(6, 8, 4)]),
        S(["Make 6 rows of 10 counters: 60.", "Take away the last 2 columns: 12 counters.", "Count what is left: 48."],
          ["Draw 6 rows of 10.", "Cross out the last 2 columns.", "60 − 12 = 48."],
          "“6 × 10 is 2 columns too many. Each column has 6, so we take away 12.”", "Ask: “Is it the same 48 as the other 2 ways?”", [SPL(6, 10, 8)]),
    ],
    "wedo": [
        S(["Make 7 rows of 6 counters.", "Slide 2 rows away: 5 rows and 2 rows.", "5 × 6 = 30, 2 × 6 = 12. Add: 42."],
          ["Draw the array.", "Draw a line after 5 rows.", "Write 30 and 12, then add."],
          "“5 and 2 make 7, and we know the 5s and 2s.”", "Partner A counts the 5 rows, partner B the 2 rows.", [SPL(6, 7, 5, "Array: 7 × 6, split 5 and 2")]),
        S(["Make 4 rows of 10 counters: 40.", "Take away the last column: 4 counters.", "Count what is left: 36."],
          ["Draw 4 rows of 10.", "Cross out the last column.", "40 − 4 = 36."],
          "“9 is 1 less than 10. 1 column of 4 is extra.”", "Try 2 × 9 = 20 − 2 first.", [SPL(4, 10, 9)]),
        S(["Omar: make 5 rows of 14 counters. Split into 10 and 4 columns: 50 + 20.", "Ebtisam: take 14 ten rods (140) and share them into 2 equal groups: 70."],
          ["Draw a bar of 140.", "Split it into 2 equal parts.", "Write 70 in each part."],
          "“× 5 is half of × 10. Both ways give 70.”", "Do Omar's way first, then check with Ebtisam's.", [SPL(5, 14, 10), HALF(140)]),
        S(["Make 5 rows of 12 counters.", "Cut the array in half: 2 halves of 5 rows of 6.", "Put the halves together: 10 rows of 6 = 60."],
          ["Draw 12 × 5 as an array.", "Cut it in half and draw the halves one above the other.", "Count: 6 × 10 = 60."],
          "“Halve one number, double the other. The counters do not change.”", "Try 4 × 5 = 2 × 10 first.", [SPL(5, 12, 6), SPL(10, 6, 0, "Array: 6 × 10")]),
    ],
    "youdo": [
        S(["Make 4 rows of 18 counters.", "Split after 10 columns.", "10 × 4 = 40, 8 × 4 = 32. Add: 72."], ["Draw the array.", "Draw a line after 10 columns.", "Write 40 and 32, then add."],
          "“18 is 10 and 8. Multiply each part, then add.”", "Use 10 rods for the tens part.", [SPL(4, 18, 10)]),
        S(["Make 7 rows of 10 counters: 70.", "Take away the last column: 7.", "Count: 63."], ["Draw 7 rows of 10.", "Cross out the last column.", "70 − 7 = 63."],
          "“1 column of 7 is extra, so take away 7.”", "Point to the column and count its counters.", [SPL(7, 10, 9)]),
        S(["Make 7 counters.", "Double: make 7 more: 14.", "Double: 28. Double: 56."], ["Draw the chain: 7, 14, 28, 56.", "Write each double in a box."],
          "“× 2 three times is × 8, because 2 × 2 × 2 = 8.”", "Check: 7 × 8 on the multiplication chart.", [SPL(7, 8, 4), {"k": "multchart", "col": 8, "hit": [7, 8]}]),
        S(["Rashid: make 6 rows of 15 counters. Split 10 and 5: 60 + 30.", "Amir: make 15 × 2 = 30, then 3 groups of 30."], ["Draw Rashid's array split after 10 columns.", "Draw 3 bars of 30 for Amir."],
          "“Both ways give 90. Count the steps to find the most efficient way.”", "Act it out with a partner: one does Rashid, one does Amir.", [SPL(6, 15, 10)]),
        S(["Make 3 rows of 20 counters: 60.", "Add 1 more column of 3: 63.", "Talal took 3 away, but 21 is 1 more group."], ["Draw 3 rows of 20 and 1 more column.", "60 + 3 = 63."],
          "“21 × 3 is 1 more 3 than 20 × 3, so we add 3.”", "Compare with 19 × 3: then we take 3 away.", [SPL(3, 21, 20)]),
        S(["Take 18 ten rods: 180.", "Share them into 2 equal groups.", "Count 1 group: 90."], ["Draw a bar of 180.", "Split it into 2 equal parts.", "Write 90 in each part."],
          "“× 5 is half of × 10. 18 × 10 = 180, half is 90.”", "Halve 100 and 80, then add: 50 + 40.", [HALF(180)]),
        S(["Make 15 rows of 10 counters: 150.", "Take away the last column: 15.", "Count: 135."], ["Draw a number line.", "Jump back 15 from 150.", "Land on 135."],
          "“15 × 9 is 15 × 10, take away 1 group of 15.”", "Jump back 10, then 5.", [NLJ(130, 150, 5, [[150, 140, "−10"], [140, 135, "−5"]], [150])]),
        S(["Make 5 rows of 16 counters. Split 10 and 6: 50 + 30 = 80.", "Halve 16 and double 5: make 8 rows of 10 = 80."], ["Draw the 16 by 5 array split after 10.", "Draw an 8 by 10 array."],
          "“Both ways give 80. Choose the way with fewer, easier steps.”", "Count the steps of each way on fingers.", [SPL(5, 16, 10), SPL(10, 8, 0, "Array: 8 × 10")]),
    ],
    "exit": [
        S(["Make 4 rows of 17 counters.", "Split after 10 columns: 40 + 28 = 68."], ["Draw the array split after 10 columns.", "Write 40 and 28, then add."],
          "“Multiply each part, then add.”", "Exit ticket: support only after the student tries alone.", [SPL(4, 17, 10)]),
        S(["Take 26 ten rods: 260.", "Share them into 2 equal groups: 130."], ["Draw a bar of 260.", "Split it into 2 equal parts: 130 and 130."],
          "“× 5 is half of × 10.”", "Exit ticket: support only after the student tries alone.", [HALF(260)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
finish(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we add 2-digit numbers.", steps=["Write 38 + 54 in columns.", "Ones: 8 + 4 = 12. Exchange 10 ones for 1 ten.", "Tens: 3 + 5 + 1 = 9.", "Write 92."],
        point="12 ones is 1 ten and 2 ones, so we exchange.", ell="Frame: “38 + 54 = ___.”", tier2="Give base 10 blocks to make 38 and 54.",
        watch="Writing 812 (no exchange). Response: “12 ones: exchange 10 ones for 1 ten.”",
        tools=[{"k": "column", "op": "+", "a": 38, "b": 54}, NLJ(30, 95, 5, [[38, 88, "+50"], [88, 92, "+4"]], [38])],
        support=S(["Make 38 and 54 with tens and ones.", "Put the ones together: 12.", "Exchange 10 ones for 1 ten.", "Count: 9 tens and 2 ones."],
                  ["Draw a number line.", "Jump 50 from 38 to 88.", "Jump 4 from 88 to 92."],
                  "“We exchange because 10 ones make 1 ten.”", "Do 38 + 50 first, then add 4.", [{"k": "column", "op": "+", "a": 38, "b": 54}])),
    _gd(intro="In this box we find what a digit is worth.", steps=["Find the 6 in 615.", "It is in the hundreds place.", "Circle 600."],
        point="The place of a digit tells its value: 6 hundreds is 600.", ell="Frame: “The 6 is worth ___.”", tier2="Give a place value chart with 615.",
        watch="Circling 6. Response: “Which place is the 6 in?”", tools=[{"k": "pvchart", "digits": 615}],
        support=S(["Make 615 with 6 hundred flats, 1 ten, 5 ones.", "Point to the 6 flats: 600."], ["Draw a place value chart.", "Write 6, 1, 5 in hundreds, tens, ones."],
                  "“6 hundreds is 600, not 6.”", "Do the 1 next: it is worth 10.", [{"k": "pvchart", "digits": 615}])),
    _gd(intro="In this box we count money.", steps=["Count the notes: QR 5 + QR 1 = QR 6.", "Count the coins: 0.25 + 0.25 = 0.50.", "Write QR 6.50."],
        point="Count the riyal notes first, then the dirham coins. 2 coins of 25 dirhams make 50 dirhams.", ell="Frame: “There is QR ___.”",
        tier2="Give plain QR notes and coins to count.", watch="Writing QR 6.25 or QR 56. Response: “Count the notes, then the coins.”",
        tools=[{"k": "coins", "bills": [5, 1], "coins": [25, 25]}],
        support=S(["Lay out a QR 5 note and a QR 1 note: QR 6.", "Add two 25 dirham coins: 50 dirhams.", "Say QR 6.50."], ["Draw the notes and coins.", "Write the value under each.", "Add the notes, then the coins."],
                  "“100 dirhams make 1 riyal. 50 dirhams is half a riyal.”", "Count the notes only first.", [{"k": "coins", "bills": [5, 1], "coins": [25, 25]}])),
    _gd(intro="In this box we tell the time.", steps=["The hour hand is just past 3.", "The minute hand points to 2: count in 5s, 10 minutes.", "Write 3:10."],
        point="The minute hand on 2 means 10 minutes past: count in 5s.", ell="Frame: “It is ___ : ___.”", tier2="Give a clock with hands to set to 3:10.",
        watch="Writing 2:15 (swaps the hands). Response: “The short hand is the hour.”", tools=[{"k": "clock", "time": "3:10"}],
        support=S(["Set a clock to 3:00.", "Move the minute hand on in 5s to the 2: 10 minutes.", "Read 3:10."], ["Draw the clock.", "Write 5, 10 next to the 1 and the 2."],
                  "“The short hand shows the hour. The long hand shows the minutes.”", "Read the hour first, then the minutes.", [{"k": "clock", "time": "3:10"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "base10", "a": 38, "b": 54, "op": "+", "cols": ["T", "O"]}, {"k": "column", "op": "+", "a": 38, "b": 54}, {"k": "numberline", "from": 30, "to": 95, "step": 5, "jumps": [[38, 88, "+50"], [88, 92, "+4"]], "marks": [38]}],
        [{"k": "pvchart", "digits": 615}, {"k": "base10", "a": 615, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 615, "split": True}],
        [{"k": "coins", "bills": [5, 1], "coins": [25, 25]}, {"k": "numberline", "from": 0, "to": 700, "step": 100, "labels": "ends", "jumps": [[0, 500, "+500"], [500, 600, "+100"], [600, 625, "+25"], [625, 650, "+25"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 700, "step": 100, "label": "dh"}, "pairs": [["QR 6 and 50 dh", "?"]], "answers": [650]}],
        [{"k": "clock", "time": "3:10"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 10, "show": "?", "answer": 10}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [2]}],
    ],
    "prereq": [
        [{"k": "countingstick", "step": 10}, {"k": "multchart", "col": 10}, {"k": "hundred", "end": 100, "multiples": 10}],
        [{"k": "equalgroups", "groups": 2, "each": 16, "total": "?", "answer": 32}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 16, "total": "?", "answer": 32}],
        [{"k": "array", "rows": 2, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4, "ask": [2]}, {"k": "multchart", "col": 4, "hit": [2, 4]}],
    ],
    "ido": [
        [{"k": "array", "rows": 8, "cols": 6, "showTotal": True, "split": 5, "label": "Array: 6 × 8, split 5 and 1"}, {"k": "countingstick", "step": 6, "ask": [8]}, {"k": "multchart", "col": 6, "hit": [8, 6]}],
        [{"k": "array", "rows": 6, "cols": 8, "showTotal": True, "split": 4}, {"k": "countingstick", "step": 8, "ask": [6]}, {"k": "multchart", "col": 8, "hit": [6, 8]}],
        [{"k": "array", "rows": 6, "cols": 10, "showTotal": True, "split": 8}, {"k": "countingstick", "step": 10, "ask": [6]}, {"k": "multchart", "col": 10, "hit": [6, 10]}],
    ],
    "wedo": [
        [{"k": "array", "rows": 6, "cols": 7, "showTotal": True, "split": 5, "label": "Array: 7 × 6, split 5 and 2"}, {"k": "countingstick", "step": 7, "ask": [6]}, {"k": "multchart", "col": 7, "hit": [6, 7]}],
        [{"k": "array", "rows": 4, "cols": 10, "showTotal": True, "split": 9}, {"k": "countingstick", "step": 10, "ask": [4]}, {"k": "multchart", "col": 10, "hit": [4, 10]}],
        [{"k": "barmodel", "mode": "share", "total": 140, "groups": 2, "each": "?", "answer": 70}, {"k": "array", "rows": 5, "cols": 14, "showTotal": True, "split": 10}, {"k": "equalgroups", "groups": 5, "each": 14, "total": "?", "answer": 70}],
        [{"k": "array", "rows": 5, "cols": 12, "showTotal": True, "split": 6}, {"k": "countingstick", "step": 12, "ask": [5]}, {"k": "multchart", "col": 12, "hit": [5, 12]}],
    ],
    "youdo": [
        [{"k": "array", "rows": 4, "cols": 18, "showTotal": True, "split": 10}, {"k": "equalgroups", "groups": 4, "each": 18, "total": "?", "answer": 72}, {"k": "areamodel", "a": 4, "b": 18, "units": True, "split": [[4], [10, 8]]}],
        [{"k": "array", "rows": 7, "cols": 10, "showTotal": True, "split": 9}, {"k": "countingstick", "step": 10, "ask": [7]}, {"k": "multchart", "col": 10, "hit": [7, 10]}],
        [{"k": "array", "rows": 7, "cols": 8, "showTotal": True, "split": 4}, {"k": "countingstick", "step": 8, "ask": [7]}, {"k": "multchart", "col": 8, "hit": [7, 8]}],
        [{"k": "array", "rows": 6, "cols": 15, "showTotal": True, "split": 10}, {"k": "countingstick", "step": 6}, {"k": "multchart", "col": 6}],
        [{"k": "array", "rows": 3, "cols": 21, "showTotal": True, "split": 20}, {"k": "equalgroups", "groups": 3, "each": 21, "total": "?", "answer": 63}, {"k": "areamodel", "a": 3, "b": 21, "units": True, "split": [[3], [20, 1]]}],
        [{"k": "barmodel", "mode": "share", "total": 180, "groups": 2, "each": "?", "answer": 90}, {"k": "multchart", "col": 5}, {"k": "equalgroups", "groups": 2, "each": "?", "total": 180, "answer": 90}],
        [{"k": "array", "rows": 15, "cols": 10, "showTotal": True, "split": 9, "label": "Array: 15 rows of 10, 1 column extra"}, {"k": "countingstick", "step": 10}, {"k": "equalgroups", "groups": 15, "each": 10, "total": "?", "answer": 150}],
        [{"k": "array", "rows": 5, "cols": 16, "showTotal": True, "split": 10}, {"k": "countingstick", "step": 8, "ask": [10]}, {"k": "multchart", "col": 8, "hit": [10, 8]}],
    ],
    "exit": [
        [{"k": "array", "rows": 4, "cols": 17, "showTotal": True, "split": 10}, {"k": "equalgroups", "groups": 4, "each": 17, "total": "?", "answer": 68}, {"k": "areamodel", "a": 4, "b": 17, "units": True, "split": [[4], [10, 7]]}],
        [{"k": "barmodel", "mode": "share", "total": 260, "groups": 2, "each": "?", "answer": 130}, {"k": "equalgroups", "groups": 2, "each": "?", "total": 260, "answer": 130}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "column", "op": "+", "a": 38, "b": 54}, {"k": "numberline", "from": 30, "to": 95, "step": 5, "jumps": [[38, 88, "+50"], [88, 92, "+4"]], "marks": [38]}),
        ({"k": "base10", "a": 615, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 615}),
        ({"k": "coins", "bills": [5, 1], "coins": [25, 25]}, {"k": "numberline", "from": 0, "to": 700, "step": 100, "labels": "ends", "jumps": [[0, 500, "+500"], [500, 600, "+100"], [600, 625, "+25"], [625, 650, "+25"]], "label": "dh"}),
        ({"k": "clock", "time": "3:10"}, {"k": "clock", "time": "3:10"}),
    ],
    "prereq": [
        ({"k": "base10", "a": 80, "op": "show", "cols": ["T", "O"]}, {"k": "countingstick", "step": 10}),
        ({"k": "barmodel", "mode": "equal", "groups": 2, "each": 16, "total": "?", "answer": 32}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 16, "total": "?", "answer": 32}),
        ({"k": "equalgroups", "groups": 2, "each": 4, "total": "?", "answer": 8}, {"k": "array", "rows": 2, "cols": 4, "showTotal": True}),
    ],
    "ido": [
        ({"k": "array", "rows": 8, "cols": 6, "showTotal": True, "split": 5, "label": "Array: 6 × 8, split 5 and 1"}, {"k": "array", "rows": 8, "cols": 6, "showTotal": True, "split": 5, "label": "Array: 6 × 8, split 5 and 1"}),
        ({"k": "array", "rows": 6, "cols": 8, "showTotal": True, "split": 4}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True, "split": 4}),
        ({"k": "array", "rows": 6, "cols": 10, "showTotal": True, "split": 8}, {"k": "countingstick", "step": 10, "ask": [6]}),
    ],
    "wedo": [
        ({"k": "array", "rows": 6, "cols": 7, "showTotal": True, "split": 5, "label": "Array: 7 × 6, split 5 and 2"}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True, "split": 5, "label": "Array: 7 × 6, split 5 and 2"}),
        ({"k": "array", "rows": 4, "cols": 10, "showTotal": True, "split": 9}, {"k": "countingstick", "step": 10, "ask": [4]}),
        ({"k": "equalgroups", "groups": 5, "each": 14, "total": "?", "answer": 70}, {"k": "barmodel", "mode": "share", "total": 140, "groups": 2, "each": "?", "answer": 70}),
        ({"k": "array", "rows": 5, "cols": 12, "showTotal": True, "split": 6}, {"k": "array", "rows": 5, "cols": 12, "showTotal": True, "split": 6}),
    ],
    "youdo": [
        ({"k": "array", "rows": 4, "cols": 18, "showTotal": True, "split": 10}, {"k": "array", "rows": 4, "cols": 18, "showTotal": True, "split": 10}),
        ({"k": "array", "rows": 7, "cols": 10, "showTotal": True, "split": 9}, {"k": "countingstick", "step": 10, "ask": [7]}),
        ({"k": "array", "rows": 7, "cols": 8, "showTotal": True, "split": 4}, {"k": "countingstick", "step": 8, "ask": [7]}),
        ({"k": "array", "rows": 6, "cols": 15, "showTotal": True, "split": 10}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 15, "total": "?", "answer": 90}),
        ({"k": "array", "rows": 3, "cols": 21, "showTotal": True, "split": 20}, {"k": "equalgroups", "groups": 3, "each": 21, "total": "?", "answer": 63}),
        ({"k": "equalgroups", "groups": 2, "each": "?", "total": 180, "answer": 90}, {"k": "barmodel", "mode": "share", "total": 180, "groups": 2, "each": "?", "answer": 90}),
        ({"k": "array", "rows": 15, "cols": 10, "showTotal": True, "split": 9, "label": "Array: 15 rows of 10, 1 column extra"}, {"k": "numberline", "from": 130, "to": 150, "step": 5, "jumps": [[150, 135, "−15"]], "marks": [150]}),
        ({"k": "array", "rows": 5, "cols": 16, "showTotal": True, "split": 10}, {"k": "array", "rows": 5, "cols": 16, "showTotal": True, "split": 10}),
    ],
    "exit": [
        ({"k": "array", "rows": 4, "cols": 17, "showTotal": True, "split": 10}, {"k": "array", "rows": 4, "cols": 17, "showTotal": True, "split": 10}),
        ({"k": "equalgroups", "groups": 2, "each": "?", "total": 260, "answer": 130}, {"k": "barmodel", "mode": "share", "total": 260, "groups": 2, "each": "?", "answer": 130}),
    ],
})

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('ido', 2), ('wedo', 0), ('youdo', 0), ('youdo', 3), ('youdo', 6)], 46, 170)

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
