"""Grade 4 · Convert units of length.
Sources: WRM Y5 Summer Block 5 (Converting units) Step 3 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). Metric lengths connect as 10 mm = 1 cm, 100 cm = 1 m, 1,000 mm = 1 m and 1,000 m = 1 km, so we
convert by × or ÷ 10, 100 or 1,000; the factor depends on the 2 units. Reading a ruler in cm and mm, decimals (3.5 m,
16.5 m), ordering lengths in different units. Simplified for Grade 4 (SPED / ELL). Test formats practised: 4-option
multiple choice, True / False statements, ordering, a 2-step word problem with its own working grid, "Explain".
Year build yb48."""
from defs._yb48 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, tf_rows, table, ruler_mm)

CM = {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3, 4]}
MC_ = {"k": "convert", "pair": "m-cm", "rows": [1, 2, 3, 4]}
MM = {"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 2, 3, 4]}
PV = lambda d: {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": d}
RU = lambda a, b: {"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": a, "end": b, "object": "pencil"}

WARM4 = [
    calc("7 × 9 =", "63", "Multiply", "fluency"),
    Wm(wq("Write 6/10 as a decimal.", None, "6/10 = {B}"), "0.6", "6/10 = ___", "Decimals", "last week"),
    Wm(wq("Write >, < or =.", None, "0.63 {B} 0.7"), "<", "0.63 ___ 0.7", "Compare decimals", "last month"),
    calc("508 + 294 =", "802", "Add 3-digit numbers", "earlier grade"),
]

L = dict(
    id="G4_Convert_units_of_length", warm_h=30, check_h=46,
    tools=["convert", "ruler", "pvchart", "barmodel"],
    grade="Grade 4",
    title="Convert units of length",
    ican="I can convert mm, cm, m and km by multiplying or dividing by 10, 100 or 1,000.",
    ccss="4.MD.A.1, 5.MD.A.1",
    wrm="WRM Year 5 · Summer Block 5 · Step 3",
    prereq=[
        calc("7 × 10 =", "70", "Multiply by 10", "check"),
        calc("6 × 100 =", "600", "Multiply by 100", "check"),
        dict(q=wq("Complete.", None, "1 km = {B} m"), a="1,000", slide="1 km = ___ m"),
    ],
    intro=dict(
        vocab=[("millimeter (mm)", "a very short length: 10 mm = 1 cm"), ("centimeter (cm)", "100 cm = 1 m"),
               ("convert", "change units: 1 m = 100 cm")],
        svg=table(["1 cm", "1 m", "1 m", "1 km"], [["10 mm", "100 cm", "1,000 mm", "1,000 m"]], cw=[180] * 4),
        rule="Find the fact for the 2 units. Big to small: multiply. Small to big: divide.",
        stem="There are ___ ___ in 1 ___, so I multiply / divide by ___.",
    ),
    ido=[
        dict(prompt="Write the length of the pencil.", svg=ruler_mm(10, 0, 7.4), work=frs("{B} cm {B} mm", "= {B} mm"), a="7 cm 4 mm = 74 mm",
             notes="7 whole cm is 70 mm. 4 more small marks: 74 mm."),
        dict(prompt="Convert 6 m to centimeters.", svg=table(["m", "cm"], [[1, "100"], [6, "?"]]), work=fr("6 m = {B} cm"), a="600 cm",
             notes="1 m = 100 cm, so 6 m = 6 × 100 = 600 cm."),
        dict(prompt="Convert 4,000 mm to meters.", svg=table(["m", "mm"], [[1, "1,000"], ["?", "4,000"]]), work=fr("4,000 mm = {B} m"), a="4 m",
             notes="1 m = 1,000 mm. Small to big: 4,000 ÷ 1,000 = 4."),
    ],
    wedo=[
        dict(prompt="Convert.", work=frs("8 cm = {B} mm", "350 cm = {B} m {B} cm"), a="80 mm; 3 m 50 cm"),
        dict(prompt="Complete the table.", svg=table(["m", "cm"], [[1, "100"], [5, "?"], ["?", "900"]]),
             work=frs("5 m = {B} cm", "{B} m = 900 cm"), a="500 cm; 9 m"),
        dict(prompt="Circle the length that is equal to 2 m.", work=mc(["20 cm", "200 cm", "2,000 cm", "20 mm"]), a="b) 200 cm"),
        dict(prompt="Dana says: “45 mm = 450 cm.” Circle True or False.", work=TF + fr("45 mm = {B} cm"), a="False. 45 mm = 4.5 cm."),
    ],
    youdo=[
        dict(stars=1, prompt="Convert.", work=fr("9 cm = {B} mm"), a="90 mm"),
        dict(stars=1, prompt="Convert.", work=fr("7 m = {B} cm"), a="700 cm"),
        dict(stars=1, prompt="Write the length of the pencil.", svg=ruler_mm(10, 0, 6), work=frs("{B} cm", "= {B} mm"), a="6 cm = 60 mm"),
        dict(stars=2, prompt="Convert.", work=fr("3.5 m = {B} cm"), a="350 cm"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("1 m = 1,000 mm", "50 cm = 5 m", "2 km = 2,000 m"), a="True, False, True"),
        dict(stars=2, prompt="Order from shortest to longest.", work=big("2 m · 150 cm · 1,800 mm") + fr("{B}, {B}, {B}"),
             a="150 cm, 1,800 mm, 2 m"),
        dict(stars=3, prompt="A ribbon is 2 m long. Noor cuts off 45 cm. How long is the ribbon now?",
             work=frs("2 m = {B} cm", "The ribbon is {B} cm."), a="200 cm; 155 cm", multistep=True),
        dict(stars=3, prompt="Hamad says: “To convert m to mm, multiply by 100.” Explain why Hamad is wrong.",
             work=fr("1 m = {B} mm, so multiply by {B}."), a="1,000; 1,000. Multiply by 100 is m to cm.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Convert.", work=fr("16.5 m = {B} cm"), a="1,650 cm"),
        dict(wide=True, prompt="Convert.", work=fr("52,000 mm = {B} m"), a="52 m"),
    ],
)
L["student_intro"] = "In this lesson we will convert mm, cm, m and km. We find the right fact first."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a hundred grid for box 2, a place value chart for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 5 · Step 3 · Convert units of length"
L["guide_url"] = "https://drive.google.com/file/d/1PAHX6kEGNe0zaodIZXWZbZ7YT53TNjqH/view"
L["guide"] = guide(
    one="Metric lengths connect as 10 mm = 1 cm, 100 cm = 1 m, 1,000 mm = 1 m, so we convert by × or ÷ 10, 100 or 1,000: “There are ___ in 1 ___, so I multiply / divide by ___.”",
    dnm="pick the fact for THESE 2 units before calculating: m to cm is 100, m to mm is 1,000, cm to mm is 10.",
    model="A fact table (1 cm = 10 mm, 1 m = 100 cm, 1 m = 1,000 mm, 1 km = 1,000 m) and a ruler with mm marks.",
    avoid="“Add zeros” or “move the decimal point” (say × 100 and use the place value chart); customary units.",
    strands=["multiply (fluency)", "decimals (last week)", "compare decimals (last month)", "add 3-digit numbers (earlier grade)"],
    checks=["7 × 10 = 70.", "6 × 100 = 600.", "1 km = 1,000 m."],
    gate="if × and ÷ by 10, 100 and 1,000 are not secure, practice on a place value chart first.",
    vocab=[("millimeter (mm)", "a very short length: 10 mm = 1 cm"), ("centimeter (cm)", "100 cm = 1 m"),
           ("convert", "change units: 1 m = 100 cm")],
    words=["“Which 2 units? What is the fact?”", "“Big to small: multiply. Small to big: divide.”", "“Does the answer make sense?”"],
    routine="Name the 2 units, find the fact, decide × or ÷, calculate, check it makes sense.",
    route=["Read a ruler: cm and mm.", "The facts: 10 mm = 1 cm, 100 cm = 1 m, 1,000 mm = 1 m, 1,000 m = 1 km.",
           "Big to small: multiply by the fact.", "Small to big: divide by the fact.", "Mixed and decimal lengths: 3.5 m, 350 cm.",
           "Then compare, order and solve word problems."],
    ido_watch=["<b>Uses 1,000 for m to cm:</b> “Which 2 units? 1 m is 100 cm.”", "<b>Reads 7.4 cm as 7 mm 4 cm:</b> “Big marks are cm, small marks are mm.”"],
    talk="Partner A names 2 units; partner B says the fact: “There are ___ ___ in 1 ___.” Then convert one length together.",
    wedo_watch=["<b>Circles 2,000 cm:</b> “That is 20 m. 1 m is 100 cm.”", "<b>Agrees with Dana:</b> “mm to cm: fewer cm. Divide by 10.”"],
    stuck="Give the fact table and a place value chart; reduce to whole numbers only.",
    indep="Check every student's first ★ problem within 2 minutes. Read each word problem aloud.",
    skip="Protect: the 3 facts and whole-number conversions. Leave decimals, ordering and the word problem until it is secure.",
    exits=["1,650 cm.", "52 m."],
    show="Write 45 mm and 4.5 cm. “Are they equal? How do you know?” (Yes: 45 ÷ 10 = 4.5.)",
    stems="“There are ___ ___ in 1 ___, so I multiply / divide by ___.” “___ m = ___ cm.”",
    support="A fact table, rulers with mm, a meter stick, a place value chart with tenths.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: millimeter, centimeter, convert.",
                      point="Each unit is made of equal smaller units (10 mm make 1 cm, 100 cm make 1 m), so converting multiplies or divides by that number.",
                      ell="Point on a ruler: 1 cm, then the 10 small mm marks inside it. Students echo “10 mm = 1 cm”.",
                      student="“There are 100 cm in 1 m, so I multiply by 100.” Rehearse: choral, partner, on your own.",
                      tier2="Students hold the fact table and highlight the fact for each problem before converting.",
                      watch="Students who use the same factor every time. Response: “Which 2 units? Find the fact.”")

attach(L, {
    "prereq": [
        N("In this problem we multiply by 10.", "7 tens is 70.", ["7 lots of 10.", "Write 70."], "Frame: “7 × 10 = 70.”",
          "Use a place value chart.", "Writing 17. Response: “7 tens.”", tools=[PV(70)]),
        N("In this problem we multiply by 100.", "6 hundreds is 600.", ["6 lots of 100.", "Write 600."], "Frame: “6 × 100 = 600.”",
          "Use a place value chart.", "Writing 60. Response: “6 hundreds.”", tools=[PV(600)]),
        N("In this problem we recall a fact.", "1 km = 1,000 m.", ["Kilo means 1,000.", "Write 1,000."], "Frame: “1 km = 1,000 m.”",
          "Use the fact table.", "Writing 100. Response: “Kilo means 1,000.”", tools=[{"k": "convert", "pair": "km-m"}]),
    ],
    "ido": [
        N("In this problem we read a ruler.", "7 big marks are 7 cm = 70 mm; 4 small marks more: 74 mm.", ["Read the cm: 7.", "Count the mm: 4.", "70 + 4 = 74 mm."],
          "Frame: “7 cm 4 mm = 74 mm.”", "Use a real ruler and pencil.", "Writing 7.4 mm. Response: “Count the small marks.”",
          say="“Big marks are cm. Small marks are mm.”", tools=[RU(0, 7.4)]),
        N("In this problem we convert m to cm.", "1 m = 100 cm, so 6 × 100 = 600.", ["The fact: 100 cm in 1 m.", "Big to small: × 100.", "Write 600 cm."],
          "Frame: “There are 100 cm in 1 m, so I multiply by 100.”", "Use the fact table.", "Writing 6,000. Response: “Which 2 units?”", tools=[MC_]),
        N("In this problem we convert mm to m.", "1 m = 1,000 mm; 4,000 ÷ 1,000 = 4.", ["The fact: 1,000 mm in 1 m.", "Small to big: ÷ 1,000.", "Write 4 m."],
          "Frame: “There are 1,000 mm in 1 m, so I divide by 1,000.”", "Use a place value chart.", "Writing 40 (÷ 100). Response: “Which fact?”",
          student="“I find the fact first.”", tools=[MM]),
    ],
    "wedo": [
        N("In this problem we convert 2 lengths.", "8 × 10 = 80 mm; 350 cm = 300 cm + 50 cm = 3 m 50 cm.", ["cm to mm: × 10.", "350 cm: 3 hundreds = 3 m.", "50 cm left."],
          "Frame: “350 cm = 3 m 50 cm.”", "Use a meter stick.", "Writing 35 m. Response: “How many whole 100s?”", tools=[CM, MC_]),
        N("In this problem we complete a table.", "5 × 100 = 500; 900 ÷ 100 = 9.", ["m to cm: × 100.", "cm to m: ÷ 100."],
          "Frame: “___ m = ___ cm.”", "Count in 100s.", "Writing 5,000. Response: “1 m is 100 cm.”", tools=[MC_]),
        N("In this problem we choose a length.", "2 m = 2 × 100 = 200 cm.", ["The fact: 100 cm in 1 m.", "2 × 100 = 200.", "Circle b)."],
          "Frame: “2 m = 200 cm.”", "Show 2 meter sticks.", "Circling 2,000 cm. Response: “That is 20 m.”", tools=[MC_]),
        N("In this problem we check Dana.", "mm to cm: ÷ 10, so 45 mm = 4.5 cm.", ["The fact: 10 mm in 1 cm.", "Small to big: ÷ 10.", "Circle False."],
          "Frame: “45 mm = 4.5 cm.”", "Draw 45 mm with a ruler.", "Circling True. Response: “Is 450 cm longer than a ruler?”", tools=[CM, RU(0, 4.5)]),
    ],
    "youdo": [
        N("In this problem we convert cm to mm.", "9 × 10 = 90.", ["× 10.", "Write mm."], "Frame: “9 cm = 90 mm.”",
          "Use a ruler.", "Writing 900. Response: “10 mm in 1 cm.”", tell="“Find the fact first.”", tools=[CM]),
        N("In this problem we convert m to cm.", "7 × 100 = 700.", ["× 100.", "Write cm."], "Frame: “7 m = 700 cm.”",
          "Use the fact table.", "Writing 7,000. Response: “100 cm in 1 m.”", tell="“m to cm: 100.”", tools=[MC_]),
        N("In this problem we read a ruler.", "6 cm = 60 mm.", ["Read the cm: 6.", "6 × 10 = 60 mm."], "Frame: “6 cm = 60 mm.”",
          "Use a real ruler.", "Writing 6 mm. Response: “Each cm is 10 mm.”", tell="“Start at 0.”", tools=[RU(0, 6)]),
        N("In this problem the length is a decimal.", "3.5 m is 3 m and half a meter: 300 + 50 = 350 cm.", ["3 m = 300 cm.", "0.5 m = 50 cm.", "Write 350 cm."],
          "Frame: “3.5 m = 350 cm.”", "Use a place value chart with tenths.", "Writing 305 or 3,500. Response: “Half a meter is 50 cm.”",
          tell="“0.5 m is half a meter.”", tools=[PV("3.5"), MC_]),
        N("In this problem we check 3 statements.", "1 m = 1,000 mm (True); 50 cm = 5 m (False: 50 cm = 0.5 m); 2 km = 2,000 m (True).", ["Check each fact.", "Circle."],
          "Frame: “This is false because ___.”", "Use the fact table.", "Agreeing 50 cm = 5 m. Response: “5 m is 500 cm.”",
          tell="“Check each line.”", tools=[MC_]),
        N("In this problem we order lengths.", "Make them all cm: 200 cm, 150 cm, 180 cm. Order: 150 cm, 1,800 mm, 2 m.", ["Change all to cm.", "Order the numbers.", "Write the lengths."],
          "Frame: “___ is the shortest.”", "Write each in cm under it.", "Ordering by the numbers 2, 150, 1,800. Response: “Same units first.”",
          tell="“Make the units the same.”", tools=[MC_, CM]),
        N("In this problem a ribbon is cut.", "2 m = 200 cm; 200 − 45 = 155 cm.", ["2 m = 200 cm.", "200 − 45 = 155.", "Write 155 cm."],
          "Pre-teach “ribbon”, “cuts off”. Frame: “The ribbon is ___ cm.”", "Use a bar model of 200 cm.", "Writing 2 − 45. Response: “Same units first.”",
          tell="“Change to cm. Then subtract.”", reveals="Converts, then subtracts. Skip if overloaded.",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 200, "parts": [45, "?"], "unit": "cm"}]),
        N("In this problem we explain Hamad's mistake.", "1 m = 1,000 mm, so m to mm is × 1,000; × 100 is m to cm.", ["Find the fact: 1 m = 1,000 mm.", "Multiply by 1,000."],
          "Frame: “There are 1,000 mm in 1 m, so I multiply by 1,000.”", "Use a meter stick: 100 cm, 10 mm each.", "Agreeing with Hamad. Response: “Which 2 units?”",
          tell="“Find the fact for these 2 units.”", reveals="Chooses the right factor. Skip if overloaded.", tools=[MM]),
    ],
    "exit": [
        N("In this problem we convert m to cm.", "16.5 × 100 = 1,650.", ["× 100."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 16,500 or 165. Note it.", reveals="m to cm with a decimal."),
        N("In this problem we convert mm to m.", "52,000 ÷ 1,000 = 52.", ["÷ 1,000."], "Read the question aloud.", "Read aloud.",
          "Writing 520 or 5,200. Note it.", reveals="mm to m: ÷ 1,000."),
    ],
})


# ---- 26 Nov additions (qw7): visual / concrete support card on every problem, warm-up guides, tools pre-loaded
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


CV = lambda pair, rows: {"k": "convert", "pair": pair, "rows": rows}
_add_support(L, {
    "prereq": [
        _sup(["Make 7 ten rods (or 7 bundles of 10 straws).", "Count in 10s: 10, 20, ... 70."], ["Draw 7 tens on a place value chart.", "7 tens = 70."],
             "“7 groups of 10 is 7 tens: 70.”", [PV(70), {"k": "bundles", "tens": 7, "ones": 0}]),
        _sup(["Put 6 hundred counters on a place value chart.", "Count in 100s: 100, 200, ... 600."], ["Draw 6 hundred squares.", "6 hundreds = 600."],
             "“6 groups of 100 is 6 hundreds: 600.”", [PV(600)]),
        _sup(["Walk 10 steps of about 1 m on the playground: 10 m.", "100 lots of 10 m would be 1 km: 1,000 m."], ["Draw a bar for 1 km. Split it into 10 parts of 100 m.", "10 × 100 = 1,000 m."],
             "“Kilo means 1,000. 1 km is 1,000 m.”", [CV("km-m", [1, 2, 3]), {"k": "barmodel", "mode": "equal", "groups": 10, "each": 100, "total": "?", "unit": "m", "answer": 1000}]),
    ],
    "ido": [
        _sup(["Lay a real pencil on a cm ruler at 0.", "Count the big cm marks: 7. Then the small mm marks: 4.", "7 cm = 70 mm, and 4 mm more: 74 mm."],
             ["Draw the ruler from 0 to 8 cm. Shade 7 cm and 4 small marks.", "Write 70 + 4 = 74."], "“Each cm has 10 mm inside it.”", [RU(0, 7.4), CM]),
        _sup(["Lay 6 meter sticks end to end.", "Each meter stick has 100 cm. Count in 100s: 600 cm."], ["Table: 1 m = 100 cm, 6 m = 6 × 100.", "Bar: 6 parts of 100 cm."],
             "“1 m is 100 cm. 6 m is 6 groups of 100 cm.”", [CV("m-cm", [1, 6]), {"k": "barmodel", "mode": "equal", "groups": 6, "each": 100, "total": "?", "unit": "cm", "answer": 600}]),
        _sup(["A meter stick has 1,000 mm.", "Count meter sticks to reach 4,000 mm: 1,000, 2,000, 3,000, 4,000. That is 4."], ["Bar: 4,000 mm split into groups of 1,000.", "How many groups? 4."],
             "“How many groups of 1,000 mm are in 4,000 mm?”", [MM, {"k": "barmodel", "mode": "group", "total": 4000, "each": 1000, "groups": "?", "unit": "mm", "answer": 4}]),
    ],
    "wedo": [
        _sup(["Mark 8 cm on a ruler. Count the mm marks in 10s: 80.", "Lay out 350 cm of string. Put meter sticks on it: 3 sticks and 50 cm more."],
             ["Ruler 0 to 8 cm: 8 groups of 10 mm.", "Bar: 350 = 100 + 100 + 100 + 50."], "“Each cm is 10 mm. Every 100 cm is 1 m.”",
             [RU(0, 8), CV("m-cm", [1, 2, 3, 4])]),
        _sup(["Lay out 5 meter sticks: count in 100s to 500 cm.", "Count meter sticks to make 900 cm: 9."], ["Table m and cm: 1 is 100, 5 is 500, 9 is 900."],
             "“m to cm: each meter is 100 cm.”", [CV("m-cm", [1, 5, 9])]),
        _sup(["Lay 2 meter sticks end to end.", "Count the cm in 100s: 200 cm."], ["Draw 2 bars of 100 cm.", "Cross out 20 cm, 2,000 cm and 20 mm: they are not 2 m."],
             "“2 m is 2 groups of 100 cm.”", [CV("m-cm", [1, 2]), {"k": "barmodel", "mode": "equal", "groups": 2, "each": 100, "total": "?", "unit": "cm", "answer": 200}]),
        _sup(["Draw a line 45 mm long with a ruler.", "Read it in cm: 4 cm and 5 mm, or 4.5 cm.", "450 cm is longer than 4 meter sticks: much too long."],
             ["Ruler 0 to 5 cm, mark 45 mm.", "45 mm ÷ 10 = 4.5 cm."], "“mm are small. There are fewer cm than mm, so we divide by 10.”", [RU(0, 4.5), CM]),
    ],
    "youdo": [
        _sup(["Mark 9 cm on a ruler.", "Count the mm in 10s: 90."], ["Ruler 0 to 9 cm: 9 groups of 10 mm."], "“Each cm is 10 mm.”", [RU(0, 9), CM]),
        _sup(["Lay 7 meter sticks end to end.", "Count in 100s: 700 cm."], ["Bar: 7 parts of 100 cm."], "“Each meter is 100 cm.”",
             [CV("m-cm", [1, 7]), {"k": "barmodel", "mode": "equal", "groups": 7, "each": 100, "total": "?", "unit": "cm", "answer": 700}]),
        _sup(["Put a pencil on a ruler at 0. It ends at 6 cm.", "Count the mm in 10s: 60."], ["Ruler 0 to 6 cm: 6 groups of 10 mm."], "“Start at 0. 6 cm is 60 mm.”", [RU(0, 6), CM]),
        _sup(["Lay 3 meter sticks and half a meter stick (50 cm).", "300 + 50 = 350 cm."], ["Bar: 3 parts of 100 cm and a half part of 50 cm.", "3.5 on a place value chart: 3 ones, 5 tenths."],
             "“0.5 m is half a meter: 50 cm.”", [PV("3.5"), CV("m-cm", [1, 2, 3])]),
        _sup(["Use a meter stick: 1,000 mm. True.", "Put 50 cm of string next to 5 meter sticks: not equal. False.", "2 km: 2 × 1,000 m. True."],
             ["Fact table: 1 m = 1,000 mm, 1 m = 100 cm, 1 km = 1,000 m.", "Check each line with its fact."], "“Find the fact for these 2 units.”",
             [MM, CV("m-cm", [1, 5]), CV("km-m", [1, 2])]),
        _sup(["Cut string: 2 m, 150 cm and 1,800 mm.", "Lay them side by side, ends lined up. Order them."],
             ["Write each in cm: 200 cm, 150 cm, 180 cm.", "Order: 150, 180, 200."], "“Same units first. Then compare.”",
             [{"k": "barmodel", "mode": "compare", "bars": [{"label": "2 m", "value": 200}, {"label": "1,800 mm", "value": 180}], "diff": "?", "unit": "cm"}, CV("m-cm", [1, 2])]),
        _sup(["Use 2 m of ribbon (2 meter sticks: 200 cm).", "Cut off 45 cm. Measure the rest: 155 cm."], ["Bar: whole 200 cm, parts 45 cm and ?.", "200 − 45 = 155."],
             "“Change 2 m to cm first. Then subtract.”", [{"k": "barmodel", "mode": "partwhole", "whole": 200, "parts": [45, "?"], "unit": "cm", "answer": 155}, CV("m-cm", [1, 2])]),
        _sup(["Hold a meter stick: 100 cm.", "Each cm has 10 mm: 100 × 10 = 1,000 mm."], ["Bar: 1 m = 100 cm; each cm = 10 mm.", "1 m = 1,000 mm, so multiply by 1,000."],
             "“× 100 is m to cm. m to mm is × 1,000.”", [MM, MC_]),
    ],
    "exit": [
        _sup(["Lay 16 meter sticks and half a meter stick.", "1,600 cm + 50 cm = 1,650 cm."], ["16.5 on a place value chart.", "Each meter is 100 cm: 16.5 × 100 = 1,650."],
             "“16 m is 1,600 cm. 0.5 m is 50 cm.”", [PV("16.5"), CV("m-cm", [1, 16])]),
        _sup(["1 meter stick is 1,000 mm.", "How many 1,000s in 52,000? 52 meter sticks."], ["Bar: 52,000 mm in groups of 1,000.", "52,000 ÷ 1,000 = 52."],
             "“How many groups of 1,000 mm are in 52,000 mm?”", [MM, PV("52000")]),
    ],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 7 × 9.", steps=["Find 7 × 10 = 70.", "Take away 1 group of 7.", "70 − 7 = 63."],
       point="7 × 9 is 7 groups of 9. 7 groups of 10 is 70, so 7 groups of 9 is 7 less: 63.", ell="Frame: “7 groups of 9 is 63.”",
       tier2="Multiplication chart: column 9, down to row 7.", watch="Writing 56 or 72. Response: “7 groups of 9.”",
       tools=[{"k": "multchart", "col": 9, "hit": [7, 9]}],
       support=_sup(["Make 7 rows of 9 counters.", "Count 5 rows: 45. Add 2 rows: 18. 63."], ["Draw a 7 by 9 array. Split after 5 rows: 45 + 18."],
                    "“7 nines: 5 nines and 2 nines.”", [{"k": "array", "rows": 7, "cols": 9, "split": 5, "showTotal": True}])),
    gd(intro="In this box we write 6/10 as a decimal.", steps=["6/10 is 6 tenths.", "Write 0 ones, then the point.", "Write 6 in the tenths: 0.6."],
       point="Tenths go in the first place after the decimal point, so 6 tenths is 0.6.", ell="Frame: “6 tenths is 0.6.”",
       tier2="Shade 6 of 10 strips on a decimal grid.", watch="Writing 6.0 or 0.06. Response: “6 tenths: tenths place.”",
       tools=[{"k": "decimalgrid", "grid": 10, "shaded": 6}, {"k": "pvchart", "cols": ["O", "t"], "digits": "0.6"}],
       support=_sup(["Cut a strip into 10 equal parts. Color 6.", "Read: 6 tenths = 0.6."], ["Number line 0 to 1 in tenths. Mark 0.6."],
                    "“10 tenths make 1 whole. We have 6 of them.”", [{"k": "decimalgrid", "grid": 10, "shaded": 6}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "marks": [0.6]}])),
    gd(intro="In this box we compare 0.63 and 0.7.", steps=["Look at the tenths: 6 and 7.", "6 tenths is less than 7 tenths.", "Write <."],
       point="Compare the greatest place first: 0.63 has 6 tenths and 0.7 has 7 tenths, so 0.63 is less.", ell="Frame: “0.63 is less than 0.7.”",
       tier2="Write 0.7 as 0.70 to compare 63 and 70 hundredths.", watch="Writing > because 63 > 7. Response: “Compare the tenths first.”",
       tools=[{"k": "decimalgrid", "shaded": 63}, {"k": "compare", "a": "0.63", "b": "0.7"}],
       support=_sup(["Shade 63 squares on one hundred grid and 70 on another.", "Which has more shaded? 0.7."], ["Number line 0.6 to 0.8. Mark 0.63 and 0.7.", "0.63 is to the left: less."],
                    "“0.7 is 70 hundredths. 63 is less than 70.”", [{"k": "numberline", "from": 0.6, "to": 0.8, "step": 0.01, "decimals": 2, "labels": [0.6, 0.63, 0.7, 0.8], "marks": [0.63, 0.7]}])),
    gd(intro="In this box we add 508 + 294.", steps=["Ones: 8 + 4 = 12. Exchange 10 ones for 1 ten.", "Tens: 0 + 9 + 1 = 10. Exchange for 1 hundred.", "Hundreds: 5 + 2 + 1 = 8. Write 802."],
       point="When a column makes 10 or more, we exchange 10 for 1 in the next column, so the answer is 802.", ell="Frame: “508 + 294 = 802.”",
       tier2="Base 10 blocks on a place value chart.", watch="Writing 7,912 (no exchange). Response: “12 ones: exchange 10 ones for 1 ten.”",
       tools=[{"k": "column", "op": "+", "a": 508, "b": 294}],
       support=_sup(["Build 508 and 294 with base 10.", "Join the ones: 12. Swap 10 for 1 ten. Join the tens: 10. Swap for 1 hundred.", "Count: 802."],
                    ["Number line: 508 + 300 = 808, then back 6 = 802."], "“10 ones make 1 ten. 10 tens make 1 hundred.”",
                    [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "508"}, {"k": "numberline", "from": 500, "to": 820, "step": 20, "labels": "ends", "open": True, "jumps": [[508, 808, "+300"], [808, 802, "−6"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "hit": [7, 9]}, {"k": "array", "rows": 7, "cols": 9, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 9}],
        [{"k": "decimalgrid", "grid": 10, "shaded": 6}, {"k": "pvchart", "cols": ["O", "t"], "digits": "0.6"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "marks": [0.6]}],
        [{"k": "decimalgrid", "shaded": 63}, {"k": "pvchart", "digits": "0.63"}, {"k": "numberline", "from": 0.6, "to": 0.8, "step": 0.01, "decimals": 2, "labels": [0.6, 0.63, 0.7, 0.8], "marks": [0.63, 0.7]}],
        [{"k": "column", "op": "+", "a": 508, "b": 294}, {"k": "base10", "a": 508, "b": 294, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "508"}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": 70}, {"k": "arrowcards", "n": 70, "split": True}, {"k": "numberline", "from": 70, "to": 80, "step": 1, "labels": "ends", "marks": [70]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": 600}, {"k": "arrowcards", "n": 600, "split": True}, {"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": "ends", "marks": [600]}],
        [{"k": "convert", "pair": "km-m"}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "km"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "m"}}, {"k": "ratiotable", "rows": ["km", "m"], "pairs": [[1, 1000], [2, 2000], [3, 3000]]}],
    ],
    "ido": [
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 7.4, "object": "pencil"}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 40, "step": 10, "label": "mm"}}, {"k": "ratiotable", "rows": ["cm", "mm"], "pairs": [[1, 10], [2, 20], [3, 30], [4, 40]]}],
        [{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 400, "step": 100, "label": "cm"}}, {"k": "ratiotable", "rows": ["m", "cm"], "pairs": [[1, 100], [2, 200], [3, 300], [4, 400]]}],
        [{"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "mm"}}, {"k": "ratiotable", "rows": ["m", "mm"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
    ],
    "wedo": [
        [{"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 40, "step": 10, "label": "mm"}}, {"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 8, "object": "pencil"}],
        [{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 400, "step": 100, "label": "cm"}}, {"k": "ratiotable", "rows": ["m", "cm"], "pairs": [[1, 100], [2, 200], [3, 300], [4, 400]]}],
        [{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 400, "step": 100, "label": "cm"}}, {"k": "ratiotable", "rows": ["m", "cm"], "pairs": [[1, 100], [2, 200], [3, 300], [4, 400]]}],
        [{"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 40, "step": 10, "label": "mm"}}, {"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 4.5, "object": "pencil"}],
    ],
    "youdo": [
        [{"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 40, "step": 10, "label": "mm"}}, {"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 9, "object": "pencil"}],
        [{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 400, "step": 100, "label": "cm"}}, {"k": "ratiotable", "rows": ["m", "cm"], "pairs": [[1, 100], [2, 200], [3, 300], [4, 400]]}],
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 6, "object": "pencil"}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 40, "step": 10, "label": "mm"}}, {"k": "ratiotable", "rows": ["cm", "mm"], "pairs": [[1, 10], [2, 20], [3, 30], [4, 40]]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": "3.5"}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 400, "step": 100, "label": "cm"}}, {"k": "ratiotable", "rows": ["m", "cm"], "pairs": [[1, 100], [2, 200], [3, 300], [4, 400]]}],
        [{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 400, "step": 100, "label": "cm"}}, {"k": "ratiotable", "rows": ["m", "cm"], "pairs": [[1, 100], [2, 200], [3, 300], [4, 400]]}],
        [{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 400, "step": 100, "label": "cm"}}, {"k": "ratiotable", "rows": ["m", "cm"], "pairs": [[1, 100], [2, 200], [3, 300], [4, 400]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 200, "parts": [45, "?"], "unit": "cm"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}}, {"k": "ratiotable", "rows": ["m", "cm"], "pairs": [[1, 100], [2, 200]]}],
        [{"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "mm"}}, {"k": "ratiotable", "rows": ["m", "mm"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": "16.5"}, {"k": "doublenumberline", "top": {"from": 0, "to": 16, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 1600, "step": 100, "label": "cm"}}, {"k": "ratiotable", "rows": ["m", "cm"], "pairs": [[1, 100], [16, 1600]]}],
        [{"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "mm"}}, {"k": "ratiotable", "rows": ["m", "mm"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 9, "split": 5, "showTotal": True}, {"k": "array", "rows": 7, "cols": 9, "split": 5, "showTotal": True}),
        ({"k": "decimalgrid", "grid": 10, "shaded": 6}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "marks": [0.6]}),
        ({"k": "numberline", "from": 0.6, "to": 0.8, "step": 0.01, "decimals": 2, "labels": [0.6, 0.63, 0.7, 0.8], "marks": [0.63, 0.7]}, {"k": "numberline", "from": 0.6, "to": 0.8, "step": 0.01, "decimals": 2, "labels": [0.6, 0.63, 0.7, 0.8], "marks": [0.63, 0.7]}),
        ([{"k": "base10", "a": 508, "b": 294, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "508"}], {"k": "numberline", "from": 500, "to": 820, "step": 20, "labels": "ends", "open": True, "jumps": [[508, 808, "+300"], [808, 802, "−6"]]}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": 70}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": 70}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": 600}, [{"k": "pvslide", "n": 6, "op": "×", "by": 100}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": 600}]),
        ({"k": "convert", "pair": "km-m", "rows": [1, 2, 3]}, {"k": "barmodel", "mode": "equal", "groups": 10, "each": 100, "total": "?", "unit": "m", "answer": 1000}),
    ],
    "ido": [
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 7.4, "object": "pencil"}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3, 4]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 6]}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 100, "total": "?", "unit": "cm", "answer": 600}),
        ({"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 2, 3, 4]}, {"k": "barmodel", "mode": "group", "total": 4000, "each": 1000, "groups": "?", "unit": "mm", "answer": 4}),
    ],
    "wedo": [
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 8, "object": "pencil"}, {"k": "convert", "pair": "m-cm", "rows": [1, 2, 3, 4]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 5, 9]}, {"k": "convert", "pair": "m-cm", "rows": [1, 5, 9]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 100, "total": "?", "unit": "cm", "answer": 200}),
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 4.5, "object": "pencil"}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3, 4]}),
    ],
    "youdo": [
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 9, "object": "pencil"}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3, 4]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 7]}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": 100, "total": "?", "unit": "cm", "answer": 700}),
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 6, "object": "pencil"}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3, 4]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": "3.5"}),
        ({"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 2, 3, 4]}, {"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 2, 3, 4]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "2 m", "value": 200}, {"label": "1,800 mm", "value": 180}], "diff": "?", "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "barmodel", "mode": "partwhole", "whole": 200, "parts": [45, "?"], "unit": "cm", "answer": 155}),
        ({"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 2, 3, 4]}, {"k": "convert", "pair": "m-cm", "rows": [1, 2, 3, 4]}),
    ],
    "exit": [
        ({"k": "convert", "pair": "m-cm", "rows": [1, 16]}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": "16.5"}),
        ({"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 2, 3, 4]}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": "52000"}),
    ],
})
# ---- end best tools ----
