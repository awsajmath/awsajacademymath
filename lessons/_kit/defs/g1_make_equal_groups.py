"""Grade 1 · Make equal groups.
Sources: WRM Y2 Spring Block 2 (Multiplication and division) Step 2 teaching slides and its Guide D teaching guide
(Curriculum Hub). Make equal groups from a set of objects and describe them: "There are ___ equal groups of ___."
The first number is how many groups, the second is how many in each group: the order matters (3 groups of 5 is not
5 groups of 3). Match pictures to the words, make equal groups from a total in more than one way, and make unequal
groups equal. No × sign, no "times" and no repeated addition yet (next steps). Test formats: circle all that apply,
True / False, "Explain why", a 2-step word problem with its own working grid. Pictures are our own (counters on
plates, dice, rows of counters in rings). Year build yb60."""
from defs._yb60 import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc, plates, loose, labeled, ring_rows, ring_grid,
                        dice, row, yes_no)

STEM = fr("There are {B} equal groups of {B}.")
EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e}
CT = lambda n: {"k": "counters", "n": n}

WARM4 = [
    calc("10 + 7 =", "17", "Addition", "fluency"),
    Wm(wq("Count the money: 10 dh, 10 dh and 5 dh.", None, "{B} dh"), "25", "10 dh + 10 dh + 5 dh = ___ dh", "Money", "last week"),
    Wm(wq("Count in 5s.") + big("10, 15, {B}"), "20", "Count in 5s: 10, 15, ___", "Counting", "last month"),
    calc("18 − 6 =", "12", "Subtraction", "last term"),
]

L = dict(
    id="G1_Make_equal_groups", warm_h=30, check_h=46,
    tools=["equalgroups", "counters", "dice", "tenframe"],
    grade="Grade 1",
    title="Make equal groups",
    ican="I can make equal groups. I can say how many groups and how many in each group.",
    ccss="3.OA.A.1",
    wrm="WRM Year 2 · Spring Block 2 · Step 2",
    prereq=[
        dict(q=wq("Are the groups equal? Circle Yes or No.", plates([3, 3, 3], r=12)) + yes_no(), a="yes", slide="Are the groups equal?"),
        dict(q=wq("Count the counters.", loose(10, per=5, r=14), "{B}"), a="10", slide="How many counters?"),
        dict(q=wq("Count in 2s.") + fr("2, 4, 6, {B}, {B}"), a="8, 10", slide="Count in 2s: 2, 4, 6, ___, ___"),
    ],
    intro=dict(
        vocab=[("equal groups", "groups with the same number in each"), ("groups of", "how many groups, then how many in each"), ("in each", "how many 1 group has")],
        svg=plates([4, 4, 4], r=14),
        rule="Count the groups first. Then count how many are in 1 group. Say: There are 3 equal groups of 4.",
        stem="There are ___ equal groups of ___.",
    ),
    ido=[
        dict(prompt="Complete the sentence.", svg=plates([5, 5, 5], r=14), work=STEM, a="3 equal groups of 5",
             notes="Count the plates: 3 groups. Count 1 plate: 5. The first number is the groups. The second is how many in each."),
        dict(wide=True, prompt="Circle the picture that shows 5 groups of 3.", svg=labeled([plates([5, 5, 5], r=14), plates([3, 3, 3, 3, 3], r=14)], gap=50),
             work=choices(["A", "B"]), a="B",
             notes="5 groups of 3 means 5 plates with 3 on each: B. A is 3 groups of 5: the same numbers, a different meaning."),
        dict(prompt="Ring groups of 3.", svg=ring_grid(12, 3, 4, ring=False, write=True, s=40), work=STEM, a="4 equal groups of 3",
             notes="Ring 3 counters, then the next 3. Count the rings: 4 equal groups of 3."),
    ],
    wedo=[
        dict(prompt="Look at the dice. Complete the sentence.", svg=row([dice(4, s=40), dice(4, s=40)], gap=40), work=STEM, a="2 equal groups of 4"),
        dict(prompt="Draw 4 equal groups of 2.", svg=plates([0, 0, 0, 0], empty=True), work="", a="4 plates with 2 counters on each"),
        dict(prompt="Lulwa says: “This shows 3 equal groups of 4.” Circle True or False.", svg=plates([4, 4, 3], r=13), work=TF,
             a="False. One group has 3. The groups are not equal."),
        dict(prompt="Complete the sentence.", svg=ring_rows([10, 10, 10], s=30, gap=6), work=STEM, a="3 equal groups of 10",
             notes="Count the rings: 3. Each ring has a full row of 10. 3 equal groups of 10."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the sentence.", svg=plates([2, 2, 2, 2, 2], r=14), work=STEM, a="5 equal groups of 2"),
        dict(stars=1, prompt="Complete the sentence.", svg=ring_rows([5, 5], s=44), work=STEM, a="2 equal groups of 5"),
        dict(stars=1, prompt="Draw 3 equal groups of 4.", svg=plates([0, 0, 0], empty=True), work="", a="3 plates with 4 counters on each"),
        dict(stars=2, wide=True, prompt="Circle all the pictures that show 4 equal groups of 3.",
             svg=labeled([plates([3, 3, 3, 3], r=9), plates([4, 4, 4], r=9), ring_grid(12, 3, 2, s=24)], gap=40), work=choices(["A", "B", "C"]), a="A and C"),
        dict(stars=2, prompt="Ring groups of 2.", svg=loose(10, per=10, r=18).replace('<svg ', '<svg data-write="1" ', 1), work=STEM, a="5 equal groups of 2"),
        dict(stars=2, prompt="Make the groups equal. Move counters.", svg=plates([4, 2, 3], r=13), work=STEM, a="3 equal groups of 3"),
        dict(stars=3, wide=True, prompt="Ali has 2 bags with 5 dates in each. Sara has 2 bags with 5 dates in each. How many equal groups of 5? How many dates altogether?",
             work=True, multistep=True, a="4 equal groups of 5; 5, 10, 15, 20: 20 dates"),
        dict(stars=3, wide=True, prompt="Mo says: “3 groups of 5 is the same as 5 groups of 3.” Explain why Mo is wrong.",
             svg=labeled([plates([5, 5, 5], r=8), plates([3, 3, 3, 3, 3], r=8)], gap=30),
             work=frs("A has {B} groups of {B}.", "B has {B} groups of {B}."), a="3 groups of 5; 5 groups of 3 (different groups)"),
    ],
    exit=[
        dict(wide=True, prompt="Complete the sentence.", svg=plates([4, 4, 4, 4, 4], r=14), work=STEM, a="5 equal groups of 4"),
        dict(wide=True, prompt="Draw 2 equal groups of 6.", svg=plates([0, 0], empty=True), work="", a="2 plates with 6 counters on each"),
    ],
)
L["student_intro"] = "In this lesson we will make equal groups. We say how many groups and how many in each group."
finish_warm(L, WARM4, "Make 10 with cubes for box 1; give coins to count for box 2; a number line in 5s for box 3; a ten frame and 8 more for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 2 · Step 2 · Make equal groups"
L["guide_url"] = "https://drive.google.com/file/d/1fjs1C_f3SC2aqmIoeyzclgI-OXBSmeme/view"
L["guide"] = guide(
    one="Make equal groups from a set and describe them with “There are ___ equal groups of ___.”: the first number is how many groups, the second is how many in each, so the order matters.",
    dnm="3 groups of 5 is not 5 groups of 3. Groups must be equal. No × sign, no “times” and no repeated addition yet.",
    model="12 counters split into equal groups on plates; then dice, rows of 10 in rings, and rings drawn around counters.",
    avoid="The × symbol and “times” (later steps). Unequal groups. Mixing up the number of groups and the number in each.",
    strands=["addition (fluency)", "money (last week)", "counting (last month)", "subtraction (last term)"],
    checks=["3 plates of 3: equal.", "10 counters.", "Count in 2s: 8, 10."],
    gate="if students cannot say equal or not equal and why, sort plates with the same and different numbers first.",
    vocab=[("equal groups", "groups with the same number in each"), ("groups of", "how many groups, then how many in each"), ("in each", "how many 1 group has")],
    words=["“How many groups? How many in each group?”", "“Are the groups equal? How do you know?”", "“Groups first, then in each.”",
           "“There are ___ equal groups of ___.”"],
    routine="Point to each group and count the groups, point into 1 group and count, check every group is the same, say the stem.",
    route=["Recall equal and not equal.", "Describe groups on plates and dice.", "Compare 3 groups of 5 with 5 groups of 3.",
           "Match pictures to the words.", "Make equal groups from 12 counters (more than one way).", "Make unequal groups equal by moving counters."],
    ido_watch=["<b>Says 5 groups of 3 for 3 plates of 5:</b> “Count the plates first. That is the number of groups.”",
               "<b>Rings groups of different sizes:</b> “Count each ring: are they all 3?”"],
    talk="Partner A points to the groups and says how many groups; partner B says how many in each; together they say the stem.",
    wedo_watch=["<b>Agrees with Lulwa:</b> “Count every group. Are they all 4?”",
                "<b>Draws 2 groups of 4:</b> “4 equal groups: draw 4 plates first.”"],
    stuck="Use real plates and counters; deal 1 counter to each plate at a time; the equal groups tool.",
    indep="Check every student's first ★ problem within 2 minutes. Counters on desks. Read each question aloud.",
    skip="Protect: describe groups and draw equal groups. Leave the 2-step word problem and the explaining ★★★ until the stem is secure.",
    exits=["5 equal groups of 4: groups first.", "2 plates, 6 on each: draws equal groups."],
    show="“A student wrote 4 equal groups of 5 for the first exit. What happened?” (Swapped the numbers: count the plates first.)",
    stems="“There are ___ equal groups of ___.” “The groups are equal because each has ___.” “Groups first, then in each.”",
    support="Plates and counters, dice, cubes, the equal groups tool, a stem card.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: equal groups, groups of, in each.",
                      point="Equal groups have the same number in each group; we name them by how many groups, then how many in each.",
                      ell="Point to each plate: “1 group, 2 groups, 3 groups”. Point into 1 plate: “4 in each”. Students copy the pointing and say the stem.",
                      student="“There are 3 equal groups of 4.” Rehearse: choral, partner, on your own.",
                      tier2="Use real plates and counters; tap each plate to count the groups, then count 1 plate.",
                      watch="Students who swap the numbers. Response: “Groups first: count the plates.”")

attach(L, {
    "prereq": [
        N("In this problem we check equal groups.", "Every plate has 3, so the groups are equal.", ["Count each plate.", "All 3.", "Circle yes."], "Frame: “The groups are equal. Each has 3.”",
          "Use real plates and counters.", "Circling no. Response: “Count each plate.”", tools=[EG(3, 3)]),
        N("In this problem we count counters.", "2 rows of 5: 5, 10.", ["Count the top row: 5.", "Count on: 6, 7, 8, 9, 10."], "Frame: “There are 10 counters.”",
          "Touch and count.", "Writing 9. Response: “Touch each one.”", tools=[CT(10)]),
        N("In this problem we count in 2s.", "Each jump adds 2: 6, 8, 10.", ["6 and 2 more: 8.", "8 and 2 more: 10."], "Frame: “2, 4, 6, 8, 10.”",
          "Use a number line.", "Writing 7. Response: “Jump 2, not 1.”", tools=[{"k": "numberline", "from": 0, "to": 12, "step": 1, "marks": [6], "jumps": [[6, 8, "+2"], [8, 10, "+2"]]}]),
    ],
    "ido": [
        N("In this problem we describe groups.", "3 plates are 3 groups; each plate has 5, so 3 equal groups of 5.", ["Count the plates: 3.", "Count 1 plate: 5.", "Say the stem."],
          "Frame: “There are 3 equal groups of 5.”", "Real plates and counters.", "Saying 5 groups of 3. Response: “Count the plates first.”",
          say="“How many groups? How many in each group?”", tools=[EG(3, 5)]),
        N("In this problem the order matters.", "5 groups of 3 means 5 plates with 3 on each: picture B; A has the same numbers but 3 groups.", ["5 groups: find 5 plates.", "3 in each: check.", "Circle B."],
          "Frame: “B has 5 equal groups of 3.”", "Build both with counters.", "Circling A. Response: “How many plates does A have?”", tools=[EG(5, 3), EG(3, 5)]),
        N("In this problem we make groups.", "Ring 3 at a time until none are left: 4 rings, so 4 equal groups of 3.", ["Ring 3 counters.", "Ring the next 3.", "Count the rings: 4."],
          "Frame: “There are 4 equal groups of 3.”", "Move real counters into groups of 3.", "Rings of 2 or 4. Response: “Count each ring: 3?”", tools=[EG(4, 3)]),
    ],
    "wedo": [
        N("In this problem we describe dice.", "2 dice, 4 dots on each: 2 equal groups of 4.", ["Count the dice: 2.", "Count the dots on 1: 4.", "Say the stem."], "Frame: “There are 2 equal groups of 4.”",
          "Real dice.", "Saying 4 groups of 2. Response: “How many dice?”", tools=[{"k": "dice", "n": 2, "values": [4, 4]}]),
        N("In this problem we draw groups.", "4 groups means 4 plates; 2 in each means 2 on every plate.", ["4 plates.", "Draw 2 on each.", "Check each plate."], "Frame: “4 equal groups of 2.”",
          "Real counters first.", "Drawing 2 plates of 4. Response: “How many groups?”", tools=[EG(4, 2)]),
        N("In this problem we check Lulwa.", "The last plate has 3, not 4, so the groups are not equal.", ["Count each plate.", "4, 4, 3.", "Circle False."], "Frame: “False. One group has 3.”",
          "Count each plate aloud.", "Circling True. Response: “Count the last plate.”", tools=[CT(11)]),
        N("In this problem we use groups of 10.", "3 rings, a full row of 10 in each: 3 equal groups of 10.", ["Count the rings: 3.", "Each has 10.", "Say the stem."], "Frame: “There are 3 equal groups of 10.”",
          "Ten frames.", "Saying 10 groups of 3. Response: “Count the rings.”", tools=[{"k": "tenframe", "count": 10, "frames": 1}, EG(3, 10)]),
    ],
    "youdo": [
        N("In this problem we describe groups.", "5 plates of 2: 5 equal groups of 2.", ["Count plates: 5.", "Count 1 plate: 2."], "Frame: “5 equal groups of 2.”", "Real plates.",
          "Saying 2 groups of 5. Response: “Plates first.”", tell="“Count the groups first.”", tools=[EG(5, 2)]),
        N("In this problem we describe groups.", "2 rings of 5: 2 equal groups of 5.", ["Count rings: 2.", "Count 1 ring: 5."], "Frame: “2 equal groups of 5.”", "Real counters.",
          "Saying 5 groups of 2. Response: “Count the rings.”", tell="“Rings are the groups.”", tools=[EG(2, 5)]),
        N("In this problem we draw groups.", "3 plates, 4 on each.", ["3 plates.", "4 on each."], "Frame: “3 equal groups of 4.”", "Counters first.",
          "Drawing 4 on one plate only. Response: “Check every plate.”", tell="“Each plate gets the same.”", tools=[EG(3, 4)]),
        N("In this problem we circle all that match.", "A: 4 plates of 3. C: 4 rings of 3. B is 3 groups of 4.", ["Check each picture.", "4 groups? 3 in each?", "Circle A and C."],
          "Frame: “A and C show 4 equal groups of 3.”", "Build 4 groups of 3 to compare.", "Circling B. Response: “How many groups in B?”", tell="“Check all 3 pictures.”", tools=[EG(4, 3)]),
        N("In this problem we make groups.", "Ring 2 at a time: 5 rings.", ["Ring 2.", "Ring the next 2.", "Count rings: 5."], "Frame: “5 equal groups of 2.”", "Move real counters.",
          "Rings of 3. Response: “Groups of 2.”", tell="“Ring 2 each time.”", tools=[EG(5, 2)]),
        N("In this problem we make groups equal.", "4, 2, 3: move 1 from the 4 to the 2: 3, 3, 3.", ["Find the biggest and smallest.", "Move 1 counter.", "Check: 3, 3, 3."], "Frame: “3 equal groups of 3.”",
          "Real counters to move.", "Adding counters. Response: “Move, do not add.”", tell="“Move a counter from the biggest group.”", tools=[CT(9)]),
        N("In this problem we solve a 2-step problem.", "4 bags of 5 make 4 equal groups of 5; counting in 5s gives 20 dates.", ["Count the bags: 2 + 2 = 4.", "4 equal groups of 5.", "Count in 5s: 5, 10, 15, 20."],
          "Frame: “There are 4 equal groups of 5. There are 20 dates.”", "Draw 4 bags with 5 dots.", "Answering 2 groups. Response: “Count Ali's and Sara's bags.”",
          tell="“Draw the bags first.”", reveals="Uses equal groups in a story. Skip if overloaded.", tools=[EG(4, 5)]),
        N("In this problem Mo is wrong.", "A has 3 groups with 5 in each; B has 5 groups with 3 in each: the groups are different.", ["Count A: 3 groups of 5.", "Count B: 5 groups of 3.", "Not the same groups."],
          "Frame: “3 groups of 5 has 3 groups. 5 groups of 3 has 5 groups.”", "Build both.", "Saying they are the same. Response: “Count the groups.”",
          tell="“Count the groups in each picture.”", reveals="Explains the order. Skip if overloaded.", tools=[EG(3, 5), EG(5, 3)]),
    ],
    "exit": [
        N("In this problem we describe groups.", "5 equal groups of 4.", ["Groups, then in each."], "Read the question aloud.", "Read aloud; no prompting.", "Swapped numbers. Note it.",
          reveals="Says groups first."),
        N("In this problem we draw groups.", "2 plates, 6 on each.", ["Equal groups."], "Read the question aloud.", "Read aloud.", "Unequal plates. Note it.",
          reveals="Draws equal groups."),
    ],
})

# ---- 26 Nov: visual / concrete support card on every problem, warm-up teacher wording (def-only)
def SUP(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sp in zip(L[sec], lst):
            kw = dict(getattr(p["guide"], "kw", {}) or {})
            assert kw, (L["id"], sec)
            kw["support"] = sp
            p["guide"] = gd(**kw)



def GRP(g, e, how="plates"):
    return SUP([f"Put out {g} {how}.", f"Put {e} counters on each one.", f"Count the {how}: {g} groups. Count 1: {e} in each."],
               [f"Draw {g} circles.", f"Draw {e} dots in each circle.", f"Say: “{g} equal groups of {e}.”"],
               f"“The first number is how many groups ({g}). The second is how many in each ({e}).”", [EG(g, e), CT(g * e)])


def ORDER(g, e):
    return SUP([f"Build {g} groups of {e} with plates and counters.", f"Build {e} groups of {g} next to it.", "Count the plates in each: they are different."],
               [f"Draw {g} circles with {e} dots, and {e} circles with {g} dots.", "Ring the number of groups in each."],
               f"“Same numbers, different groups: {g} groups of {e} has {g} plates; {e} groups of {g} has {e} plates.”", [EG(g, e), EG(e, g)])


add_support(L, {
    "prereq": [
        SUP(["Put 3 plates with 3 counters each.", "Line up the counters from each plate in rows.", "The rows are the same length: equal."],
            ["Draw a line from each counter to a counter on the next plate.", "None left over: equal."], "“Equal groups have the same number in each group.”", [EG(3, 3)]),
        SUP(["Put 10 counters in 2 rows of 5.", "Count the first row: 5. Count on: 6 to 10."], ["Draw a ten frame.", "1 dot in each box: 10."], "“2 rows of 5 make 10.”",
            [{"k": "tenframe", "count": 10}]),
        SUP(["Make towers of 2 cubes.", "Count in 2s: 2, 4, 6, 8, 10."], ["Draw jumps of 2 on a number line from 6.", "Land on 8, then 10."], "“Each jump is 2 more.”",
            [{"k": "numberline", "from": 0, "to": 12, "step": 2, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"]]}]),
    ],
    "ido": [GRP(3, 5), ORDER(5, 3),
            SUP(["Put out 12 counters.", "Move 3 at a time onto a plate.", "Count the plates: 4."], ["Ring 3 dots, then the next 3.", "Count the rings: 4."],
                "“We make groups of 3 until none are left: 4 equal groups of 3.”", [EG(4, 3), CT(12)])],
    "wedo": [GRP(2, 4, "dice"), GRP(4, 2),
             SUP(["Build the 3 plates: 4, 4 and 3 counters.", "Line them up in rows.", "The last row is shorter: not equal."], ["Count each group and write the number under it: 4, 4, 3."],
                 "“Equal groups must all have the same number. 3 is not 4.”", [{"k": "partwhole", "whole": 11, "parts": [4, 4, 3]}, CT(11)]),
             SUP(["Fill 3 ten frames.", "Each full frame is 1 group of 10."], ["Draw 3 rows of 10 dots.", "Ring each row."], "“3 full tens: 3 equal groups of 10.”",
                 [EG(3, 10), {"k": "tenframe", "count": 10, "count2": 10}])],
    "youdo": [GRP(5, 2), GRP(2, 5, "rings"), GRP(3, 4),
              SUP(["Build A, B and C with counters.", "For each: count the groups, then 1 group.", "4 groups of 3: A and C."], ["Under each picture write: groups ___, in each ___."],
                  "“4 equal groups of 3 means 4 groups with 3 in each.”", [EG(4, 3), EG(3, 4)]),
              SUP(["Put out 10 counters.", "Move 2 at a time onto a plate.", "Count the plates: 5."], ["Ring 2 dots at a time.", "Count the rings: 5."],
                  "“Groups of 2 until none are left: 5 equal groups of 2.”", [EG(5, 2), CT(10)]),
              SUP(["Build plates of 4, 2 and 3.", "Move 1 counter from the 4 to the 2.", "Now 3, 3, 3."], ["Draw the plates.", "Draw an arrow moving 1 dot from 4 to 2.", "Count again: 3, 3, 3."],
                  "“We move counters, we do not add any. 9 counters make 3 equal groups of 3.”", [EG(3, 3), CT(9)]),
              SUP(["Put out 4 bags (cups), 2 for Ali and 2 for Sara.", "Put 5 cubes in each.", "Count in 5s: 5, 10, 15, 20."],
                  ["Draw 4 bags with 5 dots each.", "Ring each bag: 4 groups of 5.", "Jump in 5s on a number line to 20."], "“2 bags and 2 bags are 4 groups. 4 equal groups of 5 make 20.”",
                  [EG(4, 5), {"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}]),
              ORDER(3, 5)],
    "exit": [GRP(5, 4), GRP(2, 6)],
})
for p, t in zip(L["exit"], [[EG(5, 4)], [EG(2, 6)]]):
    kw = dict(p["guide"].kw); kw["tools"] = t; p["guide"] = gd(**kw)
kw = dict(L["wedo"][2]["guide"].kw); kw["tools"] = [{"k": "partwhole", "whole": 11, "parts": [4, 4, 3]}, CT(11)]; L["wedo"][2]["guide"] = gd(**kw)
L["warm4_guides"] = [
    gd(intro="In this box we add 10 and 7.", steps=["10 is 1 ten.", "Add 7 ones.", "17."], point="10 and 7 is 1 ten and 7 ones, so the number is 17.",
       ell="Frame: “10 and 7 make 17.”", tier2="1 full ten frame and 7 counters.", watch="Writing 107. Response: “1 ten and 7 ones.”",
       tools=[{"k": "tenframe", "count": 10, "count2": 7}],
       support=SUP(["Fill 1 ten frame: 10.", "Put 7 on a second frame.", "Count on from 10: 17."], ["Draw 1 ten stick and 7 dots.", "Count: 10, 11 ... 17."], "“1 ten and 7 ones is 17.”",
                   [{"k": "bundles", "tens": 1, "ones": 7}])),
    gd(intro="In this box we count money.", steps=["10 dh, 20 dh.", "Add 5 dh: 25 dh."], point="We count the value of each coin: 10, 20, then 5 more is 25.",
       ell="Frame: “There are 25 dirhams.”", tier2="Use play coins.", watch="Writing 3 (the coins). Response: “What is each coin worth?”",
       tools=[{"k": "coins", "coins": [10, 10, 5]}],
       support=SUP(["Lay out 10 dh, 10 dh and 5 dh play coins.", "Touch each and count on: 10, 20, 25."], ["Draw a number line.", "Jump 10, 10, then 5: 25."],
                   "“Count the value, not the coins.”", [{"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 25, "+5"]]}])),
    gd(intro="In this box we count in 5s.", steps=["Say 10, 15.", "Next: 20."], point="Each step adds 5, so 15 and 5 more is 20.", ell="Frame: “After 15 comes 20.”",
       tier2="Hold up hands of 5 fingers.", watch="Writing 16. Response: “We count in 5s.”", tools=[{"k": "hundred", "multiples": 5, "window": [1, 30]}],
       support=SUP(["Show 4 hands of 5 fingers (2 children).", "Count in 5s: 5, 10, 15, 20."], ["Jump in 5s on a number line: 10, 15, 20."], "“Each jump is 5 more.”",
                   [{"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": "all", "jumps": [[10, 15, "+5"], [15, 20, "+5"]]}])),
    gd(intro="In this box we subtract 6 from 18.", steps=["18 is 10 and 8.", "Take 6 from the 8: 2.", "10 and 2: 12."], point="We take the 6 from the ones because 8 ones is enough: 8 − 6 = 2, so 18 − 6 = 12.",
       ell="Frame: “18 take away 6 is 12.”", tier2="18 counters on 2 ten frames; take 6 from the second.", watch="Writing 24 (added). Response: “Take away.”",
       tools=[{"k": "tenframe", "count": 10, "count2": 8}],
       support=SUP(["Put 18 counters on 2 ten frames: 10 and 8.", "Take 6 off the second frame.", "10 and 2 are left: 12."], ["Draw a number line from 12 to 18.", "Jump back 6 from 18: land on 12."],
                   "“The full ten stays. 8 take away 6 is 2. 12.”", [{"k": "numberline", "from": 10, "to": 20, "marks": [18, 12], "jumps": [[18, 12, "−6"]]}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Equal groups are the start of multiplication (2.OA.C.4, 3.OA.A.1); not in the Grade 1 CCSS."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 10 + 7 with your number cards.', choices=[16, 17, 18], answer=17, correct_when='Shows 17 (the number cards): 17', tool={'k': 'tenframe', 'count': 10, 'count2': 7}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): 25', tool={'k': 'coins', 'coins': [10, 10, 5]}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[15, 20, 25], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'hundred', 'multiples': 5, 'window': [1, 30]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 18 − 6 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'tenframe', 'count': 10, 'count2': 8}),
    ],
    "prereq": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups equal?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: yes', tool={'k': 'equalgroups', 'groups': 3, 'each': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'counters', 'n': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 8 and 10 (or holds up the cards): 8, 10', tool={'k': 'numberline', 'from': 0, 'to': 12, 'step': 1, 'marks': [6], 'jumps': [[6, 8, '+2'], [8, 10, '+2']]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'There are ___ equal groups of ....', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': 'There are 3 equal groups of ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 3 and 5 (or holds up the cards): 3 equal groups of 5', tool={'k': 'equalgroups', 'groups': 3, 'each': 5}),
        dict(mode='point', prompt='Point to the picture that shows 5 groups of 3.', at=2, correct_when='Points to B', tool={'k': 'equalgroups', 'groups': 5, 'each': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'There are ___ equal groups of ....', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': 'There are 4 equal groups of ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 4 and 3 (or holds up the cards): 4 equal groups of 3', tool={'k': 'equalgroups', 'groups': 4, 'each': 3}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'There are ___ equal groups of ....', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': 'There are 2 equal groups of ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 2 and 4 (or holds up the cards): 2 equal groups of 4', tool={'k': 'equalgroups', 'groups': 2, 'each': 4}),
        dict(mode='build', prompt='Use counters in equal groups to show 4 equal groups of 2.', correct_when='Builds it: 4 plates with 2 counters on each', tool={'k': 'equalgroups', 'groups': 4, 'each': 2}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. One group has 3. The groups are not equal.', tool={'k': 'partwhole', 'whole': 11, 'parts': [4, 4, 3]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'There are ___ equal groups of ....', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': 'There are 3 equal groups of ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 3 and 10 (or holds up the cards): 3 equal groups of 10', tool={'k': 'tenframe', 'count': 10, 'frames': 1}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'There are ___ equal groups of ....', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'There are 5 equal groups of ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 5 and 2 (or holds up the cards): 5 equal groups of 2', tool={'k': 'equalgroups', 'groups': 5, 'each': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'There are ___ equal groups of ....', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': 'There are 2 equal groups of ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 2 and 5 (or holds up the cards): 2 equal groups of 5', tool={'k': 'equalgroups', 'groups': 2, 'each': 5}),
        dict(mode='build', prompt='Use counters in equal groups to show 3 equal groups of 4.', correct_when='Builds it: 3 plates with 4 counters on each', tool={'k': 'equalgroups', 'groups': 3, 'each': 4}),
        dict(mode='point', prompt='Point to all the pictures that show 4 equal groups of 3.', correct_when='Points to A and C', tool={'k': 'equalgroups', 'groups': 4, 'each': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'There are ___ equal groups of ....', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'There are 5 equal groups of ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 5 and 2 (or holds up the cards): 5 equal groups of 2', tool={'k': 'equalgroups', 'groups': 5, 'each': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'There are ___ equal groups of ....', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': 'There are 3 equal groups of ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 3 and 3 (or holds up the cards): 3 equal groups of 3', tool={'k': 'counters', 'n': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ equal groups of ...', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 equal groups of ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'Show the 3rd missing number.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'Show the 4th missing number.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': 'Show the 5th missing number.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': '___: ... dates.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '20: ___ dates.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}], correct_when='Says 4 equal groups of 5; 5, 10, 15, 20: 20 dates (or holds up the cards): 4 equal groups of 5; 5, 10, 15 ...', tool={'k': 'equalgroups', 'groups': 4, 'each': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'A has ___ groups of ....', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': 'A has 3 groups of ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'B has ___ groups of ....', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'B has 5 groups of ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 3, 5, 5 and 3 (or holds up the cards): 3 groups of 5; 5 groups of 3 (different groups)', tool={'k': 'equalgroups', 'groups': 3, 'each': 5}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'There are ___ equal groups of ....', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'There are 5 equal groups of ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 5 and 4 (or holds up the cards): 5 equal groups of 4', tool={'k': 'equalgroups', 'groups': 5, 'each': 4}),
        dict(mode='build', prompt='Use counters in equal groups to show 2 equal groups of 6.', correct_when='Builds it: 2 plates with 6 counters on each', tool={'k': 'equalgroups', 'groups': 2, 'each': 6}),
    ],
})
