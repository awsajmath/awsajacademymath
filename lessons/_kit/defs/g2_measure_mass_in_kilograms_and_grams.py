"""Grade 2 · Measure mass in kilograms and grams.
Sources: WRM Y3 Spring Block 4 (Mass and capacity) Step 3 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). 1 kg = 1,000 g, so the space between 2 kilogram marks is 1,000 g: count the
intervals, divide 1,000 g to find each one (usually 100 g), then read the mass as "___ kg and ___ g" (no decimals);
read whole kilograms, draw an arrow for a mass, and compare scales by checking the biggest number first. Simplified for
Grade 2 (SPED / ELL). Support lesson: the site lists no CCSS code; we label it 2.MD.B.6 (read whole numbers on a
number-line scale) with 3.MD.A.2 (grams and kilograms) as the next step. Test formats practised: "Explain why",
choose the unit, read and draw on a scale. Pictures are our own kg dials and kg number-line scales. Year build yb47."""
import svg
from defs._yb47 import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc, nc,
                        kgline, kgdial, dial2, weights, labeled, trk, clock)

SC = lambda v, m=4: {"k": "scale", "mode": "dial", "value": v, "max": m, "step": 1, "minor": 10, "unit": "kg"}
G1000 = lambda v: {"k": "scale", "mode": "dial", "value": v, "max": 1000, "step": 100, "minor": 2, "unit": "g"}
CV = {"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}
NL = lambda a, b, s: {"k": "numberline", "from": a, "to": b, "step": s}

KG = lambda v: f"{int(v)} kg {round((v - int(v)) * 1000)} g" if v != int(v) else f"{int(v)} kg"

WARM4 = [
    calc("5 × 4 =", "20", "Multiply", "fluency"),
    Wm(wq("Write the time.", clock(6, 15, r=96), "{B} p.m."), "6:15", "What time does the clock show? It is the evening.", "Time", "last week"),
    dict(q='<p class="big">81 − 47</p>', a="34", slide="81 − 47 = ___ (column method)", strand="Subtract 2-digit numbers",
         when="last term", calc=True),
    Wm(wq("Count in 100s.", trk([600, 700, 800, None], cell=80, h=60, fs=28)), "900", "600, 700, 800, ___", "Place value", "last month"),
]

L = dict(
    id="G2_Measure_mass_in_kilograms_and_grams", warm_h=30, check_h=46,
    tools=["scale", "convert", "numberline", "grid"],
    grade="Grade 2",
    title="Measure mass in kilograms and grams",
    ican="I can read a mass in kilograms and grams.",
    ccss="2.MD.B.6, 3.MD.A.2",
    wrm="WRM Year 3 · Spring Block 4 · Step 3",
    prereq=[
        dict(q=wq("Write the grams in 1 kg.", None, "{B} g"), a="1,000", slide="1 kilogram = ___ grams"),
        calc("1,000 ÷ 10 =", "100", "Divide", "check"),
        dict(q=wq("Write the mass.", dial2(300, r=100), "{B} g"), a="300", slide="What mass does the scale show?"),
    ],
    intro=dict(
        vocab=[("kilogram", "a big unit of mass (kg): 1 kg = 1,000 g"), ("gram", "a small unit of mass (g)"),
               ("interval", "the gap between 2 marks")],
        svg=kgline(1, 2, 10, labels="ends", hl=0),
        rule="1 kg = 1,000 g. 1,000 g ÷ the intervals = 1 interval. Count on from the kilogram.",
        stem="There are ___ intervals, so each is ___ g. The mass is ___ kg and ___ g.",
    ),
    ido=[
        dict(prompt="Write the mass.", svg=kgdial(3, maxv=5, minor=0.5), work=fr("{B} kg"), a="3 kg",
             notes="Find the kg numbers. The arrow points to 3: 3 kg."),
        dict(prompt="Find what each interval is worth.", svg=kgline(1, 2, 10, hl=0), work=fr("1,000 g ÷ 10 = {B} g"), a="100 g",
             notes="From 1 kg to 2 kg is 1,000 g. 10 intervals: 1,000 ÷ 10 = 100 g each."),
        dict(prompt="Write the mass.", svg=kgdial(2.1), work=fr("{B} kg {B} g"), a="2 kg 100 g",
             notes="The arrow is 1 interval past 2 kg. Each interval is 100 g: 2 kg and 100 g."),
    ],
    wedo=[
        dict(prompt="Write the mass.", svg=kgline(1, 2, 10, arrows=[5]), work=fr("{B} kg {B} g"), a="1 kg 500 g"),
        dict(prompt="Write the mass.", svg=kgdial(1.3), work=fr("{B} kg {B} g"), a="1 kg 300 g"),
        dict(prompt="Draw an arrow to show 1 kg 300 g.", svg=kgline(1, 2, 10, write=True), work="", a="An arrow on the 3rd mark after 1 kg."),
        dict(prompt="Circle the heavier mass.", svg=weights(["900 g", "1 kg"]), work=choices(["900 g", "1 kg"]) + fr("1 kg = {B} g"),
             a="1 kg (1 kg = 1,000 g)"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the mass.", svg=kgdial(2, maxv=5, minor=0.5), work=fr("{B} kg"), a="2 kg"),
        dict(stars=1, prompt="Write the mass.", svg=kgline(1, 2, 10, arrows=[7]), work=fr("{B} kg {B} g"), a="1 kg 700 g"),
        dict(stars=1, prompt="A pencil has a mass of 5 ___. Circle the unit.", svg=None, work=choices(["g", "kg"]), a="g"),
        dict(stars=2, prompt="Write the mass.", svg=kgdial(3.4), work=fr("{B} kg {B} g"), a="3 kg 400 g"),
        dict(stars=2, prompt="Find what each interval is worth.", svg=kgline(2, 3, 5), work=fr("1,000 g ÷ 5 = {B} g"), a="200 g"),
        dict(stars=2, prompt="Write the mass.", svg=kgline(2, 3, 5, arrows=[3]), work=fr("{B} kg {B} g"), a="2 kg 600 g"),
        dict(stars=3, prompt="Draw an arrow to show 1 kg 800 g.", svg=kgline(1, 2, 10, write=True), work="", a="An arrow on the 8th mark after 1 kg."),
        dict(stars=3, prompt="Tiny says: “Box A is heavier. Its arrow goes further around.” Explain why Tiny is wrong.",
             svg=nc(labeled([kgdial(3, maxv=4, minor=0.5, r=110), kgdial(5, maxv=10, minor=1, r=110)], gap=30)),
             work=fr("A is {B} kg. B is {B} kg.") + fr("{B} is heavier."), a="3; 5; B"),
    ],
    exit=[
        dict(wide=True, prompt="Write the mass.", svg=kgline(1, 2, 10, arrows=[5]), work=fr("Each interval is {B} g.") + fr("{B} kg {B} g"),
             a="100 g; 1 kg 500 g"),
        dict(wide=True, prompt="Circle the heavier mass. Explain.", svg=None, work=choices(["900 g", "1 kg"]) + fr("1 kg = {B} g"), a="1 kg; 1,000"),
    ],
)
L["student_intro"] = "In this lesson we will read masses in kilograms and grams. 1 kg is 1,000 g."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, grid paper for box 3 and a hundred square for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 4 · Step 3 · Measure mass in kilograms and grams"
L["guide_url"] = "https://drive.google.com/file/d/1z_6qodyumvzQRzi2MeyXOAAmGkja5oZ1/view"
L["guide"] = guide(
    one="1 kg = 1,000 g, so between 2 kilogram marks is 1,000 g; we split it into intervals and count on: “There are ___ intervals, so each is ___ g. The mass is ___ kg and ___ g.”",
    dnm="find what 1 interval is worth before reading (1,000 ÷ the intervals); say “1 kg and 500 g”, not 1.5 kg. An arrow further around is not always heavier: check the biggest number on the scale.",
    model="One kilogram (1 kg to 2 kg) drawn as a straight number line of 1,000 g beside the round dial.",
    avoid="Decimals (1.5 kg); changing everything to grams (1,500 g); adding and subtracting masses (later).",
    strands=["multiply (fluency)", "time (last week)", "subtract 2-digit numbers (last term)", "place value (last month)"],
    checks=["1 kg = 1,000 g.", "1,000 ÷ 10 = 100.", "Reads 300 g on a grams dial."],
    gate="if 1 kg = 1,000 g is not secure, balance a 1 kg bag with ten 100 g weights, counting 100, 200 ... 1,000.",
    vocab=[("kilogram", "a big unit of mass (kg): 1 kg = 1,000 g"), ("gram", "a small unit of mass (g)"),
           ("interval", "the gap between 2 marks")],
    words=["“How many grams are the same as 1 kg?”", "“Between 1 kg and 2 kg is 1,000 g. How many intervals? What is each worth?”",
           "“Count on from the kilogram: 100, 200, 300 ...”"],
    routine="Read the last kg mark, find 1 interval, count on in grams, say “___ kg and ___ g”.",
    route=["Anchor: 1 kg = 1,000 g.", "Read whole kilograms on a kg dial.", "Zoom into 1 kg: 1,000 g ÷ intervals = each interval.",
           "Read “___ kg and ___ g”: count on from the kilogram.", "Draw an arrow for a mass.", "Compare scales: check the biggest number first."],
    ido_watch=["<b>Reads every interval as 1 g or 10 g:</b> “1,000 g shared into 10 is what?”",
               "<b>Writes 2.1 kg or 21:</b> “Say it: 2 kg and 100 g.”"],
    talk="Partner A finds 1 interval, partner B counts on from the kilogram and says “___ kg and ___ g”. Swap.",
    wedo_watch=["<b>Draws the arrow at the 3rd mark from 0:</b> “Start at 1 kg, then count 100, 200, 300.”",
                "<b>Says 900 g is heavier:</b> “1 kg is 1,000 g. Is 900 more than 1,000?”"],
    stuck="Give the interval (“each is 100 g”), let them count on, then ask them to explain. Read whole kg first.",
    indep="Check every student's first ★ problem within 2 minutes. A kg scale and 100 g weights at a station. Read each question aloud.",
    skip="Protect: 1 kg = 1,000 g, whole kg, “___ kg and ___ g” on 100 g intervals. Leave drawing arrows and the Explain item until reading is secure.",
    exits=["100 g and 1 kg 500 g: finds the interval, reads kg and g.", "1 kg is heavier than 900 g: uses 1 kg = 1,000 g."],
    show="“True or false: 800 g of bananas is heavier than 1 kg of carrots?” (False: 1 kg = 1,000 g.)",
    stems="“1,000 g is the same as 1 kg.” “There are ___ intervals, so each is ___ g.” “The mass is ___ kg and ___ g.”",
    support="A kitchen scale, a 1 kg bag, ten 100 g weights, a 1 kg number-line strip.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: kilogram, gram, interval.",
                      point="1 kg is 1,000 g, so the space from one kg mark to the next is 1,000 g; equal intervals share it, so each is the same number of grams.",
                      ell="Hold a 1 kg bag: “1 kilogram”. Hold a paper clip: “1 gram”. Point to a gap: “interval”. Students echo.",
                      student="“1 kg is 1,000 g.” Rehearse: choral, partner, on your own.",
                      tier2="Students balance a 1 kg bag with ten 100 g weights and count 100, 200 ... 1,000.",
                      watch="Students who think each interval is 1 g. Response: “1,000 g shared into how many intervals?”")

attach(L, {
    "prereq": [
        N("In this problem we use 1 kg = 1,000 g.", "Kilo means 1,000: 1 kg is 1,000 g.", ["Remember: kilo means 1,000.", "Write 1,000."],
          "Frame: “1 kg is 1,000 g.”", "Balance 1 kg with ten 100 g weights.", "Writing 100. Response: “Kilo means 1,000.”", tools=[CV]),
        N("In this problem we divide 1,000 by 10.", "1,000 shared into 10 equal parts is 100 each.", ["10 hundreds make 1,000.", "Write 100."],
          "Frame: “1,000 ÷ 10 = 100.”", "Use 10 hundred flats.", "Writing 10. Response: “How many in each part?”", tools=[NL(0, 1000, 100)]),
        N("In this problem we read a grams dial.", "Each long mark is 100 g; the arrow is at 300 g.", ["Find 0.", "Count 100, 200, 300.", "Write 300."],
          "Frame: “The mass is 300 g.”", "Trace the dial with a finger.", "Writing 3. Response: “What is each long mark worth?”", tools=[G1000(300)]),
    ],
    "ido": [
        N("In this problem we read whole kilograms.", "The arrow points to the 3: 3 kg.", ["Find the kg numbers.", "Find the arrow.", "Write 3."],
          "Frame: “The mass is 3 kg.”", "Trace from 0 to the arrow.", "Writing 30. Response: “The numbers are kilograms.”",
          say="“Is this dial measuring in grams or kilograms?”", tools=[SC(3, 5)]),
        N("In this problem we find 1 interval.", "1 kg to 2 kg is 1,000 g; 10 equal intervals: 1,000 ÷ 10 = 100 g each.", ["1 kg to 2 kg is 1,000 g.", "Count the intervals: 10.", "1,000 ÷ 10 = 100."],
          "Frame: “There are 10 intervals, so each is 100 g.”", "Sweep a finger through each gap.", "Writing 10 g. Response: “Share 1,000 into 10.”", tools=[NL(0, 1000, 100), CV]),
        N("In this problem we read kg and g.", "The arrow is 1 interval past 2 kg; each interval is 100 g: 2 kg and 100 g.", ["Find the last kg: 2.", "Each interval: 100 g.", "Count on: 100 g."],
          "Frame: “The mass is 2 kg and 100 g.”", "Count on from 2 kg with a finger.", "Writing 2.1 kg. Response: “Say kg and g.”",
          student="“The mass is 2 kg and 100 g.”", tools=[SC(2.1)]),
    ],
    "wedo": [
        N("In this problem we read a kg scale.", "Each interval is 100 g; 5 intervals past 1 kg: 1 kg and 500 g.", ["Start at 1 kg.", "Count 100, 200 ... 500.", "Write 1 kg 500 g."],
          "Frame: “The mass is 1 kg and 500 g.”", "Count on with a finger.", "Writing 5 kg. Response: “Start at 1 kg, count in 100s.”", tools=[NL(1000, 2000, 100)]),
        N("In this problem we read a dial.", "3 intervals past 1 kg: 1 kg and 300 g.", ["Find 1 kg.", "Count 100, 200, 300.", "Write 1 kg 300 g."],
          "Frame: “The mass is 1 kg and 300 g.”", "Trace the dial.", "Writing 3 kg. Response: “Which kg is the arrow just past?”", tools=[SC(1.3)]),
        N("In this problem we draw an arrow.", "300 g is 3 intervals of 100 g past 1 kg.", ["Start at 1 kg.", "Count 100, 200, 300.", "Draw the arrow."],
          "Frame: “I count on 300 g from 1 kg.”", "Put a counter on each mark as you count.", "Arrow at 3 marks from the left end. Response: “The left end is 1 kg.”", tools=[NL(1000, 2000, 100)]),
        N("In this problem we compare masses.", "1 kg = 1,000 g, and 1,000 g is more than 900 g.", ["Change 1 kg to 1,000 g.", "Compare 1,000 and 900.", "Circle 1 kg."],
          "Frame: “1 kg is 1,000 g, so it is heavier.”", "Hold a 1 kg bag and a 900 g packet.", "Circling 900 g (bigger number). Response: “Which unit is heavier?”", tools=[{"k": "compare", "a": 900, "b": 1000}]),
    ],
    "youdo": [
        N("In this problem we read whole kilograms.", "The arrow points to 2: 2 kg.", ["Find the arrow.", "Read the number.", "Write 2."],
          "Frame: “The mass is 2 kg.”", "Trace the dial.", "Writing 20. Response: “The numbers are kg.”", tell="“The numbers are kilograms.”", tools=[SC(2, 5)]),
        N("In this problem we read a kg scale.", "7 intervals of 100 g past 1 kg: 1 kg and 700 g.", ["Start at 1 kg.", "Count in 100s to the arrow.", "Write 1 kg 700 g."],
          "Frame: “The mass is 1 kg and 700 g.”", "Count on with a finger.", "Writing 7 kg. Response: “Start at 1 kg.”", tell="“Each interval is 100 g.”", tools=[NL(1000, 2000, 100)]),
        N("In this problem we choose the unit.", "A pencil is very light, so we use grams.", ["Think: light or heavy?", "Light: grams.", "Circle g."],
          "Frame: “A pencil is light, so I use grams.”", "Hold a pencil and a 1 kg bag.", "Circling kg. Response: “Is 5 kg light?”", tell="“Light things: grams. Heavy things: kilograms.”"),
        N("In this problem we read kg and g on a dial.", "The arrow is 4 intervals past 3 kg: 3 kg and 400 g.", ["Find the last kg: 3.", "Count 100, 200, 300, 400.", "Write 3 kg 400 g."],
          "Frame: “The mass is 3 kg and 400 g.”", "Count the small marks with a finger.", "Writing 3 kg 4 g. Response: “Each interval is 100 g.”", tell="“Find the last kg, then count on.”", tools=[SC(3.4)]),
        N("In this problem 1 kg has 5 intervals.", "1,000 g shared into 5 intervals is 200 g each.", ["1 kg = 1,000 g.", "Count the intervals: 5.", "1,000 ÷ 5 = 200."],
          "Frame: “There are 5 intervals, so each is 200 g.”", "Use a 1,000 bar cut into 5.", "Writing 100. Response: “Count the gaps: 5, not 10.”", tell="“Count the gaps first.”", tools=[NL(2000, 3000, 200)]),
        N("In this problem the intervals are 200 g.", "3 intervals of 200 g past 2 kg: 2 kg and 600 g.", ["Each interval: 200 g.", "Count 200, 400, 600.", "Write 2 kg 600 g."],
          "Frame: “The mass is 2 kg and 600 g.”", "Count in 200s with a finger.", "Writing 2 kg 300 g. Response: “Each interval is 200 g.”", tell="“Check what 1 interval is worth.”", tools=[NL(2000, 3000, 200)]),
        N("In this problem we draw an arrow.", "800 g is 8 intervals of 100 g past 1 kg.", ["Start at 1 kg.", "Count to 800.", "Draw the arrow."],
          "Frame: “I count on 800 g from 1 kg.”", "Put a counter on each mark.", "Arrow on the 7th or 9th mark. Response: “Count again from 1 kg.”",
          tell="“Count from 1 kg, not from the end.”", reveals="Draws a mass on a scale. Skip if overloaded.", tools=[NL(1000, 2000, 100)]),
        N("In this problem Tiny is wrong.", "Scale A goes to 4 kg, scale B to 10 kg; A shows 3 kg, B shows 5 kg, so B is heavier.", ["Find each biggest number.", "Read A and B.", "Compare."],
          "Frame: “I check the biggest number on the scale.”", "Cover one dial at a time.", "Agreeing with Tiny. Response: “What is the biggest number on each scale?”",
          tell="“Read the numbers, not how far the arrow goes.”", reveals="Compares scales. Skip if overloaded.", tools=[SC(3, 4), SC(5, 10)]),
    ],
    "exit": [
        N("In this problem we read a kg scale.", "1,000 ÷ 10 = 100 g; 5 intervals: 1 kg and 500 g.", ["Find 1 interval.", "Count on."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 5 kg or 1.5 kg. Note it.", reveals="Finds the interval and reads kg and g."),
        N("In this problem we compare masses.", "1 kg = 1,000 g, more than 900 g.", ["Change 1 kg to g.", "Circle."], "Read the question aloud.",
          "Read aloud.", "Circling 900 g. Note it.", reveals="Uses 1 kg = 1,000 g to compare."),
    ],
})
