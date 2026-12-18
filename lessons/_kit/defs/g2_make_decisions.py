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
        dict(q=f'Circle add or subtract. “How many altogether?”<p class="frame">{pick("add", "subtract")}</p>', a="add", slide="How many altogether? Add or subtract?"),
        dict(q=f'Circle add or subtract. “What is the difference?”<p class="frame">{pick("add", "subtract")}</p>', a="subtract", slide="What is the difference? Add or subtract?"),
        dict(q=f'<p class="big">52 + {SBOX} = 60</p>', a="8", slide="52 + ___ = 60"),
    ],
    intro=dict(
        vocab=[("whole", "all of it"), ("part", "a piece of the whole"), ("efficient", "quick, with few steps")],
        svg=bm("?", [45, 32], W=300),
        rule="Read, Circle, Draw, Write, Solve.<br>? on the whole: add.<br>? on a part: subtract.<br>Then pick a quick way.",
        stem="___ is a part and ___ is a part, so I need to add.",
    ),
    ido=[
        dict(prompt="Rashid scores 67 points, then 28 points. Find Rashid's total score.", svg=bm("?", [67, 28], W=340),
             work=OP() + eqn("67 {S} 28 = {B}"), a="Add: 67 + 28 = 95",
             notes="ASK: 'Do we know the whole or the parts?' (the parts). SAY: '67 is a part and 28 is a part, so I need to add.' Quick way: 67 + 30 = 97, then take back 2: 95."),
        dict(prompt="A baker has 64 cookies. The baker sells 26. Find how many are left.", svg=bm(64, [26, "?"], W=340),
             work=OP() + eqn("64 {S} 26 = {B}"), a="Subtract: 64 − 26 = 38",
             notes="ASK: 'Where is the whole?' (64, on top). SAY: '64 is the whole and 26 is a part, so I need to subtract.' Count back 20 to 44, then 6 to 38."),
    ],
    wedo=[
        dict(prompt="Faisal has 56 riyals. Faisal has 18 riyals more than Nouf. Find how much Nouf has.", svg=cmp("Nouf", "?", "Faisal", 56, diff=18, wa=38, wb=56),
             work=OP() + eqn("56 {S} 18 = {B}"), a="Subtract: 56 − 18 = 38 riyals",
             notes="Draw Faisal's longer bar. ASK: 'Who has more?' (Faisal.) 'So Nouf's bar is shorter by 18.' SAY: '56 is the whole and 18 is a part, so I subtract.' Quick way: −20 then +2."),
        dict(wide=True, prompt="Circle + (add) or − (subtract).", svg="",
             work=frame("A. 34 red, 25 blue. How many altogether?") + frame("B. I had 50 riyals. I spent 20 riyals. How much is left?")
             + frame("C. What is the difference between 72 and 43?") + frame("A " + pick("+", "−") + " &nbsp; B " + pick("+", "−")) + frame("C " + pick("+", "−")),
             a="add · subtract · subtract",
             notes="For each one ASK: 'Do we know the whole?' Partners draw a bar and point to the ?. No calculating, just decide."),
        dict(prompt="Factory A packs 37 boxes. B packs 28. C packs 16. Find how many altogether.", svg=bm("?", [37, 28, 16], W=360),
             work=OP() + eqn("37 {S} 28 {S} 16 = {B}"), a="Add: 81",
             notes="SAY: 'Three parts, so add.' Quick way: tens first, 30 + 20 + 10 = 60; ones 7 + 8 + 6 = 21; 60 + 21 = 81."),
        dict(prompt="62 + 29. Use a quick way: + 30, then − 1.", svg=chain([62, None, None], ["+30", "−1"]),
             work=eqn("62 + 29 = {B}"), a="62 → 92 → 91. 62 + 29 = 91",
             notes="MODEL first: 29 is nearly 30. ASK: 'What is 29 close to?' (30.) Add 30: 92. We added 1 too many: take 1 away: 91."),
    ],
    youdo=[
        dict(stars=1, prompt="Mo scores 45 points, then 32 points. Find Mo's total.", svg=bm("?", [45, 32], W=300),
             work=OP() + eqn("45 {S} 32 = {B}"), a="Add: 77"),
        dict(stars=1, prompt="There are 80 cookies. 35 are eaten. Find how many are left.", svg=bm(80, [35, "?"], W=300),
             work=OP() + eqn("80 {S} 35 = {B}"), a="Subtract: 45"),
        dict(stars=1, prompt="Circle + (add) or − (subtract).", svg="",
             work=frame("A. 26 red cups and 41 blue cups. How many cups in total? " + pick("+", "−"))
             + frame("B. 70 dates. 30 are eaten. How many dates are there now? " + pick("+", "−"))
             + frame("C. Sara has 52 riyals. Bilal has 24 riyals. How much more does Sara have? " + pick("+", "−")), a="A add · B subtract · C subtract"),
        dict(stars=2, prompt="Car A goes 45 miles. Car B goes 26 miles further than Car A. Find how far Car B goes.", svg=cmp("Car A", 45, "Car B", "?", diff=26, wa=45, wb=71),
             work=OP() + eqn("45 {S} 26 = {B} miles"), a="Add: 45 + 26 = 71 miles"),
        dict(stars=2, prompt="Maha has 92 dirhams. Maha spends 39 dirhams. Find how much is left.", svg=bm(92, [39, "?"], W=300),
             work=OP() + eqn("92 {S} 39 = {B} dirhams"), a="Subtract: 53 dirhams (92 − 40 = 52, + 1 = 53)"),
        dict(stars=2, prompt="58 + 19. Use a quick way.", svg="",
             work=eqn("58 + 20 = {B}") + eqn("{B} − 1 = {B}"), a="78 · 78 − 1 = 77"),
        dict(stars=3, prompt="Tamim starts with 24. Add 50. Then subtract 15. Find the number Tamim ends with.", svg="",
             work=eqn("24 + 50 = {B}") + eqn("{B} − 15 = {B}"), a="74 · 74 − 15 = 59"),
        dict(stars=3, prompt="There are 31 green and 46 blue marbles. There are 20 fewer yellow marbles than green and blue together. Find how many yellow marbles.", svg="",
             work=eqn("31 + 46 = {B}") + eqn("{B} − 20 = {B}"), a="77 · 77 − 20 = 57 yellow"),
    ],
    exit=[
        dict(wide=True, prompt="A machine packs 46 boxes, then 37 more. Complete the bar. Then complete the number sentence.",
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
    "Check": """<h4>Prerequisite check</h4><ul><li>? on the whole of a bar: add.</li><li>? on a part or the gap: subtract.</li><li>A missing part: 52 + ___ = 60.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot add and subtract 2-digit numbers accurately, stop. Run the instructional assistant pre-teach (25 + 17; difference of 72 and 43) first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>whole</b> = all of it</li><li><b>part</b> = a piece of the whole</li><li><b>efficient</b> = quick, few steps</li></ul>
<h4>Teacher words</h4><ul><li>“Do you know the whole? Which parts do you know?”</li><li>“Which operation? How do you know?”</li><li>“Is there a quicker way?”</li></ul>
<h4>Routine</h4><p>Read, Circle, Draw, Write, Solve. Name the bar: Put together, Take away or Compare. Choose a quick method, then check. End with “Why? Point to ...”.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read the problem; find the numbers and the question.</li><li>Draw the bar: whole or parts?</li><li>Choose + or −.</li><li>Choose a quick method.</li><li>Solve and check.</li></ol>
<h4>Watch for</h4><ul><li><b>Wrong operation:</b> “Draw the bar. Do you know the whole or the parts?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points on the bar to the whole or the gap; B says the operation and why.</p>
<h4>Watch for</h4><ul><li><b>Adds because of the word “more” (Faisal and Nouf):</b> “Who has more? Is the answer the bigger or smaller bar?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and number lines out.</p>
<h4>Skip if overloaded</h4><p>Protect: choose the operation from a bar and solve one step. Leave the ★★★ two-step problems until one-step decisions are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>46 + 37 = 83 with a bar. Shows: chooses the operation from the bar.</li><li>65 − 19: −20 then +1 = 46. Shows: an efficient method.</li></ul>
<h4>Show call</h4><p>Show one bar with the whole known and one with the parts known. “Add or subtract? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ is a part and ___ is a part, so I need to add.” “___ is the whole and ___ is a part, so I need to subtract.”</p><h4>Support</h4><p>Bar model strips, base 10 and number lines.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have a paper circle cut into quarters, a ruler and a box on the table.")
L["learn_guide"] = _gd(point="The bar shows the operation: whole known, subtract; parts known, add.",
                       ell="Pre-teach: whole, part, efficient. Show the bar picture first, then say the word.",
                       student="“___ is a part and ___ is a part, so I need to add.” Choral, partner, alone.",
                       tier2="Keep a decision card on the desk: Bar it. Add or subtract? Quick way?")
for p, g in zip(L["prereq"], [
    _gd(point="Put together: the ? is the whole, so add.", say="“Where is the ? on the bar?”",
        ell="Gesture: two hands come together for “altogether”.",
        tier2="Push two piles of counters together.",
        watch="Circling subtract. Response: “Point to the ?. Is it the whole?”"),
    _gd(point="Compare: the ? is the gap, so subtract.", say="“How far apart are they?”",
        ell="Gesture: two hands apart for “difference”.",
        tier2="Two towers of cubes: how many more in the tall one?",
        watch="Circling add. Response: “Difference: compare, take away.”"),
    _gd(point="Find a missing part to the next ten.", say="“52 and what make 60?”",
        ell="Frame: “52 and ___ make 60.”",
        tier2="Count on from 52 on a number line.",
        watch="Writing 18 (from 2 + 8 = 10 confusion). Response: “Count on: 53, 54 … 60.”",
        stuck="Gate: if calculations are not accurate, run the instructional assistant pre-teach first."),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Parts known: add.", say="“Do we know the whole or the parts?”",
        student="“67 is a part and 28 is a part, so I need to add.”",
        ell="Show the bar first. Point to the ? on the whole.",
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
        ell="Teach “more than” with two towers. Frame: “Nouf has ___.”",
        tier2="Two cube towers: 56 and a shorter one.",
        watch="Adding 56 + 18 because of “more”. Response: “Nouf has less. Nouf's bar is shorter.”"),
    _gd(point="Decide the operation only.", say="“Whole or part? Add or subtract?”",
        ell="Partners read each line and draw a quick bar.",
        tier2="Forced choice: hold up + or − cards.",
        watch="Choosing add for “difference”. Response: “Draw 2 bars. Point to the gap.”"),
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
        tell="“The ? is on the whole, so we add.”",
        ell="Frame: “45 is a part and 32 is a part, so I add.”",
        tier2="Base 10 for 45 + 32.",
        watch="Circling subtract. Response: “Where is the ? Top or bottom?”"),
    _gd(point="Whole known: subtract.",
        steps="1. Read. 2. 80 is the whole. 3. Circle subtract. 4. 80 − 35.",
        tell="“80 is the whole. The ? is a part.”",
        ell="Frame: “80 is the whole, so I subtract.”",
        tier2="Count back on a number line: 80, 50, 45.",
        watch="Writing 115. Response: “Can the part be bigger than 80?”"),
    _gd(point="The bar tells the operation, not one word.",
        steps=["Read each story two times.", "Draw a quick bar.", "Find the ? on the bar.", "Circle + or −.", "Why? Point to the ? on each bar."],
        tell="“Draw the bar. Where is the ?”",
        ell="Pre-teach “in total” and “how much more” with a bar picture. Point to the ? before circling.",
        tier2="Give + and − cards to hold up; read each line aloud.",
        watch="Circling + for C because of “more”. Response: “Draw 2 bars. The ? is the gap.”"),
    _gd(point="Further than: the longer bar. Add.",
        steps="1. Car A is 45. 2. Car B is 26 more. 3. Add.",
        tell="“Car B goes further: its bar is longer.”",
        ell="Teach “further” = longer way. Frame: “Car B goes ___ miles.”",
        tier2="Draw Car B's bar as Car A's bar plus a piece.",
        watch="Subtracting 45 − 26. Response: “Is Car B's bar longer or shorter?”"),
    _gd(point="Take away: subtract. Quick way: − 40 + 1.",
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
        tell="“Yellow's bar is 20 shorter.”",
        ell="Teach “fewer” = less. Frame: “There are ___ yellow.”",
        tier2="Draw 2 bars: green and blue together, yellow shorter by 20.",
        watch="Stopping at 77. Response: “That is green and blue. What about yellow?”",
        reveals="Finds the first step of a multi-step problem."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Put together: parts known, add.",
        ell="Read aloud. Point to the ? on the bar.",
        tier2="Give the bar with the parts already labeled.",
        watch="Subtracting. Response: “Is the ? the whole?”",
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
L["wedo"][2].update(multistep=False)   # one operation (3 parts, add): no work grid, so it fits on the sheet
L["youdo"][5].update(multistep=False)
L["exit"][1].update(multistep=False)
# test format (Tim, 24 Nov): 3-option multiple choice
L["youdo"][2].update(prompt="Sara has 52 dirhams. Bilal has 24 dirhams. Circle the number sentence for how much more Sara has.",
                     work=_ch(["52 + 24", "52 − 24", "24 − 52"]), a="52 − 24 (subtract: 28 dirhams more)")

WARM4 = [
    _calc("7 + 8 =", "15", "Addition", "fluency"),
    _Wm(_big("Half of 18 = {B}"), "9", "Half of 18 = ___", "Halves", "last week"),
    _Wm(_wq("Circle the <b>greater</b> number.") + _ch([409, 490]), "490", "Circle the greater number: 409 or 490.", "Place value", "last month"),
    _Wm(_big("5 × 4 = {B}"), "20", "5 × 4 = ___", "Multiply", "last term"),
]
CMPB = lambda la, a, lb, b, d="?": {"k": "barmodel", "mode": "compare", "bars": [{"label": la, "value": a}, {"label": lb, "value": b}], "diff": d}
BMT = lambda w, ps: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": ps}
NLJ = lambda a, *j: {"k": "numberline", "from": min([a] + [x for jj in j for x in jj[:2]]) - 5, "to": max([a] + [x for jj in j for x in jj[:2]]) + 5, "open": True, "jumps": [list(x) for x in j]}
_up(L, {
    "prereq": [dict(intro="In this problem we decide: add or subtract.", tools=[BMT(10, [6, 4])]),
               dict(intro="In this problem we decide for a difference.", tools=[CMPB("tall tower", 9, "short tower", 5)]),
               dict(intro="In this problem we find a missing part.", tools=[NLJ(52, (52, 60, "+8"))])],
    "ido": [dict(intro="In this problem Rashid scores points 2 times.", tools=[BMT(95, [67, 28]), NLJ(67, (67, 97, "+30"), (97, 95, "−2"))]),
            dict(intro="In this problem a baker sells cookies.", tools=[BMT(64, [26, 38]), NLJ(64, (64, 44, "−20"), (44, 38, "−6"))])],
    "wedo": [dict(intro="In this problem Faisal has more than Nouf.", steps=["Faisal's bar is longer: 56.", "Nouf's bar is shorter by 18.", "56 − 18 = 38 riyals."],
                  tools=[CMPB("Faisal", 56, "Nouf", "?", 18)]),
             dict(intro="In this problem we decide for 3 stories.", steps=["Draw a bar for each story.", "Find the ? on each bar.", "? on the whole: circle +.", "? on a part: circle −.", "Why? Point to the ? on each bar."]),
             dict(intro="In this problem 3 factories pack boxes.", steps=["3 parts: add.", "Tens: 30 + 20 + 10 = 60.", "Ones: 7 + 8 + 6 = 21.", "60 + 21 = 81."], tools=[BMT(81, [37, 28, 16])]),
             dict(intro="In this problem we add 29 a quick way.", steps=["29 is nearly 30.", "62 + 30 = 92.", "Take 1 back: 91."], tools=[NLJ(62, (62, 92, "+30"), (92, 91, "−1"))])],
    "youdo": [dict(intro="In this problem Mo scores points 2 times.", tools=[BMT(77, [45, 32])]),
              dict(intro="In this problem some cookies are eaten.", tools=[BMT(80, [35, 45])]),
              dict(intro="In this problem we choose the number sentence.", tools=[CMPB("Sara", 52, "Bilal", 24)]),
              dict(intro="In this problem Car B goes further.", tools=[CMPB("Car A", 45, "Car B", "?", 26)]),
              dict(intro="In this problem Maha spends some money.", tools=[BMT(92, [39, 53]), {"k": "coins", "coins": [50, 25, 10, 5, 1, 1], "grade": "Grade 2"}]),
              dict(intro="In this problem we add 19 a quick way.", tools=[NLJ(58, (58, 78, "+20"), (78, 77, "−1"))]),
              dict(intro="In this problem Tamim adds, then subtracts.", tools=[NLJ(24, (24, 74, "+50"), (74, 59, "−15"))]),
              dict(intro="In this problem there are 3 colors of marbles.", tools=[BMT(77, [31, 46])])],
    "exit": [dict(intro="In this problem a machine packs boxes.", steps=["Parts known: add.", "46 + 37 = 83."]),
             dict(intro="In this problem we subtract 19 a quick way.", steps=["65 − 20 = 45.", "Add 1 back: 46."])],
}, WARM4, "In this lesson we will decide: add or subtract? Then we choose a quick way to work it out.",
   "Make a ten: 7 + 3 + 5; share 18 counters onto 2 plates; build both numbers with base 10; count in 5s 4 times.",
   learn=dict(intro="In this part we learn 3 words: whole, part, efficient.",
              point="The bar model shows what we know. Parts known: put them together (add). Whole known: take a part away (subtract)."))
_k = dict(L["youdo"][2]["guide"].kw)
_k.update(point="“How much more” compares 2 amounts: the difference. We take the smaller from the bigger, so subtract: 52 − 24.",
          steps=["Read it two times.", "Circle 52 and 24.", "Draw a Compare bar.", "Find the ?: the gap.", "Circle 52 − 24.", "Why? Point to the gap."],
          tell="“Draw 2 bars. The ? is the gap. The bigger number goes first.”",
          ell="Frame: “I need to subtract because ___.” Point to the gap on the 2 bars.",

          tier2="Draw the 2 bars, or line up 2 cube towers and count the extra cubes.",
          watch="Circling 52 + 24 (“more” means add). Response: “Is the answer bigger than 52 or smaller?”")
L["youdo"][2]["guide"] = _gd(**_k)

# ---------- 26 Nov: Visual / concrete support card on every problem; warm-up wording and tools ----------
from lessons import _gd as _gdl
def _sup(p, concrete, visual, say, tools, ideas=None):
    s = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: s["ideas"] = ideas
    p["guide"] = str(p.get("guide", "")) + _gdl(support=s)
ADD = lambda a, b: [f"Build {a} and {b} with rods and cubes.", "Push the 2 parts together: that is the whole.", "Count the rods, then the cubes."]
SUB = lambda a, b: [f"Build {a} (the whole) with rods and cubes.", f"Take away {b}.", "Count what is left."]
for p, s in zip(L["prereq"] + L["ido"] + L["wedo"] + L["youdo"] + L["exit"], [
    (["Make 2 piles of counters: 6 and 4.", "Push them together: the whole.", "The ? is the whole: add."], ["Draw a bar: parts 6 and 4, whole ?."], "“The ? is the whole. We add.”", [BMT("?", [6, 4])]),
    (["Build towers of 9 and 5 cubes.", "Stand them side by side.", "The extra cubes are the difference: take away."], ["Draw 2 bars, 9 and 5.", "Mark the gap: that is the difference."], "“The difference is how far apart. We subtract.”", [CMPB("tall tower", 9, "short tower", 5)]),
    (["Put 52 on a bead string or with rods and cubes.", "Add cubes one at a time to 60: count them.", "8 cubes."], ["Number line 50 to 60.", "Jump from 52 to 60: 8."], "“52 and 8 make 60.”", [NLJ(52, (52, 60, "+8")), {"k": "tenframe", "count": 2}]),
    (ADD(67, 28), ["Draw the bar: ? on top, 67 and 28 below.", "Number line: 67 + 30 = 97, back 2 = 95."], "“Parts known: add. 28 is nearly 30.”", [BMT("?", [67, 28]), NLJ(67, (67, 97, "+30"), (97, 95, "−2"))]),
    (SUB(64, 26), ["Draw the bar: 64 on top, 26 and ? below.", "Count back 20 to 44, then 6 to 38."], "“Whole known: subtract.”", [BMT(64, [26, "?"]), NLJ(64, (64, 44, "−20"), (44, 38, "−6"))]),
    (["Build Faisal's 56 dh with 10 dh and 1 dh coins.", "Take away 18 dh: Nouf has 18 less.", "Count what is left: 38 dh."], ["Draw 2 bars: Faisal 56, Nouf shorter by 18.", "56 − 20 = 36, + 2 = 38."], "“Faisal has more, so Nouf's bar is shorter. Subtract.”", [CMPB("Faisal", 56, "Nouf", "?", 18), {"k": "coins", "coins": [10, 10, 10, 10, 10, 5, 1], "grade": "Grade 2"}]),
    (["Act out each story with counters.", "A: push 2 piles together.", "B and C: take away or compare 2 piles."], ["Draw a bar for each story.", "Mark the ?: whole or part."], "“Whole unknown: add. Part unknown: subtract.”", [BMT("?", [34, 25]), BMT(50, [20, "?"]), CMPB("72", 72, "43", 43)]),
    (ADD(37, 28) + ["Then add 16 more."], ["Draw a bar: ? on top, 37, 28 and 16 below.", "Tens: 60. Ones: 7 + 8 + 6 = 21. 60 + 21 = 81."], "“3 parts make the whole: add.”", [BMT("?", [37, 28, 16])]),
    (["Build 62.", "Add 3 rods (30): 92.", "Take 1 cube away: 91."], ["Number line from 62.", "Jump +30 to 92, back 1 to 91."], "“29 is 1 less than 30.”", [NLJ(62, (62, 92, "+30"), (92, 91, "−1"))]),
    (ADD(45, 32), ["Draw the bar: ? on top, 45 and 32 below.", "Tens 70, ones 7: 77."], "“Parts known: add.”", [BMT("?", [45, 32])]),
    (SUB(80, 35), ["Draw the bar: 80 on top, 35 and ?.", "Count back 30 to 50, then 5 to 45."], "“80 is the whole. Find the part left.”", [BMT(80, [35, "?"]), NLJ(80, (80, 50, "−30"), (50, 45, "−5"))]),
    (["Build towers: Sara 52, Bilal 24 (rods and cubes).", "Line them up. Count Sara's extra: 28."], ["Draw 2 bars: Sara 52, Bilal 24.", "The gap is the difference: 52 − 24."], "“How much more: find the difference. Subtract.”", [CMPB("Sara", 52, "Bilal", 24)]),
    (["Lay a 45 cm string for Car A.", "Add 26 cm more for Car B.", "Measure Car B: 71."], ["Draw Car A 45 and a longer Car B bar.", "Car B = 45 + 26 = 71."], "“Car B's bar is longer: add.”", [CMPB("Car A", 45, "Car B", "?", 26), NLJ(45, (45, 65, "+20"), (65, 71, "+6"))]),
    (["Show 92 dh with 10 dh and 1 dh coins.", "Pay 40 dh, get 1 dh back.", "Count what is left: 53 dh."], ["Draw the bar: 92 on top, 39 and ?.", "92 − 40 = 52, + 1 = 53."], "“92 is the whole. Find the part left.”", [BMT(92, [39, "?"]), NLJ(92, (92, 52, "−40"), (52, 53, "+1"))]),
    (["Build 58.", "Add 2 rods: 78.", "Take 1 cube away: 77."], ["Number line from 58.", "Jump +20 to 78, back 1 to 77."], "“19 is 1 less than 20.”", [NLJ(58, (58, 78, "+20"), (78, 77, "−1"))]),
    (["Build 24.", "Add 5 rods: 74.", "Take away 15: 59."], ["Number line from 24.", "Jump +50 to 74, then −15 to 59."], "“Do the steps in order.”", [NLJ(24, (24, 74, "+50"), (74, 59, "−15"))]),
    (["Make towers: green 31 and blue 46. Join them: 77.", "Build a yellow tower 20 shorter: 57."], ["Draw a bar: green and blue together 77.", "Draw yellow 20 shorter: 77 − 20 = 57."], "“Yellow's bar is 20 shorter.”", [BMT("?", [31, 46]), CMPB("green and blue", 77, "yellow", "?", 20)]),
    (ADD(46, 37), ["Draw the bar: ? on top, 46 and 37.", "40 + 30 = 70, 6 + 7 = 13: 83."], "“The ? is the whole: add.”"
, [BMT("?", [46, 37])]),
    (["Build 65.", "Take away 2 rods: 45.", "Give back 1 cube: 46."], ["Number line from 65.", "Jump −20 to 45, then +1 to 46."], "“We took 1 too many, so give 1 back.”", [NLJ(65, (65, 45, "−20"), (45, 46, "+1"))]),
]):
    _sup(p, *s)

L["warm4_guides"] = [
    _gdl(intro="In this box we find 7 + 8.", steps=["Make 10: 7 + 3 = 10.", "5 more: 15.", "Write 15."],
         point="Split 8 into 3 and 5 so 7 makes 10 first: 10 and 5 is 15.", ell="Frame: “7 + 8 = ___.”",
         tier2="Use 2 ten frames.", watch="Writing 14. Response: “Make 10 first, then count on.”",
         tools=[{"k": "tenframe", "count": 7, "count2": 8}],
         support=dict(concrete=["Put 7 and 8 counters on 2 ten frames.", "Move 3 to fill the first frame: 10 and 5."], visual=["Number line 0 to 20.", "Jump 3 from 7 to 10, then 5 to 15."],
                      say="“7 and 3 make 10. 10 and 5 is 15.”", tools=[{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[7, 10, "+3"], [10, 15, "+5"]]}])),
    _gdl(intro="In this box we find half of 18.", steps=["Share 18 into 2 equal groups.", "Count one group: 9.", "Write 9."],
         point="Half means 2 equal parts. 9 + 9 = 18, so half of 18 is 9.", ell="Frame: “Half of 18 is ___.”",
         tier2="Share 18 counters onto 2 plates.", watch="Writing 36 (doubles). Response: “Half is smaller. Share into 2.”",
         tools=[{"k": "equalgroups", "groups": 2, "each": 9, "total": 18}],
         support=dict(concrete=["Share 18 counters onto 2 plates, one at a time.", "Count one plate: 9."], visual=["Draw a bar of 18 in 2 equal parts.", "Each part is 9."],
                      say="“9 and 9 make 18.”", tools=[{"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": "?", "answer": 9}])),
    _gdl(intro="In this box we circle the greater number.", steps=["Hundreds: 4 and 4, the same.", "Tens: 0 and 9. 9 is more.", "Circle 490."],
         point="Compare from the biggest place: the hundreds match, so the tens decide. 9 tens is more than 0 tens.", ell="Frame: “490 is greater than 409.”",
         tier2="Build both numbers on a place value chart.", watch="Circling 409 because 9 ones. Response: “Start with the hundreds, then the tens.”",
         tools=[{"k": "compare", "a": 409, "b": 490, "towers": False}, {"k": "pvchart", "digits": 490}],
         support=dict(concrete=["Build 409 and 490 with flats, rods and cubes.", "Same flats. 490 has 9 rods, 409 has none."], visual=["Number line 400 to 500.", "Mark 409 and 490. 490 is further along."],
                      say="“The tens decide: 490 is greater.”", tools=[{"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": "all", "marks": [409, 490]}])),
    _gdl(intro="In this box we find 5 × 4.", steps=["5 groups of 4.", "Count in 4s or 5s: 20.", "Write 20."],
         point="5 × 4 is 5 groups of 4, the same as 4 groups of 5: 5, 10, 15, 20.", ell="Frame: “5 groups of 4 is ___.”",
         tier2="Use 4 hands of 5 fingers.", watch="Writing 9 (adds). Response: “5 groups of 4. Count them.”",
         tools=[{"k": "array", "rows": 4, "cols": 5, "showTotal": True}],
         support=dict(concrete=["Make 5 cups of 4 counters.", "Count all: 20."], visual=["Draw a 4 by 5 array.", "Count in 5s: 20."],
                      say="“5 fours is 20.”", tools=[{"k": "equalgroups", "groups": 5, "each": 4, "total": 20}])),
]

# every problem gets a Tools row: problems without one take the pre-loaded tools of their support card
import re as _re
for _k in ("prereq", "ido", "wedo", "youdo", "exit"):
    for _p in L[_k]:
        _g = str(_p.get("guide", ""))
        if "data-tools" not in _g.split("<details")[0]:
            _m = _re.search(r'<details class="gsupport"><summary>[^<]*</summary><div class="gtools" data-tools="([^"]*)"', _g)
            if _m: _p["guide"] = f'<div class="gtools" data-tools="{_m.group(1)}"></div>' + _g

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The bar model first, then the bar builder, then the number line.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 7, "count2": 8}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[7, 10, "+3"], [10, 15, "+5"]]}, {"k": "partwhole", "whole": "?", "parts": [7, 8], "answer": 15}],
        [{"k": "equalgroups", "groups": 2, "each": 9, "total": 18}, {"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": "?", "answer": 9}, {"k": "array", "rows": 2, "cols": 9}],
        [{"k": "compare", "a": 409, "b": 490, "towers": False}, {"k": "pvchart", "digits": 490}, {"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": "all", "marks": [409, 490]}],
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 5, "each": 4, "total": 20}, {"k": "grid", "cols": 5, "rows": 4}],
    ],
    "prereq": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [6, 4]}, {"k": "barbuilder", "story": "How many altogether? Add or subtract?", "target": {"mode": "partwhole", "whole": 10, "parts": [6, 4]}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "tall tower", "value": 9}, {"label": "short tower", "value": 5}], "diff": "?"}, {"k": "barbuilder", "story": "What is the difference? Add or subtract?", "target": {"mode": "compare", "bars": [{"label": "tall tower", "value": 9}, {"label": "short tower", "value": 5}], "diff": "?"}}],
        [{"k": "numberline", "from": 47, "to": 65, "open": True, "jumps": [[52, 60, "+8"]]}, {"k": "tenframe", "count": 2}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 95, "parts": [67, 28]}, {"k": "barbuilder", "story": "Rashid scores 67 points, then 28 points. Find Rashid's total score.", "target": {"mode": "partwhole", "whole": 95, "parts": [67, 28]}}, {"k": "numberline", "from": 62, "to": 102, "open": True, "jumps": [[67, 97, "+30"], [97, 95, "−2"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 64, "parts": [26, 38]}, {"k": "barbuilder", "story": "A baker has 64 cookies. The baker sells 26. Find how many are left.", "target": {"mode": "partwhole", "whole": 64, "parts": [26, 38]}}, {"k": "numberline", "from": 33, "to": 69, "open": True, "jumps": [[64, 44, "−20"], [44, 38, "−6"]]}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Faisal", "value": 56}, {"label": "Nouf", "value": "?"}], "diff": 18}, {"k": "barbuilder", "story": "Faisal has 56 riyals. Faisal has 18 riyals more than Nouf. Find how much Nouf has.", "target": {"mode": "compare", "bars": [{"label": "Faisal", "value": 56}, {"label": "Nouf", "value": "?"}], "diff": 18}}, {"k": "numberline", "from": 10, "to": 56, "step": 1, "labels": [10, 20, 30, 40, 50, 55, 56], "jumps": [[10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 55, "+5"], [55, 56, "+1"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [34, 25]}, {"k": "barbuilder", "story": "Circle + (add) or − (subtract).", "target": {"mode": "partwhole", "whole": "?", "parts": [34, 25]}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 81, "parts": [37, 28, 16]}, {"k": "barbuilder", "story": "Factory A packs 37 boxes. B packs 28. C packs 16. Find how many altogether.", "target": {"mode": "partwhole", "whole": 81, "parts": [37, 28, 16]}}],
        [{"k": "numberline", "from": 57, "to": 97, "open": True, "jumps": [[62, 92, "+30"], [92, 91, "−1"]]}, {"k": "pvchart", "digits": 62}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "partwhole", "whole": 77, "parts": [45, 32]}, {"k": "barbuilder", "story": "Mo scores 45 points, then 32 points. Find Mo's total.", "target": {"mode": "partwhole", "whole": 77, "parts": [45, 32]}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 80, "parts": [35, 45]}, {"k": "barbuilder", "story": "There are 80 cookies. 35 are eaten. Find how many are left.", "target": {"mode": "partwhole", "whole": 80, "parts": [35, 45]}}, {"k": "numberline", "from": 40, "to": 85, "open": True, "jumps": [[80, 50, "−30"], [50, 45, "−5"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Sara", "value": 52}, {"label": "Bilal", "value": 24}], "diff": "?"}, {"k": "barbuilder", "story": "Sara has 52 riyals. Bilal has 24 riyals. Circle the number sentence for how much more Sara has.", "target": {"mode": "compare", "bars": [{"label": "Sara", "value": 52}, {"label": "Bilal", "value": 24}], "diff": "?"}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Car A", "value": 45}, {"label": "Car B", "value": "?"}], "diff": 26}, {"k": "barbuilder", "story": "Car A goes 45 miles. Car B goes 26 miles further than Car A. Find how far Car B goes.", "target": {"mode": "compare", "bars": [{"label": "Car A", "value": 45}, {"label": "Car B", "value": "?"}], "diff": 26}}, {"k": "numberline", "from": 40, "to": 76, "open": True, "jumps": [[45, 65, "+20"], [65, 71, "+6"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 92, "parts": [39, 53]}, {"k": "barbuilder", "story": "Maha has 92 dirhams. Maha spends 39 dirhams. Find how much is left.", "target": {"mode": "partwhole", "whole": 92, "parts": [39, 53]}}, {"k": "numberline", "from": 47, "to": 97, "open": True, "jumps": [[92, 52, "−40"], [52, 53, "+1"]]}],
        [{"k": "numberline", "from": 53, "to": 83, "open": True, "jumps": [[58, 78, "+20"], [78, 77, "−1"]]}, {"k": "pvchart", "digits": 58}],
        [{"k": "numberline", "from": 19, "to": 79, "open": True, "jumps": [[24, 74, "+50"], [74, 59, "−15"]]}, {"k": "pvchart", "digits": 24}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 77, "parts": [31, 46]}, {"k": "barbuilder", "story": "There are 31 green and 46 blue marbles. There are 20 fewer yellow marbles than green and blue together. Find how many yellow marbles.", "target": {"mode": "partwhole", "whole": 77, "parts": [31, 46]}}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [46, 37]}, {"k": "barbuilder", "story": "A machine packs 46 boxes, then 37 more. Complete the bar. Then complete the number sentence.", "target": {"mode": "partwhole", "whole": "?", "parts": [46, 37]}}],
        [{"k": "numberline", "from": 40, "to": 70, "open": True, "jumps": [[65, 45, "−20"], [45, 46, "+1"]]}, {"k": "pvchart", "digits": 65}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 7, "count2": 8}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[7, 10, "+3"], [10, 15, "+5"]]}),
        ({"k": "equalgroups", "groups": 2, "each": 9, "total": 18}, {"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": "?", "answer": 9}),
        ([{"k": "base10", "a": 490, "op": "show"}, {"k": "pvchart", "digits": 490}], {"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": "all", "marks": [409, 490]}),
        ({"k": "equalgroups", "groups": 5, "each": 4, "total": 20}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}),
    ],
    "prereq": [
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 4]}, [{"k": "barbuilder", "story": "How many altogether? Add or subtract?", "target": {"mode": "partwhole", "whole": 10, "parts": [6, 4]}}, {"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [6, 4]}]),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "tall tower", "value": 9}, {"label": "short tower", "value": 5}], "diff": "?"}, [{"k": "barbuilder", "story": "What is the difference? Add or subtract?", "target": {"mode": "compare", "bars": [{"label": "tall tower", "value": 9}, {"label": "short tower", "value": 5}], "diff": "?"}}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "tall tower", "value": 9}, {"label": "short tower", "value": 5}], "diff": "?"}]),
        ({"k": "tenframe", "count": 2}, {"k": "numberline", "from": 47, "to": 65, "open": True, "jumps": [[52, 60, "+8"]]}),
    ],
    "ido": [
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [67, 28]}, {"k": "numberline", "from": 62, "to": 102, "open": True, "jumps": [[67, 97, "+30"], [97, 95, "−2"]]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 64, "parts": [26, "?"]}, {"k": "numberline", "from": 33, "to": 69, "open": True, "jumps": [[64, 44, "−20"], [44, 38, "−6"]]}),
    ],
    "wedo": [
        ({"k": "coins", "bills": [10, 10, 10, 10, 10, 5, 1], "coins": [], "grade": "Grade 2"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Faisal", "value": 56}, {"label": "Nouf", "value": "?"}], "diff": 18}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [34, 25]}, [{"k": "barbuilder", "story": "Circle + (add) or − (subtract).", "target": {"mode": "partwhole", "whole": "?", "parts": [34, 25]}}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [34, 25]}]),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [37, 28, 16]}, [{"k": "barbuilder", "story": "Factory A packs 37 boxes. B packs 28. C packs 16. Find how many altogether.", "target": {"mode": "partwhole", "whole": 81, "parts": [37, 28, 16]}}, {"k": "barmodel", "mode": "partwhole", "whole": 81, "parts": [37, 28, 16]}]),
        ({"k": "numberline", "from": 57, "to": 97, "open": True, "jumps": [[62, 92, "+30"], [92, 91, "−1"]]}, {"k": "numberline", "from": 57, "to": 97, "open": True, "jumps": [[62, 92, "+30"], [92, 91, "−1"]]}),
    ],
    "youdo": [
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [45, 32]}, [{"k": "barbuilder", "story": "Mo scores 45 points, then 32 points. Find Mo's total.", "target": {"mode": "partwhole", "whole": 77, "parts": [45, 32]}}, {"k": "barmodel", "mode": "partwhole", "whole": 77, "parts": [45, 32]}]),
        ({"k": "barmodel", "mode": "partwhole", "whole": 80, "parts": [35, "?"]}, {"k": "numberline", "from": 40, "to": 85, "open": True, "jumps": [[80, 50, "−30"], [50, 45, "−5"]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Sara", "value": 52}, {"label": "Bilal", "value": 24}], "diff": "?"}, [{"k": "barbuilder", "story": "Sara has 52 riyals. Bilal has 24 riyals. Circle the number sentence for how much more Sara has.", "target": {"mode": "compare", "bars": [{"label": "Sara", "value": 52}, {"label": "Bilal", "value": 24}], "diff": "?"}}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Sara", "value": 52}, {"label": "Bilal", "value": 24}], "diff": "?"}]),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Car A", "value": 45}, {"label": "Car B", "value": "?"}], "diff": 26}, {"k": "numberline", "from": 40, "to": 76, "open": True, "jumps": [[45, 65, "+20"], [65, 71, "+6"]]}),
        ({"k": "coins", "coins": [50, 25, 10, 5, 1, 1], "grade": "Grade 2"}, {"k": "barmodel", "mode": "partwhole", "whole": 92, "parts": [39, 53]}),
        ({"k": "numberline", "from": 53, "to": 83, "open": True, "jumps": [[58, 78, "+20"], [78, 77, "−1"]]}, {"k": "numberline", "from": 53, "to": 83, "open": True, "jumps": [[58, 78, "+20"], [78, 77, "−1"]]}),
        ({"k": "numberline", "from": 19, "to": 79, "open": True, "jumps": [[24, 74, "+50"], [74, 59, "−15"]]}, {"k": "numberline", "from": 19, "to": 79, "open": True, "jumps": [[24, 74, "+50"], [74, 59, "−15"]]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [31, 46]}, [{"k": "barbuilder", "story": "There are 31 green and 46 blue marbles. There are 20 fewer yellow marbles than green and blue together. Find how many yellow marbles.", "target": {"mode": "partwhole", "whole": 77, "parts": [31, 46]}}, {"k": "barmodel", "mode": "partwhole", "whole": 77, "parts": [31, 46]}]),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [46, 37]}, [{"k": "barbuilder", "story": "A machine packs 46 boxes, then 37 more. Complete the bar. Then complete the number sentence.", "target": {"mode": "partwhole", "whole": "?", "parts": [46, 37]}}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [46, 37]}]),
        ({"k": "numberline", "from": 40, "to": 70, "open": True, "jumps": [[65, 45, "−20"], [45, 46, "+1"]]}, {"k": "numberline", "from": 40, "to": 70, "open": True, "jumps": [[65, 45, "−20"], [45, 46, "+1"]]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 + 8 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 7, 'count2': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'equalgroups', 'groups': 2, 'each': 9, 'total': 18}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[480, 490, 500], answer=490, correct_when='Shows 490 (number cards, arrow cards or base ten): 490', tool={'k': 'compare', 'a': 409, 'b': 490, 'towers': False}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 4 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'array', 'rows': 4, 'cols': 5, 'showTotal': True}),
    ],
    "prereq": [
        dict(mode='hold_up', card='word', prompt='Show the card: Add or subtract?', choices=['Add', 'subtract'], answer='Add', correct_when='Shows Add: add', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 10, 'parts': [6, 4]}),
        dict(mode='hold_up', card='word', prompt='Show the card: Add or subtract?', choices=['Add', 'subtract'], answer='subtract', correct_when='Shows subtract: subtract', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'tall tower', 'value': 9}, {'label': 'short tower', 'value': 5}], 'diff': '?'}),
        dict(mode='hold_up', card='fingers', prompt='Show the missing number on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numberline', 'from': 47, 'to': 65, 'open': True, 'jumps': [[52, 60, '+8']]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[94, 95, 96], answer=95, correct_when='Shows 95 (the number cards): 67 + 28 = 95', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 95, 'parts': [67, 28]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[37, 38, 39], answer=38, correct_when='Shows 38 (the number cards): 64 − 26 = 38', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 64, 'parts': [26, 38]}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['28 riyals', '38 riyals', '48 riyals'], answer='38 riyals', correct_when='Points to or taps 38 riyals: 56 − 18 = 38 riyals', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Faisal', 'value': 56}, {'label': 'Nouf', 'value': '?'}], 'diff': 18}),
        dict(mode='point', prompt='Point to + (add) or − (subtract).', correct_when='Points to add · subtract · subtract', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [34, 25]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[80, 81, 82], answer=81, correct_when='Shows 81 (the number cards): 81', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 81, 'parts': [37, 28, 16]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 62 + 29 with your number cards.', choices=[90, 91, 92], answer=91, correct_when='Shows 91 (the number cards): 62 → 92 → 91. 62 + 29 = 91', tool={'k': 'numberline', 'from': 57, 'to': 97, 'open': True, 'jumps': [[62, 92, '+30'], [92, 91, '−1']]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[76, 77, 78], answer=77, correct_when='Shows 77 (the number cards): 77', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 77, 'parts': [45, 32]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 45', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 80, 'parts': [35, 45]}),
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[27, 28, 29], answer=28, correct_when='Points to or taps 28: 52 − 24 (subtract: 28 riyals more)', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Sara', 'value': 52}, {'label': 'Bilal', 'value': 24}], 'diff': '?'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[70, 71, 72], answer=71, correct_when='Shows 71 miles (the number cards): 45 + 26 = 71 miles', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Car A', 'value': 45}, {'label': 'Car B', 'value': '?'}], 'diff': 26}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['43 dirhams', '53 dirhams', '63 dirhams'], answer='53 dirhams', correct_when='Points to or taps 53 dirhams: 53 dirhams (92 − 40 = 52, + 1 = 53)', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 92, 'parts': [39, 53]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 58 + 20 with your number cards.', choices=[77, 78, 79], answer=78, correct_when='Shows 78 (the number cards): 78 · 78 − 1 = 77', tool={'k': 'numberline', 'from': 53, 'to': 83, 'open': True, 'jumps': [[58, 78, '+20'], [78, 77, '−1']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 24 + 50 with your number cards.', choices=[73, 74, 75], answer=74, correct_when='Shows 74 (the number cards): 74 · 74 − 15 = 59', tool={'k': 'numberline', 'from': 19, 'to': 79, 'open': True, 'jumps': [[24, 74, '+50'], [74, 59, '−15']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 31 + 46 with your number cards.', choices=[76, 77, 78], answer=77, correct_when='Shows 77 (the number cards): 77 · 77 − 20 = 57 yellow', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 77, 'parts': [31, 46]}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[82, 83, 84], answer=83, correct_when='Shows 83 after the steps: Bar: whole ?, parts 46 and 37. Add: 46 + 37 = 83', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [46, 37]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 65 − 20 with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 45 · 45 + 1 = 46', tool={'k': 'numberline', 'from': 40, 'to': 70, 'open': True, 'jumps': [[65, 45, '−20'], [45, 46, '+1']]}),
    ],
})

# ---------- rewrite-wordprob (Tim, 6 Dec, mockup rewrite-2): Read, Circle, Draw, Write, Solve with the schema name,
# one action per line, ending with a Why prompt answered by pointing; Learn words with a picture first ----------
import defs._wordprob as WP  # noqa: E402
_R = lambda *xs: ["Read it two times."] + list(xs)
WP.rcdws(L, {
    "youdo": [("Put together", "45 + 32 = ? · ? = 77"), ("Take away", "80 − 35 = ? · ? = 45"), None,
              ("Compare", "45 + 26 = ? · ? = 71")],
    "exit": [("Put together", "46 + 37 = ? · ? = 83")],
}, {
    ("ido", 0): dict(steps=_R("Circle 67 and 28.", "Draw a Put together bar.", "Write 67 + 28 = ?",
                              "Add 30: 67 + 30 = 97.", "Take 2 back: 97 − 2 = 95.", "Why? Point to the whole.")),
    ("ido", 1): dict(steps=_R("Circle 64 and 26.", "Draw a Take away bar.", "Write 64 − 26 = ?",
                              "Take 20: 64 − 20 = 44.", "Take 6: 44 − 6 = 38.", "Why? Point to the missing part.")),
    ("wedo", 0): dict(steps=_R("Circle 56 and 18.", "Draw a Compare bar.", "Write 56 − 18 = ?",
                               "Solve: 56 − 18 = 38.", "Check: 38 + 18 = 56.", "Why? Point to Nouf's shorter bar.")),
    ("wedo", 2): dict(steps=_R("Circle 37, 28 and 16.", "Draw a Put together bar.", "Write 37 + 28 + 16 = ?",
                               "Add the tens: 30 + 20 + 10 = 60.", "Add the ones: 7 + 8 + 6 = 21.",
                               "Solve: 60 + 21 = 81.", "Why? Point to the whole.")),
    ("youdo", 4): dict(steps=_R("Circle 92 and 39.", "Draw a Take away bar.", "Write 92 − 39 = ?",
                                "Take 40: 92 − 40 = 52.", "Add 1 back: 52 + 1 = 53.", "Why? Point to the missing part.")),
    ("youdo", 7): dict(steps=_R("Circle 31, 46 and 20.", "Draw a Put together bar.", "Solve: 46 + 31 = 77.",
                                "Draw a Compare bar: yellow 20 shorter.", "Solve: 77 − 20 = 57.", "Why? Point to the yellow bar.")),
})
WP.vpics(L)
