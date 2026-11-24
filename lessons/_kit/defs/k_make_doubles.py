"""Kindergarten · Make doubles.
Sources: WRM Y1 Summer Block 1 (Multiplication and division) Step 7 teaching slides, worksheet (hands, dice and ten
frames copied to make a double, match doubles to additions, draw on ten frames, base 10 to double 12), TA pre-teach
(number piece snap), true or false (the apples have doubled) and its Guide D teaching guide (Curriculum Hub).
Kindergarten support-block lesson: MAKE a double by copying a set (the same again), then count all; doubles to 10,
double 10 with two tens as the stretch. No × symbol and no word "times". Pictures are our own. Year build yb35."""
from defs._yb35 import (dice, vis, big, fr, frs, choices, TF, w4, domino, dbl_frame, hands, two_rows, wcount, wshape, wcmp, wtrack,
                        tens_ones, ringed, plates, match, arrow_pair, side, cstack, fin, N, guide, learn_guide, warm_guide,
                        CNT, TF10, wide3, BOX)
from defs._k_w09 import tfn
from defs._k_w11 import tower
from defs.k_number_bonds_to_10 import pw

DS = lambda n="{B}", r="{B}": fr(f"Double {n} is {r}.")
AS = lambda n="{B}", r="{B}": fr(f"{n} + {n} = {r}")
TF2 = lambda n, cell=52: side(tfn(n, cell=cell), tfn(0, cell=cell, write=True), gap=36)     # copy the frame: draw the same
FING = lambda n: {"k": "fingers", "n": n}
DOT = lambda a, b: {"k": "dotcards", "n": a + b, "layout": "domino", "parts": [a, b]}

W4, WARM = w4([
    dict(q=f'Count the cubes.{vis(tower(7, 0, s=34))}{big("{B}")}', a="7", slide="Count the cubes.", strand="Counting", when="fluency"),
    wshape("triangle", ("circle", "tri", "square"), "the triangle (in the middle)"),
    wcmp("greater", [14, 19], 19),
    wtrack("What comes after 49?", [47, 48, 49, None], 50, strand="Count to 100", when="last week"),
])

L = dict(
    id="K_Make_doubles", warm_h=30, check_h=48,
    tools=["fingers", "dotcards", "tenframe", "counters", "bundles"],
    grade="Kindergarten",
    title="Make doubles",
    ican="I can make a double: the same group again, then count them all.",
    ccss="K.OA.A.1, 1.OA.C.6",
    wrm="WRM Year 1 · Summer Block 1 · Step 7",
    student_intro="In this lesson we will make doubles. We make the same group again. Then we count them all.",
    warm4=W4, warm=WARM, warm_domains=["Counting", "Shape", "Compare", "Count to 100"],
    prereq=[
        dict(q=f'Are the groups equal?{vis(plates([3, 2], "apple", s=26, r=48))}{choices(["Yes", "No"])}', a="No", slide="Are the 2 groups equal?"),
        dict(q=f'Count them all.{vis(ringed([2, 2], "counter", s=36))}{big("2 + 2 = {B}")}', a="4", slide="2 and 2. Count them all. 2 + 2 = ___"),
        dict(q=f'Count the fingers.{vis(hands(4, 3, s=0.5))}{big("{B}")}', a="7", slide="Count the fingers."),
    ],
    intro=dict(
        vocab=[("double", "the same group again, then count them all"), ("same", "equal: not more, not fewer"),
               ("altogether", "all of them counted")],
        svg=arrow_pair(ringed([3], "apple", s=50), ringed([3, 3], "apple", s=50)),
        rule="To make a double, make the same group again. Count them all. Double 3 is 6.",
        stem="Double ___ is ___.",
    ),
    ido=[
        dict(prompt="Make the same again. Complete.", svg=arrow_pair(hands(3, 0, s=0.55), hands(3, 3, s=0.55)),
             work=DS(3), a="Double 3 is 6."),
    ],
    wedo=[
        dict(prompt="Draw the same on the empty ten frame. Complete.", svg=TF2(4, cell=44),
             work=AS(4) + DS(4), a="Draw 4. 4 + 4 = 8. Double 4 is 8."),
        dict(prompt="Match each double to its addition.", svg=match(["Double 3", "Double 5", "Double 2"], ["5 + 5", "2 + 2", "3 + 3"]),
             work="", a="Double 3 → 3 + 3. Double 5 → 5 + 5. Double 2 → 2 + 2."),
        dict(prompt="Is it a double? Circle Yes or No.", svg=plates([4, 3], "cookie", s=34),
             work=choices(["Yes", "No"]) + fr("{B} and {B} are not the same."), a="No. 4 and 3 are not the same."),
        dict(prompt="Tiny says double 3 is 4. Circle True or False.", svg=ringed([3, 3], "star", s=48),
             work=TF + DS(3), a="False. Double 3 is 6."),
    ],
    youdo=[
        dict(stars=1, prompt="Make the same again. Complete.", svg=arrow_pair(hands(2, 0, s=0.7), hands(2, 2, s=0.7)),
             work=DS(2), a="Double 2 is 4."),
        dict(stars=1, prompt="Make the same again. Complete.", svg=arrow_pair(dice(4, s=26), dice(4, 4, s=26)),
             work=DS(4), a="Double 4 is 8."),
        dict(stars=1, prompt="Draw the same on the empty plate. Complete.", svg=plates([3, 0], "counter", s=36),
             work=DS(3), a="Draw 3. Double 3 is 6."),
        dict(stars=2, prompt="Match each double to its addition.", svg=match(["Double 1", "Double 4", "Double 6"], ["6 + 6", "1 + 1", "4 + 4"], w=128, mid=70, fs=26),
             work="", a="Double 1 → 1 + 1. Double 4 → 4 + 4. Double 6 → 6 + 6."),
        dict(stars=2, prompt="Draw the same on the empty ten frame. Complete.", svg=TF2(7, cell=52),
             work=DS(7), a="Draw 7. Double 7 is 14."),
        dict(stars=2, prompt="Write the same number in both boxes.", svg=dbl_frame(0, cell=50),
             work=fr("{B} + {B} = 8"), a="4 + 4 = 8"),
        dict(stars=3, prompt="Make the same again. Complete.", svg=arrow_pair(tens_ones(1, 0, s=15), tens_ones(2, 0, s=15)),
             work=DS(10), a="Double 10 is 20."),
        dict(stars=3, prompt="Jo doubles some cookies. Now there are 10. How many were there first?", svg=ringed([5, 5], "cookie", s=44),
             work=fr("Double {B} is 10."), a="5. Double 5 is 10."),
    ],
    exit=[
        dict(wide=True, prompt="Make the same again. Complete.", svg=arrow_pair(ringed([3], "star", s=44), ringed([3, 3], "star", s=44)),
             work=DS(3), a="Double 3 is 6."),
        dict(wide=True, prompt="Draw the same on the empty ten frame. Complete.", svg=TF2(4, cell=48),
             work=AS(4) + DS(4), a="4 + 4 = 8. Double 4 is 8."),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 1 · Step 7 · Make doubles"
L["guide_url"] = "https://drive.google.com/file/d/19AFRaNHEAGlC-OApvX6i5kNCktSycb9i/view"
L["guide"] = guide(
    one="A double is the same number twice: we make the same group again, then count them all: “Double ___ is ___.”",
    dnm="double means the SAME amount again (double 3 is 3 and 3 more, 6). It is not 1 more (double 3 is not 4) and not the digit twice (double 4 is not 44).",
    model="Two matching sets: hands, dominoes, two ten frames (fill one, copy it), plates of counters. Two tens rods for double 10.",
    avoid="The × symbol and the word “times”. Doubles past 10 before doubles to 10 are secure.",
    strands=["counting (fluency)", "shapes (last term)", "compare numbers (last month)", "count to 100 (last week)"],
    checks=["Equal groups: 3 and 2 are not equal.", "Count 2 groups: 2 + 2 = 4.", "Count fingers on 2 hands: 7."],
    gate="if a child cannot add a small number to itself by counting all, build 3 + 3 and 5 + 5 with two ten frames before naming them doubles (TA pre-teach: number piece snap).",
    vocab=[("double", "the same group again, then count them all"), ("same", "equal: not more, not fewer"), ("altogether", "all of them counted")],
    words=["“Make the same group again.”", "“How many altogether now?”", "“Double ___ is ___. Say it with me.”", "“Is this a double? How do you know?”"],
    routine="Build it, copy it, count all, say “Double ___ is ___.” Choral, partner, on your own.",
    route=["Hands: 3 fingers, then the same again: double 3 is 6.", "Then (We Do) ten frames: fill one with 4, copy it on the other: double 4 is 8."],
    ido_watch=["<b>Adds 1 more</b> (double 3 is 4): “Double means the same again. Make another 3.”",
               "<b>Counts only one group</b>: “Count them all, both groups.”"],
    talk="Partner A builds a group of counters. Partner B makes the same again. Both say “Double ___ is ___.” Swap.",
    wedo_watch=["<b>Calls 4 and 3 a double</b>: match the cookies one to one: 1 is left over.", "<b>Agrees with Tiny</b>: “Count all the stars. Is it 4?”"],
    stuck="Use fingers: show the number on one hand, match it on the other hand, then count all.",
    indep="Check every student's first ★ problem within 2 minutes. Counters, ten frames and dominoes on the tables. Read each problem aloud.",
    skip="Protect: copy the group, count all, “Double ___ is ___” for doubles to 5. Leave double 7, double 10 and Jo's cookies until doubles to 5 are secure.",
    exits=["Double 3 is 6. Shows: copies a group and counts all.", "4 + 4 = 8, double 4 is 8. Shows: builds a double on ten frames and links it to adding."],
    show="Show 6 apples, then 7 apples: “The apples have doubled. True or false?” (False: double 6 is 12.)",
    stems="“Double ___ is ___.” “___ + ___ = ___.” “It is a double because the groups are the same.”",
    support="Counters, two ten frames each, dominoes, tens rods and ones cubes, mini whiteboards.",
)
L["warm_guide"] = warm_guide(["counting", "shapes", "compare numbers", "count to 100"],
                             "Touch each counter once; trace each shape with a finger; find the numbers on a number track; count on along a hundred square from 47.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will make doubles: the same group again, then count them all.",
    point="A double is 2 equal groups: we make the same group again and count them all. 3 apples and the same again is 6, so double 3 is 6.",
    ell="Pre-teach 3 words with hands: show 3 fingers, then 3 on the other hand: “the same: a double”. Sweep both hands: “altogether”.",
    student="“Double ___ is ___.” Rehearse: choral, partner, on your own.",
    tier2="Concrete first: build 3 cubes, copy them, join the towers and count. Then the picture, then the sentence.",
    watch="Students who say double 3 is 4. Response: “Is 4 the same group again? Make another 3.”")

fin(L, {
    "prereq": [
        N("In this problem we check if the groups are equal.", "Equal groups have the same number. 3 and 2 are not the same.",
          ["Count each plate: 3 and 2.", "Are they the same? No.", "Circle No."], "Forced choice: “equal or not equal?”",
          "Pair the apples one to one: 1 is left over.", "Circling Yes (both are plates). Response: “Count each plate. Same number?”",
          tools=[CNT(5)]),
        N("In this problem we count 2 groups.", "2 and 2 more is 4: we count them all.",
          ["Count the first group: 2.", "Keep counting: 3, 4.", "Write 4."], "Frame: “2 and 2 is 4.”",
          "Real counters: slide each one as you count.", "Writing 2. Response: “Count both groups.”", tools=[CNT(4)]),
        N("In this problem we count the fingers.", "A hand of 4 and 3 more: count on 5, 6, 7.",
          ["Count the first hand: 4.", "Count on: 5, 6, 7.", "Write 7."], "Students hold up the same fingers.",
          "Students show it on their own hands.", "Starting again at 1. Response: “This hand is 4. Count on.”",
          tools=[FING(7)], stuck="Gate: if adding 2 small groups is not secure, build 3 + 3 with two ten frames first."),
    ],
    "ido": [
        N("In this problem we make the same again with fingers.", "3 fingers and the same again: 3 and 3 is 6, so double 3 is 6.",
          ["Show 3 fingers.", "Show the same on the other hand: 3.", "Count them all: 6.", "Say “Double 3 is 6.”"],
          "Two hands side by side: “the same”.", "Students copy with their own hands, then count all.",
          "Showing 4 on the second hand. Response: “Is it the same as the first hand?”",
          say="“Make the same group again. How many altogether?”", student="“Double 3 is 6.”", tools=[FING(6)]),
    ],
    "wedo": [
        N("In this problem we draw the same on a ten frame.", "4 and the same again: 4 + 4 = 8, double 4 is 8.",
          ["Count the frame: 4.", "Draw 4 on the empty frame.", "Count all: 8.", "Write 8 twice."],
          "Partners: A draws, B counts. Frame: “Double 4 is 8.”", "Real counters on two ten frames.",
          "Writing 44. Response: “Count all the counters.”", tools=[TF10(8)]),
        N("In this problem we match doubles to additions.", "Double 3 is 3 + 3: the same number added to itself.",
          ["Read the card: Double 3.", "Find the card with 3 and 3.", "Draw a line.", "Do the next card."],
          "Read each card aloud together.", "Build each double with cubes first.",
          "Matching Double 3 to 5 + 5. Response: “Double 3 has 3 and 3. Find it.”"),
        N("In this problem we check if it is a double.", "4 and 3 are not the same, so it is not a double.",
          ["Count each plate: 4 and 3.", "Are they the same? No.", "Circle No.", "Write 4 and 3."],
          "Frame: “4 and 3 are not the same.”", "Pair the cookies one to one: 1 is left.",
          "Circling Yes. Response: “Match them up. Is one left over?”", tools=[CNT(7)]),
        N("In this problem Tiny says double 3 is 4.", "Double 3 is 3 and the same again: 6, not 4. Tiny added only 1 more.",
          ["Count each group: 3 and 3.", "Count all: 6.", "Tiny said 4: circle False.", "Write 6."],
          "Thumbs down for false. Frame: “Tiny is wrong. Double 3 is 6.”", "Build 3 and 3 with cubes.",
          "Agreeing with Tiny. Response: “Is 4 the same group again?”", tools=[CNT(6)]),
    ],
    "youdo": [
        N("In this problem we double 2 with fingers.", "2 fingers and the same again: 4.",
          ["1. Count the fingers: 2.", "2. The same again: 2.", "3. Count all: 4. Write 4."], "Frame: “Double 2 is 4.”",
          "Show it on your own hands.", "Writing 3. Response: “Is it the same again?”",
          tell="“Count both hands.”", tools=[FING(4)]),
        N("In this problem we double 4 with dice.", "4 dots and 4 more: 8.",
          ["1. Count the dots on 1 die: 4.", "2. The same again: 4.", "3. Count all: 8. Write 8."], "Frame: “Double 4 is 8.”",
          "Counters on the dots.", "Writing 44. Response: “Count all the dots.”", tell="“Count both dice.”", tools=[{"k": "dice", "n": 2, "values": [4, 4]}]),
        N("In this problem we draw on the empty plate.", "3 on the plate, draw 3 more: 6.",
          ["1. Count the plate: 3.", "2. Draw 3 on the empty plate.", "3. Count all: 6. Write 6."], "Frame: “Double 3 is 6.”",
          "Put real counters on the plate first.", "Drawing 4. Response: “The same as the first plate?”",
          tell="“Draw the same number.”", tools=[CNT(6)]),
        N("In this problem we match doubles to additions.", "★★ A double is a number added to itself.",
          ["1. Read the card.", "2. Find the same number twice.", "3. Draw a line."], "Read each card aloud.",
          "Build each one with cubes.", "Matching Double 4 to 1 + 1. Response: “Double 4 has 4 and 4.”",
          tell="“Look for the same number twice.”"),
        N("In this problem we double 7 on ten frames.", "★★ 7 and 7 more: count on from 7 to 14.",
          ["1. Count the frame: 7.", "2. Draw 7 on the empty frame.", "3. Count on from 7: 14. Write 14."], "Frame: “Double 7 is 14.”",
          "Count on with a number track.", "Losing count past 10. Response: “Start at 7. Touch each one.”",
          tell="“Fill the top row first, then 2 more.”", tools=[TF10(14)]),
        N("In this problem we write the same number twice.", "★★ The same number in both boxes makes 8: 4 + 4 = 8 (a test format).",
          ["1. Share 8 counters into 2 rows the same.", "2. Each row has 4.", "3. Write 4 and 4."], "Frame: “4 + 4 = 8.”",
          "8 real counters: share them into 2 rows.", "Writing 5 + 3. Response: “Are 5 and 3 the same number?”",
          tell="“Both boxes have the same number.”", tools=[TF10(8)]),
        N("In this problem we double 10 with tens.", "★★★ 1 ten and the same again is 2 tens: 20.",
          ["1. Count the ten: 10.", "2. The same again: 10.", "3. Count in tens: 10, 20. Write 20."], "Frame: “Double 10 is 20.”",
          "Two ten frames full: count 10, 20.", "Writing 11. Response: “The same again is another ten.”",
          tell="“Count in tens.”", reveals="Doubles past 10 with tens. Skip if overloaded.", tools=[{"k": "bundles", "tens": 2, "ones": 0}]),
        N("In this problem Jo doubles some cookies.", "★★★ 10 now is double 5: 5 and 5 make 10.",
          ["1. Look at the 2 rings: they are the same.", "2. Count 1 ring: 5.", "3. Write 5."], "Frame: “Double 5 is 10.”",
          "Share 10 real counters into 2 rows the same.", "Writing 10 or 20. Response: “How many in 1 ring?”",
          tell="“Count 1 ring.”", reveals="Works back from a double. Skip if overloaded.", tools=[CNT(10, 5)]),
    ],
    "exit": [
        N("In this problem we double 3 stars.", "Copy the group and count all: 6.", ["Count the stars: 3.", "The same again: 3.", "Count all: 6."],
          "Read the sentence aloud.", "Allow counters; no prompting.", "Writing 4 (1 more). Note it for tomorrow.",
          reveals="6. Students who write 4 add 1 more, not the same again."),
        N("In this problem we draw double 4.", "Draw the same on the empty frame: 8.", ["Count the frame: 4.", "Draw 4.", "Count all: 8."],
          "Read the sentences aloud.", "Allow counters; no prompting.", "Writing 44 or 5. Note it for tomorrow.",
          reveals="8 and 8. Builds a double and links it to adding."),
    ],
})
wide3(L)
