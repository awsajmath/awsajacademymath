"""Kindergarten · Recognise a quarter of a quantity.
Sources: WRM Y1 Summer Block 2 (Fractions) Step 7 teaching slides, worksheet (8 strawberries: tick the group that shows
quarters; a quarter of 12 apples on 4 plates; a quarter of 16 on a bar model; Jo, Max and Tiny on a quarter of 20),
TA pre-teach, true or false and its Guide D teaching guide (Curriculum Hub). Kindergarten support-block lesson: 4
EQUAL groups are quarters; each group is a quarter of the whole. Finding a quarter by sharing is the next step.
Pictures are our own: rings, plates and a bar split into 4 equal parts. Year build yb35."""
from defs._yb35 import (vis, big, fr, choices, TF, w4, wshape, wcmp, plates, rows_of, ringed, abc, bar_split,
                        fin, N, guide, learn_guide, warm_guide, CNT, EQG, wide3)
from defs._k_w11 import tower

YN = choices(["Yes", "No"])
Q = lambda n="{B}", r="{B}": fr(f"A quarter of {n} is {r}.")

W4, WARM = w4([
    dict(q=f'Count the cubes.{vis(tower(6, 0, s=34))}{big("{B}")}', a="6", slide="Count the cubes.", strand="Counting", when="fluency"),
    wshape("circle", ("tri", "circle", "rect"), "the circle (in the middle)"),
    wcmp("smaller", [19, 14], 14),
    dict(q=f'Complete.{big("Half of 6 is {B}")}', a="3", slide="Half of 6 is ___", strand="Halves", when="last week"),
])

L = dict(
    id="K_Recognise_a_quarter_of_a_quantity", warm_h=30, check_h=48,
    tools=["counters", "equalgroups", "barmodel", "objects"],
    grade="Kindergarten",
    title="Recognise a quarter of a quantity",
    ican="I can tell when a group is split into quarters: 4 equal groups.",
    ccss="",
    wrm="WRM Year 1 · Summer Block 2 · Step 7",
    student_intro="In this lesson we will find quarters. 4 equal groups are quarters. Each group is a quarter.",
    warm4=W4, warm=WARM, warm_domains=["Counting", "Shape", "Compare", "Halves"],
    prereq=[
        dict(q=f'Are the groups halves?{vis(ringed([3, 3], "counter", s=28))}{YN}', a="Yes", slide="Are the 2 groups halves?"),
        dict(q=f'Complete.{big("Half of 8 is {B}")}', a="4", slide="Half of 8 is ___"),
        dict(q=f'How many groups?{vis(ringed([1, 1, 1, 1], "star", s=28))}{big("{B}")}', a="4", slide="How many groups are circled?"),
    ],
    intro=dict(
        vocab=[("quarter", "1 of 4 equal groups"), ("equal groups", "groups with the same number"), ("whole", "all of them")],
        svg=ringed([2, 2, 2, 2], "apple", s=46),
        rule="4 equal groups are quarters. Each group is a quarter of the whole.",
        stem="There are 4 equal groups. Each group is a quarter of ___.",
    ),
    ido=[
        dict(prompt="12 apples on 4 plates. Complete.", svg=plates([3, 3, 3, 3], "apple", s=28),
             work=Q(12), a="A quarter of 12 is 3."),
    ],
    wedo=[
        dict(prompt="Do the groups show quarters? Circle Yes or No.", svg=ringed([2, 2, 2, 2], "counter", s=40),
             work=YN, a="Yes. 4 equal groups of 2."),
        dict(prompt="Which shows quarters? Circle A, B or C.", svg=abc(ringed([4, 4], s=28), ringed([2, 2, 2, 2], s=28), ringed([3, 1, 2, 2], s=28)),
             work=choices(["A", "B", "C"]), a="B: 4 equal groups of 2."),
        dict(prompt="Complete.", svg=bar_split(16, 4, s=26),
             work=Q(16), a="A quarter of 16 is 4."),
        dict(prompt="Jo says a quarter of 20 is 4. Circle True or False.", svg=bar_split(20, 4, s=24),
             work=TF + Q(20), a="False. A quarter of 20 is 5."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg=ringed([1, 1, 1, 1], "orange", s=50),
             work=Q(4), a="A quarter of 4 is 1."),
        dict(stars=1, prompt="Do the groups show quarters?", svg=ringed([2, 2, 2, 2], "star", s=36),
             work=YN, a="Yes. 4 equal groups."),
        dict(stars=1, prompt="Complete.", svg=plates([2, 2, 2, 2], "cookie", s=26),
             work=Q(8), a="A quarter of 8 is 2."),
        dict(stars=2, prompt="Are these quarters?", svg=ringed([2, 2], "counter", s=46),
             work=YN, a="No. 2 groups are halves, not quarters."),
        dict(stars=2, prompt="Which shows quarters? Circle A, B or C.", svg=abc(ringed([3, 3, 3, 3], s=22), ringed([4, 4, 4], s=22), ringed([6, 6], s=22)),
             work=choices(["A", "B", "C"]), a="A: 4 equal groups of 3."),
        dict(stars=2, prompt="Complete.", svg=bar_split(12, 4, s=26),
             work=Q(12), a="A quarter of 12 is 3."),
        dict(stars=3, prompt="Are these quarters?", svg=plates([3, 3, 2, 4], "counter", s=22),
             work=YN + fr("The groups are not {B}."), a="No. The groups are not equal."),
        dict(stars=3, prompt="Tiny says a quarter of 8 is 4. Circle True or False.", svg=ringed([2, 2, 2, 2], "counter", s=36),
             work=TF + Q(8), a="False. A quarter of 8 is 2. Half of 8 is 4."),
    ],
    exit=[
        dict(wide=True, prompt="12 counters in 4 equal groups. Complete.", svg=plates([3, 3, 3, 3], "counter", s=28),
             work=Q(12), a="A quarter of 12 is 3."),
        dict(wide=True, prompt="Are these quarters? Circle Yes or No.", svg=plates([3, 3, 2, 4], "counter", s=28),
             work=YN, a="No. The groups are not equal."),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 2 · Step 7 · Recognise a quarter of a quantity"
L["guide_url"] = "https://drive.google.com/file/d/10VKG4hmTW2CNgzBLRfSSEdnvdF4UlOy7/view"
L["guide"] = guide(
    one="When a whole group is split into 4 EQUAL groups, each group is a quarter: “There are 4 equal groups. Each group is a quarter of ___.”",
    dnm="quarters need 4 groups AND equal groups (3, 3, 2, 4 is not quarters; 2 equal groups are halves, not quarters).",
    model="Rings round groups, 4 plates, a bar split into 4 equal parts with counters in each part.",
    avoid="The ¼ symbol. Finding a quarter by sharing (next step). Calling any 4 groups quarters.",
    strands=["counting (fluency)", "shapes (last term)", "compare numbers (last month)", "halves (last week)"],
    checks=["Halves: 3 and 3.", "Half of 8 is 4.", "Count the groups: 4."],
    gate="if halves are not secure (2 equal groups), go back to recognising halves with real counters first.",
    vocab=[("quarter", "1 of 4 equal groups"), ("equal groups", "groups with the same number"), ("whole", "all of them")],
    words=["“How many groups? Are they equal?”", "“4 equal groups: each is a quarter.”", "“A quarter of ___ is ___.”", "“How do you know?”"],
    routine="Count the groups (4?), count each group (equal?), count the whole, say the stem. Choral, partner, on your own.",
    route=["12 apples on 4 plates: 4 groups.", "Each plate has 3: equal.", "“A quarter of 12 is 3.”"],
    ido_watch=["<b>Says quarter for 2 groups</b>: “Quarters need 4 equal groups.”", "<b>Writes 4</b> (the groups): “How many on ONE plate?”"],
    talk="Partner A puts counters on 4 plates; partner B says quarters or not and why. Swap.",
    wedo_watch=["<b>Agrees with Jo</b>: “Count 1 part of the bar.”", "<b>Picks C (4 groups)</b>: “4 groups, but are they equal?”"],
    stuck="Line up the 4 groups one under the other: are they the same length?",
    indep="Check every student's first ★ problem within 2 minutes. Counters and 4 plates on the tables. Read each problem aloud.",
    skip="Protect: 4 groups, equal or not, “A quarter of ___ is ___” to 12. Leave Tiny and the bar to 20 until this is secure.",
    exits=["A quarter of 12 is 3. Shows: recognises 1 of 4 equal groups.", "No: 3, 3, 2, 4 are not quarters. Shows: checks equal, not just 4 groups."],
    show="Show 8 counters in 2 groups of 4: “Tiny says each group is a quarter. Is Tiny right?” (No: 2 groups are halves.)",
    stems="“There are 4 equal groups. Each group is a quarter of ___.” “A quarter of ___ is ___.” “They are not quarters because ___.”",
    support="Counters, 4 paper plates each, string rings, mini whiteboards.",
)
L["warm_guide"] = warm_guide(["counting", "shapes", "compare numbers", "halves"],
                             "Touch each cube once; trace each shape; find both numbers on a number track; share 6 counters onto 2 plates.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will find quarters: 4 equal groups.",
    point="Quarters are 4 EQUAL groups: 8 apples in 4 groups of 2, so each group is a quarter of 8. 2 groups are halves, not quarters.",
    ell="Pre-teach quarter, equal groups, whole. Show 4 fingers for “quarters”, 2 fingers for “halves”.",
    student="“There are 4 equal groups. Each group is a quarter of ___.” Rehearse: choral, partner, on your own.",
    tier2="Concrete first: real counters on 4 plates, line the plates up, check equal, then say the stem.",
    watch="Students who call 2 groups quarters. Response: “How many groups make quarters?”")

fin(L, {
    "prereq": [
        N("In this problem we check for halves.", "2 equal groups of 3: halves.", ["Count the groups: 2.", "Count each: 3 and 3.", "Circle Yes."],
          "Frame: “They are halves.”", "Pair the counters.", "Circling No. Response: “2 groups, equal?”", tools=[EQG(2, 3)]),
        N("In this problem we find half of 8.", "Half of 8 is 4: 2 equal groups of 4.", ["Share 8 into 2 groups.", "Count 1 group: 4.", "Write 4."],
          "Frame: “Half of 8 is 4.”", "8 counters on 2 plates.", "Writing 8. Response: “1 group only.”", tools=[EQG(2, 4)]),
        N("In this problem we count the groups.", "Each ring is a group: 4 groups.", ["Touch each ring.", "Count: 4.", "Write 4."],
          "Frame: “There are 4 groups.”", "Trace each ring.", "Writing 1. Response: “Count the rings.”", tools=[EQG(4, 1)],
          stuck="Gate: if halves are not secure, practice 2 equal groups with counters first."),
    ],
    "ido": [
        N("In this problem 12 apples on 4 plates.", "4 plates with 3 on each: 4 equal groups, so each plate is a quarter. A quarter of 12 is 3.",
          ["Count the plates: 4.", "Count each plate: 3, 3, 3, 3: equal.", "Count them all: 12.", "Write 12 and 3."],
          "4 fingers for “quarters”.", "Real counters on 4 plates.", "Writing 4 (the plates). Response: “How many on ONE plate?”",
          say="“4 equal groups. Each group is a quarter.”", student="“A quarter of 12 is 3.”", tools=[EQG(4, 3)]),
    ],
    "wedo": [
        N("In this problem 4 groups of 2.", "4 equal groups: quarters.", ["Count the groups: 4.", "Count each: 2.", "Circle Yes."],
          "Partners: A counts groups, B checks equal.", "Line the groups up.", "Circling No. Response: “4 groups? Equal?”", tools=[EQG(4, 2)]),
        N("In this problem we find the picture with quarters.", "A has 2 groups (halves). B has 4 equal groups. C has 4 groups that are not equal.",
          ["Look at A: 2 groups.", "Look at B: 4 groups of 2.", "Look at C: not equal.", "Circle B."], "Frame: “B shows quarters because ___.”",
          "Cover the other rows.", "Circling C. Response: “Are 3, 1, 2, 2 equal?”", tools=[EQG(4, 2)]),
        N("In this problem a bar of 16 in 4 parts.", "4 equal parts with 4 in each: a quarter of 16 is 4.", ["Count the parts: 4.", "Count 1 part: 4.", "Write 16 and 4."],
          "Frame: “A quarter of 16 is 4.”", "Cover 3 parts with paper.", "Writing 16. Response: “1 part only.”", tools=[EQG(4, 4)]),
        N("In this problem Jo says a quarter of 20 is 4.", "Each part has 5, so a quarter of 20 is 5. Jo is wrong.",
          ["Count 1 part: 5.", "Not 4: circle False.", "Write 20 and 5."], "Frame: “Jo is wrong. A quarter of 20 is 5.”",
          "Count each part on the bar.", "Circling True. Response: “Count 1 part.”", tools=[EQG(4, 5)]),
    ],
    "youdo": [
        N("In this problem 4 oranges in 4 groups.", "4 groups of 1: a quarter of 4 is 1.", ["1. Count the groups: 4.", "2. Count 1 group: 1.", "3. Write 4 and 1."],
          "Frame: “A quarter of 4 is 1.”", "Real counters.", "Writing 4. Response: “1 group only.”", tell="“Count 1 group.”", tools=[EQG(4, 1)]),
        N("In this problem 4 groups of 2 stars.", "4 equal groups: quarters.", ["1. Count the groups: 4.", "2. Equal? Yes.", "3. Circle Yes."],
          "Frame: “They are quarters.”", "Line them up.", "Circling No. Response: “Count each group.”", tell="“4 groups. Equal?”", tools=[EQG(4, 2)]),
        N("In this problem 8 cookies on 4 plates.", "2 on each plate: a quarter of 8 is 2.", ["1. Count all: 8.", "2. Count 1 plate: 2.", "3. Write 8 and 2."],
          "Frame: “A quarter of 8 is 2.”", "Counters on 4 plates.", "Writing 4. Response: “How many on 1 plate?”", tell="“Count all, then 1 plate.”", tools=[EQG(4, 2)]),
        N("In this problem 2 groups.", "★★ 2 equal groups are halves, not quarters.", ["1. Count the groups: 2.", "2. Quarters need 4.", "3. Circle No."],
          "Frame: “They are halves, not quarters.”", "Show 2 fingers and 4 fingers.", "Circling Yes (equal). Response: “How many groups make quarters?”",
          tell="“Count the groups first.”", tools=[EQG(2, 2)]),
        N("In this problem we find the picture with quarters.", "★★ Only A has 4 equal groups (a test format: circle 1 answer).",
          ["1. Count the groups in A, B, C.", "2. Find 4 equal groups.", "3. Circle A."], "Read A, B, C aloud.",
          "Cover the other rows.", "Circling B (3 groups). Response: “Quarters need 4 groups.”", tell="“4 groups, all equal.”", tools=[EQG(4, 3)]),
        N("In this problem a bar of 12 in 4 parts.", "★★ 3 in each part: a quarter of 12 is 3.", ["1. Count the parts: 4.", "2. Count 1 part: 3.", "3. Write 12 and 3."],
          "Frame: “A quarter of 12 is 3.”", "Cover 3 parts.", "Writing 12. Response: “1 part only.”", tell="“Count 1 part.”", tools=[EQG(4, 3)]),
        N("In this problem 4 plates with 3, 3, 2 and 4.", "★★★ 4 groups but not equal: not quarters.", ["1. Count each plate.", "2. Not equal: circle No.", "3. Write “equal”."],
          "Frame: “They are not quarters. The groups are not equal.”", "Line the plates up.", "Circling Yes (4 groups). Response: “Equal?”",
          tell="“4 groups is not enough. Equal?”", reveals="Checks equal, not just 4 groups. Skip if overloaded.", tools=[CNT(12)]),
        N("In this problem Tiny says a quarter of 8 is 4.", "★★★ 4 groups of 2: a quarter of 8 is 2. 4 is half of 8.",
          ["1. Count 1 group: 2.", "2. Not 4: circle False.", "3. Write 8 and 2."], "Frame: “Tiny is wrong. A quarter of 8 is 2.”",
          "Counters on 4 plates.", "Circling True. Response: “Is 4 half or a quarter?”", tell="“A quarter is 1 of 4 groups.”",
          reveals="Tells a quarter from a half. Skip if overloaded.", tools=[EQG(4, 2)]),
    ],
    "exit": [
        N("In this problem 12 counters in 4 equal groups.", "3 on each plate: a quarter of 12 is 3.", ["Count all.", "Count 1 plate."],
          "Read the sentence aloud.", "No prompting.", "Writing 4. Note it for tomorrow.", reveals="3. Recognises 1 of 4 equal groups."),
        N("In this problem 4 plates with 3, 3, 2, 4.", "Not equal: not quarters.", ["Count each plate.", "Not equal: No."],
          "Read the problem aloud.", "No prompting.", "Circling Yes. Note it for tomorrow.", reveals="No. Checks equal groups."),
    ],
})
wide3(L)
