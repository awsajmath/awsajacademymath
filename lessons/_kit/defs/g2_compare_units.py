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
