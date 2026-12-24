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
        dict(wide=True, stars=1, prompt="Write the mass.", svg=kgdial(2, maxv=5, minor=0.5), work=fr("{B} kg"), a="2 kg"),
        dict(wide=True, stars=1, prompt="Write the mass.", svg=kgline(1, 2, 10, arrows=[7]), work=fr("{B} kg {B} g"), a="1 kg 700 g"),
        dict(stars=1, prompt="A pencil has a mass of 5 ___. Circle the unit.", svg=None, work=choices(["g", "kg"]), a="g"),
        dict(wide=True, stars=2, prompt="Write the mass.", svg=kgdial(3.4), work=fr("{B} kg {B} g"), a="3 kg 400 g"),
        dict(wide=True, stars=2, prompt="Find what each interval is worth.", svg=kgline(2, 3, 5), work=fr("1,000 g ÷ 5 = {B} g"), a="200 g"),
        dict(wide=True, stars=2, prompt="Write the mass.", svg=kgline(2, 3, 5, arrows=[3]), work=fr("{B} kg {B} g"), a="2 kg 600 g"),
        dict(wide=True, stars=3, prompt="Draw an arrow to show 1 kg 800 g.", svg=kgline(1, 2, 10, write=True), work="", a="An arrow on the 8th mark after 1 kg."),
        dict(stars=3, prompt="Dana says: “Box A is heavier. Its arrow goes further around.” Explain why Dana is wrong.",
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
        N("In this problem we read whole kilograms.", "The numbers on this dial are kilograms, so the arrow on 2 shows 2 kg.", ["Find the arrow.", "Read the number.", "Write 2."],
          "Frame: “The mass is 2 kg.”", "Trace the dial.", "Writing 20. Response: “The numbers are kg.”", tell="“The numbers are kilograms.”", tools=[SC(2, 5)]),
        N("In this problem we read a kg scale.", "7 intervals of 100 g past 1 kg: 1 kg and 700 g.", ["Start at 1 kg.", "Count in 100s to the arrow.", "Write 1 kg 700 g."],
          "Frame: “The mass is 1 kg and 700 g.”", "Count on with a finger.", "Writing 7 kg. Response: “Start at 1 kg.”", tell="“Each interval is 100 g.”", tools=[NL(1000, 2000, 100)]),
        N("In this problem we choose the unit.", "A pencil is very light, so we use grams.", ["Think: light or heavy?", "Light: grams.", "Circle g."],
          "Frame: “A pencil is light, so I use grams.”", "Hold a pencil and a 1 kg bag.", "Circling kg. Response: “Is 5 kg light?”", tell="“Light things: grams. Heavy things: kilograms.”", tools=[{"k": "scale", "mode": "balance", "left": ["cube"], "right": ["ball"]}, G1000(5)]),
        N("In this problem we read kg and g on a dial.", "The arrow is 4 intervals past 3 kg: 3 kg and 400 g.", ["Find the last kg: 3.", "Count 100, 200, 300, 400.", "Write 3 kg 400 g."],
          "Frame: “The mass is 3 kg and 400 g.”", "Count the small marks with a finger.", "Writing 3 kg 4 g. Response: “Each interval is 100 g.”", tell="“Find the last kg, then count on.”", tools=[SC(3.4)]),
        N("In this problem 1 kg has 5 intervals.", "1,000 g shared into 5 intervals is 200 g each.", ["1 kg = 1,000 g.", "Count the intervals: 5.", "1,000 ÷ 5 = 200."],
          "Frame: “There are 5 intervals, so each is 200 g.”", "Use a 1,000 bar cut into 5.", "Writing 100. Response: “Count the gaps: 5, not 10.”", tell="“Count the gaps first.”", tools=[NL(2000, 3000, 200)]),
        N("In this problem the intervals are 200 g.", "3 intervals of 200 g past 2 kg: 2 kg and 600 g.", ["Each interval: 200 g.", "Count 200, 400, 600.", "Write 2 kg 600 g."],
          "Frame: “The mass is 2 kg and 600 g.”", "Count in 200s with a finger.", "Writing 2 kg 300 g. Response: “Each interval is 200 g.”", tell="“Check what 1 interval is worth.”", tools=[NL(2000, 3000, 200)]),
        N("In this problem we draw an arrow.", "800 g is 8 intervals of 100 g past 1 kg.", ["Start at 1 kg.", "Count to 800.", "Draw the arrow."],
          "Frame: “I count on 800 g from 1 kg.”", "Put a counter on each mark.", "Arrow on the 7th or 9th mark. Response: “Count again from 1 kg.”",
          tell="“Count from 1 kg, not from the end.”", reveals="Draws a mass on a scale. Skip if overloaded.", tools=[NL(1000, 2000, 100)]),
        N("In this problem Dana is wrong.", "Scale A goes to 4 kg, scale B to 10 kg; A shows 3 kg, B shows 5 kg, so B is heavier.", ["Find each biggest number.", "Read A and B.", "Compare."],
          "Frame: “I check the biggest number on the scale.”", "Cover one dial at a time.", "Agreeing with Dana. Response: “What is the biggest number on each scale?”",
          tell="“Read the numbers, not how far the arrow goes.”", reveals="Compares scales. Skip if overloaded.", tools=[SC(3, 4), SC(5, 10)]),
    ],
    "exit": [
        N("In this problem we read a kg scale.", "1,000 ÷ 10 = 100 g; 5 intervals: 1 kg and 500 g.", ["Find 1 interval.", "Count on."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 5 kg or 1.5 kg. Note it.", reveals="Finds the interval and reads kg and g.", tools=[NL(1000, 2000, 100), SC(1.5, 2)]),
        N("In this problem we compare masses.", "1 kg = 1,000 g, more than 900 g.", ["Change 1 kg to g.", "Circle."], "Read the question aloud.",
          "Read aloud.", "Circling 900 g. Note it.", reveals="Uses 1 kg = 1,000 g to compare.", tools=[{"k": "compare", "a": 900, "b": 1000}, CV]),
    ],
})

# ---------------------------------------------------------------- 26 Nov: support card on every problem + warm-up guides
from lessons import _gd as _gd0


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = p["guide"] + _gd0(support=s)


def _kgg(kg, g, step=100):
    n = g // step
    return _S([f"Put {kg} kg bags on a kitchen scale.", f"Add {step} g weights one at a time: {', '.join(str(step * i) for i in range(1, n + 1))}.", f"Read: {kg} kg and {g} g."],
              [f"Draw a line from {kg} kg to {kg + 1} kg in {1000 // step} equal jumps of {step} g.", f"Count on {n} jumps from {kg} kg.", f"{kg} kg {g} g."],
              f"“Start at {kg} kg. Count on in {step}s.”", [{"k": "numberline", "from": kg * 1000, "to": kg * 1000 + 1000, "step": step, "labels": "ends", "marks": [kg * 1000 + g]}, SC(kg + g / 1000, max(kg + 1, 4))])


def _whole(v, m):
    return _S([f"Put {v} bags of 1 kg on a kitchen scale.", f"Watch the pointer move to {v}."], [f"Draw the dial 0 to {m}.", f"Count 1, 2 ... {v} round to the pointer."],
              "“The numbers on this dial are kilograms.”", [SC(v, m)])


_add_support(L, {
    "prereq": [
        _S(["Put a 1 kg bag on a balance.", "Add 100 g weights to the other side until it balances: 10.", "Count in 100s: 1,000 g."], ["Draw a bar for 1 kg split into 10 parts.", "Write 100 in each; count to 1,000."],
           "“1 kg balances 1,000 g.”", [CV, G1000(1000)]),
        _S(["Lay out 10 hundreds flats: 1,000.", "Share them into 10 piles.", "1 flat in each: 100."], ["Draw a bar of 1,000 split into 10 equal parts.", "Each part is 100."],
           "“1,000 shared into 10 equal parts is 100 each.”", [{"k": "barmodel", "mode": "share", "total": 1000, "groups": 10, "each": "?", "answer": 100}, NL(0, 1000, 100)]),
        _S(["Put 3 hundred-gram weights on a scale.", "Watch the pointer go to 300."], ["Draw the dial.", "Count 100, 200, 300 round to the pointer."], "“Each long mark is 100 g.”", [G1000(300)]),
    ],
    "ido": [_whole(3, 5),
            _S(["Take a strip 1 kg long. Fold it into 10 equal parts.", "Put 1,000 g of weights along it: 100 g on each part."], ["Draw the 1 kg to 2 kg line.", "Share 1,000 g into the 10 gaps: 100 each."],
               "“1,000 g shared into 10 intervals.”", [NL(1000, 2000, 100), CV]),
            _kgg(2, 100)],
    "wedo": [_kgg(1, 500), _kgg(1, 300),
             _S(["Lay a 1 kg to 2 kg strip on the table.", "Put a counter on each mark: 100, 200, 300.", "Put the arrow at the 3rd counter."], ["Draw the line. Write 100, 200, 300 under the first 3 marks.", "Draw the arrow at 300."],
                "“Start at 1 kg, not at the end.”", [{"k": "numberline", "from": 1000, "to": 2000, "step": 100, "labels": "ends", "marks": [{"at": 1300, "show": "?"}]}]),
             _S(["Hold a 1 kg bag in one hand and a 900 g packet in the other.", "Put both on a balance: the 1 kg side goes down."], ["Draw a bar of 1,000 g and a bar of 900 g.", "1,000 is longer."],
                "“1 kg is 1,000 g, so it is heavier than 900 g.”", [{"k": "compare", "a": 900, "b": 1000}, CV])],
    "youdo": [_whole(2, 5), _kgg(1, 700),
              _S(["Hold a pencil, then a 1 kg bag.", "The pencil is very light: grams."], ["Draw a pencil and a bag of rice.", "Write g under the light one, kg under the heavy one."], "“Light: grams. Heavy: kilograms.”",
                 [{"k": "scale", "mode": "balance", "left": ["cube"], "right": ["ball"]}, G1000(5)]),
              _kgg(3, 400),
              _S(["Take a 1 kg strip. Fold it into 5 equal parts.", "Share 10 hundred-gram weights onto the 5 parts: 2 each, 200 g."], ["Draw a bar of 1,000 split into 5 parts.", "1,000 ÷ 5 = 200."],
                 "“Count the gaps: 5. Share 1,000 g into 5.”", [{"k": "barmodel", "mode": "share", "total": 1000, "groups": 5, "each": "?", "answer": 200}, NL(2000, 3000, 200)]),
              _kgg(2, 600, 200),
              _S(["Lay a 1 kg to 2 kg strip on the table.", "Put a counter on each mark: 100 ... 800.", "Put the arrow at the 8th counter."], ["Draw the line. Write 100 to 800 under the marks.", "Draw the arrow at 800."],
                 "“Count from 1 kg.”", [{"k": "numberline", "from": 1000, "to": 2000, "step": 100, "labels": "ends", "marks": [{"at": 1800, "show": "?"}]}]),
              _S(["Put 3 kg on a 0 to 4 kg scale and 5 kg on a 0 to 10 kg scale.", "Read the numbers: 3 kg and 5 kg.", "5 kg is heavier, though the arrow went less far."],
                 ["Draw both dials. Write the biggest number on each.", "Write 3 kg and 5 kg under them."], "“Read the numbers, not how far the arrow goes.”", [SC(3, 4), SC(5, 10)])],
    "exit": [_kgg(1, 500),
             _S(["Hold a 1 kg bag and a 900 g packet.", "Balance them: 1 kg goes down."], ["Bars of 1,000 g and 900 g."], "“1 kg = 1,000 g.”", [{"k": "compare", "a": 900, "b": 1000}, CV])],
})

L["warm4_guides"] = [
    _gd0(intro="Box 1: we multiply 5 by 4.", steps=["5 × 4 is 4 groups of 5.", "Count in 5s: 5, 10, 15, 20."], point="4 equal groups of 5: counting in 5s 4 times gives 20.", ell="Frame: “4 groups of 5 is ___.”",
         tier2="Use 4 hands.", watch="Writing 9. Response: “× means groups.”", tools=[{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}],
         support=_S(["Make 4 towers of 5 cubes.", "Count in 5s: 20."], ["Draw 4 rings of 5 dots."], "“4 fives is 20.”", [{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}])),
    _gd0(intro="Box 2: we tell the time.", steps=["The hour hand is just past 6.", "The minute hand is on 3: 15 minutes.", "6:15."], point="The minute hand moves 5 minutes from one number to the next, so 3 numbers is 15 minutes.",
         ell="Frame: “It is ___ p.m.”", tier2="Count in 5s around a real clock.", watch="Writing 3:30 (reads the hands the wrong way). Response: “The short hand is the hour.”",
         tools=[{"k": "clock", "time": "6:15"}],
         support=_S(["Set a geared clock to 6:00.", "Turn the minute hand to 3: 5, 10, 15."], ["Draw a clock. Write 5, 10, 15 by 1, 2, 3."], "“Short hand: hour. Long hand: minutes in 5s.”", [{"k": "clock", "time": "6:15"}])),
    _gd0(intro="Box 3: we subtract 47 from 81.", steps=["81 − 40 = 41.", "41 − 7 = 34."], point="Take away the tens, then the ones; 1 one is not enough for 7, so cross the ten.", ell="Frame: “81 − 47 = ___.”",
         tier2="Use base 10.", watch="Writing 46 (7 − 1). Response: “1 one: is there enough to take 7?”", tools=[{"k": "column", "op": "-", "a": 81, "b": 47}],
         support=_S(["Make 81 with 8 rods and 1 cube.", "Take away 4 rods: 41.", "Swap a rod for 10 cubes; take away 7: 34."], ["Number line 30 to 90: back 40 from 81 to 41, back 7 to 34."],
                    "“Not enough ones: exchange a ten.”", [{"k": "numberline", "from": 30, "to": 90, "step": 5, "labels": "all", "jumps": [[81, 41, "−40"], [41, 34, "−7"]]}])),
    _gd0(intro="Box 4: we count in 100s.", steps=["600, 700, 800.", "100 more: 900."], point="Each number is 1 hundred more, so only the hundreds digit goes up.", ell="Frame: “After 800 comes ___.”",
         tier2="Use hundreds flats.", watch="Writing 801. Response: “Count in hundreds.”", tools=[NL(0, 1000, 100)],
         support=_S(["Lay out 6 flats. Add 1 flat at a time: 700, 800, 900."], ["Number line 0 to 1,000 in 100s: jump from 800."], "“1 more hundred each time.”", [NL(0, 1000, 100)])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Mass in kilograms and grams is Grade 3 (3.MD.A.2)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 4 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': 20}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['6:10', '6:15', '6:20'], answer='6:15', correct_when='Points to or taps 6:15: 6:15', tool={'k': 'clock', 'time': '6:15'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 81 − 47 with your number cards.', choices=[33, 34, 35], answer=34, correct_when='Shows 34 (the number cards): 34'),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[800, 900, 1000], answer=900, correct_when='Shows 900 (number cards, arrow cards or base ten): 900', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[900, 1000, 1100], answer=1000, correct_when='Shows 1000 (number cards, arrow cards or base ten): 1,000', tool={'k': 'convert', 'pair': 'kg-g', 'rows': [1, 2, 3]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 1,000 ÷ 10 with your number cards.', choices=[0, 100, 200], answer=100, correct_when='Shows 100 (number cards, arrow cards or base ten): 100', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[200, 300, 400], answer=300, correct_when='Shows 300 (number cards, arrow cards or base ten): 300', tool={'k': 'scale', 'mode': 'dial', 'value': 300, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'g'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 kg (fingers or the 3 card): 3 kg', tool={'k': 'scale', 'mode': 'dial', 'value': 3, 'max': 5, 'step': 1, 'minor': 10, 'unit': 'kg'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 1,000 g ÷ 10 with your number cards.', choices=[0, 100, 200], answer=100, correct_when='Shows 100 g (number cards, arrow cards or base ten): 100 g', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ kg ... g.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '2 kg ___ g.', 'choices': [99, 100, 101], 'answer': 100, 'card': 'number'}], correct_when='Says 2 kg 100 g (or holds up 2 and 100): 2 kg 100 g', tool={'k': 'scale', 'mode': 'dial', 'value': 2.1, 'max': 4, 'step': 1, 'minor': 10, 'unit': 'kg'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ kg ... g.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 kg ___ g.', 'choices': [499, 500, 501], 'answer': 500, 'card': 'number'}], correct_when='Says 1 kg 500 g (or holds up 1 and 500): 1 kg 500 g', tool={'k': 'numberline', 'from': 1000, 'to': 2000, 'step': 100}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ kg ... g.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 kg ___ g.', 'choices': [299, 300, 301], 'answer': 300, 'card': 'number'}], correct_when='Says 1 kg 300 g (or holds up 1 and 300): 1 kg 300 g', tool={'k': 'scale', 'mode': 'dial', 'value': 1.3, 'max': 4, 'step': 1, 'minor': 10, 'unit': 'kg'}),
        dict(mode='build', prompt='Use the number line to show 1 kg 300 g.', correct_when='Builds it: An arrow on the 3rd mark after 1 kg.', tool={'k': 'numberline', 'from': 1000, 'to': 2000, 'step': 100}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 kg (fingers or the 1 card): 1 kg (1 kg = 1,000 g)', tool={'k': 'compare', 'a': 900, 'b': 1000}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 kg (fingers or the 2 card): 2 kg', tool={'k': 'scale', 'mode': 'dial', 'value': 2, 'max': 5, 'step': 1, 'minor': 10, 'unit': 'kg'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ kg ... g.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 kg ___ g.', 'choices': [699, 700, 701], 'answer': 700, 'card': 'number'}], correct_when='Says 1 kg 700 g (or holds up 1 and 700): 1 kg 700 g', tool={'k': 'numberline', 'from': 1000, 'to': 2000, 'step': 100}),
        dict(mode='point', prompt='Point to the unit.', correct_when='Points to g', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube'], 'right': ['ball']}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ kg ... g.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 kg ___ g.', 'choices': [399, 400, 401], 'answer': 400, 'card': 'number'}], correct_when='Says 3 kg 400 g (or holds up 3 and 400): 3 kg 400 g', tool={'k': 'scale', 'mode': 'dial', 'value': 3.4, 'max': 4, 'step': 1, 'minor': 10, 'unit': 'kg'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 1,000 g ÷ 5 with your number cards.', choices=[100, 200, 300], answer=200, correct_when='Shows 200 g (number cards, arrow cards or base ten): 200 g', tool={'k': 'numberline', 'from': 2000, 'to': 3000, 'step': 200}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ kg ... g.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '2 kg ___ g.', 'choices': [599, 600, 601], 'answer': 600, 'card': 'number'}], correct_when='Says 2 kg 600 g (or holds up 2 and 600): 2 kg 600 g', tool={'k': 'numberline', 'from': 2000, 'to': 3000, 'step': 200}),
        dict(mode='build', prompt='Use the number line to show 1 kg 800 g.', correct_when='Builds it: An arrow on the 8th mark after 1 kg.', tool={'k': 'numberline', 'from': 1000, 'to': 2000, 'step': 100}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 3; 5; B', tool={'k': 'scale', 'mode': 'dial', 'value': 3, 'max': 4, 'step': 1, 'minor': 10, 'unit': 'kg'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[0, 100, 200], answer=100, correct_when='Shows 100 g (number cards, arrow cards or base ten): 100 g; 1 kg 500 g', tool={'k': 'numberline', 'from': 1000, 'to': 2000, 'step': 100}),
        dict(mode='say', prompt='Tell me each answer.', frame='___ and ___.', correct_when='Says them (or holds up the number cards): 1 kg; 1,000', tool={'k': 'compare', 'a': 900, 'b': 1000}),
    ],
})

# g2-sheet-pictures (5 Dec): the picture the child reads prints large on paper, as on the slide (defs/_pic_size.py).
from defs._pic_size import focus_on_paper as _focus  # noqa: E402
_focus(L, 45, 160, which=[('ido', 0), ('youdo', 0)]); _focus(L, 40, 160, which=[('youdo', 7)])
