"""Grade 4 · Kilograms and kilometres.
Sources: WRM Y5 Summer Block 5 (Converting units) Step 1 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). Kilo means 1,000: 1 kg = 1,000 g and 1 km = 1,000 m. Big unit to small unit: × 1,000; small
to big: ÷ 1,000; mixed amounts (2 kg 300 g = 2,300 g). Lesson text uses US spelling (kilometer); the title keeps the
site's spelling. Support lesson (the site lists 4.MD.A.1). Simplified for Grade 4
(SPED / ELL). Test formats practised: True / False statements, 4-option "best estimate" multiple choice, a 2-step word
problem with its own working grid, "Explain why". Year build yb48."""
from defs._yb48 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, tf_rows, dnl, table, bar_parts,
                        signpost)

KG = {"k": "convert", "pair": "kg-g", "rows": [1, 2, 3, 4]}
KM = {"k": "convert", "pair": "km-m", "rows": [1, 2, 3, 4]}
PV = lambda d: {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": d}

WARM4 = [
    calc("9 × 7 =", "63", "Multiply", "fluency"),
    Wm(wq("Write 45/100 as a decimal.", None, "45/100 = {B}"), "0.45", "45/100 = ___", "Decimals", "last week"),
    Wm(wq("Order from smallest to greatest.", None, "0.4 · 0.35 · 0.5") + fr("{B}, {B}, {B}"), "0.35, 0.4, 0.5", "Order 0.4, 0.35, 0.5", "Compare decimals", "last month"),
    calc("5,204 − 1,867 =", "3,337", "Subtract 4-digit numbers", "last term"),
]

L = dict(
    id="G4_Kilograms_and_kilometres", warm_h=30, check_h=46,
    tools=["convert", "pvchart", "scale", "barmodel"],
    grade="Grade 4",
    title="Kilograms and kilometres",
    ican="I can convert kilograms and grams, and kilometers and meters. Kilo means 1,000.",
    ccss="4.MD.A.1",
    wrm="WRM Year 5 · Summer Block 5 · Step 1",
    prereq=[
        calc("6 × 1,000 =", "6,000", "Multiply by 1,000", "check"),
        dict(q=wq("How many 1,000s make 4,000?", None, "{B}"), a="4", slide="4,000 ÷ 1,000 = ___"),
        dict(q=wq("Complete.", None, "1 m = {B} cm"), a="100", slide="1 m = ___ cm"),
    ],
    intro=dict(
        vocab=[("kilogram (kg)", "1,000 grams"), ("kilometer (km)", "1,000 meters"), ("convert", "change units: 1 kg = 1,000 g")],
        svg=table(["kg", "g"], [[1, "1,000"], [2, "2,000"], [3, "3,000"]]),
        rule="Kilo means 1,000. Big unit to small unit: × 1,000. Small unit to big unit: ÷ 1,000.",
        stem="To convert kg to g, I multiply by 1,000. To convert g to kg, I divide by 1,000.",
    ),
    ido=[
        dict(prompt="Convert 4 kg to grams.", svg=dnl([0, 1, 2, 3, 4], [0, "1,000", "2,000", "3,000", None], unit_top="kg", unit_bot="g", blanks=(4,)),
             work=fr("4 kg = {B} g"), a="4,000 g", notes="Each kg is 1,000 g: 4 × 1,000 = 4,000."),
        dict(prompt="Convert 7,000 m to kilometers.", svg=table(["km", "m"], [[1, "1,000"], ["?", "7,000"]]), work=fr("7,000 m = {B} km"), a="7 km",
             notes="How many 1,000s in 7,000? 7,000 ÷ 1,000 = 7."),
        dict(prompt="Convert 2 kg 300 g to grams.", svg=bar_parts("2 kg 300 g", ["1,000 g", "1,000 g", "300 g"]), work=fr("2 kg 300 g = {B} g"),
             a="2,300 g", notes="2 kg = 2,000 g. 2,000 + 300 = 2,300 g."),
    ],
    wedo=[
        dict(prompt="Complete the table.", svg=table(["kg", "g"], [[3, "?"], [8, "?"], ["?", "5,000"]]),
             work=frs("3 kg = {B} g", "8 kg = {B} g", "{B} kg = 5,000 g"), a="3,000 g; 8,000 g; 5 kg"),
        dict(prompt="Convert.", work=frs("9 km = {B} m", "12,000 m = {B} km"), a="9,000 m; 12 km"),
        dict(prompt="Circle the greater mass.", work=fr("3 kg = {B} g") + fr(pick("3 kg", "2,800 g")), a="3,000 g; 3 kg"),
        dict(prompt="Tiny says: “To change grams to kilograms, multiply by 1,000.” Circle True or False.", work=TF,
             a="False. Grams to kilograms: divide by 1,000."),
    ],
    youdo=[
        dict(stars=1, prompt="Convert.", work=fr("6 kg = {B} g"), a="6,000 g"),
        dict(stars=1, prompt="Convert.", work=fr("4,000 m = {B} km"), a="4 km"),
        dict(stars=1, prompt="Convert.", work=fr("15 km = {B} m"), a="15,000 m"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("2 kg = 200 g", "8,000 g = 8 kg", "1 km 500 m = 1,500 m"),
             a="False, True, True"),
        dict(stars=2, prompt="Circle the best estimate for the mass of a bag of rice.", work=mc(["5 g", "5 kg", "500 kg", "5,000 kg"]),
             a="b) 5 kg"),
        dict(stars=2, prompt="Write 4,750 g in kg and g.", work=fr("4,750 g = {B} kg {B} g"), a="4 kg 750 g"),
        dict(stars=3, prompt="A bag of flour has a mass of 2 kg. Sara uses 750 g. How many grams are left?",
             work=frs("2 kg = {B} g", "{B} g are left."), a="2,000 g; 1,250 g", multistep=True),
        dict(stars=3, prompt="Tiny says: “0.5 kg = 50 g.” Explain why Tiny is wrong.", work=fr("0.5 kg = {B} g"),
             a="500 g. 0.5 kg is half of 1 kg, and half of 1,000 g is 500 g.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Convert.", work=fr("5 kg = {B} g"), a="5,000 g"),
        dict(wide=True, prompt="Convert.", work=fr("3,000 m = {B} km"), a="3 km"),
    ],
)
L["student_intro"] = "In this lesson we will convert kilograms and kilometers. Kilo means 1,000."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a hundred grid for box 2, a place value chart for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 5 · Step 1 · Kilograms and kilometres"
L["guide_url"] = "https://drive.google.com/file/d/1gRPWrY7SDqE2e2U5HKl9tQq3gMNb3yqx/view"
L["guide"] = guide(
    one="Kilo means 1,000, so 1 kg = 1,000 g and 1 km = 1,000 m: “To convert kg to g, I multiply by 1,000; g to kg, I divide by 1,000.”",
    dnm="decide the direction first: big unit to small unit gives MORE of them (× 1,000); small to big gives fewer (÷ 1,000).",
    model="A double number line (kg over g) and a conversion table; a place value chart for × and ÷ 1,000.",
    avoid="“Add 3 zeros” or “move the decimal point” (say × 1,000 and use the place value chart); millimeters (next step).",
    strands=["multiply (fluency)", "decimals (last week)", "compare decimals (last month)", "subtract 4-digit numbers (last term)"],
    checks=["6 × 1,000 = 6,000.", "4,000 ÷ 1,000 = 4.", "1 m = 100 cm."],
    gate="if × and ÷ 1,000 are not secure, practice on a place value chart first: each digit moves 3 places.",
    vocab=[("kilogram (kg)", "1,000 grams"), ("kilometer (km)", "1,000 meters"), ("convert", "change units: 1 kg = 1,000 g")],
    words=["“What does kilo mean?”", "“Big unit to small unit: will the number get bigger or smaller?”", "“Multiply or divide by 1,000?”"],
    routine="Say “kilo means 1,000”, decide big to small or small to big, × or ÷ 1,000, write the new unit.",
    route=["Kilo means 1,000: 1 kg = 1,000 g, 1 km = 1,000 m.", "Double number line: count in 1,000s.",
           "Big to small: × 1,000.", "Small to big: ÷ 1,000.", "Mixed amounts: 2 kg 300 g = 2,300 g.",
           "Then compare, estimate and solve word problems."],
    ido_watch=["<b>Multiplies when going to the bigger unit:</b> “Will you have more km or fewer km than m?”",
               "<b>Writes 2 kg 300 g = 2,000,300 g:</b> “2 kg is 2,000 g. Add 300.”"],
    talk="Partner A says an amount in kg or km; partner B converts it and says “To convert ___ to ___, I ___ by 1,000.”",
    wedo_watch=["<b>Says 2,800 g is greater:</b> “Make the units the same: 3 kg is 3,000 g.”", "<b>Agrees with Tiny:</b> “Grams to kg: fewer kg. Divide.”"],
    stuck="Use a place value chart: × 1,000 moves each digit 3 places left.",
    indep="Check every student's first ★ problem within 2 minutes. Read each word problem aloud.",
    skip="Protect: whole kg and km both ways. Leave the decimal (0.5 kg) and the word problem until it is secure.",
    exits=["5,000 g.", "3 km."],
    show="Write 3 kg and 2,800 g. “Which is greater? How do you know?” (3 kg = 3,000 g.)",
    stems="“To convert ___ to ___, I multiply / divide by 1,000.” “___ kg = ___ g.” “___ m = ___ km.”",
    support="A conversion table, a double number line, a place value chart, a 1 kg bag of rice to hold.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: kilogram, kilometer, convert.",
                      point="Kilo means 1,000, so a kilo unit is 1,000 of the small unit: converting changes the number, not the amount.",
                      ell="Hold a 1 kg bag: “1 kilogram is 1,000 grams.” Point at kilo in both words. Students echo.",
                      student="“To convert kg to g, I multiply by 1,000.” Rehearse: choral, partner, on your own.",
                      tier2="Students fill a kg to g table by counting in 1,000s.",
                      watch="Students who use 100. Response: “Kilo means 1,000.”")

attach(L, {
    "prereq": [
        N("In this problem we multiply by 1,000.", "6 thousands is 6,000.", ["6 lots of 1,000.", "Write 6,000."], "Frame: “6 × 1,000 = 6,000.”",
          "Use a place value chart.", "Writing 600. Response: “Count in 1,000s.”", tools=[PV(6000)]),
        N("In this problem we divide by 1,000.", "4,000 has 4 thousands, so 4.", ["How many 1,000s?", "Write 4."], "Frame: “4,000 ÷ 1,000 = 4.”",
          "Use a place value chart.", "Writing 40. Response: “How many 1,000s?”", tools=[PV(4000)]),
        N("In this problem we recall a unit fact.", "1 m = 100 cm.", ["Write 100."], "Frame: “1 m = 100 cm.”",
          "Show a meter stick.", "Writing 1,000. Response: “That is mm. cm is 100.”", tools=[{"k": "convert", "pair": "m-cm"}]),
    ],
    "ido": [
        N("In this problem we convert kg to g.", "Each kg is 1,000 g, so 4 kg is 4 × 1,000 = 4,000 g.", ["Count in 1,000s to 4.", "4 × 1,000 = 4,000.", "Write 4,000 g."],
          "Frame: “4 kg = 4,000 g.”", "Touch each mark on the double number line.", "Writing 400. Response: “Kilo means 1,000.”",
          say="“Big unit to small unit: bigger or smaller number?”", tools=[KG]),
        N("In this problem we convert m to km.", "7,000 m has 7 thousands: 7 km.", ["Small to big: ÷ 1,000.", "7,000 ÷ 1,000 = 7.", "Write 7 km."],
          "Frame: “7,000 m = 7 km.”", "Use a place value chart.", "Writing 7,000,000. Response: “Small to big: divide.”", tools=[KM]),
        N("In this problem the mass is mixed.", "2 kg = 2,000 g; add 300 g: 2,300 g.", ["2 kg = 2,000 g.", "Add 300.", "Write 2,300 g."],
          "Frame: “2 kg 300 g = 2,300 g.”", "Use a place value chart.", "Writing 2,000,300. Response: “Add 300 to 2,000.”",
          student="“2 kg 300 g is 2,000 g and 300 g.”", tools=[PV(2300)]),
    ],
    "wedo": [
        N("In this problem we complete a table.", "× 1,000 for kg to g; ÷ 1,000 for g to kg.", ["3 × 1,000 = 3,000.", "8 × 1,000 = 8,000.", "5,000 ÷ 1,000 = 5."],
          "Frame: “___ kg = ___ g.”", "Count in 1,000s down the table.", "Writing 5,000 kg. Response: “Check the column.”", tools=[KG]),
        N("In this problem we convert both ways.", "9 × 1,000 = 9,000; 12,000 ÷ 1,000 = 12.", ["km to m: × 1,000.", "m to km: ÷ 1,000."],
          "Frame: “12,000 m = 12 km.”", "Use a place value chart.", "Writing 120. Response: “How many 1,000s in 12,000?”", tools=[KM, PV(12000)]),
        N("In this problem we compare masses.", "3 kg = 3,000 g, and 3,000 > 2,800.", ["Make the units the same.", "Compare.", "Circle 3 kg."],
          "Frame: “3,000 g is greater than 2,800 g.”", "Put both on a number line in g.", "Circling 2,800 g. Response: “Same units first.”", tools=[KG]),
        N("In this problem we check Tiny's rule.", "g to kg gives fewer, so divide: False.", ["Small to big.", "Fewer kg.", "Circle False."],
          "Frame: “g to kg: divide by 1,000.”", "Try it: 2,000 g is 2 kg.", "Circling True. Response: “Try 2,000 g.”", tools=[KG]),
    ],
    "youdo": [
        N("In this problem we convert kg to g.", "6 × 1,000 = 6,000.", ["× 1,000.", "Write g."], "Frame: “6 kg = 6,000 g.”",
          "Count in 1,000s.", "Writing 600. Response: “Kilo means 1,000.”", tell="“kg to g: multiply by 1,000.”", tools=[KG]),
        N("In this problem we convert m to km.", "4,000 ÷ 1,000 = 4.", ["÷ 1,000.", "Write km."], "Frame: “4,000 m = 4 km.”",
          "Use a place value chart.", "Writing 4,000,000. Response: “Small to big: divide.”", tell="“m to km: divide by 1,000.”", tools=[KM]),
        N("In this problem we convert km to m.", "15 × 1,000 = 15,000.", ["× 1,000.", "Write m."], "Frame: “15 km = 15,000 m.”",
          "Use a place value chart.", "Writing 1,500. Response: “15 thousands.”", tell="“Check: more meters than km.”", tools=[PV(15000)]),
        N("In this problem we check 3 statements.", "2 kg = 2,000 g (False); 8,000 g = 8 kg (True); 1,500 m (True).", ["Convert each one.", "Circle."],
          "Frame: “This is false because ___.”", "Do one line at a time.", "Agreeing 2 kg = 200 g. Response: “Kilo means 1,000.”",
          tell="“Check each line.”", tools=[KG]),
        N("In this problem we estimate a mass.", "A bag of rice is heavy to hold but you can lift it: about 5 kg.", ["Think: 1 kg is a bag of sugar.", "Circle 5 kg."],
          "Frame: “A bag of rice is about 5 kg.”", "Hold a 1 kg bag.", "Circling 5 g. Response: “5 g is a few paper clips.”",
          tell="“Think about lifting it.”", tools=[{"k": "scale", "mode": "dial", "value": 5, "max": 10, "unit": "kg"}]),
        N("In this problem we split grams.", "4,750 has 4 thousands: 4 kg and 750 g.", ["Find the 1,000s: 4.", "The rest: 750."],
          "Frame: “4,750 g = 4 kg 750 g.”", "Use a place value chart.", "Writing 47 kg 50 g. Response: “How many whole 1,000s?”",
          tell="“Find the whole kg first.”", tools=[PV(4750)]),
        N("In this problem flour is used.", "2 kg = 2,000 g; 2,000 − 750 = 1,250 g.", ["Change to g: 2,000.", "Subtract 750.", "Write 1,250 g."],
          "Pre-teach “flour”, “uses”, “left”. Frame: “___ g are left.”", "Use a bar model of 2,000 g.", "Writing 2 − 750. Response: “Same units first.”",
          tell="“Change to grams. Then subtract.”", reveals="Converts, then subtracts. Skip if overloaded.",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 2000, "parts": [750, "?"], "unit": "g"}]),
        N("In this problem we explain Tiny's mistake.", "0.5 kg is half of 1 kg; half of 1,000 g is 500 g.", ["0.5 is half.", "Half of 1,000 = 500.", "Write 500 g."],
          "Frame: “0.5 kg is half of 1 kg, so it is 500 g.”", "Show a bar of 1,000 g split in half.", "Writing 5 or 50. Response: “Half of 1,000.”",
          tell="“0.5 means half.”", reveals="Converts a decimal amount. Skip if overloaded.", tools=[KG]),
    ],
    "exit": [
        N("In this problem we convert kg to g.", "5,000 g.", ["× 1,000."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 500. Note it.", reveals="Big to small: × 1,000."),
        N("In this problem we convert m to km.", "3 km.", ["÷ 1,000."], "Read the question aloud.", "Read aloud.",
          "Writing 3,000,000. Note it.", reveals="Small to big: ÷ 1,000."),
    ],
})
