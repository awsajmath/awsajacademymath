"""G3 · Measure and estimate mass and liquid volume (g, kg, ml, l). Custom CCSS lesson #30 · 3.MD.A.2.
No White Rose step exists. Sources: the CCSS standard 3.MD.A.2 (measure and estimate liquid volumes and masses of
objects using grams, kilograms and liters; solve one-step word problems about masses or volumes given in the same
units); its Essential Element EE.3.MD.2 (identify the appropriate measurement tool to solve one-step word problems
involving mass and volume) for the SPED access notes; our own problems. US spelling: gram, kilogram, milliliter, liter;
units written g, kg, mL, L (lessons/README.md "Fixed math words"; the title keeps the site's spelling).
Pictures: kitchen scales with a round dial and measuring pitchers with a scale, drawn with svg; simple object pictures."""
from lessons import SBOX, BOX, choices, lines, _gd
from defs._cc_b3 import dial, jug, icon, row, lab, bar, area

FR = lambda t: f'<p class="frame">{t}</p>'

L = dict(
    id="G3_Measure_and_estimate_mass_and_liquid_volume", warm_h=30, check_h=48,
    tools=["scale", "jug", "numberline", "barmodel"],
    grade="Grade 3",
    title="Measure and estimate mass and liquid volume (g, kg, ml, l)",
    ican="I can read scales and pitchers, and estimate mass in g or kg and liquid volume in mL or L.",
    ccss="3.MD.A.2",
    wrm="Custom CCSS lesson · #30",
    student_intro="In this lesson we will read scales and pitchers, and choose g or kg, mL or L.",
    warm4=[
        dict(q=f'<p class="big">36 + 45 = {SBOX}</p>', a="81", slide="36 + 45 = ___", strand="Add and subtract", when="fluency", calc=True),
        dict(q=f'Find the area.{area(4, 5, s=30, top="5 cm", left="4 cm")}<p class="big">{SBOX} square cm</p>', a="20 square cm",
             slide="A rectangle is 5 cm by 4 cm. Find the area.", strand="Area", when="last month"),
        dict(q=f'Find the perimeter.{area(2, 6, s=34, grid=False, top="6 cm", left="2 cm")}<p class="big">{SBOX} cm</p>', a="16 cm",
             slide="A rectangle is 6 cm by 2 cm. Find the perimeter.", strand="Perimeter", when="last week"),
        dict(q=f'<p class="big">7 × 9 = {SBOX}</p>', a="63", slide="7 × 9 = ___", strand="Multiplication", when="last term", calc=True),
    ],
    warm_domains=["Add and subtract", "Area", "Perimeter", "Multiplication"],
    prereq=[
        dict(q=f'Count in 100s.<p class="big">100, 200, {SBOX}</p>', a="300", slide="Count in 100s: 100, 200, ___"),
        dict(q=f'Find 50 more than 100.<p class="big">{SBOX}</p>', a="150", slide="Find 50 more than 100."),
        dict(q=f'Circle the heavier one.{row(lab(icon("apple", 70), "A"), lab(icon("melon", 70), "B"), gap=20)}{choices(["A", "B"])}', a="B (the melon)",
             slide="Which is heavier: A, the apple, or B, the melon?"),
    ],
    intro=dict(
        vocab=[("mass", "how heavy: grams (g), kilograms (kg)"), ("liquid volume", "how much liquid: milliliters (mL), liters (L)"),
               ("estimate", "a close answer, not exact")],
        svg=row(dial(400, r=90), jug(600, h=200, w=100, unit="mL", label_every=200), gap=30),
        rule="Find the numbers on each side of the pointer or the top of the liquid. Count the steps between them. Light things: g. Heavy things: kg. A little liquid: mL. A lot: L.",
        stem="The mass is ___ g. The liquid volume is ___ mL.",
    ),
    ido=[
        dict(prompt="Read the mass.", svg=dial(400, r=110, label_every=200), work=FR(f'{BOX} g'), a="400 g",
             notes="DO: Point to 0 at the top. Each long line is 100: count round 100, 200, 300, 400. SAY: “The pointer is on 400. The mass is 400 grams.”"),
        dict(prompt="Read the liquid volume.", svg=jug(600, unit="mL", label_every=200), work=FR(f'{BOX} mL'), a="600 mL",
             notes="SAY: “Look at the top of the water.” The labels go up in 200s. Count the long lines: 100s. “The water is at 600. The liquid volume is 600 milliliters.”"),
        dict(prompt="Circle the better estimate.",
             work=FR("A cup of water:") + choices(["250 mL", "250 L"]) + FR("A bucket of water:") + choices(["10 mL", "10 L"]), a="250 mL; 10 L",
             notes="SAY: “1 liter is a big bottle of water. 1 milliliter is a few drops.” ASK: “A cup: a little or a lot?” (a little: 250 mL.) “A bucket?” (a lot: 10 L.)"),
    ],
    wedo=[
        dict(prompt="Read the mass.", svg=dial(3, maxv=5, major=1, minor=0.5, unit="kg", r=110), work=FR(f'{BOX} kg'), a="3 kg",
             notes="Partners: find 0, count around in kg: 1, 2, 3. ASK: “What do the small lines show?” (halves.) The pointer is on 3: 3 kg."),
        dict(prompt="Read the liquid volume.", svg=jug(350, maxv=500, major=100, minor=50, unit="mL"), work=FR(f'{BOX} mL'), a="350 mL",
             notes="ASK: “Which numbers is the water between?” (300 and 400.) “What is the small line?” (350, halfway.) The liquid volume is 350 mL."),
        dict(prompt="Circle g or kg for each.", work=FR('a paper clip: <span class="pick">g</span> <span class="pick">kg</span>') + FR('a bag of rice: <span class="pick">g</span> <span class="pick">kg</span>'), a="clip: g; bag of rice: kg",
             notes="ASK: “Light or heavy?” A paper clip is about 1 gram: g. A bag of rice is heavy: kg. Hold a 1 kg bag if you have one."),
        dict(prompt="A bag of rice is 5 kg. Another bag is 3 kg. Find the total mass.", svg=None,
             work=FR(f'5 + 3 = {BOX} kg'), a="8 kg",
             notes="SAY: “Same unit, so we can add.” 5 kg + 3 kg = 8 kg. Draw a bar: parts 5 and 3, whole ?."),
    ],
    youdo=[
        dict(stars=1, prompt="Read the mass.", svg=dial(200, maxv=500, major=100, minor=50, r=110), work=FR(f'{BOX} g'), a="200 g"),
        dict(stars=1, prompt="Read the liquid volume.", svg=jug(800, unit="mL", major=200, minor=100), work=FR(f'{BOX} mL'), a="800 mL"),
        dict(stars=1, prompt="A big bottle of water. Circle the best estimate.", svg=icon("bottle", 90), work=choices(["1 mL", "10 mL", "1 L", "100 L"]), a="1 L"),
        dict(stars=2, prompt="Read the mass.", svg=dial(750, r=110, label_every=200), work=FR(f'{BOX} g'), a="750 g"),
        dict(stars=2, prompt="True or false? A school bag has a mass of about 3 g. Explain why.", svg=icon("bag", 90),
             work=FR('<span class="pick">True</span> <span class="pick">False</span>') + FR("because") + lines(1), a="False. 3 g is very light, like 3 paper clips. A school bag is about 3 kg."),
        dict(stars=2, prompt="A pitcher has 900 mL of juice. Huda pours out 350 mL. Find how much is left.", svg=bar([(350, "350"), (550, "?", "#e6e9ee")], whole="900 mL", w=300, h=58),
             work=FR(f'{BOX} mL'), a="900 − 350 = 550 mL"),
        dict(stars=3, prompt="Sara buys 4 bags of flour. Each bag is 2 kg. She uses 3 kg. How much flour is left?", svg=row(*[lab(icon("bag", 64), "2 kg") for _ in range(4)], gap=12),
             work=FR(f'{BOX} kg'), a="4 × 2 = 8 kg. 8 − 3 = 5 kg.", multistep=True),
        dict(stars=3, prompt="Share 20 L of water equally into 4 buckets. Find the water in each bucket.", svg=row(*[icon("bucket", 64) for _ in range(4)], gap=12),
             work=FR(f'{BOX} ÷ {BOX} = {BOX} L'), a="20 ÷ 4 = 5 L"),
    ],
    exit=[
        dict(prompt="Read the mass.", svg=dial(450, maxv=500, major=100, minor=50, r=110), work=FR(f'{BOX} g'), a="450 g"),
        dict(prompt="Circle the better estimate for the mass of a melon.", svg=icon("melon", 80), work=choices(["2 g", "2 kg"]), a="2 kg"),
    ],
)
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][2]), dict(low=L["warm4"][1], high=L["warm4"][3])]

# ---------- custom guide (Guide D format), 3.MD.A.2 / EE.3.MD.2, keyed to problem types ----------
L["guide_src"] = "Our custom guide (Guide D format) · 3.MD.A.2"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We read scales for mass and pitchers for liquid volume, and estimate with the right unit: “The mass is ___ g. The liquid volume is ___ mL.”</p>
<div class="dnm"><b>Do not miss:</b> find what each small line is worth before reading. Mass: g or kg (a scale). Liquid volume: mL or L (a pitcher).</div>
<h4>Key model</h4><p>A kitchen scale (round dial) and a measuring pitcher, plus real objects to hold: a paper clip (about 1 g), a 1 kg bag, a 1 L bottle.</p>
<h4>Avoid</h4><p>Converting units (Grade 4). Say “mass”, not “weight”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, 4 minutes: 1 and 2 first, then 3 and 4. Add (fluency), area (last month), perimeter (last week), 7 × 9 (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in 100s: 300.</li><li>50 more than 100: 150.</li><li>The melon is heavier.</li></ul>
<div class="dnm"><b>Gate:</b> if counting in 50s is not secure, count in 50s on a number line before reading the scales.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>mass</b> = how heavy: grams (g), kilograms (kg)</li><li><b>liquid volume</b> = how much liquid: milliliters (mL), liters (L)</li><li><b>estimate</b> = a close answer, not exact</li></ul>
<h4>Teacher words</h4><ul><li>“What is each small line worth?”</li><li>“Light or heavy? A little or a lot?”</li><li>“Same unit: we can add or subtract.”</li></ul>
<h4>Routine</h4><p>Find 0, find the labels, work out the small lines, read the pointer or the top of the liquid, say the unit.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A dial in 100s: 400 g.</li><li>A pitcher labeled in 200s: 600 mL.</li><li>Estimate: a cup is 250 mL, a bucket is 10 L.</li></ol>
<h4>Watch for</h4><ul><li><b>Reading the next label, not the pointer:</b> “Where is the pointer exactly?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says what the small lines are worth, partner B reads the scale.</p>
<h4>Watch for</h4><ul><li><b>350 read as 3.5 or 305:</b> “Halfway between 300 and 400 is 350.”</li><li><b>g for heavy things:</b> “Lift it. Light: g. Heavy: kg.”</li></ul>
<h4>If stuck</h4><p>Real scales and pitchers: weigh classroom objects and pour water (EE.3.MD.2: choose the tool first).</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. A scale, a pitcher and a 1 L bottle at the front.</p>
<h4>Skip if overloaded</h4><p>Protect: read a scale in 100s, read a pitcher, choose g or kg. Leave the ★★★ word problems until reading is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>450 g. Shows: reads a dial between the labels (small lines are 50 g).</li><li>2 kg. Shows: estimates mass with the right unit.</li></ul>
<h4>Show call</h4><p>“Dana says a school bag is 3 g.” (No: a paper clip is about 1 g. 3 kg makes sense.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The mass is ___ g.” “The liquid volume is ___ mL.” “I chose kg because it is heavy.”</p><h4>Support</h4><p>Kitchen scale, measuring pitcher, 1 kg bag, 1 L bottle, paper clips.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 problems from earlier lessons.",
                      point="Warm-up is review, not new learning. Boxes 1 and 2 first, then 3 and 4.",
                      steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
                      ell="Read each box aloud once. Point to the key word: area, perimeter.",
                      tier2="Square tiles for box 2; trace around the sides for box 3; count in 7s or 9s for box 4.",
                      watch="Mixing area and perimeter. Response: “Area: count the squares inside. Perimeter: add the sides.”")
L["learn_guide"] = _gd(intro="In this lesson we will read scales and pitchers, and choose g or kg, mL or L.",
                       point="A scale is a number line: find what each small line is worth, then read where the pointer or liquid stops. Grams and milliliters are small; kilograms and liters are big.",
                       ell="Pre-teach 3 words: mass (lift and feel), liquid volume (pour), estimate (“about”). Show g, kg, mL, L on cards.",
                       student="“The mass is ___ g. The liquid volume is ___ mL.” Rehearse: choral, partner, alone.",
                       tier2="EE.3.MD.2 (choose the tool): show a scale and a pitcher. “Mass: scale. Liquid: pitcher.” Sort real objects before reading.")
SC = lambda v, mx=1000, u="g": {"k": "scale", "mode": "dial", "value": v, "max": mx, "step": (1 if u == "kg" else 100), "minor": 2, "unit": u}
JG = lambda ml: {"k": "jug", "value": ml, "max": (500 if ml <= 500 else 1000), "step": 100, "minor": 2, "unit": "mL"}
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count in 100s.", steps=["100, 200.", "Next: 300."], tools=[{"k": "numberline", "from": 0, "to": 500, "step": 100, "labels": "all"}],
        point="Each jump adds 1 hundred.", ell="Choral count with a clap.", tier2="Count hundred flats.", watch="Writing 201. Response: “Count in 100s.”"),
    _gd(intro="In this problem we find 50 more than 100.", steps=["Start at 100.", "Add 50: 150."], tools=[{"k": "numberline", "from": 0, "to": 300, "step": 50, "labels": "all"}],
        point="50 more than 100: half of the next hundred.", ell="Frame: “After 100 comes ___.”", tier2="Count 50 dh coins: 50, 100, 150.",
        watch="Writing 101 or 200. Response: “Add 50.”", stuck="Gate: if counting in 50s is not secure, practice it on a number line first."),
    _gd(intro="In this problem we find the heavier one.", steps=["Look at both.", "A melon is bigger and heavier.", "Circle B."], tools=[SC(1, 5, "kg")],
        point="A heavier thing has more mass; a melon is heavier than an apple.", ell="Forced choice: “apple or melon?”", tier2="Hold real objects in each hand.", watch="Choosing by color. Response: “Which is harder to lift?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we read the mass on a scale.", steps=["Find 0 at the top.", "Each long line is 100.", "Count around: 100, 200, 300, 400.", "Say: “400 grams.”"],
        tools=[SC(400)], point="The big lines go up in 100s, so count the 100s to the pointer.", say="“Where is the pointer?”", student="“The mass is 400 g.”",
        ell="Point to g: “grams.”", tier2="Trace around the dial with a finger from 0.", watch="Reading 500 (next label). Response: “Is the pointer on 500?”"),
    _gd(intro="In this problem we read the liquid volume in a pitcher.", steps=["Look at the top of the water.", "Labels go up in 200s.", "Each long line is 100.", "Say: “600 milliliters.”"],
        tools=[JG(600)], point="The labels go up in 200s with lines between: each line is 100 mL.", say="“What is each line worth?”", student="“The liquid volume is 600 mL.”",
        ell="Point to mL: “milliliters.”", tier2="Pour water into a real pitcher to 600.", watch="Reading 500 or 700. Response: “Count the lines: 400, 500, 600.”"),
    _gd(intro="In this problem we choose the better estimate.", steps=["A cup holds a little: mL.", "250 mL.", "A bucket holds a lot: L.", "10 L."],
        tools=[JG(250)], point="Compare with things we know: a cup is small (mL); a bucket holds a lot (L).", say="“A little or a lot?”", student="“A cup is about 250 mL.”",
        ell="Gesture: small cup hands for mL, big arms for L.", tier2="Show a 1 L bottle and a 5 mL spoon.", watch="Choosing 250 L. Response: “250 big bottles in one cup?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we read a scale in kg.", steps=["Find 0.", "Count in kg: 1, 2, 3.", "Small lines are halves.", "The pointer is on 3: 3 kg."], tools=[SC(3, 5, "kg")],
        point="The dial goes up in 1s with a line halfway: count kilograms to the pointer.", student="“The mass is 3 kg.”", ell="Partners point and count.", tier2="Lift a 1 kg bag.", watch="Reading 2.5. Response: “Is the pointer on the long line?”"),
    _gd(intro="In this problem we read 350 mL.", steps=["The water is between 300 and 400.", "The small line is halfway: 350.", "Say: “350 mL.”"], tools=[JG(350)],
        point="Each small line is 50 mL (halfway between 100s): 300 and 1 small line.", student="“The liquid volume is 350 mL.”", ell="Frame: “It is between ___ and ___.”", tier2="Count the small lines in 50s.",
        watch="Reading 305. Response: “Halfway between 300 and 400 is 350.”"),
    _gd(intro="In this problem we choose g or kg.", steps=["A clip is light: g.", "A bag of rice is heavy: kg."], tools=[SC(1, 1000, "g"), SC(5, 10, "kg")],
        point="A clip is very light (grams); a bag of rice is heavy (kilograms).", student="“A clip is about 1 g.”", ell="Forced choice: “light or heavy?”", tier2="Hold a clip and a 1 kg bag.",
        watch="kg for the clip. Response: “Is it heavy?”"),
    _gd(intro="In this problem we add 2 masses.", steps=["Both are in kg.", "5 + 3 = 8.", "Say: “8 kg.”"], tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 3], "answer": 8, "unit": "kg"}],
        point="Both masses are in kg, so we can add them.", student="“The total mass is 8 kg.”", ell="Frame: “The total mass is ___ kg.”", tier2="Count on fingers.",
        watch="Writing 8 g. Response: “The unit stays kg.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we read the mass.", steps=["Find 0.", "Count in 100s to the pointer.", "200 g."], tools=[SC(200, 500)], point="Count the 100s to the pointer.",
        tell="“Start at 0.”", ell="Frame: “The mass is ___ g.”", tier2="Trace the dial with a finger.", watch="Reading 300. Response: “Is the pointer on 300?”"),
    _gd(intro="In this problem we read the liquid volume.", steps=["Find the top of the water.", "Labels go up in 200s.", "800 mL."], tools=[JG(800)], point="Each line is 100 mL: count up to the top of the liquid.",
        tell="“Look at the top of the water.”", ell="Frame: “The liquid volume is ___ mL.”", tier2="Count the lines.", watch="Reading 700. Response: “Count again.”"),
    _gd(intro="In this problem we estimate a big bottle.", steps=["A big bottle holds a lot: L, not mL.", "100 L would fill a bath: too much.", "Circle 1 L."], tools=[JG(1000)],
        point="1 L is about a big bottle; 1 mL is a few drops; 100 L fills a bath. Compare with things we know.",
        tell="“1 mL is a few drops. 1 L is a big bottle.”", ell="Read each choice aloud. Frame: “A big bottle is about ___.”", tier2="Show a real 1 L bottle and a dropper; cross out 2 choices first.",
        watch="Choosing 100 L (big bottle, big number). Response: “Would 100 big bottles fit in it?”"),
    _gd(intro="In this problem we read a mass between labels.", steps=["The pointer is between 700 and 800.", "The small line is 50.", "750 g."], tools=[SC(750)],
        point="★★ Each small line is worth 50 g: find the 100s, then 1 small line more.", tell="“What is the small line worth?”", ell="Frame: “It is between ___ and ___.”", tier2="Count in 50s from 700.",
        watch="Reading 705. Response: “Halfway between 700 and 800.”"),
    _gd(intro="In this problem we check an estimate.", steps=["A paper clip is about 1 g.", "3 g is 3 paper clips: very light.", "A school bag is heavy: kg.", "False: about 3 kg."],
        tools=[SC(3, 5, "kg")], point="★★ Grams are for light things, kilograms for heavy things; a bag is heavy, so 3 kg makes sense, not 3 g.",
        tell="“Think: light or heavy? Then decide. Write why.”", ell="Frame: “It is false because ___.”", tier2="Hold 3 paper clips and a school bag.",
        watch="Circling true (3 is a small number). Response: “Is a bag as light as 3 paper clips?”"),
    _gd(intro="In this problem we find the juice that is left.", steps=["Same unit: subtract.", "900 − 350 = 550.", "Say: “550 mL.”"],
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": 900, "parts": [350, "?"], "answer": 550, "unit": "mL"}], point="★★ The liquid poured out is a part of 900 mL; what is left is the other part.",
        tell="“Pours out: less is left.”", ell="Frame: “___ mL is left.”", tier2="Number line in 50s.", watch="Writing 1,250 (adds). Response: “Pours OUT.”"),
    _gd(intro="In this problem Sara buys and uses flour.", steps=["Step 1: 4 bags of 2 kg: 4 × 2 = 8 kg.", "Step 2: she uses 3 kg: 8 − 3 = 5 kg.", "5 kg is left."],
        tools=[{"k": "barmodel", "mode": "equal", "groups": 4, "each": 2, "total": "?", "answer": 8, "unit": "kg"}],
        point="★★★ Two steps: equal bags make a total (multiply), then using some leaves less (subtract).", student="“5 kg of flour is left.”",
        tell="“Step 1: find the total. Step 2: take away. Use the grid.”", ell="Frame: “Step 1: ___ kg. Step 2: ___ kg is left.”", tier2="Count in 2s on the bags, then count back 3.",
        watch="Stopping at 8 kg. Response: “She uses 3 kg. What is left?”", reveals="Plans 2 steps with a measure. Skip if overloaded."),
    _gd(intro="In this problem we share 20 L into 4 buckets.", steps=["Share equally: divide.", "20 ÷ 4 = 5 L."], tools=[{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5, "unit": "L"}],
        point="★★★ 20 L shared into 4 equal buckets: 20 ÷ 4.", student="“Each bucket has 5 L.”", tell="“Shared equally: divide.”", ell="Frame: “Each bucket has ___ L.”", tier2="Share 20 counters into 4 groups.",
        watch="Writing 16 (subtracts 4). Response: “Shared into 4 groups.”", reveals="One-step ÷ with a measure."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we read the mass.", steps=["Find 0.", "Count in 100s to 400.", "The small line is 50: 450 g."], tools=[SC(450, 500)],
        point="The pointer is between 400 and 500 on the halfway line, and each small line is 50 g: 450 g.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Reading 405 or 500. Note who reads the next label.", reveals="Reads a scale between the labels."),
    _gd(intro="In this problem we estimate the mass of a melon.", steps=["A melon is heavy to lift.", "Heavy: kg.", "Circle 2 kg."], tools=[SC(2, 5, "kg")],
        point="A melon is heavy, so we use kilograms; 2 g is as light as 2 paper clips.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Choosing 2 g. Note it for tomorrow.", reveals="Estimates mass with the right unit."),
]): p["guide"] = g

# ---------- Visual / concrete support card for every problem, warm-up guides with tools (26 Nov) ----------
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
RD = lambda v, u, step, tool: S([f"Use a real scale or pitcher. Find 0.", f"Count the long lines in {step}s with a finger.", f"Stop at the pointer or the top of the liquid: {v} {u}."],
                                [f"Draw the scale as a number line from 0.", f"Mark every {step}.", f"Mark {v} {u}."],
                                f"“A scale is a number line. Find what each line is worth, then count to {v}.”", "Say what the small lines are worth before reading.", [tool])
SUP = {
    "prereq": [
        S(["Count hundred flats: 100, 200, 300."], ["Draw a number line in 100s. Jump 100 each time."], "“Each jump is 1 hundred.”", "Count in 1s: 1, 2, 3, then in 100s.",
          [{"k": "numberline", "from": 0, "to": 500, "step": 100, "labels": "all"}]),
        S(["Put down 100 dh.", "Add a 50 dh coin.", "Count: 150."], ["Draw a number line in 50s.", "Jump 50 from 100."], "“50 more than 100 is 150.”", "Count in 50s: 50, 100, 150.",
          [{"k": "numberline", "from": 0, "to": 300, "step": 50, "jumps": [[100, 150, "+50"]]}]),
        S(["Hold an apple in one hand and a melon in the other.", "Which hand goes down?"], ["Draw a balance scale.", "The heavier side goes down."], "“Heavier means more mass.”",
          "Use a balance scale.", [{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["ball"]}]),
    ],
    "ido": [RD(400, "g", 100, SC(400)), RD(600, "mL", 100, JG(600)),
            S(["Pour a cup of water into a 1 L bottle: it fills only a part.", "Fill a bucket with bottles: many liters."], ["Draw a cup and a bucket.", "Write mL by the cup and L by the bucket."],
              "“A little liquid: mL. A lot of liquid: L.”", "Hold a 1 L bottle as the benchmark.", [JG(250)])],
    "wedo": [RD(3, "kg", 1, SC(3, 5, "kg")), RD(350, "mL", 50, JG(350)),
             S(["Hold a paper clip: very light.", "Lift a bag of rice: heavy."], ["Sort pictures into 2 boxes: g and kg."], "“Light: grams. Heavy: kilograms.”",
               "Compare with a 1 kg bag.", [SC(1, 1000, "g"), SC(5, 10, "kg")]),
             S(["Put a 5 kg bag and a 3 kg bag on a scale together.", "Read: 8 kg."], ["Draw a bar: parts 5 and 3, whole ?.", "Add: 8 kg."], "“Same unit, so we add.”",
               "Count on 3 from 5.", [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 3], "answer": 8, "unit": "kg"}])],
    "youdo": [RD(200, "g", 100, SC(200, 500)), RD(800, "mL", 200, JG(800)),
              S(["Hold a 1 L bottle.", "Show 1 mL with a dropper: a few drops."], ["Draw a big bottle.", "Cross out the choices that are too small or too big."],
                "“A big bottle holds about 1 L.”", "Cross out 2 choices first.", [JG(1000)]),
              RD(750, "g", 50, SC(750)),
              S(["Hold 3 paper clips: about 3 g.", "Lift a school bag: much heavier."], ["Draw 3 paper clips and a bag.", "Write g by the clips and kg by the bag."],
                "“3 g is as light as 3 paper clips. A bag is about 3 kg.”", "Weigh a bag on a bathroom scale.", [SC(3, 5, "kg")]),
              S(["Pour 900 mL of water into a pitcher.", "Pour out 350 mL into a cup.", "Read the pitcher: 550 mL."], ["Draw a bar of 900 with a part of 350.", "Find the other part: 550."],
                "“Pour out: what is left is the other part.”", "Count on from 350 to 900.", [{"k": "barmodel", "mode": "partwhole", "whole": 900, "parts": [350, "?"], "answer": 550, "unit": "mL"}]),
              S(["Put 4 bags of 2 kg on a scale: 8 kg.", "Take off 3 kg.", "Read: 5 kg."], ["Draw 4 bars of 2 kg.", "Cross out 3 kg.", "Count what is left."],
                "“Step 1: the total. Step 2: take away.”", "Count in 2s: 2, 4, 6, 8.", [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 2, "total": "?", "answer": 8, "unit": "kg"}]),
              S(["Share 20 counters (liters) into 4 cups.", "Count 1 cup: 5."], ["Draw a bar of 20 in 4 equal parts.", "Write 5 in each part."], "“Shared equally: 20 ÷ 4 = 5.”",
                "Count in 4s to 20.", [{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5, "unit": "L"}])],
    "exit": [RD(450, "g", 50, SC(450, 500)),
             S(["Lift a melon or a 2 kg bag: heavy.", "Hold 2 paper clips: very light."], ["Draw a melon and 2 paper clips. Write kg and g."], "“Heavy: kilograms.”",
               "Exit ticket: support only after the student tries alone.", [SC(2, 5, "kg")])],
}
for _sec, _ss in SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = _p["guide"] + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we add.", steps=["Ones: 6 + 5 = 11. Exchange 10 ones for 1 ten.", "Tens: 3 + 4 + 1 = 8 tens.", "Write 81."], point="11 ones is 1 ten and 1 one, so we exchange.",
        ell="Frame: “36 + 45 = ___.”", tier2="Give base 10.", watch="Writing 711. Response: “11 ones: exchange 10 ones for 1 ten.”",
        tools=[{"k": "column", "op": "+", "a": 36, "b": 45}, {"k": "numberline", "from": 30, "to": 90, "step": 5, "jumps": [[36, 76, "+40"], [76, 81, "+5"]]}],
        support=S(["Make 36 and 45 with base 10.", "Put the ones together: 11. Exchange 10 for a ten.", "Count: 8 tens and 1 one."], ["Jump + 40 from 36 to 76.", "Jump + 5 to 81."],
                  "“Ten ones make 1 ten.”", "Add 36 + 40 first.", [{"k": "column", "op": "+", "a": 36, "b": 45}])),
    _gd(intro="In this box we find the area.", steps=["4 rows.", "5 squares in each row.", "4 × 5 = 20 square cm."], point="Area is rows × squares in each row: 4 × 5 = 20.",
        ell="Frame: “The area is ___ square cm.”", tier2="Give square tiles.", watch="Writing 18 (perimeter). Response: “Area: the squares inside.”",
        tools=[{"k": "array", "rows": 4, "cols": 5, "showTotal": True}],
        support=S(["Cover the rectangle with 20 square tiles: 4 rows of 5."], ["Count the squares by rows: 5, 10, 15, 20."], "“4 rows of 5 squares.”", "Count 1 by 1 to check.",
                  [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}])),
    _gd(intro="In this box we find the perimeter.", steps=["Add all 4 sides.", "6 + 2 + 6 + 2 = 16.", "Write 16 cm."], point="Perimeter is the distance all around: add all 4 sides.",
        ell="Frame: “The perimeter is ___ cm.”", tier2="Trace around the sides with a finger.", watch="Writing 12 (area) or 8 (2 sides). Response: “All 4 sides.”",
        tools=[{"k": "grid", "cols": 6, "rows": 2}],
        support=S(["Lay a string all around the rectangle.", "Measure the string: 16 cm."], ["Write the length on every side.", "Add: 6 + 2 + 6 + 2."], "“Go all the way around.”",
                  "Check off each side as you add it.", [{"k": "grid", "cols": 6, "rows": 2}])),
    _gd(intro="In this box we multiply.", steps=["7 × 9: use 7 × 10 = 70.", "Take away 1 group of 7: 63."], point="9 is 1 less than 10, so 7 × 9 is 7 × 10 take away 7.",
        ell="Frame: “7 × 9 = ___.”", tier2="Give a multiplication chart.", watch="Writing 16 (7 + 9). Response: “7 groups of 9.”",
        tools=[{"k": "multchart", "col": 9, "hit": [7, 9]}, {"k": "array", "rows": 7, "cols": 10, "split": 9, "showTotal": True}],
        support=S(["Make 7 rows of 10 counters: 70.", "Take 1 counter from each row: 63."], ["Draw 7 rows of 9 dots.", "Count in 9s."], "“7 × 10 is 70, take away 7.”", "Count in 7s 9 times.",
                  [{"k": "array", "rows": 7, "cols": 9, "showTotal": True}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "base10", "a": 36, "b": 45, "op": "+", "cols": ["T", "O"]}, {"k": "column", "op": "+", "a": 36, "b": 45}, {"k": "numberline", "from": 30, "to": 90, "step": 5, "jumps": [[36, 76, "+40"], [76, 81, "+5"]]}],
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "countingstick", "step": 5, "ask": [4]}, {"k": "multchart", "col": 5, "hit": [4, 5]}],
        [{"k": "grid", "cols": 6, "rows": 2}, {"k": "areatiles", "cols": 6, "rows": 2}, {"k": "geoboard", "size": 6}],
        [{"k": "array", "rows": 7, "cols": 10, "split": 9, "showTotal": True}, {"k": "countingstick", "step": 9, "ask": [7]}, {"k": "multchart", "col": 9, "hit": [7, 9]}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 500, "step": 100, "labels": "all"}, {"k": "estimateline", "from": 0, "to": 500, "half": True, "ticks": "none"}],
        [{"k": "numberline", "from": 0, "to": 300, "step": 50, "labels": "all"}, {"k": "estimateline", "from": 0, "to": 300, "half": True, "ticks": "none"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [100, 50], "answer": 150}],
        [{"k": "scale", "mode": "dial", "value": 1, "max": 5, "step": 1, "minor": 2, "unit": "kg"}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": [0, 1, 2, 3, 4, 5], "marks": [{"at": 1, "show": "?", "answer": 1}], "label": "kg"}, {"k": "balance", "left": ["apple"], "right": ["ball"]}],
    ],
    "ido": [
        [{"k": "scale", "mode": "dial", "value": 400, "max": 1000, "step": 100, "minor": 2, "unit": "g"}, {"k": "numberline", "from": 0, "to": 1000, "step": 50, "labels": [0, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], "marks": [{"at": 400, "show": "?", "answer": 400}], "label": "g"}],
        [{"k": "jug", "value": 600, "max": 1000, "step": 100, "minor": 2, "unit": "mL"}, {"k": "numberline", "from": 0, "to": 1000, "step": 50, "labels": [0, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], "marks": [{"at": 600, "show": "?", "answer": 600}], "label": "mL"}],
        [{"k": "jug", "value": 250, "max": 500, "step": 100, "minor": 2, "unit": "mL"}, {"k": "numberline", "from": 0, "to": 500, "step": 50, "labels": [0, 100, 200, 300, 400, 500], "marks": [{"at": 250, "show": "?", "answer": 250}], "label": "mL"}],
    ],
    "wedo": [
        [{"k": "scale", "mode": "dial", "value": 3, "max": 5, "step": 1, "minor": 2, "unit": "kg"}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": [0, 1, 2, 3, 4, 5], "marks": [{"at": 3, "show": "?", "answer": 3}], "label": "kg"}],
        [{"k": "jug", "value": 350, "max": 500, "step": 100, "minor": 2, "unit": "mL"}, {"k": "numberline", "from": 0, "to": 500, "step": 50, "labels": [0, 100, 200, 300, 400, 500], "marks": [{"at": 350, "show": "?", "answer": 350}], "label": "mL"}],
        [{"k": "scale", "mode": "dial", "value": 1, "max": 1000, "step": 100, "minor": 2, "unit": "g"}, {"k": "numberline", "from": 0, "to": 1000, "step": 50, "labels": [0, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], "marks": [{"at": 1, "show": "?", "answer": 1}], "label": "g"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 3], "answer": 8, "unit": "kg"}, {"k": "barbuilder", "story": "A bag of rice is 5 kg. Another bag is 3 kg. Find the total mass.", "target": {"mode": "partwhole", "whole": "?", "parts": [5, 3], "answer": 8, "unit": "kg"}}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "ends", "jumps": [[0, 5, "+5"], [5, 8, "+3"]], "label": "kg"}],
    ],
    "youdo": [
        [{"k": "scale", "mode": "dial", "value": 200, "max": 500, "step": 100, "minor": 2, "unit": "g"}, {"k": "numberline", "from": 0, "to": 500, "step": 50, "labels": [0, 100, 200, 300, 400, 500], "marks": [{"at": 200, "show": "?", "answer": 200}], "label": "g"}],
        [{"k": "jug", "value": 800, "max": 1000, "step": 100, "minor": 2, "unit": "mL"}, {"k": "numberline", "from": 0, "to": 1000, "step": 50, "labels": [0, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], "marks": [{"at": 800, "show": "?", "answer": 800}], "label": "mL"}],
        [{"k": "jug", "value": 1000, "max": 1000, "step": 100, "minor": 2, "unit": "mL"}, {"k": "numberline", "from": 0, "to": 1000, "step": 50, "labels": [0, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], "marks": [{"at": 1000, "show": "?", "answer": 1000}], "label": "mL"}],
        [{"k": "scale", "mode": "dial", "value": 750, "max": 1000, "step": 100, "minor": 2, "unit": "g"}, {"k": "numberline", "from": 0, "to": 1000, "step": 50, "labels": [0, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], "marks": [{"at": 750, "show": "?", "answer": 750}], "label": "g"}],
        [{"k": "scale", "mode": "dial", "value": 3, "max": 5, "step": 1, "minor": 2, "unit": "kg"}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": [0, 1, 2, 3, 4, 5], "marks": [{"at": 3, "show": "?", "answer": 3}], "label": "kg"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 900, "parts": [350, "?"], "answer": 550, "unit": "mL"}, {"k": "barbuilder", "story": "A pitcher has 900 mL of juice. Huda pours out 350 mL. Find how much is left.", "target": {"mode": "partwhole", "whole": 900, "parts": [350, "?"], "answer": 550, "unit": "mL"}}, {"k": "numberline", "from": 0, "to": 900, "step": 50, "labels": "ends", "jumps": [[0, 350, "+350"], [350, 900, "+550"]], "label": "mL"}],
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 2, "total": "?", "answer": 8, "unit": "kg"}, {"k": "array", "rows": 4, "cols": 2, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 2, "total": "?", "answer": 8}],
        [{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5, "unit": "L"}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "sharemat", "total": 20, "groups": 4, "mode": "share", "answer": 5}],
    ],
    "exit": [
        [{"k": "scale", "mode": "dial", "value": 450, "max": 500, "step": 100, "minor": 2, "unit": "g"}, {"k": "numberline", "from": 0, "to": 500, "step": 50, "labels": [0, 100, 200, 300, 400, 500], "marks": [{"at": 450, "show": "?", "answer": 450}], "label": "g"}],
        [{"k": "scale", "mode": "dial", "value": 2, "max": 5, "step": 1, "minor": 2, "unit": "kg"}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": [0, 1, 2, 3, 4, 5], "marks": [{"at": 2, "show": "?", "answer": 2}], "label": "kg"}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "column", "op": "+", "a": 36, "b": 45}, {"k": "base10", "a": 36, "b": 45, "op": "+", "cols": ["T", "O"]}),
        ({"k": "areatiles", "cols": 5, "rows": 4}, {"k": "grid", "cols": 5, "rows": 4}),
        ({"k": "perimeter", "sides": [6, 2, 6, 2], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 6, "rows": 2}),
        ({"k": "array", "rows": 7, "cols": 10, "split": 9, "showTotal": True}, {"k": "array", "rows": 7, "cols": 10, "split": 9, "showTotal": True}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 500, "step": 100, "labels": "all"}, {"k": "numberline", "from": 0, "to": 500, "step": 100, "labels": "all"}),
        ({"k": "numberline", "from": 0, "to": 300, "step": 50, "jumps": [[100, 150, "+50"]]}, {"k": "numberline", "from": 0, "to": 300, "step": 50, "labels": "all"}),
        ({"k": "scale", "mode": "balance", "left": ["apple"], "right": ["ball"]}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": [0, 1, 2, 3, 4, 5], "marks": [{"at": 1, "show": "?", "answer": 1}], "label": "kg"}),
    ],
    "ido": [
        ({"k": "scale", "mode": "dial", "value": 400, "max": 1000, "step": 100, "minor": 2, "unit": "g"}, {"k": "numberline", "from": 0, "to": 1000, "step": 50, "labels": [0, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], "marks": [{"at": 400, "show": "?", "answer": 400}], "label": "g"}),
        ({"k": "jug", "value": 600, "max": 1000, "step": 100, "minor": 2, "unit": "mL"}, {"k": "numberline", "from": 0, "to": 1000, "step": 50, "labels": [0, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], "marks": [{"at": 600, "show": "?", "answer": 600}], "label": "mL"}),
        ({"k": "jug", "value": 250, "max": 500, "step": 100, "minor": 2, "unit": "mL"}, {"k": "numberline", "from": 0, "to": 500, "step": 50, "labels": [0, 100, 200, 300, 400, 500], "marks": [{"at": 250, "show": "?", "answer": 250}], "label": "mL"}),
    ],
    "wedo": [
        ({"k": "scale", "mode": "dial", "value": 3, "max": 5, "step": 1, "minor": 2, "unit": "kg"}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": [0, 1, 2, 3, 4, 5], "marks": [{"at": 3, "show": "?", "answer": 3}], "label": "kg"}),
        ({"k": "jug", "value": 350, "max": 500, "step": 100, "minor": 2, "unit": "mL"}, {"k": "numberline", "from": 0, "to": 500, "step": 50, "labels": [0, 100, 200, 300, 400, 500], "marks": [{"at": 350, "show": "?", "answer": 350}], "label": "mL"}),
        ({"k": "scale", "mode": "dial", "value": 1, "max": 1000, "step": 100, "minor": 2, "unit": "g"}, {"k": "numberline", "from": 0, "to": 1000, "step": 50, "labels": [0, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], "marks": [{"at": 1, "show": "?", "answer": 1}], "label": "g"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 3], "answer": 8, "unit": "kg"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 3], "answer": 8, "unit": "kg"}),
    ],
    "youdo": [
        ({"k": "scale", "mode": "dial", "value": 200, "max": 500, "step": 100, "minor": 2, "unit": "g"}, {"k": "numberline", "from": 0, "to": 500, "step": 50, "labels": [0, 100, 200, 300, 400, 500], "marks": [{"at": 200, "show": "?", "answer": 200}], "label": "g"}),
        ({"k": "jug", "value": 800, "max": 1000, "step": 100, "minor": 2, "unit": "mL"}, {"k": "numberline", "from": 0, "to": 1000, "step": 50, "labels": [0, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], "marks": [{"at": 800, "show": "?", "answer": 800}], "label": "mL"}),
        ({"k": "jug", "value": 1000, "max": 1000, "step": 100, "minor": 2, "unit": "mL"}, {"k": "numberline", "from": 0, "to": 1000, "step": 50, "labels": [0, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], "marks": [{"at": 1000, "show": "?", "answer": 1000}], "label": "mL"}),
        ({"k": "scale", "mode": "dial", "value": 750, "max": 1000, "step": 100, "minor": 2, "unit": "g"}, {"k": "numberline", "from": 0, "to": 1000, "step": 50, "labels": [0, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], "marks": [{"at": 750, "show": "?", "answer": 750}], "label": "g"}),
        ({"k": "scale", "mode": "dial", "value": 3, "max": 5, "step": 1, "minor": 2, "unit": "kg"}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": [0, 1, 2, 3, 4, 5], "marks": [{"at": 3, "show": "?", "answer": 3}], "label": "kg"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 900, "parts": [350, "?"], "answer": 550, "unit": "mL"}, {"k": "barmodel", "mode": "partwhole", "whole": 900, "parts": [350, "?"], "answer": 550, "unit": "mL"}),
        ({"k": "equalgroups", "groups": 4, "each": 2, "total": "?", "answer": 8}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 2, "total": "?", "answer": 8, "unit": "kg"}),
        ({"k": "sharemat", "total": 20, "groups": 4, "mode": "share", "answer": 5}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5, "unit": "L"}),
    ],
    "exit": [
        ({"k": "scale", "mode": "dial", "value": 450, "max": 500, "step": 100, "minor": 2, "unit": "g"}, {"k": "numberline", "from": 0, "to": 500, "step": 50, "labels": [0, 100, 200, 300, 400, 500], "marks": [{"at": 450, "show": "?", "answer": 450}], "label": "g"}),
        ({"k": "scale", "mode": "dial", "value": 2, "max": 5, "step": 1, "minor": 2, "unit": "kg"}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": [0, 1, 2, 3, 4, 5], "marks": [{"at": 2, "show": "?", "answer": 2}], "label": "kg"}),
    ],
})

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('exit', 0), ('wedo', 0), ('wedo', 1), ('youdo', 0), ('youdo', 1)], 46, 150)
