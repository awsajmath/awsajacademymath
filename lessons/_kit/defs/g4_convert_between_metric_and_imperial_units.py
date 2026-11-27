"""Grade 4 · Convert between metric and imperial units.
Sources: WRM Y5 Summer Block 5 (Converting units) Step 4 teaching slides, worksheet, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). Imperial (US customary) and metric units are linked by facts that are about right:
1 inch ≈ 2.5 cm, 1 kg ≈ 2.2 lb, 1 mile ≈ 1.6 km. Use the fact and a double number line: count up the same number of
steps on both lines (2 inches ≈ 5 cm). Feet and inches (12 inches in 1 foot) for heights. UK pints and stones are
left out (not used in the US or Qatar). Pictures are our own: double number lines (two aligned lines) and fact cards.
Year build yb51 (24 Nov)."""
from defs._yb51 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, choices, wq, Wm, calc, mc, tf_rows,
                        lines, yes_no, finish, dnl, fact_card, rect)

CV = lambda f, t, k, rows: {"k": "convert", "from": f, "to": t, "factor": k, "rows": rows}
IN = fact_card("1 inch ≈ 2.5 cm")
KG = fact_card("1 kg ≈ 2.2 pounds (lb)")
MI = fact_card("1 mile ≈ 1.6 km")
FT = fact_card("1 foot = 12 inches")

WARM4 = [
    calc("8 × 6 =", "48", "Multiplication", "fluency"),
    Wm(wq("Find the perimeter.", rect(5, 2, "5 cm", "2 cm", unit=36), "{B} cm"), "14", "Perimeter of a 5 cm by 2 cm rectangle", "Perimeter", "last week"),
    Wm(big("5/10 + 5/10 + 5/10 = {B}"), "15/10", "5/10 + 5/10 + 5/10 = ___", "Fractions", "last month"),
    calc("25 × 4 =", "100", "Multiplication", "last term"),
]

L = dict(
    id="G4_Convert_between_metric_and_imperial_units", warm_h=30, check_h=46,
    tools=["convert", "numberline", "ruler"],
    grade="Grade 4",
    title="Convert between metric and imperial units",
    ican="I can use a fact to convert between inches and cm, pounds and kg, miles and km.",
    ccss="4.MD.A.1, 4.MD.A.2",
    wrm="WRM Year 5 · Summer Block 5 · Step 4",
    prereq=[
        dict(q=big("2.5 cm + 2.5 cm = {B} cm"), a="5", slide="2.5 cm + 2.5 cm = ___ cm"),
        dict(q=big("1 m = {B} cm"), a="100", slide="1 meter = ___ centimeters"),
        dict(q=big("1 foot = {B} inches"), a="12", slide="1 foot = ___ inches"),
    ],
    intro=dict(
        vocab=[("metric", "units like cm, m, kg, km"), ("imperial", "units like inches, feet, pounds, miles"), ("about", "close to (≈)")],
        svg=dnl("inches", "cm", [0, 1, 2, 3, 4], [0, 2.5, 5, 7.5, 10]),
        rule="Use the fact: 1 inch ≈ 2.5 cm. Count the same steps on both lines. ≈ means “is about”.",
        stem="___ inches is about ___ cm because each inch is about 2.5 cm.",
    ),
    ido=[
        dict(wide=True, prompt="1 inch ≈ 2.5 cm. Complete the double number line.", svg=dnl("inches", "cm", [0, 1, 2, 3, 4], [0, 2.5, None, None, None]),
             work=big("4 inches is about {B} cm"), a="5, 7.5, 10. 4 inches ≈ 10 cm.",
             notes="Each step on the top line is 1 inch. Each step on the bottom line is 2.5 cm. Count up: 2.5, 5, 7.5, 10."),
        dict(prompt="Use the fact: 1 kg ≈ 2.2 lb. Convert.", work=big("3 kg is about {B} lb"), a="6.6 lb",
             notes="3 kg is 3 lots of 2.2 lb: 2.2 + 2.2 + 2.2 = 6.6. So 3 kg is about 6.6 pounds."),
        dict(prompt="Omar is 4 feet 8 inches tall. Find his height in inches. Use the fact: 1 foot = 12 inches.", work=big("{B} inches"), a="56 inches",
             notes="4 feet = 4 × 12 = 48 inches. 48 + 8 = 56 inches. This one is exact (=), not about."),
    ],
    wedo=[
        dict(wide=True, prompt="1 inch ≈ 2.5 cm. Convert.", svg=dnl("inches", "cm", [0, 2, 4, 6], [0, 5, 10, None]), work=big("6 inches is about {B} cm"), a="15 cm",
             notes="2 inches ≈ 5 cm, so each step adds 5: 5, 10, 15."),
        dict(prompt="Use the fact: 1 kg ≈ 2.2 lb. Convert.", work=big("10 kg is about {B} lb"), a="22 lb", notes="10 lots of 2.2 = 22."),
        dict(wide=True, prompt="Go the other way. Convert cm to inches.", svg=dnl("inches", "cm", [0, 2, 4, 6, 8, None], [0, 5, 10, 15, 20, 25]),
             work=big("25 cm is about {B} inches"), a="10 inches", notes="Find 25 on the cm line. Read up: each 5 cm is 2 inches. 10 inches."),
        dict(prompt="Use the fact: 1 mile ≈ 1.6 km. Convert.", work=big("5 miles is about {B} km"), a="8 km", notes="5 lots of 1.6: 1.6, 3.2, 4.8, 6.4, 8."),
    ],
    youdo=[
        dict(stars=1, prompt="1 inch ≈ 2.5 cm. Convert.", svg=dnl("inches", "cm", [0, 1, 2], [0, 2.5, None], w=420), work=big("2 inches is about {B} cm"), a="5 cm"),
        dict(stars=1, prompt="Use the fact: 1 kg ≈ 2.2 lb. Convert.", work=big("5 kg is about {B} lb"), a="11 lb"),
        dict(stars=1, prompt="Use the fact: 1 foot = 12 inches. Convert.", work=big("3 feet = {B} inches"), a="36 inches"),
        dict(stars=2, wide=True, prompt="Convert cm to inches.", svg=dnl("inches", "cm", [0, 2, 4, 6, None], [0, 5, 10, 15, 20]), work=big("20 cm is about {B} inches"), a="8 inches"),
        dict(stars=2, wide=True, prompt="A bag of rice is 4 kg. 1 kg ≈ 2.2 lb. About how many pounds is it? Circle one.",
             work=mc(["2.2 lb", "4 lb", "8.8 lb", "6.2 lb"]), a="c) 8.8 lb"),
        dict(stars=2, wide=True, prompt="Circle True or False.", work=tf_rows("10 miles ≈ 16 km", "1 kg is heavier than 1 lb.", "3 inches ≈ 3 cm"),
             a="True · True · False (3 inches ≈ 7.5 cm)"),
        dict(stars=3, wide=True, work=True, multistep=True, prompt="A dog has a mass of 25 kg. 1 kg ≈ 2.2 lb. About how many pounds is the dog?",
             a="20 kg ≈ 44 lb and 5 kg ≈ 11 lb, so 25 kg ≈ 55 lb."),
        dict(stars=3, wide=True, work=True, multistep=True, prompt="Ali is 4 feet 6 inches tall. 1. Find his height in inches. 2. About how many cm is that? (1 inch ≈ 2.5 cm)",
             a="4 × 12 = 48. 48 + 6 = 54 inches. 54 × 2.5 = 135 cm."),
    ],
    exit=[
        dict(wide=True, prompt="1 inch ≈ 2.5 cm. Convert.", work=big("8 inches is about {B} cm"), a="20 cm"),
        dict(wide=True, prompt="1 kg ≈ 2.2 lb. Convert.", work=big("2 kg is about {B} lb"), a="4.4 lb"),
    ],
)
L["student_intro"] = "In this lesson we will change inches to cm, kg to pounds and miles to km. We use a fact and a double number line."
finish_warm(L, WARM4, "Multiplication chart for box 1; squared paper to draw the rectangle for box 2; a tenths strip for box 3; 4 groups of 25 for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 5 · Step 4 · Convert between metric and imperial units"
L["guide_url"] = "https://drive.google.com/file/d/1TBnXytIlEF7ZOMaen2zlx98AJpCzTTWh/view"
L["guide"] = guide(
    one="A conversion fact links an imperial unit to a metric unit; count the same number of steps on both lines of a double number line: “4 inches is about 10 cm because each inch is about 2.5 cm.”",
    dnm="≈ means about: the facts are close, not exact. Feet and inches (12 in 1 foot) are exact. Keep both lines lined up step for step.",
    model="A double number line: inches on top, cm below, the same steps lined up.",
    avoid="UK pints and stones. Exact conversions within one system beyond feet and inches (other lessons).",
    strands=["multiplication (fluency)", "perimeter (last week)", "fractions (last month)", "multiplication (last term)"],
    checks=["2.5 cm + 2.5 cm = 5 cm.", "1 m = 100 cm.", "1 foot = 12 inches."],
    gate="if adding 2.5 or 2.2 is not secure, stop: count in 2.5s on a number line together before converting.",
    vocab=[("metric", "units like cm, m, kg, km"), ("imperial", "units like inches, feet, pounds, miles"), ("about", "close to (≈)")],
    words=["“What is the fact?”", "“1 step on top is ___ steps below.”", "“How many lots of 2.5?”", "“Is it exact or about?”"],
    routine="Read the fact → draw or use the double number line → count the same steps → write ≈ and the unit.",
    route=["Fact 1 inch ≈ 2.5 cm on a double number line.", "Count up: 4 inches ≈ 10 cm.", "Repeat the fact: 3 kg ≈ 3 × 2.2 = 6.6 lb.",
           "Feet and inches: 4 feet 8 inches = 56 inches.", "Go back: 25 cm ≈ 10 inches."],
    ido_watch=["<b>Uses 1 inch = 1 cm:</b> “Look at the ruler: 1 inch is longer.”", "<b>Mixes up the lines:</b> “Which line is inches?”"],
    talk="Partner A says the fact; partner B counts the steps on the double number line aloud. Swap.",
    wedo_watch=["<b>Multiplies when going back:</b> “Read across from cm to inches.”", "<b>Forgets the 8 inches:</b> “4 feet AND 8 inches.”"],
    stuck="Give the double number line with the first 2 steps filled; count on.",
    indep="Check every student's first ★ problem within 2 minutes. Fact cards on desks; ★★★ problems have grid paper.",
    skip="Protect: one fact, forward on a double number line. Leave going backwards and the 2-step problems (★★★) until counting on is secure.",
    exits=["8 inches ≈ 20 cm: counts in 2.5s.", "2 kg ≈ 4.4 lb: doubles 2.2."],
    show="Show “3 inches ≈ 3 cm”. “Hold up an inch ruler and a cm ruler. Are they the same?”",
    stems="“___ inches is about ___ cm.” “Each inch is about 2.5 cm.” “___ kg is about ___ pounds.”",
    support="Inch and cm ruler, fact cards, number line in 2.5s, calculators for checking.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: metric, imperial, about.",
                      point="The facts are about right, not exact, so we write ≈. Each inch matches about 2.5 cm, so more inches always means 2.5 times as many cm.",
                      ell="Hold a ruler with inches and cm: point to 1 inch and to 2.5 cm. Say “about the same”. Students echo.",
                      student="“4 inches is about 10 cm because each inch is about 2.5 cm.” Choral, partner, alone.",
                      tier2="Use a real ruler with inches and cm; count along both edges.",
                      watch="Students who think 1 inch = 1 cm. Response: “Look at the ruler. Which is longer?”")

attach(L, {
    "prereq": [
        N("In this problem we add 2.5 cm and 2.5 cm.", "2 half centimeters make 1 cm, so 2.5 cm and 2.5 cm make 5 cm.", ["2 cm and 2 cm make 4 cm.", "2 halves make 1 more cm.", "5 cm."], "Frame: “2.5 cm and 2.5 cm make 5 cm.”",
          "Number line in halves.", "Writing 4.10 cm. Response: “2 halves make 1 whole cm.”", tools=[{"k": "numberline", "min": 0, "max": 10, "step": 0.5}]),
        N("In this problem we recall a metric fact.", "1 m = 100 cm.", ["Say: 1 meter is 100 cm.", "Write 100."], "Frame: “1 meter is 100 cm.”", "A meter stick.",
          "Writing 10. Response: “Look at the meter stick.”", tools=[CV("m", "cm", 100, [1, 2])]),
        N("In this problem we recall feet and inches.", "1 foot = 12 inches.", ["Say: 1 foot is 12 inches.", "Write 12."], "Frame: “1 foot is 12 inches.”", "A foot ruler.",
          "Writing 10. Response: “Count the inches on the ruler.”", stuck="Gate: if 2.5 steps are not secure, count in 2.5s first.", tools=[CV("feet", "inches", 12, [1, 2])]),
    ],
    "ido": [
        N("In this problem we use a double number line.", "Every inch matches about 2.5 cm, so the cm line goes up by 2.5 each step: 4 inches ≈ 10 cm.",
          ["Top line: 1 inch each step.", "Bottom line: + 2.5 each step.", "2.5, 5, 7.5, 10.", "4 inches ≈ 10 cm."], "Point: “inches” top, “cm” below. Echo.",
          "Use a real ruler with both edges.", "Writing 4 cm. Response: “1 inch is about 2.5 cm.”", say="“1 step on top is 2.5 below.”", student="“4 inches is about 10 cm.”",
          tools=[CV("inches", "cm", 2.5, [1, 2, 3, 4])]),
        N("In this problem we repeat the fact.", "3 kg is 3 lots of 2.2 lb: 6.6 lb.", ["Fact: 1 kg ≈ 2.2 lb.", "3 lots: 2.2, 4.4, 6.6.", "3 kg ≈ 6.6 lb."],
          "Frame: “3 kg is about 6.6 pounds.”", "Count in 2.2s on a number line.", "Writing 5.2 (adds 3). Response: “3 lots of 2.2.”", tools=[CV("kg", "lb", 2.2, [1, 2, 3])]),
        N("In this problem we use feet and inches.", "4 feet is 4 × 12 = 48 inches; add 8 more: 56. Exact.", ["4 × 12 = 48.", "48 + 8 = 56.", "56 inches."],
          "Frame: “4 feet is 48 inches.”", "Bar model: 12, 12, 12, 12, 8.", "Writing 48 (forgets 8). Response: “4 feet AND 8 inches.”", tools=[CV("feet", "inches", 12, [1, 2, 3, 4])]),
    ],
    "wedo": [
        N("In this problem we count in 5s.", "2 inches ≈ 5 cm, so 6 inches ≈ 15 cm.", ["Step: 2 inches ≈ 5 cm.", "5, 10, 15."], "Partner A: top; B: bottom.",
          "Point to each step.", "Writing 12. Response: “Read the bottom line.”", tools=[CV("inches", "cm", 2.5, [2, 4, 6])]),
        N("In this problem we use 10 lots.", "10 lots of 2.2 = 22 lb.", ["2.2 × 10.", "22."], "Frame: “10 kg is about 22 pounds.”", "Place value chart.",
          "Writing 12.2. Response: “10 lots, not plus 10.”", tools=[CV("kg", "lb", 2.2, [1, 5, 10])]),
        N("In this problem we go back to inches.", "Find 25 cm on the bottom line; read up: 10 inches.", ["Find 25 on the cm line.", "Read the top: 10.", "25 cm ≈ 10 inches."],
          "Frame: “25 cm is about 10 inches.”", "Finger up from 25.", "Writing 62.5 (multiplies). Response: “cm to inches: fewer inches.”", tools=[CV("cm", "inches", 0.4, [5, 10, 25])]),
        N("In this problem we use miles.", "5 lots of 1.6 = 8 km.", ["1.6, 3.2, 4.8, 6.4, 8.", "8 km."], "Frame: “5 miles is about 8 km.”", "Number line in 1.6s.",
          "Writing 6.6. Response: “5 lots of 1.6.”", tools=[CV("miles", "km", 1.6, [1, 2, 5])]),
    ],
    "youdo": [
        N("In this problem we count in 2.5s.", "2 inches ≈ 5 cm.", ["2.5, 5.", "5 cm."], "Frame: “2 inches is about 5 cm.”", "Real ruler.",
          "Writing 2. Response: “1 inch is about 2.5 cm.”", tell="“Each inch is about 2.5 cm.”", tools=[CV("inches", "cm", 2.5, [1, 2])]),
        N("In this problem we use kg and pounds.", "5 lots of 2.2 = 11 lb.", ["2.2, 4.4, 6.6, 8.8, 11.", "11 lb."], "Frame: “5 kg is about 11 pounds.”",
          "Count in 2.2s.", "Writing 7.2. Response: “5 lots of 2.2.”", tell="“Count in 2.2s.”", tools=[CV("kg", "lb", 2.2, [1, 5])]),
        N("In this problem we use feet.", "3 × 12 = 36 inches.", ["12, 24, 36.", "36 inches."], "Frame: “3 feet is 36 inches.”", "Foot rulers.",
          "Writing 15. Response: “3 lots of 12.”", tell="“1 foot is 12 inches.”", tools=[CV("feet", "inches", 12, [1, 3])]),
        N("In this problem we go back to inches.", "20 cm on the bottom line; read up: 8 inches.", ["Find 20 cm.", "Read up: 8."], "Frame: “20 cm is about 8 inches.”",
          "Finger up from 20.", "Writing 50. Response: “Fewer inches than cm.”", tell="“Read from the cm line up.”", tools=[CV("cm", "inches", 0.4, [5, 10, 20])]),
        N("In this problem we choose an estimate.", "4 lots of 2.2 = 8.8 lb.", ["2.2 × 4 = 8.8.", "Circle c)."], "Read the choices aloud.", "Count in 2.2s.",
          "Circling b) 4 lb. Response: “1 kg is more than 1 pound.”", tell="“More pounds than kg.”", tools=[CV("kg", "lb", 2.2, [1, 4])]),
        N("In this problem we decide true or false.", "10 × 1.6 = 16: true. 1 kg ≈ 2.2 lb: true. 3 inches ≈ 7.5 cm: false.", ["Check each with the fact."],
          "Read each line aloud.", "Fact cards.", "Marking the last true. Response: “1 inch is about 2.5 cm.”", tell="“Use the fact cards.”", tools=[CV("miles", "km", 1.6, [10])]),
        N("In this problem we convert a big amount.", "Split 25 kg into 20 and 5: 44 + 11 = 55 lb.", ["20 kg ≈ 44 lb.", "5 kg ≈ 11 lb.", "44 + 11 = 55."],
          "Frame: “The dog is about 55 pounds.”", "Table: 1, 5, 10, 20 kg.", "Writing 27.2. Response: “25 lots of 2.2.”", tell="“Split the kg into easy parts.”",
          reveals="Partitions to convert. Skip if overloaded.", tools=[CV("kg", "lb", 2.2, [5, 10, 20, 25])]),
        N("In this problem we do 2 steps.", "Feet to inches is exact (54); inches to cm is about (135).", ["4 × 12 + 6 = 54.", "54 × 2.5: 50 × 2.5 = 125, 4 × 2.5 = 10.", "135 cm."],
          "Number the 2 steps.", "Bar model for step 1.", "Forgetting the 6 inches. Response: “4 feet AND 6 inches.”", tell="“Step 1 inches, step 2 cm.”",
          reveals="Chains 2 conversions. Skip if overloaded.", tools=[CV("inches", "cm", 2.5, [10, 50, 54])]),
    ],
    "exit": [
        N("In this problem we convert alone.", "20 cm.", ["8 lots of 2.5."], "Read aloud.", "Read aloud; no prompting.", "Writing 10.5. Note it.", reveals="Uses the inch fact."),
        N("In this problem we convert kg.", "4.4 lb.", ["2.2 + 2.2."], "Read aloud.", "Read aloud.", "Writing 4.2. Note it for tomorrow.", reveals="Uses the kg fact."),
    ],
})
finish(L)
