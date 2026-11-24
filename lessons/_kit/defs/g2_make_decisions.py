"""G2 · Make decisions.
Sources: WRM Y3 Autumn Block 2 Step 22 teaching slides, worksheet, TA pre-teach, answers, true or false and its
Guide D teaching guide (Curriculum Hub). Simplified to 2-digit numbers for SPED/ELL; every problem is read, then
drawn as a bar model (whole known: subtract; parts known: add), then solved with an efficient method.
Year build yb23 (24 Nov): spaced 4-box warm-up, Qatari money (dirhams), 2-step problems flagged multi-step, a 3-option
multiple-choice item (test format), student line, intro and tools on every problem."""
from lessons import BOX, SBOX
from defs._yb18 import gd as _gd   # notes remember their fields (the yb23 upgrade adds intro and tools)
from defs._g2_w09 import bm, cmp, nl, frame, eqn, vis, pick
from defs._g2_mult import chain

OP = lambda: frame("I need to " + pick("add", "subtract"))

L = dict(
    id="G2_Make_decisions", warm_h=30, check_h=46,
    tools=["numberline", "pv10", "hundred", "counters"],
    grade="Grade 2",
    title="Make decisions",
    ican="I can choose to add or subtract and pick a quick way.",
    ccss="2.NBT.B.5, 2.NBT.B.7",
    wrm="WRM Year 3 · Autumn Block 2 · Step 22",
    warm_domains=["Fractions", "Length", "Multiply", "Shapes"],
    warm=[
        dict(low=dict(q=f'4 quarters = {SBOX} whole', a="1", slide="4 quarters = ___ whole"),
             high=dict(q=f'1 half = {SBOX} quarters', a="2", slide="1 half = ___ quarters")),
        dict(low=dict(q=f'A crayon is 9 {SBOX} long. cm or m?', a="cm", slide="A crayon is 9 ___ long. cm or m?"),
             high=dict(q=f'A classroom is 8 {SBOX} long. cm or m?', a="m", slide="A classroom is 8 ___ long. cm or m?")),
        dict(low=dict(q=f'<p class="big">10 × 4 = {SBOX}</p>', a="40", slide="10 × 4 = ___"),
             high=dict(q=f'<p class="big">5 × 9 = {SBOX}</p>', a="45", slide="5 × 9 = ___")),
        dict(low=dict(q=f'A pentagon has {SBOX} sides.', a="5", slide="A pentagon has ___ sides."),
             high=dict(q=f'A cuboid has {SBOX} faces.', a="6", slide="A cuboid has ___ faces.")),
    ],
    prereq=[
        dict(q=f'“How many altogether?”<p class="frame">{pick("add", "subtract")}</p>', a="add", slide="How many altogether? Add or subtract?"),
        dict(q=f'“What is the difference?”<p class="frame">{pick("add", "subtract")}</p>', a="subtract", slide="What is the difference? Add or subtract?"),
        dict(q=f'<p class="big">52 + {SBOX} = 60</p>', a="8", slide="52 + ___ = 60"),
    ],
    intro=dict(
        vocab=[("altogether", "the whole: add"), ("left / difference", "a part: subtract"), ("efficient", "quick, with few steps")],
        svg=bm("?", [45, 32], W=300),
        rule="Draw the bar. Know the parts? Add. Know the whole? Subtract. Then pick a quick way.",
        stem="___ is a part and ___ is a part, so I need to add.",
    ),
    ido=[
        dict(prompt="Ron scores 67 points, then 28 points. What is Ron's total score?", svg=bm("?", [67, 28], W=340),
             work=OP() + eqn("67 + 28 = {B}"), a="Add: 67 + 28 = 95",
             notes="ASK: 'Do we know the whole or the parts?' (the parts). SAY: '67 is a part and 28 is a part, so I need to add.' Quick way: 67 + 30 = 97, then take back 2: 95."),
        dict(prompt="A baker has 64 cookies. The baker sells 26. How many are left?", svg=bm(64, [26, "?"], W=340),
             work=OP() + eqn("64 − 26 = {B}"), a="Subtract: 64 − 26 = 38",
             notes="ASK: 'Where is the whole?' (64, on top). SAY: '64 is the whole and 26 is a part, so I need to subtract.' Count back 20 to 44, then 6 to 38."),
    ],
    wedo=[
        dict(prompt="Filip has 56 dirhams. Filip has 18 dirhams more than Nijah. How much does Nijah have?", svg=cmp("Nijah", "?", "Filip", 56, diff=18, wa=38, wb=56),
             work=OP() + eqn("56 − 18 = {B}"), a="Subtract: 56 − 18 = 38 dirhams",
             notes="Draw Filip's longer bar. ASK: 'Who has more?' (Filip.) 'So Nijah's bar is shorter by 18.' SAY: '56 is the whole and 18 is a part, so I subtract.' Quick way: −20 then +2."),
        dict(prompt="Circle + (add) or − (subtract).", svg="",
             work=frame("A. 34 red, 25 blue. How many altogether?") + frame("B. I had 50 dirhams. I spent 20 dirhams. How much is left?")
             + frame("C. What is the difference between 72 and 43?") + frame("A " + pick("+", "−") + " &nbsp; B " + pick("+", "−")) + frame("C " + pick("+", "−")),
             a="add · subtract · subtract",
             notes="For each one ASK: 'Do we know the whole?' Partners point to the key words: altogether, left, difference. No calculating, just decide."),
        dict(prompt="Factory A packs 37 boxes. B packs 28. C packs 16. How many altogether?", svg=bm("?", [37, 28, 16], W=360),
             work=OP() + eqn("37 + 28 + 16 = {B}"), a="Add: 81",
             notes="SAY: 'Three parts, so add.' Quick way: tens first, 30 + 20 + 10 = 60; ones 7 + 8 + 6 = 21; 60 + 21 = 81."),
        dict(prompt="62 + 29. Use a quick way: + 30, then − 1.", svg=chain([62, None, None], ["+30", "−1"]),
             work=eqn("62 + 29 = {B}"), a="62 → 92 → 91. 62 + 29 = 91",
             notes="MODEL first: 29 is nearly 30. ASK: 'What is 29 close to?' (30.) Add 30: 92. We added 1 too many: take 1 away: 91."),
    ],
    youdo=[
        dict(stars=1, prompt="Mo scores 45 points, then 32 points. What is Mo's total?", svg=bm("?", [45, 32], W=300),
             work=OP() + eqn("45 + 32 = {B}"), a="Add: 77"),
        dict(stars=1, prompt="There are 80 cookies. 35 are eaten. How many are left?", svg=bm(80, [35, "?"], W=300),
             work=OP() + eqn("80 − 35 = {B}"), a="Subtract: 45"),
        dict(stars=1, prompt="Circle + (add) or − (subtract).", svg="",
             work=frame("A. 26 red cups and 41 blue cups. How many cups in total? " + pick("+", "−"))
             + frame("B. 70 dates. 30 are eaten. How many dates are there now? " + pick("+", "−"))
             + frame("C. Sara has 52 dirhams. Ben has 24 dirhams. How much more does Sara have? " + pick("+", "−")), a="A add · B subtract · C subtract"),
        dict(stars=2, prompt="Car A goes 45 miles. Car B goes 26 miles further than Car A. How far does Car B go?", svg=cmp("Car A", 45, "Car B", "?", diff=26, wa=45, wb=71),
             work=OP() + eqn("45 {S} 26 = {B} miles"), a="Add: 45 + 26 = 71 miles"),
        dict(stars=2, prompt="Mia has 92 dirhams. Mia spends 39 dirhams. How much is left?", svg=bm(92, [39, "?"], W=300),
             work=OP() + eqn("92 − 39 = {B} dirhams"), a="Subtract: 53 dirhams (92 − 40 = 52, + 1 = 53)"),
        dict(stars=2, prompt="58 + 19. Use a quick way.", svg="",
             work=eqn("58 + 20 = {B}") + eqn("{B} − 1 = {B}"), a="78 · 78 − 1 = 77"),
        dict(stars=3, prompt="Tommy starts with 24. Add 50. Then subtract 15. What number does Tommy end with?", svg="",
             work=eqn("24 + 50 = {B}") + eqn("{B} − 15 = {B}"), a="74 · 74 − 15 = 59"),
        dict(stars=3, prompt="There are 31 green and 46 blue marbles. There are 20 fewer yellow marbles than green and blue together. How many yellow?", svg="",
             work=eqn("31 + 46 = {B}") + eqn("{B} − 20 = {B}"), a="77 · 77 − 20 = 57 yellow"),
    ],
    exit=[
        dict(wide=True, prompt="A machine packs 46 boxes, then 37 more. How many altogether? Fill in the bar. Write + or − in the small box.",
             work=vis(bm(None, [None, None], W=300)) + OP() + eqn("{B} {S} {B} = {B}"), a="Bar: whole ?, parts 46 and 37. Add: 46 + 37 = 83"),
        dict(wide=True, prompt="65 − 19. Use a quick way.",
             work=eqn("65 − 20 = {B}") + eqn("{B} + 1 = {B}"), a="45 · 45 + 1 = 46"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 22 · Make decisions"
L["guide_url"] = "https://drive.google.com/file/d/1do-JMchT5rwyAVTB-lSldwskFRdPWYY2/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Make two decisions: which operation (the bar shows whole or parts) and which method (the quickest): “___ is a part and ___ is a part, so I need to add.”</p>
<div class="dnm"><b>Do not miss:</b> draw the bar before deciding. Know the whole? Subtract. Know the parts? Add.</div>
<h4>Key model</h4><p>Bar model, then jumps for quick methods (+30 then −1, −20 then +1).</p>
<h4>Avoid</h4><p>Teaching a new method. This step chooses between methods already known.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, length, multiply, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>“Altogether” means add.</li><li>“Difference” means subtract.</li><li>A missing part: 52 + ___ = 60.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot add and subtract 2-digit numbers accurately, stop. Run the TA pre-teach (25 + 17; difference of 72 and 43) first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>altogether</b> = the whole: add</li><li><b>left / difference</b> = a part: subtract</li><li><b>efficient</b> = quick, few steps</li></ul>
<h4>Teacher words</h4><ul><li>“Do you know the whole? Which parts do you know?”</li><li>“Which operation? How do you know?”</li><li>“Is there a quicker way?”</li></ul>
<h4>Routine</h4><p>Read it, bar it, say the operation, choose the method, solve, check.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read the problem; find the numbers and the question.</li><li>Draw the bar: whole or parts?</li><li>Choose + or −.</li><li>Choose a quick method.</li><li>Solve and check.</li></ol>
<h4>Watch for</h4><ul><li><b>Wrong operation:</b> “Draw the bar. Do you know the whole or the parts?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points on the bar to the whole or the gap; B says the operation and why.</p>
<h4>Watch for</h4><ul><li><b>“More” means add (Filip and Nijah):</b> “Who has more? Is the answer the bigger or smaller bar?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and number lines out.</p>
<h4>Skip if overloaded</h4><p>Protect: choose the operation from a bar and solve one step. Leave the ★★★ two-step problems until one-step decisions are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>46 + 37 = 83 with a bar. Shows: chooses the operation from “altogether” and the bar.</li><li>65 − 19: −20 then +1 = 46. Shows: an efficient method.</li></ul>
<h4>Show call</h4><p>Show one bar with the whole known and one with the parts known. “Add or subtract? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ is a part and ___ is a part, so I need to add.” “___ is the whole and ___ is a part, so I need to subtract.”</p><h4>Support</h4><p>Bar model strips, base 10 and number lines.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have a paper circle cut into quarters, a ruler and a box on the table.")
L["learn_guide"] = _gd(point="The bar shows the operation: whole known, subtract; parts known, add.",
                       ell="Pre-teach: altogether, left, difference, efficient. Point to the whole and parts while saying them.",
                       student="“___ is a part and ___ is a part, so I need to add.” Choral, partner, alone.",
                       tier2="Keep a decision card on the desk: Bar it. Add or subtract? Quick way?")
for p, g in zip(L["prereq"], [
    _gd(point="Altogether means add.", say="“Altogether means all of it.”",
        ell="Gesture: two hands come together for “altogether”.",
        tier2="Push two piles of counters together.",
        watch="Circling subtract. Response: “Altogether: put them together.”"),
    _gd(point="Difference means subtract.", say="“How far apart are they?”",
        ell="Gesture: two hands apart for “difference”.",
        tier2="Two towers of cubes: how many more in the tall one?",
        watch="Circling add. Response: “Difference: compare, take away.”"),
    _gd(point="Find a missing part to the next ten.", say="“52 and what make 60?”",
        ell="Frame: “52 and ___ make 60.”",
        tier2="Count on from 52 on a number line.",
        watch="Writing 18 (from 2 + 8 = 10 confusion). Response: “Count on: 53, 54 … 60.”",
        stuck="Gate: if calculations are not accurate, run the TA pre-teach first."),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Parts known: add.", say="“Do we know the whole or the parts?”",
        student="“67 is a part and 28 is a part, so I need to add.”",
        ell="Teach “total” = altogether. Point to the ? on the whole.",
        tier2="Use base 10 for 67 + 28.",
        steps="1. Read. 2. Bar it: ? is the whole. 3. Add. 4. Quick way: + 30 − 2.",
        watch="Subtracting because 28 is smaller. Response: “Where is the ? Is it the whole?”"),
    _gd(point="Whole known: subtract.", say="“Where is the whole?”",
        student="“64 is the whole and 26 is a part, so I need to subtract.”",
        ell="Teach “left” = what stays. Frame: “There are ___ left.”",
        tier2="Build 64 with base 10 and remove 26.",
        steps="1. Read. 2. Bar it: 64 on top. 3. Subtract. 4. Count back 20, then 6.",
        watch="Adding 64 + 26 = 90. Response: “64 is the whole. Can the answer be bigger than the whole?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="“More than” can mean subtract.", say="“Who has more? Whose bar is shorter?”",
        student="“56 is the whole and 18 is a part, so I need to subtract.”",
        ell="Teach “more than” with two towers. Frame: “Nijah has ___.”",
        tier2="Two cube towers: 56 and a shorter one.",
        watch="Adding 56 + 18 because of “more”. Response: “Nijah has less. Nijah's bar is shorter.”"),
    _gd(point="Decide the operation only.", say="“Whole or part? Add or subtract?”",
        ell="Partners read each line and point to the key word.",
        tier2="Forced choice: hold up + or − cards.",
        watch="Choosing add for “difference”. Response: “Difference: how far apart. Subtract.”"),
    _gd(point="Three parts: add.", say="“Three parts make the whole.”",
        student="“37, 28 and 16 are parts, so I add.”",
        ell="Frame: “Altogether there are ___ boxes.”",
        tier2="Add tens first, then ones, with base 10.",
        watch="Adding only two numbers. Response: “Point to every part. Did you add all three?”"),
    _gd(point="Near 30: add 30, take 1 back.", say="“29 is nearly 30.”",
        student="“62 + 30 = 92, then − 1: 91.”", steps="1. Add 30: 92. 2. Take 1 back: 91.",
        ell="Frame: “29 is nearly ___.”",
        tier2="Write 92 in the middle box first, then 91.",
        watch="Adding 1 again: 93. Response: “We added 1 too many. Take it away.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Parts known: add.",
        steps="1. Read. 2. Find the ? on the bar. 3. Circle add. 4. Add.",
        tell="“The ? is on the whole. That means add.”",
        ell="Frame: “45 is a part and 32 is a part, so I add.”",
        tier2="Base 10 for 45 + 32.",
        watch="Circling subtract. Response: “Where is the ? Top or bottom?”"),
    _gd(point="Whole known: subtract.",
        steps="1. Read. 2. 80 is the whole. 3. Circle subtract. 4. 80 − 35.",
        tell="“Left means a part. Subtract from the whole.”",
        ell="Frame: “80 is the whole, so I subtract.”",
        tier2="Count back on a number line: 80, 50, 45.",
        watch="Writing 115. Response: “Can the part be bigger than 80?”"),
    _gd(point="Key words tell the operation.",
        steps="1. Read the question. 2. Find the key words. 3. Whole or part? 4. Circle.",
        tell="“In total: add. Eaten and how much more: subtract.”",
        ell="Pre-teach “in total” = altogether and “how much more” = difference. Point to the key words before circling.",
        tier2="Give + and − cards to hold up; read each line aloud.",
        watch="Circling + for C because of “more”. Response: “How much more means the difference. Subtract.”"),
    _gd(point="Further than: the longer bar. Add.",
        steps="1. Car A is 45. 2. Car B is 26 more. 3. Add.",
        tell="“Car B goes further: its bar is longer.”",
        ell="Teach “further” = longer way. Frame: “Car B goes ___ miles.”",
        tier2="Draw Car B's bar as Car A's bar plus a piece.",
        watch="Subtracting 45 − 26. Response: “Is Car B's bar longer or shorter?”"),
    _gd(point="Spends: subtract. Quick way: − 40 + 1.",
        steps="1. 92 is the whole. 2. Subtract 39. 3. Quick: 92 − 40 = 52, + 1 = 53.",
        tell="“39 is nearly 40.”",
        ell="Teach “spends” = money goes away.",
        tier2="Use play 10 dh and 1 dh coins, or base 10.",
        watch="Writing 131. Response: “Spending makes it less.”"),
    _gd(point="Near 20: add 20, take 1 back.",
        steps="1. 19 is nearly 20. 2. 58 + 20. 3. Take 1 away.",
        tell="“We added 1 too many, so take 1 back.”",
        ell="Frame: “19 is nearly ___.”",
        tier2="Jump on a number line.",
        watch="Adding 1: 79. Response: “Did we add too many or too few?”"),
    _gd(point="Two steps in order.",
        steps="1. 24 + 50. 2. Take 15 from that answer. 3. Write the end number.",
        tell="“Use your first answer in step 2.”",
        ell="Teach “then” = next.",
        tier2="Write each step on its own line; use base 10.",
        watch="Doing 24 − 15. Response: “Add 50 first.”",
        reveals="Whether the student keeps the order of steps."),
    _gd(point="Combine, then compare.",
        steps="1. Green + blue. 2. 20 fewer: subtract 20. 3. Write yellow.",
        tell="“Fewer means less. Subtract.”",
        ell="Teach “fewer” = less. Frame: “There are ___ yellow.”",
        tier2="Draw 2 bars: green and blue together, yellow shorter by 20.",
        watch="Stopping at 77. Response: “That is green and blue. What about yellow?”",
        reveals="Finds the first step of a multi-step problem."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Altogether: parts known, add.",
        ell="Read aloud. Point to “altogether”.",
        tier2="Give the bar with the parts already labeled.",
        watch="Subtracting. Response: “Altogether: is the ? the whole?”",
        reveals="Chooses the operation from the words and the bar."),
    _gd(point="An efficient method.",
        ell="Frame: “19 is nearly 20.”",
        tier2="Allow a number line.",
        watch="Writing 44 (− 1 again). Response: “Give back the 1.”",
        reveals="Uses −20 then +1."),
]): p["guide"] = g

# ---------- Year build yb23 (24 Nov): spaced warm-up, multi-step flags, intro / tools ----------
from defs._yb18 import upgrade as _up, calc as _calc, Wm as _Wm, wq as _wq, big as _big, choices as _ch

L["youdo"][6].update(multistep=True)
L["youdo"][7].update(multistep=True)
L["wedo"][2].update(multistep=True)
# test format (Tim, 24 Nov): 3-option multiple choice
L["youdo"][2].update(prompt="Sara has 52 dirhams. Ben has 24 dirhams. How much more does Sara have? Circle the number sentence.",
                     work=_ch(["52 + 24", "52 − 24", "24 − 52"]), a="52 − 24 (subtract: 28 dirhams more)")

WARM4 = [
    _calc("7 + 8 =", "15", "Addition", "fluency"),
    _calc("72 − 38 =", "34", "Subtraction", "last week"),
    _Wm(_wq("Circle the <b>greater</b> number.") + _ch([409, 490]), "490", "Circle the greater number: 409 or 490.", "Place value", "last month"),
    _Wm(_big("5 × 4 = {B}"), "20", "5 × 4 = ___", "Multiply", "last term"),
]
BMT = lambda w, ps: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": ps}
NLJ = lambda a, *j: {"k": "numberline", "from": min([a] + [x for jj in j for x in jj[:2]]) - 5, "to": max([a] + [x for jj in j for x in jj[:2]]) + 5, "open": True, "jumps": [list(x) for x in j]}
_up(L, {
    "prereq": [dict(intro="In this problem we decide: add or subtract.", tools=[BMT(10, [6, 4])]),
               dict(intro="In this problem we decide for a difference.", tools=[{"k": "barmodel", "mode": "compare", "a": 9, "b": 5}]),
               dict(intro="In this problem we find a missing part.", tools=[NLJ(52, (52, 60, "+8"))])],
    "ido": [dict(intro="In this problem Ron scores points 2 times.", tools=[BMT(95, [67, 28]), NLJ(67, (67, 97, "+30"), (97, 95, "−2"))]),
            dict(intro="In this problem a baker sells cookies.", tools=[BMT(64, [26, 38]), NLJ(64, (64, 44, "−20"), (44, 38, "−6"))])],
    "wedo": [dict(intro="In this problem Filip has more than Nijah.", steps=["Filip's bar is longer: 56.", "Nijah's bar is shorter by 18.", "56 − 18 = 38 dirhams."],
                  tools=[{"k": "barmodel", "mode": "compare", "a": 56, "b": 38}]),
             dict(intro="In this problem we decide for 3 stories.", steps=["Altogether: add.", "Left: subtract.", "Difference: subtract."]),
             dict(intro="In this problem 3 factories pack boxes.", steps=["3 parts: add.", "Tens: 30 + 20 + 10 = 60.", "Ones: 7 + 8 + 6 = 21.", "60 + 21 = 81."], tools=[BMT(81, [37, 28, 16])]),
             dict(intro="In this problem we add 29 a quick way.", steps=["29 is nearly 30.", "62 + 30 = 92.", "Take 1 back: 91."], tools=[NLJ(62, (62, 92, "+30"), (92, 91, "−1"))])],
    "youdo": [dict(intro="In this problem Mo scores points 2 times.", tools=[BMT(77, [45, 32])]),
              dict(intro="In this problem some cookies are eaten.", tools=[BMT(80, [35, 45])]),
              dict(intro="In this problem we choose the number sentence.", tools=[{"k": "barmodel", "mode": "compare", "a": 52, "b": 24}]),
              dict(intro="In this problem Car B goes further.", tools=[{"k": "barmodel", "mode": "compare", "a": 45, "b": 71}]),
              dict(intro="In this problem Mia spends some money.", tools=[BMT(92, [39, 53]), {"k": "coins", "coins": [50, 25, 10, 5, 1, 1], "grade": "G2"}]),
              dict(intro="In this problem we add 19 a quick way.", tools=[NLJ(58, (58, 78, "+20"), (78, 77, "−1"))]),
              dict(intro="In this problem Tommy adds, then subtracts.", tools=[NLJ(24, (24, 74, "+50"), (74, 59, "−15"))]),
              dict(intro="In this problem there are 3 colors of marbles.", tools=[BMT(77, [31, 46])])],
    "exit": [dict(intro="In this problem a machine packs boxes.", steps=["Parts known: add.", "46 + 37 = 83."]),
             dict(intro="In this problem we subtract 19 a quick way.", steps=["65 − 20 = 45.", "Add 1 back: 46."])],
}, WARM4, "In this lesson we will decide: add or subtract? Then we choose a quick way to work it out.",
   "Make a ten: 7 + 3 + 5; use base 10 for 72 − 38; build both numbers with base 10; count in 5s 4 times.",
   learn=dict(intro="In this part we learn 3 words: altogether, left or difference, efficient.",
              point="The bar model shows what we know. Parts known: put them together (add). Whole known: take a part away (subtract)."))
_k = dict(L["youdo"][2]["guide"].kw)
_k.update(point="“How much more” compares 2 amounts: the difference. We take the smaller from the bigger, so subtract: 52 − 24.",
          steps=["Read: how much MORE does Sara have?", "Draw 2 bars: Sara 52, Ben 24.", "The difference: subtract.", "Circle 52 − 24."],
          tell="“How much more? Find the difference. The bigger number goes first.”",
          ell="Frame: “I need to subtract because ___.” Point to “more” and the 2 bars.",
          tier2="Draw the 2 bars, or line up 2 cube towers and count the extra cubes.",
          watch="Circling 52 + 24 (“more” means add). Response: “Is the answer bigger than 52 or smaller?”")
L["youdo"][2]["guide"] = _gd(**_k)
