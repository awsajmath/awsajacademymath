"""G4 · Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30). Custom CCSS lesson #34
(4.NBT.A.1, 4.NBT.B.5, 4.NBT.B.6). No White Rose step exists. Sources: the CCSS standards (place value understanding to
multiply and divide; 4.NBT.A.1 example 700 ÷ 70 = 10) and the Essential Elements M.EE.4.OA.4 (show one way to find a
product) and M.EE.5.NBT.6 (division as fair and equal shares) for the Tier 2 access notes. Method: the basic fact, then
say the place: 9 tens × 5 tens = 45 hundreds (never “add zeros”). Pictures: place value counters in equal groups."""
from lessons import BOX, SBOX, choices, _gd
from defs._cc_b4 import (counters, calc_frames as CF, xeq, frame, finish, sheet_guide, warm_guide)
from defs._g4_fractions_b import fbars, R

MC = lambda c, r: {"k": "multchart", "col": c, "row": r}
TT = lambda a, b: f'<p class="big">{a} tens × {b} tens</p>' + CF("= {B} hundreds")   # the place line, large type
CT = lambda n, cols=("Th", "H", "T", "O"): {"k": "pvchart", "cols": list(cols), "digits": n}

L = dict(
    id="G4_Multiply_divide_multiples_of_10_basic_facts", warm_h=30, check_h=48,
    tools=["multchart", "pvchart", "counters", "grid"],
    grade="Grade 4",
    title="Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30)",
    ican="I can use a basic fact to multiply and divide multiples of 10.",
    ccss="4.NBT.A.1, 4.NBT.B.5, 4.NBT.B.6",
    wrm="Custom CCSS lesson · #34",
    student_intro="In this lesson we will use basic facts to multiply and divide multiples of 10.",
    warm4=[
        dict(q='<p class="big">56 ÷ 8 =</p>', a="7", slide="56 ÷ 8 = ___", strand="Divide", when="fluency", calc=True),
        dict(q=f'Write &lt;, &gt; or =.<div class="vis">{xeq(["45,099", "o", "45,909"], fs=36)}</div>', a="45,099 &lt; 45,909",
             slide="Write <, > or =.", strand="Place value", when="last month"),
        dict(q='<p class="big">60,000 − 23,450 =</p>', a="36,550", slide="60,000 − 23,450 = ___", strand="Add and subtract", when="last week", calc=True),
        dict(q=f'Find 3/8 + 4/8.<div class="vis">{fbars([R(8, 3), R(8, 4, fill="#f6b26b")], unit=240, h=36, fs=26)}</div><p class="frame">{BOX}</p>',
             a="7/8", slide="Find 3/8 + 4/8.", strand="Fractions", when="last term"),
    ],
    prereq=[
        dict(q=f'<p class="big">6 × 7 = {SBOX}</p>', a="42", slide="6 × 7 = ___"),
        dict(q=f'<p class="big">10 × 45 = {SBOX}</p>', a="450", slide="10 × 45 = ___"),
        dict(q=f'<p class="big">36 ÷ 4 = {SBOX}</p>', a="9", slide="36 ÷ 4 = ___"),
    ],
    intro=dict(
        vocab=[("basic fact", "a times or divide fact we know: 9 × 5 = 45"), ("multiple of 10", "a number in the 10 times table: 40, 90"),
               ("product", "the answer when we multiply")],
        svg=counters(3, 4, 10, r=24),
        rule="Find the basic fact. Then say the place: 3 × 4 tens = 12 tens = 120.",
        stem="___ × ___ = ___, so ___ × ___ tens = ___ tens.",
    ),
    ido=[
        dict(prompt="Find 3 × 40.", svg=counters(3, 4, 10, r=24, cols=2),
             work=CF("3 × 4 = {B}", "3 × 4 tens = {B} tens", "3 × 40 = {B}"), a="12; 12 tens; 120"),
        dict(prompt="Find 90 × 50.", work=CF("9 × 5 = {B}") + TT(9, 5) + CF("90 × 50 = {B}"), a="45; 45 hundreds; 4,500"),
        dict(prompt="Find 300 ÷ 30.", work=CF("300 = 30 tens", "30 = 3 tens", "30 tens ÷ 3 tens = {B}", "300 ÷ 30 = {B}"), a="10; 10"),
    ],
    wedo=[
        dict(prompt="Find 4 × 60.", svg=counters(4, 6, 10, r=22, cols=2),
             work=CF("4 × 6 = {B}", "4 × 6 tens = {B} tens", "4 × 60 = {B}"), a="24; 24 tens; 240"),
        dict(prompt="Find 70 × 80.", work=CF("7 × 8 = {B}") + TT(7, 8) + CF("70 × 80 = {B}"), a="56; 56 hundreds; 5,600"),
        dict(prompt="Find 2,400 ÷ 6.", work=CF("24 ÷ 6 = {B}", "24 hundreds ÷ 6 = {B} hundreds", "2,400 ÷ 6 = {B}"), a="4; 4 hundreds; 400"),
        dict(prompt="Tiny says 50 × 40 = 200. Is Tiny right? Circle Yes or No.",
             work=choices(["Yes", "No"]) + TT(5, 4) + CF("50 × 40 = {B}"), a="No. 20 hundreds = 2,000."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 3 × 20.", svg=counters(3, 2, 10, r=26),
             work=CF("3 × 2 tens = {B} tens", "3 × 20 = {B}"), a="6 tens; 60"),
        dict(stars=1, prompt="Find 60 × 4.", work=CF("6 × 4 = {B}", "6 tens × 4 = {B} tens", "60 × 4 = {B}"), a="24; 24 tens; 240"),
        dict(stars=1, prompt="Find 80 ÷ 4.", work=CF("8 ÷ 4 = {B}", "8 tens ÷ 4 = {B} tens", "80 ÷ 4 = {B}"), a="2; 2 tens; 20"),
        dict(stars=2, prompt="Find 40 × 30.", work=CF("4 × 3 = {B}") + TT(4, 3) + CF("40 × 30 = {B}"), a="12; 12 hundreds; 1,200"),
        dict(stars=2, prompt="Find 3,500 ÷ 7.", work=CF("35 ÷ 7 = {B}", "35 hundreds ÷ 7 = {B} hundreds", "3,500 ÷ 7 = {B}"), a="5; 5 hundreds; 500"),
        dict(stars=2, prompt="Find 50 × 60.", work=CF("5 × 6 = {B}") + TT(5, 6) + CF("50 × 60 = {B}"), a="30; 30 hundreds; 3,000"),
        dict(stars=3, prompt="Find 4,800 ÷ 80.", work=CF("48 ÷ 8 = {B}", "480 tens ÷ 8 tens = {B}", "4,800 ÷ 80 = {B}"), a="6; 60; 60"),
        dict(stars=3, multistep=False, prompt="There are 30 boxes. Each box has 40 pens. Find how many pens.",
             work=CF("3 × 4 = {B}", "30 × 40 = {B} pens"), a="12; 1,200 pens"),
    ],
    exit=[
        dict(prompt="Find 70 × 60.", work=CF("7 × 6 = {B}") + TT(7, 6) + CF("70 × 60 = {B}"), a="42; 42 hundreds; 4,200"),
        dict(prompt="Find 5,400 ÷ 90.", work=CF("54 ÷ 9 = {B}", "540 tens ÷ 9 tens = {B}", "5,400 ÷ 90 = {B}"), a="6; 60; 60"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 4.NBT.A.1, 4.NBT.B.5, 4.NBT.B.6"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Use the basic fact, then say the place: “9 × 5 = 45, so 9 tens × 5 tens = 45 hundreds = 4,500.”</p>
<div class="dnm"><b>Do not miss:</b> tens × tens = hundreds; when the basic fact ends in 0 (5 × 4 = 20) the answer is 2,000, not 200. Never say “add zeros”: say the place.</div>
<h4>Key model</h4><p>Place value counters in equal groups (3 groups of 4 tens = 12 tens), then the 3-line working: fact, place, answer.</p>
<h4>Avoid</h4><p>Column multiplication and long division (later lessons).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: divide, compare, subtract, fractions.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>A times fact: 6 × 7.</li><li>Multiply by 10.</li><li>A division fact: 36 ÷ 4.</li></ul>
<div class="dnm"><b>Gate:</b> if the facts are not secure, give a multiplication chart for the whole lesson.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>basic fact</b> = a times or divide fact we know: 9 × 5 = 45</li><li><b>multiple of 10</b> = a number in the 10 times table: 40, 90</li><li><b>product</b> = the answer when we multiply</li></ul>
<h4>Teacher words</h4><ul><li>“What is the basic fact?”</li><li>“Tens times ones is tens. Tens times tens is hundreds.”</li></ul>
<h4>Routine</h4><p>Line 1: the fact. Line 2: say the place. Line 3: write the number. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>3 × 40 with counters: 12 tens.</li><li>90 × 50: 45 hundreds.</li><li>300 ÷ 30: 30 tens ÷ 3 tens = 10.</li></ol>
<h4>Watch for</h4><ul><li><b>450 for 90 × 50</b> (only one place): “Tens times tens. What place is that?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says the basic fact, B says the place; both write line 3.</p>
<h4>Watch for</h4><ul><li><b>Tiny's 200</b>: “5 × 4 = 20. 20 hundreds is 2,000.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Multiplication charts on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: one × and one ÷. Leave the ★★★ problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>70 × 60 = 4,200. Shows: tens × tens = hundreds.</li><li>5,400 ÷ 90 = 60. Shows: divides tens by tens.</li></ul>
<h4>Show call</h4><p>Show 60 × 50 = 300. “What is the basic fact? What place?”</p>""",
    "Sheet": sheet_guide("“The basic fact is ___ × ___ = ___.” “___ tens × ___ tens = ___ hundreds.” “The product is ___.”", "Multiplication charts, place value counters (10 and 100), place value charts."),
}
L["warm_guide"] = warm_guide(["divide", "compare", "subtract", "fractions"], "Give a multiplication chart for box 1 and fraction strips for box 4.")
L["learn_guide"] = _gd(
    intro="In this lesson we will use basic facts to multiply and divide multiples of 10.",
    point="Find the basic fact, then say the place: 3 × 4 tens = 12 tens = 120.",
    ell="Pre-teach basic fact, multiple of 10, product. Frame: “___ × ___ tens = ___ tens.”",
    student="“3 × 4 = 12, so 3 × 4 tens = 12 tens. That is 120.” Choral, partner, alone.",
    tier2="EE access (M.EE.4.OA.4): make 3 groups of 4 ten counters on the table and count the tens.",
    watch="Students who write 12 or 1,200 for 3 × 40. Response: “12 what? 12 tens.”")

finish(L, {
    "prereq": [
        dict(intro="We find 6 × 7.", point="6 × 7 is 6 groups of 7. The chart shows the total: 42. We use this fact again for 60 × 70.", steps=["Find column 6.", "Go down to row 7.", "Read 42."],
             ell="Frame: “6 × 7 = ___.”", tier2="Multiplication chart: read down the column.",
             watch="Writing 48. Response: “Count in 6s: 6, 12 ... 42.”", tools=[MC(6, 7)]),
        dict(intro="We find 10 × 45.", point="Each digit moves one place to the left: 450.", steps=["4 tens become 4 hundreds.", "5 ones become 5 tens.", "Write 450."],
             ell="Frame: “10 × 45 = ___.”", tier2="Place value chart with counters.",
             watch="Writing 4,500. Response: “× 10 is one place.”", tools=[CT(450, ("H", "T", "O"))]),
        dict(intro="We find 36 ÷ 4.", point="Divide is the inverse of multiply: 36 shared into 4 equal groups is 9 each, because 4 × 9 = 36.", steps=["Think: 4 × ___ = 36.", "4 × 9 = 36.", "Write 9."],
             ell="Frame: “36 ÷ 4 = ___ because 4 × ___ = 36.”", tier2="Count in 4s to 36 on the chart.",
             watch="Writing 8. Response: “Check: 4 × 8 = 32.”", tools=[MC(4, 9)],
             stuck="Gate: if facts are slow, keep the chart out all lesson."),
    ],
    "ido": [
        dict(intro="We find 3 × 40 with counters.", point="3 groups of 4 tens = 12 tens = 120.",
             steps=["Basic fact: 3 × 4 = 12.", "Say the place: 12 tens.", "12 tens = 120."],
             say="“Each counter is 10. 3 groups of 4 tens.”", student="“3 × 4 tens = 12 tens. That is 120.”",
             ell="Point to each ten counter. Frame: “___ groups of ___ tens.”", tier2="Build it with real ten counters.",
             watch="Writing 12. Response: “12 what? 12 tens.”", tools=[{"k": "equalgroups", "groups": 3, "each": 40}]),
        dict(intro="We find 90 × 50.", point="9 × 5 = 45, and tens × tens = hundreds: 4,500.",
             steps=["Basic fact: 9 × 5 = 45.", "Tens × tens = hundreds.", "45 hundreds = 4,500."],
             say="“Tens times tens is hundreds.”", student="“9 tens × 5 tens = 45 hundreds = 4,500.”",
             ell="Frame: “___ tens × ___ tens = ___ hundreds.”", tier2="Show 10 × 10 = 100 first: 1 ten × 1 ten = 1 hundred.",
             watch="Writing 450. Response: “Tens times tens. What place?”", tools=[MC(9, 5), CT(4500)]),
        dict(intro="We find 300 ÷ 30.", point="300 is 30 tens and 30 is 3 tens. 10 groups of 3 tens make 30 tens, so 300 ÷ 30 = 10, the same as 30 ÷ 3.",
             steps=["300 is 30 tens.", "30 is 3 tens.", "30 tens ÷ 3 tens = 10."],
             say="“How many groups of 3 tens in 30 tens?”", student="“300 ÷ 30 = 10.”",
             ell="Frame: “___ tens ÷ ___ tens = ___.”", tier2="Count in 30s: 30, 60 ... 300. 10 jumps.",
             watch="Writing 100 or 1. Response: “How many 30s make 300?”", tools=[{"k": "numberline", "from": 0, "to": 300, "step": 30, "labels": "all"}]),
    ],
    "wedo": [
        dict(intro="We find 4 × 60.", point="4 × 6 tens = 24 tens = 240.", steps=["4 × 6 = 24.", "24 tens.", "240."],
             ell="Partners: A says the fact, B says the place.", tier2="Count the ten counters in the picture.",
             watch="Writing 24. Response: “24 tens.”", tools=[{"k": "equalgroups", "groups": 4, "each": 60}]),
        dict(intro="We find 70 × 80.", point="7 × 8 = 56; 56 hundreds = 5,600.", steps=["7 × 8 = 56.", "Tens × tens = hundreds.", "5,600."],
             ell="Frame: “___ tens × ___ tens = ___ hundreds.”", tier2="Multiplication chart for 7 × 8.",
             watch="Writing 560. Response: “What place? Hundreds.”", tools=[MC(7, 8)]),
        dict(intro="We find 2,400 ÷ 6.", point="24 hundreds ÷ 6 = 4 hundreds = 400.", steps=["24 ÷ 6 = 4.", "24 hundreds ÷ 6 = 4 hundreds.", "400."],
             ell="Frame: “___ hundreds ÷ ___ = ___ hundreds.”", tier2="Share 24 hundred counters into 6 groups.",
             watch="Writing 40. Response: “24 hundreds ÷ 6 is 4 hundreds.”", tools=[CT(2400)]),
        dict(intro="We check what Tiny says.", point="5 × 4 = 20; 20 hundreds = 2,000. Tiny is not right.",
             steps=["5 × 4 = 20.", "Tens × tens = hundreds.", "20 hundreds = 2,000.", "Circle No."],
             say="“The fact ends in 0. Say the place.”", student="“No. 50 × 40 = 2,000.”",
             ell="Frame: “I do not agree because ___.”", tier2="Place value chart: 20 hundred counters exchange for 2 thousands.",
             watch="Agreeing because 200 has a 2. Response: “20 hundreds. How many is that?”", tools=[CT(2000)]),
    ],
    "youdo": [
        dict(intro="Find 3 × 20.", point="3 × 2 tens = 6 tens = 60.", steps=["1. Count the ten counters.", "2. 3 × 2 tens = 6 tens.", "3. Write 60."],
             tell="“Each counter is 10.”", ell="Frame: “3 × 2 tens = ___ tens.”", tier2="Real counters.",
             watch="Writing 6. Response: “6 tens.”", tools=[{"k": "equalgroups", "groups": 3, "each": 20}]),
        dict(intro="Find 60 × 4.", point="6 × 4 = 24; 24 tens = 240.", steps=["1. Basic fact: 6 × 4.", "2. Say the place: tens.", "3. Write 240."],
             tell="“Tens × ones = tens.”", ell="Frame: “6 tens × 4 = ___ tens.”", tier2="Multiplication chart.",
             watch="Writing 2,400. Response: “Only one ten. Tens.”", tools=[MC(6, 4)]),
        dict(intro="Find 80 ÷ 4.", point="8 tens ÷ 4 = 2 tens = 20.", steps=["1. Basic fact: 8 ÷ 4 = 2.", "2. 8 tens ÷ 4 = 2 tens.", "3. Write 20."],
             tell="“Divide the tens.”", ell="Frame: “8 tens ÷ 4 = ___ tens.”", tier2="Share 8 ten counters into 4 groups.",
             watch="Writing 2. Response: “2 tens.”", tools=[{"k": "equalgroups", "groups": 4, "each": 20}]),
        dict(intro="Find 40 × 30.", point="4 × 3 = 12; 12 hundreds = 1,200.", steps=["1. Basic fact: 4 × 3.", "2. Tens × tens = hundreds.", "3. Write 1,200."],
             tell="“Two tens: the answer is hundreds.”", ell="Frame: “4 tens × 3 tens = ___ hundreds.”", tier2="Chart for 4 × 3.",
             watch="Writing 120. Response: “Tens × tens. What place?”", tools=[MC(4, 3)]),
        dict(intro="Find 3,500 ÷ 7.", point="35 hundreds ÷ 7 = 5 hundreds = 500.", steps=["1. Basic fact: 35 ÷ 7.", "2. Say hundreds.", "3. Write 500."],
             tell="“3,500 is 35 hundreds.”", ell="Frame: “35 hundreds ÷ 7 = ___ hundreds.”", tier2="Chart: 7 × 5 = 35.",
             watch="Writing 50. Response: “5 hundreds.”", tools=[MC(7, 5), CT(3500)]),
        dict(intro="Find 50 × 60.", point="5 × 6 = 30; 30 hundreds = 3,000.", steps=["1. Basic fact: 5 × 6 = 30.", "2. 30 hundreds.", "3. Write 3,000."],
             tell="“The fact ends in 0. Keep it.”", ell="Frame: “5 tens × 6 tens = ___ hundreds.”", tier2="Place value chart: 30 hundreds.",
             watch="Writing 300. Response: “30 hundreds is 3,000.”", tools=[MC(5, 6), CT(3000)]),
        dict(intro="Find 4,800 ÷ 80.", point="4,800 is 480 tens and 80 is 8 tens. 480 ÷ 8 = 60, so 60 groups of 80 make 4,800.", steps=["1. Basic fact: 48 ÷ 8 = 6.", "2. 480 tens ÷ 8 tens = 60.", "3. Write 60."],
             tell="“Make both numbers tens.”", ell="Frame: “___ tens ÷ ___ tens = ___.”", tier2="Count in 80s: 80, 160 ... check 60 × 80.",
             watch="Writing 6 or 600. Response: “Check: 60 × 80 = 4,800.”", tools=[MC(8, 6)], reveals="Divides tens by tens."),
        dict(intro="Find how many pens in 30 boxes of 40.", point="30 × 40 = 1,200 pens.", steps=["1. Multiply: 30 × 40.", "2. Basic fact: 3 × 4 = 12.", "3. 12 hundreds = 1,200."],
             tell="“Each box has 40. There are 30 boxes.”", ell="Frame: “There are ___ pens.”", tier2="Draw 3 boxes of 4 first, then say tens.",
             watch="Adding: 70. Response: “Equal groups: multiply.”", tools=[{"k": "barmodel", "mode": "equal", "groups": 30, "each": 40, "total": "?"}],
             reveals="Uses the method in a word problem."),
    ],
    "exit": [
        dict(intro="Find 70 × 60.", point="7 tens × 6 tens = 42 hundreds, because 1 ten × 1 ten = 1 hundred. 42 hundreds = 4,200.", ell="Read aloud. Frame: “___ tens × ___ tens = ___ hundreds.”", tier2="Allow a multiplication chart.",
             watch="Writing 420. Response: “Tens × tens.”", reveals="Tens × tens = hundreds.", tools=[MC(7, 6)]),
        dict(intro="Find 5,400 ÷ 90.", point="5,400 is 540 tens and 90 is 9 tens. 60 groups of 9 tens make 540 tens, so 5,400 ÷ 90 = 60.", ell="Frame: “___ tens ÷ ___ tens = ___.”", tier2="Allow a multiplication chart.",
             watch="Writing 6 or 600. Response: “Check: 60 × 90.”", reveals="Divides with basic facts.", tools=[MC(9, 6)]),
    ],
})
