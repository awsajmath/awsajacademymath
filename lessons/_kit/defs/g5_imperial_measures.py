"""Grade 5 · Imperial measures (the US customary units: feet and inches, pounds and ounces, gallons and pints).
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
    calc("3.5 × 100 =", "350", "Decimals", "last term"),
    Wm(wq("Complete.", None, None) + fr("1 m = {B} cm"), "100", "1 m = ___ cm", "Convert metric units", "last month"),
]

L = dict(
    id="G5_Imperial_measures", warm_h=30, check_h=46,
    tools=["convert", "multchart", "barmodel", "grid"],
    grade="Grade 5",
    title="Imperial measures",
    ican="I can convert feet, inches, pounds, ounces, gallons and pints.",
    ccss="5.MD.A.1",
    wrm="WRM Year 6 · Autumn Block 5 · Step 5",
    prereq=[
        calc("12 × 5 =", "60", "Multiply", "check"),
        calc("16 × 3 =", "48", "Multiply", "check"),
        dict(q=wq("Circle the metric unit.", None, None) + choices(["foot", "centimeter", "pound"]), a="centimeter", slide="Which is metric: foot, centimeter or pound?"),
    ],
    intro=dict(
        vocab=[("imperial units", "feet, inches, pounds, ounces, gallons, pints"), ("ounce (oz)", "16 ounces = 1 pound (lb)"),
               ("pint", "8 pints = 1 gallon")],
        svg=facts_box(FACTS),
        rule="1 foot = 12 inches. 1 pound = 16 ounces. 1 gallon = 8 pints. 1 inch ≈ 2.5 cm. Big unit to small unit: multiply. Small unit to big unit: divide.",
        stem="There are ___ ___ in 1 ___, so ___ ___ = ___ ___.",
    ),
    ido=[
        dict(prompt="Circle all the imperial units.", wide=True, svg=None, work=choices(["gram", "pound", "ounce", "liter", "inch", "kilometer"]),
             a="pound, ounce, inch",
             notes="Metric units go in 10s, 100s and 1,000s (gram, liter, kilometer). Imperial units are pound, ounce, inch."),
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
        dict(prompt="Tiny says: “1 inch is exactly 2.5 cm.” Circle True or False. Explain why.", wide=True, svg=None,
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
    ],
    exit=[
        dict(wide=True, prompt="1 foot = 12 inches. Convert 10 feet to inches.", svg=None, work=fr("10 feet = {B} inches"), a="120"),
        dict(wide=True, prompt="1 pound = 16 ounces. Convert 240 ounces to pounds.", svg=None, work=fr("240 ounces = {B} pounds"), a="15"),
    ],
)
L["student_intro"] = "In this lesson we will learn the imperial units and convert between them."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, the 5 miles ≈ 8 km bars for box 2, a place value chart for box 3 and a meter stick for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 5 · Step 5 · Imperial measures"
L["guide_url"] = "https://drive.google.com/file/d/1st5kkkmB-s6RzkBK8sjovh-DMfExeiRb/view"
L["guide"] = guide(
    one="We learn the imperial key facts and convert with them by scaling a ratio table: “There are ___ [small units] in 1 [big unit], so ___ [big] = ___ [small].”",
    dnm="scale both columns of the table the same way: big to small, multiply; small to big, divide. 1 inch ≈ 2.5 cm is the only approximate fact; the others are exact.",
    model="A ratio table (feet | inches) scaled by × 2, × 5, × 10, and the fact box: 12 inches, 16 ounces, 8 pints, 2.5 cm.",
    avoid="Calling every conversion approximate; adding units; stones (not a US unit).",
    strands=["multiply (fluency)", "miles and kilometers (last week)", "decimals (last term)", "convert metric units (last month)"],
    checks=["12 × 5 = 60.", "16 × 3 = 48.", "A centimeter is metric."],
    gate="if students cannot scale both columns of a ratio table, stop: build the feet and inches table (× 2, × 5) before any imperial calculation.",
    vocab=[("imperial units", "feet, inches, pounds, ounces, gallons, pints"), ("ounce (oz)", "16 ounces = 1 pound"), ("pint", "8 pints = 1 gallon")],
    words=["“How many inches in 1 foot? So in 5 feet?”", "“Which fact is approximate?”", "“Is this multiplying up or dividing down?”"],
    routine="Read it, find the fact, say the scale factor, scale both, check: more small units, fewer big units.",
    route=["Name the imperial units; sort metric and imperial.", "The 4 key facts; only inch to cm is ≈.",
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
    exits=["120: scales big to small (× 10).", "15: divides small to big (÷ 16)."],
    show="Show 240 ounces. “Which fact? Do we multiply or divide? How do you know?”",
    stems="“There are ___ ___ in 1 ___, so ___ ___ = ___ ___.” “I scaled both numbers by ___.” “1 inch is approximately 2.5 cm.”",
    support="A fact box, ratio tables, a ruler in inches and cm, a measuring jug, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: imperial units, ounce, pint.",
                      point="Each imperial unit has its own number of small units, so we must pick the right fact before we scale.",
                      ell="Show a real ruler (inches), a scale (pounds) and a jug (pints). Point and say each unit; students echo.",
                      student="“There are 16 ounces in 1 pound.” Rehearse: choral, partner, on your own.",
                      tier2="Match each fact card to a real object: ruler, scale, jug.",
                      watch="Students who mix the factors 12, 16 and 8. Response: “Which unit? Find its fact.”")

attach(L, {
    "prereq": [
        N("In this problem we multiply 12 by 5.", "5 groups of 12: 10 × 5 = 50 and 2 × 5 = 10, so 60.", ["10 × 5 = 50.", "2 × 5 = 10.", "50 + 10 = 60."],
          "Frame: “12 × 5 = 60.”", "Use a multiplication chart.", "Writing 17. Response: “5 groups of 12.”", tools=[GR]),
        N("In this problem we multiply 16 by 3.", "10 × 3 = 30 and 6 × 3 = 18; 30 + 18 = 48.", ["10 × 3 = 30.", "6 × 3 = 18.", "Add: 48."],
          "Frame: “16 × 3 = 48.”", "Use base 10.", "Writing 19. Response: “3 groups of 16.”", tools=[GR]),
        N("In this problem we find a metric unit.", "Metric units are based on 10s: centimeter.", ["Read the 3 words.", "Which is metric?", "Circle centimeter."],
          "Frame: “A centimeter is a metric unit.”", "Sort word cards into metric and imperial.", "Circling foot. Response: “Which goes in 10s and 100s?”"),
    ],
    "ido": [
        N("In this problem we sort units.", "Metric units go in 10s, 100s and 1,000s; imperial units (pound, ounce, inch) do not.",
          ["Read each unit.", "Metric: gram, liter, kilometer.", "Circle pound, ounce, inch."], "Frame: “A pound is an imperial unit.”",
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
        N("In this problem we check Tiny’s idea.", "1 inch ≈ 2.5 cm is approximate; the exact value is a little more.", ["Find the fact: ≈.", "≈ means approximately.", "Circle False."],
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
          tell="“Do step 1, then step 2. Use ≈ for cm.”", reveals="Chains imperial to metric. Skip if overloaded.", tools=[CT("ft-in", [1, 5]), GR]),
    ],
    "exit": [
        N("In this problem we convert feet to inches.", "12 × 10 = 120.", ["Fact: 12.", "Multiply by 10."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 22. Note it.", reveals="Scales big to small."),
        N("In this problem we convert ounces to pounds.", "240 ÷ 16 = 15.", ["Fact: 16.", "Divide."], "Read the question aloud.",
          "Read aloud.", "Writing 3,840. Note it.", reveals="Reverses the direction."),
    ],
})
finish(L)
