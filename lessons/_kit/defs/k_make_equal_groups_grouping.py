"""Kindergarten · Make equal groups - grouping.
Sources: WRM Y1 Summer Block 1 (Multiplication and division) Step 8 teaching slides, worksheet, TA pre-teach, true or
false and its Guide D teaching guide (Curriculum Hub). Kindergarten support-block lesson: start with a total, put it
into equal groups of a set size, then count the GROUPS: “There are ___ equal groups of ___. There are ___ altogether.”
No ÷ symbol, no word "divide" and no sharing language (that is the next step). Test formats practised: circle groups,
Yes / No, circle 1 answer (a, b, c), True / False. Pictures are our own: objects in rows, red rings round each group.
Year build yb57."""
from defs._yb35 import (vis, big, fr, choices, TF, w4, wshape, wcmp, wtrack, rows_of, ringed, kids, mc, fin, N, guide,
                        learn_guide, warm_guide, CNT, EQG, wide3)
from defs._yb01 import tens_ones  # noqa: F401
from defs._k_w09 import tfn
from defs._yb57 import ring_rows, ring_grid

GROUPS = lambda: fr("There are {B} groups.")

W4, WARM = w4([
    dict(q=f'Count the counters.{vis(tfn(9, cell=40))}{big("{B}")}', a="9", slide="Count the counters.", strand="Counting", when="fluency"),
    wshape("circle", ("square", "tri", "circle"), "the circle (on the right)"),
    wcmp("smaller", [14, 11], 11),
    wtrack("What comes after 89?", [87, 88, 89, None], 90, strand="Count to 100", when="last week"),
])

L = dict(
    id="K_Make_equal_groups_grouping", warm_h=30, check_h=48,
    tools=["counters", "equalgroups", "tenframe", "objects"],
    grade="Kindergarten",
    title="Make equal groups - grouping",
    ican="I can put things into equal groups and count the groups.",
    ccss="",
    wrm="WRM Year 1 · Summer Block 1 · Step 8",
    student_intro="In this lesson we will put things into equal groups. Then we count the groups.",
    warm4=W4, warm=WARM, warm_domains=["Counting", "Shape", "Compare", "Count to 100"],
    prereq=[
        dict(q=f'Count in 2s.{big("2, 4, 6, {B}")}', a="8",
             slide="Count in 2s: 2, 4, 6, ___"),
        dict(q=f'Are the groups equal?{vis(ringed([3, 3, 3], "apple", s=40))}{choices(["Yes", "No"])}', a="Yes",
             slide="Are the 3 groups equal?"),
        dict(q=f'Count the stars.{vis(rows_of(8, 4, "star", s=40, gap=10))}{big("{B}")}', a="8", slide="Count the stars."),
    ],
    intro=dict(
        vocab=[("grouping", "putting things into equal groups"), ("equal groups", "groups with the same number"),
               ("altogether", "all of them, the whole amount")],
        svg=ringed([2, 2, 2, 2], "ball", s=46),
        rule="Count them all. Put them in equal groups. Count the groups.",
        stem="There are ___ equal groups of ___. There are ___ altogether.",
    ),
    ido=[
        dict(prompt="8 balls. Circle groups of 2.", svg=ringed([2, 2, 2, 2], "ball", s=50),
             work=fr("There are {B} equal groups of 2."), a="4",
             notes="8 altogether. Ring 2, then 2 more, until none are left. Count the rings: 4 groups of 2."),
        dict(prompt="6 children. Make groups of 3.", svg=ringed([3, 3], "child", s=56),
             work=fr("There are {B} equal groups of 3."), a="2",
             notes="6 children altogether. 3 in a group, then 3 more. Count the groups: 2."),
    ],
    wedo=[
        dict(prompt="Circle groups of 2.", svg=rows_of(6, 6, "star", s=50, gap=14, write=True), work=GROUPS(), a="3"),
        dict(prompt="Circle groups of 4.", svg=rows_of(8, 8, "apple", s=46, gap=10, write=True), work=GROUPS(), a="2"),
        dict(prompt="12 counters. Tiny says: “6 groups of 2.” Circle True or False.", svg=ring_grid(12, 2, 6, s=40), work=TF,
             a="True. Count the rings: 6 groups of 2."),
        dict(prompt="Circle groups of 5.", svg=ring_rows([10, 10], s=40, ring=False, write=True), work=GROUPS(), a="4"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle groups of 2.", svg=rows_of(6, 6, "cookie", s=50, gap=14, write=True), work=GROUPS(), a="3"),
        dict(stars=1, prompt="Count the groups.", svg=ringed([3, 3, 3], "apple", s=40),
             work=fr("There are {B} equal groups of 3."), a="3"),
        dict(stars=1, prompt="Circle groups of 5.", svg=rows_of(10, 10, "star", s=40, gap=8, write=True), work=GROUPS(), a="2"),
        dict(stars=2, prompt="Are the groups equal? Circle Yes or No.", svg=ringed([3, 2, 3], "ball", s=44), work=choices(["Yes", "No"]),
             a="No. One group has 2."),
        dict(stars=2, prompt="Circle groups of 3.", svg=rows_of(12, 6, "sweet", s=46, gap=12, write=True), work=GROUPS(), a="4"),
        dict(stars=2, prompt="10 counters. Make groups of 2. How many groups? Circle it.", svg=rows_of(10, 10, "counter", s=40, gap=10, write=True),
             work=mc(["2", "5", "10"]), a="b) 5"),
        dict(stars=3, prompt="Circle groups of 10.", svg=ring_rows([10, 10], "counter", s=36, ring=False, write=True),
             work=fr("There are {B} groups of 10."), a="2"),
        dict(stars=3, prompt="8 counters. Tiny says: “4 groups of 2.” Circle True or False.", svg=rows_of(8, 8, "counter", s=40, gap=10, write=True),
             work=TF, a="True. Circle groups of 2: 4 groups."),
    ],
    exit=[
        dict(wide=True, prompt="8 counters. Circle groups of 2.", svg=rows_of(8, 8, "counter", s=46, gap=12, write=True),
             work=fr("There are {B} equal groups of 2."), a="4"),
        dict(wide=True, prompt="30 counters. Circle groups of 10.", svg=ring_rows([10, 10, 10], "counter", s=34, ring=False, write=True),
             work=GROUPS(), a="3"),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 1 · Step 8 · Make equal groups - grouping"
L["guide_url"] = "https://drive.google.com/file/d/1KjEIIQtvWSP6XiNp2XEXCQvHIOo1B4Da/view"
L["guide"] = guide(
    one="Grouping starts with a total, puts it into equal groups of a set size and counts how many groups: “There are ___ equal groups of ___. There are ___ altogether.”",
    dnm="count the GROUPS, not the objects. Every group has the same number. Ring a group, then the next, until none are left.",
    model="Real counters and hoops (a grouping mat); objects in a row with red rings round each group; skip count to check.",
    avoid="The ÷ symbol and the word divide (later). Sharing language (“one for you, one for me”): this lesson is grouping.",
    strands=["counting (fluency)", "shapes (last term)", "compare numbers (last month)", "count to 100 (last week)"],
    checks=["Count in 2s: 2, 4, 6, 8.", "Equal groups: 3, 3 and 3 are equal.", "Count a set: 8 stars."],
    gate="if a child cannot tell equal from not equal, stay with sets already in groups: “Are the groups equal? How do you know?” Then group 20 real counters (TA pre-teach).",
    vocab=[("grouping", "putting things into equal groups"), ("equal groups", "groups with the same number"),
           ("altogether", "all of them, the whole amount")],
    words=["“How many altogether?”", "“Put them in equal groups of ___. Circle each group.”", "“How many groups did you make?”",
           "“Are the groups equal? How do you know?”"],
    routine="Count them all, circle a group of ___, circle the next, count the rings, say the stem. Choral, partner, on your own.",
    route=["Count the total: “There are 8 altogether.”", "Choose the group size: groups of 2.", "Ring 2, then 2 more, until none are left.",
           "Count the rings: 4 groups. Skip count to check: 2, 4, 6, 8.", "Say: “There are 4 equal groups of 2. There are 8 altogether.”"],
    ido_watch=["<b>Counts the balls, says 8</b>: “Point to each ring. Count the groups.”",
               "<b>Rings 3 in one group</b>: “Every group has the same number. Count each ring.”"],
    talk="Partner A rings the groups; partner B counts the rings and says the stem. Swap for the next problem.",
    wedo_watch=["<b>Leaves 1 star out</b>: “Are any left? Every one goes in a group.”",
                "<b>Says False for 6 groups of 2</b>: “Count the rings: 1, 2, 3, 4, 5, 6.”"],
    stuck="Give real counters and hoops; put 2 in each hoop until none are left, then count the hoops.",
    indep="Check every student's first ★ problem within 2 minutes. Counters on the tables. Read each problem aloud.",
    skip="Protect: count all, ring groups of 2 or 5, count the rings. Leave groups of 10 and Tiny's claim until groups of 2 are secure.",
    exits=["8 in groups of 2: 4 groups. Shows: rings equal groups and counts the groups.", "30 in groups of 10: 3 groups. Shows: groups a bigger total."],
    show="Show 12 counters in 6 rings of 2. “True or False: 6 groups of 2?” (True.) Then: “Show me another way to group 12.” (2 groups of 6, 4 groups of 3.)",
    stems="“There are ___ altogether.” “There are ___ equal groups of ___.” “The groups are equal because each has ___.”",
    support="Counters, hoops or a grouping mat, cubes, a number track to skip count, mini whiteboards.",
)
L["warm_guide"] = warm_guide(["counting", "shapes", "compare numbers", "count to 100"],
                             "Touch each counter once; trace each shape; find both numbers on a number track; count on along a hundred square from 87.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will put things into equal groups and count the groups.",
    point="Grouping keeps the group size the same: 8 balls in groups of 2 make 4 groups, because 2, 4, 6, 8 uses up all 8.",
    ell="Pre-teach grouping, equal groups, altogether. Draw a ring in the air round 2 counters: “a group of 2”. Chorus the stem.",
    student="“There are ___ equal groups of ___. There are ___ altogether.” Rehearse: choral, partner, on your own.",
    tier2="Concrete first: real counters in hoops, then rings on the picture, then the stem.",
    watch="Students who count the objects, not the groups. Response: “Point to each ring. How many rings?”")

fin(L, {
    "prereq": [
        N("In this problem we count in 2s.", "Counting in 2s jumps 2 each time: 2, 4, 6, then 8.", ["Say 2, 4, 6.", "Jump 2 more.", "Write 8."],
          "Chorus the 2s with a clap on each number.", "Point along a number track, jump 2 each time.",
          "Writing 7. Response: “We jump 2, not 1.”", tools=[{"k": "numberline", "from": 0, "to": 10, "jumps": [[0, 2], [2, 4], [4, 6], [6, 8]]}]),
        N("In this problem we check if the groups are equal.", "Each group has 3, so the groups are equal.",
          ["Count each group: 3, 3, 3.", "All the same: equal.", "Circle Yes."], "Forced choice: “equal or not equal?”",
          "Put a counter on each apple, then compare the rows.", "Circling No. Response: “Count each group.”", tools=[EQG(3, 3)],
          stuck="Gate: if equal or not equal is not secure, compare 2 real groups first."),
        N("In this problem we count the stars.", "Touch each star once: 8.", ["Touch each star.", "Say the last number: 8.", "Write 8."],
          "Frame: “There are 8 stars.”", "Put a counter on each star.", "Counting a star twice. Response: “Touch each one once.”", tools=[CNT(8, 4)]),
    ],
    "ido": [
        N("In this problem we circle groups of 2.", "We keep the group size the same (2) and count the rings: 8 balls make 4 groups.",
          ["Count all: 8.", "Ring 2 balls, then 2 more.", "Stop when none are left.", "Count the rings: 4."],
          "Draw a ring in the air: “a group of 2”. Chorus the stem.", "Real balls or counters into 4 hoops, 2 in each.",
          "Saying 8. Response: “That is altogether. How many GROUPS?”",
          say="“Put them in equal groups of 2. How many groups did you make?”", student="“There are 4 equal groups of 2. There are 8 altogether.”",
          tools=[EQG(4, 2, "balls")]),
        N("In this problem 6 children make groups of 3.", "3 in a group, then 3 more: 2 groups, because 3 and 3 make 6.",
          ["Count all: 6.", "Ring 3 children.", "Ring 3 more.", "Count the groups: 2."],
          "Act it out: 6 students stand in groups of 3.", "Students stand in hoops on the floor.",
          "Saying 3. Response: “3 is in each group. How many groups?”", student="“There are 2 equal groups of 3.”", tools=[EQG(2, 3, "children")]),
    ],
    "wedo": [
        N("In this problem we circle groups of 2.", "6 stars in groups of 2 make 3 groups: 2, 4, 6.", ["Ring 2 stars.", "Ring 2 more, then 2 more.", "Count the rings: 3."],
          "Partners: A rings, B counts. Frame: “There are 3 groups.”", "6 counters on the desk; push 2 together at a time.",
          "Ringing 3 in a group. Response: “Groups of 2. Count each ring.”", tools=[EQG(3, 2, "stars")]),
        N("In this problem we circle groups of 4.", "8 apples in groups of 4 make 2 groups: 4 and 4.", ["Count 4 apples. Ring them.", "Ring the next 4.", "Count the rings: 2."],
          "Count to 4 with fingers, then ring.", "Cover 4 apples with a hand, then the next 4.", "Writing 4. Response: “4 is in each group. How many groups?”",
          tools=[EQG(2, 4, "apples")]),
        N("In this problem we check Tiny's idea.", "Each ring has 2 and there are 6 rings, so 12 counters make 6 groups of 2.",
          ["Count each ring: 2.", "Count the rings: 6.", "Circle True."], "Frame: “It is true. There are 6 groups of 2.”",
          "Touch each ring and count aloud.", "Circling False. Response: “Count the rings together.”", tools=[EQG(6, 2)]),
        N("In this problem we circle groups of 5.", "20 counters in groups of 5 make 4 groups: 5, 10, 15, 20.",
          ["Ring the first 5.", "Ring the next 5. Do the next row.", "Count the rings: 4."], "Count in 5s on fingers: 5, 10, 15, 20.",
          "Give a 5 frame to cover each group.", "Ringing 10 as 1 group. Response: “Groups of 5. Count to 5.”", tools=[EQG(4, 5)]),
    ],
    "youdo": [
        N("In this problem we circle groups of 2.", "6 cookies in groups of 2 make 3 groups.", ["1. Ring 2 cookies.", "2. Ring the next 2.", "3. Count the rings: 3."],
          "Frame: “There are 3 groups.”", "6 real counters; push 2 together at a time.", "Writing 6. Response: “How many groups?”",
          tell="“Count the rings, not the cookies.”", tools=[EQG(3, 2, "cookies")]),
        N("In this problem we count the groups.", "The rings are drawn: 3 groups, each with 3.", ["1. Touch each ring.", "2. Count: 1, 2, 3.", "3. Write 3."],
          "Frame: “There are 3 equal groups of 3.”", "Put a finger on each ring.", "Writing 9. Response: “9 is altogether. How many rings?”",
          tell="“Count the rings.”", tools=[EQG(3, 3, "apples")]),
        N("In this problem we circle groups of 5.", "10 stars in groups of 5 make 2 groups.", ["1. Count 5 stars. Ring them.", "2. Ring the next 5.", "3. Count the rings: 2."],
          "Show 5 fingers: “a group of 5”.", "Cover 5 with a hand first.", "Ringing 4 or 6. Response: “Count to 5 in each ring.”",
          tell="“Each group has 5.”", tools=[EQG(2, 5, "stars")]),
        N("In this problem we check if the groups are equal.", "★★ 3, 2 and 3 are not all the same, so the groups are not equal.",
          ["1. Count each group: 3, 2, 3.", "2. One group has 2.", "3. Circle No."], "Frame: “It is not equal. One group has 2.”",
          "Line the balls up in rows to compare.", "Circling Yes. Response: “Count every group.”", tell="“Count every group.”", tools=[CNT(8)]),
        N("In this problem we circle groups of 3.", "★★ 12 sweets in groups of 3 make 4 groups: 3, 6, 9, 12.",
          ["1. Ring 3 sweets.", "2. Ring the next 3, again and again.", "3. Count the rings: 4."], "Frame: “There are 4 groups.”",
          "12 counters; push 3 together at a time.", "Ringing 2 in the last group. Response: “Every group has 3.”",
          tell="“Do the top row, then the bottom row.”", tools=[EQG(4, 3, "sweets")]),
        N("In this problem we circle how many groups.", "★★ 10 counters in groups of 2 make 5 groups (a test format: circle 1 answer).",
          ["1. Ring groups of 2 on the picture.", "2. Count the rings: 5.", "3. Circle b) 5."], "Read the 3 choices aloud.",
          "10 real counters; make pairs.", "Circling 10. Response: “10 is altogether. How many groups?”",
          tell="“Ring the groups first. Then circle the answer.”", tools=[EQG(5, 2)]),
        N("In this problem we circle groups of 10.", "★★★ 20 counters in groups of 10 make 2 groups: each row is 10.",
          ["1. Count 10 in the top row. Ring it.", "2. Ring the bottom row.", "3. Count the rings: 2."], "Frame: “There are 2 groups of 10.”",
          "2 ten frames to fill.", "Writing 20. Response: “How many groups of 10?”", tell="“Count to 10 in each row.”",
          reveals="Groups a bigger total. Skip if overloaded.", tools=[{"k": "tenframe", "count": 20}]),
        N("In this problem we check Tiny's idea.", "★★★ 8 counters in groups of 2 make 4 groups, so Tiny is right.",
          ["1. Ring groups of 2.", "2. Count the rings: 4.", "3. Circle True."], "Frame: “It is true. 8 makes 4 groups of 2.”",
          "8 real counters in pairs.", "Circling False without grouping. Response: “Ring the groups, then check.”",
          tell="“Ring the groups first.”", reveals="Checks a claim by grouping. Skip if overloaded.", tools=[EQG(4, 2)]),
    ],
    "exit": [
        N("In this problem we circle groups of 2.", "8 in groups of 2: 4 groups.", ["Ring groups of 2.", "Count the rings."],
          "Read the sentence aloud.", "Allow counters; no prompting.", "Writing 8 or 2. Note it for tomorrow.", reveals="4. Rings equal groups and counts the groups."),
        N("In this problem we circle groups of 10.", "30 in groups of 10: 3 groups.", ["Ring each row of 10.", "Count the rings."],
          "Read the problem aloud.", "Allow counters; no prompting.", "Writing 30. Note it for tomorrow.", reveals="3. Groups a bigger total."),
    ],
})
wide3(L)
