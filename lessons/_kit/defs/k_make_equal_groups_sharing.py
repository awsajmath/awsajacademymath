"""Kindergarten · Make equal groups - sharing.
Sources: WRM Y1 Summer Block 1 (Multiplication and division) Step 9 teaching slides, worksheet (Joud and Majid share 8
candies, 5 children share 10 grapes, 20 bananas into 5 boxes, 30 counters shared 3 ways), TA pre-teach, true or false
and its Guide D teaching guide (Curriculum Hub). Kindergarten support-block lesson: share by giving 1 to each group at
a time until none are left, then check the groups are equal: “___ shared into ___ equal groups is ___ in each group.”
No ÷ symbol and no number sentences yet. Pictures are our own: things to share above empty plates. Year build yb35."""
from defs._yb35 import (vis, big, fr, choices, TF, w4, wshape, wcmp, wtrack, plates, share, share_h, rows_of, kids, cstack, arrow_pair,
                        mc, fin, N, guide, learn_guide, warm_guide, CNT, SHARE, EQG, wide3)
from defs._k_w11 import tower
import svg as _svgm
from defs._k_picfix import dashbox


def share_boxes(n, k, kind="ball", s=30, per=10, b=84):
    """picture fixes (4 Dec): the things to share on top, k empty boxes below to draw them into."""
    boxes = _svgm.side_by_side(*[dashbox(b, b) for _ in range(k)], gap=16)
    return arrow_pair(rows_of(n, per, kind, s=s, gap=6), boxes).replace('<svg ', '<svg data-write="1" ', 1)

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
        dict(q=f'Count the candies.{vis(rows_of(8, 4, "sweet", s=26, gap=8))}{big("{B}")}', a="8", slide="Count the candies."),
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
        dict(prompt="Share 8 candies between 2 plates. Draw them.", svg=share_h(8, 2, "sweet"),
             work=fr("Each plate has {B} candies."), a="4"),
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
        dict(stars=2, prompt="Share 9 stars into 3 groups.", svg=share_h(9, 3, "star"),
             work=EACH(), a="3"),
        dict(stars=2, prompt="Share 8 counters into 4 groups. How many in each group? Circle it.", svg=plates([0, 0, 0, 0], s=26),
             work=mc(["2", "4", "8"]), a="a) 2"),
        dict(stars=3, prompt="Share 20 balls into 5 boxes. How many in each box?", svg=share_boxes(20, 5, "ball", s=34, per=5, b=70),
             work=fr("{B} in each box"), a="4"),
        dict(stars=3, prompt="Maha shares 10 counters into 2 groups. Maha says it is equal. Circle True or False.", svg=plates([6, 4], "counter", s=28),
             work=TF + fr("Equal is {B} in each group."), a="False. 6 and 4 are not equal. Equal is 5 in each group."),
    ],
    exit=[
        dict(wide=True, prompt="Share 12 counters into 3 groups. Draw them.", svg=share_h(12, 3, "counter"),
             work=fr("12 shared into 3 groups is {B} in each group."), a="4"),
        dict(wide=True, prompt="Share 15 counters into 5 groups.", svg=share_h(15, 5, "counter"),
             work=EACH(), a="3"),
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
    checks=["Count a group: 8 candies.", "Equal groups: 3 and 3 are equal.", "Double 4 is 8 (yesterday)."],
    gate="if a child cannot count a set to 10, count the things first, then share 4 cookies between 2 plates with real objects (instructional assistant pre-teach).",
    vocab=[("share", "give 1 to each group at a time"), ("equal groups", "groups with the same number"), ("each", "every one of the groups")],
    words=["“One for this plate, one for that plate.”", "“Keep going until none are left.”", "“Is it fair? Are the groups equal?”",
           "“How many in each group?”"],
    routine="Deal 1 at a time, cross off each one you share, count 1 group, check the others are the same. Choral, partner, on your own.",
    route=["8 candies, 2 plates: deal 1 to each plate, cross off each candy.", "None left: count 1 plate: 4.", "Check the other plate: 4. “8 shared into 2 equal groups is 4 in each group.”"],
    ido_watch=["<b>Grabs a handful</b>: “One at a time to each plate.”", "<b>Forgets which were shared</b>: “Cross off each candy as you share it.”"],
    talk="Partner A deals the counters one at a time; partner B checks each group. Swap. Both say the stem.",
    wedo_watch=["<b>Says Yes to 3, 2, 3</b>: “Count each plate. Are they all the same?”", "<b>Writes 10</b> for the apples: “How many does ONE child get?”"],
    stuck="Give real counters and paper plates; deal them out, then draw what is on the plates.",
    indep="Check every student's first ★ problem within 2 minutes. Counters and paper plates on the tables. Read each problem aloud.",
    skip="Protect: deal 1 at a time, count 1 group, check equal, with 2 groups. Leave 20 balls and Maha's groups until sharing between 2 is secure.",
    exits=["12 into 3 groups: 4 in each. Shows: deals one to one and reads “in each”.", "15 into 5 groups: 3 in each. Shows: shares between 5 and checks equal."],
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
        N("In this problem we count the candies.", "Count each candy once: 8.", ["Touch each candy.", "Say the last number: 8.", "Write 8."],
          "Frame: “There are 8 candies.”", "Put a counter on each candy.", "Counting a candy twice. Response: “Touch each one once.”", tools=[CNT(8, 4)]),
        N("In this problem we check if the groups are equal.", "3 and 3 are the same, so the groups are equal.",
          ["Count each plate: 3 and 3.", "The same: equal.", "Circle Yes."], "Forced choice: “equal or not equal?”",
          "Pair the counters one to one.", "Circling No. Response: “Count each plate.”", tools=[EQG(2, 3)]),
        N("In this problem we find double 4.", "Double 4 is 4 and 4 more: 8.", ["Show 4 fingers.", "The same again: 4.", "Count all: 8."],
          "Frame: “Double 4 is 8.”", "Two ten frames with 4 each.", "Writing 5. Response: “The same again, not 1 more.”",
          tools=[{"k": "fingers", "n": 8}], stuck="Gate: if counting to 10 is not secure, count and share 4 real cookies first."),
    ],
    "ido": [
        N("In this problem we share 8 candies between 2 plates.", "We give 1 to each plate at a time, so both plates get the same: 4 and 4.",
          ["Give 1 candy to each plate. Cross off 2 candies.", "Again and again until none are left.", "Count 1 plate: 4.", "Check the other plate: 4."],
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
          ["Give 1 cookie to each plate.", "Again until none are left.", "Count 1 plate: 2."], "Frame: “2 on each plate.”",
          "Real counters and 2 plates.", "Writing 4. Response: “How many on ONE plate?”", tell="“One at a time to each plate.”", tools=[SHARE(4, 2)]),
        N("In this problem we share 6 stars.", "1 to each plate at a time: 3 on each plate.",
          ["Give 1 star to each plate.", "Cross off each star you share.", "Count 1 plate: 3."], "Frame: “3 on each plate.”",
          "Real counters and 2 plates.", "4 and 2. Response: “Is it fair?”", tell="“Cross off each star.”", tools=[SHARE(6, 2)]),
        N("In this problem 10 counters are already shared.", "Each group has 5: 10 shared into 2 equal groups is 5 in each group.",
          ["Count 1 group: 5.", "Check the other: 5.", "Write 5."], "Frame: “5 in each group.”",
          "Touch and count each group.", "Writing 10. Response: “How many in ONE group?”", tell="“Count 1 group.”", tools=[EQG(2, 5)]),
        N("In this problem we check if it is shared equally.", "★★ 2, 2 and 2: all the same, so it is equal.",
          ["Count each plate.", "All 2? Yes.", "Circle Yes."], "Frame: “It is equal. Each plate has 2.”",
          "Line the balls up.", "Circling No (3 plates). Response: “Count each plate.”", tell="“Count every plate.”", tools=[EQG(3, 2)]),
        N("In this problem we share 9 stars into 3 groups.", "★★ 1 to each group at a time: 3 in each group.",
          ["Give 1 star to each group.", "Again until none are left.", "Count 1 group: 3."], "Frame: “3 in each group.”",
          "9 counters and 3 plates.", "Writing 9. Response: “How many in ONE group?”", tell="“3 groups: deal to all 3.”", tools=[SHARE(9, 3)]),
        N("In this problem we circle how many are in each group.", "★★ 8 shared into 4 groups is 2 in each group (an assessment format: circle 1 answer).",
          ["Draw 1 dot on each plate, then again.", "Stop at 8 dots.", "Each plate has 2: circle a) 2."], "Read the choices aloud.",
          "8 real counters onto 4 plates.", "Circling 4 (the plates). Response: “How many on ONE plate?”", tell="“Draw dots to share.”", tools=[SHARE(8, 4)]),
        N("In this problem we share 20 balls into 5 boxes.", "★★★ 1 to each box at a time: 4 in each box.",
          ["Draw 5 boxes.", "Give 1 ball to each box, again and again.", "Count 1 box: 4."], "Frame: “4 in each box.”",
          "20 counters, 5 plates.", "Writing 5 (the boxes). Response: “How many IN each box?”", tell="“Cross off each ball.”",
          reveals="Shares a bigger number into 5. Skip if overloaded.", tools=[SHARE(20, 5, "balls")]),
        N("In this problem Maha shares 10 counters.", "★★★ 6 and 4 are not equal. Fair is 5 and 5.",
          ["Count each group: 6 and 4.", "Not the same: circle False.", "Share 10 fairly: 5 in each."], "Frame: “It is not equal. Equal is 5.”",
          "Move 1 counter from 6 to 4.", "Circling True (2 groups). Response: “Same number in each?”", tell="“Equal means the same in each group.”",
          reveals="Checks equal groups. Skip if overloaded.", tools=[SHARE(10, 2)]),
    ],
    "exit": [
        N("In this problem we share 12 counters into 3 groups.", "Deal one to one: 4 in each group.", ["Deal 1 to each plate.", "None left: count 1 plate."],
          "Read the sentence aloud.", "Allow counters; no prompting.", "Writing 12 or 3. Note it for tomorrow.", reveals="Answer 4. Deals one to one and reads “in each”.",
          tools=[SHARE(12, 3)]),
        N("In this problem we share 15 counters into 5 groups.", "1 to each of 5 plates, 3 times: 3 in each.", ["Deal 1 to each plate.", "Again and again.", "Count 1 plate."],
          "Read the problem aloud.", "Allow counters; no prompting.", "Writing 5. Note it for tomorrow.", reveals="Answer 3. Shares between 5 and checks equal.",
          tools=[SHARE(15, 5)]),
    ],
})
wide3(L)

# ---------- Visual / concrete support cards + warm-up wording and tools (QA qw1, 26 Nov additions) ----------
# The notes are plain _gd strings, so each card (_gd(support=...) alone) is added at the end of its note.
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def SH(n, k, thing="counters", groups="plates"):
    e = n // k
    return S([f"Put {k} paper {groups} on the table and {n} {thing} in a pile.", f"Give 1 to each of the {k} {groups}: “one for you, one for you”.",
              "Keep going until none are left.", f"Count 1 of the {groups}: {e}. Check the others: {e}."],
             [f"Draw {k} circles.", f"Cross off 1 {thing[:-1]} and draw 1 dot in each circle. Do it again.", f"Stop when all {n} are crossed off. Count 1 circle: {e}."],
             f"“{n} shared into {k} equal groups is {e} in each group.”", [SHARE(n, k), EQG(k, e)])


def EQ(groups, thing="counters"):
    same = len(set(groups)) == 1
    return S([f"Put {', '.join(map(str, groups))} {thing} on {len(groups)} plates.", "Line each plate's things up in a row, side by side.",
              "Are the rows the same length? " + ("Yes: equal." if same else "No: not equal.")],
             ["Write the number under each plate: " + ", ".join(map(str, groups)) + ".", "Are all the numbers the same? " + ("Yes." if same else "No.")],
             "“Equal means every group has the same number.”", [EQG(len(groups), groups[0]) if same else CNT(sum(groups))])


cards = {
    "prereq": [S(["Put a counter on each candy.", "Slide each counter off as you count: 1 to 8."], ["Cross off each candy as you count it.", "The last number is 8."],
                 "“Touch each one once.”", [CNT(8, 4)]),
               EQ([3, 3]),
               S(["Show 4 fingers on one hand and 4 on the other.", "Count all the fingers: 8."], ["Draw 4 dots and 4 dots.", "Count all: 8."],
                 "“Double 4 is 4 and 4 more: 8.”", [{"k": "fingers", "n": 8}, {"k": "tenframe", "count": 4, "count2": 4, "frames": 2}])],
    "ido": [SH(8, 2, "sweets")],
    "wedo": [SH(6, 3, "counters", "groups"), EQ([3, 2, 3], "apples"), SH(10, 5, "apples", "children"), SH(12, 2, "cookies")],
    "youdo": [SH(4, 2, "cookies"), SH(6, 2, "stars"), EQ([5, 5]), EQ([2, 2, 2], "balls"), SH(9, 3, "stars", "groups"), SH(8, 4),
              SH(20, 5, "balls", "boxes"),
              S(["Put 6 and 4 counters on 2 plates.", "Line them up: 6 is longer. Not equal.", "Move 1 counter from the 6 to the 4: now 5 and 5."],
                ["Write 6 and 4 under the plates: not the same.", "Share 10 fairly: draw 5 dots in each circle."],
                "“6 and 4 are not equal. Equal is 5 in each.”", [SHARE(10, 2), CNT(10, 5)])],
    "exit": [SH(12, 3), SH(15, 5)],
}
for sec, lst in cards.items():
    assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
    for p, c in zip(L[sec], lst):
        p["guide"] = p["guide"] + _gd(support=c)

L["warm4_guides"] = [
    _gd(intro="Count the cubes.", steps=["Touch each cube once.", "Say one number for each cube.", "Write 7."],
        point="The last number we say tells how many.", ell="Frame: “There are 7 cubes.”", tier2="Count real cubes in a tower.",
        watch="Counting a cube twice. Response: “Touch each one once.”", tools=[{"k": "counters", "n": 7}],
        support=S(["Build a tower of 7 cubes.", "Take each cube off as you count it."], ["Put a dot on each cube as you count."], "“Touch, then say the number.”",
                  [{"k": "tenframe", "count": 7}])),
    _gd(intro="Find the square.", steps=["Look at each shape.", "Count the sides: 4 equal sides.", "Circle the square."],
        point="A square has 4 straight sides, all the same length, and 4 corners.", ell="Frame: “This is a square. It has 4 sides.”",
        tier2="Hold a real square block.", watch="Circling the triangle. Response: “Count the sides.”",
        tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"]}],
        support=S(["Feel a square, a circle and a triangle block.", "Count the sides of each."], ["Number the sides of the square: 1, 2, 3, 4."],
                  "“A square has 4 sides the same.”", [{"k": "shapes2d", "shape": "square", "show": ["sides"]}])),
    _gd(intro="Which number is greater: 15 or 18?", steps=["Find 15 and 18 on a number track.", "18 comes later.", "Circle 18."],
        point="The number that comes later when we count is greater.", ell="Frame: “18 is greater than 15.”", tier2="Build both with cube towers.",
        watch="Circling 15. Response: “Which comes later when we count?”", tools=[{"k": "compare", "a": 15, "b": 18}, {"k": "numbertrack", "from": 10, "to": 20}],
        support=S(["Build towers of 15 and 18 cubes.", "Stand them side by side: 18 is taller."], ["Find 15 and 18 on a number track.", "18 is further along."],
                  "“18 comes after 15, so 18 is greater.”", [{"k": "compare", "a": 15, "b": 18}])),
    _gd(intro="What comes after 69?", steps=["Say 67, 68, 69.", "After 9 ones comes a new ten.", "Write 70."], point="After 69 comes 70: the next ten.",
        ell="Frame: “After 69 comes 70.”", tier2="Point along a hundred square.", watch="Writing 610. Response: “6 tens and 10 ones is 7 tens: 70.”",
        tools=[{"k": "hundred", "window": [61, 80], "hide": [70]}],
        support=S(["Lay 6 bundles of 10 straws and 9 straws.", "Add 1 straw: 10 loose straws make a new bundle: 70."], ["On a hundred square, go to 69 and step to the next square: 70."],
                  "“69, then the next ten: 70.”", [{"k": "bundles", "tens": 6, "ones": 9}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Sharing equally is division (3.OA.A.2)."

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Sharing: the total and the number of plates are known, how many on each plate is the "?". Dealing one by one (planned
# sharemat, "one for you, one for you") is the structure; equal groups on plates is the built picture of the page; the
# bar model share is the step to abstract. "Is it fair?" problems: the fair-check mode with the uneven share.
from lessons import set_best, set_support_tools  # noqa: E402
SH = lambda t, g, item="counter", plate="plate": {"k": "sharemat", "mode": "share", "total": t, "groups": g, "item": item, "plate": plate, "answer": t // g}
EQ = lambda t, g, item="counters": {"k": "equalgroups", "groups": g, "each": "?", "total": t, "answer": t // g, "item": item}
BS = lambda t, g, unit=None: dict({"k": "barmodel", "mode": "share", "total": t, "groups": g, "each": "?", "answer": t // g}, **({"unit": unit} if unit else {}))
FAIR = lambda start, item="counter": {"k": "sharemat", "mode": "fair", "start": start, "total": sum(start), "groups": len(start), "item": item}
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 7, "kind": "cube", "layout": "line"}, {"k": "cube", "n": 7}, {"k": "tenframe", "count": 7}],
        [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "compare", "a": 15, "b": 18}, {"k": "cube", "towers": [15, 18]}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 18}],
        [{"k": "hundred", "window": [61, 80], "hide": [70]}, {"k": "bundles", "tens": 6, "ones": 9}, {"k": "numbertrack", "from": 65, "to": 72, "hide": [70], "marker": 69}],
    ],
    "prereq": [
        [{"k": "countmat", "n": 8, "kind": "star", "layout": "array"}, {"k": "counters", "n": 8, "rows": 4}, {"k": "tenframe", "count": 8}],
        [{"k": "equalgroups", "groups": 2, "each": 3, "total": 6, "item": "counters"}, {"k": "matchline", "a": 3, "b": 3, "kind_a": "counter", "kind_b": "counter", "spread": "even"}, {"k": "cube", "towers": [3, 3]}],
        [{"k": "tenframe", "count": 4, "count2": 4}, {"k": "fingers", "n": 8}, {"k": "cube", "towers": [4, 4]}],
    ],
    "ido": [[SH(8, 2, "sweet"), EQ(8, 2, "sweets"), BS(8, 2, "sweets")]],
    "wedo": [
        [SH(6, 3, plate="hoop"), EQ(6, 3), BS(6, 3)],
        [FAIR([3, 2, 3], "apple"), {"k": "counters", "n": 8, "rows": 3}, {"k": "cube", "towers": [3, 2, 3]}],
        [SH(10, 5, "apple", "child"), EQ(10, 5, "apples"), BS(10, 5, "apples")],
        [SH(12, 2, "cookie"), EQ(12, 2, "cookies"), BS(12, 2, "cookies")],
    ],
    "youdo": [
        [SH(4, 2, "cookie"), EQ(4, 2, "cookies"), {"k": "cube", "towers": [2, 2]}],
        [SH(6, 2, "star"), EQ(6, 2, "stars"), {"k": "tenframe", "count": 3, "count2": 3}],
        [SH(10, 2), EQ(10, 2), {"k": "tenframe", "count": 5, "count2": 5}],
        [{"k": "equalgroups", "groups": 3, "each": 2, "total": 6, "item": "balls"}, FAIR([2, 2, 2], "ball"), {"k": "cube", "towers": [2, 2, 2]}],
        [SH(9, 3, "star", "hoop"), EQ(9, 3, "stars"), BS(9, 3)],
        [SH(8, 4), EQ(8, 4), BS(8, 4)],
        [SH(20, 5, "ball", "box"), EQ(20, 5, "balls"), BS(20, 5, "balls")],
        [FAIR([6, 4]), {"k": "cube", "towers": [6, 4]}, BS(10, 2)],
    ],
    "exit": [
        [SH(12, 3), EQ(12, 3), BS(12, 3)],
        [SH(15, 5, plate="hoop"), EQ(15, 5), BS(15, 5)],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "n": 7}, {"k": "countmat", "n": 7, "kind": "cube", "layout": "line"}),
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "shapes2d", "shape": "square", "show": ["sides"]}),
        ({"k": "cube", "towers": [15, 18]}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 15}),
        ({"k": "bundles", "tens": 6, "ones": 9}, {"k": "hundred", "window": [61, 80], "hide": [70]}),
    ],
    "prereq": [({"k": "counters", "n": 8, "rows": 4}, {"k": "countmat", "n": 8, "kind": "star", "layout": "array"}),
               ({"k": "equalgroups", "groups": 2, "each": 3, "total": 6, "item": "counters"}, {"k": "matchline", "a": 3, "b": 3, "kind_a": "counter", "kind_b": "counter", "spread": "even"}),
               ({"k": "fingers", "n": 8}, {"k": "tenframe", "count": 4, "count2": 4})],
    "ido": [(SH(8, 2, "sweet"), EQ(8, 2, "sweets"))],
    "wedo": [(SH(6, 3, plate="hoop"), EQ(6, 3)), (FAIR([3, 2, 3], "apple"), {"k": "cube", "towers": [3, 2, 3]}),
             (SH(10, 5, "apple", "child"), EQ(10, 5, "apples")), (SH(12, 2, "cookie"), EQ(12, 2, "cookies"))],
    "youdo": [(SH(4, 2, "cookie"), EQ(4, 2, "cookies")), (SH(6, 2, "star"), EQ(6, 2, "stars")),
              (FAIR([5, 5]), {"k": "equalgroups", "groups": 2, "each": 5, "total": 10, "item": "counters"}),
              (FAIR([2, 2, 2], "ball"), {"k": "equalgroups", "groups": 3, "each": 2, "total": 6, "item": "balls"}),
              (SH(9, 3, "star", "hoop"), EQ(9, 3, "stars")), (SH(8, 4), EQ(8, 4)), (SH(20, 5, "ball", "box"), EQ(20, 5, "balls")),
              (FAIR([6, 4]), EQ(10, 2))],
    "exit": [(SH(12, 3), EQ(12, 3)), (SH(15, 5, plate="hoop"), EQ(15, 5))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'countmat', 'n': 7, 'kind': 'cube', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the square.', at='middle', correct_when='Points to the square (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'show': ['sides']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[15, 18], answer=18, correct_when='Points to or taps 18: 18', tool={'k': 'compare', 'a': 15, 'b': 18}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[69, 70, 71], answer=70, correct_when='Points to or taps 70: 70', tool={'k': 'hundred', 'window': [61, 80], 'hide': [70]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many candies with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'countmat', 'n': 8, 'kind': 'star', 'layout': 'array'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups equal?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': 6, 'item': 'counters'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 4, 'count2': 4}),
    ],
    "ido": [
        dict(mode='build', prompt='Use counters on the plates to share 8 candies between 2 plates.', correct_when='Builds it: 4', tool={'k': 'sharemat', 'mode': 'share', 'total': 8, 'groups': 2, 'item': 'sweet', 'plate': 'plate', 'answer': 4}),
    ],
    "wedo": [
        dict(mode='build', prompt='Use counters on the plates to share 6 counters into 3 groups.', correct_when='Builds it: 2', tool={'k': 'sharemat', 'mode': 'share', 'total': 6, 'groups': 3, 'item': 'counter', 'plate': 'hoop', 'answer': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it shared equally?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. One plate has 2.', tool={'k': 'sharemat', 'mode': 'fair', 'start': [3, 2, 3], 'total': 8, 'groups': 3, 'item': 'apple'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'sharemat', 'mode': 'share', 'total': 10, 'groups': 5, 'item': 'apple', 'plate': 'child', 'answer': 2}),
        dict(mode='build', prompt='Use counters on the plates to share 12 cookies between 2 plates.', correct_when='Builds it: 6', tool={'k': 'sharemat', 'mode': 'share', 'total': 12, 'groups': 2, 'item': 'cookie', 'plate': 'plate', 'answer': 6}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'sharemat', 'mode': 'share', 'total': 4, 'groups': 2, 'item': 'cookie', 'plate': 'plate', 'answer': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'sharemat', 'mode': 'share', 'total': 6, 'groups': 2, 'item': 'star', 'plate': 'plate', 'answer': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'sharemat', 'mode': 'share', 'total': 10, 'groups': 2, 'item': 'counter', 'plate': 'plate', 'answer': 5}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it shared equally?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. Each plate has 2.', tool={'k': 'equalgroups', 'groups': 3, 'each': 2, 'total': 6, 'item': 'balls'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'sharemat', 'mode': 'share', 'total': 9, 'groups': 3, 'item': 'star', 'plate': 'hoop', 'answer': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): a) 2', tool={'k': 'sharemat', 'mode': 'share', 'total': 8, 'groups': 4, 'item': 'counter', 'plate': 'plate', 'answer': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'sharemat', 'mode': 'share', 'total': 20, 'groups': 5, 'item': 'ball', 'plate': 'box', 'answer': 4}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Maha right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 6 and 4 are not equal. Equal is 5 in each group.', tool={'k': 'sharemat', 'mode': 'fair', 'start': [6, 4], 'total': 10, 'groups': 2, 'item': 'counter'}),
    ],
    "exit": [
        dict(mode='build', prompt='Use counters on the plates to share 12 counters into 3 groups.', correct_when='Builds it: 4', tool={'k': 'sharemat', 'mode': 'share', 'total': 12, 'groups': 3, 'item': 'counter', 'plate': 'plate', 'answer': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'sharemat', 'mode': 'share', 'total': 15, 'groups': 5, 'item': 'counter', 'plate': 'hoop', 'answer': 3}),
    ],
})
