"""G5 · Metric measures.
Sources: WRM Y6 Autumn Block 5 (Converting units) Step 1 teaching slides, worksheet, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). Every metric unit measures length (mm, cm, m, km), mass (g, kg, t) or capacity
(mL, L). Choose the most sensible unit for an object and a sensible estimate, and say why. The metric ton (t, also
called a tonne) is new: 1 t = 1,000 kg, for very heavy things such as a car. Converting is the next step. US
spelling: meter, liter. Pictures are redrawn: a three-column unit chart and plain object pictures. Test formats:
multiple choice, True / False, "circle all that apply", "Explain why". Year build yb45 (24 Nov)."""
from defs._yb45 import (N, attach, finish_warm, guide, gd, fr, frs, big, calc, Wm, vis, sf, lines, yes_no, mc, tf_rows,
                        choices, pick, big_boxes, finish, unit_chart, objrow, icon, glass, ruler_cm, MS)

CV = lambda pair: {"k": "convert", "pair": pair}
JUG = lambda v: {"k": "jug", "value": v, "max": 1000, "step": 100, "unit": "mL"}
SC = lambda v: {"k": "scale", "mode": "dial", "value": v, "max": 1000, "step": 100, "unit": "g"}
RU = {"k": "ruler", "unit": "cm", "length": 15, "start": 0, "end": 12, "object": "pencil"}

WARM4 = [
    calc("8 × 9 =", "72", "Multiply facts", "fluency"),
    Wm(big(f"{sf(1, 2)} × 8 = {{B}}"), "4", "1 half of 8 = ___", "Fractions", "last week"),
    calc("4,500 ÷ 100 =", "45", "Divide by 10, 100", "last month"),
    calc("324 × 26 =", "8,424", "Multiply", "last term"),
]

L = dict(
    id="G5_Metric_measures", warm_h=40, check_h=46,
    tools=["ruler", "scale", "jug", "convert", "grid"],
    grade="Grade 5",
    title="Metric measures",
    ican="I can choose the best metric unit to measure length, mass or capacity.",
    ccss="5.MD.A.1",
    wrm="WRM Year 6 · Autumn Block 5 · Step 1",
    prereq=[
        dict(q=f'Circle the unit of <b>mass</b>.{choices(["cm", "kg", "mL"])}', a="kg", slide="Which is a unit of mass: cm, kg or mL?"),
        dict(q=f'Circle the longer one.{choices(["1 m", "1 km"])}', a="1 km", slide="Which is longer: 1 meter or 1 kilometer?"),
        dict(q=f'Measure the bar.{vis(ruler_cm(10, 0, 7, w=420))}{fr("{B} cm")}', a="7 cm", slide="How long is the bar in centimeters?"),
    ],
    intro=dict(
        vocab=[("length", "how long something is, end to end"), ("mass", "how heavy something is"),
               ("capacity", "the most a container can hold")],
        svg=unit_chart(w=560),
        rule="Length: mm, cm, m, km. Mass: g, kg, t. Capacity: mL, L. Small things: small units. Big things: big units.",
        stem="The best unit to measure the ___ of a ___ is ___ because ___.",
    ),
    ido=[
        dict(prompt="Write each unit in the right column: mm, g, L, km, kg, mL, cm, t, m", svg=unit_chart(w=600, blanks=True), wide=True,
             work="", a="Length: mm, cm, m, km. Mass: g, kg, t. Capacity: mL, L."),
        dict(prompt="Choose the best unit for the mass of each one: g, kg or t.", svg=objrow(["car", "apple", "bag"], s=110, labels=["car", "apple", "bag of rice"]),
             wide=True, work=fr("car: {B}&nbsp;&nbsp; apple: {B}&nbsp;&nbsp; bag of rice: {B}"), a="car: t. apple: g. bag of rice: kg."),
    ],
    wedo=[
        dict(prompt="Circle the best unit for the capacity of a glass.", svg=glass(0.8, "glass", s=1.1), work=choices(["mL", "L"]), a="mL (about 200 mL)"),
        dict(prompt="Circle the best estimate for the height of a classroom door.", work=mc(["2 mm", "2 cm", "2 m", "2 km"]), a="c) 2 m"),
        dict(prompt="Tiny says: “I measure the length of my desk in kilometers.” Is Tiny right? Explain why.", work=yes_no() + lines(1),
             a="No. A km is far too long. Use cm or m (about 120 cm)."),
        dict(prompt="The glass can hold 300 mL. It has 150 mL of water in it now. Circle True or False.", svg=glass(0.5, "glass", s=1.1), wide=True,
             work=tf_rows("The capacity of the glass is 300 mL.", "The capacity of the glass is 150 mL."), a="True. False (150 mL is the volume of water in it now)."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle all the units of length.", work=choices(["cm", "kg", "km", "mL", "mm", "L", "m"]), a="cm, km, mm, m"),
        dict(stars=1, prompt="Circle the best unit for the length of a pencil.", work=mc(["mm", "cm", "m", "km"]), a="b) cm"),
        dict(stars=1, prompt="Circle the best unit for the capacity of a bucket.", svg=icon("bucket", s=130), work=choices(["mL", "L", "kg"]), a="L"),
        dict(stars=2, prompt="Circle the best estimate for the mass of an apple.", svg=icon("apple", s=120), work=mc(["150 g", "150 kg", "15 kg", "2 t"]),
             a="a) 150 g"),
        dict(stars=2, prompt="Circle True or False for each one.", wide=True,
             work=tf_rows("A spoon holds about 5 mL.", "A door is about 2 km tall.", "A car has a mass of about 1 t."), a="True. False (about 2 m). True."),
        dict(stars=2, prompt="Write the best unit for each one: m, km, kg or L.", wide=True,
             work=fr("the length of a road: {B}&nbsp;&nbsp; the mass of a child: {B}") + fr("the water in a bath: {B}&nbsp;&nbsp; the length of a classroom: {B}"),
             a="km. kg. L. m."),
        dict(stars=3, prompt="Eva says: “A soccer field is about 100 km long.” Is Eva right? Explain why. Write a better estimate.",
             work=yes_no() + lines(1) + fr("A better estimate: about 100 {B}"), a="No. 100 km is a long drive. A field is about 100 m long."),
        dict(stars=3, prompt="Huan says: “Grams are the best unit for the mass of a car.” Is Huan right? Explain why.", svg=icon("car", s=150),
             work=yes_no() + lines(1), a="No. A gram is very light, so the number is huge (about 1,000,000 g). Use t (about 1 t) or kg."),
    ],
    exit=[
        dict(wide=True, prompt="Circle the best unit for the capacity of a glass.", work=choices(["mL", "L", "g", "cm"]), a="mL"),
        dict(wide=True, prompt="Circle the best unit for the length of a soccer field. Explain why.", work=choices(["m", "km"]) + lines(1),
             a="m (about 100 m). A km is 1,000 m: too long."),
    ],
)
L["student_intro"] = "In this lesson we will choose the best metric unit for length, mass and capacity."
finish_warm(L, WARM4, "Multiplication chart for box 1; fraction bars for box 2; a place value chart for box 3; grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 5 · Step 1 · Metric measures"
L["guide_url"] = ""
L["guide"] = guide(
    one="Every metric unit measures length, mass or capacity: “The best unit to measure the mass of a car is metric tons because a car is very heavy.”",
    dnm="sort the units first (Length: mm cm m km · Mass: g kg t · Capacity: mL L). Capacity is the most a container can hold, not the water in it now.",
    model="A three-column unit chart (Length · Mass · Capacity), units in order from small to big, on the board all lesson.",
    avoid="Converting (× and ÷ by 10, 100, 1,000): that is the next step. Customary units in this lesson.",
    strands=["multiply facts (fluency)", "fractions (last week)", "divide by 10 and 100 (last month)", "multiply (last term)"],
    checks=["kg is a unit of mass.", "1 km is longer than 1 m.", "The bar is 7 cm."],
    gate="if students cannot read the abbreviations (mm, mL, kg ...), match each word to its short form on cards before sorting.",
    vocab=[("length", "how long, end to end"), ("mass", "how heavy"), ("capacity", "the most a container can hold")],
    words=["“Does this measure length, mass or capacity?”", "“Is it a small thing or a big thing? So a small or a big unit?”",
           "“Would the number be tiny or huge? Pick a better unit.”"],
    routine="Read it → say what we measure (length, mass, capacity) → find the column → choose small or big unit → say why.",
    route=["Sort 9 units into the chart.", "Car, apple, bag of rice: t, g, kg. 1 t = 1,000 kg: very heavy things."],
    ido_watch=["<b>Puts mL in mass:</b> “mL is milliliter: liters measure capacity.”",
               "<b>Grams for a car:</b> “The number would be huge. Use a bigger unit.”"],
    talk="A names an object. B says the measure (length, mass or capacity) and the best unit, with the stem. Swap.",
    wedo_watch=["<b>Chooses 2 km for a door:</b> “Is a door longer than a road? Pick a smaller unit.”",
                "<b>Thinks capacity is the water in it now:</b> “Capacity is the most it can hold, when full.”"],
    stuck="Compare with a known thing: “Is it more like a pencil (cm) or a road (km)?”",
    indep="Check every student's first ★ problem within 2 minutes. The unit chart stays on the board. Real objects to hold if you have them.",
    skip="Protect: sort the units and choose the best unit. Leave Eva and Huan (★★★) until unit choice is secure.",
    exits=["mL for a glass: unit choice for capacity.", "m for a soccer field, and why: unit size."],
    show="Show a car and a pencil. “Which unit for each? Does it measure length, mass or capacity? Why?”",
    stems="“The best unit to measure the ___ of a ___ is ___ because ___.” “This measures ___.”",
    support="Unit chart, a meter stick, a 1 kg bag, a 1 L bottle, a 5 mL spoon, a ruler.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: length, mass and capacity.",
                      point="We measure 3 different things, so we need 3 sets of units. In each set the units go from small to big, so small things get small units.",
                      ell="Act it out: hands apart for length, lift for mass, fill a cup for capacity. Point to each unit card and say it: “kilogram, kg”.",
                      student="“The best unit to measure the length of a pencil is cm because a pencil is short.” Choral, partner, alone.",
                      tier2="Sort real unit cards into 3 columns, one column at a time (length first).",
                      watch="Students who mix mass and capacity units. Response: “Grams: how heavy. Liters: how much it holds.”")

attach(L, {
    "prereq": [
        N("In this problem we find a unit of mass.", "Mass is how heavy: g and kg measure mass.", "1. Read each unit. 2. Ask: how heavy? 3. Circle kg.",
          "Frame: “kg is a unit of mass.”", "Hold a 1 kg bag.", "Circling mL. Response: “mL measures how much a cup holds.”", tools=[SC(500)]),
        N("In this problem we compare 1 m and 1 km.", "1 km is 1,000 m: about a 12-minute walk. A meter is about a big step.",
          "1. Show 1 m with your arms. 2. Think of 1 km. 3. Circle the longer.", "Frame: “1 km is longer than 1 m.”",
          "Use a meter stick, then a map of the school.", "Circling 1 m. Response: “Kilo means 1,000.”", tools=[CV("km-m")]),
        N("In this problem we measure in cm.", "The bar starts at 0 and ends at 7: 7 cm.", "1. Check the start is 0. 2. Read the end. 3. Write cm.",
          "Frame: “The bar is 7 cm long.”", "Use a real ruler.", "Counting the marks, not the spaces. Response: “Read the number at the end.”",
          stuck="Gate: if the abbreviations are not secure, match word cards to short forms (kilogram, kg) first.", tools=[RU]),
    ],
    "ido": [
        N("In this problem we sort the units.", "Each unit measures one thing: length (mm cm m km), mass (g kg t) or capacity (mL L).",
          "1. Read the unit. 2. Say what it measures. 3. Write it in that column, small to big.", "Say each unit in full: “mm, millimeter”.",
          "Sort unit cards one column at a time.", "Putting mL with mass. Response: “Liters measure capacity.”",
          say="“Does this measure length, mass or capacity?”", tools=[CV("kg-g")]),
        N("In this problem we choose units of mass.", "Heavy things need big units: car t, bag of rice kg, apple g.",
          "1. Is it light or heavy? 2. Pick g, kg or t. 3. Say why.", "Frame: “The best unit for the car is t because it is very heavy.”",
          "Hold an apple and a 1 kg bag.", "kg for the apple. Response: “An apple is light: grams.”",
          say="“Would the number be tiny or huge?”", tools=[SC(150)]),
    ],
    "wedo": [
        N("In this problem we choose a unit of capacity.", "A glass holds a small amount: mL (about 200 mL). A liter is a big bottle.",
          "1. Small or big amount? 2. Circle mL.", "Frame: “The best unit is mL because a glass is small.”", "Pour a glass into a 1 L jug.",
          "Circling L. Response: “How many glasses fill 1 L?”", tools=[JUG(200)]),
        N("In this problem we choose the best estimate.", "A door is a bit taller than a grown-up: about 2 m.",
          "1. Picture the door. 2. Try each unit. 3. Circle 2 m.", "Read each choice aloud.", "Stand by the door with a meter stick.",
          "Circling 2 cm. Response: “2 cm is your finger. Is a door that small?”", tools=[RU]),
        N("In this problem we check Tiny.", "A km is far too long for a desk; the number would be tiny. Use cm or m.",
          "1. Picture 1 km. 2. Compare with a desk. 3. Name a better unit.", "Frame: “Tiny is not right because ___.”",
          "Measure the desk with a meter stick.", "Agreeing with Tiny. Response: “Is a desk as long as a road?”", tools=[RU]),
        N("In this problem we compare capacity and volume.", "Capacity is the most the glass holds: 300 mL. The water in it now (150 mL) is the volume.",
          "1. Read each line. 2. Ask: full or now? 3. Circle True or False.", "Frame: “Capacity is the most it can hold.”",
          "Fill a glass halfway, then to the top.", "Saying 150 mL is the capacity. Response: “Is the glass full?”", tools=[JUG(150)]),
    ],
    "youdo": [
        N("In this problem we find all units of length.", "★ Length: mm, cm, m, km.", "1. Read each unit. 2. Ask: is it how long? 3. Circle it.",
          "Frame: “cm is a unit of length.”", "Use the unit chart.", "Circling mL (it has an m). Response: “mL is milliliter: capacity.”",
          tell="“Circle all that apply. Look at the whole unit.”", tools=[RU]),
        N("In this problem we choose a unit for a pencil.", "★ A pencil is short: cm (about 15 cm).", "1. Short or long? 2. Circle cm.",
          "Frame: “The best unit is cm because a pencil is short.”", "Measure a real pencil.", "Circling mm. Response: “Possible, but the number is big. cm is best.”",
          tell="“Picture the object first.”", tools=[RU]),
        N("In this problem we choose a unit for a bucket.", "★ A bucket holds a lot: L.", "1. Is it capacity? Yes. 2. Small or big? 3. Circle L.",
          "Frame: “The best unit is L because a bucket holds a lot.”", "Compare a cup and a bucket.", "Circling kg. Response: “kg is mass. We want how much it holds.”",
          tell="“Capacity: mL or L.”", tools=[JUG(800)]),
        N("In this problem we choose an estimate.", "★★ An apple is light: about 150 g.", "1. Hold an apple in your mind. 2. Try each choice. 3. Circle 150 g.",
          "Read each choice aloud.", "Hold an apple and a 1 kg bag.", "Circling 150 kg. Response: “150 kg is heavier than a grown-up.”",
          tell="“Check: is the number sensible?”", tools=[SC(150)]),
        N("In this problem we check estimates.", "★★ A spoon holds about 5 mL; a door is about 2 m; a car is about 1 t.",
          "1. Read a line. 2. Picture it. 3. Circle True or False.", "Teach True = right, False = not right.", "Use the unit chart.",
          "Calling the door true. Response: “2 km is a long walk.”", tell="“Picture each one.”", tools=[CV("m-cm")]),
        N("In this problem we choose units.", "★★ Road: km. Child: kg. Bath: L. Classroom: m.", "1. Say what we measure. 2. Choose the column. 3. Choose small or big.",
          "Frame: “This measures ___, so the unit is ___.”", "Unit cards to choose from.", "kg for the bath. Response: “Water in a bath: how much it holds.”",
          tell="“First: length, mass or capacity?”", tools=[CV("km-m")]),
        N("In this problem we check Eva and explain why.", "★★★ 100 km is a long drive. A soccer field is about 100 m.",
          "1. Picture 100 km. 2. Compare with a field. 3. Write a better unit.", "Frame: “Eva is not right because ___.”",
          "Walk 100 m on the field if you can.", "Agreeing with Eva. Response: “How long would 100 km take to walk?”", tell="“Is the number sensible?”",
          tools=[CV("km-m")]),
        N("In this problem we check Huan and explain why.", "★★★ A gram is the mass of a paper clip; a car is about 1,000,000 g. Use t or kg.",
          "1. Picture 1 g. 2. How many for a car? 3. Name a better unit.", "Frame: “Huan is not right because ___.”",
          "Hold a paper clip (about 1 g).", "Agreeing with Huan. Response: “Would the number be tiny or huge?”", tell="“A good unit gives a sensible number.”",
          tools=[CV("kg-g")]),
    ],
    "exit": [
        N("In this problem we choose a unit of capacity.", "A glass: mL.", "1. Circle mL.", "Read it aloud.", "Allow the unit chart.",
          "Circling L or g. Note it; reteach the chart.", reveals="Chooses a unit and knows what it measures."),
        N("In this problem we choose a unit of length and explain.", "A field is about 100 m: m.", "1. Circle m. 2. Write why.", "Frame: “m, because ___.”",
          "Allow the unit chart.", "Circling km. Note it; reteach unit size.", reveals="Justifies a sensible unit."),
    ],
})
big_boxes(L)
finish(L)
