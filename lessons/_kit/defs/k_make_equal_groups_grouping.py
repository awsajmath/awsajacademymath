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
from defs._k_w09 import tfn, trk
from defs._yb57 import ring_rows, ring_grid

GROUPS = lambda: fr("{B} groups")
GOF = lambda k: fr("{B} groups of %d" % k)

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
        dict(q=f'Count in 2s.{big("2, 4, 6,")}{big("{B}")}', a="8",
             slide="Count in 2s: 2, 4, 6, ___"),
        dict(q=f'How many in each group?{vis(ringed([3, 3, 3], "apple", s=34))}{big("{B}")}', a="3",
             slide="How many apples in each group?"),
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
        dict(prompt="8 balls. Circle groups of 2.", svg=ring_grid(8, 2, 2, "ball", s=60, sep=40),
             work=GOF(2), a="4",
             notes="8 altogether. Ring 2, then 2 more, until none are left. Count the rings: 4 groups of 2."),
    ],
    wedo=[
        dict(prompt="6 children. Circle groups of 3.", svg=rows_of(6, 3, "child", s=66, gap=20, write=True), work=GOF(3), a="2"),
        dict(prompt="Circle groups of 4.", svg=rows_of(8, 4, "apple", s=58, gap=16, write=True), work=GOF(4), a="2"),
        dict(prompt="12 counters. Tiny says: “6 groups of 2.” Circle True or False.", svg=ring_grid(12, 2, 3, s=44, sep=30), work=TF,
             a="True. Count the rings: 6 groups of 2."),
        dict(prompt="Circle groups of 5.", svg=rows_of(20, 5, "counter", s=44, gap=12, write=True), work=GOF(5), a="4"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle groups of 2.", svg=rows_of(6, 4, "cookie", s=60, gap=18, write=True), work=GOF(2), a="3"),
        dict(stars=1, prompt="Count the groups.", svg=ring_rows([3, 3, 3], "apple", s=52, vgap=18),
             work=GOF(3), a="3"),
        dict(stars=1, prompt="Circle groups of 5.", svg=rows_of(10, 5, "star", s=56, gap=14, write=True), work=GOF(5), a="2"),
        dict(stars=2, prompt="Are the groups equal? Circle Yes or No.", svg=ring_rows([3, 2, 3], "ball", s=52, vgap=18), work=choices(["Yes", "No"]),
             a="No. One group has 2."),
        dict(stars=2, prompt="Circle groups of 3.", svg=rows_of(12, 6, "sweet", s=50, gap=12, write=True), work=GOF(3), a="4"),
        dict(stars=2, prompt="10 counters. Make groups of 2. How many groups? Circle it.", svg=rows_of(10, 4, "counter", s=52, gap=16, write=True),
             work=mc(["2", "5", "10"]), a="b) 5"),
        dict(stars=3, prompt="Circle groups of 10.", svg=ring_rows([10, 10], "counter", s=40, ring=False, write=True),
             work=GOF(10), a="2"),
        dict(stars=3, prompt="8 counters. Tiny says: “4 groups of 2.” Circle True or False.", svg=rows_of(8, 4, "counter", s=54, gap=16, write=True),
             work=TF, a="True. Circle groups of 2: 4 groups."),
    ],
    exit=[
        dict(wide=True, prompt="15 counters. Circle groups of 5.", svg=rows_of(15, 5, "counter", s=50, gap=14, write=True),
             work=GOF(5), a="3"),
        dict(wide=True, prompt="30 counters. Circle groups of 10.", svg=ring_rows([10, 10, 10], "counter", s=40, ring=False, write=True),
             work=GOF(10), a="3"),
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
    checks=["Count in 2s: 2, 4, 6, 8.", "Equal groups: 3 in each group.", "Count a set: 8 stars."],
    gate="if a child cannot tell equal from not equal, stay with sets already in groups: “Are the groups equal? How do you know?” Then group 20 real counters (instructional assistant pre-teach).",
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
    exits=["15 in groups of 5: 3 groups. Shows: rings equal groups and counts the groups.", "30 in groups of 10: 3 groups. Shows: groups a bigger total."],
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
        N("In this problem we count how many in each group.", "Each group has 3: the groups are equal, so we can say “groups of 3”.",
          ["Count each group: 3, 3, 3.", "All the same: equal.", "Write 3."], "Frame: “There are 3 in each group.”",
          "Put a counter on each apple, then compare the rows.", "Writing 9. Response: “Count 1 group.”", tools=[EQG(3, 3)],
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
    ],
    "wedo": [
        N("In this problem 6 children make groups of 3.", "3 in a group, then 3 more: 2 groups, because 3 and 3 make 6.",
          ["Count all: 6.", "Ring 3 children.", "Ring 3 more.", "Count the groups: 2."],
          "Act it out: 6 students stand in groups of 3. Frame: “There are 2 groups of 3.”", "Students stand in hoops on the floor.",
          "Writing 3. Response: “3 is in each group. How many groups?”", tools=[EQG(2, 3, "children")]),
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
        N("In this problem we circle groups of 2.", "6 cookies in groups of 2 make 3 groups.", ["Ring 2 cookies.", "Ring the next 2.", "Count the rings: 3."],
          "Frame: “There are 3 groups.”", "6 real counters; push 2 together at a time.", "Writing 6. Response: “How many groups?”",
          tell="“Count the rings, not the cookies.”", tools=[EQG(3, 2, "cookies")]),
        N("In this problem we count the groups.", "The rings are drawn: 3 groups, each with 3.", ["Touch each ring.", "Count: 1, 2, 3.", "Write 3."],
          "Frame: “There are 3 equal groups of 3.”", "Put a finger on each ring.", "Writing 9. Response: “9 is altogether. How many rings?”",
          tell="“Count the rings.”", tools=[EQG(3, 3, "apples")]),
        N("In this problem we circle groups of 5.", "10 stars in groups of 5 make 2 groups.", ["Count 5 stars. Ring them.", "Ring the next 5.", "Count the rings: 2."],
          "Show 5 fingers: “a group of 5”.", "Cover 5 with a hand first.", "Ringing 4 or 6. Response: “Count to 5 in each ring.”",
          tell="“Each group has 5.”", tools=[EQG(2, 5, "stars")]),
        N("In this problem we check if the groups are equal.", "★★ 3, 2 and 3 are not all the same, so the groups are not equal.",
          ["Count each group: 3, 2, 3.", "One group has 2.", "Circle No."], "Frame: “It is not equal. One group has 2.”",
          "Line the balls up in rows to compare.", "Circling Yes. Response: “Count every group.”", tell="“Count every group.”", tools=[CNT(8)]),
        N("In this problem we circle groups of 3.", "★★ 12 candies in groups of 3 make 4 groups: 3, 6, 9, 12.",
          ["Ring 3 candies.", "Ring the next 3, again and again.", "Count the rings: 4."], "Frame: “There are 4 groups.”",
          "12 counters; push 3 together at a time.", "Ringing 2 in the last group. Response: “Every group has 3.”",
          tell="“Do the top row, then the bottom row.”", tools=[EQG(4, 3, "sweets")]),
        N("In this problem we circle how many groups.", "★★ 10 counters in groups of 2 make 5 groups (an assessment format: circle 1 answer).",
          ["Ring groups of 2 on the picture.", "Count the rings: 5.", "Circle b) 5."], "Read the 3 choices aloud.",
          "10 real counters; make pairs.", "Circling 10. Response: “10 is altogether. How many groups?”",
          tell="“Ring the groups first. Then circle the answer.”", tools=[EQG(5, 2)]),
        N("In this problem we circle groups of 10.", "★★★ 20 counters in groups of 10 make 2 groups: each row is 10.",
          ["Count 10 in the top row. Ring it.", "Ring the bottom row.", "Count the rings: 2."], "Frame: “There are 2 groups of 10.”",
          "2 ten frames to fill.", "Writing 20. Response: “How many groups of 10?”", tell="“Count to 10 in each row.”",
          reveals="Groups a bigger total. Skip if overloaded.", tools=[{"k": "tenframe", "count": 20}]),
        N("In this problem we check Tiny's idea.", "★★★ 8 counters in groups of 2 make 4 groups, so Tiny is right.",
          ["Ring groups of 2.", "Count the rings: 4.", "Circle True."], "Frame: “It is true. 8 makes 4 groups of 2.”",
          "8 real counters in pairs.", "Circling False without grouping. Response: “Ring the groups, then check.”",
          tell="“Ring the groups first.”", reveals="Checks a claim by grouping. Skip if overloaded.", tools=[EQG(4, 2)]),
    ],
    "exit": [
        N("In this problem we circle groups of 5.", "15 in groups of 5 uses up every counter in 3 rings (5, 10, 15), so there are 3 groups.", ["Ring groups of 5.", "Count the rings."],
          "Read the sentence aloud.", "Allow counters; no prompting.", "Writing 15 or 5. Note it for tomorrow.", reveals="3. Rings equal groups and counts the groups."),
        N("In this problem we circle groups of 10.", "30 in groups of 10: 3 groups.", ["Ring each row of 10.", "Count the rings."],
          "Read the problem aloud.", "Allow counters; no prompting.", "Writing 30. Note it for tomorrow.", reveals="3. Groups a bigger total."),
    ],
})
wide3(L)

from lessons import _gd
# ---------- 26 Nov (Tim 1, 2, 3, 9): Visual / concrete support card on every problem, warm-up guides, pre-loaded tools ----------
def S(concrete, visual, say, tools, ideas=None, ptools=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    if ptools: d["_ptools"] = ptools
    return d


def add_support(L, cards):
    """these notes are plain _gd strings: the card is appended; _ptools adds a Tools row first if the note has none."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            c = dict(c); g = p.get("guide", "")
            pt = c.pop("_ptools", None)
            if pt and not g.startswith('<div class="gtools"'):
                g = _gd(tools=pt) + g
            p["guide"] = g + _gd(support=c)


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)



def HOOP(n, k, thing="counters"):
    return [f"Count out {n} {thing}.", f"Put {k} in a hoop (or on a plate). Put {k} in the next hoop.", "Keep going until none are left.",
            f"Count the hoops: {n // k}."]


def RING(n, k):
    return [f"Draw {n} dots.", f"Draw a ring round {k} dots, then the next {k}.", f"Count the rings: {n // k}."]


add_support(L, {
    "prereq": [
        S(["Make pairs of cubes: 2, then 2 more.", "Count each pair: 2, 4, 6.", "Add one more pair: 8."], ["Draw 4 pairs of dots.", "Write 2, 4, 6, 8 under the pairs."],
          "“Counting in 2s adds 2 each time.”", [{"k": "numberline", "from": 0, "to": 10, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"]]}]),
        S(["Put 3 counters on each of 3 plates.", "Line the plates' counters up in rows.", "All rows the same: equal."], ["Draw 3 rings with 3 dots each.", "Write 3 under each ring.", "All 3: equal."],
          "“Equal groups have the same number.”", [EQG(3, 3)]),
        S(["Put a counter on each star.", "Count the counters: 8."], ["Draw 8 stars in 2 rows.", "Number them 1 to 8."], "“The last number tells how many.”", [CNT(8, 4)]),
    ],
    "ido": [
        S(HOOP(8, 2, "balls"), RING(8, 2), "“We count the groups, not the balls: 4 groups of 2.”", [EQG(4, 2, "balls")]),
    ],
    "wedo": [
        S(["6 children stand up.", "Make groups of 3 in 2 hoops on the floor.", "Count the hoops: 2."], RING(6, 3), "“There are 2 groups of 3.”", [EQG(2, 3, "children")]),
        S(HOOP(8, 4, "apples"), RING(8, 4), "“4 in each group. 2 groups.”", [EQG(2, 4, "apples")]),
        S(HOOP(12, 2), RING(12, 2), "“6 rings of 2: Tiny is right.”", [EQG(6, 2)]),
        S(HOOP(20, 5), RING(20, 5), "“Count in 5s to check: 5, 10, 15, 20. 4 groups.”", [EQG(4, 5)]),
    ],
    "youdo": [
        S(HOOP(6, 2, "cookies"), RING(6, 2), "“Count the rings, not the cookies.”", [EQG(3, 2, "cookies")]),
        S(["Put 3 apples (or counters) on each of 3 plates.", "Touch each plate and count: 1, 2, 3."], ["Draw 3 rings with 3 dots.", "Count the rings: 3."],
          "“3 groups, each with 3.”", [EQG(3, 3, "apples")]),
        S(HOOP(10, 5, "stars"), RING(10, 5), "“5 in each group: 2 groups.”", [EQG(2, 5, "stars")]),
        S(["Put 3, 2 and 3 counters on 3 plates.", "Line them up in rows.", "One row is short: not equal."], ["Draw the 3 groups.", "Write 3, 2, 3 under them.", "Not all the same: No."],
          "“Equal means every group has the same number.”", [{"k": "counters", "n": 8, "rows": 3}]),
        S(HOOP(12, 3, "sweets"), RING(12, 3), "“Count in 3s to check: 3, 6, 9, 12. 4 groups.”", [EQG(4, 3, "sweets")]),
        S(HOOP(10, 2), RING(10, 2), "“10 in groups of 2 make 5 groups.”", [EQG(5, 2)]),
        S(["Fill 2 ten frames with counters.", "Each full frame is a group of 10.", "Count the frames: 2."], ["Draw 2 rows of 10 dots.", "Ring each row.", "Count the rings: 2."],
          "“Each row is 10: 2 groups of 10.”", [{"k": "tenframe", "count": 10, "frames": 2, "count2": 10}, EQG(2, 10)]),
        S(HOOP(8, 2), RING(8, 2), "“4 rings of 2: Tiny is right.”", [EQG(4, 2)]),
    ],
    "exit": [
        S(HOOP(15, 5) + ["(Reteach after the exit ticket.)"], RING(15, 5), "“15 in groups of 5: 3 groups.”", [EQG(3, 5)], ptools=[EQG(3, 5)]),
        S(["Fill 3 ten frames with counters.", "Each full frame is a group of 10: 3 groups.", "(Reteach after the exit ticket.)"], ["Draw 3 rows of 10 dots.", "Ring each row: 3 rings."],
          "“30 in groups of 10: 3 groups.”", [EQG(3, 10)], ptools=[EQG(3, 10)]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we count counters.", ["Touch each counter once.", "Say one number for each.", "Write 9."], "The top row is 5, then count on: 6, 7, 8, 9.",
       "Frame: “There are ___ counters.”", "Count the full row as 5.", "Counting a counter twice. Response: “Touch each one once.”", [{"k": "tenframe", "count": 9, "frames": 1}],
       S(["Put 9 counters on a ten frame.", "Touch the full row: 5. Count on: 6, 7, 8, 9."], ["Draw a ten frame with 9 dots.", "1 box is empty: 9."], "“9 is 1 less than 10.”",
         [{"k": "tenframe", "count": 9, "frames": 1}])),
    WG("In this box we find the circle.", ["Look at the 3 shapes.", "Find the round shape with no corners.", "Circle it."], "A circle is round: it has no straight sides and no corners.",
       "Frame: “It is a circle.”", "Trace each shape with a finger.", "Circling the square. Response: “Does it have corners?”",
       [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["vertices"]}],
       S(["Hold a square, a triangle and a circle tile.", "Feel for corners.", "Hold up the one with no corners."], ["Draw the 3 shapes.", "Dot each corner.", "No dots: the circle."],
         "“A circle has no corners.”", [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["vertices"]}])),
    WG("In this box we find the smaller number.", ["Read 14 and 11.", "Count on: 11 comes first.", "Circle 11."], "The smaller number comes first when we count, so it is less.",
       "Frame: “11 is smaller than 14.”", "Find both on a number track.", "Circling 14. Response: “Which comes first when we count?”", [{"k": "compare", "a": 14, "b": 11}],
       S(["Build 14 and 11 with a ten stick and ones.", "Compare the ones: 4 and 1.", "11 has fewer: smaller."], ["Draw a number track 10 to 15.", "Ring 11 and 14.", "11 comes first."],
         "“11 is less than 14.”", [{"k": "numbertrack", "from": 10, "to": 15}, {"k": "compare", "a": 14, "b": 11}])),
    WG("In this box we find the number after 89.", ["Read 87, 88, 89.", "Say the next number: 90.", "Write 90."], "After 89 the ones go back to 0 and we get a new ten: 90.",
       "Frame: “After 89 comes ___.”", "Point along the hundred square.", "Writing 810. Response: “8 tens and 9, then 9 tens.”",
       [{"k": "hundred", "window": [81, 90], "hide": [90]}],
       S(["Show 8 bundles of 10 and 9 straws: 89.", "Add 1 straw: 10 loose straws make a bundle.", "9 bundles: 90."], ["Draw a hundred square row 81 to 90.", "Point to 89, then the next box: 90."],
         "“89 and 1 more is 90.”", [{"k": "bundles", "tens": 8, "ones": 9}, {"k": "hundred", "window": [81, 90], "hide": [90]}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Grouping into equal groups is division (3.OA.A.2)."

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Grouping: the total is known, the number of groups is the "?". Equal groups (hoops) first, then the same counters
# laid in rows of the group size (one row = one group), then the skip count (jumps of the group size). Warm-ups: own skill.
from lessons import set_best, set_support_tools  # noqa: E402
GQ = lambda g, e, item="counters": {"k": "equalgroups", "groups": "?", "each": e, "total": g * e, "answer": g, "item": item}
EG = lambda g, e, item="counters": {"k": "equalgroups", "groups": g, "each": e, "total": g * e, "item": item}
CR = lambda g, e: {"k": "counters", "n": g * e, "rows": e}
SG = lambda g, e, item="counters": {"k": "sharemat", "mode": "group", "total": g * e, "each": e, "item": item, "plate": "hoop", "answer": g}
NJ = lambda g, e: {"k": "numberline", "from": 0, "to": g * e, "step": e, "jumps": [[i * e, (i + 1) * e, f"+{e}"] for i in range(g)]}
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 9, "frames": 1}, {"k": "fingers", "n": 9}, {"k": "rekenrek", "beads": 20, "show": 9}],
        [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "compare", "a": 14, "b": 11}, {"k": "bundles", "tens": 1, "ones": 4}, {"k": "numbertrack", "from": 10, "to": 15, "marker": 11}],
        [{"k": "hundred", "window": [81, 90], "hide": [90]}, {"k": "bundles", "tens": 8, "ones": 9}, {"k": "numbertrack", "from": 85, "to": 92, "hide": [90], "marker": 89}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 10, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"]], "marks": [{"at": 8, "show": "?", "answer": 8}]}, {"k": "cube", "towers": [2, 2, 2, 2]}, {"k": "numbertrack", "from": 1, "to": 10, "hide": [8]}],
        [EG(3, 3), CR(3, 3), {"k": "dotcards", "n": 3, "layout": "dice"}],
        [{"k": "countmat", "n": 8, "kind": "star", "layout": "array"}, {"k": "counters", "n": 8, "rows": 4}, {"k": "tenframe", "count": 8}],
    ],
    "ido": [[GQ(4, 2, "balls"), SG(4, 2, "balls"), NJ(4, 2)]],
    "wedo": [
        [GQ(2, 3, "children"), SG(2, 3, "children"), NJ(2, 3)],
        [GQ(2, 4, "apples"), SG(2, 4, "apples"), NJ(2, 4)],
        [EG(6, 2), SG(6, 2), NJ(6, 2)],
        [GQ(4, 5), {"k": "tenframe", "count": 10, "count2": 10, "frames": 2}, NJ(4, 5)],
    ],
    "youdo": [
        [GQ(3, 2, "cookies"), SG(3, 2, "cookies"), NJ(3, 2)],
        [EG(3, 3, "apples"), CR(3, 3), NJ(3, 3)],
        [GQ(2, 5, "stars"), {"k": "tenframe", "count": 5, "count2": 5}, NJ(2, 5)],
        [{"k": "counters", "n": 8, "rows": 3}, {"k": "matchline", "a": 3, "b": 2, "kind_a": "counter", "kind_b": "counter", "spread": "even"}, {"k": "cube", "towers": [3, 2, 3]}],
        [GQ(4, 3, "sweets"), SG(4, 3, "sweets"), NJ(4, 3)],
        [GQ(5, 2), SG(5, 2), NJ(5, 2)],
        [{"k": "tenframe", "count": 10, "count2": 10, "frames": 2}, {"k": "rod", "n": 2}, GQ(2, 10)],
        [EG(4, 2), CR(4, 2), NJ(4, 2)],
    ],
    "exit": [
        [GQ(3, 5), SG(3, 5), NJ(3, 5)],
        [GQ(3, 10), {"k": "tenframe", "count": 30, "frames": 3}, {"k": "bundles", "tens": 3, "ones": 0}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 9, "frames": 1}, {"k": "dotcards", "n": 9, "layout": "frame"}),
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["vertices"]}),
        ({"k": "bundles", "tens": 1, "ones": 4}, {"k": "numbertrack", "from": 10, "to": 15, "marker": 11}),
        ({"k": "bundles", "tens": 8, "ones": 9}, {"k": "hundred", "window": [81, 90], "hide": [90]}),
    ],
    "prereq": [({"k": "cube", "towers": [2, 2, 2, 2]}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"]]}),
               (EG(3, 3), CR(3, 3)),
               ({"k": "counters", "n": 8, "rows": 4}, {"k": "countmat", "n": 8, "kind": "star", "layout": "array"})],
    "ido": [(SG(4, 2, "balls"), GQ(4, 2, "balls"))],
    "wedo": [(SG(2, 3, "children"), GQ(2, 3, "children")), (SG(2, 4, "apples"), GQ(2, 4, "apples")), (SG(6, 2), EG(6, 2)), (SG(4, 5), GQ(4, 5))],
    "youdo": [(SG(3, 2, "cookies"), GQ(3, 2, "cookies")), (EG(3, 3, "apples"), CR(3, 3)), (SG(2, 5, "stars"), GQ(2, 5, "stars")),
              ({"k": "counters", "n": 8, "rows": 3}, {"k": "cube", "towers": [3, 2, 3]}),
              (SG(4, 3, "sweets"), GQ(4, 3, "sweets")), (SG(5, 2), GQ(5, 2)),
              ({"k": "tenframe", "count": 10, "count2": 10, "frames": 2}, CR(2, 10)), (SG(4, 2), EG(4, 2))],
    "exit": [(SG(3, 5), GQ(3, 5)), ({"k": "tenframe", "count": 30, "frames": 3}, CR(3, 10))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 9, 'frames': 1}),
        dict(mode='point', prompt='Point to the circle.', at='right', correct_when='Points to the circle (on the right)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle'], 'show': ['vertices']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[14, 11], answer=11, correct_when='Points to or taps 11: 11', tool={'k': 'compare', 'a': 14, 'b': 11}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[89, 90, 91], answer=90, correct_when='Points to or taps 90: 90', tool={'k': 'hundred', 'window': [81, 90], 'hide': [90]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 8, 10], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2']], 'marks': [{'at': 8, 'show': '?', 'answer': 8}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'equalgroups', 'groups': 3, 'each': 3, 'total': 9, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many stars with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'countmat', 'n': 8, 'kind': 'star', 'layout': 'array'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': '?', 'each': 2, 'total': 8, 'answer': 4, 'item': 'balls'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'equalgroups', 'groups': '?', 'each': 3, 'total': 6, 'answer': 2, 'item': 'children'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'equalgroups', 'groups': '?', 'each': 4, 'total': 8, 'answer': 2, 'item': 'apples'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True. Count the rings: 6 groups of 2.', tool={'k': 'equalgroups', 'groups': 6, 'each': 2, 'total': 12, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': '?', 'each': 5, 'total': 20, 'answer': 4, 'item': 'counters'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'equalgroups', 'groups': '?', 'each': 2, 'total': 6, 'answer': 3, 'item': 'cookies'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'equalgroups', 'groups': 3, 'each': 3, 'total': 9, 'item': 'apples'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'equalgroups', 'groups': '?', 'each': 5, 'total': 10, 'answer': 2, 'item': 'stars'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. One group has 2.', tool={'k': 'counters', 'n': 8, 'rows': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': '?', 'each': 3, 'total': 12, 'answer': 4, 'item': 'sweets'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many groups with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): b) 5', tool={'k': 'equalgroups', 'groups': '?', 'each': 2, 'total': 10, 'answer': 5, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'tenframe', 'count': 10, 'count2': 10, 'frames': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True. Circle groups of 2: 4 groups.', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': 8, 'item': 'counters'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'equalgroups', 'groups': '?', 'each': 5, 'total': 15, 'answer': 3, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'equalgroups', 'groups': '?', 'each': 10, 'total': 30, 'answer': 3, 'item': 'counters'}),
    ],
})
