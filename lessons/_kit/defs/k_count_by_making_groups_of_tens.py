"""Kindergarten · Count by making groups of tens.
Sources: WRM Y1 Spring Block 3 (Place value within 50) Step 3 teaching slides, worksheet and its Guide D teaching guide.
Counting in ones is slow and easy to lose. Make groups of ten, count the tens (10, 20, 30), then the ones left over:
“There are 3 tens and 4 ones. There are 34 in all.” Numbers within 50; no tens and ones digits yet (next
step). Check that every group really is ten (Omar's group of 9, Reem's ten frames with 8 and 9). Year build yb40 (24 Nov)."""
import svg
from defs._k_w09 import trk
from defs._yb40 import (N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, nc, calc, mc, tf1, frames, frames_grid,
                        loops, rows10, pencil_packs, rods, row, balance, group, named)

GT = "{B} tens and {B} ones"
TOT = "{B} in all"

WARM4 = [
    Wm(wq("Count the stars.", group("star", 7, s=50, per=4), "{B}"), "7", "Count the stars.", "Counting", "fluency"),
    Wm(wq("Circle the triangle.", row(["circle", "triangle", "square"], s=80, gap=30)), "the triangle", "Which shape is the triangle?",
       "Shape", "last term"),
    Wm(wq("Circle the heavier one.", balance("cup", "book", tip="right", s=80, W=330)), "the book",
       "Which is heavier: the cup or the book?", "Mass", "last week"),
    calc("5 − 2 =", "3", "Subtraction", "last month"),
]

import defs._k_picfix as _pf  # noqa: E402

L = dict(
    id="K_Count_by_making_groups_of_tens", warm_h=30, check_h=48,
    tools=["bundles", "tenframe", "counters", "hundred"],
    grade="Kindergarten",
    title="Count by making groups of tens",
    ican="I can make groups of ten. I can count the tens and the ones to find how many in all.",
    ccss="K.NBT.A.1, 1.NBT.A.1",
    wrm="WRM Year 1 · Spring Block 3 · Step 3",
    prereq=[
        dict(q=wq("Count the counters.", tf1(10, cell=44), "{B}"), a="10", slide="Count the counters in the ten frame."),
        dict(q=wq("Count in 10s.", trk([10, 20, 30, None], cell=64, h=60, fs=30)), a="40", slide="Count in 10s: 10, 20, 30, ___"),
        dict(q=wq("Count the balls in the loop.", loops("ball", 1, 0, s=34), "{B}"), a="10", slide="How many balls are in the loop?"),
    ],
    intro=dict(
        vocab=[("ten", "a group of 10"), ("ones", "the ones left over"), ("in all", "how many there are")],
        svg=loops("star", 3, 4, s=30),
        rule="Make groups of ten. Count the tens: 10, 20, 30. Then count on the ones.",
        stem="There are ___ tens and ___ ones. There are ___ in all.",
    ),
    ido=[
        dict(wide=True, prompt="Count the groups of ten. Count the ones.", svg=loops("apple", 4, 2, s=30, gpr=2), work=frs(GT, TOT), a="4; 2; 42",
             notes="4 groups of ten: 10, 20, 30, 40. Then the ones: 41, 42. 42 in all."),
        dict(prompt="Circle groups of ten. Count.", svg=_pf.tenblocks("frog", 23, s=44), work=fr(TOT), a="23",
             notes="Circle each row of 10: 2 groups of ten. 3 more. Count: 10, 20, 21, 22, 23."),
    ],
    wedo=[
        dict(prompt="Each pack has 10 pencils. Count the pencils.", svg=pencil_packs(3, 4, s=1.2), work=fr(TOT), a="34",
             notes="3 packs of ten: 10, 20, 30. 4 loose pencils: 31, 32, 33, 34."),
        dict(wide=True, prompt="Circle groups of ten. Count.", svg=_pf.tenblocks("ball", 41, s=40, per_row=5), work=fr(TOT), a="41",
             notes="4 rows of 10: 10, 20, 30, 40. 1 more: 41."),
        dict(prompt="Fatima has packs. Hamad has loose pencils. Who has more?",
             svg=named([pencil_packs(2, 4, s=1.0), pencil_packs(0, 24, s=0.8)], ["Fatima", "Hamad"], gap=50),
             work=mc(["Fatima", "Hamad", "the same"]), a="c) the same",
             notes="Fatima: 2 tens and 4 more, 24. Hamad: count 24 loose pencils. Same number, a different look."),
        dict(prompt="Omar says: “2 groups of ten and 4 more. That is 24.” Circle True or False.",
             svg=loops("sweet", 2, 4, s=30, sizes=[10, 9], gpr=2), work=TF + fr(TOT), a="False. 23 in all.",
             notes="Count the second group: only 9. So 1 group of ten, 9 more and 4 more: 23."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the groups of ten.", svg=loops("star", 2, 5, s=30, gpr=2), work=fr("{B} tens"), a="2"),
        dict(stars=1, prompt="Count the groups of ten. Write the total.", svg=loops("apple", 3, 0, s=30, gpr=2), work=fr(TOT), a="30"),
        dict(stars=1, prompt="Each pack has 10 pencils. Count the pencils.", svg=pencil_packs(4, 3, s=1.1), work=fr(TOT), a="43"),
        dict(stars=2, prompt="Circle groups of ten. Count.", svg=rows10("frog", 32, s=34), work=fr(TOT), a="32"),
        dict(stars=2, prompt="Circle groups of ten. Circle the number.", svg=rows10("ball", 27, s=34), work=mc(["207", "27", "72"]),
             a="b) 27"),
        dict(stars=2, prompt="Each rod is 10 cubes. Count the cubes.", svg=rods(3, 5, s=22), work=fr(TOT), a="35"),
        dict(stars=3, prompt="Count the counters.", svg=frames_grid([10, 10, 10, 6], cell=34), work=fr(TOT), a="36"),
        dict(stars=3, prompt="Circle the number for 4 groups of ten and 5 more.", work=mc(["405", "45", "54"]), a="b) 45"),
    ],
    exit=[
        dict(wide=True, prompt="Circle groups of ten. Count.", svg=_pf.tenblocks("crayon", 34, s=40, gap=18, per_row=4, zoom=1.45), work=frs(GT, TOT), a="3; 4; 34"),
        dict(wide=True, prompt="Reem says: “2 tens and 4 more. That is 24.” Circle True or False.", svg=frames([8, 9, 4], cell=40),
             work=TF + fr(TOT), a="False. 21 in all."),
    ],
)
L["student_intro"] = "In this lesson we will count big groups. We make groups of ten. Then we count the tens and the ones."
finish_warm(L, WARM4, "Touch each star once; trace each shape with a finger; point to the side that is down; take 2 cubes away from 5.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 3 · Step 3 · Count by making groups of tens"
L["guide_url"] = "https://drive.google.com/file/d/1fnbF_GNOiMnMMjDBEfikVzQu_46oAaAm/view"
L["guide"] = guide(
    one="Grouping into tens is faster and safer than counting in ones: “There are ___ tens and ___ ones. There are ___ in all.”",
    dnm="a group of ten counts as 10, not 1. Count the tens (10, 20, 30), then count on the ones.",
    model="Real objects bundled into groups of ten (straws with a band, cube rods, full ten frames), loose ones beside them.",
    avoid="Writing the number before the groups are made. Tens and ones digits (next step).",
    strands=["counting (fluency)", "shape (last term)", "mass (last week)", "subtraction (last month)"],
    checks=["A full ten frame: 10.", "10, 20, 30, 40.", "A loop of 10 balls: 10."],
    gate="if a child cannot count out 10 reliably, they cannot build a true ten: count 30 cubes into 3 groups of ten first.",
    vocab=[("ten", "a group of 10"), ("ones", "the ones left over"), ("in all", "how many there are")],
    words=["“Is there an easier way to count them?”", "“Count out ten and put them in a group.”",
           "“How many groups of ten? How many more? So how many in all?”"],
    routine="See it, touch it, say it, write it.",
    route=["Count a pile in ones: it is hard to keep track.", "Agree a better way: make groups of ten.",
           "Count out 10, bundle it: “That is 1 ten.” Repeat.", "Count the tens: 10, 20, 30. Then the ones.",
           "Say the stem, then write the total. Then circle tens in pictures."],
    ido_watch=["<b>Says 7 for 3 groups and 4 more:</b> “Each group is ten. Count in tens: 10, 20, 30. Then the ones.”",
               "<b>Writes 304:</b> “3 tens is 30. The 4 goes in place of the 0: 34.”"],
    talk="Partner A circles one group of ten and counts it. Partner B checks it is 10. Swap.",
    wedo_watch=["<b>Agrees with Omar:</b> “Count that group. Is it really ten?”",
                "<b>Says Fatima has more:</b> “Count both. Packed or loose, 24 is 24.”"],
    stuck="Give a smaller pile. Count and bundle one ten together, then hand over the rest.",
    indep="Check every student's first ★ problem within 2 minutes. Keep straws, bands and ten frames on the tables.",
    skip="Protect: make groups of ten, count tens and ones, say the total. Leave Fatima and Hamad and the ★★★ problems until that is secure.",
    exits=["3, 4, 34: groups into tens and reads the total.", "False, 21: checks each group really is ten."],
    show="Show Omar's candies. “Count every group. Is each one really ten?” (No: one has 9. 2 groups of ten is wrong; 23 in all.)",
    stems="“There are ___ tens and ___ ones.” “There are ___ in all.” “Ten ones make one ten.”",
    support="Straws and bands, cubes, ten frames and a tens and ones mat on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: ten, ones, in all.",
                      point="10 things in a group make 1 ten. We count the tens fast: 10, 20, 30. The ones are the things left over.",
                      ell="Bundle 10 straws: “1 ten.” Point to loose straws: “ones.” Sweep both hands: “in all.” Students echo.",
                      student="“There are 3 tens and 4 ones. There are 34 in all.” Rehearse: choral, partner, on your own.",
                      tier2="Count out 10 straws one by one, put a band on: 1 ten. Do it again. Keep the bundles on a tens and ones mat.")

BU = lambda t, o=0: {"k": "bundles", "tens": t, "ones": o}
TF_ = lambda n: {"k": "tenframe", "count": n}
HS = {"k": "hundred", "multiples": 10}
attach(L, {
    "prereq": [
        N("In this problem we count a full ten frame.", "A full ten frame is 10.", ["Touch each counter.", "Count to 10.", "Write 10."],
          "Frame: “There are 10.”", "Count with a finger on each counter.", "Writing 9 (skips one). Response: “Touch each one once.”",
          stuck="Gate: if counting to 10 is not secure, count out 10 cubes together.", tools=[TF_(10)]),
        N("In this problem we count in 10s.", "After 30 comes 40.", ["Say 10, 20, 30.", "Say the next ten.", "Write 40."],
          "Choral count with a clap on each ten.", "Point down the 10s column of a hundred square.", "Writing 31. Response: “Jump a ten.”",
          tools=[HS]),
        N("In this problem we count a group in a loop.", "The loop holds 10 balls: 1 group of ten.", ["Touch each ball.", "Count to 10.", "Write 10."],
          "Frame: “There are 10 in the loop.”", "Put a cube on each ball.", "Writing 1 (one loop). Response: “Count the balls inside.”",
          tools=[{"k": "counters", "n": 10, "rows": 5}]),
    ],
    "ido": [
        N("In this problem we count groups of ten and ones.", "Each loop is 1 ten, so we count in tens, then count on the ones.",
          ["Count the loops in tens: 10, 20, 30, 40.", "Count on the ones: 41, 42.", "Write 4, 2 and 42."],
          "Frame: “There are 4 tens and 2 ones. There are 42 in all.”", "Use 4 bundles of 10 straws and 2 straws.",
          "Writing 6 (4 + 2). Response: “Each loop is ten. Count in tens.”",
          say="“How many groups of ten? How many more?”", student="“There are 42 in all.”", tools=[BU(4, 2)]),
        N("In this problem we make the groups of ten ourselves.", "1 row of 10 frogs is 1 ten. Circle it.",
          ["Count 10 frogs. Circle them.", "Do it again.", "Count: 10, 20, 21, 22, 23.", "Write 23."],
          "Frame: “There are 2 tens and 3 ones.”", "Cover the ones with a hand while you count the tens.",
          "Circling 9 or 11. Response: “Count that group. Is it really ten?”", tools=[BU(2, 3)]),
    ],
    "wedo": [
        N("In this problem we count packs of ten.", "Each pack is 1 ten. Count the packs in tens, then the loose pencils.",
          ["Count the packs: 10, 20, 30.", "Count on: 31, 32, 33, 34.", "Write 34."],
          "Partner A counts the packs, partner B counts on the ones.", "Use real bundles of 10 straws.",
          "Writing 304. Response: “3 tens is 30. The 4 goes where the 0 is: 34.”", tools=[BU(3, 4)]),
        N("In this problem we circle 4 groups of ten.", "4 groups of ten and 1 more is 41.",
          ["Circle a row of 10 balls. Do it 4 times.", "Count in tens: 10, 20, 30, 40.", "Count on: 41."], "Frame: “There are 41 in all.”",
          "Put a finger on each ball as you count a row.", "Writing 14. Response: “Groups of ten first, then the ones.”",
          tools=[BU(4, 1)]),
        N("In this problem we compare packs and loose pencils.", "2 packs and 4 is 24. 24 loose pencils is also 24. Same number.",
          ["Count Fatima's: 10, 20, 21 to 24.", "Count Hamad's: 24.", "Circle the same."], "Frame: “They have the same.”",
          "Bundle Hamad's pencils into tens with bands.", "Circling Hamad (looks like more). Response: “Count both.”",
          reveals="Sees that the look does not change the number. Skip if overloaded.", tools=[BU(2, 4)]),
        N("In this problem we check Omar's groups.", "A group of ten must have 10. One group has 9, so it is not a ten.",
          ["Count each group.", "The second group has 9.", "Circle False.", "Count all: 23."], "Frame: “False. There are 23 in all.”",
          "Recount each group with cubes.", "Circling True. Response: “Count that group. Is it really ten?”", tools=[{"k": "counters", "n": 23}]),
    ],
    "youdo": [
        N("In this problem we count the groups of ten.", "2 loops are 2 tens. 5 stars are left over: they are ones.",
          ["Check each loop has 10.", "Count the loops: 2.", "Write 2."], "Frame: “There are 2 tens and 5 ones.”",
          "Use 2 bundles of 10 and 5 straws.", "Writing 10 and 5. Response: “How many loops?”",
          tell="“Count the loops first. Then the stars outside.”", tools=[BU(2, 5)]),
        N("In this problem we count 3 groups of ten.", "3 tens is 30. No ones left over.", ["Count in tens: 10, 20, 30.", "Write 30."],
          "Frame: “There are 30 in all.”", "Use 3 bundles of 10.", "Writing 3. Response: “Each loop is 10. Count in tens.”",
          tell="“Count in tens.”", tools=[BU(3)]),
        N("In this problem we count packs of 10 pencils.", "4 packs is 40. 3 more is 43.", ["Count the packs: 10, 20, 30, 40.", "Count on: 41, 42, 43.", "Write 43."],
          "Frame: “There are 43 in all.”", "Use 4 bundles and 3 straws.", "Writing 7. Response: “Each pack is ten.”",
          tell="“Count the packs in tens. Then count on.”", tools=[BU(4, 3)]),
        N("In this problem we circle groups of ten.", "3 groups of ten and 2 more: 32.", ["Circle 3 groups of 10.", "Count: 10, 20, 30, 31, 32.", "Write 32."],
          "Frame: “There are 3 tens and 2 ones.”", "Cross off each frog as you count.", "Circling groups of 5. Response: “A group of ten has 10.”",
          tell="“Count 10 before you circle.”", tools=[BU(3, 2)]),
        N("In this problem we circle the number.", "2 groups of ten and 7 more is 27.", ["Circle 2 groups of ten.", "Count on the ones: 27.", "Circle 27."],
          "Forced choice: “27 or 72?”", "Use a tens and ones mat.", "Circling 207. Response: “2 tens is 20. The 7 goes in place of the 0.”",
          tell="“Look out: 207 and 72 are not right.”", tools=[BU(2, 7)]),
        N("In this problem each rod is 10 cubes.", "3 rods are 30. 5 cubes more: 35.", ["Count the rods: 10, 20, 30.", "Count on: 31 to 35.", "Write 35."],
          "Frame: “There are 35 in all.”", "Use real cube rods.", "Writing 8 (3 + 5). Response: “Each rod is ten.”",
          tell="“A rod is 10 cubes.”", tools=[BU(3, 5)]),
        N("In this problem we count full ten frames.", "3 full frames are 30. 6 more: 36.", ["Check each frame: full is 10.", "Count: 10, 20, 30.", "Count on: 31 to 36."],
          "Frame: “There are 36 in all.”", "Use real ten frames and counters.", "Writing 40 (counts the last frame as ten). Response: “Is it full?”",
          tell="“Check each frame. Is it full?”", reveals="Checks a frame is full before counting it as ten. Skip if overloaded.", tools=[BU(3, 6), TF_(6)]),
        N("In this problem there is no picture.", "4 groups of ten is 40. 5 more is 45.", ["Say 10, 20, 30, 40.", "Count on 5: 45.", "Circle 45."],
          "Frame: “4 groups of ten and 5 more is 45.”", "Build it with 4 bundles and 5 straws.", "Circling 405. Response: “4 tens is 40. The 5 goes in place of the 0.”",
          tell="“Build it first if you need to.”", reveals="Groups of ten without a picture. Skip if overloaded.", tools=[BU(4, 5)]),
    ],
    "exit": [
        N("In this problem we circle groups of ten.", "3 groups of ten and 4 more: 34.", ["Circle 3 tens.", "Count on the ones."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 304 or 7. Note it.", reveals="3, 4, 34: groups into tens.", tools=[BU(3, 4)]),
        N("In this problem we check Reem's frames.", "The frames hold 8 and 9: not full, so not tens. 8, 9 and 4 is 21.",
          ["Check each frame.", "Count all: 21."], "Read the question aloud.", "Read aloud.", "Agreeing with Reem. Note it.",
          reveals="Checks a group really is ten.", tools=[{"k": "tenframe", "count": 8, "count2": 9, "frames": 2}, {"k": "counters", "n": 21}]),
    ],
})

# ---------- Visual / concrete support cards + warm-up wording and tools (QA qw1, 26 Nov additions) ----------
from lessons import _gd



def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            kw = dict(getattr(p["guide"], "kw", {}) or {}); kw["support"] = c; p["guide"] = gd(**kw)


def T(t, o, things="straws"):
    """support card: make t tens and o ones from real things."""
    tens = ", ".join(str(10 * i) for i in range(1, t + 1))
    on = ", ".join(str(10 * t + i) for i in range(1, o + 1))
    conc = [f"Count out 10 {things}. Put a band around them: 1 ten.", f"Make {t} bundles like that." if t > 1 else "That is 1 bundle.",
            f"Put {o} loose {things} beside them." if o else "No loose ones.", f"Count the bundles: {tens}." + (f" Count on: {on}." if o else "")]
    vis = [f"Draw {t} long rods (one for each ten).", f"Draw {o} small dots for the ones." if o else "No dots: no ones.",
           f"Write 10 on each rod. Count: {tens}" + (f", then {on}." if o else ".")]
    return S(conc, vis, f"“{t} tens and {o} ones. {10 * t + o} in all.”", [{"k": "bundles", "tens": t, "ones": o}, {"k": "tenframe", "count": 10}])


_support(L, {
    "prereq": [
        S(["Put 1 counter in each square of a ten frame.", "Count as you place them: 1 to 10.", "Every square is full: 10."],
          ["Cross off each counter as you count."], "“A full ten frame is 10.”", [{"k": "tenframe", "count": 10}]),
        S(["Hold up 1 bundle of 10 straws: 10.", "Add a bundle each time: 20, 30.", "One more bundle: 40."],
          ["Draw 4 rods.", "Write 10, 20, 30, 40 under them."], "“Each bundle is 10. Count in 10s.”",
          [{"k": "bundles", "tens": 4, "ones": 0}, {"k": "hundred", "multiples": 10}]),
        S(["Put 10 cubes in a hoop.", "Count each cube as you take it out: 1 to 10."], ["Cross off each ball in the loop as you count."],
          "“The loop holds 10. That is 1 ten.”", [{"k": "counters", "n": 10, "rows": 5}]),
    ],
    "ido": [T(4, 2, "apples"), T(2, 3, "cubes")],
    "wedo": [T(3, 4, "pencils"), T(4, 1, "cubes"),
             S(["Make Fatima's: 2 bundles of 10 straws and 4 straws.", "Give Hamad 24 loose straws.", "Bundle Hamad's straws into tens: 2 tens and 4.", "They match: the same."],
               ["Draw Fatima's 2 rods and 4 dots.", "Ring Hamad's pencils in groups of 10.", "Both: 2 tens and 4 ones, 24."],
               "“Packed or loose, 24 is 24.”", [{"k": "bundles", "tens": 2, "ones": 4}, {"k": "counters", "n": 24}]),
             S(["Count 10 cubes into a cup, then 9 into another.", "Is the second cup a ten? No, 9.", "Add 4 more. Count all: 23."],
               ["Write the number in each loop: 10, 9.", "Only one loop is a ten.", "10, then count on 9 and 4: 23."],
               "“A ten must have 10. Count every group.”", [{"k": "counters", "n": 23}, {"k": "bundles", "tens": 2, "ones": 3}])],
    "youdo": [T(2, 5, "stars"), T(3, 0, "apples"), T(4, 3, "pencils"), T(3, 2, "cubes"), T(2, 7, "cubes"), T(3, 5, "cubes"),
              S(["Fill 3 ten frames: 10 each.", "Put 6 on the last frame.", "Count the full frames: 10, 20, 30. Count on: 31 to 36."],
                ["Draw a ring around each full frame.", "Write 10 on each full frame and 6 on the last.", "10, 20, 30, then 36."],
                "“Only a full frame is a ten.”", [{"k": "bundles", "tens": 3, "ones": 6}, {"k": "tenframe", "count": 6}]),
              T(4, 5, "straws")],
    "exit": [T(3, 4, "crayons"),
             S(["Put 8, 9 and 4 counters on 3 ten frames.", "Is any frame full? No.", "Move counters to fill a frame: 10, then 11 more: 21."],
               ["Write 8, 9, 4 under the frames.", "No frame is full: no tens yet.", "Count all: 21."],
               "“A ten frame is a ten only when it is full.”", [{"k": "tenframe", "count": 8, "count2": 9, "frames": 2}, {"k": "counters", "n": 21}])],
})

L["warm4_guides"] = [
    _gd(intro="Count the stars.", steps=["Touch each star once.", "Say one number for each star.", "Write 7."],
        point="The last number we say tells how many.", ell="Frame: “There are 7 stars.”", tier2="Put a counter on each star.",
        watch="Counting a star twice. Response: “Touch each one once.”", tools=[{"k": "objects", "kind": "star", "n": 7}],
        support=S(["Put 7 counters in a line.", "Move each one as you count it."], ["Cross off each star as you count it."],
                  "“Touch, then say the number.”", [{"k": "counters", "n": 7}])),
    _gd(intro="Find the triangle.", steps=["Look at each shape.", "Count the sides: 3.", "Circle the triangle."],
        point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 sides.”",
        tier2="Hold a real triangle block. Run a finger along each side.", watch="Circling the square. Response: “Count the sides.”",
        tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"]}],
        support=S(["Feel a triangle, a circle and a square block.", "Count the sides of each."], ["Trace the triangle. Number its sides 1, 2, 3."],
                  "“A triangle has 3 sides.”", [{"k": "shapes2d", "shape": "triangle", "show": ["sides"]}])),
    _gd(intro="Which is heavier: the cup or the book?", steps=["Look at the scale.", "The heavy side goes down.", "Circle the book."],
        point="On a balance the heavier object goes down.", ell="Frame: “The book is heavier.” Gesture: hands up and down.",
        tier2="Hold a cup in one hand and a book in the other.", watch="Circling the side that is up. Response: “Heavy goes down.”",
        tools=[{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["teddy"]}],
        support=S(["Hold a cup and a book, one in each hand.", "Which hand goes down? The book: heavier."], ["Point to the low pan.", "Draw a down arrow by the book."],
                  "“The heavier one goes down.”", [{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["teddy"]}])),
    _gd(intro="Take 2 away from 5.", steps=["Show 5 fingers.", "Fold down 2.", "Count what is left: 3.", "Write 3."],
        point="Take away means some go; we count what is left.", ell="Frame: “5 take away 2 is 3.”", tier2="Use 5 real cubes.",
        watch="Writing 7 (adding). Response: “Take away: do we get more or fewer?”",
        tools=[{"k": "fingers", "n": 5}, {"k": "numberline", "from": 0, "to": 5, "jumps": [[5, 4, "−1"], [4, 3, "−1"]]}],
        support=S(["Put 5 cubes in a row.", "Take 2 away.", "Count the cubes left: 3."], ["Draw 5 dots.", "Cross out 2.", "Count the dots left: 3."],
                  "“5, take away 2. How many are left?”", [{"k": "counters", "n": 5}, {"k": "fingers", "n": 5}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "star", "n": 7}, {"k": "countmat", "n": 7, "kind": "star", "layout": "scatter"}, {"k": "tenframe", "count": 7}],
        [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["teddy"]}, {"k": "sorter", "items": ["cup", "teddy"], "groups": ["heavier", "lighter"]}],
        [{"k": "fingers", "n": 5}, {"k": "tenframe", "count": 5}, {"k": "numberline", "from": 1, "to": 6, "labels": "all", "marks": [5], "jumps": [[5, 3, "-2"]]}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 10}, {"k": "dotcards", "n": 10, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 10}],
        [{"k": "hundred", "multiples": 10}, {"k": "numberline", "from": 1, "to": 100, "labels": "all"}],
        [{"k": "counters", "n": 10, "rows": 5}, {"k": "countmat", "n": 10, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 10}],
    ],
    "ido": [
        [{"k": "bundles", "tens": 4, "ones": 2}, {"k": "base10", "a": 42, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 42, "frames": 5}],
        [{"k": "bundles", "tens": 2, "ones": 3}, {"k": "base10", "a": 23, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 23, "frames": 3}],
    ],
    "wedo": [
        [{"k": "bundles", "tens": 3, "ones": 4}, {"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 34, "frames": 4}],
        [{"k": "bundles", "tens": 4, "ones": 1}, {"k": "base10", "a": 41, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 41, "frames": 5}],
        [{"k": "bundles", "tens": 2, "ones": 4}, {"k": "base10", "a": 24, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 24, "frames": 3}],
        [{"k": "numberline", "from": 0, "to": 30, "labels": "all", "marks": [2, 4, 24]}, {"k": "counters", "n": 23}, {"k": "countmat", "n": 23, "kind": "counter", "layout": "line"}],
    ],
    "youdo": [
        [{"k": "bundles", "tens": 2, "ones": 5}, {"k": "base10", "a": 25, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 25, "frames": 3}],
        [{"k": "bundles", "tens": 3, "ones": 0}, {"k": "base10", "a": 30, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 30, "frames": 3}],
        [{"k": "bundles", "tens": 4, "ones": 3}, {"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 43, "frames": 5}],
        [{"k": "bundles", "tens": 3, "ones": 2}, {"k": "base10", "a": 32, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 32, "frames": 4}],
        [{"k": "bundles", "tens": 2, "ones": 7}, {"k": "base10", "a": 27, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 27, "frames": 3}],
        [{"k": "bundles", "tens": 3, "ones": 5}, {"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 35, "frames": 4}],
        [{"k": "bundles", "tens": 3, "ones": 6}, {"k": "base10", "a": 36, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 36, "frames": 4}],
        [{"k": "bundles", "tens": 4, "ones": 5}, {"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 45, "frames": 5}],
    ],
    "exit": [
        [{"k": "bundles", "tens": 3, "ones": 4}, {"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 34, "frames": 4}],
        [{"k": "numberline", "from": 0, "to": 30, "labels": "all", "marks": [2, 4, 24]}, {"k": "tenframe", "count": 8, "count2": 9, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 17}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 7, "kind": "counter", "layout": "line"}, {"k": "objects", "kind": "star", "n": 7}),
        ({"k": "shapes2d", "shapes": ["circle", "triangle", "square"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}),
        ({"k": "scale", "mode": "balance", "left": ["cup"], "right": ["teddy"]}, {"k": "sorter", "items": ["cup", "teddy"], "groups": ["heavier", "lighter"]}),
        ({"k": "cube", "n": 5}, {"k": "dotcards", "n": 5, "layout": "line"}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 1}, {"k": "tenframe", "count": 10}),
        ({"k": "bundles", "tens": 4, "ones": 0}, {"k": "hundred", "multiples": 10}),
        ({"k": "cube", "n": 10}, {"k": "counters", "n": 10, "rows": 5}),
    ],
    "ido": [
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "bundles", "tens": 4, "ones": 2}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "bundles", "tens": 2, "ones": 3}),
    ],
    "wedo": [
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "bundles", "tens": 3, "ones": 4}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "bundles", "tens": 4, "ones": 1}),
        ({"k": "bundles", "tens": 2, "ones": 4}, {"k": "base10", "a": 24, "op": "show", "cols": ["T", "O"]}),
        ({"k": "jug", "scale": False, "jugs": [0.8, 0.3]}, {"k": "numberline", "from": 0, "to": 30, "labels": "all", "marks": [2, 4, 24]}),
    ],
    "youdo": [
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "bundles", "tens": 2, "ones": 5}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "bundles", "tens": 3, "ones": 0}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "bundles", "tens": 4, "ones": 3}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "bundles", "tens": 3, "ones": 2}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "bundles", "tens": 2, "ones": 7}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "bundles", "tens": 3, "ones": 5}),
        ({"k": "tenframe", "count": 30, "frames": 3}, {"k": "bundles", "tens": 3, "ones": 6}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "bundles", "tens": 4, "ones": 5}),
    ],
    "exit": [
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "bundles", "tens": 3, "ones": 4}),
        ({"k": "tenframe", "count": 8}, {"k": "numberline", "from": 0, "to": 30, "labels": "all", "marks": [2, 4, 24]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stars with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'objects', 'kind': 'star', 'n': 7}),
        dict(mode='point', prompt='Point to the triangle.', correct_when='Points to the triangle', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square']}),
        dict(mode='hold_up', card='word', prompt='Show the cup card or the book card.', choices=['cup', 'book'], answer='book', correct_when='Shows book: the book', tool={'k': 'scale', 'mode': 'balance', 'left': ['cup'], 'right': ['teddy']}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'fingers', 'n': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[30, 40, 50], answer=40, correct_when='Shows the 40 card: 40', tool={'k': 'hundred', 'multiples': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show how many balls with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'counters', 'n': 10, 'rows': 5}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[41, 42, 43], answer=42, correct_when='Shows the 42 card: 4; 2; 42', tool={'k': 'bundles', 'tens': 4, 'ones': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[22, 23, 24], answer=23, correct_when='Shows the 23 card: 23', tool={'k': 'bundles', 'tens': 2, 'ones': 3}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[33, 34, 35], answer=34, correct_when='Shows the 34 card: 34', tool={'k': 'bundles', 'tens': 3, 'ones': 4}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[40, 41, 42], answer=41, correct_when='Shows the 41 card: 41', tool={'k': 'bundles', 'tens': 4, 'ones': 1}),
        dict(mode='point', prompt='Point to the answer.', correct_when='Points to c) the same', tool={'k': 'bundles', 'tens': 2, 'ones': 4}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Omar right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 23 in all.', tool={'k': 'numberline', 'from': 0, 'to': 30, 'labels': 'all', 'marks': [2, 4, 24]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'bundles', 'tens': 2, 'ones': 5}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for the total.', choices=[29, 30, 31], answer=30, correct_when='Shows the 30 card: 30', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[42, 43, 44], answer=43, correct_when='Shows the 43 card: 43', tool={'k': 'bundles', 'tens': 4, 'ones': 3}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[31, 32, 33], answer=32, correct_when='Shows the 32 card: 32', tool={'k': 'bundles', 'tens': 3, 'ones': 2}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[26, 27, 28], answer=27, correct_when='Points to or taps 27: b) 27', tool={'k': 'bundles', 'tens': 2, 'ones': 7}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[34, 35, 36], answer=35, correct_when='Shows the 35 card: 35', tool={'k': 'bundles', 'tens': 3, 'ones': 5}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many counters.', choices=[35, 36, 37], answer=36, correct_when='Shows the 36 card: 36', tool={'k': 'bundles', 'tens': 3, 'ones': 6}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[44, 45, 46], answer=45, correct_when='Points to or taps 45: b) 45', tool={'k': 'bundles', 'tens': 4, 'ones': 5}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[33, 34, 35], answer=34, correct_when='Shows the 34 card: 3; 4; 34', tool={'k': 'bundles', 'tens': 3, 'ones': 4}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Reem right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 21 in all.', tool={'k': 'numberline', 'from': 0, 'to': 30, 'labels': 'all', 'marks': [2, 4, 24]}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
_KN = {"apple": "apples", "ball": "balls", "star": "stars"}


def _loops(kind, t, o, stars=None, done=False):
    """the I Do 1 type: t loops of 10 pictures and o loose ones; tens, ones and how many in all. done: the tens and ones line is written."""
    n = 10 * t + o
    work = (fr(f"{t} tens and {o} ones") + fr(TOT)) if done else frs(GT, TOT)
    p = dict(wide=True, prompt="Count the groups of ten. Count the ones.", svg=loops(kind, t, o, s=30, gpr=2), work=work, a=f"{n}" if done else f"{t}; {o}; {n}")
    if stars: p["stars"] = stars
    best = [{"k": "bundles", "tens": t, "ones": o}, {"k": "base10", "a": n, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": n, "frames": t + (1 if o else 0)}]
    tools = ({"k": "bundles", "tens": t, "ones": o}, {"k": "tenframe", "count": n, "frames": t + (1 if o else 0)})
    np = dict(mode='hold_up', card='number', prompt='Hold up the number card for how many in all.', choices=[n - 1, n, n + 1], answer=n,
              correct_when=f'Shows the {n} card: {t} tens and {o} ones, {n} in all', tool={'k': 'bundles', 'tens': t, 'ones': o})
    return p, T(t, o, _KN[kind]), best, tools, np


_TEN = "Reteach the prerequisite: 10 ones make a ten. Count 10 cubes into a cup and say “1 ten”."
_C10 = "Reteach the prerequisite: count in 10s. Hold up a bundle of 10 straws for each count: 10, 20, 30."
_ON = "Reteach the prerequisite: count on from a ten. Say 20, then touch each loose one: 21, 22, 23."
# decision 7: a partly worked We Do 1 (the I Do 1 type): 2 loops of apples and 6 more; “2 tens and 6 ones” is written, students write 26
p, sup, best, tools, np = _loops("apple", 2, 6, done=True)
p["notes"] = "Partly worked: the groups of ten are counted and “2 tens and 6 ones” is written. Students count on and write 26."
add_problem(L, "wedo", p,
            dict(intro="In this problem we finish the last step.", point="2 groups of ten and 6 ones. Count the tens: 10, 20. Count on the ones: 21 to 26.",
                 steps=["Read the first line together: 2 tens and 6 ones.", "Touch each loop: 10, 20. Count on: 21, 22, 23, 24, 25, 26.", "Students write 26."],
                 say="“2 tens and 6 ones. How many in all?”", student="“There are 2 tens and 6 ones. There are 26 in all.”",
                 ell="Frame: “There are ___ in all.”", tier2="Use 2 bundles of 10 straws and 6 straws.", watch="Writing 8 (2 + 6). Response: “Each loop is ten. Count in tens.”",
                 stuck=_ON, tools=[{"k": "bundles", "tens": 2, "ones": 6}]),
            sup, best=best, tools=tools, nopencil=np, at=0)
# decision 7: 3 ★ problems of one type in a row (loops of ten, count the groups): a new 3 tens and 3 ones, then the 2 loop problems
p, sup, best, tools, np = _loops("ball", 3, 3, stars=1)
add_problem(L, "youdo", p,
            dict(intro="In this problem we count the groups of ten and the ones.", point="★ 3 loops are 3 tens. 3 balls are left over: 3 ones. 33 in all.",
                 steps=["Check each loop has 10.", "Count the loops: 10, 20, 30.", "Count on the ones: 31, 32, 33.", "Write 3, 3 and 33."],
                 tell="“Count the tens first. Then count on the ones.”", ell="Frame: “There are 3 tens and 3 ones. There are 33 in all.”",
                 tier2="Use 3 bundles of 10 straws and 3 straws.", watch="Writing 6 (3 + 3). Response: “Each loop is ten. Count in tens.”",
                 stuck=_TEN, tools=[{"k": "bundles", "tens": 3, "ones": 3}]),
            sup, best=best, tools=tools, nopencil=np, at=0)
fill_teacher(L, {
    "prereq": [("“Touch each counter once. How many?”", None), ("“Count in 10s with me: 10, 20, 30 ...”", _C10), ("“Touch each ball once. How many?”", _TEN)],
    "ido": [(None, _TEN), ("“Circle a row of 10. How many more?”", _TEN)],
    "wedo": [(None, None), ("“Each pack is 10. Count the packs in 10s.”", _C10), ("“Circle a row of 10. Count in 10s, then on.”", _TEN),
             ("“Count both. Is packed more than loose?”", "Reteach the prerequisite: the same number in 2 looks. Make 24 as bundles and as loose straws."),
             ("“Count every group. Is each one really ten?”", _TEN)],
    "youdo": [(None, None), (None, _TEN), (None, _C10), (None, _ON), (None, _TEN), (None, "Reteach the prerequisite: tens first. Say the tens, then the ones: 2 tens and 7 ones is 27."),
              (None, "Reteach the prerequisite: a rod is 10. Lay 10 cubes along a rod."), (None, "Reteach the prerequisite: a full ten frame is 10. Fill one with counters."),
              (None, "Reteach the prerequisite: tens first. 4 tens is 40, then 5 more: 45.")],
    "exit": [("“Read it yourself. Circle groups of ten.”", _TEN), ("“Read it yourself. Is each frame a ten?”", "Reteach the prerequisite: a full ten frame is 10. Count each frame.")],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ “loops of ten” problems
