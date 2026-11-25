"""Grade 2 · Add and subtract capacity and volume (support block).
Sources: WRM Y3 Spring Block 4 (Mass and capacity) Step 11 teaching slides, worksheet, answers, true or false, TA
pre-teach and its Guide D teaching guide (Curriculum Hub). Keep the units apart: liters with liters, milliliters with
milliliters, then put them back together ("5 L 900 mL"). To take milliliters from a whole liter, think 1 L = 1,000 mL.
Totals do not cross 1 liter in the milliliters. Models: measuring jugs (pour A into B), a part-whole model (liters part,
milliliters part), a bar model for "how much is left". No column method. Test formats: multiple choice, "circle all
that apply", True / False with "Explain", multi-step word problems with a working grid. Year build yb66."""
from defs._yb66 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, jugw, side, pw, bar)

JUG = lambda v: {"k": "jug", "value": v, "max": 1000, "step": 100, "unit": "ml"}
CONV = {"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}
PWT = lambda w, p: {"k": "partwhole", "whole": w, "parts": p}
BARP = lambda w, p: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": p, "unit": "mL"}

WARM4 = [
    calc("700 + 200 =", "900", "Add hundreds", "fluency"),
    calc("26 ÷ 4 =", "6 r 2", "Divide with remainders", "last week"),
    Wm(wq("Write the mass.") + fr("1 kg = {B} g"), "1,000", "1 kg = ___ g", "Mass", "last month"),
    calc("635 − 210 =", "425", "Subtract 3-digit numbers", "last term"),
]

L = dict(
    id="G2_Add_and_subtract_capacity_and_volume", warm_h=30, check_h=46,
    tools=["jug", "convert", "partwhole", "barmodel", "numberline"],
    grade="Grade 2",
    title="Add and subtract capacity and volume",
    ican="I can add and subtract liters and milliliters.",
    ccss="3.MD.A.2",
    wrm="WRM Year 3 · Spring Block 4 · Step 11",
    prereq=[
        dict(q=wq("Read the jug.", jugw(400, h=200, w=110, fs=26)) + fr("{B} mL"), a="400 mL", slide="Read the jug. How many milliliters?"),
        dict(q=wq("Complete.") + fr("1 L = {B} mL"), a="1,000", slide="1 liter is how many milliliters?"),
        calc("300 + 600 =", "900", "Add", "check"),
    ],
    intro=dict(
        vocab=[("liter", "1 liter (1 L) = 1,000 milliliters"), ("milliliter", "a small amount of liquid (mL)"),
               ("total", "all of it added together")],
        svg=pw("3 L 400 mL", ["3 L", "400 mL"], r=84, gap=60, fs=28),
        rule="Add liters with liters. Add milliliters with milliliters. Then put them together. 1 L = 1,000 mL.",
        stem="___ L add ___ L is ___ L. ___ mL add ___ mL is ___ mL. The total is ___ L ___ mL.",
    ),
    ido=[
        dict(prompt="Jug A has 300 mL. Jug B has 600 mL. Pour A into B. Find the total.",
             svg=side(jugw(300, name="A"), jugw(600, name="B")), work=fr("300 mL + 600 mL = {B} mL"), a="900 mL",
             notes="Both amounts are in mL, so we add: 3 hundreds + 6 hundreds = 9 hundreds. 900 mL."),
        dict(prompt="Add 3 L 500 mL and 2 L 400 mL.", work=frs("3 L + 2 L = {B} L", "500 mL + 400 mL = {B} mL", "Total: {B} L {B} mL"),
             a="5 L 900 mL", notes="Liters with liters: 5 L. Milliliters with milliliters: 900 mL. Together: 5 L 900 mL."),
        dict(prompt="A bottle has 1 L of water. Ali drinks 310 mL. How much water is left?",
             svg=bar(["310 mL", None], "1 L = 1,000 mL", lens=[310, 690], w=560, fs=28), work=fr("{B} mL"), a="690 mL",
             multistep=True, notes="1 L is 1,000 mL. 1,000 − 310 = 690. 690 mL is left."),
    ],
    wedo=[
        dict(prompt="Jug A has 450 mL. Jug B has 250 mL. Pour A into B. Find the total.",
             svg=side(jugw(450, n=20, labels=[10, 20], name="A"), jugw(250, n=20, labels=[10, 20], name="B")), work=fr("{B} mL"), a="700 mL"),
        dict(prompt="Add 2 L 300 mL and 4 L 200 mL.", work=frs("2 L + 4 L = {B} L", "300 mL + 200 mL = {B} mL", "Total: {B} L {B} mL"),
             a="6 L 500 mL"),
        dict(prompt="Tiny says: “300 mL + 2 L = 302 mL.” Circle True or False. Explain.", work=TF + fr("300 mL + 2 L = {B} L {B} mL"),
             a="False. Liters and milliliters stay apart: 2 L 300 mL."),
        dict(prompt="Find 1 L − 400 mL.", work=fr("1,000 mL − 400 mL = {B} mL"), a="600 mL"),
    ],
    youdo=[
        dict(stars=1, prompt="Jug A has 200 mL. Jug B has 500 mL. Find the total.", svg=side(jugw(200, name="A"), jugw(500, name="B")),
             work=fr("{B} mL"), a="700 mL"),
        dict(stars=1, prompt="Subtract.", work=big("450 mL − 150 mL = {B} mL"), a="300 mL"),
        dict(stars=1, prompt="Add 1 L 200 mL and 3 L 500 mL.", work=frs("1 L + 3 L = {B} L", "200 mL + 500 mL = {B} mL", "Total: {B} L {B} mL"),
             a="4 L 700 mL"),
        dict(stars=2, prompt="Subtract 2 L 400 mL from 3 L 600 mL.", work=frs("3 L − 2 L = {B} L", "600 mL − 400 mL = {B} mL", "{B} L {B} mL"),
             a="1 L 200 mL"),
        dict(stars=2, prompt="Which is the same as 1 L − 250 mL? Circle it.", work=mc(["750 mL", "850 mL", "1,250 mL"]), a="a) 750 mL"),
        dict(stars=2, prompt="A tank has 5 L 800 mL of water. Huda uses 2 L 300 mL. How much water is left?",
             work=fr("{B} L {B} mL"), a="3 L 500 mL", multistep=True),
        dict(stars=3, prompt="Jug M has 700 mL. Jug N has 300 mL. How much more is in jug M?",
             svg=side(jugw(700, name="M"), jugw(300, name="N")), work=fr("{B} mL more"), a="400 mL"),
        dict(stars=3, prompt="Circle all the pairs that make 1 L.", work=mc(["600 mL and 400 mL", "500 mL and 400 mL", "750 mL and 250 mL", "300 mL and 800 mL"]),
             a="a) 600 mL and 400 mL and c) 750 mL and 250 mL"),
    ],
    exit=[
        dict(wide=True, prompt="Add 3 L 500 mL and 2 L 400 mL.", work=fr("{B} L {B} mL"), a="5 L 900 mL"),
        dict(wide=True, prompt="Find 1 L − 310 mL.", work=fr("{B} mL"), a="690 mL"),
    ],
)
L["student_intro"] = "In this lesson we will add and subtract liters and milliliters. We keep the units apart."
finish_warm(L, WARM4, "Give base 10 for boxes 1 and 4, a multiplication chart for box 2 and a 1 kg scale picture for box 3.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 4 · Step 11 · Add and subtract capacity and volume"
L["guide_url"] = "https://drive.google.com/file/d/1BBaClTEV7zEoteu6w7pSKbbZCKHDOKzZ/view"
L["guide"] = guide(
    one="We add and subtract capacity by keeping the units apart, liters with liters and milliliters with milliliters: “The total is ___ L ___ mL.”",
    dnm="never add across units (300 mL + 2 L is 2 L 300 mL, not 302 mL). To subtract from a whole liter, think 1 L = 1,000 mL.",
    model="Measuring jugs (pour A into B), then a part-whole model with a liters part and a milliliters part, then a bar model for “how much is left”.",
    avoid="Crossing 1 liter in the milliliters; the column method.",
    strands=["add hundreds (fluency)", "divide with remainders (last week)", "mass (last month)", "subtract 3-digit numbers (last term)"],
    checks=["The jug shows 400 mL.", "1 L = 1,000 mL.", "300 + 600 = 900."],
    gate="if 1 L = 1,000 mL is not secure, stop. Pour a 1 liter bottle into a jug marked in mL and read 1,000 mL together.",
    vocab=[("liter", "1 liter (1 L) = 1,000 milliliters"), ("milliliter", "a small amount of liquid (mL)"), ("total", "all of it added together")],
    words=["“What units are these? Can we add them straight away?”", "“Liters with liters. Milliliters with milliliters.”",
           "“Swap 1 liter for 1,000 mL, then subtract.”", "“How do you know your answer makes sense?”"],
    routine="Check the units, split into a liters part and a milliliters part, add or subtract each, put them together, say the whole answer.",
    route=["Same unit: pour A into B, 300 mL + 600 mL.", "Mixed units: split into liters and milliliters.", "Add liters, then milliliters.",
           "Put them together: “5 L 900 mL.”", "From a whole liter: 1 L = 1,000 mL, then subtract.", "“How much is left”: a bar model, whole minus part."],
    ido_watch=["<b>Mixes units:</b> “Is 2 L the same as 2 mL? Keep them apart.”", "<b>Stuck on 1 L − 310 mL:</b> “Write 1 L = 1,000 mL first.”"],
    talk="Partner A says the liters part. Partner B says the milliliters part. Together they say the total.",
    wedo_watch=["<b>Agrees with Tiny (302 mL):</b> “2 L is 2,000 mL. Keep the liters and say 2 L 300 mL.”",
                "<b>Writes 600 for 1 L − 400:</b> “Good. Say the unit: 600 mL.”"],
    stuck="Give a part-whole mat: write the liters in one part and the milliliters in the other before adding.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Word problems have a grid to work on.",
    skip="Protect: same-unit adding, then mixed units with a part-whole model. Leave the circle-all problem (★★★) until mixed units are secure.",
    exits=["5 L 900 mL.", "690 mL (1,000 − 310)."],
    show="Show Tiny's “300 mL + 2 L = 302 mL.” “Do you agree? How do you know?”",
    stems="“___ L add ___ L is ___ L.” “___ mL add ___ mL is ___ mL.” “The total is ___ L ___ mL.” “1 L is 1,000 mL.”",
    support="Measuring jugs and water, a 1 liter bottle, a part-whole mat, a number line to 1,000.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: liter, milliliter and total.",
                      point="3 L 400 mL has 2 parts: 3 liters and 400 milliliters. We keep each part in its own circle, so we never add liters to milliliters.",
                      ell="Hold up a 1 liter bottle: “liter”. Point to the small marks on a jug: “milliliters”. Students echo.",
                      student="“The total is 3 L 400 mL.” Choral, partner, alone.",
                      tier2="Pour real water: 3 full 1 liter bottles and 400 mL in a jug.",
                      watch="Students who read 3 L 400 mL as 3,400 or 34. Response: “Point to the liters. Point to the milliliters.”")

attach(L, {
    "prereq": [
        N("In this problem we read a jug.", "The jug goes up in 100 mL. The water is on the 4th mark: 400 mL.", ["Find what 1 mark is worth: 100 mL.", "Count up the marks: 400 mL."],
          "Frame: “The jug has ___ mL.”", "Point to each mark and count in 100s.", "Writing 4. Response: “Each mark is 100 mL.”", tools=[JUG(400)]),
        N("In this problem we remember 1 liter.", "1 liter is 1,000 milliliters.", ["Say: “1 L = 1,000 mL.”"], "Frame: “1 liter is 1,000 milliliters.”",
          "Pour a 1 liter bottle into a jug.", "Writing 100. Response: “Count the jug marks: 10 marks of 100.”", tools=[CONV]),
        N("In this problem we add hundreds.", "3 hundreds + 6 hundreds = 9 hundreds = 900.", ["3 + 6 = 9.", "So 300 + 600 = 900."], "Frame: “300 + 600 = 900.”",
          "Base 10: 3 flats and 6 flats.", "Writing 9. Response: “9 hundreds.”"),
    ],
    "ido": [
        N("In this problem we pour 2 jugs together.", "Both amounts are in mL, so we can add: 300 + 600 = 900 mL.", ["Read jug A: 300 mL.", "Read jug B: 600 mL.", "Add: 900 mL."],
          "Frame: “300 mL add 600 mL is 900 mL.”", "Pour real water from one jug into the other.", "Writing 900 L. Response: “What unit is on the jug?”",
          say="“Both are in milliliters. We can add them.”", tools=[JUG(900)]),
        N("In this problem we add mixed units.", "Liters with liters: 3 + 2 = 5 L. Milliliters with milliliters: 500 + 400 = 900 mL. Total: 5 L 900 mL.",
          ["Add the liters: 5 L.", "Add the milliliters: 900 mL.", "Say: “5 L 900 mL.”"], "Frame: “The total is ___ L ___ mL.”",
          "Part-whole mat: liters part and milliliters part.", "Writing 5,900 or 905. Response: “Keep the units apart.”", tools=[PWT("5 L 900 mL", ["5 L", "900 mL"])]),
        N("In this problem we take from a whole liter.", "1 L is 1,000 mL. 1,000 − 310 = 690 mL is left.", ["Change 1 L to 1,000 mL.", "1,000 − 310 = 690.", "690 mL."],
          "Point to “left”. Frame: “___ mL is left.”", "Number line from 310 to 1,000: count on.", "Writing 1 − 310. Response: “Write 1 L as 1,000 mL first.”",
          tools=[BARP(1000, [310, "?"])]),
    ],
    "wedo": [
        N("In this problem we pour 2 jugs together.", "Each mark is 50 mL. 450 + 250 = 700 mL.", ["Read A: 450 mL.", "Read B: 250 mL.", "700 mL."],
          "Frame: “450 mL add 250 mL is ___ mL.”", "Count the marks in 50s.", "Reading 4 and 2 marks. Response: “What is 1 mark worth?”", tools=[JUG(700)]),
        N("In this problem we add mixed units.", "2 + 4 = 6 L. 300 + 200 = 500 mL. 6 L 500 mL.", ["Liters: 6 L.", "Milliliters: 500 mL.", "6 L 500 mL."],
          "Frame: “The total is ___ L ___ mL.”", "Part-whole mat.", "Writing 6,500. Response: “Say the units: 6 L 500 mL.”", tools=[PWT("6 L 500 mL", ["6 L", "500 mL"])]),
        N("In this problem we test Tiny's answer.", "2 L is not 2 mL. Liters stay with liters: 2 L 300 mL.", ["Look at the units.", "Keep them apart.", "Circle False."],
          "Frame: “Tiny is wrong because ___.”", "Show 2 liter bottles and a jug of 300 mL.", "Circling True. Response: “Is 2 L tiny? It is 2 bottles.”"),
        N("In this problem we subtract from 1 liter.", "1 L = 1,000 mL. 1,000 − 400 = 600 mL.", ["Change 1 L to 1,000 mL.", "Subtract: 600 mL."],
          "Frame: “1 L is 1,000 mL, so ___.”", "Jug: pour out 400 mL and read what is left.", "Writing 600 L. Response: “Say the unit: mL.”",
          tools=[BARP(1000, [400, "?"])]),
    ],
    "youdo": [
        N("In this problem we pour 2 jugs together.", "200 mL + 500 mL = 700 mL.", ["Read A.", "Read B.", "Add."], "Frame: “The total is ___ mL.”",
          "Count the marks in 100s.", "Writing 7. Response: “Each mark is 100 mL.”", tell="“Read each jug first.”", tools=[JUG(700)]),
        N("In this problem we subtract milliliters.", "450 − 150 = 300 mL.", ["Subtract the hundreds: 400 − 100.", "Subtract the tens: 50 − 50.", "300 mL."],
          "Frame: “450 mL subtract 150 mL is ___ mL.”", "Number line in 50s.", "Writing 600 (added). Response: “Look at the sign.”",
          tell="“Look at the sign: − means subtract.”"),
        N("In this problem we add mixed units.", "1 + 3 = 4 L. 200 + 500 = 700 mL. 4 L 700 mL.", ["Liters.", "Milliliters.", "Put them together."],
          "Frame: “The total is ___ L ___ mL.”", "Part-whole mat.", "Writing 4,700. Response: “Keep the units apart.”", tell="“Liters with liters.”",
          tools=[PWT("4 L 700 mL", ["4 L", "700 mL"])]),
        N("In this problem we subtract mixed units.", "3 − 2 = 1 L. 600 − 400 = 200 mL. 1 L 200 mL.", ["Subtract the liters.", "Subtract the milliliters.", "1 L 200 mL."],
          "Frame: “___ L ___ mL is left.”", "Part-whole mat.", "Writing 5 L 1,000 mL (added). Response: “Look at the word subtract.”",
          tell="“Subtract liters, then milliliters.”"),
        N("In this problem we choose the answer.", "1 L = 1,000 mL. 1,000 − 250 = 750 mL.", ["Change 1 L to 1,000 mL.", "1,000 − 250 = 750.", "Circle a)."],
          "Frame: “1 L − 250 mL = ___ mL.”", "Number line 0 to 1,000 in 250s.", "Circling c). Response: “Subtract makes it smaller.”",
          tell="“Change 1 L to 1,000 mL.”", tools=[BARP(1000, [250, "?"])]),
        N("In this problem we find what is left in a tank.", "Liters: 5 − 2 = 3 L. Milliliters: 800 − 300 = 500 mL. 3 L 500 mL.",
          ["Point to “uses”: subtract.", "5 L − 2 L = 3 L.", "800 mL − 300 mL = 500 mL.", "3 L 500 mL."], "Frame: “___ L ___ mL is left.”",
          "Bar model on the grid: whole and the used part.", "Adding: 8 L 1,100 mL. Response: “Uses means it gets less.”", tell="“Uses means subtract.”"),
        N("In this problem we find how much more.", "700 − 300 = 400 mL more. Read each jug in 100s first.", ["Read M: 700 mL.", "Read N: 300 mL.", "700 − 300 = 400."],
          "Frame: “Jug M has ___ mL more.”", "Line the jugs up and count the marks between the levels.", "Counting 4 marks and writing 4. Response: “What is 1 mark worth?”",
          tell="“How much more means find the difference.”", reveals="Reads the scale before finding the difference."),
        N("In this problem we circle all the pairs that make 1 L.", "1 L = 1,000 mL. 600 + 400 = 1,000 and 750 + 250 = 1,000. The others are 900 and 1,100.",
          ["Add each pair.", "Is it 1,000 mL?", "Circle all that make 1,000."], "Frame: “___ mL and ___ mL make 1 L.”",
          "Number line to 1,000.", "Circling only 1. Response: “Check every pair.”", tell="“Check every pair.”"),
    ],
    "exit": [
        N("In this problem we add mixed units.", "3 + 2 = 5 L. 500 + 400 = 900 mL.", ["Liters.", "Milliliters."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 5,900 or 59. Note it.", reveals="Adds like units."),
        N("In this problem we subtract from 1 liter.", "1 L = 1,000 mL. 1,000 − 310 = 690 mL.", ["1,000 − 310 = 690."], "Read the question aloud.",
          "Read aloud.", "Writing 310 or 1,310. Note it.", reveals="Uses 1 L = 1,000 mL."),
    ],
})
