"""Kindergarten · Make equal groups - sharing.
Sources: WRM Y1 Summer Block 1 (Multiplication and division) Step 9 teaching slides, worksheet (Jo and Max share 8
sweets, 5 children share 10 grapes, 20 bananas into 5 boxes, 30 counters shared 3 ways), TA pre-teach, true or false
and its Guide D teaching guide (Curriculum Hub). Kindergarten support-block lesson: share by giving 1 to each group at
a time until none are left, then check the groups are equal: “___ shared into ___ equal groups is ___ in each group.”
No ÷ symbol and no number sentences yet. Pictures are our own: things to share above empty plates. Year build yb35."""
from defs._yb35 import (vis, big, fr, choices, TF, w4, wshape, wcmp, wtrack, plates, share, share_h, rows_of, kids, cstack, arrow_pair,
                        mc, fin, N, guide, learn_guide, warm_guide, CNT, SHARE, EQG, wide3)
from defs._k_w11 import tower

EACH = lambda what="in each group": fr(f"{{B}} {what}")

W4, WARM = w4([
    dict(q=f'Count the cubes.{vis(tower(7, 0, s=32))}{big("{B}")}', a="7", slide="Count the cubes.", strand="Counting", when="fluency"),
    wshape("square", ("circle", "square", "tri"), "the square (in the middle)"),
    wcmp("greater", [15, 18], 18),
    wtrack("What comes after 69?", [67, 68, 69, None], 70, strand="Count to 100", when="last week"),
])

L = dict(
    id="K_Make_equal_groups_sharing", warm_h=30, check_h=48,
    tools=["counters", "equalgroups", "barmodel", "objects"],
    grade="Kindergarten",
    title="Make equal groups - sharing",
    ican="I can share things into equal groups.",
    ccss="",
    wrm="WRM Year 1 · Summer Block 1 · Step 9",
    student_intro="In this lesson we will share things into equal groups. We give 1 to each group at a time.",
    warm4=W4, warm=WARM, warm_domains=["Counting", "Shape", "Compare", "Count to 100"],
    prereq=[
        dict(q=f'Count the sweets.{vis(rows_of(8, 4, "sweet", s=26, gap=8))}{big("{B}")}', a="8", slide="Count the sweets."),
        dict(q=f'Are the groups equal?{vis(plates([3, 3], "counter", s=22, r=40))}{choices(["Yes", "No"])}', a="Yes", slide="Are the 2 groups equal?"),
        dict(q=f'Complete.{big("Double 4 is {B}")}', a="8", slide="Double 4 is ___"),
    ],
    intro=dict(
        vocab=[("share", "give 1 to each group at a time"), ("equal groups", "groups with the same number"), ("each", "every one of the groups")],
        svg=arrow_pair(rows_of(6, 6, "cookie", s=34, gap=6), plates([3, 3], "cookie", s=30)),
        rule="To share, give 1 to each group at a time. Stop when none are left. Check the groups are equal.",
        stem="___ shared into ___ equal groups is ___ in each group.",
    ),
    ido=[
        dict(prompt="Share 8 sweets between 2 plates. Draw them.", svg=share_h(8, 2, "sweet"),
             work=fr("Each plate has {B} sweets."), a="4"),
    ],
    wedo=[
        dict(prompt="Share 6 counters into 3 groups. Draw them.", svg=share_h(6, 3, "counter"),
             work=EACH(), a="2"),
        dict(prompt="Is it shared equally? Circle Yes or No.", svg=plates([3, 2, 3], "apple", s=30),
             work=choices(["Yes", "No"]), a="No. One plate has 2."),
        dict(prompt="5 children share 10 apples. How many does each child get?", svg=cstack(kids(5, s=48), rows_of(10, 10, "apple", s=34, gap=6)),
             work=fr("Each child gets {B} apples."), a="2"),
        dict(prompt="Share 12 cookies between 2 plates. Draw them.", svg=share_h(12, 2, "cookie"),
             work=fr("Each plate has {B} cookies."), a="6"),
    ],
    youdo=[
        dict(stars=1, prompt="Share 4 cookies between 2 plates.", svg=share_h(4, 2, "cookie"),
             work=EACH("on each plate"), a="2"),
        dict(stars=1, prompt="Share 6 stars between 2 plates.", svg=share_h(6, 2, "star"),
             work=EACH("on each plate"), a="3"),
        dict(stars=1, prompt="10 counters are shared into 2 groups. How many in each group?", svg=plates([5, 5], "counter", s=30),
             work=EACH(), a="5"),
        dict(stars=2, prompt="Is it shared equally? Circle Yes or No.", svg=plates([2, 2, 2], "ball", s=30),
             work=choices(["Yes", "No"]), a="Yes. Each plate has 2."),
        dict(stars=2, prompt="Share 9 bananas into 3 groups.", svg=share_h(9, 3, "banana"),
             work=EACH(), a="3"),
        dict(stars=2, prompt="Share 8 counters into 4 groups. How many in each group? Circle it.", svg=plates([0, 0, 0, 0], s=26),
             work=mc(["2", "4", "8"]), a="a) 2"),
        dict(stars=3, prompt="Share 20 bananas into 5 boxes. How many in each box?", svg=rows_of(20, 10, "banana", s=30, gap=6),
             work=fr("{B} in each box"), a="4"),
        dict(stars=3, prompt="Tiny shares 10 counters into 2 groups. Tiny says it is equal. Circle True or False.", svg=plates([6, 4], "counter", s=28),
             work=TF + fr("Equal is {B} in each group."), a="False. 6 and 4 are not equal. Equal is 5 in each group."),
    ],
    exit=[
        dict(wide=True, prompt="Share 8 counters into 2 groups. Draw them.", svg=share_h(8, 2, "counter"),
             work=fr("8 shared into 2 groups is {B} in each group."), a="4"),
        dict(wide=True, prompt="Share 10 counters into 5 groups.", svg=share_h(10, 5, "counter"),
             work=EACH(), a="2"),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 1 · Step 9 · Make equal groups - sharing"
L["guide_url"] = "https://drive.google.com/file/d/1kkVrYawDsjuUtLemInd0pOzy22qTyDow/view"
L["guide"] = guide(
    one="Sharing means dealing things one at a time into a set number of equal groups, then counting how many are in each: “___ shared into ___ equal groups is ___ in each group.”",
    dnm="deal ONE at a time to each group (“one for this plate, one for that plate”) until none are left, then check every group has the same number. Unequal groups are not a fair share.",
    model="Real plates or hoops and counters; the things to share drawn above empty plates; children in a row.",
    avoid="The ÷ symbol and number sentences (later). Grabbing handfuls instead of dealing one at a time.",
    strands=["counting (fluency)", "shapes (last term)", "compare numbers (last month)", "count to 100 (last week)"],
    checks=["Count a group: 8 sweets.", "Equal groups: 3 and 3 are equal.", "Double 4 is 8 (yesterday)."],
    gate="if a child cannot count a set to 10, count the things first, then share 4 cookies between 2 plates with real objects (TA pre-teach).",
    vocab=[("share", "give 1 to each group at a time"), ("equal groups", "groups with the same number"), ("each", "every one of the groups")],
    words=["“One for this plate, one for that plate.”", "“Keep going until none are left.”", "“Is it fair? Are the groups equal?”",
           "“How many in each group?”"],
    routine="Deal 1 at a time, cross off each one you share, count 1 group, check the others are the same. Choral, partner, on your own.",
    route=["8 sweets, 2 plates: deal 1 to each plate, cross off each sweet.", "None left: count 1 plate: 4.", "Check the other plate: 4. “8 shared into 2 equal groups is 4 in each group.”"],
    ido_watch=["<b>Grabs a handful</b>: “One at a time to each plate.”", "<b>Forgets which were shared</b>: “Cross off each sweet as you share it.”"],
    talk="Partner A deals the counters one at a time; partner B checks each group. Swap. Both say the stem.",
    wedo_watch=["<b>Says Yes to 3, 2, 3</b>: “Count each plate. Are they all the same?”", "<b>Writes 10</b> for the apples: “How many does ONE child get?”"],
    stuck="Give real counters and paper plates; deal them out, then draw what is on the plates.",
    indep="Check every student's first ★ problem within 2 minutes. Counters and paper plates on the tables. Read each problem aloud.",
    skip="Protect: deal 1 at a time, count 1 group, check equal, with 2 groups. Leave 20 bananas and Tiny's groups until sharing between 2 is secure.",
    exits=["8 into 2 groups: 4 in each. Shows: deals one to one and reads “in each”.", "10 into 5 groups: 2 in each. Shows: shares between 5 and checks equal."],
    show="Show 6 counters on 2 plates: 4 and 2. “Is it shared equally? How do you know?” (No: 4 and 2 are not the same. Fair is 3 and 3.)",
    stems="“___ shared into ___ equal groups is ___ in each group.” “Each child gets ___.” “It is equal because every group has ___.”",
    support="Counters, paper plates or hoops, toy fruit, mini whiteboards.",
)
L["warm_guide"] = warm_guide(["counting", "shapes", "compare numbers", "count to 100"],
                             "Touch each cube once; trace each shape; find both numbers on a number track; count on along a hundred square from 67.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will share things into equal groups.",
    point="Sharing makes equal groups: we give 1 to each group at a time, so every group gets the same. 6 cookies shared onto 2 plates is 3 on each plate.",
    ell="Pre-teach share, equal groups, each. Act it out: give 1 cookie to each of 2 children, again and again. Chorus: “one for you, one for you”.",
    student="“___ shared into ___ equal groups is ___ in each group.” Rehearse: choral, partner, on your own.",
    tier2="Concrete first: real plates and counters, then draw the counters, then say the stem.",
    watch="Students who make unequal groups. Response: “Count each plate. Is it fair?”")

fin(L, {
    "prereq": [
        N("In this problem we count the sweets.", "Count each sweet once: 8.", ["Touch each sweet.", "Say the last number: 8.", "Write 8."],
          "Frame: “There are 8 sweets.”", "Put a counter on each sweet.", "Counting a sweet twice. Response: “Touch each one once.”", tools=[CNT(8, 4)]),
        N("In this problem we check if the groups are equal.", "3 and 3 are the same, so the groups are equal.",
          ["Count each plate: 3 and 3.", "The same: equal.", "Circle Yes."], "Forced choice: “equal or not equal?”",
          "Pair the counters one to one.", "Circling No. Response: “Count each plate.”", tools=[EQG(2, 3)]),
        N("In this problem we find double 4.", "Double 4 is 4 and 4 more: 8.", ["Show 4 fingers.", "The same again: 4.", "Count all: 8."],
          "Frame: “Double 4 is 8.”", "Two ten frames with 4 each.", "Writing 5. Response: “The same again, not 1 more.”",
          tools=[{"k": "fingers", "n": 8}], stuck="Gate: if counting to 10 is not secure, count and share 4 real cookies first."),
    ],
    "ido": [
        N("In this problem we share 8 sweets between 2 plates.", "We give 1 to each plate at a time, so both plates get the same: 4 and 4.",
          ["Give 1 sweet to each plate. Cross off 2 sweets.", "Again and again until none are left.", "Count 1 plate: 4.", "Check the other plate: 4."],
          "Chorus: “one for this plate, one for that plate”.", "Real plates and 8 counters; deal them out first.",
          "Putting 5 on one plate. Response: “Is it fair? One at a time.”",
          say="“One for this plate, one for that plate. Keep going until none are left.”", student="“8 shared into 2 equal groups is 4 in each group.”",
          tools=[SHARE(8, 2, "sweets")]),
    ],
    "wedo": [
        N("In this problem we share 6 counters into 3 groups.", "1 to each group at a time: each group gets 2.",
          ["Give 1 to each group: 3 crossed off.", "Again: 6 crossed off.", "Count 1 group: 2."], "Partners: A deals, B checks. Frame: “2 in each group.”",
          "Real counters and 3 plates.", "Writing 3 (the groups). Response: “How many IN each group?”", tools=[SHARE(6, 3)]),
        N("In this problem we check if it is shared equally.", "3, 2 and 3 are not all the same, so it is not equal.",
          ["Count each plate: 3, 2, 3.", "One plate has 2.", "Circle No."], "Frame: “It is not equal. One plate has 2.”",
          "Line the apples up in rows to compare.", "Circling Yes. Response: “Count every plate.”", tools=[CNT(8)]),
        N("In this problem 5 children share 10 apples.", "1 apple to each child at a time: each child gets 2.",
          ["Give 1 apple to each child: 5 crossed off.", "Again: 10 crossed off.", "Each child has 2."], "Frame: “Each child gets 2 apples.”",
          "5 students act it out with 10 counters.", "Writing 10. Response: “How many does ONE child get?”", tools=[SHARE(10, 5, "apples")]),
        N("In this problem we share 12 cookies between 2 plates.", "Deal 1 to each plate until none are left: 6 on each plate.",
          ["Deal 1 to each plate, cross them off.", "Keep going until none are left.", "Count 1 plate: 6."], "Frame: “Each plate has 6 cookies.”",
          "12 real counters on 2 plates.", "Losing track. Response: “Cross off each cookie as you share it.”", tools=[SHARE(12, 2, "cookies")]),
    ],
    "youdo": [
        N("In this problem we share 4 cookies.", "1 to each plate at a time: 2 on each plate.",
          ["1. Give 1 cookie to each plate.", "2. Again until none are left.", "3. Count 1 plate: 2."], "Frame: “2 on each plate.”",
          "Real counters and 2 plates.", "Writing 4. Response: “How many on ONE plate?”", tell="“One at a time to each plate.”", tools=[SHARE(4, 2)]),
        N("In this problem we share 6 stars.", "1 to each plate at a time: 3 on each plate.",
          ["1. Give 1 star to each plate.", "2. Cross off each star you share.", "3. Count 1 plate: 3."], "Frame: “3 on each plate.”",
          "Real counters and 2 plates.", "4 and 2. Response: “Is it fair?”", tell="“Cross off each star.”", tools=[SHARE(6, 2)]),
        N("In this problem 10 counters are already shared.", "Each group has 5: 10 shared into 2 equal groups is 5 in each group.",
          ["1. Count 1 group: 5.", "2. Check the other: 5.", "3. Write 5."], "Frame: “5 in each group.”",
          "Touch and count each group.", "Writing 10. Response: “How many in ONE group?”", tell="“Count 1 group.”", tools=[EQG(2, 5)]),
        N("In this problem we check if it is shared equally.", "★★ 2, 2 and 2: all the same, so it is equal.",
          ["1. Count each plate.", "2. All 2? Yes.", "3. Circle Yes."], "Frame: “It is equal. Each plate has 2.”",
          "Line the balls up.", "Circling No (3 plates). Response: “Count each plate.”", tell="“Count every plate.”", tools=[EQG(3, 2)]),
        N("In this problem we share 9 bananas into 3 groups.", "★★ 1 to each group at a time: 3 in each group.",
          ["1. Give 1 banana to each group.", "2. Again until none are left.", "3. Count 1 group: 3."], "Frame: “3 in each group.”",
          "9 counters and 3 plates.", "Writing 9. Response: “How many in ONE group?”", tell="“3 groups: deal to all 3.”", tools=[SHARE(9, 3)]),
        N("In this problem we circle how many are in each group.", "★★ 8 shared into 4 groups is 2 in each group (a test format: circle 1 answer).",
          ["1. Draw 1 dot on each plate, then again.", "2. Stop at 8 dots.", "3. Each plate has 2: circle a) 2."], "Read the choices aloud.",
          "8 real counters onto 4 plates.", "Circling 4 (the plates). Response: “How many on ONE plate?”", tell="“Draw dots to share.”", tools=[SHARE(8, 4)]),
        N("In this problem we share 20 bananas into 5 boxes.", "★★★ 1 to each box at a time: 4 in each box.",
          ["1. Draw 5 boxes.", "2. Give 1 banana to each box, again and again.", "3. Count 1 box: 4."], "Frame: “4 in each box.”",
          "20 counters, 5 plates.", "Writing 5 (the boxes). Response: “How many IN each box?”", tell="“Cross off each banana.”",
          reveals="Shares a bigger number into 5. Skip if overloaded.", tools=[SHARE(20, 5, "bananas")]),
        N("In this problem Tiny shares 10 counters.", "★★★ 6 and 4 are not equal. Fair is 5 and 5.",
          ["1. Count each group: 6 and 4.", "2. Not the same: circle False.", "3. Share 10 fairly: 5 in each."], "Frame: “It is not equal. Equal is 5.”",
          "Move 1 counter from 6 to 4.", "Circling True (2 groups). Response: “Same number in each?”", tell="“Equal means the same in each group.”",
          reveals="Checks equal groups. Skip if overloaded.", tools=[SHARE(10, 2)]),
    ],
    "exit": [
        N("In this problem we share 8 counters into 2 groups.", "Deal one to one: 4 in each group.", ["Deal 1 to each plate.", "None left: count 1 plate."],
          "Read the sentence aloud.", "Allow counters; no prompting.", "Writing 8 or 2. Note it for tomorrow.", reveals="4. Deals one to one and reads “in each”."),
        N("In this problem we share 10 counters into 5 groups.", "1 to each of 5 plates, twice: 2 in each.", ["Deal 1 to each plate.", "Again.", "Count 1 plate."],
          "Read the problem aloud.", "Allow counters; no prompting.", "Writing 5. Note it for tomorrow.", reveals="2. Shares between 5 and checks equal."),
    ],
})
wide3(L)
