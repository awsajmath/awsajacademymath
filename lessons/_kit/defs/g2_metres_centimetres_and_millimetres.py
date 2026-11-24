"""G2 · Metres, centimetres and millimetres (WRM Y3 Spring Block 2 Step 4; site block 5 step 4).
Sources: the step's teaching slides (flashback: order 1 cm, 1 m, 1 mm; a line in cm and mm; the unit for a playground;
sort classroom items into mm, cm and m; 100 cm in 1 m and 1 m is less than 103 cm; 10 mm in 1 cm and 94 mm is more
than 8 cm; whose line is longer, one in cm and one in mm), the worksheet (the unit for each item, compare with <, >
or =, unit facts, the beetle and the worm, Scott and Dani's heights, order lengths, the missing measurement, the door)
and its Guide D. Simplified for SPED/ELL: choose the unit; to compare, write both lengths in the same unit first.
Pictures redrawn (a unit ladder, length cards). US spelling in all text; the title keeps the site's spelling."""
import svg
from lessons import BOX, choices
from defs._cc_b5 import frame, vis, guide, P, finish5, warm_note
from defs._g2_numberline import pick
from defs._wk14g2 import learn_note2, on_ruler, unit_ladder, cards, arabic

CV = lambda v, f, t, ans: {"k": "convert", "from": f, "to": t, "value": v, "answer": ans}
CMP = lambda a, b, ans: {"k": "compare", "left": a, "right": b, "answer": ans}
RL = lambda end, n=10: {"k": "ruler", "unit": "cm", "length": n, "start": 0, "end": end}
UM = {"k": "unitmeasure"}
CMP_PICK = choices(["&lt;", "&gt;", "="])
ORDER3 = frame(f'{BOX}{"&nbsp;" * 3}{BOX}{"&nbsp;" * 3}{BOX}')
ORDER4 = frame(f'{BOX}{"&nbsp;" * 2}{BOX}{"&nbsp;" * 2}{BOX}{"&nbsp;" * 2}{BOX}')
CM_MM = f'{BOX} cm and {BOX} mm'

L = dict(
    id="G2_Metres_centimetres_and_millimetres", warm_h=30, check_h=46,
    tools=["ruler", "convert", "compare", "numberline"],
    grade="Grade 2",
    title="Meters, centimeters and millimeters",
    slug="g2-metres-centimetres-and-millimetres",  # keep the pacing-title URL; title in US spelling
    ican="I can choose meters, centimeters or millimeters. I can compare lengths in the same unit.",
    ccss="2.MD.A.1, 4.MD.A.1",
    wrm="WRM Year 3 · Spring Block 2 · Step 4",
    student_intro="In this lesson we will choose the best unit: meters, centimeters or millimeters. We will compare lengths in the same unit.",
    warm4=[
        dict(q='<p class="big">14 − 6 =</p>', a="8", slide="14 − 6 = ___", strand="Subtract", when="fluency", calc=True),
        dict(q=f'Write the time.<div class="vis">{svg.clock(4, 0)}</div><p class="frame">{BOX} o\'clock</p>', a="4 o'clock",
             slide="Write the time: ___ o'clock", strand="Time", when="last term", calc=False),
        dict(q=f'Count in 3s.<p class="big">3, 6, 9, {BOX}, 15</p>', a="12", slide="Count in 3s: 3, 6, 9, ___, 15", strand="Multiply", when="last month", calc=False),
        dict(q=f'Find 10 more than 245.<div class="vis">{svg.base10_hto(2, 4, 5)}</div><p class="frame">{BOX}</p>', a="255",
             slide="10 more than 245 is ___", strand="Place value", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Circle the shortest length.{choices(["1 cm", "1 m", "1 mm"])}', a="1 mm",
             slide="Which is the shortest: 1 cm, 1 m or 1 mm?"),
        dict(q=f'Find the length of the line.<div class="vis">{on_ruler(2.5, n=4)}</div><p class="frame">{CM_MM}</p>', a="2 cm and 5 mm",
             slide="The line is ___ cm and ___ mm long."),
        dict(q=f'Circle the best unit for the playground.{choices(["mm", "cm", "m"])}', a="m", slide="The playground: mm, cm or m?"),
    ],
    intro=dict(
        vocab=[("meter (m)", "1 m = 100 cm"), ("centimeter (cm)", "1 cm = 10 mm"), ("millimeter (mm)", "the smallest unit we use")],
        svg=unit_ladder(),
        rule="1 m = 100 cm and 1 cm = 10 mm. Long things: m. Small things: cm. Tiny things: mm. To compare, use the same unit.",
        stem="I would measure the ___ in ___.",
    ),
    ido=[
        dict(prompt="Circle the best unit for each item.",
             work=frame(f'door: {pick("mm", "cm", "m")}') + frame(f'pencil: {pick("mm", "cm", "m")}') + frame(f'ant: {pick("mm", "cm", "m")}'),
             a="door: m · pencil: cm · ant: mm"),
        dict(prompt="Compare. Circle &lt;, &gt; or =.", work=frame(f'1 m = {BOX} cm') + '<p class="big">1 m ○ 103 cm</p>' + CMP_PICK,
             a="100 cm, so 1 m &lt; 103 cm"),
        dict(wide=True, prompt="Ali's line is 7 cm. Sara's line is 65 mm. 1. Write 7 cm in mm. 2. Circle the longer line.",
             work=frame(f'7 cm = {BOX} mm') + choices(["Ali", "Sara"]), a="70 mm, so Ali's line is longer"),
    ],
    wedo=[
        dict(prompt="Circle the best unit for the length of a crayon.", work=choices(["m", "cm", "mm"]), a="cm"),
        dict(prompt="Compare. Circle &lt;, &gt; or =.", work='<p class="big">1 m ○ 1 cm</p>' + CMP_PICK, a="&gt;"),
        dict(prompt="Complete.", work=frame(f'100 cm = {BOX} m'), a="1"),
        dict(wide=True, prompt="Order from shortest to longest.", svg=cards(["3 m", "98 cm", "2 cm"]), work=ORDER3, a="2 cm, 98 cm, 3 m"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the best unit for the length of a football field.", work=choices(["m", "cm", "mm"]), a="m"),
        dict(stars=1, prompt="Circle the best unit for the length of an ant.", work=choices(["m", "cm", "mm"]), a="mm"),
        dict(stars=1, prompt="Compare. Circle &lt;, &gt; or =.", work='<p class="big">1 mm ○ 1 cm</p>' + CMP_PICK, a="&lt;"),
        dict(stars=2, prompt="Compare. Circle &lt;, &gt; or =.", work=frame(f'5 cm = {BOX} mm') + '<p class="big">50 mm ○ 5 cm</p>' + CMP_PICK, a="50, so 50 mm = 5 cm"),
        dict(stars=2, prompt="A beetle is 6 mm long. A worm is 4 cm long. Circle the longer animal.",
             work=frame(f'4 cm = {BOX} mm') + choices(["beetle", "worm"]), a="40 mm, so the worm is longer"),
        dict(stars=2, prompt="Hamad is 1 m tall. Noora is 131 cm tall. Circle the taller child.",
             work=frame(f'1 m = {BOX} cm') + choices(["Hamad", "Noora"]), a="100 cm, so Noora is taller"),
        dict(stars=3, wide=True, prompt="Order from shortest to longest.", svg=cards(["3 m", "98 mm", "2 cm", "1 m"]), work=ORDER4, a="2 cm, 98 mm, 1 m, 3 m"),
        dict(stars=3, prompt="Aisha put these lengths in order, longest first. Circle the missing length.",
             svg=cards(["1 m", "?", "15 mm"]), work=choices(["2 m", "50 cm", "1 mm"]), a="50 cm"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=frame(f'1 cm = {BOX} mm{"&nbsp;" * 6}1 m = {BOX} cm'), a="10 · 100"),
        dict(wide=True, prompt="Circle the longer length. Change 8 cm to mm first.",
             work=choices(["94 mm", "8 cm"]), a="94 mm (8 cm = 80 mm)"),
    ],
)

# ---------- Guide D (Y3 Spr B2 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 4 · Metres, centimetres and millimetres"
L["guide_url"] = "https://drive.google.com/file/d/1Kkrd-lKrhfUDkPlNoGrDVuU4J42pgdwe/view"
L["guide"] = guide(
    one="We choose the sensible unit (m for long things, cm for small things, mm for tiny things) and, to compare, we write both lengths in the same unit: 1 m = 100 cm, 1 cm = 10 mm.",
    dnm="compare lengths only in the same unit. 94 mm is longer than 8 cm because 8 cm = 80 mm. 1 m is less than 103 cm because 1 m = 100 cm.",
    model="The unit ladder (1 m = 100 cm, 1 cm = 10 mm), a meter stick and a ruler, length cards to order.",
    avoid="Comparing the numbers and ignoring the units (94 &gt; 8). Saying “centi means 100”: there are 100 cm in 1 m.",
    strands=["subtract", "time", "multiply", "place value"],
    checks=["1 mm is the shortest of 1 mm, 1 cm, 1 m.", "Read 2 cm and 5 mm on a ruler.", "A playground is measured in m."],
    gate="if students cannot order 1 mm, 1 cm and 1 m, show each one: a meter stick, 1 cm on a ruler, 1 small mark.",
    vocab=[("meter (m)", "1 m = 100 cm"), ("centimeter (cm)", "1 cm = 10 mm"), ("millimeter (mm)", "the smallest unit we use")],
    words=["“Is it long, small or tiny? Which unit?”", "“Make them the same unit first. Now compare.”", "“There are ___ cm in 1 m. There are ___ mm in 1 cm.”"],
    routine="Say the unit facts. Change one length to the other unit. Compare the numbers. Say the stem. Rehearse: choral, partner, alone.",
    route=["Sort items: door m, pencil cm, ant mm.", "1 m = 100 cm, so 1 m &lt; 103 cm.", "7 cm = 70 mm, so 7 cm is longer than 65 mm."],
    ido_watch=["<b>“1 m is more than 103 cm”:</b> “1 m = 100 cm. Is 100 more than 103?”", "<b>Chooses mm for a door:</b> “You could, but the number is huge. Which unit is sensible?”"],
    talk="A reads two lengths. B changes one to the same unit. Both say “___ is longer because ___.” Swap.",
    wedo_watch=["<b>Orders by the numbers (2, 3, 98):</b> “Look at the units. 3 m is the longest.”", "<b>100 cm = 100 m:</b> “100 cm make 1 meter stick.”"],
    stuck="Forced choice: “Is 1 m the same as 100 cm or 10 cm?” Lay a meter stick next to a ruler.",
    indep="Check every student's first ★ problem within 2 minutes. Keep the unit ladder on the board.",
    skip="Protect: choose the unit and the facts 1 m = 100 cm and 1 cm = 10 mm. Leave the ★★★ ordering and missing length until the facts are secure.",
    exits=["1 cm = 10 mm, 1 m = 100 cm. Shows: recall of the key facts.", "8 cm = 80 mm, so 94 mm is longer. Shows: same unit, then compare."],
    show="Show 1 m and 103 cm. “Which is longer? Write both in cm and prove it.” (1 m = 100 cm, and 100 cm &lt; 103 cm.)",
    stems="“I would measure the ___ in ___.” “___ is longer because ___.” “1 m = 100 cm. 1 cm = 10 mm.”",
    support="A meter stick, rulers with mm marks, the unit ladder and length cards.",
)
L["warm_guide"] = warm_note(["subtract", "time", "multiply", "place value"], "Give a clock for box 2, a 3s track for box 3 and base ten for box 4.")
L["learn_guide"] = learn_note2(
    ["meter (m)", "centimeter (cm)", "millimeter (mm)"], "Long things: m. Small things: cm. Tiny things: mm. Compare in the same unit.",
    say="“Is it long, small or tiny? Which unit?”", student="“I would measure the ___ in ___.”",
    tier2="Show a meter stick, a ruler and one small mark. Students hold each and say the unit.",
    watch="Comparing numbers with different units. Response: “Make them the same unit first.”", ar=("meter", "centimeter", "millimeter"))

A = arabic
finish5(L, {
    "prereq": [
        P("In this problem we find the shortest of 1 mm, 1 cm and 1 m.", "1 mm is tiny, 1 cm is small, 1 m is long.", ["Show 1 m, then 1 cm.", "Show 1 mm: one small mark.", "Circle 1 mm."],
          "“Which is the shortest? Which is the longest?”", "“___ is the shortest.”",
          "Show each length with fingers or arms. " + A("order", "shorter", "longest"), "Show a small mark, 1 cm and a meter stick.",
          "Circling 1 cm. Response: “1 mm is one small mark. It is shorter.”", [UM, CMP("1 mm", "1 cm", "<")],
          stuck="Gate: show a small mark, 1 cm on a ruler and a meter stick."),
        P("In this problem we measure a line in cm and mm.", "7 whole cm, then 5 small marks.", ["Count the whole cm: 2.", "Count the marks after 2: 5.", "Write 2 cm and 5 mm."],
          "“How many whole cm? How many extra marks?”", "“The line is ___ cm and ___ mm long.”",
          "Point and count the marks. " + A("centimeter", "millimeter"), "Use a real ruler on the line.",
          "Writing 3 cm. Response: “The line did not reach 3. Count the marks after 2.”", [RL(2.5, 4)]),
        P("In this problem we choose the unit for a playground.", "Long things: meters.", ["Think: is a playground long?", "Long: meters.", "Circle m."],
          "“Is a playground long, small or tiny?”", "“I would measure the playground in ___.”",
          "Gesture long with your arms. " + A("unit", "meter"), "Show a meter stick and point outside.",
          "Circling mm. Response: “How many small marks would we need? Use meters.”", [UM]),
    ],
    "ido": [
        P("In this problem we choose a unit for each item.", "Long: m. Small: cm. Tiny: mm.", ["Door: long. Circle m.", "Pencil: small. Circle cm.", "Ant: tiny. Circle mm."],
          "“Is it long, small or tiny?”", "“I would measure the ___ in ___.”",
          "Point to a real door and pencil. Draw an ant. " + A("unit", "meter", "centimeter", "millimeter"), "Show each item with a meter stick or a ruler.",
          "Choosing mm for the door. Response: “You could, but the number is huge. Which unit is sensible?”", [UM]),
        P("In this problem we compare 1 m and 103 cm.", "Same unit first: 1 m = 100 cm.", ["Write 1 m in cm: 100 cm.", "Compare 100 and 103.", "Circle &lt;."],
          "“1 m = 100 cm. Is 100 more than 103?”", "“1 m is less than 103 cm.”",
          "Point to each unit. Gesture “less than”. " + A("compare", "less than"), "Lay a meter stick and a ruler end to end.",
          "Circling &gt; (1 m looks bigger). Response: “1 m = 100 cm. Is 100 more than 103?”", [CV(1, "m", "cm", 100), CMP("1 m", "103 cm", "<")]),
        P("In this problem we find the longer line: 7 cm or 65 mm.", "Same unit first: 7 cm = 70 mm.", ["Write 7 cm in mm: 70 mm.", "Compare 70 mm and 65 mm.", "Circle Ali."],
          "“Make them the same unit. Now compare.”", "“___'s line is longer because ___ is greater than ___.”",
          "Draw both lines on the board. " + A("longer", "millimeter"), "Draw both lines with a ruler and look.",
          "Circling Sara (65 is bigger than 7). Response: “7 cm is 70 mm. Which is longer now?”", [CV(7, "cm", "mm", 70), CMP("70 mm", "65 mm", ">"), RL(7, 8)]),
    ],
    "wedo": [
        P("In this problem we choose a unit for a crayon.", "Small things: cm.", ["Think: is a crayon long, small or tiny?", "Small: cm.", "Circle cm."],
          "“Is a crayon long, small or tiny?”", "“I would measure the crayon in ___.”",
          "Hold up a crayon. " + A("unit", "centimeter"), "Measure a real crayon.",
          "Circling m. Response: “Is a crayon as long as a meter stick?”", [UM, RL(9, 10)]),
        P("In this problem we compare 1 m and 1 cm.", "1 m = 100 cm, so 1 m is greater.", ["1 m is 100 cm.", "100 cm is more than 1 cm.", "Circle &gt;."],
          "“Which is longer: 1 m or 1 cm?”", "“1 m is greater than 1 cm.”",
          "Partners show both with hands. " + A("greater than", "meter"), "Hold a meter stick next to 1 cm.",
          "Circling = (both say 1). Response: “Look at the units. A meter is long.”", [CMP("1 m", "1 cm", ">")]),
        P("In this problem we write 100 cm in meters.", "100 cm make 1 meter.", ["Think: 1 m = 100 cm.", "So 100 cm = 1 m.", "Write 1."],
          "“How many meters is 100 cm?”", "“100 cm is ___ m.”",
          "Point along a meter stick in 10s. " + A("meter", "centimeter"), "Count 10s along a meter stick to 100.",
          "Writing 100 m. Response: “100 cm make 1 meter stick.”", [CV(100, "cm", "m", 1)]),
        P("In this problem we order 3 m, 98 cm and 2 cm.", "Look at the units, not just the numbers.", ["2 cm is tiny: shortest.", "98 cm is less than 1 m.", "3 m is the longest."],
          "“Look at the units. Which is the longest?”", "“___ is the shortest. ___ is the longest.”",
          "Partners say the order together. " + A("order", "shorter", "longest"), "Show 2 cm, 98 cm and 3 meter sticks.",
          "Ordering by the numbers (2, 3, 98). Response: “Look at the units. 3 m is 300 cm.”", [UM, CV(3, "m", "cm", 300)]),
    ],
    "youdo": [
        P("In this problem we choose a unit for a football field.", "★ Long things: meters.", ["Think: a football field is very long.", "Circle m."],
          "“Is it long, small or tiny?”", "“I would measure the field in ___.”",
          "Show a picture of a field. " + A("unit", "meter"), "Point to the school field.",
          "Circling cm. Response: “How many rulers would we need?”", [UM],
          tell="“Long things: meters.”"),
        P("In this problem we choose a unit for an ant.", "★ Tiny things: mm.", ["Think: an ant is tiny.", "Circle mm."],
          "“Is an ant long, small or tiny?”", "“I would measure the ant in ___.”",
          "Show 1 small mark on a ruler. " + A("unit", "millimeter"), "Show a few small marks on a ruler.",
          "Circling m. Response: “Is an ant as long as a meter stick?”", [UM, RL(0.5, 2)],
          tell="“Tiny things: millimeters.”"),
        P("In this problem we compare 1 mm and 1 cm.", "★ 1 cm = 10 mm, so 1 mm is less.", ["1 cm is 10 mm.", "1 mm is less than 10 mm.", "Circle &lt;."],
          "“Which is shorter: 1 mm or 1 cm?”", "“1 mm is less than 1 cm.”",
          "Show both with your fingers. " + A("less than", "millimeter"), "Point to 1 small mark and 1 cm on a ruler.",
          "Circling =. Response: “Look at the units. 1 cm is 10 mm.”", [CMP("1 mm", "1 cm", "<")],
          tell="“Look at the units, not the numbers.”"),
        P("In this problem we compare 50 mm and 5 cm.", "★★ 5 cm = 50 mm: equal.", ["Write 5 cm in mm: 50 mm.", "Compare 50 mm and 50 mm.", "Circle =."],
          "“Make them the same unit first.”", "“50 mm is equal to 5 cm.”",
          "Point to each unit. " + A("equal", "compare"), "Draw both on a ruler.",
          "Circling &gt; (50 is more than 5). Response: “5 cm is 50 mm. Compare again.”", [CV(5, "cm", "mm", 50), CMP("50 mm", "5 cm", "=")],
          tell="“Write 5 cm in mm first.”"),
        P("In this problem we compare a beetle and a worm.", "★★ 4 cm = 40 mm, so the worm is longer.", ["Write 4 cm in mm: 40 mm.", "Compare 6 mm and 40 mm.", "Circle worm."],
          "“Make them the same unit. Which is longer?”", "“The ___ is longer.”",
          "Pre-teach “beetle” and “worm” with a picture. " + A("longer", "millimeter"), "Show 6 mm and 4 cm on a ruler.",
          "Circling beetle (6 is more than 4). Response: “4 cm is 40 mm. Is 6 mm longer than 40 mm?”", [CV(4, "cm", "mm", 40), CMP("6 mm", "40 mm", "<")],
          tell="“Look at the units. Write 4 cm in mm.”"),
        P("In this problem we compare Hamad's and Noora's heights.", "★★ 1 m = 100 cm, so 131 cm is taller.", ["Write 1 m in cm: 100 cm.", "Compare 100 cm and 131 cm.", "Circle Noora."],
          "“1 m = 100 cm. Is 100 more than 131?”", "“___ is taller.”",
          "Gesture “tall” with your hand. " + A("tall", "height", "centimeter"), "Mark 1 m and 131 cm on a wall tape.",
          "Circling Hamad (1 m sounds big). Response: “1 m = 100 cm. 131 cm is more.”", [CV(1, "m", "cm", 100), CMP("100 cm", "131 cm", "<")],
          tell="“Write 1 m in cm first.”"),
        P("In this problem we order 4 lengths.", "★★★ Look at the units, then the numbers.", ["2 cm and 98 mm are less than 1 m.", "98 mm is about 10 cm: longer than 2 cm.", "Then 1 m, then 3 m."],
          "“Sort by the unit first. Then compare.”", "“___ is the shortest. ___ is the longest.”",
          "Point to each card and say the unit. " + A("order", "longest"), "Show each length: a ruler, a meter stick.",
          "Ordering by the numbers (1, 2, 3, 98). Response: “Look at the units. 98 mm is less than 10 cm.”", [CV(98, "mm", "cm", "9 cm and 8 mm"), UM],
          tell="“Look at the units first. 1 m and 3 m are the long ones.”", reveals="Orders lengths in m, cm and mm. Skip if overloaded."),
        P("In this problem we find the missing length in an order.", "★★★ It must be shorter than 1 m and longer than 15 mm.", ["Longest first: 1 m, then ?, then 15 mm.", "2 m is too long. 1 mm is too short.", "Circle 50 cm."],
          "“The missing length is between 1 m and 15 mm.”", "“___ is shorter than 1 m and longer than 15 mm.”",
          "Gesture “between” with two hands. " + A("order", "longer", "shorter"), "Line up the cards with a meter stick.",
          "Circling 2 m (the biggest number). Response: “Longest first. Can it be longer than 1 m?”", [CMP("50 cm", "1 m", "<"), UM],
          tell="“It must fit between 1 m and 15 mm.”", reveals="Reasons about order with mixed units."),
    ],
    "exit": [
        P("In this problem we write the two unit facts.", "1 cm = 10 mm and 1 m = 100 cm.", ["Think of the ruler: 10 small marks.", "Think of the meter stick: 100 cm.", "Write 10 and 100."],
          "“How many mm in 1 cm? How many cm in 1 m?”", "“There are ___ mm in 1 cm and ___ cm in 1 m.”",
          "Read the prompt aloud once. " + A("millimeter", "centimeter", "meter"), "Allow a ruler and a meter stick.",
          "Swapping 10 and 100. Response: “A meter is long. It has more cm.”", [CV(1, "cm", "mm", 10), CV(1, "m", "cm", 100)],
          reveals="Recalls the key facts."),
        P("In this problem we compare 94 mm and 8 cm.", "Same unit first: 8 cm = 80 mm.", ["Write 8 cm in mm: 80 mm.", "Compare 94 mm and 80 mm.", "Circle 94 mm."],
          "“Make them the same unit. Then compare.”", "“94 mm is longer because 8 cm is 80 mm.”",
          "Read the prompt aloud once. " + A("compare", "longer"), "Allow a ruler.",
          "Circling 8 cm or saying 94 &gt; 8. Response: “Make 8 cm into mm first: 80 mm.”", [CV(8, "cm", "mm", 80), CMP("94 mm", "80 mm", ">")],
          reveals="Changes to the same unit, then compares."),
    ],
})
