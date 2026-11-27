"""Kindergarten · Find a quarter of a quantity (support block).
Sources: WRM Y1 Summer Block 2 (Fractions) Step 8 teaching slides, worksheet, answers, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). A quarter of an amount: share the whole equally into 4 groups and take 1 group; link to
halving twice; the reverse (a quarter is 2, so the whole is 8). No fraction notation (WRM: not written yet). Pictures
are our own: 4 big plates, counters, a bar model in 4 equal parts. Year build yb38 (24 Nov)."""
from defs._yb38 import (N, attach, finish_warm, guide, gd, vis, big, fr, choices, TF, wq, Wm, nc, labeled, towers, cbar,
                        plates4, loose, square_grid, rect_parts, domino, group, svg)
from defs._k_w09 import trk

QOF = lambda n: fr(f"A quarter of {n} is {{B}}.")
YN = choices(["yes", "no"])

WARM4 = [
    Wm(wq("Subtract.", towers(5, s=40), "5 − 1 = {B}"), "4", "5 cubes. Take away 1. 5 − 1 = ___", "Subtract within 5", "fluency"),
    Wm(wq("Circle the smaller number.", None) + choices(["12", "8"]), "8", "Circle the smaller number: 12 or 8.", "Compare", "last term"),
    Wm(wq("Count on.", group("star", 6, s=42, per=3), "6 + 2 = {B}"), "8", "6 stars and 2 more. 6 + 2 = ___", "Add", "last month"),
    Wm(wq("Complete.", domino(3, 3), "Double 3 is {B}."), "6", "Double 3 is ___.", "Doubles", "last week"),
]

L = dict(
    id="K_Find_a_quarter_of_a_quantity", warm_h=30, check_h=48,
    tools=["equalgroups", "counters", "barmodel"],
    grade="Kindergarten",
    title="Find a quarter of a quantity",
    ican="I can share into 4 equal groups. I can find a quarter.",
    ccss="K.OA.A.3 (readiness), 1.G.A.3 (readiness)",
    wrm="WRM Year 1 · Summer Block 2 · Step 8",
    prereq=[
        dict(q=wq("Circle the shape with a quarter shaded.", labeled([square_grid(2, 2, shaded=(0,), s=80), rect_parts([1, 1], shaded=(0,), w=80, h=80)], gap=30))
             + choices(["A", "B"]), a="A", slide="Which shape shows a quarter: 4 equal parts, 1 shaded?"),
        dict(q=wq("Find half of 8.", nc(svg.side_by_side(loose(4, s=30, per=2), loose(4, s=30, per=2), gap=40)), "{B}"),
             a="4", slide="Share 8 into 2 equal groups. Half of 8 is ___."),
        dict(q=wq("How many altogether?", loose(12, s=30, per=6), "{B}"), a="12", slide="Count all the counters."),
    ],
    intro=dict(
        vocab=[("quarter", "1 of 4 equal groups"), ("share", "give 1 to each group, again and again"), ("altogether", "all of them: the whole")],
        svg=plates4([3, 3, 3, 3], r=52, s=30),
        rule="To find a quarter, share the whole into 4 equal groups. Take 1 group.",
        stem="There are ___ altogether. There are ___ in each group. A quarter of ___ is ___.",
    ),
    ido=[
        dict(prompt="Complete the sentence.", svg=plates4([3, 3, 3, 3]),
             work=QOF(12), a="3 (3 in each group)",
             notes="There are 12 altogether. 12 shared into 4 equal groups: 3 in each. 1 group is a quarter: 3."),
        dict(prompt="Halve, then halve again.", svg=cbar(4, whole=8, num=[2, 2, 2, 2]),
             work=QOF(8), a="2 (half of 8 is 4, half of 4 is 2)",
             notes="Half of 8 is 4. Half of 4 is 2. So a quarter of 8 is 2."),
    ],
    wedo=[
        dict(prompt="Complete the sentence.", svg=plates4([4, 4, 4, 4]), work=QOF(16), a="4"),
        dict(prompt="Share 8 counters. Draw them on the plates.", svg=nc(svg.stack(loose(8, s=34, per=8), plates4([0] * 4, empty=True), gap=20)),
             work=QOF(8), a="2 on each plate. A quarter of 8 is 2."),
        dict(prompt="Tiny says: “A quarter of 12 is 12.” Circle True or False.", svg=plates4([3, 3, 3, 3]),
             work=TF + QOF(12), a="False. A quarter of 12 is 3."),
        dict(prompt="Complete the sentence.", svg=cbar(4, whole=20, num=[5, None, None, None]), work=QOF(20), a="5"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the sentence.", svg=plates4([1, 1, 1, 1]), work=QOF(4), a="1"),
        dict(stars=1, prompt="Complete the sentence.", svg=plates4([2, 2, 2, 2]), work=fr("There are {B} in each group."), a="2"),
        dict(stars=1, prompt="Are the 4 groups equal? Circle yes or no.", svg=plates4([1, 3, 1, 3]), work=YN, a="no (1, 3, 1, 3)"),
        dict(stars=2, prompt="Share 12 counters. Draw them on the plates.", svg=nc(svg.stack(loose(12, s=30, per=12), plates4([0] * 4, empty=True), gap=20)),
             work=QOF(12), a="3 on each plate. A quarter of 12 is 3."),
        dict(stars=2, prompt="Complete the sentence.", svg=cbar(4, whole=16, num=[4, None, None, None]), work=QOF(16), a="4"),
        dict(stars=2, prompt="Circle a quarter of the apples.", svg=plates4([2, 2, 2, 2], kind="apple", s=36), work=QOF(8), a="Circle 1 plate (2 apples). 2."),
        dict(stars=3, prompt="A quarter is 2. How many altogether?", svg=plates4([2, 0, 0, 0], ghost=0), work=fr("There are {B} altogether."), a="8"),
        dict(stars=3, prompt="Complete the sentences.", svg=loose(12, s=34, per=6), work=fr("Half of 12 is {B}.") + QOF(12), a="6. 3."),
    ],
    exit=[
        dict(wide=True, prompt="Share 8 into 4 equal groups.", svg=nc(svg.stack(loose(8, s=34, per=8), plates4([0] * 4, empty=True, r=54), gap=16)),
             work=QOF(8), a="2"),
        dict(wide=True, prompt="A quarter is 5. How many altogether?", svg=plates4([5, 0, 0, 0], ghost=0, r=58, s=28),
             work=fr("There are {B} altogether."), a="20"),
    ],
)
L["student_intro"] = "In this lesson we will find a quarter. We share into 4 equal groups. 1 group is a quarter."
finish_warm(L, WARM4, "Give cubes for boxes 1 and 3, number cards for box 2 and dominoes for box 4.")

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 2 · Step 8 · Find a quarter of a quantity"
L["guide_url"] = "https://drive.google.com/file/d/19FTWV8lKZ3QoT3GszHLwo0RJ-btPUhxO/view"
L["guide"] = guide(
    one="A quarter of an amount is what is in 1 group when we share the whole equally into 4 groups: “A quarter of 12 is 3.”",
    dnm="the groups must be equal, and a quarter is ONE group, not all 4. Share 1 at a time until none are left.",
    model="4 real plates (or hoops): share counters one by one; then a bar in 4 equal parts.",
    avoid="Writing the fraction in numbers; amounts that do not share into 4.",
    strands=["subtract within 5 (fluency)", "compare (last term)", "add (last month)", "doubles (last week)"],
    checks=["A quarter of a shape: 4 equal parts, 1 shaded.", "Half of 8 is 4.", "Count 12 altogether."],
    gate="if sharing equally is not secure, run the pre-teach: 16 bean bags into 4 hoops, 1 at a time, before any writing.",
    vocab=[("quarter", "1 of 4 equal groups"), ("share", "give 1 to each group, again and again"), ("altogether", "all of them: the whole")],
    words=["“How many are there altogether?”", "“Share them equally into 4 groups.”", "“1 group out of 4: that is a quarter. How many is it?”"],
    routine="Share it, check it, take 1 group, say the stem.",
    route=["Count the whole amount.", "Share into 4 groups, 1 at a time.", "Check every group is the same.", "Take 1 group: a quarter.",
           "Say “A quarter of ___ is ___.”", "Link: halve, then halve again. Then the reverse (a quarter is 2, the whole is 8)."],
    ido_watch=["<b>Gives all 4 groups (12):</b> “A quarter is only 1 of the 4 groups. Point to one.”",
               "<b>Shares into 2:</b> “Quarter means 4 equal groups. Count the plates.”"],
    talk="Partner A shares the counters onto 4 plates. Partner B checks they are equal and says the stem. Swap.",
    wedo_watch=["<b>Unequal groups when drawing:</b> “Give 1 to each plate, then go again.”", "<b>Agrees with Tiny (12):</b> “Point to 1 group. How many?”"],
    stuck="Use 4 small numbers first (4, then 8) with real counters and plates.",
    indep="Check every student's first ★ problem within 2 minutes. Counters and 4 paper plates on each table. Read each question aloud.",
    skip="Protect: share into 4 equal groups, take 1, say the stem. Leave the reverse (★★★) until sharing is secure.",
    exits=["2: shares 8 into 4 and takes 1 group.", "20: a quarter is 5, so 4 groups of 5."],
    show="Share 12 counters onto 4 plates on the board. “Where is a quarter? A quarter of 12 is ___?” (3)",
    stems="“There are ___ altogether.” “There are ___ in each group.” “A quarter of ___ is ___.”",
    support="Counters, 4 paper plates or hoops, a strip folded into 4.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: quarter, share, altogether.",
                      point="Sharing equally into 4 groups makes quarters: each group is a quarter of the whole.",
                      ell="Hold up 4 fingers: “4 equal groups.” Fold down 3: “1 group is a quarter.” Students copy.",
                      student="“A quarter of 12 is 3.” Rehearse: choral, partner, on your own.",
                      tier2="Students deal counters onto 4 plates: “1 for you, 1 for you ...” until none are left.",
                      watch="Students who say all 4 groups. Response: “A quarter is 1 group.”")

EG = lambda each, kind="counters": {"k": "equalgroups", "groups": 4, "each": each, "total": 4 * each, "item": kind}
BM = lambda w, p: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": [p] * 4}
attach(L, {
    "prereq": [
        N("In this problem we find a quarter of a shape.", "A quarter is 1 of 4 equal parts.", ["Count the parts.", "Find 4 equal parts.", "Circle A."],
          "Frame: “A has 4 equal parts.”", "Fold paper into 4.", "Circling B (2 parts). Response: “Count the parts.”", tools=[{"k": "fractionbar", "den": 4, "shaded": 1}]),
        N("In this problem we find half of 8.", "2 equal groups of 4.", ["Count 1 group: 4.", "Write 4."], "Frame: “Half of 8 is 4.”",
          "Share 8 cubes onto 2 plates.", "Writing 8. Response: “Only 1 group.”", tools=[{"k": "equalgroups", "groups": 2, "each": 4, "total": 8}]),
        N("In this problem we count all the counters.", "Altogether means all of them: the whole.", ["Count the top row.", "Count on.", "Write 12."],
          "Frame: “There are 12 altogether.”", "Touch each one.", "Writing 6 (one row). Response: “Count both rows.”", tools=[{"k": "counters", "n": 12}]),
    ],
    "ido": [
        N("In this problem 12 are shared onto 4 plates.", "12 shared equally into 4 groups gives 3 in each; 1 group is a quarter.",
          ["Count altogether: 12.", "Say: there are 3 in each group.", "A quarter of 12 is 3."], "Frame: “A quarter of 12 is 3.”",
          "Share 12 cubes onto 4 real plates.", "Writing 12. Response: “A quarter is 1 group.”", say="“Share them equally into 4 groups.”", tools=[EG(3)]),
        N("In this problem we halve twice.", "Half of 8 is 4; half of 4 is 2; so a quarter of 8 is 2.", ["Say: half of 8 is 4.", "Say: half of 4 is 2.", "Write: a quarter of 8 is 2."],
          "Frame: “Half of 8 is 4. Half of 4 is 2.”", "Split 8 cubes into 2, then split each again.", "Stopping at half (4). Response: “Halve again.”",
          tools=[BM(8, 2)]),
    ],
    "wedo": [
        N("In this problem 16 are on 4 plates.", "4 in each group: a quarter of 16 is 4.", ["Count 1 plate.", "Write 4."], "Partner says the stem.",
          "Use real plates.", "Writing 16. Response: “Only 1 plate.”", tools=[EG(4)]),
        N("In this problem we share 8.", "8 shared into 4: 2 each.", ["Draw 1 on each plate.", "Go again.", "Count 1 plate: 2."],
          "Frame: “There are 2 in each group.”", "Cross out each counter as you share.", "Unequal plates. Response: “1 each, then again.”", tools=[EG(2)]),
        N("In this problem we check Tiny's idea.", "12 is the whole; a quarter is 1 group of 3.", ["Point to 1 plate.", "Count: 3.", "Circle False."],
          "Frame: “False. A quarter of 12 is 3.”", "Cover 3 plates.", "Circling True. Response: “Is 12 one group or all?”", tools=[EG(3)]),
        N("In this problem the bar is 20 in 4 equal parts.", "Each part is the same: 5.", ["The whole: 20.", "1 part is 5.", "Write 5."],
          "Frame: “A quarter of 20 is 5.”", "Put 20 cubes on the bar.", "Writing 20. Response: “1 part only.”", tools=[BM(20, 5)]),
    ],
    "youdo": [
        N("In this problem 4 are shared onto 4 plates.", "1 on each: a quarter of 4 is 1.", ["Count 1 plate.", "Write 1."], "Frame: “A quarter of 4 is 1.”",
          "Use 4 cubes.", "Writing 4. Response: “1 plate only.”", tell="“Look at 1 plate.”", tools=[EG(1)]),
        N("In this problem 8 are on 4 plates.", "2 in each group.", ["Count 1 plate.", "Write 2."], "Frame: “There are 2 in each group.”",
          "Use real plates.", "Writing 8. Response: “In each group.”", tell="“Count 1 plate.”", tools=[EG(2)]),
        N("In this problem we check the groups.", "1, 3, 1, 3 are not the same: not equal.", ["Count each plate.", "Are they the same?", "Circle no."],
          "Frame: “The groups are not equal.”", "Put the counters on real plates.", "Circling yes. Response: “Count each one.”",
          tell="“Equal means the same in each.”", tools=[{"k": "counters", "n": 8}]),
        N("In this problem we share 12.", "12 into 4: 3 each.", ["Draw 1 on each plate.", "Go again until done.", "Write 3."],
          "Frame: “A quarter of 12 is 3.”", "Cross out each counter as you share.", "Unequal plates. Response: “Check each plate.”",
          tell="“Share 1 at a time.”", tools=[EG(3)]),
        N("In this problem the bar is 16 in 4 parts.", "Each part is 4.", ["The whole: 16.", "1 part: 4.", "Write 4."],
          "Frame: “A quarter of 16 is 4.”", "Put 16 cubes on the bar.", "Writing 16. Response: “1 part.”", tell="“The parts are equal.”", tools=[BM(16, 4)]),
        N("In this problem we circle a quarter.", "1 plate of 2 apples is a quarter of 8.", ["Circle 1 plate.", "Count: 2.", "Write 2."],
          "Frame: “A quarter of 8 is 2.”", "Cover 3 plates.", "Circling all. Response: “Only 1 group.”", tell="“Circle 1 group only.”", tools=[EG(2, "apples")]),
        N("In this problem we know a quarter.", "1 group is 2; 4 equal groups make 8.", ["Each plate has 2.", "Count 2, 4, 6, 8.", "Write 8."],
          "Frame: “There are 8 altogether.”", "Put 2 cubes on each plate.", "Writing 2. Response: “How many plates?”",
          tell="“Fill every plate the same.”", reveals="Reverse: a quarter to the whole. Skip if overloaded.", tools=[EG(2)]),
        N("In this problem we halve 12, then halve again.", "Half of 12 is 6; half of 6 is 3, a quarter.", ["Half of 12: 6.", "Half of 6: 3.", "Write 3."],
          "Frame: “Half of 12 is 6. A quarter of 12 is 3.”", "Split 12 cubes into 2, then each again.", "Writing 6 for a quarter. Response: “Halve again.”",
          tell="“A quarter is half of a half.”", reveals="Links halving to quarters. Skip if overloaded.", tools=[BM(12, 3)]),
    ],
    "exit": [
        N("In this problem we share 8.", "2 in each group.", ["Share.", "Write 2."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 8. Note it.", reveals="Shares into 4 and takes 1 group."),
        N("In this problem a quarter is 5.", "4 groups of 5: 20.", ["Count 5, 10, 15, 20."], "Read the question aloud.",
          "Read aloud.", "Writing 5. Note it.", reveals="Reverse: quarter to whole."),
    ],
})

# R7 (page cap: answer-sized boxes made the sheet longer; the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False
