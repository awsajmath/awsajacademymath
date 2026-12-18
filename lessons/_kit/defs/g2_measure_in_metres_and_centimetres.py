"""G2 · Measure in metres and centimetres.
Sources: WRM Y3 Spring Block 2 (Length and perimeter) Step 1 teaching slides, worksheet, TA pre-teach, answers and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_yb16.py): lines and classroom objects above a
centimeter ruler with red dashed lines from their ends, a ruler with a start dot to draw on, and a tall meter stick
(a mark every 10 cm) beside a bookcase, plant or door. Lengths are written as ___ cm or ___ m and ___ cm (no converting)."""
import svg
from lessons import BOX, SBOX, choices, coins_svg, _gd
from defs._cc_b2 import frame, finish, sheet_guide, warm_guide
from defs._yb16 import on_ruler, draw_on, tall, icon, beside_ruler

RU = lambda s, e, obj="pencil", n=15: {"k": "ruler", "unit": "cm", "length": n, "start": s, "end": e, "object": obj}
CM = lambda: frame(f'{BOX} cm')
MCM = lambda: frame(f'{BOX} m and {BOX} cm')
pic = lambda s: f'<div class="vis">{s}</div>'

L = dict(
    id="G2_Measure_in_metres_and_centimetres", warm_h=30, check_h=46,
    tools=["ruler", "numberline", "convert", "grid"],
    grade="Grade 2",
    title="Measure in meters and centimeters",
    slug="g2-measure-in-metres-and-centimetres",  # site title "Measure in metres and centimetres"; US spelling on the page
    ican="I can measure lengths in centimeters, and in meters and centimeters.",
    ccss="2.MD.A.1, 2.MD.A.2, 4.MD.A.1",
    wrm="WRM Year 3 · Spring Block 2 · Step 1",
    student_intro="In this lesson we will measure lengths in centimeters. We will measure tall things in meters and centimeters.",
    warm4=[
        dict(q=f'Circle the time.{pic(svg.clock(9, 30))}{choices(["9 o’clock", "half past 9"])}', a="half past 9", slide="Circle the time: 9 o’clock or half past 9?", strand="Time", when="last term"),
        dict(q=f'Count the dirhams.{pic(coins_svg([10, 10, 5, 1]))}{frame(f"{BOX} dirhams")}', a="26 dirhams",
             slide="Count the dirhams: 10 dh, 10 dh, 5 dh, 1 dh.", strand="Money", when="last term"),
        dict(q=f'Write the multiplication.{pic(svg.dot_array(3, 5, r=12, gap=34))}{frame(f"3 × 5 = {BOX}")}', a="15",
             slide="3 rows of 5. 3 × 5 = ___", strand="Multiply", when="last month"),
        dict(q='<p class="big">54 − 27 =</p>', a="27", slide="54 − 27 = ___", strand="Add and subtract", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Find the length.{pic(on_ruler(6, kind="pencil", n=8, mm=False))}{CM()}', a="6 cm", slide="How long is the pencil? ___ cm"),
        dict(q=f'Circle the longer length.{choices(["1 m", "1 cm"])}', a="1 m", slide="Which is longer: 1 m or 1 cm?"),
        dict(q=f'Write how many centimeters are in 1 meter.{frame(f"{BOX} cm")}', a="100 cm", slide="1 m = ___ cm"),
    ],
    intro=dict(
        vocab=[("centimeter", "a small unit of length (cm)"), ("meter", "a long unit of length (m): 1 m = 100 cm"),
               ("length", "how long something is")],
        svg=on_ruler(7, color="green", n=10),
        rule="Line up the start with 0. Read the number at the end. For long things, use a meter stick.",
        stem="The ___ is ___ cm long.",
    ),
    ido=[
        dict(prompt="Find the length of the green line.", svg=on_ruler(7, color="green", n=10), work=CM(), a="7 cm"),
        dict(prompt="Find the length of the blue line.", wide=True, svg=on_ruler(13, color="blue", n=15), work=CM(), a="13 cm"),
        dict(prompt="Find the height of the bookcase.", svg=tall(160, "bookcase"), work=MCM(), a="1 m and 60 cm"),
    ],
    wedo=[
        dict(prompt="Find the length of the paintbrush.", wide=True, svg=on_ruler(12, kind="brush", n=15), work=CM(), a="12 cm"),
        dict(wide=True, prompt="Draw a line 9 cm long. Start at the dot.", svg=draw_on(10), work="", a="a line from 0 to 9 cm"),
        dict(wide=True, prompt="Nasser says, “The eraser is 6 cm long.” Is Nasser right? Circle.", svg=on_ruler(5, kind="eraser", start=1, n=8),
             work=choices(["Yes", "No"]) + frame(f'The eraser is {BOX} cm long.'), a="No. It starts at 1, not 0. It is 5 cm long."),
        dict(prompt="Find the height of the plant.", svg=tall(130, "plant"), work=MCM(), a="1 m and 30 cm"),
    ],
    youdo=[
        dict(wide=True, stars=1, prompt="Find the length of the red line.", svg=on_ruler(5, color="red", n=8), work=CM(), a="5 cm"),
        dict(wide=True, stars=1, prompt="Find the length of the crayon.", svg=on_ruler(8, kind="crayon", n=10), work=CM(), a="8 cm"),
        dict(stars=1, prompt="Circle the tool to measure the door.", svg=icon("door"), work=choices(["ruler", "meter stick"]), a="meter stick"),
        dict(stars=2, prompt="Find the length of the marker.", wide=True, svg=on_ruler(11, kind="marker", n=14), work=CM(), a="11 cm"),
        dict(wide=True, stars=2, prompt="Find the height of the door.", svg=tall(190, "door"), work=MCM(), a="1 m and 90 cm"),
        dict(stars=2, prompt="Draw a line 12 cm long. Start at the dot.", wide=True, svg=draw_on(14), work="", a="a line from 0 to 12 cm"),
        dict(stars=3, prompt="Circle the best estimate for the height of a classroom door.", svg=icon("door"),
             work=choices(["20 cm", "2 m", "20 m"]), a="2 m"),
        dict(stars=3, prompt="The straw starts at 4. Find its length.", wide=True, svg=on_ruler(9, kind="straw", start=4, n=15), work=CM(),
             a="9 cm (from 4 to 13)"),
    ],
    exit=[
        dict(wide=True, prompt="Find the length of the purple line.", svg=on_ruler(9, color="purple", n=12), work=CM(), a="9 cm"),
        dict(prompt="Circle the tool to measure the bookcase.", svg=beside_ruler("bookcase"),
             work=choices(["ruler", "meter stick"]), a="meter stick (the ruler is too short)"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 1 · Measure in meters and centimeters"
L["guide_url"] = "https://drive.google.com/file/d/1QSPdzx44XTmJ9PK6lBMsO63wL30SuQwT/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Line the object up with 0 and read the end to the nearest centimeter; for long things use a meter stick and write ___ m and ___ cm: “The ___ is ___ cm long.”</p>
<div class="dnm"><b>Do not miss:</b> start at 0, not at the end of the ruler. The small lines are millimeters: we do not need them today. 1 m = 100 cm.</div>
<h4>Key model</h4><p>A real ruler and a meter stick (or tape) beside a 1 m = 100 cm strip.</p>
<h4>Avoid</h4><p>Converting meters to centimeters, and decimals (1.2 m). Say “1 m and 20 cm”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: time, money, multiply, subtract 2-digit numbers.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Measure from 0 with a ruler (Grade 1 and 2).</li><li>1 m is longer than 1 cm.</li><li>1 m = 100 cm.</li></ul>
<div class="dnm"><b>Gate:</b> if students start at the end of the ruler, not 0, fix this first with a real ruler and a pencil.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>centimeter</b> = a small unit of length (cm)</li><li><b>meter</b> = a long unit (m): 1 m = 100 cm</li><li><b>length</b> = how long something is</li></ul>
<h4>Teacher words</h4><ul><li>“Where do you start on the ruler?”</li><li>“What is the length to the nearest centimeter?”</li><li>“Would you measure the classroom in cm or m? Why?”</li></ul>
<h4>Routine</h4><p>Point to 0, line up, read the end, say the stem, write ___ cm. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A short line from 0: 7 cm.</li><li>A longer line: 13 cm. Name the small lines as millimeters and ignore them.</li><li>A bookcase is too tall for a ruler: use a meter stick. 1 m and 60 cm.</li></ol>
<h4>Watch for</h4><ul><li><b>Starting at the end of the ruler:</b> “Line the start up with 0.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to 0 and the end, B says “The ___ is ___ cm long.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Reading the end number when the object starts at 1:</b> “Where does it start? Count the centimeters.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Real rulers and a meter stick on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: line up with 0, read to the nearest cm, write ___ cm. Leave the meter stick heights and the ★★★ problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Purple line: 9 cm. Shows: measures from 0.</li><li>Bookcase: meter stick. Shows: chooses a longer tool for a long length.</li></ul>
<h4>Show call</h4><p>Show a line lined up at 2, not 0. “Is this measured correctly? What should we do?”</p>""",
    "Sheet": sheet_guide("“The ___ is ___ cm long.” “The ___ is ___ m and ___ cm tall.” “It is too long for a ruler, so I use a meter stick.”",
                         "Rulers, a meter stick or tape, and a 1 m = 100 cm strip."),
}
L["warm_guide"] = warm_guide(["time", "money", "multiply", "subtract 2-digit numbers"],
                             "Give a clock for box 1, play coins for box 2 and base ten for box 4.")
L["learn_guide"] = _gd(
    intro="In this lesson we will measure lengths in centimeters. We will measure tall things in meters and centimeters.",
    point="We measure from 0 because 0 is where the length starts. A meter is 100 centimeters, so long things need a meter stick.",
    ell="Pre-teach centimeter, meter, length with a real ruler and meter stick. Frame: “The ___ is ___ cm long.”",
    student="“I start at 0. The ___ is ___ cm long.” Choral, partner, alone.",
    tier2="Real ruler in hand. Point to 0, then slide the object to 0, then read the end.",
    watch="Students who start at the end of the ruler. Response: “Where is 0? Line the start up with 0.”")

finish(L, {
    "prereq": [
        dict(intro="In this problem we find the length of the pencil.", point="Start at 0 and read the end: 6 cm.",
             steps=["Find 0.", "Follow the red line at the tip.", "Read 6."],
             ell="Frame: “The pencil is ___ cm long.”", tier2="Count the centimeter spaces with a finger: 1, 2 ... 6.",
             watch="Reading 8 (the last number on the ruler). Response: “Read the number at the red line.”", tools=[RU(0, 6)],
             stuck="Gate: practice “start at 0” with a real ruler and pencil."),
        dict(intro="In this problem we compare 1 meter and 1 centimeter.", point="A meter is much longer: 100 centimeters fit in it.",
             ell="Show a meter stick and a 1 cm cube. Frame: “___ is longer.”", tier2="Hold the cube beside the meter stick.",
             watch="Circling 1 cm because the numbers are the same. Response: “Same number, different unit. Which unit is bigger?”",
             tools=[{"k": "convert", "pair": "m-cm", "rows": [1]}]),
        dict(intro="In this problem we write how many centimeters are in 1 meter.", point="1 m = 100 cm.",
             ell="Choral: “1 meter is 100 centimeters.”", tier2="Count along the meter stick in 10s to 100.",
             watch="Writing 10. Response: “Count the 10s on the meter stick: 10, 20 ... 100.”",
             tools=[{"k": "convert", "pair": "m-cm", "rows": [1, 2]}]),
    ],
    "ido": [
        dict(intro="In this problem we measure the green line.", point="The line starts at 0 and ends at 7: 7 cm. Each space is 1 cm.",
             steps=["Check the start is at 0.", "Follow the red line at the end.", "Read 7.", "Say “The line is 7 cm long.”"],
             say="“Where does it start? Where does it end?”", student="“The line is 7 cm long.”",
             ell="Point to 0 and the end mark. Frame: “The line is ___ cm long.”", tier2="Count the 7 spaces with a finger.",
             watch="Counting the marks, not the spaces (writing 8). Response: “Count the jumps from 0.”", tools=[RU(0, 7)]),
        dict(intro="In this problem we measure a longer line.", point="Read the big numbers only: 13 cm. The small lines are millimeters.",
             steps=["Start at 0.", "Follow the red line to the end.", "Read the big number: 13.", "Ignore the small lines."],
             say="“Those small lines are millimeters. We do not need them today.”", student="“The line is 13 cm long.”",
             ell="Point to a big number and a small line. Frame: “The big numbers are centimeters.”",
             tier2="Cover the small lines with a strip of paper.", watch="Counting small lines as centimeters. Response: “Read the big numbers.”",
             tools=[RU(0, 13, "ribbon")]),
        dict(intro="In this problem we measure a tall bookcase.", point="The bookcase is too tall for a ruler. 1 m, then 6 tens of cm more: 1 m and 60 cm.",
             steps=["Find 1 m on the stick.", "Count on in 10s: 10, 20 ... 60.", "Write 1 m and 60 cm."],
             say="“A ruler is too short. We use a meter stick.”", student="“The bookcase is 1 m and 60 cm tall.”",
             ell="Frame: “The ___ is ___ m and ___ cm tall.”", tier2="Count each 10 cm mark above 1 m with a finger.",
             watch="Writing 160 m or 1 m and 6 cm. Response: “Each mark is 10 cm. Count in 10s.”",
             tools=[{"k": "convert", "pair": "m-cm", "rows": [1, 2]}]),
    ],
    "wedo": [
        dict(intro="In this problem we measure the paintbrush.", point="It starts at 0 and each space is 1 cm, so the end number counts the centimeters: 12 cm.",
             steps=["Check the start is at 0.", "Follow the red line.", "Read 12."],
             ell="Partners: A points to 0 and the end, B says the length.", tier2="Real brush on a real ruler.",
             watch="Reading where the brush is thickest. Response: “Read the very end, at the red line.”", tools=[RU(0, 12, "stick")]),
        dict(intro="In this problem we draw a line 9 cm long.", point="Start at 0, put a dot at 9, join the dots with a ruler.",
             steps=["Put the pencil on the dot at 0.", "Find 9 and make a mark.", "Join the dot and the mark."],
             ell="Frame: “I start at 0. I stop at 9.”", tier2="Put a sticker on the 9 cm mark first.",
             watch="Starting at the end of the ruler. Response: “The line starts at the dot, at 0.”", tools=[RU(0, 9, "ribbon")]),
        dict(intro="In this problem we check Nasser's answer.", point="The eraser starts at 1, so 6 is not its length. From 1 to 6 is 5 cm.",
             steps=["Find the start: 1.", "Find the end: 6.", "Count the spaces: 5.", "Circle No."],
             say="“Nasser says 6 cm. Where does the eraser start?”", student="“No. It starts at 1, so it is 5 cm long.”",
             ell="Frame: “Nasser is not right because it starts at ___.”", tier2="Jump a finger from 1 to 6 and count the jumps.",
             watch="Agreeing with Nasser. Response: “Is the start at 0? Count the centimeters.”", tools=[RU(1, 6, "stick")]),
        dict(intro="In this problem we measure the plant.", point="Past 1 m by 3 tens of cm: 1 m and 30 cm.",
             steps=["Follow the red line to the stick.", "Find 1 m.", "Count on in 10s: 10, 20, 30."],
             ell="Frame: “The plant is ___ m and ___ cm tall.”", tier2="Forced choice: “1 m and 30 cm, or 1 m and 3 cm?”",
             watch="Writing 1 m and 3 cm. Response: “Each mark is 10 cm. Count 10, 20, 30.”",
             tools=[{"k": "convert", "pair": "m-cm", "rows": [1, 2]}]),
    ],
    "youdo": [
        dict(intro="Find the length of the red line.", point="It starts at 0 and each space is 1 cm, so the end number counts the centimeters: 5 cm.",
             steps=["1. Check the start is at 0.", "2. Follow the red line at the end.", "3. Write the number."],
             tell="“Start at 0. Read the number at the end.”", ell="Frame: “The line is ___ cm long.”",
             tier2="Count the spaces with a finger.", watch="Writing 8 (the last number). Response: “Read the end of the line.”", tools=[RU(0, 5, "ribbon")]),
        dict(intro="Find the length of the crayon.", point="It starts at 0 and each space is 1 cm, so the end number counts the centimeters: 8 cm.",
             steps=["1. Check the start is at 0.", "2. Follow the red line at the tip.", "3. Write the number."],
             tell="“Look at the tip, not the middle.”", ell="Frame: “The crayon is ___ cm long.”",
             tier2="Real crayon on a ruler.", watch="Reading at the paper band. Response: “Read the very end.”", tools=[RU(0, 8, "crayon")]),
        dict(intro="Circle the tool to measure the door.", point="A door is about 2 m tall. A ruler is too short.",
             steps=["1. Think: is the door short or tall?", "2. Tall things need a long tool.", "3. Circle meter stick."],
             tell="“Is the ruler long enough?”", ell="Frame: “It is too long for a ruler, so I use a meter stick.”",
             tier2="Hold a ruler and a meter stick by the real door.", watch="Circling ruler. Response: “How many rulers would you need?”"),
        dict(intro="Find the length of the marker.", point="It starts at 0 and each space is 1 cm, so the end number counts the centimeters: 11 cm.",
             steps=["1. Check the start is at 0.", "2. Follow the red line.", "3. Read the big number."],
             tell="“Read the big numbers. Ignore the small lines.”", ell="Frame: “The marker is ___ cm long.”",
             tier2="Cover the small lines.", watch="Reading 12 at the cap. Response: “Follow the red line down.”", tools=[RU(0, 11, "stick")]),
        dict(intro="Find the height of the door.", point="1 m, then 9 tens of cm: 1 m and 90 cm.",
             steps=["1. Follow the red line to the stick.", "2. Find 1 m.", "3. Count on in 10s.", "4. Write m and cm."],
             tell="“Each mark is 10 cm. Start counting at 1 m.”", ell="Frame: “The door is ___ m and ___ cm tall.”",
             tier2="Count the marks with a finger: 10, 20 ... 90.", watch="Writing 2 m. Response: “Is the red line at 2 m, or just below?”",
             tools=[{"k": "convert", "pair": "m-cm", "rows": [1, 2]}]),
        dict(intro="Draw a line 12 cm long.", point="A length is counted from 0: start at the dot at 0, stop after 12 centimeter spaces.",
             steps=["1. Put the pencil on the dot.", "2. Mark 12.", "3. Join the dot and the mark."],
             tell="“Hold the ruler still with one hand.”", ell="Frame: “I start at 0. I stop at 12.”",
             tier2="Put a sticker on 12 first.", watch="Stopping at 11 or 13. Response: “Read the number under your mark.”", tools=[RU(0, 12, "ribbon")]),
        dict(intro="Circle the best estimate for the height of a classroom door.", point="A door is taller than a child: about 2 m.",
             steps=["1. Think of a real door.", "2. 20 cm is like a pencil, 20 m is like a big building.", "3. Circle 2 m."],
             tell="“Picture each length. Which one fits a door?”", ell="Frame: “A door is about ___.”",
             tier2="Show 20 cm on a ruler and 2 m with two meter sticks.", watch="Circling 20 m (the bigger number). Response: “20 m is longer than our classroom.”",
             reveals="Has a sense of 1 m and 1 cm."),
        dict(intro="The straw starts at 4. Find its length.", point="The straw does not start at 0, so count the spaces it covers: from 4 to 13 is 9 cm (13 − 4).",
             steps=["1. Find the start: 4.", "2. Find the end: 13.", "3. Count the spaces: 9."],
             tell="“It does not start at 0. Count the centimeters.”", ell="Frame: “It starts at ___. It ends at ___. It is ___ cm long.”",
             tier2="Jump a finger from 4 and count the jumps.", watch="Writing 13 (the end number). Response: “Start at 4. Count the jumps.”",
             tools=[RU(4, 13, "stick")], reveals="Measures when the object does not start at 0."),
    ],
    "exit": [
        dict(intro="Find the length of the purple line.", point="It starts at 0 and each space is 1 cm, so the end number counts the centimeters: 9 cm.",
             ell="Read aloud. Frame: “The line is ___ cm long.”", tier2="Allow a real ruler.",
             watch="Writing 10 or 12. Note who reads the last number.", reveals="Measures from 0 to the nearest cm.", tools=[RU(0, 9, "ribbon")]),
        dict(intro="Circle the tool to measure the bookcase.", point="A bookcase is too tall for a ruler: use a meter stick.",
             ell="Frame: “I use a ___ because ___.”", tier2="Forced choice by pointing.",
             watch="Circling ruler. Note it.", reveals="Chooses a longer tool for a long length."),
    ],
})


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W, warm, RUL, NL, CV, PW, EQ, ARR, CLK, MONEY, COL, BUN


def _rl(n, obj="ribbon", start=0, what="line"):
    if start:
        return S([f"Lay a {n} cm strip on a ruler with one end at {start}.", f"Count the 1 cm spaces from {start} to {start + n}: {n}."],
                 [f"Draw a ruler line. Mark {start} and {start + n}.", f"Jump in 1s from {start}: {n} jumps."],
                 "“Count the spaces from the start, not from 0.”", [RUL(start + n, start=start, obj=obj), NL(0, 15, marks=[start, start + n])])
    return S([f"Lay a real {what} (or a strip of {n} cm) on a ruler.", "Put one end on 0.", f"Count the 1 cm spaces to the end: {n}."],
             [f"Draw a ruler line from 0. Shade {n} spaces.", f"The end is at {n}: {n} cm."],
             "“Start at 0. Count the spaces. The number at the end is the length.”", [RUL(n, obj=obj), NL(0, 15, marks=[n])])


def _mcm(cm, what):
    return S([f"Stand a meter stick by the {what}. It is taller than 1 m.", f"Put a ruler on top of the stick. Read {cm - 100} cm more."],
             [f"Draw a bar of 100 cm and a short bar of {cm - 100} cm on top.", f"1 m and {cm - 100} cm is {cm} cm."],
             f"“1 meter, then {cm - 100} centimeters more.”", [CV("m-cm", [1, 2]), PW(cm, [100, cm - 100], "cm")])


sup(L, {
    "prereq": [
        _rl(6, "pencil", what="pencil"),
        S(["Hold up a meter stick and a 1 cm cube.", "Lay them side by side: the stick is much longer."], ["Draw a long bar for 1 m and a tiny bar for 1 cm."],
          "“1 m is 100 cm. It is longer.”", [CV("m-cm", [1]), RUL(1, obj="ribbon")]),
        S(["Lay 10 rulers of 10 cm along a meter stick.", "Count in 10s: 10, 20 ... 100."], ["Draw a bar for 1 m. Split it into 10 parts of 10 cm."],
          "“100 cm make 1 m.”", [CV("m-cm", [1, 2]), NL(0, 100, 10, marks=[100])]),
    ],
    "ido": [_rl(7, "pencil"), _rl(13, "ribbon"), _mcm(160, "bookcase")],
    "wedo": [
        _rl(12, "stick", what="paintbrush"),
        S(["Put a ruler on the paper with 0 at the dot.", "Run a finger along 9 spaces. Mark the end at 9.", "Join the dot and the mark."],
          ["Draw 9 jumps of 1 cm on a ruler line from 0."], "“Start at 0. Stop at 9.”", [RUL(9), NL(0, 10, marks=[9])]),
        _rl(5, "stick", start=1),
        _mcm(130, "plant"),
    ],
    "youdo": [
        _rl(5), _rl(8, "crayon", what="crayon"),
        S(["Hold a ruler by a real door. Hold a meter stick by it.", "The ruler is too short. The meter stick fits better."],
          ["Draw a door. Draw a short ruler and a long meter stick beside it."], "“Long things: use a meter stick.”", [RUL(15), CV("m-cm", [1, 2])]),
        _rl(11, "stick", what="marker"), _mcm(190, "door"),
        S(["Put a ruler on the paper with 0 at the dot.", "Count 12 spaces. Mark the end at 12.", "Join the dot and the mark."],
          ["Draw 12 jumps of 1 cm on a ruler line from 0."], "“Start at 0. Stop at 12.”", [RUL(12), NL(0, 15, marks=[12])]),
        S(["Stand by the class door with a meter stick.", "It is about 2 sticks tall: about 2 m."], ["Draw the door. Draw 2 meter sticks stacked beside it."],
          "“A door is about 2 meter sticks tall.”", [CV("m-cm", [1, 2]), NL(0, 200, 20, marks=[200])]),
        _rl(9, "stick", start=4),
    ],
    "exit": [
        _rl(9),
        S(["Hold a 15 cm ruler by a bookcase.", "It is too short. Use the meter stick."], ["Draw a tall bookcase. Draw a ruler and a meter stick beside it."],
          "“The ruler is too short. Use a meter stick.”", [RUL(15), CV("m-cm", [1, 2])]),
    ],
})

warm(L, [
    W("In this box we read the time.", ["Look at the long hand.", "It points to 6: half past.", "The short hand is past 9: half past 9."],
      "When the long hand points to 6, it is half past.", "Frame: “It is half past ___.”", "Use a real clock. Move the long hand from 12 to 6.",
      "Reading 6 o’clock. Response: “The long hand shows the minutes. Look at the short hand for the hour.”", [CLK("9:30", digital=False, hands=True)],
      S(["Turn the hands of a toy clock to 9 o’clock.", "Move the long hand half way round, to 6."], ["Draw a clock. Shade the half from 12 to 6."],
        "“Half way round is half past.”", [CLK("9:30", digital=False, hands=True)])),
    W("In this box we count dirham coins.", ["Start with the biggest coin: 10.", "Count on: 20, 25, 26.", "Write 26 dirhams."],
      "Count the biggest coins first, then count on.", "Frame: “There are ___ dirhams.”", "Real coins. Touch each one as you count.",
      "Counting 4 coins as 4 dirhams. Response: “Each coin has a value. Read it.”", [MONEY(coins=[10, 10, 5, 1])],
      S(["Lay out 10 dh, 10 dh, 5 dh and 1 dh coins.", "Count on as you touch: 10, 20, 25, 26."],
        ["Draw 4 circles. Write the value in each.", "Jump on a number line: 10, 20, 25, 26."],
        "“Start with the big coins. Count on.”", [MONEY(coins=[10, 10, 5, 1]), NL(0, 30, 5, marks=[10, 20, 25, 26])])),
    W("In this box we find 3 rows of 5.", ["Count the dots in one row: 5.", "There are 3 rows.", "5, 10, 15. Write 15."],
      "3 rows of 5 is 3 equal groups of 5: count in 5s.", "Frame: “3 rows of 5 is ___.”", "Build 3 rows of 5 cubes.",
      "Writing 8 (3 + 5). Response: “3 rows, each with 5. Count in 5s.”", [ARR(3, 5)],
      S(["Make 3 rows of 5 counters.", "Count in 5s along the rows: 5, 10, 15."], ["Draw 3 rows of 5 dots.", "Loop each row. Write 5, 10, 15."],
        "“3 groups of 5 is 15.”", [ARR(3, 5), EQ(3, 5)])),
    W("In this box we subtract 27 from 54.", ["Ones: 4 take 7? Not enough.", "Exchange 1 ten: 14 ones. 14 − 7 = 7.", "Tens: 4 − 2 = 2. Write 27."],
      "When there are not enough ones, exchange 1 ten for 10 ones.", "Frame: “I exchange 1 ten for 10 ones.”", "Build 54 with base 10. Swap a ten for 10 ones.",
      "Writing 33 (7 − 4). Response: “We take 7 from 4: not enough. Exchange.”", [COL("-", 54, 27)],
      S(["Build 54 with 5 rods and 4 cubes.", "Swap 1 rod for 10 cubes. Take away 2 rods and 7 cubes.", "Count what is left: 27."],
        ["Draw 5 sticks and 4 dots.", "Cross out 1 stick, draw 10 dots. Cross out 2 sticks and 7 dots."], "“Not enough ones: exchange a ten.”",
        [BUN(54), COL("-", 54, 27)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The metre stick and ruler first, then a double number line (m and cm), then the unit table.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "clock", "time": "9:30", "digital": False, "hands": True}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
        [{"k": "coins", "coins": [10, 10, 5, 1]}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "marks": [10, 20, 25, 26]}, {"k": "pvchart", "digits": 10}],
        [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15}, {"k": "grid", "cols": 5, "rows": 3}],
        [{"k": "column", "op": "-", "a": 54, "b": 27}, {"k": "bundles", "tens": 5, "ones": 4}, {"k": "base10", "a": 54, "b": 27, "op": "-"}],
    ],
    "prereq": [
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 6, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [6]}],
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 1, "object": "ribbon"}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 100, "step": 100, "label": "cm"}, "pairs": [[1, 100]]}, {"k": "convert", "pair": "m-cm", "rows": [1]}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200]]}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [100]}],
    ],
    "ido": [
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 7, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [7]}],
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 13, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [13]}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200]]}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "barmodel", "mode": "partwhole", "whole": 160, "parts": [100, 60], "unit": "cm"}],
    ],
    "wedo": [
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 12, "object": "stick"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [12]}],
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 9, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [9]}],
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 1, "end": 6, "object": "stick"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [1, 6]}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200]]}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "barmodel", "mode": "partwhole", "whole": 130, "parts": [100, 30], "unit": "cm"}],
    ],
    "youdo": [
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 5, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [5]}],
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [8]}],
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 15, "object": "ribbon"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200]]}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}],
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 11, "object": "stick"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [11]}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200]]}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "barmodel", "mode": "partwhole", "whole": 190, "parts": [100, 90], "unit": "cm"}],
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 12, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [12]}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200]]}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "numberline", "from": 0, "to": 200, "step": 20, "labels": "all", "marks": [200]}],
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 4, "end": 13, "object": "stick"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [4, 13]}],
    ],
    "exit": [
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 9, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [9]}],
        [{"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 15, "object": "ribbon"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200]]}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "clock", "time": "9:30", "digital": False, "hands": True}, {"k": "fractioncircles", "den": 4, "shaded": 2}),
        ({"k": "coins", "coins": [10, 10, 5, 1]}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "marks": [10, 20, 25, 26]}),
        ({"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15}),
        ([{"k": "base10", "a": 54, "b": 27, "op": "-"}, {"k": "pvchart", "digits": 54}], {"k": "bundles", "tens": 5, "ones": 4}),
    ],
    "prereq": [
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 6, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [6]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 1, "object": "ribbon"}, {"k": "convert", "pair": "m-cm", "rows": [1]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [100]}),
    ],
    "ido": [
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 7, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [7]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 13, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [13]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "barmodel", "mode": "partwhole", "whole": 160, "parts": [100, 60], "unit": "cm"}),
    ],
    "wedo": [
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 12, "object": "stick"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [12]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 9, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [9]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 1, "end": 6, "object": "stick"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [1, 6]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "barmodel", "mode": "partwhole", "whole": 130, "parts": [100, 30], "unit": "cm"}),
    ],
    "youdo": [
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 5, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [5]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 8, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [8]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 15, "object": "ribbon"}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 11, "object": "stick"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [11]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "barmodel", "mode": "partwhole", "whole": 190, "parts": [100, 90], "unit": "cm"}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 12, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [12]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "numberline", "from": 0, "to": 200, "step": 20, "labels": "all", "marks": [200]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 4, "end": 13, "object": "stick"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [4, 13]}),
    ],
    "exit": [
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 9, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "marks": [9]}),
        ({"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 15, "object": "ribbon"}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='word', prompt="Show the card: 9 o'clock or half past 9?", choices=["9 o'clock", 'half past 9'], answer='half past 9', correct_when='Shows half past 9: half past 9', tool={'k': 'clock', 'time': '9:30', 'digital': False, 'hands': True}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['16 dirhams', '26 dirhams', '36 dirhams'], answer='26 dirhams', correct_when='Points to or taps 26 dirhams: 26 dirhams', tool={'k': 'coins', 'coins': [10, 10, 5, 1]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 5 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'array', 'rows': 3, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 54 − 27 with your number cards.', choices=[26, 27, 28], answer=27, correct_when='Shows 27 (the number cards): 27', tool={'k': 'bundles', 'tens': 5, 'ones': 4}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 cm (fingers or the 6 card): 6 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 6, 'object': 'pencil'}),
        dict(mode='hold_up', card='word', prompt='Show the card: 1 m or 1 cm?', choices=['1 m', '1 cm'], answer='1 m', correct_when='Shows 1 m: 1 m', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 1, 'object': 'ribbon'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[0, 100, 200], answer=100, correct_when='Shows 100 cm (number cards, arrow cards or base ten): 100 cm', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 2, 'step': 1, 'label': 'm'}, 'bottom': {'from': 0, 'to': 200, 'step': 100, 'label': 'cm'}, 'pairs': [[1, 100], [2, 200]]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 cm (fingers or the 7 card): 7 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 7, 'object': 'pencil'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 cm (the number cards): 13 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 13, 'object': 'ribbon'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ m and ... cm.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 m and ___ cm.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}], correct_when='Says 1 m and 60 cm (or holds up the number cards): 1 m and 60 cm', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 2, 'step': 1, 'label': 'm'}, 'bottom': {'from': 0, 'to': 200, 'step': 100, 'label': 'cm'}, 'pairs': [[1, 100], [2, 200]]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 cm (the number cards): 12 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 12, 'object': 'stick'}),
        dict(mode='build', prompt='Use the ruler to show a line 9 cm long.', correct_when='Builds it: a line from 0 to 9 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 9, 'object': 'ribbon'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Nasser right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. It starts at 1, not 0. It is 5 cm long.', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 1, 'end': 6, 'object': 'stick'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ m and ... cm.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 m and ___ cm.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}], correct_when='Says 1 m and 30 cm (or holds up the number cards): 1 m and 30 cm', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 2, 'step': 1, 'label': 'm'}, 'bottom': {'from': 0, 'to': 200, 'step': 100, 'label': 'cm'}, 'pairs': [[1, 100], [2, 200]]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 cm (fingers or the 5 card): 5 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 5, 'object': 'ribbon'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 cm (fingers or the 8 card): 8 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 8, 'object': 'crayon'}),
        dict(mode='point', prompt='Point to the tool to measure the door.', correct_when='Points to meter stick', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 15, 'object': 'ribbon'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[10, 11, 12], answer=11, correct_when='Shows 11 cm (the number cards): 11 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 11, 'object': 'stick'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ m and ... cm.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 m and ___ cm.', 'choices': [89, 90, 91], 'answer': 90, 'card': 'number'}], correct_when='Says 1 m and 90 cm (or holds up the number cards): 1 m and 90 cm', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 2, 'step': 1, 'label': 'm'}, 'bottom': {'from': 0, 'to': 200, 'step': 100, 'label': 'cm'}, 'pairs': [[1, 100], [2, 200]]}),
        dict(mode='build', prompt='Use the ruler to show a line 12 cm long.', correct_when='Builds it: a line from 0 to 12 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 12, 'object': 'ribbon'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[1, 2, 3], answer=2, correct_when='Points to or taps 2: 2 m', tool={'k': 'doublenumberline', 'top': {'from': 0, 'to': 2, 'step': 1, 'label': 'm'}, 'bottom': {'from': 0, 'to': 200, 'step': 100, 'label': 'cm'}, 'pairs': [[1, 100], [2, 200]]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 cm (fingers or the 9 card): 9 cm (from 4 to 13)', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 4, 'end': 13, 'object': 'stick'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 cm (fingers or the 9 card): 9 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 9, 'object': 'ribbon'}),
        dict(mode='point', prompt='Point to the tool to measure the bookcase.', correct_when='Points to meter stick (the ruler is too short)', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 15, 'object': 'ribbon'}),
    ],
})

# g2-sheet-pictures (5 Dec): the bookcase and meter stick print large on paper (defs/_pic_size.py).
from defs._pic_size import focus_on_paper as _focus  # noqa: E402
_focus(L, 75, 160, which=[('ido', 2)])
