"""Grade 5 · Customary measures (the US customary units: feet and inches, pounds and ounces, gallons and pints).
Sources: WRM Y6 Autumn Block 5 (Converting units) Step 5 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). The key facts 1 foot = 12 inches, 1 pound = 16 ounces, 1 gallon = 8 pints are
exact; 1 inch ≈ 2.5 cm is approximate (the only ≈ fact). Convert by scaling a ratio table: big to small, multiply;
small to big, divide (240 ounces = 15 pounds). Feet and inches to inches (5 feet 8 inches = 68 inches), then to cm.
WRM's stones are left out (not a US unit). Simplified for Grade 5 (SPED / ELL). CCSS 5.MD.A.1 as listed on the site.
Test formats practised: "circle all that apply", True / False with "Explain why", &lt; &gt; =, 2-step word problems
with a working grid. Pictures are our own: a fact box and ratio tables. Year build yb49."""
from defs._yb49 import (N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, mc, finish, ctable, facts_box)

CT = lambda pair, rows: {"k": "convert", "pair": pair, "rows": rows}
GP = lambda f, t, k, rows: {"k": "convert", "from": f, "to": t, "factor": k, "rows": rows}
GR = {"k": "grid", "cols": 12, "rows": 8}
TBL = lambda a, b, rows: ctable([a, b], rows, cw=[200, 200])
FACTS = ["1 foot = 12 inches", "1 pound = 16 ounces", "1 gallon = 8 pints", "1 inch ≈ 2.5 cm"]

WARM4 = [
    calc("12 × 4 =", "48", "Multiply", "fluency"),
    Wm(wq("5 miles ≈ 8 km. Convert 10 miles to km.", None, None) + fr("{B} km"), "16", "5 miles ≈ 8 km, so 10 miles ≈ ___ km", "Miles and kilometers", "last week"),
    calc("2,450 ÷ 5 =", "490", "Divide", "last term"),
    Wm(wq("Complete.", None, None) + fr("1 m = {B} cm"), "100", "1 m = ___ cm", "Convert metric units", "last month"),
]

L = dict(
    id="G5_Imperial_measures", warm_h=30, check_h=46,
    tools=["convert", "multchart", "barmodel", "grid"],
    grade="Grade 5",
    title="Customary measures",
    ican="I can convert feet, inches, pounds, ounces, gallons and pints.",
    ccss="5.MD.A.1",
    wrm="WRM Year 6 · Autumn Block 5 · Step 5",
    prereq=[
        calc("12 × 5 =", "60", "Multiply", "check"),
        calc("16 × 3 =", "48", "Multiply", "check"),
        dict(q=wq("Circle the metric unit.", None, None) + choices(["foot", "centimeter", "pound"]), a="centimeter", slide="Which is metric: foot, centimeter or pound?"),
    ],
    intro=dict(
        vocab=[("customary units", "feet, inches, pounds, ounces, gallons, pints"), ("ounce (oz)", "16 ounces = 1 pound (lb)"),
               ("pint", "8 pints = 1 gallon")],
        svg=facts_box(FACTS),
        rule="1 foot = 12 inches. 1 pound = 16 ounces. 1 gallon = 8 pints. 1 inch ≈ 2.5 cm. Big unit to small unit: multiply. Small unit to big unit: divide.",
        stem="There are ___ ___ in 1 ___, so ___ ___ = ___ ___.",
    ),
    ido=[
        dict(prompt="Circle all the customary units.", wide=True, svg=None, work=choices(["gram", "pound", "ounce", "liter", "inch", "kilometer"]),
             a="pound, ounce, inch",
             notes="Metric units go in 10s, 100s and 1,000s (gram, liter, kilometer). Customary units are pound, ounce, inch."),
        dict(prompt="Convert 10 feet to inches. Use the table.", svg=TBL("feet", "inches", [[1, 12], [2, 24], [10, None]]), work=fr("10 feet = {B} inches"), a="120",
             notes="1 foot = 12 inches. 10 feet is 10 times as many: 12 × 10 = 120. Do the same to both columns."),
        dict(prompt="Convert 240 ounces to pounds. Use the table.", svg=TBL("pounds", "ounces", [[1, 16], [10, 160], [5, 80], [None, 240]]),
             work=fr("240 ounces = {B} pounds"), a="15",
             notes="Small to big: divide by 16. 160 + 80 = 240, so 10 + 5 = 15 pounds."),
    ],
    wedo=[
        dict(prompt="Convert 40 pints to gallons.", svg=TBL("gallons", "pints", [[1, 8], [None, 40]]), work=fr("{B} gallons"), a="5"),
        dict(prompt="Omar is 5 feet 8 inches tall. Convert to inches.", wide=True, svg=None,
             work=fr("5 feet = {B} inches") + fr("5 feet 8 inches = {B} inches"), a="60; 68"),
        dict(prompt="Compare. Write &lt;, &gt; or =.", wide=True, svg=None, work=fr("14 pounds {B} 96 ounces"), a="&gt; (96 ounces = 6 pounds)"),
        dict(prompt="Luay says: “1 inch is exactly 2.5 cm.” Circle True or False. Explain why.", wide=True, svg=None,
             work=TF + fr("I know because ___."), a="False: 1 inch ≈ 2.5 cm (approximately)"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg=None, work=fr("1 foot = {B} inches"), a="12"),
        dict(stars=1, prompt="Complete.", svg=None, work=fr("1 pound = {B} ounces"), a="16"),
        dict(stars=1, prompt="Convert 3 gallons to pints.", svg=TBL("gallons", "pints", [[1, 8], [3, None]]), work=fr("{B} pints"), a="24"),
        dict(stars=2, prompt="Convert 48 pints to gallons.", svg=None, multistep=True, work_grid=True, work=fr("{B} gallons"), a="6"),
        dict(stars=2, prompt="Convert 20 feet to inches.", svg=None, multistep=True, work_grid=True, work=fr("{B} inches"), a="240"),
        dict(stars=2, prompt="Compare. Write &lt;, &gt; or =.", wide=True, svg=None, work=fr("26 gallons {B} 200 pints"), a="&gt; (26 gallons = 208 pints)"),
        dict(stars=3, prompt="A tank holds 16 gallons. It is one quarter full. 1. Find the gallons in the tank. 2. Convert to pints.",
             multistep=True, work=True, a="4 gallons = 32 pints"),
        dict(stars=3, prompt="Sara is 5 feet 2 inches tall. 1. Convert to inches. 2. Use 1 inch ≈ 2.5 cm. About how tall is she in cm?",
             multistep=True, work=True, a="62 inches ≈ 155 cm"),
        dict(stars=2, prompt="Convert 7 pounds to ounces.", svg=TBL("pounds", "ounces", [[1, 16], [7, None]]), work=fr("{B} ounces"), a="112"),
        dict(stars=2, prompt="Compare. Write &lt;, &gt; or =.", wide=True, svg=None, work=fr("3 feet {B} 40 inches"), a="&lt; (3 feet = 36 inches)"),
        dict(stars=3, prompt="A recipe needs 2 pounds 4 ounces of flour. How many ounces is that?", multistep=True, work=True, a="36 ounces (32 + 4)"),
    ],
    exit=[
        dict(wide=True, prompt="1 foot = 12 inches. Convert 7 feet to inches.", svg=None, work=fr("7 feet = {B} inches"), a="84"),
        dict(wide=True, prompt="1 pound = 16 ounces. Convert 160 ounces to pounds.", svg=None, work=fr("160 ounces = {B} pounds"), a="10"),
    ],
)
L["student_intro"] = "In this lesson we will learn the customary units and convert between them."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, the 5 miles ≈ 8 km bars for box 2, place value counters for box 3 and a meter stick for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 5 · Step 5 · Customary measures"
L["guide_url"] = "https://drive.google.com/file/d/1st5kkkmB-s6RzkBK8sjovh-DMfExeiRb/view"
L["guide"] = guide(
    one="We learn the customary key facts and convert with them by scaling a ratio table: “There are ___ [small units] in 1 [big unit], so ___ [big] = ___ [small].”",
    dnm="scale both columns of the table the same way: big to small, multiply; small to big, divide. 1 inch ≈ 2.5 cm is the only approximate fact; the others are exact.",
    model="A ratio table (feet | inches) scaled by × 2, × 5, × 10, and the fact box: 12 inches, 16 ounces, 8 pints, 2.5 cm.",
    avoid="Calling every conversion approximate; adding units; stones (not a US unit).",
    strands=["multiply (fluency)", "miles and kilometers (last week)", "divide (last term)", "convert metric units (last month)"],
    checks=["12 × 5 = 60.", "16 × 3 = 48.", "A centimeter is metric."],
    gate="if students cannot scale both columns of a ratio table, stop: build the feet and inches table (× 2, × 5) before any customary calculation.",
    vocab=[("customary units", "feet, inches, pounds, ounces, gallons, pints"), ("ounce (oz)", "16 ounces = 1 pound"), ("pint", "8 pints = 1 gallon")],
    words=["“How many inches in 1 foot? So in 5 feet?”", "“Which fact is approximate?”", "“Is this multiplying up or dividing down?”"],
    routine="Read it, find the fact, say the scale factor, scale both, check: more small units, fewer big units.",
    route=["Name the customary units; sort metric and customary.", "The 4 key facts; only inch to cm is ≈.",
           "Ratio table: feet to inches, scale both.", "Both directions: 240 ounces to pounds (divide by 16).",
           "Feet and inches: 5 feet 8 inches = 60 + 8 = 68 inches; then about 170 cm.", "Compare and solve problems (tank, height)."],
    ido_watch=["<b>Uses the wrong factor (12 for pounds):</b> “Which fact do you need? Point to it.”",
               "<b>Scales only one column:</b> “What did you do to the 1? Do it to the 16.”"],
    talk="Partner A says a big unit, partner B says the small units with the stem. Swap.",
    wedo_watch=["<b>Writes 5 feet 8 inches as 58 inches:</b> “Change the feet first: 5 × 12.”",
                "<b>Compares 14 and 96 as numbers:</b> “Change to the same unit first.”"],
    stuck="Keep the fact box in view. Scale from 1 (1 foot = 12 inches) by × 2, then return to the problem.",
    indep="Check every student's first ★ problem within 2 minutes. Fact box on every desk. Read each question aloud.",
    skip="Protect: the key facts and scaling both columns. Leave the 2-step tank and height problems until single conversions are secure.",
    exits=["84: scales big to small (× 7).", "10: divides small to big (÷ 16)."],
    show="Show 240 ounces. “Which fact? Do we multiply or divide? How do you know?”",
    stems="“There are ___ ___ in 1 ___, so ___ ___ = ___ ___.” “I scaled both numbers by ___.” “1 inch is approximately 2.5 cm.”",
    support="A fact box, ratio tables, a ruler in inches and cm, a measuring pitcher, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: customary units, ounce, pint.",
                      point="Each customary unit has its own number of small units, so we must pick the right fact before we scale.",
                      ell="Show a real ruler (inches), a scale (pounds) and a pitcher (pints). Point and say each unit; students echo.",
                      student="“There are 16 ounces in 1 pound.” Rehearse: choral, partner, on your own.",
                      tier2="Match each fact card to a real object: ruler, scale, pitcher.",
                      watch="Students who mix the factors 12, 16 and 8. Response: “Which unit? Find its fact.”")

attach(L, {
    "prereq": [
        N("In this problem we multiply 12 by 5.", "5 groups of 12: 10 × 5 = 50 and 2 × 5 = 10, so 60.", ["10 × 5 = 50.", "2 × 5 = 10.", "50 + 10 = 60."],
          "Frame: “12 × 5 = 60.”", "Use a multiplication chart.", "Writing 17. Response: “5 groups of 12.”", tools=[{"k": "array", "rows": 5, "cols": 12, "split": 10}]),
        N("In this problem we multiply 16 by 3.", "10 × 3 = 30 and 6 × 3 = 18; 30 + 18 = 48.", ["10 × 3 = 30.", "6 × 3 = 18.", "Add: 48."],
          "Frame: “16 × 3 = 48.”", "Use base 10.", "Writing 19. Response: “3 groups of 16.”", tools=[{"k": "array", "rows": 3, "cols": 16, "split": 10}]),
        N("In this problem we find a metric unit.", "Metric units are based on 10s: centimeter.", ["Read the 3 words.", "Which is metric?", "Circle centimeter."],
          "Frame: “A centimeter is a metric unit.”", "Sort word cards into metric and customary.", "Circling foot. Response: “Which goes in 10s and 100s?”"),
    ],
    "ido": [
        N("In this problem we sort units.", "Metric units go in 10s, 100s and 1,000s; customary units (pound, ounce, inch) do not.",
          ["Read each unit.", "Metric: gram, liter, kilometer.", "Circle pound, ounce, inch."], "Frame: “A pound is a customary unit.”",
          "Sort word cards.", "Circling liter. Response: “Liter goes with milliliter: 1,000. Metric.”", say="“Where have you seen these units?”"),
        N("In this problem we scale a table.", "10 feet is 10 times 1 foot, so 12 × 10 = 120 inches.", ["Find the fact: 1 foot = 12 inches.", "Factor: × 10.", "12 × 10 = 120."],
          "Frame: “There are 12 inches in 1 foot, so 10 feet = 120 inches.”", "Use a real ruler.", "Writing 22 (10 + 12). Response: “Multiply both.”",
          tools=[CT("ft-in", [1, 2, 10])]),
        N("In this problem we go small to big.", "Ounces to pounds: divide by 16; 160 + 80 = 240, so 10 + 5 = 15.", ["Find the fact: 16 ounces = 1 pound.", "Build 240: 160 + 80.", "Add the pounds: 15."],
          "Frame: “240 ounces = 15 pounds.”", "Use the table rows.", "Writing 3,840 (240 × 16). Response: “More small units, fewer big units: divide.”",
          tools=[CT("lb-oz", [1, 5, 10, 15])]),
    ],
    "wedo": [
        N("In this problem we convert pints to gallons.", "40 ÷ 8 = 5.", ["Fact: 8 pints = 1 gallon.", "How many 8s in 40?", "Write 5."],
          "Frame: “40 pints = 5 gallons.”", "Count in 8s.", "Writing 320. Response: “Divide: pints to gallons.”", tools=[GP("gallons", "pints", 8, [1, 5])]),
        N("In this problem we convert feet and inches.", "5 feet = 60 inches; add the 8 inches: 68.", ["5 × 12 = 60.", "Add 8.", "Write 68."],
          "Frame: “5 feet 8 inches = 68 inches.”", "Use a tape measure.", "Writing 58. Response: “Change the feet first.”", tools=[CT("ft-in", [1, 5])]),
        N("In this problem we compare pounds and ounces.", "96 ounces = 6 pounds; 14 pounds is more.", ["96 ÷ 16 = 6.", "Compare 14 and 6.", "Write &gt;."],
          "Frame: “14 pounds is more than 96 ounces.”", "Use the table.", "Writing &lt; (14 &lt; 96). Response: “Change to the same unit first.”",
          tools=[CT("lb-oz", [1, 6, 14])]),
        N("In this problem we check Luay’s idea.", "1 inch ≈ 2.5 cm is approximate; the exact value is a little more.", ["Find the fact: ≈.", "≈ means approximately.", "Circle False."],
          "Frame: “1 inch is approximately 2.5 cm.”", "Measure 1 inch on a ruler with cm.", "Circling True. Response: “Look at the sign: ≈.”"),
    ],
    "youdo": [
        N("In this problem we write a fact.", "1 foot = 12 inches.", ["Say the fact.", "Write 12."], "Frame: “1 foot = 12 inches.”", "Use a ruler.",
          "Writing 10. Response: “Look at the ruler.”", tell="“Use the fact box.”"),
        N("In this problem we write a fact.", "1 pound = 16 ounces.", ["Say the fact.", "Write 16."], "Frame: “1 pound = 16 ounces.”", "Use the fact box.",
          "Writing 12. Response: “Which fact is for pounds?”", tell="“Use the fact box.”"),
        N("In this problem we convert gallons to pints.", "3 × 8 = 24.", ["Fact: 1 gallon = 8 pints.", "Multiply by 3."], "Frame: “3 gallons = 24 pints.”",
          "Count in 8s.", "Writing 11. Response: “Multiply both.”", tell="“Big to small: multiply.”", tools=[GP("gallons", "pints", 8, [1, 3])]),
        N("In this problem we convert pints to gallons.", "48 ÷ 8 = 6.", ["How many 8s in 48?", "Write 6."], "Frame: “48 pints = 6 gallons.”",
          "Count in 8s.", "Writing 384. Response: “Small to big: divide.”", tell="“Small to big: divide.”", tools=[GP("gallons", "pints", 8, [1, 6])]),
        N("In this problem we convert feet to inches.", "20 × 12 = 240.", ["Fact: 12 inches.", "Multiply by 20."], "Frame: “20 feet = 240 inches.”",
          "Use 2 × 12 = 24, then × 10.", "Writing 32. Response: “Multiply, do not add.”", tell="“Big to small: multiply.”", tools=[CT("ft-in", [1, 2, 20])]),
        N("In this problem we compare gallons and pints.", "26 gallons = 208 pints; 208 is more than 200.", ["26 × 8 = 208.", "Compare 208 and 200.", "Write &gt;."],
          "Frame: “26 gallons is more than 200 pints.”", "Use the table.", "Writing &lt; (26 &lt; 200). Response: “Change to the same unit first.”",
          tell="“Make the units the same first.”", tools=[GP("gallons", "pints", 8, [1, 25, 26])]),
        N("In this problem we do 2 steps.", "One quarter of 16 is 4 gallons; 4 × 8 = 32 pints.", ["16 ÷ 4 = 4 gallons.", "4 × 8 = 32 pints."],
          "Frame: “The tank has 32 pints.”", "Draw a bar of 16 split into 4.", "Converting 16 gallons (128). Response: “Find the quarter first.”",
          tell="“Do step 1, then step 2.”", reveals="Fraction then conversion. Skip if overloaded.", tools=[GP("gallons", "pints", 8, [1, 4]), GR]),
        N("In this problem we do 2 steps.", "5 × 12 + 2 = 62 inches; 62 × 2.5 = 155 cm (approximately).", ["5 × 12 = 60; + 2 = 62.", "62 × 2.5 ≈ 155."],
          "Frame: “Sara is about 155 cm tall.”", "Use 62 × 2 = 124 and 62 × 0.5 = 31.", "Writing 52 × 2.5. Response: “Change the feet to inches first.”",
          tell="“Do step 1, then step 2. Use ≈ for cm.”", reveals="Chains customary to metric. Skip if overloaded.", tools=[CT("ft-in", [1, 5]), GR]),
        N("In this problem we convert pounds to ounces.", "7 pounds is 7 times 1 pound: 16 × 7 = 112.", ["Fact: 1 pound = 16 ounces.", "Factor: × 7.", "16 × 7 = 112."],
          "Frame: “7 pounds = 112 ounces.”", "16 × 7 as 10 × 7 + 6 × 7.", "Writing 23 (16 + 7). Response: “Multiply both.”", tell="“Big to small: multiply.”",
          tools=[CT("lb-oz", [1, 7])]),
        N("In this problem we compare feet and inches.", "3 feet = 36 inches; 36 is less than 40.", ["3 × 12 = 36.", "Compare 36 and 40.", "Write &lt;."],
          "Frame: “3 feet is less than 40 inches.”", "Lay 3 rulers end to end.", "Writing &gt; (3 is small but feet are big). Response: “Change to inches first.”",
          tell="“Make the units the same first.”", tools=[CT("ft-in", [1, 3])]),
        N("In this problem we convert pounds and ounces.", "2 pounds = 32 ounces; add the 4 ounces: 36.", ["2 × 16 = 32.", "32 + 4 = 36."],
          "Frame: “2 pounds 4 ounces = 36 ounces.”", "Bar model: 16, 16 and 4.", "Writing 24 (2 pounds as 20). Response: “Change the pounds first: 2 × 16.”",
          tell="“Change the pounds, then add the ounces.”", reveals="Mixed units to one unit. Skip if overloaded.", tools=[CT("lb-oz", [1, 2]), GR]),
    ],
    "exit": [
        N("In this problem we convert feet to inches.", "12 × 7 = 84.", ["Fact: 12.", "Multiply by 7."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 19 (12 + 7). Note it.", reveals="Scales big to small.", tools=[CT("ft-in", [1, 7])]),
        N("In this problem we convert ounces to pounds.", "160 ÷ 16 = 10.", ["Fact: 16.", "Divide."], "Read the question aloud.",
          "Read aloud.", "Writing 2,560 (160 × 16). Note it.", reveals="Reverses the direction.", tools=[CT("lb-oz", [1, 10])]),
    ],
})
finish(L)

L["youdo"] = [L["youdo"][i] for i in (0, 1, 2, 3, 4, 5, 8, 9, 6, 7, 10)]   # ★★ before ★★★

# ---------- 26 Nov: Visual / concrete support card on every problem + warm-up guides (QA qw6 part 4)
from lessons import _gd as _gd26
def _S(c, v, s, t, i=None):
    return dict(concrete=c, visual=v, say=s, tools=t, **({"ideas": i} if i else {}))
BM = lambda g, e, u: {"k": "barmodel", "mode": "equal", "groups": g, "each": e, "total": g * e, "unit": u}
def _UP(n, big, k, small, obj, tools):
    return _S([f"{obj}", f"Count on in {k}s, {n} times: {n * k:,} {small}."],
              [f"Draw a bar of {n} parts. Write {k} in each part.", f"{n} × {k} = {n * k:,} {small}."],
              f"“Each {big} is {k} {small}, so {n} {big}s is {n} groups of {k}.”", tools)
def _DN(n, k, big, small, obj, tools):
    return _S([f"{obj}", f"Make groups of {k} from {n} counters. Count the groups: {n // k}."],
              [f"Draw a bar of {n} split into parts of {k}.", f"Count the parts: {n // k} {big}."],
              f"“How many {k}s are in {n}? That is how many {big}.”", tools)
RUL = "Lay 12-inch rulers end to end (1 ruler = 1 foot)."
JUG = "Use a 1-pint cup and a gallon jug (8 cups fill it)."
BAG = "Use 16 cubes in a bag as 1 pound (each cube is 1 ounce)."
_SUP = {
    "prereq": [
        _S(["Make 5 rows of 12 counters.", "Split each row after 10: 50 and 10.", "60."], ["Draw a 5 by 12 array split at 10."], "“5 groups of 12.”", [{"k": "array", "rows": 5, "cols": 12, "split": 10}]),
        _S(["Make 3 groups of 16 with base-10: 3 tens and 3 groups of 6 ones.", "30 + 18 = 48."], ["Draw 3 bars of 16."], "“3 groups of 16.”", [BM(3, 16, "")]),
        _S(["Show a meter stick (cm) and a foot ruler.", "The meter stick goes in 10s and 100s: metric."], ["Sort word cards: metric / customary."], "“Centimeters are metric.”", [{"k": "ruler", "unit": "cm", "length": 30}]),
    ],
    "ido": [
        _S(["Show real things: a scale in pounds, a ruler in inches, a liter bottle, a gram weight.", "Sort them into metric and customary."], ["Draw a 2-column table: metric, customary.", "Write each unit in its column."],
           "“Customary units: pound, ounce, inch.”", [{"k": "ruler", "unit": "in", "length": 12}]),
        _UP(10, "foot", 12, "inches", RUL, [CT("ft-in", [1, 2, 10]), BM(10, 12, "inches")]),
        _DN(240, 16, "pounds", "ounces", BAG, [CT("lb-oz", [1, 5, 10, 15]), {"k": "barmodel", "mode": "group", "total": 240, "each": 16, "groups": 15}]),
    ],
    "wedo": [
        _DN(40, 8, "gallons", "pints", JUG, [GP("gallons", "pints", 8, [1, 5]), {"k": "barmodel", "mode": "group", "total": 40, "each": 8, "groups": 5}]),
        _S([RUL, "5 rulers: count on in 12s: 60. Add 8 more inches: 68."], ["Bar: 5 parts of 12 and a part of 8.", "60 + 8 = 68."], "“Change the feet first, then add the inches.”",
           [CT("ft-in", [1, 5]), {"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 8}]),
        _S([BAG, "96 cubes make 6 bags: 6 pounds. 14 pounds is more."], ["Bar: 96 split into 16s: 6 parts.", "Compare 14 and 6."], "“Same unit first, then compare.”",
           [CT("lb-oz", [1, 6, 14])]),
        _S(["Hold a ruler with inches and cm.", "Look at 1 inch: it is a little more than 2.5 cm."], ["Draw 1 inch next to 2.5 cm. They are almost the same."], "“≈ means about, not exactly.”",
           [{"k": "ruler", "unit": "cm", "length": 10, "mm": True, "start": 0, "end": 2.5}]),
    ],
    "youdo": [
        _S([RUL, "Count the inch marks on 1 ruler: 12."], ["Draw a ruler with 12 parts."], "“1 foot is 12 inches.”", [{"k": "ruler", "unit": "in", "length": 12}]),
        _S([BAG, "Count the cubes in the bag: 16."], ["Draw a bar of 16 small parts."], "“1 pound is 16 ounces.”", [CT("lb-oz", [1])]),
        _UP(3, "gallon", 8, "pints", JUG, [GP("gallons", "pints", 8, [1, 3]), BM(3, 8, "pints")]),
        _DN(48, 8, "gallons", "pints", JUG, [GP("gallons", "pints", 8, [1, 6]), {"k": "barmodel", "mode": "group", "total": 48, "each": 8, "groups": 6}]),
        _UP(20, "foot", 12, "inches", RUL, [CT("ft-in", [1, 2, 20]), BM(20, 12, "inches")]),
        _S([JUG, "26 gallons: count on in 8s or 25 × 8 = 200, + 8 = 208.", "208 pints is more than 200."], ["Bar: 26 parts of 8 = 208.", "Compare 208 and 200."], "“Same unit first.”",
           [GP("gallons", "pints", 8, [1, 25, 26])]),
        _UP(7, "pound", 16, "ounces", BAG, [CT("lb-oz", [1, 7]), BM(7, 16, "ounces")]),
        _S([RUL, "3 rulers = 36 inches. Lay 40 inch marks beside: 40 is longer."], ["Number line: 36 and 40."], "“Change feet to inches, then compare.”",
           [CT("ft-in", [1, 3]), {"k": "numberline", "from": 30, "to": 42, "step": 1, "marks": [36, 40]}]),
        _S(["Draw a tank as a bar of 16 gallons. Fold it in 4: 4 gallons.", JUG + " 4 gallons: 32 pints."], ["Bar of 16 in 4 parts.", "Then a bar of 4 parts of 8 = 32."],
           "“First the quarter, then the pints.”", [{"k": "barmodel", "mode": "share", "total": 16, "groups": 4, "each": 4}, GP("gallons", "pints", 8, [1, 4])]),
        _S([RUL, "5 rulers and 2 more inches: 62 inches.", "Each inch is about 2.5 cm: 62 × 2 = 124, 62 × 0.5 = 31, 155."], ["Bar: 5 parts of 12 and 2: 62.", "Then 62 × 2.5 ≈ 155."],
           "“Inches first, then about cm.”", [CT("ft-in", [1, 5]), {"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 2.5}]),
        _S([BAG, "2 bags = 32 cubes. Add 4 more: 36."], ["Bar: 16, 16 and 4.", "32 + 4 = 36."], "“Change the pounds, then add the ounces.”", [CT("lb-oz", [1, 2]), BM(2, 16, "ounces")]),
    ],
    "exit": [
        _UP(7, "foot", 12, "inches", RUL, [CT("ft-in", [1, 7])]),
        _DN(160, 16, "pounds", "ounces", BAG, [CT("lb-oz", [1, 10])]),
    ],
}
for _k, _rows in _SUP.items():
    assert len(_rows) == len(L[_k]), (_k, len(_rows), len(L[_k]))
    for _p, _s in zip(L[_k], _rows):
        _p["guide"] = _p["guide"] + _gd26(support=_s)
L["warm4_guides"] = [
    _gd26(intro="In this box we multiply 12 by 4.", steps=["10 × 4 = 40.", "2 × 4 = 8.", "40 + 8 = 48."], point="12 fours is 10 fours and 2 fours.",
          ell="Frame: “12 times 4 is ___.”", tier2="Multiplication chart.", watch="Writing 16 (12 + 4). Response: “4 groups of 12.”",
          tools=[{"k": "array", "rows": 4, "cols": 12, "split": 10}],
          support=_S(["Make 4 rows of 12 counters.", "Split after 10: 40 and 8."], ["Draw a 4 by 12 array split at 10."], "“4 groups of 12.”", [{"k": "array", "rows": 4, "cols": 12, "split": 10}])),
    _gd26(intro="In this box we change 10 miles to km.", steps=["5 miles ≈ 8 km.", "10 miles is 2 times 5 miles.", "8 × 2 = 16 km."],
          point="We scale both numbers by the same factor: × 2.", ell="Frame: “10 miles is about ___ km.”", tier2="Ratio table: 5 | 8, 10 | ?.",
          watch="Writing 13 (added 5). Response: “10 is 2 times 5. Do the same to 8.”", tools=[{"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 10]}],
          support=_S(["Lay 2 strips of 5 miles; under each lay a strip of 8 km.", "Count: 16 km."], ["Double number line: 0, 5, 10 miles; 0, 8, 16 km."], "“Double both.”",
                     [{"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 10]}])),
    _gd26(intro="In this box we divide 2,450 by 5.", steps=["Share 24 hundreds into 5: 4 each, 4 left.", "Exchange: 45 tens ÷ 5 = 9.", "0 ones: 490."],
          point="We share each place equally and exchange what is left into the next place.", ell="Frame: “2,450 divided by 5 is ___.”", tier2="Place value counters in 5 groups.",
          watch="Writing 49 (lost the 0). Response: “Check: 490 × 5 = 2,450.”", tools=[{"k": "column", "op": "÷", "a": 2450, "b": 5}],
          support=_S(["Make 2,450 with place value counters.", "Share into 5 groups. Exchange what is left.", "Each group: 490."], ["Bar of 2,450 in 5 equal parts. Write 490 in each."],
                     "“Share each place equally.”", [{"k": "barmodel", "mode": "share", "total": 2450, "groups": 5, "each": 490}])),
    _gd26(intro="In this box we write how many cm are in 1 m.", steps=["A meter stick has 100 cm.", "1 m = 100 cm."], point="Metric units go in 10s, 100s and 1,000s: 100 cm make 1 meter.",
          ell="Frame: “1 meter is ___ cm.”", tier2="Show a meter stick.", watch="Writing 10 or 1,000. Response: “Count the 10s on the meter stick.”",
          tools=[{"k": "convert", "pair": "m-cm", "rows": [1, 2]}],
          support=_S(["Lay 10 rulers of 10 cm along a meter stick.", "10 × 10 = 100 cm."], ["Draw a meter bar split into 10 parts of 10 cm."], "“100 cm make 1 meter.”",
                     [{"k": "convert", "pair": "m-cm", "rows": [1]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):
    _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# doublenumberline convert ratiotable barmodel ruler (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "array", "rows": 4, "cols": 12, "split": 10}, {"k": "multchart", "col": 12, "hit": [4, 12]}, {"k": "areamodel", "a": 12, "b": 4, "split": "place"}],
        [{"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 10]}, {"k": "doublenumberline", "top": {"from": 0, "to": 10, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 16, "step": 8, "label": "km"}, "pairs": [[5, 8], [10, 16]]}, {"k": "ratiotable", "rows": ["miles", "km"], "pairs": [[5, 8], [10, 16]], "moves": True}],
        [{"k": "column", "op": "÷", "a": 2450, "b": 5}, {"k": "barmodel", "mode": "share", "total": 2450, "groups": 5, "each": 490}, {"k": "pvchart", "digits": "2450", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200]]}, {"k": "ratiotable", "rows": ["m", "cm"], "pairs": [[1, 100], [2, 200]], "moves": True}],
    ],
    "prereq": [
        [{"k": "array", "rows": 5, "cols": 12, "split": 10}, {"k": "multchart", "col": 12, "hit": [5, 12]}, {"k": "areamodel", "a": 12, "b": 5, "split": "place"}],
        [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 16, "total": 48, "unit": ""}, {"k": "array", "rows": 3, "cols": 16, "split": 10}, {"k": "barbuilder", "story": "16 × 3 =", "target": {"mode": "equal", "groups": 3, "each": 16, "total": 48, "unit": "", "k": "barmodel"}}],
        [{"k": "convert", "pair": "lb-oz", "rows": [1, 2, 3, 4]}, {"k": "ruler", "unit": "cm", "length": 30}],
    ],
    "ido": [
        [{"k": "convert", "pair": "km-m", "rows": [1, 2, 3, 4]}, {"k": "ruler", "unit": "in", "length": 12}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 10, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 120, "step": 12, "label": "in"}, "pairs": [[1, 12], [2, 24], [10, 120]]}, {"k": "convert", "pair": "ft-in", "rows": [1, 2, 10]}, {"k": "ratiotable", "rows": ["ft", "in"], "pairs": [[1, 12], [2, 24], [10, 120]], "moves": True}],
        [{"k": "convert", "pair": "lb-oz", "rows": [1, 5, 10, 15]}, {"k": "ratiotable", "rows": ["lb", "oz"], "pairs": [[1, 16], [5, 80], [10, 160], [15, 240]], "moves": True}, {"k": "barmodel", "mode": "group", "total": 240, "each": 16, "groups": 15}],
    ],
    "wedo": [
        [{"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "gallons"}, "bottom": {"from": 0, "to": 40, "step": 8, "label": "pints"}, "pairs": [[1, 8], [5, 40]]}, {"k": "convert", "from": "gallons", "to": "pints", "factor": 8, "rows": [1, 5]}, {"k": "ratiotable", "rows": ["gallons", "pints"], "pairs": [[1, 8], [5, 40]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 60, "step": 12, "label": "in"}, "pairs": [[1, 12], [5, 60]]}, {"k": "convert", "pair": "ft-in", "rows": [1, 5]}, {"k": "ratiotable", "rows": ["ft", "in"], "pairs": [[1, 12], [5, 60]], "moves": True}],
        [{"k": "convert", "pair": "lb-oz", "rows": [1, 6, 14]}, {"k": "ratiotable", "rows": ["lb", "oz"], "pairs": [[1, 16], [6, 96], [14, 224]], "moves": True}],
        [{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3, 4]}, {"k": "ruler", "unit": "cm", "length": 10, "mm": True, "start": 0, "end": 2.5}],
    ],
    "youdo": [
        [{"k": "convert", "pair": "ft-in", "rows": [1, 2, 3, 4]}, {"k": "ruler", "unit": "in", "length": 12}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "lb"}, "bottom": {"from": 0, "to": 16, "step": 16, "label": "oz"}, "pairs": [[1, 16]]}, {"k": "convert", "pair": "lb-oz", "rows": [1]}, {"k": "ratiotable", "rows": ["lb", "oz"], "pairs": [[1, 16]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "gallons"}, "bottom": {"from": 0, "to": 24, "step": 8, "label": "pints"}, "pairs": [[1, 8], [3, 24]]}, {"k": "convert", "from": "gallons", "to": "pints", "factor": 8, "rows": [1, 3]}, {"k": "ratiotable", "rows": ["gallons", "pints"], "pairs": [[1, 8], [3, 24]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "gallons"}, "bottom": {"from": 0, "to": 48, "step": 8, "label": "pints"}, "pairs": [[1, 8], [6, 48]]}, {"k": "convert", "from": "gallons", "to": "pints", "factor": 8, "rows": [1, 6]}, {"k": "ratiotable", "rows": ["gallons", "pints"], "pairs": [[1, 8], [6, 48]], "moves": True}],
        [{"k": "convert", "pair": "ft-in", "rows": [1, 2, 20]}, {"k": "ratiotable", "rows": ["ft", "in"], "pairs": [[1, 12], [2, 24], [20, 240]], "moves": True}, {"k": "barmodel", "mode": "equal", "groups": 20, "each": 12, "total": 240, "unit": "inches"}],
        [{"k": "convert", "from": "gallons", "to": "pints", "factor": 8, "rows": [1, 25, 26]}, {"k": "ratiotable", "rows": ["gallons", "pints"], "pairs": [[1, 8], [25, 200], [26, 208]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "lb"}, "bottom": {"from": 0, "to": 112, "step": 16, "label": "oz"}, "pairs": [[1, 16], [7, 112]]}, {"k": "convert", "pair": "lb-oz", "rows": [1, 7]}, {"k": "ratiotable", "rows": ["lb", "oz"], "pairs": [[1, 16], [7, 112]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 36, "step": 12, "label": "in"}, "pairs": [[1, 12], [3, 36]]}, {"k": "convert", "pair": "ft-in", "rows": [1, 3]}, {"k": "ratiotable", "rows": ["ft", "in"], "pairs": [[1, 12], [3, 36]], "moves": True}],
        [{"k": "barbuilder", "story": "A tank holds 16 gallons. It is one quarter full. 1. Find the gallons in the tank. 2. Convert to pints.", "target": {"mode": "share", "total": 16, "groups": 4, "each": 4, "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": 16, "groups": 4, "each": 4}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "gallons"}, "bottom": {"from": 0, "to": 32, "step": 8, "label": "pints"}, "pairs": [[1, 8], [4, 32]]}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 60, "step": 12, "label": "in"}, "pairs": [[1, 12], [5, 60]]}, {"k": "convert", "pair": "ft-in", "rows": [1, 5]}, {"k": "ratiotable", "rows": ["ft", "in"], "pairs": [[1, 12], [5, 60]], "moves": True}],
        [{"k": "barbuilder", "story": "A recipe needs 2 pounds 4 ounces of flour. How many ounces is that?", "target": {"mode": "equal", "groups": 2, "each": 16, "total": 32, "unit": "ounces", "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 16, "total": 32, "unit": "ounces"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "lb"}, "bottom": {"from": 0, "to": 32, "step": 16, "label": "oz"}, "pairs": [[1, 16], [2, 32]]}],
    ],
    "exit": [
        [{"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 84, "step": 12, "label": "in"}, "pairs": [[1, 12], [7, 84]]}, {"k": "convert", "pair": "ft-in", "rows": [1, 7]}, {"k": "ratiotable", "rows": ["ft", "in"], "pairs": [[1, 12], [7, 84]], "moves": True}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 10, "step": 1, "label": "lb"}, "bottom": {"from": 0, "to": 160, "step": 16, "label": "oz"}, "pairs": [[1, 16], [10, 160]]}, {"k": "convert", "pair": "lb-oz", "rows": [1, 10]}, {"k": "ratiotable", "rows": ["lb", "oz"], "pairs": [[1, 16], [10, 160]], "moves": True}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 48, "rows": 12}, {"k": "array", "rows": 4, "cols": 12, "split": 10}),
        ({"k": "convert", "from": "miles", "to": "km", "factor": 1.6, "rows": [5, 10]}, {"k": "doublenumberline", "top": {"from": 0, "to": 10, "step": 5, "label": "miles"}, "bottom": {"from": 0, "to": 16, "step": 8, "label": "km"}, "pairs": [[5, 8], [10, 16]]}),
        ({"k": "pvchart", "digits": "2450", "cols": ["Th", "H", "T", "O"]}, {"k": "barmodel", "mode": "share", "total": 2450, "groups": 5, "each": 490}),
        ({"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}),
    ],
    "prereq": [
        ({"k": "counters", "n": 60, "rows": 12}, {"k": "array", "rows": 5, "cols": 12, "split": 10}),
        ({"k": "pvchart", "digits": "16", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 16, "total": 48, "unit": ""}),
        ({"k": "ruler", "unit": "cm", "length": 30}, {"k": "convert", "pair": "lb-oz", "rows": [1, 2, 3, 4]}),
    ],
    "ido": [
        ({"k": "ruler", "unit": "in", "length": 12}, {"k": "convert", "pair": "km-m", "rows": [1, 2, 3, 4]}),
        ({"k": "convert", "pair": "ft-in", "rows": [1, 2, 10]}, {"k": "barmodel", "mode": "equal", "groups": 10, "each": 12, "total": 120, "unit": "inches"}),
        ({"k": "barmodel", "mode": "group", "total": 240, "each": 16, "groups": 15}, {"k": "convert", "pair": "lb-oz", "rows": [1, 5, 10, 15]}),
    ],
    "wedo": [
        ({"k": "equalgroups", "groups": 5, "each": 8, "total": 40}, {"k": "barmodel", "mode": "group", "total": 40, "each": 8, "groups": 5}),
        ({"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 8}, {"k": "convert", "pair": "ft-in", "rows": [1, 5]}),
        ({"k": "convert", "pair": "lb-oz", "rows": [1, 6, 14]}, {"k": "ratiotable", "rows": ["lb", "oz"], "pairs": [[1, 16], [6, 96], [14, 224]], "moves": True}),
        ({"k": "ruler", "unit": "cm", "length": 10, "mm": True, "start": 0, "end": 2.5}, {"k": "convert", "pair": "m-cm", "rows": [1, 2, 3, 4]}),
    ],
    "youdo": [
        ({"k": "ruler", "unit": "in", "length": 12}, {"k": "convert", "pair": "ft-in", "rows": [1, 2, 3, 4]}),
        ({"k": "convert", "pair": "lb-oz", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "lb"}, "bottom": {"from": 0, "to": 16, "step": 16, "label": "oz"}, "pairs": [[1, 16]]}),
        ({"k": "equalgroups", "groups": 3, "each": 8, "total": 24}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 8, "total": 24, "unit": "pints"}),
        ({"k": "equalgroups", "groups": 6, "each": 8, "total": 48}, {"k": "barmodel", "mode": "group", "total": 48, "each": 8, "groups": 6}),
        ({"k": "convert", "pair": "ft-in", "rows": [1, 2, 20]}, {"k": "barmodel", "mode": "equal", "groups": 20, "each": 12, "total": 240, "unit": "inches"}),
        ({"k": "convert", "from": "gallons", "to": "pints", "factor": 8, "rows": [1, 25, 26]}, {"k": "ratiotable", "rows": ["gallons", "pints"], "pairs": [[1, 8], [25, 200], [26, 208]], "moves": True}),
        ({"k": "convert", "pair": "lb-oz", "rows": [1, 7]}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": 16, "total": 112, "unit": "ounces"}),
        ({"k": "convert", "pair": "ft-in", "rows": [1, 3]}, {"k": "numberline", "from": 30, "to": 42, "step": 1, "marks": [36, 40]}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 16, "groups": 4, "each": 4}),
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 2.5}, {"k": "convert", "pair": "ft-in", "rows": [1, 5]}),
        ({"k": "equalgroups", "groups": 2, "each": 16, "total": 32}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 16, "total": 32, "unit": "ounces"}),
    ],
    "exit": [
        ({"k": "convert", "pair": "ft-in", "rows": [1, 7]}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 84, "step": 12, "label": "in"}, "pairs": [[1, 12], [7, 84]]}),
        ({"k": "convert", "pair": "lb-oz", "rows": [1, 10]}, {"k": "doublenumberline", "top": {"from": 0, "to": 10, "step": 1, "label": "lb"}, "bottom": {"from": 0, "to": 160, "step": 16, "label": "oz"}, "pairs": [[1, 16], [10, 160]]}),
    ],
})
