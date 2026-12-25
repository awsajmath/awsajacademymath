"""Grade 4 · Convert between metric and customary units.
Sources: WRM Y5 Summer Block 5 (Converting units) Step 4 teaching slides, worksheet, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). Customary (US customary) and metric units are linked by facts that are about right:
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
    Wm(wq("Circle the bigger fraction.") + choices(["1/4", "1/6"]), "1/4", "Which is bigger: 1/4 or 1/6?", "Fractions", "earlier grade"),
    calc("700 − 365 =", "335", "Subtraction", "last term"),
]

L = dict(
    id="G4_Convert_between_metric_and_imperial_units", warm_h=30, check_h=46,
    tools=["convert", "numberline", "ruler"],
    grade="Grade 4",
    title="Convert between metric and customary units",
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
        dict(prompt="Omar is 4 feet 8 inches tall. Find Omar's height in inches. Use the fact: 1 foot = 12 inches.", work=big("{B} inches"), a="56 inches",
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
        dict(stars=3, wide=True, work=True, multistep=True, prompt="Ali is 4 feet 6 inches tall. 1. Find Ali's height in inches. 2. About how many cm is that? (1 inch ≈ 2.5 cm)",
             a="4 × 12 = 48. 48 + 6 = 54 inches. 54 × 2.5 = 135 cm."),
    ],
    exit=[
        dict(wide=True, prompt="1 inch ≈ 2.5 cm. Convert.", work=big("8 inches is about {B} cm"), a="20 cm"),
        dict(wide=True, prompt="1 kg ≈ 2.2 lb. Convert.", work=big("2 kg is about {B} lb"), a="4.4 lb"),
    ],
)
L["student_intro"] = "In this lesson we will change inches to cm, kg to pounds and miles to km. We use a fact and a double number line."
finish_warm(L, WARM4, "Multiplication chart for box 1; squared paper to draw the rectangle for box 2; fraction strips for box 3; base 10 for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 5 · Step 4 · Convert between metric and customary units"
L["guide_url"] = "https://drive.google.com/file/d/1TBnXytIlEF7ZOMaen2zlx98AJpCzTTWh/view"
L["guide"] = guide(
    one="A conversion fact links a customary unit to a metric unit; count the same number of steps on both lines of a double number line: “4 inches is about 10 cm because each inch is about 2.5 cm.”",
    dnm="≈ means about: the facts are close, not exact. Feet and inches (12 in 1 foot) are exact. Keep both lines lined up step for step.",
    model="A double number line: inches on top, cm below, the same steps lined up.",
    avoid="UK pints and stones. Exact conversions within one system beyond feet and inches (other lessons).",
    strands=["multiplication (fluency)", "perimeter (last week)", "fractions (earlier grade)", "subtraction (last term)"],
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
    skip="Protect: one fact, forward on a double number line. Leave going backward and the 2-step problems (★★★) until counting on is secure.",
    exits=["8 inches ≈ 20 cm: counts in 2.5s.", "2 kg ≈ 4.4 lb: doubles 2.2."],
    show="Show “3 inches ≈ 3 cm”. “Hold up an inch ruler and a cm ruler. Are they the same?”",
    stems="“___ inches is about ___ cm.” “Each inch is about 2.5 cm.” “___ kg is about ___ pounds.”",
    support="Inch and cm ruler, fact cards, number line in 2.5s, calculators for checking.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: metric, customary, about.",
                      point="The facts are about right, not exact, so we write ≈. Each inch matches about 2.5 cm, so more inches always means 2.5 times as many cm.",
                      ell="Hold a ruler with inches and cm: point to 1 inch and to 2.5 cm. Say “about the same”. Students echo.",
                      student="“4 inches is about 10 cm because each inch is about 2.5 cm.” Choral, partner, alone.",
                      tier2="Use a real ruler with inches and cm; count along both edges.",
                      watch="Students who think 1 inch = 1 cm. Response: “Look at the ruler. Which is longer?”")

attach(L, {
    "prereq": [
        N("In this problem we add 2.5 cm and 2.5 cm.", "2 half centimeters make 1 cm, so 2.5 cm and 2.5 cm make 5 cm.", ["2 cm and 2 cm make 4 cm.", "2 halves make 1 more cm.", "5 cm."], "Frame: “2.5 cm and 2.5 cm make 5 cm.”",
          "Number line in halves.", "Writing 4.10 cm. Response: “2 halves make 1 whole cm.”", tools=[{"k": "numberline", "from": 0, "to": 6, "step": 0.5, "decimals": 1, "labels": [0, 1, 2, 2.5, 3, 4, 5, 6], "jumps": [[0, 2.5, "2.5"], [2.5, 5, "2.5"]]}]),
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
          reveals="Breaks apart to convert. Skip if overloaded.", tools=[CV("kg", "lb", 2.2, [5, 10, 20, 25])]),
        N("In this problem we do 2 steps.", "Feet to inches is exact (54); inches to cm is about (135).", ["4 × 12 + 6 = 54.", "54 × 2.5: 50 × 2.5 = 125, 4 × 2.5 = 10.", "135 cm."],
          "Number the 2 steps.", "Bar model for step 1.", "Forgetting the 6 inches. Response: “4 feet AND 6 inches.”", tell="“Step 1 inches, step 2 cm.”",
          reveals="Chains 2 conversions. Skip if overloaded.", tools=[CV("inches", "cm", 2.5, [10, 50, 54])]),
    ],
    "exit": [
        N("In this problem we convert alone.", "20 cm.", ["8 lots of 2.5."], "Read aloud.", "Read aloud; no prompting.", "Writing 10.5. Note it.", reveals="Uses the inch fact."),
        N("In this problem we convert kg.", "4.4 lb.", ["2.2 + 2.2."], "Read aloud.", "Read aloud.", "Writing 4.2. Note it for tomorrow.", reveals="Uses the kg fact."),
    ],
})


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = dict(getattr(g, "kw", {}) or {})
            if kw:
                kw.setdefault("tools", s["tools"]); kw["support"] = s
                p["guide"] = gd(**kw)
            else:
                p["guide"] = g + _gd0(support=s)


RUL = lambda inch: {"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": inch}
RUC = lambda cm: {"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": cm}
NLS = lambda step, n, dec=1: {"k": "numberline", "from": 0, "to": round(step * n, 1), "step": step, "decimals": dec, "labels": "all",
                              "jumps": [[round(step * i, 1), round(step * (i + 1), 1), f"+{step}"] for i in range(n)]}


def _inch(n):
    cm = n * 2.5
    cm = int(cm) if cm == int(cm) else cm
    return _sup([f"Lay a ruler with inches on one edge and cm on the other.", f"Put a pencil from 0 to {n} inches.", f"Read the cm edge: about {cm} cm."],
                [f"Double number line: inches on top 0 to {n}, cm below.", f"Each inch step adds 2.5 cm: {n} inches ≈ {cm} cm."],
                "“Each inch is about 2.5 cm, so the cm number is bigger.”", [CV("inches", "cm", 2.5, list(range(1, n + 1))), RUL(n)])


def _kg(n):
    lb = round(n * 2.2, 1)
    lb = int(lb) if lb == int(lb) else lb
    return _sup([f"Put {n} bags of 1 kg on a balance (or {n} cards “1 kg ≈ 2.2 lb”).", f"Under each card write 2.2 lb.", f"Add the cards: {n} lots of 2.2 ≈ {lb} lb."],
                [f"Number line in 2.2s: {n} jumps from 0.", f"Land on {lb}."],
                "“1 kg is about 2.2 pounds. More kg, more lots of 2.2.”", [CV("kg", "lb", 2.2, list(range(1, n + 1)) if n <= 5 else [1, 5, n]), NLS(2.2, n) if n <= 5 else CV("kg", "lb", 2.2, [1, 10])])


_add_support(L, {
    "prereq": [
        _sup(["Lay 2 strips of 2.5 cm on a cm ruler, end to end.", "2 cm + 2 cm = 4 cm. 2 halves = 1 cm.", "They reach 5 cm."],
             ["Number line in halves: jump 2.5, jump 2.5 more.", "Land on 5."], "“2 halves make 1 whole cm.”", [RUC(5), NLS(2.5, 2)]),
        _sup(["Lay a meter stick on the floor.", "Count the cm along it in tens: 10, 20 ... 100."], ["Draw a bar of 1 m split into 10 parts of 10 cm."],
             "“1 meter is 100 cm.”", [CV("m", "cm", 100, [1, 2]), RUC(30)]),
        _sup(["Take a foot ruler.", "Count the inches along it: 12."], ["Draw a bar of 1 foot split into 12 inches."],
             "“1 foot is 12 inches. This is exact.”", [CV("feet", "inches", 12, [1, 2]), RUL(12)]),
    ],
    "ido": [_inch(4), _kg(3),
            _sup(["Lay 4 foot rulers end to end: 12, 24, 36, 48 inches.", "Add 8 more inches on a ruler: 56."],
                 ["Bar model: 12, 12, 12, 12 and 8.", "48 + 8 = 56 inches."], "“4 feet AND 8 inches: add the 8.”",
                 [CV("feet", "inches", 12, [1, 2, 3, 4]), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 12, 12, 12, 8], "unit": "inches", "answer": 56}])],
    "wedo": [_inch(6), _kg(10),
             _sup(["Lay a ruler with both edges. Find 25 cm on the cm edge.", "Read across to the inch edge: about 10 inches."],
                  ["Double number line: find 25 on the cm line.", "Each 5 cm is 2 inches: 5 lots of 2 = 10."],
                  "“Going back to inches, the number gets smaller: 25 cm ≈ 10 inches.”", [CV("cm", "inches", 0.4, [5, 10, 25]), RUC(25)]),
             _sup(["Make 5 cards “1 mile ≈ 1.6 km”.", "Add them in pairs: 1.6 + 1.6 = 3.2, twice = 6.4, plus 1.6 = 8."],
                  ["Number line in 1.6s: 5 jumps from 0.", "Land on 8."], "“5 lots of 1.6 km is about 8 km.”", [CV("miles", "km", 1.6, [1, 2, 5]), NLS(1.6, 5)])],
    "youdo": [_inch(2), _kg(5),
              _sup(["Lay 3 foot rulers end to end.", "Count the inches: 12, 24, 36."], ["Bar model: 3 parts of 12. Total 36."],
                   "“3 feet is 3 lots of 12 inches.”", [CV("feet", "inches", 12, [1, 2, 3]), {"k": "barmodel", "mode": "equal", "groups": 3, "each": 12, "total": "?", "answer": 36}]),
              _sup(["Lay a ruler with both edges. Find 20 cm.", "Read across to the inch edge: about 8 inches."],
                   ["Double number line: 5 cm steps under 2 inch steps.", "20 cm is 4 steps: 4 × 2 = 8 inches."],
                   "“Fewer inches than cm.”", [CV("cm", "inches", 0.4, [5, 10, 20]), RUC(20)]),
              _kg(4),
              _sup(["Use the 3 fact cards.", "10 miles: 10 lots of 1.6 = 16 km. True.", "Hold up a 1 kg bag and a 1 lb bag: 1 kg is heavier. 3 inches on a ruler: 7.5 cm, not 3."],
                   ["Double number line for inches and cm: 3 inches is under 7.5 cm."], "“Check each sentence with its fact.”",
                   [CV("miles", "km", 1.6, [1, 10]), CV("inches", "cm", 2.5, [1, 2, 3])]),
              _sup(["Write cards: 1 kg ≈ 2.2 lb, 5 kg ≈ 11 lb, 10 kg ≈ 22 lb, 20 kg ≈ 44 lb.", "Make 25 kg from 20 kg and 5 kg.", "Add: 44 + 11 = 55 lb."],
                   ["Table: kg 1, 5, 10, 20, 25 and lb under each.", "Bar model: 25 kg = 20 + 5, so 44 + 11."],
                   "“Split 25 kg into easy parts.”", [CV("kg", "lb", 2.2, [5, 10, 20, 25]), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [44, 11], "unit": "lb", "answer": 55}]),
              _sup(["Lay 4 foot rulers and 6 inches: 54 inches.", "Each inch ≈ 2.5 cm: 50 inches ≈ 125 cm, 4 inches ≈ 10 cm.", "125 + 10 = 135 cm."],
                   ["Step 1 bar model: 12, 12, 12, 12, 6 = 54.", "Step 2 table: 50 → 125, 4 → 10, 54 → 135."],
                   "“2 steps: first inches, then cm.”", [CV("feet", "inches", 12, [1, 4]), CV("inches", "cm", 2.5, [4, 50, 54])]),
              ],
    "exit": [_inch(8), _kg(2)],
})
finish(L)

L["warm4_guides"] = [
    gd(intro="In this box we multiply 8 × 6.", steps=["Find 5 × 6 = 30.", "Add 3 more sixes: 18.", "30 + 18 = 48."],
       point="8 × 6 is 8 groups of 6: 5 sixes (30) and 3 sixes (18) make 48.", ell="Frame: “8 groups of 6 is 48.”",
       tier2="Read the chart down the 6 column to row 8.", watch="Writing 46 or 54. Response: “Count 8 groups of 6.”",
       tools=[{"k": "multchart", "col": 6, "hit": [8, 6]}],
       support=_sup(["Make 8 rows of 6 counters.", "Count 5 rows: 30. Add 3 rows: 48."], ["Draw an 8 by 6 array split after 5 rows: 30 + 18."],
                    "“5 sixes and 3 sixes make 8 sixes.”", [{"k": "array", "rows": 8, "cols": 6, "split": 5, "showTotal": True}])),
    gd(intro="In this box we find the perimeter of a 5 cm by 2 cm rectangle.", steps=["Write all 4 sides: 5, 2, 5, 2.", "5 + 5 = 10. 2 + 2 = 4.", "10 + 4 = 14 cm."],
       point="Perimeter is the distance all the way around, so we add all 4 sides.", ell="Frame: “The perimeter is 14 cm.”",
       tier2="Trace around the rectangle and say each side.", watch="Writing 7 (2 sides) or 10 (area). Response: “How many sides?”",
       tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 2, 5, 2], "unit": "cm", "answer": 14}],
       support=_sup(["Make the rectangle with 4 sticks: 5, 2, 5, 2 cm.", "Lay them in a line and measure: 14 cm."], ["Label all 4 sides. Add them."],
                    "“Perimeter: all the way around, 4 sides.”", [RUC(14)])),
    gd(intro="In this box we compare 1/4 and 1/6.", steps=["Show 1 whole cut into 4 equal parts.", "Show the same whole cut into 6.", "1 quarter is bigger. Circle 1/4."],
       point="The same whole cut into fewer equal parts makes bigger parts, so 1/4 is bigger than 1/6.", ell="Frame: “1/4 is bigger than 1/6.”",
       tier2="Lay a 1/4 strip under a 1/6 strip.", watch="Circling 1/6 because 6 is bigger. Response: “More parts, so each part is smaller.”",
       tools=[{"k": "fractionlines", "dens": [4, 6], "marks": ["1/4", "1/6"]}],
       support=_sup(["Fold one paper strip into 4 equal parts, another into 6.", "Lay 1 part of each side by side: the quarter is longer."],
                    ["Draw 2 equal bars: one in 4 parts, one in 6. Shade 1 part of each."], "“Fewer parts, bigger parts.”",
                    [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "fractionbar", "den": 6, "shaded": 1}])),
    gd(intro="In this box we subtract 700 − 365.", steps=["Ones: 0 − 5. Exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "Ones: 10 − 5 = 5. Tens: 9 − 6 = 3.", "Hundreds: 6 − 3 = 3. Write 335."],
       point="700 has no tens or ones, so we exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", ell="Frame: “700 − 365 = 335.”",
       tier2="Count on from 365: 5 to 370, 30 to 400, 300 to 700.", watch="Writing 465 (smaller from bigger). Response: “0 − 5: can we? Exchange.”",
       tools=[{"k": "column", "op": "-", "a": 700, "b": 365}],
       support=_sup(["Build 700 with 7 hundred flats.", "Swap 1 flat for 10 rods, 1 rod for 10 cubes.", "Take away 365. Count: 335."],
                    ["Number line: count on from 365 to 370 (5), to 400 (30), to 700 (300). 5 + 30 + 300 = 335."], "“No tens or ones: exchange first.”",
                    [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 700},
                     {"k": "numberline", "from": 350, "to": 700, "step": 50, "open": True, "jumps": [[365, 370, "+5"], [370, 400, "+30"], [400, 700, "+300"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "hit": [8, 6]}, {"k": "array", "rows": 8, "cols": 6, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 6}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 2, 5, 2], "unit": "cm", "answer": 14}, {"k": "barbuilder", "story": "Find the perimeter.  cm", "target": {"mode": "partwhole", "whole": "?", "parts": [5, 2, 5, 2], "unit": "cm", "answer": 14}}, {"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": "all", "marks": [14]}],
        [{"k": "fractionlines", "dens": [4, 6], "marks": ["1/4", "1/6"]}, {"k": "fractionstrips", "dens": [1, 4, 6], "line": "1/4"}, {"k": "fractionbar", "den": 4, "shaded": 1}],
        [{"k": "column", "op": "-", "a": 700, "b": 365}, {"k": "base10", "a": 700, "b": 365, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 700}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 6, "step": 0.5, "decimals": 1, "labels": [0, 1, 2, 2.5, 3, 4, 5, 6], "jumps": [[0, 2.5, "2.5"], [2.5, 5, "2.5"]]}, {"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 5}],
        [{"k": "convert", "from": "m", "to": "cm", "factor": 100, "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}}, {"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 30}],
        [{"k": "convert", "from": "feet", "to": "inches", "factor": 12, "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "feet"}, "bottom": {"from": 0, "to": 24, "step": 12, "label": "inches"}}, {"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 12}],
    ],
    "ido": [
        [{"k": "convert", "from": "inches", "to": "cm", "factor": 2.5, "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "inches"}, "bottom": {"from": 0, "to": 10, "step": "2.5", "label": "cm"}}, {"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 4}],
        [{"k": "convert", "from": "kg", "to": "lb", "factor": 2.2, "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": "6.6", "step": "2.2", "label": "lb"}}, {"k": "ratiotable", "rows": ["kg", "lb"], "pairs": [[1, "2.2"], [2, "4.4"], [3, "6.6"]]}],
        [{"k": "convert", "from": "feet", "to": "inches", "factor": 12, "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "feet"}, "bottom": {"from": 0, "to": 48, "step": 12, "label": "inches"}}, {"k": "ratiotable", "rows": ["feet", "inches"], "pairs": [[1, 12], [2, 24], [3, 36], [4, 48]]}],
    ],
    "wedo": [
        [{"k": "convert", "from": "inches", "to": "cm", "factor": 2.5, "rows": [2, 4, 6]}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "inches"}, "bottom": {"from": 0, "to": 15, "step": "2.5", "label": "cm"}}, {"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 6}],
        [{"k": "convert", "from": "kg", "to": "lb", "factor": 2.2, "rows": [1, 5, 10]}, {"k": "doublenumberline", "top": {"from": 0, "to": 10, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 22, "step": "2.2", "label": "lb"}}, {"k": "ratiotable", "rows": ["kg", "lb"], "pairs": [[1, "2.2"], [5, 11], [10, 22]]}],
        [{"k": "convert", "from": "cm", "to": "inches", "factor": 0.4, "rows": [5, 10, 25]}, {"k": "doublenumberline", "top": {"from": 0, "to": 25, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 10, "step": "0.4", "label": "inches"}}, {"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 25}],
        [{"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [1, 2, 5]}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "miles"}, "bottom": {"from": 0, "to": 8, "step": "1.6", "label": "km"}}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[1, "1.6"], [2, "3.2"], [5, 8]]}],
    ],
    "youdo": [
        [{"k": "convert", "from": "inches", "to": "cm", "factor": 2.5, "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "inches"}, "bottom": {"from": 0, "to": 5, "step": "2.5", "label": "cm"}}, {"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 2}],
        [{"k": "convert", "from": "kg", "to": "lb", "factor": 2.2, "rows": [1, 5]}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 11, "step": "2.2", "label": "lb"}}, {"k": "ratiotable", "rows": ["kg", "lb"], "pairs": [[1, "2.2"], [5, 11]]}],
        [{"k": "convert", "from": "feet", "to": "inches", "factor": 12, "rows": [1, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "feet"}, "bottom": {"from": 0, "to": 36, "step": 12, "label": "inches"}}, {"k": "ratiotable", "rows": ["feet", "inches"], "pairs": [[1, 12], [3, 36]]}],
        [{"k": "convert", "from": "cm", "to": "inches", "factor": 0.4, "rows": [5, 10, 20]}, {"k": "doublenumberline", "top": {"from": 0, "to": 20, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 8, "step": "0.4", "label": "inches"}}, {"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 20}],
        [{"k": "convert", "from": "kg", "to": "lb", "factor": 2.2, "rows": [1, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": "8.8", "step": "2.2", "label": "lb"}}, {"k": "ratiotable", "rows": ["kg", "lb"], "pairs": [[1, "2.2"], [4, "8.8"]]}],
        [{"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [10]}, {"k": "doublenumberline", "top": {"from": 0, "to": 10, "step": 1, "label": "miles"}, "bottom": {"from": 0, "to": 16, "step": "1.6", "label": "km"}}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[10, 16]]}],
        [{"k": "convert", "from": "kg", "to": "lb", "factor": 2.2, "rows": [5, 10, 20, 25]}, {"k": "doublenumberline", "top": {"from": 0, "to": 25, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 55, "step": "2.2", "label": "lb"}}, {"k": "ratiotable", "rows": ["kg", "lb"], "pairs": [[5, 11], [10, 22], [20, 44], [25, 55]]}],
        [{"k": "convert", "from": "inches", "to": "cm", "factor": 2.5, "rows": [10, 50, 54]}, {"k": "doublenumberline", "top": {"from": 0, "to": 54, "step": 1, "label": "inches"}, "bottom": {"from": 0, "to": 135, "step": "2.5", "label": "cm"}}, {"k": "ratiotable", "rows": ["inches", "cm"], "pairs": [[10, 25], [50, 125], [54, 135]]}],
    ],
    "exit": [
        [{"k": "convert", "from": "inches", "to": "cm", "factor": 2.5, "rows": [1, 2, 3, 4, 5, 6, 7, 8]}, {"k": "doublenumberline", "top": {"from": 0, "to": 8, "step": 1, "label": "inches"}, "bottom": {"from": 0, "to": 20, "step": "2.5", "label": "cm"}}, {"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 8}],
        [{"k": "convert", "from": "kg", "to": "lb", "factor": 2.2, "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": "4.4", "step": "2.2", "label": "lb"}}, {"k": "ratiotable", "rows": ["kg", "lb"], "pairs": [[1, "2.2"], [2, "4.4"]]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 6, "split": 5, "showTotal": True}, {"k": "array", "rows": 8, "cols": 6, "split": 5, "showTotal": True}),
        ({"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 14}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 2, 5, 2], "unit": "cm", "answer": 14}),
        ([{"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1}], {"k": "fractionbar", "den": 4, "shaded": 1}),
        ([{"k": "base10", "a": 700, "b": 365, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 700}], {"k": "numberline", "from": 350, "to": 700, "step": 50, "open": True, "jumps": [[365, 370, "+5"], [370, 400, "+30"], [400, 700, "+300"]]}),
    ],
    "prereq": [
        ({"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 5}, {"k": "numberline", "from": 0, "to": 5.0, "step": 2.5, "decimals": 1, "labels": "all", "jumps": [[0.0, 2.5, "+2.5"], [2.5, 5.0, "+2.5"]]}),
        ({"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 30}, {"k": "convert", "from": "m", "to": "cm", "factor": 100, "rows": [1, 2]}),
        ({"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 12}, {"k": "convert", "from": "feet", "to": "inches", "factor": 12, "rows": [1, 2]}),
    ],
    "ido": [
        ({"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 4}, [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "inches"}, "bottom": {"from": 0, "to": 10, "step": "2.5", "label": "cm"}}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [4]}]),
        ({"k": "convert", "from": "kg", "to": "lb", "factor": 2.2, "rows": [1, 2, 3]}, {"k": "numberline", "from": 0, "to": 6.6, "step": 2.2, "decimals": 1, "labels": "all", "jumps": [[0.0, 2.2, "+2.2"], [2.2, 4.4, "+2.2"], [4.4, 6.6, "+2.2"]]}),
        ({"k": "convert", "from": "feet", "to": "inches", "factor": 12, "rows": [1, 2, 3, 4]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 12, 12, 12, 8], "unit": "inches", "answer": 56}),
    ],
    "wedo": [
        ({"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 6}, [{"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "inches"}, "bottom": {"from": 0, "to": 15, "step": "2.5", "label": "cm"}}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [6]}]),
        ({"k": "convert", "from": "kg", "to": "lb", "factor": 2.2, "rows": [1, 5, 10]}, {"k": "convert", "from": "kg", "to": "lb", "factor": 2.2, "rows": [1, 10]}),
        ({"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 25}, [{"k": "doublenumberline", "top": {"from": 0, "to": 25, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 10, "step": "0.4", "label": "inches"}}, {"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": "all", "marks": [25]}]),
        ({"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [1, 2, 5]}, {"k": "numberline", "from": 0, "to": 8.0, "step": 1.6, "decimals": 1, "labels": "all", "jumps": [[0.0, 1.6, "+1.6"], [1.6, 3.2, "+1.6"], [3.2, 4.8, "+1.6"], [4.8, 6.4, "+1.6"], [6.4, 8.0, "+1.6"]]}),
    ],
    "youdo": [
        ({"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 2}, [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "inches"}, "bottom": {"from": 0, "to": 5, "step": "2.5", "label": "cm"}}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [2]}]),
        ({"k": "convert", "from": "kg", "to": "lb", "factor": 2.2, "rows": [1, 2, 3, 4, 5]}, {"k": "numberline", "from": 0, "to": 11.0, "step": 2.2, "decimals": 1, "labels": "all", "jumps": [[0.0, 2.2, "+2.2"], [2.2, 4.4, "+2.2"], [4.4, 6.6, "+2.2"], [6.6, 8.8, "+2.2"], [8.8, 11.0, "+2.2"]]}),
        ({"k": "convert", "from": "feet", "to": "inches", "factor": 12, "rows": [1, 2, 3]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 12, "total": "?", "answer": 36}),
        ({"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 20}, [{"k": "doublenumberline", "top": {"from": 0, "to": 20, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 8, "step": "0.4", "label": "inches"}}, {"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": "all", "marks": [20]}]),
        ({"k": "convert", "from": "kg", "to": "lb", "factor": 2.2, "rows": [1, 2, 3, 4]}, {"k": "numberline", "from": 0, "to": 8.8, "step": 2.2, "decimals": 1, "labels": "all", "jumps": [[0.0, 2.2, "+2.2"], [2.2, 4.4, "+2.2"], [4.4, 6.6, "+2.2"], [6.6, 8.8, "+2.2"]]}),
        ({"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [1, 10]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 10, "step": 1, "label": "miles"}, "bottom": {"from": 0, "to": 16, "step": "1.6", "label": "km"}}, {"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [10]}]),
        ({"k": "convert", "from": "kg", "to": "lb", "factor": 2.2, "rows": [5, 10, 20, 25]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [44, 11], "unit": "lb", "answer": 55}),
        ({"k": "convert", "from": "feet", "to": "inches", "factor": 12, "rows": [1, 4]}, {"k": "convert", "from": "feet", "to": "inches", "factor": 12, "rows": [1, 4]}),
    ],
    "exit": [
        ({"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 8}, [{"k": "doublenumberline", "top": {"from": 0, "to": 8, "step": 1, "label": "inches"}, "bottom": {"from": 0, "to": 20, "step": "2.5", "label": "cm"}}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [8]}]),
        ({"k": "convert", "from": "kg", "to": "lb", "factor": 2.2, "rows": [1, 2]}, {"k": "numberline", "from": 0, "to": 4.4, "step": 2.2, "decimals": 1, "labels": "all", "jumps": [[0.0, 2.2, "+2.2"], [2.2, 4.4, "+2.2"]]}),
    ],
})
# ---- end best tools ----
