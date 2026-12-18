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
    Wm(wq("How many right angles does a rectangle have?", None, "{B}"), "4", "How many right angles does a rectangle have?", "Shapes", "last month"),
    calc("504 − 167 =", "337", "Subtract", "last term"),
]

L = dict(
    id="G4_Kilograms_and_kilometres", warm_h=30, check_h=46,
    tools=["convert", "pvchart", "scale", "barmodel"],
    grade="Grade 4",
    title="Kilograms and kilometers",
    slug="g4-kilograms-and-kilometres",  # old title "Kilograms and kilometres" (UK spelling): the slug keeps the live URL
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
        dict(prompt="Luay says: “To change grams to kilograms, multiply by 1,000.” Circle True or False.", work=TF,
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
        dict(stars=3, prompt="Rania says: “0.5 kg = 50 g.” Explain why Rania is wrong.", work=fr("0.5 kg = {B} g"),
             a="500 g. 0.5 kg is half of 1 kg, and half of 1,000 g is 500 g.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Convert.", work=fr("5 kg = {B} g"), a="5,000 g"),
        dict(wide=True, prompt="Convert.", work=fr("3,000 m = {B} km"), a="3 km"),
    ],
)
L["student_intro"] = "In this lesson we will convert kilograms and kilometers. Kilo means 1,000."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a hundred grid for box 2, a rectangle to point at for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 5 · Step 1 · Kilograms and kilometers"
L["guide_url"] = "https://drive.google.com/file/d/1gRPWrY7SDqE2e2U5HKl9tQq3gMNb3yqx/view"
L["guide"] = guide(
    one="Kilo means 1,000, so 1 kg = 1,000 g and 1 km = 1,000 m: “To convert kg to g, I multiply by 1,000; g to kg, I divide by 1,000.”",
    dnm="decide the direction first: big unit to small unit gives MORE of them (× 1,000); small to big gives fewer (÷ 1,000).",
    model="A double number line (kg over g) and a conversion table; a place value chart for × and ÷ 1,000.",
    avoid="“Add 3 zeros” or “move the decimal point” (say × 1,000 and use the place value chart); millimeters (next step).",
    strands=["multiply (fluency)", "decimals (last week)", "shapes (last month)", "subtract (last term)"],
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
    wedo_watch=["<b>Says 2,800 g is greater:</b> “Make the units the same: 3 kg is 3,000 g.”", "<b>Agrees with Luay:</b> “Grams to kg: fewer kg. Divide.”"],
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
        N("In this problem we check Luay's rule.", "g to kg gives fewer, so divide: False.", ["Small to big.", "Fewer kg.", "Circle False."],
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
        N("In this problem we explain Rania's mistake.", "0.5 kg is half of 1 kg; half of 1,000 g is 500 g.", ["0.5 is half.", "Half of 1,000 = 500.", "Write 500 g."],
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


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    """append the support card to each problem's note; a note with no Tools row gets the card's tools as its Tools row."""
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = str(p.get("guide") or "")
            if 'class="gtools"' not in g.split("<details")[0]: g = _gd0(tools=s["tools"]) + g
            p["guide"] = g + _gd0(support=s)


CV = lambda pair, rows: {"k": "convert", "pair": pair, "rows": rows}


def _big2small(n, big, small, pair):
    """support card: n big units to small units (× 1,000)."""
    ex = "1 kg bag of rice" if big == "kg" else "1 km walk (about 10 laps of a 100 m track)"
    return _sup([f"Hold a {ex}: 1 {big} = 1,000 {small}.", f"Put out {n} cards, each says 1,000 {small}.", f"Count in 1,000s: {n} × 1,000 = {n * 1000:,} {small}."],
                [f"Double number line: {big} on top 0 to {n}, {small} below in 1,000s.", f"Under {n} {big} write {n * 1000:,} {small}."],
                f"“1 {big} is 1,000 {small}. {n} {big} is {n} thousands of {small}.”", [CV(pair, [1, 2, n] if n > 2 else [1, 2, 3]), PV(f"{n * 1000:,}")])


def _small2big(n, big, small, pair):
    """support card: n,000 small units to big units (÷ 1,000)."""
    return _sup([f"Show {n * 1000:,} {small} as {n} cards of 1,000 {small}.", f"Each card is 1 {big}. Count the cards: {n}.", f"{n * 1000:,} {small} = {n} {big}."],
                [f"Double number line: {small} in 1,000s, {big} on top.", f"Find {n * 1000:,} {small}. Read the {big} above it: {n}."],
                f"“How many 1,000s in {n * 1000:,}? Fewer big units, so divide.”", [CV(pair, [1, 2, n] if n > 2 else [1, 2, 3]), PV(f"{n * 1000:,}")])


_add_support(L, {
    "prereq": [
        _sup(["Put 6 thousands counters on a place value chart.", "Read the number: 6,000."], ["Number line 0 to 6,000 in 1,000s: 6 jumps."],
             "“6 lots of 1,000 is 6 thousands.”", [PV("6,000"), {"k": "numberline", "from": 0, "to": 6000, "step": 1000, "jumps": [[0, 1000, ""], [1000, 2000, ""], [2000, 3000, ""], [3000, 4000, ""], [4000, 5000, ""], [5000, 6000, ""]]}]),
        _sup(["Build 4,000 with thousands counters.", "Count the thousands counters: 4."], ["Number line 0 to 4,000 in 1,000s. Count the jumps: 4."],
             "“4,000 is 4 thousands.”", [PV("4,000"), {"k": "numberline", "from": 0, "to": 4000, "step": 1000, "labels": "all"}]),
        _sup(["Lay a meter stick on the table.", "Count the cm in 10s: 10, 20 ... 100."], ["Draw a bar of 1 m split into 10 parts of 10 cm."],
             "“1 meter is 100 centimeters.”", [CV("m-cm", [1, 2, 3]), {"k": "ruler", "unit": "cm", "length": 30}]),
    ],
    "ido": [
        _big2small(4, "kg", "g", "kg-g"),
        _small2big(7, "km", "m", "km-m"),
        _sup(["Put 2 bags of 1 kg (1,000 g each) and a 300 g bag together.", "Count: 1,000, 2,000, then 300 more: 2,300 g."],
             ["Bar: 1,000 g · 1,000 g · 300 g. Add the parts: 2,300 g."], "“2 kg is 2,000 g. Add the 300 g.”",
             [PV("2,300"), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [1000, 1000, 300], "unit": "g", "answer": 2300}]),
    ],
    "wedo": [
        _sup(["Use 1 kg bags: 3 bags is 3,000 g, 8 bags is 8,000 g.", "5,000 g: make 1,000 g groups. 5 groups: 5 kg."],
             ["Table kg | g. Count in 1,000s down the g column."], "“kg to g: × 1,000. g to kg: ÷ 1,000.”", [CV("kg-g", [3, 8, 5])]),
        _sup(["9 km: 9 cards of 1,000 m: 9,000 m.", "12,000 m: group in 1,000s: 12 groups, 12 km."],
             ["Double number line: km 0 to 12, m in 1,000s."], "“Each km is 1,000 m.”", [CV("km-m", [9, 12]), PV("12,000")]),
        _sup(["Put 3 kg (3 bags of 1,000 g) on one pan and 2,800 g on the other.", "3,000 g is more than 2,800 g."],
             ["Number line in grams 2,500 to 3,000. Mark 2,800 and 3,000."], "“Same units first, then compare.”",
             [CV("kg-g", [1, 2, 3]), {"k": "numberline", "from": 2500, "to": 3000, "step": 100, "marks": [2800, 3000]}]),
        _sup(["Take 2,000 g: 2 bags of 1,000 g.", "How many kg? 2. 2 is fewer than 2,000, so we divide."],
             ["Table: g 2,000 → kg 2. The number got smaller: ÷ 1,000."], "“Grams to kilograms: fewer units, so divide.”", [CV("kg-g", [1, 2, 3])]),
    ],
    "youdo": [
        _big2small(6, "kg", "g", "kg-g"), _small2big(4, "km", "m", "km-m"), _big2small(15, "km", "m", "km-m"),
        _sup(["Line 1: 2 kg is 2 bags of 1,000 g: 2,000 g, not 200 g. False.", "Line 2: 8 cards of 1,000 g: 8 kg. True.", "Line 3: 1 km and 500 m: 1,000 + 500 = 1,500 m. True."],
             ["Table kg | g and km | m. Check each line."], "“Kilo means 1,000.”", [CV("kg-g", [2, 8]), CV("km-m", [1, 2])]),
        _sup(["Hold a 1 kg bag of sugar.", "A rice bag is like 5 of them: 5 kg.", "5 g is 5 paper clips: too light."],
             ["Scale 0 to 10 kg with the pointer at 5."], "“Think about lifting it.”", [{"k": "scale", "mode": "dial", "value": 5, "max": 10, "unit": "kg"}]),
        _sup(["Build 4,750 with place value counters.", "The 4 thousands are 4 kg.", "The 7 hundreds and 5 tens are 750 g."],
             ["Bar: 1,000 · 1,000 · 1,000 · 1,000 · 750. 4 kg and 750 g."], "“Find the whole kilograms first.”",
             [PV("4,750"), {"k": "barmodel", "mode": "partwhole", "whole": 4750, "parts": [1000, 1000, 1000, 1000, 750], "unit": "g"}]),
        _sup(["2 kg: 2 bags of 1,000 g = 2,000 g.", "Take 750 g away: open 1 bag, take 750, 250 left.", "1,000 + 250 = 1,250 g left."],
             ["Bar of 2,000 g: 750 used, ? left. 2,000 − 750 = 1,250."], "“Same units first, then subtract.”",
             [{"k": "barmodel", "mode": "partwhole", "whole": 2000, "parts": [750, "?"], "unit": "g", "answer": 1250}, CV("kg-g", [1, 2])]),
        _sup(["Take a 1,000 g bag. Share it into 2 equal halves.", "Each half is 500 g. 0.5 kg is half: 500 g."],
             ["Bar of 1,000 g in 2 halves: 500 g each.", "Number line 0 to 1 kg: 0.5 sits at 500 g."], "“0.5 means half. Half of 1,000 is 500.”",
             [{"k": "barmodel", "mode": "share", "total": 1000, "groups": 2, "each": "?", "answer": 500, "unit": "g"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "marks": [0.5]}]),
    ],
    "exit": [_big2small(5, "kg", "g", "kg-g"), _small2big(3, "km", "m", "km-m")],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 9 × 7.", steps=["Think 10 × 7 = 70.", "Take away 1 seven: 63.", "Write 63."],
       point="9 sevens is 1 seven less than 10 sevens: 70 − 7 = 63.", ell="Frame: “9 × 7 = 63.”", tier2="Count in 7s on a multiplication chart.",
       watch="Writing 56 or 72. Response: “Count 9 groups of 7.”", tools=[{"k": "multchart", "hit": [9, 7]}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}],
       support=_sup(["Make 9 rows of 7 counters.", "5 rows: 35. 4 rows: 28. 35 + 28 = 63."], ["Draw a 9 by 7 array split after 5 rows."],
                    "“5 sevens and 4 sevens make 9 sevens.”", [{"k": "array", "rows": 9, "cols": 7, "split": 5, "showTotal": True}])),
    gd(intro="In this box we write 45 hundredths as a decimal.", steps=["45 hundredths: 4 tenths and 5 hundredths.", "Write 0.45."],
       point="The tenths digit is 4 and the hundredths digit is 5: 0.45.", ell="Frame: “45 hundredths is 0.45.”", tier2="Shade 45 squares on a hundred grid.",
       watch="Writing 4.5 or 0.045. Response: “How many hundredths? 2 places after the point.”",
       tools=[{"k": "decimalgrid", "grid": 100, "shaded": 45}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}],
       support=_sup(["Shade 45 squares on a hundred grid: 4 full columns and 5 more.", "4 columns are 4 tenths. 5 squares are 5 hundredths."],
                    ["Place value chart O . t h: 0 . 4 5."], "“4 tenths and 5 hundredths is 0.45.”", [{"k": "decimalgrid", "grid": 100, "shaded": 45}])),
    gd(intro="In this box we count the right angles in a rectangle.", steps=["Look at each corner.", "Each corner is a square corner.", "Write 4."],
       point="A rectangle has 4 square corners: 4 right angles.", ell="Frame: “A rectangle has 4 right angles.”", tier2="Fit the corner of a paper into each corner.",
       watch="Writing 2. Response: “Check every corner.”", tools=[{"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}],
       support=_sup(["Take a paper rectangle.", "Put the corner of a book in each corner. It fits 4 times."], ["Draw a rectangle. Mark each square corner."],
                    "“A square corner is a right angle.”", [{"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}])),
    gd(intro="In this box we subtract 504 − 167.", steps=["Ones: 4 − 7 cannot. No tens: exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "14 − 7 = 7. Tens: 9 − 6 = 3.", "Hundreds: 4 − 1 = 3. Write 337."],
       point="When a place has 0, we exchange from the next place first.", ell="Frame: “504 − 167 = 337.”", tier2="Base 10 on a place value chart.",
       watch="Writing 463 (bottom from top). Response: “Exchange first.”", tools=[{"k": "column", "op": "-", "a": 504, "b": 167}],
       support=_sup(["Build 504 with base 10.", "Swap 1 hundred for 10 tens, then 1 ten for 10 ones.", "Take 167 away. Read 337."],
                    ["Number line: from 167 jump 33 to 200, then 304 to 504. 33 + 304 = 337."], "“We exchange when there are not enough.”",
                    [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "504"}, {"k": "numberline", "from": 160, "to": 510, "step": 10, "labels": "ends", "open": True, "jumps": [[167, 200, "33"], [200, 504, "304"]]}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [9, 7]}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "column", "op": "x", "a": "9", "b": "7"}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 45}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.45"]}],
        [{"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}, {"k": "geoboard", "size": 5}],
        [{"k": "column", "op": "-", "a": 504, "b": 167}, {"k": "base10", "a": 504, "b": 167, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "504"}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 6000}, {"k": "arrowcards", "n": 6000, "split": True}, {"k": "numberline", "from": 0, "to": 6000, "step": 1000, "jumps": [[0, 1000, ""], [1000, 2000, ""], [2000, 3000, ""], [3000, 4000, ""], [4000, 5000, ""], [5000, 6000, ""]]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 4000}, {"k": "arrowcards", "n": 4000, "split": True}, {"k": "numberline", "from": 0, "to": 4000, "step": 1000, "labels": "all"}],
        [{"k": "convert", "pair": "m-cm"}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "cm"}}, {"k": "ruler", "unit": "cm", "length": 30}],
    ],
    "ido": [
        [{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "g"}}, {"k": "ratiotable", "rows": ["kg", "g"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
        [{"k": "convert", "pair": "km-m", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "m"}}, {"k": "ratiotable", "rows": ["km", "m"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 2300}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [1000, 1000, 300], "unit": "g", "answer": 2300}, {"k": "arrowcards", "n": 2300, "split": True}],
    ],
    "wedo": [
        [{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "g"}}, {"k": "ratiotable", "rows": ["kg", "g"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
        [{"k": "convert", "pair": "km-m", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "m"}}, {"k": "ratiotable", "rows": ["km", "m"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
        [{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "g"}}, {"k": "ratiotable", "rows": ["kg", "g"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
        [{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "g"}}, {"k": "ratiotable", "rows": ["kg", "g"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
    ],
    "youdo": [
        [{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "g"}}, {"k": "ratiotable", "rows": ["kg", "g"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
        [{"k": "convert", "pair": "km-m", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "m"}}, {"k": "ratiotable", "rows": ["km", "m"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 15000}, {"k": "doublenumberline", "top": {"from": 0, "to": 15, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 15000, "step": 1000, "label": "m"}}, {"k": "ratiotable", "rows": ["km", "m"], "pairs": [[1, 1000], [2, 2000], [15, 15000]]}],
        [{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "g"}}, {"k": "ratiotable", "rows": ["kg", "g"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
        [{"k": "scale", "mode": "dial", "value": 5, "max": 10, "unit": "kg"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [5]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 4750}, {"k": "barmodel", "mode": "partwhole", "whole": 4750, "parts": [1000, 1000, 1000, 1000, 750], "unit": "g"}, {"k": "arrowcards", "n": 4750, "split": True}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 2000, "parts": [750, "?"], "unit": "g"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 2000, "step": 1000, "label": "g"}}, {"k": "ratiotable", "rows": ["kg", "g"], "pairs": [[1, 1000], [2, 2000]]}],
        [{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "g"}}, {"k": "ratiotable", "rows": ["kg", "g"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
    ],
    "exit": [
        [{"k": "convert", "pair": "kg-g", "rows": [1, 2, 5]}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 5000, "step": 1000, "label": "g"}}, {"k": "ratiotable", "rows": ["kg", "g"], "pairs": [[1, 1000], [2, 2000], [5, 5000]]}],
        [{"k": "convert", "pair": "km-m", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "m"}}, {"k": "ratiotable", "rows": ["km", "m"], "pairs": [[1, 1000], [2, 2000], [3, 3000]]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 9, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 45}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}),
        ({"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}, [{"k": "symmetry", "shape": "rectangle", "line": "vertical"}, {"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}]),
        ([{"k": "base10", "a": 504, "b": 167, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "504"}], {"k": "numberline", "from": 160, "to": 510, "step": 10, "labels": "ends", "open": True, "jumps": [[167, 200, "33"], [200, 504, "304"]]}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "6,000"}, {"k": "numberline", "from": 0, "to": 6000, "step": 1000, "jumps": [[0, 1000, ""], [1000, 2000, ""], [2000, 3000, ""], [3000, 4000, ""], [4000, 5000, ""], [5000, 6000, ""]]}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "4,000"}, {"k": "numberline", "from": 0, "to": 4000, "step": 1000, "labels": "all"}),
        ({"k": "ruler", "unit": "cm", "length": 30}, {"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}),
    ],
    "ido": [
        ({"k": "convert", "pair": "kg-g", "rows": [1, 2, 4]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "g"}}, {"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": "ends", "marks": [4000]}]),
        ({"k": "convert", "pair": "km-m", "rows": [1, 2, 7]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "m"}}, {"k": "numberline", "from": 7000, "to": 8000, "step": 100, "labels": "ends", "marks": [7000]}]),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [1000, 1000, 300], "unit": "g", "answer": 2300}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [1000, 1000, 300], "unit": "g", "answer": 2300}),
    ],
    "wedo": [
        ({"k": "convert", "pair": "kg-g", "rows": [3, 8, 5]}, {"k": "convert", "pair": "kg-g", "rows": [3, 8, 5]}),
        ({"k": "convert", "pair": "km-m", "rows": [9, 12]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "m"}}, {"k": "numberline", "from": 10000, "to": 20000, "step": 1000, "labels": "ends", "marks": [12000]}]),
        ({"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}, {"k": "numberline", "from": 2500, "to": 3000, "step": 100, "marks": [2800, 3000]}),
        ({"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}, {"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}),
    ],
    "youdo": [
        ({"k": "convert", "pair": "kg-g", "rows": [1, 2, 6]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "g"}}, {"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": "ends", "marks": [6000]}]),
        ({"k": "convert", "pair": "km-m", "rows": [1, 2, 4]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "m"}}, {"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": "ends", "marks": [4000]}]),
        ({"k": "convert", "pair": "km-m", "rows": [1, 2, 15]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 15, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 15000, "step": 1000, "label": "m"}}, {"k": "numberline", "from": 10000, "to": 20000, "step": 1000, "labels": "ends", "marks": [15000]}]),
        ({"k": "convert", "pair": "kg-g", "rows": [2, 8]}, {"k": "convert", "pair": "kg-g", "rows": [2, 8]}),
        ({"k": "scale", "mode": "dial", "value": 5, "max": 10, "unit": "kg"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [5]}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "4,750"}, {"k": "barmodel", "mode": "partwhole", "whole": 4750, "parts": [1000, 1000, 1000, 1000, 750], "unit": "g"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 2000, "parts": [750, "?"], "unit": "g", "answer": 1250}, {"k": "barmodel", "mode": "partwhole", "whole": 2000, "parts": [750, "?"], "unit": "g", "answer": 1250}),
        ({"k": "barmodel", "mode": "share", "total": 1000, "groups": 2, "each": "?", "answer": 500, "unit": "g"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "marks": [0.5]}),
    ],
    "exit": [
        ({"k": "convert", "pair": "kg-g", "rows": [1, 2, 5]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 5000, "step": 1000, "label": "g"}}, {"k": "numberline", "from": 5000, "to": 6000, "step": 100, "labels": "ends", "marks": [5000]}]),
        ({"k": "convert", "pair": "km-m", "rows": [1, 2, 3]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "m"}}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3000]}]),
    ],
})
# ---- end best tools ----
