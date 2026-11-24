"""Grade 2 · Add and subtract mass (site G3 W22).
Sources: WRM Y3 Spring Block 4 (Mass and capacity) Step 6 teaching slides, worksheet, answers, true or false, TA
pre-teach and its Guide D teaching guide (Curriculum Hub). Core idea: add or subtract the kilograms and the grams
apart, then put them together; total = add, difference = count on or subtract; 1,000 g = 1 kg.
Pictures redrawn: kitchen dials (defs/_cc_b3.dial), objects with yellow mass labels, bar models.
CCSS test formats added: the 3.MD.A.2 test item (a one-step gram word problem, 164 g − 96 g, in columns),
4-option multiple choice, true or false with "Explain why", a multi-step problem with its own grid. Year build yb50."""
from lessons import lines
from defs._yb19 import gd, N, attach, finish_warm, guide, big, fr, wq, Wm, calc, TF, choices, col_sum, col
from defs._cc_b3 import dial, row, lab, bar
from defs._yb50_time import tagged

KG = fr("{B} kg {B} g")
G = fr("{B} g")

WARM4 = [
    calc("400 + 300 =", "700", "Addition", "fluency"),
    Wm(wq("Read the mass.", dial(600, r=110, label_every=100)) + big("{B} g"), "600 g", "Read the mass. The pointer is on 600 g.", "Mass", "last week"),
    Wm(big("1 hour =") + big("{B} minutes"), "60", "1 hour = ___ minutes", "Time", "last month"),
    calc("8 × 3 =", "24", "Multiplication", "last term"),
]

L = dict(
    id="G2_Add_and_subtract_mass", warm_h=30, check_h=46,
    tools=["scale", "barmodel", "numberline", "column", "convert"],
    grade="Grade 2",
    title="Add and subtract mass",
    ican="I can add and subtract masses in kilograms and grams.",
    ccss="3.MD.A.2",
    wrm="WRM Year 3 · Spring Block 4 · Step 6",
    prereq=[
        dict(q=big("100 + 900 =") + big("{B}"), a="1,000", slide="100 + 900 = ___", calc=False),
        dict(q="Find the difference between 400 and 700." + big("{B}"), a="300", slide="Find the difference between 400 and 700."),
        dict(q=big("1 kg =") + big("{B} g"), a="1,000 g", slide="1 kg = ___ g"),
    ],
    intro=dict(
        vocab=[("mass", "how heavy something is"), ("total", "all together: add"), ("difference", "how much more one is")],
        svg=bar([(1100, "1 kg 100 g"), (2700, "2 kg 700 g")], whole="3 kg 800 g", w=480),
        rule="Add the kilograms: 1 kg + 2 kg = 3 kg. Add the grams: 100 g + 700 g = 800 g. The total mass is 3 kg 800 g.",
        stem="___ kg + ___ kg = ___ kg. ___ g + ___ g = ___ g. The total mass is ___ kg ___ g.",
    ),
    ido=[
        dict(prompt="Find the total mass.", svg=tagged([("book", "1 kg 100 g"), ("bag", "2 kg 700 g")], s=100, fs=26), work=KG, a="3 kg 800 g",
             notes="Kilograms: 1 + 2 = 3. Grams: 100 + 700 = 800. Together: 3 kg 800 g."),
        dict(wide=True, prompt="Find the difference in mass.", svg=row(lab(dial(700, r=110, label_every=100), "crayons"), lab(dial(400, r=110, label_every=100), "chocolates"), gap=30), work=G, a="300 g",
             notes="Read both: 700 g and 400 g. Count on from 400: 500, 600, 700. 3 jumps of 100: 300 g."),
        dict(wide=True, prompt="The glass is 200 g. The glass and juice are 500 g. Find the mass of the juice.",
             svg=row(lab(dial(200, r=110, label_every=100), "glass"), lab(dial(500, r=110, label_every=100), "glass and juice"), gap=30), work=G, a="300 g",
             notes="The whole is 500 g. One part is the glass, 200 g. The juice is the other part: 500 − 200 = 300 g."),
    ],
    wedo=[
        dict(prompt="Find the total mass.", svg=tagged([("can", "450 g"), ("book", "300 g")], s=100, fs=26), work=G, a="750 g",
             notes="Both in grams. 450 + 300: 4 hundreds + 3 hundreds = 7 hundreds, and 50. 750 g."),
        dict(prompt="A melon is 2 kg 900 g. A bag is 1 kg 300 g. Find the difference.", work=KG, a="1 kg 600 g",
             notes="Kilograms: 2 − 1 = 1. Grams: 900 − 300 = 600. The difference is 1 kg 600 g."),
        dict(prompt="A box is 1 kg 700 g. A bag is 4 kg 300 g. Tommy says the total is 5 kg 1,000 g. Rosie says 6 kg. Who is correct? Explain why.",
             work=choices(["Tommy", "Rosie", "both"]) + fr("because") + lines(1), a="Both. 1,000 g = 1 kg, so 5 kg 1,000 g = 6 kg.",
             notes="Kilograms: 1 + 4 = 5. Grams: 700 + 300 = 1,000 g. 1,000 g is 1 kg, so 5 kg + 1 kg = 6 kg. Both are correct."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the total mass.", work=big("300 g + 500 g =") + big("{B} g"), a="800 g", calc=False),
        dict(stars=1, prompt="Find the total mass.", svg=tagged([("rice", "4 kg"), ("bag", "2 kg"), ("bag", "1 kg")], s=84, fs=26, gap=26), work=fr("{B} kg"), a="7 kg"),
        dict(stars=1, prompt="Noor has 164 g of dates. She eats 96 g. How many grams are left? Subtract in columns.", work=col_sum(164, 96, "-"), a="68 g", multistep=False),
        dict(stars=2, prompt="Complete.", work=big("1 kg 250 g +") + big("5 kg 300 g =") + KG, a="6 kg 550 g"),
        dict(stars=2, prompt="Complete.", work=big("15 kg 960 g −") + big("11 kg 260 g =") + KG, a="4 kg 700 g"),
        dict(stars=2, prompt="Flour is 3 kg 200 g. Sugar is 1 kg 600 g. Circle the total mass.",
             work=choices(["2 kg 400 g", "4 kg 200 g", "4 kg 800 g", "5 kg 800 g"]), a="4 kg 800 g"),
        dict(stars=3, prompt="Huda carries a box of apples, 2 kg 400 g, and a box of dates, 1 kg 300 g. She takes out 500 g of apples. What mass does she carry now?",
             work=KG, a="3 kg 200 g", multistep=True),
        dict(stars=3, prompt="True or false? 1 kg − 400 g = 600 g. Explain why.", work=TF + fr("because") + lines(1),
             a="True. 1 kg = 1,000 g. 1,000 − 400 = 600."),
    ],
    exit=[
        dict(wide=True, prompt="A book is 2 kg 300 g. A bag is 1 kg 500 g. Find the total mass.", work=KG, a="3 kg 800 g"),
        dict(wide=True, prompt="Find the difference between 200 g and 500 g.", work=G, a="300 g"),
    ],
)
L["student_intro"] = "In this lesson we will add and subtract masses. We work with the kilograms and the grams apart."
finish_warm(L, WARM4, "Use hundreds flats for 400 + 300; trace the dial from 0; use a clock with gears; count in 3s.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 4 · Step 6 · Add and subtract mass"
L["guide_url"] = "https://drive.google.com/file/d/1EhrwXnqp2dKr9z8LL2E6i50qvZWsoAP0/view"
L["guide"] = guide(
    one="We add or subtract mass by working with the kilograms and the grams apart, then putting them together: “___ g add ___ g is equal to ___ g.” “The difference between ___ and ___ is ___.”",
    dnm="kilograms with kilograms, grams with grams. 1,000 g = 1 kg: swap it. Total = add; difference = count on or subtract.",
    model="A bar model (part and whole) for the total and the difference; a number line to count on for a difference; real scales and objects.",
    avoid="Adding kg to g (1 kg + 700 g written 701). Subtracting to find a total. Regrouping over 1,000 g with long column work (keep it in parts).",
    strands=["addition (fluency)", "mass (last week)", "time (last month)", "multiplication (last term)"],
    checks=["100 + 900 = 1,000.", "The difference between 400 and 700 is 300.", "1 kg = 1,000 g."],
    gate="if 1 kg = 1,000 g or adding hundreds is shaky, run the TA pre-teach first (add and find differences of hundreds on a number line).",
    vocab=[("mass", "how heavy something is"), ("total", "all together: add"), ("difference", "how much more one is")],
    words=["“Kilograms with kilograms. Grams with grams.”", "“Total means all together: add.”",
           "“Difference: count on from the smaller mass.”", "“1,000 g is 1 kg: swap it.”"],
    routine="Read each mass, split kg and g, add or subtract each part, put them together, say the answer with the units.",
    route=["Total of 1 kg 100 g and 2 kg 700 g: kg 3, g 800.", "Difference of 700 g and 400 g: count on 400, 500, 600, 700.",
           "Glass 200 g, glass and juice 500 g: the juice is the missing part.", "450 g + 300 g = 750 g.", "Tommy and Rosie: 5 kg 1,000 g = 6 kg."],
    ido_watch=["<b>Writes 701 for 1 kg + 700 g:</b> “Kilograms with kilograms. Grams with grams.”",
               "<b>Adds to find a difference:</b> “Difference is the gap: count on.”"],
    talk="Partner A does the kilograms, partner B the grams. Together say “The total mass is ___ kg ___ g.” Swap.",
    wedo_watch=["<b>Says only Tommy or only Rosie:</b> “Is 1,000 g the same as 1 kg?”", "<b>Subtracts 300 − 900:</b> “Bigger mass first: 900 − 300.”"],
    stuck="Use real scales and two objects, or a bar model drawn with kg and g in separate parts.",
    indep="Check every student's first ★ problem within 2 minutes. Keep number lines and the bar model mat on the tables. Read each question aloud.",
    skip="Protect: total and difference with grams only. Leave the ★★★ problems until kg and g are kept apart.",
    exits=["3 kg 800 g: adds kg and g apart.", "300 g: finds a difference by counting on."],
    show="Show Tommy “5 kg 1,000 g” and Rosie “6 kg”. “Who is correct? How do you know?” (Both: 1,000 g = 1 kg.)",
    stems="“___ g add ___ g is equal to ___ g.” “The difference between ___ and ___ is ___.” “The total mass is ___ kg ___ g.”",
    support="Kitchen scales, 100 g and 1 kg weights, a 0 to 1,000 number line, bar model mats.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: mass, total, difference.",
                      point="A mass in kg and g has 2 parts, like riyals and dirhams. We add the kilograms together and the grams together, because 1 kg and 1 g are different sizes.",
                      ell="Lift 2 objects: “mass”. Push them together: “total”. Hold them apart and show the gap: “difference”. Students echo.",
                      student="“1 kg + 2 kg = 3 kg. 100 g + 700 g = 800 g. The total mass is 3 kg 800 g.” Choral, partner, alone.",
                      tier2="Use 2 colors on the bar: one for kg, one for g. Point to the kg first, then the g.")

SC = lambda v, mx=1000, u="g", st=100: {"k": "scale", "mode": "dial", "value": v, "max": mx, "step": st, "minor": 2, "unit": u}
PW = lambda whole, a, b="?", u="g": {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": [a, b], "unit": u}
NL = lambda a, b, s, jumps=None: dict({"k": "numberline", "from": a, "to": b, "step": s, "labels": "all"}, **({"jumps": jumps} if jumps else {}))
CV = {"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}
attach(L, {
    "prereq": [
        N("In this problem we add hundreds.", "1 hundred and 9 hundreds make 10 hundreds: 1,000.", ["1 + 9 = 10.", "10 hundreds = 1,000.", "Write 1,000."],
          "Frame: “100 + 900 = 1,000.”", "Use 10 hundreds flats.", "Writing 1,100 or 910. Response: “Count the hundreds: 10.”", tools=[NL(0, 1000, 100)]),
        N("In this problem we find a difference.", "The difference is the gap between 400 and 700: count on in 100s.", ["Start at 400.", "500, 600, 700: 3 jumps.", "300."],
          "Frame: “The difference between 400 and 700 is ___.”", "Jump on a 0 to 1,000 number line.", "Writing 1,100 (adds). Response: “The gap, not all together.”",
          tools=[NL(0, 1000, 100, [[400, 700, "+300"]])]),
        N("In this problem we say a mass fact.", "1 kilogram is the same mass as 1,000 grams.", ["Look at the ladder: 1 kg.", "Say “1 kg is 1,000 g.”", "Write 1,000."],
          "Frame: “1 kg = 1,000 g.”", "Hold a 1 kg bag and ten 100 g weights.", "Writing 100. Response: “Count the 100 g weights: 10.”",
          stuck="Gate: if this is not secure, run the TA pre-teach first.", tools=[CV]),
    ],
    "ido": [
        N("In this problem we find the total mass.", "Kilograms and grams are different sizes, so add each part apart.", ["Kilograms: 1 + 2 = 3.", "Grams: 100 + 700 = 800.", "3 kg 800 g."],
          "Point to “kg” and “g” on each label.", "Two-color bar: kg parts and g parts.", "Writing 3 kg 8 g or 1,800 g. Response: “Grams with grams: 100 + 700.”",
          say="“Kilograms first. Then grams.”", student="“The total mass is 3 kg 800 g.”", tools=[PW("?", "1 kg 100 g", "2 kg 700 g", "kg")]),
        N("In this problem we find the difference.", "The difference is the gap between the masses: count on from the smaller.", ["Read: 700 g and 400 g.", "Count on from 400: 500, 600, 700.", "300 g."],
          "Frame: “The difference between ___ and ___ is ___.”", "Number line, jumps of 100.", "Writing 1,100 g (adds). Response: “Difference is the gap.”",
          student="“The crayons are 300 g heavier.”", tools=[SC(700), SC(400), NL(0, 800, 100, [[400, 700, "+300"]])]),
        N("In this problem we find a missing part.", "The 500 g is the glass and the juice together; take away the glass to leave the juice.", ["Whole: 500 g.", "Part: glass 200 g.", "500 − 200 = 300 g."],
          "Pre-teach “glass” and “juice”. Frame: “The juice is ___ g.”", "Draw the bar: whole 500, part 200, part ?.", "Writing 700 g (adds). Response: “Is the juice heavier than glass and juice together?”",
          tools=[SC(200), SC(500), PW(500, 200)]),
    ],
    "wedo": [
        N("In this problem we add grams.", "Both masses are grams, so add the hundreds, then the tens.", ["Hundreds: 400 + 300 = 700.", "Add 50: 750.", "750 g."],
          "Frame: “450 g add 300 g is equal to 750 g.”", "Hundreds flats and tens rods.", "Writing 480 (adds 3 to the tens). Response: “300 is 3 hundreds.”",
          tools=[PW("?", 450, 300)]),
        N("In this problem we find the difference in kg and g.", "Subtract the kilograms, then the grams.", ["Kilograms: 2 − 1 = 1.", "Grams: 900 − 300 = 600.", "1 kg 600 g."],
          "Frame: “The difference is ___ kg ___ g.”", "Two-color bar for kg and g.", "Writing 3 kg 1,200 g (adds). Response: “Difference: take away.”",
          tools=[PW("2 kg 900 g", "1 kg 300 g", "?", "kg")]),
        N("In this problem we decide who is correct.", "700 g + 300 g = 1,000 g, and 1,000 g is 1 kg, so 5 kg 1,000 g and 6 kg are the same mass.",
          ["Kilograms: 1 + 4 = 5.", "Grams: 700 + 300 = 1,000.", "1,000 g = 1 kg.", "5 kg + 1 kg = 6 kg: both."],
          "Frame: “Both are correct because 1,000 g = 1 kg.”", "Swap ten 100 g weights for a 1 kg weight.", "Choosing only Rosie. Response: “Is 5 kg 1,000 g wrong, or just not swapped?”",
          tools=[CV, PW("?", "1 kg 700 g", "4 kg 300 g", "kg")]),
    ],
    "youdo": [
        N("In this problem we add grams.", "3 hundreds and 5 hundreds make 8 hundreds.", ["3 + 5 = 8.", "800 g."], "Frame: “The total mass is ___ g.”", "Hundreds flats.",
          "Writing 8 g. Response: “8 hundreds.”", tell="“Add the hundreds. Keep the g.”", tools=[PW("?", 300, 500)]),
        N("In this problem we add 3 masses.", "All in kg: 4 + 2 + 1.", ["4 + 2 = 6.", "6 + 1 = 7.", "7 kg."], "Frame: “The total mass is ___ kg.”", "Count on with fingers.",
          "Writing 6 kg (misses one bag). Response: “Touch each bag.”", tell="“Add all 3 masses.”", tools=[NL(0, 10, 1, [[0, 4, "+4"], [4, 6, "+2"], [6, 7, "+1"]])]),
        N("In this problem we subtract grams in columns.", "Eats means take away: 164 − 96. Not enough ones or tens, so exchange.",
          ["Ones: 4 − 6? Exchange a ten: 14 − 6 = 8.", "Tens: 5 − 9? Exchange a hundred: 15 − 9 = 6.", "Hundreds: 0.", "68 g."],
          "Pre-teach “dates” and “eats”. Frame: “___ g are left.”", "Make 164 with base 10; take 96 away.", "Writing 132 (bigger minus smaller in each column). Response: “Top take bottom. Is there enough?”",
          tell="“Start with the ones. Not enough? Exchange.”", tools=[col("-", 164, 96)]),
        N("In this problem we add kg and g.", "Add the kilograms, then the grams.", ["Kilograms: 1 + 5 = 6.", "Grams: 250 + 300 = 550.", "6 kg 550 g."],
          "Frame: “___ kg ___ g.”", "Cover the grams; add the kg. Then cover the kg.", "Writing 6 kg 250 g (forgets a part). Response: “Did you add the grams too?”",
          tell="“kg with kg. g with g.”", tools=[PW("?", "1 kg 250 g", "5 kg 300 g", "kg")]),
        N("In this problem we subtract kg and g.", "Subtract the kilograms, then the grams.", ["Kilograms: 15 − 11 = 4.", "Grams: 960 − 260 = 700.", "4 kg 700 g."],
          "Frame: “___ kg ___ g.”", "Cover one part at a time.", "Writing 26 kg (adds). Response: “The sign is minus.”",
          tell="“Look at the sign first.”", tools=[PW("15 kg 960 g", "11 kg 260 g", "?", "kg")]),
        N("In this problem we choose the total.", "Total means add: 3 kg + 1 kg = 4 kg, 200 g + 600 g = 800 g.", ["Kilograms: 3 + 1 = 4.", "Grams: 200 + 600 = 800.", "Circle 4 kg 800 g."],
          "Read each choice aloud.", "Work it out first, then circle.", "Circling 2 kg 400 g (subtracts). Response: “Total: add.”",
          tell="“Work it out. Then circle.”", tools=[PW("?", "3 kg 200 g", "1 kg 600 g", "kg")]),
        N("In this problem Huda carries 2 boxes.", "Two steps: add the 2 boxes, then take away the 500 g of apples.",
          ["Add: 2 kg 400 g + 1 kg 300 g = 3 kg 700 g.", "Take away 500 g.", "Grams: 700 − 500 = 200.", "3 kg 200 g."],
          "Frame: “Step 1: ___. Step 2: ___.”", "Draw a bar model on the grid.", "Stopping after step 1. Response: “She takes some out. What is left?”",
          tell="“Step 1: add. Step 2: subtract. Use the grid.”", reveals="Plans 2 steps with kg and g. Skip if overloaded.", tools=[PW("3 kg 700 g", "500 g", "?", "kg")]),
        N("In this problem we check a statement.", "1 kg is 1,000 g, so 1 kg − 400 g = 1,000 g − 400 g = 600 g.", ["1 kg = 1,000 g.", "1,000 − 400 = 600.", "True."],
          "Frame: “It is true because 1 kg = 1,000 g.”", "Count on from 400 to 1,000 on a number line.", "Circling false (1 − 400 is impossible). Response: “Change 1 kg into grams.”",
          tell="“Change kg to g. Then decide. Write why.”", reveals="Uses 1 kg = 1,000 g. Skip if overloaded.", tools=[CV, NL(0, 1000, 100, [[400, 1000, "+600"]])]),
    ],
    "exit": [
        N("In this problem we find a total mass.", "3 kg 800 g.", ["Kilograms: 3.", "Grams: 800."], "Read the question aloud.", "Read aloud.",
          "Writing 3 kg 8 g or 1 kg 200 g. Note it; do not correct now.", reveals="Adds kg and g apart."),
        N("In this problem we find a difference.", "300 g.", ["Count on from 200 to 500."], "Read the question aloud.", "Read aloud.",
          "Writing 700 g (adds). Note it for tomorrow.", reveals="Finds a difference by counting on."),
    ],
})
