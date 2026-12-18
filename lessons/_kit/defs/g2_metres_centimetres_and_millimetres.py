"""G2 · Metres, centimetres and millimetres.
Sources: WRM Y3 Spring Block 2 (Length and perimeter) Step 4 teaching slides, worksheet, TA pre-teach, answers and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_yb16.py): simple pictures of a crayon, ant, door,
football field and eraser for choosing a unit, 1 cm drawn big as 10 mm, and two lines on one ruler. Only the facts
10 mm = 1 cm and 100 cm = 1 m are used; no full conversion method (a later step)."""
from lessons import BOX, SBOX, choices, coins_svg, _gd
from defs._cc_b2 import frame, finish, sheet_guide, warm_guide
from defs._yb16 import icon, units_scale, on_ruler

CV = lambda pair, rows: {"k": "convert", "pair": pair, "rows": rows}
UNITS = lambda: choices(["mm", "cm", "m"])
pic = lambda s: f'<div class="vis">{s}</div>'

L = dict(
    id="G2_Metres_centimetres_and_millimetres", warm_h=30, check_h=46,
    tools=["ruler", "convert", "numberline", "grid"],
    grade="Grade 2",
    title="Meters, centimeters and millimeters",
    slug="g2-metres-centimetres-and-millimetres",  # site title "Metres, centimetres and millimetres"; US spelling on the page
    ican="I can choose mm, cm or m, and compare lengths.",
    ccss="2.MD.A.1, 4.MD.A.1",
    wrm="WRM Year 3 · Spring Block 2 · Step 4",
    student_intro="In this lesson we will choose the best unit: mm, cm or m. We will compare lengths.",
    warm4=[
        dict(q='<p class="big">16 − 9 =</p>', a="7", slide="16 − 9 = ___", strand="Add and subtract", when="fluency", calc=True),
        dict(q=f'Count the dirhams.{pic(coins_svg([25, 25, 10]))}{frame(f"{BOX} dirhams")}', a="60 dirhams",
             slide="Count the dirhams: 25 dh, 25 dh, 10 dh.", strand="Money", when="last term"),
        dict(q=f'Circle the odd number.{choices(["14", "17", "20"])}', a="17", slide="Circle the odd number: 14, 17, 20.",
             strand="Number", when="last term"),
        dict(q='<p class="big">5 × 7 =</p>', a="35", slide="5 × 7 = ___", strand="Multiply", when="last month", calc=True),
    ],
    prereq=[
        dict(q=f'Write how many mm are in 1 cm.{frame(f"{SBOX} mm")}', a="10 mm", slide="1 cm = ___ mm"),
        dict(q=f'Write how many cm are in 1 m.{frame(f"{SBOX} cm")}', a="100 cm", slide="1 m = ___ cm"),
        dict(q=f'Circle the longer length.{choices(["1 m", "1 mm"])}', a="1 m", slide="Which is longer: 1 m or 1 mm?"),
    ],
    intro=dict(
        vocab=[("millimeter", "a very small unit (mm): 10 mm = 1 cm"), ("centimeter", "a small unit (cm): 100 cm = 1 m"),
               ("meter", "a long unit of length (m)")],
        svg=units_scale(),
        rule="mm is the smallest, then cm, then m. Choose the unit that fits the object. To compare, use the same unit.",
        stem="I would measure the ___ in ___.",
    ),
    ido=[
        dict(prompt="Circle the best unit to measure the crayon.", svg=icon("crayon"), work=UNITS(), a="cm"),
        dict(prompt="Write &lt;, &gt; or =.", work=f'<p class="big">1 m {BOX} 1 cm</p>', a=">", calc=False),
        dict(prompt="1. Write 7 cm in mm. 2. Circle the longer length.", wide=True,
             work=frame(f'7 cm = {BOX} mm') + choices(["7 cm", "65 mm"]), a="70 mm, so 7 cm is longer"),
    ],
    wedo=[
        dict(prompt="Circle the best unit to measure the football field.", svg=icon("field"), work=UNITS(), a="m"),
        dict(prompt="Circle the best unit to measure the ant.", svg=icon("ant"), work=UNITS(), a="mm"),
        dict(prompt="Complete.", work=f'<p class="big">10 mm = {BOX} cm</p>', a="1", calc=False),
        dict(prompt="A beetle is 6 mm long. A worm is 4 cm long. Circle the longer animal.", wide=True,
             work=frame(f'4 cm = {BOX} mm') + choices(["beetle", "worm"]), a="40 mm, so the worm is longer"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the best unit to measure the door.", svg=icon("door"), work=UNITS(), a="m"),
        dict(stars=1, prompt="Circle the best unit to measure the eraser.", svg=icon("eraser"), work=UNITS(), a="cm"),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", work=f'<p class="big">1 cm {BOX} 1 mm</p>', a=">", calc=False),
        dict(stars=2, prompt="Complete.", work=f'<p class="big">{BOX} cm = 1 m</p>', a="100", calc=False),
        dict(stars=2, prompt="Order the lengths. Start with the shortest.", wide=True,
             work='<p class="big">3 m &nbsp;&nbsp; 2 cm &nbsp;&nbsp; 98 cm</p>' + frame(f'{BOX}, {BOX}, {BOX}'), a="2 cm, 98 cm, 3 m"),
        dict(stars=2, prompt="1. Write 6 cm in mm. 2. Circle the longer length.",
             work=frame(f'6 cm = {BOX} mm') + choices(["50 mm", "6 cm"]), a="60 mm, so 6 cm is longer"),
        dict(stars=3, prompt="Mariam is 1 m tall. Omar is 131 cm tall. Circle the taller child.", wide=True,
             work=frame(f'1 m = {BOX} cm') + choices(["Mariam", "Omar"]), a="1 m = 100 cm, so Omar is taller"),
        dict(stars=3, prompt="Khawla says, “You cannot measure a door in mm.” Is Khawla right? Circle.", wide=True, svg=icon("door"),
             work=choices(["Yes", "No"]) + frame(f'The best unit for a door is {BOX}.'),
             a="No. You can, but the number is very big. The best unit is m."),
    ],
    exit=[
        dict(prompt="Write &lt;, &gt; or =.", work=f'<p class="big">50 cm {BOX} 1 m</p>', a="< (1 m = 100 cm)", calc=False),
        dict(prompt="1. Write 8 cm in mm. 2. Circle the longer length.",
             work=frame(f'8 cm = {BOX} mm') + choices(["94 mm", "8 cm"]), a="80 mm, so 94 mm is longer"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 4 · Meters, centimeters and millimeters"
L["guide_url"] = "https://drive.google.com/file/d/1Kkrd-lKrhfUDkPlNoGrDVuU4J42pgdwe/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>mm, cm and m are three units of length, smallest to largest, and we choose the unit that fits the object: “I would measure the ___ in ___.”</p>
<div class="dnm"><b>Do not miss:</b> 10 mm = 1 cm and 100 cm = 1 m. Compare lengths only in the same unit: 94 mm is longer than 8 cm because 8 cm = 80 mm.</div>
<h4>Key model</h4><p>A real ruler and a meter stick beside 1 cm drawn as 10 mm.</p>
<h4>Avoid</h4><p>Full conversion methods (later steps). Comparing the numbers without the units.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: subtract facts, money, odd and even, multiply.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>1 cm = 10 mm.</li><li>1 m = 100 cm.</li><li>1 m is longer than 1 mm.</li></ul>
<div class="dnm"><b>Gate:</b> if 10 mm = 1 cm and 100 cm = 1 m are not automatic, stay here: draw 1 cm and 1 mm, show a meter stick.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>millimeter</b> = a very small unit (mm): 10 mm = 1 cm</li><li><b>centimeter</b> = a small unit (cm): 100 cm = 1 m</li><li><b>meter</b> = a long unit (m)</li></ul>
<h4>Teacher words</h4><ul><li>“Which unit would you use to measure ___? Why?”</li><li>“How many mm in 1 cm? How many cm in 1 m?”</li><li>“Are the units the same? Then compare.”</li></ul>
<h4>Routine</h4><p>Think of the real object, hold up the tool, choose mm, cm or m, say the stem. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Order 1 mm, 1 cm, 1 m (show each).</li><li>Choose a unit for a crayon: cm.</li><li>1 m is greater than 1 cm.</li><li>Compare 7 cm and 65 mm: change 7 cm to 70 mm first.</li></ol>
<h4>Watch for</h4><ul><li><b>Bigger number means longer</b> (65 mm &gt; 7 cm): “Are the units the same? 7 cm is 70 mm.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A names an object, B says “I would measure the ___ in ___ because ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Thinking “centi” means 100 mm:</b> “Look at the ruler: 1 cm has 10 mm.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Ruler and meter stick on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: choose a unit and recall 10 mm = 1 cm, 100 cm = 1 m. Leave ordering and the ★★★ problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>50 cm &lt; 1 m (1 m = 100 cm). Shows: uses the fact to compare.</li><li>94 mm is longer (8 cm = 80 mm). Shows: compares in the same unit.</li></ul>
<h4>Show call</h4><p>“Which is longer, 2 m or 150 cm? How do you know?” (2 m = 200 cm.)</p>""",
    "Sheet": sheet_guide("“I would measure the ___ in ___.” “There are 10 mm in 1 cm.” “___ is longer because ___.”",
                         "Ruler, meter stick, real objects (crayon, eraser) and a picture of a field."),
}
L["warm_guide"] = warm_guide(["subtract facts", "money", "odd and even", "multiply"],
                             "Give counters for box 1, real coins for box 2 and a hundred square for box 3.")
L["learn_guide"] = _gd(
    intro="In this lesson we will choose the best unit: mm, cm or m. We will compare lengths.",
    point="10 mm make 1 cm and 100 cm make 1 m. Small things need a small unit; long things need a long unit so the number is not too big.",
    ell="Pre-teach millimeter, centimeter, meter: show 1 mm, 1 cm, 1 m with a ruler and a meter stick. Frame: “I would measure the ___ in ___.”",
    student="“mm is the smallest. m is the longest.” Choral, partner, alone.",
    tier2="Real objects to sort into 3 trays: mm, cm, m.",
    watch="Students who compare the numbers only. Response: “Are the units the same?”")

finish(L, {
    "prereq": [
        dict(intro="In this problem we write how many mm are in 1 cm.", point="1 cm is cut into 10 small intervals: 10 mm.",
             ell="Choral: “1 cm is 10 mm.”", tier2="Count the 10 small intervals on a ruler.",
             watch="Writing 100. Response: “Count the small intervals in 1 cm.”", tools=[CV("cm-mm", [1, 2])],
             stuck="Gate: show 1 cm on a ruler and count the mm."),
        dict(intro="In this problem we write how many cm are in 1 m.", point="1 m = 100 cm.",
             ell="Choral: “1 meter is 100 centimeters.”", tier2="Count in 10s along a meter stick.",
             watch="Writing 10. Response: “Count the 10s on the meter stick to 100.”", tools=[CV("m-cm", [1, 2])]),
        dict(intro="In this problem we compare 1 m and 1 mm.", point="1 m is the longest unit, 1 mm the smallest.",
             ell="Frame: “___ is longer.”", tier2="Show a meter stick and point to 1 mm on a ruler.",
             watch="Circling 1 mm. Response: “Same number, different unit. Which unit is longer?”"),
    ],
    "ido": [
        dict(intro="In this problem we choose a unit for a crayon.", point="A crayon is about as long as a hand: cm fits. mm gives a big number; m is too long.",
             steps=["Think of a real crayon.", "Hold it by a ruler.", "It is a few cm long.", "Circle cm."],
             say="“A crayon is small but not tiny. Which unit fits?”", student="“I would measure the crayon in cm.”",
             ell="Frame: “I would measure the ___ in ___.”", tier2="Hold a real crayon against a ruler and a meter stick.",
             watch="Circling mm because it is small. Response: “mm is for tiny things. How many mm long would it be?”"),
        dict(intro="In this problem we compare 1 m and 1 cm.", point="1 m is 100 cm, so 1 m > 1 cm.",
             steps=["1 m is 100 cm.", "100 cm is more than 1 cm.", "Write >."],
             say="“The same number 1, but a bigger unit.”", student="“1 m is greater than 1 cm.”",
             ell="Point to > and say “greater than”.", tier2="Hold a meter stick and a 1 cm cube.",
             watch="Writing = (same number). Response: “Same number, different unit. Which is longer?”"),
        dict(intro="In this problem we compare 7 cm and 65 mm.", point="Change to the same unit: 7 cm = 70 mm, and 70 mm > 65 mm.",
             steps=["7 cm is 7 tens of mm: 70 mm.", "Compare 70 mm and 65 mm.", "Circle 7 cm."],
             say="“Are the units the same? No. Change 7 cm to mm.”", student="“7 cm is 70 mm, so 7 cm is longer.”",
             ell="Frame: “___ cm is ___ mm, so ___ is longer.”", tier2="Draw 7 cm and 65 mm on one ruler.",
             watch="Circling 65 mm because 65 > 7. Response: “Are the units the same?”", tools=[CV("cm-mm", [1, 7])]),
    ],
    "wedo": [
        dict(intro="In this problem we choose a unit for a football field.", point="A field is very long: m fits.",
             steps=["Think of a real field.", "It is much longer than a meter stick.", "Circle m."],
             ell="Partners: “I would measure the field in ___.”", tier2="Forced choice: “cm or m?”",
             watch="Circling cm. Response: “How many rulers would you need?”"),
        dict(intro="In this problem we choose a unit for an ant.", point="An ant is tiny: shorter than 1 cm, so mm fits.",
             steps=["Think of a real ant.", "It is shorter than 1 cm.", "Circle mm."],
             ell="Frame: “An ant is tiny, so I use ___.”", tier2="Show 1 cm on a ruler: “Is an ant this long?”",
             watch="Circling cm. Response: “Is the ant longer or shorter than 1 cm?”"),
        dict(intro="In this problem we complete 10 mm = ___ cm.", point="10 mm make 1 cm.",
             steps=["Look at 1 cm drawn big.", "Count the mm: 10.", "Write 1."],
             ell="Frame: “10 mm is ___ cm.”", tier2="Count the 10 small intervals on the picture.",
             watch="Writing 10 or 100. Response: “How many cm do 10 mm make?”", tools=[CV("cm-mm", [1])]),
        dict(intro="In this problem we compare a beetle and a worm.", point="4 cm = 40 mm, and 40 mm > 6 mm, so the worm is longer.",
             steps=["Change 4 cm to mm: 40 mm.", "Compare 40 mm and 6 mm.", "Circle worm."],
             ell="Frame: “The ___ is longer because ___.”", tier2="Draw both on a ruler.",
             watch="Circling beetle because 6 > 4. Response: “Are the units the same?”", tools=[CV("cm-mm", [1, 4])]),
    ],
    "youdo": [
        dict(intro="Circle the best unit to measure the door.", point="A door is about 2 m: m fits.",
             steps=["1. Think of a real door.", "2. Is it taller than a meter stick?", "3. Circle the unit."],
             tell="“Long things: use m.”", ell="Frame: “I would measure the door in ___.”",
             tier2="Stand a meter stick by the door.", watch="Circling cm. Response: “The number would be very big. Which unit is longer?”"),
        dict(intro="Circle the best unit to measure the eraser.", point="An eraser is a few cm long: cm fits.",
             steps=["1. Think of a real eraser.", "2. Hold it by a ruler.", "3. Circle the unit."],
             tell="“Is it tiny, small or long?”", ell="Frame: “I would measure the eraser in ___.”",
             tier2="Real eraser on a ruler.", watch="Circling m. Response: “Is an eraser as long as a meter stick?”"),
        dict(intro="Write &lt;, &gt; or = for 1 cm and 1 mm.", point="1 cm = 10 mm, so 1 cm > 1 mm.",
             steps=["1. 1 cm is 10 mm.", "2. 10 mm is more than 1 mm.", "3. Write >."],
             tell="“Same number. Look at the units.”", ell="Frame: “1 cm is greater than 1 mm.”",
             tier2="Point to 1 cm and 1 mm on a ruler.", watch="Writing =. Response: “Which unit is bigger?”"),
        dict(intro="Complete: ___ cm = 1 m.", point="100 cm make 1 m.",
             steps=["1. Think of the meter stick.", "2. Count the cm in 10s to 100.", "3. Write 100."],
             tell="“The box is first. Read it: how many cm make 1 m?”", ell="Frame: “___ cm is 1 m.”",
             tier2="Count in 10s along a meter stick.", watch="Writing 10. Response: “Count the 10s to the end of the meter stick.”",
             tools=[CV("m-cm", [1])]),
        dict(intro="Order the lengths from the shortest.", point="2 cm is tiny, 98 cm is just under 1 m, 3 m is longest.",
             steps=["1. Find the m: it is the longest.", "2. Compare the cm: 2 cm, then 98 cm.", "3. Write 2 cm, 98 cm, 3 m."],
             tell="“Look at the units first, then the numbers.”", ell="Frame: “The shortest is ___.”",
             tier2="Give 3 cards to move into order.", watch="Putting 3 m first (smallest number). Response: “3 m is 300 cm. Is it short?”",
             tools=[CV("m-cm", [1, 3])]),
        dict(intro="Compare 50 mm and 6 cm.", point="6 cm = 60 mm, and 60 mm > 50 mm.",
             steps=["1. Change 6 cm to mm: 60 mm.", "2. Compare 60 and 50.", "3. Circle the longer."],
             tell="“Use the same unit before you compare.”", ell="Frame: “6 cm is ___ mm, so ___ is longer.”",
             tier2="Draw both on a ruler.", watch="Circling 50 mm because 50 > 6. Response: “Are the units the same?”",
             tools=[CV("cm-mm", [1, 6])]),
        dict(intro="Who is taller, Mariam or Omar?", point="1 m = 100 cm, and 131 cm > 100 cm, so Omar is taller.",
             steps=["1. Change 1 m to cm: 100 cm.", "2. Compare 100 cm and 131 cm.", "3. Circle Omar."],
             tell="“Mariam is in m. Omar is in cm. Make them the same.”", ell="Frame: “___ is taller because ___.”",
             tier2="Mark 1 m and 131 cm on a meter stick and tape.", watch="Circling Mariam. Response: “1 m is 100 cm. Which is more?”",
             tools=[CV("m-cm", [1])], reveals="Compares heights in different units."),
        dict(intro="Is Khawla right about measuring a door in mm?", point="You can measure a door in mm, but the number is very big (about 2,000). m is best.",
             steps=["1. Think: can mm measure a door? Yes, but many mm.", "2. Circle No.", "3. Write the best unit: m."],
             tell="“Can we? Is it the best unit?”", ell="Frame: “Khawla is not right. The best unit is ___.”",
             tier2="Forced choice: “mm, cm or m for a door?”", watch="Agreeing with Khawla. Response: “Can a ruler with mm measure the door, a little at a time?”",
             reveals="Knows any unit can measure, and chooses the best one."),
    ],
    "exit": [
        dict(intro="Compare 50 cm and 1 m.", point="Compare in the same unit: 1 m = 100 cm, and 50 cm is less than 100 cm, so 50 cm < 1 m.",
             ell="Read aloud. Frame: “1 m is ___ cm, so 50 cm is ___ than 1 m.”", tier2="Allow a meter stick.",
             watch="Writing > because 50 is more than 1. Note it: reteach “same unit first”.", reveals="Uses 100 cm = 1 m to compare.", tools=[CV("m-cm", [1])]),
        dict(intro="Compare 94 mm and 8 cm.", point="8 cm = 80 mm, so 94 mm is longer.",
             ell="Frame: “8 cm is ___ mm, so ___ is longer.”", tier2="Allow a ruler.",
             watch="Circling 8 cm, or 94 mm only because 94 > 8 without changing units. Note who writes 80 mm.",
             reveals="Compares in the same unit.", tools=[CV("cm-mm", [1, 8])]),
    ],
})


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W, warm, RUL, NL, CV, EQ, ARR, MONEY, TF, HUND, CNT


def _unit(what, best, why):
    return S([f"Show a ruler with mm, a ruler with cm and a meter stick.", f"Hold each one by the {what}. Which fits best? {best}."],
             ["Draw 3 bars: a tiny mm, a small cm, a long m.", f"Draw the {what} next to the bar that fits: {best}."], f"“{why}”",
             [RUL(10, length=15, mm=True), CV("m-cm", [1]), CV("cm-mm", [1])])


def _cmp(a, b, conv, note):
    return S([f"Show {a} and {b} with a ruler and a meter stick.", note], [f"Draw both as bars in the same unit.", "The longer bar is bigger."],
             "“Make the units the same. Then compare.”", conv)


sup(L, {
    "prereq": [
        S(["Look at 1 cm on a ruler.", "Count the small marks inside it: 10."], ["Draw 1 cm. Draw 10 small marks inside it."],
          "“10 mm make 1 cm.”", [CV("cm-mm", [1, 2]), RUL(1, length=3, mm=True)]),
        S(["Lay 10 rulers of 10 cm along a meter stick.", "Count in 10s: 10, 20 ... 100."], ["Draw a bar for 1 m. Split it into 10 parts of 10 cm."],
          "“100 cm make 1 m.”", [CV("m-cm", [1, 2]), NL(0, 100, 10, marks=[100])]),
        _cmp("1 m", "1 mm", [CV("m-cm", [1]), CV("cm-mm", [1])], "1 mm is one tiny space. 1 m is the whole stick."),
    ],
    "ido": [
        _unit("crayon", "cm", "A crayon is a few cm long: cm fits best."),
        _cmp("1 m", "1 cm", [CV("m-cm", [1])], "1 m is 100 cm, so 1 m is longer: >."),
        S(["Lay a 7 cm strip on a ruler with mm marks.", "Count the mm in 10s: 70 mm.", "Lay a 65 mm strip beside it: 7 cm is longer."],
          ["Draw 7 bars of 10 mm: 70 mm.", "Draw a 65 mm bar under it. 70 is more than 65."], "“7 cm is 70 mm. 70 mm is longer than 65 mm.”",
          [CV("cm-mm", [1, 7]), RUL(7, length=10, mm=True)]),
    ],
    "wedo": [
        _unit("football field", "m", "A field is very long: use meters."),
        _unit("ant", "mm", "An ant is tiny: use mm."),
        S(["Look at 1 cm on a ruler. Count 10 small marks.", "10 mm fill 1 cm."], ["Draw 10 tiny bars of 1 mm end to end. They make 1 cm."],
          "“10 mm is the same as 1 cm.”", [CV("cm-mm", [1]), RUL(1, length=3, mm=True)]),
        S(["Lay a 4 cm strip on a ruler: 40 mm.", "Lay a 6 mm strip beside it: much shorter."], ["Draw a 40 mm bar and a 6 mm bar. The worm bar is longer."],
          "“4 cm is 40 mm. 40 mm is longer than 6 mm.”", [CV("cm-mm", [1, 4]), RUL(4, length=10, mm=True)]),
    ],
    "youdo": [
        _unit("door", "m", "A door is tall: use meters."),
        _unit("eraser", "cm", "An eraser is a few cm long: cm fits best."),
        _cmp("1 cm", "1 mm", [CV("cm-mm", [1]), RUL(1, length=3, mm=True)], "1 cm is 10 mm, so 1 cm is longer: >."),
        S(["Lay 10 rulers of 10 cm along a meter stick.", "Count in 10s to 100."], ["Draw 1 m as a bar of 10 tens."], "“100 cm make 1 m.”",
          [CV("m-cm", [1]), NL(0, 100, 10, marks=[100])]),
        S(["Change each length to cm: 3 m = 300 cm, 2 cm, 98 cm.", "Line up 3 strips by size."], ["Draw 3 bars in cm: 2, 98, 300.", "Order from the shortest bar."],
          "“Same unit first. Then order.”", [CV("m-cm", [1, 3]), NL(0, 300, 50, marks=[2, 98, 300])]),
        S(["Lay a 6 cm strip on a ruler with mm: 60 mm.", "Lay a 50 mm strip beside it: 6 cm is longer."], ["Draw 6 bars of 10 mm.", "Draw 5 bars of 10 mm under it."],
          "“6 cm is 60 mm. 60 is more than 50.”", [CV("cm-mm", [1, 6]), RUL(6, length=10, mm=True)]),
        S(["Hold a meter stick by a child: 1 m = 100 cm.", "Add a 31 cm ruler on top: 131 cm. Omar is taller."], ["Draw a bar of 100 cm and a bar of 131 cm.", "The 131 bar is longer."],
          "“1 m is 100 cm. 131 cm is more.”", [CV("m-cm", [1]), NL(0, 150, 10, marks=[100, 131])]),
        S(["Measure a door with a meter stick: about 2 m.", "Count how many mm that is: 2,000. A very big number."],
          ["Draw the door. Write 2 m beside it, and 2,000 mm. Which is easier?"], "“You can use mm, but m is the best unit.”",
          [CV("m-cm", [1, 2]), CV("cm-mm", [1, 10])]),
    ],
    "exit": [
        _cmp("50 cm", "1 m", [CV("m-cm", [1]), NL(0, 100, 10, marks=[50, 100])], "1 m is 100 cm. 50 cm is half of it: <."),
        S(["Lay an 8 cm strip on a ruler with mm: 80 mm.", "Lay a 94 mm strip beside it: 94 mm is longer."], ["Draw 8 bars of 10 mm: 80.", "Draw a 94 mm bar under it."],
          "“8 cm is 80 mm. 94 is more than 80.”", [CV("cm-mm", [1, 8]), RUL(9.4, length=10, mm=True)]),
    ],
})

warm(L, [
    W("In this box we subtract 9 from 16.", ["Start at 16.", "Take 6 to get to 10.", "Take 3 more: 7."],
      "Take away to 10 first, then the rest.", "Frame: “16 take away 9 is ___.”", "Use 2 ten frames with 16 counters.",
      "Writing 25 (added). Response: “The sign is minus. Take away.”", [TF(10, 6)],
      S(["Fill a ten frame and 6 more: 16.", "Take away 6, then 3 more. Count: 7."], ["Draw a number line. Jump back 6 to 10, then 3 to 7."],
        "“Back to 10 first.”", [TF(10, 6), NL(0, 20, jumps=[[16, 10, "−6"], [10, 7, "−3"]])])),
    W("In this box we count dirham coins.", ["Start with the 25s: 25, 50.", "Count on 10: 60.", "Write 60 dirhams."],
      "Count the biggest coins first, then count on.", "Frame: “There are ___ dirhams.”", "Real coins. Touch each one as you count.",
      "Writing 3 (coins). Response: “Read the value on each coin.”", [MONEY(coins=[25, 25, 10])],
      S(["Lay out 25 dh, 25 dh and 10 dh.", "Count on: 25, 50, 60."], ["Draw the 3 coins. Jump on a number line: 25, 50, 60."],
        "“Big coins first. Count on.”", [MONEY(coins=[25, 25, 10]), NL(0, 60, 5, marks=[25, 50, 60])])),
    W("In this box we find the odd number.", ["Make pairs for each number.", "Odd: 1 is left over.", "17 is odd."],
      "Odd numbers have 1 left over when we make pairs. They end in 1, 3, 5, 7 or 9.", "Frame: “___ is odd. 1 is left over.”", "Build each number with cubes in pairs.",
      "Circling 20 (biggest). Response: “Make pairs. Is one left over?”", [CNT(17, 2)],
      S(["Make 17 counters into pairs.", "8 pairs and 1 left over: odd."], ["Draw 17 dots in 2 rows.", "One dot has no partner."],
        "“1 left over: odd.”", [CNT(17, 2), HUND([14, 17, 20])])),
    W("In this box we find 5 × 7.", ["7 groups of 5.", "Count in 5s: 5, 10 ... 35.", "Write 35."],
      "5 × 7 is 7 equal groups of 5.", "Frame: “7 groups of 5 is ___.”", "Count in 5s on fingers.",
      "Writing 12 (5 + 7). Response: “× means groups. Count in 5s 7 times.”", [EQ(7, 5), ARR(7, 5)],
      S(["Make 7 groups of 5 counters.", "Count in 5s: 5, 10 ... 35."], ["Draw 7 rows of 5 dots.", "Write 5, 10 ... 35."], "“7 fives is 35.”", [ARR(7, 5)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# A double number line of the two units first, then the unit table, then the ruler.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "count2": 6, "frames": 2}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[16, 10, "−6"], [10, 7, "−3"]]}, {"k": "partwhole", "whole": 16, "parts": [9, "?"], "answer": 7}],
        [{"k": "coins", "coins": [25, 25, 10]}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [25, 50, 60]}, {"k": "pvchart", "digits": 25}],
        [{"k": "counters", "n": 17, "rows": 2}, {"k": "hundred", "shade": [14, 17, 20]}, {"k": "tenframe", "count": 17, "frames": 2}],
        [{"k": "equalgroups", "groups": 7, "each": 5, "total": "?", "answer": 35}, {"k": "array", "rows": 7, "cols": 5, "showTotal": True}, {"k": "numberline", "from": 0, "to": 35, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"]]}],
    ],
    "prereq": [
        [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 20, "step": 10, "label": "mm"}, "pairs": [[1, 10], [2, 20]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2]}, {"k": "ruler", "unit": "cm", "length": 3, "start": 0, "end": 1, "object": "ribbon", "mm": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200]]}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [100]}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 100, "step": 100, "label": "cm"}, "pairs": [[1, 100]]}, {"k": "convert", "pair": "m-cm", "rows": [1]}],
    ],
    "ido": [
        [{"k": "doublenumberline", "top": {"from": 0, "to": 11, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 110, "step": 10, "label": "mm"}, "pairs": [[10, 100]]}, {"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 10, "object": "ribbon", "mm": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 100, "step": 100, "label": "cm"}, "pairs": [[1, 100]]}, {"k": "convert", "pair": "m-cm", "rows": [1]}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 70, "step": 10, "label": "mm"}, "pairs": [[1, 10], [7, 70]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 7]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 7, "object": "ribbon", "mm": True}],
    ],
    "wedo": [
        [{"k": "doublenumberline", "top": {"from": 0, "to": 11, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 110, "step": 10, "label": "mm"}, "pairs": [[10, 100]]}, {"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 10, "object": "ribbon", "mm": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 11, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 110, "step": 10, "label": "mm"}, "pairs": [[10, 100]]}, {"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 10, "object": "ribbon", "mm": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 10, "step": 10, "label": "mm"}, "pairs": [[1, 10]]}, {"k": "convert", "pair": "cm-mm", "rows": [1]}, {"k": "ruler", "unit": "cm", "length": 3, "start": 0, "end": 1, "object": "ribbon", "mm": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 40, "step": 10, "label": "mm"}, "pairs": [[1, 10], [4, 40]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 4]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 4, "object": "ribbon", "mm": True}],
    ],
    "youdo": [
        [{"k": "doublenumberline", "top": {"from": 0, "to": 11, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 110, "step": 10, "label": "mm"}, "pairs": [[10, 100]]}, {"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 10, "object": "ribbon", "mm": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 11, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 110, "step": 10, "label": "mm"}, "pairs": [[10, 100]]}, {"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 10, "object": "ribbon", "mm": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 10, "step": 10, "label": "mm"}, "pairs": [[1, 10]]}, {"k": "convert", "pair": "cm-mm", "rows": [1]}, {"k": "ruler", "unit": "cm", "length": 3, "start": 0, "end": 1, "object": "ribbon", "mm": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 100, "step": 100, "label": "cm"}, "pairs": [[1, 100]]}, {"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [100]}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "cm"}, "pairs": [[1, 100], [3, 300]]}, {"k": "convert", "pair": "m-cm", "rows": [1, 3]}, {"k": "numberline", "from": 0, "to": 300, "step": 50, "labels": "all", "marks": [2, 98, 300]}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 60, "step": 10, "label": "mm"}, "pairs": [[1, 10], [6, 60]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 6]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6, "object": "ribbon", "mm": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 100, "step": 100, "label": "cm"}, "pairs": [[1, 100]]}, {"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "numberline", "from": 0, "to": 150, "step": 10, "labels": "all", "marks": [100, 131]}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200]]}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}],
    ],
    "exit": [
        [{"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 100, "step": 100, "label": "cm"}, "pairs": [[1, 100]]}, {"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [50, 100]}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 8, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 80, "step": 10, "label": "mm"}, "pairs": [[1, 10], [8, 80]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 8]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 9.4, "object": "ribbon", "mm": True}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "count2": 6, "frames": 2}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[16, 10, "−6"], [10, 7, "−3"]]}),
        ({"k": "coins", "coins": [25, 25, 10]}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [25, 50, 60]}),
        ({"k": "counters", "n": 17, "rows": 2}, {"k": "hundred", "shade": [14, 17, 20]}),
        ({"k": "equalgroups", "groups": 7, "each": 5, "total": "?", "answer": 35}, {"k": "array", "rows": 7, "cols": 5, "showTotal": True}),
    ],
    "prereq": [
        ({"k": "ruler", "unit": "cm", "length": 3, "start": 0, "end": 1, "object": "ribbon", "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [100]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 100, "step": 100, "label": "cm"}, "pairs": [[1, 100]]}, {"k": "convert", "pair": "m-cm", "rows": [1]}]),
    ],
    "ido": [
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 10, "object": "ribbon", "mm": True}, {"k": "convert", "pair": "m-cm", "rows": [1]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 100, "step": 100, "label": "cm"}, "pairs": [[1, 100]]}, {"k": "convert", "pair": "m-cm", "rows": [1]}]),
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 7, "object": "ribbon", "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 7]}),
    ],
    "wedo": [
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 10, "object": "ribbon", "mm": True}, {"k": "convert", "pair": "m-cm", "rows": [1]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 10, "object": "ribbon", "mm": True}, {"k": "convert", "pair": "m-cm", "rows": [1]}),
        ({"k": "ruler", "unit": "cm", "length": 3, "start": 0, "end": 1, "object": "ribbon", "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1]}),
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 4, "object": "ribbon", "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 4]}),
    ],
    "youdo": [
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 10, "object": "ribbon", "mm": True}, {"k": "convert", "pair": "m-cm", "rows": [1]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 10, "object": "ribbon", "mm": True}, {"k": "convert", "pair": "m-cm", "rows": [1]}),
        ({"k": "ruler", "unit": "cm", "length": 3, "start": 0, "end": 1, "object": "ribbon", "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [100]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 3]}, {"k": "numberline", "from": 0, "to": 300, "step": 50, "labels": "all", "marks": [2, 98, 300]}),
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6, "object": "ribbon", "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 6]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "numberline", "from": 0, "to": 150, "step": 10, "labels": "all", "marks": [100, 131]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200]]}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}]),
    ],
    "exit": [
        ({"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [50, 100]}),
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 9.4, "object": "ribbon", "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 8]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 16 − 9 on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 10, 'count2': 6, 'frames': 2}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['50 dirhams', '60 dirhams', '70 dirhams'], answer='60 dirhams', correct_when='Points to or taps 60 dirhams: 60 dirhams', tool={'k': 'coins', 'coins': [25, 25, 10]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[16, 17, 18], answer=17, correct_when='Shows 17 (the number cards): 17', tool={'k': 'counters', 'n': 17, 'rows': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 7 with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'equalgroups', 'groups': 7, 'each': 5, 'total': '?', 'answer': 35}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 mm (fingers or the 10 card): 10 mm', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 2, 'step': 1, 'label': 'cm'}, 'bottom': {'from': 0, 'to': 20, 'step': 10, 'label': 'mm'}, 'pairs': [[1, 10], [2, 20]]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[0, 100, 200], answer=100, correct_when='Shows 100 cm (number cards, arrow cards or base ten): 100 cm', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 2, 'step': 1, 'label': 'm'}, 'bottom': {'from': 0, 'to': 200, 'step': 100, 'label': 'cm'}, 'pairs': [[1, 100], [2, 200]]}),
        dict(mode='hold_up', card='word', prompt='Show the card: 1 m or 1 mm?', choices=['1 m', '1 mm'], answer='1 m', correct_when='Shows 1 m: 1 m', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 1, 'step': 1, 'label': 'm'}, 'bottom': {'from': 0, 'to': 100, 'step': 100, 'label': 'cm'}, 'pairs': [[1, 100]]}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the best unit to measure the crayon.', correct_when='Points to cm', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 11, 'step': 1, 'label': 'cm'}, 'bottom': {'from': 0, 'to': 110, 'step': 10, 'label': 'mm'}, 'pairs': [[10, 100]]}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): >', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 1, 'step': 1, 'label': 'm'}, 'bottom': {'from': 0, 'to': 100, 'step': 100, 'label': 'cm'}, 'pairs': [[1, 100]]}),
        dict(mode='point', prompt='Point to the longer length.', correct_when='Points to 70 mm, so 7 cm is longer', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 7, 'step': 1, 'label': 'cm'}, 'bottom': {'from': 0, 'to': 70, 'step': 10, 'label': 'mm'}, 'pairs': [[1, 10], [7, 70]]}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the best unit to measure the football field.', correct_when='Points to m', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 11, 'step': 1, 'label': 'cm'}, 'bottom': {'from': 0, 'to': 110, 'step': 10, 'label': 'mm'}, 'pairs': [[10, 100]]}),
        dict(mode='point', prompt='Point to the best unit to measure the ant.', correct_when='Points to mm', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 11, 'step': 1, 'label': 'cm'}, 'bottom': {'from': 0, 'to': 110, 'step': 10, 'label': 'mm'}, 'pairs': [[10, 100]]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 1, 'step': 1, 'label': 'cm'}, 'bottom': {'from': 0, 'to': 10, 'step': 10, 'label': 'mm'}, 'pairs': [[1, 10]]}),
        dict(mode='point', prompt='Point to the longer animal.', correct_when='Points to 40 mm, so the worm is longer', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 4, 'step': 1, 'label': 'cm'}, 'bottom': {'from': 0, 'to': 40, 'step': 10, 'label': 'mm'}, 'pairs': [[1, 10], [4, 40]]}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the best unit to measure the door.', correct_when='Points to m', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 11, 'step': 1, 'label': 'cm'}, 'bottom': {'from': 0, 'to': 110, 'step': 10, 'label': 'mm'}, 'pairs': [[10, 100]]}),
        dict(mode='point', prompt='Point to the best unit to measure the eraser.', correct_when='Points to cm', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 11, 'step': 1, 'label': 'cm'}, 'bottom': {'from': 0, 'to': 110, 'step': 10, 'label': 'mm'}, 'pairs': [[10, 100]]}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): >', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 1, 'step': 1, 'label': 'cm'}, 'bottom': {'from': 0, 'to': 10, 'step': 10, 'label': 'mm'}, 'pairs': [[1, 10]]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[0, 100, 200], answer=100, correct_when='Shows 100 (number cards, arrow cards or base ten): 100', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 1, 'step': 1, 'label': 'm'}, 'bottom': {'from': 0, 'to': 100, 'step': 100, 'label': 'cm'}, 'pairs': [[1, 100]]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ cm.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '___ cm.', 'choices': [97, 98, 99], 'answer': 98, 'card': 'number'}, {'prompt': '___ m.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 2 cm, 98 cm, 3 m (or holds up the number cards): 2 cm, 98 cm, 3 m', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 3, 'step': 1, 'label': 'm'}, 'bottom': {'from': 0, 'to': 300, 'step': 100, 'label': 'cm'}, 'pairs': [[1, 100], [3, 300]]}),
        dict(mode='point', prompt='Point to the longer length.', correct_when='Points to 60 mm, so 6 cm is longer', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 6, 'step': 1, 'label': 'cm'}, 'bottom': {'from': 0, 'to': 60, 'step': 10, 'label': 'mm'}, 'pairs': [[1, 10], [6, 60]]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 m (fingers or the 1 card): 1 m = 100 cm, so Omar is taller', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 1, 'step': 1, 'label': 'm'}, 'bottom': {'from': 0, 'to': 100, 'step': 100, 'label': 'cm'}, 'pairs': [[1, 100]]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Khawla right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. You can, but the number is very big. The best unit is m.', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 2, 'step': 1, 'label': 'm'}, 'bottom': {'from': 0, 'to': 200, 'step': 100, 'label': 'cm'}, 'pairs': [[1, 100], [2, 200]]}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): < (1 m = 100 cm)', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 1, 'step': 1, 'label': 'm'}, 'bottom': {'from': 0, 'to': 100, 'step': 100, 'label': 'cm'}, 'pairs': [[1, 100]]}),
        dict(mode='point', prompt='Point to the longer length.', correct_when='Points to 80 mm, so 94 mm is longer', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 8, 'step': 1, 'label': 'cm'}, 'bottom': {'from': 0, 'to': 80, 'step': 10, 'label': 'mm'}, 'pairs': [[1, 10], [8, 80]]}),
    ],
})
