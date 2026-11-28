"""G2 · Compare units: inches, feet, yards and centimeters. Custom CCSS lesson #15 (2.MD.A.2, 2.MD.A.3).
No White Rose step. Sources: the CCSS standards (measure one object twice with two units and say how the two numbers
relate to the size of the unit; estimate in inches, feet, centimeters, meters), the EE M.EE.2.MD.3 for 2.MD.A.3
("Order objects by length using non-standard units."; the site data has no EE for 2.MD.A.2), MW4K "Length · 02
Measuring Objects with a Ruler Customary Units" and "Length · 01 Measuring Objects with a Ruler Metric Units" (ideas
only, every picture redrawn). Pictures: an object over an inch ruler and a centimeter ruler, objects under small and
big cubes."""
from lessons import BOX, SBOX, choices, _gd
from defs._cc_b2 import (measure, measure_two, cubes_vs, bm, frame, vis, finish, sheet_guide, warm_guide, poly)
import svg


def cubes_up(kind, small, big):
    """cubes_vs turned upright (object standing, small cubes then big cubes beside it), so it fills a half-width cell."""
    import re
    pic = cubes_vs(kind, small, big)
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', pic)
    W, H = float(m.group(1)), float(m.group(2))
    body = pic[pic.index('>') + 1:pic.rindex('</svg>')]
    return svg._svg(H, W, f'<g transform="translate(0,{W:g}) rotate(-90)">{body}</g>')

NL = lambda a, b, marks=(): {"k": "numberline", "from": a, "to": b, "step": 1, "labels": "all", "marks": list(marks)}


L = dict(
    id="G2_Compare_units_inches_feet_yards_cm", warm_h=30, check_h=46,
    tools=["numberline", "cube", "grid", "counters"],
    grade="Grade 2",
    title="Compare units: inches, feet, yards and centimeters",
    slug="g2-compare-units-inches-feet-yards-and-centimetres",  # keeps the live URL after the US-spelling title change
    ican="I can measure one object in two units and compare the numbers.",
    ccss="2.MD.A.2, 2.MD.A.3",
    wrm="Custom CCSS lesson · #15",
    student_intro="In this lesson we will measure one object in two units. We will see why the numbers are different.",
    warm4=[
        dict(q=f'Count the sides.<div class="vis">{poly(6)}</div><p class="big">{SBOX} sides</p>', a="6 sides", slide="Count the sides of the hexagon. ___ sides", strand="Shapes", when="earlier grade"),
        dict(q=f'<p class="big">5 × 4 = {SBOX}</p>', a="20", slide="5 × 4 = ___", strand="Multiply", when="last month", calc=True),
        dict(q=f'<p class="big">300 + 40 + 6 = {SBOX}</p>', a="346", slide="300 + 40 + 6 = ___", calc=True, strand="Place value", when="last term"),
        dict(q=f'<p class="big">46 + 27 = {SBOX}</p>', a="73", slide="46 + 27 = ___", strand="Add and subtract", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Find the length.<div class="vis">{measure("crayon", 4, "cm", n=5, ppu=44, word=False)}</div><p class="big">{SBOX} cm</p>', a="4 cm", slide="How long is the crayon? ___ cm"),
        dict(q=f'Find the length.<div class="vis">{measure("pencil", 5, "in", n=6, word=False)}</div><p class="big">{SBOX} in</p>', a="5 inches", slide="How long is the pencil? ___ inches"),
        dict(q=f'Circle. 12 inches is the same as:{choices(["1 foot", "1 yard"])}', a="1 foot", slide="12 inches is the same as 1 foot or 1 yard?"),
    ],
    intro=dict(
        vocab=[("inch", "a unit of length; 12 inches = 1 foot"), ("foot", "12 inches; 3 feet = 1 yard"), ("centimeter", "a unit of length smaller than an inch")],
        svg=measure_two("pencil", 4),
        rule="One pencil, two units. A small unit gives a big number. A big unit gives a small number.",
        stem="It is ___ inches. It is about ___ centimeters. Centimeters are smaller, so the number is bigger.",
    ),
    ido=[
        dict(prompt="Find the length of the ribbon in small cubes. Then find it in big cubes.", svg=cubes_vs("ribbon", 8, 4),
             work=frame(f'small: {BOX}') + frame(f'big: {BOX}'), a="8 small cubes · 4 big cubes"),
        dict(prompt="Find the length of the pencil in inches and in centimeters.", svg=measure_two("pencil", 4),
             work=frame(f'{BOX} inches') + frame(f'{BOX} cm'), a="4 inches · about 10 cm"),
        dict(prompt="Order the units from shortest to longest.", work=choices(["yard", "inch", "centimeter", "foot"]) + frame(f'{BOX} {BOX} {BOX} {BOX}'),
             a="centimeter, inch, foot, yard"),
    ],
    wedo=[
        dict(prompt="Find the length of the straw in small cubes. Then find it in big cubes.", svg=cubes_vs("straw", 10, 5),
             work=frame(f'small: {BOX}') + frame(f'big: {BOX}'), a="10 small cubes · 5 big cubes"),
        dict(prompt="Find the length of the marker in inches and in centimeters.", svg=measure_two("marker", 6),
             work=frame(f'{BOX} inches') + frame(f'{BOX} cm'), a="6 inches · about 15 cm"),
        dict(prompt="Complete.", work=f'<p class="big">1 yard = {BOX} feet</p>', a="3"),
        dict(prompt="Ali measures a book. It is 10 inches. Sara measures the same book in centimeters. Circle: is Sara's number bigger or smaller?",
             work=choices(["bigger", "smaller"]), a="bigger (centimeters are smaller units, so there are more of them)"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the length of the eraser in inches and in centimeters.", svg=measure_two("eraser", 2, n_in=4),
             work=frame(f'{BOX} inches') + frame(f'{BOX} cm'), a="2 inches · about 5 cm"),
        dict(stars=1, prompt="Find the length of the crayon in small cubes. Then find it in big cubes.", svg=cubes_vs("crayon", 6, 3),
             work=frame(f'small: {BOX}') + frame(f'big: {BOX}'), a="6 small cubes · 3 big cubes"),
        dict(stars=1, prompt="Complete.", work=f'<p class="big">1 foot = {BOX} inches</p>', a="12"),
        dict(stars=2, prompt="Find the length of the glue stick in inches and in centimeters.", svg=measure_two("glue", 3, n_in=5),
             work=frame(f'{BOX} inches') + frame(f'{BOX} cm'), a="3 inches · about 8 cm"),
        dict(stars=2, prompt="Each part is 1 foot. Complete.", svg=bm("?", [12, 12], W=300),
             work=f'<p class="big">2 feet = {BOX} inches</p>', a="24"),
        dict(stars=2, prompt="The door is 2 yards tall. Circle: in feet, is the number bigger or smaller?",
             work=choices(["bigger", "smaller"]), a="bigger (2 yards = 6 feet)"),
        dict(stars=3, prompt="Mariam's ribbon is 12 inches long. Write the length in feet.", svg=measure("ribbon", 12, "in", n=12, ppu=32),
             work=frame(f'{BOX} foot'), a="1 foot"),
        dict(stars=3, prompt="Circle the longer length.", work=choices(["3 feet", "1 yard", "the same"]), a="the same (3 feet = 1 yard)"),
    ],
    exit=[
        dict(wide=True, prompt="Find the length of the brush in inches and in centimeters.",
             work=vis(measure_two("brush", 5)) + frame(f'{BOX} inches{"&nbsp;" * 6}{BOX} cm'), a="5 inches · about 13 cm"),
        dict(wide=True, prompt="Omar measures one pencil in inches and in centimeters. Circle the unit that gives the bigger number.",
             work=choices(["inches", "centimeters"]), a="centimeters"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 2.MD.A.2, 2.MD.A.3"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Measure one object in two units and see the rule: “A small unit gives a big number. A big unit gives a small number.”</p>
<div class="dnm"><b>Do not miss:</b> the object does not change, only the unit. Start at 0 on both rulers. 12 inches = 1 foot, 3 feet = 1 yard; a centimeter is smaller than an inch.</div>
<h4>Key model</h4><p>One object over two rulers (inches on top, centimeters below), and one object under small cubes and big cubes.</p>
<h4>Avoid</h4><p>Converting with numbers (no 2.54). Students only compare the size of the unit and the size of the number.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: shapes, multiply, place value, add 2-digit numbers.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read a centimeter ruler from 0.</li><li>Read an inch ruler from 0.</li><li>12 inches = 1 foot.</li></ul>
<div class="dnm"><b>Gate:</b> if a student starts at 1 or at the end of the ruler, practice “Start at 0” with a real ruler first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>inch</b> = a unit of length; 12 inches = 1 foot</li><li><b>foot</b> = 12 inches; 3 feet = 1 yard</li><li><b>centimeter</b> = a unit smaller than an inch</li></ul>
<h4>Teacher words</h4><ul><li>“Same pencil. Two units.”</li><li>“Which unit is smaller? So which number is bigger?”</li></ul>
<h4>Routine</h4><p>Start at 0, read the end, say the unit. Then the other ruler. Then the rule. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Small cubes and big cubes under one ribbon: 8 and 4.</li><li>One pencil on two rulers: 4 inches, about 10 cm.</li><li>Order the units: centimeter, inch, foot, yard.</li></ol>
<h4>Watch for</h4><ul><li><b>“The pencil got longer”</b>: “Did the pencil change? Only the unit changed.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A reads the inch ruler, B reads the centimeter ruler. Both say the rule.</p>
<h4>Watch for</h4><ul><li><b>Bigger unit, bigger number</b>: “Big cubes: do you need more or fewer?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Real rulers and cubes on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: one object in two units and the rule. Leave the ★★★ feet and yards problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Brush: 5 inches, about 13 cm. Shows: reads two rulers from 0.</li><li>Centimeters give the bigger number. Shows: links the unit size to the number.</li></ul>
<h4>Show call</h4><p>Show a book measured as 9 inches and about 23 cm. “Which number is bigger? Why?”</p>""",
    "Sheet": sheet_guide("“It is ___ inches. It is about ___ centimeters.” “A small unit gives a big number.”", "Inch rulers, centimeter rulers, small and big cubes, a foot ruler and a yardstick."),
}
L["warm_guide"] = warm_guide(["shapes", "multiply", "place value", "add 2-digit numbers"], "Give a shape to touch for box 1 and base ten for boxes 3 and 4.")
L["learn_guide"] = _gd(
    intro="In this lesson we will measure one object in two units.",
    point="Same object, two units: a small unit gives a big number.",
    ell="Pre-teach inch, foot, centimeter. Hold up a foot ruler and a centimeter ruler. Frame: “It is ___ inches.”",
    student="“A small unit gives a big number.” Choral, partner, alone.",
    tier2="EE access (M.EE.2.MD.3, order objects by length): line up 3 strips and order them shortest to longest before using rulers.",
    watch="Students who think the object changed. Response: “Same pencil. Only the unit changed.”")

T2 = lambda inch: [NL(0, inch + 1, [inch]), {"k": "cube"}]
finish(L, {
    "prereq": [
        dict(intro="We find the length of the crayon in centimeters.", point="Start at 0, read the end.",
             steps=["Put your finger on 0.", "Slide to the end of the crayon.", "Read the number: 4 cm."],
             ell="Frame: “It is ___ centimeters.”", tier2="Use a real ruler and a real crayon.",
             watch="Reading 5 (counting the marks from 1). Response: “Start at 0. Count the spaces.”", tools=[NL(0, 5, [4])],
             stuck="Gate: if students do not start at 0, practice with a real ruler first."),
        dict(intro="We find the length of the pencil in inches.", point="Read an inch ruler from 0.",
             steps=["Find 0 under the pencil.", "Read the number at the tip: 5."],
             ell="Point to the word “inches”. Frame: “It is ___ inches.”", tier2="Count the inch spaces with a finger: 1, 2, 3, 4, 5.",
             watch="Writing 6 (the last number on the ruler). Response: “Look at the red line at the tip.”", tools=[NL(0, 7, [5])]),
        dict(intro="We remember how many inches make 1 foot.", point="12 inches = 1 foot.",
             steps=["Show a foot ruler.", "Count its inches: 12.", "Circle foot."],
             ell="Say “foot, feet” with the ruler. Frame: “12 inches is 1 foot.”", tier2="Hold a 12-inch ruler and a yardstick side by side.",
             watch="Circling yard. Response: “A yard is 3 feet. Our ruler is 1 foot.”"),
    ],
    "ido": [
        dict(intro="We measure one ribbon twice: with small cubes and with big cubes.", point="A big unit gives fewer units.",
             steps=["Count the small cubes: 8.", "Count the big cubes: 4.", "Say: “Big cubes, fewer cubes.”"],
             say="“Same ribbon. Why is 4 less than 8?”", student="“The big cubes are bigger, so I need fewer.”",
             ell="Gesture small and big with hands. Frame: “The ___ cubes are bigger, so I need fewer.”",
             tier2="Build it with real cubes: 8 small, then swap pairs for big ones.",
             watch="Saying the ribbon with 8 cubes is longer. Response: “Is it the same ribbon? Yes. Only the cubes changed.”",
             tools=[{"k": "cube"}]),
        dict(intro="We find the length of one pencil in inches and in centimeters.", point="Both rulers start at 0; centimeters give the bigger number.",
             steps=["Find 0 on both rulers.", "Read the inch ruler: 4.", "Read the cm ruler: about 10.", "Say the rule."],
             say="“4 inches, about 10 centimeters. Which unit is smaller?”", student="“Centimeters are smaller, so the number is bigger.”",
             ell="Point to the words inches and cm. Frame: “It is ___ inches. It is about ___ centimeters.”",
             tier2="Cover the cm ruler first; read inches only. Then uncover it.",
             watch="Reading the cm number on the inch ruler. Response: “Top ruler: inches. Bottom ruler: centimeters.”", tools=T2(4)),
        dict(intro="We order the units from shortest to longest.", point="centimeter, inch, foot, yard.",
             steps=["Show 1 cm with fingers.", "Show 1 inch.", "Show a foot ruler, then a yardstick.", "Write the order."],
             ell="Show each unit as you say its name. Frame: “A ___ is shorter than a ___.”",
             tier2="Give 4 cards with a picture of each unit to put in order.",
             watch="Putting inch before centimeter. Response: “Put them side by side. Which is shorter?”"),
    ],
    "wedo": [
        dict(intro="We measure the straw with small cubes and with big cubes.", point="Big unit, fewer units: 1 big cube covers 2 small cubes, so 10 small cubes = 5 big cubes.",
             steps=["Count the small cubes: 10.", "Count the big cubes: 5.", "Say the rule."],
             ell="Partners: A says “small cubes: 10”, B says “big cubes: 5”.", tier2="Real cubes on a paper straw.",
             watch="Counting one big cube twice. Response: “Touch each cube once.”", tools=[{"k": "cube"}]),
        dict(intro="We find the length of the marker in inches and in centimeters.", point="6 inches, about 15 cm: the cm number is bigger because a centimeter is a smaller unit.",
             steps=["Find 0 on both rulers.", "Read the inch ruler: 6.", "Read the cm ruler: about 15."],
             ell="Frame: “It is ___ inches. It is about ___ centimeters.”", tier2="A finger follows the red line down.",
             watch="Writing 16 cm (the next number). Response: “Which mark is closest to the red line?”", tools=T2(6)),
        dict(intro="We find how many feet make 1 yard.", point="3 feet = 1 yard.",
             steps=["Put 3 foot rulers end to end.", "Put a yardstick beside them.", "Write 3."],
             ell="Say “yard” with the yardstick. Frame: “3 feet is 1 yard.”", tier2="Lay 3 real foot rulers on a yardstick.",
             watch="Writing 12. Response: “12 is inches in a foot. How many feet in a yard?”"),
        dict(intro="We think: same book, smaller unit.", point="A smaller unit gives a bigger number.",
             steps=["Which is smaller: inch or cm?", "Smaller unit, more units.", "Circle bigger."],
             say="“Do you need more centimeters or more inches to cover the book?”", ell="Frame: “Centimeters are smaller, so the number is ___.”",
             tier2="Show one inch and one centimeter on the rulers.", watch="Circling smaller. Response: “Small units: do you need more or fewer?”"),
    ],
    "youdo": [
        dict(intro="Find the length of the eraser in inches and in centimeters.", point="2 inches, about 5 cm: more centimeters fit, because a centimeter is smaller than an inch.",
             steps=["1. Find 0 on both rulers.", "2. Read inches at the red line.", "3. Read cm at the red line."],
             tell="“Start at 0. Read the mark at the red line.”", ell="Frame: “It is ___ inches. It is about ___ centimeters.”",
             tier2="Cover the cm ruler. Read inches first.", watch="Writing 3 inches (the next mark). Response: “Follow the red line down.”", tools=T2(2)),
        dict(intro="Find the length of the crayon in small cubes and in big cubes.", point="6 small cubes, 3 big cubes: 1 big cube is as long as 2 small cubes, so we need half as many.",
             steps=["1. Count the small cubes.", "2. Count the big cubes.", "3. Write both."],
             tell="“Touch each cube once.”", ell="Frame: “small cubes: ___, big cubes: ___.”",
             tier2="Real cubes on the picture.", watch="Writing 3 small and 6 big. Response: “Which row has more cubes?”", tools=[{"k": "cube"}]),
        dict(intro="Complete: 1 foot = ___ inches.", point="12 inches = 1 foot.",
             steps=["1. Think of a foot ruler.", "2. Count its inches.", "3. Write 12."],
             tell="“A foot ruler has 12 inches.”", ell="Frame: “1 foot is ___ inches.”",
             tier2="Give a foot ruler to count on.", watch="Writing 3. Response: “3 feet make a yard. How many inches in a foot?”"),
        dict(intro="Find the length of the glue stick in inches and in centimeters.", point="3 inches, about 8 cm: the smaller unit gives the bigger number.",
             steps=["1. Find 0 on both rulers.", "2. Read inches: 3.", "3. Find the closest cm mark: 8."],
             tell="“The red line is between 7 and 8. Which is closer?”", ell="Frame: “It is about ___ centimeters.”",
             tier2="Forced choice: “7 or 8?”", watch="Writing 7. Response: “Look closely. Is the line nearer 7 or 8?”", tools=T2(3)),
        dict(intro="Each part is 1 foot. Find 2 feet in inches.", point="2 feet = 12 + 12 = 24 inches.",
             steps=["1. Each part is 12 inches.", "2. Add 12 + 12.", "3. Write 24."],
             tell="“1 foot is 12 inches. Two parts, so add.”", ell="Frame: “2 feet is ___ inches.”",
             tier2="Two foot rulers end to end; count on from 12.", watch="Writing 14 (12 + 2). Response: “Each foot is 12 inches. Add 12 and 12.”",
             tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 12], "unit": "inches", "answer": 24}]),
        dict(intro="The door is 2 yards tall. Think about the number in feet.", point="Feet are smaller than yards, so the number is bigger.",
             steps=["1. Which is smaller: foot or yard?", "2. Smaller unit, bigger number.", "3. Circle bigger."],
             tell="“A foot is smaller than a yard.”", ell="Frame: “Feet are smaller, so the number is ___.”",
             tier2="Show a yardstick and a foot ruler.", watch="Circling smaller. Response: “How many feet fit in one yard?”"),
        dict(intro="Write 12 inches in feet.", point="12 inches = 1 foot.",
             steps=["1. Read the ribbon: 12 inches.", "2. 12 inches is 1 foot.", "3. Write 1."],
             tell="“How many inches make 1 foot?”", ell="Frame: “12 inches is ___ foot.”",
             tier2="Lay a foot ruler on the picture.", watch="Writing 12 feet. Response: “The unit is now feet. 12 inches is 1 foot.”",
             tools=[NL(0, 12, [12])], reveals="Converts inches to feet."),
        dict(intro="Compare 3 feet and 1 yard.", point="3 feet = 1 yard, so they are the same.",
             steps=["1. 1 yard = 3 feet.", "2. So 3 feet and 1 yard are equal.", "3. Circle the same."],
             tell="“How many feet make 1 yard?”", ell="Frame: “3 feet is the same as 1 yard.”",
             tier2="3 foot rulers beside a yardstick.", watch="Circling 3 feet because 3 is bigger than 1. Response: “Look at the units, not only the numbers.”",
             reveals="Compares lengths in two units."),
    ],
    "exit": [
        dict(intro="Find the length of the brush in inches and in centimeters.", point="5 inches, about 13 cm: same brush, the smaller unit gives the bigger number.",
             ell="Read aloud. Frame: “It is ___ inches. It is about ___ centimeters.”", tier2="Allow a real ruler.",
             watch="Writing 12 cm. Response: “Is the red line nearer 12 or 13?”", reveals="Reads two rulers from 0.", tools=T2(5)),
        dict(intro="Think: one pencil, two units.", point="Centimeters are smaller, so the number is bigger.",
             ell="Point to the two words.", tier2="Show 1 inch and 1 cm on rulers.",
             watch="Circling inches. Response: “Which unit is smaller?”", reveals="Links unit size to the number."),
    ],
})


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; tools on every problem; warm-up wording
from defs._g2gap import S, close_gaps, CONV, COL, BUN, PV, ARR, SHAPE  # noqa: E402


def _r(unit, end, length, obj="pencil"):
    return {"k": "ruler", "unit": unit, "start": 0, "end": end, "length": length, "object": obj}


def _cubes(small, big):
    return {"k": "unitmeasure", "mode": "length", "items": [{"name": "ribbon", "len": small, "color": "red"}], "unit": "cubes", "units": True}


def _both(inch, cm, obj):
    return S([f"Lay the {obj} on a ruler at 0, inch side: {inch} inches.", f"Turn the ruler to the cm side: about {cm} cm."],
             ["Draw the object on a line. Mark inches above it and cm below it.", "More small marks fit under it."],
             "“Centimeters are smaller, so there are more of them.”", [_r("in", inch, 12, obj), _r("cm", cm, 30, obj)])


close_gaps(L, {
    "prereq": [
        S(["Lay a crayon on a ruler at 0.", "Read the number at the end: 4."], ["Draw the crayon on a line from 0. Count the spaces."], "“Start at 0. Count the spaces.”", [_r("cm", 4, 10, "crayon")]),
        S(["Lay a pencil on an inch ruler at 0.", "Read the end: 5."], ["Draw the pencil on a line from 0. Count the spaces."], "“Start at 0.”", [_r("in", 5, 12, "pencil")]),
        S(["Hold a 12 inch ruler. It is 1 foot long.", "A yard stick is 3 rulers."], ["Draw 1 ruler: 12 inches. Draw 3 rulers: 1 yard."], "“12 inches is 1 foot.”", [CONV("ft-in", [1, 2]), CONV("yd-ft", [1])]),
    ],
    "ido": [
        S(["Measure a ribbon with small cubes: 8.", "Measure it with big cubes: 4."], ["Draw the ribbon. Draw small boxes under it, then big boxes."], "“Bigger units: fewer of them.”", [_cubes(8, 4)]),
        _both(4, 10, "pencil"),
        S(["Show a cm cube, an inch tile, a ruler and a yard stick.", "Line them up from short to long."], ["Draw a short bar for cm, longer for inch, foot, yard."], "“cm, inch, foot, yard: short to long.”", [_r("cm", 1, 10, "ribbon"), CONV("yd-ft", [1])]),
    ],
    "wedo": [
        S(["Measure a straw with small cubes: 10.", "Measure it with big cubes: 5."], ["Draw the straw. Draw small boxes under it, then big boxes."], "“Big cube is 2 small cubes.”", [_cubes(10, 5)]),
        _both(6, 15, "crayon"),
        S(["Lay 3 rulers (1 foot each) along a yard stick.", "Count the rulers: 3."], ["Draw a yard bar. Split it into 3 feet."], "“1 yard is 3 feet.”", [CONV("yd-ft", [1, 2, 3])]),
        S(["Measure a book with an inch ruler, then with cm.", "Compare the 2 numbers."], ["Draw the book with inch marks and cm marks."], "“Small units: a bigger number.”", [_r("in", 10, 12, "stick"), _r("cm", 25, 30, "stick")]),
    ],
    "youdo": [
        _both(2, 5, "crayon"),
        S(["Measure a crayon with small cubes: 6.", "With big cubes: 3."], ["Draw the crayon. Draw small boxes, then big boxes."], "“Big cubes: fewer of them.”", [_cubes(6, 3)]),
        S(["Lay 1 ruler down. Count the inch marks: 12."], ["Draw 1 foot. Mark 12 inches."], "“1 foot is 12 inches.”", [CONV("ft-in", [1]), _r("in", 12, 12, "stick")]),
        _both(3, 8, "stick"),
        S(["Lay 2 rulers end to end.", "Count: 12, 24 inches."], ["Draw 2 bars of 12 inches."], "“Each foot is 12 inches.”", [CONV("ft-in", [1, 2]), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 12], "unit": "inches"}]),
        S(["Lay 2 yard sticks on the floor.", "Lay rulers along them: 6 feet."], ["Draw 2 yards. Split each into 3 feet."], "“Feet are smaller: more of them.”", [CONV("yd-ft", [1, 2])]),
        S(["Lay the 12 inch ribbon on a ruler.", "It is exactly 1 ruler: 1 foot."], ["Draw the ribbon by a 1 foot ruler."], "“12 inches is 1 foot.”", [CONV("ft-in", [1]), _r("in", 12, 12, "ribbon")]),
        S(["Lay 3 rulers by a yard stick.", "They match."], ["Draw 3 feet and 1 yard: same length."], "“3 feet is 1 yard.”", [CONV("yd-ft", [1])]),
    ],
    "exit": [
        _both(5, 13, "stick"),
        S(["Measure a pencil in inches and in cm.", "Compare the numbers."], ["Draw the pencil with inch marks and cm marks."], "“Smaller units: bigger number.”", [_r("in", 6, 12, "pencil"), _r("cm", 15, 30, "pencil")]),
    ],
}, [
    dict(intro="In this box we count the sides of a hexagon.", steps=["Put a dot on one side.", "Count each side once: 6."], point="A hexagon has 6 sides.",
         ell="Frame: “A hexagon has ___ sides.”", tier2="Make it with 6 straws.", watch="Counting a side twice. Response: “Start at the dot.”", tools=[SHAPE("hexagon")],
         support=S(["Make a hexagon with 6 straws."], ["Number each side 1 to 6."], "“Hexa means 6.”", [SHAPE("hexagon")])),
    dict(intro="In this box we find 5 × 4.", steps=["5 groups of 4, or 4 groups of 5.", "Count in 5s: 5, 10, 15, 20."], point="5 × 4 is 4 fives: 20.",
         ell="Frame: “5 × 4 = ___.”", tier2="Count in 5s on fingers.", watch="Writing 9 (adds). Response: “Groups. Count in 5s.”", tools=[ARR(4, 5)],
         support=S(["Make 4 towers of 5 cubes. Count in 5s."], ["Draw 4 rows of 5 dots."], "“4 fives is 20.”", [ARR(4, 5)])),
    dict(intro="In this box we put the parts together.", steps=["300 is 3 hundreds.", "40 is 4 tens. 6 is 6 ones.", "Write 346."], point="Each part goes in its own place.",
         ell="Frame: “300 + 40 + 6 = ___.”", tier2="Build it with base 10.", watch="Writing 30,046. Response: “One digit in each place.”", tools=[PV(346)],
         support=S(["Build 3 flats, 4 rods, 6 cubes."], ["Write 3, 4, 6 in the H T O chart."], "“Hundreds, tens, ones.”", [PV(346)])),
    dict(intro="In this box we add 46 + 27.", steps=["Ones: 6 + 7 = 13. Exchange.", "Tens: 4 + 2 + 1 = 7.", "Write 73."], point="13 ones is 1 ten and 3 ones.",
         ell="Frame: “46 + 27 = ___.”", tier2="Build with base 10.", watch="Writing 63. Response: “Add the exchanged ten.”", tools=[COL("+", 46, 27)],
         support=S(["Build 46 and 27. Swap 10 cubes for a rod: 73."], ["Draw sticks and dots. Ring 10 dots."], "“10 ones make 1 ten.”", [BUN(73), COL("+", 46, 27)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The ruler first, then the unit table, then a double number line of the two units.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}, {"k": "grid", "cols": 5, "rows": 4}],
        [{"k": "pvchart", "digits": 346}, {"k": "base10", "a": 346, "op": "show"}, {"k": "arrowcards", "n": 346, "split": True}],
        [{"k": "column", "op": "+", "a": 46, "b": 27, "mode": "steps"}, {"k": "bundles", "tens": 7, "ones": 3}, {"k": "base10", "a": 46, "b": 27, "op": "+"}],
    ],
    "prereq": [
        [{"k": "ruler", "unit": "cm", "start": 0, "end": 4, "length": 10, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": "all", "marks": [4]}],
        [{"k": "ruler", "unit": "in", "start": 0, "end": 5, "length": 12, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": "all", "marks": [5]}],
        [{"k": "convert", "pair": "ft-in", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 24, "step": 12, "label": "in"}, "pairs": [[1, 12], [2, 24]]}],
    ],
    "ido": [
        [{"k": "cube"}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "ribbon", "len": 8, "color": "red"}], "unit": "cubes", "units": True}],
        [{"k": "ruler", "unit": "in", "start": 0, "end": 4, "length": 12, "object": "pencil"}, {"k": "cube"}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": "all", "marks": [4]}],
        [{"k": "ruler", "unit": "cm", "start": 0, "end": 1, "length": 10, "object": "ribbon"}, {"k": "convert", "pair": "yd-ft", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "yd"}, "bottom": {"from": 0, "to": 3, "step": 3, "label": "ft"}, "pairs": [[1, 3]]}],
    ],
    "wedo": [
        [{"k": "cube"}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "ribbon", "len": 10, "color": "red"}], "unit": "cubes", "units": True}],
        [{"k": "ruler", "unit": "in", "start": 0, "end": 6, "length": 12, "object": "crayon"}, {"k": "cube"}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": "all", "marks": [6]}],
        [{"k": "convert", "pair": "yd-ft", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "yd"}, "bottom": {"from": 0, "to": 9, "step": 3, "label": "ft"}, "pairs": [[1, 3], [2, 6], [3, 9]]}],
        [{"k": "ruler", "unit": "in", "start": 0, "end": 10, "length": 12, "object": "stick"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[0, 10, "10 in"]]}],
    ],
    "youdo": [
        [{"k": "ruler", "unit": "in", "start": 0, "end": 2, "length": 12, "object": "crayon"}, {"k": "cube"}, {"k": "numberline", "from": 0, "to": 3, "step": 1, "labels": "all", "marks": [2]}],
        [{"k": "cube"}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "ribbon", "len": 6, "color": "red"}], "unit": "cubes", "units": True}],
        [{"k": "ruler", "unit": "in", "start": 0, "end": 12, "length": 12, "object": "stick"}, {"k": "convert", "pair": "ft-in", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 12, "step": 12, "label": "in"}, "pairs": [[1, 12]]}],
        [{"k": "ruler", "unit": "in", "start": 0, "end": 3, "length": 12, "object": "stick"}, {"k": "cube"}, {"k": "numberline", "from": 0, "to": 4, "step": 1, "labels": "all", "marks": [3]}],
        [{"k": "convert", "pair": "ft-in", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 24, "step": 12, "label": "in"}, "pairs": [[1, 12], [2, 24]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 12], "unit": "inches", "answer": 24}],
        [{"k": "convert", "pair": "yd-ft", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "yd"}, "bottom": {"from": 0, "to": 6, "step": 3, "label": "ft"}, "pairs": [[1, 3], [2, 6]]}],
        [{"k": "ruler", "unit": "in", "start": 0, "end": 12, "length": 12, "object": "ribbon"}, {"k": "convert", "pair": "ft-in", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 12, "step": 12, "label": "in"}, "pairs": [[1, 12]]}],
        [{"k": "convert", "pair": "yd-ft", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "yd"}, "bottom": {"from": 0, "to": 3, "step": 3, "label": "ft"}, "pairs": [[1, 3]]}],
    ],
    "exit": [
        [{"k": "ruler", "unit": "in", "start": 0, "end": 5, "length": 12, "object": "stick"}, {"k": "cube"}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "marks": [5]}],
        [{"k": "ruler", "unit": "in", "start": 0, "end": 6, "length": 12, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "jumps": [[0, 6, "6 in"]]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}, {"k": "dots"}),
        ({"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}),
        ([{"k": "base10", "a": 346, "op": "show"}, {"k": "pvchart", "digits": 346}], {"k": "pvchart", "digits": 346}),
        ([{"k": "base10", "a": 46, "b": 27, "op": "+"}, {"k": "pvchart", "digits": 46}], {"k": "bundles", "tens": 7, "ones": 3}),
    ],
    "prereq": [
        ({"k": "ruler", "unit": "cm", "start": 0, "end": 4, "length": 10, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": "all", "marks": [4]}),
        ({"k": "ruler", "unit": "in", "start": 0, "end": 5, "length": 12, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": "all", "marks": [5]}),
        ({"k": "convert", "pair": "ft-in", "rows": [1, 2]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 24, "step": 12, "label": "in"}, "pairs": [[1, 12], [2, 24]]}, {"k": "convert", "pair": "ft-in", "rows": [1, 2]}]),
    ],
    "ido": [
        ({"k": "unitmeasure", "mode": "length", "items": [{"name": "ribbon", "len": 8, "color": "red"}], "unit": "cubes", "units": True}, {"k": "cube"}),
        ({"k": "ruler", "unit": "in", "start": 0, "end": 4, "length": 12, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": "all", "marks": [4]}),
        ({"k": "ruler", "unit": "cm", "start": 0, "end": 1, "length": 10, "object": "ribbon"}, {"k": "convert", "pair": "yd-ft", "rows": [1]}),
    ],
    "wedo": [
        ({"k": "unitmeasure", "mode": "length", "items": [{"name": "ribbon", "len": 10, "color": "red"}], "unit": "cubes", "units": True}, {"k": "cube"}),
        ({"k": "ruler", "unit": "in", "start": 0, "end": 6, "length": 12, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 7, "step": 1, "labels": "all", "marks": [6]}),
        ({"k": "convert", "pair": "yd-ft", "rows": [1, 2, 3]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "yd"}, "bottom": {"from": 0, "to": 9, "step": 3, "label": "ft"}, "pairs": [[1, 3], [2, 6], [3, 9]]}, {"k": "convert", "pair": "yd-ft", "rows": [1, 2, 3]}]),
        ({"k": "ruler", "unit": "in", "start": 0, "end": 10, "length": 12, "object": "stick"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[0, 10, "10 in"]]}),
    ],
    "youdo": [
        ({"k": "ruler", "unit": "in", "start": 0, "end": 2, "length": 12, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 3, "step": 1, "labels": "all", "marks": [2]}),
        ({"k": "unitmeasure", "mode": "length", "items": [{"name": "ribbon", "len": 6, "color": "red"}], "unit": "cubes", "units": True}, {"k": "cube"}),
        ({"k": "ruler", "unit": "in", "start": 0, "end": 12, "length": 12, "object": "stick"}, {"k": "convert", "pair": "ft-in", "rows": [1]}),
        ({"k": "ruler", "unit": "in", "start": 0, "end": 3, "length": 12, "object": "stick"}, {"k": "numberline", "from": 0, "to": 4, "step": 1, "labels": "all", "marks": [3]}),
        ({"k": "convert", "pair": "ft-in", "rows": [1, 2]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 12], "unit": "inches", "answer": 24}),
        ({"k": "convert", "pair": "yd-ft", "rows": [1, 2]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "yd"}, "bottom": {"from": 0, "to": 6, "step": 3, "label": "ft"}, "pairs": [[1, 3], [2, 6]]}, {"k": "convert", "pair": "yd-ft", "rows": [1, 2]}]),
        ({"k": "ruler", "unit": "in", "start": 0, "end": 12, "length": 12, "object": "ribbon"}, {"k": "convert", "pair": "ft-in", "rows": [1]}),
        ({"k": "convert", "pair": "yd-ft", "rows": [1]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "yd"}, "bottom": {"from": 0, "to": 3, "step": 3, "label": "ft"}, "pairs": [[1, 3]]}, {"k": "convert", "pair": "yd-ft", "rows": [1]}]),
    ],
    "exit": [
        ({"k": "ruler", "unit": "in", "start": 0, "end": 5, "length": 12, "object": "stick"}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "marks": [5]}),
        ({"k": "ruler", "unit": "in", "start": 0, "end": 6, "length": 12, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "jumps": [[0, 6, "6 in"]]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 sides (fingers or the 6 card): 6 sides', tool={'k': 'shapes2d', 'shape': 'hexagon', 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 4 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'array', 'rows': 4, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 300 + 40 + 6 with your number cards.', choices=[345, 346, 347], answer=346, correct_when='Shows 346 (number cards, arrow cards or base ten): 346', tool={'k': 'pvchart', 'digits': 346}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 46 + 27 with your number cards.', choices=[72, 73, 74], answer=73, correct_when='Shows 73 (the number cards): 73', tool={'k': 'bundles', 'tens': 7, 'ones': 3}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 cm (fingers or the 4 card): 4 cm', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 4, 'length': 10, 'object': 'crayon'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 inches (fingers or the 5 card): 5 inches', tool={'k': 'ruler', 'unit': 'in', 'start': 0, 'end': 5, 'length': 12, 'object': 'pencil'}),
        dict(mode='hold_up', card='word', prompt='Show the card: 1 foot or 1 yard?', choices=['1 foot', '1 yard'], answer='1 foot', correct_when='Shows 1 foot: 1 foot', tool={'k': 'convert', 'pair': 'ft-in', 'rows': [1, 2]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 small cubes (fingers or the 8 card): 8 small cubes · 4 big cubes', tool={'k': 'cube'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 inches (fingers or the 4 card): 4 inches · about 10 cm', tool={'k': 'ruler', 'unit': 'in', 'start': 0, 'end': 4, 'length': 12, 'object': 'pencil'}),
        dict(mode='say', prompt='Tell me the order, from the start.', frame='___, then ___, then ___, then ___.', correct_when='Says it (or points while the adult says it): centimeter, inch, foot, yard', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 1, 'length': 10, 'object': 'ribbon'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 small cubes (fingers or the 10 card): 10 small cubes · 5 big cubes', tool={'k': 'cube'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 inches (fingers or the 6 card): 6 inches · about 15 cm', tool={'k': 'ruler', 'unit': 'in', 'start': 0, 'end': 6, 'length': 12, 'object': 'crayon'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'convert', 'pair': 'yd-ft', 'rows': [1, 2, 3]}),
        dict(mode='hold_up', card='word', prompt='Show the card: bigger or smaller?', choices=['bigger', 'smaller'], answer='bigger', correct_when='Shows bigger: bigger (centimeters are smaller units, so there are more of them)', tool={'k': 'ruler', 'unit': 'in', 'start': 0, 'end': 10, 'length': 12, 'object': 'stick'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 inches (fingers or the 2 card): 2 inches · about 5 cm', tool={'k': 'ruler', 'unit': 'in', 'start': 0, 'end': 2, 'length': 12, 'object': 'crayon'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 small cubes (fingers or the 6 card): 6 small cubes · 3 big cubes', tool={'k': 'cube'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'ruler', 'unit': 'in', 'start': 0, 'end': 12, 'length': 12, 'object': 'stick'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 inches (fingers or the 3 card): 3 inches · about 8 cm', tool={'k': 'ruler', 'unit': 'in', 'start': 0, 'end': 3, 'length': 12, 'object': 'stick'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 (the number cards): 24', tool={'k': 'convert', 'pair': 'ft-in', 'rows': [1, 2]}),
        dict(mode='hold_up', card='word', prompt='Show the card: bigger or smaller?', choices=['bigger', 'smaller'], answer='bigger', correct_when='Shows bigger: bigger (2 yards = 6 feet)', tool={'k': 'convert', 'pair': 'yd-ft', 'rows': [1, 2]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 foot (fingers or the 1 card): 1 foot', tool={'k': 'ruler', 'unit': 'in', 'start': 0, 'end': 12, 'length': 12, 'object': 'ribbon'}),
        dict(mode='point', prompt='Point to the longer length.', correct_when='Points to the same (3 feet = 1 yard)', tool={'k': 'convert', 'pair': 'yd-ft', 'rows': [1]}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 inches (fingers or the 5 card): 5 inches · about 13 cm', tool={'k': 'ruler', 'unit': 'in', 'start': 0, 'end': 5, 'length': 12, 'object': 'stick'}),
        dict(mode='point', prompt='Point to the unit that gives the bigger number.', correct_when='Points to centimeters', tool={'k': 'ruler', 'unit': 'in', 'start': 0, 'end': 6, 'length': 12, 'object': 'pencil'}),
    ],
})
