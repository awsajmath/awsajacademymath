"""Grade 4 · Millimetres and millilitres.
Sources: WRM Y5 Summer Block 5 (Converting units) Step 2 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). Milli means one thousandth: 1 m = 1,000 mm and 1 L = 1,000 mL. Big unit to small unit:
× 1,000; small to big: ÷ 1,000, with mixed amounts (2 L 400 mL) and one-decimal amounts (2.5 L = 2,500 mL). Lesson text
uses US spelling (millimeter, milliliter, liter); the title keeps the site's spelling. Support lesson: the site lists no
CCSS code (4.MD.A.1 related). Simplified for Grade 4 (SPED / ELL). Test formats practised: True / False statements,
4-option "best estimate" multiple choice, a 2-step word problem with its own working grid, "Explain why".
Year build yb48."""
from defs._yb48 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, tf_rows, dnl, table, bar_parts)

LM = {"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}
MM = {"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 2, 3, 4]}
PV = lambda d: {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": d}
JUG = lambda v: {"k": "jug", "value": v, "max": 1000, "step": 100, "unit": "ml"}

WARM4 = [
    calc("6 × 8 =", "48", "Multiply", "fluency"),
    Wm(wq("Write 0.25 as a percentage.", None, "0.25 = {B} %"), "25%", "0.25 = ___ %", "Percentages", "last week"),
    Wm(wq("Write >, < or =.", None, "0.4 {B} 0.40"), "=", "0.4 ___ 0.40", "Compare decimals", "last month"),
    calc("6,035 − 2,418 =", "3,617", "Subtract 4-digit numbers", "last term"),
]

L = dict(
    id="G4_Millimetres_and_millilitres", warm_h=30, check_h=46,
    tools=["convert", "jug", "ruler", "pvchart"],
    grade="Grade 4",
    title="Millimetres and millilitres",
    ican="I can convert meters and millimeters, and liters and milliliters. 1 L = 1,000 mL.",
    ccss="4.MD.A.1",
    wrm="WRM Year 5 · Summer Block 5 · Step 2",
    prereq=[
        calc("3 × 1,000 =", "3,000", "Multiply by 1,000", "check"),
        dict(q=wq("How many 1,000s make 9,000?", None, "{B}"), a="9", slide="9,000 ÷ 1,000 = ___"),
        dict(q=wq("Complete.", None, "1 cm = {B} mm"), a="10", slide="1 cm = ___ mm"),
    ],
    intro=dict(
        vocab=[("millimeter (mm)", "1 thousandth of a meter: 1,000 mm = 1 m"), ("milliliter (mL)", "1 thousandth of a liter: 1,000 mL = 1 L"),
               ("liter (L)", "a unit of capacity: 1 L = 1,000 mL")],
        svg=table(["L", "mL"], [[1, "1,000"], [2, "2,000"], [3, "3,000"]]),
        rule="1 m = 1,000 mm. 1 L = 1,000 mL. Big unit to small unit: × 1,000. Small to big: ÷ 1,000.",
        stem="To convert ___ to ___, I multiply / divide by 1,000.",
    ),
    ido=[
        dict(prompt="Convert 3 L to milliliters.", svg=dnl([0, 1, 2, 3], [0, "1,000", "2,000", None], unit_top="L", unit_bot="mL", blanks=(3,)),
             work=fr("3 L = {B} mL"), a="3,000 mL", notes="Each liter is 1,000 mL: 3 × 1,000 = 3,000."),
        dict(prompt="Convert 5,000 mm to meters.", svg=table(["m", "mm"], [[1, "1,000"], ["?", "5,000"]]), work=fr("5,000 mm = {B} m"), a="5 m",
             notes="How many 1,000s in 5,000? 5,000 ÷ 1,000 = 5."),
        dict(prompt="Convert 2 L 400 mL to milliliters.", svg=bar_parts("2 L 400 mL", ["1,000 mL", "1,000 mL", "400 mL"]),
             work=fr("2 L 400 mL = {B} mL"), a="2,400 mL", notes="2 L = 2,000 mL. 2,000 + 400 = 2,400 mL."),
    ],
    wedo=[
        dict(prompt="Complete the table.", svg=table(["m", "mm"], [[2, "?"], [6, "?"], ["?", "9,000"]]),
             work=frs("2 m = {B} mm", "6 m = {B} mm", "{B} m = 9,000 mm"), a="2,000 mm; 6,000 mm; 9 m"),
        dict(prompt="Convert.", work=frs("4 L = {B} mL", "7,000 mL = {B} L"), a="4,000 mL; 7 L"),
        dict(prompt="Circle the greater capacity.", work=fr("1.5 L = {B} mL") + fr(pick("1.5 L", "1,400 mL")), a="1,500 mL; 1.5 L"),
        dict(prompt="Tiny says: “1 m = 100 mm.” Circle True or False.", work=TF, a="False. 1 m = 1,000 mm."),
    ],
    youdo=[
        dict(stars=1, prompt="Convert.", work=fr("8 L = {B} mL"), a="8,000 mL"),
        dict(stars=1, prompt="Convert.", work=fr("3,000 mm = {B} m"), a="3 m"),
        dict(stars=1, prompt="Convert.", work=fr("12 m = {B} mm"), a="12,000 mm"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("5 L = 500 mL", "2,000 mm = 2 m", "1 L 250 mL = 1,250 mL"),
             a="False, True, True"),
        dict(stars=2, prompt="Circle the best estimate for the capacity of a cup.", work=mc(["25 mL", "250 mL", "25 L", "250 L"]),
             a="b) 250 mL"),
        dict(stars=2, prompt="Convert.", work=fr("2.5 L = {B} mL"), a="2,500 mL"),
        dict(stars=3, prompt="A jug has 2 L of juice. Ali pours 3 glasses. Each glass holds 300 mL. How much juice is left?",
             work=frs("3 × 300 = {B} mL", "{B} mL is left."), a="900 mL; 1,100 mL", multistep=True),
        dict(stars=3, prompt="Tiny says: “4,500 mm = 45 m.” Explain why Tiny is wrong.", work=fr("4,500 mm = {B} m"),
             a="4.5 m. 4,500 ÷ 1,000 = 4.5, not 45.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Convert.", work=fr("15 L = {B} mL"), a="15,000 mL"),
        dict(wide=True, prompt="Convert.", work=fr("47,500 mm = {B} m"), a="47.5 m"),
    ],
)
L["student_intro"] = "In this lesson we will convert millimeters and milliliters. 1 L = 1,000 mL."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a hundred grid for box 2, a place value chart for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 5 · Step 2 · Millimetres and millilitres"
L["guide_url"] = "https://drive.google.com/file/d/1PT3LznKsXPRGj7obKottX74eQk2rxZUB/view"
L["guide"] = guide(
    one="Milli means one thousandth, so 1 m = 1,000 mm and 1 L = 1,000 mL: “To convert ___ to ___, I multiply / divide by 1,000.”",
    dnm="1 m is 1,000 mm, not 100 mm (100 is cm). Decide the direction first: big to small gives more of them.",
    model="A conversion table and a double number line; a 1 L jug marked in 100 mL; a meter stick with mm marks.",
    avoid="“Add zeros” or “move the decimal point” (say × 1,000 and use the place value chart); mixing mm with cm without a fact.",
    strands=["multiply (fluency)", "percentages (last week)", "compare decimals (last month)", "subtract 4-digit numbers (last term)"],
    checks=["3 × 1,000 = 3,000.", "9,000 ÷ 1,000 = 9.", "1 cm = 10 mm."],
    gate="if × and ÷ 1,000 are not secure, practice them on a place value chart first.",
    vocab=[("millimeter (mm)", "1 thousandth of a meter: 1,000 mm = 1 m"), ("milliliter (mL)", "1 thousandth of a liter: 1,000 mL = 1 L"),
           ("liter (L)", "a unit of capacity: 1 L = 1,000 mL")],
    words=["“What does milli mean?”", "“How many mL in 1 L? How many mm in 1 m?”", "“Big to small: multiply. Small to big: divide.”"],
    routine="Say the fact (1 L = 1,000 mL), decide the direction, × or ÷ 1,000, write the new unit.",
    route=["Milli means one thousandth: 1,000 mL fill 1 L.", "Double number line: count in 1,000s.",
           "Big to small: × 1,000.", "Small to big: ÷ 1,000.", "Mixed and decimal amounts: 2 L 400 mL, 2.5 L.",
           "Then compare, estimate and solve word problems."],
    ido_watch=["<b>Uses 100 for m to mm:</b> “That is cm. 1 m is 1,000 mm.”", "<b>Writes 2 L 400 mL = 2,000,400 mL:</b> “2 L is 2,000 mL. Add 400.”"],
    talk="Partner A says an amount in L or m; partner B converts and says the sentence stem.",
    wedo_watch=["<b>Says 1,400 mL is greater:</b> “1.5 L = 1,500 mL. Compare in mL.”", "<b>Agrees with Tiny:</b> “Milli means 1,000 in 1 whole.”"],
    stuck="Use a place value chart: × 1,000 moves each digit 3 places left; ÷ 1,000 moves it 3 places right.",
    indep="Check every student's first ★ problem within 2 minutes. Read each word problem aloud.",
    skip="Protect: whole L and m both ways. Leave decimals (2.5 L, 47.5 m) and the word problem until it is secure.",
    exits=["15,000 mL.", "47.5 m."],
    show="Write 4,500 mm = 45 m. “Is it right? How do you know?” (4.5 m: 4,500 ÷ 1,000.)",
    stems="“To convert ___ to ___, I multiply / divide by 1,000.” “___ L = ___ mL.” “___ mm = ___ m.”",
    support="A 1 L jug with 100 mL marks, a meter stick, a place value chart with tenths.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: millimeter, milliliter, liter.",
                      point="Milli means one thousandth: 1,000 small parts make 1 whole unit, so we × or ÷ by 1,000.",
                      ell="Pour 1,000 mL into a 1 L jug: “1 liter is 1,000 milliliters.” Students echo.",
                      student="“To convert L to mL, I multiply by 1,000.” Rehearse: choral, partner, on your own.",
                      tier2="Students fill an L to mL table by counting in 1,000s.",
                      watch="Students who use 100. Response: “Milli means 1,000 parts.”")

attach(L, {
    "prereq": [
        N("In this problem we multiply by 1,000.", "3 thousands is 3,000.", ["3 lots of 1,000.", "Write 3,000."], "Frame: “3 × 1,000 = 3,000.”",
          "Use a place value chart.", "Writing 300. Response: “Count in 1,000s.”", tools=[PV(3000)]),
        N("In this problem we divide by 1,000.", "9,000 has 9 thousands.", ["How many 1,000s?", "Write 9."], "Frame: “9,000 ÷ 1,000 = 9.”",
          "Use a place value chart.", "Writing 90. Response: “How many 1,000s?”", tools=[PV(9000)]),
        N("In this problem we recall a fact.", "1 cm = 10 mm.", ["Look at a ruler.", "Write 10."], "Frame: “1 cm = 10 mm.”",
          "Count the small marks in 1 cm.", "Writing 100. Response: “Count the marks.”", tools=[{"k": "ruler", "unit": "cm", "mm": True, "length": 10}]),
    ],
    "ido": [
        N("In this problem we convert L to mL.", "Each L is 1,000 mL: 3 × 1,000 = 3,000.", ["Count in 1,000s to 3.", "3 × 1,000 = 3,000.", "Write 3,000 mL."],
          "Frame: “3 L = 3,000 mL.”", "Pour 3 jugs of 1 L.", "Writing 300. Response: “1 L is 1,000 mL.”",
          say="“What does milli mean?”", tools=[LM, JUG(1000)]),
        N("In this problem we convert mm to m.", "5,000 has 5 thousands: 5 m.", ["Small to big: ÷ 1,000.", "5,000 ÷ 1,000 = 5.", "Write 5 m."],
          "Frame: “5,000 mm = 5 m.”", "Use a place value chart.", "Writing 50. Response: “1 m is 1,000 mm.”", tools=[MM]),
        N("In this problem the capacity is mixed.", "2 L = 2,000 mL; add 400 mL: 2,400 mL.", ["2 L = 2,000 mL.", "Add 400.", "Write 2,400 mL."],
          "Frame: “2 L 400 mL = 2,400 mL.”", "Use a place value chart.", "Writing 2,000,400. Response: “Add 400 to 2,000.”",
          student="“2 L 400 mL is 2,000 mL and 400 mL.”", tools=[PV(2400)]),
    ],
    "wedo": [
        N("In this problem we complete a table.", "× 1,000 for m to mm; ÷ 1,000 for mm to m.", ["2 × 1,000 = 2,000.", "6 × 1,000 = 6,000.", "9,000 ÷ 1,000 = 9."],
          "Frame: “___ m = ___ mm.”", "Count in 1,000s.", "Writing 200. Response: “1 m is 1,000 mm.”", tools=[MM]),
        N("In this problem we convert both ways.", "4 × 1,000 = 4,000; 7,000 ÷ 1,000 = 7.", ["L to mL: × 1,000.", "mL to L: ÷ 1,000."],
          "Frame: “7,000 mL = 7 L.”", "Use a jug.", "Writing 7,000 L. Response: “Small to big: divide.”", tools=[LM]),
        N("In this problem we compare capacities.", "1.5 L is 1 L and half a liter: 1,500 mL > 1,400 mL.", ["1.5 L = 1,500 mL.", "Compare.", "Circle 1.5 L."],
          "Frame: “1,500 mL is greater than 1,400 mL.”", "Show 1.5 L in jugs.", "Circling 1,400 mL. Response: “Same units first.”", tools=[LM, JUG(500)]),
        N("In this problem we check Tiny's fact.", "1 m = 1,000 mm; 100 is cm.", ["Recall: milli = 1,000.", "Circle False."],
          "Frame: “1 m = 1,000 mm.”", "Look at a meter stick: 100 cm, each with 10 mm.", "Circling True. Response: “100 cm × 10 mm.”", tools=[MM]),
    ],
    "youdo": [
        N("In this problem we convert L to mL.", "8 × 1,000 = 8,000.", ["× 1,000.", "Write mL."], "Frame: “8 L = 8,000 mL.”",
          "Count in 1,000s.", "Writing 800. Response: “1 L is 1,000 mL.”", tell="“L to mL: multiply by 1,000.”", tools=[LM]),
        N("In this problem we convert mm to m.", "3,000 ÷ 1,000 = 3.", ["÷ 1,000.", "Write m."], "Frame: “3,000 mm = 3 m.”",
          "Use a place value chart.", "Writing 30. Response: “1 m is 1,000 mm.”", tell="“mm to m: divide by 1,000.”", tools=[MM]),
        N("In this problem we convert m to mm.", "12 × 1,000 = 12,000.", ["× 1,000.", "Write mm."], "Frame: “12 m = 12,000 mm.”",
          "Use a place value chart.", "Writing 1,200. Response: “12 thousands.”", tell="“Check: more mm than m.”", tools=[PV(12000)]),
        N("In this problem we check 3 statements.", "5 L = 5,000 mL (False); 2,000 mm = 2 m (True); 1,250 mL (True).", ["Convert each one.", "Circle."],
          "Frame: “This is false because ___.”", "One line at a time.", "Agreeing 5 L = 500 mL. Response: “1 L is 1,000 mL.”",
          tell="“Check each line.”", tools=[LM]),
        N("In this problem we estimate a capacity.", "A cup holds about a quarter of a 1 L jug: about 250 mL.", ["Think: 1 L is a big bottle.", "Circle 250 mL."],
          "Frame: “A cup holds about 250 mL.”", "Pour a cup of water into a 1 L jug.", "Circling 25 L. Response: “25 L is a big bucket.”",
          tell="“Think about a real cup.”", tools=[JUG(250)]),
        N("In this problem the amount is a decimal.", "2.5 L is 2 L and half a liter: 2,000 + 500 = 2,500 mL.", ["2 L = 2,000 mL.", "0.5 L = 500 mL.", "Write 2,500 mL."],
          "Frame: “2.5 L = 2,500 mL.”", "Use a place value chart with tenths.", "Writing 250 or 25,000. Response: “2 whole liters and a half.”",
          tell="“0.5 L is half a liter.”", tools=[PV("2.5"), LM]),
        N("In this problem juice is poured.", "3 × 300 = 900 mL; 2 L = 2,000 mL; 2,000 − 900 = 1,100 mL.", ["3 × 300 = 900.", "2 L = 2,000 mL.", "2,000 − 900 = 1,100 mL."],
          "Pre-teach “pours”, “glass”, “left”. Frame: “___ mL is left.”", "Use a bar model of 2,000 mL.", "Subtracting 300 once. Response: “3 glasses.”",
          tell="“Do 1 step at a time.”", reveals="Converts and solves 2 steps. Skip if overloaded.",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 2000, "parts": [300, 300, 300, "?"], "unit": "mL"}]),
        N("In this problem we explain Tiny's mistake.", "4,500 ÷ 1,000 = 4.5: 4 whole meters and 500 mm (half a meter).", ["4,000 mm = 4 m.", "500 mm = 0.5 m.", "Write 4.5 m."],
          "Frame: “4,500 mm = 4.5 m, not 45 m.”", "Use a place value chart with tenths.", "Writing 45. Response: “45 m is 45,000 mm.”",
          tell="“Check: is 45 m too big?”", reveals="Divides by 1,000 to a decimal. Skip if overloaded.", tools=[PV("4.5")]),
    ],
    "exit": [
        N("In this problem we convert L to mL.", "15,000 mL.", ["× 1,000."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 1,500. Note it.", reveals="Big to small: × 1,000."),
        N("In this problem we convert mm to m.", "47.5 m.", ["÷ 1,000."], "Read the question aloud.", "Read aloud.",
          "Writing 475 or 4,750. Note it.", reveals="Small to big: ÷ 1,000 to a decimal."),
    ],
})
