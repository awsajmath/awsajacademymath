"""G2 · Divide by 8.
Sources: WRM Y3 Autumn Block 3 (Multiplication and division) Step 13 teaching slides, worksheet, answers, true or
false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). Dividing by 8: share into 8 equal groups or make
groups of 8 (the same answer); arrays of 8 (40 ÷ 8 = 5 and 40 ÷ 5 = 8); bar models; the 8 times-table fact
(5 × 8 = 40, so 40 ÷ 8 = 5); match a story to a bar model; circle the numbers that divide by 8 exactly. Test formats
practiced: circle all that apply, How many groups of 8 can be made from N, true or false, Explain, a 2-step word
problem with its own working grid (work=True). Pictures are our own. Year build yb62."""
from lessons import yes_no, lines
from defs._yb43 import N, attach, finish_warm, guide, gd, fr, frs, wq, Wm, calc, mc, choices, big, numbar, plates, loose, finish36
from defs._yb40 import tf_rows
from defs._yb62 import ring_groups, array, gurl

D = lambda a: big(f"{a} ÷ 8 = {{B}}")
G8 = lambda n: ring_groups(n, 8, r=13, per_row=(n if n <= 3 else (n + 1) // 2))

WARM4 = [
    calc("4 × 10 =", "40", "Multiply", "fluency"),
    calc("20 ÷ 5 =", "4", "Divide", "last week"),
    Wm(wq("How many groups of 2?", ring_groups(4, 2, r=13)) + big("{B} groups"), "4", "How many groups of 2?", "Grouping", "last month"),
    calc("65 + 27 =", "92", "Add", "last term"),
]

L = dict(
    id="G2_Divide_by_8", warm_h=30, check_h=46,
    tools=["equalgroups", "array", "barmodel", "multchart"],
    grade="Grade 2",
    title="Divide by 8",
    ican="I can divide by 8. I can share into 8 groups or make groups of 8.",
    ccss="3.OA.A.2, 3.OA.C.7",
    wrm="WRM Year 3 · Autumn Block 3 · Step 13",
    prereq=[
        dict(q='<p class="big">3 × 8 =</p>', a="24", slide="3 × 8 = ___", calc=True),
        dict(q='<p class="big">12 ÷ 4 =</p>', a="3", slide="12 ÷ 4 = ___", calc=True),
        dict(q='<p class="big">8 + 8 =</p>', a="16", slide="8 + 8 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("divide", "÷: split into equal groups"), ("share", "give the same number to each group"), ("groups of", "how many in each group")],
        svg=G8(2),
        rule="16 ÷ 8 = 2. Make groups of 8: 2 groups. Or share 16 into 8 groups: 2 in each. 2 × 8 = 16.",
        stem="___ shared into 8 equal groups is ___. There are ___ groups of 8 in ___.",
    ),
    ido=[
        dict(prompt="16 flowers. 8 flowers in each vase. How many vases?", svg=G8(2), work=fr("There are {B} vases.") + D(16), a="2; 16 ÷ 8 = 2",
             notes="Groups of 8: ring 8, then 8 more. 2 groups. 16 ÷ 8 = 2."),
        dict(prompt="Share 16 cups onto 8 trays.", svg=ring_groups(8, 2, r=15, per_row=4), work=fr("Each tray has {B} cups.") + D(16), a="2; 16 ÷ 8 = 2",
             notes="Deal 1 to each tray, then again. 2 on each. The same answer as groups of 8."),
        dict(prompt="Use the array.", svg=array(5, 8, r=12, gap=9), work=frs("40 ÷ 8 = {B}", "40 ÷ 5 = {B}"), a="5. 8.",
             notes="5 rows of 8. 40 makes 5 groups of 8, and 5 equal rows of 8."),
    ],
    wedo=[
        dict(prompt="32 coins are shared between 8 people. How many coins does each person get?", svg=loose(32, per=8, r=13), work=fr("{B} coins each") + D(32),
             a="4 coins; 32 ÷ 8 = 4"),
        dict(wide=True, prompt="Complete the bar model.", svg=numbar(8, [None] * 8, whole="24", w=480, h=70, fs=30), work=D(24), a="3 (each part is 3)"),
        dict(prompt="40 kg of potatoes go into 8 kg bags. How many bags?", work=fr("{B} bags") + D(40), a="5 bags; 5 × 8 = 40"),
        dict(prompt="Circle all the numbers that divide by 8 exactly.", work=choices(["23", "28", "32", "64", "65"]), a="32 and 64"),
    ],
    youdo=[
        dict(stars=1, prompt="How many groups of 8?", svg=G8(3), work=D(24), a="3"),
        dict(stars=1, prompt="Share 8 onto 8 plates.", svg=ring_groups(8, 1, r=16, per_row=4), work=D(8), a="1"),
        dict(stars=1, prompt="Use the fact to divide.", work=frs("6 × 8 = 48") + D(48), a="6"),
        dict(stars=2, prompt="Complete the bar model.", svg=numbar(4, ["8"] * 4, whole="32", w=400, h=76, fs=32), work=fr("32 ÷ 8 = {B}") + fr("32 ÷ 4 = {B}"), a="4. 8."),
        dict(stars=2, prompt="How many groups of 8 can you make from 56? Circle 1.", work=mc(["6", "7", "8"]), a="b) 7"),
        dict(stars=2, prompt="72 pencils go into boxes of 8. How many boxes?", work=fr("{B} boxes") + D(72), a="9 boxes"),
        dict(stars=3, wide=True, prompt="Circle True or False for each one.", work=tf_rows("80 ÷ 8 = 10", "36 ÷ 8 = 4", "8 ÷ 8 = 0"),
             a="True. False (36 does not divide by 8 exactly). False (8 ÷ 8 = 1)."),
        dict(stars=3, wide=True, work=True, prompt="A shop has 50 eggs. 2 eggs break. The rest go in boxes of 8. How many boxes?",
             a="50 − 2 = 48; 48 ÷ 8 = 6 boxes"),
    ],
    exit=[
        dict(wide=True, prompt="32 coins are shared between 8 people. How many each?", work=fr("{B} coins each") + D(32), a="4"),
        dict(wide=True, prompt="5 × 8 = 40. Find 40 ÷ 8. Explain.", work=D(40) + lines(1), a="5. 5 groups of 8 make 40."),
    ],
)
L["student_intro"] = "In this lesson we will divide by 8. We share into 8 groups or make groups of 8."
finish_warm(L, WARM4, "Count in 10s on a multiplication chart for box 1; counters in fives for box 2; counters in pairs for box 3; a number line for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 3 · Step 13 · Divide by 8"
L["guide_url"] = gurl("G2", 3, 13)
L["guide"] = guide(
    one="Dividing by 8 shares a total into 8 equal groups or makes groups of 8, and the 8 times-table gives the answer: “5 × 8 = 40, so 40 ÷ 8 = 5.”",
    dnm="say which meaning: share into 8 (how many in each) or groups of 8 (how many groups). Both give the same answer.",
    model="Rings of 8 counters, 8 plates or trays, arrays with rows of 8, bar models split into 8 equal parts.",
    avoid="Remainders (only say “not exactly” for 36). Counting every counter in ones.",
    strands=["multiply (fluency)", "divide by 5 (last week)", "grouping (last month)", "add (last term)"],
    checks=["3 × 8 = 24.", "12 ÷ 4 = 3.", "8 + 8 = 16."],
    gate="if the 8 times-table is not secure, go back to multiply by 8 (count in 8s, double the 4s). Run the instructional assistant pre-teach: 16 cubes in towers of 8.",
    vocab=[("divide", "÷: split into equal groups"), ("share", "give the same number to each group"), ("groups of", "how many in each group")],
    words=["“Share into 8: how many in each?”", "“Groups of 8: how many groups?”", "“Which 8s fact helps?”", "“Does it divide by 8 exactly?”"],
    routine="Say the total and the meaning, ring or deal, count, say the stem, check with the 8 times-table.",
    route=["Groups of 8: 16 flowers, 2 vases.", "Share into 8: 16 cups, 2 on each tray.", "Arrays: 40 ÷ 8 = 5 and 40 ÷ 5 = 8.",
           "Bar models of 24.", "Use 8s facts; check which numbers divide by 8 exactly."],
    ido_watch=["<b>Writes 8 as the answer</b>: “8 is the group size. How many groups?”", "<b>Unequal trays</b>: “Deal 1 at a time to every tray.”"],
    talk="Partner A says an 8s fact (“4 × 8 = 32”). Partner B says the division (“32 ÷ 8 = 4”). Swap.",
    wedo_watch=["<b>Circles 28 or 65</b>: “Count in 8s: 24, 32. Is 28 there?”", "<b>Writes 8 in each bar part</b>: “Is 8 × 8 = 24?”"],
    stuck="Real counters and 8 paper plates. Or cube towers of 8: how many towers?",
    indep="Check every student's first ★ problem within 2 minutes. Counters and a multiplication chart on the tables. Read each question aloud. The ★★★ word problem has grid paper.",
    skip="Protect: both meanings of ÷ 8 and the 8s fact. Leave the true or false and the 2-step problem until ÷ 8 is secure.",
    exits=["32 ÷ 8 = 4 by sharing.", "40 ÷ 8 = 5 from 5 × 8 = 40, with a reason."],
    show="Show 16 in 2 rings of 8 and 16 on 8 plates. “What is the same? What is different?” (Both 16 ÷ 8 = 2.)",
    stems="“___ shared into 8 equal groups is ___.” “There are ___ groups of 8 in ___.” “___ × 8 = ___, so ___ ÷ 8 = ___.”",
    support="Counters, 8 paper plates, cubes, a multiplication chart (read down the 8 column), bar model strips.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: divide, share, groups of.",
                      point="÷ 8 has 2 meanings: share into 8 groups or make groups of 8. 16 ÷ 8 = 2 both ways, because 2 × 8 = 16.",
                      ell="Ring 8 counters: “a group of 8.” Deal onto 8 plates: “share into 8.” Students echo the stems.",
                      student="“There are 2 groups of 8 in 16. 16 ÷ 8 = 2.” Rehearse: choral, partner, on your own.",
                      tier2="Cube towers of 8 first; count the towers; then the number sentence.")

SH = lambda t: {"k": "barmodel", "mode": "share", "total": t, "groups": 8, "each": "?"}
GRP = lambda t: {"k": "barmodel", "mode": "group", "total": t, "each": 8, "groups": "?"}
AR = lambda r: {"k": "array", "rows": r, "cols": 8, "showTotal": True}
MC = {"k": "multchart", "col": 8}
attach(L, {
    "prereq": [
        N("In this problem we multiply by 8.", "3 groups of 8: 24.", ["Count in 8s 3 times.", "Write 24."], "Frame: “3 × 8 = 24.”", "Cube towers of 8.",
          "Writing 11. Response: “3 groups of 8.”", tools=[AR(3)], stuck="Gate: if 8s are not secure, go back to multiply by 8."),
        N("In this problem we divide by 4.", "12 in groups of 4: 3 groups.", ["Count in 4s to 12.", "Count the 4s: 3."], "Frame: “12 ÷ 4 = 3.”", "Counters in fours.",
          "Writing 4. Response: “How many groups?”", tools=[{"k": "equalgroups", "groups": 3, "each": 4}]),
        N("In this problem we add 8 and 8.", "Double 8 is 16.", ["8 and 8.", "Write 16."], "Frame: “8 + 8 = 16.”", "Fingers or cubes.", "Writing 15. Response: “Make 10 first.”",
          tools=[AR(2)]),
    ],
    "ido": [
        N("In this problem flowers go into vases of 8.", "We know the group size (8). 2 groups of 8 make 16, so 16 ÷ 8 = 2.",
          ["16 altogether, 8 in each vase.", "Ring 8, then 8 more.", "Count the groups: 2."], "Frame: “There are 2 groups of 8 in 16.”",
          "2 cube towers of 8.", "Writing 8. Response: “How many vases?”", say="“Groups of 8: how many groups?”", tools=[GRP(16)]),
        N("In this problem we share 16 cups onto 8 trays.", "Deal 1 at a time to 8 trays: 2 on each. The same answer: 16 ÷ 8 = 2.",
          ["16 altogether, 8 trays.", "Deal 1 to each tray, then again.", "Count 1 tray: 2."], "Frame: “16 shared into 8 equal groups is 2.”",
          "8 paper plates and counters.", "Writing 8. Response: “How many on 1 tray?”", say="“Share into 8: how many in each?”", tools=[SH(16)]),
        N("In this problem we use an array.", "5 rows of 8 make 40: 40 ÷ 8 = 5 (groups of 8) and 40 ÷ 5 = 8 (in each row).",
          ["Count the rows: 5.", "Count 1 row: 8.", "40 ÷ 8 = 5; 40 ÷ 5 = 8."], "Frame: “5 × 8 = 40, so 40 ÷ 8 = 5.”", "Cover the rows one by one.",
          "Mixing the 2 answers. Response: “÷ 8: how many rows of 8?”", tools=[AR(5)]),
    ],
    "wedo": [
        N("In this problem coins are shared between 8 people.", "Share into 8: 4 each (4 × 8 = 32).", ["Total 32, 8 people.", "Ring a column of 4 for each person.", "4 each."],
          "Partner talk: “32 shared into 8 is 4.”", "Real counters onto 8 plates.", "Writing 8. Response: “How many does EACH person get?”", tools=[SH(32)]),
        N("In this problem we use a bar model.", "24 in 8 equal parts: 3 each (3 × 8 = 24).", ["The whole: 24.", "8 equal parts.", "Try 3: 3 × 8 = 24."],
          "Frame: “24 ÷ 8 = 3.”", "Deal 24 counters onto the parts.", "Writing 8. Response: “Is 8 × 8 = 24?”", tools=[SH(24)]),
        N("In this problem potatoes go into 8 kg bags.", "Groups of 8 kg: 5 bags (5 × 8 = 40).", ["Total 40 kg.", "8 kg in each bag.", "Count in 8s to 40: 5."],
          "Frame: “40 ÷ 8 = 5.”", "Count in 8s on fingers.", "Writing 8. Response: “How many bags?”", tools=[GRP(40)]),
        N("In this problem we circle numbers that divide by 8.", "Count in 8s: 8, 16, 24, 32 … 64. Only 32 and 64 are 8s numbers.",
          ["Count in 8s.", "Check each number.", "Circle 32 and 64."], "Read: “all” means more than 1.", "Multiplication chart down the 8 column.",
          "Circling 28. Response: “Is 28 in the 8s?”", tools=[MC]),
    ],
    "youdo": [
        N("In this problem we count groups of 8.", "★ Each ring is a group of 8, so counting the rings tells how many 8s are in 24: 3.", ["1. Count the rings.", "2. Write 3."], "Frame: “There are 3 groups of 8 in 24.”",
          "Cube towers.", "Writing 8. Response: “How many rings?”", tell="“Count the groups.”", tools=[GRP(24)]),
        N("In this problem we share 8 onto 8 plates.", "★ 8 shared onto 8 plates gives 1 to each plate, because 1 × 8 = 8.", ["1. Count 1 plate.", "2. Write 1."], "Frame: “8 ÷ 8 = 1.”", "8 plates.", "Writing 8 or 0. Response: “How many on 1 plate?”",
          tell="“Count 1 plate.”", tools=[SH(8)]),
        N("In this problem we use an 8s fact.", "★ Division undoes multiplication: 6 groups of 8 make 48, so 48 has 6 eights.", ["1. Read the fact.", "2. Turn it around.", "3. Write 6."], "Frame: “6 × 8 = 48, so 48 ÷ 8 = 6.”",
          "Multiplication chart.", "Writing 8. Response: “How many 8s?”", tell="“Use the fact.”", tools=[AR(6)]),
        N("In this problem we use a bar model.", "★★ The bar shows 32 as 4 equal parts of 8, so 32 has 4 eights and 32 split into 4 parts is 8 each.", ["1. Count the parts: 4.", "2. Each part: 8.", "3. Write 4 and 8."],
          "Frame: “32 ÷ 8 = 4. 32 ÷ 4 = 8.”", "Cube towers.", "Swapping the answers. Response: “÷ 8: how many 8s?”", tell="“Look at the parts and their size.”", tools=[GRP(32)]),
        N("In this problem we choose the number of groups.", "★★ Groups of 8 from 56: count in 8s to 56; 7 × 8 = 56, so 7 groups (an assessment format: circle 1 answer).", ["1. 7 × 8 = 56.", "2. Circle b."],
          "Read the 3 choices aloud.", "Multiplication chart.", "Circling 8. Response: “8 is the group size.”", tell="“Use the 8s.”", tools=[GRP(56)]),
        N("In this problem pencils go into boxes of 8.", "★★ Each box holds a group of 8, so the boxes are the number of 8s in 72: 9 × 8 = 72, so 9 boxes.", ["1. Count in 8s to 72.", "2. Count the 8s: 9."], "Frame: “There are 9 boxes.”",
          "Multiplication chart.", "Writing 8. Response: “How many boxes?”", tell="“Use the 8s.”", tools=[GRP(72)]),
        N("In this problem we check 3 divisions.", "★★★ Check each with its 8s fact: 10 × 8 = 80 (true); 4 × 8 = 32, not 36 (false); 8 is 1 group of 8, so 8 ÷ 8 = 1 (false).", ["1. Check each with the 8s.", "2. Circle True or False."],
          "Teach True = right, False = not right.", "Multiplication chart.", "Calling 8 ÷ 8 = 0 true. Response: “8 in groups of 8: how many groups?”",
          tell="“Check with the 8s.”", reveals="Checks divisions. Skip if overloaded.", tools=[MC]),
        N("In this problem we solve a 2-step problem.", "★★★ Only the eggs that are left go in boxes, so first 50 − 2 = 48, then 48 ÷ 8 = 6 boxes.", ["Step 1: 50 − 2 = 48.", "Step 2: 48 ÷ 8 = 6.", "Write 6 boxes."],
          "Frame: “First ___. Then ___.”", "Draw boxes of 8 on the grid.", "Dividing 50. Response: “2 eggs break first.”",
          tell="“2 steps: subtract, then divide.”", reveals="Solves a 2-step problem. Skip if overloaded.", tools=[GRP(48)]),
    ],
    "exit": [
        N("In this problem we share 32 between 8.", "Sharing into 8 equal groups: 4 each, because 4 × 8 = 32.", ["Share into 8.", "4 × 8 = 32, so 4 each."], "Read the question aloud.", "Read aloud.", "Writing 8. Note it.", reveals="Sharing meaning of ÷ 8.", tools=[SH(32)]),
        N("In this problem we use 5 × 8 = 40.", "Division undoes multiplication: 5 groups of 8 make 40, so 40 ÷ 8 = 5.", ["Read the fact.", "Turn the fact around: 40 ÷ 8 = 5."], "Read the question aloud.", "Read aloud.", "Writing 8. Note it.", reveals="÷ 8 as the inverse of × 8.", tools=[AR(5)]),
    ],
})
# ---------------------------------------------------------------- 26 Nov: support card on every problem + warm-up guides
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = p["guide"] + _gd(support=s)


def _grp(t, what="cubes"):
    n = t // 8
    return _S([f"Count out {t} {what}.", "Make towers of 8.", f"Count the towers: {n}."],
              [f"Draw {t} dots in rows of 8.", "Ring each row of 8.", f"Count the rings: {n}."],
              f"“How many groups of 8 in {t}? {n} × 8 = {t}.”", [GRP(t), AR(n)])


def _shr(t, what="counters"):
    n = t // 8
    return _S(["Put out 8 paper plates.", f"Deal {t} {what} 1 at a time onto the plates.", f"Count 1 plate: {n}."],
              ["Draw a bar with 8 equal parts.", f"Write {t} over the whole.", f"Try {n} in each part: {n} × 8 = {t}."],
              f"“{t} shared into 8 equal groups is {n} each.”", [SH(t), {"k": "equalgroups", "groups": 8, "each": n, "total": t}])


_add_support(L, {
    "prereq": [
        _S(["Make 3 towers of 8 cubes.", "Count in 8s: 8, 16, 24."], ["Draw 3 rows of 8 dots.", "Count in 8s."], "“3 groups of 8 is 24.”", [AR(3)]),
        _S(["Count out 12 counters.", "Make groups of 4.", "Count the groups: 3."], ["Draw 12 dots.", "Ring 4 at a time.", "3 rings."], "“How many 4s in 12?”",
           [{"k": "equalgroups", "groups": 3, "each": 4, "total": 12}]),
        _S(["Make 8 in a ten frame and 8 in another.", "Move 2 to fill the first frame: 10 and 6.", "16."], ["Draw a number line 0 to 20.", "Jump 8, then 8: 16."],
           "“Double 8 is 16.”", [{"k": "tenframe", "count": 8, "count2": 8, "frames": 2}]),
    ],
    "ido": [_grp(16, "flowers"), _shr(16, "cups"),
            _S(["Build 5 rows of 8 cubes.", "Count the rows: 5 (40 ÷ 8 = 5).", "Count in 1 row: 8 (40 ÷ 5 = 8)."], ["Draw the 5 by 8 array.", "Ring each row of 8."],
               "“5 rows of 8 is 40.”", [AR(5)])],
    "wedo": [_shr(32, "coins"), _shr(24), _grp(40, "cubes (1 cube = 1 kg)"),
             _S(["Build cube towers of 8 and count in 8s: 8, 16, 24, 32 ... 64.", "Is each number in the count?", "Circle 32 and 64."],
                ["Shade the 8s on a hundred square.", "Check 23, 28, 32, 64, 65."], "“8s numbers: 8, 16, 24, 32, 40, 48, 56, 64.”",
                [MC, {"k": "hundred", "multiples": 8, "window": [1, 70]}])],
    "youdo": [_grp(24), _shr(8),
              _S(["Make 6 towers of 8: 48.", "Count the towers: 6."], ["Draw 6 rows of 8 dots.", "48 has 6 rows of 8."], "“6 × 8 = 48, so 48 ÷ 8 = 6.”", [AR(6), GRP(48)]),
              _S(["Make 4 towers of 8 cubes: 32.", "Count the towers: 4.", "Count the cubes in 1 tower: 8."], ["Draw the bar: 4 parts of 8.", "4 parts: 32 ÷ 4 = 8. 8 in each: 32 ÷ 8 = 4."],
                 "“4 eights make 32.”", [GRP(32), {"k": "barmodel", "mode": "share", "total": 32, "groups": 4, "each": "?"}]),
              _grp(56), _grp(72, "pencils"),
              _S(["Make 80 in towers of 8: 10 towers.", "Try 36 in towers of 8: 4 towers and 4 left over.", "Put 8 in a tower of 8: 1 tower."],
                 ["Count in 8s on a number line to 80.", "36 is not on the 8s jumps."], "“Check with an 8s fact.”", [MC, {"k": "numberline", "from": 0, "to": 80, "step": 8, "labels": "all"}]),
              _S(["Count out 50 cubes. Take away 2: 48.", "Make towers of 8.", "Count the towers: 6."], ["Bar: 50 − 2 = 48.", "Bar of 48 in parts of 8: 6 parts."],
                 "“First take the broken eggs away. Then make groups of 8.”", [{"k": "barmodel", "mode": "partwhole", "whole": 50, "parts": [2, "?"], "answer": 48}, GRP(48)])],
    "exit": [_shr(32, "coins"),
             _S(["Make 5 towers of 8: 40.", "Count the towers: 5."], ["Draw 5 rows of 8.", "40 has 5 eights."], "“5 × 8 = 40, so 40 ÷ 8 = 5.”", [AR(5)])],
})

L["warm4_guides"] = [
    _gd(intro="Box 1: we multiply 4 by 10.", steps=["4 × 10 is 4 groups of 10.", "Count in 10s: 10, 20, 30, 40.", "Write 40."], point="4 groups of 10 is 4 tens: 40.",
        ell="Frame: “4 groups of 10 is ___.”", tier2="Use 4 tens rods.", watch="Writing 14 (adds). Response: “× means groups.”",
        tools=[{"k": "bundles", "tens": 4, "ones": 0}, {"k": "array", "rows": 4, "cols": 10}],
        support=_S(["Lay out 4 tens rods.", "Count in 10s: 40."], ["Draw 4 bars of 10.", "Count in 10s."], "“4 tens is 40.”", [{"k": "bundles", "tens": 4, "ones": 0}])),
    _gd(intro="Box 2: we divide 20 by 5.", steps=["Make groups of 5 from 20.", "Count the groups: 4.", "Write 4."], point="20 ÷ 5 asks how many 5s make 20: 4 × 5 = 20.",
        ell="Frame: “20 ÷ 5 = ___.”", tier2="Count in 5s on fingers.", watch="Writing 5. Response: “How many groups?”",
        tools=[{"k": "barmodel", "mode": "group", "total": 20, "each": 5, "groups": "?"}],
        support=_S(["Count out 20 counters.", "Make groups of 5.", "Count the groups: 4."], ["Draw 20 dots in rows of 5.", "Count the rows: 4."], "“How many 5s in 20?”",
                   [{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}])),
    _gd(intro="Box 3: we count groups of 2.", steps=["Touch each ring.", "Count: 1, 2, 3, 4.", "Write 4."], point="Each ring is a group of 2, so we count the rings, not the dots.",
        ell="Frame: “There are 4 groups of 2.”", tier2="Touch each ring.", watch="Writing 8 (counts dots). Response: “Count the rings.”",
        tools=[{"k": "equalgroups", "groups": 4, "each": 2, "total": 8}],
        support=_S(["Put 8 counters in pairs.", "Count the pairs: 4."], ["Draw 8 dots.", "Ring 2 at a time: 4 rings."], "“Count the groups, not the dots.”",
                   [{"k": "equalgroups", "groups": 4, "each": 2, "total": 8}])),
    _gd(intro="Box 4: we add 65 and 27.", steps=["Ones: 5 + 7 = 12.", "Tens: 60 + 20 = 80.", "80 + 12 = 92."], point="Tens with tens, ones with ones; 12 ones make 1 ten and 2 ones.",
        ell="Frame: “65 + 27 = ___.”", tier2="Use base 10.", watch="Writing 812. Response: “12 ones: make a ten.”",
        tools=[{"k": "column", "op": "+", "a": 65, "b": 27}],
        support=_S(["Make 65 and 27 with base 10.", "12 ones: swap 10 for a rod.", "9 tens, 2 ones: 92."], ["Number line: 65, jump 20 to 85, jump 7 to 92."], "“10 ones make 1 ten.”",
                   [{"k": "column", "op": "+", "a": 65, "b": 27}, {"k": "numberline", "from": 60, "to": 100, "step": 5, "labels": "all", "jumps": [[65, 85, "+20"], [85, 92, "+7"]]}])),
]

finish36(L)

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Division is Grade 3 (3.OA.A.2, 3.OA.C.7)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 10 with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'bundles', 'tens': 4, 'ones': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 20 ÷ 5 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'barmodel', 'mode': 'group', 'total': 20, 'each': 5, 'groups': '?'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many groups of 2 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': 8}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 65 + 27 with your number cards.', choices=[91, 92, 93], answer=92, correct_when='Shows 92 (the number cards): 92'),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 8 with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 (the number cards): 24', tool={'k': 'array', 'rows': 3, 'cols': 8, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 12 ÷ 4 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'equalgroups', 'groups': 3, 'each': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 8 with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'array', 'rows': 2, 'cols': 8, 'showTotal': True}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 16 ÷ 8 on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2; 16 ÷ 8 = 2', tool={'k': 'barmodel', 'mode': 'group', 'total': 16, 'each': 8, 'groups': '?'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 16 ÷ 8 on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2; 16 ÷ 8 = 2', tool={'k': 'barmodel', 'mode': 'share', 'total': 16, 'groups': 8, 'each': '?'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 40 ÷ 8 on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5. 8.', tool={'k': 'array', 'rows': 5, 'cols': 8, 'showTotal': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 32 ÷ 8 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 coins; 32 ÷ 8 = 4', tool={'k': 'barmodel', 'mode': 'share', 'total': 32, 'groups': 8, 'each': '?'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 24 ÷ 8 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 (each part is 3)', tool={'k': 'barmodel', 'mode': 'share', 'total': 24, 'groups': 8, 'each': '?'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 40 ÷ 8 on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 bags; 5 × 8 = 40', tool={'k': 'barmodel', 'mode': 'group', 'total': 40, 'each': 8, 'groups': '?'}),
        dict(mode='tap', card='number', prompt='Point to all the numbers that divide by 8 exactly.', choices=[23, 28, 32, 64, 65], answers=[32, 64], correct_when='Points to 32 and 64', tool={'k': 'multchart', 'col': 8}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 24 ÷ 8 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'barmodel', 'mode': 'group', 'total': 24, 'each': 8, 'groups': '?'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 8 ÷ 8 on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1', tool={'k': 'barmodel', 'mode': 'share', 'total': 8, 'groups': 8, 'each': '?'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 48 ÷ 8 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'array', 'rows': 6, 'cols': 8, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 32 ÷ 8 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. 8.', tool={'k': 'barmodel', 'mode': 'group', 'total': 32, 'each': 8, 'groups': '?'}),
        dict(mode='tap', card='number', prompt='Point to the right answer.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: b) 7', tool={'k': 'barmodel', 'mode': 'group', 'total': 56, 'each': 8, 'groups': '?'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 72 ÷ 8 on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9 boxes', tool={'k': 'barmodel', 'mode': 'group', 'total': 72, 'each': 8, 'groups': '?'}),
        dict(mode='hold_up', card='word', prompt='Show true or false for each one, one at a time.', steps=[{'prompt': '80 ÷ 8 = 10', 'choices': ['true', 'false'], 'answer': 'true', 'card': 'word'}, {'prompt': '36 ÷ 8 = 4', 'choices': ['true', 'false'], 'answer': 'false', 'card': 'word'}, {'prompt': '8 ÷ 8 = 0', 'choices': ['true', 'false'], 'answer': 'false', 'card': 'word'}], correct_when='Shows true, false, false: True. False (36 does not divide by 8 exactly). False (8 ÷ 8 = 1).', tool={'k': 'multchart', 'col': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show how many boxes on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 boxes after the steps: 50 − 2 = 48; 48 ÷ 8 = 6 boxes', tool={'k': 'barmodel', 'mode': 'group', 'total': 48, 'each': 8, 'groups': '?'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 32 ÷ 8 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'barmodel', 'mode': 'share', 'total': 32, 'groups': 8, 'each': '?'}),
        dict(mode='say', prompt='5 × 8 = 40, so tell me 40 ÷ 8 and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 5. 5 groups of 8 make 40.', tool={'k': 'array', 'rows': 5, 'cols': 8, 'showTotal': True}),
    ],
})
