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
    calc("3,265 + 1,948 =", "5,213", "Add", "last week"),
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
        svg=mbar("2 L = 2,000 mL", [(1.5, "200 mL"), (8.5, "?")], w=760),
        rule="Same unit before you calculate. Convert, draw a bar model, choose +, −, × or ÷, calculate, then answer in the unit asked for.",
        stem="First I convert to ___. The bar model shows ___, so I ___.",
    ),
    ido=[
        MS(prompt="A running track is 400 m. Jassim runs 3 laps. How far does Jassim run? Write it in m and in km. Draw a bar model.",
           work=frs("{B} m", "{B} km"), a="3 × 400 = 1,200 m = 1.2 km."),
        MS(prompt="A package has a mass of 426 g. Find the mass of 4 packages in kg.", svg=mbar("?", [(1, "426 g")] * 4, w=560),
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
        MS(stars=1, prompt="A pitcher holds 1.5 L. Hamad fills 3 pitchers with water. How much water is that in mL?",
           work=fr("{B} mL"), a="1.5 L = 1,500 mL. 3 × 1,500 = 4,500 mL."),
        MS(stars=1, prompt="A pool is 25 m long. Sara swims 8 lengths. How far does Sara swim in m?", work=fr("{B} m"), a="8 × 25 = 200 m."),
        MS(stars=2, prompt="A bag of apples has a mass of 350 g. A box holds 12 bags. Find the mass of the box of apples in kg.",
           work=frs("{B} g", "{B} kg"), a="12 × 350 = 4,200 g = 4.2 kg."),
        MS(stars=2, prompt="Dalal collects 220 mL of rain on Monday. Dalal collects 1 fourth of a liter on Tuesday. How much does Dalal collect in all?",
           work=fr("{B} mL"), a="1 fourth of a liter = 250 mL. 220 + 250 = 470 mL."),
        dict(stars=2, prompt="Find the total of 1.2 kg and 800 g. Circle it.", work=mc(["2 kg", "1,208 g", "9.2 kg", "2,000 kg"]),
             a="a) 2 kg (1,200 g + 800 g = 2,000 g)"),
        MS(stars=3, prompt="Jassim has a mass of 34.5 kg. Jassim stands on a scale with a suitcase. The scale shows 47.2 kg. "
                           "Find the mass of the suitcase.", work=fr("{B} kg"), a="47.2 − 34.5 = 12.7 kg."),
        MS(stars=3, prompt="8 cupcakes need 120 g of flour. Mona makes 24 cupcakes. How much flour does Mona need? Write the answer in kg.",
           work=frs("{B} g", "{B} kg"), a="24 is 3 × 8. 3 × 120 = 360 g = 0.36 kg."),
    ],
    exit=[
        MS(wide=True, prompt="A package has a mass of 440 g. Find the mass of 3 packages in kg.", work=fr("{B} kg"), a="3 × 440 = 1,320 g = 1.32 kg."),
        MS(wide=True, prompt="A ribbon is 296 cm long. Ali cuts off 1.75 m. How long is the piece that is left in cm?", work=fr("{B} cm"),
           a="1.75 m = 175 cm. 296 − 175 = 121 cm."),
    ],
)
L["student_intro"] = "In this lesson we will solve word problems with metric measures."
finish_warm(L, WARM4, "Multiplication chart for box 1; grid paper for box 2; a 1 L pitcher or 1,000 counters in 4 groups for box 3; grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 5 · Step 3 · Calculate with metric measures"
L["guide_url"] = ""
L["guide"] = guide(
    one="To calculate with measures we put them in the same unit first, draw the problem, choose the operation, then answer in the unit asked for: “Same unit before you calculate.”",
    dnm="convert first (usually to the smaller unit). A fraction of a unit is a friendly number: 1 fourth of a liter = 250 mL. Answer in the unit the question asks for.",
    model="A bar model: equal parts for × and ÷, a part-whole bar for + and −.",
    avoid="Calculating with mixed units (2 kg − 500 g = 1.5 is not 1,500). Writing a number sentence before drawing the problem.",
    strands=["multiply facts (fluency)", "add (last week)", "fraction of an amount (last month)", "divide (last term)"],
    checks=["1.5 km = 1,500 m.", "2,400 g = 2.4 kg.", "1 half of a liter = 500 mL."],
    gate="if the conversions from the last lesson are not secure, start with the ladder and the facts (1 kg = 1,000 g) before word problems.",
    vocab=[("convert", "change a measure to another unit"), ("total", "all the parts added together"), ("bar model", "bars that show the parts and the whole")],
    words=["“Are the units the same? Convert first.”", "“How could a bar model help you see it?”", "“What unit does the question want the answer in?”"],
    routine="Read → find every measure and unit → convert to one unit → draw the bar → choose the operation → calculate → answer in the unit asked for.",
    route=["Laps: 3 equal parts of 400 m: 3 × 400 = 1,200 m = 1.2 km.", "Packages: 4 × 426 g = 1,704 g, then ÷ 1,000 = 1.704 kg."],
    ido_watch=["<b>Adds 400 three times but answers 1,200 km:</b> “Which unit did we work in?”",
               "<b>Writes 1.704 g:</b> “g to kg: divide the number, change the unit.”"],
    talk="A reads the problem and names each measure and unit. B says “same unit first” and draws the bar. Both choose the operation.",
    wedo_watch=["<b>Subtracts 200 from 2:</b> “2 L is 2,000 mL. Same unit first.”",
                "<b>Calls 3 L + 200 mL = 203 mL true:</b> “3 L is 3,000 mL.”"],
    stuck="Draw the bar first and label every part with its unit. Then choose + − × or ÷ from the picture.",
    indep="Check every student's first ★ problem within 2 minutes. The ladder and the facts stay on the board. Grid paper beside every word problem.",
    skip="Protect: convert first, one-step problems with a bar. Leave Jassim's suitcase and the cupcakes (★★★) until converting first is secure.",
    exits=["440 g × 3 = 1,320 g = 1.32 kg: multiplies, then converts.", "296 − 175 = 121 cm: converts 1.75 m first."],
    show="Show the bottle problem. “Why did we change 0.5 L to 500 mL before subtracting? Which part of the bar is the answer?”",
    stems="“First I convert to ___.” “4 times the mass, so I multiply.” “How much is left, so I subtract.”",
    support="Conversion ladder, bar model strips, grid paper, a 1 L pitcher, a meter stick.",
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
          "Frame: “1 half of a liter is 500 mL.”", "Pour half of a 1 L pitcher.", "Writing 0.5 mL or 50 mL. Response: “Half of 1,000.”",
          stuck="Gate: if conversions are not secure, review the ladder first.", tools=[{"k": "jug", "value": 500, "max": 1000, "step": 100, "unit": "mL"}]),
    ],
    "ido": [
        N("In this problem we find the distance.", "3 equal laps of 400 m: 3 × 400 = 1,200 m. m to km: ÷ 1,000 = 1.2 km.",
          "1. Draw 3 equal parts. 2. Multiply. 3. Convert to km.", "Frame: “3 laps of 400 m is 1,200 m.”", "Walk around a drawn track 3 times.",
          "Answering 1,200 km. Response: “We worked in meters.”", say="“What unit does the question want?”", tools=[BM(mode="equal", groups=3, each=400, unit="m")]),
        N("In this problem we find the mass of 4 packages.", "4 equal parts: 4 × 426 g = 1,704 g = 1.704 kg.",
          "1. Draw 4 equal parts. 2. Multiply in columns. 3. ÷ 1,000 for kg.", "Frame: “4 times the mass, so I multiply.”",
          "Column method on grid paper.", "Writing 1.704 g. Response: “Change the unit too.”", tools=[COL("x", "426", "4")]),
    ],
    "wedo": [
        N("In this problem we share the juice.", "Same unit: 2 L = 2,000 mL. 2,000 − 200 = 1,800 mL. 1,800 ÷ 6 = 300 mL.",
          "1. Convert 2 L. 2. Subtract what Mo drinks. 3. Divide by 6.", "Teach “equally” = the same in each.",
          "Draw the bar: 1 part for Mo, 6 equal parts for glasses.", "Dividing 2 L by 6 first. Response: “Mo drinks first. Then share the rest.”",
          tools=[BM(mode="partwhole", whole=2000, parts=[200, 1800], unit="mL")]),
        N("In this problem we find the water left.", "Same unit: 0.5 L = 500 mL. 1,000 − 250 − 500 = 250 mL.",
          "1. Convert 1 L and 0.5 L to mL. 2. Subtract both parts.", "Frame: “First I convert to mL.”", "Use a 1 L pitcher and cups.",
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
          "Frame: “3 pitchers, so I multiply.”", "Draw 3 equal bars.", "Writing 4.5 mL. Response: “Which unit? mL.”", tell="“Answer in mL.”",
          tools=[BM(mode="equal", groups=3, each=1500, unit="mL")]),
        N("In this problem we find the distance.", "★ 8 lengths of 25 m: 8 × 25 = 200 m.", "1. Draw 8 equal parts. 2. Multiply.",
          "Frame: “8 lengths, so I multiply.”", "Count in 25s.", "Adding 8 + 25. Response: “8 lengths of 25 m each.”", tell="“Same length each time: multiply.”",
          tools=[BM(mode="equal", groups=8, each=25, unit="m")]),
        N("In this problem we find the mass in kg.", "★★ 12 × 350 g = 4,200 g = 4.2 kg.", "1. Multiply. 2. Convert g to kg: ÷ 1,000.",
          "Frame: “12 bags, so I multiply. Then I convert.”", "Column method on grid paper.", "Writing 4,200 kg. Response: “We worked in g.”",
          tell="“Answer in the unit asked for.”", tools=[COL("x", "350", "12")]),
        N("In this problem we add rain.", "★★ 1 fourth of a liter = 250 mL. 220 + 250 = 470 mL.", "1. Change 1 fourth of a liter to mL. 2. Add.",
          "Frame: “1 fourth of a liter is 250 mL.”", "Split a 1 L pitcher into 4 equal parts.", "Adding 220 + 1 fourth. Response: “Make it mL first.”",
          tell="“Make the fraction a number of mL.”", tools=[{"k": "jug", "value": 250, "max": 1000, "step": 250, "unit": "mL"}]),
        N("In this problem we find a total.", "★★ 1.2 kg = 1,200 g. 1,200 + 800 = 2,000 g = 2 kg.", "1. Convert. 2. Add. 3. Circle the match.",
          "Read each choice aloud.", "Use the ladder.", "Circling 1,208 g. Response: “1.2 kg is 1,200 g.”", tell="“Same unit first.”", tools=[CV("kg-g", [1.2, 2])]),
        N("In this problem we find the suitcase's mass.", "★★★ Both in kg: 47.2 − 34.5 = 12.7 kg.", "1. Draw a whole (47.2 kg) and a part (Jassim). 2. Subtract.",
          "Frame: “The scale shows Jassim and the suitcase.”", "Draw a part-whole bar.", "Adding. Response: “Which part is missing?”",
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


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s_ in zip(L[sec], lst):
            p["guide"] = p.get("guide", "") + _gd0(support=s_)


SAME = "“Same unit first. Then the bar shows what to do.”"
_add_support(L, {
    "prereq": [
        _sup(["Show a card “1,000 m” for 1 km and a card “500 m” for 0.5 km.", "1,000 + 500 = 1,500 m."], ["Double number line: km 0, 1, 1.5 under m 0, 1,000, 1,500."],
             "“1 km is 1,000 m, so 1.5 km is 1,500 m.”", [CV("km-m", [1, 1.5, 2])]),
        _sup(["Put 2 kg weights and 4 weights of 100 g on a scale.", "4 hundred grams is 4 tenths of a kg: 2.4 kg."], ["Double number line: g 0, 1,000, 2,000, 2,400 over kg 0, 1, 2, 2.4."],
             "“1,000 g make 1 kg. 2,400 g is 2 kg and 400 g.”", [CV("kg-g", [1, 2, 2.4])]),
        _sup(["Fill a 1 L pitcher to the half line.", "Read the mL scale: 500 mL."], ["Bar of 1,000 mL split into 2 equal parts: 500 each."],
             "“Half of 1,000 mL is 500 mL.”", [{"k": "jug", "value": 500, "max": 1000, "step": 100, "unit": "mL"}]),
    ],
    "ido": [
        _sup(["Lay 3 strips, each labeled 400 m, end to end.", "Count in 400s: 400, 800, 1,200 m.", "1,000 m is 1 km: 1,200 m = 1.2 km."], ["Bar model: 3 equal parts of 400 m.", "Double number line m and km: 1,200 m under 1.2 km."],
             "“3 equal laps: multiply. Then change to km.”", [BM(mode="equal", groups=3, each=400, unit="m", total="?", answer=1200), CV("km-m", [1, 1.2])]),
        _sup(["Put 4 packages of 426 g (or 4 bags of rice) on a scale.", "4 × 426 = 1,704 g.", "1,000 g is 1 kg: 1.704 kg."], ["Bar model: 4 equal parts of 426 g.", "Place value chart: 1,704 g is 1 kg and 704 g."],
             "“4 equal packages: multiply. Then 1,000 g make 1 kg.”", [BM(mode="equal", groups=4, each=426, unit="g", total="?", answer=1704), COL("x", "426", "4")]),
    ],
    "wedo": [
        _sup(["Fill a 2 L bottle (2,000 mL). Pour out 200 mL.", "Share 1,800 mL into 6 cups with a measuring pitcher.", "Each cup: 300 mL."], ["Bar: 2,000 mL = 200 + rest.", "Rest 1,800 split into 6 equal parts: 300."],
             SAME, [BM(mode="partwhole", whole=2000, parts=[200, "?"], unit="mL", answer=1800), BM(mode="share", total=1800, groups=6, each="?", answer=300, unit="mL")]),
        _sup(["Fill a 1 L pitcher. Pour out 250 mL, then 500 mL.", "Read the pitcher: 250 mL left."], ["Bar of 1,000 mL: 250, 500 and ?", "1,000 − 250 − 500 = 250."],
             SAME, [BM(mode="partwhole", whole=1000, parts=[250, 500, "?"], unit="mL", answer=250), {"k": "jug", "value": 250, "max": 1000, "step": 250, "unit": "mL"}]),
        _sup(["Cut 3 paper strips 76 cm long. Lay them end to end.", "Measure with a meter stick: 228 cm.", "100 cm make 1 m: 2.28 m."], ["Bar: 3 equal parts of 76 cm.", "228 cm = 2 m and 28 cm = 2.28 m."],
             "“3 times as long: 3 equal bars.”", [BM(mode="equal", groups=3, each=76, unit="cm", total="?", answer=228), {"k": "ruler", "unit": "cm", "length": 30}]),
        _sup(["Use a meter stick: 1.5 m + 50 cm reaches 2 m.", "Use a scale: 2 kg − 500 g = 1,500 g.", "Use pitchers: 3 L + 200 mL = 3,200 mL, not 203."], ["Change each to one unit on a double number line.", "Then check each sentence."],
             SAME, [CV("l-ml", [3, 3.2]), CV("kg-g", [1.5, 2]), CV("m-cm", [1.5, 2])]),
    ],
    "youdo": [
        _sup(["Put 3 bags of 1 kg rice on a scale: 3,000 g.", "Take out 500 g. 2,500 g left."], ["Bar: 3,000 g = 500 + ?", "3,000 − 500 = 2,500."],
             SAME, [BM(mode="partwhole", whole=3000, parts=[500, "?"], unit="g", answer=2500), CV("kg-g", [1, 3])]),
        _sup(["Fill 3 pitchers to 1.5 L (1,500 mL) each.", "1,500 + 1,500 + 1,500 = 4,500 mL."], ["Bar: 3 equal parts of 1,500 mL."],
             SAME, [BM(mode="equal", groups=3, each=1500, unit="mL", total="?", answer=4500), CV("l-ml", [1, 1.5])]),
        _sup(["Lay 8 strips, each 25 m, end to end.", "Count in 25s: 25, 50, ... 200 m."], ["Bar: 8 equal parts of 25 m.", "4 lengths are 100 m, 8 are 200 m."],
             "“The same length 8 times: multiply.”", [BM(mode="equal", groups=8, each=25, unit="m", total="?", answer=200)]),
        _sup(["Make 12 bags of 350 g: 10 bags are 3,500 g, 2 bags are 700 g.", "3,500 + 700 = 4,200 g = 4.2 kg."], ["Bar: 12 equal parts of 350 g.", "Double number line g and kg: 4,200 g = 4.2 kg."],
             "“12 equal bags: multiply. Then 1,000 g make 1 kg.”", [BM(mode="equal", groups=12, each=350, unit="g", total="?", answer=4200), COL("x", "350", "12")]),
        _sup(["Split a 1 L pitcher into 4 equal parts: 250 mL each.", "Pour 220 mL and 250 mL into one pitcher: 470 mL."], ["Bar: 220 and 250 make ?", "220 + 250 = 470."],
             "“1 fourth of 1,000 mL is 250 mL.”", [{"k": "jug", "value": 250, "max": 1000, "step": 250, "unit": "mL"}, BM(mode="partwhole", whole="?", parts=[220, 250], unit="mL", answer=470)]),
        _sup(["Put 1.2 kg (1,200 g) and 800 g on a scale.", "1,200 + 800 = 2,000 g = 2 kg."], ["Bar: 1,200 g and 800 g make ?", "2,000 g = 2 kg."],
             SAME, [CV("kg-g", [1.2, 2]), BM(mode="partwhole", whole="?", parts=[1200, 800], unit="g", answer=2000)]),
        _sup(["The scale shows Jassim and the suitcase: 47.2 kg.", "Take away Jassim: 34.5 kg.", "The suitcase is the part left: 12.7 kg."], ["Bar: whole 47.2 kg = 34.5 kg (Jassim) + ? (suitcase).", "Count on from 34.5 to 47.2: 0.5, 12, 0.2 = 12.7."],
             "“The scale shows the whole. Jassim is one part.”", [BM(mode="partwhole", whole=47.2, parts=[34.5, "?"], unit="kg", answer=12.7), COL("-", "47.2", "34.5")]),
        _sup(["Make 3 groups of 8 paper cupcakes: 24.", "Each group needs 120 g of flour: 3 × 120 = 360 g.", "360 g = 0.36 kg."], ["Ratio table: 8 cupcakes 120 g, 24 cupcakes 360 g.", "Bar: 3 equal parts of 120 g."],
             "“24 is 3 times 8, so the flour is 3 times too.”", [BM(mode="equal", groups=3, each=120, unit="g", total="?", answer=360), CV("kg-g", [0.36, 1])]),
    ],
    "exit": [
        _sup(["Put 3 packages of 440 g on a scale: 1,320 g.", "1,000 g make 1 kg: 1.32 kg."], ["Bar: 3 equal parts of 440 g.", "1,320 g = 1 kg and 320 g."],
             "“Multiply, then change to kg.”", [BM(mode="equal", groups=3, each=440, unit="g", total="?", answer=1320), CV("kg-g", [1, 1.32])]),
        _sup(["Cut a 296 cm ribbon. Measure 175 cm (1.75 m) and cut it off.", "Measure the rest: 121 cm."], ["Bar: 296 cm = 175 cm + ?", "296 − 175 = 121."],
             SAME, [BM(mode="partwhole", whole=296, parts=[175, "?"], unit="cm", answer=121), CV("m-cm", [1, 1.75])]),
    ],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 9 × 7.", steps=["Find 10 × 7 = 70.", "Take away 1 seven: 63.", "Write 63."],
         point="9 × 7 is 1 group of 7 less than 10 × 7.", ell="Frame: “9 times 7 is 63.”",
         tier2="Multiplication chart: read down the 9s column to 7.", watch="Writing 56 or 72. Response: “10 sevens take away 1 seven.”",
         tools=[{"k": "multchart", "col": 9, "row": 7}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}],
         support=_sup(["Make 10 rows of 7 counters: 70.", "Take away 1 row: 63."], ["Draw a 9 by 7 array.", "70 − 7 = 63."],
                      "“9 sevens is 1 seven less than 10 sevens.”", [{"k": "array", "rows": 9, "cols": 7, "showTotal": True}])),
    _gd0(intro="In this box we add 3,265 + 1,948.", steps=["Ones: 5 + 8 = 13. Write 3, exchange 1 ten.", "Tens: 6 + 4 + 1 = 11. Write 1, exchange.", "Hundreds: 2 + 9 + 1 = 12. Write 2, exchange.", "Thousands: 3 + 1 + 1 = 5. Write 5,213."],
         point="Add one place at a time; 10 of one place make 1 of the next.", ell="Frame: “13 ones: I exchange 10 ones for 1 ten.”",
         tier2="Grid paper with Th H T O headers.", watch="Writing 4,1113. Response: “One digit per column. Exchange the 10.”",
         tools=[COL("+", "3,265", "1,948")],
         support=_sup(["Build 3,265 and 1,948 with place value counters.", "Join each column. Exchange 10 for 1 when you can.", "Read 5,213."],
                      ["Column method on grid paper, ones first."], "“10 ones make 1 ten. 10 tens make 1 hundred.”",
                      [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,265"}, COL("+", "3,265", "1,948")])),
    _gd0(intro="In this box we find 1 fourth of 1,000.", steps=["Share 1,000 into 4 equal parts.", "1,000 ÷ 4 = 250.", "Write 250."],
         point="1 fourth is 1 of 4 equal parts: 1,000 ÷ 4 = 250.", ell="Frame: “1 fourth of 1,000 is 250.”",
         tier2="Half of 1,000 is 500; half again is 250.", watch="Writing 4,000 or 400. Response: “Fourths are 4 equal parts: divide.”",
         tools=[BM(mode="share", total=1000, groups=4, each="?", answer=250)],
         support=_sup(["Fill a 1 L (1,000 mL) pitcher. Pour it equally into 4 cups.", "Each cup: 250 mL."], ["Bar of 1,000 in 4 equal parts.", "Halve, then halve again: 500, 250."],
                      "“A fourth is 1 of 4 equal parts.”", [BM(mode="share", total=1000, groups=4, each="?", answer=250), {"k": "jug", "value": 250, "max": 1000, "step": 250, "unit": "mL"}])),
    _gd0(intro="In this box we divide 1,704 by 4.", steps=["17 hundreds ÷ 4 = 4 hundreds, 1 hundred left.", "10 tens ÷ 4 = 2 tens, 2 tens left.", "24 ones ÷ 4 = 6. Write 426."],
         point="Share each place into 4 equal groups; exchange what is left into the next place.", ell="Frame: “1,704 shared into 4 is 426.”",
         tier2="Place value counters shared into 4 rows.", watch="Writing 416 or 4,026. Response: “Exchange what is left.”",
         tools=[{"k": "column", "op": "÷", "a": "1,704", "b": 4, "layout": "short"}],
         support=_sup(["Build 1,704 with counters. Exchange 1 thousand for 10 hundreds: 17 hundreds.", "Share into 4 groups, exchanging what is left.", "Each group: 426."],
                      ["Bar model: 1,704 in 4 equal parts.", "Each part: 426."], "“Share each place equally. Exchange what is left.”",
                      [BM(mode="share", total=1704, groups=4, each="?", answer=426)])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# convert doublenumberline barmodel column pitcher ruler (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "row": 7}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "areamodel", "a": 7, "b": 9, "split": [[7], [5, 4]]}],
        [{"k": "column", "op": "+", "a": "3,265", "b": "1,948"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,265"}, {"k": "base10", "a": 3265, "b": 1948, "op": "+"}],
        [{"k": "barmodel", "mode": "share", "total": 1000, "groups": 4, "each": "?", "answer": 250}, {"k": "jug", "value": 250, "max": 1000, "step": 250, "unit": "mL"}, {"k": "barbuilder", "story": "1 4 of 1,000 =", "target": {"mode": "share", "total": 1000, "groups": 4, "each": "?", "answer": 250, "k": "barmodel"}}],
        [{"k": "column", "op": "÷", "a": "1,704", "b": 4, "layout": "short"}, {"k": "barmodel", "mode": "share", "total": 1704, "groups": 4, "each": "?", "answer": 426}, {"k": "pvchart", "digits": "1,704", "cols": ["Th", "H", "T", "O"]}],
    ],
    "prereq": [
        [{"k": "convert", "pair": "km-m", "rows": [1, 1.5]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 2000, "step": 1000, "label": "m"}, "pairs": [[1, 1000], [1.5, 1500]]}, {"k": "ratiotable", "rows": ["km", "m"], "pairs": [[1, 1000], [1.5, 1500]], "moves": True}],
        [{"k": "convert", "pair": "kg-g", "rows": [2.4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "g"}, "pairs": [[2.4, 2400]]}, {"k": "ratiotable", "rows": ["kg", "g"], "pairs": [[2.4, 2400]], "moves": True}],
        [{"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}, {"k": "jug", "value": 500, "max": 1000, "step": 100, "unit": "mL"}],
    ],
    "ido": [
        [{"k": "barbuilder", "story": "A running track is 400 m. Jassim runs 3 laps. How far does Jassim run? Write it in m and in km. Draw a bar model.", "target": {"mode": "equal", "groups": 3, "each": 400, "unit": "m", "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 400, "unit": "m"}, {"k": "convert", "pair": "km-m", "rows": [1, 1.2]}],
        [{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3, 4]}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 426, "unit": "g", "total": "?", "answer": 1704}, {"k": "column", "op": "x", "a": "426", "b": "4"}],
    ],
    "wedo": [
        [{"k": "barbuilder", "story": "Mo has 2 L of juice. Mo drinks 200 mL. Mo pours the rest equally into 6 glasses. How much juice is in each glass? Draw a bar model.", "target": {"mode": "partwhole", "whole": 2000, "parts": [200, 1800], "unit": "mL", "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": 2000, "parts": [200, 1800], "unit": "mL"}],
        [{"k": "barbuilder", "story": "A bottle has 1 L of water. Sara pours out 250 mL. Then Sara pours out 0.5 L. How much water is left? Draw a bar model.", "target": {"mode": "partwhole", "whole": 1000, "parts": [250, 500, "?"], "unit": "mL", "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": 1000, "parts": [250, 500, "?"], "unit": "mL"}, {"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}],
        [{"k": "barbuilder", "story": "A cat is 76 cm long. A lion is 3 times as long as the cat. How long is the lion? Write the answer in meters.", "target": {"mode": "equal", "groups": 3, "each": 76, "unit": "cm", "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 76, "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [1, 2, 3, 4]}],
        [{"k": "convert", "pair": "l-ml", "rows": [3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "L"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "ml"}, "pairs": [[3, 3000]]}, {"k": "ratiotable", "rows": ["L", "ml"], "pairs": [[3, 3000]], "moves": True}],
    ],
    "youdo": [
        [{"k": "barbuilder", "story": "A bag has 3 kg of rice. Ali uses 500 g. How much rice is left? Write the answer in g.", "target": {"mode": "partwhole", "whole": 3000, "parts": [500, "?"], "unit": "g", "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": 3000, "parts": [500, "?"], "unit": "g"}, {"k": "convert", "pair": "kg-g", "rows": [1, 3]}],
        [{"k": "barbuilder", "story": "A pitcher holds 1.5 L. Hamad fills 3 pitchers with water. How much water is that in mL?", "target": {"mode": "equal", "groups": 3, "each": 1500, "unit": "mL", "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 1500, "unit": "mL"}, {"k": "convert", "pair": "l-ml", "rows": [1, 1.5]}],
        [{"k": "barbuilder", "story": "A pool is 25 m long. Sara swims 8 lengths. How far does Sara swim in m?", "target": {"mode": "equal", "groups": 8, "each": 25, "unit": "m", "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 8, "each": 25, "unit": "m"}],
        [{"k": "barbuilder", "story": "A bag of apples has a mass of 350 g. A box holds 12 bags. Find the mass of the box of apples in kg.", "target": {"mode": "equal", "groups": 12, "each": 350, "unit": "g", "total": "?", "answer": 4200, "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 12, "each": 350, "unit": "g", "total": "?", "answer": 4200}, {"k": "column", "op": "x", "a": "350", "b": "12"}],
        [{"k": "barbuilder", "story": "Dalal collects 220 mL of rain on Monday. Dalal collects 1 fourth of a liter on Tuesday. How much does Dalal collect in all?", "target": {"mode": "partwhole", "whole": "?", "parts": [220, 250], "unit": "mL", "answer": 470, "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [220, 250], "unit": "mL", "answer": 470}, {"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}],
        [{"k": "convert", "pair": "kg-g", "rows": [1.2, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 2000, "step": 1000, "label": "g"}, "pairs": [[1.2, 1200], [2, 2000]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [1200, 800], "unit": "g", "answer": 2000}],
        [{"k": "barbuilder", "story": "Jassim has a mass of 34.5 kg. Jassim stands on a scale with a suitcase. The scale shows 47.2 kg. Find the mass of the suitcase.", "target": {"mode": "partwhole", "whole": 47.2, "parts": [34.5, "?"], "unit": "kg", "answer": 12.7, "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": 47.2, "parts": [34.5, "?"], "unit": "kg", "answer": 12.7}, {"k": "column", "op": "-", "a": "47.2", "b": "34.5"}],
        [{"k": "barbuilder", "story": "8 cupcakes need 120 g of flour. Mona makes 24 cupcakes. How much flour does Mona need? Write the answer in kg.", "target": {"mode": "equal", "groups": 3, "each": 120, "unit": "g", "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 120, "unit": "g"}, {"k": "convert", "pair": "kg-g", "rows": [0.36, 1]}],
    ],
    "exit": [
        [{"k": "convert", "pair": "kg-g", "rows": [1, 1.32]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 2000, "step": 1000, "label": "g"}, "pairs": [[1, 1000], [1.32, 1320]]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 440, "unit": "g", "total": "?", "answer": 1320}],
        [{"k": "barbuilder", "story": "A ribbon is 296 cm long. Ali cuts off 1.75 m. How long is the piece that is left in cm?", "target": {"mode": "partwhole", "whole": 296, "parts": [175, "?"], "unit": "cm", "answer": 121, "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": 296, "parts": [175, "?"], "unit": "cm", "answer": 121}, {"k": "convert", "pair": "m-cm", "rows": [1, 1.75]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 63, "rows": 7}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,265"}, {"k": "column", "op": "+", "a": "3,265", "b": "1,948"}),
        ({"k": "jug", "value": 250, "max": 1000, "step": 250, "unit": "mL"}, {"k": "barmodel", "mode": "share", "total": 1000, "groups": 4, "each": "?", "answer": 250}),
        ({"k": "barmodel", "mode": "share", "total": 1704, "groups": 4, "each": "?", "answer": 426}, {"k": "column", "op": "÷", "a": "1,704", "b": 4, "layout": "short"}),
    ],
    "prereq": [
        ({"k": "convert", "pair": "km-m", "rows": [1, 1.5, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 2000, "step": 1000, "label": "m"}, "pairs": [[1, 1000], [1.5, 1500], [2, 2000]]}),
        ({"k": "convert", "pair": "kg-g", "rows": [1, 2, 2.4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "g"}, "pairs": [[1, 1000], [2, 2000], [2.4, 2400]]}),
        ({"k": "jug", "value": 500, "max": 1000, "step": 100, "unit": "mL"}, {"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}),
    ],
    "ido": [
        ({"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 2000, "step": 1000, "label": "m"}, "pairs": [[1, 1000], [1.2, 1200]]}),
        ({"k": "barmodel", "mode": "equal", "groups": 4, "each": 426, "unit": "g", "total": "?", "answer": 1704}, {"k": "column", "op": "x", "a": "426", "b": "4"}),
    ],
    "wedo": [
        ({"k": "barmodel", "mode": "partwhole", "whole": 2000, "parts": [200, "?"], "unit": "mL", "answer": 1800}, {"k": "barmodel", "mode": "share", "total": 1800, "groups": 6, "each": "?", "answer": 300, "unit": "mL"}),
        ({"k": "jug", "value": 250, "max": 1000, "step": 250, "unit": "mL"}, {"k": "barmodel", "mode": "partwhole", "whole": 1000, "parts": [250, 500, "?"], "unit": "mL", "answer": 250}),
        ({"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 76, "unit": "cm", "total": "?", "answer": 228}),
        ({"k": "convert", "pair": "l-ml", "rows": [3, 3.2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "L"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "ml"}, "pairs": [[3, 3000], [3.2, 3200]]}),
    ],
    "youdo": [
        ({"k": "barmodel", "mode": "partwhole", "whole": 3000, "parts": [500, "?"], "unit": "g", "answer": 2500}, {"k": "convert", "pair": "kg-g", "rows": [1, 3]}),
        ({"k": "barmodel", "mode": "equal", "groups": 3, "each": 1500, "unit": "mL", "total": "?", "answer": 4500}, {"k": "convert", "pair": "l-ml", "rows": [1, 1.5]}),
        ({"k": "paperfold", "shape": "strip", "parts": 8, "shade": 1}, {"k": "barmodel", "mode": "equal", "groups": 8, "each": 25, "unit": "m", "total": "?", "answer": 200}),
        ({"k": "barmodel", "mode": "equal", "groups": 12, "each": 350, "unit": "g", "total": "?", "answer": 4200}, {"k": "column", "op": "x", "a": "350", "b": "12"}),
        ({"k": "jug", "value": 250, "max": 1000, "step": 250, "unit": "mL"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [220, 250], "unit": "mL", "answer": 470}),
        ({"k": "convert", "pair": "kg-g", "rows": [1.2, 2]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [1200, 800], "unit": "g", "answer": 2000}),
        ({"k": "pvchart", "digits": "47.2", "cols": ["T", "O", "t"]}, {"k": "barmodel", "mode": "partwhole", "whole": 47.2, "parts": [34.5, "?"], "unit": "kg", "answer": 12.7}),
        ({"k": "barmodel", "mode": "equal", "groups": 3, "each": 120, "unit": "g", "total": "?", "answer": 360}, {"k": "ratiotable", "rows": ["kg", "g"], "pairs": [[0.36, 360], [1, 1000]], "moves": True}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "equal", "groups": 3, "each": 440, "unit": "g", "total": "?", "answer": 1320}, {"k": "convert", "pair": "kg-g", "rows": [1, 1.32]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 296, "parts": [175, "?"], "unit": "cm", "answer": 121}, {"k": "convert", "pair": "m-cm", "rows": [1, 1.75]}),
    ],
})
