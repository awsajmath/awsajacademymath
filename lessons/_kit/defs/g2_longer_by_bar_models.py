"""G2 · Solve 'longer by' problems using bar models. Custom CCSS lesson #19 (2.MD.B.5).
No White Rose step. Sources: the CCSS standard (add and subtract within 100 to solve word problems with lengths in the
same unit, using drawings such as drawings of rulers and equations with a symbol for the unknown), its EE M.EE.2.MD.5
("Increase or decrease length by adding or subtracting unit(s)."), MW4K "Length · 03 Measuring and Comparing Lengths"
(ideas only, redrawn). Pictures: comparison bars (two bars, the dashed gap is the difference, red ? = the unknown) and
two objects over one ruler."""
from lessons import BOX, SBOX, choices, _gd
from defs._cc_b2 import (cmpb as cmp, bm, measure_set, frame, vis, pick, finish, sheet_guide, warm_guide)

PM = pick("+", "−")
OP = lambda a, b, u: f'<p class="big">{a} {PM} {b} = ?</p>' + frame(f'? = {BOX} {"in" if u == "inches" else u}')   # circle + or −
EQ = lambda e, u: f'<p class="big">{e}</p>' + frame(f'? = {BOX} {"in" if u == "inches" else u}')
BAR = lambda a, b, d=None, u="": {"k": "barmodel", "mode": "compare", "bars": [{"label": a[0], "value": a[1]}, {"label": b[0], "value": b[1]}], "diff": "?", "unit": u, "answer": d}
NL = lambda a, b, j: {"k": "numberline", "from": a, "to": b, "step": 1, "labels": [a, b], "jumps": j}

L = dict(
    id="G2_Solve_longer_by_problems_bar_models", warm_h=30, check_h=46,
    tools=["numberline", "counters", "cube", "hundred"],
    grade="Grade 2",
    title="Solve 'longer by' problems using bar models",
    ican="I can use a bar model to find how much longer.",
    ccss="2.MD.B.5",
    wrm="Custom CCSS lesson · #19",
    student_intro="In this lesson we will draw bars to compare two lengths. We will find how much longer one is.",
    warm4=[
        dict(q=f'<p class="big">7 + 6 = {SBOX}</p>', a="13", slide="7 + 6 = ___", strand="Add and subtract", when="fluency", calc=True),
        dict(q=f'A triangle has {SBOX} vertices.', a="3", slide="A triangle has ___ vertices.", strand="Shapes", when="last term"),
        dict(q=f'Circle. 17 is{choices(["odd", "even"])}', a="odd", slide="Is 17 odd or even?", strand="Number", when="last month"),
        dict(q=f'<p>Circle &lt; or &gt;.</p><p class="big">67 ___ 76</p>{choices(["&lt;", "&gt;"])}', a="&lt;", slide="67 ___ 76: circle < or >", strand="Place value", when="last term"),
    ],
    prereq=[
        dict(q=f'<p class="big">45 − 20 = {SBOX}</p>', a="25", slide="45 − 20 = ___", calc=True),
        dict(q=f'Circle the longer length.{choices(["12 cm", "9 cm"])}', a="12 cm", slide="Which is longer: 12 cm or 9 cm?"),
        dict(q=f'Find the missing part.<div class="vis">{bm(20, [12, "?"], W=240, h=40)}</div><p class="big">? = {SBOX}</p>', a="8", slide="The whole is 20. One part is 12. What is the other part?"),
    ],
    intro=dict(
        vocab=[("longer", "has more length"), ("difference", "how much longer or shorter"), ("bar model", "bars that show the lengths")],
        svg=cmp("A", 20, "B", 32, diff=12),
        rule="Read, Circle, Draw, Write, Solve.<br>Draw a bar for each length.<br>The gap is the difference.",

        stem="The ___ is ___ cm longer than the ___.",
    ),
    ido=[
        dict(prompt="The red ribbon is 45 cm. The blue ribbon is 28 cm. Find how much longer the red ribbon is.", svg=cmp("blue", 28, "red", 45),
             work=EQ("45 − 28 = ?", "cm"), a="45 − 28 = ? · ? = 17 cm"),
        dict(prompt="The red rope is 30 inches. The blue rope is 15 inches longer. Find the length of the blue rope.",
             svg=cmp("red", 30, "blue", "?", diff=15, wa=30, wb=45), work=EQ("30 + 15 = ?", "inches"), a="30 + 15 = ? · ? = 45 inches"),
        dict(prompt="Find how much longer the pencil is than the crayon.", wide=True,
             svg=measure_set([("A", "pencil", 9), ("B", "crayon", 5)], "in", n=10, ppu=40),
             work=EQ("9 − 5 = ?", "inches"), a="9 − 5 = ? · ? = 4 inches"),
    ],
    wedo=[
        dict(prompt="Omar's stick is 52 cm. Sara's stick is 36 cm. Find how much longer Omar's stick is.", svg=cmp("Sara", 36, "Omar", 52),
             work=OP(52, 36, "cm"), a="52 − 36 = ? · ? = 16 cm"),
        dict(prompt="Find how much longer the straw is than the eraser.", svg=measure_set([("A", "straw", 7), ("B", "eraser", 2)], "in", n=8, ppu=40),
             work=OP(7, 2, "inches"), a="7 − 2 = ? · ? = 5 inches"),
        dict(prompt="The green ribbon is 24 cm. The yellow ribbon is 18 cm longer. Find the length of the yellow ribbon.",
             svg=cmp("green", 24, "yellow", "?", diff=18, wa=24, wb=42), work=OP(24, 18, "cm"), a="24 + 18 = ? · ? = 42 cm"),
        dict(prompt="The table is 60 inches. The desk is 48 inches. Write the lengths in the bars. Find how much longer the table is.",
             svg=cmp("desk", None, "table", None, wa=48, wb=60), work=OP(60, 48, "inches"), a="Bars: desk 48, table 60 · 60 − 48 = ? · ? = 12 inches"),
    ],
    youdo=[
        dict(stars=1, prompt="The crayon is 8 cm. The pencil is 15 cm. Find how much longer the pencil is.", svg=cmp("crayon", 8, "pencil", 15),
             work=OP(15, 8, "cm"), a="15 − 8 = ? · ? = 7 cm"),
        dict(stars=1, prompt="Find how much longer the marker is than the eraser.", svg=measure_set([("A", "marker", 6), ("B", "eraser", 2)], "in", n=7, ppu=40),
             work=OP(6, 2, "inches"), a="6 − 2 = ? · ? = 4 inches"),
        dict(stars=1, prompt="The blue ribbon is 20 cm. The red ribbon is 50 cm. Find how much longer the red ribbon is.", svg=cmp("blue", 20, "red", 50),
             work=OP(50, 20, "cm"), a="50 − 20 = ? · ? = 30 cm"),
        dict(stars=2, prompt="Noor's rope is 61 inches. Ali's rope is 34 inches. Find how much longer Noor's rope is.", svg=cmp("Ali", 34, "Noor", 61),
             work=OP(61, 34, "inches"), a="61 − 34 = ? · ? = 27 inches"),
        dict(stars=2, prompt="The paper strip is 25 cm. The ribbon is 19 cm longer. Find the length of the ribbon.",
             svg=cmp("strip", 25, "ribbon", "?", diff=19, wa=25, wb=44), work=OP(25, 19, "cm"), a="25 + 19 = ? · ? = 44 cm"),
        dict(stars=2, prompt="Ali starts at the 17 m line. Ali runs to the 54 m line. Find how far Ali runs.",
             svg=cmp("start", 17, "stop", 54), work=EQ("17 + ? = 54", "m"), a="17 + ? = 54 · ? = 37 m"),
        dict(stars=3, prompt="Fatima's ribbon is 47 cm. It is 9 cm longer than Yusuf's ribbon. Find the length of Yusuf's ribbon.",
             svg=cmp("Yusuf", "?", "Fatima", 47, diff=9, wa=38, wb=47), work=OP(47, 9, "cm"), a="47 − 9 = ? · ? = 38 cm"),
        dict(stars=3, prompt="The blue rope is 56 inches. The red rope is 17 inches longer. Find the length of the red rope.",
             svg=cmp("blue", 56, "red", None, diff=17, wa=56, wb=73), work=OP(56, 17, "inches"), a="56 + 17 = ? · ? = 73 inches"),
    ],
    exit=[
        dict(wide=True, prompt="The green ribbon is 29 cm. The black ribbon is 64 cm. Find how much longer the black ribbon is.",
             work=vis(cmp("green", 29, "black", 64)) + OP(64, 29, "cm"), a="64 − 29 = ? · ? = 35 cm"),
        dict(prompt="The mat is 40 inches. The rug is 26 inches longer. Find the length of the rug.",
             svg=cmp("mat", 40, "rug", "?", diff=26, wa=40, wb=66), work=OP(40, 26, "inches"), a="40 + 26 = ? · ? = 66 inches"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 2.MD.B.5"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Draw two bars, find the dashed gap and write an equation with ?: longer − shorter = difference, or shorter + difference = longer: “The ___ is ___ cm longer than the ___.”</p>
<div class="dnm"><b>Do not miss:</b> both lengths in the same unit; the gap is the difference; when the longer length is the ?, add.</div>
<h4>Key model</h4><p>Comparison bars (shorter on top, longer below, dashed gap), and two objects over one ruler.</p>
<h4>Avoid</h4><p>“Longer means add” as a key word. Mixed units in one problem.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: add facts, shapes, odd and even, compare numbers.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Subtract tens.</li><li>Compare two lengths.</li><li>Find a missing part in a bar.</li></ul>
<div class="dnm"><b>Gate:</b> if the missing part is not secure, build both bars with cubes first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>longer</b> = has more length</li><li><b>difference</b> = how much longer or shorter</li><li><b>bar model</b> = bars that show the lengths</li></ul>
<h4>Teacher words</h4><ul><li>“Which bar is longer? Where is the gap?”</li><li>“Is the ? the gap or a bar?”</li></ul>
<h4>Routine</h4><p>Read, draw two bars, put the ?, write the equation, solve, check. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Two bars: the gap is the ?: subtract.</li><li>Two objects on a ruler: subtract the lengths.</li><li>The longer bar is the ?: add.</li></ol>
<h4>Watch for</h4><ul><li><b>Adds because of “longer”</b>: “Is the ? the gap? Then subtract.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to the gap or the ?, B says “subtract” or “add” and why.</p>
<h4>Watch for</h4><ul><li><b>Puts the bigger number on the short bar</b>: “Which is longer? Its bar is longer.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Cubes and paper strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: find the gap (difference) with bars. Leave the ★★★ problems where the ? is a bar.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>64 − 29 = 35 cm. Shows: finds the difference with bars.</li><li>40 + 26 = 66 inches. Shows: adds when the longer length is unknown.</li></ul>
<h4>Show call</h4><p>Show two bars, 50 and 23. “How much longer? Which equation?”</p>""",
    "Sheet": sheet_guide("“The ___ is ___ cm longer than the ___.” “The ? is the gap, so I subtract.”", "Cubes, paper strips, rulers, a number line to 100."),
}
L["warm_guide"] = warm_guide(["add facts", "shapes", "odd and even", "compare numbers"], "Give counters for box 1 and 3, a triangle for box 2, base ten for box 4.")
L["learn_guide"] = _gd(
    intro="In this lesson we will draw bars to compare two lengths.",
    point="Two bars: the dashed gap is the difference.",
    ell="Pre-teach longer, difference, bar model with two paper strips. Frame: “The ___ is ___ cm longer than the ___.”",
    student="“The ? is the gap, so I subtract.” Choral, partner, alone.",
    tier2="EE access (M.EE.2.MD.5, increase or decrease length by adding or subtracting units): build two cube trains, add cubes to the short one until they match, count the cubes added.",
    watch="Students who add every time they read “longer”. Response: “Where is the ?”")

finish(L, {
    "prereq": [
        dict(intro="We subtract tens.", point="45 is 4 tens 5 ones. Take away 2 tens: 2 tens 5 ones = 25.",
             steps=["45 is 4 tens and 5 ones.", "Take away 2 tens.", "2 tens 5 ones = 25."],
             ell="Frame: “45 − 20 = ___.”", tier2="Base ten: take away 2 rods.",
             watch="Writing 43. Response: “20 is 2 tens, not 2 ones.”",
             stuck="Gate: if subtracting tens is not secure, use base ten every time."),
        dict(intro="We compare two lengths.", point="Same unit: the bigger number is longer.",
             steps=["Both are in cm.", "12 is more than 9.", "Circle 12 cm."],
             ell="Frame: “___ is longer.”", tier2="Show 12 and 9 on a ruler.",
             watch="Circling 9 cm. Response: “Which number is bigger?”"),
        dict(intro="We find a missing part.", point="The parts make the whole, so the missing part is whole − part: 20 − 12 = 8.",
             steps=["The whole is 20.", "One part is 12.", "Count on from 12 to 20: 8."],
             ell="Frame: “The missing part is ___.”", tier2="20 cubes: cover 12, count the rest.",
             watch="Writing 32 (adding). Response: “The parts are smaller than the whole.”",
             tools=[{"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [12, "?"], "answer": 8}]),
    ],
    "ido": [
        dict(intro="We compare two ribbons with bars.", point="The gap is the difference: subtract.",
             steps=["Shorter bar: 28.", "Longer bar: 45.", "The ? is the gap.", "45 − 28 = 17."],
             say="“Which ribbon is longer? Where is the gap?”", student="“The red ribbon is 17 cm longer than the blue ribbon.”",
             ell="Pre-teach “longer” with two strips. Frame: “The ___ is ___ cm longer.”", tier2="Cube trains of 28 and 45 side by side.",
             watch="Writing 73 (adding). Response: “Is the ? a bar or the gap?”", tools=[BAR(("blue", 28), ("red", 45), 17, "cm")]),
        dict(intro="We find the longer length.", point="The longer bar is the ?: add.",
             steps=["Red: 30.", "Blue is 15 longer.", "Blue = 30 + 15 = 45."],
             say="“Is the ? the gap or a bar?”", student="“The ? is the long bar, so I add.”",
             ell="Frame: “The blue rope is ___ inches.”", tier2="Cube train of 30, add 15 more.",
             watch="Writing 15. Response: “15 is the gap. Find the whole blue bar.”", tools=[BAR(("red", 30), ("blue", "?"), 45, "inches")]),
        dict(intro="We compare two objects on one ruler.", point="Read both lengths, then subtract.",
             steps=["Pencil: 9 inches.", "Crayon: 5 inches.", "9 − 5 = 4."],
             say="“Count the inches from the crayon's end to the pencil's end.”", student="“The pencil is 4 inches longer.”",
             ell="Frame: “The ___ is ___ inches longer than the ___.”", tier2="Count the inch spaces between the two red lines.",
             watch="Writing 9 (the pencil's length). Response: “How much longer: the gap only.”", tools=[NL(0, 10, [[5, 9, "+4"]])]),
    ],
    "wedo": [
        dict(intro="We compare two sticks.", point="Both bars start at the same place, so the dashed gap is how much longer: 52 − 36 = 16.",
             steps=["Find the gap.", "Subtract: 52 − 36.", "Check: 36 + 16 = 52."],
             ell="Partners: A points to the gap, B says the equation.", tier2="Count on from 36 to 52 on a number line.",
             watch="Writing 88. Response: “The ? is the gap. Subtract.”", tools=[BAR(("Sara", 36), ("Omar", 52), 16, "cm")]),
        dict(intro="We compare two objects on a ruler.", point="Both objects start at 0, so the difference of the ends is how much longer: 7 − 2 = 5.",
             steps=["Straw: 7.", "Eraser: 2.", "7 − 2 = 5."],
             ell="Frame: “The straw is ___ inches longer.”", tier2="Count the spaces between the red lines.",
             watch="Writing 7. Response: “How much longer, not how long.”", tools=[NL(0, 8, [[2, 7, "+5"]])]),
        dict(intro="We find the longer ribbon.", point="The yellow bar is the green bar plus the gap, so add: 24 + 18 = 42.",
             steps=["Green: 24.", "Yellow is 18 longer.", "Add: 24 + 18."],
             ell="Frame: “The yellow ribbon is ___ cm.”", tier2="Base ten: 24 and 18 more.",
             watch="Writing 6 (24 − 18). Response: “Yellow is longer than 24. Add.”", tools=[BAR(("green", 24), ("yellow", "?"), 42, "cm")]),
        dict(intro="We fill the bars, then compare.", point="The longer object gets the longer bar; the dashed gap is how much longer: 60 − 48 = 12.",
             steps=["Write 48 in the desk bar.", "Write 60 in the table bar.", "Subtract."],
             ell="Frame: “The table is ___ inches longer.”", tier2="Give number cards 48 and 60 to place.",
             watch="Putting 60 in the short bar. Response: “The longer object gets the longer bar.”", tools=[BAR(("desk", 48), ("table", 60), 12, "inches")]),
    ],
    "youdo": [
        dict(intro="Compare the crayon and the pencil.", point="Same start, so the dashed gap is how much longer: 15 − 8 = 7.",
             steps=["1. Find the gap.", "2. Longer − shorter.", "3. Write the unit."],
             tell="“The ? is the gap. Subtract.”", ell="Frame: “The pencil is ___ cm longer.”",
             tier2="Cube trains of 8 and 15.", watch="Writing 23. Response: “Is the ? a bar?”", tools=[BAR(("crayon", 8), ("pencil", 15), 7, "cm")]),
        dict(intro="Compare two objects on a ruler.", point="Both objects start at 0, so the difference of the ends is how much longer: 6 − 2 = 4.",
             steps=["1. Read each length.", "2. Subtract.", "3. Write inches."],
             tell="“Read where each object ends.”", ell="Frame: “The marker is ___ inches longer.”",
             tier2="Count the spaces between the red lines.", watch="Writing 6. Response: “How much longer?”", tools=[NL(0, 7, [[2, 6, "+4"]])]),
        dict(intro="Compare two ribbons.", point="Same start, so the dashed gap is how much longer: 50 − 20 = 30.",
             steps=["1. Find the gap.", "2. Subtract tens.", "3. Write cm."],
             tell="“Count back in tens.”", ell="Frame: “The red ribbon is ___ cm longer.”",
             tier2="Base ten rods.", watch="Writing 70. Response: “Subtract to find the gap.”", tools=[BAR(("blue", 20), ("red", 50), 30, "cm")]),
        dict(intro="Compare two ropes.", point="Same start, so the dashed gap is how much longer: 61 − 34 = 27.",
             steps=["1. Put 34 and 61 in the equation.", "2. Subtract.", "3. Check with addition."],
             tell="“Exchange a ten if you need to.”", ell="Frame: “Noor's rope is ___ inches longer.”",
             tier2="Count on from 34: +6 to 40, +21 to 61.", watch="Writing 33 (6 − 4 and 6 − 3). Response: “Count on from 34 to check.”",
             tools=[BAR(("Ali", 34), ("Noor", 61), 27, "inches")]),
        dict(intro="Find the length of the ribbon.", point="The ribbon bar is the strip bar plus the gap, so add: 25 + 19 = 44.",
             steps=["1. The ribbon is the ? bar.", "2. Add: 25 + 19.", "3. Write cm."],
             tell="“The ? is a whole bar. Add.”", ell="Frame: “The ribbon is ___ cm.”",
             tier2="Base ten: 25 and 19.", watch="Writing 6. Response: “The ribbon is longer than 25.”", tools=[BAR(("strip", 25), ("ribbon", "?"), 44, "cm")]),
        dict(intro="Find how far Ali runs.", point="Ali starts at 17 and stops at 54. The run is the gap between them, so 17 + ? = 54, and ? = 54 − 17 = 37 m.",
             steps=["1. Start bar: 17. Stop bar: 54.", "2. The run is the dashed gap.", "3. Count on from 17 to 54, or 54 − 17.", "4. Write 37 m."],
             tell="“Ali runs from 17 to 54. Find the gap.”", ell="Pre-teach “line”, “start”, “stop”. Frame: “Ali runs ___ m.”",
             tier2="Number line 0 to 60: jump from 17 to 20, then 20 to 50, then 50 to 54.", watch="Writing 71 (adding 17 and 54). Response: “Ali stops at 54. Can the run be more than 54?”",
             tools=[NL(17, 54, [[17, 20, "+3"], [20, 50, "+30"], [50, 54, "+4"]]), BAR(("start", 17), ("stop", 54), 37, "m")]),
        dict(intro="Find the shorter ribbon.", point="The short bar is the ?: 47 − 9 = 38.",
             steps=["1. Fatima's bar is 47.", "2. Yusuf's bar is 9 shorter.", "3. Subtract."],
             tell="“Careful: the ? is the short bar.”", ell="Frame: “Yusuf's ribbon is ___ cm.”",
             tier2="Cube train of 47, take off 9.", watch="Writing 56 (adding). Response: “Is Yusuf's ribbon longer or shorter?”",
             tools=[BAR(("Yusuf", "?"), ("Fatima", 47), 38, "cm")], reveals="Chooses the operation from the bars, not the word."),
        dict(intro="Find the red rope.", point="The red bar is the blue bar plus the gap, so add: 56 + 17 = 73.",
             steps=["1. Write ? in the red bar.", "2. Add: 56 + 17.", "3. Write inches."],
             tell="“Red is longer, so its bar is longer.”", ell="Frame: “The red rope is ___ inches.”",
             tier2="Base ten: 56 and 17.", watch="Writing 39. Response: “Red is longer than 56. Add.”",
             tools=[BAR(("blue", 56), ("red", "?"), 73, "inches")], reveals="Adds to find the longer length."),
    ],
    "exit": [
        dict(intro="Compare two ribbons.", point="Same start, so the dashed gap is how much longer: 64 − 29 = 35.",
             ell="Read aloud. Point to “longer”.", tier2="Allow cubes or a number line.",
             watch="Writing 93. Response: “The ? is the gap.”", reveals="Finds the difference with bars.", tools=[BAR(("green", 29), ("black", 64), 35, "cm")]),
        dict(intro="Find the rug's length.", point="The rug bar is the mat bar plus the gap, so add: 40 + 26 = 66.",
             ell="Frame: “The rug is ___ inches.”", tier2="Allow base ten.",
             watch="Writing 14. Response: “The rug is longer than the mat. Add.”", reveals="Adds when the longer length is unknown.",
             tools=[BAR(("mat", 40), ("rug", "?"), 66, "inches")]),
    ],
})

# ---------- CCSS test gap (G2 MD test Q6): start, change, end on a field; the change is unknown (branch tgaps) ----------
from defs._tgaps import field_line
L["youdo"].insert(3, dict(stars=2, wide=True, prompt="Ali starts on the 17-meter line. He runs to the 54-meter line. Find how far he runs.",
    svg=field_line(17, 54), work=frame(f"17 + {BOX} = 54") + frame(f"Ali runs {BOX} m"),
    a="17 + ? = 54 · 54 − 17 = 37 · Ali runs 37 m",
    guide=_gd(intro="In this problem Ali runs on a field. We know where he starts and where he stops. We find how far he runs.",
        point="How far = the gap between the start and the stop, like the difference between 2 lengths. "
              "17 + ? = 54, so we can count on from 17 to 54, or subtract 54 − 17. Both find the gap: 37 m.",
        steps=["Find the start on the field: 17.", "Find the stop: 54.", "Write it as 17 + ? = 54.",
               "Count on: 17 + 3 = 20, 20 + 30 = 50, 50 + 4 = 54.", "Add the jumps: 3 + 30 + 4 = 37.", "Write: Ali runs 37 m."],
        tools=[NL(17, 54, [[17, 20, "+3"], [20, 50, "+30"], [50, 54, "+4"]]), {"k": "barmodel", "mode": "partwhole", "whole": 54, "parts": [17, "?"], "answer": 37}],
        tell="“How far is the gap from start to stop. Count on from the start.”",
        ell="Act it out: walk from one line to another. Frame: “Ali starts at ___. He stops at ___. He runs ___ m.”",
        tier2="Use a 0 to 60 number line. Put a finger on 17. Jump to 20, then 50, then 54.",
        watch="Adding 17 + 54 = 71. Response: “Did Ali run past 54? The stop is 54, so the answer is less than 54.”")))
# Page caps: the field problem takes the place of the paper strip problem (the same "___ longer, find the length" type is in
# We Do 3, You Do ★★★ 2 and Exit 2), so the Extra Practice sheet stays within 2 pages.
L["youdo"] = [p for p in L["youdo"] if not p["prompt"].startswith("The paper strip is 25 cm.")]
# 27 Nov (review6): the older bar-model copy of Ali's run (17 m to 54 m) duplicated the field problem above; keep the field one
L["youdo"] = [p for p in L["youdo"] if not p["prompt"].startswith("Ali starts at the 17 m line.")]


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W, warm, NL, BUN, CMP, PW, COL, TF, SH2, CNT, PV

_U = {"cm": "cm", "in": "inches"}


def _diff(sn, s, ln, l, u):
    d = l - s
    return S([f"Cut a strip of {s} {_U[u]} ({sn}) and a strip of {l} {_U[u]} ({ln}).", "Line up the ends on the left.", f"Measure the part that sticks out: {d} {_U[u]}."],
             [f"Draw a bar of {l} and a bar of {s} from the same start.", f"The gap is {l} − {s} = {d}."], "“How much longer: find the gap. Subtract.”",
             [CMP(sn, s, ln, l, _U[u], answer=d), NL(0, l + 2 if l < 20 else (l // 10 + 1) * 10, 1 if l < 20 else 5, labels=[0, s, l], jumps=[[s, l, f"+{d}"]])])


def _more(sn, s, ln, by, u):
    l = s + by
    return S([f"Cut a strip of {s} {_U[u]} for the {sn}.", f"Cut a {by} {_U[u]} strip. Put it on the end: that is the {ln}.", f"Measure both strips together: {l}."],
             [f"Draw the {sn} bar: {s}. Draw the {ln} bar: {s} and {by} more.", f"The {ln} is {s} + {by} = {l}."], "“Longer than: the short one and the extra part. Add.”",
             [CMP(sn, s, ln, "?", _U[u], answer=l), COL("+", s, by)])


sup(L, {
    "prereq": [
        S(["Build 45 with base 10. Take away 2 rods.", "25 is left."], ["Jump back 2 tens from 45 on a number line: 35, 25."], "“45 take away 2 tens is 25.”",
          [BUN(45), NL(0, 50, 5, jumps=[[45, 25, "−20"]])]),
        S(["Cut strips of 12 cm and 9 cm. Line up the ends.", "12 cm sticks out: it is longer."], ["Draw 2 bars from the same start. The 12 bar is longer."],
          "“Line up the ends. The longer one sticks out.”", [CMP("9 cm", 9, "12 cm", 12, "cm", answer=3)]),
        S(["Make a tower of 20 cubes. Break off 12.", "The other part is 8."], ["Draw a bar of 20. Mark 12. The rest is 8."], "“12 and 8 make 20.”",
          [PW(20, [12, "?"], answer=8), TF(10, 10)]),
    ],
    "ido": [_diff("blue", 28, "red", 45, "cm"), _more("red rope", 30, "blue rope", 15, "in"), _diff("crayon", 5, "pencil", 9, "in")],
    "wedo": [_diff("Sara", 36, "Omar", 52, "cm"), _diff("eraser", 2, "straw", 7, "in"), _more("green ribbon", 24, "yellow ribbon", 18, "cm"),
             _diff("desk", 48, "table", 60, "in")],
    "youdo": [_diff("crayon", 8, "pencil", 15, "cm"), _diff("eraser", 2, "marker", 6, "in"), _diff("blue", 20, "red", 50, "cm"),
              S(["Walk a number line on the floor from 17 to 54.", "Count the jumps: 17 to 20 is 3, 20 to 50 is 30, 50 to 54 is 4.", "3 + 30 + 4 = 37 m."],
                ["Draw an open number line: 17 to 20 to 50 to 54. Add the jumps."], "“How far is the gap from the start to the stop.”",
                [NL(17, 54, 1, labels=[17, 20, 50, 54], jumps=[[17, 20, "+3"], [20, 50, "+30"], [50, 54, "+4"]]), PW(54, [17, "?"], answer=37)]),
              _diff("Ali", 34, "Noor", 61, "in"),
              S(["Cut a 47 cm strip for Fatima.", "Cut off 9 cm: the rest is Yusuf’s ribbon, 38 cm."], ["Draw Fatima’s bar: 47. Draw Yusuf’s bar 9 shorter.", "47 − 9 = 38."],
                "“Fatima is longer. Yusuf is 47 take away 9.”", [CMP("Yusuf", "?", "Fatima", 47, "cm", answer=38), COL("-", 47, 9)]),
              _more("blue rope", 56, "red rope", 17, "in")],
    "exit": [_diff("green", 29, "black", 64, "cm"), _more("mat", 40, "rug", 26, "in")],
})

warm(L, [
    W("In this box we add 7 and 6.", ["Make 10 first: 7 + 3 = 10.", "6 is 3 and 3.", "10 + 3 = 13."], "Make 10 first, then add the rest.",
      "Frame: “7 and 3 make 10. 10 and 3 is 13.”", "Use 2 ten frames.", "Writing 12 (counting slip). Response: “Fill the ten frame first.”", [TF(7, 6)],
      S(["Put 7 and 6 counters in 2 ten frames.", "Move 3 to fill the first: 10 and 3."], ["Jump 3 to 10, then 3 to 13 on a number line."], "“Make 10 first.”",
        [TF(7, 6), NL(0, 20, jumps=[[7, 10, "+3"], [10, 13, "+3"]])])),
    W("In this box we count the vertices of a triangle.", ["A vertex is a corner.", "Touch each corner once.", "Count: 3."], "A triangle has 3 vertices.",
      "Frame: “A triangle has ___ vertices.”", "Put a counter on each corner of a triangle card.", "Counting sides and corners (6). Response: “Only the corners.”",
      [SH2(["triangle"], ["vertices"])],
      S(["Make a triangle with 3 straws. Put a counter where 2 straws meet."], ["Draw a triangle. Dot each corner: 3."], "“Corners are vertices.”", [SH2(["triangle"], ["vertices"])])),
    W("In this box we say if 17 is odd or even.", ["Make 17 with cubes in pairs.", "8 pairs and 1 left over.", "17 is odd."], "Odd numbers have 1 left over in pairs.",
      "Frame: “17 is odd. 1 is left over.”", "Build 17 with cubes in pairs.", "Circling even. Response: “Make pairs. Is one left over?”", [CNT(17, 2)],
      S(["Put 17 counters in pairs.", "1 counter has no partner: odd."], ["Draw 17 dots in 2 rows. 1 dot is alone."], "“1 left over: odd.”", [CNT(17, 2)])),
    W("In this box we compare 67 and 76.", ["Look at the tens first.", "67 has 6 tens. 76 has 7 tens.", "67 is less: <."], "Compare the tens first; more tens is bigger.",
      "Frame: “67 is less than 76.”", "Build both numbers with base 10.", "Circling > (7 is bigger than 6 in the ones). Response: “Tens first.”",
      [PV(67), PV(76)],
      S(["Build 67 and 76 with rods and cubes.", "Count the rods: 6 and 7. 76 has more."], ["Draw both on a number line from 60 to 80."], "“More tens is bigger.”",
        [NL(60, 80, 1, labels=[60, 67, 70, 76, 80], marks=[67, 76])])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The compare bar model first, then the bar builder (students draw it), then the number line or column.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 7, "count2": 6, "frames": 2}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[7, 10, "+3"], [10, 13, "+3"]]}, {"k": "partwhole", "whole": "?", "parts": [7, 6], "answer": 13}],
        [{"k": "shapes2d", "shapes": ["triangle"], "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "counters", "n": 17, "rows": 2}, {"k": "tenframe", "count": 17, "frames": 2}, {"k": "cube", "towers": [9, 8]}],
        [{"k": "pvchart", "digits": 67}, {"k": "numberline", "from": 60, "to": 80, "step": 1, "labels": [60, 67, 70, 76, 80], "marks": [67, 76]}, {"k": "base10", "a": 67, "op": "show"}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": "all", "jumps": [[45, 25, "−20"]]}, {"k": "bundles", "tens": 4, "ones": 5}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "9 cm", "value": 9}, {"label": "12 cm", "value": 12}], "diff": "?", "unit": "cm", "answer": 3}, {"k": "barbuilder", "story": "Which is longer: 12 cm or 9 cm?", "target": {"mode": "compare", "bars": [{"label": "9 cm", "value": 9}, {"label": "12 cm", "value": 12}], "diff": "?", "unit": "cm", "answer": 3}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [12, "?"], "answer": 8}, {"k": "barbuilder", "story": "The whole is 20. One part is 12. What is the other part?", "target": {"mode": "partwhole", "whole": 20, "parts": [12, "?"], "answer": 8}}, {"k": "partwhole", "whole": 20, "parts": [12, "?"], "answer": 8}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "blue", "value": 28}, {"label": "red", "value": 45}], "diff": "?", "unit": "cm", "answer": 17}, {"k": "barbuilder", "story": "The red ribbon is 45 cm. The blue ribbon is 28 cm. Find how much longer the red ribbon is.", "target": {"mode": "compare", "bars": [{"label": "blue", "value": 28}, {"label": "red", "value": 45}], "diff": "?", "unit": "cm", "answer": 17}}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": [0, 28, 45], "jumps": [[28, 45, "+17"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "red", "value": 30}, {"label": "blue", "value": "?"}], "diff": "?", "unit": "inches", "answer": 45}, {"k": "barbuilder", "story": "The red rope is 30 inches. The blue rope is 15 inches longer. Find the length of the blue rope.", "target": {"mode": "compare", "bars": [{"label": "red", "value": 30}, {"label": "blue", "value": "?"}], "diff": "?", "unit": "inches", "answer": 45}}, {"k": "numberline", "from": 30, "to": 45, "step": 1, "labels": [30, 40, 45], "jumps": [[30, 40, "+10"], [40, 45, "+5"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "crayon", "value": 5}, {"label": "pencil", "value": 9}], "diff": "?", "unit": "inches", "answer": 4}, {"k": "barbuilder", "story": "Find how much longer the pencil is than the crayon.", "target": {"mode": "compare", "bars": [{"label": "crayon", "value": 5}, {"label": "pencil", "value": 9}], "diff": "?", "unit": "inches", "answer": 4}}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": [0, 10], "jumps": [[5, 9, "+4"]]}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Sara", "value": 36}, {"label": "Omar", "value": 52}], "diff": "?", "unit": "cm", "answer": 16}, {"k": "barbuilder", "story": "Omar's stick is 52 cm. Sara's stick is 36 cm. Find how much longer Omar's stick is.", "target": {"mode": "compare", "bars": [{"label": "Sara", "value": 36}, {"label": "Omar", "value": 52}], "diff": "?", "unit": "cm", "answer": 16}}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": [0, 36, 52], "jumps": [[36, 52, "+16"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "eraser", "value": 2}, {"label": "straw", "value": 7}], "diff": "?", "unit": "inches", "answer": 5}, {"k": "barbuilder", "story": "Find how much longer the straw is than the eraser.", "target": {"mode": "compare", "bars": [{"label": "eraser", "value": 2}, {"label": "straw", "value": 7}], "diff": "?", "unit": "inches", "answer": 5}}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": [0, 8], "jumps": [[2, 7, "+5"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "green", "value": 24}, {"label": "yellow", "value": "?"}], "diff": "?", "unit": "cm", "answer": 42}, {"k": "barbuilder", "story": "The green ribbon is 24 cm. The yellow ribbon is 18 cm longer. Find the length of the yellow ribbon.", "target": {"mode": "compare", "bars": [{"label": "green", "value": 24}, {"label": "yellow", "value": "?"}], "diff": "?", "unit": "cm", "answer": 42}}, {"k": "numberline", "from": 24, "to": 42, "step": 1, "labels": [24, 34, 42], "jumps": [[24, 34, "+10"], [34, 42, "+8"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "desk", "value": 48}, {"label": "table", "value": 60}], "diff": "?", "unit": "inches", "answer": 12}, {"k": "barbuilder", "story": "The table is 60 inches. The desk is 48 inches. Write the lengths in the bars. Find how much longer the table is.", "target": {"mode": "compare", "bars": [{"label": "desk", "value": 48}, {"label": "table", "value": 60}], "diff": "?", "unit": "inches", "answer": 12}}, {"k": "numberline", "from": 0, "to": 70, "step": 5, "labels": [0, 48, 60], "jumps": [[48, 60, "+12"]]}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "crayon", "value": 8}, {"label": "pencil", "value": 15}], "diff": "?", "unit": "cm", "answer": 7}, {"k": "barbuilder", "story": "The crayon is 8 cm. The pencil is 15 cm. Find how much longer the pencil is.", "target": {"mode": "compare", "bars": [{"label": "crayon", "value": 8}, {"label": "pencil", "value": 15}], "diff": "?", "unit": "cm", "answer": 7}}, {"k": "numberline", "from": 0, "to": 17, "step": 1, "labels": [0, 8, 15], "jumps": [[8, 15, "+7"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "eraser", "value": 2}, {"label": "marker", "value": 6}], "diff": "?", "unit": "inches", "answer": 4}, {"k": "barbuilder", "story": "Find how much longer the marker is than the eraser.", "target": {"mode": "compare", "bars": [{"label": "eraser", "value": 2}, {"label": "marker", "value": 6}], "diff": "?", "unit": "inches", "answer": 4}}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": [0, 7], "jumps": [[2, 6, "+4"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "blue", "value": 20}, {"label": "red", "value": 50}], "diff": "?", "unit": "cm", "answer": 30}, {"k": "barbuilder", "story": "The blue ribbon is 20 cm. The red ribbon is 50 cm. Find how much longer the red ribbon is.", "target": {"mode": "compare", "bars": [{"label": "blue", "value": 20}, {"label": "red", "value": 50}], "diff": "?", "unit": "cm", "answer": 30}}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": [0, 20, 50], "jumps": [[20, 50, "+30"]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 54, "parts": [17, "?"], "answer": 37}, {"k": "barbuilder", "story": "Ali starts on the 17-meter line. He runs to the 54-meter line. Find how far he runs.", "target": {"mode": "partwhole", "whole": 54, "parts": [17, "?"], "answer": 37}}, {"k": "numberline", "from": 17, "to": 54, "step": 1, "labels": [17, 54], "jumps": [[17, 20, "+3"], [20, 50, "+30"], [50, 54, "+4"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Ali", "value": 34}, {"label": "Noor", "value": 61}], "diff": "?", "unit": "inches", "answer": 27}, {"k": "barbuilder", "story": "Noor's rope is 61 inches. Ali's rope is 34 inches. Find how much longer Noor's rope is.", "target": {"mode": "compare", "bars": [{"label": "Ali", "value": 34}, {"label": "Noor", "value": 61}], "diff": "?", "unit": "inches", "answer": 27}}, {"k": "numberline", "from": 0, "to": 70, "step": 5, "labels": [0, 34, 61], "jumps": [[34, 61, "+27"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Yusuf", "value": "?"}, {"label": "Fatima", "value": 47}], "diff": "?", "unit": "cm", "answer": 38}, {"k": "barbuilder", "story": "Fatima's ribbon is 47 cm. It is 9 cm longer than Yusuf's ribbon. Find the length of Yusuf's ribbon.", "target": {"mode": "compare", "bars": [{"label": "Yusuf", "value": "?"}, {"label": "Fatima", "value": 47}], "diff": "?", "unit": "cm", "answer": 38}}, {"k": "numberline", "from": 38, "to": 47, "step": 1, "labels": [38, 47], "jumps": [[47, 38, "−9"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "blue", "value": 56}, {"label": "red", "value": "?"}], "diff": "?", "unit": "inches", "answer": 73}, {"k": "barbuilder", "story": "The blue rope is 56 inches. The red rope is 17 inches longer. Find the length of the red rope.", "target": {"mode": "compare", "bars": [{"label": "blue", "value": 56}, {"label": "red", "value": "?"}], "diff": "?", "unit": "inches", "answer": 73}}, {"k": "numberline", "from": 56, "to": 73, "step": 1, "labels": [56, 66, 73], "jumps": [[56, 66, "+10"], [66, 73, "+7"]]}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "green", "value": 29}, {"label": "black", "value": 64}], "diff": "?", "unit": "cm", "answer": 35}, {"k": "barbuilder", "story": "The green ribbon is 29 cm. The black ribbon is 64 cm. Find how much longer the black ribbon is.", "target": {"mode": "compare", "bars": [{"label": "green", "value": 29}, {"label": "black", "value": 64}], "diff": "?", "unit": "cm", "answer": 35}}, {"k": "numberline", "from": 0, "to": 70, "step": 5, "labels": [0, 29, 64], "jumps": [[29, 64, "+35"]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "mat", "value": 40}, {"label": "rug", "value": "?"}], "diff": "?", "unit": "inches", "answer": 66}, {"k": "barbuilder", "story": "The mat is 40 inches. The rug is 26 inches longer. Find the length of the rug.", "target": {"mode": "compare", "bars": [{"label": "mat", "value": 40}, {"label": "rug", "value": "?"}], "diff": "?", "unit": "inches", "answer": 66}}, {"k": "numberline", "from": 40, "to": 66, "step": 1, "labels": [40, 60, 66], "jumps": [[40, 60, "+20"], [60, 66, "+6"]]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 7, "count2": 6, "frames": 2}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[7, 10, "+3"], [10, 13, "+3"]]}),
        ({"k": "shapes2d", "shapes": ["triangle"], "show": ["vertices"]}, {"k": "dots"}),
        ({"k": "counters", "n": 17, "rows": 2}, {"k": "tenframe", "count": 17, "frames": 2}),
        ([{"k": "base10", "a": 67, "op": "show"}, {"k": "bundles", "tens": 6, "ones": 7}], {"k": "numberline", "from": 60, "to": 80, "step": 1, "labels": [60, 67, 70, 76, 80], "marks": [67, 76]}),
    ],
    "prereq": [
        ({"k": "bundles", "tens": 4, "ones": 5}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": "all", "jumps": [[45, 25, "−20"]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "9 cm", "value": 9}, {"label": "12 cm", "value": 12}], "diff": "?", "unit": "cm", "answer": 3}, [{"k": "barbuilder", "story": "Which is longer: 12 cm or 9 cm?", "target": {"mode": "compare", "bars": [{"label": "9 cm", "value": 9}, {"label": "12 cm", "value": 12}], "diff": "?", "unit": "cm", "answer": 3}}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "9 cm", "value": 9}, {"label": "12 cm", "value": 12}], "diff": "?", "unit": "cm", "answer": 3}]),
        ({"k": "tenframe", "count": 10, "count2": 10, "frames": 2}, {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [12, "?"], "answer": 8}),
    ],
    "ido": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "blue", "value": 28}, {"label": "red", "value": 45}], "diff": "?", "unit": "cm", "answer": 17}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": [0, 28, 45], "jumps": [[28, 45, "+17"]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "red rope", "value": 30}, {"label": "blue rope", "value": "?"}], "diff": "?", "unit": "inches", "answer": 45}, {"k": "column", "op": "+", "a": 30, "b": 15}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "crayon", "value": 5}, {"label": "pencil", "value": 9}], "diff": "?", "unit": "inches", "answer": 4}, {"k": "numberline", "from": 0, "to": 11, "step": 1, "labels": [0, 5, 9], "jumps": [[5, 9, "+4"]]}),
    ],
    "wedo": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Sara", "value": 36}, {"label": "Omar", "value": 52}], "diff": "?", "unit": "cm", "answer": 16}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": [0, 36, 52], "jumps": [[36, 52, "+16"]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "eraser", "value": 2}, {"label": "straw", "value": 7}], "diff": "?", "unit": "inches", "answer": 5}, {"k": "numberline", "from": 0, "to": 9, "step": 1, "labels": [0, 2, 7], "jumps": [[2, 7, "+5"]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "green ribbon", "value": 24}, {"label": "yellow ribbon", "value": "?"}], "diff": "?", "unit": "cm", "answer": 42}, {"k": "column", "op": "+", "a": 24, "b": 18}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "desk", "value": 48}, {"label": "table", "value": 60}], "diff": "?", "unit": "inches", "answer": 12}, {"k": "numberline", "from": 0, "to": 70, "step": 5, "labels": [0, 48, 60], "jumps": [[48, 60, "+12"]]}),
    ],
    "youdo": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "crayon", "value": 8}, {"label": "pencil", "value": 15}], "diff": "?", "unit": "cm", "answer": 7}, {"k": "numberline", "from": 0, "to": 17, "step": 1, "labels": [0, 8, 15], "jumps": [[8, 15, "+7"]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "eraser", "value": 2}, {"label": "marker", "value": 6}], "diff": "?", "unit": "inches", "answer": 4}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": [0, 2, 6], "jumps": [[2, 6, "+4"]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "blue", "value": 20}, {"label": "red", "value": 50}], "diff": "?", "unit": "cm", "answer": 30}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": [0, 20, 50], "jumps": [[20, 50, "+30"]]}),
        ({"k": "numberline", "from": 17, "to": 54, "step": 1, "labels": [17, 54], "jumps": [[17, 20, "+3"], [20, 50, "+30"], [50, 54, "+4"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 54, "parts": [17, "?"], "answer": 37}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Ali", "value": 34}, {"label": "Noor", "value": 61}], "diff": "?", "unit": "inches", "answer": 27}, {"k": "numberline", "from": 0, "to": 70, "step": 5, "labels": [0, 34, 61], "jumps": [[34, 61, "+27"]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Yusuf", "value": "?"}, {"label": "Fatima", "value": 47}], "diff": "?", "unit": "cm", "answer": 38}, {"k": "column", "op": "-", "a": 47, "b": 9}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "blue rope", "value": 56}, {"label": "red rope", "value": "?"}], "diff": "?", "unit": "inches", "answer": 73}, {"k": "column", "op": "+", "a": 56, "b": 17}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "green", "value": 29}, {"label": "black", "value": 64}], "diff": "?", "unit": "cm", "answer": 35}, {"k": "numberline", "from": 0, "to": 70, "step": 5, "labels": [0, 29, 64], "jumps": [[29, 64, "+35"]]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "mat", "value": 40}, {"label": "rug", "value": "?"}], "diff": "?", "unit": "inches", "answer": 66}, {"k": "column", "op": "+", "a": 40, "b": 26}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 + 6 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 7, 'count2': 6, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'shapes2d', 'shapes': ['triangle'], 'show': ['vertices']}),
        dict(mode='hold_up', card='word', prompt='Show the card: odd or even?', choices=['odd', 'even'], answer='odd', correct_when='Shows odd: odd', tool={'k': 'counters', 'n': 17, 'rows': 2}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): <', tool={'k': 'pvchart', 'digits': 67}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 − 20 with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): 25', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 5, 'labels': 'all', 'jumps': [[45, 25, '−20']]}),
        dict(mode='hold_up', card='word', prompt='Show the card: 12 cm or 9 cm?', choices=['12 cm', '9 cm'], answer='12 cm', correct_when='Shows 12 cm: 12 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '9 cm', 'value': 9}, {'label': '12 cm', 'value': 12}], 'diff': '?', 'unit': 'cm', 'answer': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 20, 'parts': [12, '?'], 'answer': 8}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 − 28 with your number cards.', choices=[16, 17, 18], answer=17, correct_when='Shows 17 (the number cards): 45 − 28 = ? · ? = 17 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'blue', 'value': 28}, {'label': 'red', 'value': 45}], 'diff': '?', 'unit': 'cm', 'answer': 17}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 30 + 15 with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 30 + 15 = ? · ? = 45 inches', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'red', 'value': 30}, {'label': 'blue', 'value': '?'}], 'diff': '?', 'unit': 'inches', 'answer': 45}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 9 − 5 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 9 − 5 = ? · ? = 4 inches', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'crayon', 'value': 5}, {'label': 'pencil', 'value': 9}], 'diff': '?', 'unit': 'inches', 'answer': 4}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 cm after the steps: 52 − 36 = ? · ? = 16 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Sara', 'value': 36}, {'label': 'Omar', 'value': 52}], 'diff': '?', 'unit': 'cm', 'answer': 16}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 inches after the steps: 7 − 2 = ? · ? = 5 inches', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'eraser', 'value': 2}, {'label': 'straw', 'value': 7}], 'diff': '?', 'unit': 'inches', 'answer': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[41, 42, 43], answer=42, correct_when='Shows 42 cm after the steps: 24 + 18 = ? · ? = 42 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'green', 'value': 24}, {'label': 'yellow', 'value': '?'}], 'diff': '?', 'unit': 'cm', 'answer': 42}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 inches after the steps: Bars: desk 48, table 60 · 60 − 48 = ? · ? = 12 inches', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'desk', 'value': 48}, {'label': 'table', 'value': 60}], 'diff': '?', 'unit': 'inches', 'answer': 12}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 cm after the steps: 15 − 8 = ? · ? = 7 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'crayon', 'value': 8}, {'label': 'pencil', 'value': 15}], 'diff': '?', 'unit': 'cm', 'answer': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 inches after the steps: 6 − 2 = ? · ? = 4 inches', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'eraser', 'value': 2}, {'label': 'marker', 'value': 6}], 'diff': '?', 'unit': 'inches', 'answer': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 cm after the steps: 50 − 20 = ? · ? = 30 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'blue', 'value': 20}, {'label': 'red', 'value': 50}], 'diff': '?', 'unit': 'cm', 'answer': 30}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[36, 37, 38], answer=37, correct_when='Shows 37 (the number cards): 17 + ? = 54 · 54 − 17 = 37 · Ali runs 37 m', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 54, 'parts': [17, '?'], 'answer': 37}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[26, 27, 28], answer=27, correct_when='Shows 27 inches after the steps: 61 − 34 = ? · ? = 27 inches', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Ali', 'value': 34}, {'label': 'Noor', 'value': 61}], 'diff': '?', 'unit': 'inches', 'answer': 27}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[37, 38, 39], answer=38, correct_when='Shows 38 cm after the steps: 47 − 9 = ? · ? = 38 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Yusuf', 'value': '?'}, {'label': 'Fatima', 'value': 47}], 'diff': '?', 'unit': 'cm', 'answer': 38}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[72, 73, 74], answer=73, correct_when='Shows 73 inches after the steps: 56 + 17 = ? · ? = 73 inches', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'blue', 'value': 56}, {'label': 'red', 'value': '?'}], 'diff': '?', 'unit': 'inches', 'answer': 73}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 cm after the steps: 64 − 29 = ? · ? = 35 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'green', 'value': 29}, {'label': 'black', 'value': 64}], 'diff': '?', 'unit': 'cm', 'answer': 35}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[65, 66, 67], answer=66, correct_when='Shows 66 inches after the steps: 40 + 26 = ? · ? = 66 inches', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'mat', 'value': 40}, {'label': 'rug', 'value': '?'}], 'diff': '?', 'unit': 'inches', 'answer': 66}),
    ],
})

# ---------- rewrite-wordprob (Tim, 6 Dec, mockup rewrite-2): Read, Circle, Draw, Write, Solve with the schema name,
# one action per line, ending with a Why prompt answered by pointing; Learn words with a picture first ----------
import defs._wordprob as WP  # noqa: E402
WP.rcdws(L, {"ido": ["Compare"] * 3, "wedo": ["Compare"] * 4, "youdo": ["Compare", "Compare", "Compare", "Put together", "Compare", "Compare", "Compare"], "exit": ["Compare"] * 2})
WP.vpics(L)
