"""G2 · Measure in millimetres.
Sources: WRM Y3 Spring Block 2 (Length and perimeter) Step 2 teaching slides, worksheet, TA pre-teach, answers and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_yb16.py): lines and classroom objects above a ruler
with millimeter marks (labeled in cm or in mm), a 0 to 20 mm scale with lettered arrows, a ruler with a start dot to draw
on, and 1 cm drawn big as 10 mm. Lengths are written in mm only (no ___ cm ___ mm: that is a later step)."""
import svg
from lessons import BOX, SBOX, choices, _gd
from defs._cc_b2 import frame, finish, sheet_guide, warm_guide, poly
from defs._yb16 import on_ruler, draw_on, arrows_mm, units_scale

RU = lambda s, e, obj="ribbon", n=10: {"k": "ruler", "unit": "cm", "length": n, "start": s, "end": e, "mm": True, "object": obj}
NL = lambda marks, a=0, b=20: {"k": "numberline", "from": a, "to": b, "step": 1, "labels": "all", "marks": list(marks)}
MM = lambda: frame(f'{BOX} mm')
pic = lambda s: f'<div class="vis">{s}</div>'

L = dict(
    id="G2_Measure_in_millimetres", warm_h=30, check_h=46,
    tools=["ruler", "numberline", "convert", "grid"],
    grade="Grade 2",
    title="Measure in millimeters",
    slug="g2-measure-in-millimetres",  # site title "Measure in millimetres"; US spelling on the page
    ican="I can measure and draw lines in millimeters.",
    ccss="2.MD.A.1",
    wrm="WRM Year 3 · Spring Block 2 · Step 2",
    student_intro="In this lesson we will measure lines in millimeters. 10 millimeters make 1 centimeter.",
    warm4=[
        dict(q=f'Write the number that is 10 more.{frame(f"345 → {BOX}")}', a="355", slide="10 more than 345 is ___",
             strand="Place value", when="last term"),
        dict(q='<p class="big">4 × 5 =</p>', a="20", slide="4 × 5 = ___", strand="Multiply", when="last month", calc=True),
        dict(q=f'Count the sides.{pic(poly(6))}{frame(f"A hexagon has {BOX} sides.")}', a="6", slide="A hexagon has ___ sides.",
             strand="Shapes", when="last term"),
        dict(q='<p class="big">36 + 47 =</p>', a="83", slide="36 + 47 = ___", strand="Add and subtract", when="fluency", calc=True),
    ],
    prereq=[
        dict(q=f'Find the length.{pic(on_ruler(9, color="blue", n=10, mm=False))}{frame(f"{BOX} cm")}', a="9 cm", slide="How long is the line? ___ cm"),
        dict(q=f'Circle the better estimate for the length of a pencil.{choices(["1 m", "15 cm"])}', a="15 cm",
             slide="A pencil is about: 1 m or 15 cm?"),
        dict(q=f'Count in 10s.{frame(f"40, 50, 60, {BOX}")}', a="70", slide="Count in 10s: 40, 50, 60, ___"),
    ],
    intro=dict(
        vocab=[("millimeter", "a very small unit of length (mm): 10 mm = 1 cm"), ("centimeter", "a small unit of length (cm)"),
               ("interval", "the space between two marks")],
        svg=units_scale(),
        rule="1 cm has 10 small intervals. Each small interval is 1 mm. Count the 10s, then count on the 1s.",
        stem="The line is ___ mm long.",
    ),
    ido=[
        dict(prompt="Find the length of the green line in millimeters.", wide=True, svg=on_ruler(4, color="green", n=10, labels="mm"),
             work=MM(), a="40 mm"),
        dict(prompt="Find the length of the blue line in millimeters.", wide=True, svg=on_ruler(6.4, color="blue", n=10), work=MM(),
             a="64 mm (60 mm and 4 more)"),
        dict(prompt="Find the length that arrow A points to.", wide=True, svg=arrows_mm([("A", 15)]), work=frame(f'A = {BOX} mm'), a="15 mm"),
    ],
    wedo=[
        dict(prompt="Find the length of the crayon in millimeters.", wide=True, svg=on_ruler(5.5, kind="crayon", n=8, labels="mm"),
             work=MM(), a="55 mm"),
        dict(prompt="Find the lengths that the arrows point to.", wide=True, svg=arrows_mm([("B", 4), ("C", 19)]),
             work=frame(f'B = {BOX} mm&nbsp;&nbsp; C = {BOX} mm'), a="B = 4 mm · C = 19 mm"),
        dict(prompt="Tiny says, “The line is 62 mm long.” Is Tiny right? Circle.", wide=True, svg=on_ruler(5.2, color="purple", start=1, n=8),
             work=choices(["Yes", "No"]) + frame(f'The line is {BOX} mm long.'), a="No. It starts at 10 mm, not 0. It is 52 mm long."),
        dict(prompt="Draw a line 68 mm long. Start at the dot.", wide=True, svg=draw_on(8), work="", a="a line from 0 to 68 mm (6 cm and 8 small marks)"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the length of the red line in millimeters.", svg=on_ruler(3, color="red", n=5, labels="mm"), work=MM(), a="30 mm"),
        dict(stars=1, prompt="Find the length of the pencil in millimeters.", svg=on_ruler(5, kind="pencil", n=6, labels="mm"), work=MM(), a="50 mm"),
        dict(stars=1, prompt="Circle the longer length.", work=choices(["1 mm", "1 cm"]), a="1 cm"),
        dict(stars=2, prompt="Find the length of the orange line in millimeters.", wide=True, svg=on_ruler(4.6, color="orange", n=8), work=MM(),
             a="46 mm (40 mm and 6 more)"),
        dict(stars=2, prompt="Find the lengths that the arrows point to.", wide=True, svg=arrows_mm([("A", 8), ("B", 13)]),
             work=frame(f'A = {BOX} mm&nbsp;&nbsp; B = {BOX} mm'), a="A = 8 mm · B = 13 mm"),
        dict(stars=2, prompt="Draw a line 39 mm long. Start at the dot.", wide=True, svg=draw_on(6), work="", a="a line from 0 to 39 mm"),
        dict(stars=3, prompt="The line is 9 cm long. Write its length in millimeters.", wide=True, svg=on_ruler(9, color="green", n=10), work=MM(),
             a="90 mm (9 tens of mm)"),
        dict(stars=3, prompt="Line A is 40 mm. Line B is 4 cm. Circle.", work=choices(["A is longer", "B is longer", "They are the same"]),
             a="They are the same (4 cm = 40 mm)"),
    ],
    exit=[
        dict(prompt="Write how many millimeters are in 1 centimeter.", svg=units_scale().replace(">10 mm<", "> <"), work=MM(), a="10 mm"),
        dict(prompt="Find the length of the line in millimeters.", svg=on_ruler(7.5, color="blue", n=10), work=MM(), a="75 mm"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 2 · Measure in millimetres"
L["guide_url"] = "https://drive.google.com/file/d/1YmZks_MgPIZdxsvEuV7cuYVTYHLzW9ov/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Each centimeter is split into 10 equal millimeter intervals, so we count the 10s and then the extra 1s: “The line is ___ mm long.” “1 mm is smaller than 1 cm.”</p>
<div class="dnm"><b>Do not miss:</b> the small marks are millimeters, not centimeters. Start at 0. 9 cm and 90 mm are the same length.</div>
<h4>Key model</h4><p>A ruler with mm marks; 1 cm drawn big as 10 mm. Count 10, 20, 30 ... then the extra mm.</p>
<h4>Avoid</h4><p>Writing ___ cm ___ mm or converting with a rule (a later step).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: place value, multiply, shapes, add 2-digit numbers.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Measure from 0 in cm.</li><li>Estimate with cm and m.</li><li>Count in 10s.</li></ul>
<div class="dnm"><b>Gate:</b> if students read from the end of the ruler, fix lining up 0 first. Every mm reading depends on it.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>millimeter</b> = a very small unit (mm): 10 mm = 1 cm</li><li><b>centimeter</b> = a small unit (cm)</li><li><b>interval</b> = the space between two marks</li></ul>
<h4>Teacher words</h4><ul><li>“How many intervals between 0 and 1 cm?”</li><li>“Count in 10s, then count on the 1s.”</li><li>“Which is longer, 1 mm or 1 cm?”</li></ul>
<h4>Routine</h4><p>Line up 0, count the 10s, count on the 1s, say “___ mm”. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>1 cm drawn big: 10 intervals, each 1 mm.</li><li>A line on an mm ruler: 40 mm.</li><li>A line on a cm ruler: 60 mm and 4 more is 64 mm.</li><li>An arrow on a 0 to 20 mm scale.</li></ol>
<h4>Watch for</h4><ul><li><b>Calling each small mark 1 cm:</b> “Between 0 and 1 cm there are 10 intervals. Each is 1 mm.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A counts the 10s, B counts on the 1s; together: “The line is ___ mm long.”</p>
<h4>Watch for</h4><ul><li><b>Reading the end when the line starts at 10 mm:</b> “Where does it start? Line up 0.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Rulers with mm marks on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read a line in mm from 0. Leave drawing lines and the ★★★ problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>1 cm = 10 mm. Shows: the core fact.</li><li>75 mm. Shows: reads part of a cm (70 mm and 5 more).</li></ul>
<h4>Show call</h4><p>Show a 90 mm line and a 9 cm line. “Which is longer?” (The same length.)</p>""",
    "Sheet": sheet_guide("“The line is ___ mm long.” “There are 10 mm in 1 cm.” “1 mm is smaller than 1 cm.”",
                         "Rulers with mm marks, a big 1 cm = 10 mm strip, magnifying glass if you have one."),
}
L["warm_guide"] = warm_guide(["place value", "multiply", "shapes", "add 2-digit numbers"],
                             "Give base ten for box 1, counters for box 2 and a shape card for box 3.")
L["learn_guide"] = _gd(
    intro="In this lesson we will measure lines in millimeters. 10 millimeters make 1 centimeter.",
    point="1 cm is cut into 10 equal intervals, so each interval is 1 mm and 10 mm make 1 cm. That is why we count in 10s, then 1s.",
    ell="Pre-teach millimeter, centimeter, interval on the big 1 cm picture. Frame: “The line is ___ mm long.”",
    student="“There are 10 mm in 1 cm.” Choral, partner, alone.",
    tier2="Point to each of the 10 intervals in 1 cm and count 1 to 10. Then count 10, 20, 30 on the cm marks.",
    watch="Students who call each small mark 1 cm. Response: “How many small intervals make 1 cm?”")

finish(L, {
    "prereq": [
        dict(intro="In this problem we find the length of the line in cm.", point="Start at 0, read the end: 9 cm.",
             steps=["Find 0.", "Follow the red line at the end.", "Read 9."],
             ell="Frame: “The line is ___ cm long.”", tier2="Count the cm spaces with a finger.",
             watch="Reading 10 (the last number). Response: “Read the number at the red line.”", tools=[RU(0, 9)],
             stuck="Gate: practice lining up 0 with a real ruler."),
        dict(intro="In this problem we estimate the length of a pencil.", point="A pencil is short: about 15 cm. 1 m is as long as a meter stick.",
             ell="Show a pencil and a meter stick. Frame: “A pencil is about ___.”", tier2="Hold a real pencil next to a ruler.",
             watch="Circling 1 m. Response: “Is a pencil as long as the meter stick?”"),
        dict(intro="In this problem we count in 10s.", point="40, 50, 60, 70: each number is 1 ten more.",
             ell="Choral count in 10s with claps.", tier2="Use ten rods: add one rod each time.",
             watch="Writing 51, 52. Response: “We count in 10s, not 1s.”", tools=[NL([40, 50, 60, 70], 0, 100)]),
    ],
    "ido": [
        dict(intro="In this problem we measure the green line in millimeters.", point="The ruler counts in 10s of mm: the line ends at 40, so it is 40 mm.",
             steps=["Check the start is at 0.", "Follow the red line.", "Read 40.", "Say “The line is 40 mm long.”"],
             say="“Each number is 10 more millimeters. 10, 20, 30, 40.”", student="“The line is 40 mm long.”",
             ell="Point to mm on the ruler. Frame: “The line is ___ mm long.”", tier2="Count each 10 aloud with a finger.",
             watch="Writing 4. Response: “This ruler shows mm. Read the number: 40.”", tools=[RU(0, 4)]),
        dict(intro="In this problem we measure a line on a cm ruler in millimeters.", point="6 cm is 60 mm. Then 4 small intervals more: 64 mm.",
             steps=["Count the cm in 10s: 10, 20 ... 60.", "Count the small intervals after 6: 4.", "60 and 4 more is 64 mm."],
             say="“Count the 10s, then count on the 1s.”", student="“60 mm and 4 more is 64 mm.”",
             ell="Frame: “___ mm and ___ more is ___ mm.”", tier2="Cover the ruler after the end of the line.",
             watch="Writing 6 or 6.4. Response: “Each cm is 10 mm. Count in 10s.”", tools=[RU(0, 6.4)]),
        dict(intro="In this problem we read an arrow on a scale.", point="10 mm, then 5 more intervals: 15 mm.",
             steps=["Find 10 mm.", "Count the intervals after 10: 5.", "10 and 5 more is 15."],
             say="“Each small interval is 1 mm.”", student="“A is at 15 mm.”",
             ell="Frame: “A is at ___ mm.”", tier2="Count the intervals with a pencil tip.",
             watch="Writing 1 cm 5 or 1.5. Response: “Count the mm: 10 and 5 more.”", tools=[NL([15])]),
    ],
    "wedo": [
        dict(intro="In this problem we measure the crayon in millimeters.", point="50, then 5 more intervals: 55 mm.",
             steps=["Start at 0.", "Read the last 10 before the tip: 50.", "Count on 5."],
             ell="Partners: A counts the 10s, B counts on the 1s.", tier2="Cover the ruler after the tip.",
             watch="Writing 60. Response: “Is the tip at 60, or before it?”", tools=[RU(0, 5.5, "crayon")]),
        dict(intro="In this problem we read two arrows.", point="B is 4 intervals from 0: 4 mm. C is 1 before 20: 19 mm.",
             steps=["B: count from 0.", "C: find 20 and count back 1."],
             ell="Frame: “B is at ___ mm. C is at ___ mm.”", tier2="Do B first, cover C.",
             watch="Writing 21 for C. Response: “Is C before 20 or after it?”", tools=[NL([4, 19])]),
        dict(intro="In this problem we check Tiny's answer.", point="The line starts at 1 cm (10 mm), not 0. From 10 mm to 62 mm is 52 mm.",
             steps=["Find the start: 10 mm.", "Find the end: 62 mm.", "62 − 10 = 52.", "Circle No."],
             say="“Where does the line start?”", student="“No. It starts at 10 mm, so it is 52 mm long.”",
             ell="Frame: “Tiny is not right because the line starts at ___.”", tier2="Slide a real ruler so 0 is at the start.",
             watch="Agreeing with Tiny. Response: “Is the start at 0? Line up 0.”", tools=[RU(1, 6.2)]),
        dict(intro="In this problem we draw a line 68 mm long.", point="68 mm is 60 mm and 8 more: 6 cm, then 8 small intervals.",
             steps=["Put the pencil on the dot.", "Find 6 cm (60 mm).", "Count on 8 intervals and mark.", "Join the dot and the mark."],
             ell="Frame: “60 mm and 8 more is 68 mm.”", tier2="Put a sticker on 6 cm first.",
             watch="Stopping at 8 cm. Response: “68 is 6 tens and 8 ones of mm.”", tools=[RU(0, 6.8)]),
    ],
    "youdo": [
        dict(intro="Find the length of the red line in millimeters.", point="This ruler counts in mm from 0, so the end number is the length: 30 mm.",
             steps=["1. Check the start is at 0.", "2. Follow the red line at the end.", "3. Read the number."],
             tell="“This ruler shows mm. Read the number at the end.”", ell="Frame: “The line is ___ mm long.”",
             tier2="Count in 10s with a finger.", watch="Writing 3. Response: “The ruler counts mm: 10, 20, 30.”", tools=[RU(0, 3)]),
        dict(intro="Find the length of the pencil in millimeters.", point="This ruler counts in mm from 0, so the number at the tip is the length: 50 mm.",
             steps=["1. Check the start is at 0.", "2. Follow the red line at the tip.", "3. Read the number."],
             tell="“Look at the tip, not the middle.”", ell="Frame: “The pencil is ___ mm long.”",
             tier2="Real pencil on an mm ruler.", watch="Writing 60 (the last number). Response: “Read at the red line.”", tools=[RU(0, 5, "pencil")]),
        dict(intro="Circle the longer length.", point="1 cm is 10 mm, so 1 cm is longer.",
             steps=["1. Think: how many mm make 1 cm?", "2. 10 mm is more than 1 mm.", "3. Circle 1 cm."],
             tell="“Same number, different units. Which unit is bigger?”", ell="Frame: “___ is longer.”",
             tier2="Show 1 cm and 1 mm on the big picture.", watch="Circling 1 mm. Response: “How many mm fit in 1 cm?”"),
        dict(intro="Find the length of the orange line in millimeters.", point="Each cm is 10 mm, so 4 cm is 40 mm; 6 more small intervals make 46 mm.",
             steps=["1. Count the cm in 10s.", "2. Count the small intervals after the last cm.", "3. Add them."],
             tell="“Count the 10s first. Then count on the 1s.”", ell="Frame: “___ mm and ___ more is ___ mm.”",
             tier2="Cover the ruler after the line.", watch="Writing 4 or 56. Response: “4 cm is 40 mm. Count on the small intervals.”", tools=[RU(0, 4.6)]),
        dict(intro="Find the lengths that the arrows point to.", point="Each small interval is 1 mm. A is 8 intervals from 0: 8 mm. B is 10 mm and 3 more: 13 mm.",
             steps=["1. A: count from 0.", "2. B: find 10, count on.", "3. Write both."],
             tell="“Each small interval is 1 mm.”", ell="Frame: “A is at ___ mm.”",
             tier2="Cover B while you do A.", watch="Writing 12 for A (counting from 20 back). Response: “Start at 0.”", tools=[NL([8, 13])]),
        dict(intro="Draw a line 39 mm long.", point="39 mm is 3 cm (30 mm) and 9 small intervals more, because each cm is 10 mm.",
             steps=["1. Put the pencil on the dot.", "2. Find 3 cm (30 mm).", "3. Count on 9 intervals and mark.", "4. Join."],
             tell="“39 is just 1 before 40.”", ell="Frame: “30 mm and 9 more is 39 mm.”",
             tier2="Mark 4 cm, then count back 1.", watch="Drawing 3 cm 9 cm long. Response: “Stop 1 interval before 4 cm.”", tools=[RU(0, 3.9)]),
        dict(intro="Write the length of the 9 cm line in millimeters.", point="Each cm is 10 mm, so 9 cm is 9 tens of mm: 90 mm.",
             steps=["1. Count the cm in 10s.", "2. 10, 20 ... 90.", "3. Write 90 mm."],
             tell="“Each cm has 10 mm.”", ell="Frame: “9 cm is ___ mm.”",
             tier2="Count 9 ten rods.", watch="Writing 9 mm. Response: “Is 9 mm the same as 9 cm? Count in 10s.”",
             tools=[{"k": "convert", "pair": "cm-mm", "rows": [1, 5, 9]}], reveals="Sees the same length in two units."),
        dict(intro="Compare Line A and Line B.", point="4 cm is 40 mm, so they are the same length.",
             steps=["1. Change 4 cm into mm: 40 mm.", "2. Compare 40 mm and 40 mm.", "3. Circle “They are the same”."],
             tell="“Use the same unit before you compare.”", ell="Frame: “4 cm is ___ mm, so ___.”",
             tier2="Draw both lines on a ruler.", watch="Circling A because 40 is bigger than 4. Response: “Are the units the same?”",
             tools=[{"k": "convert", "pair": "cm-mm", "rows": [1, 4]}], reveals="Compares lengths in different units."),
    ],
    "exit": [
        dict(intro="Write how many millimeters are in 1 centimeter.", point="1 cm is cut into 10 equal intervals, so 10 mm = 1 cm.",
             ell="Read aloud. Frame: “There are ___ mm in 1 cm.”", tier2="Allow counting the intervals in the picture.",
             watch="Writing 100. Note it.", reveals="The core fact: 10 mm in 1 cm."),
        dict(intro="Find the length of the line in millimeters.", point="Each cm is 10 mm, so 7 cm is 70 mm; 5 more small intervals make 75 mm.",
             ell="Frame: “The line is ___ mm long.”", tier2="Allow a real ruler.",
             watch="Writing 7 or 7.5. Note who reads cm only.", reveals="Reads part of a cm in mm.", tools=[RU(0, 7.5)]),
    ],
})
