"""Grade 4 · Millimetres and millilitres.
Sources: WRM Y5 Summer Block 5 (Converting units) Step 2 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). 1 m = 1,000 mm and 1 L = 1,000 mL. Big unit to small unit:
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
    Wm(wq("Write 0.25 as hundredths.", None, "0.25 = {B} hundredths"), "25", "0.25 = ___ hundredths", "Decimals", "last week"),
    Wm(wq("Write >, < or =.", None, "0.4 {B} 0.40"), "=", "0.4 ___ 0.40", "Compare decimals", "last month"),
    calc("635 − 248 =", "387", "Subtract 3-digit numbers", "last term"),
]

L = dict(
    id="G4_Millimetres_and_millilitres", warm_h=30, check_h=46,
    tools=["convert", "jug", "ruler", "pvchart"],
    grade="Grade 4",
    title="Millimeters and milliliters",
    slug="g4-millimetres-and-millilitres",  # old title "Millimetres and millilitres" (UK spelling): the slug keeps the live URL
    ican="I can convert meters and millimeters, and liters and milliliters. 1 L = 1,000 mL.",
    ccss="4.MD.A.1",
    wrm="WRM Year 5 · Summer Block 5 · Step 2",
    prereq=[
        calc("3 × 1,000 =", "3,000", "Multiply by 1,000", "check"),
        dict(q=wq("Write how many 1,000s make 9,000.", None, "{B}"), a="9", slide="9,000 ÷ 1,000 = ___"),
        dict(q=wq("Complete.", None, "1 cm = {B} mm"), a="10", slide="1 cm = ___ mm"),
    ],
    intro=dict(
        vocab=[("millimeter (mm)", "a very small unit of length: 1,000 mm = 1 m"), ("milliliter (mL)", "a very small unit of capacity: 1,000 mL = 1 L"),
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
        dict(prompt="Ahmed says: “1 m = 100 mm.” Circle True or False.", work=TF, a="False. 1 m = 1,000 mm."),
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
        dict(stars=3, prompt="A pitcher has 2 L of juice. Ali pours 3 glasses. Each glass holds 300 mL. Find how much juice is left.",
             work=frs("3 × 300 = {B} mL", "{B} mL is left."), a="900 mL; 1,100 mL", multistep=True),
        dict(stars=3, prompt="Dalal says: “4,500 mm = 45 m.” Explain why Dalal is wrong.", work=fr("4,500 mm = {B} m"),
             a="4.5 m. 4,500 ÷ 1,000 = 4.5, not 45.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Convert.", work=fr("15 L = {B} mL"), a="15,000 mL"),
        dict(wide=True, prompt="Convert.", work=fr("47,500 mm = {B} m"), a="47.5 m"),
    ],
)
L["student_intro"] = "In this lesson we will convert millimeters and milliliters. 1 L = 1,000 mL."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a hundred grid for box 2, a place value chart for box 3 and base-10 blocks for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 5 · Step 2 · Millimeters and milliliters"
L["guide_url"] = "https://drive.google.com/file/d/1PT3LznKsXPRGj7obKottX74eQk2rxZUB/view"
L["guide"] = guide(
    one="1,000 small parts make 1 whole unit, so 1 m = 1,000 mm and 1 L = 1,000 mL: “To convert ___ to ___, I multiply / divide by 1,000.”",
    dnm="1 m is 1,000 mm, not 100 mm (100 is cm). Decide the direction first: big to small gives more of them.",
    model="A conversion table and a double number line; a 1 L pitcher marked in 100 mL; a meter stick with mm marks.",
    avoid="“Add zeros” or “move the decimal point” (say × 1,000 and use the place value chart); mixing mm with cm without a fact.",
    strands=["multiply (fluency)", "decimals (last week)", "compare decimals (last month)", "subtract 3-digit numbers (last term)"],
    checks=["3 × 1,000 = 3,000.", "9,000 ÷ 1,000 = 9.", "1 cm = 10 mm."],
    gate="if × and ÷ 1,000 are not secure, practice them on a place value chart first.",
    vocab=[("millimeter (mm)", "a very small unit of length: 1,000 mm = 1 m"), ("milliliter (mL)", "a very small unit of capacity: 1,000 mL = 1 L"),
           ("liter (L)", "a unit of capacity: 1 L = 1,000 mL")],
    words=["“What does milli mean?”", "“How many mL in 1 L? How many mm in 1 m?”", "“Big to small: multiply. Small to big: divide.”"],
    routine="Say the fact (1 L = 1,000 mL), decide the direction, × or ÷ 1,000, write the new unit.",
    route=["1,000 mL fill 1 L.", "Double number line: count in 1,000s.",
           "Big to small: × 1,000.", "Small to big: ÷ 1,000.", "Mixed and decimal amounts: 2 L 400 mL, 2.5 L.",
           "Then compare, estimate and solve word problems."],
    ido_watch=["<b>Uses 100 for m to mm:</b> “That is cm. 1 m is 1,000 mm.”", "<b>Writes 2 L 400 mL = 2,000,400 mL:</b> “2 L is 2,000 mL. Add 400.”"],
    talk="Partner A says an amount in L or m; partner B converts and says the sentence stem.",
    wedo_watch=["<b>Says 1,400 mL is greater:</b> “1.5 L = 1,500 mL. Compare in mL.”", "<b>Agrees with Ahmed:</b> “Milli means 1,000 in 1 whole.”"],
    stuck="Use a place value chart: × 1,000 moves each digit 3 places left; ÷ 1,000 moves it 3 places right.",
    indep="Check every student's first ★ problem within 2 minutes. Read each word problem aloud.",
    skip="Protect: whole L and m both ways. Leave decimals (2.5 L, 47.5 m) and the word problem until it is secure.",
    exits=["15,000 mL.", "47.5 m."],
    show="Write 4,500 mm = 45 m. “Is it right? How do you know?” (4.5 m: 4,500 ÷ 1,000.)",
    stems="“To convert ___ to ___, I multiply / divide by 1,000.” “___ L = ___ mL.” “___ mm = ___ m.”",
    support="A 1 L pitcher with 100 mL marks, a meter stick, a place value chart with tenths.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: millimeter, milliliter, liter.",
                      point="1,000 small parts make 1 whole unit, so we × or ÷ by 1,000.",
                      ell="Pour 1,000 mL into a 1 L pitcher: “1 liter is 1,000 milliliters.” Students echo.",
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
          "Frame: “3 L = 3,000 mL.”", "Pour 3 pitchers of 1 L.", "Writing 300. Response: “1 L is 1,000 mL.”",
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
          "Frame: “7,000 mL = 7 L.”", "Use a pitcher.", "Writing 7,000 L. Response: “Small to big: divide.”", tools=[LM]),
        N("In this problem we compare capacities.", "1.5 L is 1 L and half a liter: 1,500 mL > 1,400 mL.", ["1.5 L = 1,500 mL.", "Compare.", "Circle 1.5 L."],
          "Frame: “1,500 mL is greater than 1,400 mL.”", "Show 1.5 L in pitchers.", "Circling 1,400 mL. Response: “Same units first.”", tools=[LM, JUG(500)]),
        N("In this problem we check Ahmed's fact.", "1 m = 1,000 mm; 100 is cm.", ["Recall: milli = 1,000.", "Circle False."],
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
        N("In this problem we estimate a capacity.", "A cup holds about a quarter of a 1 L pitcher: about 250 mL.", ["Think: 1 L is a big bottle.", "Circle 250 mL."],
          "Frame: “A cup holds about 250 mL.”", "Pour a cup of water into a 1 L pitcher.", "Circling 25 L. Response: “25 L is a big bucket.”",
          tell="“Think about a real cup.”", tools=[JUG(250)]),
        N("In this problem the amount is a decimal.", "2.5 L is 2 L and half a liter: 2,000 + 500 = 2,500 mL.", ["2 L = 2,000 mL.", "0.5 L = 500 mL.", "Write 2,500 mL."],
          "Frame: “2.5 L = 2,500 mL.”", "Use a place value chart with tenths.", "Writing 250 or 25,000. Response: “2 whole liters and a half.”",
          tell="“0.5 L is half a liter.”", tools=[PV("2.5"), LM]),
        N("In this problem juice is poured.", "3 × 300 = 900 mL; 2 L = 2,000 mL; 2,000 − 900 = 1,100 mL.", ["3 × 300 = 900.", "2 L = 2,000 mL.", "2,000 − 900 = 1,100 mL."],
          "Pre-teach “pours”, “glass”, “left”. Frame: “___ mL is left.”", "Use a bar model of 2,000 mL.", "Subtracting 300 once. Response: “3 glasses.”",
          tell="“Do 1 step at a time.”", reveals="Converts and solves 2 steps. Skip if overloaded.",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 2000, "parts": [300, 300, 300, "?"], "unit": "mL"}]),
        N("In this problem we explain Dalal's mistake.", "4,500 ÷ 1,000 = 4.5: 4 whole meters and 500 mm (half a meter).", ["4,000 mm = 4 m.", "500 mm = 0.5 m.", "Write 4.5 m."],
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


# ---- 26 Nov: visual / concrete support card on every problem, warm-up wording + tools (def-only)
from lessons import _gd as _gd0


def SP(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, d):
    for sec, lst in d.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            if "gsupport" not in g:
                p["guide"] = g + _gd0(support=s)


DNL = lambda n, unit: {"k": "numberline", "from": 0, "to": n, "step": 1, "labels": "all", "marks": [n], "label": f"Number line: 0 to {n} {unit}"}
add_support(L, {
    "prereq": [
        SP(["Put 3 thousand cubes (or 3 cards that say 1,000) on the table.", "Count in thousands: 1,000, 2,000, 3,000."], ["Draw 3 boxes, write 1,000 in each.", "Count them in thousands."],
           "“3 groups of 1,000 is 3 thousands: 3,000.”", [PV(3000)]),
        SP(["Put 9 counters in the thousands column.", "Each counter is 1,000: 9 of them."], ["Draw a bar of 9,000 split into parts of 1,000.", "Count the parts: 9."],
           "“9,000 is 9 thousands. 9 groups of 1,000.”", [PV(9000)]),
        SP(["Look at a ruler.", "Count the small marks from 0 to 1 cm: 10."], ["Draw 1 cm, split it into 10 small spaces.", "Each space is 1 mm."], "“10 small millimeters fit in 1 centimeter.”",
           [{"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 1}]),
    ],
    "ido": [
        SP(["Fill a 1 L bottle from 1,000 mL of water in a measuring pitcher, 3 times.", "Count: 1,000, 2,000, 3,000 mL."], ["Draw 3 pitchers; write 1,000 mL on each.", "Add them: 3,000 mL."],
           "“1 liter holds 1,000 milliliters. 3 liters hold 3 thousand.”", [LM, JUG(1000)]),
        SP(["Lay 5 meter sticks end to end.", "Each stick has 1,000 mm. 5,000 mm is 5 sticks."], ["Draw a bar of 5,000 mm in parts of 1,000.", "Count the parts: 5 meters."],
           "“How many 1,000s are in 5,000? That many meters.”", [MM, PV(5000)]),
        SP(["Show 2 full 1 L bottles and a pitcher with 400 mL.", "Count: 1,000, 2,000, then 2,400 mL."], ["Use the bar: 1,000 + 1,000 + 400.", "Write 2,400 mL."],
           "“2 whole liters is 2,000 mL. Then the 400 more.”", [PV(2400), JUG(400)]),
    ],
    "wedo": [
        SP(["Use meter sticks: 2 sticks, then 6 sticks.", "Count each in 1,000s of mm.", "9,000 mm: how many sticks? 9."], ["Draw a double number line: m on top, mm below.", "Mark 1, 2, ... 9 above; 1,000, 2,000, ... below."],
           "“Every meter is 1,000 more millimeters.”", [MM, DNL(9, "m")]),
        SP(["Count 4 liter bottles: 4,000 mL.", "Pour 7,000 mL into 1 L bottles: 7 bottles."], ["Draw 4 pitchers of 1,000 mL.", "Draw 7,000 mL split into 1,000s: 7."],
           "“Liters to milliliters: more of them. Milliliters to liters: fewer.”", [LM]),
        SP(["Fill a 1 L bottle and a half liter (500 mL) cup.", "Pour 1,400 mL in another set.", "Compare the levels."], ["Draw 1.5 L as 1,000 mL + 500 mL.", "Draw 1,400 mL as 1,000 mL + 400 mL.", "500 > 400."],
           "“Change to the same unit, then compare.”", [LM, JUG(500)]),
        SP(["Hold a meter stick.", "Count the cm: 100. Each cm has 10 mm.", "100 × 10 = 1,000 mm."], ["Draw 1 m split into 10 parts of 100 mm.", "10 parts × 100 = 1,000."],
           "“100 is the centimeters. Millimeters are 1,000.”", [MM, {"k": "ruler", "unit": "cm", "mm": True, "length": 30}]),
    ],
    "youdo": [
        SP(["Count 8 liter bottles in 1,000s.", "8,000 mL."], ["Draw 8 pitchers labeled 1,000 mL.", "Count in thousands."], "“8 liters is 8 thousand milliliters.”", [LM, PV(8000)]),
        SP(["Lay 3 meter sticks end to end.", "Each is 1,000 mm: 3,000 mm is 3 sticks."], ["Draw 3,000 mm split into 1,000s.", "Count: 3."], "“3 thousand mm is 3 meters.”", [MM, PV(3000)]),
        SP(["Put 12 counters in the thousands column.", "Exchange 10 thousands for 1 ten thousand: 12,000."], ["Draw 12 meter bars; write 1,000 on each.", "Count: 12,000."],
           "“12 meters is 12 thousand millimeters.”", [PV(12000)]),
        SP(["Use pitchers for 5 L and 1 L 250 mL.", "Use meter sticks for 2,000 mm.", "Check each line."], ["Write each amount in the small unit.", "Compare the 2 sides."],
           "“Change to the same unit, then check.”", [LM, MM]),
        SP(["Pour a cup of water into a 1 L measuring pitcher.", "Read the level: about 250 mL."], ["Draw a 1 L pitcher split into 4.", "A cup fills about 1 part: 250 mL."],
           "“A cup is much less than 1 liter, about a quarter.”", [JUG(250)]),
        SP(["Show 2 full liter bottles and half a liter (500 mL).", "Count: 1,000, 2,000, 2,500."], ["Draw 2.5 L as 1,000 + 1,000 + 500 mL.", "Add: 2,500 mL."],
           "“0.5 is half. Half a liter is 500 mL.”", [PV("2.5"), LM]),
        SP(["Fill a 2 L bottle.", "Pour out 3 glasses of 300 mL.", "Measure what is left: 1,100 mL."], ["Draw a bar of 2,000 mL.", "Cut 3 parts of 300 mL: 900.", "The rest is 2,000 − 900 = 1,100."],
           "“First the 3 glasses, then what is left.”", [{"k": "barmodel", "mode": "partwhole", "whole": 2000, "parts": [300, 300, 300, "?"], "unit": "mL"}]),
        SP(["Lay 4 meter sticks and half a stick (500 mm).", "4 and a half meters: 4.5 m."], ["Draw 4,500 mm as 4 parts of 1,000 and a half part.", "Write 4.5 m."],
           "“45 meters would be 45 sticks. Is that 4,500 mm? No.”", [PV("4.5"), MM]),
    ],
    "exit": [
        SP(["Count liter bottles in 1,000s to 15.", "15,000 mL."], ["Draw a double number line: L 0 to 15, mL 0 to 15,000."], "“Each liter is 1,000 mL.”", [LM, PV(15000)]),
        SP(["Count meter sticks: 47 whole sticks and half a stick.", "47.5 m."], ["Draw 47,500 as 47,000 + 500.", "47,000 mm = 47 m; 500 mm = 0.5 m."], "“Thousands of mm are whole meters. 500 mm is half a meter.”",
           [PV("47.5"), MM]),
    ],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 6 × 8.", steps=["Find the 6 column on the multiplication chart.", "Read down to 8: 48.", "Write 48."],
         point="6 × 8 is 6 groups of 8. 5 groups is 40, 1 more group: 48.", ell="Frame: “6 times 8 is ___.”", tier2="Use an array of 6 rows of 8.",
         watch="Writing 42 or 54. Response: “5 × 8 = 40. Add 1 more 8.”", tools=[{"k": "multchart", "col": 6, "hit": [8, 6]}],
         support=SP(["Make 6 rows of 8 counters.", "Count in 8s to 48."], ["Draw a 6 by 8 array.", "Split it: 5 × 8 = 40 and 1 × 8 = 8."], "“6 eights is 5 eights and 1 more eight.”",
                    [{"k": "array", "rows": 6, "cols": 8, "split": 5, "showTotal": True}])),
    _gd0(intro="In this box we write 0.25 as hundredths.", steps=["The 2 is 2 tenths: 20 hundredths.", "The 5 is 5 hundredths.", "Write 25."],
         point="0.25 is 2 tenths and 5 hundredths: 25 hundredths, 25/100.", ell="Frame: “0.25 is ___ hundredths.”", tier2="Shade 25 squares on a hundred grid.",
         watch="Writing 2 or 5. Response: “How many hundredths in all?”", tools=[{"k": "decimalgrid", "shaded": 25}],
         support=SP(["Shade 25 squares on a hundred grid.", "25 of 100 squares: 25 hundredths."], ["Draw a 10 by 10 grid.", "Shade 2 columns and 5 squares."], "“Each square is 1 hundredth.”", [{"k": "decimalgrid", "shaded": 25}])),
    _gd0(intro="In this box we compare 0.4 and 0.40.", steps=["0.4 is 4 tenths.", "0.40 is 40 hundredths = 4 tenths.", "Write =."],
         point="4 tenths and 40 hundredths cover the same part of a whole, so they are equal.", ell="Frame: “0.4 is equal to 0.40.”", tier2="Shade both on hundred grids.",
         watch="Writing < because 40 > 4. Response: “Shade both. Same amount?”", tools=[{"k": "decimalgrid", "shaded": 40}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.40"}],
         support=SP(["Shade 4 columns on one hundred grid (0.4).", "Shade 40 squares on another (0.40).", "Lay them side by side: the same."], ["Draw 2 grids.", "Shade 4 tenths and 40 hundredths."],
                    "“4 tenths is the same as 40 hundredths.”", [{"k": "decimalgrid", "shaded": 40}])),
    _gd0(intro="In this box we subtract 635 − 248.", steps=["Ones: 5 − 8: exchange 1 ten for 10 ones. 15 − 8 = 7.", "Tens: 2 − 4: exchange 1 hundred. 12 − 4 = 8.", "Hundreds: 5 − 2 = 3. Write 387."],
         point="When a column has too few, we exchange 1 from the next column for 10; the number stays the same.", ell="Frame: “635 − 248 = ___.”", tier2="Use base-10 blocks for 635.",
         watch="Taking the smaller digit from the bigger (writing 413). Response: “5 − 8: we need more ones. Exchange a ten.”", tools=[{"k": "column", "op": "-", "a": 635, "b": 248}],
         support=SP(["Build 635 with base-10 blocks.", "Take away 248: exchange a ten, then a hundred, when needed.", "Count what is left: 387."], ["Draw a number line from 248 to 635.", "Jump +2 to 250, +350 to 600, +35 to 635: 387."],
                    "“Exchange 1 ten for 10 ones. We have the same amount, in smaller pieces.”", [{"k": "column", "op": "-", "a": 635, "b": 248}, {"k": "pvchart", "digits": 635}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "hit": [8, 6]}, {"k": "array", "rows": 6, "cols": 8, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 6}],
        [{"k": "decimalgrid", "shaded": 25}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.25"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.25"]}],
        [{"k": "decimalgrid", "shaded": 40}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.40"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.4"]}],
        [{"k": "column", "op": "-", "a": 635, "b": 248}, {"k": "base10", "a": 635, "b": 248, "op": "-"}, {"k": "pvchart", "digits": 635}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": 3000}, {"k": "arrowcards", "n": 3000, "split": True}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3000]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": 9000}, {"k": "arrowcards", "n": 9000, "split": True}, {"k": "numberline", "from": 9000, "to": 10000, "step": 100, "labels": "ends", "marks": [9000]}],
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 10}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all"}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 3]}],
    ],
    "ido": [
        [{"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "l"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "ml"}}, {"k": "jug", "value": 1000, "max": 1000, "step": 100, "unit": "ml"}],
        [{"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "mm"}}, {"k": "ratiotable", "rows": ["m", "mm"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": 2400}, {"k": "jug", "value": 400, "max": 1000, "step": 100, "unit": "ml"}, {"k": "arrowcards", "n": 2400, "split": True}],
    ],
    "wedo": [
        [{"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "mm"}}, {"k": "ratiotable", "rows": ["m", "mm"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
        [{"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "l"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "ml"}}, {"k": "ratiotable", "rows": ["l", "ml"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
        [{"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "l"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "ml"}}, {"k": "jug", "value": 500, "max": 1000, "step": 100, "unit": "ml"}],
        [{"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "mm"}}, {"k": "ruler", "unit": "cm", "mm": True, "length": 30}],
    ],
    "youdo": [
        [{"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "l"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "ml"}}, {"k": "ratiotable", "rows": ["l", "ml"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
        [{"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "mm"}}, {"k": "ratiotable", "rows": ["m", "mm"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": 12000}, {"k": "arrowcards", "n": 12000, "split": True}, {"k": "numberline", "from": 10000, "to": 20000, "step": 1000, "labels": "ends", "marks": [12000]}],
        [{"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "l"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "ml"}}, {"k": "ratiotable", "rows": ["l", "ml"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
        [{"k": "jug", "value": 250, "max": 1000, "step": 100, "unit": "ml"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [250]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": "2.5"}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "l"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "ml"}}, {"k": "ratiotable", "rows": ["l", "ml"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 2000, "parts": [300, 300, 300, "?"], "unit": "mL"}, {"k": "barbuilder", "story": "A pitcher has 2 L of juice. Ali pours 3 glasses. Each glass holds 300 mL. Find how much juice is left.", "target": {"mode": "partwhole", "whole": 2000, "parts": [300, 300, 300, "?"], "unit": "mL"}}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": "4.5"}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "mm"}}, {"k": "ratiotable", "rows": ["m", "mm"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
    ],
    "exit": [
        [{"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "l"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "ml"}}, {"k": "ratiotable", "rows": ["l", "ml"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": "47.5"}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "mm"}}, {"k": "ratiotable", "rows": ["m", "mm"], "pairs": [[1, 1000], [2, 2000], [3, 3000], [4, 4000]]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 8, "split": 5, "showTotal": True}, {"k": "array", "rows": 6, "cols": 8, "split": 5, "showTotal": True}),
        ({"k": "decimalgrid", "shaded": 25}, {"k": "decimalgrid", "shaded": 25}),
        ({"k": "decimalgrid", "shaded": 40}, {"k": "decimalgrid", "shaded": 40}),
        ([{"k": "base10", "a": 635, "b": 248, "op": "-"}, {"k": "pvchart", "digits": 635}], {"k": "numberline", "from": 387, "to": 635, "open": True, "jumps": [[635, 387, "−248"]]}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": 3000}, [{"k": "pvslide", "n": 3, "op": "×", "by": 1000}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": 3000}]),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": 9000}, {"k": "numberline", "from": 9000, "to": 10000, "step": 100, "labels": "ends", "marks": [9000]}),
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 1}, {"k": "ruler", "unit": "cm", "mm": True, "length": 10}),
    ],
    "ido": [
        ({"k": "jug", "value": 1000, "max": 1000, "step": 100, "unit": "ml"}, {"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}),
        ({"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 2, 3, 4]}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": 5000}),
        ({"k": "jug", "value": 400, "max": 1000, "step": 100, "unit": "ml"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": 2400}),
    ],
    "wedo": [
        ({"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 2, 3, 4]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "mm"}}, {"k": "numberline", "from": 0, "to": 9, "step": 1, "labels": "all", "marks": [9], "label": "Number line: 0 to 9 m"}]),
        ({"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "l"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "ml"}}, {"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}]),
        ({"k": "jug", "value": 500, "max": 1000, "step": 100, "unit": "ml"}, {"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}),
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 30}, {"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 2, 3, 4]}),
    ],
    "youdo": [
        ({"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": 8000}),
        ({"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 2, 3, 4]}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": 3000}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": 12000}, {"k": "numberline", "from": 10000, "to": 20000, "step": 1000, "labels": "ends", "marks": [12000]}),
        ({"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}, {"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 2, 3, 4]}),
        ({"k": "jug", "value": 250, "max": 1000, "step": 100, "unit": "ml"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [250]}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": "2.5"}, {"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 2000, "parts": [300, 300, 300, "?"], "unit": "mL"}, {"k": "barmodel", "mode": "partwhole", "whole": 2000, "parts": [300, 300, 300, "?"], "unit": "mL"}),
        ({"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 2, 3, 4]}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": "4.5"}),
    ],
    "exit": [
        ({"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "l"}, "bottom": {"from": 0, "to": 4000, "step": 1000, "label": "ml"}}, {"k": "numberline", "from": 10000, "to": 20000, "step": 1000, "labels": "ends", "marks": [15000]}]),
        ({"k": "convert", "from": "m", "to": "mm", "factor": 1000, "rows": [1, 2, 3, 4]}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O", "t"], "digits": "47.5"}),
    ],
})
# ---- end best tools ----
