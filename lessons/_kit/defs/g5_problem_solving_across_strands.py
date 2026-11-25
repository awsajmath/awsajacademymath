"""Grade 5 · Problem solving across strands. End-of-year review (G5 W38), custom lesson (no WRM step), CCSS 5.OA.A.1.
Multi-step word problems that mix the year's strands: money (Qatari riyals, QR 12.50), measures and conversion, time,
area and perimeter, volume, fractions and percentages of amounts, the mean. One routine every time: read, underline
the question, plan the steps, solve 1 step at a time, check. Every multi-step problem has its own working grid.
Pictures are our own: bar models and labeled rectangles. Test formats practised: multiple choice, True / False with
"Explain". Year build yb71."""
from defs._yb71 import N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, calc, mc, choices, cq, cbars
from defs._yb54 import rect_lab

BM = lambda **k: dict({"k": "barmodel"}, **k)
GRID = {"k": "grid"}

WARM4 = [
    calc("8 × 7 =", "56", "Multiplication facts", "fluency"),
    Wm(wq("A net has 6 squares. Circle the 3D shape.") + choices(["cube", "cuboid", "pyramid"]), "cube", "A net has 6 squares. Which 3D shape?", "Nets", "last week"),
    calc("20% of 50 =", "10", "Percentages", "last month"),
    calc("3.6 + 2.75 =", "6.35", "Add decimals", "last term"),
]

L = dict(
    id="G5_Problem_solving_across_strands", warm_h=30, check_h=46,
    tools=["barmodel", "grid", "column", "clock"],
    grade="Grade 5",
    title="Problem solving across strands",
    ican="I can plan and solve problems with more than 1 step.",
    ccss="5.OA.A.1",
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
        dict(prompt="A jug holds 2 liters. A cup holds 250 ml. How many cups can be filled?", work=fr("{B} cups"),
             a="8 (2 liters = 2,000 ml; 2,000 ÷ 250 = 8)", multistep=True,
             notes="Step 1: change liters to ml: 2,000 ml. Step 2: 2,000 ÷ 250 = 8. Same unit first."),
    ],
    wedo=[
        dict(prompt="A class has 30 students. 2/5 walk to school. How many do not walk?", work=fr("{B} students"),
             a="18 (1/5 of 30 = 6; 2/5 = 12 walk; 30 − 12 = 18)", multistep=True),
        dict(prompt="A bus leaves at 8:45. The trip takes 1 hour 25 minutes. When does the bus arrive?", work=fr("{B}"),
             a="10:10 (8:45 + 1 hour = 9:45; + 25 minutes = 10:10)", multistep=True),
        dict(prompt="A box is 5 cm long, 4 cm wide and 3 cm tall. Circle its volume.", work=mc(["12 cm³", "60 cm³", "47 cm³", "20 cm³"]), a="b) 60 cm³"),
        dict(prompt="Tiny says: “Half of 30 is more than 40% of 30.” Circle True or False. Explain.", work=TF,
             a="True. Half of 30 is 15. 40% of 30 is 12. 15 > 12."),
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
        dict(stars=3, prompt="A school has 240 students. 25% are in Grade 5. 1/3 of the Grade 5 students play football. How many play football?",
             work=fr("{B} students"), a="20 (25% of 240 = 60; 1/3 of 60 = 20)", multistep=True),
    ],
    exit=[
        dict(prompt="3 tickets cost QR 7.50 each. Find the total cost.", work=fr("QR {B}"), a="QR 22.50"),
        dict(prompt="A ribbon is 2 m long. 35 cm is cut off. How much is left in cm?", work=fr("{B} cm"), a="165 cm (200 − 35)", multistep=True),
    ],
)
L["student_intro"] = "In this lesson we will solve problems with more than 1 step. We plan the steps first."

L["guide_src"] = "Awsaj custom guide (Guide D format) · 5.OA.A.1"
L["guide_url"] = ""
L["guide"] = guide(
    one="A multi-step problem is solved by planning the steps and doing 1 at a time: “First I find ___. Then I find ___. My answer is ___.”",
    dnm="Underline the question before calculating. Change to the same unit first (2 liters = 2,000 ml). Check the answer makes sense.",
    model="A bar model for each problem: the whole and the parts, with the unknown as a ?. Steps numbered 1, 2 on the grid.",
    avoid="Grabbing the numbers and adding them. Mixing units (m and cm) in one calculation.",
    strands=["multiplication facts (fluency)", "nets (last week)", "percentages (last month)", "add decimals (last term)"],
    checks=["QR 5.00 − QR 1.75 = QR 3.25.", "1 kg = 1,000 g.", "Perimeter of 5 cm by 3 cm = 16 cm."],
    gate="if students cannot say what the question asks, stop: read it aloud together, underline the question, say it in your own words.",
    vocab=[("multi-step", "a problem with more than 1 step"), ("plan", "decide the steps before you start"), ("check", "make sure the answer makes sense")],
    words=["“What is the question asking?”", "“What do we need to find first?”", "“Are the units the same?”", "“Does the answer make sense? How do you know?”"],
    routine="Read. Underline the question. Draw a bar model. Write step 1 and step 2. Solve. Check with an estimate.",
    route=["Money: cost, then change.", "Area and perimeter of 1 shape.", "Change units, then divide.", "Fraction of an amount, then subtract.",
           "Time across the hour.", "Percent and fraction in 1 problem."],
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
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a cube net for box 2, a bar of 10 parts for box 3 and a place value header for box 4.")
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
          "Frame: “The perimeter is 16 cm.”", "Trace round the rectangle with a finger.", "Writing 15 (5 × 3, the area). Response: “Perimeter is around, not inside.”"),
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
          ["2 liters = 2,000 ml.", "2,000 ÷ 250 = 8.", "Check: 8 × 250 = 2,000."], "Frame: “First I change liters to ml.”", "Jug picture: 250 ml marks.",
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
        N("In this problem we check Tiny.", "Half is 50%. 50% of 30 = 15 and 40% of 30 = 12. 15 > 12, so Tiny is right.", ["Half of 30 = 15.", "10% = 3, so 40% = 12.", "Circle True."],
          "Frame: “50% is more than 40%.”", "Bar of 30 in 10 parts of 3.", "Circling False. Response: “Find both numbers.”"),
    ],
    "youdo": [
        N("In this problem we find what is left.", "QR 20 − QR 4.75 = QR 15.25.", ["Write 20.00.", "Subtract 4.75.", "15.25."], "Frame: “QR 15.25 is left.”",
          "Count up from 4.75 to 20.", "Writing 16.35. Response: “Write 20 as 20.00. Line up the points.”", tell="“Write QR 20 as 20.00.”",
          tools=[{"k": "column", "op": "-", "a": "20.00", "b": "4.75"}]),
        N("In this problem we change units, then divide.", "3 m = 300 cm. 300 ÷ 6 = 50 cm.", ["3 m = 300 cm.", "300 ÷ 6 = 50."], "Frame: “First I change m to cm.”",
          "Meter stick: 100 cm.", "Writing 0.5. Response: “The answer must be in cm.”", tell="“Look at the unit in the question.”", tools=[{"k": "convert", "pair": "m-cm"}]),
        N("In this problem we find the mean.", "Add: 6 + 8 + 10 = 24. Share equally: 24 ÷ 3 = 8.", ["Add the numbers: 24.", "Divide by 3: 8."], "Frame: “The mean is 8.”",
          "Towers of 6, 8 and 10 cubes; level them.", "Writing 24. Response: “Now share it into 3.”", tell="“Add, then divide by how many.”"),
        N("In this problem we share money.", "QR 50 ÷ 4 = QR 12.50.", ["50 ÷ 4 = 12 r 2.", "QR 2 = 200 dirhams ÷ 4 = 50 dirhams.", "QR 12.50."],
          "Frame: “Each friend gets QR 12.50.”", "Play money notes and coins to share.", "Writing 12 r 2. Response: “Share the QR 2 too.”", tell="“Share every riyal.”",
          tools=[{"k": "coins", "bills": [10, 10, 10, 10, 10]}]),
        N("In this problem we find a side, then the perimeter.", "Width = 48 ÷ 8 = 6 cm. Perimeter = 8 + 6 + 8 + 6 = 28 cm.", ["48 ÷ 8 = 6.", "8 + 6 + 8 + 6 = 28."],
          "Frame: “First I find the width.”", "Sketch the rectangle on the grid and label it.", "Writing 48 or 56. Response: “Find the width first.”",
          tell="“Sketch it. Label the sides.”", tools=[GRID]),
        N("In this problem we use days.", "2 weeks = 14 days. 125 × 14 = 1,750.", ["2 × 7 = 14 days.", "125 × 14 = 1,750."], "Frame: “2 weeks is 14 days.”",
          "Calendar: count 14 days.", "Writing 250 (125 × 2). Response: “2 weeks or 2 days?”", tell="“How many days in 2 weeks?”",
          tools=[{"k": "column", "op": "x", "a": 125, "b": 14}]),
        N("In this problem we take away, then add.", "3.5 − 1.75 = 1.75. 1.75 + 0.8 = 2.55 liters.", ["3.50 − 1.75 = 1.75.", "1.75 + 0.80 = 2.55."],
          "Frame: “First used, then added.”", "Jug picture: mark each step.", "Writing 6.05 (added all). Response: “Used means take away.”",
          tell="“Used: subtract. Added: add.”", reveals="Keeps track of 2 changes."),
        N("In this problem we use a percent and a fraction.", "25% of 240 = 60 in Grade 5. 1/3 of 60 = 20 play football.", ["240 ÷ 4 = 60.", "60 ÷ 3 = 20."],
          "Frame: “First 25% of 240. Then 1/3 of that.”", "Bar of 240 in 4; split one part in 3.", "Writing 80 (1/3 of 240). Response: “1/3 of the Grade 5 students.”",
          tell="“Find Grade 5 first.”", reveals="Chains a percent and a fraction."),
    ],
    "exit": [
        N("In this problem we multiply money.", "3 × QR 7.50 = QR 22.50.", ["3 × 7 = 21.", "3 × 0.50 = 1.50."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 21.50. Note it.", reveals="Multiplies money."),
        N("In this problem we change units, then subtract.", "2 m = 200 cm. 200 − 35 = 165.", ["2 m = 200 cm.", "200 − 35 = 165."], "Read the question aloud.",
          "Read aloud.", "Writing 33 (35 − 2). Note it.", reveals="Same unit first."),
    ],
})
