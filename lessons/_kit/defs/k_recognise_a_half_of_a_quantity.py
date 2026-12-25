"""Kindergarten · Recognise a half of a quantity.
Sources: WRM Y1 Summer Block 2 (Fractions) Step 3 teaching slides, worksheet (6 grapes: check off the group that shows
halves; check off the picture with half the counters circled; Jaber: “There are two groups, so each one is half”), TA
pre-teach, true or false and its Guide D teaching guide (Curriculum Hub). Kindergarten support-block lesson: 2 EQUAL
groups make halves; each group is half of the whole. Finding half by sharing is the next step. No ½ symbol.
Pictures are our own: rows of objects with red rings around the groups. Year build yb35."""
from defs._yb35 import (vis, big, fr, choices, TF, w4, wshape, wcmp, plates, rows_of, ringed, abc,
                        fin, N, guide, learn_guide, warm_guide, CNT, EQG, wide3)
from defs._k_w11 import tower

YN = choices(["Yes", "No"])
EACH = lambda n="{B}": fr(f"Each group is half of {n}.")

W4, WARM = w4([
    dict(q=f'Count the cubes.{vis(tower(5, 0, s=36))}{big("{B}")}', a="5", slide="Count the cubes.", strand="Counting", when="fluency"),
    wshape("triangle", ("square", "circle", "tri"), "the triangle (on the right)"),
    wcmp("greater", [12, 21], 21),
    dict(q=f'Complete.{big("Double 4 is {B}")}', a="8", slide="Double 4 is ___", strand="Doubles", when="last week"),
])

L = dict(
    id="K_Recognise_a_half_of_a_quantity", warm_h=30, check_h=48,
    tools=["counters", "equalgroups", "objects", "dotcards"],
    grade="Kindergarten",
    title="Recognize a half of a quantity",
    slug="k-recognise-a-half-of-a-quantity",  # old title "Recognise a half of a quantity" (UK spelling): the slug keeps the live URL
    ican="I can tell when a group is split into halves: 2 equal groups.",
    ccss="",
    wrm="WRM Year 1 · Summer Block 2 · Step 3",
    student_intro="In this lesson we will find halves. 2 equal groups are halves. Each group is half.",
    warm4=W4, warm=WARM, warm_domains=["Counting", "Shape", "Compare", "Doubles"],
    prereq=[
        dict(q=f'Count the apples.{vis(rows_of(5, 5, "apple", s=28, gap=6))}{big("{B}")}', a="5", slide="Count the apples."),
        dict(q=f'Are the groups equal?{vis(plates([3, 2], "counter", s=22, r=40))}{YN}', a="No", slide="Are the 2 groups equal?"),
        dict(q=f'How many groups?{vis(ringed([2, 2], "star", s=30))}{big("{B}")}', a="2", slide="How many groups are circled?"),
    ],
    intro=dict(
        vocab=[("half", "1 of 2 equal groups"), ("equal groups", "groups with the same number"), ("whole", "all of them")],
        svg=ringed([3, 3], "apple", s=56),
        rule="2 equal groups are halves. Each group is half of the whole.",
        stem="There are 2 equal groups. Each group is half of ___.",
    ),
    ido=[
        dict(prompt="Are the groups halves? Circle Yes or No.", svg=ringed([3, 3], "orange", s=54),
             work=YN + EACH(), a="Yes. 3 and 3 are equal. Each group is half of 6."),
    ],
    wedo=[
        dict(prompt="Are the groups halves? Circle Yes or No.", svg=ringed([2, 4], "counter", s=44),
             work=YN, a="No. 2 and 4 are not equal."),
        dict(prompt="Which shows halves? Circle A, B or C.", svg=abc(ringed([1, 5], s=32), ringed([3, 3], s=32), ringed([2, 2, 2], s=32)),
             work=choices(["A", "B", "C"]), a="B: 2 equal groups of 3."),
        dict(prompt="Is half of the stars circled? Circle Yes or No.", svg=ringed([4, 4], "star", s=42, only=[0]),
             work=YN, a="Yes. 4 circled, 4 not circled: equal."),
        dict(prompt="Jaber says: “There are 2 groups, so each one is half.” Is Jaber right?", svg=plates([2, 3], "ball", s=30),
             work=YN, a="No. 2 and 3 are not equal groups."),
    ],
    youdo=[
        dict(stars=1, prompt="Are the groups halves?", svg=ringed([2, 2], "apple", s=48),
             work=YN, a="Yes. 2 and 2 are equal."),
        dict(stars=1, prompt="Are the groups halves?", svg=ringed([1, 3], "counter", s=48),
             work=YN, a="No. 1 and 3 are not equal."),
        dict(stars=1, prompt="Complete.", svg=plates([4, 4], "cookie", s=28),
             work=EACH(), a="8"),
        dict(stars=2, prompt="Which shows halves? Circle A, B or C.", svg=abc(ringed([4, 4], s=26), ringed([5, 3], s=26), ringed([6, 2], s=26)),
             work=choices(["A", "B", "C"]), a="A: 4 and 4."),
        dict(stars=2, prompt="Is half of the counters circled?", svg=ringed([5, 5], "counter", s=34, only=[0]),
             work=YN, a="Yes. 5 and 5."),
        dict(stars=2, prompt="Is half of the counters circled?", svg=ringed([4, 2], "counter", s=40, only=[0]),
             work=YN, a="No. 4 and 2 are not equal."),
        dict(stars=3, prompt="Dana says each plate is half. Is Dana right?", svg=plates([3, 4], "orange", s=28),
             work=YN + fr("The plates have {B} and {B}."), a="No. 3 and 4 are not equal."),
        dict(stars=3, prompt="Circle half of the counters.", svg=rows_of(10, 5, "counter", s=56, write=True),
             work=EACH(10), a="Circle 5. Each group is half of 10."),
    ],
    exit=[
        dict(wide=True, prompt="12 grapes are split into 2 groups of 6. Is each group half?", svg=ringed([6, 6], "counter", s=36, cols=["#7cc16b", "#7cc16b"]),
             work=YN, a="Yes. 2 equal groups of 6."),
        dict(wide=True, prompt="One group has 5. One group has 2. Are they halves?", svg=ringed([5, 2], "counter", s=46),
             work=YN, a="No. The groups are not equal."),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 2 · Step 3 · Recognize a half of a quantity"
L["guide_url"] = "https://drive.google.com/file/d/1fxxK7G5ewyT4Aw0pwnRpO4QR92CXNSFP/view"
L["guide"] = guide(
    one="When a whole group is split into 2 EQUAL groups, each group is half: “There are 2 equal groups. Each group is half of ___.”",
    dnm="2 groups are not always halves: the groups must be EQUAL (3 and 3 are halves; 2 and 4 are not).",
    model="A row of objects with a ring around each group; plates; real counters moved into 2 groups.",
    avoid="The ½ symbol. Finding half by sharing (next step). Calling any 2 groups halves.",
    strands=["counting (fluency)", "shapes (last term)", "compare numbers (last month)", "doubles (last week)"],
    checks=["Count a group: 5 apples.", "Equal or not: 3 and 2 are not equal.", "Count the groups: 2."],
    gate="if “equal groups” is not secure, compare 2 plates of counters one to one first (instructional assistant pre-teach).",
    vocab=[("half", "1 of 2 equal groups"), ("equal groups", "groups with the same number"), ("whole", "all of them")],
    words=["“How many groups are there?”", "“Are the 2 groups equal?”", "“Each group is half of ___.”", "“How do you know?”"],
    routine="Count the groups, count each group, check equal, then say the stem. Choral, partner, on your own.",
    route=["6 oranges in 2 rings: 2 groups.", "Count each: 3 and 3: equal.", "“Each group is half of 6.”"],
    ido_watch=["<b>Says yes to any 2 groups</b>: “Count each group. Are they equal?”", "<b>Miscounts a group</b>: “Touch each one.”"],
    talk="Partner A splits 6 counters into 2 groups; partner B says halves or not halves and why. Swap.",
    wedo_watch=["<b>Agrees with Jaber</b>: “2 groups, yes. Equal groups?”", "<b>Picks C (3 groups)</b>: “Halves means 2 equal groups.”"],
    stuck="Move the counters in the 2 groups into 2 lines, one under the other: are any left without a partner?",
    indep="Check every student's first ★ problem within 2 minutes. Counters on the tables. Read each problem aloud.",
    skip="Protect: 2 groups, equal or not, halves or not. Leave Dana's plates and circling half of 10 until this is secure.",
    exits=["Yes: 6 and 6 are halves. Shows: recognizes half as 2 equal groups.", "No: 5 and 2 are not halves. Shows: justifies with “equal groups”."],
    show="Show 8 counters in groups of 5 and 3: “Dana says each group is half. Is Jaber right? How do you know?”",
    stems="“There are 2 equal groups. Each group is half of ___.” “They are not halves because the groups are not equal.”",
    support="Counters, string rings or hoops, plates, mini whiteboards.",
)
L["warm_guide"] = warm_guide(["counting", "shapes", "compare numbers", "doubles"],
                             "Touch each cube once; trace each shape; find both numbers on a number track; show 4 and 4 on fingers.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will find halves: 2 equal groups.",
    point="Halves are 2 EQUAL groups: 6 apples in groups of 3 and 3, so each group is half of 6. 2 and 4 are not halves.",
    ell="Pre-teach half, equal groups, whole. Gesture: 2 hands level for “equal”. Chorus: “2 equal groups: halves.”",
    student="“There are 2 equal groups. Each group is half of ___.” Rehearse: choral, partner, on your own.",
    tier2="Concrete first: move real counters into 2 groups, line them up one to one, then decide.",
    watch="Students who call any 2 groups halves. Response: “Are the groups equal? Match them up.”")

fin(L, {
    "prereq": [
        N("In this problem we count the apples.", "Count each apple once: 5.", ["Touch each apple.", "Say the last number: 5.", "Write 5."],
          "Frame: “There are 5 apples.”", "Counter on each apple.", "Counting an apple twice. Response: “Touch each one once.”", tools=[CNT(5)]),
        N("In this problem we check if the groups are equal.", "3 and 2 are not the same: not equal.", ["Count each plate: 3 and 2.", "Not the same.", "Circle No."],
          "Forced choice: “equal or not equal?”", "Pair the counters: 1 is left.", "Circling Yes. Response: “Count each plate.”", tools=[CNT(5)]),
        N("In this problem we count the groups.", "Each ring is 1 group: 2 groups.", ["Touch each ring.", "Count: 1, 2.", "Write 2."],
          "Frame: “There are 2 groups.”", "Trace each ring with a finger.", "Writing 4 (the stars). Response: “Count the rings.”",
          tools=[EQG(2, 2)], stuck="Gate: if equal groups are not secure, compare 2 plates one to one first."),
    ],
    "ido": [
        N("In this problem we decide if the groups are halves.", "2 groups of 3: equal, so each group is half of 6.",
          ["Count the groups: 2.", "Count each group: 3 and 3.", "Equal: circle Yes.", "Count them all: 6. Write 6."],
          "Gesture: 2 hands level for equal.", "Move real counters into 2 groups of 3.", "Writing 3 for the whole. Response: “Count them all.”",
          say="“2 groups. Are they equal? Then each group is half.”", student="“There are 2 equal groups. Each group is half of 6.”", tools=[EQG(2, 3)]),
    ],
    "wedo": [
        N("In this problem the groups are 2 and 4.", "2 and 4 are not equal, so they are not halves.", ["Count each group: 2 and 4.", "Not equal.", "Circle No."],
          "Frame: “They are not halves. 2 and 4 are not equal.”", "Line the 2 groups up one to one.", "Circling Yes (2 groups). Response: “Equal groups?”", tools=[CNT(6)]),
        N("In this problem we find the picture that shows halves.", "Only B has 2 equal groups (3 and 3). A is not equal; C has 3 groups.",
          ["Look at A: 1 and 5, not equal.", "Look at B: 3 and 3, equal.", "Look at C: 3 groups.", "Circle B."], "Partners: A checks each row, B says why.",
          "Cover the rows you are not looking at.", "Circling C (all equal). Response: “Halves means 2 groups.”", tools=[EQG(2, 3)]),
        N("In this problem half the stars are circled.", "4 circled and 4 not circled: equal, so half is circled.", ["Count the circled stars: 4.", "Count the others: 4.", "Equal: circle Yes."],
          "Frame: “Half is circled. 4 and 4.”", "Counters on the stars; split them.", "Circling No (only 1 ring). Response: “Count the stars outside the ring.”", tools=[EQG(2, 4)]),
        N("In this problem Jaber says each group is half.", "2 groups, but 2 and 3 are not equal: not halves. Jaber is wrong.",
          ["Count each plate: 2 and 3.", "Not equal.", "Circle No."], "Frame: “Jaber is wrong. 2 and 3 are not equal.”",
          "Pair the balls one to one.", "Circling Yes. Response: “Are the 2 groups equal?”", tools=[CNT(5)]),
    ],
    "youdo": [
        N("In this problem the groups are 2 and 2.", "2 and 2 are equal: halves.", ["Count each group.", "Equal? Yes.", "Circle Yes."],
          "Frame: “2 and 2 are equal.”", "Counters on the apples.", "Circling No. Response: “Count each group.”", tell="“Count each group.”", tools=[EQG(2, 2)]),
        N("In this problem the groups are 1 and 3.", "1 and 3 are not equal: not halves.", ["Count each group.", "Equal? No.", "Circle No."],
          "Frame: “1 and 3 are not equal.”", "Pair them one to one.", "Circling Yes. Response: “Same number in each?”", tell="“2 groups is not enough. Equal?”", tools=[CNT(4)]),
        N("In this problem 2 plates of 4 cookies.", "4 and 4 are equal, so each plate is half of 8.", ["Count each plate: 4.", "Count them all: 8.", "Write 8."],
          "Frame: “Each group is half of 8.”", "Count on from 4.", "Writing 4. Response: “Half of what? Count them all.”", tell="“Count all the cookies.”", tools=[EQG(2, 4)]),
        N("In this problem we find the picture with halves.", "★★ Only A has 2 equal groups (an assessment format: circle 1 answer).",
          ["Count each group in A, B and C.", "Find 2 equal groups.", "Circle A."], "Read A, B, C aloud.",
          "Cover the other rows.", "Circling C (8 counters). Response: “Are 6 and 2 equal?”", tell="“Look for 2 groups that are the same.”", tools=[EQG(2, 4)]),
        N("In this problem 5 counters are circled.", "★★ 5 circled and 5 not: half is circled.", ["Count the circled: 5.", "Count the others: 5.", "Equal: Yes."],
          "Frame: “Half is circled. 5 and 5.”", "Cover the ring; count the rest.", "Circling No. Response: “Count outside the ring.”", tell="“Count both groups.”", tools=[EQG(2, 5)]),
        N("In this problem 4 counters are circled.", "★★ 4 circled and 2 not: not equal, so not half.", ["Count the circled: 4.", "Count the others: 2.", "Not equal: No."],
          "Frame: “Not half. 4 and 2 are not equal.”", "Pair them up.", "Circling Yes. Response: “Equal?”", tell="“Both groups must be the same.”", tools=[CNT(6)]),
        N("In this problem Dana says each plate is half.", "★★★ 3 and 4 are not equal: Dana is wrong.", ["Count each plate: 3 and 4.", "Not equal: circle No.", "Write 3 and 4."],
          "Frame: “3 and 4 are not equal.”", "Pair the oranges.", "Circling Yes. Response: “Is 1 left over?”", tell="“Check equal.”",
          reveals="Justifies with equal groups. Skip if overloaded.", tools=[CNT(7)]),
        N("In this problem we circle half of 10.", "★★★ 5 circled and 5 not: equal groups, so each is half of 10.",
          ["Circle 5 counters.", "Check: 5 left.", "Write 10."], "Frame: “Each group is half of 10.”",
          "Share 10 real counters into 2 groups first.", "Circling 4 or 6. Response: “Are the 2 groups equal?”", tell="“Circle some. Check the rest is the same.”",
          reveals="Makes halves. Skip if overloaded.", tools=[EQG(2, 5)]),
    ],
    "exit": [
        N("In this problem 12 grapes in 2 groups of 6.", "6 and 6 are equal: each is half of 12.", ["Count each group.", "Equal: Yes."],
          "Read the problem aloud.", "No prompting.", "Circling No. Note it for tomorrow.", reveals="Yes. Recognizes half as 2 equal groups.", tools=[EQG(2, 6)]),
        N("In this problem groups of 5 and 2.", "5 and 2 are not equal: not halves.", ["Count each group.", "Not equal: No."],
          "Read the problem aloud.", "No prompting.", "Circling Yes (2 groups). Note it for tomorrow.", reveals="No. Checks the groups are equal.", tools=[CNT(7)]),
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


def H(a, b, thing="counters"):
    """support card: are a and b halves? Line the 2 groups up one to one."""
    eq = a == b
    return S([f"Put {a} {thing} in one hoop and {b} in another.", "Line the 2 groups up, one under the other, 1 to 1.",
              "None left over: equal, halves." if eq else f"{abs(a - b)} left over: not equal, not halves."],
             [f"Write the number under each group: {a} and {b}.", "Draw a line from each one in the top group to one in the bottom group.",
              f"Same number? {'Yes: each group is half of ' + str(a + b) + '.' if eq else 'No: not halves.'}"],
             f"“{a} and {b} are {'equal. Each group is half of ' + str(a + b) if eq else 'not equal, so they are not halves'}.”",
             [EQG(2, a) if eq else CNT(a + b), {"k": "objects", "items": [{"kind": "cube", "n": a, "color": "red"}, {"kind": "cube", "n": b, "color": "blue"}]}])


cards = {
    "prereq": [S(["Put a counter on each apple.", "Slide each one off as you count: 1 to 5."], ["Cross off each apple as you count."], "“Touch each one once.”", [CNT(5)]),
               H(3, 2), S(["Put 2 hoops on the table with 2 stars in each.", "Count the hoops: 1, 2."], ["Trace each ring with a finger.", "Count the rings: 2."],
                          "“Each ring is 1 group.”", [EQG(2, 2)])],
    "ido": [H(3, 3, "oranges")],
    "wedo": [H(2, 4), S(["Build A (1 and 5), B (3 and 3) and C (2, 2 and 2) with counters.", "Which has just 2 groups? A and B.", "Which 2 groups match 1 to 1? B."],
                        ["Write the numbers under each row.", "Find 2 numbers that are the same: B, 3 and 3."], "“Halves: 2 groups, the same number.”", [EQG(2, 3), CNT(6)]),
             H(4, 4, "stars"), H(2, 3, "balls")],
    "youdo": [H(2, 2, "apples"), H(1, 3), H(4, 4, "cookies"),
              S(["Build A (4 and 4), B (5 and 3), C (6 and 2) with cubes.", "Line each pair up 1 to 1.", "Only A has none left over."],
                ["Write the numbers under each row.", "Circle the row where the 2 numbers match: A."], "“4 and 4 are equal: halves.”", [EQG(2, 4), CNT(8)]),
              H(5, 5), H(4, 2), H(3, 4, "oranges"),
              S(["Put 10 counters in a row.", "Share them into 2 hoops: 1 for this hoop, 1 for that hoop.", "Each hoop has 5: half of 10."],
                ["Circle 5 counters.", "Count the ones outside the ring: 5. Equal."], "“5 and 5: each group is half of 10.”", [EQG(2, 5), CNT(10, 5)])],
    "exit": [H(6, 6, "grapes"), H(5, 2)],
}
for sec, lst in cards.items():
    assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
    for p, c in zip(L[sec], lst):
        p["guide"] = p["guide"] + _gd(support=c)

L["warm4_guides"] = [
    _gd(intro="Count the cubes.", steps=["Touch each cube once.", "Say one number for each cube.", "Write 5."],
        point="The last number we say tells how many.", ell="Frame: “There are 5 cubes.”", tier2="Count real cubes in a tower.",
        watch="Counting a cube twice. Response: “Touch each one once.”", tools=[{"k": "counters", "n": 5}],
        support=S(["Build a tower of 5 cubes.", "Take each cube off as you count it."], ["Put a dot on each cube as you count."], "“Touch, then say the number.”",
                  [{"k": "fingers", "n": 5}])),
    _gd(intro="Find the triangle.", steps=["Look at each shape.", "Count the sides: 3.", "Circle the triangle."],
        point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 sides.”",
        tier2="Hold a real triangle block.", watch="Circling the square. Response: “Count the sides.”",
        tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"]}],
        support=S(["Feel a triangle, a square and a circle block.", "Count the sides of each."], ["Trace the triangle. Number its sides 1, 2, 3."],
                  "“A triangle has 3 sides.”", [{"k": "shapes2d", "shape": "triangle", "show": ["sides"]}])),
    _gd(intro="Which number is greater: 12 or 21?", steps=["Find 12 and 21 on a number track.", "21 comes later.", "Circle 21."],
        point="21 is 2 tens and 1 one; 12 is 1 ten and 2 ones. 21 is greater.", ell="Frame: “21 is greater than 12.”", tier2="Build both with bundles of 10.",
        watch="Circling 12 (sees the 2). Response: “How many tens in each?”", tools=[{"k": "compare", "a": 12, "b": 21}, {"k": "numbertrack", "from": 10, "to": 22}],
        support=S(["Build 12 and 21 with bundles of 10 straws and single straws.", "21 has 2 bundles; 12 has 1. 21 is greater."], ["Find 12 and 21 on a number track.", "21 is further along."],
                  "“21 comes after 12, so 21 is greater.”", [{"k": "bundles", "tens": 2, "ones": 1}, {"k": "compare", "a": 12, "b": 21}])),
    _gd(intro="Double 4.", steps=["Show 4 fingers on one hand.", "Show 4 on the other hand.", "Count all: 8.", "Write 8."], point="Double means the same again: 4 and 4.",
        ell="Frame: “Double 4 is 8.”", tier2="Use 2 groups of 4 cubes.", watch="Writing 5 (1 more). Response: “Double means the same again.”",
        tools=[{"k": "fingers", "n": 8}, {"k": "tenframe", "count": 4, "count2": 4, "frames": 2}],
        support=S(["Put 4 counters on one plate and 4 on another.", "Count them all: 8."], ["Draw 4 dots and 4 dots.", "Count all: 8."],
                  "“Double 4 is 4 and 4 more: 8.”", [{"k": "fingers", "n": 8}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Halves are Grade 1 (1.G.A.3, shapes only); a half of a set of objects is later still (3.NF)."

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Halves of a group are 2 EQUAL groups. Equal: the 2 hoops (equal groups, the page's picture), then the two groups
# matched 1 to 1 (planned matchline: none left over), then 2 cube towers the same height. Not equal (Dana's "2 groups"):
# the 1-to-1 match first (one is left over), the towers, and the fair-share mode (planned sharemat) that makes halves.
from lessons import set_best, set_support_tools  # noqa: E402
EG = lambda e: {"k": "equalgroups", "groups": 2, "each": e, "total": 2 * e, "item": "counters"}
ML = lambda a, b, kind="counter": {"k": "matchline", "a": a, "b": b, "kind_a": kind, "kind_b": kind, "spread": "even"}
TW = lambda a, b: {"k": "cube", "towers": [a, b]}
FAIR = lambda a, b: {"k": "sharemat", "mode": "fair", "start": [a, b], "total": a + b, "groups": 2, "item": "counter"}
HALF = lambda t: {"k": "sharemat", "mode": "share", "total": t, "groups": 2, "item": "counter", "answer": t // 2}
YES = lambda e, kind="counter": [EG(e), ML(e, e, kind), TW(e, e)]
NO = lambda a, b, kind="counter": [ML(a, b, kind), TW(a, b), FAIR(a, b)]
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 5, "kind": "cube", "layout": "line"}, {"k": "cube", "n": 5}, {"k": "fingers", "n": 5}],
        [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["triangle", "square"]}],
        [{"k": "bundles", "tens": 2, "ones": 1}, {"k": "compare", "a": 12, "b": 21}, {"k": "numbertrack", "from": 10, "to": 22, "marker": 21}],
        [{"k": "tenframe", "count": 4, "count2": 4}, TW(4, 4), {"k": "fingers", "n": 8}],
    ],
    "prereq": [
        [{"k": "countmat", "n": 5, "kind": "apple", "layout": "line"}, {"k": "objects", "kind": "apple", "n": 5}, {"k": "counters", "n": 5, "rows": 5}],
        NO(3, 2),
        [EG(2), {"k": "objects", "items": [{"kind": "star", "n": 2}, {"kind": "star", "n": 2}]}, {"k": "dotcards", "n": 2, "layout": "dice"}],
    ],
    "ido": [YES(3)],
    "wedo": [
        NO(2, 4),
        [EG(3), {"k": "counters", "n": 6, "rows": 3}, {"k": "matchline", "a": 1, "b": 5, "kind_a": "counter", "kind_b": "counter", "spread": "even"}],
        YES(4, "star"),
        NO(2, 3, "ball"),
    ],
    "youdo": [
        YES(2, "apple"),
        NO(1, 3),
        [EG(4), {"k": "fractionofset", "total": 8, "num": 1, "den": 2, "answer": 4}, TW(4, 4)],
        [EG(4), TW(4, 4), {"k": "cube", "towers": [5, 3]}],
        [EG(5), {"k": "tenframe", "count": 5, "count2": 5}, ML(5, 5)],
        NO(4, 2),
        NO(3, 4),
        [HALF(10), EG(5), {"k": "tenframe", "count": 5, "count2": 5}],
    ],
    "exit": [YES(6), NO(5, 2)],
})
set_support_tools(L, {
    "warm": [
        ({"k": "cube", "n": 5}, {"k": "countmat", "n": 5, "kind": "cube", "layout": "line"}),
        ({"k": "patternblocks", "pieces": ["triangle", "square"]}, {"k": "shapes2d", "shape": "triangle", "show": ["sides"]}),
        ({"k": "bundles", "tens": 2, "ones": 1}, {"k": "numbertrack", "from": 10, "to": 22, "marker": 12}),
        (TW(4, 4), {"k": "dotcards", "n": 8, "layout": "domino", "parts": [4, 4]}),
    ],
    "prereq": [({"k": "counters", "n": 5, "rows": 5}, {"k": "objects", "kind": "apple", "n": 5}), (TW(3, 2), ML(3, 2)), (EG(2), EG(2))],
    "ido": [(TW(3, 3), ML(3, 3))],
    "wedo": [(TW(2, 4), ML(2, 4)), ({"k": "counters", "n": 6, "rows": 3}, EG(3)), (TW(4, 4), ML(4, 4, "star")), (TW(2, 3), ML(2, 3, "ball"))],
    "youdo": [(TW(2, 2), ML(2, 2, "apple")), (TW(1, 3), ML(1, 3)), (TW(4, 4), ML(4, 4)), (TW(4, 4), [ML(4, 4), ML(5, 3)]), (TW(5, 5), ML(5, 5)),
              (TW(4, 2), ML(4, 2)), (TW(3, 4), ML(3, 4)), (HALF(10), EG(5))],
    "exit": [(TW(6, 6), ML(6, 6)), (TW(5, 2), ML(5, 2))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'countmat', 'n': 5, 'kind': 'cube', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the triangle.', at='right', correct_when='Points to the triangle (on the right)', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'triangle'], 'show': ['sides']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[12, 21], answer=21, correct_when='Points to or taps 21: 21', tool={'k': 'bundles', 'tens': 2, 'ones': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 4, 'count2': 4}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'countmat', 'n': 5, 'kind': 'apple', 'layout': 'line'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No', tool={'k': 'matchline', 'a': 3, 'b': 2, 'kind_a': 'counter', 'kind_b': 'counter', 'spread': 'even'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many groups with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'equalgroups', 'groups': 2, 'each': 2, 'total': 4, 'item': 'counters'}),
    ],
    "ido": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups halves?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. 3 and 3 are equal. Each group is half of 6.', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': 6, 'item': 'counters'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups halves?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. 2 and 4 are not equal.', tool={'k': 'matchline', 'a': 2, 'b': 4, 'kind_a': 'counter', 'kind_b': 'counter', 'spread': 'even'}),
        dict(mode='point', prompt='Point to the picture that shows halves.', at=2, correct_when='Points to B: 2 equal groups of 3.', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': 6, 'item': 'counters'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is half of the stars circled?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. 4 circled, 4 not circled: equal.', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'total': 8, 'item': 'counters'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Jaber right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. 2 and 3 are not equal groups.', tool={'k': 'matchline', 'a': 2, 'b': 3, 'kind_a': 'ball', 'kind_b': 'ball', 'spread': 'even'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups halves?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. 2 and 2 are equal.', tool={'k': 'equalgroups', 'groups': 2, 'each': 2, 'total': 4, 'item': 'counters'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups halves?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. 1 and 3 are not equal.', tool={'k': 'matchline', 'a': 1, 'b': 3, 'kind_a': 'counter', 'kind_b': 'counter', 'spread': 'even'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'total': 8, 'item': 'counters'}),
        dict(mode='point', prompt='Point to the picture that shows halves.', at=1, correct_when='Points to A: 4 and 4.', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'total': 8, 'item': 'counters'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is half of the counters circled?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. 5 and 5.', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'total': 10, 'item': 'counters'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is half of the counters circled?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. 4 and 2 are not equal.', tool={'k': 'matchline', 'a': 4, 'b': 2, 'kind_a': 'counter', 'kind_b': 'counter', 'spread': 'even'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Dana right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. 3 and 4 are not equal.', tool={'k': 'matchline', 'a': 3, 'b': 4, 'kind_a': 'counter', 'kind_b': 'counter', 'spread': 'even'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): Circle 5. Each group is half of 10.', tool={'k': 'sharemat', 'mode': 'share', 'total': 10, 'groups': 2, 'item': 'counter', 'answer': 5}),
    ],
    "exit": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is each group half?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. 2 equal groups of 6.', tool={'k': 'equalgroups', 'groups': 2, 'each': 6, 'total': 12, 'item': 'counters'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are they halves?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. The groups are not equal.', tool={'k': 'matchline', 'a': 5, 'b': 2, 'kind_a': 'counter', 'kind_b': 'counter', 'spread': 'even'}),
    ],
})
