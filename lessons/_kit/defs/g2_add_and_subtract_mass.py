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
    calc("40 + 30 =", "70", "Addition", "fluency"),
    Wm(wq("Read the mass.", dial(600, r=110, label_every=100)) + big("{B} g"), "600 g", "Read the mass. The pointer is on 600 g.", "Mass", "last week"),
    Wm(big("1 hour =") + big("{B} minutes"), "60", "1 hour = ___ minutes", "Time", "last month"),
    calc("5 × 3 =", "15", "Multiplication", "last term"),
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
finish_warm(L, WARM4, "Use tens rods for 40 + 30; trace the dial from 0; use a clock with gears; count in 5s.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 4 · Step 6 · Add and subtract mass"
L["guide_url"] = "https://drive.google.com/file/d/1EhrwXnqp2dKr9z8LL2E6i50qvZWsoAP0/view"
L["guide"] = guide(
    one="We add or subtract mass by working with the kilograms and the grams apart, then putting them together: “___ g add ___ g is equal to ___ g.” “The difference between ___ and ___ is ___.”",
    dnm="kilograms with kilograms, grams with grams. 1,000 g = 1 kg: swap it. Total = add; difference = count on or subtract.",
    model="A bar model (part and whole) for the total and the difference; a number line to count on for a difference; real scales and objects.",
    avoid="Adding kg to g (1 kg + 700 g written 701). Subtracting to find a total. Regrouping over 1,000 g with long column work (keep it in parts).",
    strands=["addition (fluency)", "mass (last week)", "time (last month)", "multiplication (last term)"],
    checks=["100 + 900 = 1,000.", "The difference between 400 and 700 is 300.", "1 kg = 1,000 g."],
    gate="if 1 kg = 1,000 g or adding hundreds is shaky, run the instructional assistant pre-teach first (add and find differences of hundreds on a number line).",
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
          stuck="Gate: if this is not secure, run the instructional assistant pre-teach first.", tools=[CV]),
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
        N("In this problem we find a total mass.", "Kilograms and grams are different sizes, so we add each part apart: 2 + 1 = 3 kg, 300 + 500 = 800 g.", ["Kilograms: 2 + 1 = 3.", "Grams: 300 + 500 = 800.", "3 kg 800 g."], "Read the question aloud.", "Read aloud.",
          "Writing 3 kg 8 g or 1 kg 200 g. Note it; do not correct now.", reveals="Adds kg and g apart.", tools=[PW("?", "2 kg 300 g", "1 kg 500 g", "kg")]),
        N("In this problem we find a difference.", "The difference is the gap between the 2 masses, so we count on from 200 g to 500 g: 300 g.", ["Start at 200.", "Count on 300, 400, 500: 3 hundreds.", "300 g."], "Read the question aloud.", "Read aloud.",
          "Writing 700 g (adds). Note it for tomorrow.", reveals="Finds a difference by counting on.", tools=[NL(0, 600, 100, [[200, 500, "+300"]])]),
    ],
})

# ---------------------------------------------------------------- 26 Nov: support card on every problem + warm-up guides
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = p["guide"] + _gd(support=s)


_add_support(L, {
    "prereq": [
        _S(["Lay out 1 hundreds flat.", "Lay out 9 more flats.", "Count the flats: 10 hundreds.", "10 hundreds is 1,000."],
           ["Draw a number line 0 to 1,000 in hundreds.", "Start at 100. Jump 900.", "Land on 1,000."],
           "“1 hundred and 9 hundreds make 10 hundreds. 10 hundreds is 1,000.”", [NL(0, 1000, 100, [[100, 1000, "+900"]])]),
        _S(["Make 400 with 4 hundreds flats.", "Add flats one at a time to make 700.", "Count the flats you added: 3.", "3 hundreds = 300."],
           ["Draw a number line 0 to 1,000.", "Mark 400 and 700.", "Jump in 100s: 3 jumps.", "The gap is 300."],
           "“The difference is the gap. How many hundreds from 400 to 700?”", [NL(0, 1000, 100, [[400, 700, "+300"]])]),
        _S(["Hold a 1 kg bag of rice.", "Put ten 100 g weights on the other pan.", "The scale balances.", "Count in 100s to 1,000 g."],
           ["Draw a bar for 1 kg.", "Split it into 10 parts of 100 g.", "Count the parts in 100s: 1,000 g."],
           "“1 kg and 1,000 g are the same mass.”", [CV, SC(1000)]),
    ],
    "ido": [
        _S(["Put 1 kg and 2 kg weights in one pile: 3 kg.", "Put 100 g and 700 g weights in another pile: 800 g.", "Say both piles: 3 kg 800 g."],
           ["Draw a bar with 2 parts: 1 kg 100 g and 2 kg 700 g.", "Add the kg: 3 kg.", "Add the g: 800 g."],
           "“Kilograms with kilograms. Grams with grams.”", [PW("?", "1 kg 100 g", "2 kg 700 g", "kg")]),
        _S(["Put 700 g on one pan and 400 g on the other.", "Add 100 g weights to the 400 g pan until it balances.", "Count the weights: 3. 300 g."],
           ["Draw a number line 0 to 800.", "Mark 400 and 700.", "Jump 100, 100, 100.", "The gap is 300 g."],
           "“How much more do the crayons weigh? Count on from 400.”", [SC(700), SC(400), NL(0, 800, 100, [[400, 700, "+300"]])]),
        _S(["Put a glass on the scale: 200 g.", "Pour in juice: 500 g.", "The juice made it go up from 200 to 500.", "500 − 200 = 300 g."],
           ["Draw a bar: whole 500 g.", "Mark one part 200 g (glass).", "The other part is the juice: 300 g."],
           "“The whole is glass and juice. Take away the glass. The rest is juice.”", [SC(200), SC(500), PW(500, 200)]),
    ],
    "wedo": [
        _S(["Make 450 with 4 flats and 5 rods.", "Add 3 flats.", "Count: 7 flats, 5 rods. 750."],
           ["Draw a number line 400 to 800.", "Start at 450. Jump 100, 100, 100.", "Land on 750."],
           "“300 is 3 hundreds. Add 3 to the hundreds.”", [PW("?", 450, 300), NL(400, 800, 50, [[450, 750, "+300"]])]),
        _S(["Show 2 kg weights and 9 hundred-gram weights.", "Take away 1 kg and 3 hundred-gram weights.", "Left: 1 kg and 6 hundred-gram weights."],
           ["Draw a bar: whole 2 kg 900 g, part 1 kg 300 g.", "kg: 2 − 1 = 1.", "g: 900 − 300 = 600."],
           "“Take away the kilograms. Then take away the grams.”", [PW("2 kg 900 g", "1 kg 300 g", "?", "kg")]),
        _S(["Put out 7 and 3 hundred-gram weights: 10 of them.", "Swap the 10 weights for one 1 kg weight.", "Add it to the 5 kg: 6 kg."],
           ["Draw 10 boxes of 100 g in a row.", "Ring all 10: 1,000 g = 1 kg.", "5 kg + 1 kg = 6 kg."],
           "“5 kg 1,000 g and 6 kg are the same. 1,000 g is 1 kg.”", [CV, PW("?", "1 kg 700 g", "4 kg 300 g", "kg")]),
    ],
    "youdo": [
        _S(["Put out 3 hundred-gram weights.", "Add 5 more.", "Count: 8 hundreds. 800 g."],
           ["Draw a number line 0 to 1,000 in hundreds.", "Start at 300. Jump 500.", "Land on 800."],
           "“3 hundreds and 5 hundreds make 8 hundreds.”", [PW("?", 300, 500), NL(0, 1000, 100, [[300, 800, "+500"]])]),
        _S(["Put 4 cubes, 2 cubes and 1 cube in a line (1 cube = 1 kg).", "Count all the cubes: 7.", "7 kg."],
           ["Draw a bar with 3 parts: 4, 2, 1.", "4 + 2 = 6. 6 + 1 = 7.", "The whole is 7 kg."],
           "“Add all 3 bags. Touch each one.”", [NL(0, 10, 1, [[0, 4, "+4"], [4, 6, "+2"], [6, 7, "+1"]]), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 2, 1], "unit": "kg"}]),
        _S(["Make 164 with base 10: 1 flat, 6 rods, 4 ones.", "Take away 6 ones: exchange 1 rod for 10 ones first.", "Take away 9 tens: exchange the flat for 10 rods.", "Left: 6 rods and 8 ones. 68."],
           ["Draw a number line 96 to 164.", "Jump 4 to 100. Jump 64 to 164.", "4 + 64 = 68."],
           "“Not enough ones? Exchange 1 ten for 10 ones.”", [col("-", 164, 96), NL(90, 170, 10, [[96, 100, "+4"], [100, 164, "+64"]])]),
        _S(["Put 1 kg and 5 kg weights together: 6 kg.", "Put 250 g and 300 g together: 550 g.", "Say both: 6 kg 550 g."],
           ["Draw a bar: 1 kg 250 g and 5 kg 300 g.", "Add the kg: 6.", "Add the g: 550."],
           "“kg with kg. g with g.”", [PW("?", "1 kg 250 g", "5 kg 300 g", "kg")]),
        _S(["Show 15 kg with cubes (1 cube = 1 kg). Take away 11: 4 cubes.", "Show 960 g with flats and rods. Take away 260: 700.", "4 kg 700 g."],
           ["Draw a bar: whole 15 kg 960 g, part 11 kg 260 g.", "kg: 15 − 11 = 4.", "g: 960 − 260 = 700."],
           "“Minus means take away. Take away the kg, then the g.”", [PW("15 kg 960 g", "11 kg 260 g", "?", "kg")]),
        _S(["Put 3 kg and 1 kg weights together: 4 kg.", "Put 200 g and 600 g together: 800 g.", "Find 4 kg 800 g in the choices."],
           ["Draw a bar: flour 3 kg 200 g, sugar 1 kg 600 g.", "Add kg, add g.", "Circle the match."],
           "“Total means all together. Add.”", [PW("?", "3 kg 200 g", "1 kg 600 g", "kg")]),
        _S(["Put the 2 boxes on a scale: 3 kg 700 g.", "Take out 500 g of apples.", "700 g − 500 g = 200 g. 3 kg 200 g."],
           ["Bar 1: 2 kg 400 g + 1 kg 300 g = 3 kg 700 g.", "Bar 2: whole 3 kg 700 g, part 500 g.", "The rest: 3 kg 200 g."],
           "“First all together. Then take some out.”", [PW("?", "2 kg 400 g", "1 kg 300 g", "kg"), PW("3 kg 700 g", "500 g", "?", "kg")]),
        _S(["Put a 1 kg weight on one pan.", "Balance it with ten 100 g weights.", "Take away 4 of them: 6 left. 600 g."],
           ["Draw a number line 0 to 1,000 g.", "Start at 1,000. Jump back 400.", "Land on 600: true."],
           "“Change 1 kg into 1,000 g first.”", [CV, NL(0, 1000, 100, [[1000, 600, "−400"]])]),
    ],
    "exit": [
        _S(["Put 2 kg and 1 kg weights together: 3 kg.", "Put 300 g and 500 g together: 800 g.", "3 kg 800 g."],
           ["Draw a bar: 2 kg 300 g and 1 kg 500 g.", "Add kg. Add g."],
           "“Kilograms with kilograms. Grams with grams.”", [PW("?", "2 kg 300 g", "1 kg 500 g", "kg")]),
        _S(["Put 200 g on one pan and 500 g on the other.", "Add 100 g weights to the 200 g pan until it balances: 3."],
           ["Draw a number line 0 to 600.", "Jump from 200 to 500 in 100s: 3 jumps."],
           "“Count on from the smaller mass.”", [SC(200), SC(500), NL(0, 600, 100, [[200, 500, "+300"]])]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="Box 1: we add 2 tens numbers.", steps=["4 tens and 3 tens.", "4 + 3 = 7.", "7 tens = 70."],
        point="40 is 4 tens and 30 is 3 tens. Tens add like ones: 4 tens + 3 tens = 7 tens.",
        ell="Frame: “40 + 30 = ___.”", tier2="Give tens rods to count.", watch="Writing 7. Response: “7 tens. How much is 7 tens?”",
        tools=[{"k": "bundles", "tens": 7, "ones": 0}, NL(0, 100, 10, [[40, 70, "+30"]])],
        support=_S(["Lay out 4 tens rods.", "Add 3 more rods.", "Count in tens: 10, 20 ... 70."], ["Draw a number line 0 to 100 in tens.", "Start at 40. Jump 3 tens.", "Land on 70."],
                   "“4 tens and 3 tens make 7 tens.”", [{"k": "bundles", "tens": 7, "ones": 0}, NL(0, 100, 10, [[40, 70, "+30"]])])),
    _gd(intro="Box 2: we read a scale.", steps=["Find 0.", "Count the numbers in 100s.", "Stop at the pointer: 600 g."],
        point="Each number on the dial is 100 g more, so we count in 100s to the pointer.", ell="Frame: “The mass is ___ g.”",
        tier2="Trace round the dial with a finger from 0.", watch="Reading the next number (700). Response: “Where does the pointer touch?”",
        tools=[SC(600)],
        support=_S(["Put 6 hundred-gram weights on a kitchen scale.", "Watch the pointer go to 600."], ["Draw the dial.", "Count 100, 200 ... 600 to the pointer."],
                   "“Count in 100s round the dial.”", [SC(600)])),
    _gd(intro="Box 3: we say a time fact.", steps=["The minute hand goes all the way round.", "That takes 60 minutes.", "Write 60."],
        point="The minute hand goes round once in 1 hour, and the clock has 60 minutes round it.", ell="Frame: “1 hour = 60 minutes.”",
        tier2="Turn a geared clock once from 3:00 to 4:00.", watch="Writing 100 or 12. Response: “Count the minutes in 5s round the clock.”",
        tools=[{"k": "clock", "time": "3:00", "to": "4:00"}, {"k": "convert", "pair": "h-min", "rows": [1, 2]}],
        support=_S(["Turn a clock's minute hand once round.", "Count in 5s at each number: 5, 10 ... 60."], ["Draw a clock face.", "Write 5, 10 ... 60 at the numbers."],
                   "“One whole turn of the minute hand is 1 hour.”", [{"k": "clock", "time": "3:00", "to": "4:00"}])),
    _gd(intro="Box 4: we multiply by 5.", steps=["5 × 3 is 3 groups of 5.", "Count in 5s: 5, 10, 15.", "Write 15."],
        point="5 × 3 means 3 equal groups of 5, so we count in 5s 3 times.", ell="Frame: “3 groups of 5 is ___.”",
        tier2="Use 3 hands of 5 fingers.", watch="Writing 8 (adds). Response: “× means groups. How many groups of 5?”",
        tools=[{"k": "equalgroups", "groups": 3, "each": 5, "total": 15}],
        support=_S(["Make 3 groups of 5 cubes.", "Count in 5s: 5, 10, 15."], ["Draw 3 rings with 5 dots each.", "Count in 5s."],
                   "“3 groups of 5 is 15.”", [{"k": "equalgroups", "groups": 3, "each": 5, "total": 15}, {"k": "array", "rows": 3, "cols": 5}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Mass word problems are Grade 3 (3.MD.A.2)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 40 + 30 with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'bundles', 'tens': 7, 'ones': 0}),
        dict(mode='tap', card='number', prompt='Read the scale and point to the mass in grams.', choices=[500, 600, 700], answer=600, correct_when='Shows 600 g (number cards, arrow cards or base ten): 600 g', tool={'k': 'scale', 'mode': 'dial', 'value': 600, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show how many minutes are in 1 hour with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'clock', 'time': '3:00', 'to': '4:00'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 3 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': 15}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 100 + 900 with your number cards.', choices=[900, 1000, 1100], answer=1000, correct_when='Shows 1000 (number cards, arrow cards or base ten): 1,000', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'labels': 'all'}),
        dict(mode='hold_up', card='number', prompt='Show the difference between 400 and 700 with your number cards.', choices=[200, 300, 400], answer=300, correct_when='Shows 300 (number cards, arrow cards or base ten): 300', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'labels': 'all', 'jumps': [[400, 700, '+300']]}),
        dict(mode='hold_up', card='number', prompt='Show how many grams are in 1 kg with your number cards.', choices=[900, 1000, 1100], answer=1000, correct_when='Shows 1000 g (number cards, arrow cards or base ten): 1,000 g', tool={'k': 'convert', 'pair': 'kg-g', 'rows': [1, 2, 3]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ kg ... g.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 kg ___ g.', 'choices': [799, 800, 801], 'answer': 800, 'card': 'number'}], correct_when='Says 3 kg 800 g (or holds up 3 and 800): 3 kg 800 g', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': ['1 kg 100 g', '2 kg 700 g'], 'unit': 'kg'}),
        dict(mode='tap', card='number', prompt='Read the two scales and point to the difference in mass.', choices=[200, 300, 400], answer=300, correct_when='Shows 300 g (number cards, arrow cards or base ten): 300 g', tool={'k': 'scale', 'mode': 'dial', 'value': 700, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='The glass is 200 g and the glass with juice is 500 g, so show the mass of the juice.', choices=[200, 300, 400], answer=300, correct_when='Shows 300 g (number cards, arrow cards or base ten): 300 g', tool={'k': 'scale', 'mode': 'dial', 'value': 200, 'max': 1000, 'step': 100, 'minor': 2, 'unit': 'g'}),
    ],
    "wedo": [
        dict(mode='tap', card='number', prompt='Use the picture and point to the total mass.', choices=[740, 750, 760], answer=750, correct_when='Shows 750 g (number cards, arrow cards or base ten): 750 g', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [450, 300], 'unit': 'g'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ kg ... g.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 kg ___ g.', 'choices': [599, 600, 601], 'answer': 600, 'card': 'number'}], correct_when='Says 1 kg 600 g (or holds up 1 and 600): 1 kg 600 g', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '2 kg 900 g', 'parts': ['1 kg 300 g', '?'], 'unit': 'kg'}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): Both. 1,000 g = 1 kg, so 5 kg 1,000 g = 6 kg.', tool={'k': 'convert', 'pair': 'kg-g', 'rows': [1, 2, 3]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 300 g + 500 g with your number cards.', choices=[700, 800, 900], answer=800, correct_when='Shows 800 g (number cards, arrow cards or base ten): 800 g', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [300, 500], 'unit': 'g'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 kg (fingers or the 7 card): 7 kg', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'jumps': [[0, 4, '+4'], [4, 6, '+2'], [6, 7, '+1']]}),
        dict(mode='hold_up', card='number', prompt='Noor has 164 g of dates and eats 96 g, so show how many grams are left.', choices=[67, 68, 69], answer=68, correct_when='Shows 68 g (the number cards): 68 g'),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ kg ... g.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '6 kg ___ g.', 'choices': [549, 550, 551], 'answer': 550, 'card': 'number'}], correct_when='Says 6 kg 550 g (or holds up 6 and 550): 6 kg 550 g', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': ['1 kg 250 g', '5 kg 300 g'], 'unit': 'kg'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ kg ... g.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 kg ___ g.', 'choices': [699, 700, 701], 'answer': 700, 'card': 'number'}], correct_when='Says 4 kg 700 g (or holds up 4 and 700): 4 kg 700 g', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '15 kg 960 g', 'parts': ['11 kg 260 g', '?'], 'unit': 'kg'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ kg ... g.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 kg ___ g.', 'choices': [799, 800, 801], 'answer': 800, 'card': 'number'}], correct_when='Says 4 kg 800 g (or holds up 4 and 800): 4 kg 800 g', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': ['3 kg 200 g', '1 kg 600 g'], 'unit': 'kg'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ kg ... g.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 kg ___ g.', 'choices': [199, 200, 201], 'answer': 200, 'card': 'number'}], correct_when='Says 3 kg 200 g (or holds up 3 and 200): 3 kg 200 g', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '3 kg 700 g', 'parts': ['500 g', '?'], 'unit': 'kg'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. 1 kg = 1,000 g. 1,000 − 400 = 600.', tool={'k': 'convert', 'pair': 'kg-g', 'rows': [1, 2, 3]}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ kg ... g.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 kg ___ g.', 'choices': [799, 800, 801], 'answer': 800, 'card': 'number'}], correct_when='Says 3 kg 800 g (or holds up 3 and 800): 3 kg 800 g', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': ['2 kg 300 g', '1 kg 500 g'], 'unit': 'kg'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[200, 300, 400], answer=300, correct_when='Shows 300 g (number cards, arrow cards or base ten): 300 g', tool={'k': 'numberline', 'from': 0, 'to': 600, 'step': 100, 'labels': 'all', 'jumps': [[200, 500, '+300']]}),
    ],
})
