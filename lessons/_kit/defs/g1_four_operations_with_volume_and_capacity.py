"""Grade 1 · Four operations with volume and capacity.
Sources: WRM Y2 Spring Block 4 (Mass, capacity and temperature) Step 8 teaching slides, worksheet, answers, true or
false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). Read each scale first, then choose the operation:
total = add, difference = subtract, equal groups = multiply, share equally = divide. Every answer keeps one unit (mL or
L); no converting between them. Models: beakers marked in 10s, base 10 to combine, bottles in equal groups, a bar model
for 2-step problems. Pictures are our own: beakers, bottles. Test formats practised: column addition, multiple choice,
"circle all that apply", True / False with "Explain", 2-step word problems with their own working grid (multistep=True).
Year build yb68."""
from defs._yb68_m import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, col_sum,
                          bottles, bk, beaker, mbar)
from defs._yb65 import thermo
from defs._k_w09 import trk

JUG = lambda v, mx=100, st=10: {"k": "jug", "value": v, "max": mx, "step": st, "unit": "ml"}
B10 = lambda a, b: {"k": "column", "op": "+", "a": a, "b": b}
BAR = lambda w, p: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": p, "unit": "mL"}
CT = lambda n: {"k": "counters", "n": n, "color": "yellow"}
EQG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e, "total": g * e, "item": "liters"}

WARM4 = [
    calc("8 + 7 =", "15", "Addition facts", "fluency"),
    Wm(wq("Read the thermometer.", thermo(50, 5, 10, value=30, h=260)) + fr("{B} °C"), "30 °C", "Read the thermometer.", "Temperature", "last week"),
    calc("60 − 30 =", "30", "Subtract tens", "last term"),
    Wm(wq("Count in 5s.", trk([5, 10, 15, None], cell=64, h=58, fs=28)), "20", "Count in 5s: 5, 10, 15, ___", "Count in 5s", "last month"),
]

L = dict(
    id="G1_Four_operations_with_volume_and_capacity", warm_h=30, check_h=46,
    tools=["jug", "column", "barmodel", "counters", "numberline"],
    grade="Grade 1",
    title="Four operations with volume and capacity",
    ican="I can add, subtract, multiply and divide volumes in mL and L.",
    ccss="3.MD.A.2",
    wrm="WRM Year 2 · Spring Block 4 · Step 8",
    prereq=[
        dict(q=wq("How much water is in the beaker?", beaker(40, label_every=20, h=220, w=130)) + fr("{B} mL"), a="40 mL",
             slide="How much water is in the beaker?"),
        calc("70 + 15 =", "85", "Add", "check"),
        calc("30 ÷ 2 =", "15", "Halve", "check"),
    ],
    intro=dict(
        vocab=[("volume", "how much liquid is in a container"), ("total", "all of it added together"),
               ("difference", "how much more one has than the other")],
        svg=bk([40, 25], label_every=20, h=220, w=130),
        rule="Read each scale first. Put together: add. Difference: subtract. Equal groups: multiply. Share equally: divide.",
        stem="To find the total volume, I add the volumes. The difference is ___ mL.",
    ),
    ido=[
        dict(prompt="Find the total volume of water.", svg=bk([40, 25], label_every=20, h=220, w=130),
             work=fr("40 mL + 25 mL = {B} mL"), a="65 mL",
             notes="A has 40 mL. B has 25 mL. Put together: add. 4 tens and 2 tens are 6 tens, and 5 ones: 65 mL."),
        dict(prompt="How much more water is in A than in B?", svg=bk([40, 25], label_every=20, h=220, w=130),
             work=fr("40 mL − 25 mL = {B} mL"), a="15 mL",
             notes="Compare: find the gap, subtract. 40 − 25 = 15. Or count up from 25 to 40: 15 mL."),
        dict(prompt="Saad pours 3 bottles of water into a bucket. Each bottle has 2&nbsp;L. Find the total volume.", svg=bottles(3, "2 L"),
             work=fr("3 × 2 L = {B} L"), a="6 L",
             notes="3 equal groups of 2 L: we multiply. 2, 4, 6. 3 × 2 = 6 L."),
    ],
    wedo=[
        dict(prompt="Find the total volume of water.", svg=bk([60, 30], label_every=20, h=220, w=130),
             work=fr("60 mL + 30 mL = {B} mL"), a="90 mL"),
        dict(prompt="Find the total volume of milk.", svg=bottles(4, "5 L"), work=fr("4 × 5 L = {B} L"), a="20 L"),
        dict(prompt="Rashid has 70&nbsp;mL of water. He adds 15&nbsp;mL of juice. He drinks 50&nbsp;mL. How much is left?",
             work=frs("70 + 15 = {B} mL", "{B} − 50 = {B} mL"), a="85 mL; 85 − 50 = 35 mL", multistep=True),
        dict(prompt="30&nbsp;mL of juice is shared equally into 2 cups. How much is in each cup? Circle it.",
             work=mc(["15 mL", "60 mL", "28 mL"]), a="a) 15 mL (30 ÷ 2)"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the total volume of water.", svg=bk([30, 50], label_every=20, h=220, w=130),
             work=fr("30 mL + 50 mL = {B} mL"), a="80 mL"),
        dict(stars=1, prompt="How much more water is in A than in B?", svg=bk([70, 20], label_every=20, h=220, w=130),
             work=fr("70 mL − 20 mL = {B} mL"), a="50 mL"),
        dict(stars=1, wide=True, prompt="Find the total volume of milk.", svg=bottles(10, "2 L", w=56, h=124, gap=14, per=10, fs=22),
             work=fr("10 × 2 L = {B} L"), a="20 L"),
        dict(stars=2, prompt="A pitcher has 45&nbsp;mL. Ali adds 32&nbsp;mL. Add in columns.", svg=col_sum(45, 32), a="77 mL"),
        dict(stars=2, prompt="A spoon holds 5&nbsp;mL. Amal pours 5 spoons into the beaker. Draw a line to show the juice.",
             svg=beaker(None, label_every=20, h=220, w=130, write=True), work=fr("5 × 5 mL = {B} mL"), a="25 mL: a line at 25 mL"),
        dict(stars=2, prompt="Circle all that are equal to 20&nbsp;L.", work=choices(["4 × 5 L", "10 × 2 L", "15 L + 5 L", "30 L − 5 L"]),
             a="4 × 5 L, 10 × 2 L and 15 L + 5 L (30 L − 5 L = 25 L)"),
        dict(stars=3, prompt="Majid uses 15&nbsp;mL of juice and 68&nbsp;mL of water. He drinks 34&nbsp;mL. How much is left?",
             work=frs("15 + 68 = {B} mL", "{B} − 34 = {B} mL"), a="83 mL; 83 − 34 = 49 mL", multistep=True),
        dict(stars=3, prompt="A barrel has 12&nbsp;L of water. Omar uses 7&nbsp;L. Rain adds 6&nbsp;L. Hamad says: “Now it has 13&nbsp;L.” Circle True or False. Explain.",
             work=TF + frs("12 − 7 = {B} L", "{B} + 6 = {B} L"), a="False. 12 − 7 = 5, 5 + 6 = 11 L."),
    ],
    exit=[
        dict(wide=True, prompt="A has 50&nbsp;mL. B has 35&nbsp;mL. Find the total. Find the difference.",
             work=frs("Total: {B} mL", "Difference: {B} mL"), a="85 mL; 15 mL"),
        dict(wide=True, prompt="4 bottles hold 2&nbsp;L each. How much is there in all?", work=fr("4 × 2 L = {B} L"), a="8 L"),
    ],
)
L["student_intro"] = "In this lesson we will read scales. Then we add, subtract, multiply or divide volumes."
finish_warm(L, WARM4, "Give cubes for box 1, a big thermometer for box 2, ten rods for box 3 and a hundred square for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 4 · Step 8 · Four operations with volume and capacity"
L["guide_url"] = "https://drive.google.com/file/d/1-1Du9ih_-_A-SLJhEHBp7srdpqXaGN1Y/view"
L["guide"] = guide(
    one="Volumes can be added, subtracted, multiplied and shared like other numbers: read the scale first, then choose the operation: “To find the total volume, I add the volumes.”",
    dnm="read each scale first (what is each line worth?), then decide: total, difference, equal groups or share. Keep one unit (mL or L) on every answer.",
    model="Beakers marked in 10s, then base 10 to combine, bottles in equal groups, and a bar model for 2-step problems.",
    avoid="Converting between L and mL; comparing levels on different scales as if equal.",
    strands=["addition facts (fluency)", "temperature (last week)", "subtract tens (last term)", "count in 5s (last month)"],
    checks=["The beaker shows 40 mL.", "70 + 15 = 85.", "30 ÷ 2 = 15."],
    gate="if children cannot read the beaker, stop. Pour 50 mL and 20 mL into one pitcher, read the new level, then pour 10 mL away.",
    vocab=[("volume", "how much liquid is in a container"), ("total", "all of it added together"),
           ("difference", "how much more one has than the other")],
    words=["“Read the scale first. What is each line worth?”", "“Are we finding the total, the difference, or how much each?”",
           "“Which operation? Why that one?”", "“Say the number and the unit.”"],
    routine="Read the scale, say the amount, choose + − × or ÷, solve, say the answer with the unit.",
    route=["Read 2 beakers in 10s.", "Put together: add with base 10 (40 + 25).", "Difference: subtract or count up (40 − 25).",
           "Equal bottles: multiply (3 × 2 L).", "2 steps: add, then subtract (70 + 15 − 50).", "Share equally: divide (30 ÷ 2)."],
    ido_watch=["<b>Reads every line as 1:</b> “Count the lines in 10s: 10, 20, 30, 40.”", "<b>Adds for “how much more”:</b> “How much more means the difference. Subtract.”"],
    talk="Partner A reads the scale. Partner B says the operation and why. Together they solve and say the unit.",
    wedo_watch=["<b>Stops after 1 step (85 mL):</b> “Then what happens? He drinks 50 mL.”", "<b>Circles 60 mL:</b> “Share means each cup gets an equal part. Divide.”"],
    stuck="Give friendlier numbers on the same beaker (30 + 20), with base 10 for each amount, then return to the problem.",
    indep="Check every child's first ★ problem within 2 minutes. Read each problem aloud. 2-step problems have a grid to work on.",
    skip="Protect: read the scale, then add and subtract volumes. Leave the 2-step problems (★★★) until 1 step is secure.",
    exits=["85 mL and 15 mL.", "8 L (4 × 2)."],
    show="Show pitchers A 50 mL, B 20 mL, C 30 mL. “Can 2 children share the juice equally?” 100 ÷ 2 = 50 mL each: True.",
    stems="“To find the total volume, I add the volumes.” “The difference is ___ mL.” “There are ___ groups of ___, so I multiply.” “I share it into 2 equal parts, so ___ each.”",
    support="Measuring pitchers and water, base 10, bottles, a bar model mat, a number line to 100.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: volume, total and difference.",
                      point="Volume is how much liquid is in a container. We read the scale first. Then the question tells us what to do: total means put together (add), difference means compare (subtract).",
                      ell="Pour water into a beaker: “volume”. Pour 2 beakers together: “total”. Hold 2 beakers side by side: “difference”. Students echo.",
                      student="“The total is 65 mL. The difference is 15 mL.” Choral, partner, alone.",
                      tier2="Real beakers: read each one, then pour them together and read the total.",
                      watch="Children who write the number without a unit. Response: “Say the number and the unit: mL or L?”")

attach(L, {
    "prereq": [
        N("In this problem we read a beaker.", "The lines go up in 10s. The water is at the 4th line: 40 mL.",
          ["Count the lines in 10s.", "Stop at the water: 40 mL."], "Frame: “The beaker has ___ mL.”",
          "Point to each line and count in 10s.", "Writing 4. Response: “Each line is 10 mL.”", tools=[JUG(40)]),
        N("In this problem we add.", "70 + 10 = 80, then 5 more: 85.", ["Add the tens: 70 + 10 = 80.", "Add the ones: 85."],
          "Frame: “70 + 15 = ___.”", "Base 10: 7 tens, then 1 ten and 5 ones.", "Writing 75. Response: “Add the ten too.”", tools=[B10(70, 15)]),
        N("In this problem we halve 30.", "Share 30 into 2 equal parts: 15 each.", ["Share 3 tens: 1 ten each, 1 ten left.", "Swap it for 10 ones: 5 each. 15."],
          "Frame: “Half of 30 is ___.”", "Share 30 counters into 2 groups.", "Writing 10. Response: “Check: 10 + 10 is 20, not 30.”", tools=[CT(30)]),
    ],
    "ido": [
        N("In this problem we find the total.", "Put together: add. 40 + 25: 4 tens + 2 tens = 6 tens, and 5 ones: 65 mL.",
          ["Read A: 40 mL. Read B: 25 mL.", "Put together: add.", "40 + 25 = 65 mL."], "Frame: “To find the total volume, I add the volumes.”",
          "Base 10 for each beaker, then push them together.", "Writing 65 with no unit. Response: “Say the unit: mL.”",
          say="“Read the scale first. What is each line worth?”", tools=[JUG(65)]),
        N("In this problem we find the difference.", "How much more means compare: 40 − 25 = 15. Count up from 25 to 40: 5 to 30, 10 to 40: 15 mL.",
          ["Read both beakers.", "Compare: find the gap, subtract.", "40 − 25 = 15 mL."], "Frame: “The difference is ___ mL.”",
          "Hold the beakers side by side; count up from 25 to 40.", "Adding (65). Response: “How much more means the difference.”",
          tools=[BAR(40, [25, "?"])]),
        N("In this problem we multiply.", "3 bottles, 2 L in each: 3 equal groups of 2. 2, 4, 6: 6 L.",
          ["Count the bottles: 3.", "Each has 2 L.", "3 × 2 = 6 L."], "Frame: “There are 3 groups of 2, so I multiply.”",
          "Count in 2s, touching each bottle.", "Writing 5 (3 + 2). Response: “3 groups of 2 L. Count in 2s.”", tools=[CT(6)]),
    ],
    "wedo": [
        N("In this problem we find the total.", "60 + 30: 6 tens + 3 tens = 9 tens: 90 mL.", ["Read A: 60 mL.", "Read B: 30 mL.", "Add: 90 mL."],
          "Frame: “The total is ___ mL.”", "Base 10: 6 tens and 3 tens.", "Writing 30 (the difference). Response: “Put together: add.”", tools=[JUG(90)]),
        N("In this problem we multiply.", "4 bottles of 5 L: 4 equal groups of 5. 5, 10, 15, 20: 20 L.", ["Count the bottles: 4.", "Count in 5s: 20.", "20 L."],
          "Frame: “4 groups of 5 L is ___ L.”", "Count in 5s on fingers.", "Writing 9 (4 + 5). Response: “Count in 5s.”", tools=[EQG(4, 5)]),
        N("In this problem we do 2 steps.", "First he adds: 70 + 15 = 85 mL. Then he drinks: 85 − 50 = 35 mL. A bar model shows both steps.",
          ["Step 1: add 15 to 70: 85 mL.", "Step 2: take 50: 35 mL."], "Frame: “First ___. Then ___.”",
          "Bar model: 70 and 15 make the whole; then take 50 away.", "Stopping at 85. Response: “Then what happens? He drinks 50 mL.”",
          tools=[BAR(85, [50, "?"])]),
        N("In this problem we share equally.", "Share 30 mL into 2 equal parts: 15 mL each. 15 + 15 = 30 checks it.",
          ["Share means divide.", "30 ÷ 2 = 15.", "Circle a)."], "Frame: “I share it into 2 equal parts, so ___ each.”",
          "Share 30 counters into 2 cups.", "Circling 60 mL (doubling). Response: “Each cup gets less than the whole.”", tools=[CT(30)]),
    ],
    "youdo": [
        N("In this problem we find the total.", "30 + 50: 3 tens + 5 tens = 8 tens: 80 mL.", ["Read A and B.", "Add the volumes.", "Write the unit."],
          "Frame: “The total is ___ mL.”", "Base 10 for each beaker.", "Writing 20 (the difference). Response: “Put together: add.”",
          tell="“Read each scale first. Count in 10s.”", tools=[JUG(80)]),
        N("In this problem we find the difference.", "70 − 20 = 50 mL. A has 5 tens more.", ["Read A: 70 mL. Read B: 20 mL.", "Subtract: 70 − 20.", "50 mL."],
          "Frame: “A has ___ mL more than B.”", "Line up the beakers; count up from 20 to 70 in 10s.", "Adding (90). Response: “Compare: find the gap, subtract.”",
          tell="“Compare: find the gap, subtract.”", tools=[BAR(70, [20, "?"])]),
        N("In this problem we multiply.", "10 bottles of 2 L: count in 2s 10 times: 20 L.", ["Count the bottles: 10.", "Count in 2s: 20.", "20 L."],
          "Frame: “10 groups of 2 L is ___ L.”", "Count in 2s, touching each bottle.", "Writing 12 (10 + 2). Response: “10 groups of 2.”",
          tell="“Each bottle has 2 L. Count in 2s.”", tools=[EQG(10, 2)]),
        N("In this problem we add in columns.", "Ones first: 5 + 2 = 7. Then tens: 4 + 3 = 7. 77 mL.", ["Ones: 5 + 2 = 7.", "Tens: 4 + 3 = 7.", "77 mL."],
          "Frame: “Ones with ones, tens with tens.”", "Base 10 on a tens and ones mat.", "Adding across (4 + 5). Response: “Ones with ones.”",
          tell="“Start with the ones.”", tools=[B10(45, 32)]),
        N("In this problem we draw the level.", "5 spoons of 5 mL: 5, 10, 15, 20, 25 mL. The line goes halfway between 20 and 30.",
          ["5 × 5 = 25 mL.", "Find 20 and 30 on the beaker.", "Draw the line halfway: 25."], "Frame: “5 spoons of 5 mL is ___ mL.”",
          "Count in 5s on fingers, then point to the lines.", "Drawing the line at 5. Response: “5 spoons, not 1.”",
          tell="“25 is halfway between 20 and 30.”", tools=[JUG(25)]),
        N("In this problem we circle all that are 20 L.", "4 × 5 = 20, 10 × 2 = 20, 15 + 5 = 20, 30 − 5 = 25. 3 are 20 L.",
          ["Work out each one.", "Circle each one that is 20 L."], "Frame: “___ is equal to 20 L.”",
          "Work them out one at a time; cover the rest.", "Circling only 1. Response: “Check every one. There can be more than 1.”",
          tell="“Check every card.”", tools=[EQG(4, 5), EQG(10, 2), {"k": "numberline", "from": 0, "to": 30, "step": 5, "marks": [20, 25]}]),
        N("In this problem we do 2 steps.", "He makes 15 + 68 = 83 mL. He drinks 34: 83 − 34 = 49 mL.", ["Step 1: 15 + 68 = 83.", "Step 2: 83 − 34 = 49.", "49 mL."],
          "Frame: “First ___. Then ___.”", "Bar model: 15 and 68 make the whole; then take 34.", "Answering 83. Response: “He drinks some. Then what?”",
          tell="“Find the total first. Then take away.”", tools=[BAR(83, [34, "?"])]),
        N("In this problem we check Hamad.", "12 − 7 = 5 L left. Rain adds 6 L: 5 + 6 = 11 L, not 13.", ["12 − 7 = 5.", "5 + 6 = 11.", "Circle False."],
          "Frame: “Hamad is wrong. It has ___ L.”", "Bar model: take 7 from 12, then add 6.", "Circling True. Response: “Do each step. Check 12 − 7.”",
          tell="“Do 1 step at a time.”", reveals="Checks a 2-step answer.", tools=[{"k": "numberline", "from": 0, "to": 15, "jumps": [[12, 5, "−7"], [5, 11, "+6"]]}]),
    ],
    "exit": [
        N("In this problem we find the total and the difference.", "50 + 35 = 85 mL. 50 − 35 = 15 mL.", ["Add: 85 mL.", "Subtract: 15 mL."],
          "Read the question aloud.", "Read aloud; no prompting.", "Swapping the answers. Note it.", reveals="Chooses add or subtract.", tools=[BAR("?", [50, 35]), BAR(50, [35, "?"])]),
        N("In this problem we multiply.", "4 bottles of 2 L: 8 L.", ["4 × 2 = 8 L."], "Read the question aloud.",
          "Read aloud.", "Writing 6 (4 + 2). Note it.", reveals="Equal groups means multiply.", tools=[EQG(4, 2)]),
    ],
})

# 26 Nov (Tim): a visual / concrete support card on every problem and teacher wording + tools for each warm-up box.
from lessons import _gd  # noqa: E402


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def TOT(a, b):
    return S([f"Pour {a} mL into one measuring pitcher and {b} mL into another.", "Build each amount with base 10: tens and ones.", f"Pour them together. Read the pitcher: {a + b} mL."],
             [f"Draw a bar model: {a} and {b} are the parts.", f"Add tens, then ones: {a + b}."], f"“Total means put together. {a} mL and {b} mL make {a + b} mL.”", [JUG(a + b), BAR("?", [a, b])])


def DIF(a, b):
    return S([f"Fill one pitcher to {a} mL and one to {b} mL.", "Stand them side by side.", f"Count up from {b} to {a}: {a - b} mL."],
             ["Draw 2 bars, one under the other.", f"Ring the gap: {a} − {b} = {a - b}."], f"“How much more is the gap: {a - b} mL.”", [BAR(a, [b, "?"]), JUG(a)])


def MUL(n, each, u="L"):
    return S([f"Put out {n} bottles. Put {each} cubes by each (1 cube = 1 {u}).", f"Count in {each}s, touching each bottle: " + ", ".join(str(each * i) for i in range(1, n + 1)) + "."],
             [f"Draw {n} equal bars, write {each} in each.", f"Count in {each}s: {n * each} {u}."], f"“{n} groups of {each} {u} is {n * each} {u}.”",
             [EQG(n, each), {"k": "numberline", "from": 0, "to": n * each, "step": each, "jumps": [[each * i, each * (i + 1), f"+{each}"] for i in range(n)]}])


def TWO(a, b, c):
    t = a + b
    return S([f"Pour {a} mL and {b} mL into one pitcher: {t} mL.", f"Pour {c} mL out.", f"Read what is left: {t - c} mL."],
             [f"Draw a bar: {a} and {b} make {t}.", f"Under it draw {t}: {c} and the part left."], "“First put together. Then take away.”",
             [BAR(t, [a, b]), BAR(t, [c, "?"])])


SUP = {
    "prereq": [
        S(["Pour water into a measuring pitcher.", "Put a finger on each line from the bottom: 10, 20, 30, 40."], ["Draw the beaker. Write 10, 20, 30 ... on the lines.", "Mark the water at 40."], "“Each line is 10 mL.”", [JUG(40)]),
        S(["Build 70 with 7 rods and 15 with 1 rod and 5 cubes.", "Put the rods together: 8. Add the cubes: 85."], ["Draw a number line. Jump 10 from 70, then 5."], "“Add the tens, then the ones.”", [B10(70, 15), {"k": "bundles", "tens": 8, "ones": 5}]),
        S(["Take 3 ten rods. Share them onto 2 plates: 1 each, 1 left.", "Swap the last rod for 10 cubes: 5 each.", "Each plate: 15."], ["Draw a bar of 30 in 2 equal parts.", "Write 15 in each: 15 + 15 = 30."],
          "“Half of 30 is 15, because 15 + 15 = 30.”", [{"k": "equalgroups", "groups": 2, "each": 15, "total": 30}]),
    ],
    "ido": [TOT(40, 25), DIF(40, 25), MUL(3, 2)],
    "wedo": [TOT(60, 30), MUL(4, 5), TWO(70, 15, 50),
             S(["Pour 30 mL of water into 2 cups, a little at a time, until they match.", "Read each cup: 15 mL."], ["Draw a bar of 30 in 2 equal parts.", "15 + 15 = 30."],
               "“Share equally: each cup gets the same. Each part is less than the whole.”", [{"k": "equalgroups", "groups": 2, "each": 15, "total": 30}, BAR(30, [15, 15])])],
    "youdo": [TOT(30, 50), DIF(70, 20), MUL(10, 2),
              S(["Build 45 and 32 with rods and cubes.", "Put the cubes together: 7 ones. The rods: 7 tens.", "77 mL."], ["Write 45 over 32 in columns.", "Ones first, then tens."], "“Ones with ones, tens with tens.”",
                [B10(45, 32), JUG(77)]),
              S(["Pour 5 spoons of 5 mL into a pitcher.", "Count in 5s: 5, 10, 15, 20, 25.", "Read the pitcher: halfway between 20 and 30."], ["Count up the beaker lines: 20, then halfway to 30.", "Draw the line at 25."],
                "“5 groups of 5 mL is 25 mL.”", [JUG(25), {"k": "numberline", "from": 0, "to": 30, "step": 5, "jumps": [[5 * i, 5 * i + 5, "+5"] for i in range(5)]}]),
              S(["Make each card with cubes (1 cube = 1 L).", "Count each pile: 20, 20, 20, 25."], ["Write the answer under each card.", "Circle every 20."], "“There can be more than 1 way to make 20 L.”",
                [EQG(4, 5), EQG(10, 2)]),
              TWO(15, 68, 34),
              S(["Make 12 cubes (1 cube = 1 L).", "Take 7 away: 5. Add 6: 11.", "11, not 13."], ["Draw a number line: jump back 7 from 12, then on 6.", "Land on 11."], "“Do each step in order and check.”",
                [{"k": "numberline", "from": 0, "to": 15, "jumps": [[12, 5, "−7"], [5, 11, "+6"]]}])],
    "exit": [S(["Fill pitcher A to 50 mL and pitcher B to 35 mL.", "Pour them together: 85 mL.", "Stand them side by side: the gap is 15 mL."], ["Draw a bar model for the total.", "Draw 2 bars for the difference."],
               "“Put together: add. Difference: subtract.”", [BAR("?", [50, 35]), BAR(50, [35, "?"])]),
             MUL(4, 2)],
}
for sec in SUP:
    assert len(SUP[sec]) == len(L[sec]), sec
    for p, c in zip(L[sec], SUP[sec]): p["guide"] = p["guide"] + c

L["warm4_guides"] = [
    _gd(intro="In this box we add 8 and 7.", steps=["Start at 8.", "Make 10: 8 + 2.", "5 more: 15."], point="8 + 7 is 10 + 5: we move 2 to make a ten.",
        ell="Frame: “8 + 7 = 15.”", tier2="Give 2 ten frames and counters.", watch="Answering 14. Response: “Start at 8, count on 7.”", tools=[{"k": "tenframe", "count": 8, "count2": 7}],
        support=dict(concrete=["Put 8 counters in a ten frame.", "Add 7: 2 fill the frame, 5 go in the next.", "1 ten and 5: 15."], visual=["Draw a number line 8 to 15.", "Jump 2 to 10, then 5 to 15."],
                     say="“Fill the ten first, then count the rest.”", tools=[{"k": "tenframe", "count": 8, "count2": 7}, {"k": "numberline", "from": 7, "to": 16, "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}])),
    _gd(intro="In this box we read a thermometer.", steps=["Find the top of the red line.", "Count the lines in 10s: 10, 20, 30.", "Write 30."], point="Each numbered line is 10 degrees more; the red line stops at 30.",
        ell="Frame: “It is 30 degrees.”", tier2="Use a big paper thermometer with a slider.", watch="Writing 3. Response: “Each line is 10.”",
        tools=[{"k": "numberline", "from": 0, "to": 50, "step": 10, "marks": [30]}],
        support=dict(concrete=["Hold a paper thermometer upright.", "Slide a ribbon up to 30.", "Count the lines in 10s."], visual=["Draw a number line going up: 0 to 50 in 10s.", "Mark 30."],
                     say="“A thermometer is a number line standing up.”", tools=[{"k": "numberline", "from": 0, "to": 50, "step": 10, "marks": [30]}])),
    _gd(intro="In this box we take 3 tens from 6 tens.", steps=["60 is 6 tens.", "Take away 3 tens.", "3 tens: 30."], point="6 tens take away 3 tens is 3 tens, like 6 − 3 = 3.",
        ell="Frame: “60 − 30 = 30.”", tier2="Give 6 ten rods.", watch="Writing 3. Response: “3 tens: how much is that?”", tools=[{"k": "bundles", "tens": 6, "ones": 0}],
        support=dict(concrete=["Lay down 6 ten rods: 60.", "Take away 3 rods.", "Count the rods left in 10s: 30."], visual=["Draw a number line in 10s.", "Jump back 30 from 60."],
                     say="“6 − 3 = 3, so 6 tens − 3 tens = 3 tens.”", tools=[{"k": "bundles", "tens": 6, "ones": 0}, {"k": "numberline", "from": 0, "to": 70, "step": 10, "jumps": [[60, 30, "−30"]]}])),
    _gd(intro="In this box we count in 5s.", steps=["Read 5, 10, 15.", "5 more is 20."], point="Counting in 5s adds 5 each time: the ones digit goes 5, 0, 5, 0.",
        ell="Count aloud together with a clap on each number.", tier2="Show 5 fingers for each count.", watch="Writing 16. Response: “Count 5 more.”",
        tools=[{"k": "hundred", "multiples": 5}],
        support=dict(concrete=["Hold up hands: 5 fingers for each count.", "Count the hands: 5, 10, 15, 20."], visual=["Shade every 5th number on a 100 square.", "Read the shaded numbers."],
                     say="“Each hand is 5 more.”", tools=[{"k": "hundred", "multiples": 5}, {"k": "numberline", "from": 0, "to": 25, "step": 5, "jumps": [[15, 20, "+5"]]}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Word problems with liquid volumes are Grade 3 (3.MD.A.2)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 7 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 8, 'count2': 7}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30 °C', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'marks': [30]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 60 − 30 with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[15, 20, 25], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'hundred', 'multiples': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[39, 40, 41], answer=40, correct_when='Shows 40 (the number cards): 40 mL', tool={'k': 'jug', 'value': 40, 'max': 100, 'step': 10, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 70 + 15 with your number cards.', choices=[84, 85, 86], answer=85, correct_when='Shows 85 (the number cards): 85', tool={'k': 'bundles', 'tens': 8, 'ones': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 30 ÷ 2 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'counters', 'n': 30, 'color': 'yellow'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[64, 65, 66], answer=65, correct_when='Shows 65 (the number cards): 65 mL', tool={'k': 'jug', 'value': 65, 'max': 100, 'step': 10, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15 mL', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 40, 'parts': [25, '?'], 'unit': 'mL'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 L', tool={'k': 'counters', 'n': 6, 'color': 'yellow'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[89, 90, 91], answer=90, correct_when='Shows 90 (the number cards): 90 mL', tool={'k': 'jug', 'value': 90, 'max': 100, 'step': 10, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[19, 20, 21], answer=20, correct_when='Shows 20 (the number cards): 20 L', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': 20, 'item': 'liters'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '70 + 15 = ___ mL.', 'choices': [84, 85, 86], 'answer': 85, 'card': 'number'}, {'prompt': '___ − 50 = ... mL.', 'choices': [84, 85, 86], 'answer': 85, 'card': 'number'}, {'prompt': '85 − 50 = ___ mL.', 'choices': [34, 35, 36], 'answer': 35, 'card': 'number'}], correct_when='Says 85, 85, 50 and 35 (or holds up the cards): 85 mL; 85 − 50 = 35 mL', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 85, 'parts': [50, '?'], 'unit': 'mL'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['15 mL', '60 mL', '28 mL'], answer='15 mL', correct_when='Points to or taps 15 mL: a) 15 mL (30 ÷ 2)', tool={'k': 'counters', 'n': 30, 'color': 'yellow'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[79, 80, 81], answer=80, correct_when='Shows 80 (the number cards): 80 mL', tool={'k': 'jug', 'value': 80, 'max': 100, 'step': 10, 'unit': 'ml'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[49, 50, 51], answer=50, correct_when='Shows 50 (the number cards): 50 mL', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 70, 'parts': [20, '?'], 'unit': 'mL'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[19, 20, 21], answer=20, correct_when='Shows 20 (the number cards): 20 L', tool={'k': 'equalgroups', 'groups': 10, 'each': 2, 'total': 20, 'item': 'liters'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[76, 77, 78], answer=77, correct_when='Shows 77 (the number cards): 77 mL', tool={'k': 'jug', 'value': 77, 'max': 100, 'step': 10, 'unit': 'ml'}),
        dict(mode='build', prompt='Use water in the pitcher to show the juice.', correct_when='Builds it: 25 mL: a line at 25 mL', tool={'k': 'jug', 'value': 25, 'max': 100, 'step': 10, 'unit': 'ml'}),
        dict(mode='point', prompt='Point to all that are equal to 20 L.', correct_when='Points to 4 × 5 L, 10 × 2 L and 15 L + 5 L (30 L − 5 L = 25 L)', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': 20, 'item': 'liters'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '15 + 68 = ___ mL.', 'choices': [82, 83, 84], 'answer': 83, 'card': 'number'}, {'prompt': '___ − 34 = ... mL.', 'choices': [82, 83, 84], 'answer': 83, 'card': 'number'}, {'prompt': '83 − 34 = ___ mL.', 'choices': [48, 49, 50], 'answer': 49, 'card': 'number'}], correct_when='Says 83, 83, 34 and 49 (or holds up the cards): 83 mL; 83 − 34 = 49 mL', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 83, 'parts': [34, '?'], 'unit': 'mL'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 12 − 7 = 5, 5 + 6 = 11 L.', tool={'k': 'numberline', 'from': 0, 'to': 15, 'jumps': [[12, 5, '−7'], [5, 11, '+6']]}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Total: ___ mL.', 'choices': [84, 85, 86], 'answer': 85, 'card': 'number'}, {'prompt': 'Difference: ___ mL.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 85 and 15 (or holds up the cards): 85 mL; 15 mL', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [50, 35], 'unit': 'mL'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8 L', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': 8, 'item': 'liters'}),
    ],
})

# ---------- L3 word problems (Tim, 11 Dec): Read, Circle, Draw, Write, Solve; G1 reads as a class echo ----------
import defs._wordprob as WP  # noqa: E402
_g = "g1"
WP.rcdws(L, {"wedo": [None, None, None, ("Equal groups", "30 ÷ 2 = ? · ? = 15")]}, {
    ("wedo", 2): dict(steps=WP.two(_g, "70, 15 and 50", "Put together", "70 + 15 = 85", "Take away", "85 − 50 = 35", "Point to 85 in both bars.")),
    ("youdo", 6): dict(steps=WP.two(_g, "15, 68 and 34", "Put together", "15 + 68 = 83", "Take away", "83 − 34 = 49", "Point to 83 in both bars.")),
    ("exit", 0): dict(steps=WP.R(_g, "50 mL and 35 mL", "Draw a Put together bar.", "Total: 50 + 35 = 85.", "Draw a Compare bar.",
                                 "Difference: 50 − 35 = 15.", "Why? Point to the whole, then the gap.")),
}, g=_g)
WP.learn(L, _g, "Read each scale first.<br>Read, Circle, Draw, Write, Solve.<br>Difference: subtract. Share equally: divide.")
WP.vpics(L)
