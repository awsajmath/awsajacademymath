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
        dict(q=f'Write the number that is 10 more.{frame(f"45 → {BOX}")}', a="55", slide="10 more than 45 is ___",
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
        dict(wide=True, prompt="Find the length of the line in millimeters.", svg=on_ruler(7.5, color="blue", n=10), work=MM(), a="75 mm"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 2 · Measure in millimeters"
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


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W, warm, RUL, NL, CV, EQ, ARR, COL, BUN, HUND, SH2


def _mm(n, obj="ribbon", what="line"):
    cm, r = divmod(n, 10)
    more = f" Then count {r} small marks: {n}." if r else ""
    return S([f"Lay a real {what} on a ruler with mm marks. One end on 0.", f"Count the cm in 10s: 10, 20 ... {cm * 10}.{more}"],
             [f"Draw a ruler line. Mark {cm} cm" + (f" and {r} small marks." if r else "."), f"{cm} tens of mm" + (f" and {r} more" if r else "") + f" is {n} mm."],
             "“Each cm is 10 mm. Count in 10s, then 1s.”", [RUL(n / 10 if r else n // 10, length=10, obj=obj, mm=True), CV("cm-mm", [1, cm])])


def _arrow(vals):
    v = " and ".join(str(x) for x in vals)
    return S(["Put a finger on 0 on a ruler with mm marks.", f"Count the small marks to {v}. 10 is the 1 cm mark."],
             [f"Draw a line from 0 to 20 with 20 small marks.", f"Mark {v}. Count on from 10 for numbers past 10."],
             "“Each small mark is 1 mm. 10 mm is 1 cm.”", [NL(0, 20, marks=list(vals)), RUL(2, length=3, mm=True)])


def _draw(n):
    cm, r = divmod(n, 10)
    return S(["Put the ruler 0 on the dot.", f"Count {cm} cm (that is {cm * 10} mm), then {r} small marks.", f"Mark {n} mm. Join the dot and the mark."],
             [f"Draw a ruler line: {cm} big jumps of 10 mm, then {r} small jumps."], f"“{cm * 10} mm and {r} more is {n} mm.”",
             [RUL(n / 10, length=10, mm=True), NL(0, 100, 10, marks=[n])])


sup(L, {
    "prereq": [
        S(["Lay the line on a ruler. One end on 0.", "Count the cm spaces: 9."], ["Draw a ruler line. Shade 9 cm from 0."],
          "“Start at 0. Count the cm.”", [RUL(9, length=10), NL(0, 10, marks=[9])]),
        S(["Hold a real pencil by a ruler: about 15 cm.", "Hold it by a meter stick: much shorter than 1 m."], ["Draw a short bar for a pencil and a very long bar for 1 m."],
          "“A pencil is a little longer than a ruler.”", [RUL(15, obj="pencil"), CV("m-cm", [1])]),
        S(["Make 4 rods of 10 cubes. Add a rod each time: 50, 60, 70."], ["Draw a number line in 10s. Jump on from 60 to 70."],
          "“Count in 10s: 10 more each time.”", [NL(0, 100, 10, marks=[40, 50, 60, 70]), BUN(70)]),
    ],
    "ido": [_mm(40), _mm(64), _arrow([15])],
    "wedo": [
        _mm(55, "crayon", "crayon"), _arrow([4, 19]),
        S(["Put a 52 mm strip on a ruler, starting at 1 cm (10 mm).", "It ends at 62 mm. Count only the marks it covers: 52."],
          ["Draw a ruler line. Mark 10 and 62.", "62 − 10 = 52."], "“It does not start at 0. Count from the start.”",
          [RUL(6.2, start=1, length=10, mm=True), NL(0, 70, 10, marks=[10, 62])]),
        _draw(68),
    ],
    "youdo": [
        _mm(30), _mm(50, "pencil", "pencil"),
        S(["Look at 1 cm on a ruler. Count the small marks inside: 10 mm.", "1 mm is just one small space."], ["Draw 1 cm as a bar. Split it into 10 tiny parts. 1 part is 1 mm."],
          "“1 cm is 10 mm, so 1 cm is longer.”", [CV("cm-mm", [1]), RUL(1, length=3, mm=True)]),
        _mm(46), _arrow([8, 13]), _draw(39),
        S(["Lay a 9 cm strip on a ruler.", "Count the mm in 10s: 10, 20 ... 90."], ["Draw 9 bars of 10 mm end to end.", "9 tens is 90."],
          "“Each cm is 10 mm. 9 cm is 9 tens of mm.”", [CV("cm-mm", [1, 5, 9]), RUL(9, length=10, mm=True)]),
        S(["Cut a 4 cm strip. Lay it by a 40 mm line.", "They end at the same mark."], ["Draw 4 bars of 10 mm. Draw a 4 cm bar under it: the same length."],
          "“4 cm is 4 tens of mm: 40 mm.”", [CV("cm-mm", [1, 4]), RUL(4, length=10, mm=True)]),
    ],
    "exit": [
        S(["Look at 1 cm on a ruler.", "Count the small marks inside it: 10."], ["Draw 1 cm. Draw 10 small marks inside it."],
          "“10 mm make 1 cm.”", [CV("cm-mm", [1, 2]), RUL(1, length=3, mm=True)]),
        _mm(75),
    ],
})

warm(L, [
    W("In this box we find 10 more than 45.", ["45 is 4 tens and 5 ones.", "Add 1 ten: 5 tens.", "The ones stay 5: 55."],
      "10 more changes only the tens digit.", "Frame: “10 more than 45 is ___.”", "Build 45 with base 10. Add 1 rod.",
      "Writing 46 (1 more). Response: “10 more is 1 more ten, not 1 more one.”", [BUN(45), HUND([45, 55])],
      S(["Build 45 with 4 rods and 5 cubes.", "Add 1 rod. Count: 55."], ["Find 45 on a 100 square.", "Jump down 1 row: 55."],
        "“1 more ten. The ones stay the same.”", [BUN(55), HUND([45, 55])])),
    W("In this box we find 4 × 5.", ["4 groups of 5.", "Count in 5s: 5, 10, 15, 20.", "Write 20."],
      "4 × 5 means 4 equal groups of 5.", "Frame: “4 groups of 5 is ___.”", "Hold up 4 hands. Count the fingers in 5s.",
      "Writing 9 (4 + 5). Response: “× means groups of. Count in 5s 4 times.”", [EQ(4, 5), ARR(4, 5)],
      S(["Make 4 groups of 5 counters.", "Count in 5s: 5, 10, 15, 20."], ["Draw 4 rows of 5 dots. Write 5, 10, 15, 20."],
        "“4 fives is 20.”", [EQ(4, 5), ARR(4, 5)])),
    W("In this box we count the sides of a hexagon.", ["Put a dot on one side.", "Count each side once, round the shape.", "Stop at the dot: 6."],
      "A hexagon has 6 straight sides.", "Frame: “A hexagon has ___ sides.”", "Give a real hexagon block. Trace each side with a finger.",
      "Counting a side twice. Response: “Mark where you start.”", [SH2(["hexagon"])],
      S(["Hold a hexagon pattern block.", "Touch each side as you count: 6."], ["Draw the hexagon. Tick each side as you count."],
        "“Mark the start. Count each side once.”", [SH2(["hexagon"])])),
    W("In this box we add 36 and 47.", ["Ones: 6 + 7 = 13.", "Exchange 10 ones for 1 ten. Write 3.", "Tens: 3 + 4 + 1 = 8. Write 83."],
      "13 ones is 1 ten and 3 ones, so the tens get 1 more.", "Frame: “13 ones is 1 ten and 3 ones.”", "Build both numbers with base 10.",
      "Writing 713 or 73. Response: “13 ones: exchange 10 for 1 ten.”", [COL("+", 36, 47)],
      S(["Build 36 and 47 with rods and cubes.", "Put the ones together: 13. Swap 10 cubes for 1 rod.", "Count: 8 tens and 3 ones."],
        ["Draw sticks and dots for both numbers.", "Circle 10 dots: 1 new ten. 83."], "“10 ones make 1 ten.”", [BUN(83), COL("+", 36, 47)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The mm ruler first, then a double number line (cm and mm), then the unit table.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "bundles", "tens": 4, "ones": 5}, {"k": "hundred", "shade": [45, 55]}, {"k": "base10", "a": 45, "op": "show"}],
        [{"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}],
        [{"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "column", "op": "+", "a": 36, "b": 47}, {"k": "bundles", "tens": 8, "ones": 3}, {"k": "base10", "a": 36, "b": 47, "op": "+"}],
    ],
    "prereq": [
        [{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 9, "mm": True, "object": "ribbon"}, {"k": "doublenumberline", "top": {"from": 0, "to": 10, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 100, "step": 10, "label": "mm"}, "pairs": [[9, 90]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 9]}],
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 15, "object": "pencil"}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 100, "step": 100, "label": "cm"}, "pairs": [[1, 100]]}, {"k": "convert", "pair": "m-cm", "rows": [1]}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 1, "labels": "all", "marks": [40, 50, 60, 70]}, {"k": "bundles", "tens": 7, "ones": 0}],
    ],
    "ido": [
        [{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 4, "mm": True, "object": "ribbon"}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 50, "step": 10, "label": "mm"}, "pairs": [[4, 40]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 4]}],
        [{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6.4, "mm": True, "object": "ribbon"}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 70, "step": 10, "label": "mm"}, "pairs": [[6.4, 64]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 6]}],
        [{"k": "ruler", "unit": "cm", "length": 3, "start": 0, "end": 2, "object": "ribbon", "mm": True}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 30, "step": 10, "label": "mm"}, "pairs": [[2, 20]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3]}],
    ],
    "wedo": [
        [{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 5.5, "mm": True, "object": "crayon"}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 60, "step": 10, "label": "mm"}, "pairs": [[5.5, 55]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 5]}],
        [{"k": "ruler", "unit": "cm", "length": 3, "start": 0, "end": 2, "object": "ribbon", "mm": True}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 30, "step": 10, "label": "mm"}, "pairs": [[2, 20]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3]}],
        [{"k": "ruler", "unit": "cm", "length": 10, "start": 1, "end": 6.2, "mm": True, "object": "ribbon"}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 70, "step": 10, "label": "mm"}, "pairs": [[6.2, 62]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 6]}],
        [{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6.8, "mm": True, "object": "ribbon"}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 70, "step": 10, "label": "mm"}, "pairs": [[6.8, 68]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 6]}],
    ],
    "youdo": [
        [{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 3, "mm": True, "object": "ribbon"}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 40, "step": 10, "label": "mm"}, "pairs": [[3, 30]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 3]}],
        [{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 5, "mm": True, "object": "pencil"}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 60, "step": 10, "label": "mm"}, "pairs": [[5, 50]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 5]}],
        [{"k": "ruler", "unit": "cm", "length": 3, "start": 0, "end": 1, "object": "ribbon", "mm": True}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 10, "step": 10, "label": "mm"}, "pairs": [[1, 10]]}, {"k": "convert", "pair": "cm-mm", "rows": [1]}],
        [{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 4.6, "mm": True, "object": "ribbon"}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 50, "step": 10, "label": "mm"}, "pairs": [[4.6, 46]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 4]}],
        [{"k": "ruler", "unit": "cm", "length": 3, "start": 0, "end": 2, "object": "ribbon", "mm": True}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 30, "step": 10, "label": "mm"}, "pairs": [[2, 20]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3]}],
        [{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 3.9, "mm": True, "object": "ribbon"}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 40, "step": 10, "label": "mm"}, "pairs": [[3.9, 39]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3]}],
        [{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 9, "object": "ribbon", "mm": True}, {"k": "doublenumberline", "top": {"from": 0, "to": 9, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 90, "step": 10, "label": "mm"}, "pairs": [[1, 10], [5, 50], [9, 90]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 5, 9]}],
        [{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 4, "object": "ribbon", "mm": True}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 40, "step": 10, "label": "mm"}, "pairs": [[1, 10], [4, 40]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 4]}],
    ],
    "exit": [
        [{"k": "ruler", "unit": "cm", "length": 3, "start": 0, "end": 1, "object": "ribbon", "mm": True}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 20, "step": 10, "label": "mm"}, "pairs": [[1, 10], [2, 20]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2]}],
        [{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 7.5, "mm": True, "object": "ribbon"}, {"k": "doublenumberline", "top": {"from": 0, "to": 8, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 80, "step": 10, "label": "mm"}, "pairs": [[7.5, 75]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 7]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 45, "op": "show"}, {"k": "bundles", "tens": 4, "ones": 5}], {"k": "numberline", "from": 40, "to": 60, "step": 1, "labels": [45, 55], "jumps": [[45, 55, "+10"]]}),
        ({"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}),
        ({"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides"]}, {"k": "dots"}),
        ([{"k": "base10", "a": 36, "b": 47, "op": "+"}, {"k": "pvchart", "digits": 36}], {"k": "bundles", "tens": 8, "ones": 3}),
    ],
    "prereq": [
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 9, "mm": True, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [9]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 15, "object": "pencil"}, {"k": "convert", "pair": "m-cm", "rows": [1]}),
        ({"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 1, "labels": "all", "marks": [40, 50, 60, 70]}),
    ],
    "ido": [
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 4, "mm": True, "object": "ribbon"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 50, "step": 10, "label": "mm"}, "pairs": [[4, 40]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 4, "mm": True, "object": "ribbon"}]),
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6.4, "mm": True, "object": "ribbon"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 70, "step": 10, "label": "mm"}, "pairs": [[6.4, 64]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6.4, "mm": True, "object": "ribbon"}]),
        ({"k": "ruler", "unit": "cm", "length": 3, "start": 0, "end": 2, "object": "ribbon", "mm": True}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "marks": [15]}),
    ],
    "wedo": [
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 5.5, "mm": True, "object": "crayon"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 60, "step": 10, "label": "mm"}, "pairs": [[5.5, 55]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 5.5, "mm": True, "object": "crayon"}]),
        ({"k": "ruler", "unit": "cm", "length": 3, "start": 0, "end": 2, "object": "ribbon", "mm": True}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "marks": [4, 19]}),
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 1, "end": 6.2, "mm": True, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 70, "step": 10, "labels": "all", "marks": [10, 62]}),
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 6.8, "mm": True, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [68]}),
    ],
    "youdo": [
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 3, "mm": True, "object": "ribbon"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 40, "step": 10, "label": "mm"}, "pairs": [[3, 30]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 3, "mm": True, "object": "ribbon"}]),
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 5, "mm": True, "object": "pencil"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 60, "step": 10, "label": "mm"}, "pairs": [[5, 50]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 5, "mm": True, "object": "pencil"}]),
        ({"k": "ruler", "unit": "cm", "length": 3, "start": 0, "end": 1, "object": "ribbon", "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1]}),
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 4.6, "mm": True, "object": "ribbon"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 50, "step": 10, "label": "mm"}, "pairs": [[4.6, 46]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 4.6, "mm": True, "object": "ribbon"}]),
        ({"k": "ruler", "unit": "cm", "length": 3, "start": 0, "end": 2, "object": "ribbon", "mm": True}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "marks": [8, 13]}),
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 3.9, "mm": True, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [39]}),
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 9, "object": "ribbon", "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 5, 9]}),
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 4, "object": "ribbon", "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 4]}),
    ],
    "exit": [
        ({"k": "ruler", "unit": "cm", "length": 3, "start": 0, "end": 1, "object": "ribbon", "mm": True}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2]}),
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 7.5, "mm": True, "object": "ribbon"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 8, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 80, "step": 10, "label": "mm"}, "pairs": [[7.5, 75]]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 7.5, "mm": True, "object": "ribbon"}]),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[54, 55, 56], answer=55, correct_when='Shows 55 (the number cards): 55', tool={'k': 'bundles', 'tens': 4, 'ones': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 5 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': '?', 'answer': 20}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'shapes2d', 'shapes': ['hexagon'], 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 36 + 47 with your number cards.', choices=[82, 83, 84], answer=83, correct_when='Shows 83 (the number cards): 83', tool={'k': 'bundles', 'tens': 8, 'ones': 3}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 cm (fingers or the 9 card): 9 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 10, 'start': 0, 'end': 9, 'mm': True, 'object': 'ribbon'}),
        dict(mode='hold_up', card='word', prompt='Show the card: 1 m or 15 cm?', choices=['1 m', '15 cm'], answer='15 cm', correct_when='Shows 15 cm: 15 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 15, 'object': 'pencil'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 1, 'labels': 'all', 'marks': [40, 50, 60, 70]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 mm (the number cards): 40 mm', tool={'k': 'ruler', 'unit': 'cm', 'length': 10, 'start': 0, 'end': 4, 'mm': True, 'object': 'ribbon'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[63, 64, 65], answer=64, correct_when='Shows 64 mm (the number cards): 64 mm (60 mm and 4 more)', tool={'k': 'ruler', 'unit': 'cm', 'length': 10, 'start': 0, 'end': 6.4, 'mm': True, 'object': 'ribbon'}),
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[14, 15, 16], answer=15, correct_when='Points to or taps 15: 15 mm', tool={'k': 'ruler', 'unit': 'cm', 'length': 3, 'start': 0, 'end': 2, 'object': 'ribbon', 'mm': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[54, 55, 56], answer=55, correct_when='Shows 55 mm (the number cards): 55 mm', tool={'k': 'ruler', 'unit': 'cm', 'length': 10, 'start': 0, 'end': 5.5, 'mm': True, 'object': 'crayon'}),
        dict(mode='point', prompt='Point to the lengths that the arrows point to.', correct_when='Points to B = 4 mm · C = 19 mm', tool={'k': 'ruler', 'unit': 'cm', 'length': 3, 'start': 0, 'end': 2, 'object': 'ribbon', 'mm': True}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. It starts at 10 mm, not 0. It is 52 mm long.', tool={'k': 'ruler', 'unit': 'cm', 'length': 10, 'start': 1, 'end': 6.2, 'mm': True, 'object': 'ribbon'}),
        dict(mode='build', prompt='Use the ruler to show a line 68 mm long.', correct_when='Builds it: a line from 0 to 68 mm (6 cm and 8 small marks)', tool={'k': 'ruler', 'unit': 'cm', 'length': 10, 'start': 0, 'end': 6.8, 'mm': True, 'object': 'ribbon'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 mm (the number cards): 30 mm', tool={'k': 'ruler', 'unit': 'cm', 'length': 10, 'start': 0, 'end': 3, 'mm': True, 'object': 'ribbon'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[40, 50, 60], answer=50, correct_when='Shows 50 mm (the number cards): 50 mm', tool={'k': 'ruler', 'unit': 'cm', 'length': 10, 'start': 0, 'end': 5, 'mm': True, 'object': 'pencil'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 cm (fingers or the 1 card): 1 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 3, 'start': 0, 'end': 1, 'object': 'ribbon', 'mm': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[45, 46, 47], answer=46, correct_when='Shows 46 mm (the number cards): 46 mm (40 mm and 6 more)', tool={'k': 'ruler', 'unit': 'cm', 'length': 10, 'start': 0, 'end': 4.6, 'mm': True, 'object': 'ribbon'}),
        dict(mode='point', prompt='Point to the lengths that the arrows point to.', correct_when='Points to A = 8 mm · B = 13 mm', tool={'k': 'ruler', 'unit': 'cm', 'length': 3, 'start': 0, 'end': 2, 'object': 'ribbon', 'mm': True}),
        dict(mode='build', prompt='Use the ruler to show a line 39 mm long.', correct_when='Builds it: a line from 0 to 39 mm', tool={'k': 'ruler', 'unit': 'cm', 'length': 10, 'start': 0, 'end': 3.9, 'mm': True, 'object': 'ribbon'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[80, 90, 100], answer=90, correct_when='Shows 90 mm (the number cards): 90 mm (9 tens of mm)', tool={'k': 'ruler', 'unit': 'cm', 'length': 10, 'start': 0, 'end': 9, 'object': 'ribbon', 'mm': True}),
        dict(mode='say', prompt='Tell me your answer.', frame='They are the same (4 cm = ___ mm).', correct_when='Says it (or points while the adult says it): They are the same (4 cm = 40 mm)', tool={'k': 'ruler', 'unit': 'cm', 'length': 10, 'start': 0, 'end': 4, 'object': 'ribbon', 'mm': True}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 mm (fingers or the 10 card): 10 mm', tool={'k': 'ruler', 'unit': 'cm', 'length': 3, 'start': 0, 'end': 1, 'object': 'ribbon', 'mm': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[74, 75, 76], answer=75, correct_when='Shows 75 mm (the number cards): 75 mm', tool={'k': 'ruler', 'unit': 'cm', 'length': 10, 'start': 0, 'end': 7.5, 'mm': True, 'object': 'ribbon'}),
    ],
})
