"""G4 · Customary capacity: cups, pints, quarts and gallons. Custom CCSS lesson #46 (4.MD.A.1).
No White Rose step exists. Sources: the CCSS standard 4.MD.A.1 (know relative sizes of units in one system; express a
measurement in a larger unit in terms of a smaller unit; record equivalents in a two-column table) and its Essential
Element M.EE.4.MD.1 (identify the smaller unit that makes up a larger unit) for the Tier 2 notes. Facts used:
1 gallon = 4 quarts, 1 quart = 2 pints, 1 pint = 2 cups. Pictures: plain drawn containers (gallon jug, quart and pint
cartons, cup) in rows with an equals sign, and two-column conversion tables to complete."""
from lessons import BOX, SBOX, choices, _gd
from defs._cc_b4 import (eqs, col, side, containers as C, dtable, calc_frames as CF, figure, xeq, frame, finish, sheet_guide, warm_guide)

MC = lambda c, r: {"k": "multchart", "col": c, "row": r}
CV = {"k": "convert"}
JUG = {"k": "jug"}
TAB = lambda big, small, rows: dtable([big, small], rows, w=(170, 170), rh=52, fs=30)

L = dict(
    id="G4_Customary_capacity", warm_h=30, check_h=48,
    tools=["convert", "jug", "multchart", "ruletable"],
    grade="Grade 4",
    title="Customary capacity: cups, pints, quarts and gallons",
    ican="I can change gallons, quarts and pints into smaller units.",
    ccss="4.MD.A.1",
    wrm="Custom CCSS lesson · #46",
    student_intro="In this lesson we will change gallons, quarts and pints into smaller units.",
    warm4=[
        dict(q='<p class="big">7 × 7 =</p>', a="49", slide="7 × 7 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Circle the name.<div class="vis">{figure("ray", labs=("A", "B"))}</div>{choices(["line", "line segment", "ray"])}', a="ray",
             slide="Is it a line, a line segment or a ray?", strand="Geometry", when="last term"),
        dict(q='<p class="big">6,405 − 2,738 =</p>', a="3,667", slide="6,405 − 2,738 = ___", strand="Subtract", when="last term", calc=True),
        dict(q=f'Write &lt;, &gt; or =.<div class="vis">{xeq(["0.6", "o", "0.45"], fs=44)}</div>', a="0.6 &gt; 0.45",
             slide="Write <, > or =.", strand="Decimals", when="last month"),
    ],
    prereq=[
        dict(q=f'<p class="big">4 × 5 = {SBOX}</p>', a="20", slide="4 × 5 = ___"),
        dict(q=f'<p class="big">1 hour = {SBOX} minutes</p>', a="60 minutes", slide="1 hour = ___ minutes"),
        dict(q=f'Circle the one that holds more.<div class="vis">{C(["gallon", "cup"], s=0.9)}</div>{choices(["gallon", "cup"])}',
             a="gallon", slide="Which holds more: a gallon or a cup?"),
    ],
    intro=dict(
        vocab=[("capacity", "how much a container holds"), ("convert", "change to a different unit"),
               ("gallon", "the biggest unit here: 1 gallon = 4 quarts")],
        svg=C(["gallon", "=", "quart", "quart", "quart", "quart"]),
        rule="1 gallon = 4 quarts. 1 quart = 2 pints. 1 pint = 2 cups. Big unit to small unit: multiply.",
        stem="1 ___ = ___ ___, so ___ ___ = ___ ___.",
    ),
    ido=[
        dict(prompt="Find how many quarts are in 1 gallon.", svg=col(C(["gallon", "=", "quart", "quart", "quart", "quart"]), eqs("1 gallon = {B} quarts"), gap=10), a="4 quarts"),
        dict(prompt="Complete the table.", svg=TAB("gallons", "quarts", [[1, 4], [2, 8], [3, None], [4, None]]), a="3 gallons = 12 quarts; 4 gallons = 16 quarts"),
        dict(prompt="Convert 3 quarts to pints.", svg=col(C(["quart", "=", "pint", "pint"]), eqs("3 × 2 = {B}", "3 quarts = {B} pints"), gap=10), a="6 pints"),
    ],
    wedo=[
        dict(prompt="Find how many cups are in 1 pint.", svg=col(C(["pint", "=", "cup", "cup"], s=1.2), eqs("1 pint = {B} cups"), gap=10), a="2 cups"),
        dict(prompt="Complete the table.", svg=TAB("pints", "cups", [[1, 2], [2, 4], [3, None], [5, None]]), a="3 pints = 6 cups; 5 pints = 10 cups"),
        dict(prompt="Convert 2 gallons to quarts.", svg=eqs("1 gallon = 4 quarts", "2 × 4 = {B}", "2 gallons = {B} quarts"), a="8 quarts"),
        dict(prompt="Tiny says 3 quarts = 3 pints. Is Tiny right?", svg=col(C(["quart", "=", "pint", "pint"]), eqs("3 quarts = {B} pints"), gap=10),
             work=choices(["Yes", "No"]), a="No. 3 quarts = 6 pints."),
    ],
    youdo=[
        dict(stars=1, prompt="Find how many pints are in 1 quart.", svg=col(C(["quart", "=", "pint", "pint"], s=1.2), eqs("1 quart = {B} pints"), gap=10), a="2 pints"),
        dict(stars=1, prompt="Convert 4 pints to cups.", svg=eqs("1 pint = 2 cups", "4 × 2 = {B}", "4 pints = {B} cups"), a="8 cups"),
        dict(stars=1, prompt="Complete the table.", svg=TAB("quarts", "pints", [[1, 2], [2, None], [4, None]]), a="2 quarts = 4 pints; 4 quarts = 8 pints"),
        dict(stars=2, prompt="Convert 5 gallons to quarts.", svg=eqs("{B} × {B} = {B}", "5 gallons = {B} quarts"), a="5 × 4 = 20; 20 quarts"),
        dict(stars=2, prompt="Find how many cups are in 1 quart.", svg=col(C(["quart", "=", "pint", "pint"]), eqs("1 quart = 2 pints", "2 pints = {B} cups"), gap=10), a="4 cups"),
        dict(stars=2, prompt="Circle the greater amount.", svg=eqs("3 quarts = {B} pints"), work=choices(["3 quarts", "10 pints"]), a="3 quarts = 6 pints, so 10 pints is greater"),
        dict(stars=3, prompt="Find how many pints are in 1 gallon.", svg=col(C(["gallon", "=", "quart", "quart", "quart", "quart"], s=0.9), eqs("1 gallon = 4 quarts", "4 quarts = {B} pints"), gap=10), a="8 pints"),
        dict(stars=3, prompt="Mr. Ali has 3 quarts of milk. Mr. Ali uses 2 pints. Find how many pints are left.",
             work=frame(f'1. 3 quarts = {BOX} pints') + frame(f'2. {BOX} − 2 = {BOX} pints'), a="6 pints; 6 − 2 = 4 pints", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Convert 6 quarts to pints.", svg=eqs("6 × 2 = {B}", "6 quarts = {B} pints"), a="12 pints"),
        dict(wide=True, prompt="Complete the table.", svg=TAB("gallons", "quarts", [[1, 4], [2, None], [3, None]]), a="2 gallons = 8 quarts; 3 gallons = 12 quarts"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 4.MD.A.1"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A big unit holds many small units, so to change big units into small units we multiply: “1 gallon = 4 quarts, so 3 gallons = 12 quarts.”</p>
<div class="dnm"><b>Do not miss:</b> the three facts (1 gallon = 4 quarts, 1 quart = 2 pints, 1 pint = 2 cups); big to small means the number gets bigger.</div>
<h4>Key model</h4><p>Drawn containers in a row (1 gallon = 4 quarts), then a two-column table that grows by the same number each row.</p>
<h4>Avoid</h4><p>Small to big conversions with remainders; fluid ounces (Grade 5).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply, geometry, subtract, decimals.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Multiply by 4.</li><li>A unit fact we know: 1 hour = 60 minutes.</li><li>Which holds more.</li></ul>
<div class="dnm"><b>Gate:</b> if “holds more” is not secure, pour water from a gallon jug into quart cartons first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>capacity</b> = how much a container holds</li><li><b>convert</b> = change to a different unit</li><li><b>gallon</b> = the biggest unit here: 1 gallon = 4 quarts</li></ul>
<h4>Teacher words</h4><ul><li>“How many quarts fill 1 gallon? 4.”</li><li>“Big unit to small unit: multiply.”</li></ul>
<h4>Routine</h4><p>Say the fact, multiply, write the unit. Chant: “1 gallon, 4 quarts. 1 quart, 2 pints. 1 pint, 2 cups.” Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>1 gallon = 4 quarts (picture).</li><li>A gallons to quarts table.</li><li>3 quarts = 6 pints.</li></ol>
<h4>Watch for</h4><ul><li><b>Dividing</b> (3 quarts = 1 pint): “Small units: will there be more or fewer?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says the fact, B multiplies; then swap.</p>
<h4>Watch for</h4><ul><li><b>The same number for both units</b> (Tiny): “1 quart is 2 pints. So 3 quarts is 3 × 2.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. The 3 facts on a card on each table.</p>
<h4>Skip if overloaded</h4><p>Protect: one picture, one table, one convert. Leave the ★★★ problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>6 quarts = 12 pints. Shows: multiplies by the fact.</li><li>Table: 8 and 12 quarts. Shows: the table grows by 4.</li></ul>
<h4>Show call</h4><p>Show “2 gallons = 2 quarts”. “Is it right? How do you know?”</p>""",
    "Sheet": sheet_guide("“1 ___ = ___ ___.” “___ × ___ = ___.” “___ gallons = ___ quarts.”", "A fact card (1 gallon = 4 quarts, 1 quart = 2 pints, 1 pint = 2 cups), real cups and cartons, water if possible."),
}
L["warm_guide"] = warm_guide(["multiply", "geometry", "subtract", "decimals"], "Give a multiplication chart for box 1 and a place value chart for box 4.")
L["learn_guide"] = _gd(
    intro="In this lesson we will change gallons, quarts and pints into smaller units.",
    point="Big unit to small unit: multiply by the fact (1 gallon = 4 quarts, 1 quart = 2 pints, 1 pint = 2 cups).",
    ell="Pre-teach capacity, convert, gallon with real containers. Frame: “1 gallon = ___ quarts.”",
    student="“1 gallon = 4 quarts, so 3 gallons = 12 quarts.” Choral, partner, alone.",
    tier2="EE access (M.EE.4.MD.1): pour water from a quart carton into 2 pint cartons; name the smaller unit that makes the bigger one.",
    watch="Students who divide or keep the same number. Response: “Small units: more or fewer of them?”")

finish(L, {
    "prereq": [
        dict(intro="We find 4 × 5.", point="20: 4 groups of 5. We will multiply like this to convert units.", steps=["Count in 4s: 4, 8, 12, 16, 20.", "Write 20."],
             ell="Frame: “4 × 5 = ___.”", tier2="Multiplication chart.", watch="Writing 9. Response: “Times, not plus.”", tools=[MC(4, 5)]),
        dict(intro="We recall a unit fact.", point="1 hour = 60 minutes.", steps=["Think of the clock.", "1 hour = 60 minutes."],
             ell="Frame: “1 hour = ___ minutes.”", tier2="Show a clock.", watch="Writing 100. Response: “Count the minutes around the clock.”", tools=[{"k": "clock", "time": "1:00", "to": "2:00"}]),
        dict(intro="We find the one that holds more.", point="A gallon holds more than a cup.", steps=["Look at the size.", "The gallon jug is bigger.", "Circle gallon."],
             ell="Gesture big and small. Frame: “The ___ holds more.”", tier2="Real jug and cup.", watch="Circling cup. Response: “Which one holds more water?”", tools=[JUG],
             stuck="Gate: pour water to compare."),
    ],
    "ido": [
        dict(intro="We find how many quarts are in 1 gallon.", point="1 gallon = 4 quarts.", steps=["Look at the picture.", "Count the quart cartons: 4.", "1 gallon = 4 quarts."],
             say="“4 quarts fill 1 gallon.”", student="“1 gallon = 4 quarts.”",
             ell="Point and count. Frame: “1 gallon = ___ quarts.”", tier2="Pour 4 quarts into a gallon jug.",
             watch="Writing 1. Response: “Count the quarts.”", tools=[CV, JUG]),
        dict(intro="We complete a gallons and quarts table.", point="Each gallon adds 4 quarts: 12, 16.", steps=["1 gallon = 4 quarts.", "3 × 4 = 12.", "4 × 4 = 16."],
             say="“Each row: gallons × 4.”", student="“3 gallons = 12 quarts.”",
             ell="Frame: “___ gallons = ___ quarts.”", tier2="Count on in 4s down the table.",
             watch="Writing 9 (adding 1). Response: “Add 4 each time.”", tools=[{"k": "ruletable", "rule": "× 4", "inputs": [1, 2, 3, 4]}, MC(4, 3)]),
        dict(intro="We convert 3 quarts to pints.", point="1 quart = 2 pints, so 3 quarts = 6 pints.", steps=["The fact: 1 quart = 2 pints.", "Multiply: 3 × 2 = 6.", "6 pints."],
             say="“Big to small: multiply.”", student="“3 quarts = 6 pints.”",
             ell="Frame: “3 quarts = ___ pints.”", tier2="Draw 3 quarts, 2 pints under each.",
             watch="Writing 1 (dividing). Response: “More small units or fewer?”", tools=[CV]),
    ],
    "wedo": [
        dict(intro="We find how many cups are in 1 pint.", point="1 pint = 2 cups.", steps=["Count the cups: 2.", "1 pint = 2 cups."],
             ell="Partners point and count.", tier2="Pour a pint into 2 cups.", watch="Writing 4. Response: “Count the cups in the picture.”", tools=[CV, JUG]),
        dict(intro="We complete a pints and cups table.", point="× 2: 6 and 10.", steps=["1 pint = 2 cups.", "3 × 2 = 6.", "5 × 2 = 10."],
             ell="Frame: “___ pints = ___ cups.”", tier2="Count in 2s.", watch="Writing 8 for 5 pints (next row pattern). Response: “Look at the pints: 5.”", tools=[MC(2, 5)]),
        dict(intro="We convert 2 gallons to quarts.", point="2 × 4 = 8 quarts.", steps=["Fact: 1 gallon = 4 quarts.", "2 × 4 = 8.", "8 quarts."],
             ell="Frame: “2 gallons = ___ quarts.”", tier2="Draw 2 jugs, 4 quarts each.", watch="Writing 6 (adding). Response: “Multiply by 4.”", tools=[CV]),
        dict(intro="We check what Tiny says.", point="3 quarts = 6 pints, not 3.", steps=["Fact: 1 quart = 2 pints.", "3 × 2 = 6.", "Circle No."],
             say="“Is a quart the same as a pint?”", student="“No. 3 quarts = 6 pints.”",
             ell="Frame: “I do not agree because ___.”", tier2="Show 1 quart = 2 pint cartons.", watch="Agreeing. Response: “1 quart is 2 pints.”", tools=[CV]),
    ],
    "youdo": [
        dict(intro="Find how many pints are in 1 quart.", point="2 pints: 2 pint cartons fill 1 quart carton.", steps=["1. Count the pint cartons.", "2. Write 2."],
             tell="“Count the small cartons.”", ell="Frame: “1 quart = ___ pints.”", tier2="Real cartons.", watch="Writing 4. Response: “Count again.”", tools=[CV]),
        dict(intro="Convert 4 pints to cups.", point="4 × 2 = 8 cups.", steps=["1. Fact: 1 pint = 2 cups.", "2. Multiply: 4 × 2.", "3. Write 8 cups."],
             tell="“Big to small: multiply.”", ell="Frame: “4 pints = ___ cups.”", tier2="Draw 4 pints, 2 cups each.", watch="Writing 2 (dividing). Response: “More cups or fewer?”", tools=[CV]),
        dict(intro="Complete the quarts and pints table.", point="× 2: 4 and 8.", steps=["1. Fact: 1 quart = 2 pints.", "2. 2 × 2 = 4.", "3. 4 × 2 = 8."],
             tell="“Multiply each number of quarts by 2.”", ell="Frame: “___ quarts = ___ pints.”", tier2="Count in 2s.", watch="Writing 3 for 2 quarts. Response: “× 2, not + 1.”", tools=[MC(2, 4)]),
        dict(intro="Convert 5 gallons to quarts.", point="5 × 4 = 20 quarts.", steps=["1. Fact: 1 gallon = 4 quarts.", "2. 5 × 4 = 20.", "3. Write 20 quarts."],
             tell="“Write the fact first.”", ell="Frame: “5 gallons = ___ quarts.”", tier2="Fact card.", watch="Writing 9. Response: “Multiply.”", tools=[CV, MC(4, 5)]),
        dict(intro="Find how many cups are in 1 quart.", point="1 quart = 2 pints = 4 cups.", steps=["1. 1 quart = 2 pints.", "2. Each pint = 2 cups.", "3. 2 × 2 = 4 cups."],
             tell="“Two steps: quarts to pints, then pints to cups.”", ell="Frame: “1 quart = ___ cups.”", tier2="Draw 2 cups under each pint.", watch="Writing 2. Response: “Each pint is 2 cups.”", tools=[CV]),
        dict(intro="Circle the greater amount: 3 quarts or 10 pints.", point="3 quarts = 6 pints; 10 pints is greater.", steps=["1. Convert 3 quarts: 6 pints.", "2. Compare 6 and 10.", "3. Circle 10 pints."],
             tell="“Same unit first, then compare.”", ell="Frame: “___ is greater than ___.”", tier2="Forced choice after converting.", watch="Circling 3 quarts because quarts are bigger. Response: “Change to pints first.”",
             tools=[CV]),
        dict(intro="Find how many pints are in 1 gallon.", point="4 quarts × 2 = 8 pints.", steps=["1. 1 gallon = 4 quarts.", "2. 1 quart = 2 pints.", "3. 4 × 2 = 8 pints."],
             tell="“Use two facts.”", ell="Frame: “1 gallon = ___ pints.”", tier2="Draw 4 quarts, 2 pints each.", watch="Writing 6 (4 + 2). Response: “Each quart is 2 pints: multiply.”",
             tools=[CV], reveals="Chains two facts."),
        dict(intro="Find how many pints of milk are left.", point="3 quarts = 6 pints; 6 − 2 = 4 pints.", steps=["1. Convert: 3 quarts = 6 pints.", "2. Subtract 2 pints.", "3. 4 pints left."],
             tell="“Make the units the same first.”", ell="Frame: “There are ___ pints left.”", tier2="Draw 3 quarts as 6 pints; cross off 2.", watch="Writing 1 (3 − 2). Response: “Quarts and pints are not the same unit.”",
             tools=[CV], reveals="Converts, then solves a word problem."),
    ],
    "exit": [
        dict(intro="Convert 6 quarts to pints.", point="6 × 2 = 12 pints: each quart is 2 pints, so 6 quarts is 6 groups of 2.", ell="Read aloud. Frame: “6 quarts = ___ pints.”", tier2="Fact card.",
             watch="Writing 3 (dividing). Response: “Big to small: multiply.”", reveals="Multiplies by the fact.", tools=[CV]),
        dict(intro="Complete the gallons and quarts table.", point="8 and 12: each gallon is 4 quarts, so each row is 4 more.", ell="Frame: “___ gallons = ___ quarts.”", tier2="Count in 4s.",
             watch="Writing 5 and 6. Response: “Add 4 each row.”", reveals="Records equivalents in a table.", tools=[MC(4, 3)]),
    ],
})
