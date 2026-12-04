"""Grade 1 · Count objects to 100 by making 10s (G1 W04).
Sources: WRM Year 2 Autumn Block 1 (Place value) Step 2 teaching slides and its Guide D teaching guide (Curriculum
Hub). Group objects into 10s to count them quickly: count the groups in tens, then count on the ones: “There are ___
groups of 10 and ___ more. The number is ___.” Pictures: straw bundles, circled groups of 10, loose objects to group,
rows of 10 cubes. CCSS test type added (NBT test Q2): count a big picture of single cubes in rows of 10 with a part row.
Test formats practised: 4-option multiple choice, True / False, "Explain". Simplified for Grade 1 (SPED / ELL).
Year build yb73."""
from defs._yb73 import (N, attach, finish_warm, guide, gd, big, fr, frs, wq, Wm, calc, mc, tf_rows, frames, straws,
                        cube_rows, yes_no, lines, BU_T, TF_T, HUN_T)
from defs._yb40 import loops, rows10

TO = "{B} groups of 10"
MORE = "{B} more"
LONG = ("{B} groups of 10 and {B} more", "The number is {B}.")
NUM = "{B} in all"
CUBES = "There are {B} cubes."

WARM4 = [
    calc("10 + 4 =", "14", "Add", "fluency"),
    Wm(fr("20, 30, {B}"), "40", "Count in tens: 20, 30, ___", "Count in tens", "last week"),
    Wm(big("6 + {B} = 10"), "4", "6 + ___ = 10", "Number bonds to 10", "last month"),
    Wm(wq("How many?", frames(10, 3, cell=44)), "13", "How many? A full ten frame and 3.", "Teen numbers", "last term"),
]

L = dict(
    id="G1_Count_objects_to_100_by_making_10s", warm_h=30, check_h=46,
    tools=["bundles", "hundred", "tenframe", "counters"],
    grade="Grade 1",
    title="Count objects to 100 by making 10s",
    ican="I can count objects by making groups of 10.",
    ccss="1.NBT.A.1, 1.NBT.B.2",
    wrm="WRM Year 2 · Autumn Block 1 · Step 2",
    prereq=[
        dict(q=big("10, 20, 30, 40, {B}"), a="50", slide="10, 20, 30, 40, ___"),
        dict(q=wq("How many?", frames(10, 4, cell=44)), a="14", slide="How many? A full ten frame and 4."),
        dict(q=big("3 tens = {B}"), a="30", slide="3 tens = ___"),
    ],
    intro=dict(
        vocab=[("groups of 10", "10 things together"), ("ones", "the things that are not in a group of 10"),
               ("count", "say the numbers in order")],
        svg=straws(4, 3),
        rule="Make groups of 10. Count the groups in tens. Then count on the ones.",
        stem="There are ___ groups of 10 and ___ more. The number is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Count the straws.", svg=straws(3, 6), work=frs(*LONG), a="3 groups of 10 and 6 more. 36.",
             notes="Count the bundles in tens: 10, 20, 30. Count on the loose straws: 31 ... 36."),
        dict(wide=True, prompt="Circle groups of 10. Count.", svg=rows10("apple", 23, s=40, per=8), work=frs(*LONG),
             a="2 groups of 10 and 3 more. 23.", notes="Circle 10 apples, then 10 more. 3 are left: 10, 20, 21, 22, 23."),
    ],
    wedo=[
        dict(prompt="Count the stars.", svg=loops("star", 4, 5, s=40, gpr=2), work=frs(TO, NUM), a="4 groups of 10 and 5 more. 45."),
        dict(prompt="Count the cubes. Write how many.", svg=cube_rows(48), work=fr(CUBES), a="48"),
        dict(prompt="Tiny says: “There are 24 straws.” Is Tiny right? Circle Yes or No.", svg=straws(4, 2, h=120), work=yes_no() + fr(LONG[1]),
             a="No. 4 groups of 10 is 40, and 2 more: 42."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the straws.", svg=straws(2, 7), work=frs(TO, NUM), a="2 groups of 10 and 7 more. 27."),
        dict(stars=1, prompt="Count the stars.", svg=loops("star", 5, 1, s=30, gpr=2), work=frs(TO, NUM), a="5 groups of 10 and 1 more. 51."),
        dict(stars=1, prompt="Count the cubes. Write how many.", svg=cube_rows(35), work=fr(CUBES), a="35"),
        dict(stars=2, prompt="Circle groups of 10. Count.", svg=rows10("ball", 32, s=38, per=8), work=frs(TO, NUM),
             a="3 groups of 10 and 2 more. 32."),
        dict(stars=2, prompt="How many cubes? Circle the answer.", svg=cube_rows(67, s=26), work=mc(["57", "67", "76", "607"]), a="b) 67"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("5 groups of 10 and 3 more is 53.", "8 groups of 10 is 18."),
             a="True. False: 8 groups of 10 is 80."),
        dict(stars=3, prompt="Each bag has 10 dates. There are 6 bags. There are 4 more dates. How many dates are there in all?",
             work=frs(*LONG[:1], "There are {B} dates."), a="6 groups of 10 and 4 more. 64 dates."),
        dict(stars=3, prompt="Ali has 9 groups of 10. Ali has 10 more. Ali says: “That is 910.” Is Ali right? Circle Yes or No. Then write why.",
             work=yes_no() + fr(LONG[1]) + lines(1), a="No. 10 more is 1 more group of 10. 10 groups of 10 is 100."),
    ],
    exit=[
        dict(wide=True, prompt="Count the straws.", svg=straws(5, 4, h=120), work=frs(*LONG), a="5 groups of 10 and 4 more. 54."),
        dict(wide=True, prompt="Count the cubes. Write how many.", svg=cube_rows(46, s=30), work=fr(CUBES), a="46"),
    ],
)
L["student_intro"] = "In this lesson we will count big groups. We make groups of 10 to count fast."
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 1 · Step 2 · Count objects to 100 by making 10s"
L["guide_url"] = "https://drive.google.com/file/d/1db39Zq5O4RHiRqZuKAf948bwG8An_8v_/view"
L["guide"] = guide(
    one="Grouping objects into 10s makes them quick and sure to count: “There are ___ groups of 10 and ___ more. The number is ___.”",
    dnm="Count the groups in TENS (10, 20, 30), not in ones (1, 2, 3). Count the groups first, then the ones, wherever they are.",
    model="Straw bundles (10 straws with a band), circled groups of 10, rows of 10 cubes.",
    avoid="Counting every object in ones; saying “3 groups” as 3; writing 910 for 9 tens and 10.",
    strands=["add (fluency)", "count in tens (last week)", "number bonds to 10 (last month)", "teen numbers (last term)"],
    checks=["10, 20, 30, 40, 50.", "A full ten frame and 4 is 14.", "3 tens = 30."],
    gate="if a student cannot count in tens to 100, stop: count in tens on a hundred square first.",
    vocab=[("groups of 10", "10 things together"), ("ones", "the things not in a group of 10"), ("count", "say the numbers in order")],
    words=["“How many groups of 10?”", "“How many more?”", "“Which was easier to count? Why?”"],
    routine="Make groups of 10 → count the groups in tens → count on the ones → say the number.",
    route=["Loose apples vs groups of 10: which is easier to count?", "Straws: 3 bundles and 6 loose: 10, 20, 30, 31 ... 36.",
           "Circle groups of 10 in a picture, then count.", "We Do 1, partly worked: 4 groups of 10 and 7 more is written; students write 47.", "Rows of 10 cubes: count the full rows in tens, then the part row."],
    ido_watch=["<b>Counts every apple in ones:</b> “Circle 10 first. Then count the groups in tens.”", "<b>Says 3 for 3 bundles:</b> “Each bundle is 10. Count: 10, 20, 30.”"],
    talk="Partner A points to each group and counts in tens. Partner B counts on the ones. Swap.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Count the bundles first. How many groups of 10?”", "<b>Counts the part row as 10:</b> “Is this row full? Count it in ones.”"],
    stuck="Use real straws and bands. Bundle 10, then count the bundles in tens.",
    indep="Check every student's first ★ problem within 2 minutes. Straws, bands and cubes on the tables.",
    skip="Protect: count groups in tens, then the ones (★). Leave the Explain problem until counting is secure.",
    exits=["54. Shows: counts bundles in tens, then the ones.", "46. Shows: counts rows of 10, then the part row."],
    show="Tiny's straws: 2 loose, then 4 bundles. “Tiny says 24. Do you agree? Why?” (4 tens and 2 more: 42.)",
    stems="“There are ___ groups of 10 and ___ more.” “The number is ___.” “I count in tens: 10, 20, 30.”",
    support="Straws and bands, cubes in rods of 10, ten frames, a hundred square.",
)
finish_warm(L, WARM4, "Counters for box 1; a hundred square for box 2; a ten frame for box 3; ten frames for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: groups of 10, ones, count.",
                      point="A group of 10 is 1 ten, so we count the groups 10, 20, 30. That is much faster than counting each one, and we make fewer mistakes.",
                      ell="Hold up a bundle: “a group of 10”. Hold up 1 straw: “1 one”. Choral count in tens. Partner, then alone.",
                      student="“There are 4 groups of 10 and 3 more. The number is 43.”",
                      tier2="Real straws: count 10, put a band on. Then point to each bundle: 10, 20, 30, 40.",
                      watch="Students who count each straw in ones. Response: “This is a group of 10. Count it as 10.”")

attach(L, {
    "prereq": [
        N("In this problem we count in tens.", "Each step is 1 more ten: 40 and 10 more is 50.", ["Say 10, 20, 30, 40.", "1 more ten: 50.", "Write 50."],
          "Choral count in tens.", "Point on a hundred square.", "Writing 41. Response: “We count in tens, not ones.”", tools=[HUN_T(multiples=10)]),
        N("In this problem we count a teen number.", "A full frame is 10. 4 more is 14.", ["Say 10 for the full frame.", "Count on 4: 11, 12, 13, 14."],
          "Frame: “10 and 4 more is ___.”", "Real ten frames.", "Counting all from 1. Response: “The full frame is 10.”", tools=[TF_T(10, 4)]),
        N("In this problem we say tens.", "3 tens is 3 groups of 10: 30.", ["Count in tens: 10, 20, 30."], "Frame: “3 tens = ___.”",
          "3 bundles of straws.", "Writing 3. Response: “3 tens. Count: 10, 20, 30.”",
          stuck="Gate: if counting in tens is not secure, count on a hundred square first.", tools=[BU_T(3, 0)]),
    ],
    "ido": [
        N("In this problem we count straws.", "Each bundle is 10, so we count the bundles in tens. Then we count on the loose ones.",
          ["Point to each bundle: 10, 20, 30.", "Count on the loose: 31 ... 36.", "Say: “3 groups of 10 and 6 more.”", "Write 36."],
          "Point to a bundle. Frame: “This is a group of 10.”", "Real straws and bands.", "Counting all 36 in ones. Response: “Count the bundles in tens.”",
          say="“How many groups of 10?”", tools=[BU_T(3, 6)]),
        N("In this problem we make the groups.", "Loose apples are slow to count. Circle 10, then 10 more: now we count 10, 20, then 21, 22, 23.",
          ["Count 10 apples. Circle them.", "Circle 10 more.", "3 are left.", "10, 20, 21, 22, 23."],
          "Frame: “There are 2 groups of 10 and 3 more.”", "Real counters: make piles of 10 first.",
          "Circling 9 or 11. Response: “Count again: exactly 10.”", say="“Which was easier to count? Why?”", tools=[BU_T(2, 3)]),
    ],
    "wedo": [
        N("In this problem we count circled groups.", "4 groups of 10 is 40; 5 more is 45.", ["Count the loops in tens: 10, 20, 30, 40.", "Count on: 41 ... 45."],
          "Partners count: one the groups, one the ones.", "Point to each loop.", "Writing 9 (4 + 5). Response: “Each loop is 10.”", tools=[BU_T(4, 5)]),
        N("In this problem we count rows of 10 cubes.", "Each full row is 10. 4 rows is 40; the part row has 8: 48.", ["Check: is the row full? 10.", "Count full rows in tens: 10, 20, 30, 40.", "Count the part row: 41 ... 48."],
          "Frame: “There are ___ cubes.”", "Cover the part row with paper first.", "Counting the part row as 10. Response: “Is this row full?”", tools=[BU_T(4, 8)]),
        N("In this problem we check Tiny.", "Tiny counted the loose straws first as tens. 4 bundles is 40, and 2 more: 42.",
          ["Count the bundles in tens: 40.", "Count on the 2 loose: 42.", "Circle No."], "Frame: “I disagree because ___.”",
          "Real straws: 4 bundles and 2 loose.", "Agreeing with Tiny. Response: “Which are the groups of 10?”", tools=[BU_T(4, 2)]),
    ],
    "youdo": [
        N("In this problem we count straws.", "2 bundles is 20; 7 more is 27.", ["10, 20.", "21 ... 27.", "Write 27."], "Frame: “2 groups of 10 and 7 more.”",
          "Real straws.", "Writing 9. Response: “Each bundle is 10.”", tell="“Count the bundles first.”", tools=[BU_T(2, 7)]),
        N("In this problem we count groups of stars.", "5 groups of 10 is 50; 1 more is 51.", ["10, 20, 30, 40, 50.", "51."], "Frame: “5 groups of 10 and 1 more.”",
          "Point to each loop.", "Writing 6. Response: “Count the loops in tens.”", tell="“Count the loops in tens.”", tools=[BU_T(5, 1)]),
        N("In this problem we count cubes.", "3 full rows is 30; the part row has 5: 35.", ["Count full rows: 10, 20, 30.", "Count the part row: 31 ... 35."],
          "Frame: “There are ___ cubes.”", "Cover the part row.", "Counting 4 rows as 40. Response: “Is the last row full?”", tell="“Check if the last row is full.”",
          tools=[BU_T(3, 5)]),
        N("In this problem we make groups of 10.", "Circle 10 balls, 3 times. 2 are left: 32.", ["Circle 10.", "Circle 10, then 10.", "2 left.", "10, 20, 30, 31, 32."],
          "Frame: “3 groups of 10 and 2 more.”", "Cross out each ball as you count.", "Circling groups of 8 (the row). Response: “Count 10 each time.”",
          tell="“Each group has exactly 10.”", tools=[BU_T(3, 2)]),
        N("In this problem we choose the answer.", "6 full rows is 60, and 7 more is 67.", ["Count full rows: 60.", "Count on: 67.", "Circle b)."],
          "Frame: “There are ___ cubes.”", "Point to each row.", "Circling 76 (swaps). Response: “How many full rows? That is the tens.”",
          tell="“Tens first, then ones.”", tools=[BU_T(6, 7)]),
        N("In this problem we check 2 sentences.", "5 groups of 10 and 3 more is 53: true. 8 groups of 10 is 80, not 18.",
          ["Count in tens for each.", "Circle True, then False."], "Frame: “8 groups of 10 is ___.”", "Bundles of straws.",
          "Circling True for 18. Response: “Count 8 groups in tens.”", tell="“Count in tens.”", tools=[BU_T(8, 0)]),
        N("In this problem we count dates.", "Each bag is 10 dates: 6 bags is 60; 4 more is 64.", ["10, 20, 30, 40, 50, 60.", "61 ... 64.", "64 dates."],
          "Pre-teach “bag of 10”. Frame: “There are ___ dates.”", "Bundles for the bags.", "Writing 10. Response: “Each bag has 10.”",
          tell="“1 bag is a group of 10.”", reveals="Groups in a story. Skip if overloaded.", tools=[BU_T(6, 4)]),
        N("In this problem we explain Ali's mistake.", "10 more is 1 more group of 10. 9 groups and 1 group is 10 groups: 100.",
          ["10 more makes 1 more group.", "10 groups of 10.", "Count: 10, 20 ... 100."], "Frame: “Ali is wrong because ___.”",
          "A hundred square: count in tens down the last column.", "Agreeing with Ali. Response: “Count in tens: 10, 20 ... 90, then 10 more?”",
          tell="“10 more makes 1 more group of 10.”", reveals="Knows 10 tens is 100. Skip if overloaded.", tools=[BU_T(9, 10)]),
    ],
    "exit": [
        N("In this problem we count straws.", "5 bundles is 50; 4 more is 54.", ["10, 20, 30, 40, 50, then 51 ... 54."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 9. Note it.", reveals="Counts groups in tens, then ones."),
        N("In this problem we count cubes.", "4 full rows is 40; 6 more is 46.", ["Count rows, then the part row."], "Read the question aloud.",
          "Read aloud.", "Writing 50. Note it.", reveals="Counts rows of 10 and a part row."),
    ],
})

# ---- 26 Nov: visual / concrete support card on every problem, warm-up guides, tools pre-loaded (def-only) ----
from lessons import _gd  # noqa: E402


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sups):
    """rebuild each remembered note (defs._yb18.G) with its support card; give tools to notes that had none."""
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = dict(p["guide"].kw)
            kw["support"] = s
            if not kw.get("tools"): kw["tools"] = s["tools"]
            p["guide"] = gd(**kw)


def G10(t, o, what="straws"):
    """support card for t groups of 10 and o more."""
    n = 10 * t + o
    tens = ", ".join(str(10 * i) for i in range(1, t + 1))
    return S([f"Make {t} bundles of 10 {what} with bands.", f"Put {o} loose {what} next to them.", f"Count the bundles in tens: {tens}.", f"Count on the loose ones to {n}."],
             [f"Draw {t} long sticks and {o} dots.", f"Write {t} in the tens and {o} in the ones."],
             f"“{t} groups of 10 and {o} more. The number is {n}.”", [BU_T(t, o), {"k": "pvchart", "cols": ["T", "O"], "digits": n}])


add_support(L, {
    "prereq": [
        S(["Lay 5 ten rods in a row.", "Touch each one: 10, 20, 30, 40, 50."], ["Draw 5 jumps of 10 on a number line."], "“40 and 1 more ten is 50.”",
          [{"k": "numberline", "from": 0, "to": 50, "step": 10, "jumps": [[i, i + 10, "+10"] for i in range(0, 50, 10)]}]),
        S(["Fill a ten frame with 10 counters.", "Put 4 in a second frame.", "Say 10, then count on: 11, 12, 13, 14."], ["Draw a full ten frame and 4 dots."], "“The full frame is 10. 10 and 4 is 14.”", [TF_T(10, 4)]),
        S(["Make 3 bundles of 10 straws.", "Count in tens: 10, 20, 30."], ["Draw 3 long sticks.", "Write 10, 20, 30 under them."], "“3 tens is 30.”", [BU_T(3, 0)]),
    ],
    "ido": [G10(3, 6), G10(2, 3, "counters")],
    "wedo": [G10(4, 5, "counters"), G10(4, 8, "cubes"), G10(4, 2)],
    "youdo": [G10(2, 7), G10(5, 1, "counters"), G10(3, 5, "cubes"), G10(3, 2, "counters"), G10(6, 7, "cubes"),
              S(["Make 5 bundles and 3 loose straws: 53.", "Make 8 bundles: count in tens to 80."], ["Draw 8 sticks.", "Count 10, 20 ... 80."],
                "“8 groups of 10 is 80, not 18.”", [BU_T(5, 3), BU_T(8, 0)]),
              G10(6, 4, "cubes"),
              S(["Make 9 bundles of 10 straws.", "Add 10 loose straws.", "Put a band on the 10 loose: 1 more bundle.", "Count the bundles: 10 bundles is 100."],
                ["Color the last column of a 100 square: 10, 20 ... 100."], "“10 more makes 1 more group of 10. 10 groups of 10 is 100.”",
                [BU_T(9, 10), HUN_T(multiples=10)])],
    "exit": [G10(5, 4), G10(4, 6, "cubes")],
})

L["warm4_guides"] = [
    _gd(intro="In this box we add 10 and 4.", steps=["Show a full ten frame: 10.", "Add 4 more.", "10 and 4 is 14."],
        point="10 and 4 more is 1 ten and 4 ones, so it is 14.", ell="Frame: “10 + 4 = 14.”", tier2="Give 2 ten frames.",
        watch="Writing 104. Response: “1 ten and 4 ones is 14.”", tools=[TF_T(10, 4)],
        support=S(["Fill a ten frame.", "Put 4 counters in the next frame.", "Count on from 10: 14."], ["Draw a full ten frame and 4 dots."], "“1 ten and 4 ones: 14.”", [TF_T(10, 4)])),
    _gd(intro="In this box we count in tens.", steps=["Read 20, 30.", "Add 1 ten: 40."],
        point="Each step is 1 more ten, so the tens digit goes up by 1.", ell="Choral count in tens.", tier2="Give ten rods.",
        watch="Writing 31. Response: “Count in tens.”", tools=[HUN_T(multiples=10, window=[1, 50])],
        support=S(["Lay 2 ten rods, then 1 more, then 1 more.", "Count: 20, 30, 40."], ["Draw jumps of 10 from 20 to 40."], "“30 and 10 more is 40.”", [BU_T(4, 0)])),
    _gd(intro="In this box we find a bond to 10.", steps=["Put 6 in a ten frame.", "Count the empty squares: 4.", "Write 4."],
        point="6 and the 4 empty squares fill the frame, so 6 + 4 = 10.", ell="Frame: “6 and 4 make 10.”", tier2="Give a ten frame.",
        watch="Writing 16. Response: “How many more to fill the frame?”", tools=[TF_T(6)],
        support=S(["Put 6 counters in a ten frame.", "Fill the gaps with another color.", "Count the new ones: 4."], ["Draw a ten frame with 6 dots.", "Draw dots in the gaps."], "“6 and 4 make 10.”",
                  [TF_T(6), {"k": "partwhole", "whole": 10, "parts": [6, "?"]}])),
    _gd(intro="In this box we count a teen number.", steps=["Say 10 for the full frame.", "Count on 3: 11, 12, 13."],
        point="A full ten frame is 1 ten, so 1 ten and 3 ones is 13.", ell="Frame: “10 and 3 is 13.”", tier2="Give 2 ten frames.",
        watch="Counting from 1. Response: “The full frame is 10.”", tools=[TF_T(10, 3)],
        support=S(["Fill a ten frame and put 3 in the next.", "Say 10, then 11, 12, 13."], ["Draw a full frame and 3 dots."], "“1 ten and 3 ones: 13.”", [TF_T(10, 3)])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "count2": 4}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[10, 14, "+4"]]}, {"k": "partwhole", "whole": "?", "parts": [10, 4], "answer": 14}],
        [{"k": "hundred", "multiples": 10, "window": [1, 50]}, {"k": "bundles", "tens": 4, "ones": 0}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "ends"}],
        [{"k": "tenframe", "count": 6}, {"k": "partwhole", "whole": 10, "parts": [6, "?"]}, {"k": "counters", "n": 6, "rows": 5}],
        [{"k": "tenframe", "count": 10, "count2": 3}, {"k": "partwhole", "whole": 13, "parts": [10, 3]}, {"k": "rekenrek", "beads": 20, "show": 13}],
    ],
    "prereq": [
        [{"k": "hundred", "multiples": 10}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}, {"k": "countingstick", "step": 10, "from": 0}],
        [{"k": "tenframe", "count": 10, "count2": 4}, {"k": "partwhole", "whole": 14, "parts": [10, 4]}, {"k": "rekenrek", "beads": 20, "show": 14}],
        [{"k": "bundles", "tens": 3, "ones": 0}, {"k": "base10", "a": 30, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "shade": [30]}],
    ],
    "ido": [
        [{"k": "bundles", "tens": 3, "ones": 6}, {"k": "base10", "a": 36, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "shade": [36]}],
        [{"k": "bundles", "tens": 2, "ones": 3}, {"k": "base10", "a": 23, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "shade": [23]}],
    ],
    "wedo": [
        [{"k": "bundles", "tens": 4, "ones": 5}, {"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "shade": [45]}],
        [{"k": "bundles", "tens": 4, "ones": 8}, {"k": "base10", "a": 48, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "shade": [48]}],
        [{"k": "bundles", "tens": 4, "ones": 2}, {"k": "base10", "a": 42, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "shade": [42]}],
    ],
    "youdo": [
        [{"k": "bundles", "tens": 2, "ones": 7}, {"k": "base10", "a": 27, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "shade": [27]}],
        [{"k": "bundles", "tens": 5, "ones": 1}, {"k": "base10", "a": 51, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "shade": [51]}],
        [{"k": "bundles", "tens": 3, "ones": 5}, {"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "shade": [35]}],
        [{"k": "bundles", "tens": 3, "ones": 2}, {"k": "base10", "a": 32, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "shade": [32]}],
        [{"k": "bundles", "tens": 6, "ones": 7}, {"k": "base10", "a": 67, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "shade": [67]}],
        [{"k": "bundles", "tens": 8, "ones": 0}, {"k": "base10", "a": 80, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "shade": [80]}],
        [{"k": "bundles", "tens": 6, "ones": 4}, {"k": "base10", "a": 64, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "shade": [64]}],
        [{"k": "bundles", "tens": 9, "ones": 10}, {"k": "base10", "a": 100, "op": "show", "cols": ["H", "T", "O"]}, {"k": "hundred", "multiples": 10}],
    ],
    "exit": [
        [{"k": "bundles", "tens": 5, "ones": 4}, {"k": "base10", "a": 54, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "shade": [54]}],
        [{"k": "bundles", "tens": 4, "ones": 6}, {"k": "base10", "a": 46, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "shade": [46]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "count2": 4}, {"k": "tenframe", "count": 10, "count2": 4, "frames": 2}),
        ({"k": "bundles", "tens": 4, "ones": 0}, {"k": "hundred", "multiples": 10, "window": [1, 50]}),
        ({"k": "tenframe", "count": 6}, {"k": "tenframe", "count": 6, "count2": 4}),
        ({"k": "tenframe", "count": 10, "count2": 3}, {"k": "partwhole", "whole": 13, "parts": [10, 3]}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 50, "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}, {"k": "hundred", "multiples": 10}),
        ({"k": "tenframe", "count": 10, "count2": 4}, {"k": "partwhole", "whole": 14, "parts": [10, 4]}),
        ({"k": "bundles", "tens": 3, "ones": 0}, {"k": "base10", "a": 30, "op": "show", "cols": ["T", "O"]}),
    ],
    "ido": [
        ({"k": "bundles", "tens": 3, "ones": 6}, {"k": "pvchart", "cols": ["T", "O"], "digits": 36}),
        ({"k": "bundles", "tens": 2, "ones": 3}, {"k": "pvchart", "cols": ["T", "O"], "digits": 23}),
    ],
    "wedo": [
        ({"k": "bundles", "tens": 4, "ones": 5}, {"k": "pvchart", "cols": ["T", "O"], "digits": 45}),
        ({"k": "bundles", "tens": 4, "ones": 8}, {"k": "pvchart", "cols": ["T", "O"], "digits": 48}),
        ({"k": "bundles", "tens": 4, "ones": 2}, {"k": "pvchart", "cols": ["T", "O"], "digits": 42}),
    ],
    "youdo": [
        ({"k": "bundles", "tens": 2, "ones": 7}, {"k": "pvchart", "cols": ["T", "O"], "digits": 27}),
        ({"k": "bundles", "tens": 5, "ones": 1}, {"k": "pvchart", "cols": ["T", "O"], "digits": 51}),
        ({"k": "bundles", "tens": 3, "ones": 5}, {"k": "pvchart", "cols": ["T", "O"], "digits": 35}),
        ({"k": "bundles", "tens": 3, "ones": 2}, {"k": "pvchart", "cols": ["T", "O"], "digits": 32}),
        ({"k": "bundles", "tens": 6, "ones": 7}, {"k": "pvchart", "cols": ["T", "O"], "digits": 67}),
        ({"k": "bundles", "tens": 5, "ones": 3}, {"k": "bundles", "tens": 8, "ones": 0}),
        ({"k": "bundles", "tens": 6, "ones": 4}, {"k": "pvchart", "cols": ["T", "O"], "digits": 64}),
        ({"k": "bundles", "tens": 9, "ones": 10}, {"k": "hundred", "multiples": 10}),
    ],
    "exit": [
        ({"k": "bundles", "tens": 5, "ones": 4}, {"k": "pvchart", "cols": ["T", "O"], "digits": 54}),
        ({"k": "bundles", "tens": 4, "ones": 6}, {"k": "pvchart", "cols": ["T", "O"], "digits": 46}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 10 + 4 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'tenframe', 'count': 10, 'count2': 4}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'hundred', 'multiples': 10, 'window': [1, 50]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 10, 'count2': 3}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[49, 50, 51], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'hundred', 'multiples': 10}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'tenframe', 'count': 10, 'count2': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ groups of 10 and ... more.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 groups of 10 and ___ more.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'The number is ___.', 'choices': [35, 36, 37], 'answer': 36, 'card': 'number'}], correct_when='Says 3, 10, 6 and 36 (or holds up the cards): 3 groups of 10 and 6 more. 36.', tool={'k': 'bundles', 'tens': 3, 'ones': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ groups of 10 and ... more.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '2 groups of 10 and ___ more.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': 'The number is ___.', 'choices': [22, 23, 24], 'answer': 23, 'card': 'number'}], correct_when='Says 2, 10, 3 and 23 (or holds up the cards): 2 groups of 10 and 3 more. 23.', tool={'k': 'bundles', 'tens': 2, 'ones': 3}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ groups of 10, ___ in all', correct_when='Says 4, 10, 5 and 45 (or holds up the cards): 4 groups of 10 and 5 more. 45.', tool={'k': 'bundles', 'tens': 4, 'ones': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[47, 48, 49], answer=48, correct_when='Shows 48 (the number cards): 48', tool={'k': 'bundles', 'tens': 4, 'ones': 8}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 4 groups of 10 is 40, and 2 more: 42.', tool={'k': 'bundles', 'tens': 4, 'ones': 2}),
    ],
    "youdo": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ groups of 10, ___ in all', correct_when='Says 2, 10, 7 and 27 (or holds up the cards): 2 groups of 10 and 7 more. 27.', tool={'k': 'bundles', 'tens': 2, 'ones': 7}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ groups of 10, ___ in all', correct_when='Says 5, 10, 1 and 51 (or holds up the cards): 5 groups of 10 and 1 more. 51.', tool={'k': 'bundles', 'tens': 5, 'ones': 1}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'bundles', 'tens': 3, 'ones': 5}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ groups of 10, ___ in all', correct_when='Says 3, 10, 2 and 32 (or holds up the cards): 3 groups of 10 and 2 more. 32.', tool={'k': 'bundles', 'tens': 3, 'ones': 2}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[57, 67, 76, 607], answer=67, correct_when='Points to or taps 67: b) 67', tool={'k': 'bundles', 'tens': 6, 'ones': 7}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. False: 8 groups of 10 is 80.', tool={'k': 'bundles', 'tens': 8, 'ones': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ groups of 10 and ... more.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '6 groups of 10 and ___ more.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': 'There are ___ dates.', 'choices': [63, 64, 65], 'answer': 64, 'card': 'number'}], correct_when='Says 6, 10, 4 and 64 (or holds up the cards): 6 groups of 10 and 4 more. 64 dates.', tool={'k': 'bundles', 'tens': 6, 'ones': 4}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Ali right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 10 more is 1 more group of 10. 10 groups of 10 is 100.', tool={'k': 'bundles', 'tens': 9, 'ones': 10}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ groups of 10 and ... more.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 groups of 10 and ___ more.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': 'The number is ___.', 'choices': [53, 54, 55], 'answer': 54, 'card': 'number'}], correct_when='Says 5, 10, 4 and 54 (or holds up the cards): 5 groups of 10 and 4 more. 54.', tool={'k': 'bundles', 'tens': 5, 'ones': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[45, 46, 47], answer=46, correct_when='Shows 46 (the number cards): 46', tool={'k': 'bundles', 'tens': 4, 'ones': 6}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402


def _str(t, o, first=False):
    """t bundles of 10 straws and o more: best tools, support tools and No writing way."""
    n = 10 * t + o
    np = (dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[n - 1, n, n + 10], answer=n,
               correct_when=f'Shows {n} (the number cards): {n}', tool=BU_T(t, o)) if first else
          dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.',
               steps=[{'prompt': '___ groups of 10.', 'choices': [t - 1, t, t + 1], 'answer': t, 'card': 'fingers'},
                      {'prompt': f'The number is ___.', 'choices': [n - 1, n, n + 1], 'answer': n, 'card': 'number'}],
               correct_when=f'Says {t} and {n} (or holds up the cards): {t} groups of 10 and {o} more. {n}.', tool=BU_T(t, o)))
    return dict(best=[BU_T(t, o), {"k": "base10", "a": n, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "shade": [n]}],
                tools=(BU_T(t, o), {"k": "pvchart", "cols": ["T", "O"], "digits": n}), nopencil=np)


# decision 7: a partly worked We Do 1 (the I Do 1 type): the groups of 10 and the ones are counted; students write the number
add_problem(L, "wedo", dict(wide=True, prompt="Count the straws.", svg=straws(4, 7), work=frs("4 groups of 10 and 7 more", LONG[1]), a="47",
                            notes="Partly worked: the first line is done (4 groups of 10 and 7 more). Students write the number, 47."),
            dict(intro="In this problem we finish the last step.", point="The first line is done: 4 groups of 10 and 7 more. Count the bundles in tens, then count on the loose ones: 47.",
                 steps=["Read the first line together: 4 groups of 10 and 7 more.", "Touch the bundles: 10, 20, 30, 40.", "Count on the loose straws: 41 ... 47.", "Students write 47."],
                 say="“The first line is done. 4 groups of 10 and 7 more. What is the number?”", student="“4 groups of 10 and 7 more. The number is 47.”",
                 ell="Frame: “4 groups of 10 and 7 more. The number is ___.”", tier2="Real straws and bands: build 47 first.",
                 watch="Writing 74 or 11. Response: “Count the bundles in tens first: 10, 20, 30, 40.”",
                 stuck="Reteach the prerequisite: count in tens, then count on in ones. Point to each bundle: 10, 20, 30, 40, then 41, 42 ...",
                 tools=[BU_T(4, 7)]),
            G10(4, 7), at=0, **_str(4, 7, first=True))
# decision 7: 3 ★ "Count the ..." group-of-10 problems in a row (straws 27, new straws 61, stars 51); the cubes problem follows
add_problem(L, "youdo", dict(stars=1, prompt="Count the straws.", svg=straws(6, 1), work=frs(TO, NUM), a="6 groups of 10 and 1 more. 61."),
            dict(intro="In this problem we count straws.", point="★ 6 bundles is 60; 1 more is 61.", steps=["10, 20, 30, 40, 50, 60.", "61.", "Write 6 and 61."],
                 tell="“Count the bundles first.”", ell="Frame: “6 groups of 10 and 1 more.”", tier2="Real straws.",
                 watch="Writing 7. Response: “Each bundle is 10.”", stuck="Reteach the prerequisite: count in tens to 60 on a hundred square, then 1 more.",
                 tools=[BU_T(6, 1)]),
            G10(6, 1), at=1, **_str(6, 1))
_T = "Reteach the prerequisite: count in tens to 100. Point to each bundle and say 10, 20, 30."
_O = "Reteach the prerequisite: count on in ones from a ten. Start at 40, touch each loose one: 41, 42, 43."
_R = "Reteach the prerequisite: a full row is 10. Cover the part row, count the full rows in tens, then uncover it."
_C = "Reteach the prerequisite: make exactly 10. Count 10 counters into a cup, then the next 10."
fill_teacher(L, {
    "prereq": [(None, "Reteach the prerequisite: count in tens on a hundred square: 10, 20, 30, 40, 50."), (None, _O), (None, None)],
    "ido": [(None, _T), (None, _C)],
    "wedo": [(None, None), (None, _T), (None, _R), (None, _T)],
    "youdo": [(None, _T), (None, None), (None, _T), (None, _R), (None, _C), (None, _R), (None, _T), (None, _T),
              (None, "Reteach the prerequisite: 10 groups of 10 is 100. Count in tens down the last column of a hundred square.")],
    "exit": [("“Read it yourself. Count the bundles in tens.”", _T), ("“Read it yourself. Is the last row full?”", _R)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ group-of-10 counting problems
for _p in L["wedo"][1:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits
