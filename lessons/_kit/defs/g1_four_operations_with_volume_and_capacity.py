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

JUG = lambda v, mx=100, st=10: {"k": "jug", "value": v, "max": mx, "step": st, "unit": "ml"}
B10 = lambda a, b: {"k": "column", "op": "+", "a": a, "b": b}
BAR = lambda w, p: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": p, "unit": "mL"}
CT = lambda n: {"k": "counters", "n": n, "color": "yellow"}

WARM4 = [
    calc("8 + 7 =", "15", "Addition facts", "fluency"),
    Wm(wq("Read the thermometer.", thermo(50, 5, 10, value=30, h=260)) + fr("{B} °C"), "30 °C", "Read the thermometer.", "Temperature", "last week"),
    calc("5 × 4 =", "20", "Multiplication", "last month"),
    calc("64 − 30 =", "34", "Subtract tens", "last term"),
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
        rule="Read each scale first. Total: add. Difference: subtract. Equal groups: multiply. Share equally: divide.",
        stem="To find the total volume, I add the volumes. The difference is ___ mL.",
    ),
    ido=[
        dict(prompt="Find the total volume of water.", svg=bk([40, 25], label_every=20, h=220, w=130),
             work=fr("40 mL + 25 mL = {B} mL"), a="65 mL",
             notes="A has 40 mL. B has 25 mL. Total means add: 4 tens and 2 tens are 6 tens, and 5 ones: 65 mL."),
        dict(prompt="How much more water is in A than in B?", svg=bk([40, 25], label_every=20, h=220, w=130),
             work=fr("40 mL − 25 mL = {B} mL"), a="15 mL",
             notes="How much more means the difference: subtract. 40 − 25 = 15. Or count up from 25 to 40: 15 mL."),
        dict(prompt="Sam pours 3 bottles of water into a bucket. Each bottle has 2&nbsp;L.", svg=bottles(3, "2 L"),
             work=fr("3 × 2 L = {B} L"), a="6 L",
             notes="3 equal groups of 2 L: we multiply. 2, 4, 6. 3 × 2 = 6 L."),
    ],
    wedo=[
        dict(prompt="Find the total volume of water.", svg=bk([60, 30], label_every=20, h=220, w=130),
             work=fr("60 mL + 30 mL = {B} mL"), a="90 mL"),
        dict(prompt="Find the total volume of milk.", svg=bottles(4, "5 L"), work=fr("4 × 5 L = {B} L"), a="20 L"),
        dict(prompt="Ron has 70&nbsp;mL of water. He adds 15&nbsp;mL of juice. He drinks 50&nbsp;mL. How much is left?",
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
        dict(stars=2, prompt="A jug has 45&nbsp;mL. Ali adds 32&nbsp;mL. Add in columns.", svg=col_sum(45, 32), a="77 mL"),
        dict(stars=2, prompt="A spoon holds 5&nbsp;mL. Ann pours 5 spoons into the beaker. Draw a line to show the juice.",
             svg=beaker(None, label_every=20, h=220, w=130, write=True), work=fr("5 × 5 mL = {B} mL"), a="25 mL: a line at 25 mL"),
        dict(stars=2, prompt="Circle all that are equal to 20&nbsp;L.", work=choices(["4 × 5 L", "10 × 2 L", "15 L + 5 L", "30 L − 5 L"]),
             a="4 × 5 L, 10 × 2 L and 15 L + 5 L (30 L − 5 L = 25 L)"),
        dict(stars=3, prompt="Max uses 15&nbsp;mL of juice and 68&nbsp;mL of water. He drinks 34&nbsp;mL. How much is left?",
             work=frs("15 + 68 = {B} mL", "{B} − 34 = {B} mL"), a="83 mL; 83 − 34 = 49 mL", multistep=True),
        dict(stars=3, prompt="A barrel has 12&nbsp;L of water. Omar uses 7&nbsp;L. Rain adds 6&nbsp;L. Tiny says: “Now it has 13&nbsp;L.” Circle True or False. Explain.",
             work=TF + frs("12 − 7 = {B} L", "{B} + 6 = {B} L"), a="False. 12 − 7 = 5, 5 + 6 = 11 L."),
    ],
    exit=[
        dict(wide=True, prompt="A has 40&nbsp;mL. B has 25&nbsp;mL. Find the total. Find the difference.",
             work=frs("Total: {B} mL", "Difference: {B} mL"), a="65 mL; 15 mL"),
        dict(wide=True, prompt="4 bottles hold 2&nbsp;L each. How much is there in all?", work=fr("4 × 2 L = {B} L"), a="8 L"),
    ],
)
L["student_intro"] = "In this lesson we will read scales. Then we add, subtract, multiply or divide volumes."
finish_warm(L, WARM4, "Give cubes for box 1, a big thermometer for box 2, counters for box 3 and base 10 for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 4 · Step 8 · Four operations with volume and capacity"
L["guide_url"] = "https://drive.google.com/file/d/1-1Du9ih_-_A-SLJhEHBp7srdpqXaGN1Y/view"
L["guide"] = guide(
    one="Volumes can be added, subtracted, multiplied and shared like other numbers: read the scale first, then choose the operation: “To find the total volume, I add the volumes.”",
    dnm="read each scale first (what is each line worth?), then decide: total, difference, equal groups or share. Keep one unit (mL or L) on every answer.",
    model="Beakers marked in 10s, then base 10 to combine, bottles in equal groups, and a bar model for 2-step problems.",
    avoid="Converting between L and mL; comparing levels on different scales as if equal.",
    strands=["addition facts (fluency)", "temperature (last week)", "multiplication (last month)", "subtract tens (last term)"],
    checks=["The beaker shows 40 mL.", "70 + 15 = 85.", "30 ÷ 2 = 15."],
    gate="if children cannot read the beaker, stop. Pour 50 mL and 20 mL into one jug, read the new level, then pour 10 mL away.",
    vocab=[("volume", "how much liquid is in a container"), ("total", "all of it added together"),
           ("difference", "how much more one has than the other")],
    words=["“Read the scale first. What is each line worth?”", "“Are we finding the total, the difference, or how much each?”",
           "“Which operation? Why that one?”", "“Say the number and the unit.”"],
    routine="Read the scale, say the amount, choose + − × or ÷, solve, say the answer with the unit.",
    route=["Read 2 beakers in 10s.", "Total: add with base 10 (40 + 25).", "Difference: subtract or count up (40 − 25).",
           "Equal bottles: multiply (3 × 2 L).", "2 steps: add, then subtract (70 + 15 − 50).", "Share equally: divide (30 ÷ 2)."],
    ido_watch=["<b>Reads every line as 1:</b> “Count the lines in 10s: 10, 20, 30, 40.”", "<b>Adds for “how much more”:</b> “How much more means the difference. Subtract.”"],
    talk="Partner A reads the scale. Partner B says the operation and why. Together they solve and say the unit.",
    wedo_watch=["<b>Stops after 1 step (85 mL):</b> “Then what happens? He drinks 50 mL.”", "<b>Circles 60 mL:</b> “Share means each cup gets an equal part. Divide.”"],
    stuck="Give friendlier numbers on the same beaker (30 + 20), with base 10 for each amount, then return to the problem.",
    indep="Check every child's first ★ problem within 2 minutes. Read each problem aloud. 2-step problems have a grid to work on.",
    skip="Protect: read the scale, then add and subtract volumes. Leave the 2-step problems (★★★) until 1 step is secure.",
    exits=["65 mL and 15 mL.", "8 L (4 × 2)."],
    show="Show jugs A 50 mL, B 20 mL, C 30 mL. “Can 2 children share the juice equally?” 100 ÷ 2 = 50 mL each: True.",
    stems="“To find the total volume, I add the volumes.” “The difference is ___ mL.” “There are ___ groups of ___, so I multiply.” “I share it into 2 equal parts, so ___ each.”",
    support="Measuring jugs and water, base 10, bottles, a bar model mat, a number line to 100.",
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
        N("In this problem we find the total.", "Total means add. 40 + 25: 4 tens + 2 tens = 6 tens, and 5 ones: 65 mL.",
          ["Read A: 40 mL. Read B: 25 mL.", "Total means add.", "40 + 25 = 65 mL."], "Frame: “To find the total volume, I add the volumes.”",
          "Base 10 for each beaker, then push them together.", "Writing 65 with no unit. Response: “Say the unit: mL.”",
          say="“Read the scale first. What is each line worth?”", tools=[JUG(65)]),
        N("In this problem we find the difference.", "How much more means compare: 40 − 25 = 15. Count up from 25 to 40: 5 to 30, 10 to 40: 15 mL.",
          ["Read both beakers.", "How much more: subtract.", "40 − 25 = 15 mL."], "Frame: “The difference is ___ mL.”",
          "Hold the beakers side by side; count up from 25 to 40.", "Adding (65). Response: “How much more means the difference.”",
          tools=[BAR(40, [25, "?"])]),
        N("In this problem we multiply.", "3 bottles, 2 L in each: 3 equal groups of 2. 2, 4, 6: 6 L.",
          ["Count the bottles: 3.", "Each has 2 L.", "3 × 2 = 6 L."], "Frame: “There are 3 groups of 2, so I multiply.”",
          "Count in 2s, touching each bottle.", "Writing 5 (3 + 2). Response: “3 groups of 2 L. Count in 2s.”", tools=[CT(6)]),
    ],
    "wedo": [
        N("In this problem we find the total.", "60 + 30: 6 tens + 3 tens = 9 tens: 90 mL.", ["Read A: 60 mL.", "Read B: 30 mL.", "Add: 90 mL."],
          "Frame: “The total is ___ mL.”", "Base 10: 6 tens and 3 tens.", "Writing 30 (the difference). Response: “Total means add.”", tools=[JUG(90)]),
        N("In this problem we multiply.", "4 bottles of 5 L: 4 equal groups of 5. 5, 10, 15, 20: 20 L.", ["Count the bottles: 4.", "Count in 5s: 20.", "20 L."],
          "Frame: “4 groups of 5 L is ___ L.”", "Count in 5s on fingers.", "Writing 9 (4 + 5). Response: “Count in 5s.”"),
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
          "Frame: “The total is ___ mL.”", "Base 10 for each beaker.", "Writing 20 (the difference). Response: “Total means add.”",
          tell="“Read each scale first. Count in 10s.”", tools=[JUG(80)]),
        N("In this problem we find the difference.", "70 − 20 = 50 mL. A has 5 tens more.", ["Read A: 70 mL. Read B: 20 mL.", "Subtract: 70 − 20.", "50 mL."],
          "Frame: “A has ___ mL more than B.”", "Line up the beakers; count up from 20 to 70 in 10s.", "Adding (90). Response: “How much more: subtract.”",
          tell="“How much more means subtract.”", tools=[BAR(70, [20, "?"])]),
        N("In this problem we multiply.", "10 bottles of 2 L: count in 2s 10 times: 20 L.", ["Count the bottles: 10.", "Count in 2s: 20.", "20 L."],
          "Frame: “10 groups of 2 L is ___ L.”", "Count in 2s, touching each bottle.", "Writing 12 (10 + 2). Response: “10 groups of 2.”",
          tell="“Each bottle has 2 L. Count in 2s.”"),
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
          tell="“Check every card.”"),
        N("In this problem we do 2 steps.", "He makes 15 + 68 = 83 mL. He drinks 34: 83 − 34 = 49 mL.", ["Step 1: 15 + 68 = 83.", "Step 2: 83 − 34 = 49.", "49 mL."],
          "Frame: “First ___. Then ___.”", "Bar model: 15 and 68 make the whole; then take 34.", "Answering 83. Response: “He drinks some. Then what?”",
          tell="“Find the total first. Then take away.”", tools=[BAR(83, [34, "?"])]),
        N("In this problem we check Tiny.", "12 − 7 = 5 L left. Rain adds 6 L: 5 + 6 = 11 L, not 13.", ["12 − 7 = 5.", "5 + 6 = 11.", "Circle False."],
          "Frame: “Tiny is wrong. It has ___ L.”", "Bar model: take 7 from 12, then add 6.", "Circling True. Response: “Do each step. Check 12 − 7.”",
          tell="“Do 1 step at a time.”", reveals="Checks a 2-step answer."),
    ],
    "exit": [
        N("In this problem we find the total and the difference.", "40 + 25 = 65 mL. 40 − 25 = 15 mL.", ["Add: 65 mL.", "Subtract: 15 mL."],
          "Read the question aloud.", "Read aloud; no prompting.", "Swapping the answers. Note it.", reveals="Chooses add or subtract."),
        N("In this problem we multiply.", "4 bottles of 2 L: 8 L.", ["4 × 2 = 8 L."], "Read the question aloud.",
          "Read aloud.", "Writing 6 (4 + 2). Note it.", reveals="Equal groups means multiply."),
    ],
})
