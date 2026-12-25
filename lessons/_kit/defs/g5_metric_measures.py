"""G5 · Metric measures.
Sources: WRM Y6 Autumn Block 5 (Converting units) Step 1 teaching slides, worksheet, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). Every metric unit measures length (mm, cm, m, km), mass (g, kg, t) or capacity
(mL, L). Choose the most sensible unit for an object and a sensible estimate, and say why. The metric ton (t, also
called a tonne) is new: 1 t = 1,000 kg, for very heavy things such as a car. Converting is the next step. US
spelling: meter, liter. Pictures are redrawn: a three-column unit chart and plain object pictures. Test formats:
multiple choice, True / False, "circle all that apply", "Explain why". Year build yb45 (24 Nov)."""
from defs._yb45 import (N, attach, finish_warm, guide, gd, fr, frs, big, calc, Wm, vis, sf, lines, yes_no, mc, tf_rows,
                        choices, pick, big_boxes, finish, unit_chart, objrow, icon, glass, ruler_cm, MS)

CV = lambda pair, rows=None: {"k": "convert", "pair": pair, **({"rows": rows} if rows else {})}
JUG = lambda v: {"k": "jug", "value": v, "max": 1000, "step": 100, "unit": "mL"}
SC = lambda v: {"k": "scale", "mode": "dial", "value": v, "max": 1000, "step": 100, "unit": "g"}
RU = {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 7, "object": "ribbon"}
UC = {"k": "datatable", "title": "Metric units", "cols": ["Length", "Mass", "Capacity"], "rows": ["small", "", "", "big"],
      "data": [["mm", "g", "mL"], ["cm", "kg", "L"], ["m", "t", ""], ["km", "", ""]]}
T_KG = {"k": "convert", "from": "t", "to": "kg", "factor": 1000, "rows": [1, 2]}

WARM4 = [
    calc("8 × 9 =", "72", "Multiply facts", "fluency"),
    Wm(big(f"{sf(1, 2)} × 8 = {{B}}"), "4", "1 half of 8 = ___", "Fractions", "last week"),
    calc("4,500 ÷ 100 =", "45", "Divide by 10, 100", "last month"),
    calc("34 × 26 =", "884", "Multiply", "last term"),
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
        dict(prompt="Esraa says: “I measure the length of my desk in kilometers.” Is Esraa right? Explain why.", work=yes_no() + lines(1),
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
        dict(stars=3, prompt="Eman says: “A soccer field is about 100 km long.” Is Eman right? Explain why. Write a better estimate.",
             work=yes_no() + lines(1) + fr("A better estimate: about 100 {B}"), a="No. 100 km is a long drive. A field is about 100 m long."),
        dict(stars=3, prompt="Hamad says: “Grams are the best unit for the mass of a car.” Is Hamad right? Explain why.", svg=icon("car", s=150),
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
    skip="Protect: sort the units and choose the best unit. Leave Eman and Hamad (★★★) until unit choice is secure.",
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
          "Use a meter stick, then a map of the school.", "Circling 1 m. Response: “Kilo means 1,000.”", tools=[CV("km-m", [1])]),
        N("In this problem we measure in cm.", "The bar starts at 0 and ends at 7: 7 cm.", "1. Check the start is 0. 2. Read the end. 3. Write cm.",
          "Frame: “The bar is 7 cm long.”", "Use a real ruler.", "Counting the marks, not the spaces. Response: “Read the number at the end.”",
          stuck="Gate: if the abbreviations are not secure, match word cards to short forms (kilogram, kg) first.", tools=[RU]),
    ],
    "ido": [
        N("In this problem we sort the units.", "Each unit measures one thing: length (mm cm m km), mass (g kg t) or capacity (mL L).",
          "1. Read the unit. 2. Say what it measures. 3. Write it in that column, small to big.", "Say each unit in full: “mm, millimeter”.",
          "Sort unit cards one column at a time.", "Putting mL with mass. Response: “Liters measure capacity.”",
          say="“Does this measure length, mass or capacity?”", tools=[UC]),
        N("In this problem we choose units of mass.", "Heavy things need big units: car t, bag of rice kg, apple g.",
          "1. Is it light or heavy? 2. Pick g, kg or t. 3. Say why.", "Frame: “The best unit for the car is t because it is very heavy.”",
          "Hold an apple and a 1 kg bag.", "kg for the apple. Response: “An apple is light: grams.”",
          say="“Would the number be tiny or huge?”", tools=[SC(150)]),
    ],
    "wedo": [
        N("In this problem we choose a unit of capacity.", "A glass holds a small amount: mL (about 200 mL). A liter is a big bottle.",
          "1. Small or big amount? 2. Circle mL.", "Frame: “The best unit is mL because a glass is small.”", "Pour a glass into a 1 L pitcher.",
          "Circling L. Response: “How many glasses fill 1 L?”", tools=[JUG(200)]),
        N("In this problem we choose the best estimate.", "A door is a bit taller than a grown-up: about 2 m.",
          "1. Picture the door. 2. Try each unit. 3. Circle 2 m.", "Read each choice aloud.", "Stand by the door with a meter stick.",
          "Circling 2 cm. Response: “2 cm is your finger. Is a door that small?”", tools=[CV("m-cm", [1, 2])]),
        N("In this problem we check Esraa.", "A km is far too long for a desk; the number would be tiny. Use cm or m.",
          "1. Picture 1 km. 2. Compare with a desk. 3. Name a better unit.", "Frame: “Esraa is not right because ___.”",
          "Measure the desk with a meter stick.", "Agreeing with Esraa. Response: “Is a desk as long as a road?”", tools=[CV("km-m", [1]), CV("m-cm", [1, 2])]),
        N("In this problem we compare capacity and volume.", "Capacity is the most the glass holds: 300 mL. The water in it now (150 mL) is the volume.",
          "1. Read each line. 2. Ask: full or now? 3. Circle True or False.", "Frame: “Capacity is the most it can hold.”",
          "Fill a glass halfway, then to the top.", "Saying 150 mL is the capacity. Response: “Is the glass full?”", tools=[JUG(150)]),
    ],
    "youdo": [
        N("In this problem we find all units of length.", "★ Length: mm, cm, m, km.", "1. Read each unit. 2. Ask: is it how long? 3. Circle it.",
          "Frame: “cm is a unit of length.”", "Use the unit chart.", "Circling mL (it has an m). Response: “mL is milliliter: capacity.”",
          tell="“Circle all that apply. Look at the whole unit.”", tools=[UC]),
        N("In this problem we choose a unit for a pencil.", "★ A pencil is short: cm (about 15 cm).", "1. Short or long? 2. Circle cm.",
          "Frame: “The best unit is cm because a pencil is short.”", "Measure a real pencil.", "Circling mm. Response: “Possible, but the number is big. cm is best.”",
          tell="“Picture the object first.”", tools=[{"k": "ruler", "unit": "cm", "length": 20, "start": 0, "end": 15, "object": "pencil"}]),
        N("In this problem we choose a unit for a bucket.", "★ A bucket holds a lot: L.", "1. Is it capacity? Yes. 2. Small or big? 3. Circle L.",
          "Frame: “The best unit is L because a bucket holds a lot.”", "Compare a cup and a bucket.", "Circling kg. Response: “kg is mass. We want how much it holds.”",
          tell="“Capacity: mL or L.”", tools=[JUG(800)]),
        N("In this problem we choose an estimate.", "★★ An apple is light: about 150 g.", "1. Hold an apple in your mind. 2. Try each choice. 3. Circle 150 g.",
          "Read each choice aloud.", "Hold an apple and a 1 kg bag.", "Circling 150 kg. Response: “150 kg is heavier than a grown-up.”",
          tell="“Check: is the number sensible?”", tools=[SC(150)]),
        N("In this problem we check estimates.", "★★ A spoon holds about 5 mL; a door is about 2 m; a car is about 1 t.",
          "1. Read a line. 2. Picture it. 3. Circle True or False.", "Teach True = right, False = not right.", "Use the unit chart.",
          "Calling the door true. Response: “2 km is a long walk.”", tell="“Picture each one.”", tools=[{"k": "jug", "value": 5, "max": 50, "step": 10, "unit": "mL"}, CV("m-cm", [2]), T_KG]),
        N("In this problem we choose units.", "★★ Road: km. Child: kg. Bath: L. Classroom: m.", "1. Say what we measure. 2. Choose the column. 3. Choose small or big.",
          "Frame: “This measures ___, so the unit is ___.”", "Unit cards to choose from.", "kg for the bath. Response: “Water in a bath: how much it holds.”",
          tell="“First: length, mass or capacity?”", tools=[UC]),
        N("In this problem we check Eman and explain why.", "★★★ 100 km is a long drive. A soccer field is about 100 m.",
          "1. Picture 100 km. 2. Compare with a field. 3. Write a better unit.", "Frame: “Eman is not right because ___.”",
          "Walk 100 m on the field if you can.", "Agreeing with Eman. Response: “How long would 100 km take to walk?”", tell="“Is the number sensible?”",
          tools=[CV("km-m", [1, 100]), {"k": "numberline", "from": 0, "to": 1000, "step": 100, "marks": [100]}]),
        N("In this problem we check Hamad and explain why.", "★★★ A gram is the mass of a paper clip; a car is about 1,000,000 g. Use t or kg.",
          "1. Picture 1 g. 2. How many for a car? 3. Name a better unit.", "Frame: “Hamad is not right because ___.”",
          "Hold a paper clip (about 1 g).", "Agreeing with Hamad. Response: “Would the number be tiny or huge?”", tell="“A good unit gives a sensible number.”",
          tools=[T_KG, CV("kg-g", [1, 1000])]),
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


# ---------- 26 Nov (qw7): visual / concrete support card on every problem + warm-up guides (def-only) ----------
from lessons import _gd as _gd_s


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            ng = type(g)(g + _gd_s(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


_add_support(L, {
    "prereq": [
        _S(["Hold a 1 kg bag of rice.", "Hold a 1 m strip and a cup.", "Ask: “Which one tells how heavy?” The kg bag."],
           ["Draw the unit chart: Length, Mass, Capacity.", "Write kg in the Mass column."],
           "“Mass is how heavy. kg measures how heavy.”", [{"k": "scale", "mode": "dial", "value": 1000, "max": 1000, "step": 100, "unit": "g"}, UC]),
        _S(["Take one big step: about 1 m.", "1 km is 1,000 big steps.", "So 1 km is longer."],
           ["Draw a number line 0 to 1,000 m.", "Mark 1 m near 0 and 1 km at 1,000."],
           "“Kilo means 1,000. 1 km is 1,000 meters.”", [CV("km-m", [1]), {"k": "numberline", "from": 0, "to": 1000, "step": 100, "marks": [1, 1000]}]),
        _S(["Put a strip on a real ruler, the end at 0.", "Read the number at the other end: 7.", "Count the spaces: 7 centimeters."],
           ["Draw the bar on the ruler.", "Jump along the spaces from 0 to 7."],
           "“We count the spaces from 0, not the marks.”", [RU, {"k": "numberline", "from": 0, "to": 10, "jumps": [[0, 7, "7 cm"]]}]),
    ],
    "ido": [
        _S(["Give 9 unit cards: mm, g, L, km, kg, mL, cm, t, m.", "Put a ruler, a 1 kg bag and a 1 L bottle on the table.", "Put each card by the thing it goes with."],
           ["Draw 3 columns: Length, Mass, Capacity.", "Write each unit in its column, small to big."],
           "“Each unit measures one thing: how long, how heavy or how much it holds.”", [UC]),
        _S(["Hold an apple, then a 1 kg bag.", "The apple is lighter than 1 kg: grams.", "A car is about 1,000 kg: 1 t."],
           ["Draw 3 pictures: apple, bag, car.", "Write g, kg, t under them, light to heavy."],
           "“Light things: small units. Very heavy things: big units.”", [{"k": "scale", "mode": "dial", "value": 150, "max": 1000, "step": 100, "unit": "g"}, T_KG]),
    ],
    "wedo": [
        _S(["Fill a glass with water.", "Pour it into a 1 L pitcher.", "It fills only a little: about 200 mL."],
           ["Draw a 1 L pitcher with marks every 100 mL.", "Shade the glass of water: 200 mL."],
           "“A glass holds a small amount, so we use mL.”", [JUG(200), CV("l-ml", [1])]),
        _S(["Hold a meter stick by the door.", "Count: 1 meter, 2 meters.", "The door is about 2 m tall."],
           ["Draw a door and a child next to it.", "Mark 1 m and 2 m up the side."],
           "“2 m is about 2 meter sticks. 2 cm is a fingertip.”", [CV("m-cm", [1, 2]), {"k": "numberline", "from": 0, "to": 3, "step": 1, "marks": [2]}]),
        _S(["Put a meter stick on a desk.", "The desk is a bit longer than 1 m: about 120 cm.", "1 km is 1,000 meter sticks."],
           ["Draw a desk and a long road.", "Label the desk 120 cm and the road 1 km."],
           "“A km is for roads. A desk needs cm or m.”", [CV("m-cm", [1, 2]), CV("km-m", [1])]),
        _S(["Fill a 300 mL glass to the top: that is its capacity.", "Pour out half: 150 mL is left.", "The glass is the same. The water changed."],
           ["Draw the glass with marks to 300 mL.", "Shade to 150 mL. Label the top 300 mL."],
           "“Capacity is the most it can hold, when full.”", [{"k": "jug", "value": 150, "max": 300, "step": 50, "unit": "mL"}]),
    ],
    "youdo": [
        _S(["Put out the 7 unit cards.", "Hold each card by a ruler: does it tell how long?", "Keep cm, km, mm, m."],
           ["Draw the Length column.", "Write mm, cm, m, km in it."],
           "“Length units end in meter: mm, cm, m, km.”", [UC]),
        _S(["Lay a pencil on a ruler, from 0.", "It ends near 15.", "So we use cm."],
           ["Draw the pencil above a ruler 0 to 20.", "Mark the end at 15 cm."],
           "“A pencil is short, so we use cm.”", [{"k": "ruler", "unit": "cm", "length": 20, "start": 0, "end": 15, "object": "pencil"}]),
        _S(["Pour 1 L bottles of water into a bucket.", "Count the bottles: about 8.", "So we use L."],
           ["Draw a bucket and 8 bottles of 1 L.", "Write 8 L."],
           "“A bucket holds a lot, so we use liters.”", [CV("l-ml", [1, 8]), JUG(1000)]),
        _S(["Hold an apple in one hand, a 1 kg bag in the other.", "The apple is much lighter.", "About 150 g."],
           ["Draw a scale dial from 0 to 1,000 g.", "Put the needle at 150 g."],
           "“150 kg is heavier than a grown-up. 150 g is an apple.”", [{"k": "scale", "mode": "dial", "value": 150, "max": 1000, "step": 100, "unit": "g"}, CV("kg-g", [1])]),
        _S(["Fill a 5 mL spoon with water.", "Stand by the door with a meter stick: 2 m.", "Think: a car is about 1,000 kg."],
           ["Draw a spoon (5 mL), a door (2 m) and a car (1 t).", "Write T or F by each line."],
           "“Picture each thing. Is the number sensible?”", [{"k": "jug", "value": 5, "max": 50, "step": 10, "unit": "mL"}, CV("m-cm", [2]), T_KG]),
        _S(["Put the unit cards on the table.", "For each thing ask: how long, how heavy or how much it holds?", "Then pick a small or a big unit."],
           ["Draw the unit chart.", "Write road, child, bath, classroom in the right column."],
           "“First the column. Then small or big.”", [UC]),
        _S(["Walk 100 big steps: about 100 m.", "That is about one soccer field.", "100 km is a long car drive."],
           ["Draw a number line 0 to 1,000 m.", "Mark 100 m: a field. 1 km is the end."],
           "“100 m is a field. 100 km is far too long.”", [CV("km-m", [1, 100]), {"k": "numberline", "from": 0, "to": 1000, "step": 100, "marks": [100]}]),
        _S(["Hold a paper clip: about 1 g.", "A car is as heavy as 1,000,000 paper clips.", "The number is huge, so use t or kg."],
           ["Draw a ladder: 1 t = 1,000 kg, 1 kg = 1,000 g.", "Write the car on the t step: 1 t."],
           "“A good unit gives a sensible number.”", [T_KG, CV("kg-g", [1, 1000])]),
    ],
    "exit": [
        _S(["Fill a glass with water.", "Pour it into a 1 L pitcher: a small amount."],
           ["Draw a 1 L pitcher, shade 200 mL."], "“A glass holds a small amount: mL.”", [JUG(200)]),
        _S(["Walk 100 big steps outside: about 100 m.", "1 km is 10 of those."],
           ["Draw a number line 0 to 1,000 m.", "Mark 100 m for the field."], "“A field is about 100 m. 1 km is 1,000 m.”",
           [CV("km-m", [1]), {"k": "numberline", "from": 0, "to": 1000, "step": 100, "marks": [100]}]),
    ],
})

L["warm4_guides"] = [
    _gd_s(intro="In this box we multiply 8 × 9.", steps=["Think 8 × 10 = 80.", "Take away one 8: 72.", "Write 72."],
          point="9 groups of 8 is one group less than 10 groups of 8.", ell="Frame: “8 times 9 is ___.”", tier2="Multiplication chart: column 9, row 8.",
          watch="Writing 63 or 81. Response: “10 eights is 80. Take one 8 away.”", tools=[{"k": "multchart", "col": 9, "hit": [8, 9]}, {"k": "array", "rows": 8, "cols": 9}],
          support=_S(["Make 8 rows of 9 counters.", "Count in 9s: 9, 18 ... 72."], ["Draw an array 8 by 9.", "Split it: 8 by 10 minus 8."],
                     "“8 × 9 is 8 equal rows of 9.”", [{"k": "array", "rows": 8, "cols": 9, "showTotal": True}])),
    _gd_s(intro="In this box we find 1 half of 8.", steps=["Make 8 counters.", "Share them into 2 equal groups.", "One group is 4."],
          point="1 half × 8 means 8 cut into 2 equal parts; one part is 4.", ell="Frame: “1 half of 8 is ___.”", tier2="Fraction bar of 2 parts over 8 counters.",
          watch="Writing 16 (doubling). Response: “Half is less. Share 8 into 2 groups.”", tools=[{"k": "barmodel", "mode": "share", "total": 8, "groups": 2, "each": "?", "answer": 4}, {"k": "fractionbar", "den": 2, "shaded": 1}],
          support=_S(["Take 8 counters.", "Share them into 2 cups, one at a time.", "Count one cup: 4."], ["Draw a bar of 8 cut into 2 equal parts.", "Each part is 4."],
                     "“Half means 2 equal parts. One part is 4.”", [{"k": "counters", "n": 8, "rows": 4}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 2, "each": "?", "answer": 4}])),
    _gd_s(intro="In this box we divide 4,500 by 100.", steps=["Show 4,500 on the chart.", "÷ 100: each digit moves 2 places right.", "Write 45."],
          point="Dividing by 100 makes the number 100 times smaller, so each digit moves 2 places to the right.", ell="Frame: “4,500 divided by 100 is ___.”",
          tier2="Place value chart with counters for 4,500.", watch="Writing 450 (only ÷ 10). Response: “100 is 10 × 10: move 2 places.”",
          tools=[{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4500}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 45}],
          support=_S(["Show 4 thousands and 5 hundreds with counters.", "Swap each for a counter 2 columns right: 4 tens, 5 ones.", "Read 45."],
                     ["Draw a chart Th H T O.", "Draw arrows from 4 and 5, 2 places right."], "“100 times smaller: every digit moves 2 places.”",
                     [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4500}, {"k": "barmodel", "mode": "group", "total": 4500, "each": 100, "groups": "?", "answer": 45}])),
    _gd_s(intro="In this box we multiply 34 × 26.", steps=["34 × 6 = 204.", "34 × 20 = 680.", "Add: 204 + 680 = 884."],
          point="26 is 20 and 6, so 34 × 26 is 34 × 20 plus 34 × 6.", ell="Frame: “34 times 26 is ___.”", tier2="Area model: 30 and 4 by 20 and 6.",
          watch="Forgetting the 0 for 34 × 20. Response: “It is 20, not 2: 34 × 20 = 680.”", tools=[{"k": "column", "op": "×", "a": 34, "b": 26}, {"k": "grid", "cols": 34, "rows": 26}],
          support=_S(["Build 34 × 6 with base 10: 3 tens and 4 ones, 6 times.", "Build 34 × 20 the same way, 20 times as 2 groups of 10.", "Add the two parts."],
                     ["Draw an area model: 30 + 4 across, 20 + 6 down.", "600, 80, 180, 24. Add: 884."], "“We split 26 into 20 and 6, then add the parts.”",
                     [{"k": "column", "op": "×", "a": 34, "b": 26}, {"k": "array", "rows": 6, "cols": 34, "showTotal": True}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# convert doublenumberline pitcher scale ruler datatable numberline (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "hit": [8, 9]}, {"k": "array", "rows": 8, "cols": 9}, {"k": "areamodel", "a": 8, "b": 9, "split": [[8], [5, 4]]}],
        [{"k": "barmodel", "mode": "share", "total": 8, "groups": 2, "each": "?", "answer": 4}, {"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "barbuilder", "story": "1 2 × 8 =", "target": {"mode": "share", "total": 8, "groups": 2, "each": "?", "answer": 4, "k": "barmodel"}}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4500}, {"k": "arrowcards", "n": "4500"}, {"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": "ends", "marks": [4500]}],
        [{"k": "column", "op": "×", "a": 34, "b": 26}, {"k": "grid", "cols": 34, "rows": 26}, {"k": "pvchart", "digits": "34", "cols": ["T", "O"]}],
    ],
    "prereq": [
        [{"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}, {"k": "scale", "mode": "dial", "value": 500, "max": 1000, "step": 100, "unit": "g"}, {"k": "datatable", "title": "Metric units", "cols": ["Length", "Mass", "Capacity"], "rows": ["small", "", "", "big"], "data": [["mm", "g", "mL"], ["cm", "kg", "L"], ["m", "t", ""], ["km", "", ""]]}],
        [{"k": "convert", "pair": "km-m", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 1000, "step": 1000, "label": "m"}, "pairs": [[1, 1000]]}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "marks": [1, 1000]}],
        [{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3, 4]}, {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 7, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[0, 7, "7 cm"]]}],
    ],
    "ido": [
        [{"k": "convert", "pair": "km-m", "rows": [1, 2, 3, 4]}, {"k": "ruler", "unit": "cm", "mm": True}, {"k": "datatable", "title": "Metric units", "cols": ["Length", "Mass", "Capacity"], "rows": ["small", "", "", "big"], "data": [["mm", "g", "mL"], ["cm", "kg", "L"], ["m", "t", ""], ["km", "", ""]]}],
        [{"k": "convert", "from": "t", "to": "kg", "factor": 1000, "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "t"}, "bottom": {"from": 0, "to": 2000, "step": 1000, "label": "kg"}, "pairs": [[1, 1000], [2, 2000]]}, {"k": "scale", "mode": "dial", "value": 150, "max": 1000, "step": 100, "unit": "g"}],
    ],
    "wedo": [
        [{"k": "convert", "pair": "l-ml", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "L"}, "bottom": {"from": 0, "to": 1000, "step": 1000, "label": "ml"}, "pairs": [[1, 1000]]}, {"k": "jug", "value": 200, "max": 1000, "step": 100, "unit": "mL"}],
        [{"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200]]}, {"k": "numberline", "from": 0, "to": 3, "step": 1, "marks": [2]}],
        [{"k": "convert", "pair": "km-m", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 1000, "step": 1000, "label": "m"}, "pairs": [[1, 1000]]}, {"k": "ratiotable", "rows": ["km", "m"], "pairs": [[1, 1000]], "moves": True}],
        [{"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}, {"k": "jug", "value": 150, "max": 1000, "step": 100, "unit": "mL"}],
    ],
    "youdo": [
        [{"k": "convert", "pair": "km-m", "rows": [1, 2, 3, 4]}, {"k": "ruler", "unit": "cm", "mm": True}, {"k": "datatable", "title": "Metric units", "cols": ["Length", "Mass", "Capacity"], "rows": ["small", "", "", "big"], "data": [["mm", "g", "mL"], ["cm", "kg", "L"], ["m", "t", ""], ["km", "", ""]]}],
        [{"k": "convert", "pair": "km-m", "rows": [1, 2, 3, 4]}, {"k": "ruler", "unit": "cm", "length": 20, "start": 0, "end": 15, "object": "pencil"}],
        [{"k": "convert", "pair": "l-ml", "rows": [1, 8]}, {"k": "doublenumberline", "top": {"from": 0, "to": 8, "step": 1, "label": "L"}, "bottom": {"from": 0, "to": 8000, "step": 1000, "label": "ml"}, "pairs": [[1, 1000], [8, 8000]]}, {"k": "jug", "value": 800, "max": 1000, "step": 100, "unit": "mL"}],
        [{"k": "convert", "pair": "kg-g", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 1000, "step": 1000, "label": "g"}, "pairs": [[1, 1000]]}, {"k": "scale", "mode": "dial", "value": 150, "max": 1000, "step": 100, "unit": "g"}],
        [{"k": "convert", "pair": "m-cm", "rows": [2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[2, 200]]}, {"k": "jug", "value": 5, "max": 50, "step": 10, "unit": "mL"}],
        [{"k": "convert", "pair": "km-m", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "m"}, "pairs": [[1, 1000], [2, 2000], [3, 3000]]}, {"k": "datatable", "title": "Metric units", "cols": ["Length", "Mass", "Capacity"], "rows": ["small", "", "", "big"], "data": [["mm", "g", "mL"], ["cm", "kg", "L"], ["m", "t", ""], ["km", "", ""]]}],
        [{"k": "convert", "pair": "km-m", "rows": [1, 100]}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "marks": [100]}, {"k": "ratiotable", "rows": ["km", "m"], "pairs": [[1, 1000], [100, "100,000"]], "moves": True}],
        [{"k": "convert", "from": "t", "to": "kg", "factor": 1000, "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "t"}, "bottom": {"from": 0, "to": 2000, "step": 1000, "label": "kg"}, "pairs": [[1, 1000], [2, 2000]]}, {"k": "ratiotable", "rows": ["t", "kg"], "pairs": [[1, 1000], [2, 2000]], "moves": True}],
    ],
    "exit": [
        [{"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}, {"k": "jug", "value": 200, "max": 1000, "step": 100, "unit": "mL"}],
        [{"k": "convert", "pair": "km-m", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 1000, "step": 1000, "label": "m"}, "pairs": [[1, 1000]]}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "marks": [100]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 72, "rows": 9}, {"k": "array", "rows": 8, "cols": 9, "showTotal": True}),
        ({"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 2, "each": "?", "answer": 4}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4500}, {"k": "barmodel", "mode": "group", "total": 4500, "each": 100, "groups": "?", "answer": 45}),
        ({"k": "pvchart", "digits": "34", "cols": ["T", "O"]}, {"k": "areamodel", "a": 34, "b": 26, "split": "place"}),
    ],
    "prereq": [
        ({"k": "scale", "mode": "dial", "value": 1000, "max": 1000, "step": 100, "unit": "g"}, {"k": "datatable", "title": "Metric units", "cols": ["Length", "Mass", "Capacity"], "rows": ["small", "", "", "big"], "data": [["mm", "g", "mL"], ["cm", "kg", "L"], ["m", "t", ""], ["km", "", ""]]}),
        ({"k": "convert", "pair": "km-m", "rows": [1]}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "marks": [1, 1000]}),
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 7, "object": "ribbon"}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[0, 7, "7 cm"]]}),
    ],
    "ido": [
        ({"k": "ruler", "unit": "cm", "mm": True}, {"k": "datatable", "title": "Metric units", "cols": ["Length", "Mass", "Capacity"], "rows": ["small", "", "", "big"], "data": [["mm", "g", "mL"], ["cm", "kg", "L"], ["m", "t", ""], ["km", "", ""]]}),
        ({"k": "scale", "mode": "dial", "value": 150, "max": 1000, "step": 100, "unit": "g"}, {"k": "convert", "from": "t", "to": "kg", "factor": 1000, "rows": [1, 2]}),
    ],
    "wedo": [
        ({"k": "jug", "value": 200, "max": 1000, "step": 100, "unit": "mL"}, {"k": "convert", "pair": "l-ml", "rows": [1]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "numberline", "from": 0, "to": 3, "step": 1, "marks": [2]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "convert", "pair": "km-m", "rows": [1]}),
        ({"k": "jug", "value": 150, "max": 300, "step": 50, "unit": "mL"}, {"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}),
    ],
    "youdo": [
        ({"k": "ruler", "unit": "cm", "mm": True}, {"k": "datatable", "title": "Metric units", "cols": ["Length", "Mass", "Capacity"], "rows": ["small", "", "", "big"], "data": [["mm", "g", "mL"], ["cm", "kg", "L"], ["m", "t", ""], ["km", "", ""]]}),
        ({"k": "ruler", "unit": "cm", "length": 20, "start": 0, "end": 15, "object": "pencil"}, {"k": "convert", "pair": "km-m", "rows": [1, 2, 3, 4]}),
        ({"k": "jug", "value": 1000, "max": 1000, "step": 100, "unit": "mL"}, {"k": "convert", "pair": "l-ml", "rows": [1, 8]}),
        ({"k": "scale", "mode": "dial", "value": 150, "max": 1000, "step": 100, "unit": "g"}, {"k": "convert", "pair": "kg-g", "rows": [1]}),
        ({"k": "convert", "pair": "m-cm", "rows": [2]}, {"k": "jug", "value": 5, "max": 50, "step": 10, "unit": "mL"}),
        ({"k": "datatable", "title": "Metric units", "cols": ["Length", "Mass", "Capacity"], "rows": ["small", "", "", "big"], "data": [["mm", "g", "mL"], ["cm", "kg", "L"], ["m", "t", ""], ["km", "", ""]]}, {"k": "sorter", "items": ["road", "child", "bath", "classroom"], "groups": ["m", "km", "kg", "L"]}),
        ({"k": "convert", "pair": "km-m", "rows": [1, 100]}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "marks": [100]}),
        ({"k": "convert", "from": "t", "to": "kg", "factor": 1000, "rows": [1, 2]}, {"k": "convert", "pair": "kg-g", "rows": [1, 1000]}),
    ],
    "exit": [
        ({"k": "jug", "value": 200, "max": 1000, "step": 100, "unit": "mL"}, {"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}),
        ({"k": "convert", "pair": "km-m", "rows": [1]}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "marks": [100]}),
    ],
})
