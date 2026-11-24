"""Kindergarten · Subtraction - finding the difference.
Sources: WRM Y1 Spring Block 2 (Addition and subtraction within 20) Step 8 teaching slides, worksheet (Mo and Fay's
strawberries, Ben and Jo's cakes, Tom and Max's crayons, Tiny has 4 more marbles than Kay), TA pre-teach, true or
false and its Guide D teaching guide (Curriculum Hub). Kindergarten support-block lesson: line the two groups up one
to one; the extra ones are the difference: “The difference between ___ and ___ is ___.” Pictures are our own: two
lined-up rows with names, cube towers side by side. Year build yb35."""
from defs._yb35 import (vis, big, fr, choices, TF, w4, wshape, wcmp, wtrack, diff_rows, towers, plain_row, mc,
                        fin, N, guide, learn_guide, warm_guide, CNT, CMP, wide3, side)
from defs._yb01 import take_row
from defs._k_w11 import tower

DIFF = lambda a, b, r="{B}": fr(f"The difference between {a} and {b} is {r}.")
NT = lambda a, b: {"k": "numbertrack", "from": 0, "to": max(a, b) + 2, "marker": min(a, b)}

W4, WARM = w4([
    dict(q=f'Count the cubes.{vis(tower(6, 0, s=34))}{big("{B}")}', a="6", slide="Count the cubes.", strand="Counting", when="fluency"),
    wshape("circle", ("square", "tri", "circle"), "the circle (on the right)"),
    wcmp("smaller", [17, 12], 12),
    wtrack("What comes after 59?", [57, 58, 59, None], 60, strand="Count to 100", when="last week"),
])

L = dict(
    id="K_Subtraction_finding_the_difference", warm_h=30, check_h=48,
    tools=["counters", "numbertrack", "barmodel", "cube"],
    grade="Kindergarten",
    title="Subtraction - finding the difference",
    ican="I can line up 2 groups and find the difference.",
    ccss="K.OA.A.1, 1.OA.C.5",
    wrm="WRM Year 1 · Spring Block 2 · Step 8",
    student_intro="In this lesson we will find the difference. We line up 2 groups. The extra ones are the difference.",
    warm4=W4, warm=WARM, warm_domains=["Counting", "Shape", "Compare", "Count to 100"],
    prereq=[
        dict(q=f'Cross out 2. How many are left?{vis(take_row(6, 2, s=24, gap=8))}{big("6 − 2 = {B}")}', a="4", slide="6 take away 2. 6 − 2 = ___"),
        dict(q=f'Which row has more?{vis(diff_rows(3, 5, names=("A", "B"), s=24, gap=6))}{choices(["A", "B"])}', a="B", slide="Which row has more: A or B?"),
        dict(q=f'Count on from 5.{big("5, 6, 7, {B}")}', a="8", slide="Count on: 5, 6, 7, ___"),
    ],
    intro=dict(
        vocab=[("difference", "how many more or how many fewer"), ("more", "the bigger group"), ("fewer", "the smaller group")],
        svg=diff_rows(3, 5, "apple", ("Mo", "Fay"), s=54, mark=True),
        rule="Line up the 2 groups, one under the other. The extra ones are the difference.",
        stem="The difference between ___ and ___ is ___.",
    ),
    ido=[
        dict(prompt="Mo has 3 apples. Fay has 5 apples. How many more does Fay have?", svg=diff_rows(3, 5, "apple", ("Mo", "Fay"), s=54, mark=True),
             work=fr("Fay has {B} more than Mo.") + DIFF(5, 3), a="Fay has 2 more than Mo. The difference between 5 and 3 is 2."),
    ],
    wedo=[
        dict(prompt="Ben has 4 cookies. Jo has 8 cookies. How many fewer does Ben have?", svg=diff_rows(4, 8, "cookie", ("Ben", "Jo"), s=44),
             work=fr("Ben has {B} fewer than Jo."), a="Ben has 4 fewer than Jo."),
        dict(prompt="Find the difference.", svg=towers(4, 7, s=28),
             work=DIFF(7, 4) + big("7 − 4 = {B}"), a="3. 7 − 4 = 3."),
        dict(prompt="The difference between 11 and 4 is 7. Circle True or False.", svg=diff_rows(11, 4, names=("11", "4"), s=30, gap=6),
             work=TF, a="True. 11 − 4 = 7."),
        dict(prompt="Tiny has 6 marbles. Tiny has 2 more than Kay. How many marbles does Kay have?", svg=plain_row(6, "marble", s=44),
             work=fr("Kay has {B} marbles."), a="4. 6 − 2 = 4."),
    ],
    youdo=[
        dict(stars=1, prompt="How many more stars are in row B?", svg=diff_rows(2, 4, "star", ("A", "B"), s=48),
             work=fr("{B} more"), a="B has 2 more."),
        dict(stars=1, prompt="How many fewer balls are in row B?", svg=diff_rows(5, 3, "ball", ("A", "B"), s=48),
             work=fr("{B} fewer"), a="B has 2 fewer."),
        dict(stars=1, prompt="Find the difference.", svg=towers(3, 6, s=28),
             work=DIFF(6, 3), a="3"),
        dict(stars=2, prompt="Find the difference.", svg=diff_rows(10, 7, names=("10", "7"), s=32, gap=6),
             work=DIFF(10, 7) + big("10 − 7 = {B}"), a="3. 10 − 7 = 3."),
        dict(stars=2, prompt="Circle the difference between 9 and 5.", svg=diff_rows(9, 5, names=("9", "5"), s=32, gap=6),
             work=mc(["4", "14", "5"]), a="a) 4"),
        dict(stars=2, prompt="Tom has 12 crayons. Max has 15 crayons. Find the difference.", svg=diff_rows(12, 15, "crayon", ("Tom", "Max"), s=28, gap=4),
             work=DIFF(15, 12), a="3"),
        dict(stars=3, prompt="Tiny has 12 marbles. Tiny has 4 more than Kay. How many marbles does Kay have?", svg=plain_row(12, "marble", s=36, per=6),
             work=fr("Kay has {B} marbles."), a="8. 12 − 4 = 8."),
        dict(stars=3, prompt="The difference between 6 and 10 is 16. Circle True or False.", svg=towers(6, 10, s=22),
             work=TF + DIFF(10, 6), a="False. The difference is 4."),
    ],
    exit=[
        dict(wide=True, prompt="Mo has 5 cars. Ali has 9 cars. How many more does Ali have?", svg=diff_rows(5, 9, "car", ("Mo", "Ali"), s=32),
             work=fr("Ali has {B} more."), a="4"),
        dict(wide=True, prompt="The difference between 8 and 3 is 5. Circle True or False.", svg=diff_rows(8, 3, names=("8", "3"), s=36),
             work=TF, a="True. 8 − 3 = 5."),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 2 · Step 8 · Subtraction - finding the difference"
L["guide_url"] = "https://drive.google.com/file/d/1mJUA-WVZQtNae2HBwLm8cXeHVxrGQNUf/view"
L["guide"] = guide(
    one="The difference is how many more (or fewer) one group has than another: line the groups up one to one and count the extra ones: “The difference between ___ and ___ is ___.”",
    dnm="the difference is only the EXTRA ones, not all of them (Mo 3, Fay 5: the difference is 2, not 8). Finding the difference is subtraction: 5 − 3 = 2.",
    model="Two rows lined up one under the other (one to one), cube towers side by side, a number track to count on.",
    avoid="Column subtraction. Adding the two groups. Rows that are not lined up.",
    strands=["counting (fluency)", "shapes (last term)", "compare numbers (last month)", "count to 100 (last week)"],
    checks=["Take away: 6 − 2 = 4.", "Which row has more: B.", "Count on from 5: 8."],
    gate="if a child cannot say which group has more, compare 2 cube towers side by side first (TA pre-teach).",
    vocab=[("difference", "how many more or how many fewer"), ("more", "the bigger group"), ("fewer", "the smaller group")],
    words=["“Line them up, one under the other.”", "“Which ones have no partner?”", "“How many more? How many fewer?”",
           "“The difference between ___ and ___ is ___.”"],
    routine="Line up, match one to one, count the extra ones, say the stem. Choral, partner, on your own.",
    route=["Mo 3 apples, Fay 5: line them up, match, 2 have no partner.", "Say it 2 ways: “Fay has 2 more. Mo has 2 fewer.”",
           "Link: the difference between 5 and 3 is 2, and 5 − 3 = 2."],
    ido_watch=["<b>Counts all 8</b>: “We want only the extra ones. Which have no partner?”", "<b>Rows not lined up</b>: “Put one under each one.”"],
    talk="Partner A builds a cube tower, partner B builds a taller one. Stand them side by side. Say “The difference between ___ and ___ is ___.”",
    wedo_watch=["<b>Says “Ben has 8 fewer”</b>: “Count only the cookies with no partner.”", "<b>Kay has 8</b> (adds 2): “Tiny has MORE. So Kay has fewer.”"],
    stuck="Use real cubes: build both towers, stand them side by side, snap off the extra cubes and count them.",
    indep="Check every student's first ★ problem within 2 minutes. Cubes and number tracks on the tables. Read each problem aloud.",
    skip="Protect: line up, count the extra ones, say the stem with groups to 10. Leave Tom and Max (12 and 15) and Tiny's marbles until this is secure.",
    exits=["Ali has 4 more than Mo. Shows: lines up and counts the extra ones.", "True: 8 − 3 = 5. Shows: judges a difference statement."],
    show="True or false: “The difference between 11 and 4 is 7.” (True: line up 11 and 4, 7 have no partner.)",
    stems="“The difference between ___ and ___ is ___.” “___ has ___ more than ___.” “___ has ___ fewer than ___.”",
    support="Cubes (two colors), counters, number tracks to 20, mini whiteboards.",
)
L["warm_guide"] = warm_guide(["counting", "shapes", "compare numbers", "count to 100"],
                             "Touch each cube once; trace each shape; find both numbers on a number track; count on along a hundred square from 57.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will find the difference between 2 groups.",
    point="When we line 2 groups up one to one, the ones with no partner are the extra ones: that is the difference. 5 and 3: 2 have no partner, so the difference is 2.",
    ell="Pre-teach difference, more, fewer. Gesture: hands level for the matched ones, then point to the extra ones: “the difference”.",
    student="“The difference between ___ and ___ is ___.” Rehearse: choral, partner, on your own.",
    tier2="Concrete first: 2 cube towers side by side, snap off the extra cubes, count them. Then the picture, then the sentence.",
    watch="Students who add the 2 groups. Response: “Are we putting them together, or finding the extra ones?”")

fin(L, {
    "prereq": [
        N("In this problem we take away 2.", "6 take away 2 leaves 4.", ["Count all: 6.", "2 are crossed out.", "Count the rest: 4."],
          "Frame: “6 take away 2 is 4.”", "6 real counters; take 2 away.", "Writing 8 (adding). Response: “Crossed out means take away.”",
          tools=[CNT(6)]),
        N("In this problem we find the row with more.", "Lined up, row B has 2 with no partner, so B has more.",
          ["Look at the rows lined up.", "Which row is longer? B.", "Circle B."], "Frame: “Row ___ has more.”",
          "Match the counters with a finger.", "Circling A. Response: “Which row goes further?”", tools=[CNT(8)]),
        N("In this problem we count on from 5.", "Start at 5, count on 3: 6, 7, 8.", ["Say 5.", "Count on: 6, 7, 8.", "Write 8."],
          "Choral count on.", "Point along a number track.", "Starting at 1. Response: “Start at 5.”", tools=[NT(5, 8)],
          stuck="Gate: if comparing groups is not secure, compare 2 cube towers side by side first."),
    ],
    "ido": [
        N("In this problem we find how many more apples Fay has.", "Line them up: 3 apples have a partner, 2 do not. The 2 extra apples are the difference.",
          ["Line up Mo's and Fay's apples.", "Match them one to one.", "Count the apples with no partner: 2.", "Say “Fay has 2 more than Mo.”"],
          "Point to each pair: “partner, partner, partner”. Then “extra, extra”.", "Real cubes in 2 colors, lined up.",
          "Writing 8 (all the apples). Response: “Count only the extra ones.”",
          say="“Which apples have no partner?”", student="“The difference between 5 and 3 is 2.”", tools=[CMP(3, "Mo", 5, "Fay")]),
    ],
    "wedo": [
        N("In this problem we find how many fewer cookies Ben has.", "4 cookies have a partner. 4 of Jo's do not: Ben has 4 fewer.",
          ["Match Ben's cookies to Jo's.", "Count Jo's cookies with no partner: 4.", "Say “Ben has 4 fewer than Jo.”"],
          "Partners: A points to pairs, B counts the extra ones. Frame: “Ben has ___ fewer.”", "Cubes: build 4 and 8, snap off the extra.",
          "Writing 8. Response: “How many does Ben NOT have?”", tools=[CMP(4, "Ben", 8, "Jo")]),
        N("In this problem we compare 2 towers.", "Side by side, the tall tower has 3 extra cubes: the difference between 7 and 4 is 3, so 7 − 4 = 3.",
          ["Count each tower: 4 and 7.", "Look at the top of the short tower.", "Count the cubes above it: 3.", "Write 3 twice."],
          "Frame: “The difference between 7 and 4 is 3.”", "Build both towers; snap off the extra cubes.",
          "Writing 11. Response: “Are we adding the towers?”", tools=[CMP(4, "A", 7, "B")]),
        N("In this problem we check a difference.", "Line up 11 and 4: 7 have no partner. It is true: 11 − 4 = 7.",
          ["Match the 4 to 4 of the 11.", "Count the extra ones: 7.", "The sentence says 7: circle True."],
          "Thumbs up for true. Frame: “It is true. The difference is 7.”", "Count on from 4 to 11 on a number track: 7 jumps.",
          "Circling False without checking. Response: “Count the ones with no partner.”", tools=[NT(4, 11)]),
        N("In this problem Tiny has 2 more than Kay.", "Tiny has MORE, so Kay has fewer: 6 − 2 = 4.",
          ["Tiny has 6.", "Tiny has 2 more, so Kay has 2 fewer.", "Cross out 2: 4 left.", "Write 4."],
          "Pre-teach “more than”. Frame: “Kay has ___ marbles.”", "Build Tiny's 6 cubes. Snap off 2 for the extra.",
          "Writing 8 (adds 2). Response: “Who has more, Tiny or Kay?”", tools=[CMP(6, "Tiny", "?", "Kay")]),
    ],
    "youdo": [
        N("In this problem we find how many more stars row B has.", "Line them up: 2 stars in B have no partner.",
          ["1. Match the stars one to one.", "2. Count the stars with no partner.", "3. Write 2."], "Frame: “B has ___ more.”",
          "Put a counter on each star.", "Writing 6. Response: “Count only the extra ones.”", tell="“Look for stars with no partner.”", tools=[CMP(2, "A", 4, "B")]),
        N("In this problem we find how many fewer balls row B has.", "A has 2 balls with no partner, so B has 2 fewer.",
          ["1. Match the balls.", "2. Count the extra balls in A: 2.", "3. Write 2."], "Frame: “B has ___ fewer.”",
          "Cubes: 5 and 3.", "Writing 3. Response: “How many does B NOT have?”", tell="“The extra ones are in row A.”", tools=[CMP(5, "A", 3, "B")]),
        N("In this problem we compare 2 towers.", "The tall tower has 3 extra cubes: the difference is 3.",
          ["1. Count each tower: 3 and 6.", "2. Count the cubes above the short one.", "3. Write 3."], "Frame: “The difference between 6 and 3 is 3.”",
          "Build the towers.", "Writing 9. Response: “Not all of them. The extra ones.”", tell="“Look above the short tower.”", tools=[CMP(3, "A", 6, "B")]),
        N("In this problem we find the difference between 10 and 7.", "★★ 3 counters have no partner: 10 − 7 = 3.",
          ["1. Match the 7 to 7 of the 10.", "2. Count the extra: 3.", "3. Write 3 twice."], "Frame: “The difference between 10 and 7 is 3.”",
          "Count on from 7 to 10: 3 jumps.", "Writing 17. Response: “Are we adding?”", tell="“The difference is a subtraction.”", tools=[NT(7, 10)]),
        N("In this problem we circle the difference.", "★★ 9 and 5: 4 have no partner (a test format: circle 1 answer).",
          ["1. Match the 5 to 5 of the 9.", "2. Count the extra: 4.", "3. Circle a) 4."], "Read the choices aloud.",
          "Count on from 5 to 9.", "Circling 14 (adds). Response: “Difference means the extra ones.”", tell="“Only 1 answer is right.”", tools=[NT(5, 9)]),
        N("In this problem Tom and Max have crayons.", "★★ 12 have a partner, 3 of Max's do not: the difference is 3.",
          ["1. Match Tom's crayons to Max's.", "2. Count Max's crayons with no partner.", "3. Write 3."], "Frame: “The difference between 15 and 12 is 3.”",
          "Count on from 12 to 15 on a number track.", "Writing 27. Response: “Count the extra crayons.”", tell="“The rows are lined up. Look at the end.”",
          tools=[CMP(12, "Tom", 15, "Max")]),
        N("In this problem Tiny has 4 more than Kay.", "★★★ Tiny has more, so Kay has 4 fewer: 12 − 4 = 8.",
          ["1. Tiny has 12.", "2. Kay has 4 fewer.", "3. Cross out 4 marbles: 8 left. Write 8."], "Frame: “Kay has ___ marbles.”",
          "12 cubes; snap off 4.", "Writing 16. Response: “Who has more?”", tell="“Tiny has more than Kay.”",
          reveals="Finds a missing amount from the difference. Skip if overloaded.", tools=[CMP(12, "Tiny", "?", "Kay")]),
        N("In this problem we check a difference.", "★★★ 10 and 6: 4 cubes are extra, not 16. 16 is 6 + 10.",
          ["1. Look above the short tower.", "2. Count the extra cubes: 4.", "3. Circle False. Write 4."], "Frame: “It is false. The difference is 4.”",
          "Build 6 and 10 with cubes.", "Circling True. Response: “Is 16 the extra cubes?”", tell="“Difference is not adding.”",
          reveals="Knows the difference is not the total. Skip if overloaded.", tools=[CMP(6, "A", 10, "B")]),
    ],
    "exit": [
        N("In this problem we find how many more cars Ali has.", "Line them up: 4 cars have no partner.", ["Match the cars.", "Count the extra ones: 4."],
          "Read the problem aloud.", "Allow cubes; no prompting.", "Writing 14. Note it for tomorrow.", reveals="4. Lines up and counts the extra ones."),
        N("In this problem we check a difference.", "8 and 3: 5 have no partner, so it is true.", ["Match 3 to 3.", "Count the extra: 5.", "Circle True."],
          "Read the sentence aloud.", "No prompting.", "Circling False. Note it for tomorrow.", reveals="True. Judges a difference statement (8 − 3 = 5)."),
    ],
})
wide3(L)
# the first ★★ stays on the main sheet: the compact multiple-choice item goes first (test format practised on the sheet)
L["youdo"][3], L["youdo"][4] = L["youdo"][4], L["youdo"][3]
