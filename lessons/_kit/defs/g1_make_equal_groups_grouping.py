"""Grade 1 · Make equal groups – grouping.
Sources: WRM Y2 Spring Block 2 (Multiplication and division) Step 7 teaching slides, worksheet, answers and its Guide D
teaching guide (Curriculum Hub). Grouping starts with a total, makes equal groups of a SET SIZE and counts how many
groups: “There are ___ altogether, in equal groups of ___. There are ___ groups.” Written as total ÷ group size =
number of groups; the number line shows the groups as equal jumps. Test formats practiced: How many groups of n can be
made from N (with and without a picture), true or false, circle 1 answer, Explain, a 2-step word problem with its own
working grid (work=True). Pictures are our own (counters in rows and rings, plates, number lines with jumps).
Year build yb62."""
from lessons import yes_no, lines
from defs._yb43 import (N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, calc, mc, choices, big, plates, loose, finish36, SF,
                        count5, bar_parts)
from defs._yb62 import ring_groups, nl0, gurl

DIV = lambda t, g: big(f"{t} ÷ {g} = {{B}}")
GR = lambda: fr("There are {B} groups.")

WARM4 = [
    calc("8 + 8 =", "16", "Addition", "fluency"),
    Wm(wq("Count in 5s.", count5([5, 10, 15, None, None], cell=58, h=52, fs=26)), "20, 25", "5, 10, 15, ___, ___", "Counting", "last month"),
    Wm(wq("Share 12 into 3 equal groups.", plates([4, 4, 4], r=9)) + big("{B} in each group"), "4", "12 shared into 3 groups. How many in each group?",
       "Sharing", "last week"),
    calc("53 − 20 =", "33", "Subtraction", "last term"),
]

L = dict(
    id="G1_Make_equal_groups_grouping", warm_h=30, check_h=46,
    tools=["equalgroups", "counters", "numberline", "barmodel"],
    grade="Grade 1",
    title="Make equal groups – grouping",
    ican="I can put a total into equal groups of a size. I can count the groups.",
    ccss="3.OA.A.2",
    wrm="WRM Year 2 · Spring Block 2 · Step 7",
    prereq=[
        dict(q=wq("Are the groups equal? Circle.", plates([3, 2, 3], r=10)) + yes_no(), a="no", slide="Are the groups equal?"),
        dict(q=wq("Count in 2s.", count5([2, 4, 6, None], cell=58, h=52, fs=26)), a="8", slide="Count in 2s: 2, 4, 6, ___"),
        dict(q=wq("How many groups of 2?", ring_groups(3, 2, r=14)) + big("{B}"), a="3", slide="How many groups of 2?"),
    ],
    intro=dict(
        vocab=[("group", "put things together in equal sets"), ("equal groups", "the same number in each group"), ("divide", "÷: split a total into equal groups")],
        svg=ring_groups(5, 3, r=13),
        rule="15 counters in groups of 3. Circle 3, then 3 more, until none are left. Count the groups: 5. 15 ÷ 3 = 5.",
        stem="There are ___ altogether, in equal groups of ___. There are ___ groups.",
    ),
    ido=[
        dict(prompt="10 apples. 2 apples on each plate. How many plates?", svg=ring_groups(5, 2, r=20), work=fr("There are {B} plates.") + DIV(10, 2),
             a="5 plates; 10 ÷ 2 = 5", notes="10 altogether. Groups of 2. Ring 2, then 2 more, until none are left. Count the rings: 5."),
        dict(prompt="Find 30 ÷ 10 on the number line.", svg=nl0(0, 30, 10, W_=380, fs=26, jumps=[(0, 10, ""), (10, 20, ""), (20, 30, "")]),
             work=fr("30 is made of {B} groups of 10.") + DIV(30, 10), a="3; 30 ÷ 10 = 3",
             notes="Each jump is a group of 10. Count the jumps: 1, 2, 3. 3 groups of 10 make 30."),
    ],
    wedo=[
        dict(prompt="15 counters. Circle groups of 3.", svg=loose(15, per=5, r=15), work=GR() + DIV(15, 3), a="5 groups; 15 ÷ 3 = 5"),
        dict(prompt="Circle groups of 5.", svg=loose(20, per=10, r=13), work=GR() + DIV(20, 5), a="4 groups; 20 ÷ 5 = 4"),
        dict(prompt="Find 30 ÷ 5 on the number line.", svg=nl0(0, 30, 5, W_=380, fs=24, jumps=[(i, i + 5, "") for i in range(0, 30, 5)]),
             work=fr("30 is made of {B} groups of 5.") + DIV(30, 5), a="6; 30 ÷ 5 = 6"),
        dict(prompt="Sam says: “40 counters only make equal groups of 4 and 10.” Is Sam right? Explain.", work=yes_no() + lines(1),
             a="No. 40 also makes groups of 2, 5, 8 and 20."),
    ],
    youdo=[
        dict(stars=1, prompt="12 counters. Circle groups of 2.", svg=loose(12, per=6, r=15), work=GR(), a="6"),
        dict(stars=1, prompt="How many groups of 4?", svg=ring_groups(3, 4, r=18, per_row=2), work=DIV(12, 4), a="3"),
        dict(stars=1, prompt="18 counters. Circle groups of 3.", svg=loose(18, per=6, r=14), work=GR() + DIV(18, 3), a="6 groups; 18 ÷ 3 = 6"),
        dict(stars=2, wide=True, prompt="Find 20 ÷ 2 on the number line.", svg=nl0(0, 20, 2, W_=520, fs=26, jumps=[(i, i + 2, "") for i in range(0, 20, 2)]),
             work=DIV(20, 2), a="10"),
        dict(stars=2, prompt="24 pencils. 2 pencils in each pot. How many pots?", svg=loose(24, per=12, r=11), work=fr("There are {B} pots.") + DIV(24, 2),
             a="12 pots; 24 ÷ 2 = 12"),
        dict(stars=2, prompt="How many groups of 5 can you make from 35? Circle 1.", work=mc(["5", "7", "30"]), a="b) 7"),
        dict(stars=3, wide=True, prompt="Circle True or False.", work=big("50 ÷ 10 = 5") + TF, a="True. 5 groups of 10 make 50."),
        dict(stars=3, wide=True, work=True,
             prompt="Ali has 10 red cubes and 10 blue cubes. He makes towers of 5 cubes. How many towers does he make?",
             a="10 + 10 = 20; 20 ÷ 5 = 4 towers"),
    ],
    exit=[
        dict(wide=True, prompt="10 apples. 2 apples on each plate.", svg=loose(10, per=10, r=15), work=fr("There are {B} plates.") + DIV(10, 2), a="5; 10 ÷ 2 = 5"),
        dict(wide=True, prompt="How many groups of 3 can you make from 15?", work=big("{B} groups"), a="5 (15 ÷ 3 = 5)"),
    ],
)
L["student_intro"] = "In this lesson we will put a total into equal groups of a size. We count how many groups."
finish_warm(L, WARM4, "Make 10 first with cubes; count in 5s on a hundred square; deal counters onto 3 plates; subtract 2 tens on a hundred square.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 2 · Step 7 · Make equal groups – grouping"
L["guide_url"] = gurl("G1", 5, 7)
L["guide"] = guide(
    one="Grouping makes equal groups of a set size from a total and counts how many groups: “There are ___ altogether, in equal groups of ___. There are ___ groups.” We write total ÷ group size = groups.",
    dnm="we know the SIZE of each group and count the GROUPS (sharing is the other way round). Circle a group, then the next, until none are left.",
    model="Counters in rows, circled in groups; then a number line where each jump is 1 group.",
    avoid="Confusing grouping with sharing (dealing one at a time). Remainders.",
    strands=["addition (fluency)", "counting (last month)", "sharing (last week)", "subtraction (last term)"],
    checks=["3, 2 and 3 are not equal groups.", "Count in 2s: 2, 4, 6, 8.", "3 groups of 2."],
    gate="if equal groups are not secure, stay with counters and plates. Run the TA pre-teach: put 12 cubes into groups of 2 and count the groups.",
    vocab=[("group", "put things together in equal sets"), ("equal groups", "the same number in each group"), ("divide", "÷: split a total into equal groups")],
    words=["“How many altogether?”", "“How many in each group?”", "“How many groups did you make?”", "“15 ÷ 3 = 5: 15 in groups of 3 is 5 groups.”"],
    routine="Say the total and the group size, circle a group, circle the next until none are left, count the rings, say the stem, write the division.",
    route=["Say the total and the group size.", "Circle 1 group, then the next, until none are left.", "Count the groups.",
           "Say the stem; write total ÷ group size = groups.", "Show it on a number line: 1 jump = 1 group."],
    ido_watch=["<b>Writes the group size as the answer</b>: “That is how many IN a group. How many groups?”",
               "<b>Counts the marks, not the jumps</b>: “Point to each jump: 1 group, 2 groups …”"],
    talk="Partner A circles the groups. Partner B counts the groups and says “There are ___ altogether, in equal groups of ___. There are ___ groups.” Swap.",
    wedo_watch=["<b>Leaves counters out</b>: “Are any left? Every counter goes in a group.”",
                "<b>Agrees with Sam</b>: “Try groups of 5 with 40 counters. Do they work?”"],
    stuck="Use real counters and paper plates. Put 2 on each plate until none are left, then count the plates.",
    indep="Check every student's first ★ problem within 2 minutes. Counters on the tables. Read each question aloud. The ★★★ word problem has grid paper.",
    skip="Protect: circle groups of a size, count the groups, write the division. Leave the number lines and the 2-step problem until grouping is secure.",
    exits=["10 ÷ 2 = 5: groups of a size, counts the groups, writes the division.", "15 in groups of 3: 5 groups, without a picture."],
    show="Show 12 counters in groups of 4 and 12 shared into 4 groups. “What is the same? What is different?” (Both 12; groups of 4 make 3 groups.)",
    stems="“There are ___ altogether.” “There are ___ in each group.” “There are ___ groups.” “___ ÷ ___ = ___.”",
    support="Counters, paper plates or hoops, cubes, a number line in 2s, 5s and 10s.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: group, equal groups, divide.",
                      point="When we group, we know how many go in each group. We count how many groups we can make, so 15 in groups of 3 is 5 groups.",
                      ell="Circle 3 real counters with a finger: “a group of 3.” Count the rings: “5 groups.” Students echo.",
                      student="“There are 15 altogether, in equal groups of 3. There are 5 groups.” Rehearse: choral, partner, on your own.",
                      tier2="Give real counters. Push 3 together at a time before any writing.")

EG = lambda g, e, item="counters": {"k": "equalgroups", "groups": g, "each": e, "item": item}
NL = lambda to, step: {"k": "numberline", "from": 0, "to": to, "step": step, "labels": "all", "jumps": [[i, i + step, ""] for i in range(0, to, step)]}
attach(L, {
    "prereq": [
        N("In this problem we check if the groups are equal.", "3, 2 and 3 are not all the same, so the groups are not equal.", ["Count each plate.", "One plate has 2.", "Circle no."],
          "Frame: “The groups are not equal.”", "Count real counters on plates.", "Circling yes. Response: “Count every plate.”", tools=[EG(3, 3)],
          stuck="Gate: if equal groups are not secure, run the TA pre-teach first."),
        N("In this problem we count in 2s.", "Each number is 2 more: 8.", ["Say 2, 4, 6.", "2 more: 8."], "Chorus with a clap.", "Use a number line in 2s.",
          "Writing 7. Response: “We jump 2.”", tools=[NL(10, 2)]),
        N("In this problem we count groups of 2.", "There are 3 rings, each with 2: 3 groups.", ["Touch each ring.", "Count: 3."], "Frame: “There are 3 groups of 2.”",
          "Real counters in pairs.", "Writing 6. Response: “6 is altogether. How many groups?”", tools=[EG(3, 2)]),
    ],
    "ido": [
        N("In this problem we put 10 apples on plates, 2 on each.", "We know the size of each group (2). We count the groups: 10 apples make 5 plates, so 10 ÷ 2 = 5.",
          ["Say: 10 altogether, 2 on each plate.", "Circle 2, then 2 more.", "Stop when none are left.", "Count the groups: 5. Write 10 ÷ 2 = 5."],
          "Point: “a group of 2.” Frame: “There are 5 plates.”", "Put real counters on paper plates, 2 each.",
          "Writing 2. Response: “2 is on each plate. How many plates?”", say="“How many groups did you make?”",
          student="“There are 10 altogether, in equal groups of 2. There are 5 groups.”", tools=[EG(5, 2, "apples")]),
        N("In this problem we use a number line.", "Each jump of 10 is 1 group of 10. 3 jumps reach 30, so 30 ÷ 10 = 3.",
          ["Start at 0.", "Jump 10 each time.", "Stop at 30.", "Count the jumps: 3."], "Frame: “30 is made of 3 groups of 10.”",
          "3 ten rods along the line.", "Counting the numbers (4). Response: “Count the jumps.”", tools=[NL(30, 10)]),
    ],
    "wedo": [
        N("In this problem we circle groups of 3.", "15 in groups of 3 makes 5 groups: 3, 6, 9, 12, 15.", ["Circle 3.", "Circle the next 3.", "Count the groups: 5."],
          "Partner talk: “There are 5 groups of 3.”", "Push real counters into groups.", "Groups of different sizes. Response: “Count 3 in every ring.”", tools=[EG(5, 3)]),
        N("In this problem we circle groups of 5.", "20 in groups of 5 makes 4 groups.", ["Circle 5.", "Circle the next 5.", "Count: 4 groups."],
          "Count in 5s: 5, 10, 15, 20.", "Cover 5 with a hand at a time.", "Writing 5. Response: “How many groups?”", tools=[EG(4, 5)]),
        N("In this problem we use a number line.", "6 jumps of 5 reach 30: 30 ÷ 5 = 6.", ["Count the jumps.", "Write 6."], "Frame: “30 is made of 6 groups of 5.”",
          "Point to each jump.", "Writing 5. Response: “Count the jumps, not the size.”", tools=[NL(30, 5)]),
        N("In this problem we check what Sam says.", "40 also makes groups of 2, 5, 8 and 20, so Sam is not right.", ["Try groups of 5: 5, 10 … 40.", "It works.", "Circle no. Explain."],
          "Frame: “Sam is not right because ___.”", "40 counters; try groups of 5.", "Agreeing with Sam. Response: “Try groups of 5.”", tools=[EG(8, 5)]),
    ],
    "youdo": [
        N("In this problem we circle groups of 2.", "★ 12 in groups of 2: 6 groups.", ["1. Circle 2.", "2. Circle the next 2.", "3. Count the groups."],
          "Frame: “There are 6 groups.”", "Real counters in pairs.", "Writing 2. Response: “How many groups?”", tell="“Count the rings.”", tools=[EG(6, 2)]),
        N("In this problem we count groups of 4.", "★ 3 groups of 4 make 12: 12 ÷ 4 = 3.", ["1. Count the rings: 3.", "2. Write 3."],
          "Frame: “12 ÷ 4 = 3.”", "Real counters in fours.", "Writing 4. Response: “How many rings?”", tell="“The answer is the number of groups.”", tools=[EG(3, 4)]),
        N("In this problem we circle groups of 3.", "★ 18 in groups of 3: 6 groups.", ["1. Circle 3 at a time.", "2. Count the groups.", "3. Write 6 and the division."],
          "Frame: “18 ÷ 3 = 6.”", "Real counters.", "Counters left out. Response: “Every counter goes in a group.”", tell="“Circle each row from the left.”", tools=[EG(6, 3)]),
        N("In this problem we use a number line.", "★★ 10 jumps of 2 reach 20: 20 ÷ 2 = 10.", ["1. Count the jumps.", "2. Write 10."], "Frame: “20 is made of 10 groups of 2.”",
          "Point to each jump.", "Writing 2. Response: “Count the jumps.”", tell="“1 jump is 1 group.”", tools=[NL(20, 2)]),
        N("In this problem pencils go into pots, 2 in each.", "★★ 24 in groups of 2: 12 pots.", ["1. Total: 24.", "2. 2 in each pot.", "3. Count in 2s to 24: 12 groups."],
          "Frame: “There are 12 pots.”", "Circle pairs on the picture.", "Writing 2. Response: “How many pots?”", tell="“Find the total and the group size first.”",
          tools=[EG(12, 2, "pencils")]),
        N("In this problem we choose the number of groups.", "★★ 35 in groups of 5: 7 groups (a test format: circle 1 answer).",
          ["1. Count in 5s to 35.", "2. Count the 5s: 7.", "3. Circle b."], "Read the 3 choices aloud.", "35 counters in groups of 5.",
          "Circling 5. Response: “5 is the group size.”", tell="“Count in 5s. Count how many 5s.”", tools=[EG(7, 5)]),
        N("In this problem we check a division.", "★★★ 50 in groups of 10: 5 groups. True.", ["1. Count in 10s to 50.", "2. Count the 10s: 5.", "3. Circle True."],
          "Frame: “It is true. 5 groups of 10 make 50.”", "5 ten rods.", "Circling False. Response: “Count in 10s.”", tell="“Check with counting in 10s.”",
          reveals="Checks a division. Skip if overloaded.", tools=[NL(50, 10)]),
        N("In this problem Ali makes towers. It has 2 steps.", "★★★ First the total: 10 + 10 = 20. Then groups of 5: 20 ÷ 5 = 4 towers.",
          ["Step 1: 10 + 10 = 20 cubes.", "Step 2: groups of 5: 4.", "Write 4 towers."], "Frame: “First ___. Then ___.”",
          "Real cubes: 2 colors, then towers of 5.", "Grouping only 10. Response: “How many cubes altogether?”",
          tell="“2 steps: find the total, then make groups.”", reveals="Solves a 2-step problem. Skip if overloaded.", tools=[EG(4, 5, "cubes")]),
    ],
    "exit": [
        N("In this problem apples go on plates, 2 on each.", "5 plates: 10 ÷ 2 = 5.", ["Circle groups of 2.", "Count the groups."], "Read the question aloud.", "Allow counters.",
          "Writing 2. Note it.", reveals="Groups of a size; counts the groups; writes the division."),
        N("In this problem we make groups of 3 from 15.", "5 groups.", ["Count in 3s to 15.", "Count the 3s."], "Read the question aloud.", "Allow counters.",
          "Writing 3. Note it.", reveals="Makes equal groups without a picture."),
    ],
})
finish36(L)
