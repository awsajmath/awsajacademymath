"""G3 · Measure and estimate mass and liquid volume (g, kg, ml, l). Custom CCSS lesson #30 · 3.MD.A.2.
No White Rose step exists. Sources: the CCSS standard 3.MD.A.2 (measure and estimate liquid volumes and masses of
objects using grams, kilograms and liters; solve one-step word problems about masses or volumes given in the same
units); its Essential Element EE.3.MD.2 (identify the appropriate measurement tool to solve one-step word problems
involving mass and volume) for the SPED access notes; our own problems. US spelling: gram, kilogram, milliliter, liter;
units written g, kg, mL, L (lessons/README.md "Fixed math words"; the title keeps the site's spelling).
Pictures: kitchen scales with a round dial and measuring jugs with a scale, drawn with svg; simple object pictures."""
from lessons import SBOX, BOX, choices, lines, _gd
from defs._cc_b3 import dial, jug, icon, row, lab, bar, area

FR = lambda t: f'<p class="frame">{t}</p>'

L = dict(
    id="G3_Measure_and_estimate_mass_and_liquid_volume", warm_h=30, check_h=48,
    tools=["scale", "jug", "numberline", "barmodel"],
    grade="Grade 3",
    title="Measure and estimate mass and liquid volume (g, kg, ml, l)",
    ican="I can read scales and jugs, and estimate mass in g or kg and liquid volume in mL or L.",
    ccss="3.MD.A.2",
    wrm="Custom CCSS lesson · #30",
    student_intro="In this lesson we will read scales and jugs, and choose g or kg, mL or L.",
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
        dict(q=f'Count in 100s.<p class="big">100, 200,</p><p class="big">{SBOX}</p>', a="300", slide="Count in 100s: 100, 200, ___"),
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
        dict(prompt="Read the mass.", svg=dial(400, r=100, label_every=100), work=FR(f'{BOX} g'), a="400 g",
             notes="DO: Point to 0 at the top. Each long line is 100: count round 100, 200, 300, 400. SAY: “The pointer is on 400. The mass is 400 grams.”"),
        dict(prompt="Read the liquid volume.", svg=jug(600, unit="mL", label_every=200), work=FR(f'{BOX} mL'), a="600 mL",
             notes="SAY: “Look at the top of the water.” The labels go up in 200s. Count the long lines: 100s. “The water is at 600. The liquid volume is 600 milliliters.”"),
        dict(prompt="Circle the better estimate.",
             work=FR("A cup of water:") + choices(["250 mL", "250 L"]) + FR("A bucket of water:") + choices(["10 mL", "10 L"]), a="250 mL; 10 L",
             notes="SAY: “1 liter is a big bottle of water. 1 milliliter is a few drops.” ASK: “A cup: a little or a lot?” (a little: 250 mL.) “A bucket?” (a lot: 10 L.)"),
    ],
    wedo=[
        dict(prompt="Read the mass.", svg=dial(3, maxv=5, major=1, minor=0.5, unit="kg", r=72), work=FR(f'{BOX} kg'), a="3 kg",
             notes="Partners: find 0, count round in kg: 1, 2, 3. ASK: “What do the small lines show?” (halves.) The pointer is on 3: 3 kg."),
        dict(prompt="Read the liquid volume.", svg=jug(350, maxv=500, major=100, minor=50, unit="mL", h=170, w=120), work=FR(f'{BOX} mL'), a="350 mL",
             notes="ASK: “Which numbers is the water between?” (300 and 400.) “What is the small line?” (350, halfway.) The liquid volume is 350 mL."),
        dict(prompt="Circle g or kg for each.", work=FR('a paper clip: <span class="pick">g</span> <span class="pick">kg</span>') + FR('a bag of rice: <span class="pick">g</span> <span class="pick">kg</span>'), a="clip: g; bag of rice: kg",
             notes="ASK: “Light or heavy?” A paper clip is about 1 gram: g. A bag of rice is heavy: kg. Hold a 1 kg bag if you have one."),
        dict(prompt="A bag of rice is 5 kg. Another bag is 3 kg. Find the total mass.", svg=row(lab(icon("rice", 80), "5 kg"), lab(icon("rice", 80), "3 kg"), gap=40),
             work=FR(f'5 + 3 = {BOX} kg'), a="8 kg",
             notes="SAY: “Same unit, so we can add.” 5 kg + 3 kg = 8 kg. Draw a bar: parts 5 and 3, whole ?."),
    ],
    youdo=[
        dict(wide=True, stars=1, prompt="Read the mass.", svg=dial(200, maxv=500, major=100, minor=50, r=72), work=FR(f'{BOX} g'), a="200 g"),
        dict(wide=True, stars=1, prompt="Read the liquid volume.", svg=jug(800, unit="mL", major=200, minor=100, h=170, w=120), work=FR(f'{BOX} mL'), a="800 mL"),
        dict(stars=1, prompt="A big bottle of water. Circle the best estimate.", svg=icon("bottle", 90), work=choices(["1 mL", "10 mL", "1 L", "100 L"]), a="1 L"),
        dict(wide=True, stars=2, prompt="Read the mass.", svg=dial(750, r=80, label_every=200), work=FR(f'{BOX} g'), a="750 g"),
        dict(stars=2, prompt="True or false? A school bag has a mass of about 3 g. Explain why.", svg=icon("bag", 90),
             work=FR('<span class="pick">True</span> <span class="pick">False</span>') + FR("because") + lines(1), a="False. 3 g is very light, like 3 paper clips. A school bag is about 3 kg."),
        dict(stars=2, prompt="A jug has 900 mL of juice. Huda pours out 350 mL. Find how much is left.", svg=bar([(350, "350"), (550, "?", "#e6e9ee")], whole="900 mL", w=300, h=58),
             work=FR(f'{BOX} mL'), a="900 − 350 = 550 mL"),
        dict(stars=3, prompt="Sara buys 4 bags of flour. Each bag is 2 kg. She uses 3 kg. How much flour is left?", svg=row(*[lab(icon("bag", 64), "2 kg") for _ in range(4)], gap=12),
             work=FR(f'{BOX} kg'), a="4 × 2 = 8 kg. 8 − 3 = 5 kg.", multistep=True),
        dict(stars=3, prompt="Share 20 L of water equally into 4 buckets. Find the water in each bucket.", svg=row(*[icon("bucket", 64) for _ in range(4)], gap=12),
             work=FR(f'{BOX} ÷ {BOX} = {BOX} L'), a="20 ÷ 4 = 5 L"),
    ],
    exit=[
        dict(prompt="Read the mass.", svg=dial(300, maxv=500, major=100, minor=50, r=90), work="", a="300 g"),
        dict(prompt="Circle the better estimate for a glass of milk.", svg=icon("cup", 80), work=choices(["200 mL", "200 L"]), a="200 mL"),
    ],
)
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][2]), dict(low=L["warm4"][1], high=L["warm4"][3])]

# ---------- custom guide (Guide D format), 3.MD.A.2 / EE.3.MD.2, keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 3.MD.A.2"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We read scales for mass and jugs for liquid volume, and estimate with the right unit: “The mass is ___ g. The liquid volume is ___ mL.”</p>
<div class="dnm"><b>Do not miss:</b> find what each small line is worth before reading. Mass: g or kg (a scale). Liquid volume: mL or L (a jug).</div>
<h4>Key model</h4><p>A kitchen scale (round dial) and a measuring jug, plus real objects to hold: a paper clip (about 1 g), a 1 kg bag, a 1 L bottle.</p>
<h4>Avoid</h4><p>Converting units (Grade 4). Say “mass”, not “weight”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, 4 minutes: 1 and 2 first, then 3 and 4. Add (fluency), area (last month), perimeter (last week), 7 × 9 (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in 100s: 300.</li><li>50 more than 100: 150.</li><li>The melon is heavier.</li></ul>
<div class="dnm"><b>Gate:</b> if counting in 50s is not secure, count in 50s on a number line before reading the scales.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>mass</b> = how heavy: grams (g), kilograms (kg)</li><li><b>liquid volume</b> = how much liquid: milliliters (mL), liters (L)</li><li><b>estimate</b> = a close answer, not exact</li></ul>
<h4>Teacher words</h4><ul><li>“What is each small line worth?”</li><li>“Light or heavy? A little or a lot?”</li><li>“Same unit: we can add or subtract.”</li></ul>
<h4>Routine</h4><p>Find 0, find the labels, work out the small lines, read the pointer or the top of the liquid, say the unit.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A dial in 100s: 400 g.</li><li>A jug labeled in 200s: 600 mL.</li><li>Estimate: a cup is 250 mL, a bucket is 10 L.</li></ol>
<h4>Watch for</h4><ul><li><b>Reading the next label, not the pointer:</b> “Where is the pointer exactly?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says what the small lines are worth, partner B reads the scale.</p>
<h4>Watch for</h4><ul><li><b>350 read as 3.5 or 305:</b> “Halfway between 300 and 400 is 350.”</li><li><b>g for heavy things:</b> “Lift it. Light: g. Heavy: kg.”</li></ul>
<h4>If stuck</h4><p>Real scales and jugs: weigh classroom objects and pour water (EE.3.MD.2: choose the tool first).</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. A scale, a jug and a 1 L bottle at the front.</p>
<h4>Skip if overloaded</h4><p>Protect: read a scale in 100s, read a jug, choose g or kg. Leave the ★★★ word problems until reading is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>300 g. Shows: reads a dial.</li><li>200 mL. Shows: estimates with the right unit.</li></ul>
<h4>Show call</h4><p>“Tiny says a school bag is 3 g.” (No: a paper clip is about 1 g. 3 kg makes sense.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The mass is ___ g.” “The liquid volume is ___ mL.” “I chose kg because it is heavy.”</p><h4>Support</h4><p>Kitchen scale, measuring jug, 1 kg bag, 1 L bottle, paper clips.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 problems from earlier lessons.",
                      point="Warm-up is review, not new learning. Boxes 1 and 2 first, then 3 and 4.",
                      steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
                      ell="Read each box aloud once. Point to the key word: area, perimeter.",
                      tier2="Square tiles for box 2; trace round the sides for box 3; count in 7s or 9s for box 4.",
                      watch="Mixing area and perimeter. Response: “Area: count the squares inside. Perimeter: add the sides.”")
L["learn_guide"] = _gd(intro="In this lesson we will read scales and jugs, and choose g or kg, mL or L.",
                       point="A scale is a number line: find what each small line is worth, then read where the pointer or liquid stops. Grams and milliliters are small; kilograms and liters are big.",
                       ell="Pre-teach 3 words: mass (lift and feel), liquid volume (pour), estimate (“about”). Show g, kg, mL, L on cards.",
                       student="“The mass is ___ g. The liquid volume is ___ mL.” Rehearse: choral, partner, alone.",
                       tier2="EE.3.MD.2 (choose the tool): show a scale and a jug. “Mass: scale. Liquid: jug.” Sort real objects before reading.")
SC = lambda v, mx=1000, u="g": {"k": "scale", "mode": "dial", "value": v, "max": mx, "step": (1 if u == "kg" else 100), "minor": 2, "unit": u}
JG = lambda ml: {"k": "jug", "value": ml, "max": (500 if ml <= 500 else 1000), "step": 100, "minor": 2, "unit": "ml"}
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
    _gd(intro="In this problem we read the mass on a scale.", steps=["Find 0 at the top.", "Each long line is 100.", "Count round: 100, 200, 300, 400.", "Say: “400 grams.”"],
        tools=[SC(400)], point="The big lines go up in 100s, so count the 100s to the pointer.", say="“Where is the pointer?”", student="“The mass is 400 g.”",
        ell="Point to g: “grams.”", tier2="Trace round the dial with a finger from 0.", watch="Reading 500 (next label). Response: “Is the pointer on 500?”"),
    _gd(intro="In this problem we read the liquid volume in a jug.", steps=["Look at the top of the water.", "Labels go up in 200s.", "Each long line is 100.", "Say: “600 milliliters.”"],
        tools=[JG(600)], point="The labels go up in 200s with lines between: each line is 100 mL.", say="“What is each line worth?”", student="“The liquid volume is 600 mL.”",
        ell="Point to mL: “milliliters.”", tier2="Pour water into a real jug to 600.", watch="Reading 500 or 700. Response: “Count the lines: 400, 500, 600.”"),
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
    _gd(intro="In this problem we read the mass.", steps=["Find 0.", "Count to the pointer: 300 g."], tools=[SC(300, 500)], point="Count the 100s to the pointer.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Reading 400. Note who reads the next label.", reveals="Reads a scale."),
    _gd(intro="In this problem we estimate a glass of milk.", steps=["A glass holds a little.", "Circle 200 mL."], tools=[JG(200)], point="A glass holds a little milk, so mL.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Choosing 200 L. Note it for tomorrow.", reveals="Estimates liquid volume."),
]): p["guide"] = g
