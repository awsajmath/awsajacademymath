"""Grade 1 · Four operations with mass.
Sources: WRM Y2 Spring Block 4 (Mass, capacity and temperature) Step 4 teaching slides, worksheet, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Mass can be added, subtracted, multiplied and shared like any number; we choose
the operation from the WHOLE question (no keyword tricks) and always write the unit (g or kg). Total mass: add. How
much heavier or lighter: subtract (the difference). Equal bags: count in equal steps (6 lots of 2 kg). Share a mass
into equal parts: divide by reasoning, no ÷ sign needed. Pictures are our own: dial scales with an object on top, flour
sacks with their mass, bar models. Test formats practiced (CCSS MD test): a one-step mass word problem in grams,
column addition and subtraction, multiple choice, True / False with "Explain", a 2-step problem with its own working
grid. Year build yb67."""
from defs._yb67 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, oscale, sacks, mbar,
                        hrow)

DL = lambda v, mx=100: {"k": "scale", "mode": "dial", "value": v, "max": mx, "step": 10, "minor": 5, "unit": "g"}
BM = lambda whole, parts: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts, "unit": "g"}
CMP = lambda a, b, la, lb: {"k": "barmodel", "mode": "compare", "bars": [{"label": la, "value": a}, {"label": lb, "value": b}], "diff": "?"}
EQ = lambda groups, each, total="?": {"k": "barmodel", "mode": "equal", "groups": groups, "each": each, "total": total}
COL = lambda op, a, b: {"k": "column", "op": op, "a": a, "b": b}


def S(item, v, name):
    """a dial scale in grams (0 to 100 g, a number every 10 g) with the object on top and its name under it."""
    return oscale(item, v, maxv=100, major=10, minor=5, label_every=10, r=110, s=100, name=name)


def two(a, b):
    return hrow([a, b], gap=50)


CAR_ER = two(S("car", 40, "car"), S("eraser", 20, "eraser"))
SPOON_CUP = two(S("spoon", 30, "spoon"), S("cup", 50, "cup"))

WARM4 = [
    calc("9 + 6 =", "15", "Add within 20", "fluency"),
    Wm(wq("Share 10 into 2 equal groups.") + fr("{B} in each group"), "5", "Share 10 into 2 equal groups. How many in each?", "Sharing", "last week"),
    Wm(wq("Find half of 12.") + big("{B}"), "6", "What is half of 12?", "Halves", "last month"),
    calc("40 + 30 =", "70", "Add tens", "last term"),
]

L = dict(
    id="G1_Four_operations_with_mass", warm_h=30, check_h=46,
    tools=["scale", "barmodel", "numberline", "column"],
    grade="Grade 1",
    title="Four operations with mass",
    ican="I can add and subtract masses. I write g or kg.",
    ccss="3.MD.A.2",
    wrm="WRM Year 2 · Spring Block 4 · Step 4",
    prereq=[
        dict(q=wq("Read the scale.", S("apple", 70, "apple")) + fr("{B} g"), a="70 g", slide="Read the scale. How many grams?"),
        dict(q=wq("Circle the heavier mass.") + choices(["12 g", "24 g"]), a="24 g", slide="Which is heavier: 12 g or 24 g?"),
        dict(q=big("24 + 12 = {B}"), a="36", slide="24 + 12 = ___"),
    ],
    intro=dict(
        vocab=[("mass", "how heavy something is, in g or kg"), ("total", "all the parts together"),
               ("difference", "how much more or less: we subtract")],
        svg=CAR_ER,
        rule="To find the total mass, add. To find how much heavier or lighter, subtract. Always write g or kg.",
        stem="The total mass is ___ g. The ___ is ___ g heavier than the ___.",
    ),
    ido=[
        dict(prompt="Find the total mass of the car and the eraser.", svg=CAR_ER, work=fr("40 g + 20 g = {B} g"), a="60 g",
             notes="Read each scale: car 40 g, eraser 20 g. Total means together, so we add: 40 + 20 = 60 g."),
        dict(prompt="How much heavier is the car than the eraser?", svg=CAR_ER, work=fr("40 g − 20 g = {B} g"), a="20 g",
             notes="How much heavier asks for the difference, so we subtract: 40 − 20 = 20 g."),
        dict(prompt="There are 4 bags of flour. Each bag is 5 kg. Find the total mass.", svg=sacks(["5 kg"] * 4, per=4),
             work=frs("5, 10, 15, {B}", "Total: {B} kg"), a="20; 20 kg",
             notes="Equal bags: count in 5s, 4 times. 4 lots of 5 kg is 20 kg."),
    ],
    wedo=[
        dict(prompt="Find the total mass of the spoon and the cup.", svg=SPOON_CUP, work=fr("30 g + 50 g = {B} g"), a="80 g"),
        dict(prompt="How much lighter is the spoon than the cup?", svg=SPOON_CUP, work=fr("50 g − 30 g = {B} g"), a="20 g"),
        dict(prompt="A 30 g cube is cut into 5 equal parts. Find the mass of 1 part.", svg=mbar(30, [None] * 5, unit="g"),
             work=fr("Each part = {B} g"), a="6 g"),
        dict(prompt="Noor has 64 g of dates. She eats 23 g. How many grams are left? Use the column method.",
             work='<p class="big">64 − 23</p>', calc=True, a="41 g"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the total mass.", svg=two(S("pencil", 10, "pencil"), S("apple", 70, "apple")),
             work=fr("10 g + 70 g = {B} g"), a="80 g"),
        dict(stars=1, prompt="How much heavier is the car than the spoon?", svg=two(S("car", 50, "car"), S("spoon", 20, "spoon")),
             work=fr("50 g − 20 g = {B} g"), a="30 g"),
        dict(stars=1, prompt="There are 5 bags. Each bag is 2 kg. Find the total mass.", svg=sacks(["2 kg"] * 5, per=5), work=fr("{B} kg"), a="10 kg"),
        dict(stars=2, prompt="Rice: 45 kg. Dates: 32 kg. Find the total mass.",
             work='<p class="big">45 + 32</p>', calc=True, a="77 kg"),
        dict(stars=2, prompt="A bag is 12 kg. A second bag is 5 kg heavier. What is the mass of the second bag? Circle it.",
             work=mc(["7 kg", "17 kg", "60 kg"]), a="b) 17 kg (12 + 5)"),
        dict(stars=2, prompt="A 40 g bar is cut into 4 equal parts. Find the mass of 1 part.", svg=mbar(40, [None] * 4, unit="g"),
             work=fr("Each part = {B} g"), a="10 g"),
        dict(stars=3, prompt="A bag of apples is 8 kg. A bag of oranges is 3 kg lighter. Find the total mass of the 2 bags.",
             work=frs("Oranges: {B} kg", "Total: {B} kg"), a="5 kg; 13 kg", multistep=True),
        dict(stars=3, prompt="3 bags of 5 kg are on one side. 12 kg and 8 kg are on the other side. Khawla says: “1 more 5 kg bag makes it balance.” "
                             "Circle True or False. Explain.", work=TF + frs("12 kg + 8 kg = {B} kg", "4 bags of 5 kg = {B} kg"),
             a="True. 12 + 8 = 20 kg and 4 × 5 = 20 kg."),
    ],
    exit=[
        dict(wide=True, prompt="A toy car is 40 g. A toy bus is 50 g. Find the total mass.", work=fr("{B} g"), a="90 g"),
        dict(wide=True, prompt="There are 6 bags of flour. Each bag is 2 kg. Find the total mass.", work=fr("{B} kg"), a="12 kg"),
    ],
)
L["student_intro"] = "In this lesson we will add and subtract masses. We choose the operation and write g or kg."
finish_warm(L, WARM4, "Give cubes for box 1, 10 counters and 2 plates for box 2, 12 counters for box 3 and ten rods for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 4 · Step 4 · Four operations with mass"
L["guide_url"] = "https://drive.google.com/file/d/1qetuzBRP020ksE988kzLrpQO_CxIjnNg/view"
L["guide"] = guide(
    one="Mass can be added, subtracted, multiplied and shared like any number; we choose the operation from the problem: “To find the total mass, I add. To find how much heavier, I subtract.”",
    dnm="read the WHOLE question: “5 kg heavier” can build a total (add), “how much heavier?” asks for a difference (subtract). Always write g or kg.",
    model="Real scales and weights, then dial scale pictures; a bar model for word problems (the whole on top, the parts below).",
    avoid="Keyword tricks (“more means add”); the ÷ sign (reason: 30 g shared into 5 is 6 g); numbers over 100.",
    strands=["add within 20 (fluency)", "sharing (last week)", "halves (last month)", "add tens (last term)"],
    checks=["Read a scale: 70 g.", "24 g is heavier than 12 g.", "24 + 12 = 36."],
    gate="if reading a scale is not secure, stop: weigh 2 things on a real scale, write each mass, then ask for the total and the difference.",
    vocab=[("mass", "how heavy something is, in g or kg"), ("total", "all the parts together"),
           ("difference", "how much more or less: we subtract")],
    words=["“What is the total mass? Which operation gives a total?”", "“How much heavier? What does that tell you to do?”",
           "“4 bags, each 5 kg: count in 5s.”", "“40 what? Say g or kg every time.”"],
    routine="Read each mass. Say what the question asks: total or difference. Choose add or subtract. Calculate. Write the unit.",
    route=["Read the masses on the scales; say g.", "Put together: add (40 g + 20 g).", "How much heavier or lighter: subtract.",
           "Equal bags: count in equal steps (4 lots of 5 kg).", "Share a mass into equal parts (30 g into 5).", "Word problems: draw a bar model."],
    ido_watch=["<b>Adds for “how much heavier”:</b> “Heavier by how much? Take the smaller from the bigger.”", "<b>Writes 60 with no unit:</b> “60 what? Write g.”"],
    talk="Partner A says “total” or “difference”. Partner B says “add” or “subtract” and the answer with g or kg.",
    wedo_watch=["<b>Writes 80 g for how much lighter:</b> “Lighter by how much: is that a total?”", "<b>Writes 25 for 30 g into 5:</b> “Share 30 counters onto 5 plates.”"],
    stuck="Act it out on a real scale or with cubes (1 cube = 10 g), then draw a bar model.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. The apples problem has a grid to work on.",
    skip="Protect: total (add) and difference (subtract) with the unit. Leave sharing (★★ 6) and the balance (★★★ 8) until add and subtract are secure.",
    exits=["90 g (40 + 50): chooses add, writes g.", "12 kg (6 lots of 2 kg): equal bags, writes kg."],
    show="Show the balance: 3 bags of 5 kg against 12 kg and 8 kg. “Does 1 more 5 kg bag make it balance? Prove it.” True: 20 kg each side.",
    stems="“The total mass is ___.” “___ is ___ heavier than ___.” “___ lots of ___ kg is ___ kg.” “The mass is ___ grams.”",
    support="Real scales, gram and kilogram weights, cubes, a bar model strip, a 0 to 100 number line.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: mass, total and difference.",
                      point="The car is 40 g and the eraser is 20 g. Together (the total) they are 60 g. The car is 20 g heavier: that is the difference. The g stays with every number because we measure grams.",
                      ell="Hold 2 objects: “total” (push them together), “difference” (point to the gap). Students echo with gestures.",
                      student="“The total mass is 60 g.” “The car is 20 g heavier.” Choral, partner, alone.",
                      tier2="Put the car and the eraser on a real scale together, then one at a time.",
                      watch="Students who write 60 with no unit. Response: “60 what? Grams.”")

attach(L, {
    "prereq": [
        N("In this problem we read a scale.", "The arrow points to 70. The scale counts in grams: 70 g.", ["Find where the arrow points.", "Read 70.", "Write g."],
          "Frame: “The mass is ___ grams.”", "Real kitchen scale.", "Reading 75 (the next mark). Response: “Count the 10s to the arrow.”", tools=[DL(70)]),
        N("In this problem we compare masses.", "24 g is more than 12 g, so it is heavier.", ["Compare 24 and 12.", "Circle 24 g."], "Frame: “___ is heavier.”",
          "Number line: 24 is further along.", "Circling 12 g. Response: “Which number is bigger?”",
          tools=[{"k": "numberline", "from": 0, "to": 30, "step": 2, "marks": [12, 24]}]),
        N("In this problem we add.", "24 + 12: 2 tens and 1 ten is 3 tens, 4 and 2 is 6: 36.", ["Add the tens.", "Add the ones.", "36."],
          "Frame: “24 + 12 = ___.”", "Base ten rods and cubes.", "Writing 312. Response: “Tens with tens, ones with ones.”", tools=[COL("+", 24, 12)]),
    ],
    "ido": [
        N("In this problem we find a total mass.", "Total means both together. 40 g and 20 g together is 60 g, the same as putting both on 1 scale.",
          ["Read: car 40 g, eraser 20 g.", "Put together: add.", "40 + 20 = 60 g."], "Frame: “The total mass is ___ g.”",
          "Put both on a real scale.", "Writing 20 (subtracted). Response: “Total: together. Add.”", say="“Which operation gives a total?”",
          tools=[BM("?", [40, 20])]),
        N("In this problem we find how much heavier.", "How much heavier is the gap between the 2 masses: 40 − 20 = 20 g.",
          ["How much heavier: the difference.", "Subtract: 40 − 20.", "20 g."], "Frame: “The car is ___ g heavier.”",
          "Bar model: 2 bars, look at the gap.", "Writing 60 (added). Response: “Is 60 the gap between them?”", tools=[CMP(40, 20, "car", "eraser")]),
        N("In this problem we have equal bags.", "4 bags, 5 kg each: count in 5s 4 times: 5, 10, 15, 20 kg.", ["Touch each bag.", "Count 5, 10, 15, 20.", "20 kg."],
          "Frame: “4 lots of 5 kg is 20 kg.”", "Count in 5s on fingers.", "Writing 9 (4 + 5). Response: “Each bag is 5 kg. Count in 5s.”",
          tools=[EQ(4, 5)]),
    ],
    "wedo": [
        N("In this problem we find a total.", "30 g and 50 g together: 80 g.", ["Read each scale.", "Add: 30 + 50 = 80.", "Write g."],
          "Frame: “The total mass is ___ g.”", "Count on in 10s from 50.", "Writing 20. Response: “Put together: add.”", tools=[BM("?", [30, 50])]),
        N("In this problem we find how much lighter.", "How much lighter is the difference: 50 − 30 = 20 g.", ["Bigger take smaller.", "50 − 30 = 20.", "Write g."],
          "Frame: “The spoon is ___ g lighter.”", "Bar model: 2 bars and the gap.", "Writing 80 (added). Response: “Lighter by how much: the gap.”",
          tools=[CMP(50, 30, "cup", "spoon")]),
        N("In this problem we share a mass.", "30 g shared into 5 equal parts: each part is 6 g, because 5 lots of 6 make 30.",
          ["Share 30 into 5.", "Try 6: 6, 12, 18, 24, 30.", "1 part = 6 g."], "Frame: “30 g shared into 5 is ___ g.”",
          "Share 30 counters onto 5 plates.", "Writing 25 (30 − 5). Response: “Share into 5 equal parts.”", tools=[EQ(5, "?", 30)]),
        N("In this problem we subtract in columns.", "Take away: find the part left. 64 − 23. Ones: 4 − 3 = 1. Tens: 6 − 2 = 4. 41 g.",
          ["Write 64 over 23.", "Ones, then tens.", "41 g."], "Frame: “Noor has ___ g left.”", "Base ten: take away 2 tens and 3 ones.",
          "Writing 87 (added). Response: “She eats some. Is there more or less?”", tools=[COL("-", 64, 23)]),
    ],
    "youdo": [
        N("In this problem we find a total.", "10 g and 70 g together: 80 g.", ["1. Read each scale.", "2. Add.", "3. Write g."],
          "Frame: “The total mass is ___ g.”", "Count on in 10s.", "Writing 60 (subtracted). Response: “Put together: add.”",
          tell="“Put together: add.”", tools=[BM("?", [10, 70])]),
        N("In this problem we find how much heavier.", "50 − 20 = 30 g.", ["1. Read each scale.", "2. Subtract.", "3. Write g."],
          "Frame: “The car is ___ g heavier.”", "Bar model.", "Writing 70 (added). Response: “How much heavier: the difference.”",
          tell="“How much heavier means subtract.”", tools=[CMP(50, 20, "car", "spoon")]),
        N("In this problem we count equal bags.", "5 bags of 2 kg: 2, 4, 6, 8, 10 kg.", ["1. Touch each bag.", "2. Count in 2s.", "3. Write kg."],
          "Frame: “5 lots of 2 kg is ___ kg.”", "Count in 2s on fingers.", "Writing 7 (5 + 2). Response: “Count in 2s.”",
          tell="“Count in 2s.”", tools=[EQ(5, 2)]),
        N("In this problem we add in columns.", "Total: 45 + 32. Ones: 5 + 2 = 7. Tens: 4 + 3 = 7. 77 kg.", ["1. Write 45 over 32.", "2. Add the ones.", "3. Add the tens."],
          "Frame: “The total mass is ___ kg.”", "Base ten.", "Misaligning digits. Response: “Ones under ones.”",
          tell="“Ones under ones, tens under tens.”", tools=[COL("+", 45, 32)]),
        N("In this problem we read the whole sentence.", "The second bag is 5 kg heavier than 12 kg: 12 + 5 = 17 kg.", ["1. Start with 12 kg.", "2. It is 5 kg more.", "3. 17 kg."],
          "Frame: “12 kg and 5 kg more is ___ kg.”", "Bar model: 12, then a longer bar.", "Circling 7 kg (subtracted). Response: “Is the second bag heavier or lighter?”",
          tell="“Read the whole question.”", tools=[BM("?", [12, 5])]),
        N("In this problem we share a mass.", "40 g into 4 equal parts: 10 g each, because 4 lots of 10 is 40.", ["1. Share 40 into 4.", "2. Try 10: 10, 20, 30, 40.", "3. 10 g."],
          "Frame: “40 g shared into 4 is ___ g.”", "Share 4 ten-rods onto 4 plates.", "Writing 36 (40 − 4). Response: “Share into 4 equal parts.”",
          tell="“Each part is the same.”", tools=[EQ(4, "?", 40)]),
        N("In this problem we do 2 steps.", "Oranges: 8 − 3 = 5 kg. Total: 8 + 5 = 13 kg.", ["1. Oranges: 8 − 3 = 5 kg.", "2. Total: 8 + 5.", "3. 13 kg."],
          "Frame: “The oranges are ___ kg. The total is ___ kg.”", "Draw 2 bars on the grid.", "Writing 5 (stops after step 1). Response: “What does the question ask for?”",
          tell="“Find the oranges first.”", tools=[CMP(8, 5, "apples", "oranges")], reveals="Does 2 steps."),
        N("In this problem we check Khawla's idea.", "One side: 12 + 8 = 20 kg. 4 bags of 5 kg is also 20 kg. So it balances: True.",
          ["1. 12 + 8 = 20.", "2. 5, 10, 15, 20.", "3. Both 20 kg: True."], "Frame: “Both sides are ___ kg.”",
          "Draw the 2 sides and count.", "Circling False (3 bags only). Response: “Add 1 more bag. Count again.”",
          tell="“Find the mass of each side.”", reveals="Compares 2 totals.", tools=[BM("?", [12, 8]), EQ(4, 5)]),
    ],
    "exit": [
        N("In this problem we find a total.", "40 + 50 = 90 g.", ["40 + 50 = 90."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 10 or 90 with no g. Note it.", reveals="Chooses add and writes g.", tools=[BM("?", [40, 50])]),
        N("In this problem we count equal bags.", "6 lots of 2 kg: 12 kg.", ["2, 4, 6, 8, 10, 12."], "Read the question aloud.", "Read aloud.",
          "Writing 8 (6 + 2). Note it.", reveals="Counts equal masses.", tools=[EQ(6, 2)]),
    ],
})

# 26 Nov (Tim): a visual / concrete support card on every problem and teacher wording + tools for each warm-up box.
from lessons import _gd  # noqa: E402


def SP(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def TOT(a, b, u="g", na="the first", nb="the second"):
    return SP([f"Use cubes: 1 cube = 10 {u}." if u == "g" and a % 10 == 0 and b % 10 == 0 else f"Use cubes: 1 cube = 1 {u}.",
               f"Make a tower for {na} ({a} {u}) and one for {nb} ({b} {u}).", f"Join the towers and count: {a + b} {u}."],
              [f"Draw a bar model: {a} and {b} are the parts.", f"The whole is the total: {a} + {b} = {a + b}."],
              f"“Total means both together. {a} {u} and {b} {u} make {a + b} {u}.”", [BM("?", [a, b]), DL(a + b) if u == "g" and a + b <= 100 else {"k": "numberline", "from": 0, "to": a + b + 10, "step": 10, "marks": [a, a + b]}])


def DIF(a, b, la, lb, u="g", word="heavier"):
    return SP([f"Make a tower for {la} ({a} {u}) and one for {lb} ({b} {u}), 1 cube = 10 {u}.", "Stand them side by side.", f"Count the cubes in the gap: {(a - b) // 10} cubes = {a - b} {u}."],
              ["Draw 2 bars, one under the other.", f"Ring the gap. {a} − {b} = {a - b}."],
              f"“How much {word} is the gap between the bars: {a - b} {u}.”", [CMP(a, b, la, lb)])


def EQB(n, each, u="kg"):
    return SP([f"Put out {n} bags or cups. Put {each} cubes in each (1 cube = 1 {u}).", f"Count in {each}s, touching each bag: " + ", ".join(str(each * i) for i in range(1, n + 1)) + "."],
              [f"Draw {n} equal bars, write {each} in each.", f"Count in {each}s: {n * each} {u}."],
              f"“{n} lots of {each} {u} is {n * each} {u}.”", [EQ(n, each), {"k": "numberline", "from": 0, "to": n * each, "step": each, "jumps": [[each * i, each * (i + 1), f"+{each}"] for i in range(n)]}])


def SHR(t, n, u="g"):
    return SP([f"Count out {t} counters (1 counter = 1 {u}).", f"Deal them onto {n} plates.", f"Count 1 plate: {t // n}."],
              [f"Draw a bar of {t} in {n} equal parts.", f"Try {t // n} in each: " + ", ".join(str(t // n * i) for i in range(1, n + 1)) + "."],
              f"“{t} {u} shared into {n} equal parts is {t // n} {u} each.”", [EQ(n, "?", t), {"k": "equalgroups", "groups": n, "each": t // n, "total": t}])


SUP = {
    "prereq": [
        SP(["Put an apple on a kitchen scale.", "Read where the arrow points: count in 10s to it."], ["Draw the dial. Write 10, 20, 30 ... round it.", "Mark the arrow at 70."], "“The scale counts in grams. The arrow points to 70 g.”", [DL(70)]),
        SP(["Make a tower of 12 cubes and a tower of 24 cubes.", "Stand them side by side: the 24 tower is taller."], ["Mark 12 and 24 on a number line.", "24 is further along: more grams."],
           "“More grams means heavier.”", [{"k": "numberline", "from": 0, "to": 30, "step": 2, "marks": [12, 24]}]),
        SP(["Build 24 and 12 with rods and cubes.", "Put the rods together: 3 tens. Put the cubes together: 6 ones.", "36."], ["Write 24 over 12 in columns.", "Add the ones, then the tens."],
           "“Tens with tens, ones with ones.”", [COL("+", 24, 12), {"k": "bundles", "tens": 3, "ones": 6}]),
    ],
    "ido": [TOT(40, 20, na="the car", nb="the eraser"), DIF(40, 20, "car", "eraser"), EQB(4, 5)],
    "wedo": [TOT(30, 50, na="the spoon", nb="the cup"), DIF(50, 30, "cup", "spoon", word="lighter"), SHR(30, 5),
             SP(["Build 64 with 6 rods and 4 cubes.", "Take away 2 rods and 3 cubes (she eats 23 g).", "Count what is left: 4 rods, 1 cube: 41."], ["Write 64 over 23 in columns.", "Ones: 4 − 3 = 1. Tens: 6 − 2 = 4."],
                "“She eats some, so there is less. Take away.”", [COL("-", 64, 23), {"k": "bundles", "tens": 6, "ones": 4}])],
    "youdo": [TOT(10, 70, na="the pencil", nb="the apple"), DIF(50, 20, "car", "spoon"), EQB(5, 2),
              SP(["Build 45 and 32 with rods and cubes.", "Put the rods together: 7 tens. The cubes: 7 ones.", "77 kg."], ["Write 45 over 32 in columns.", "Add the ones, then the tens."],
                 "“Put together: add. Ones under ones, tens under tens.”", [COL("+", 45, 32), {"k": "bundles", "tens": 7, "ones": 7}]),
              SP(["Make a tower of 12 cubes (1 cube = 1 kg).", "Make a second tower 5 cubes taller.", "Count it: 17."], ["Draw a bar of 12. Draw a longer bar: 12 and 5 more.", "12 + 5 = 17."],
                 "“5 kg heavier means 5 kg more than 12 kg.”", [BM("?", [12, 5]), CMP(17, 12, "second bag", "first bag")]),
              SHR(40, 4),
              SP(["Make a tower of 8 cubes for apples (1 cube = 1 kg).", "Make the oranges tower 3 shorter: 5.", "Join both towers: 13."], ["Draw 2 bars: 8 and a shorter one, 8 − 3 = 5.", "Add them: 8 + 5 = 13."],
                 "“First find the oranges. Then add both bags.”", [CMP(8, 5, "apples", "oranges"), BM("?", [8, 5])]),
              SP(["Put 3 bags of 5 cubes on one side of a balance; 12 and 8 cubes on the other.", "Add 1 more bag of 5.", "Count each side: 20 and 20. It balances."],
                 ["Draw 2 bars: 12 + 8 and 5 + 5 + 5 + 5.", "Both are 20."], "“Equal masses balance.”", [BM("?", [12, 8]), EQ(4, 5)])],
    "exit": [TOT(40, 50, na="the car", nb="the bus"), EQB(6, 2)],
}
for sec in SUP:
    assert len(SUP[sec]) == len(L[sec]), sec
    for p, c in zip(L[sec], SUP[sec]): p["guide"] = p["guide"] + c

L["warm4_guides"] = [
    _gd(intro="In this box we add 9 and 6.", steps=["Start at 9.", "Make 10: 9 + 1.", "5 more: 15."], point="9 + 6 is 10 + 5: we move 1 to make a ten.",
        ell="Frame: “9 + 6 = 15.”", tier2="Give 2 ten frames and counters.", watch="Answering 14. Response: “Start at 9, count on 6.”", tools=[{"k": "tenframe", "count": 9, "count2": 6}],
        support=dict(concrete=["Put 9 counters in a ten frame.", "Add 6: 1 fills the frame, 5 go in the next.", "1 ten and 5: 15."], visual=["Draw a number line 9 to 15.", "Jump 1 to 10, then 5 to 15."],
                     say="“Fill the ten first, then count the rest.”", tools=[{"k": "tenframe", "count": 9, "count2": 6}, {"k": "numberline", "from": 8, "to": 16, "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}])),
    _gd(intro="In this box we share 10 into 2 equal groups.", steps=["Take 10 counters.", "Deal 1 to each group, again and again.", "5 in each group."], point="Equal groups have the same number: 5 and 5 make 10.",
        ell="Frame: “There are 5 in each group.”", tier2="Give 10 counters and 2 plates.", watch="Writing 8 (10 − 2). Response: “Share them out, one at a time.”",
        tools=[{"k": "equalgroups", "groups": 2, "each": 5, "total": 10}],
        support=dict(concrete=["Take 10 counters and 2 plates.", "Deal 1 to each plate until none are left.", "Count 1 plate: 5."], visual=["Draw 2 circles. Draw dots in turn to 10.", "Count 1 circle."],
                     say="“5 and 5 make 10, so 10 shared into 2 is 5 each.”", tools=[{"k": "equalgroups", "groups": 2, "each": 5, "total": 10}])),
    _gd(intro="In this box we find half of 12.", steps=["Share 12 onto 2 plates.", "6 on each plate.", "Write 6."], point="Half is 1 of 2 equal groups: 6 + 6 = 12.",
        ell="Frame: “Half of 12 is 6.”", tier2="Give 12 cubes and 2 plates.", watch="Writing 10. Response: “Share into 2 equal groups.”",
        tools=[{"k": "equalgroups", "groups": 2, "each": 6, "total": 12}],
        support=dict(concrete=["Make a tower of 12 cubes.", "Break it into 2 equal towers.", "Count 1 tower: 6."], visual=["Draw 12 dots in 2 rows of 6.", "Ring 1 row."],
                     say="“Double 6 is 12, so half of 12 is 6.”", tools=[{"k": "equalgroups", "groups": 2, "each": 6, "total": 12}])),
    _gd(intro="In this box we add 4 tens and 3 tens.", steps=["40 is 4 tens.", "30 is 3 tens.", "7 tens is 70."], point="4 tens and 3 tens make 7 tens, like 4 + 3 = 7.",
        ell="Frame: “40 + 30 = 70.”", tier2="Give ten rods.", watch="Writing 7. Response: “7 tens: how much is that?”", tools=[{"k": "bundles", "tens": 7, "ones": 0}],
        support=dict(concrete=["Take 4 ten rods and 3 ten rods.", "Count the rods in 10s: 70."], visual=["Draw a number line in 10s.", "Jump 30 from 40."],
                     say="“4 + 3 = 7, so 4 tens + 3 tens = 7 tens.”", tools=[{"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 80, "step": 10, "jumps": [[40, 70, "+30"]]}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Word problems with masses are Grade 3 (3.MD.A.2)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 6 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 9, 'count2': 6}),
        dict(mode='build', prompt='Share 10 into 2 equal groups, using counters in equal groups.', correct_when='Builds it: 5', tool={'k': 'equalgroups', 'groups': 2, 'each': '?', 'total': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'equalgroups', 'groups': 2, 'each': 6, 'total': 12}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 40 + 30 with your number cards.', choices=[69, 70, 71], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'bundles', 'tens': 7, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[69, 70, 71], answer=70, correct_when='Shows 70 (the number cards): 70 g', tool={'k': 'scale', 'mode': 'dial', 'value': 70, 'max': 100, 'step': 10, 'minor': 5, 'unit': 'g'}),
        dict(mode='tap', card='word', prompt='Point to the heavier mass.', choices=['12 g', '24 g'], answer='24 g', correct_when='Points to or taps 24 g: 24 g', tool={'k': 'numberline', 'from': 0, 'to': 30, 'step': 2, 'marks': [12, 24]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 24 + 12 with your number cards.', choices=[35, 36, 37], answer=36, correct_when='Shows 36 (the number cards): 36', tool={'k': 'bundles', 'tens': 3, 'ones': 6}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[59, 60, 61], answer=60, correct_when='Shows 60 (the number cards): 60 g', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [40, 20], 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[19, 20, 21], answer=20, correct_when='Shows 20 (the number cards): 20 g', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'car', 'value': 40}, {'label': 'eraser', 'value': 20}], 'diff': '?'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'Total: ___ kg.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}], correct_when='Says 20 and 20 (or holds up the cards): 20; 20 kg', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 4, 'each': 5, 'total': '?'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[79, 80, 81], answer=80, correct_when='Shows 80 (the number cards): 80 g', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [30, 50], 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[19, 20, 21], answer=20, correct_when='Shows 20 (the number cards): 20 g', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'cup', 'value': 50}, {'label': 'spoon', 'value': 30}], 'diff': '?'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 g', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 5, 'each': '?', 'total': 30}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[40, 41, 42], answer=41, correct_when='Shows 41 (the number cards): 41 g', tool={'k': 'bundles', 'tens': 6, 'ones': 4}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[79, 80, 81], answer=80, correct_when='Shows 80 (the number cards): 80 g', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [10, 70], 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30 g', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'car', 'value': 50}, {'label': 'spoon', 'value': 20}], 'diff': '?'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10 kg', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 5, 'each': 2, 'total': '?'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[76, 77, 78], answer=77, correct_when='Shows 77 (the number cards): 77 kg', tool={'k': 'bundles', 'tens': 7, 'ones': 7}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['7 kg', '17 kg', '60 kg'], answer='17 kg', correct_when='Points to or taps 17 kg: b) 17 kg (12 + 5)', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [12, 5], 'unit': 'g'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10 g', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 4, 'each': '?', 'total': 40}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Oranges: ___ kg.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'Total: ___ kg.', 'choices': [12, 13, 14], 'answer': 13, 'card': 'number'}], correct_when='Says 5 and 13 (or holds up the cards): 5 kg; 13 kg', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'apples', 'value': 8}, {'label': 'oranges', 'value': 5}], 'diff': '?'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. 12 + 8 = 20 kg and 4 × 5 = 20 kg.', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [12, 8], 'unit': 'g'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[89, 90, 91], answer=90, correct_when='Shows 90 (the number cards): 90 g', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [40, 50], 'unit': 'g'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12 kg', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 6, 'each': 2, 'total': '?'}),
    ],
})

# ---------- L3 word problems (Tim, 11 Dec): Read, Circle, Draw, Write, Solve; G1 reads as a class echo ----------
import defs._wordprob as WP  # noqa: E402
_g = "g1"
WP.rcdws(L, {"wedo": [None, None, ("Equal groups", "30 ÷ 5 = ? · ? = 6")],
             "youdo": [None, None, None, None, None, ("Equal groups", "40 ÷ 4 = ? · ? = 10")]}, {
    ("youdo", 6): dict(steps=WP.two(_g, "8 kg and 3 kg", "Compare", "8 − 3 = 5", "Put together", "8 + 5 = 13", "Point to the oranges bar.")),
}, g=_g)
WP.learn(L, _g, "Read, Circle, Draw, Write, Solve.<br>? on the whole: add. Find the gap: subtract.<br>Always write g or kg.")
WP.vpics(L)
