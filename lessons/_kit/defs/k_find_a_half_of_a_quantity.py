"""Kindergarten · Find a half of a quantity.
Sources: WRM Y1 Summer Block 2 (Fractions) Step 4 teaching slides, worksheet (circle half of 6 pencils, color half of
4 stars and 8 pears, half of 10 and 16 counters, 6 is half of 12, 7 is half of ___), TA pre-teach, true or false
(7 is half of 14) and its Guide D teaching guide (Curriculum Hub). Kindergarten support-block lesson: find half by
sharing into 2 equal groups and counting 1 group: “Half of ___ is ___.” No ½ symbol. Pictures are our own.
Year build yb35."""
from defs._yb35 import (vis, big, fr, choices, TF, w4, wshape, wcmp, wtrack, plates, share_h, rows_of, ringed, arrow_pair,
                        mc, fin, N, guide, learn_guide, warm_guide, CNT, SHARE, EQG, wide3)
from defs._k_w11 import tower

HALF = lambda n="{B}", r="{B}": fr(f"Half of {n} is {r}.")
WH = lambda n, per, kind="counter", s=40: rows_of(n, per, kind, s=s, col="white", write=True)

W4, WARM = w4([
    dict(q=f'Count the cubes.{vis(tower(6, 0, s=34))}{big("{B}")}', a="6", slide="Count the cubes.", strand="Counting", when="fluency"),
    wshape("rectangle", ("circle", "rect", "tri"), "the rectangle (in the middle)"),
    wcmp("smaller", [13, 16], 13),
    dict(q=f'Complete.{big("Double 5 is {B}")}', a="10", slide="Double 5 is ___", strand="Doubles", when="last week"),
])

L = dict(
    id="K_Find_a_half_of_a_quantity", warm_h=30, check_h=48,
    tools=["counters", "equalgroups", "barmodel", "objects"],
    grade="Kindergarten",
    title="Find a half of a quantity",
    ican="I can find half of a group: share it into 2 equal groups.",
    ccss="",
    wrm="WRM Year 1 · Summer Block 2 · Step 4",
    student_intro="In this lesson we will find half of a group. We share it into 2 equal groups. 1 group is half.",
    warm4=W4, warm=WARM, warm_domains=["Counting", "Shape", "Compare", "Doubles"],
    prereq=[
        dict(q=f'Count the stars.{vis(rows_of(6, 6, "star", s=26, gap=6))}{big("{B}")}', a="6", slide="Count the stars."),
        dict(q=f'Are the groups equal?{vis(plates([2, 2], "counter", s=22, r=40))}{choices(["Yes", "No"])}', a="Yes", slide="Are the 2 groups equal?"),
        dict(q=f'Complete.{big("Double 3 is {B}")}', a="6", slide="Double 3 is ___"),
    ],
    intro=dict(
        vocab=[("half", "1 of 2 equal groups"), ("equal groups", "groups with the same number"), ("whole", "all of them")],
        svg=arrow_pair(rows_of(6, 6, "apple", s=40, gap=6), plates([3, 3], "apple", s=32)),
        rule="To find half, share into 2 equal groups. 1 group is half.",
        stem="Half of ___ is ___.",
    ),
    ido=[
        dict(prompt="Share 8 sweets into 2 equal groups. Find half.", svg=share_h(8, 2, "sweet"),
             work=HALF(8), a="Half of 8 is 4."),
    ],
    wedo=[
        dict(prompt="Circle half of the crayons.", svg=rows_of(6, 6, "crayon", s=46, write=True),
             work=HALF(6), a="Circle 3. Half of 6 is 3."),
        dict(prompt="Color half of the counters.", svg=WH(4, 4),
             work=HALF(4), a="Color 2. Half of 4 is 2."),
        dict(prompt="Find half.", svg=rows_of(10, 5, "counter", s=40),
             work=HALF(10), a="Half of 10 is 5."),
        dict(prompt="Find the missing number.", svg=rows_of(14, 7, "counter", s=34),
             work=fr("7 is half of {B}."), a="14"),
    ],
    youdo=[
        dict(stars=1, prompt="Share 4 cookies into 2 groups.", svg=share_h(4, 2, "cookie"),
             work=HALF(4), a="Half of 4 is 2."),
        dict(stars=1, prompt="Color half of the counters.", svg=WH(6, 3),
             work=HALF(6), a="Color 3. Half of 6 is 3."),
        dict(stars=1, prompt="10 is shared into 2 equal groups.", svg=plates([5, 5], "counter", s=28),
             work=HALF(10), a="Half of 10 is 5."),
        dict(stars=2, prompt="Find half of 12. Circle it.", svg=rows_of(12, 6, "counter", s=32),
             work=mc(["6", "10", "2"]), a="a) 6"),
        dict(stars=2, prompt="Find half.", svg=rows_of(16, 8, "counter", s=30),
             work=HALF(16), a="Half of 16 is 8."),
        dict(stars=2, prompt="Find the missing number.", svg=rows_of(10, 5, "counter", s=34),
             work=fr("5 is half of {B}."), a="10"),
        dict(stars=3, prompt="Tiny says half of 8 is 2. Circle True or False.", svg=rows_of(8, 4, "counter", s=36),
             work=TF + HALF(8), a="False. Half of 8 is 4."),
        dict(stars=3, prompt="Find the missing number.", svg=rows_of(6, 6, "star", s=36),
             work=fr("6 is half of {B}."), a="12. Double 6 is 12."),
    ],
    exit=[
        dict(wide=True, prompt="Find half of 8 counters.", svg=rows_of(8, 4, "counter", s=34),
             work=HALF(8), a="Half of 8 is 4."),
        dict(wide=True, prompt="Find the missing number.", svg="",
             work=fr("6 is half of {B}."), a="12"),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 2 · Step 4 · Find a half of a quantity"
L["guide_url"] = "https://drive.google.com/file/d/1ZtrlvPLhEZQgPm52o0TNloCpJhSr31kW/view"
L["guide"] = guide(
    one="To find half of a group, share it into 2 equal groups and count 1 group: “Half of ___ is ___.”",
    dnm="half means 2 EQUAL groups (3 and 3, not 4 and 2). Half and double are opposites: half of 12 is 6 because double 6 is 12.",
    model="Real counters shared onto 2 plates, rows of counters split in the middle, coloring half.",
    avoid="The ½ symbol and written division. Groups that are not equal.",
    strands=["counting (fluency)", "shapes (last term)", "compare numbers (last month)", "doubles (last week)"],
    checks=["Count a group: 6 stars.", "Equal groups: 2 and 2.", "Double 3 is 6."],
    gate="if sharing into 2 equal groups is not secure, share 4 and 6 real cookies onto 2 plates first (TA pre-teach).",
    vocab=[("half", "1 of 2 equal groups"), ("equal groups", "groups with the same number"), ("whole", "all of them")],
    words=["“Share it into 2 equal groups.”", "“Are the 2 groups equal?”", "“1 group is half.”", "“Half of ___ is ___.”"],
    routine="Share into 2 (one at a time), check equal, count 1 group, say the stem. Choral, partner, on your own.",
    route=["8 sweets: deal 1 to each plate until none are left.", "Check: 4 and 4, equal.", "Count 1 plate: half of 8 is 4."],
    ido_watch=["<b>Counts all 8</b>: “Half is only 1 of the 2 groups.”", "<b>Groups not equal</b>: “Share one at a time.”"],
    talk="Partner A shares counters onto 2 plates; partner B checks they are equal and says “Half of ___ is ___.” Swap.",
    wedo_watch=["<b>Colors 3 of 4</b>: “Are the colored and the white the same number?”", "<b>Writes 7 for “7 is half of ___”</b>: “7 is ONE group. Double it.”"],
    stuck="Share real counters onto 2 plates; then count 1 plate.",
    indep="Check every student's first ★ problem within 2 minutes. Counters and 2 plates on the tables. Read each problem aloud.",
    skip="Protect: share into 2 equal groups and count 1 group, to 10. Leave “___ is half of ___” and Tiny until this is secure.",
    exits=["Half of 8 is 4. Shows: shares into 2 equal groups, counts 1 group.", "6 is half of 12. Shows: doubles the half to find the whole."],
    show="True or false: “7 is half of 14.” (True: double 7 is 14, so 14 shared into 2 equal groups is 7 and 7.)",
    stems="“Half of ___ is ___.” “___ is half of ___.” “The groups are equal: ___ and ___.”",
    support="Counters, 2 paper plates each, colored pencils, mini whiteboards.",
)
L["warm_guide"] = warm_guide(["counting", "shapes", "compare numbers", "doubles"],
                             "Touch each cube once; trace each shape; find both numbers on a number track; show 5 and 5 on fingers.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will find half of a group.",
    point="Half is 1 of 2 equal groups: share 6 apples onto 2 plates, each plate has 3, so half of 6 is 3.",
    ell="Pre-teach half, equal groups, whole. Gesture: hands apart for 2 equal groups, one hand up for “half”.",
    student="“Half of ___ is ___.” Rehearse: choral, partner, on your own.",
    tier2="Concrete first: share real counters onto 2 plates, then draw, then say the stem.",
    watch="Students who make 2 groups that are not equal. Response: “Is it fair? Share one at a time.”")

fin(L, {
    "prereq": [
        N("In this problem we count the stars.", "Count each star once: 6.", ["Touch each star.", "Say the last number: 6.", "Write 6."],
          "Frame: “There are 6 stars.”", "Put a counter on each star.", "Counting a star twice. Response: “Touch each one once.”", tools=[CNT(6)]),
        N("In this problem we check if the groups are equal.", "2 and 2 are the same: equal.", ["Count each plate.", "The same? Yes.", "Circle Yes."],
          "Forced choice: “equal or not equal?”", "Pair the counters.", "Circling No. Response: “Count each plate.”", tools=[EQG(2, 2)]),
        N("In this problem we find double 3.", "Double 3 is 3 and 3 more: 6.", ["Show 3 fingers.", "The same again.", "Count all: 6."],
          "Frame: “Double 3 is 6.”", "Fingers on 2 hands.", "Writing 4. Response: “The same again.”", tools=[{"k": "fingers", "n": 6}],
          stuck="Gate: if sharing into 2 equal groups is not secure, share real cookies onto 2 plates first."),
    ],
    "ido": [
        N("In this problem we find half of 8 sweets.", "We share 8 into 2 equal groups: 4 and 4. 1 group is half, so half of 8 is 4.",
          ["Deal 1 sweet to each plate.", "Keep going until none are left.", "Check: 4 and 4, equal.", "Count 1 plate: 4."],
          "Gesture “half”: 1 hand up of 2.", "Real counters and 2 plates.", "Writing 8. Response: “Half is only 1 of the 2 groups.”",
          say="“Share it into 2 equal groups. 1 group is half.”", student="“Half of 8 is 4.”", tools=[SHARE(8, 2, "sweets")]),
    ],
    "wedo": [
        N("In this problem we circle half of 6 crayons.", "Half of 6 is 3: 3 circled, 3 not circled, both groups equal.",
          ["Share 6 into 2 groups in your head or with counters.", "Circle 3 crayons.", "Check: 3 circled, 3 left.", "Write 3."],
          "Partners: A circles, B checks equal. Frame: “Half of 6 is 3.”", "6 real crayons; share them.", "Circling 4. Response: “Are 4 and 2 equal?”",
          tools=[SHARE(6, 2, "crayons")]),
        N("In this problem we color half of 4 counters.", "2 colored and 2 white: equal, so 2 is half of 4.",
          ["Color 1, leave 1.", "Again: color 1, leave 1.", "2 colored, 2 white. Write 2."], "Frame: “Half of 4 is 2.”",
          "Put real counters on the circles; share them.", "Coloring 3. Response: “Colored and white the same?”", tools=[EQG(2, 2)]),
        N("In this problem we find half of 10.", "2 rows of 5: each row is half. Half of 10 is 5.",
          ["Look at the 2 rows.", "Each row is the same: 5.", "Write 5."], "Frame: “Half of 10 is 5.”",
          "Cover 1 row with a card.", "Writing 10. Response: “Count 1 row.”", tools=[EQG(2, 5)]),
        N("In this problem 7 is half of what?", "7 is 1 group. The whole is 2 groups of 7: double 7 is 14.",
          ["7 is 1 of 2 equal groups.", "Count both rows: 14.", "Write 14."], "Frame: “7 is half of 14.”",
          "Count on from 7 along the second row.", "Writing 7 or 3. Response: “7 is ONE group. How many in both?”", tools=[EQG(2, 7)]),
    ],
    "youdo": [
        N("In this problem we find half of 4 cookies.", "Share into 2 plates: 2 and 2. Half of 4 is 2.",
          ["1. Deal 1 to each plate.", "2. Again.", "3. Count 1 plate: 2."], "Frame: “Half of 4 is 2.”",
          "Real counters and 2 plates.", "Writing 4. Response: “Count 1 plate.”", tell="“Share one at a time.”", tools=[SHARE(4, 2)]),
        N("In this problem we color half of 6.", "3 colored and 3 white: equal groups.",
          ["1. Color 1, leave 1, again and again.", "2. Check: 3 and 3.", "3. Write 3."], "Frame: “Half of 6 is 3.”",
          "Counters on the circles.", "Coloring 4. Response: “Same number colored and white?”", tell="“Colored and white must be equal.”", tools=[EQG(2, 3)]),
        N("In this problem 10 is shared on 2 plates.", "5 and 5: 1 plate is half. Half of 10 is 5.",
          ["1. Count 1 plate: 5.", "2. Check the other: 5.", "3. Write 5."], "Frame: “Half of 10 is 5.”",
          "Touch and count 1 plate.", "Writing 10. Response: “Half is 1 plate.”", tell="“Count 1 plate.”", tools=[EQG(2, 5)]),
        N("In this problem we circle half of 12.", "★★ 2 rows of 6: half of 12 is 6 (a test format: circle 1 answer).",
          ["1. Look at the 2 equal rows.", "2. Count 1 row: 6.", "3. Circle a) 6."], "Read the choices aloud.",
          "Cover 1 row.", "Circling 2. Response: “2 is the number of groups. How many in 1?”", tell="“Count 1 row.”", tools=[EQG(2, 6)]),
        N("In this problem we find half of 16.", "★★ 2 rows of 8: each row is half. Half of 16 is 8.",
          ["1. Look at the 2 rows.", "2. Count 1 row: 8.", "3. Write 8."], "Frame: “Half of 16 is 8.”",
          "Cover 1 row with a card.", "Writing 16. Response: “Half is 1 row.”", tell="“The 2 rows are equal.”", tools=[EQG(2, 8)]),
        N("In this problem 5 is half of what?", "★★ 5 is 1 group; both groups make 10.",
          ["1. 5 is 1 row.", "2. Count both rows: 10.", "3. Write 10."], "Frame: “5 is half of 10.”",
          "Double 5 on fingers.", "Writing 5. Response: “How many in both rows?”", tell="“Count both rows.”", tools=[EQG(2, 5)]),
        N("In this problem Tiny says half of 8 is 2.", "★★★ Half of 8 is 4: 2 rows of 4. 2 is a quarter, not a half.",
          ["1. 2 rows of 4.", "2. Half of 8 is 4, not 2.", "3. Circle False. Write 4."], "Frame: “Tiny is wrong. Half of 8 is 4.”",
          "Share 8 counters onto 2 plates.", "Circling True. Response: “How many plates? How many on 1?”", tell="“Half means 2 equal groups.”",
          reveals="Checks a half claim. Skip if overloaded.", tools=[SHARE(8, 2)]),
        N("In this problem 6 is half of what?", "★★★ 6 is 1 group; double 6 is 12.",
          ["1. 6 is 1 of 2 equal groups.", "2. Double 6: 12.", "3. Write 12."], "Frame: “6 is half of 12.”",
          "Draw another row of 6 and count all.", "Writing 3. Response: “6 is the half. Find the whole.”", tell="“Draw the other half.”",
          reveals="Doubles the half to find the whole. Skip if overloaded.", tools=[EQG(2, 6)]),
    ],
    "exit": [
        N("In this problem we find half of 8.", "2 rows of 4: half of 8 is 4.", ["Share into 2 equal groups.", "Count 1 group."],
          "Read the sentence aloud.", "Allow counters; no prompting.", "Writing 8. Note it for tomorrow.", reveals="4. Shares into 2 equal groups and counts 1."),
        N("In this problem 6 is half of what?", "Double 6 is 12.", ["6 is 1 group.", "Double it: 12."],
          "Read the sentence aloud.", "Allow counters; no prompting.", "Writing 3. Note it for tomorrow.", reveals="12. Doubles the half to find the whole."),
    ],
})
wide3(L)
