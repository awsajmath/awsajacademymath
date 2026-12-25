"""Grade 2 · Add and subtract capacity and volume (support block).
Sources: WRM Y3 Spring Block 4 (Mass and capacity) Step 11 teaching slides, worksheet, answers, true or false, TA
pre-teach and its Guide D teaching guide (Curriculum Hub). Keep the units apart: liters with liters, milliliters with
milliliters, then put them back together ("5 L 900 mL"). To take milliliters from a whole liter, think 1 L = 1,000 mL.
Totals do not cross 1 liter in the milliliters. Models: measuring pitchers (pour A into B), a part-whole model (liters part,
milliliters part), a bar model for "how much is left". No column method. Test formats: multiple choice, "circle all
that apply", True / False with "Explain", multi-step word problems with a working grid. Year build yb66."""
from defs._yb66 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, jugw, side, pw, bar, W)

JUG = lambda v: {"k": "jug", "value": v, "max": 1000, "step": 100, "unit": "ml"}
CONV = {"k": "convert", "pair": "l-ml", "rows": [1, 2, 3, 4]}
PWT = lambda w, p: {"k": "partwhole", "whole": w, "parts": p}
BARP = lambda w, p: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": p, "unit": "mL"}

WARM4 = [
    calc("70 + 20 =", "90", "Add tens", "fluency"),
    calc("15 ÷ 5 =", "3", "Divide", "last week"),
    Wm(wq("Write the mass.") + fr("1 kg = {B} g"), "1,000", "1 kg = ___ g", "Mass", "last month"),
    calc("65 − 21 =", "44", "Subtract", "last term"),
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
        dict(q=wq("Read the pitcher.", W(jugw(400, h=200, w=110, fs=26))) + fr("{B} mL"), a="400 mL", slide="Read the pitcher. How many milliliters?"),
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
        dict(prompt="Pitcher A has 300 mL. Pitcher B has 600 mL. Pour A into B. Find the total.",
             svg=W(side(jugw(300, name="A"), jugw(600, name="B"))), work=fr("300 mL + 600 mL = {B} mL"), a="900 mL",
             notes="Both amounts are in mL, so we add: 3 hundreds + 6 hundreds = 9 hundreds. 900 mL."),
        dict(prompt="Add 3 L 500 mL and 2 L 400 mL. Add the liters. Add the milliliters.", work=frs("3 L + 2 L = {B} L", "500 mL + 400 mL = {B} mL"),
             a="5 L 900 mL", notes="Liters with liters: 5 L. Milliliters with milliliters: 900 mL. Together: 5 L 900 mL."),
        dict(prompt="A bottle has 1 L of water. Ali drinks 310 mL. How much water is left?",
             svg=bar(["310 mL", None], "1 L = 1,000 mL", lens=[310, 690], w=560, fs=28), work=fr("{B} mL"), a="690 mL", notes="1 L is 1,000 mL. 1,000 − 310 = 690. 690 mL is left."),
    ],
    wedo=[
        dict(prompt="Pitcher A has 450 mL. Pitcher B has 250 mL. Pour A into B. Find the total.",
             svg=W(side(jugw(450, n=20, labels=[10, 20], name="A"), jugw(250, n=20, labels=[10, 20], name="B"))), work=fr("{B} mL"), a="700 mL"),
        dict(prompt="Add 2 L 300 mL and 4 L 200 mL. Add the liters. Add the milliliters.", work=frs("2 L + 4 L = {B} L", "300 mL + 200 mL = {B} mL"),
             a="6 L 500 mL"),
        dict(prompt="Reem says: “300 mL + 2 L = 302 mL.” Circle True or False. Explain.", work=TF + fr("{B} L {B} mL"),
             a="False. Liters and milliliters stay apart: 2 L 300 mL."),
        dict(prompt="Find 1 L − 400 mL.", work=fr("1,000 mL − 400 mL = {B} mL"), a="600 mL"),
    ],
    youdo=[
        dict(stars=1, prompt="Add.", work=big("200 mL + 500 mL = {B} mL"), a="700 mL"),
        dict(stars=1, prompt="Subtract.", work=big("450 mL − 150 mL = {B} mL"), a="300 mL"),
        dict(stars=1, prompt="Add 1 L 200 mL and 3 L 500 mL. Add the liters. Add the milliliters.", work=frs("1 L + 3 L = {B} L", "200 mL + 500 mL = {B} mL"),
             a="4 L 700 mL"),
        dict(stars=2, prompt="Subtract 2 L 400 mL from 3 L 600 mL.", work=frs("3 L − 2 L = {B} L", "600 mL − 400 mL = {B} mL"),
             a="1 L 200 mL"),
        dict(stars=2, prompt="Which is the same as 1 L − 250 mL? Circle it.", work=mc(["750 mL", "850 mL", "1,250 mL"]), a="a) 750 mL"),
        dict(stars=2, prompt="A tank has 5 L 800 mL of water. Huda uses 2 L 300 mL. How much water is left?",
             work=fr("{B} L {B} mL"), a="3 L 500 mL", multistep=True),
        dict(stars=3, prompt="Pitcher M has 700 mL. Pitcher N has 300 mL. How much more is in pitcher M?",
             svg=W(side(jugw(700, name="M"), jugw(300, name="N"))), work=fr("{B} mL more"), a="400 mL"),
        dict(stars=3, wide=True, prompt="Circle all the pairs that make 1 L.", work=mc(["600 mL and 400 mL", "500 mL and 400 mL", "750 mL and 250 mL", "300 mL and 800 mL"]),
             a="a) 600 mL and 400 mL and c) 750 mL and 250 mL"),
    ],
    exit=[
        dict(wide=True, prompt="Add 2 L 600 mL and 1 L 300 mL.", work=fr("{B} L {B} mL"), a="3 L 900 mL"),
        dict(wide=True, prompt="Find 1 L − 450 mL.", work=fr("{B} mL"), a="550 mL"),
    ],
)
L["student_intro"] = "In this lesson we will add and subtract liters and milliliters. We keep the units apart."
finish_warm(L, WARM4, "Give base 10 for boxes 1 and 4, 15 counters to put in 5s for box 2 and a 1 kg scale picture for box 3.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 4 · Step 11 · Add and subtract capacity and volume"
L["guide_url"] = "https://drive.google.com/file/d/1BBaClTEV7zEoteu6w7pSKbbZCKHDOKzZ/view"
L["guide"] = guide(
    one="We add and subtract capacity by keeping the units apart, liters with liters and milliliters with milliliters: “The total is ___ L ___ mL.”",
    dnm="never add across units (300 mL + 2 L is 2 L 300 mL, not 302 mL). To subtract from a whole liter, think 1 L = 1,000 mL.",
    model="Measuring pitchers (pour A into B), then a part-whole model with a liters part and a milliliters part, then a bar model for “how much is left”.",
    avoid="Crossing 1 liter in the milliliters; the column method.",
    strands=["add tens (fluency)", "divide (last week)", "mass (last month)", "subtract (last term)"],
    checks=["The pitcher shows 400 mL.", "1 L = 1,000 mL.", "300 + 600 = 900."],
    gate="if 1 L = 1,000 mL is not secure, stop. Pour a 1 liter bottle into a pitcher marked in mL and read 1,000 mL together.",
    vocab=[("liter", "1 liter (1 L) = 1,000 milliliters"), ("milliliter", "a small amount of liquid (mL)"), ("total", "all of it added together")],
    words=["“What units are these? Can we add them straight away?”", "“Liters with liters. Milliliters with milliliters.”",
           "“Swap 1 liter for 1,000 mL, then subtract.”", "“How do you know your answer makes sense?”"],
    routine="Check the units, split into a liters part and a milliliters part, add or subtract each, put them together, say the whole answer.",
    route=["Same unit: pour A into B, 300 mL + 600 mL.", "Mixed units: split into liters and milliliters.", "Add liters, then milliliters.",
           "Put them together: “5 L 900 mL.”", "From a whole liter: 1 L = 1,000 mL, then subtract.", "“How much is left”: a bar model, whole minus part."],
    ido_watch=["<b>Mixes units:</b> “Is 2 L the same as 2 mL? Keep them apart.”", "<b>Stuck on 1 L − 310 mL:</b> “Write 1 L = 1,000 mL first.”"],
    talk="Partner A says the liters part. Partner B says the milliliters part. Together they say the total.",
    wedo_watch=["<b>Agrees with Reem (302 mL):</b> “2 L is 2,000 mL. Keep the liters and say 2 L 300 mL.”",
                "<b>Writes 600 for 1 L − 400:</b> “Good. Say the unit: 600 mL.”"],
    stuck="Give a part-whole mat: write the liters in one part and the milliliters in the other before adding.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Word problems have a grid to work on.",
    skip="Protect: same-unit adding, then mixed units with a part-whole model. Leave the circle-all problem (★★★) until mixed units are secure.",
    exits=["3 L 900 mL.", "550 mL (1,000 − 450)."],
    show="Show Reem's “300 mL + 2 L = 302 mL.” “Do you agree? How do you know?”",
    stems="“___ L add ___ L is ___ L.” “___ mL add ___ mL is ___ mL.” “The total is ___ L ___ mL.” “1 L is 1,000 mL.”",
    support="Measuring pitchers and water, a 1 liter bottle, a part-whole mat, a number line to 1,000.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: liter, milliliter and total.",
                      point="3 L 400 mL has 2 parts: 3 liters and 400 milliliters. We keep each part in its own circle, so we never add liters to milliliters.",
                      ell="Hold up a 1 liter bottle: “liter”. Point to the small marks on a pitcher: “milliliters”. Students echo.",
                      student="“The total is 3 L 400 mL.” Choral, partner, alone.",
                      tier2="Pour real water: 3 full 1 liter bottles and 400 mL in a pitcher.",
                      watch="Students who read 3 L 400 mL as 3,400 or 34. Response: “Point to the liters. Point to the milliliters.”")

attach(L, {
    "prereq": [
        N("In this problem we read a pitcher.", "The pitcher goes up in 100 mL. The water is on the 4th mark: 400 mL.", ["Find what 1 mark is worth: 100 mL.", "Count up the marks: 400 mL."],
          "Frame: “The pitcher has ___ mL.”", "Point to each mark and count in 100s.", "Writing 4. Response: “Each mark is 100 mL.”", tools=[JUG(400)]),
        N("In this problem we remember 1 liter.", "1 liter is 1,000 milliliters.", ["Say: “1 L = 1,000 mL.”"], "Frame: “1 liter is 1,000 milliliters.”",
          "Pour a 1 liter bottle into a pitcher.", "Writing 100. Response: “Count the pitcher marks: 10 marks of 100.”", tools=[CONV]),
        N("In this problem we add hundreds.", "3 hundreds + 6 hundreds = 9 hundreds = 900.", ["3 + 6 = 9.", "So 300 + 600 = 900."], "Frame: “300 + 600 = 900.”",
          "Base 10: 3 flats and 6 flats.", "Writing 9. Response: “9 hundreds.”"),
    ],
    "ido": [
        N("In this problem we pour 2 pitchers together.", "Both amounts are in mL, so we can add: 300 + 600 = 900 mL.", ["Read pitcher A: 300 mL.", "Read pitcher B: 600 mL.", "Add: 900 mL."],
          "Frame: “300 mL add 600 mL is 900 mL.”", "Pour real water from one pitcher into the other.", "Writing 900 L. Response: “What unit is on the pitcher?”",
          say="“Both are in milliliters. We can add them.”", tools=[JUG(900)]),
        N("In this problem we add mixed units.", "Liters with liters: 3 + 2 = 5 L. Milliliters with milliliters: 500 + 400 = 900 mL. Total: 5 L 900 mL.",
          ["Add the liters: 5 L.", "Add the milliliters: 900 mL.", "Say: “5 L 900 mL.”"], "Frame: “The total is ___ L ___ mL.”",
          "Part-whole mat: liters part and milliliters part.", "Writing 5,900 or 905. Response: “Keep the units apart.”", tools=[PWT("5 L 900 mL", ["5 L", "900 mL"])]),
        N("In this problem we take from a whole liter.", "1 L is 1,000 mL. 1,000 − 310 = 690 mL is left.", ["Change 1 L to 1,000 mL.", "1,000 − 310 = 690.", "690 mL."],
          "Point to “left”. Frame: “___ mL is left.”", "Number line from 310 to 1,000: count on.", "Writing 1 − 310. Response: “Write 1 L as 1,000 mL first.”",
          tools=[BARP(1000, [310, "?"])]),
    ],
    "wedo": [
        N("In this problem we pour 2 pitchers together.", "Each mark is 50 mL. 450 + 250 = 700 mL.", ["Read A: 450 mL.", "Read B: 250 mL.", "700 mL."],
          "Frame: “450 mL add 250 mL is ___ mL.”", "Count the marks in 50s.", "Reading 4 and 2 marks. Response: “What is 1 mark worth?”", tools=[JUG(700)]),
        N("In this problem we add mixed units.", "2 + 4 = 6 L. 300 + 200 = 500 mL. 6 L 500 mL.", ["Liters: 6 L.", "Milliliters: 500 mL.", "6 L 500 mL."],
          "Frame: “The total is ___ L ___ mL.”", "Part-whole mat.", "Writing 6,500. Response: “Say the units: 6 L 500 mL.”", tools=[PWT("6 L 500 mL", ["6 L", "500 mL"])]),
        N("In this problem we test Reem's answer.", "2 L is not 2 mL. Liters stay with liters: 2 L 300 mL.", ["Look at the units.", "Keep them apart.", "Circle False."],
          "Frame: “Reem is wrong because ___.”", "Show 2 liter bottles and a pitcher of 300 mL.", "Circling True. Response: “Is 2 L tiny? It is 2 bottles.”"),
        N("In this problem we subtract from 1 liter.", "1 L = 1,000 mL. 1,000 − 400 = 600 mL.", ["Change 1 L to 1,000 mL.", "Subtract: 600 mL."],
          "Frame: “1 L is 1,000 mL, so ___.”", "Pitcher: pour out 400 mL and read what is left.", "Writing 600 L. Response: “Say the unit: mL.”",
          tools=[BARP(1000, [400, "?"])]),
    ],
    "youdo": [
        N("In this problem we add milliliters.", "Both are in mL: 2 hundreds + 5 hundreds = 7 hundreds. 700 mL.", ["2 + 5 = 7.", "700 mL."], "Frame: “The total is ___ mL.”",
          "Pour 200 mL and 500 mL into 1 pitcher.", "Writing 7. Response: “7 hundreds.”", tell="“Same units: just add.”", tools=[JUG(700)]),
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
          "Bar model on the grid: whole and the used part.", "Adding: 8 L 1,100 mL. Response: “Take away: some is used.”", tell="“Take away: subtract the part used.”"),
        N("In this problem we find how much more.", "700 − 300 = 400 mL more. Read each pitcher in 100s first.", ["Read M: 700 mL.", "Read N: 300 mL.", "700 − 300 = 400."],
          "Frame: “Pitcher M has ___ mL more.”", "Line the pitchers up and count the marks between the levels.", "Counting 4 marks and writing 4. Response: “What is 1 mark worth?”",
          tell="“Compare: find the gap.”", reveals="Reads the scale before finding the difference."),
        N("In this problem we circle all the pairs that make 1 L.", "1 L = 1,000 mL. 600 + 400 = 1,000 and 750 + 250 = 1,000. The others are 900 and 1,100.",
          ["Add each pair.", "Is it 1,000 mL?", "Circle all that make 1,000."], "Frame: “___ mL and ___ mL make 1 L.”",
          "Number line to 1,000.", "Circling only 1. Response: “Check every pair.”", tell="“Check every pair.”"),
    ],
    "exit": [
        N("In this problem we add mixed units.", "2 + 1 = 3 L. 600 + 300 = 900 mL.", ["Liters.", "Milliliters."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 3,900 or 39. Note it.", reveals="Adds like units.", tools=[PWT("3 L 900 mL", ["3 L", "900 mL"])]),
        N("In this problem we subtract from 1 liter.", "1 L = 1,000 mL. 1,000 − 450 = 550 mL.", ["1,000 − 450 = 550."], "Read the question aloud.",
          "Read aloud.", "Writing 450 or 1,450. Note it.", reveals="Uses 1 L = 1,000 mL.", tools=[BARP(1000, [450, "?"])]),
    ],
})

# ---------- 26 Nov: visual / concrete support card on every problem; warm-up guides (def-only) ----------
from lessons import _gd as _G26  # noqa: E402


def _S(c, v, s, t):
    return _G26(support=dict(concrete=c, visual=v, say=s, tools=t))


def _add_support(L, cards):
    for k, lst in cards.items():
        assert len(lst) == len(L[k]), (L["id"], k, len(lst), len(L[k]))
        for p, c in zip(L[k], lst):
            p["guide"] = p.get("guide", "") + c


NLT = lambda a, b, s, j=None: dict({"k": "numberline", "from": a, "to": b, "step": s, "labels": "all"}, **({"jumps": j} if j else {}))
B10 = lambda n: {"k": "pvchart", "cols": ["H", "T", "O"], "digits": n}
_add_support(L, {
    "prereq": [
        _S(["Pour water into a pitcher marked in 100 mL.", "Stop at the 4th mark.", "Count up the marks: 100, 200, 300, 400."],
           ["Draw the pitcher scale as a number line standing up.", "Label each mark: 100, 200 ... 1,000.", "Ring 400."],
           "“Each mark is 100 mL. Count up to the water.”", [JUG(400)]),
        _S(["Pour a 1 liter bottle into a pitcher marked in mL.", "Read the top: 1,000 mL."],
           ["Draw 10 boxes in a bar, each 100 mL.", "Count in 100s to 1,000."], "“1 liter fills the pitcher to 1,000 mL.”", [{"k": "convert", "pair": "l-ml", "rows": [1]}]),
        _S(["Put 3 hundred flats, then 6 more.", "Count the flats: 9 hundreds."], ["Draw 3 squares and 6 squares.", "Count 9 squares: 900."],
           "“3 hundreds and 6 hundreds make 9 hundreds.”", [B10(900)]),
    ],
    "ido": [
        _S(["Pour 300 mL into pitcher B with 600 mL.", "Read the new level: 900 mL."], ["Draw a bar: 300 and 600.", "Count in 100s: 900."],
           "“Both are mL, so we can add.”", [JUG(900), BARP(900, [300, 600])]),
        _S(["Put 3 liter bottles and 2 liter bottles in the liters part.", "Put 500 mL and 400 mL pitchers in the mL part.", "Count each part."],
           ["Draw a part-whole model: liters part, mL part.", "Write 5 L and 900 mL.", "Read the whole: 5 L 900 mL."],
           "“Liters go with liters. Milliliters go with milliliters.”", [PWT("5 L 900 mL", ["5 L", "900 mL"])]),
        _S(["Fill a pitcher to 1,000 mL.", "Pour out 310 mL into a cup.", "Read what is left: 690 mL."],
           ["Draw a bar of 1,000 mL.", "Cut off 310 mL.", "Count on from 310 to 1,000: 690."], "“1 L is 1,000 mL. Take 310 away.”",
           [BARP(1000, [310, "?"]), NLT(300, 1000, 100, [[310, 400, "90"], [400, 1000, "600"]])]),
    ],
    "wedo": [
        _S(["Pour 450 mL into pitcher B with 250 mL.", "Read the level: 700 mL."], ["Draw a bar: 450 and 250.", "450 + 250: 400 + 200 = 600, 50 + 50 = 100."],
           "“Each mark is 50 mL. 450 and 250 make 700.”", [JUG(700), BARP(700, [450, 250])]),
        _S(["Put 2 and 4 liter bottles together: 6 L.", "Pour 300 mL and 200 mL into 1 pitcher: 500 mL."],
           ["Draw a part-whole model.", "Write 6 L in one part, 500 mL in the other."], "“Keep the units apart.”", [PWT("6 L 500 mL", ["6 L", "500 mL"])]),
        _S(["Put 2 liter bottles beside a cup of 300 mL.", "Is that a tiny 302 mL? No: 2 bottles and a cup."],
           ["Draw 2 big bars (1 L each) and 1 small bar (300 mL).", "Label: 2 L 300 mL."], "“2 L is 2 whole bottles, not 2 mL.”",
           [PWT("2 L 300 mL", ["2 L", "300 mL"])]),
        _S(["Fill a pitcher to 1,000 mL.", "Pour out 400 mL.", "Read the level: 600 mL."], ["Draw a bar of 10 parts, 100 mL each.", "Cross out 4 parts.", "Count the rest: 600."],
           "“1 L is 1,000 mL. Take 400 away.”", [BARP(1000, [400, "?"]), JUG(600)]),
    ],
    "youdo": [
        _S(["Pour 200 mL, then 500 mL into a pitcher.", "Read the level: 700 mL."], ["Draw 2 flats and 5 flats.", "Count 7 hundreds."], "“2 hundreds and 5 hundreds make 7 hundreds.”",
           [JUG(700), BARP(700, [200, 500])]),
        _S(["Fill a pitcher to 450 mL.", "Pour out 150 mL.", "Read the level: 300 mL."], ["Draw a number line 150 to 450.", "Count on: 150 to 450 is 300."],
           "“Take 150 away from 450.”", [JUG(300), NLT(0, 500, 50, [[450, 300, "−150"]])]),
        _S(["Liters part: 1 bottle and 3 bottles: 4 L.", "mL part: 200 mL and 500 mL in 1 pitcher: 700 mL."], ["Draw a part-whole model.", "Write 4 L and 700 mL."],
           "“Liters with liters, mL with mL.”", [PWT("4 L 700 mL", ["4 L", "700 mL"])]),
        _S(["Take 2 of 3 liter bottles away: 1 L.", "Pour 400 mL out of 600 mL: 200 mL."], ["Draw a part-whole model for 3 L 600 mL.", "Cross out 2 L and 400 mL."],
           "“Subtract liters, then milliliters.”", [PWT("3 L 600 mL", ["3 L", "600 mL"])]),
        _S(["Fill a pitcher to 1,000 mL.", "Pour out 250 mL.", "Read the level: 750 mL."], ["Draw a bar of 4 parts, 250 mL each.", "Cross out 1 part.", "Count 3 parts: 750."],
           "“1 L is 1,000 mL. Take 250 away.”", [BARP(1000, [250, "?"]), JUG(750)]),
        _S(["Liters: take 2 of 5 bottles: 3 L.", "mL: pour 300 mL out of 800 mL: 500 mL."], ["Draw a bar: 5 L 800 mL.", "Mark the used part: 2 L 300 mL.", "The rest: 3 L 500 mL."],
           "“Take away: subtract the part used.”", [PWT("5 L 800 mL", ["2 L 300 mL", "?"])]),
        _S(["Fill 2 pitchers: 700 mL and 300 mL.", "Pour from M until both match: 400 mL comes out."], ["Draw 2 bars: 700 and 300.", "Mark the gap: 400."],
           "“How much more: find the difference.”", [{"k": "barmodel", "mode": "compare", "bars": [{"label": "M", "value": 700}, {"label": "N", "value": 300}], "diff": "?", "unit": "mL"}]),
        _S(["Pour each pair into an empty 1 L pitcher.", "Does it reach 1,000 mL exactly?"], ["Draw a 1,000 bar for each pair.", "Fill the 2 parts. Check: 1,000?"],
           "“A pair makes 1 L when it fills 1,000 mL.”", [BARP(1000, [600, 400]), BARP(1000, [750, 250])]),
    ],
    "exit": [
        _S(["Liters: 2 bottles and 1 bottle: 3 L.", "mL: 600 mL and 300 mL: 900 mL."], ["Draw a part-whole model.", "Write 3 L and 900 mL."],
           "“Keep the units apart.”", [PWT("3 L 900 mL", ["3 L", "900 mL"])]),
        _S(["Fill a pitcher to 1,000 mL.", "Pour out 450 mL.", "Read the level: 550 mL."], ["Draw a bar of 1,000 mL.", "Cut off 450.", "Count on from 450 to 1,000: 550."],
           "“1 L is 1,000 mL.”", [BARP(1000, [450, "?"])]),
    ],
})

L["warm4_guides"] = [
    _G26(intro="In this box we add tens.", steps=["70 is 7 tens. 20 is 2 tens.", "7 tens + 2 tens = 9 tens.", "Write 90."],
         point="We add tens like ones: 7 + 2 = 9, so 7 tens + 2 tens = 9 tens.", ell="Frame: “7 tens and 2 tens make ___ tens.”",
         tier2="Give 7 ten rods and 2 more.", watch="Writing 9. Response: “9 tens is 90.”", tools=[{"k": "bundles", "tens": 9, "ones": 0}],
         support=dict(concrete=["Lay out 7 ten rods.", "Add 2 rods.", "Count in 10s: 90."], visual=["Draw 7 lines and 2 lines.", "Count in 10s."],
                      say="“7 tens and 2 tens make 9 tens.”", tools=[NLT(0, 100, 10, [[70, 80, "+10"], [80, 90, "+10"]])])),
    _G26(intro="In this box we divide 15 into 5s.", steps=["Make groups of 5 from 15.", "Count the groups: 3.", "Write 3."],
         point="15 ÷ 5 asks how many 5s make 15: 5, 10, 15 is 3 fives.", ell="Frame: “There are 3 groups of 5 in 15.”",
         tier2="15 counters: push them into 5s.", watch="Writing 10 or 20. Response: “Count the groups.”", tools=[{"k": "equalgroups", "groups": 3, "each": 5}],
         support=dict(concrete=["Count out 15 counters.", "Make groups of 5.", "Count the groups: 3."], visual=["Draw jumps of 5 from 0 to 15.", "Count the jumps: 3."],
                      say="“How many 5s make 15?”", tools=[NLT(0, 15, 1, [[0, 5, "5"], [5, 10, "5"], [10, 15, "5"]])])),
    _G26(intro="In this box we remember 1 kilogram.", steps=["Say: 1 kg = 1,000 g.", "Write 1,000."],
         point="Kilo means 1,000: 1 kg is 1,000 grams, like 1 L is 1,000 mL.", ell="Frame: “1 kilogram is 1,000 grams.”",
         tier2="Hold a 1 kg bag and a 1 g cube.", watch="Writing 100. Response: “Kilo means 1,000.”", tools=[{"k": "convert", "pair": "kg-g", "rows": [1]}],
         support=dict(concrete=["Put a 1 kg bag on a scale.", "Read the dial: 1,000 g."], visual=["Draw a dial from 0 to 1,000 g.", "Point to 1,000: 1 kg."],
                      say="“1 kg is 1,000 g.”", tools=[{"k": "scale", "mode": "dial", "value": 1000, "max": 1000, "step": 100, "unit": "g"}])),
    _G26(intro="In this box we subtract 21 from 65.", steps=["Take away 2 tens: 45.", "Take away 1 one: 44.", "Write 44."],
         point="We take away the tens, then the ones: no exchange is needed because 5 ones is more than 1 one.", ell="Frame: “65 take away 21 is ___.”",
         tier2="Make 65 with base 10.", watch="Writing 86 (added). Response: “The sign is minus.”", tools=[B10(65)],
         support=dict(concrete=["Make 65: 6 rods, 5 cubes.", "Take away 2 rods and 1 cube.", "Count: 44."], visual=["Draw a number line from 65.", "Jump back 20, then 1."],
                      say="“Take away the tens. Then the ones.”", tools=[NLT(40, 70, 1, [[65, 45, "−20"], [45, 44, "−1"]])])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Liquid volume word problems are Grade 3 (3.MD.A.2)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 70 + 20 with your number cards.', choices=[80, 90, 100], answer=90, correct_when='Shows 90 (the number cards): 90', tool={'k': 'bundles', 'tens': 9, 'ones': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 15 ÷ 5 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'equalgroups', 'groups': 3, 'each': 5}),
        dict(mode='hold_up', card='number', prompt='Show how many grams are in 1 kg with your number cards.', choices=[900, 1000, 1100], answer=1000, correct_when='Shows 1000 (number cards, arrow cards or base ten): 1,000', tool={'k': 'convert', 'pair': 'kg-g', 'rows': [1]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 65 − 21 with your number cards.', choices=[43, 44, 45], answer=44, correct_when='Shows 44 (the number cards): 44', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': 65}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Read the pitcher and point to how many milliliters.', choices=[300, 400, 500], answer=400, correct_when='Shows 400 mL (number cards, arrow cards or base ten): 400 mL', tool={'k': 'jug', 'value': 400, 'max': 1000, 'step': 100, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show how many milliliters are in 1 liter with your number cards.', choices=[900, 1000, 1100], answer=1000, correct_when='Shows 1000 (number cards, arrow cards or base ten): 1,000', tool={'k': 'convert', 'pair': 'l-ml', 'rows': [1, 2, 3, 4]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 300 + 600 with your number cards.', choices=[800, 900, 1000], answer=900, correct_when='Shows 900 (number cards, arrow cards or base ten): 900'),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 300 mL + 600 mL with your number cards.', choices=[800, 900, 1000], answer=900, correct_when='Shows 900 mL (number cards, arrow cards or base ten): 900 mL', tool={'k': 'jug', 'value': 900, 'max': 1000, 'step': 100, 'unit': 'ml'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ L ... mL.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 L ___ mL.', 'choices': [899, 900, 901], 'answer': 900, 'card': 'number'}], correct_when='Says 5 L 900 mL (or holds up 5 and 900): 5 L 900 mL', tool={'k': 'partwhole', 'whole': '5 L 900 mL', 'parts': ['5 L', '900 mL']}),
        dict(mode='hold_up', card='number', prompt='A bottle has 1 L and Ali drinks 310 mL, so show how many mL are left with your number cards.', choices=[680, 690, 700], answer=690, correct_when='Shows 690 mL (number cards, arrow cards or base ten): 690 mL', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [310, '?'], 'unit': 'mL'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the total of 450 mL and 250 mL with your number cards.', choices=[600, 700, 800], answer=700, correct_when='Shows 700 mL (number cards, arrow cards or base ten): 700 mL', tool={'k': 'jug', 'value': 700, 'max': 1000, 'step': 100, 'unit': 'ml'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ L ... mL.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '6 L ___ mL.', 'choices': [499, 500, 501], 'answer': 500, 'card': 'number'}], correct_when='Says 6 L 500 mL (or holds up 6 and 500): 6 L 500 mL', tool={'k': 'partwhole', 'whole': '6 L 500 mL', 'parts': ['6 L', '500 mL']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. Liters and milliliters stay apart: 2 L 300 mL.'),
        dict(mode='hold_up', card='number', prompt='Show the answer to 1,000 mL − 400 mL with your number cards.', choices=[500, 600, 700], answer=600, correct_when='Shows 600 mL (number cards, arrow cards or base ten): 600 mL', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [400, '?'], 'unit': 'mL'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 200 mL + 500 mL with your number cards.', choices=[600, 700, 800], answer=700, correct_when='Shows 700 mL (number cards, arrow cards or base ten): 700 mL', tool={'k': 'jug', 'value': 700, 'max': 1000, 'step': 100, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 450 mL − 150 mL with your number cards.', choices=[200, 300, 400], answer=300, correct_when='Shows 300 mL (number cards, arrow cards or base ten): 300 mL'),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ L ... mL.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 L ___ mL.', 'choices': [699, 700, 701], 'answer': 700, 'card': 'number'}], correct_when='Says 4 L 700 mL (or holds up 4 and 700): 4 L 700 mL', tool={'k': 'partwhole', 'whole': '4 L 700 mL', 'parts': ['4 L', '700 mL']}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ L ... mL.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 L ___ mL.', 'choices': [199, 200, 201], 'answer': 200, 'card': 'number'}], correct_when='Says 1 L 200 mL (or holds up 1 and 200): 1 L 200 mL'),
        dict(mode='tap', card='word', prompt='Point to the right answer.', choices=['750 mL', '850 mL', '1,250 mL'], answer='750 mL', correct_when='Points to or taps 750 mL: a) 750 mL', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [250, '?'], 'unit': 'mL'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ L ... mL.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 L ___ mL.', 'choices': [499, 500, 501], 'answer': 500, 'card': 'number'}], correct_when='Says 3 L 500 mL (or holds up 3 and 500): 3 L 500 mL'),
        dict(mode='hold_up', card='number', prompt='Pitcher M has 700 mL and pitcher N has 300 mL, so show how much more is in pitcher M.', choices=[300, 400, 500], answer=400, correct_when='Shows 400 mL (number cards, arrow cards or base ten): 400 mL'),
        dict(mode='point', prompt='Point to all the pairs that make 1 L.', correct_when='Points to a) 600 mL and 400 mL and c) 750 mL and 250 mL'),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ L ... mL.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 L ___ mL.', 'choices': [899, 900, 901], 'answer': 900, 'card': 'number'}], correct_when='Says 3 L 900 mL (or holds up 3 and 900): 3 L 900 mL', tool={'k': 'partwhole', 'whole': '3 L 900 mL', 'parts': ['3 L', '900 mL']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[540, 550, 560], answer=550, correct_when='Shows 550 mL (number cards, arrow cards or base ten): 550 mL', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 1000, 'parts': [450, '?'], 'unit': 'mL'}),
    ],
})
