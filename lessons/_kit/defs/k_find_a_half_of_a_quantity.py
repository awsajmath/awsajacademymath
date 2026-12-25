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
        dict(prompt="Share 8 candies into 2 equal groups. Find half.", svg=share_h(8, 2, "sweet"),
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
        dict(stars=3, prompt="Tariq says half of 8 is 2. Circle True or False.", svg=rows_of(8, 4, "counter", s=36),
             work=TF + HALF(8), a="False. Half of 8 is 4."),
        dict(stars=3, prompt="Find the missing number.", svg=rows_of(6, 6, "star", s=36),
             work=fr("6 is half of {B}."), a="12. Double 6 is 12."),
    ],
    exit=[
        dict(wide=True, prompt="Find half of 20 counters.", svg=rows_of(20, 10, "counter", s=30),
             work=HALF(20), a="Half of 20 is 10."),
        dict(wide=True, prompt="Find the missing number.", svg="",
             work=fr("4 is half of {B}."), a="8"),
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
    gate="if sharing into 2 equal groups is not secure, share 4 and 6 real cookies onto 2 plates first (instructional assistant pre-teach).",
    vocab=[("half", "1 of 2 equal groups"), ("equal groups", "groups with the same number"), ("whole", "all of them")],
    words=["“Share it into 2 equal groups.”", "“Are the 2 groups equal?”", "“1 group is half.”", "“Half of ___ is ___.”"],
    routine="Share into 2 (one at a time), check equal, count 1 group, say the stem. Choral, partner, on your own.",
    route=["8 candies: deal 1 to each plate until none are left.", "Check: 4 and 4, equal.", "Count 1 plate: half of 8 is 4."],
    ido_watch=["<b>Counts all 8</b>: “Half is only 1 of the 2 groups.”", "<b>Groups not equal</b>: “Share one at a time.”"],
    talk="Partner A shares counters onto 2 plates; partner B checks they are equal and says “Half of ___ is ___.” Swap.",
    wedo_watch=["<b>Colors 3 of 4</b>: “Are the colored and the white the same number?”", "<b>Writes 7 for “7 is half of ___”</b>: “7 is ONE group. Double it.”"],
    stuck="Share real counters onto 2 plates; then count 1 plate.",
    indep="Check every student's first ★ problem within 2 minutes. Counters and 2 plates on the tables. Read each problem aloud.",
    skip="Protect: share into 2 equal groups and count 1 group, to 10. Leave “___ is half of ___” and Tariq until this is secure.",
    exits=["Half of 20 is 10. Shows: sees 2 equal rows, counts 1 row.", "4 is half of 8. Shows: doubles the half to find the whole."],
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
        N("In this problem we find half of 8 candies.", "We share 8 into 2 equal groups: 4 and 4. 1 group is half, so half of 8 is 4.",
          ["Deal 1 candy to each plate.", "Keep going until none are left.", "Check: 4 and 4, equal.", "Count 1 plate: 4."],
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
          ["Deal 1 to each plate.", "Again.", "Count 1 plate: 2."], "Frame: “Half of 4 is 2.”",
          "Real counters and 2 plates.", "Writing 4. Response: “Count 1 plate.”", tell="“Share one at a time.”", tools=[SHARE(4, 2)]),
        N("In this problem we color half of 6.", "3 colored and 3 white: equal groups.",
          ["Color 1, leave 1, again and again.", "Check: 3 and 3.", "Write 3."], "Frame: “Half of 6 is 3.”",
          "Counters on the circles.", "Coloring 4. Response: “Same number colored and white?”", tell="“Colored and white must be equal.”", tools=[EQG(2, 3)]),
        N("In this problem 10 is shared on 2 plates.", "5 and 5: 1 plate is half. Half of 10 is 5.",
          ["Count 1 plate: 5.", "Check the other: 5.", "Write 5."], "Frame: “Half of 10 is 5.”",
          "Touch and count 1 plate.", "Writing 10. Response: “Half is 1 plate.”", tell="“Count 1 plate.”", tools=[EQG(2, 5)]),
        N("In this problem we circle half of 12.", "★★ 2 rows of 6: half of 12 is 6 (an assessment format: circle 1 answer).",
          ["Look at the 2 equal rows.", "Count 1 row: 6.", "Circle a) 6."], "Read the choices aloud.",
          "Cover 1 row.", "Circling 2. Response: “2 is the number of groups. How many in 1?”", tell="“Count 1 row.”", tools=[EQG(2, 6)]),
        N("In this problem we find half of 16.", "★★ 2 rows of 8: each row is half. Half of 16 is 8.",
          ["Look at the 2 rows.", "Count 1 row: 8.", "Write 8."], "Frame: “Half of 16 is 8.”",
          "Cover 1 row with a card.", "Writing 16. Response: “Half is 1 row.”", tell="“The 2 rows are equal.”", tools=[EQG(2, 8)]),
        N("In this problem 5 is half of what?", "★★ 5 is 1 group; both groups make 10.",
          ["5 is 1 row.", "Count both rows: 10.", "Write 10."], "Frame: “5 is half of 10.”",
          "Double 5 on fingers.", "Writing 5. Response: “How many in both rows?”", tell="“Count both rows.”", tools=[EQG(2, 5)]),
        N("In this problem Tariq says half of 8 is 2.", "★★★ Half of 8 is 4: 2 rows of 4. 2 is a quarter, not a half.",
          ["2 rows of 4.", "Half of 8 is 4, not 2.", "Circle False. Write 4."], "Frame: “Tariq is wrong. Half of 8 is 4.”",
          "Share 8 counters onto 2 plates.", "Circling True. Response: “How many plates? How many on 1?”", tell="“Half means 2 equal groups.”",
          reveals="Checks a half claim. Skip if overloaded.", tools=[SHARE(8, 2)]),
        N("In this problem 6 is half of what?", "★★★ 6 is 1 group; double 6 is 12.",
          ["6 is 1 of 2 equal groups.", "Double 6: 12.", "Write 12."], "Frame: “6 is half of 12.”",
          "Draw another row of 6 and count all.", "Writing 3. Response: “6 is the half. Find the whole.”", tell="“Draw the other half.”",
          reveals="Doubles the half to find the whole. Skip if overloaded.", tools=[EQG(2, 6)]),
    ],
    "exit": [
        N("In this problem we find half of 20.", "2 equal rows of 10: 1 row is half, so half of 20 is 10.", ["Look at the 2 equal rows.", "Count 1 row: 10."],
          "Read the sentence aloud.", "Allow counters; no prompting.", "Writing 20. Note it for tomorrow.", reveals="10. Sees 2 equal groups and counts 1."),
        N("In this problem 4 is half of what?", "4 is 1 of 2 equal groups, so the whole is double 4: 8.", ["4 is 1 group.", "Double it: 8."],
          "Read the sentence aloud.", "Allow counters; no prompting.", "Writing 2. Note it for tomorrow.", reveals="8. Doubles the half to find the whole."),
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


PL = lambda n: [f"Give 2 paper plates and {n} counters.", "Deal 1 counter to each plate, again and again, until none are left.",
                f"Check the plates are equal. Count 1 plate: {n // 2}."]
DR = lambda n: [f"Draw {n} dots.", "Draw 2 circles (plates).", "Draw a line from each dot to a plate, taking turns.", f"Count 1 plate: {n // 2}."]
add_support(L, {
    "prereq": [
        S(["Put a counter on each star.", "Move each counter into a line as you count.", "Say the last number: 6."], ["Draw 6 stars.", "Write 1 to 6 under them."],
          "“The last number tells how many.”", [CNT(6)]),
        S(["Put 2 counters on each of 2 plates.", "Match them: 1 from each plate.", "None left over: equal."], ["Draw the 2 plates.", "Draw a line between each pair of counters."],
          "“Equal groups have the same number.”", [EQG(2, 2)]),
        S(["Make 3 with cubes. Make 3 again.", "Push them together and count: 6."], ["Draw 3 dots and 3 dots.", "Count all: 6."], "“Double 3 is 3 and 3 again.”",
          [{"k": "fingers", "n": 6}, EQG(2, 3)]),
    ],
    "ido": [
        S(PL(8), DR(8), "“2 equal groups of 4. 1 group is half: half of 8 is 4.”", [SHARE(8, 2, "sweets"), EQG(2, 4, "sweets")]),
    ],
    "wedo": [
        S(PL(6), ["Draw a line down the middle of the 6 crayons.", "3 on each side: equal.", "Circle 1 side: 3."], "“Half of 6 is 3.”", [EQG(2, 3, "crayons"), CNT(6)]),
        S(PL(4), ["Color 1, leave 1 white, color 1, leave 1 white.", "2 colored, 2 white: equal.", "Half of 4 is 2."], "“The colored part and the white part are equal.”",
          [EQG(2, 2), CNT(4)]),
        S(["Make 2 rows of 5 cubes.", "Lay a pencil between the rows.", "Count 1 row: 5."], ["Draw 2 rows of 5 dots.", "Circle 1 row: 5."], "“Each row is half of 10.”",
          [EQG(2, 5), {"k": "tenframe", "count": 10, "frames": 1}]),
        S(["Make 1 row of 7 cubes: that is half.", "Make another row of 7 the same.", "Count both rows: 14."], ["Draw 7 dots.", "Draw 7 more under them.", "Count all: 14."],
          "“7 is 1 group. The whole is 2 groups of 7.”", [EQG(2, 7), {"k": "tenframe", "count": 10, "frames": 2, "count2": 4}]),
    ],
    "youdo": [
        S(PL(4), DR(4), "“Half of 4 is 2.”", [SHARE(4, 2, "cookies"), EQG(2, 2, "cookies")]),
        S(PL(6), ["Color 1, leave 1, again and again.", "3 colored, 3 white.", "Half of 6 is 3."], "“Colored and white must be equal.”", [EQG(2, 3), CNT(6)]),
        S(PL(10), ["Draw 2 plates with 5 dots each.", "Circle 1 plate: 5."], "“1 plate is half: half of 10 is 5.”", [EQG(2, 5), SHARE(10, 2)]),
        S(["Make 2 rows of 6 cubes.", "Cover 1 row with a card.", "Count the row you see: 6."], ["Draw 2 rows of 6 dots.", "Circle 1 row: 6."], "“2 is how many groups. 6 is in 1 group.”",
          [EQG(2, 6), SHARE(12, 2)]),
        S(["Make 2 rows of 8 cubes.", "Cover 1 row.", "Count the row you see: 8."], ["Draw 2 rows of 8 dots.", "Circle 1 row: 8."], "“Each row is half of 16.”", [EQG(2, 8), SHARE(16, 2)]),
        S(["Make 1 row of 5 cubes.", "Make a second row of 5.", "Count both: 10."], ["Draw 5 dots, then 5 more under them.", "Count all: 10."], "“5 is half, so the whole is 5 and 5.”",
          [EQG(2, 5), {"k": "fingers", "n": 10}]),
        S(PL(8), ["Draw 8 dots in 2 rows of 4.", "Circle 1 row: 4, not 2."], "“Half means 2 equal groups. Half of 8 is 4, so Tariq is wrong.”", [SHARE(8, 2), EQG(2, 4)]),
        S(["Make 1 row of 6 cubes: the half.", "Build the other half: 6 more.", "Count all: 12."], ["Draw the 6 stars again under the first 6.", "Count all: 12."],
          "“Double the half to find the whole.”", [EQG(2, 6), {"k": "tenframe", "count": 10, "frames": 2, "count2": 2}]),
    ],
    "exit": [
        S(["Make 2 rows of 10 cubes.", "Cover 1 row. Count the other: 10.", "(Reteach after the exit ticket.)"], ["Draw 2 rows of 10 dots.", "Circle 1 row: 10."],
          "“Half of 20 is 10.”", [EQG(2, 10), SHARE(20, 2)], ptools=[EQG(2, 10)]),
        S(["Make 1 row of 4 cubes, then 4 more.", "Count all: 8.", "(Reteach after the exit ticket.)"], ["Draw 4 dots and 4 more.", "Count all: 8."],
          "“4 is half of 8 because 4 and 4 make 8.”", [EQG(2, 4), {"k": "fingers", "n": 8}], ptools=[EQG(2, 4)]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we count cubes.", ["Touch each cube once.", "Say one number for each.", "Write 6."], "Each cube gets one number. The last number tells how many.",
       "Frame: “There are ___ cubes.”", "Point to each cube with a pencil.", "Counting a cube twice. Response: “Touch each one once.”", [CNT(6, 6)],
       S(["Make a train of 6 real cubes.", "Touch and count each one."], ["Draw 6 squares.", "Write 1 to 6 in them."], "“The last number tells how many.”", [CNT(6, 6)])),
    WG("In this box we find the rectangle.", ["Look at the 3 shapes.", "Find 4 sides: 2 long and 2 short.", "Circle it."],
       "A rectangle has 4 straight sides and 4 square corners; 2 sides are long and 2 are short.", "Frame: “It is a rectangle.”", "Trace each shape with a finger.",
       "Circling the triangle. Response: “Count the sides: 4?”", [{"k": "shapes2d", "shapes": ["circle", "rectangle", "triangle"], "show": ["sides"]}],
       S(["Hold a circle, a rectangle and a triangle tile.", "Count the sides of each.", "Hold up the one with 4 sides."], ["Draw the 3 shapes.", "Dot each corner: 4 dots is the rectangle."],
         "“4 sides, 4 corners: a rectangle.”", [{"k": "shapes2d", "shapes": ["circle", "rectangle", "triangle"], "show": ["sides"]}])),
    WG("In this box we find the smaller number.", ["Read 13 and 16.", "Count on: 13 comes first.", "Circle 13."], "The smaller number comes first when we count, so it is less.",
       "Frame: “13 is smaller than 16.”", "Find both on a number track.", "Circling 16. Response: “Which comes first when we count?”", [{"k": "compare", "a": 13, "b": 16}],
       S(["Build towers of 13 and 16 cubes (a ten stick and ones).", "Stand them side by side.", "The shorter one is 13."], ["Draw a number track 10 to 20.", "Ring 13 and 16.", "13 is first: smaller."],
         "“13 is less than 16.”", [{"k": "numbertrack", "from": 10, "to": 20}, {"k": "compare", "a": 13, "b": 16}])),
    WG("In this box we double 5.", ["Show 5 on one hand.", "Show 5 on the other hand.", "Count all: 10."], "Double means the same number again: 5 and 5.",
       "Frame: “Double 5 is ___.”", "Show 5 and 5 on fingers.", "Writing 6 (5 and 1). Response: “The same again: 5 and 5.”", [{"k": "fingers", "n": 10}],
       S(["Hold up 2 hands.", "Count all the fingers: 10."], ["Draw 5 dots and 5 dots.", "Count all: 10."], "“Double 5 is 5 and 5 again: 10.”", [{"k": "tenframe", "count": 10, "frames": 1}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Halves are Grade 1 (1.G.A.3, shapes only); a half of a set of objects is later still (3.NF)."

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "counters", "n": 6, "rows": 6}, {"k": "countmat", "n": 6, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 6}],
        [{"k": "shapes2d", "shapes": ["circle", "rectangle", "triangle"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides", "vertices"]}],
        [{"k": "cube", "towers": [13, 16, 13]}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [13, 16, 13]}, {"k": "compare", "a": 13, "b": 16}],
        [{"k": "fingers", "n": 10}, {"k": "tenframe", "count": 10}, {"k": "flashdots", "n": 10, "style": "fingers", "seconds": 2}],
    ],
    "prereq": [
        [{"k": "counters", "n": 6}, {"k": "countmat", "n": 6, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 6}],
        [{"k": "fractionofset", "total": 4, "num": 1, "den": 2, "answer": 2}, {"k": "equalgroups", "groups": 2, "each": 2, "total": 4, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 4, "groups": 2, "each": "?", "answer": 2}],
        [{"k": "fingers", "n": 6}, {"k": "tenframe", "count": 6}, {"k": "flashdots", "n": 6, "style": "fingers", "seconds": 2}],
    ],
    "ido": [
        [{"k": "fractionofset", "total": 8, "num": 1, "den": 2, "answer": 4}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 2, "each": "?", "unit": "candies"}, {"k": "equalgroups", "groups": 2, "each": 4, "total": "?", "answer": 8}],
    ],
    "wedo": [
        [{"k": "fractionofset", "total": 6, "num": 1, "den": 2, "answer": 3}, {"k": "barmodel", "mode": "share", "total": 6, "groups": 2, "each": "?", "unit": "crayons"}, {"k": "equalgroups", "groups": 2, "each": 3, "total": "?", "answer": 6}],
        [{"k": "fractionofset", "total": 4, "num": 1, "den": 2, "answer": 2}, {"k": "equalgroups", "groups": 2, "each": 2, "total": 4, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 4, "groups": 2, "each": "?", "answer": 2}],
        [{"k": "fractionofset", "total": 10, "num": 1, "den": 2, "answer": 5}, {"k": "equalgroups", "groups": 2, "each": 5, "total": 10, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 10, "groups": 2, "each": "?", "answer": 5}],
        [{"k": "fractionofset", "total": 14, "num": 1, "den": 2, "answer": 7}, {"k": "equalgroups", "groups": 2, "each": 7, "total": 14, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 14, "groups": 2, "each": "?", "answer": 7}],
    ],
    "youdo": [
        [{"k": "fractionofset", "total": 4, "num": 1, "den": 2, "answer": 2}, {"k": "barmodel", "mode": "share", "total": 4, "groups": 2, "each": "?"}, {"k": "equalgroups", "groups": 2, "each": 2, "total": "?", "answer": 4}],
        [{"k": "fractionofset", "total": 6, "num": 1, "den": 2, "answer": 3}, {"k": "equalgroups", "groups": 2, "each": 3, "total": 6, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 6, "groups": 2, "each": "?", "answer": 3}],
        [{"k": "fractionofset", "total": 10, "num": 1, "den": 2, "answer": 5}, {"k": "equalgroups", "groups": 2, "each": 5, "total": 10, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 10, "groups": 2, "each": "?", "answer": 5}],
        [{"k": "fractionofset", "total": 12, "num": 1, "den": 2, "answer": 6}, {"k": "equalgroups", "groups": 2, "each": 6, "total": 12, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 2, "each": "?", "answer": 6}],
        [{"k": "fractionofset", "total": 16, "num": 1, "den": 2, "answer": 8}, {"k": "equalgroups", "groups": 2, "each": 8, "total": 16, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 16, "groups": 2, "each": "?", "answer": 8}],
        [{"k": "fractionofset", "total": 10, "num": 1, "den": 2, "answer": 5}, {"k": "equalgroups", "groups": 2, "each": 5, "total": 10, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 10, "groups": 2, "each": "?", "answer": 5}],
        [{"k": "fractionofset", "total": 8, "num": 1, "den": 2, "answer": 4}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 2, "each": "?"}, {"k": "equalgroups", "groups": 2, "each": 4, "total": "?", "answer": 8}],
        [{"k": "fractionofset", "total": 12, "num": 1, "den": 2, "answer": 6}, {"k": "equalgroups", "groups": 2, "each": 6, "total": 12, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 2, "each": "?", "answer": 6}],
    ],
    "exit": [
        [{"k": "fractionofset", "total": 20, "num": 1, "den": 2, "answer": 10}, {"k": "equalgroups", "groups": 2, "each": 10, "total": 20, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 2, "each": "?", "answer": 10}],
        [{"k": "fractionofset", "total": 8, "num": 1, "den": 2, "answer": 4}, {"k": "equalgroups", "groups": 2, "each": 4, "total": 8, "item": "counters"}, {"k": "barmodel", "mode": "share", "total": 8, "groups": 2, "each": "?", "answer": 4}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "n": 6}, {"k": "counters", "n": 6, "rows": 6}),
        ({"k": "fingers", "n": 4}, {"k": "shapes2d", "shapes": ["circle", "rectangle", "triangle"], "show": ["sides"]}),
        ({"k": "bundles", "tens": 1, "ones": 3}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 13}),
        ({"k": "fingers", "n": 2}, {"k": "dotcards", "n": 5, "layout": "line", "parts": [5, 5]}),
    ],
    "prereq": [
        ({"k": "countmat", "n": 6, "kind": "star", "layout": "line"}, {"k": "counters", "n": 6}),
        ({"k": "equalgroups", "groups": 2, "each": 2, "total": 4, "item": "counters"}, {"k": "fractionofset", "total": 4, "num": 1, "den": 2, "answer": 2}),
        ({"k": "cube", "n": 3}, {"k": "dotcards", "n": 3, "layout": "line", "parts": [3, 3]}),
    ],
    "ido": [
        ({"k": "equalgroups", "groups": 2, "each": 4, "total": "?", "answer": 8}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}),
    ],
    "wedo": [
        ({"k": "equalgroups", "groups": 2, "each": 3, "total": "?", "answer": 6}, {"k": "fractionofset", "total": 6, "num": 1, "den": 2, "answer": 3}),
        ({"k": "equalgroups", "groups": 2, "each": 2, "total": 4, "item": "counters"}, {"k": "fractionofset", "total": 4, "num": 1, "den": 2, "answer": 2}),
        ({"k": "cube", "n": 2}, {"k": "dotcards", "n": 2, "layout": "line"}),
        ({"k": "cube", "n": 1}, {"k": "dotcards", "n": 7, "layout": "line"}),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 2, "each": 2, "total": "?", "answer": 4}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}),
        ({"k": "equalgroups", "groups": 2, "each": 3, "total": 6, "item": "counters"}, {"k": "fractionofset", "total": 6, "num": 1, "den": 2, "answer": 3}),
        ({"k": "equalgroups", "groups": 2, "each": 5, "total": 10, "item": "counters"}, {"k": "fractionofset", "total": 10, "num": 1, "den": 2, "answer": 5}),
        ({"k": "cube", "n": 2}, {"k": "dotcards", "n": 2, "layout": "line"}),
        ({"k": "cube", "n": 2}, {"k": "dotcards", "n": 2, "layout": "line"}),
        ({"k": "cube", "n": 1}, {"k": "dotcards", "n": 5, "layout": "line"}),
        ({"k": "equalgroups", "groups": 2, "each": 4, "total": "?", "answer": 8}, {"k": "dotcards", "n": 8, "layout": "line"}),
        ({"k": "cube", "n": 1}, {"k": "fractionofset", "total": 12, "num": 1, "den": 2, "answer": 6}),
    ],
    "exit": [
        ({"k": "cube", "n": 2}, {"k": "dotcards", "n": 2, "layout": "line"}),
        ({"k": "cube", "n": 1}, {"k": "dotcards", "n": 4, "layout": "line"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'counters', 'n': 6, 'rows': 6}),
        dict(mode='point', prompt='Point to the rectangle.', at='middle', correct_when='Points to the rectangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'rectangle', 'triangle'], 'show': ['sides']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[13, 16], answer=13, correct_when='Points to or taps 13: 13', tool={'k': 'cube', 'towers': [13, 16, 13]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'fingers', 'n': 10}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stars with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'counters', 'n': 6}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups equal?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes', tool={'k': 'equalgroups', 'groups': 2, 'each': 2, 'total': 4, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'fingers', 'n': 6}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): Half of 8 is 4.', tool={'k': 'barmodel', 'mode': 'share', 'total': 8, 'groups': 2, 'each': '?', 'unit': 'candies'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): Circle 3. Half of 6 is 3.', tool={'k': 'barmodel', 'mode': 'share', 'total': 6, 'groups': 2, 'each': '?', 'unit': 'crayons'}),
        dict(mode='build', prompt='Use counters in groups to show half of the counters.', correct_when='Builds it: Color 2. Half of 4 is 2.', tool={'k': 'equalgroups', 'groups': 2, 'each': 2, 'total': 4, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): Half of 10 is 5.', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'total': 10, 'item': 'counters'}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[13, 14, 15], answer=14, correct_when='Shows the 14 card: 14', tool={'k': 'equalgroups', 'groups': 2, 'each': 7, 'total': 14, 'item': 'counters'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): Half of 4 is 2.', tool={'k': 'barmodel', 'mode': 'share', 'total': 4, 'groups': 2, 'each': '?'}),
        dict(mode='build', prompt='Use counters in groups to show half of the counters.', correct_when='Builds it: Color 3. Half of 6 is 3.', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': 6, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): Half of 10 is 5.', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'total': 10, 'item': 'counters'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: a) 6', tool={'k': 'equalgroups', 'groups': 2, 'each': 6, 'total': 12, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): Half of 16 is 8.', tool={'k': 'equalgroups', 'groups': 2, 'each': 8, 'total': 16, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'total': 10, 'item': 'counters'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tariq right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. Half of 8 is 4.', tool={'k': 'barmodel', 'mode': 'share', 'total': 8, 'groups': 2, 'each': '?'}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[11, 12, 13], answer=12, correct_when='Shows the 12 card: 12. Double 6 is 12.', tool={'k': 'equalgroups', 'groups': 2, 'each': 6, 'total': 12, 'item': 'counters'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): Half of 20 is 10.', tool={'k': 'equalgroups', 'groups': 2, 'each': 10, 'total': 20, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'total': 8, 'item': 'counters'}),
    ],
})
