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
        dict(prompt="Tiny says: “A quarter of 8 is 4.” Circle True or False.", svg=plates4([2, 2, 2, 2]),
             work=TF + QOF(8), a="False. A quarter of 8 is 2. 4 is half of 8."),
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
        dict(wide=True, prompt="Share 16 into 4 equal groups.", svg=nc(svg.stack(loose(16, s=30, per=8), plates4([0] * 4, empty=True, r=54), gap=16)),
             work=QOF(16), a="4"),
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
    wedo_watch=["<b>Unequal groups when drawing:</b> “Give 1 to each plate, then go again.”", "<b>Agrees with Tiny (4):</b> “4 is 2 plates: a half. Point to 1 plate. How many?”"],
    stuck="Use 4 small numbers first (4, then 8) with real counters and plates.",
    indep="Check every student's first ★ problem within 2 minutes. Counters and 4 paper plates on each table. Read each question aloud.",
    skip="Protect: share into 4 equal groups, take 1, say the stem. Leave the reverse (★★★) until sharing is secure.",
    exits=["4: shares 16 into 4 and takes 1 group.", "20: a quarter is 5, so 4 groups of 5."],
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
        N("In this problem we check Tiny's idea.", "8 is shared into 4 equal groups of 2. 4 is half of 8 (2 groups), so a quarter is 2, not 4.", ["Point to 1 plate.", "Count: 2.", "Circle False."],
          "Frame: “False. A quarter of 8 is 2.”", "Cover 3 plates.", "Circling True. Response: “How many plates make a quarter? 1 plate or 2?”", tools=[EG(2)]),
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
        N("In this problem we share 16.", "16 shared into 4 equal groups: 4 in each.", ["Share 1 at a time.", "Count 1 plate: 4.", "Write 4."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 16. Note it.", reveals="Shares into 4 and takes 1 group.", tools=[EG(4)]),
        N("In this problem a quarter is 5.", "4 groups of 5: 20.", ["Count 5, 10, 15, 20."], "Read the question aloud.",
          "Read aloud.", "Writing 5. Note it.", reveals="Reverse: quarter to whole.", tools=[EG(5)]),
    ],
})

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw1)
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)

def SH(n):
    return [f"Put 4 paper plates out. Count {n} counters.", "Give 1 to each plate, again and again, until none are left.", f"Count 1 plate: {n // 4}."]


def SV(n):
    return [f"Draw 4 circles. Share {n} dots: 1 in each circle, then again.", f"Ring 1 circle. Count its dots: {n // 4}."]


add_support(L, {
    "prereq": [
        S(["Fold a paper square in half, then in half again.", "Open it: 4 equal parts. Color 1."], ["Draw a square with 4 equal parts.", "Shade 1 part."], "“A quarter is 1 of 4 equal parts.”", [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "partition"}]),
        S(["Put 2 plates out. Share 8 cubes: 1 each, again and again.", "Count 1 plate: 4."], ["Draw 2 circles. Share 8 dots.", "Count 1 circle: 4."], "“Half is 1 of 2 equal groups.”", [{"k": "equalgroups", "groups": 2, "each": 4, "total": 8}]),
        S(["Put out 12 counters in 2 rows of 6.", "Touch each one: 1 to 12."], ["Draw 12 dots in 2 rows.", "Tick each dot as you count."], "“Altogether means all of them: 12.”", [{"k": "counters", "n": 12, "rows": 6}]),
    ],
    "ido": [
        S(SH(12), SV(12), "“12 shared equally into 4 groups is 3 in each. 1 group is a quarter: 3.”", [EG(3)]),
        S(["Put 8 cubes in a line. Split them into 2 equal groups: 4 and 4.", "Split each 4 again: 2 and 2.", "1 small group is a quarter: 2."], ["Draw a bar of 8. Draw a line in the middle: 4 and 4.", "Draw a line in each half: 4 parts of 2."], "“Half of a half is a quarter: half of 8 is 4, half of 4 is 2.”", [BM(8, 2), {"k": "fractionbar", "den": 4, "shaded": 1}]),
    ],
    "wedo": [
        S(SH(16), SV(16), "“16 shared into 4 equal groups is 4 in each: a quarter of 16 is 4.”", [EG(4)]),
        S(SH(8), SV(8), "“1 to each plate, then again. 2 on each plate.”", [EG(2)]),
        S(["Share 8 counters onto 4 plates: 2 each.", "Push 2 plates together: 4. That is half.", "1 plate is a quarter: 2."], ["Draw 4 circles with 2 dots.", "Ring 1 circle: 2. Ring 2 circles: 4, a half."], "“A quarter is 1 plate of 2. 4 is half, so Tiny is wrong.”", [EG(2), {"k": "fractionbar", "den": 4, "shaded": 1}]),
        S(["Put 20 cubes on a strip folded into 4.", "Share them: 5 in each part."], ["Draw a bar of 20 in 4 equal parts.", "Write 5 in each part."], "“The 4 parts are equal. 1 part of 20 is 5.”", [BM(20, 5), EG(5)]),
    ],
    "youdo": [
        S(SH(4), SV(4), "“4 shared into 4 is 1 each: a quarter of 4 is 1.”", [EG(1)]),
        S(SH(8), SV(8), "“Each group has the same: 2.”", [EG(2)]),
        S(["Put 1, 3, 1, 3 counters on 4 plates.", "Line each plate's counters up side by side. Are they the same?"], ["Draw the 4 plates with 1, 3, 1, 3 dots.", "Write the number under each. Not the same."], "“Equal means the same in each group. 1 and 3 are not equal.”", [{"k": "counters", "n": 8}]),
        S(SH(12), SV(12), "“Share 1 at a time until none are left: 3 each.”", [EG(3)]),
        S(["Put 16 cubes on a strip folded into 4.", "Share them: 4 in each part."], ["Draw a bar of 16 in 4 parts.", "Write 4 in each part."], "“Equal parts: each is 4.”", [BM(16, 4), EG(4)]),
        S(["Share 8 apples (or counters) onto 4 plates.", "Hold up 1 plate: 2 apples."], ["Draw 4 plates with 2 apples each.", "Ring 1 plate."], "“A quarter is 1 plate, not all of them.”", [EG(2, "apples")]),
        S(["Put 2 counters on 1 plate.", "Put 2 on each of the other 3 plates.", "Count all: 2, 4, 6, 8."], ["Draw 4 circles with 2 dots each.", "Count all the dots: 8."], "“A quarter is 2, so 4 equal groups of 2 make 8.”", [EG(2), BM(8, 2)]),
        S(["Split 12 cubes into 2 equal groups: 6 and 6.", "Split 1 group of 6 again: 3 and 3."], ["Draw a bar of 12. Split it in 2: 6, 6.", "Split each half: 3, 3, 3, 3."], "“Half of 12 is 6. Half of 6 is 3: a quarter of 12.”", [BM(12, 3)]),
    ],
    "exit": [
        S(SH(16), SV(16), "“16 shared into 4 equal groups: 4 in each.”", [EG(4)]),
        S(["Put 5 counters on 1 plate.", "Put 5 on each of the other 3 plates.", "Count all: 5, 10, 15, 20."], ["Draw 4 circles with 5 dots each.", "Count all: 20."], "“A quarter is 5, so 4 groups of 5 make 20.”", [EG(5)]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we take away 1.", ["Count the cubes: 5.", "Take 1 away.", "Count what is left: 4."], "Take away makes fewer: 5 take away 1 leaves 4.",
       "Frame: “5 take away 1 is 4.”", "Use a real tower of 5 cubes.", "Writing 6. Response: “Take away: fewer or more?”", [{"k": "objects", "kind": "cube", "n": 5}],
       S(["Build a tower of 5.", "Take 1 cube off. Count: 4."], ["Draw 5 squares.", "Cross out 1. Count the rest: 4."], "“1 less than 5 is 4.”", [{"k": "tenframe", "count": 5}])),
    WG("In this box we find the smaller number.", ["Find 12 and 8 on a number track.", "8 comes first.", "Circle 8."], "8 is smaller than 12: it comes before 12 when we count.",
       "Frame: “8 is smaller than 12.”", "Build 12 and 8 with cubes.", "Circling 12. Response: “Which tower is shorter?”", [{"k": "compare", "a": 12, "b": 8}],
       S(["Build towers of 12 and 8 cubes.", "Stand them side by side."], ["Draw the track 1 to 12.", "Ring 8 and 12. 8 comes first."], "“8 is smaller than 12.”", [{"k": "compare", "a": 12, "b": 8}])),
    WG("In this box we add 2 more.", ["Say 6 (the stars).", "Count on 2: 7, 8.", "Write 8."], "Count on from the bigger number: 6, then 7, 8.",
       "Frame: “6 and 2 more is 8.”", "Use 6 red and 2 yellow counters.", "Writing 7. Response: “Count on 2: 7, 8.”", [{"k": "tenframe", "count": 8}],
       S(["Put 6 counters on a ten frame.", "Add 2 more. Count: 8."], ["Draw 6 stars and 2 more.", "Count on: 7, 8."], "“6 and 2 make 8.”", [{"k": "partwhole", "whole": "?", "parts": [6, 2], "answer": 8}])),
    WG("In this box we double 3.", ["Count the dots on one side: 3.", "The other side is the same: 3.", "3 and 3 make 6."], "Double means 2 groups the same: 3 and 3 make 6.",
       "Frame: “Double 3 is 6.”", "Show 3 fingers on each hand.", "Writing 3. Response: “Double means 2 groups of 3.”", [{"k": "dotcards", "n": 6, "layout": "domino", "parts": [3, 3]}],
       S(["Show 3 fingers on each hand.", "Count all: 6."], ["Draw 3 dots and 3 dots.", "Count all: 6."], "“Double 3 is 6.”", [{"k": "fingers", "n": 6}])),
]

# R7 (page cap: answer-sized boxes made the sheet longer; the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Quarters are Grade 1 (1.G.A.3, shapes only); a quarter of a set of objects is later still (3.NF)."

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "cube", "n": 5}, {"k": "tenframe", "count": 5}, {"k": "numberline", "from": 2, "to": 6, "labels": "all", "marks": [5], "jumps": [[5, 4, "-1"]]}],
        [{"k": "cube", "towers": [12, 8, 12]}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [12, 8, 12]}, {"k": "compare", "a": 12, "b": 8}],
        [{"k": "tenframe", "count": 8}, {"k": "dotcards", "n": 8, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 8}],
        [{"k": "dotcards", "n": 6, "layout": "domino", "parts": [3, 3]}, {"k": "flashdots", "n": 6, "style": "tenframe", "seconds": 2, "parts": [3, 3]}, {"k": "tenframe", "count": 6}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "numbertrack", "from": 0, "to": 10}],
        [{"k": "equalgroups", "groups": 2, "each": 4, "total": 8}, {"k": "counters", "n": 8, "rows": 4}],
        [{"k": "counters", "n": 12}, {"k": "countmat", "n": 12, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 12, "frames": 2}],
    ],
    "ido": [
        [{"k": "fractionofset", "total": 12, "num": 1, "den": 4, "answer": 3}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": "?", "answer": 3}],
        [{"k": "fractionofset", "total": 8, "num": 1, "den": 4, "answer": 2}, {"k": "barmodel", "mode": "partwhole", "whole": 8, "parts": [2, 2, 2, 2]}, {"k": "equalgroups", "groups": 4, "each": 2, "total": "?", "answer": 8}],
    ],
    "wedo": [
        [{"k": "fractionofset", "total": 16, "num": 1, "den": 4, "answer": 4}, {"k": "equalgroups", "groups": 4, "each": 4, "total": 16, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 16, "groups": 4, "each": "?", "answer": 4}],
        [{"k": "fractionofset", "total": 8, "num": 1, "den": 4, "answer": 2}, {"k": "equalgroups", "groups": 4, "each": 2, "total": 8, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": "?", "answer": 2}],
        [{"k": "fractionofset", "total": 8, "num": 1, "den": 4, "answer": 2}, {"k": "equalgroups", "groups": 4, "each": 2, "total": 8, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": "?", "answer": 2}],
        [{"k": "fractionofset", "total": 20, "num": 1, "den": 4, "answer": 5}, {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [5, 5, 5, 5]}, {"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}],
    ],
    "youdo": [
        [{"k": "fractionofset", "total": 4, "num": 1, "den": 4, "answer": 1}, {"k": "equalgroups", "groups": 4, "each": 1, "total": 4, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 4, "groups": 4, "each": "?", "answer": 1}],
        [{"k": "fractionofset", "total": 8, "num": 1, "den": 4, "answer": 2}, {"k": "equalgroups", "groups": 4, "each": 2, "total": 8, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": "?", "answer": 2}],
        [{"k": "counters", "n": 8}, {"k": "countmat", "n": 8, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 8}],
        [{"k": "fractionofset", "total": 12, "num": 1, "den": 4, "answer": 3}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": "?", "answer": 3}],
        [{"k": "fractionofset", "total": 16, "num": 1, "den": 4, "answer": 4}, {"k": "barmodel", "mode": "partwhole", "whole": 16, "parts": [4, 4, 4, 4]}, {"k": "equalgroups", "groups": 4, "each": 4, "total": "?", "answer": 16}],
        [{"k": "fractionofset", "total": 8, "num": 1, "den": 4, "answer": 2}, {"k": "equalgroups", "groups": 4, "each": 2, "total": 8, "item": "apples"}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": "?", "answer": 2}],
        [{"k": "fractionofset", "total": 8, "num": 1, "den": 4, "answer": 2}, {"k": "equalgroups", "groups": 4, "each": 2, "total": 8, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": "?", "answer": 2}],
        [{"k": "fractionofset", "total": 12, "num": 1, "den": 4, "answer": 3}, {"k": "barmodel", "mode": "partwhole", "whole": 12, "parts": [3, 3, 3, 3]}, {"k": "equalgroups", "groups": 4, "each": 3, "total": "?", "answer": 12}],
    ],
    "exit": [
        [{"k": "fractionofset", "total": 16, "num": 1, "den": 4, "answer": 4}, {"k": "equalgroups", "groups": 4, "each": 4, "total": 16, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 16, "groups": 4, "each": "?", "answer": 4}],
        [{"k": "fractionofset", "total": 20, "num": 1, "den": 4, "answer": 5}, {"k": "equalgroups", "groups": 4, "each": 5, "total": 20, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "n": 5}, {"k": "tenframe", "count": 5}),
        ({"k": "cube", "towers": [12, 8]}, {"k": "numbertrack", "from": 1, "to": 12, "marker": 8}),
        ({"k": "tenframe", "count": 6}, {"k": "tenframe", "count": 8}),
        ({"k": "fingers", "n": 3}, {"k": "dotcards", "n": 3, "layout": "line", "parts": [3, 3]}),
    ],
    "prereq": [
        ({"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "numbertrack", "from": 0, "to": 10}),
        ({"k": "equalgroups", "groups": 2, "each": 4, "total": 8}, {"k": "counters", "n": 8, "rows": 4}),
        ({"k": "countmat", "n": 12, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 12, "frames": 2}),
    ],
    "ido": [
        ({"k": "equalgroups", "groups": 4, "each": 3, "total": 12, "item": "counters"}, {"k": "equalgroups", "groups": 4, "each": 1, "total": "?", "answer": 4}),
        ({"k": "equalgroups", "groups": 4, "each": 2, "total": "?", "answer": 8}, {"k": "fractionofset", "total": 8, "num": 1, "den": 4, "answer": 2}),
    ],
    "wedo": [
        ({"k": "equalgroups", "groups": 4, "each": 4, "total": 16, "item": "counters"}, {"k": "equalgroups", "groups": 4, "each": 1, "total": "?", "answer": 4}),
        ({"k": "equalgroups", "groups": 4, "each": 2, "total": 8, "item": "counters"}, {"k": "equalgroups", "groups": 4, "each": 1, "total": "?", "answer": 4}),
        ({"k": "equalgroups", "groups": 4, "each": 2, "total": 8, "item": "counters"}, {"k": "fractionofset", "total": 8, "num": 1, "den": 4, "answer": 2}),
        ({"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}, {"k": "fractionofset", "total": 20, "num": 1, "den": 4, "answer": 5}),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 4, "each": 1, "total": 4, "item": "counters"}, {"k": "equalgroups", "groups": 4, "each": 1, "total": "?", "answer": 4}),
        ({"k": "equalgroups", "groups": 4, "each": 2, "total": 8, "item": "counters"}, {"k": "equalgroups", "groups": 4, "each": 1, "total": "?", "answer": 4}),
        ({"k": "countmat", "n": 1, "kind": "counter", "layout": "line"}, {"k": "dotcards", "n": 4, "layout": "line"}),
        ({"k": "equalgroups", "groups": 4, "each": 3, "total": 12, "item": "counters"}, {"k": "equalgroups", "groups": 4, "each": 1, "total": "?", "answer": 4}),
        ({"k": "equalgroups", "groups": 4, "each": 4, "total": "?", "answer": 16}, {"k": "fractionofset", "total": 16, "num": 1, "den": 4, "answer": 4}),
        ({"k": "equalgroups", "groups": 4, "each": 2, "total": 8, "item": "apples"}, {"k": "fractionofset", "total": 8, "num": 1, "den": 4, "answer": 2}),
        ({"k": "equalgroups", "groups": 4, "each": 2, "total": 8, "item": "counters"}, {"k": "fractionofset", "total": 8, "num": 1, "den": 4, "answer": 2}),
        ({"k": "equalgroups", "groups": 4, "each": 3, "total": "?", "answer": 12}, {"k": "fractionofset", "total": 12, "num": 1, "den": 4, "answer": 3}),
    ],
    "exit": [
        ({"k": "equalgroups", "groups": 4, "each": 4, "total": 16, "item": "counters"}, {"k": "equalgroups", "groups": 4, "each": 1, "total": "?", "answer": 4}),
        ({"k": "equalgroups", "groups": 4, "each": 5, "total": 20, "item": "counters"}, {"k": "fractionofset", "total": 20, "num": 1, "den": 4, "answer": 5}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'cube', 'n': 5}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[12, 8], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'cube', 'towers': [12, 8, 12]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'dotcards', 'n': 6, 'layout': 'domino', 'parts': [3, 3]}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the shape with a quarter shaded.', at=1, correct_when='Points to A', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'total': 8}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[11, 12, 13], answer=12, correct_when='Shows the 12 card: 12', tool={'k': 'counters', 'n': 12}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 (3 in each group)', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'total': 12, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 (half of 8 is 4, half of 4 is 2)', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 8, 'parts': [2, 2, 2, 2]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': 4, 'each': 4, 'total': 16, 'item': 'counters'}),
        dict(mode='build', prompt='Use counters in groups to show them on the plates.', correct_when='Builds it: 2 on each plate. A quarter of 8 is 2.', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': 8, 'item': 'counters'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. A quarter of 8 is 2. 4 is half of 8.', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': 8, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 20, 'parts': [5, 5, 5, 5]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1', tool={'k': 'equalgroups', 'groups': 4, 'each': 1, 'total': 4, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': 8, 'item': 'counters'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the 4 groups equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): no (1, 3, 1, 3)', tool={'k': 'counters', 'n': 8}),
        dict(mode='build', prompt='Use counters in groups to show them on the plates.', correct_when='Builds it: 3 on each plate. A quarter of 12 is 3.', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'total': 12, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 16, 'parts': [4, 4, 4, 4]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): Circle 1 plate (2 apples). 2.', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': 8, 'item': 'apples'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': 8, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6. 3.', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 12, 'parts': [3, 3, 3, 3]}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': 4, 'each': 4, 'total': 16, 'item': 'counters'}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[19, 20, 21], answer=20, correct_when='Shows the 20 card: 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': 20, 'item': 'counters'}),
    ],
})
