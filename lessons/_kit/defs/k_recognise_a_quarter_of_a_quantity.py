"""Kindergarten · Recognise a quarter of a quantity.
Sources: WRM Y1 Summer Block 2 (Fractions) Step 7 teaching slides, worksheet (8 strawberries: check off the group that shows
quarters; a quarter of 12 apples on 4 plates; a quarter of 16 on a bar model; Joud, Majid and Dawood on a quarter of 20),
TA pre-teach, true or false and its Guide D teaching guide (Curriculum Hub). Kindergarten support-block lesson: 4
EQUAL groups are quarters; each group is a quarter of the whole. Finding a quarter by sharing is the next step.
Pictures are our own: rings, plates and a bar split into 4 equal parts. Year build yb35."""
from defs._yb35 import (vis, big, fr, choices, TF, w4, wshape, wcmp, plates, rows_of, ringed, abc, bar_split,
                        fin, N, guide, learn_guide, warm_guide, CNT, EQG, wide3)
from defs._k_w11 import tower
from defs._yb01 import wtrack

YN = choices(["Yes", "No"])
Q = lambda n="{B}", r="{B}": fr(f"A quarter of {n} is {r}.")

W4, WARM = w4([
    dict(q=f'Count the cubes.{vis(tower(6, 0, s=34))}{big("{B}")}', a="6", slide="Count the cubes.", strand="Counting", when="fluency"),
    wshape("circle", ("tri", "circle", "rect"), "the circle (in the middle)"),
    wcmp("smaller", [19, 14], 14),
    wtrack("Count in 2s.", [2, 4, 6, None], 8, strand="Count in 2s", when="last month"),
])

L = dict(
    id="K_Recognise_a_quarter_of_a_quantity", warm_h=30, check_h=48,
    tools=["counters", "equalgroups", "barmodel", "objects"],
    grade="Kindergarten",
    title="Recognize a quarter of a quantity",
    slug="k-recognise-a-quarter-of-a-quantity",  # old title "Recognise a quarter of a quantity" (UK spelling): the slug keeps the live URL
    ican="I can tell when a group is split into quarters: 4 equal groups.",
    ccss="",
    wrm="WRM Year 1 · Summer Block 2 · Step 7",
    student_intro="In this lesson we will find quarters. 4 equal groups are quarters. Each group is a quarter.",
    warm4=W4, warm=WARM, warm_domains=["Counting", "Shape", "Compare", "Count in 2s"],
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
        dict(prompt="Joud says a quarter of 20 is 4. Circle True or False.", svg=bar_split(20, 4, s=24),
             work=TF + Q(20), a="False. A quarter of 20 is 5."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg=ringed([1, 1, 1, 1], "orange", s=50),
             work=Q(4), a="A quarter of 4 is 1."),
        dict(stars=1, prompt="Do the groups show quarters?", svg=ringed([3, 3, 3, 3], "star", s=30),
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
             work=YN + fr("The groups are {B}."), a="No. The groups are not equal."),
        dict(stars=3, prompt="Dawood says a quarter of 8 is 4. Circle True or False.", svg=ringed([2, 2, 2, 2], "counter", s=36),
             work=TF + Q(8), a="False. A quarter of 8 is 2. Half of 8 is 4."),
    ],
    exit=[
        dict(wide=True, prompt="20 counters in 4 equal groups. Complete.", svg=plates([5, 5, 5, 5], "counter", s=24),
             work=Q(20), a="A quarter of 20 is 5."),
        dict(wide=True, prompt="Are these quarters? Circle Yes or No.", svg=plates([2, 2, 3, 1], "counter", s=28),
             work=YN, a="No. The groups are not equal."),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 2 · Step 7 · Recognize a quarter of a quantity"
L["guide_url"] = "https://drive.google.com/file/d/10VKG4hmTW2CNgzBLRfSSEdnvdF4UlOy7/view"
L["guide"] = guide(
    one="When a whole group is split into 4 EQUAL groups, each group is a quarter: “There are 4 equal groups. Each group is a quarter of ___.”",
    dnm="quarters need 4 groups AND equal groups (3, 3, 2, 4 is not quarters; 2 equal groups are halves, not quarters).",
    model="Rings around groups, 4 plates, a bar split into 4 equal parts with counters in each part.",
    avoid="The ¼ symbol. Finding a quarter by sharing (next step). Calling any 4 groups quarters.",
    strands=["counting (fluency)", "shapes (last term)", "compare numbers (last month)", "count in 2s (last month)"],
    checks=["Halves: 3 and 3.", "Half of 8 is 4.", "Count the groups: 4."],
    gate="if halves are not secure (2 equal groups), go back to recognizing halves with real counters first.",
    vocab=[("quarter", "1 of 4 equal groups"), ("equal groups", "groups with the same number"), ("whole", "all of them")],
    words=["“How many groups? Are they equal?”", "“4 equal groups: each is a quarter.”", "“A quarter of ___ is ___.”", "“How do you know?”"],
    routine="Count the groups (4?), count each group (equal?), count the whole, say the stem. Choral, partner, on your own.",
    route=["12 apples on 4 plates: 4 groups.", "Each plate has 3: equal.", "“A quarter of 12 is 3.”"],
    ido_watch=["<b>Says quarter for 2 groups</b>: “Quarters need 4 equal groups.”", "<b>Writes 4</b> (the groups): “How many on ONE plate?”"],
    talk="Partner A puts counters on 4 plates; partner B says quarters or not and why. Swap.",
    wedo_watch=["<b>Agrees with Joud</b>: “Count 1 part of the bar.”", "<b>Picks C (4 groups)</b>: “4 groups, but are they equal?”"],
    stuck="Line up the 4 groups one under the other: are they the same length?",
    indep="Check every student's first ★ problem within 2 minutes. Counters and 4 plates on the tables. Read each problem aloud.",
    skip="Protect: 4 groups, equal or not, “A quarter of ___ is ___” to 12. Leave Dawood and the bar to 20 until this is secure.",
    exits=["A quarter of 20 is 5. Shows: recognizes 1 of 4 equal groups.", "No: 2, 2, 3, 1 are not quarters. Shows: checks equal, not just 4 groups."],
    show="Show 8 counters in 2 groups of 4: “Dawood says each group is a quarter. Is Dawood right?” (No: 2 groups are halves.)",
    stems="“There are 4 equal groups. Each group is a quarter of ___.” “A quarter of ___ is ___.” “They are not quarters because ___.”",
    support="Counters, 4 paper plates each, string rings, mini whiteboards.",
)
L["warm_guide"] = warm_guide(["counting", "shapes", "compare numbers", "count in 2s"],
                             "Touch each cube once; trace each shape; find both numbers on a number track; put counters in pairs and count in 2s.")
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
        N("In this problem Joud says a quarter of 20 is 4.", "Each part has 5, so a quarter of 20 is 5. Joud is wrong.",
          ["Count 1 part: 5.", "Not 4: circle False.", "Write 20 and 5."], "Frame: “Joud is wrong. A quarter of 20 is 5.”",
          "Count each part on the bar.", "Circling True. Response: “Count 1 part.”", tools=[EQG(4, 5)]),
    ],
    "youdo": [
        N("In this problem 4 oranges in 4 groups.", "4 groups of 1: a quarter of 4 is 1.", ["Count the groups: 4.", "Count 1 group: 1.", "Write 4 and 1."],
          "Frame: “A quarter of 4 is 1.”", "Real counters.", "Writing 4. Response: “1 group only.”", tell="“Count 1 group.”", tools=[EQG(4, 1)]),
        N("In this problem 4 groups of 3 stars.", "4 equal groups of 3: quarters.", ["Count the groups: 4.", "Equal? Yes.", "Circle Yes."],
          "Frame: “They are quarters.”", "Line them up.", "Circling No. Response: “Count each group.”", tell="“4 groups. Equal?”", tools=[EQG(4, 3)]),
        N("In this problem 8 cookies on 4 plates.", "2 on each plate: a quarter of 8 is 2.", ["Count all: 8.", "Count 1 plate: 2.", "Write 8 and 2."],
          "Frame: “A quarter of 8 is 2.”", "Counters on 4 plates.", "Writing 4. Response: “How many on 1 plate?”", tell="“Count all, then 1 plate.”", tools=[EQG(4, 2)]),
        N("In this problem 2 groups.", "★★ 2 equal groups are halves, not quarters.", ["Count the groups: 2.", "Quarters need 4.", "Circle No."],
          "Frame: “They are halves, not quarters.”", "Show 2 fingers and 4 fingers.", "Circling Yes (equal). Response: “How many groups make quarters?”",
          tell="“Count the groups first.”", tools=[EQG(2, 2)]),
        N("In this problem we find the picture with quarters.", "★★ Only A has 4 equal groups (an assessment format: circle 1 answer).",
          ["Count the groups in A, B, C.", "Find 4 equal groups.", "Circle A."], "Read A, B, C aloud.",
          "Cover the other rows.", "Circling B (3 groups). Response: “Quarters need 4 groups.”", tell="“4 groups, all equal.”", tools=[EQG(4, 3)]),
        N("In this problem a bar of 12 in 4 parts.", "★★ 3 in each part: a quarter of 12 is 3.", ["Count the parts: 4.", "Count 1 part: 3.", "Write 12 and 3."],
          "Frame: “A quarter of 12 is 3.”", "Cover 3 parts.", "Writing 12. Response: “1 part only.”", tell="“Count 1 part.”", tools=[EQG(4, 3)]),
        N("In this problem 4 plates with 3, 3, 2 and 4.", "★★★ 4 groups but not equal: not quarters.", ["Count each plate.", "Not equal: circle No.", "Write “not equal”."],
          "Frame: “They are not quarters. The groups are not equal.”", "Line the plates up.", "Circling Yes (4 groups). Response: “Equal?”",
          tell="“4 groups is not enough. Equal?”", reveals="Checks equal, not just 4 groups. Skip if overloaded.", tools=[CNT(12)]),
        N("In this problem Dawood says a quarter of 8 is 4.", "★★★ 4 groups of 2: a quarter of 8 is 2. 4 is half of 8.",
          ["Count 1 group: 2.", "Not 4: circle False.", "Write 8 and 2."], "Frame: “Dawood is wrong. A quarter of 8 is 2.”",
          "Counters on 4 plates.", "Circling True. Response: “Is 4 half or a quarter?”", tell="“A quarter is 1 of 4 groups.”",
          reveals="Tells a quarter from a half. Skip if overloaded.", tools=[EQG(4, 2)]),
    ],
    "exit": [
        N("In this problem 20 counters in 4 equal groups.", "4 equal groups of 5: each plate is a quarter. A quarter of 20 is 5.", ["Count all: 20.", "Count 1 plate: 5."],
          "Read the sentence aloud.", "No prompting.", "Writing 4. Note it for tomorrow.", reveals="5. Recognizes 1 of 4 equal groups.", tools=[EQG(4, 5)]),
        N("In this problem 4 plates with 2, 2, 3, 1.", "4 groups, but not equal: not quarters.", ["Count each plate.", "Not equal: No."],
          "Read the problem aloud.", "No prompting.", "Circling Yes. Note it for tomorrow.", reveals="No. Checks equal groups.", tools=[CNT(8)]),
    ],
})
wide3(L)

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw1)
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)

def QC(n):
    e = n // 4
    return ["Put out 4 paper plates.", f"Put {e} counters on each plate.", f"Line the plates up: all {e}, so they are equal. 1 plate is a quarter."]


def QV(n):
    e = n // 4
    return [f"Draw 4 circles with {e} dots in each.", f"Ring 1 circle: a quarter of {n} is {e}."]


def NOTQ(groups):
    return [f"Put counters on plates: {', '.join(map(str, groups))}.", "Line the plates up side by side.", "They are not the same: not quarters."]


add_support(L, {
    "prereq": [
        S(["Put 6 counters on 2 plates: 3 and 3.", "Line them up: the same."], ["Draw 2 rings with 3 dots each.", "Draw lines to match the dots."], "“2 equal groups are halves.”", [EQG(2, 3)]),
        S(["Share 8 counters onto 2 plates, 1 at a time.", "Count 1 plate: 4."], ["Draw 2 circles. Share 8 dots.", "Ring 1 circle: 4."], "“Half of 8 is 4: 1 of 2 equal groups.”", [EQG(2, 4)]),
        S(["Put 4 rings of string on the table, 1 star in each.", "Touch each ring: 4 groups."], ["Draw 4 rings.", "Number them 1, 2, 3, 4."], "“Each ring is 1 group: 4 groups.”", [EQG(4, 1)]),
    ],
    "ido": [
        S(QC(12), QV(12), "“4 plates with 3 on each: 4 equal groups. Each plate is a quarter of 12.”", [EQG(4, 3, "apples")]),
    ],
    "wedo": [
        S(QC(8), QV(8), "“4 groups, all 2: equal, so they are quarters.”", [EQG(4, 2)]),
        S(["Build A, B and C with counters on plates.", "Count the plates. Line them up.", "Only B has 4 plates that match."], ["Under each row write the group sizes.", "Ring the row with 4 numbers the same."], "“Quarters need 4 groups and equal groups.”", [EQG(4, 2), EQG(2, 4)]),
        S(["Put 16 cubes on a strip folded into 4.", "4 in each part."], ["Draw the bar in 4 parts.", "Write 4 in each part."], "“4 equal parts of 4: a quarter of 16 is 4.”", [EQG(4, 4), {"k": "barmodel", "mode": "partwhole", "whole": 16, "parts": [4, 4, 4, 4]}]),
        S(["Put 20 cubes on a strip folded into 4.", "Count 1 part: 5."], ["Draw the bar in 4 parts.", "Write 5 in each part."], "“Each part is 5, not 4: Joud is wrong.”", [EQG(4, 5), {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [5, 5, 5, 5]}]),
    ],
    "youdo": [
        S(QC(4), QV(4), "“4 groups of 1: a quarter of 4 is 1.”", [EQG(4, 1, "oranges")]),
        S(QC(12), QV(12), "“4 groups, all 3: they are quarters.”", [EQG(4, 3)]),
        S(QC(8), QV(8), "“2 on each plate: a quarter of 8 is 2.”", [EQG(4, 2, "cookies")]),
        S(["Put 4 counters on 2 plates: 2 and 2.", "Show 2 fingers: 2 groups. Show 4 fingers: quarters need 4."], ["Draw the 2 rings.", "Count the rings: 2, not 4."], "“2 equal groups are halves, not quarters.”", [EQG(2, 2)]),
        S(["Build A, B and C with counters on plates.", "Count the plates in each: 4, 3, 2."], ["Under each row write how many groups.", "Ring the row with 4 equal groups: A."], "“Only A has 4 equal groups.”", [EQG(4, 3)]),
        S(["Put 12 cubes on a strip folded into 4.", "Count 1 part: 3."], ["Draw the bar in 4 parts.", "Write 3 in each part."], "“4 equal parts of 3: a quarter of 12 is 3.”", [EQG(4, 3), {"k": "barmodel", "mode": "partwhole", "whole": 12, "parts": [3, 3, 3, 3]}]),
        S(NOTQ([3, 3, 2, 4]), ["Write the number on each plate.", "3, 3, 2, 4: not all the same."], "“4 groups is not enough. They must be equal.”", [CNT(12)]),
        S(["Share 8 counters onto 4 plates: 2 each.", "Push 2 plates together: 4. That is half."], ["Draw 4 circles with 2 dots.", "Ring 1 circle: a quarter is 2."], "“A quarter of 8 is 2. 4 is half of 8.”", [EQG(4, 2)]),
    ],
    "exit": [
        S(QC(20), QV(20), "“4 equal groups of 5: a quarter of 20 is 5.”", [EQG(4, 5)]),
        S(NOTQ([2, 2, 3, 1]), ["Write the number on each plate.", "2, 2, 3, 1: not all the same."], "“Not equal, so not quarters.”", [CNT(8)]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we count cubes.", ["Touch each cube.", "Say one number for each.", "Write 6."], "The last number we say is how many: 6.",
       "Frame: “There are 6 cubes.”", "Use a real tower of 6 cubes.", "Counting a cube twice. Response: “Touch each one once.”", [{"k": "objects", "kind": "cube", "n": 6}],
       S(["Build a tower of 6 cubes.", "Move each cube as you count."], ["Draw 6 squares.", "Check off each one."], "“The last number tells how many.”", [{"k": "tenframe", "count": 6}])),
    WG("In this box we find the circle.", ["Look at the 3 shapes.", "Find the round shape.", "Circle it."], "A circle is round. It has no sides and no corners.",
       "Frame: “This is a circle.”", "Trace each shape with a finger.", "Circling the rectangle. Response: “Does it have corners?”",
       [{"k": "shapes2d", "shapes": ["triangle", "circle", "rectangle"], "hideNames": True}],
       S(["Hold a triangle, circle and rectangle block.", "Roll them. The circle rolls."], ["Draw a circle.", "Trace it: no corners."], "“A circle is round.”", [{"k": "shapes2d", "shape": "circle"}])),
    WG("In this box we find the smaller number.", ["Find 19 and 14 on a number track.", "14 comes first.", "Circle 14."], "14 is smaller than 19: it comes before 19 when we count.",
       "Frame: “14 is smaller than 19.”", "Build both with a ten frame and ones.", "Circling 19. Response: “Which has fewer ones?”", [{"k": "compare", "a": 19, "b": 14}],
       S(["Build 19 and 14: a ten and ones.", "Compare the ones: 4 is fewer than 9."], ["Draw the track 10 to 20.", "Ring 14 and 19. 14 comes first."], "“Both have 1 ten. 4 ones is fewer than 9 ones.”", [{"k": "bundles", "tens": 1, "ones": 4}, {"k": "bundles", "tens": 1, "ones": 9}])),
    WG("In this box we count in 2s.", ["Say 2, 4, 6.", "Add 2 more: 8.", "Write 8."], "Counting in 2s adds 2 each time: 6, then 8.",
       "Frame: “2, 4, 6, 8.”", "Put counters in pairs and count the pairs.", "Writing 7. Response: “We count in 2s. Skip 1 number.”", [{"k": "numbertrack", "from": 0, "to": 10, "hide": [8]}],
       S(["Put counters in pairs: 4 pairs.", "Count the pairs in 2s: 2, 4, 6, 8."], ["Draw 4 pairs of dots.", "Write 2, 4, 6, 8 under them."], "“Each pair adds 2.”", [{"k": "equalgroups", "groups": 4, "each": 2, "total": 8}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Quarters are Grade 1 (1.G.A.3, shapes only); a quarter of a set of objects is later still (3.NF)."

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Quarters of a group are 4 EQUAL groups. "A quarter of 12 is ?": dealing 12 onto 4 plates and ringing 1 plate (planned
# fractionofset) first, the 4 plates as equal groups (built) second, the bar in 4 equal parts third. "Are these
# quarters?": the 4 plates first, then the fair-share mode (planned sharemat) or the halves picture as the non-example.
from lessons import set_best, set_support_tools  # noqa: E402
EG = lambda g, e, item="counters": {"k": "equalgroups", "groups": g, "each": e, "total": g * e, "item": item}
FQ = lambda t, item=None: dict({"k": "fractionofset", "total": t, "num": 1, "den": 4, "answer": t // 4}, **({"item": item} if item else {}))
BAR = lambda t: {"k": "barmodel", "mode": "partwhole", "whole": t, "parts": [t // 4] * 4}
SH = lambda t: {"k": "sharemat", "mode": "share", "total": t, "groups": 4, "item": "counter", "answer": t // 4}
FAIR = lambda *s: {"k": "sharemat", "mode": "fair", "start": list(s), "total": sum(s), "groups": len(s), "item": "counter"}
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 6, "kind": "cube", "layout": "line"}, {"k": "cube", "n": 6}, {"k": "tenframe", "count": 6}],
        [{"k": "shapes2d", "shapes": ["triangle", "circle", "rectangle"], "show": ["vertices"], "hideNames": True}, {"k": "patternblocks", "pieces": ["triangle", "square"]}],
        [{"k": "compare", "a": 19, "b": 14}, {"k": "bundles", "tens": 1, "ones": 4}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 14}],
        [{"k": "numbertrack", "from": 0, "to": 10, "hide": [8]}, EG(4, 2), {"k": "numberline", "from": 0, "to": 10, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"]]}],
    ],
    "prereq": [
        [EG(2, 3), {"k": "matchline", "a": 3, "b": 3, "kind_a": "counter", "kind_b": "counter", "spread": "even"}, {"k": "cube", "towers": [3, 3]}],
        [{"k": "sharemat", "mode": "share", "total": 8, "groups": 2, "item": "counter", "answer": 4}, EG(2, 4), {"k": "tenframe", "count": 4, "count2": 4}],
        [EG(4, 1), {"k": "objects", "kind": "star", "n": 4}, {"k": "numcards", "from": 1, "to": 4}],
    ],
    "ido": [[FQ(12, "apple"), EG(4, 3, "apples"), BAR(12)]],
    "wedo": [
        [EG(4, 2), SH(8), {"k": "cube", "towers": [2, 2, 2, 2]}],
        [EG(4, 2), EG(2, 4), FAIR(3, 2, 3)],
        [FQ(16), BAR(16), EG(4, 4)],
        [FQ(20), BAR(20), EG(4, 5)],
    ],
    "youdo": [
        [FQ(4, "orange"), EG(4, 1, "oranges"), {"k": "objects", "kind": "apple", "n": 4}],
        [EG(4, 3), SH(12), {"k": "cube", "towers": [3, 3, 3, 3]}],
        [FQ(8, "cookie"), EG(4, 2, "cookies"), BAR(8)],
        [EG(2, 2), EG(4, 1), {"k": "fingers", "n": 4}],
        [EG(4, 3), SH(12), {"k": "cube", "towers": [3, 3, 3, 3]}],
        [FQ(12), BAR(12), EG(4, 3)],
        [FAIR(3, 3, 2, 4), {"k": "cube", "towers": [3, 3, 2, 4]}, EG(4, 3)],
        [FQ(8), EG(4, 2), EG(2, 4)],
    ],
    "exit": [[FQ(20), EG(4, 5), BAR(20)], [FAIR(2, 2, 3, 1), {"k": "cube", "towers": [2, 2, 3, 1]}, EG(4, 2)]],
})
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "n": 6}, {"k": "countmat", "n": 6, "kind": "cube", "layout": "line"}),
        ({"k": "patternblocks", "pieces": ["triangle", "square"]}, {"k": "shapes2d", "shape": "circle"}),
        ({"k": "bundles", "tens": 1, "ones": 4}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 14}),
        ({"k": "counters", "n": 8, "rows": 2}, EG(4, 2)),
    ],
    "prereq": [({"k": "cube", "towers": [3, 3]}, EG(2, 3)), ({"k": "sharemat", "mode": "share", "total": 8, "groups": 2, "item": "counter"}, EG(2, 4)), ({"k": "objects", "kind": "star", "n": 4}, EG(4, 1))],
    "ido": [(SH(12), EG(4, 3, "apples"))],
    "wedo": [(SH(8), EG(4, 2)), (FAIR(2, 2, 2, 2), [EG(4, 2), EG(2, 4)]), ({"k": "paperfold", "shape": "strip", "parts": 4}, BAR(16)), ({"k": "paperfold", "shape": "strip", "parts": 4}, BAR(20))],
    "youdo": [(SH(4), EG(4, 1, "oranges")), (SH(12), EG(4, 3)), (SH(8), EG(4, 2, "cookies")), ({"k": "fingers", "n": 4}, EG(2, 2)), (SH(12), EG(4, 3)),
              ({"k": "paperfold", "shape": "strip", "parts": 4}, BAR(12)), (FAIR(3, 3, 2, 4), {"k": "cube", "towers": [3, 3, 2, 4]}), (SH(8), EG(4, 2))],
    "exit": [(SH(20), EG(4, 5)), (FAIR(2, 2, 3, 1), {"k": "cube", "towers": [2, 2, 3, 1]})],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'cube', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the circle.', at='middle', correct_when='Points to the circle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'circle', 'rectangle'], 'show': ['vertices'], 'hideNames': True}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[19, 14], answer=14, correct_when='Points to or taps 14: 14', tool={'k': 'compare', 'a': 19, 'b': 14}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 8, 10], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numbertrack', 'from': 0, 'to': 10, 'hide': [8]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups halves?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': 6, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'sharemat', 'mode': 'share', 'total': 8, 'groups': 2, 'item': 'counter', 'answer': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show how many groups with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': 4, 'each': 1, 'total': 4, 'item': 'counters'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): A quarter of 12 is 3.', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'total': 12, 'item': 'apples'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: do the groups show quarters?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. 4 equal groups of 2.', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': 8, 'item': 'counters'}),
        dict(mode='point', prompt='Point to the picture that shows quarters.', at=2, correct_when='Points to B: 4 equal groups of 2.', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': 8, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): A quarter of 16 is 4.', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 16, 'parts': [4, 4, 4, 4]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Joud right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. A quarter of 20 is 5.', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 20, 'parts': [5, 5, 5, 5]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): A quarter of 4 is 1.', tool={'k': 'equalgroups', 'groups': 4, 'each': 1, 'total': 4, 'item': 'oranges'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: do the groups show quarters?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. 4 equal groups.', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'total': 12, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): A quarter of 8 is 2.', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': 8, 'item': 'cookies'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are these quarters?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. 2 groups are halves, not quarters.', tool={'k': 'equalgroups', 'groups': 2, 'each': 2, 'total': 4, 'item': 'counters'}),
        dict(mode='point', prompt='Point to the picture that shows quarters.', at=1, correct_when='Points to A: 4 equal groups of 3.', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'total': 12, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): A quarter of 12 is 3.', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 12, 'parts': [3, 3, 3, 3]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are these quarters?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. The groups are not equal.', tool={'k': 'sharemat', 'mode': 'fair', 'start': [3, 3, 2, 4], 'total': 12, 'groups': 4, 'item': 'counter'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Dawood right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. A quarter of 8 is 2. Half of 8 is 4.', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': 8, 'item': 'counters'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): A quarter of 20 is 5.', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': 20, 'item': 'counters'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are these quarters?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. The groups are not equal.', tool={'k': 'sharemat', 'mode': 'fair', 'start': [2, 2, 3, 1], 'total': 8, 'groups': 4, 'item': 'counter'}),
    ],
})
