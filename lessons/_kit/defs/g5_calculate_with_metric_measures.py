"""G5 · Calculate with metric measures.
Sources: WRM Y6 Autumn Block 5 (Converting units) Step 3 teaching slides, worksheet, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). To calculate with measures, put every measure in the same unit first (usually the
smaller one), draw the problem (a bar model), choose the operation from the picture, calculate, then give the answer
in the unit the question asks for. A fraction of a unit is a friendlier number first (1 fourth of a liter = 250 mL).
Word problems are multi-step, so each has grid paper beside it (multistep=True). US spelling (meter, liter). Test
formats: multiple choice, True / False, "Explain why". Year build yb45 (24 Nov)."""
from defs._yb45 import (N, attach, finish_warm, guide, gd, fr, frs, big, calc, Wm, vis, sf, lines, yes_no, mc, tf_rows,
                        choices, big_boxes, finish, mbar, MS)

CV = lambda pair, rows=None: {"k": "convert", "pair": pair, **({"rows": rows} if rows else {})}
BM = lambda **k: {"k": "barmodel", **k}
COL = lambda op, a, b: {"k": "column", "op": op, "a": a, "b": b}

WARM4 = [
    calc("9 × 7 =", "63", "Multiply facts", "fluency"),
    Wm(big("2.5 km = {B} m"), "2,500 m", "2.5 km = ___ m", "Convert units", "last week"),
    Wm(big(f"{sf(1, 4)} of 1,000 = {{B}}"), "250", "1 fourth of 1,000 = ___", "Fraction of an amount", "last month"),
    calc("1,704 ÷ 4 =", "426", "Divide", "last term"),
]

L = dict(
    id="G5_Calculate_with_metric_measures", warm_h=40, check_h=46,
    tools=["barmodel", "convert", "column", "jug", "grid"],
    grade="Grade 5",
    title="Calculate with metric measures",
    ican="I can solve word problems with metric measures in the same unit.",
    ccss="5.MD.A.1",
    wrm="WRM Year 6 · Autumn Block 5 · Step 3",
    prereq=[
        dict(q=big("1.5 km =<br>{B} m"), a="1,500", slide="1.5 km = ___ m"),
        dict(q=big("2,400 g =<br>{B} kg"), a="2.4", slide="2,400 g = ___ kg"),
        dict(q=big(f"{sf(1, 2)} L =<br>{{B}} mL"), a="500", slide="1 half of a liter = ___ mL"),
    ],
    intro=dict(
        vocab=[("convert", "change a measure to another unit"), ("total", "all the parts added together"),
               ("bar model", "a drawing of bars that shows the parts and the whole")],
        svg=mbar("2 L = 2,000 mL", [(1, "200 mL"), (9, "?")], w=600),
        rule="Same unit before you calculate. Convert, draw a bar model, choose +, −, × or ÷, calculate, then answer in the unit asked for.",
        stem="First I convert to ___. The bar model shows ___, so I ___.",
    ),
    ido=[
        MS(prompt="A running track is 400 m. Jack runs 3 laps. How far does Jack run? Write it in m and in km. Draw a bar model.",
           work=frs("{B} m", "{B} km"), a="3 × 400 = 1,200 m = 1.2 km."),
        MS(prompt="A parcel has a mass of 426 g. Find the mass of 4 parcels in kg.", svg=mbar("?", [(1, "426 g")] * 4, w=560),
           work=frs("4 × 426 g = {B} g", "{B} g = {B} kg"), a="1,704 g = 1.704 kg."),
    ],
    wedo=[
        MS(prompt="Mo has 2 L of juice. Mo drinks 200 mL. Mo pours the rest equally into 6 glasses. How much juice is in each glass? Draw a bar model.",
           work=fr("{B} mL in each glass"),
           a="2,000 − 200 = 1,800 mL. 1,800 ÷ 6 = 300 mL."),
        MS(prompt="A bottle has 1 L of water. Sara pours out 250 mL. Then Sara pours out 0.5 L. How much water is left? Draw a bar model.",
           work=fr("{B} mL is left."),
           a="0.5 L = 500 mL. 1,000 − 250 − 500 = 250 mL."),
        MS(prompt="A cat is 76 cm long. A lion is 3 times as long as the cat. How long is the lion? Write the answer in meters.",
           svg=mbar("lion: ?", [(1, "76 cm")] * 3, w=520), work=frs("3 × 76 cm = {B} cm", "{B} cm = {B} m"), a="228 cm = 2.28 m."),
        dict(prompt="Circle True or False for each one.", wide=True,
             work=tf_rows("1.5 m + 50 cm = 2 m", "2 kg − 500 g = 1.5 kg", "3 L + 200 mL = 203 mL"), a="True. True. False (3,200 mL)."),
    ],
    youdo=[
        MS(stars=1, prompt="A bag has 3 kg of rice. Ali uses 500 g. How much rice is left? Write the answer in g.",
           work=fr("{B} g"), a="3 kg = 3,000 g. 3,000 − 500 = 2,500 g."),
        MS(stars=1, prompt="A jug holds 1.5 L. Huan fills 3 jugs with water. How much water is that in mL?",
           work=fr("{B} mL"), a="1.5 L = 1,500 mL. 3 × 1,500 = 4,500 mL."),
        MS(stars=1, prompt="A pool is 25 m long. Sara swims 8 lengths. How far does Sara swim in m?", work=fr("{B} m"), a="8 × 25 = 200 m."),
        MS(stars=2, prompt="A bag of apples has a mass of 350 g. A box holds 12 bags. Find the mass of the box of apples in kg.",
           work=frs("{B} g", "{B} kg"), a="12 × 350 = 4,200 g = 4.2 kg."),
        MS(stars=2, prompt="Dani collects 220 mL of rain on Monday. Dani collects 1 fourth of a liter on Tuesday. How much does Dani collect in all?",
           work=fr("{B} mL"), a="1 fourth of a liter = 250 mL. 220 + 250 = 470 mL."),
        dict(stars=2, prompt="Find the total of 1.2 kg and 800 g. Circle it.", work=mc(["2 kg", "1,208 g", "9.2 kg", "2,000 kg"]),
             a="a) 2 kg (1,200 g + 800 g = 2,000 g)"),
        MS(stars=3, prompt="Jack has a mass of 34.5 kg. Jack stands on a scale with a suitcase. The scale shows 47.2 kg. "
                           "Find the mass of the suitcase.", work=fr("{B} kg"), a="47.2 − 34.5 = 12.7 kg."),
        MS(stars=3, prompt="8 cupcakes need 120 g of flour. Mona makes 24 cupcakes. How much flour does Mona need? Write the answer in kg.",
           work=frs("{B} g", "{B} kg"), a="24 is 3 × 8. 3 × 120 = 360 g = 0.36 kg."),
    ],
    exit=[
        MS(wide=True, prompt="A parcel has a mass of 440 g. Find the mass of 3 parcels in kg.", work=fr("{B} kg"), a="3 × 440 = 1,320 g = 1.32 kg."),
        MS(wide=True, prompt="A ribbon is 296 cm long. Ali cuts off 1.75 m. How long is the piece that is left in cm?", work=fr("{B} cm"),
           a="1.75 m = 175 cm. 296 − 175 = 121 cm."),
    ],
)
L["student_intro"] = "In this lesson we will solve word problems with metric measures."
finish_warm(L, WARM4, "Multiplication chart for box 1; the conversion ladder for box 2; a 1 L jug or 1,000 counters in 4 groups for box 3; grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 5 · Step 3 · Calculate with metric measures"
L["guide_url"] = ""
L["guide"] = guide(
    one="To calculate with measures we put them in the same unit first, draw the problem, choose the operation, then answer in the unit asked for: “Same unit before you calculate.”",
    dnm="convert first (usually to the smaller unit). A fraction of a unit is a friendly number: 1 fourth of a liter = 250 mL. Answer in the unit the question asks for.",
    model="A bar model: equal parts for × and ÷, a part-whole bar for + and −.",
    avoid="Calculating with mixed units (2 kg − 500 g = 1.5 is not 1,500). Writing a number sentence before drawing the problem.",
    strands=["multiply facts (fluency)", "convert units (last week)", "fraction of an amount (last month)", "divide (last term)"],
    checks=["1.5 km = 1,500 m.", "2,400 g = 2.4 kg.", "1 half of a liter = 500 mL."],
    gate="if the conversions from the last lesson are not secure, start with the ladder and the facts (1 kg = 1,000 g) before word problems.",
    vocab=[("convert", "change a measure to another unit"), ("total", "all the parts added together"), ("bar model", "bars that show the parts and the whole")],
    words=["“Are the units the same? Convert first.”", "“How could a bar model help you see it?”", "“What unit does the question want the answer in?”"],
    routine="Read → find every measure and unit → convert to one unit → draw the bar → choose the operation → calculate → answer in the unit asked for.",
    route=["Laps: 3 equal parts of 400 m: 3 × 400 = 1,200 m = 1.2 km.", "Parcels: 4 × 426 g = 1,704 g, then ÷ 1,000 = 1.704 kg."],
    ido_watch=["<b>Adds 400 three times but answers 1,200 km:</b> “Which unit did we work in?”",
               "<b>Writes 1.704 g:</b> “g to kg: divide the number, change the unit.”"],
    talk="A reads the problem and names each measure and unit. B says “same unit first” and draws the bar. Both choose the operation.",
    wedo_watch=["<b>Subtracts 200 from 2:</b> “2 L is 2,000 mL. Same unit first.”",
                "<b>Calls 3 L + 200 mL = 203 mL true:</b> “3 L is 3,000 mL.”"],
    stuck="Draw the bar first and label every part with its unit. Then choose + − × or ÷ from the picture.",
    indep="Check every student's first ★ problem within 2 minutes. The ladder and the facts stay on the board. Grid paper beside every word problem.",
    skip="Protect: convert first, one-step problems with a bar. Leave Jack's suitcase and the cupcakes (★★★) until converting first is secure.",
    exits=["440 g × 3 = 1,320 g = 1.32 kg: multiplies, then converts.", "296 − 175 = 121 cm: converts 1.75 m first."],
    show="Show the bottle problem. “Why did we change 0.5 L to 500 mL before subtracting? Which part of the bar is the answer?”",
    stems="“First I convert to ___.” “4 times the mass, so I multiply.” “How much is left, so I subtract.”",
    support="Conversion ladder, bar model strips, grid paper, a 1 L jug, a meter stick.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: convert, total and bar model.",
                      point="We can only add or subtract measures in the same unit, because 2 L and 200 mL are different sized units. The bar shows which operation we need.",
                      ell="Teach the action words: “in all, total” = add; “left” = subtract; “times as long” = multiply; “equally” = divide.",
                      student="“First I convert to mL. The bar model shows the whole and a part, so I subtract.” Choral, partner, alone.",
                      tier2="Give a bar with the parts drawn; students label the units and the ?.",
                      watch="Students who calculate 2 − 200. Response: “Are the units the same?”")

attach(L, {
    "prereq": [
        N("In this problem we convert km to m.", "km to m is big to small: × 1,000. 1.5 km = 1,500 m.", "1. Say the fact: 1 km = 1,000 m. 2. Multiply.",
          "Frame: “1.5 km = 1,500 m.”", "Use the ladder.", "Writing 150 m. Response: “× 1,000 moves 3 places.”", tools=[CV("km-m", [1, 1.5])]),
        N("In this problem we convert g to kg.", "g to kg is small to big: ÷ 1,000. 2,400 g = 2.4 kg.", "1. Say the fact. 2. Divide by 1,000.",
          "Frame: “2,400 g = 2.4 kg.”", "Use the ladder.", "Writing 2,400,000. Response: “kg is bigger: divide.”", tools=[CV("kg-g", [2.4])]),
        N("In this problem we find half of a liter.", "1 L = 1,000 mL, so half is 500 mL.", "1. 1 L = 1,000 mL. 2. Half of 1,000 = 500.",
          "Frame: “1 half of a liter is 500 mL.”", "Pour half of a 1 L jug.", "Writing 0.5 mL or 50 mL. Response: “Half of 1,000.”",
          stuck="Gate: if conversions are not secure, review the ladder first.", tools=[{"k": "jug", "value": 500, "max": 1000, "step": 100, "unit": "mL"}]),
    ],
    "ido": [
        N("In this problem we find the distance.", "3 equal laps of 400 m: 3 × 400 = 1,200 m. m to km: ÷ 1,000 = 1.2 km.",
          "1. Draw 3 equal parts. 2. Multiply. 3. Convert to km.", "Frame: “3 laps of 400 m is 1,200 m.”", "Walk around a drawn track 3 times.",
          "Answering 1,200 km. Response: “We worked in meters.”", say="“What unit does the question want?”", tools=[BM(mode="equal", groups=3, each=400, unit="m")]),
        N("In this problem we find the mass of 4 parcels.", "4 equal parts: 4 × 426 g = 1,704 g = 1.704 kg.",
          "1. Draw 4 equal parts. 2. Multiply in columns. 3. ÷ 1,000 for kg.", "Frame: “4 times the mass, so I multiply.”",
          "Column method on grid paper.", "Writing 1.704 g. Response: “Change the unit too.”", tools=[COL("x", "426", "4")]),
    ],
    "wedo": [
        N("In this problem we share the juice.", "Same unit: 2 L = 2,000 mL. 2,000 − 200 = 1,800 mL. 1,800 ÷ 6 = 300 mL.",
          "1. Convert 2 L. 2. Subtract what Mo drinks. 3. Divide by 6.", "Teach “equally” = the same in each.",
          "Draw the bar: 1 part for Mo, 6 equal parts for glasses.", "Dividing 2 L by 6 first. Response: “Mo drinks first. Then share the rest.”",
          tools=[BM(mode="partwhole", whole=2000, parts=[200, 1800], unit="mL")]),
        N("In this problem we find the water left.", "Same unit: 0.5 L = 500 mL. 1,000 − 250 − 500 = 250 mL.",
          "1. Convert 1 L and 0.5 L to mL. 2. Subtract both parts.", "Frame: “First I convert to mL.”", "Use a 1 L jug and cups.",
          "1,000 − 250 − 0.5. Response: “Same unit first: 0.5 L = 500 mL.”", tools=[BM(mode="partwhole", whole=1000, parts=[250, 500, "?"], unit="mL")]),
        N("In this problem we find the lion's length.", "3 times as long: 3 × 76 = 228 cm = 2.28 m.",
          "1. Draw 3 bars of 76 cm. 2. Multiply. 3. Convert to m: ÷ 100.", "Teach “3 times as long” = 3 bars of the same length.",
          "Use 3 strips of paper.", "Adding 3 to 76. Response: “3 times means 3 bars.”", tools=[BM(mode="equal", groups=3, each=76, unit="cm")]),
        N("In this problem we check each sentence.", "Same unit first: 150 + 50 = 200 cm = 2 m; 2,000 − 500 = 1,500 g = 1.5 kg; 3,000 + 200 = 3,200 mL.",
          "1. Convert to one unit. 2. Calculate. 3. Circle True or False.", "Teach True = right, False = not right.", "Use the ladder.",
          "Calling 203 mL true. Response: “3 L is how many mL?”", tools=[CV("l-ml", [3])]),
    ],
    "youdo": [
        N("In this problem we find the rice left.", "★ 3 kg = 3,000 g. 3,000 − 500 = 2,500 g.", "1. Convert 3 kg to g. 2. Subtract.",
          "Frame: “First I convert to g.”", "Draw a part-whole bar.", "3 − 500. Response: “Same unit first.”", tell="“Same unit before you calculate.”",
          tools=[BM(mode="partwhole", whole=3000, parts=[500, "?"], unit="g")]),
        N("In this problem we find the water in mL.", "★ 1.5 L = 1,500 mL. 3 × 1,500 = 4,500 mL.", "1. Convert 1.5 L. 2. Multiply by 3.",
          "Frame: “3 jugs, so I multiply.”", "Draw 3 equal bars.", "Writing 4.5 mL. Response: “Which unit? mL.”", tell="“Answer in mL.”",
          tools=[BM(mode="equal", groups=3, each=1500, unit="mL")]),
        N("In this problem we find the distance.", "★ 8 lengths of 25 m: 8 × 25 = 200 m.", "1. Draw 8 equal parts. 2. Multiply.",
          "Frame: “8 lengths, so I multiply.”", "Count in 25s.", "Adding 8 + 25. Response: “8 lengths of 25 m each.”", tell="“Same length each time: multiply.”",
          tools=[BM(mode="equal", groups=8, each=25, unit="m")]),
        N("In this problem we find the mass in kg.", "★★ 12 × 350 g = 4,200 g = 4.2 kg.", "1. Multiply. 2. Convert g to kg: ÷ 1,000.",
          "Frame: “12 bags, so I multiply. Then I convert.”", "Column method on grid paper.", "Writing 4,200 kg. Response: “We worked in g.”",
          tell="“Answer in the unit asked for.”", tools=[COL("x", "350", "12")]),
        N("In this problem we add rain.", "★★ 1 fourth of a liter = 250 mL. 220 + 250 = 470 mL.", "1. Change 1 fourth of a liter to mL. 2. Add.",
          "Frame: “1 fourth of a liter is 250 mL.”", "Split a 1 L jug into 4 equal parts.", "Adding 220 + 1 fourth. Response: “Make it mL first.”",
          tell="“Make the fraction a number of mL.”", tools=[{"k": "jug", "value": 250, "max": 1000, "step": 250, "unit": "mL"}]),
        N("In this problem we find a total.", "★★ 1.2 kg = 1,200 g. 1,200 + 800 = 2,000 g = 2 kg.", "1. Convert. 2. Add. 3. Circle the match.",
          "Read each choice aloud.", "Use the ladder.", "Circling 1,208 g. Response: “1.2 kg is 1,200 g.”", tell="“Same unit first.”", tools=[CV("kg-g", [1.2, 2])]),
        N("In this problem we find the suitcase's mass.", "★★★ Both in kg: 47.2 − 34.5 = 12.7 kg.", "1. Draw a whole (47.2 kg) and a part (Jack). 2. Subtract.",
          "Frame: “The scale shows Jack and the suitcase.”", "Draw a part-whole bar.", "Adding. Response: “Which part is missing?”",
          tell="“The scale shows the total.”", tools=[COL("-", "47.2", "34.5")]),
        N("In this problem we scale up a recipe.", "★★★ 24 cupcakes is 3 times 8, so 3 × 120 g = 360 g = 0.36 kg.",
          "1. How many times 8 is 24? 2. Multiply the flour. 3. Convert to kg.", "Frame: “24 is 3 times 8, so I multiply by 3.”",
          "Draw 3 groups of 8 cupcakes.", "Writing 3.6 kg. Response: “360 ÷ 1,000.”", tell="“Find how many times bigger first.”",
          tools=[BM(mode="equal", groups=3, each=120, unit="g")]),
    ],
    "exit": [
        N("In this problem we find a mass in kg.", "3 × 440 = 1,320 g = 1.32 kg.", "1. Multiply. 2. Convert.", "Read it aloud.", "Allow the ladder.",
          "Writing 1,320 kg. Note it; reteach answer in the unit asked for.", reveals="Multiplies, then converts."),
        N("In this problem we find the ribbon left.", "1.75 m = 175 cm. 296 − 175 = 121 cm.", "1. Convert. 2. Subtract.", "Read it aloud.",
          "Allow the ladder.", "296 − 1.75. Note it; reteach same unit first.", reveals="Converts before calculating."),
    ],
})
big_boxes(L)
finish(L)
