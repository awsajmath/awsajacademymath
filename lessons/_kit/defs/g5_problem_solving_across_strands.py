"""Grade 5 · Problem solving across strands. End-of-year review (G5 W38), custom lesson (no WRM step), CCSS 5.MD.A.1 (multi-step conversions), 5.NBT.B.7, 5.NF.B.6.
Multi-step word problems that mix the year's strands: money (Qatari riyals, QR 12.50), measures and conversion, time,
area and perimeter, volume, fractions of amounts, the mean. One routine every time: read, underline
the question, plan the steps, solve 1 step at a time, check. Every multi-step problem has its own working grid.
Pictures are our own: bar models and labeled rectangles. Test formats practised: multiple choice, True / False with
"Explain". Year build yb71."""
from defs._yb71 import N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, calc, mc, choices, cq, cbars
from defs._yb54 import rect_lab
from lessons import lines

BM = lambda **k: dict({"k": "barmodel"}, **k)
GRID = {"k": "grid"}

WARM4 = [
    calc("8 × 7 =", "56", "Multiplication facts", "fluency"),
    Wm(wq("A cube is 2 cm by 2 cm by 2 cm. Find the volume.") + fr("{B} cm³"), "8", "A 2 by 2 by 2 cube. Volume?", "Volume", "last week"),   # off-grade audit 27 Nov: was a net (6.G.A.4)
    calc("250 ÷ 5 =", "50", "Division", "last month"),
    calc("3,600 + 2,750 =", "6,350", "Addition", "last term"),
]

L = dict(
    id="G5_Problem_solving_across_strands", warm_h=30, check_h=46,
    tools=["barmodel", "grid", "column", "clock"],
    grade="Grade 5",
    title="Problem solving across strands",
    ican="I can plan and solve problems with more than 1 step.",
    ccss="5.MD.A.1, 5.NBT.B.7, 5.NF.B.6",
    wrm="Custom end-of-year lesson · no WRM step",
    prereq=[
        calc("5.00 − 1.75 =", "3.25", "Subtract decimals", "check"),
        dict(q=wq("Complete.") + fr("1 kg = {B} g"), a="1,000", slide="1 kg = ___ g"),
        dict(q=wq("Find the perimeter.", rect_lab(5, 3, "cm")) + fr("{B} cm"), a="16", slide="Find the perimeter of a 5 cm by 3 cm rectangle."),
    ],
    intro=dict(
        vocab=[("multi-step", "a problem with more than 1 step"), ("plan", "decide the steps before you start"), ("check", "make sure the answer makes sense")],
        svg=cbars([[("QR 50", 50, "a")], [("QR 37.50", 37.5, "b"), ("?", 12.5, "c")]]),
        rule="Read the problem. Underline the question. Plan the steps. Solve 1 step at a time. Check your answer.",
        stem="First I find ___. Then I find ___. My answer is ___.",
    ),
    ido=[
        dict(prompt="Sara buys 3 books. Each book costs QR 12.50. She pays with QR 50. Find her change.", work=fr("QR {B}"),
             a="QR 12.50 (3 × 12.50 = 37.50; 50 − 37.50 = 12.50)", multistep=True,
             notes="Step 1: the cost, 3 × QR 12.50 = QR 37.50. Step 2: the change, QR 50 − QR 37.50 = QR 12.50. A bar model shows both steps."),
        dict(wide=True, prompt="A garden is 8 m long and 5 m wide. Find the area and the perimeter.", svg=rect_lab(8, 5, "m"),
             work=frs("Area = {B} m²", "Perimeter = {B} m"), a="40 m²; 26 m",
             notes="Area: 8 × 5 = 40 square meters. Perimeter: 8 + 5 + 8 + 5 = 26 meters. 2 different questions about 1 garden."),
        dict(prompt="A pitcher holds 2 liters. A cup holds 250 ml. How many cups can be filled?", work=fr("{B} cups"),
             a="8 (2 liters = 2,000 ml; 2,000 ÷ 250 = 8)", multistep=True,
             notes="Step 1: change liters to ml: 2,000 ml. Step 2: 2,000 ÷ 250 = 8. Same unit first."),
    ],
    wedo=[
        dict(prompt="A class has 30 students. 2/5 walk to school. How many do not walk?", work=fr("{B} students"),
             a="18 (1/5 of 30 = 6; 2/5 = 12 walk; 30 − 12 = 18)", multistep=True),
        dict(prompt="A bus leaves at 8:45. The trip takes 1 hour 25 minutes. When does the bus arrive?", work=fr("{B}"),
             a="10:10 (8:45 + 1 hour = 9:45; + 25 minutes = 10:10)", multistep=True),
        dict(prompt="A box is 5 cm long, 4 cm wide and 3 cm tall. Circle its volume.", work=mc(["12 cm³", "60 cm³", "47 cm³", "20 cm³"]), a="b) 60 cm³"),
        dict(prompt="Rashid says: “Half of 30 is more than 2/5 of 30.” Circle True or False. Explain.", work=TF + lines(1),
             a="True. Half of 30 is 15. 2/5 of 30 is 12. 15 > 12."),
    ],
    youdo=[
        dict(stars=1, prompt="Ali has QR 20. He buys a pen for QR 4.75. How much is left?", work=fr("QR {B}"), a="QR 15.25"),
        dict(stars=1, prompt="A rope is 3 m long. It is cut into 6 equal pieces. How long is each piece in cm?", work=fr("{B} cm"),
             a="50 cm (3 m = 300 cm; 300 ÷ 6 = 50)", multistep=True),
        dict(stars=1, prompt="Find the mean of 6, 8 and 10.", work=fr("The mean is {B}."), a="8 (24 ÷ 3)"),
        dict(stars=2, prompt="4 friends share QR 50 equally. How much does each friend get?", work=fr("QR {B}"), a="QR 12.50"),
        dict(stars=2, prompt="A rectangle has an area of 48 cm². It is 8 cm long. Find its perimeter.", work=fr("{B} cm"),
             a="28 cm (width 48 ÷ 8 = 6; 8 + 6 + 8 + 6 = 28)", multistep=True),
        dict(stars=2, prompt="A shop sells 125 juices each day. How many juices does it sell in 2 weeks?", work=fr("{B} juices"),
             a="1,750 (2 weeks = 14 days; 125 × 14 = 1,750)", multistep=True),
        dict(stars=3, prompt="A tank has 3.5 liters of water. 1.75 liters are used. Then 0.8 liters are added. How much water is in the tank now?",
             work=fr("{B} liters"), a="2.55 liters (3.5 − 1.75 = 1.75; 1.75 + 0.8 = 2.55)", multistep=True),
        dict(stars=3, prompt="A school has 240 students. 1/4 are in Grade 5. 1/3 of the Grade 5 students play football. How many play football?",
             work=fr("{B} students"), a="20 (1/4 of 240 = 60; 1/3 of 60 = 20)", multistep=True),
    ],
    exit=[
        dict(prompt="3 tickets cost QR 7.50 each. Find the total cost.", work=fr("QR {B}"), a="QR 22.50"),
        dict(prompt="A ribbon is 2 m long. 35 cm is cut off. How much is left in cm?", work=fr("{B} cm"), a="165 cm (200 − 35)", multistep=True),
    ],
)
L["student_intro"] = "In this lesson we will solve problems with more than 1 step. We plan the steps first."

L["guide_src"] = "Our custom guide (Guide D format) · 5.MD.A.1, 5.NBT.B.7, 5.NF.B.6"
L["guide_url"] = ""
L["guide"] = guide(
    one="A multi-step problem is solved by planning the steps and doing 1 at a time: “First I find ___. Then I find ___. My answer is ___.”",
    dnm="Underline the question before calculating. Change to the same unit first (2 liters = 2,000 ml). Check the answer makes sense.",
    model="A bar model for each problem: the whole and the parts, with the unknown as a ?. Steps numbered 1, 2 on the grid.",
    avoid="Grabbing the numbers and adding them. Mixing units (m and cm) in one calculation.",
    strands=["multiplication facts (fluency)", "volume (last week)", "division (last month)", "addition (last term)"],
    checks=["QR 5.00 − QR 1.75 = QR 3.25.", "1 kg = 1,000 g.", "Perimeter of 5 cm by 3 cm = 16 cm."],
    gate="if students cannot say what the question asks, stop: read it aloud together, underline the question, say it in your own words.",
    vocab=[("multi-step", "a problem with more than 1 step"), ("plan", "decide the steps before you start"), ("check", "make sure the answer makes sense")],
    words=["“What is the question asking?”", "“What do we need to find first?”", "“Are the units the same?”", "“Does the answer make sense? How do you know?”"],
    routine="Read. Underline the question. Draw a bar model. Write step 1 and step 2. Solve. Check with an estimate.",
    route=["Money: cost, then change.", "Area and perimeter of 1 shape.", "Change units, then divide.", "Fraction of an amount, then subtract.",
           "Time across the hour.", "2 fractions in 1 problem."],
    ido_watch=["<b>Does 50 − 12.50:</b> “That is 1 book. How many books?”", "<b>Does 2 ÷ 250:</b> “Are the units the same? Change liters to ml.”"],
    talk="Partner A reads and underlines the question. Partner B plans step 1 and step 2. Both solve, then check together.",
    wedo_watch=["<b>Answers 12 (the walkers):</b> “Read the question again: who do we want?”", "<b>Writes 9:70:</b> “60 minutes make 1 hour.”"],
    stuck="Draw the bar model with the student. Write “Step 1” and “Step 2” on the grid. Do step 1 together.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Every multi-step problem has a grid to plan on.",
    skip="Protect: plan 2 steps and solve money and measure problems. Leave the tank (★★★ 7) and the school problem (★★★ 8) until 2 steps are secure.",
    exits=["3 × QR 7.50 = QR 22.50.", "2 m = 200 cm; 200 − 35 = 165 cm."],
    show="Show “50 − 12.50 = 37.50” as an answer for Sara's change. “What did this student find? What is missing?” They found 1 book, not 3.",
    stems="“First I find ___.” “Then I find ___.” “My answer is ___ because ___.”",
    support="Bar model strips, squared paper, a clock, a meter stick, a place value header.",
)
finish_warm(L, WARM4, "Give a multiplication chart for box 1, 8 cubes for box 2, 5 equal groups of counters for box 3 and place value counters for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: multi-step, plan and check.",
                      point="The bar model shows QR 50: one part is the cost of 3 books (QR 37.50), the other part is the change. We need the cost first, so this is 2 steps.",
                      ell="Act it out with play money: pay QR 50, take back the change. Echo: “First I find the cost. Then I find the change.”",
                      student="“First I find ___. Then I find ___.” Choral, partner, alone.",
                      tier2="Give a 2-row plan: “Step 1: ___. Step 2: ___.” Fill step 1 together.",
                      watch="Students who use 1 operation with all the numbers. Response: “What do we need to know first?”")

attach(L, {
    "prereq": [
        N("In this problem we subtract money.", "QR 5.00 − QR 1.75: count up from 1.75 to 2.00 (0.25), then to 5.00 (3.00): 3.25.",
          ["Count up to QR 2: 0.25.", "Count up to QR 5: 3.00.", "0.25 + 3.00 = 3.25."], "Frame: “I count up from QR 1.75.”", "Number line from 1.75 to 5.",
          "Writing 4.35. Response: “Line up the decimal points.”", tools=[{"k": "column", "op": "-", "a": "5.00", "b": "1.75"}]),
        N("In this problem we recall a conversion.", "Kilo means 1,000: 1 kg = 1,000 g.", ["Say “kilo means 1,000”.", "Write 1,000."], "Frame: “1 kg = 1,000 g.”",
          "Show a 1 kg bag.", "Writing 100. Response: “Kilo means 1,000.”", tools=[{"k": "convert", "pair": "kg-g"}]),
        N("In this problem we find a perimeter.", "Perimeter is the distance around: 5 + 3 + 5 + 3 = 16 cm.", ["Add all 4 sides.", "5 + 3 + 5 + 3 = 16."],
          "Frame: “The perimeter is 16 cm.”", "Trace around the rectangle with a finger.", "Writing 15 (5 × 3, the area). Response: “Perimeter is around, not inside.”", tools=[{"k": "grid", "cols": 7, "rows": 5}]),
    ],
    "ido": [
        N("In this problem we find change.", "2 steps: the cost of 3 books (3 × 12.50 = 37.50), then the change (50 − 37.50 = 12.50).",
          ["Underline the question.", "Step 1: 3 × 12.50 = 37.50.", "Step 2: 50 − 37.50 = 12.50."], "Frame: “First I find the cost. Then the change.”",
          "Bar model: QR 50 whole, 37.50 part, ? part.", "Writing 37.50 (stopped at step 1). Response: “Read the question again.”",
          say="“What do we need to find first?”", tools=[BM(mode="partwhole", whole=50, parts=[37.5, "?"])]),
        N("In this problem we find area and perimeter.", "Area is the space inside: 8 × 5 = 40 m². Perimeter is around: 8 + 5 + 8 + 5 = 26 m.",
          ["Area = length × width.", "Perimeter = all 4 sides.", "Write the units."], "Frame: “Area is inside. Perimeter is around.”",
          "Shade the inside, trace the outside.", "Mixing them up. Response: “Is it inside (area) or around (perimeter)?”", tools=[GRID]),
        N("In this problem we change units.", "Make the units the same: 2 liters = 2,000 ml. Then 2,000 ÷ 250 = 8 cups.",
          ["2 liters = 2,000 ml.", "2,000 ÷ 250 = 8.", "Check: 8 × 250 = 2,000."], "Frame: “First I change liters to ml.”", "Pitcher picture: 250 ml marks.",
          "Writing 0.008. Response: “Are the units the same?”", tools=[{"k": "jug", "value": 2000, "max": 2000, "step": 250}]),
    ],
    "wedo": [
        N("In this problem we use a fraction.", "1/5 of 30 is 6, so 2/5 is 12 walk. Not walking: 30 − 12 = 18.", ["30 ÷ 5 = 6.", "2 × 6 = 12 walk.", "30 − 12 = 18."],
          "Frame: “12 walk, so 18 do not walk.”", "Bar of 30 in 5 parts of 6.", "Writing 12. Response: “Who does the question ask about?”",
          tools=[BM(mode="equal", groups=5, each=6, total=30)]),
        N("In this problem we add time.", "8:45 + 1 hour = 9:45. 9:45 + 15 minutes = 10:00, + 10 more = 10:10.", ["Add the hour: 9:45.", "Add 15 minutes: 10:00.", "Add 10 more: 10:10."],
          "Frame: “I add the hour, then the minutes.”", "Time line: 8:45, 9:45, 10:00, 10:10.", "Writing 9:70. Response: “60 minutes make 1 hour.”",
          tools=[{"k": "clock", "time": "8:45", "to": "10:10"}]),
        N("In this problem we find a volume.", "Volume = length × width × height: 5 × 4 × 3 = 60 cm³.", ["5 × 4 = 20.", "20 × 3 = 60.", "Circle b)."],
          "Frame: “5 × 4 × 3 = 60.”", "Build 1 layer of 20 cubes; 3 layers.", "Circling 12 (5 + 4 + 3). Response: “Volume: multiply the 3 lengths.”",
          tools=[{"k": "volume", "l": 5, "w": 4, "h": 3}]),
        N("In this problem we check Rashid.", "Half of 30 = 15. 1/5 of 30 = 6, so 2/5 of 30 = 12. 15 > 12, so Rashid is right.", ["Half of 30 = 15.", "1/5 of 30 = 6, so 2/5 = 12.", "Circle True."],
          "Frame: “15 is more than 12.”", "Bar of 30 in 5 parts of 6.", "Circling False. Response: “Find both numbers.”", tools=[BM(mode="equal", groups=5, each=6, total=30)]),
    ],
    "youdo": [
        N("In this problem we find what is left.", "QR 20 − QR 4.75 = QR 15.25.", ["Write 20.00.", "Subtract 4.75.", "15.25."], "Frame: “QR 15.25 is left.”",
          "Count up from 4.75 to 20.", "Writing 16.35. Response: “Write 20 as 20.00. Line up the points.”", tell="“Write QR 20 as 20.00.”",
          tools=[{"k": "column", "op": "-", "a": "20.00", "b": "4.75"}]),
        N("In this problem we change units, then divide.", "3 m = 300 cm. 300 ÷ 6 = 50 cm.", ["3 m = 300 cm.", "300 ÷ 6 = 50."], "Frame: “First I change m to cm.”",
          "Meter stick: 100 cm.", "Writing 0.5. Response: “The answer must be in cm.”", tell="“Look at the unit in the question.”", tools=[{"k": "convert", "pair": "m-cm"}]),
        N("In this problem we find the mean.", "Add: 6 + 8 + 10 = 24. Share equally: 24 ÷ 3 = 8.", ["Add the numbers: 24.", "Divide by 3: 8."], "Frame: “The mean is 8.”",
          "Towers of 6, 8 and 10 cubes; level them.", "Writing 24. Response: “Now share it into 3.”", tell="“Add, then divide by how many.”", tools=[{"k": "barchart", "cats": ["A", "B", "C"], "vals": [6, 8, 10], "step": 2, "max": 12}]),
        N("In this problem we share money.", "QR 50 ÷ 4 = QR 12.50.", ["50 ÷ 4 = 12 r 2.", "QR 2 = 200 dirhams. 200 ÷ 4 = 50 dirhams.", "QR 12 and 50 dirhams: QR 12.50."],
          "Frame: “Each friend gets QR 12.50.”", "Play money notes and coins to share.", "Writing 12 r 2. Response: “Share the QR 2 too.”", tell="“Share every riyal.”",
          tools=[{"k": "coins", "bills": [10, 10, 10, 10, 10]}]),
        N("In this problem we find a side, then the perimeter.", "Width = 48 ÷ 8 = 6 cm. Perimeter = 8 + 6 + 8 + 6 = 28 cm.", ["48 ÷ 8 = 6.", "8 + 6 + 8 + 6 = 28."],
          "Frame: “First I find the width.”", "Sketch the rectangle on the grid and label it.", "Writing 48 or 56. Response: “Find the width first.”",
          tell="“Sketch it. Label the sides.”", tools=[GRID]),
        N("In this problem we use days.", "2 weeks = 14 days. 125 × 14 = 1,750.", ["2 × 7 = 14 days.", "125 × 14 = 1,750."], "Frame: “2 weeks is 14 days.”",
          "Calendar: count 14 days.", "Writing 250 (125 × 2). Response: “2 weeks or 2 days?”", tell="“How many days in 2 weeks?”",
          tools=[{"k": "column", "op": "x", "a": 125, "b": 14}]),
        N("In this problem we take away, then add.", "3.5 − 1.75 = 1.75. 1.75 + 0.8 = 2.55 liters.", ["3.50 − 1.75 = 1.75.", "1.75 + 0.80 = 2.55."],
          "Frame: “First used, then added.”", "Pitcher picture: mark each step.", "Writing 6.05 (added all). Response: “Used means take away.”",
          tell="“Used: subtract. Added: add.”", reveals="Keeps track of 2 changes.", tools=[{"k": "column", "op": "-", "a": "3.50", "b": "1.75"}]),
        N("In this problem we use 2 fractions.", "1/4 of 240 = 60 in Grade 5. 1/3 of 60 = 20 play football.", ["240 ÷ 4 = 60.", "60 ÷ 3 = 20."],
          "Frame: “First 1/4 of 240. Then 1/3 of that.”", "Bar of 240 in 4; split one part in 3.", "Writing 80 (1/3 of 240). Response: “1/3 of the Grade 5 students.”",
          tell="“Find Grade 5 first.”", reveals="Chains 2 fractions of amounts.", tools=[BM(mode="share", total=240, groups=4, each=60)]),
    ],
    "exit": [
        N("In this problem we multiply money.", "3 × QR 7.50 = QR 22.50.", ["3 × 7 = 21.", "3 × 0.50 = 1.50."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 21.50. Note it.", reveals="Multiplies money."),
        N("In this problem we change units, then subtract.", "2 m = 200 cm. 200 − 35 = 165.", ["2 m = 200 cm.", "200 − 35 = 165."], "Read the question aloud.",
          "Read aloud.", "Writing 33 (35 − 2). Note it.", reveals="Same unit first."),
    ],
})

L["prereq"] = [L["prereq"][i] for i in (1, 0, 2)]   # the wide check box prints first: make it Check A

# ---------- 26 Nov: Visual / concrete support card on every problem + warm-up guides (QA qw6 part 4)
from lessons import _gd as _gd26
def _S(c, v, s, t, i=None):
    return dict(concrete=c, visual=v, say=s, tools=t, **({"ideas": i} if i else {}))
COINS = lambda **k: dict({"k": "coins"}, **k)
_SUP = {
    "prereq": [
        _S(["Show a 1 kg bag of rice and a 1 g paper clip.", "1,000 paper clips weigh about 1 kg."], ["Draw a bar: 1 kg = 1,000 g."], "“Kilo means 1,000.”", [{"k": "convert", "pair": "kg-g", "rows": [1, 2]}]),
        _S(["Lay out QR 5 in notes.", "Take away QR 1 and 75 dirhams: exchange QR 1 for 100 dirhams.", "Count what is left: QR 3.25."], ["Number line: count on from 1.75 to 2.00 (0.25), then to 5.00 (3.00)."],
           "“Count on to find the difference.”", [COINS(bills=[1, 1, 1, 1, 1]), {"k": "numberline", "from": 1.5, "to": 5, "step": 0.25, "labels": "ends", "marks": [1.75, 2, 5]}]),
        _S(["Lay string around a 5 by 3 tile rectangle.", "Count the sides: 5 + 3 + 5 + 3 = 16."], ["Trace around the rectangle. Write each side and add."], "“Perimeter: the distance around.”", [{"k": "grid", "cols": 7, "rows": 5}]),
    ],
    "ido": [
        _S(["Act it out: pay QR 50 with play notes.", "3 books of QR 12.50: QR 37.50. Take back the change: QR 12.50."], ["Bar model: QR 50 whole, 37.50 for books, ? change."],
           "“First the cost, then the change.”", [BM(mode="partwhole", whole=50, parts=[37.5, "?"], answer=12.5), COINS(bills=[10, 10, 10, 10, 10])]),
        _S(["Build 8 by 5 with square tiles: 40 tiles inside.", "Lay string around: 8 + 5 + 8 + 5 = 26."], ["Draw the rectangle on squared paper.", "Shade inside (area), trace around (perimeter)."],
           "“Inside is area. Around is perimeter.”", [{"k": "array", "rows": 5, "cols": 8, "showTotal": True}, {"k": "grid", "cols": 10, "rows": 7}]),
        _S(["Pour 2 liters of water into 250 ml cups.", "Count the cups: 8."], ["Bar of 2,000 ml split into parts of 250: 8 parts."], "“Same unit first: 2 liters = 2,000 ml.”",
           [{"k": "jug", "value": 2000, "max": 2000, "step": 250, "unit": "ml"}, BM(mode="group", total=2000, each=250, groups=8)]),
    ],
    "wedo": [
        _S(["Take 30 counters. Make 5 equal groups of 6.", "2 groups walk: 12. The other 3 groups do not: 18."], ["Bar of 30 in 5 parts. Shade 2 parts: 12 walk.", "3 parts left: 18."],
           "“Who does the question ask about?”", [BM(mode="equal", groups=5, each=6, total=30)]),
        _S(["Set a clock to 8:45. Move the hands 1 hour: 9:45.", "Move 15 minutes to 10:00, then 10 more: 10:10."], ["Time line: 8:45, 9:45, 10:00, 10:10."], "“Add the hour, then the minutes.”",
           [{"k": "clock", "time": "8:45", "to": "10:10"}]),
        _S(["Build 1 layer of 5 by 4 cubes: 20.", "Stack 3 layers: 60 cubes."], ["Draw the box. 5 × 4 = 20 in a layer, × 3 layers."], "“Count a layer, then the layers.”", [{"k": "volume", "l": 5, "w": 4, "h": 3, "layers": True}]),
        _S(["Take 30 counters. Split them in half: 15.", "Make 5 equal groups of 6. 2 groups: 12."], ["Bar of 30 in 2 halves; a second bar of 30 in 5 parts of 6.", "Shade 1 half and 2 fifths. Compare 15 and 12."], "“Find both numbers, then compare.”",
           [BM(mode="equal", groups=5, each=6, total=30)]),
    ],
    "youdo": [
        _S(["Lay out QR 20. Take away QR 4.75 (exchange QR 1 for 100 dirhams).", "Count what is left: QR 15.25."], ["Number line: 4.75 to 5 (0.25), 5 to 20 (15)."], "“Count on to find what is left.”",
           [COINS(bills=[10, 10]), {"k": "numberline", "from": 4, "to": 20, "step": 1, "labels": "ends", "marks": [4.75, 5, 20]}]),
        _S(["Lay 3 meter sticks: 300 cm.", "Cut a 300 cm string into 6 equal pieces: 50 cm."], ["Bar of 300 cm in 6 equal parts: 50 each."], "“Same unit first, then share.”",
           [{"k": "convert", "pair": "m-cm", "rows": [1, 3]}, BM(mode="share", total=300, groups=6, each=50)]),
        _S(["Build towers of 6, 8 and 10 cubes.", "Move cubes to make them level: 8 each."], ["Add: 24. Share into 3: 8."], "“The mean levels the towers.”", [{"k": "barchart", "cats": ["A", "B", "C"], "vals": [6, 8, 10], "step": 2, "max": 12}]),
        _S(["Share QR 50 in notes into 4 groups: QR 12 each, QR 2 left.", "Change QR 2 into dirham coins: 50 dirhams each."], ["Bar of QR 50 in 4 parts: QR 12.50 each."], "“Share every riyal.”",
           [COINS(bills=[10, 10, 10, 10, 10]), BM(mode="share", total=50, groups=4, each=12.5)]),
        _S(["Make 48 tiles in rows of 8: 6 rows.", "Lay string around: 8 + 6 + 8 + 6 = 28."], ["Sketch the rectangle. Label 8 cm and 6 cm. Add the sides."], "“Find the width first.”",
           [{"k": "array", "rows": 6, "cols": 8, "showTotal": True}]),
        _S(["Count 14 days on a calendar (2 weeks).", "Make 14 groups of 125 with place value counters: 1,750."], ["Area model: 100, 20, 5 across, 10 and 4 down."], "“2 weeks is 14 days.”",
           [{"k": "calendar", "month": "March", "from": 1, "to": 15}, {"k": "column", "op": "x", "a": 125, "b": 14}]),
        _S(["Fill a pitcher to 3.5 liters. Pour out 1.75: 1.75 left.", "Add 0.8: 2.55."], ["Draw the pitcher level after each step."], "“Used: take away. Added: add.”", [{"k": "jug", "value": 3500, "max": 4000, "step": 500, "unit": "ml"}]),
        _S(["Take 240 counters in 4 equal groups: 60 in Grade 5.", "Split the 60 into 3 groups: 20."], ["Bar of 240 in 4 parts. Split 1 part in 3."], "“Find Grade 5 first.”",
           [BM(mode="share", total=240, groups=4, each=60), BM(mode="share", total=60, groups=3, each=20)]),
    ],
    "exit": [
        _S(["Lay out 3 sets of QR 7.50 in play money.", "Count the notes: QR 21. Count the coins: QR 1.50. Total QR 22.50."], ["Bar: 3 parts of 7.50."], "“3 groups of QR 7.50.”",
           [BM(mode="equal", groups=3, each=7.5, total=22.5)]),
        _S(["Lay 2 meter sticks: 200 cm.", "Cut off 35 cm. Measure what is left: 165 cm."], ["Bar of 200 cm with 35 cut off: ? left."], "“Same unit first.”",
           [BM(mode="partwhole", whole=200, parts=[35, "?"], answer=165)]),
    ],
}
for _k, _rows in _SUP.items():
    assert len(_rows) == len(L[_k]), (_k, len(_rows), len(L[_k]))
    for _p, _s in zip(L[_k], _rows):
        _p["guide"] = _p["guide"] + _gd26(support=_s)
L["warm4_guides"] = [
    _gd26(intro="In this box we multiply 8 by 7.", steps=["Think 8 × 5 = 40.", "8 × 2 = 16.", "40 + 16 = 56."], point="7 eights is 5 eights and 2 eights.",
          ell="Frame: “8 times 7 is ___.”", tier2="Multiplication chart, column 7.", watch="Writing 54 or 63. Response: “5 eights and 2 eights.”", tools=[{"k": "multchart", "col": 7, "hit": [8, 7]}],
          support=_S(["Make 7 rows of 8 counters.", "Split after 5 rows: 40 and 16."], ["Draw a 7 by 8 array split after 5 rows."], "“5 eights and 2 eights.”", [{"k": "array", "rows": 7, "cols": 8}])),
    _gd26(intro="In this box we find the volume of a 2 by 2 by 2 cube.", steps=["1 layer: 2 × 2 = 4 cubes.", "2 layers: 8 cubes.", "Write 8 cm³."], point="Volume counts the unit cubes: length × width × height.",
          ell="Frame: “The volume is ___ cubic centimeters.”", tier2="Build it with 8 cubes.", watch="Writing 6 (added 2 + 2 + 2). Response: “Count the cubes: multiply.”", tools=[{"k": "volume", "l": 2, "w": 2, "h": 2, "layers": True}],
          support=_S(["Build a 2 by 2 layer: 4 cubes.", "Add a second layer: 8."], ["Draw the cube. Count 1 layer, then double."], "“4 in a layer, 2 layers: 8.”", [{"k": "volume", "l": 2, "w": 2, "h": 2, "layers": True}])),
    _gd26(intro="In this box we divide 250 by 5.", steps=["25 tens ÷ 5 = 5 tens.", "50."], point="250 is 25 tens; 25 tens shared into 5 groups is 5 tens each.",
          ell="Frame: “250 divided by 5 is ___.”", tier2="Ten rods in 5 groups.", watch="Writing 5 or 500. Response: “25 tens shared into 5.”",
          tools=[{"k": "barmodel", "mode": "share", "total": 250, "groups": 5, "each": 50}],
          support=_S(["Make 250 with 25 ten rods.", "Share them into 5 groups: 5 rods = 50 each."], ["Bar of 250 in 5 parts: 50 each."], "“Share the tens.”",
                     [{"k": "equalgroups", "groups": 5, "each": 50, "total": 250}])),
    _gd26(intro="In this box we add 3,600 and 2,750.", steps=["Hundreds: 6 + 7 = 13: write 3, exchange 1 thousand.", "Thousands: 3 + 2 + 1 = 6.", "6,350."],
          point="10 hundreds make 1 thousand, so 13 hundreds is 1 thousand and 3 hundreds.", ell="Frame: “The total is ___.”", tier2="Place value counters.",
          watch="Writing 5,350 (lost the exchanged thousand). Response: “13 hundreds: exchange 10.”", tools=[{"k": "column", "op": "+", "a": "3,600", "b": "2,750"}],
          support=_S(["Make 3,600 and 2,750 with counters.", "Exchange 10 hundreds for 1 thousand.", "Count: 6,350."], ["Number line: 3,600 + 2,000 = 5,600, + 750 = 6,350."],
                     "“10 hundreds make 1 thousand.”", [{"k": "pvchart", "digits": "3,600", "cols": ["Th", "H", "T", "O"]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):
    _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# barmodel column coins grid convert pitcher (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "array", "rows": 7, "cols": 8}, {"k": "areamodel", "a": 7, "b": 8, "split": [[7], [5, 3]]}],
        [{"k": "volume", "l": 2, "w": 2, "h": 2, "layers": True}, {"k": "array", "rows": 2, "cols": 2, "showTotal": True}, {"k": "multchart", "col": 2, "hit": [2, 2]}],
        [{"k": "barmodel", "mode": "share", "total": 250, "groups": 5, "each": 50}, {"k": "equalgroups", "groups": 5, "each": 50, "total": 250}, {"k": "barbuilder", "story": "250 ÷ 5 =", "target": {"mode": "share", "total": 250, "groups": 5, "each": 50, "k": "barmodel"}}],
        [{"k": "column", "op": "+", "a": "3,600", "b": "2,750"}, {"k": "pvchart", "digits": "3,600", "cols": ["Th", "H", "T", "O"]}, {"k": "base10", "a": 3600, "b": 2750, "op": "+"}],
    ],
    "prereq": [
        [{"k": "convert", "pair": "kg-g"}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "g"}, "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}, {"k": "ratiotable", "rows": ["kg", "g"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]], "moves": True}],
        [{"k": "column", "op": "-", "a": "5.00", "b": "1.75"}, {"k": "coins", "bills": [1, 1, 1, 1, 1]}, {"k": "pvchart", "digits": "5.00", "cols": ["O", "t", "h"]}],
        [{"k": "grid", "cols": 7, "rows": 5}, {"k": "array", "rows": 5, "cols": 7, "showTotal": True}, {"k": "perimeter", "sides": [7, 5, 7, 5], "show": "both", "units": True}],
    ],
    "ido": [
        [{"k": "barbuilder", "story": "Sara buys 3 books. Each book costs QR 12.50. She pays with QR 50. Find her change.", "target": {"mode": "partwhole", "whole": 50, "parts": [37.5, "?"], "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": 50, "parts": [37.5, "?"]}, {"k": "coins", "bills": [10, 10, 10, 10, 10]}],
        [{"k": "grid"}, {"k": "array", "rows": 5, "cols": 8, "showTotal": True}, {"k": "multchart", "col": 8, "hit": [5, 8]}],
        [{"k": "barbuilder", "story": "A pitcher holds 2 liters. A cup holds 250 ml. How many cups can be filled?", "target": {"mode": "group", "total": 2000, "each": 250, "groups": 8, "k": "barmodel"}}, {"k": "barmodel", "mode": "group", "total": 2000, "each": 250, "groups": 8}, {"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}],
    ],
    "wedo": [
        [{"k": "barbuilder", "target": {"mode": "equal", "groups": 5, "each": 6, "total": 30, "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 6, "total": 30}, {"k": "equalgroups", "groups": 5, "each": 6, "total": 30}],
        [{"k": "clock", "time": "8:45", "to": "10:10"}, {"k": "timeline", "start": "8:45", "end": "10:10", "ticks": 5}],
        [{"k": "volume", "l": 5, "w": 4, "h": 3}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 5, "hit": [4, 5]}],
        [{"k": "barbuilder", "target": {"mode": "equal", "groups": 5, "each": 6, "total": 30, "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 6, "total": 30}, {"k": "equalgroups", "groups": 5, "each": 6, "total": 30}],
    ],
    "youdo": [
        [{"k": "column", "op": "-", "a": "20.00", "b": "4.75"}, {"k": "coins", "bills": [10, 10]}, {"k": "pvchart", "digits": "20.00", "cols": ["T", "O", "t", "h"]}],
        [{"k": "barbuilder", "story": "A rope is 3 m long. It is cut into 6 equal pieces. How long is each piece in cm?", "target": {"mode": "share", "total": 300, "groups": 6, "each": 50, "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": 300, "groups": 6, "each": 50}, {"k": "convert", "pair": "m-cm"}],
        [{"k": "barchart", "cats": ["A", "B", "C"], "vals": [6, 8, 10], "step": 2, "max": 12}, {"k": "datatable", "cols": ["A", "B", "C"], "rows": ["Number"], "data": [[6, 8, 10]]}, {"k": "cubes", "towers": [6, 8, 10]}],
        [{"k": "barbuilder", "story": "4 friends share QR 50 equally. How much does each friend get?", "target": {"mode": "share", "total": 50, "groups": 4, "each": 12.5, "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": 50, "groups": 4, "each": 12.5}, {"k": "coins", "bills": [10, 10, 10, 10, 10]}],
        [{"k": "grid"}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "multchart", "col": 8, "hit": [6, 8]}],
        [{"k": "column", "op": "x", "a": 125, "b": 14}, {"k": "calendar", "month": "March", "from": 1, "to": 15}, {"k": "pvchart", "digits": "125", "cols": ["H", "T", "O"]}],
        [{"k": "column", "op": "-", "a": "3.50", "b": "1.75"}, {"k": "jug", "value": 3500, "max": 4000, "step": 500, "unit": "ml"}, {"k": "pvchart", "digits": "3.50", "cols": ["O", "t", "h"]}],
        [{"k": "barbuilder", "target": {"mode": "share", "total": 240, "groups": 4, "each": 60, "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": 240, "groups": 4, "each": 60}, {"k": "fractionofset", "total": 240, "num": 1, "den": 4}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 7.5, "total": 22.5}, {"k": "barbuilder", "story": "3 tickets cost QR 7.50 each. Find the total cost.", "target": {"mode": "equal", "groups": 3, "each": 7.5, "total": 22.5, "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 200, "parts": [35, "?"], "answer": 165}, {"k": "barbuilder", "story": "A ribbon is 2 m long. 35 cm is cut off. How much is left in cm?", "target": {"mode": "partwhole", "whole": 200, "parts": [35, "?"], "answer": 165, "k": "barmodel"}}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 56, "rows": 8}, {"k": "array", "rows": 7, "cols": 8}),
        ({"k": "volume", "l": 2, "w": 2, "h": 2, "layers": True}, {"k": "array", "rows": 2, "cols": 2, "showTotal": True}),
        ({"k": "pvchart", "digits": "250", "cols": ["H", "T", "O"]}, {"k": "barmodel", "mode": "share", "total": 250, "groups": 5, "each": 50}),
        ({"k": "pvchart", "digits": "3,600", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "open": True, "from": 3600, "to": 6350, "jumps": [[3600, 6350, "+2,750"]]}),
    ],
    "prereq": [
        ({"k": "convert", "pair": "kg-g", "rows": [1, 2]}, {"k": "convert", "pair": "kg-g"}),
        ({"k": "coins", "bills": [1, 1, 1, 1, 1]}, {"k": "numberline", "from": 1.5, "to": 5, "step": 0.25, "labels": "ends", "marks": [1.75, 2, 5]}),
        ({"k": "areatiles", "cols": 7, "rows": 5}, {"k": "grid", "cols": 7, "rows": 5}),
    ],
    "ido": [
        ({"k": "coins", "bills": [10, 10, 10, 10, 10]}, {"k": "barmodel", "mode": "partwhole", "whole": 50, "parts": [37.5, "?"], "answer": 12.5}),
        ({"k": "areatiles", "cols": 8, "rows": 5}, {"k": "array", "rows": 5, "cols": 8, "showTotal": True}),
        ({"k": "jug", "value": 2000, "max": 2000, "step": 250, "unit": "ml"}, {"k": "barmodel", "mode": "group", "total": 2000, "each": 250, "groups": 8}),
    ],
    "wedo": [
        ({"k": "equalgroups", "groups": 5, "each": 6, "total": 30}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 6, "total": 30}),
        ({"k": "clock", "time": "8:45", "to": "10:10"}, {"k": "timeline", "start": "8:45", "end": "10:10", "ticks": 5}),
        ({"k": "volume", "l": 5, "w": 4, "h": 3, "layers": True}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}),
        ({"k": "equalgroups", "groups": 5, "each": 6, "total": 30}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 6, "total": 30}),
    ],
    "youdo": [
        ({"k": "coins", "bills": [10, 10]}, {"k": "numberline", "from": 4, "to": 20, "step": 1, "labels": "ends", "marks": [4.75, 5, 20]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 3]}, {"k": "barmodel", "mode": "share", "total": 300, "groups": 6, "each": 50}),
        ({"k": "cubes", "towers": [6, 8, 10]}, {"k": "barchart", "cats": ["A", "B", "C"], "vals": [6, 8, 10], "step": 2, "max": 12}),
        ({"k": "coins", "bills": [10, 10, 10, 10, 10]}, {"k": "barmodel", "mode": "share", "total": 50, "groups": 4, "each": 12.5}),
        ({"k": "areatiles", "cols": 8, "rows": 6}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}),
        ({"k": "pvchart", "digits": "125", "cols": ["H", "T", "O"]}, {"k": "areamodel", "a": 125, "b": 14, "split": "place"}),
        ({"k": "jug", "value": 3500, "max": 4000, "step": 500, "unit": "ml"}, {"k": "column", "op": "-", "a": "3.50", "b": "1.75"}),
        ({"k": "fractionofset", "total": 240, "num": 1, "den": 4}, {"k": "barmodel", "mode": "share", "total": 240, "groups": 4, "each": 60}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "equal", "groups": 3, "each": 7.5, "total": 22.5}, {"k": "barbuilder", "story": "3 tickets cost QR 7.50 each. Find the total cost.", "target": {"mode": "equal", "groups": 3, "each": 7.5, "total": 22.5, "k": "barmodel"}}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 200, "parts": [35, "?"], "answer": 165}, {"k": "barbuilder", "story": "A ribbon is 2 m long. 35 cm is cut off. How much is left in cm?", "target": {"mode": "partwhole", "whole": 200, "parts": [35, "?"], "answer": 165, "k": "barmodel"}}),
    ],
})
