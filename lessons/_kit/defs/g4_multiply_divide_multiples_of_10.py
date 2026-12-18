"""G4 · Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30). Custom CCSS lesson #34
(4.NBT.A.1, 4.NBT.B.5, 4.NBT.B.6). No White Rose step exists. Sources: the CCSS standards (place value understanding to
multiply and divide; 4.NBT.A.1 example 700 ÷ 70 = 10) and the Essential Elements M.EE.4.OA.4 (show one way to find a
product) and M.EE.5.NBT.6 (division as fair and equal shares) for the Tier 2 access notes. Method: the basic fact, then
say the place: 9 tens × 5 tens = 45 hundreds (never “add zeros”). Pictures: place value counters in equal groups."""
from lessons import BOX, SBOX, choices, _gd
_gdk = _gd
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
        dict(q='<p class="big">604 − 278 =</p>', a="326", slide="604 − 278 = ___", strand="Add and subtract", when="earlier grade", calc=True),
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
        dict(prompt="Ebtisam says 50 × 40 = 200. Circle Yes or No.",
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
        dict(stars=3, multistep=False, prompt="There are 30 boxes. Each box has 40 pens. How many pens in all?",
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
<h4>Watch for</h4><ul><li><b>Ebtisam's 200</b>: “5 × 4 = 20. 20 hundreds is 2,000.”</li></ul>""",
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

NOTES = {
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
        dict(intro="We check what Ebtisam says.", point="5 × 4 = 20; 20 hundreds = 2,000. Ebtisam is not right.",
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
        dict(intro="We find the pens in 30 boxes of 40.", point="30 × 40 = 1,200 pens.", steps=["1. Multiply: 30 × 40.", "2. Basic fact: 3 × 4 = 12.", "3. 12 hundreds = 1,200."],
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
}


# ---- 26 Nov (QA qw7): Visual / concrete support card on every problem; warm-up wording and tools (pre-loaded)
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e, "total": g * e}
AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
SUP = {
    "prereq": [
        S(["Make 6 rows of 7 counters.", "Count 5 rows: 35. Add 1 more row: 42."], ["Draw a 6 by 7 array.", "Split it after 5 rows: 35 + 7."],
          "“6 groups of 7 is 42.”", [AR(6, 7), MC(6, 7)]),
        S(["Build 45 with 4 ten counters and 5 one counters.", "Make each counter 10 times as much: 4 hundreds, 5 tens.", "Read 450."],
          ["Draw an H T O chart. Write 4 5 in T O.", "Draw arrows: each digit moves 1 place left: 4 5 0."], "“10 times as much: each digit moves 1 place to the left.”",
          [CT(45, ("H", "T", "O")), CT(450, ("H", "T", "O"))]),
        S(["Share 36 counters into 4 groups, 1 at a time.", "Count 1 group: 9."], ["Draw 4 circles. Put dots in turn until 36 are used: 9 each."],
          "“4 × 9 = 36, so 36 ÷ 4 = 9.”", [EG(4, 9), MC(4, 9)]),
    ],
    "ido": [
        S(["Make 3 groups of 4 ten counters.", "Count the ten counters: 12 tens.", "Count in tens: 10, 20 ... 120."],
          ["Draw 3 circles with 4 tens in each.", "Write 12 tens = 120."], "“3 × 4 = 12, so 3 × 4 tens = 12 tens.”", [EG(3, 40), CT(120, ("H", "T", "O"))]),
        S(["Make 9 rows of 5 hundred counters (1 ten × 1 ten = 1 hundred).", "Count: 45 hundreds.", "Exchange 40 hundreds for 4 thousands: 4,500."],
          ["Draw an area model 90 by 50 split into 10 by 10 squares: 9 by 5 squares.", "Each square is 100. 45 squares: 4,500."],
          "“Tens times tens is hundreds.”", [{"k": "array", "rows": 9, "cols": 5, "showTotal": True}, CT(4500)]),
        S(["Build 300 as 30 ten counters.", "Make groups of 3 ten counters (30).", "Count the groups: 10."], ["Number line 0 to 300 in jumps of 30.", "Count the jumps: 10."],
          "“How many groups of 30 in 300?”", [{"k": "numberline", "from": 0, "to": 300, "step": 30, "labels": "all"}, {"k": "equalgroups", "groups": 10, "each": 30, "total": 300}]),
    ],
    "wedo": [
        S(["Make 4 groups of 6 ten counters.", "Count the tens: 24 tens = 240."], ["Draw 4 circles with 6 tens in each.", "Write 24 tens = 240."],
          "“4 × 6 = 24, so 4 × 6 tens = 24 tens.”", [EG(4, 60), CT(240, ("H", "T", "O"))]),
        S(["Make 7 rows of 8 hundred counters.", "Count: 56 hundreds.", "Exchange 50 hundreds for 5 thousands: 5,600."],
          ["Area model 70 by 80: 7 by 8 squares of 100.", "56 squares of 100: 5,600."], "“7 tens × 8 tens = 56 hundreds.”", [{"k": "array", "rows": 7, "cols": 8, "showTotal": True}, CT(5600)]),
        S(["Build 2,400 as 24 hundred counters.", "Share them into 6 groups.", "Each group: 4 hundreds = 400."], ["Draw 6 circles. Share 24 hundreds: 4 hundreds in each."],
          "“24 ÷ 6 = 4, so 24 hundreds ÷ 6 = 4 hundreds.”", [{"k": "equalgroups", "groups": 6, "each": 400, "total": 2400}, CT(2400)]),
        S(["Make 5 rows of 4 hundred counters: 20 hundreds.", "Exchange 10 hundreds for 1 thousand, 2 times: 2,000."],
          ["Area model 50 by 40: 5 by 4 squares of 100.", "20 squares of 100 is 2,000, not 200."], "“5 × 4 = 20. 20 hundreds is 2,000.”",
          [{"k": "array", "rows": 5, "cols": 4, "showTotal": True}, CT(2000)]),
    ],
    "youdo": [
        S(["Make 3 groups of 2 ten counters.", "Count in tens: 10, 20 ... 60."], ["Draw 3 circles with 2 tens each.", "6 tens = 60."], "“3 × 2 tens = 6 tens.”", [EG(3, 20)]),
        S(["Make 4 groups of 6 ten counters.", "Count: 24 tens = 240."], ["Draw 4 circles with 6 tens in each."], "“6 tens × 4 = 24 tens.”", [EG(4, 60), CT(240, ("H", "T", "O"))]),
        S(["Build 80 as 8 ten counters.", "Share them into 4 groups: 2 tens each.", "2 tens = 20."], ["Draw 4 circles. Share 8 tens: 2 tens in each."],
          "“8 ÷ 4 = 2, so 8 tens ÷ 4 = 2 tens.”", [EG(4, 20), MC(4, 2)]),
        S(["Make 4 rows of 3 hundred counters.", "Count: 12 hundreds = 1,200."], ["Area model 40 by 30: 4 by 3 squares of 100.", "12 squares: 1,200."],
          "“4 tens × 3 tens = 12 hundreds.”", [{"k": "array", "rows": 4, "cols": 3, "showTotal": True}, CT(1200)]),
        S(["Build 3,500 as 35 hundred counters.", "Share them into 7 groups.", "Each group: 5 hundreds = 500."], ["Draw 7 circles. Share 35 hundreds: 5 in each."],
          "“35 ÷ 7 = 5, so 35 hundreds ÷ 7 = 5 hundreds.”", [{"k": "equalgroups", "groups": 7, "each": 500, "total": 3500}, CT(3500)]),
        S(["Make 5 rows of 6 hundred counters: 30 hundreds.", "Exchange 30 hundreds for 3 thousands: 3,000."], ["Area model 50 by 60: 5 by 6 squares of 100.", "30 squares: 3,000."],
          "“5 × 6 = 30. 30 hundreds is 3,000.”", [{"k": "array", "rows": 5, "cols": 6, "showTotal": True}, CT(3000)]),
        S(["Build 4,800 as 480 tens: use 48 hundred counters.", "Make groups of 80 (8 tens): each hundred counter is 10 tens.", "Count: 60 groups. Check 60 × 80 = 4,800."],
          ["Number line 0 to 4,800 in jumps of 800.", "6 jumps of 800 = 60 jumps of 80."], "“How many groups of 80 in 4,800? Check by multiplying.”",
          [{"k": "numberline", "from": 0, "to": 4800, "step": 800, "labels": "all"}, MC(8, 6)]),
        S(["Make 3 groups of 4 ten counters: 3 boxes of 40.", "Now 30 boxes is 10 times as many: 12 hundreds."], ["Bar model: 30 equal parts of 40.", "Area model 30 by 40: 3 by 4 squares of 100."],
          "“Equal groups: 30 boxes of 40. Multiply.”", [{"k": "barmodel", "mode": "equal", "groups": 30, "each": 40, "total": "?", "unit": "pens", "answer": 1200},
                                                    {"k": "array", "rows": 3, "cols": 4, "showTotal": True}]),
    ],
    "exit": [
        S(["Make 7 rows of 6 hundred counters.", "Count: 42 hundreds = 4,200."], ["Area model 70 by 60: 7 by 6 squares of 100."], "“7 tens × 6 tens = 42 hundreds.”",
          [{"k": "array", "rows": 7, "cols": 6, "showTotal": True}, CT(4200)]),
        S(["Build 5,400 as 54 hundred counters (540 tens).", "Make groups of 9 tens.", "Count: 60 groups. Check 60 × 90 = 5,400."],
          ["Number line 0 to 5,400 in jumps of 900: 6 jumps.", "6 jumps of 900 = 60 jumps of 90."], "“540 tens ÷ 9 tens = 60.”",
          [{"k": "numberline", "from": 0, "to": 5400, "step": 900, "labels": "all"}, MC(9, 6)]),
    ],
}
for _sec, _l in SUP.items():
    for _d, _s in zip(NOTES[_sec], _l): _d["support"] = _s
finish(L, NOTES)

L["warm4_guides"] = [
    _gd(intro="In this box we divide 56 by 8.", steps=["Think: 8 × ___ = 56.", "8 × 7 = 56.", "Write 7."],
        point="Divide is the inverse of multiply. 56 shared into 8 equal groups is 7 each, because 8 × 7 = 56.", ell="Frame: “56 ÷ 8 = 7 because 8 × 7 = 56.”",
        tier2="Count in 8s on the chart: 8, 16 ... 56. Count the jumps.", watch="Writing 6 or 8. Response: “Check: 8 × 6 = 48.”",
        tools=[{"k": "multchart", "col": 8, "hit": [7, 8]}, EG(8, 7)],
        support=S(["Share 56 counters into 8 groups.", "Count 1 group: 7."], ["Draw 8 circles. Share dots until 56 are used."], "“8 groups of 7 make 56.”", [EG(8, 7)])),
    _gdk(intro="In this box we compare 45,099 and 45,909.", steps=["Line up the digits in a chart.", "Ten thousands and thousands are the same: 45.", "Hundreds: 0 is less than 9. Write &lt;."],
         point="Compare from the greatest place. The first place that is different decides.", ell="Frame: “45,099 is less than 45,909.”",
         tier2="Write both numbers in a place value chart, one above the other.", watch="Writing &gt; because 99 looks big. Response: “Which place do we check first?”",
         tools=[{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "45,099"}, {"k": "compare", "a": 45099, "b": 45909}],
         support=S(["Build both numbers with place value counters.", "Compare the hundreds: 0 and 9."], ["Number line 45,000 to 46,000 in 100s.", "45,099 is left of 45,909."],
                   "“The hundreds are different. 0 hundreds is less than 9 hundreds.”",
                   [{"k": "numberline", "from": 45000, "to": 46000, "step": 100, "labels": "ends", "marks": [45099, 45909]}, {"k": "compare", "a": 45099, "b": 45909}])),
    _gd(intro="In this box we subtract 604 − 278.", steps=["Ones: 4 − 8. No tens: exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "Ones 14 − 8 = 6. Tens 9 − 7 = 2. Hundreds 5 − 2 = 3.", "Write 326."],
        point="When a place does not have enough, we exchange from the next place. The number stays the same: only its parts change.", ell="Frame: “604 − 278 = 326.”",
        tier2="Use base 10 to build 604 and take away 278.", watch="Writing 474 (took 4 from 8). Response: “Start with 604. Exchange.”",
        tools=[{"k": "column", "op": "-", "a": 604, "b": 278}],
        support=S(["Build 604 with base 10.", "Exchange 1 hundred for 10 tens, 1 ten for 10 ones.", "Take away 278. Count: 326."],
                  ["Number line: 278 to 300 is 22, 300 to 600 is 300, 600 to 604 is 4.", "22 + 300 + 4 = 326."], "“Exchange, then subtract each place.”",
                  [{"k": "column", "op": "-", "a": 604, "b": 278}, {"k": "numberline", "from": 270, "to": 610, "step": 10, "labels": "ends", "open": True, "jumps": [[278, 300, "22"], [300, 600, "300"], [600, 604, "4"]]}])),
    _gd(intro="In this box we add 3 eighths and 4 eighths.", steps=["The parts are eighths.", "Add the numerators: 3 + 4 = 7.", "Write 7 eighths."],
        point="Same-size parts: we count them. 3 eighths and 4 eighths make 7 eighths. The denominator stays 8.", ell="Frame: “3 eighths + 4 eighths = 7 eighths.”",
        tier2="Fraction strips: lay 3 eighths and 4 eighths together.", watch="Writing 7 sixteenths. Response: “Are the parts still eighths?”",
        tools=[{"k": "fractionbar", "den": 8, "shaded": 7}],
        support=S(["Lay 3 eighth strips and 4 eighth strips on a whole strip.", "Count: 7 eighths."], ["Draw a bar in 8 parts. Shade 3, then 4 more."],
                  "“Eighths plus eighths make eighths.”", [{"k": "fractionbar", "den": 8, "shaded": 7}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}, {"k": "equalgroups", "groups": 8, "each": 7, "total": 56}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "45,099"}, {"k": "arrowcards", "n": 45099, "split": True}, {"k": "numberline", "from": 45000, "to": 46000, "step": 100, "labels": "ends", "marks": [45099, 45909]}],
        [{"k": "column", "op": "-", "a": 604, "b": 278}, {"k": "base10", "a": 604, "b": 278, "op": "-"}, {"k": "pvchart", "digits": "604"}],
        [{"k": "fractionbar", "den": 8, "shaded": 7}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "3/8"}], "jumps": [["3/8", "7/8", "+4/8"]]}, {"k": "fractionstrips", "dens": [1, 8], "line": "7/8"}],
    ],
    "prereq": [
        [{"k": "multchart", "col": 6, "row": 7}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 6}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 450}, {"k": "arrowcards", "n": 450, "split": True}, {"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": "ends", "marks": [450]}],
        [{"k": "multchart", "col": 4, "row": 9}, {"k": "pvchart", "digits": "36"}, {"k": "array", "rows": 4, "cols": 9, "showTotal": True}],
    ],
    "ido": [
        [{"k": "equalgroups", "groups": 3, "each": 40}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 120}, {"k": "array", "rows": 40, "cols": 3, "showTotal": True}],
        [{"k": "multchart", "col": 9, "row": 5}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4500}, {"k": "array", "rows": 9, "cols": 5, "showTotal": True}],
        [{"k": "numberline", "from": 0, "to": 300, "step": 30, "labels": "all"}, {"k": "pvchart", "digits": "300"}, {"k": "barmodel", "mode": "share", "total": 300, "groups": 30, "each": "?", "answer": 10}],
    ],
    "wedo": [
        [{"k": "equalgroups", "groups": 4, "each": 60}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 240}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 60, "total": 240}],
        [{"k": "multchart", "col": 7, "row": 8}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 5600}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2400}, {"k": "arrowcards", "n": 2400, "split": True}, {"k": "numberline", "from": 2000, "to": 3000, "step": 100, "labels": "ends", "marks": [2400]}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2000}, {"k": "multchart", "col": 4, "hit": [5, 4]}, {"k": "array", "rows": 5, "cols": 4, "showTotal": True}],
    ],
    "youdo": [
        [{"k": "equalgroups", "groups": 3, "each": 20}, {"k": "array", "rows": 20, "cols": 3, "showTotal": True}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 20, "total": 60}],
        [{"k": "multchart", "col": 6, "row": 4}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 240}, {"k": "equalgroups", "groups": 4, "each": 60, "total": 240}],
        [{"k": "equalgroups", "groups": 4, "each": 20}, {"k": "pvchart", "digits": "80"}, {"k": "multchart", "col": 4, "row": 2}],
        [{"k": "multchart", "col": 4, "row": 3}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 1200}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}],
        [{"k": "multchart", "col": 7, "row": 5}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3500}, {"k": "equalgroups", "groups": 7, "each": 500, "total": 3500}],
        [{"k": "multchart", "col": 5, "row": 6}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 3000}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}],
        [{"k": "multchart", "col": 8, "row": 6}, {"k": "pvchart", "digits": "4,800"}, {"k": "countingstick", "step": 8}],
        [{"k": "barmodel", "mode": "equal", "groups": 30, "each": 40, "total": "?"}, {"k": "multchart", "col": 4, "hit": [3, 4]}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}],
    ],
    "exit": [
        [{"k": "multchart", "col": 7, "row": 6}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4200}, {"k": "array", "rows": 7, "cols": 6, "showTotal": True}],
        [{"k": "multchart", "col": 9, "row": 6}, {"k": "pvchart", "digits": "5,400"}, {"k": "countingstick", "step": 9}],
    ],
})
_sst(L, {
    "warm": [
        ([{"k": "sharemat", "total": 56, "groups": 8, "mode": "share", "answer": 7}, {"k": "equalgroups", "groups": 8, "each": 7, "total": 56}], {"k": "array", "rows": 7, "cols": 8, "showTotal": True}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "45,099"}, {"k": "numberline", "from": 45000, "to": 46000, "step": 100, "labels": "ends", "marks": [45099, 45909]}),
        ([{"k": "base10", "a": 604, "b": 278, "op": "-"}, {"k": "pvchart", "digits": "604"}], {"k": "numberline", "from": 270, "to": 610, "step": 10, "labels": "ends", "open": True, "jumps": [[278, 300, "22"], [300, 600, "300"], [600, 604, "4"]]}),
        ([{"k": "fractionstrips", "dens": [1, 8], "line": "7/8"}, {"k": "fractionbar", "den": 8, "shaded": 7}], {"k": "fractionbar", "den": 8, "shaded": 7}),
    ],
    "prereq": [
        ({"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 45}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 45}),
        ([{"k": "sharemat", "total": 36, "groups": 4, "mode": "share", "answer": 9}, {"k": "equalgroups", "groups": 4, "each": 9, "total": 36}], {"k": "array", "rows": 4, "cols": 9, "showTotal": True}),
    ],
    "ido": [
        ({"k": "equalgroups", "groups": 3, "each": 40, "total": 120}, {"k": "equalgroups", "groups": 3, "each": 40, "total": 120}),
        ({"k": "array", "rows": 9, "cols": 5, "showTotal": True}, [{"k": "areamodel", "a": 90, "b": 50, "split": "place"}, {"k": "array", "rows": 9, "cols": 5, "showTotal": True}]),
        ({"k": "equalgroups", "groups": 10, "each": 30, "total": 300}, {"k": "numberline", "from": 0, "to": 300, "step": 30, "labels": "all"}),
    ],
    "wedo": [
        ({"k": "equalgroups", "groups": 4, "each": 60, "total": 240}, {"k": "equalgroups", "groups": 4, "each": 60, "total": 240}),
        ({"k": "array", "rows": 7, "cols": 8, "showTotal": True}, [{"k": "areamodel", "a": 70, "b": 80, "split": "place"}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}]),
        ({"k": "equalgroups", "groups": 6, "each": 400, "total": 2400}, {"k": "equalgroups", "groups": 6, "each": 400, "total": 2400}),
        ({"k": "array", "rows": 5, "cols": 4, "showTotal": True}, [{"k": "areamodel", "a": 50, "b": 40, "split": "place"}, {"k": "array", "rows": 5, "cols": 4, "showTotal": True}]),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 3, "each": 20, "total": 60}, {"k": "equalgroups", "groups": 3, "each": 20, "total": 60}),
        ({"k": "equalgroups", "groups": 4, "each": 60, "total": 240}, {"k": "equalgroups", "groups": 4, "each": 60, "total": 240}),
        ({"k": "equalgroups", "groups": 4, "each": 20, "total": 80}, {"k": "equalgroups", "groups": 4, "each": 20, "total": 80}),
        ({"k": "array", "rows": 4, "cols": 3, "showTotal": True}, [{"k": "areamodel", "a": 40, "b": 30, "split": "place"}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}]),
        ({"k": "equalgroups", "groups": 7, "each": 500, "total": 3500}, {"k": "equalgroups", "groups": 7, "each": 500, "total": 3500}),
        ({"k": "array", "rows": 5, "cols": 6, "showTotal": True}, [{"k": "areamodel", "a": 50, "b": 60, "split": "place"}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}]),
        ({"k": "barmodel", "mode": "share", "total": 4800, "groups": 80, "each": "?", "answer": 60}, {"k": "numberline", "from": 0, "to": 4800, "step": 800, "labels": "all"}),
        ({"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "grid", "cols": 4, "rows": 3}),
    ],
    "exit": [
        ({"k": "array", "rows": 7, "cols": 6, "showTotal": True}, [{"k": "areamodel", "a": 70, "b": 60, "split": "place"}, {"k": "array", "rows": 7, "cols": 6, "showTotal": True}]),
        ({"k": "barmodel", "mode": "share", "total": 5400, "groups": 90, "each": "?", "answer": 60}, {"k": "numberline", "from": 0, "to": 5400, "step": 900, "labels": "all"}),
    ],
})
# ---- end best tools ----


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402
# decision 7: a partly worked We Do 1 (the I Do 1 type): the basic fact and the place are done; students write the number
add_problem(L, "wedo", dict(prompt="Find 3 × 50.", svg=counters(3, 5, 10, r=22, cols=3),
                            work=CF("3 × 5 = 15", "3 × 5 tens = 15 tens", "3 × 50 = {B}"), a="150",
                            notes="Partly worked: the basic fact and the place are done (15 tens). Students write the number."),
            dict(intro="In this problem we finish the last step.", point="The basic fact is done: 3 × 5 = 15. The place is done: 15 tens. Students write 15 tens as a number: 150.",
                 steps=["Read the first 2 lines: 3 × 5 = 15. 3 × 5 tens = 15 tens.", "Count the ten counters in 10s: 10, 20 ... 150.", "Students write 150."],
                 say="“The fact is done. 15 tens. What number is 15 tens?”", student="“3 × 50 = 150.”",
                 ell="Frame: “15 tens is ___.”", tier2="Count real ten counters in 10s.",
                 watch="Writing 15. Response: “15 what? 15 tens.”",
                 stuck="Reteach the prerequisite: 10 times as much. 15 ones are 15; 15 tens are 150. Build both with counters.",
                 tools=[{"k": "equalgroups", "groups": 3, "each": 50}]),
            S(["Make 3 groups of 5 ten counters.", "Count the tens: 15 tens = 150."], ["Draw 3 circles with 5 tens in each.", "Write 15 tens = 150."],
              "“3 × 5 = 15, so 3 × 5 tens = 15 tens.”", [EG(3, 50), CT(150, ("H", "T", "O"))]),
            best=[{"k": "equalgroups", "groups": 3, "each": 50}, CT(150, ("H", "T", "O")), MC(3, 5)],
            tools=(EG(3, 50), CT(150, ("H", "T", "O"))), at=0)
# decision 7: 3 ★ problems of one type in a row (a multiple of 10 times 1 digit): 3 × 20, 60 × 4 and a new 4 × 70; 80 ÷ 4 follows
add_problem(L, "youdo", dict(stars=1, prompt="Find 4 × 70.", work=CF("4 × 7 = {B}", "4 × 7 tens = {B} tens", "4 × 70 = {B}"), a="28; 28 tens; 280"),
            dict(intro="Find 4 × 70.", point="4 × 7 = 28; 28 tens = 280.", steps=["1. Basic fact: 4 × 7 = 28.", "2. Say the place: 28 tens.", "3. Write 280."],
                 tell="“Basic fact first, then the place.”", ell="Frame: “4 × 7 tens = ___ tens.”", tier2="Make 4 groups of 7 ten counters.",
                 watch="Writing 28. Response: “28 what? 28 tens.”",
                 stuck="Reteach the prerequisite: the basic fact 4 × 7. Count in 4s on the multiplication chart: 4, 8 ... 28.", tools=[MC(4, 7)]),
            S(["Make 4 groups of 7 ten counters.", "Count: 28 tens = 280."], ["Draw 4 circles with 7 tens in each.", "Write 28 tens = 280."],
              "“4 × 7 = 28, so 4 × 7 tens = 28 tens.”", [EG(4, 70), CT(280, ("H", "T", "O"))]),
            best=[{"k": "equalgroups", "groups": 4, "each": 70}, MC(4, 7), CT(280, ("H", "T", "O"))],
            tools=(EG(4, 70), CT(280, ("H", "T", "O"))), at=2)
_F = "Reteach the prerequisite: the basic fact. Find it on the multiplication chart, then say the place."
_P = "Reteach the prerequisite: tens × tens = hundreds. 1 ten × 1 ten is 1 hundred: show a 10 by 10 square."
_T = "Reteach the prerequisite: 10 times as much. 12 ones are 12; 12 tens are 120. Build both with counters."
_D = "Reteach the prerequisite: a division fact from a times fact. 4 × 2 = 8, so 8 ÷ 4 = 2. Share counters."
fill_teacher(L, {
    "prereq": [("“Find column 6. Go down to row 7.”", "Reteach the prerequisite: count in 6s on the chart: 6, 12, 18 ... 42."),
               ("“Each digit moves one place to the left.”", "Reteach the prerequisite: × 10 with a 1-digit number. 10 × 4 = 40: 4 ones become 4 tens."),
               ("“4 times what is 36?”", None)],
    "ido": [(None, _T), (None, _P), (None, _D)],
    "wedo": [(None, None), ("“Say the fact. Then say the place.”", _T), ("“7 × 8 is? Tens × tens is?”", _P),
             ("“2,400 is how many hundreds?”", _D), (None, _P)],
    "youdo": [(None, _T), (None, _T), (None, None), (None, _D), (None, _P), (None, _D), (None, _P), (None, _D),
              (None, "Reteach the prerequisite: equal groups. 3 boxes of 4 pens: draw them, then say 3 × 4 = 12.")],
    "exit": [("“Read it yourself. Say the fact, then the place.”", _P), ("“Read it yourself. Make both numbers tens.”", _D)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "a multiple of 10 times 1 digit" problems
for _p in L["wedo"][3:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the 3 ★ block fits
