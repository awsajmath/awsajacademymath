"""G3 · Efficient multiplication.
Sources: WRM Y4 Spring Block 1 Step 15 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Numbers are made smaller for Grade 3 (teens × 1-digit and facts to 10 × 10): the same methods
(partition, adjust from a known fact, double, double and halve, ×10 then halve). Pictures are redrawn: counter arrays
split into coloured parts or with columns crossed out, speech bubbles and a double-and-halve diagram."""
from lessons import SBOX, BOX, choices, lines, _gd
from defs._w07_g3 import arr, talk, dh, chain, row

F_ = lambda *rows: "".join(f'<p class="frame">{r}</p>' for r in rows)

L = dict(
    id="G3_Efficient_multiplication", warm_h=30, check_h=48,
    tools=["counters", "dots", "multchart", "numberline"],
    grade="Grade 3",
    title="Efficient multiplication",
    ican="I can choose an efficient way to multiply and explain why.",
    ccss="3.OA.B.5",
    wrm="WRM Year 4 · Spring Block 1 · Step 15",
    warm_domains=["Place value", "Add and subtract", "Shapes", "Length"],
    warm=[
        dict(low=dict(q=f'What is the <b>7</b> worth in 274?{choices([7, 70, 700])}', a="70", slide="What is the 7 worth in 274?  7, 70 or 700?"),
             high=dict(q=f'What is 100 more than 856?<p class="big">{SBOX}</p>', a="956", slide="What is 100 more than 856?")),
        dict(low=dict(q=f'<p class="big">64 + 28 = {SBOX}</p>', a="92", slide="64 + 28 = ___"),
             high=dict(q=f'<p class="big">540 − 263 = {SBOX}</p>', a="277", slide="540 − 263 = ___")),
        dict(low=dict(q=f'How many corners do 2 triangles have in all?<p class="big">{SBOX}</p>', a="6", slide="How many corners do 2 triangles have in all?"),
             high=dict(q=f'How many sides in all: 2 hexagons and 1 triangle?<p class="big">{SBOX}</p>', a="15", slide="How many sides in all: 2 hexagons and 1 triangle?")),
        dict(low=dict(q=f'A book is 24 cm long. A pencil is 16 cm long. How much longer is the book?<p class="big">{SBOX} cm</p>', a="8 cm",
                      slide="A book is 24 cm long. A pencil is 16 cm long. How much longer is the book? ___ cm"),
             high=dict(q=f'A table is 75 cm tall. A chair is 48 cm tall. How much taller is the table?<p class="big">{SBOX} cm</p>', a="27 cm",
                       slide="A table is 75 cm tall. A chair is 48 cm tall. How much taller is the table? ___ cm")),
    ],
    prereq=[
        dict(q=f'<p class="big">8 × 10 = {SBOX}</p>', a="80", slide="8 × 10 = ___"),
        dict(q=f'Double 16.<p class="big">{SBOX}</p>', a="32", slide="Double 16 = ___"),
        dict(q=f'<p class="big">8 = 2 × {SBOX}</p>', a="4", slide="8 = 2 × ___"),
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
             work=F_(f"Omar: {BOX} + {BOX} = {BOX}", f"Esther: 14 × 10 = {BOX}, half of it = {BOX}"), a="Omar: 50 + 20 = 70. Esther: 140, half is 70.",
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
             work=F_(f"Ron: {BOX} + {BOX} = {BOX}", f"Amir: {BOX} × 3 = {BOX}") + choices(["Ron", "Amir"]),
             a="Ron: 60 + 30 = 90. Amir: 30 × 3 = 90. Amir has fewer steps."),
        dict(stars=2, prompt="Tiny works out 21 × 3. What mistake has Tiny made?", svg=talk("Tiny", ["20 × 3 = 60", "60 − 3 = 57", "So 21 × 3 = 57"]),
             work=f'<p class="frame">Tiny should</p>{choices(["add 3", "take away 3"])}<p class="frame">21 × 3 = {BOX}</p>', a="Tiny should add 3 (one more 3). 21 × 3 = 63"),
        dict(stars=2, prompt="Multiply by 10, then halve.", work=F_(f"18 × 5: &nbsp; 18 × 10 = {BOX} &nbsp; half = {BOX}", f"24 × 5: &nbsp; 24 × 10 = {BOX} &nbsp; half = {BOX}"),
             a="180, 90 · 240, 120"),
        dict(stars=3, prompt="Use Jack's way to work out 15 × 9.", svg=talk("Jack", ["12 × 9 = 12 × 10 − 12", "120 − 12 = 108"]),
             work=F_(f"15 × 10 = {BOX}", f"{BOX} − 15 = {BOX}"), a="150 − 15 = 135"),
        dict(stars=3, prompt="Work out 16 × 5 two ways. Which way do you like best? Why?",
             work=F_(f"10 × 5 + 6 × 5 = {BOX} + {BOX} = {BOX}", f"Halve and double: {BOX} × 10 = {BOX}", "I like this way best:") + choices(["partition", "halve and double"]) + '<p class="frame">because</p>' + lines(1),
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
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, add and subtract, shapes, length.</p>""",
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
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ × ___ = ___ + ___ = ___.” “The most efficient method is ___ because it has fewer, easier steps.”</p><h4>Support</h4><p>Counters for arrays and a multiplication chart.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have shape cards and a ruler for the shape and length rows.")
L["learn_guide"] = _gd(point="Same answer, different routes. Choose the one with fewer, easier steps.",
                       ell="Pre-teach 3 words: efficient, partition, factor. Show “split” with two hands pulling apart.",
                       student="“The most efficient method is ___ because it has fewer, easier steps.” Rehearse: choral, partner, alone.",
                       tier2="Build the 6 × 8 array with real counters. Split it with a ruler before any symbols.")
for p, g in zip(L["prereq"], [
    _gd(point="× 10 facts are the start of the adjust method.", say="“8 tens. What is 8 tens?”",
        ell="Frame: “8 times 10 is ___.”", tier2="Count in tens on fingers: 10, 20 … 80.",
        watch="Writing 18. Response: “8 lots of 10, not 8 and 10.”"),
    _gd(point="Doubling is a quick method for × 2, × 4 and × 8.", say="“Double 16: double 10, double 6.”",
        ell="Frame: “Double ___ is ___.”", tier2="Build 16 with a rod and 6 cubes; make it twice.",
        watch="Writing 26 (doubles only the tens). Response: “Double the 6 too.”",
        stuck="Gate: if doubling and × 10 are not secure, teach partition only today."),
    _gd(point="Numbers can be split into factors: 8 = 2 × 4.", say="“2 times what makes 8?”",
        ell="Forced choice: “2 × 3 or 2 × 4?”", tier2="Make 8 counters into 2 equal rows.",
        watch="Writing 6 (adds: 2 + 6 = 8). Response: “Times, not plus. 2 rows of ___?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Partition one factor into easy parts, multiply each part, add.", say="“6 rows is 5 rows and 1 row.”",
        student="“6 × 8 = 40 + 8 = 48.”", ell="Point to blue then orange as you say each part. Students echo.",
        tier2="Slide a ruler under row 5 of real counters.", watch="Writing 5 + 1 × 8. Response: “Multiply each part by 8.”"),
    _gd(point="8 = 4 × 2, so 6 × 8 is double 6 × 4.", say="“6 × 4 is 24. The other half is the same.”",
        student="“I doubled: double 24 is 48.”", ell="Frame: “Double ___ is ___.” Gesture two hands for double.",
        tier2="Cover the orange half; find 6 × 4, then uncover.", watch="Doubling 6 instead of 24. Response: “Double the answer to 6 × 4.”"),
    _gd(point="Adjust from a known fact: 6 × 10, then take away 2 groups of 6.", say="“2 columns too many. How many counters in 2 columns?”",
        student="“60 − 12 = 48.”", ell="Frame: “6 × 10 is ___. Take away ___.”",
        tier2="Build 6 × 10, then lift off 2 columns.", watch="60 − 2 = 58. Response: “2 columns of 6 is 12. Take away 12.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Partition 7 into 5 and 2: two easy facts.", say="“5 × 6 and 2 × 6. Then add.”",
        student="“7 × 6 = 30 + 12 = 42.”", ell="Partners say one part each, then the whole stem together.",
        tier2="Real counters; split after row 5.", watch="30 + 2 = 32. Response: “2 rows of 6 is 12.”"),
    _gd(point="Adjust: 4 × 10 − 4 = 36.", say="“How many columns too many?”", student="“40 − 4 = 36.”",
        ell="Frame: “4 × 10 is ___. Take away ___.”", tier2="Lift off one column of counters.",
        watch="40 − 1 = 39. Response: “One column has 4 counters.”"),
    _gd(point="Compare two methods for 14 × 5.", say="“× 5 is half of × 10.”",
        student="“Both ways make 70. Esther's way has fewer steps.”", ell="Frame: “Omar's way: ___. Esther's way: ___.”",
        tier2="Show 14 tens as 14 rods; halve them into 7 rods.", watch="14 × 10 = 104. Response: “14 tens is 140.”"),
    _gd(point="Halve one factor, double the other: the product stays the same.", say="“Halve 12, double 5.”",
        student="“12 × 5 = 6 × 10 = 60.”", ell="Gesture: hands together for halve, apart for double.",
        tier2="Cut a 12 × 5 array in half and put the halves together.", watch="Halving both: 6 × 2.5 or 6 × 3. Response: “Halve ONE, double the OTHER.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Partition a teen number into 10 and ones.",
        steps="1. 10 × 4 = 40. 2. 8 × 4 = 32. 3. Add: 40 + 32 = 72.",
        tell="“Multiply both parts by 4, then add.”", ell="Frame: “18 × 4 = ___ + ___ = ___.”",
        tier2="Cover the orange part; do the blue part first.", watch="40 + 8 = 48. Response: “The 8 is 8 × 4.”"),
    _gd(point="Adjust: 7 × 10 − 7.",
        steps="1. 7 × 10 = 70. 2. One column too many: 7. 3. 70 − 7 = 63.",
        tell="“Take away one group of 7.”", ell="Frame: “7 × 10 is ___. Take away ___.”",
        tier2="Count the counters in the red frame.", watch="70 − 1 = 69. Response: “How many counters in the red frame?”"),
    _gd(point="× 8 is double, double, double.",
        steps="1. Double 7 = 14. 2. Double 14 = 28. 3. Double 28 = 56.",
        tell="“Double the last answer each time.”", ell="Chorus: “double, double, double.”",
        tier2="Double with tens and ones: double 20 and double 8.", watch="Stopping after 2 doubles (28). Response: “Count the arrows: 3 doubles.”"),
    _gd(point="★★ Compare: Ron has 3 steps, Amir has 2.",
        steps="1. Ron: 60 + 30 = 90. 2. Amir: 15 × 2 = 30, 30 × 3 = 90. 3. Count the steps.",
        tell="“Same answer? Then count the steps.”", ell="Frame: “___ has fewer steps because ___.”",
        tier2="Write each step on its own line and number it.", watch="30 × 3 = 33. Response: “3 tens × 3 is 9 tens.”"),
    _gd(point="★★ Adjusting the wrong way.", student="“Tiny should add 3. 21 × 3 = 63.”",
        steps="1. 21 is one more than 20. 2. 21 × 3 is one more 3. 3. 60 + 3 = 63.",
        tell="“Is 21 more or less than 20? So add or take away?”", ell="Frame: “Tiny should ___ because ___.”",
        tier2="Build 20 × 3 and 21 × 3 with counters side by side.", watch="Agreeing with Tiny. Response: “21 rows of 3 is MORE than 20 rows.”",
        reveals="Whether the student knows which way to adjust."),
    _gd(point="★★ × 5 is × 10, then halve.",
        steps="1. 18 × 10 = 180. 2. Half of 180 = 90. 3. 24 × 10 = 240, half = 120.",
        tell="“18 tens is 180. Half of 18 tens is 9 tens.”", ell="Frame: “Half of ___ is ___.”",
        tier2="Use rods: 18 rods, share into 2 groups.", watch="Writing 180 (forgets to halve). Response: “× 5 is HALF of × 10. Half of 18 tens is 9 tens.”"),
    _gd(point="★★★ × 9 is × 10, then take away one group.",
        steps="1. 15 × 10 = 150. 2. One 15 too many. 3. 150 − 15 = 135.",
        tell="“Take away 15, not 9.”", ell="Frame: “15 × 10 is ___. Take away ___.”",
        tier2="Draw a bar of 10 lots of 15; cross out one.", watch="150 − 9 = 141. Response: “One group of 15 is extra.”",
        reveals="Can adapt the adjust method to a new number. Skip if overloaded."),
    _gd(point="★★★ Two methods, then choose and justify.",
        steps="1. Partition: 50 + 30 = 80. 2. Halve and double: 8 × 10 = 80. 3. Choose one and say why.",
        tell="“Both are right. Which had fewer, easier steps for you?”", ell="Frame: “I like ___ because it has ___ steps.”",
        tier2="Give the two methods on cards; student picks one.", watch="Choosing without a reason. Response: “Count the steps in each.”",
        reveals="Efficiency is a reason, not one right method."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Partition 17 into 10 and 7.", ell="Read the task aloud once.",
        tier2="Counters on the desk; no prompting.", watch="40 + 7 = 47. Note who forgets to multiply the 7.",
        reveals="Partition and add the parts: 68."),
    _gd(point="× 10, then halve.", ell="Read the task aloud once.",
        tier2="No adult prompting.", watch="Half of 260 = 103 or 230. Note it for tomorrow.",
        reveals="× 5 as half of × 10: 130."),
]): p["guide"] = g
