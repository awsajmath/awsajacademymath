"""Grade 1 · Count objects to 100 by making 10s (G1 W04).
Sources: WRM Year 2 Autumn Block 1 (Place value) Step 2 teaching slides and its Guide D teaching guide (Curriculum
Hub). Group objects into 10s to count them quickly: count the groups in tens, then count on the ones: “There are ___
groups of 10 and ___ more. The number is ___.” Pictures: straw bundles, circled groups of 10, loose objects to group,
rows of 10 cubes. CCSS test type added (NBT test Q2): count a big picture of single cubes in rows of 10 with a part row.
Test formats practised: 4-option multiple choice, True / False, "Explain". Simplified for Grade 1 (SPED / ELL).
Year build yb73."""
from defs._yb73 import (N, attach, finish_warm, guide, gd, big, fr, frs, wq, Wm, calc, mc, tf_rows, frames, straws,
                        cube_rows, yes_no, lines, BU_T, TF_T, HUN_T)
from defs._yb40 import loops, rows10

TO = "{B} groups of 10"
MORE = "{B} more"
LONG = ("{B} groups of 10 and {B} more", "The number is {B}.")
NUM = "{B} in all"
CUBES = "There are {B} cubes."

WARM4 = [
    calc("10 + 4 =", "14", "Add", "fluency"),
    Wm(fr("20, 30, {B}"), "40", "Count in tens: 20, 30, ___", "Count in tens", "last week"),
    Wm(big("6 + {B} = 10"), "4", "6 + ___ = 10", "Number bonds to 10", "last month"),
    Wm(wq("How many?", frames(10, 3, cell=44)), "13", "How many? A full ten frame and 3.", "Teen numbers", "last term"),
]

L = dict(
    id="G1_Count_objects_to_100_by_making_10s", warm_h=30, check_h=46,
    tools=["bundles", "hundred", "tenframe", "counters"],
    grade="Grade 1",
    title="Count objects to 100 by making 10s",
    ican="I can count objects by making groups of 10.",
    ccss="1.NBT.A.1, 1.NBT.B.2",
    wrm="WRM Year 2 · Autumn Block 1 · Step 2",
    prereq=[
        dict(q=big("10, 20, 30, 40, {B}"), a="50", slide="10, 20, 30, 40, ___"),
        dict(q=wq("How many?", frames(10, 4, cell=44)), a="14", slide="How many? A full ten frame and 4."),
        dict(q=big("3 tens = {B}"), a="30", slide="3 tens = ___"),
    ],
    intro=dict(
        vocab=[("groups of 10", "10 things together"), ("ones", "the things that are not in a group of 10"),
               ("count", "say the numbers in order")],
        svg=straws(4, 3),
        rule="Make groups of 10. Count the groups in tens. Then count on the ones.",
        stem="There are ___ groups of 10 and ___ more. The number is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Count the straws.", svg=straws(3, 6), work=frs(*LONG), a="3 groups of 10 and 6 more. 36.",
             notes="Count the bundles in tens: 10, 20, 30. Count on the loose straws: 31 ... 36."),
        dict(wide=True, prompt="Circle groups of 10. Count.", svg=rows10("apple", 23, s=40, per=8), work=frs(*LONG),
             a="2 groups of 10 and 3 more. 23.", notes="Circle 10 apples, then 10 more. 3 are left: 10, 20, 21, 22, 23."),
    ],
    wedo=[
        dict(prompt="Count the stars.", svg=loops("star", 4, 5, s=30, gpr=2), work=frs(TO, NUM), a="4 groups of 10 and 5 more. 45."),
        dict(prompt="Count the cubes. Write how many.", svg=cube_rows(48), work=fr(CUBES), a="48"),
        dict(prompt="Tiny says: “There are 24 straws.” Is Tiny correct? Explain.", svg=straws(4, 2, h=120), work=yes_no() + fr(LONG[1]),
             a="No. 4 groups of 10 is 40, and 2 more: 42."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the straws.", svg=straws(2, 7), work=frs(TO, NUM), a="2 groups of 10 and 7 more. 27."),
        dict(stars=1, prompt="Count the stars.", svg=loops("star", 5, 1, s=30, gpr=2), work=frs(TO, NUM), a="5 groups of 10 and 1 more. 51."),
        dict(stars=1, prompt="Count the cubes. Write how many.", svg=cube_rows(35), work=fr(CUBES), a="35"),
        dict(stars=2, prompt="Circle groups of 10. Count.", svg=rows10("ball", 32, s=38, per=8), work=frs(TO, NUM),
             a="3 groups of 10 and 2 more. 32."),
        dict(stars=2, prompt="How many cubes? Circle the answer.", svg=cube_rows(67, s=26), work=mc(["57", "67", "76", "607"]), a="b) 67"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("5 groups of 10 and 3 more is 53.", "8 groups of 10 is 18."),
             a="True. False: 8 groups of 10 is 80."),
        dict(stars=3, prompt="There are 6 bags of 10 dates. There are 4 more dates. How many dates are there?",
             work=frs(*LONG[:1], "There are {B} dates."), a="6 groups of 10 and 4 more. 64 dates."),
        dict(stars=3, prompt="Ali has 9 groups of 10 and 10 more. Ali says: “That is 910.” Is Ali correct? Explain.",
             work=yes_no() + fr(LONG[1]) + lines(1), a="No. 10 more is 1 more group of 10. 10 groups of 10 is 100."),
    ],
    exit=[
        dict(wide=True, prompt="Count the straws.", svg=straws(3, 6, h=120), work=frs(*LONG), a="3 groups of 10 and 6 more. 36."),
        dict(wide=True, prompt="Count the cubes. Write how many.", svg=cube_rows(42, s=30), work=fr(CUBES), a="42"),
    ],
)
L["student_intro"] = "In this lesson we will count big groups. We make groups of 10 to count fast."
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 1 · Step 2 · Count objects to 100 by making 10s"
L["guide_url"] = "https://drive.google.com/file/d/1db39Zq5O4RHiRqZuKAf948bwG8An_8v_/view"
L["guide"] = guide(
    one="Grouping objects into 10s makes them quick and sure to count: “There are ___ groups of 10 and ___ more. The number is ___.”",
    dnm="Count the groups in TENS (10, 20, 30), not in ones (1, 2, 3). Count the groups first, then the ones, wherever they are.",
    model="Straw bundles (10 straws with a band), circled groups of 10, rows of 10 cubes.",
    avoid="Counting every object in ones; saying “3 groups” as 3; writing 910 for 9 tens and 10.",
    strands=["add (fluency)", "count in tens (last week)", "number bonds to 10 (last month)", "teen numbers (last term)"],
    checks=["10, 20, 30, 40, 50.", "A full ten frame and 4 is 14.", "3 tens = 30."],
    gate="if a student cannot count in tens to 100, stop: count in tens on a hundred square first.",
    vocab=[("groups of 10", "10 things together"), ("ones", "the things not in a group of 10"), ("count", "say the numbers in order")],
    words=["“How many groups of 10?”", "“How many more?”", "“Which was easier to count? Why?”"],
    routine="Make groups of 10 → count the groups in tens → count on the ones → say the number.",
    route=["Loose apples vs groups of 10: which is easier to count?", "Straws: 3 bundles and 6 loose: 10, 20, 30, 31 ... 36.",
           "Circle groups of 10 in a picture, then count.", "Rows of 10 cubes: count the full rows in tens, then the part row."],
    ido_watch=["<b>Counts every apple in ones:</b> “Circle 10 first. Then count the groups in tens.”", "<b>Says 3 for 3 bundles:</b> “Each bundle is 10. Count: 10, 20, 30.”"],
    talk="Partner A points to each group and counts in tens. Partner B counts on the ones. Swap.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Count the bundles first. How many groups of 10?”", "<b>Counts the part row as 10:</b> “Is this row full? Count it in ones.”"],
    stuck="Use real straws and bands. Bundle 10, then count the bundles in tens.",
    indep="Check every student's first ★ problem within 2 minutes. Straws, bands and cubes on the tables.",
    skip="Protect: count groups in tens, then the ones (★). Leave the Explain problem until counting is secure.",
    exits=["36. Shows: counts bundles in tens, then the ones.", "42. Shows: counts rows of 10, then the part row."],
    show="Tiny's straws: 2 loose, then 4 bundles. “Tiny says 24. Do you agree? Why?” (4 tens and 2 more: 42.)",
    stems="“There are ___ groups of 10 and ___ more.” “The number is ___.” “I count in tens: 10, 20, 30.”",
    support="Straws and bands, cubes in rods of 10, ten frames, a hundred square.",
)
finish_warm(L, WARM4, "Counters for box 1; a hundred square for box 2; a ten frame for box 3; ten frames for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: groups of 10, ones, count.",
                      point="A group of 10 is 1 ten, so we count the groups 10, 20, 30. That is much faster than counting each one, and we make fewer mistakes.",
                      ell="Hold up a bundle: “a group of 10”. Hold up 1 straw: “1 one”. Choral count in tens. Partner, then alone.",
                      student="“There are 4 groups of 10 and 3 more. The number is 43.”",
                      tier2="Real straws: count 10, put a band on. Then point to each bundle: 10, 20, 30, 40.",
                      watch="Students who count each straw in ones. Response: “This is a group of 10. Count it as 10.”")

attach(L, {
    "prereq": [
        N("In this problem we count in tens.", "Each step is 1 more ten: 40 and 10 more is 50.", ["Say 10, 20, 30, 40.", "1 more ten: 50.", "Write 50."],
          "Choral count in tens.", "Point on a hundred square.", "Writing 41. Response: “We count in tens, not ones.”", tools=[HUN_T(multiples=10)]),
        N("In this problem we count a teen number.", "A full frame is 10. 4 more is 14.", ["Say 10 for the full frame.", "Count on 4: 11, 12, 13, 14."],
          "Frame: “10 and 4 more is ___.”", "Real ten frames.", "Counting all from 1. Response: “The full frame is 10.”", tools=[TF_T(10, 4)]),
        N("In this problem we say tens.", "3 tens is 3 groups of 10: 30.", ["Count in tens: 10, 20, 30."], "Frame: “3 tens = ___.”",
          "3 bundles of straws.", "Writing 3. Response: “3 tens. Count: 10, 20, 30.”",
          stuck="Gate: if counting in tens is not secure, count on a hundred square first.", tools=[BU_T(3, 0)]),
    ],
    "ido": [
        N("In this problem we count straws.", "Each bundle is 10, so we count the bundles in tens. Then we count on the loose ones.",
          ["Point to each bundle: 10, 20, 30.", "Count on the loose: 31 ... 36.", "Say: “3 groups of 10 and 6 more.”", "Write 36."],
          "Point to a bundle. Frame: “This is a group of 10.”", "Real straws and bands.", "Counting all 36 in ones. Response: “Count the bundles in tens.”",
          say="“How many groups of 10?”", tools=[BU_T(3, 6)]),
        N("In this problem we make the groups.", "Loose apples are slow to count. Circle 10, then 10 more: now we count 10, 20, then 21, 22, 23.",
          ["Count 10 apples. Circle them.", "Circle 10 more.", "3 are left.", "10, 20, 21, 22, 23."],
          "Frame: “There are 2 groups of 10 and 3 more.”", "Real counters: make piles of 10 first.",
          "Circling 9 or 11. Response: “Count again: exactly 10.”", say="“Which was easier to count? Why?”", tools=[BU_T(2, 3)]),
    ],
    "wedo": [
        N("In this problem we count circled groups.", "4 groups of 10 is 40; 5 more is 45.", ["Count the loops in tens: 10, 20, 30, 40.", "Count on: 41 ... 45."],
          "Partners count: one the groups, one the ones.", "Point to each loop.", "Writing 9 (4 + 5). Response: “Each loop is 10.”", tools=[BU_T(4, 5)]),
        N("In this problem we count rows of 10 cubes.", "Each full row is 10. 4 rows is 40; the part row has 8: 48.", ["Check: is the row full? 10.", "Count full rows in tens: 10, 20, 30, 40.", "Count the part row: 41 ... 48."],
          "Frame: “There are ___ cubes.”", "Cover the part row with paper first.", "Counting the part row as 10. Response: “Is this row full?”", tools=[BU_T(4, 8)]),
        N("In this problem we check Tiny.", "Tiny counted the loose straws first as tens. 4 bundles is 40, and 2 more: 42.",
          ["Count the bundles in tens: 40.", "Count on the 2 loose: 42.", "Circle No."], "Frame: “I disagree because ___.”",
          "Real straws: 4 bundles and 2 loose.", "Agreeing with Tiny. Response: “Which are the groups of 10?”", tools=[BU_T(4, 2)]),
    ],
    "youdo": [
        N("In this problem we count straws.", "2 bundles is 20; 7 more is 27.", ["10, 20.", "21 ... 27.", "Write 27."], "Frame: “2 groups of 10 and 7 more.”",
          "Real straws.", "Writing 9. Response: “Each bundle is 10.”", tell="“Count the bundles first.”", tools=[BU_T(2, 7)]),
        N("In this problem we count groups of stars.", "5 groups of 10 is 50; 1 more is 51.", ["10, 20, 30, 40, 50.", "51."], "Frame: “5 groups of 10 and 1 more.”",
          "Point to each loop.", "Writing 6. Response: “Count the loops in tens.”", tell="“Count the loops in tens.”", tools=[BU_T(5, 1)]),
        N("In this problem we count cubes.", "3 full rows is 30; the part row has 5: 35.", ["Count full rows: 10, 20, 30.", "Count the part row: 31 ... 35."],
          "Frame: “There are ___ cubes.”", "Cover the part row.", "Counting 4 rows as 40. Response: “Is the last row full?”", tell="“Check if the last row is full.”",
          tools=[BU_T(3, 5)]),
        N("In this problem we make groups of 10.", "Circle 10 balls, 3 times. 2 are left: 32.", ["Circle 10.", "Circle 10, then 10.", "2 left.", "10, 20, 30, 31, 32."],
          "Frame: “3 groups of 10 and 2 more.”", "Cross out each ball as you count.", "Circling groups of 8 (the row). Response: “Count 10 each time.”",
          tell="“Each group has exactly 10.”", tools=[BU_T(3, 2)]),
        N("In this problem we choose the answer.", "6 full rows is 60, and 7 more is 67.", ["Count full rows: 60.", "Count on: 67.", "Circle b)."],
          "Frame: “There are ___ cubes.”", "Point to each row.", "Circling 76 (swaps). Response: “How many full rows? That is the tens.”",
          tell="“Tens first, then ones.”", tools=[BU_T(6, 7)]),
        N("In this problem we check 2 sentences.", "5 groups of 10 and 3 more is 53: true. 8 groups of 10 is 80, not 18.",
          ["Count in tens for each.", "Circle True, then False."], "Frame: “8 groups of 10 is ___.”", "Bundles of straws.",
          "Circling True for 18. Response: “Count 8 groups in tens.”", tell="“Count in tens.”", tools=[BU_T(8, 0)]),
        N("In this problem we count dates.", "Each bag is 10 dates: 6 bags is 60; 4 more is 64.", ["10, 20, 30, 40, 50, 60.", "61 ... 64.", "64 dates."],
          "Pre-teach “bag of 10”. Frame: “There are ___ dates.”", "Bundles for the bags.", "Writing 10. Response: “Each bag has 10.”",
          tell="“1 bag is a group of 10.”", reveals="Groups in a story. Skip if overloaded.", tools=[BU_T(6, 4)]),
        N("In this problem we explain Ali's mistake.", "10 more is 1 more group of 10. 9 groups and 1 group is 10 groups: 100.",
          ["10 more makes 1 more group.", "10 groups of 10.", "Count: 10, 20 ... 100."], "Frame: “Ali is wrong because ___.”",
          "A hundred square: count in tens down the last column.", "Agreeing with Ali. Response: “Count in tens: 10, 20 ... 90, then 10 more?”",
          tell="“10 more makes 1 more group of 10.”", reveals="Knows 10 tens is 100. Skip if overloaded.", tools=[BU_T(9, 10)]),
    ],
    "exit": [
        N("In this problem we count straws.", "3 bundles is 30; 6 more is 36.", ["10, 20, 30, then 31 ... 36."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 9. Note it.", reveals="Counts groups in tens, then ones."),
        N("In this problem we count cubes.", "4 full rows is 40; 2 more is 42.", ["Count rows, then the part row."], "Read the question aloud.",
          "Read aloud.", "Writing 50. Note it.", reveals="Counts rows of 10 and a part row."),
    ],
})
