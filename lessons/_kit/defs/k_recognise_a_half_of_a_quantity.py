"""Kindergarten · Recognise a half of a quantity.
Sources: WRM Y1 Summer Block 2 (Fractions) Step 3 teaching slides, worksheet (6 grapes: tick the group that shows
halves; tick the picture with half the counters circled; Tiny: “There are two groups, so each one is half”), TA
pre-teach, true or false and its Guide D teaching guide (Curriculum Hub). Kindergarten support-block lesson: 2 EQUAL
groups make halves; each group is half of the whole. Finding half by sharing is the next step. No ½ symbol.
Pictures are our own: rows of objects with red rings round the groups. Year build yb35."""
from defs._yb35 import (vis, big, fr, choices, TF, w4, wshape, wcmp, plates, rows_of, ringed, abc,
                        fin, N, guide, learn_guide, warm_guide, CNT, EQG, wide3)
from defs._k_w11 import tower

YN = choices(["Yes", "No"])
EACH = lambda n="{B}": fr(f"Each group is half of {n}.")

W4, WARM = w4([
    dict(q=f'Count the cubes.{vis(tower(5, 0, s=36))}{big("{B}")}', a="5", slide="Count the cubes.", strand="Counting", when="fluency"),
    wshape("triangle", ("square", "circle", "tri"), "the triangle (on the right)"),
    wcmp("greater", [12, 21], 21),
    dict(q=f'Complete.{big("Double 4 is {B}")}', a="8", slide="Double 4 is ___", strand="Doubles", when="last week"),
])

L = dict(
    id="K_Recognise_a_half_of_a_quantity", warm_h=30, check_h=48,
    tools=["counters", "equalgroups", "objects", "dotcards"],
    grade="Kindergarten",
    title="Recognise a half of a quantity",
    ican="I can tell when a group is split into halves: 2 equal groups.",
    ccss="",
    wrm="WRM Year 1 · Summer Block 2 · Step 3",
    student_intro="In this lesson we will find halves. 2 equal groups are halves. Each group is half.",
    warm4=W4, warm=WARM, warm_domains=["Counting", "Shape", "Compare", "Doubles"],
    prereq=[
        dict(q=f'Count the apples.{vis(rows_of(5, 5, "apple", s=28, gap=6))}{big("{B}")}', a="5", slide="Count the apples."),
        dict(q=f'Are the groups equal?{vis(plates([3, 2], "counter", s=22, r=40))}{YN}', a="No", slide="Are the 2 groups equal?"),
        dict(q=f'How many groups?{vis(ringed([2, 2], "star", s=30))}{big("{B}")}', a="2", slide="How many groups are circled?"),
    ],
    intro=dict(
        vocab=[("half", "1 of 2 equal groups"), ("equal groups", "groups with the same number"), ("whole", "all of them")],
        svg=ringed([3, 3], "apple", s=56),
        rule="2 equal groups are halves. Each group is half of the whole.",
        stem="There are 2 equal groups. Each group is half of ___.",
    ),
    ido=[
        dict(prompt="Are the groups halves? Circle Yes or No.", svg=ringed([3, 3], "orange", s=54),
             work=YN + EACH(), a="Yes. 3 and 3 are equal. Each group is half of 6."),
    ],
    wedo=[
        dict(prompt="Are the groups halves? Circle Yes or No.", svg=ringed([2, 4], "counter", s=44),
             work=YN, a="No. 2 and 4 are not equal."),
        dict(prompt="Which shows halves? Circle A, B or C.", svg=abc(ringed([1, 5], s=32), ringed([3, 3], s=32), ringed([2, 2, 2], s=32)),
             work=choices(["A", "B", "C"]), a="B: 2 equal groups of 3."),
        dict(prompt="Is half of the stars circled? Circle Yes or No.", svg=ringed([4, 4], "star", s=42, only=[0]),
             work=YN, a="Yes. 4 circled, 4 not circled: equal."),
        dict(prompt="Tiny says: “There are 2 groups, so each one is half.” Is Tiny right?", svg=plates([2, 3], "ball", s=30),
             work=YN, a="No. 2 and 3 are not equal groups."),
    ],
    youdo=[
        dict(stars=1, prompt="Are the groups halves?", svg=ringed([2, 2], "apple", s=48),
             work=YN, a="Yes. 2 and 2 are equal."),
        dict(stars=1, prompt="Are the groups halves?", svg=ringed([1, 3], "counter", s=48),
             work=YN, a="No. 1 and 3 are not equal."),
        dict(stars=1, prompt="Complete.", svg=plates([4, 4], "cookie", s=28),
             work=EACH(), a="8"),
        dict(stars=2, prompt="Which shows halves? Circle A, B or C.", svg=abc(ringed([4, 4], s=26), ringed([5, 3], s=26), ringed([6, 2], s=26)),
             work=choices(["A", "B", "C"]), a="A: 4 and 4."),
        dict(stars=2, prompt="Is half of the counters circled?", svg=ringed([5, 5], "counter", s=34, only=[0]),
             work=YN, a="Yes. 5 and 5."),
        dict(stars=2, prompt="Is half of the counters circled?", svg=ringed([4, 2], "counter", s=40, only=[0]),
             work=YN, a="No. 4 and 2 are not equal."),
        dict(stars=3, prompt="Tiny says each plate is half. Is Tiny right?", svg=plates([3, 4], "orange", s=28),
             work=YN + fr("{B} and {B} are not equal."), a="No. 3 and 4 are not equal."),
        dict(stars=3, prompt="Circle half of the counters.", svg=rows_of(10, 10, "counter", s=34, write=True),
             work=EACH(10), a="Circle 5. Each group is half of 10."),
    ],
    exit=[
        dict(wide=True, prompt="6 grapes are split into 2 groups of 3. Is each group half?", svg=ringed([3, 3], "counter", s=46, cols=["#7cc16b", "#7cc16b"]),
             work=YN, a="Yes. 2 equal groups of 3."),
        dict(wide=True, prompt="One group has 4. One group has 2. Are they halves?", svg=ringed([4, 2], "counter", s=46),
             work=YN, a="No. The groups are not equal."),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 2 · Step 3 · Recognise a half of a quantity"
L["guide_url"] = "https://drive.google.com/file/d/1fxxK7G5ewyT4Aw0pwnRpO4QR92CXNSFP/view"
L["guide"] = guide(
    one="When a whole group is split into 2 EQUAL groups, each group is half: “There are 2 equal groups. Each group is half of ___.”",
    dnm="2 groups are not always halves: the groups must be EQUAL (3 and 3 are halves; 2 and 4 are not).",
    model="A row of objects with a ring round each group; plates; real counters moved into 2 groups.",
    avoid="The ½ symbol. Finding half by sharing (next step). Calling any 2 groups halves.",
    strands=["counting (fluency)", "shapes (last term)", "compare numbers (last month)", "doubles (last week)"],
    checks=["Count a group: 5 apples.", "Equal or not: 3 and 2 are not equal.", "Count the groups: 2."],
    gate="if “equal groups” is not secure, compare 2 plates of counters one to one first (TA pre-teach).",
    vocab=[("half", "1 of 2 equal groups"), ("equal groups", "groups with the same number"), ("whole", "all of them")],
    words=["“How many groups are there?”", "“Are the 2 groups equal?”", "“Each group is half of ___.”", "“How do you know?”"],
    routine="Count the groups, count each group, check equal, then say the stem. Choral, partner, on your own.",
    route=["6 oranges in 2 rings: 2 groups.", "Count each: 3 and 3: equal.", "“Each group is half of 6.”"],
    ido_watch=["<b>Says yes to any 2 groups</b>: “Count each group. Are they equal?”", "<b>Miscounts a group</b>: “Touch each one.”"],
    talk="Partner A splits 6 counters into 2 groups; partner B says halves or not halves and why. Swap.",
    wedo_watch=["<b>Agrees with Tiny</b>: “2 groups, yes. Equal groups?”", "<b>Picks C (3 groups)</b>: “Halves means 2 equal groups.”"],
    stuck="Move the counters in the 2 groups into 2 lines, one under the other: are any left without a partner?",
    indep="Check every student's first ★ problem within 2 minutes. Counters on the tables. Read each problem aloud.",
    skip="Protect: 2 groups, equal or not, halves or not. Leave Tiny's plates and circling half of 10 until this is secure.",
    exits=["Yes: 3 and 3 are halves. Shows: recognises half as 2 equal groups.", "No: 4 and 2 are not halves. Shows: justifies with “equal groups”."],
    show="Show 8 counters in groups of 5 and 3: “Tiny says each group is half. Is Tiny right? How do you know?”",
    stems="“There are 2 equal groups. Each group is half of ___.” “They are not halves because the groups are not equal.”",
    support="Counters, string rings or hoops, plates, mini whiteboards.",
)
L["warm_guide"] = warm_guide(["counting", "shapes", "compare numbers", "doubles"],
                             "Touch each cube once; trace each shape; find both numbers on a number track; show 4 and 4 on fingers.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will find halves: 2 equal groups.",
    point="Halves are 2 EQUAL groups: 6 apples in groups of 3 and 3, so each group is half of 6. 2 and 4 are not halves.",
    ell="Pre-teach half, equal groups, whole. Gesture: 2 hands level for “equal”. Chorus: “2 equal groups: halves.”",
    student="“There are 2 equal groups. Each group is half of ___.” Rehearse: choral, partner, on your own.",
    tier2="Concrete first: move real counters into 2 groups, line them up one to one, then decide.",
    watch="Students who call any 2 groups halves. Response: “Are the groups equal? Match them up.”")

fin(L, {
    "prereq": [
        N("In this problem we count the apples.", "Count each apple once: 5.", ["Touch each apple.", "Say the last number: 5.", "Write 5."],
          "Frame: “There are 5 apples.”", "Counter on each apple.", "Counting an apple twice. Response: “Touch each one once.”", tools=[CNT(5)]),
        N("In this problem we check if the groups are equal.", "3 and 2 are not the same: not equal.", ["Count each plate: 3 and 2.", "Not the same.", "Circle No."],
          "Forced choice: “equal or not equal?”", "Pair the counters: 1 is left.", "Circling Yes. Response: “Count each plate.”", tools=[CNT(5)]),
        N("In this problem we count the groups.", "Each ring is 1 group: 2 groups.", ["Touch each ring.", "Count: 1, 2.", "Write 2."],
          "Frame: “There are 2 groups.”", "Trace each ring with a finger.", "Writing 4 (the stars). Response: “Count the rings.”",
          tools=[EQG(2, 2)], stuck="Gate: if equal groups are not secure, compare 2 plates one to one first."),
    ],
    "ido": [
        N("In this problem we decide if the groups are halves.", "2 groups of 3: equal, so each group is half of 6.",
          ["Count the groups: 2.", "Count each group: 3 and 3.", "Equal: circle Yes.", "Count them all: 6. Write 6."],
          "Gesture: 2 hands level for equal.", "Move real counters into 2 groups of 3.", "Writing 3 for the whole. Response: “Count them all.”",
          say="“2 groups. Are they equal? Then each group is half.”", student="“There are 2 equal groups. Each group is half of 6.”", tools=[EQG(2, 3)]),
    ],
    "wedo": [
        N("In this problem the groups are 2 and 4.", "2 and 4 are not equal, so they are not halves.", ["Count each group: 2 and 4.", "Not equal.", "Circle No."],
          "Frame: “They are not halves. 2 and 4 are not equal.”", "Line the 2 groups up one to one.", "Circling Yes (2 groups). Response: “Equal groups?”", tools=[CNT(6)]),
        N("In this problem we find the picture that shows halves.", "Only B has 2 equal groups (3 and 3). A is not equal; C has 3 groups.",
          ["Look at A: 1 and 5, not equal.", "Look at B: 3 and 3, equal.", "Look at C: 3 groups.", "Circle B."], "Partners: A checks each row, B says why.",
          "Cover the rows you are not looking at.", "Circling C (all equal). Response: “Halves means 2 groups.”", tools=[EQG(2, 3)]),
        N("In this problem half the stars are circled.", "4 circled and 4 not circled: equal, so half is circled.", ["Count the circled stars: 4.", "Count the others: 4.", "Equal: circle Yes."],
          "Frame: “Half is circled. 4 and 4.”", "Counters on the stars; split them.", "Circling No (only 1 ring). Response: “Count the stars outside the ring.”", tools=[EQG(2, 4)]),
        N("In this problem Tiny says each group is half.", "2 groups, but 2 and 3 are not equal: not halves. Tiny is wrong.",
          ["Count each plate: 2 and 3.", "Not equal.", "Circle No."], "Frame: “Tiny is wrong. 2 and 3 are not equal.”",
          "Pair the balls one to one.", "Circling Yes. Response: “Are the 2 groups equal?”", tools=[CNT(5)]),
    ],
    "youdo": [
        N("In this problem the groups are 2 and 2.", "2 and 2 are equal: halves.", ["1. Count each group.", "2. Equal? Yes.", "3. Circle Yes."],
          "Frame: “2 and 2 are equal.”", "Counters on the apples.", "Circling No. Response: “Count each group.”", tell="“Count each group.”", tools=[EQG(2, 2)]),
        N("In this problem the groups are 1 and 3.", "1 and 3 are not equal: not halves.", ["1. Count each group.", "2. Equal? No.", "3. Circle No."],
          "Frame: “1 and 3 are not equal.”", "Pair them one to one.", "Circling Yes. Response: “Same number in each?”", tell="“2 groups is not enough. Equal?”", tools=[CNT(4)]),
        N("In this problem 2 plates of 4 cookies.", "4 and 4 are equal, so each plate is half of 8.", ["1. Count each plate: 4.", "2. Count them all: 8.", "3. Write 8."],
          "Frame: “Each group is half of 8.”", "Count on from 4.", "Writing 4. Response: “Half of what? Count them all.”", tell="“Count all the cookies.”", tools=[EQG(2, 4)]),
        N("In this problem we find the picture with halves.", "★★ Only A has 2 equal groups (a test format: circle 1 answer).",
          ["1. Count each group in A, B and C.", "2. Find 2 equal groups.", "3. Circle A."], "Read A, B, C aloud.",
          "Cover the other rows.", "Circling C (8 counters). Response: “Are 6 and 2 equal?”", tell="“Look for 2 groups that are the same.”", tools=[EQG(2, 4)]),
        N("In this problem 5 counters are circled.", "★★ 5 circled and 5 not: half is circled.", ["1. Count the circled: 5.", "2. Count the others: 5.", "3. Equal: Yes."],
          "Frame: “Half is circled. 5 and 5.”", "Cover the ring; count the rest.", "Circling No. Response: “Count outside the ring.”", tell="“Count both groups.”", tools=[EQG(2, 5)]),
        N("In this problem 4 counters are circled.", "★★ 4 circled and 2 not: not equal, so not half.", ["1. Count the circled: 4.", "2. Count the others: 2.", "3. Not equal: No."],
          "Frame: “Not half. 4 and 2 are not equal.”", "Pair them up.", "Circling Yes. Response: “Equal?”", tell="“Both groups must be the same.”", tools=[CNT(6)]),
        N("In this problem Tiny says each plate is half.", "★★★ 3 and 4 are not equal: Tiny is wrong.", ["1. Count each plate: 3 and 4.", "2. Not equal: circle No.", "3. Write 3 and 4."],
          "Frame: “3 and 4 are not equal.”", "Pair the oranges.", "Circling Yes. Response: “Is 1 left over?”", tell="“Check equal.”",
          reveals="Justifies with equal groups. Skip if overloaded.", tools=[CNT(7)]),
        N("In this problem we circle half of 10.", "★★★ 5 circled and 5 not: equal groups, so each is half of 10.",
          ["1. Circle 5 counters.", "2. Check: 5 left.", "3. Write 10."], "Frame: “Each group is half of 10.”",
          "Share 10 real counters into 2 groups first.", "Circling 4 or 6. Response: “Are the 2 groups equal?”", tell="“Circle some. Check the rest is the same.”",
          reveals="Makes halves. Skip if overloaded.", tools=[EQG(2, 5)]),
    ],
    "exit": [
        N("In this problem 6 grapes in 2 groups of 3.", "3 and 3 are equal: each is half.", ["Count each group.", "Equal: Yes."],
          "Read the problem aloud.", "No prompting.", "Circling No. Note it for tomorrow.", reveals="Yes. Recognises half as 2 equal groups."),
        N("In this problem groups of 4 and 2.", "4 and 2 are not equal: not halves.", ["Count each group.", "Not equal: No."],
          "Read the problem aloud.", "No prompting.", "Circling Yes (2 groups). Note it for tomorrow.", reveals="No. Checks the groups are equal."),
    ],
})
wide3(L)
