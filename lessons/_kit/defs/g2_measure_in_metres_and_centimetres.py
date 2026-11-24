"""G2 · Measure in metres and centimetres (WRM Y3 Spring Block 2 Step 1; site block 5 step 1).
Sources: the step's teaching slides (number line flashback, Jack's 7 cm line, Eva's 13 cm line, "the little lines are
millimeters, not needed today", draw a 9 cm line, the bookcase is 2 m tall), the worksheet (lines, paintbrush, draw
lines, Tiny and the rubber not at 0, toy car, baby giraffe in m and cm, best estimate for a door) and its Guide D.
Simplified for SPED/ELL: record as ___ cm or ___ m and ___ cm, no converting, no decimals. Pictures redrawn
(rulers with millimeter marks, a meter stick plus a ruler; the giraffe height is a rope lying on a meter stick and a ruler). US spelling in all text; the title keeps
the site's spelling."""
import svg
from lessons import BOX, choices, coins_svg
from defs._cc_b5 import frame, vis, guide, P, finish5, warm_note, learn_note
from defs._wk14g2 import learn_note2, on_ruler, draw_on, m_and_cm, ruler_start, ruler_intro, arabic, BLUE, GRN, PUR

RL = lambda end, n=10, start=0: {"k": "ruler", "unit": "cm", "length": n, "start": start, "end": end}
NL = lambda hi, at: {"k": "numberline", "from": 0, "to": hi, "step": 1, "labels": "all", "marks": [{"at": at, "show": "?"}], "answer": at}
MS = lambda m, cm: {"k": "ruler", "unit": "cm", "length": 200, "start": 0, "end": m * 100 + cm, "label": f"Meter stick and ruler: {m} m and {cm} cm"}
UM = {"k": "unitmeasure"}

L = dict(
    id="G2_Measure_in_metres_and_centimetres", warm_h=30, check_h=46,
    tools=["ruler", "unitmeasure", "numberline", "compare"],
    grade="Grade 2",
    title="Measure in meters and centimeters",
    slug="g2-measure-in-metres-and-centimetres",  # keep the pacing-title URL; title in US spelling
    ican="I can measure length in centimeters. I can measure long things in meters and centimeters.",
    ccss="2.MD.A.1, 2.MD.A.2, 4.MD.A.1",
    wrm="WRM Year 3 · Spring Block 2 · Step 1",
    student_intro="In this lesson we will measure length in centimeters. We will start at 0 on the ruler. We will use meters for long things.",
    warm4=[
        dict(q='<p class="big">8 + 7 =</p>', a="15", slide="8 + 7 = ___", strand="Add", when="fluency", calc=True),
        dict(q=f'Circle the even number.{choices(["15", "22", "31"])}', a="22", slide="Circle the even number: 15, 22, 31.",
             strand="Odd and even", when="last week", calc=False),
        dict(q=f'Complete.<div class="vis">{svg.dot_array(3, 5)}</div><p class="frame">3 × 5 = {BOX}</p>', a="15",
             slide="3 rows of 5. 3 × 5 = ___", strand="Multiply", when="last month", calc=False),
        dict(q=f'Count the money.<div class="vis">{coins_svg([25, 10, 5], grade="Grade 2")}</div><p class="frame">{BOX} dirhams</p>', a="40 dirhams",
             slide="Count the money: 25 dh, 10 dh, 5 dh. ___ dirhams", strand="Money", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Count in 10s.<p class="big">10, 20, {BOX}, 40</p>', a="30", slide="Count in 10s: 10, 20, ___, 40"),
        dict(q=f'Circle the longer length.{choices(["1 m", "1 cm"])}', a="1 m", slide="Which is longer: 1 m or 1 cm?"),
        dict(q=f'Circle the 0 on the ruler.<div class="vis">{ruler_start(4)}</div>', a="the 0 at the start of the ruler",
             slide="Circle the 0 on the ruler."),
    ],
    intro=dict(
        vocab=[("length", "how long something is"), ("centimeter (cm)", "a small unit of length"), ("meter (m)", "a long unit of length: 1 m = 100 cm")],
        svg=ruler_intro(),
        rule="Start at 0. Read the number at the end. Long things: use a meter stick. Write ___ m and ___ cm.",
        stem="The ___ is ___ cm long.",
    ),
    ido=[
        dict(prompt="Find the length of the line.", svg=on_ruler(7, n=8), work=frame(f'{BOX} cm'), a="7 cm"),
        dict(prompt="Draw a line 8 cm long. Start at the dot.", svg=draw_on(9), work="", a="a line from 0 to 8 cm"),
        dict(wide=True, prompt="Find the length of the mat.", svg=m_and_cm(1, 30, kind="ribbon"), work=frame(f'The mat is {BOX} m and {BOX} cm long.'),
             a="1 m and 30 cm"),
    ],
    wedo=[
        dict(wide=True, prompt="Find the length of the line.", svg=on_ruler(13, n=15, color=BLUE), work=frame(f'The line is {BOX} cm long.'), a="13 cm"),
        dict(wide=True, prompt="Find the length of the paintbrush.", svg=on_ruler(12, n=15, kind="brush"), work=frame(f'The paintbrush is {BOX} cm long.'), a="12 cm"),
        dict(prompt="Circle the best unit to measure the classroom.", work=choices(["cm", "m"]), a="m (meters)"),
        dict(wide=True, prompt="Find the length of the rope.", svg=m_and_cm(1, 40, kind="ribbon", color="#7cc16b"), work=frame(f'The rope is {BOX} m and {BOX} cm long.'), a="1 m and 40 cm"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the length of the line.", svg=on_ruler(5, n=8, color=GRN), work=frame(f'{BOX} cm'), a="5 cm"),
        dict(stars=1, prompt="Find the length of the pencil.", svg=on_ruler(6, n=8, kind="pencil"), work=frame(f'{BOX} cm'), a="6 cm"),
        dict(stars=1, wide=True, prompt="Find the length of the crayon.", svg=on_ruler(11, n=12, kind="crayon"), work=frame(f'The crayon is {BOX} cm long.'), a="11 cm"),
        dict(stars=2, wide=True, prompt="The eraser starts at 3. Find its length.", svg=on_ruler(4, start=3, n=10, kind="eraser"),
             work=frame(f'The eraser is {BOX} cm long.'), a="4 cm (from 3 to 7)"),
        dict(stars=2, wide=True, prompt="Draw a line 4 cm long. Start at the dot.", svg=draw_on(8), work="", a="a line from 0 to 4 cm"),
        dict(stars=2, wide=True, prompt="Find the length of the marker.", svg=on_ruler(14, n=15, kind="marker"), work=frame(f'The marker is {BOX} cm long.'), a="14 cm"),
        dict(stars=3, wide=True, prompt="Find the length of the stick.", svg=m_and_cm(1, 50, kind="stick"), work=frame(f'The stick is {BOX} m and {BOX} cm long.'),
             a="1 m and 50 cm"),
        dict(stars=3, prompt="Circle the best estimate for the height of a classroom door.", work=choices(["20 cm", "2 m", "20 m"]), a="2 m"),
    ],
    exit=[
        dict(wide=True, prompt="Find the length of the line.", work=vis(on_ruler(9, n=10, color=PUR)) + frame(f'The line is {BOX} cm long.'), a="9 cm"),
        dict(wide=True, prompt="A bookcase is taller than a ruler. Circle the best tool to measure it.", work=choices(["ruler", "meter stick"]),
             a="meter stick (the ruler is too short)"),
    ],
)

# ---------- Guide D (Y3 Spr B2 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 1 · Measure in metres and centimetres"
L["guide_url"] = "https://drive.google.com/file/d/1QSPdzx44XTmJ9PK6lBMsO63wL30SuQwT/view"
L["guide"] = guide(
    one="We line the object up with 0 and read the end to the nearest centimeter; long things need a meter stick, and we write “The ___ is ___ m and ___ cm long.”",
    dnm="start at 0, read the end mark, say the unit. Use meters and centimeters for long things. No converting and no decimals today.",
    model="A real ruler and a meter stick; the ruler picture with the small marks.",
    avoid="Starting at the end of the ruler. Reading the small millimeter marks. Writing 1.3 m: say “1 m and 30 cm”.",
    strands=["add", "odd and even", "multiply", "money"],
    checks=["Count in 10s: 30.", "1 m is longer than 1 cm.", "Find the 0 on a ruler."],
    gate="if students do not start at 0, every measurement is wrong. Run the TA pre-teach first: point to 0, measure a pencil.",
    vocab=[("length", "how long something is"), ("centimeter (cm)", "a small unit of length"), ("meter (m)", "a long unit of length: 1 m = 100 cm")],
    words=["“Where do you start on the ruler?”", "“What is the length to the nearest centimeter?”", "“Would you measure the classroom in cm or m? Why?”",
           "“The little lines are millimeters. We do not need them today.”"],
    routine="Point to 0. Line up. Read the end. Say the stem. Write ___ cm (or ___ m and ___ cm). Rehearse: choral, partner, alone.",
    route=["Line the end of the object up with 0.", "Read the number at the other end: 7 cm.", "Draw a line: dot at 0, mark at 8, join.",
           "Long things: a meter stick, then a ruler: 1 m and 30 cm."],
    ido_watch=["<b>Starts at the end of the ruler:</b> “Find the 0 first.”", "<b>Reads the small marks:</b> “Read the big numbers only today.”"],
    talk="A points to 0 and the end. B says “The ___ is ___ cm long.” Swap.",
    wedo_watch=["<b>Says 1 m 40 as 140:</b> “Read the meter first, then the centimeters.”", "<b>Picks cm for the classroom:</b> “Is the classroom long or short?”"],
    stuck="Forced choice: “Is it 12 cm or 13 cm? Put your finger on the end.” Then use a real ruler.",
    indep="Check every student's first ★ problem within 2 minutes. Real rulers on the tables.",
    skip="Protect: line up with 0, read to the nearest cm, record. Leave the ★★★ meter stick and estimate problems until cm from 0 is secure.",
    exits=["The line is 9 cm long. Shows: measures from 0 to the nearest cm.", "A meter stick: the ruler is too short. Shows: picks a tool for long lengths."],
    show="Show a pencil lined up with the 2, not the 0. “Is this measured correctly? What should we do?”",
    stems="“I start at 0.” “The ___ is ___ cm long.” “The ___ is ___ m and ___ cm long.” “It is too long for a ruler, so I use a meter stick.”",
    support="Real rulers, a meter stick and a 1 m = 100 cm strip on the board.",
)
L["warm_guide"] = warm_note(["add", "odd and even", "multiply", "money"], "Give counters for box 3 and play dirham coins (25, 10, 5 dh) for box 4.")
L["learn_guide"] = learn_note2(
    ["length", "centimeter (cm)", "meter (m)"], "Start at 0. Read the end. Long things: meters and centimeters.",
    say="“Where do you start on the ruler?”", student="“I start at 0. The ___ is ___ cm long.”",
    tier2="Give a real ruler and a meter stick. Students touch 0, then the end of a pencil.",
    watch="Starting at the end of the ruler. Response: “Find the 0 first.”", ar=("length", "centimeter", "meter"))

A = arabic
finish5(L, {
    "prereq": [
        P("In this problem we count in 10s.", "Count on in 10s.", ["Say 0, 10, 20.", "Add 10: 30.", "Check: 30 and 10 more is 40."],
          "“0, 10, 20 … what comes next?”", "“After 20 comes ___.”",
          "Count in 10s together, one finger for each 10. " + A("count"), "Count 10 rods, one at a time.",
          "Writing 21 (counting in 1s). Response: “We count in 10s. 20 and 10 more.”",
          [{"k": "numberline", "from": 0, "to": 40, "step": 10, "labels": [0, 10, 20, 40], "marks": [{"at": 30, "show": "?"}], "answer": 30}]),
        P("In this problem we compare 1 m and 1 cm.", "1 m is much longer than 1 cm.", ["Hold up a meter stick.", "Show 1 cm on a ruler.", "Circle 1 m."],
          "“Which is longer: 1 m or 1 cm?”", "“1 m is longer than 1 cm.”",
          "Show both with your hands: wide apart, then close. " + A("meter", "centimeter", "longer"), "Hold a meter stick next to a 1 cm cube.",
          "Circling 1 cm (the same number). Response: “Look at the unit. A meter is long.”", [{"k": "compare", "left": "1 m", "right": "1 cm", "answer": ">"}],
          stuck="Gate: if 1 m and 1 cm are muddled, hold the meter stick beside a 1 cm cube."),
        P("In this problem we find the 0 on a ruler.", "We start measuring at 0.", ["Look at the left end of the ruler.", "Find the 0.", "Circle it."],
          "“Where do you start on the ruler?”", "“I start at 0.”",
          "Point to 0 and say “zero”. " + A("ruler", "zero"), "Give a real ruler. Students put a finger on 0.",
          "Circling the end of the ruler, not the 0. Response: “The 0 is a mark. Find the mark.”", [RL(0, 8)],
          stuck="Gate: run the TA pre-teach: point to 0, then measure a pencil."),
    ],
    "ido": [
        P("In this problem we measure a line in centimeters.", "Line up with 0. Read the end.", ["Check the line starts at 0.", "Look at the end of the line.", "Read 7. Write 7 cm."],
          "“Where does the line start? Where does it end?”", "“The line is ___ cm long.”",
          "Point to 0, then to the end. " + A("line", "centimeter"), "Measure a real line with a ruler.",
          "Writing 8 (the last number on the ruler). Response: “Look at the end of the line, not the ruler.”", [RL(7, 8), NL(8, 7)]),
        P("In this problem we draw a line 8 cm long.", "Dot at 0, mark at 8, join.", ["Put the pencil on the dot at 0.", "Find 8 on the ruler. Make a mark.", "Join the dot and the mark."],
          "“Start at the dot. Stop at 8.”", "“My line is 8 cm long.”",
          "Say each step as you draw. " + A("line", "ruler"), "Hold the ruler still for the student.",
          "Stopping at 9 or starting at 1. Response: “Start at 0. Stop at 8.”", [RL(8, 9)]),
        P("In this problem we measure a long mat in meters and centimeters.", "The ruler is too short: use a meter stick, then a ruler.",
          ["Read the meter stick: 1 m.", "Read the ruler at the end: 30.", "Say 1 m and 30 cm."],
          "“The mat is longer than a ruler. What can we use?”", "“The mat is ___ m and ___ cm long.”",
          "Say “1 meter and 30 centimeters” slowly. " + A("meter", "centimeter", "length"), "Measure a real table with a meter stick and a ruler.",
          "Writing 130 or 1.30. Response: “Say the meters, then the centimeters: 1 m and 30 cm.”", [MS(1, 30), UM]),
    ],
    "wedo": [
        P("In this problem we measure a 13 cm line.", "Read to the nearest cm.", ["Check the line starts at 0.", "Look at the end: 13.", "Write 13 cm."],
          "“What number is at the end of the line?”", "“The line is ___ cm long.”",
          "Partners point to 0 and the end. " + A("line"), "Use a real ruler on a printed line.",
          "Writing 15 (the end of the ruler). Response: “Read the end of the line.”", [RL(13, 15)]),
        P("In this problem we measure a paintbrush.", "Line up with 0. Read the end of the brush.", ["Check the brush starts at 0.", "Follow the dashed line down.", "Read 12. Write 12 cm."],
          "“Follow the dashed line to the ruler.”", "“The paintbrush is ___ cm long.”",
          "Point to “paintbrush” in the picture. " + A("length", "ruler"), "Measure a real paintbrush.",
          "Reading the small marks (12 and a bit). Response: “Read the nearest big number.”", [RL(12, 15)]),
        P("In this problem we choose cm or m for the classroom.", "Long things: meters.", ["Think: is the classroom long or short?", "Long: meters.", "Circle m."],
          "“Would you measure the classroom in cm or m? Why?”", "“The classroom is long, so I use ___.”",
          "Gesture long (arms wide) and short (fingers). " + A("unit", "meter"), "Show a meter stick next to the classroom wall.",
          "Circling cm. Response: “How many rulers would we need? Use meters.”", [UM, {"k": "compare", "left": "1 m", "right": "1 cm", "answer": ">"}]),
        P("In this problem we measure a long rope in meters and centimeters.", "Read the meters, then the centimeters.", ["Read the meter stick: 1 m.", "Read the ruler at the end of the rope.", "Count in 10s: 40. Write 1 m and 40 cm."],
          "“How many meters? How many more centimeters?”", "“The rope is ___ m and ___ cm long.”",
          "Point along the meter stick, then the ruler. " + A("meter", "centimeter", "length"), "Measure a real rope with a meter stick and a ruler.",
          "Writing 2 m (the next meter). Response: “The rope is not 2 meter sticks long. Read 1 m, then the centimeters.”", [MS(1, 40), UM]),
    ],
    "youdo": [
        P("In this problem we measure a 5 cm line.", "★ Line up with 0. Read the end.", ["Check the line starts at 0.", "Read the end: 5.", "Write 5 cm."],
          "“Where does the line end?”", "“The line is ___ cm long.”",
          "Say the stem with a partner. " + A("line", "centimeter"), "Use a real ruler on the sheet.",
          "Writing 6 (counting the marks). Response: “Read the number at the end.”", [RL(5, 8)],
          tell="“Start at 0. Read the number at the end of the line.”"),
        P("In this problem we measure a pencil.", "★ Line up with 0. Read the end.", ["Check the pencil starts at 0.", "Read the end: 6.", "Write 6 cm."],
          "“Follow the dashed line to the ruler.”", "“The pencil is ___ cm long.”",
          "Point to the pencil and the dashed line. " + A("ruler"), "Measure a real pencil.",
          "Writing 8 (the end of the ruler). Response: “Look at the end of the pencil.”", [RL(6, 8)],
          tell="“Follow the dashed line down to the ruler.”"),
        P("In this problem we measure a crayon.", "★ Read the end of the crayon.", ["Check the crayon starts at 0.", "Follow the dashed line down.", "Write 11 cm."],
          "“Where does the crayon end?”", "“The crayon is ___ cm long.”",
          "Point to the tip of the crayon. " + A("length"), "Measure a real crayon.",
          "Reading the start of the tip (10). Response: “Read the very end of the tip.”", [RL(11, 12)],
          tell="“Look at the very end of the tip.”"),
        P("In this problem we measure an eraser that starts at 3.", "★★ It does not start at 0: count the cm.", ["Find the start: 3.", "Find the end: 7.", "Count the cm from 3 to 7: 4."],
          "“The eraser starts at 3, not 0. Count the jumps.”", "“The eraser is ___ cm long.”",
          "Count the jumps aloud: 1, 2, 3, 4. " + A("zero", "count"), "Slide a real eraser to 0 and measure again.",
          "Writing 7 (Tiny's mistake). Response: “It starts at 3. Count the centimeters from 3 to 7.”", [RL(7, 10, 3), NL(10, 7)],
          tell="“Look where the eraser starts. It is not at 0.”", reveals="Knows that a length is the space from the start to the end."),
        P("In this problem we draw a line 4 cm long.", "★★ Dot at 0, mark at 4, join.", ["Put the pencil on the dot.", "Make a mark at 4.", "Join the dot and the mark."],
          "“Start at the dot. Stop at 4.”", "“My line is ___ cm long.”",
          "Say “start, stop, join” as you draw. " + A("line"), "Hold the ruler still. Use a real ruler on the paper.",
          "Drawing to 5 (starting at 1). Response: “Start at 0. Stop at 4.”", [RL(4, 8)],
          tell="“Start at the dot. Hold the ruler still.”"),
        P("In this problem we measure a marker.", "★★ Read the end of the cap.", ["Check the marker starts at 0.", "Find the end of the cap.", "Write 14 cm."],
          "“Where does the cap end?”", "“The marker is ___ cm long.”",
          "Point to the cap. " + A("length", "ruler"), "Measure a real marker.",
          "Writing 13 (the end of the body). Response: “The cap is part of the marker.”", [RL(14, 15)],
          tell="“The cap is part of the marker. Read the very end.”"),
        P("In this problem we measure a long stick in meters and centimeters.", "★★★ Meter stick, then ruler.", ["Read the meter stick: 1 m.", "Read the ruler at the end: 50.", "Write 1 m and 50 cm."],
          "“How many meters? How many more centimeters?”", "“The stick is ___ m and ___ cm long.”",
          "Say “meters and centimeters” slowly. " + A("meter", "centimeter"), "Measure a real table with a meter stick and a ruler.",
          "Writing 150 or 1.50. Response: “Write the meters, then the centimeters.”", [MS(1, 50), UM],
          tell="“Write the meters first. Then the centimeters.”", reveals="Records a long length as ___ m and ___ cm."),
        P("In this problem we choose the best estimate for a door.", "★★★ A door is a bit taller than a grown-up: about 2 m.", ["Think: a ruler is 30 cm.", "20 cm is too small. 20 m is too big.", "Circle 2 m."],
          "“Is a door as tall as a ruler? As tall as a building?”", "“A door is about ___ tall.”",
          "Show 20 cm with your hands, then point to the door. " + A("estimate", "height"), "Hold a meter stick up against the classroom door.",
          "Circling 20 cm or 20 m. Response: “Look at the door. Is it 2 meter sticks tall?”", [UM, MS(2, 0)],
          tell="“Look at our door. Think about a meter stick.”", reveals="Has a sense of the size of 1 m and 1 cm."),
    ],
    "exit": [
        P("In this problem we measure a line in centimeters.", "Line up with 0. Read the end.", ["Check the line starts at 0.", "Read the end: 9.", "Write 9 cm."],
          "“Where does the line end?”", "“The line is ___ cm long.”",
          "Read the prompt aloud once. " + A("line", "centimeter"), "Allow a real ruler.",
          "Writing 10 (the end of the ruler). Response: “Read the end of the line.”", [RL(9)],
          reveals="Measures from 0 to the nearest cm."),
        P("In this problem we choose a tool for a bookcase.", "Long things need a longer tool.", ["Think: the bookcase is taller than the ruler.", "Circle the meter stick."],
          "“Which tool is long enough?”", "“It is too long for a ruler, so I use a ___.”",
          "Read the prompt aloud once. Point to each word. " + A("ruler", "meter stick", "tall"), "Show a ruler and a meter stick.",
          "Circling ruler. Response: “The ruler is too short. Which tool is longer?”", [UM, MS(2, 0)],
          reveals="Chooses the right tool for long lengths."),
    ],
})
