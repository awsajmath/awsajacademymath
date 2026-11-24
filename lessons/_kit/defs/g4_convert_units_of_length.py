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
    Wm(wq("Write 60% as a decimal.", None, "60% = {B}"), "0.6", "60% = ___", "Percentages", "last week"),
    Wm(wq("Write >, < or =.", None, "0.63 {B} 0.7"), "<", "0.63 ___ 0.7", "Compare decimals", "last month"),
    calc("3,708 + 2,594 =", "6,302", "Add 4-digit numbers", "last term"),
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
        svg=table(["1 cm", "1 m", "1 m", "1 km"], [["10 mm", "100 cm", "1,000 mm", "1,000 m"]], cw=[150] * 4),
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
        dict(prompt="Tiny says: “45 mm = 450 cm.” Circle True or False.", work=TF + fr("45 mm = {B} cm"), a="False. 45 mm = 4.5 cm."),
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
        dict(stars=3, prompt="Tiny says: “To convert m to mm, multiply by 100.” Explain why Tiny is wrong.",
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
    strands=["multiply (fluency)", "percentages (last week)", "compare decimals (last month)", "add 4-digit numbers (last term)"],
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
    wedo_watch=["<b>Circles 2,000 cm:</b> “That is 20 m. 1 m is 100 cm.”", "<b>Agrees with Tiny:</b> “mm to cm: fewer cm. Divide by 10.”"],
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
        N("In this problem we check Tiny.", "mm to cm: ÷ 10, so 45 mm = 4.5 cm.", ["The fact: 10 mm in 1 cm.", "Small to big: ÷ 10.", "Circle False."],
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
        N("In this problem we explain Tiny's mistake.", "1 m = 1,000 mm, so m to mm is × 1,000; × 100 is m to cm.", ["Find the fact: 1 m = 1,000 mm.", "Multiply by 1,000."],
          "Frame: “There are 1,000 mm in 1 m, so I multiply by 1,000.”", "Use a meter stick: 100 cm, 10 mm each.", "Agreeing with Tiny. Response: “Which 2 units?”",
          tell="“Find the fact for these 2 units.”", reveals="Chooses the right factor. Skip if overloaded.", tools=[MM]),
    ],
    "exit": [
        N("In this problem we convert m to cm.", "16.5 × 100 = 1,650.", ["× 100."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 16,500 or 165. Note it.", reveals="m to cm with a decimal."),
        N("In this problem we convert mm to m.", "52,000 ÷ 1,000 = 52.", ["÷ 1,000."], "Read the question aloud.", "Read aloud.",
          "Writing 520 or 5,200. Note it.", reveals="mm to m: ÷ 1,000."),
    ],
})
