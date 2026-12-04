"""Kindergarten · Add equal groups.
Sources: WRM Y1 Summer Block 1 (Multiplication and division) Step 5 teaching slides, worksheet and its Guide D teaching guide.
Kindergarten support-block lesson. Check the groups are equal, say “3 groups of 2”, then write one number for each group
and add: 2 + 2 + 2 = 6 altogether. Count in the group size (2s, 5s, 10s) to find the total. No × sign and no word
“times” yet. Jack's error: the groups must be equal to add this way. Year build yb40 (24 Nov)."""
import svg
from defs._k_w09 import trk
from defs._yb40 import (N, attach, finish_warm, guide, gd, fr, frs, pick, TF, wq, Wm, nc, calc, mc, choices, plates, rods,
                        loops, hands, labeled, named, row, balance, svgw)


def P(groups, kind="sweet", s=34, per=None):
    """plates of pictures; 4 sit as 2 and 2, 5 as 3 and 2 (QA qw1: a 5-wide row made the pictures tiny)."""
    return nc(plates(groups, kind=kind, s=s, per=per or {1: 1, 2: 2, 3: 3, 4: 2}.get(max(groups), 3)))


def handsx(n=2, s=0.7):
    """n pairs of hands, 5 fingers up on each hand."""
    return nc(svg.side_by_side(*[hands(5, 5, s=s) for _ in range(n)], gap=30))


WARM4 = [
    Wm(wq("Count the dots.", nc(svg.dots(6, per_row=3, r=16, gap=44)), "{B}"), "6", "Count the dots.", "Counting", "fluency"),
    Wm(wq("Circle the square.", row(["circle", "square", "triangle"], s=80, gap=30)), "the square", "Which shape is the square?", "Shape", "last term"),
    Wm(wq("Circle the lighter one.", balance("cup", "book", tip="right", s=80, W=330)), "the cup",
       "Which is lighter: the cup or the book?", "Mass", "last week"),
    calc("7 + 2 =", "9", "Addition", "last month"),
]

L = dict(
    id="K_Add_equal_groups", warm_h=30, check_h=48,
    tools=["equalgroups", "counters", "numberline", "hundred"],
    grade="Kindergarten",
    title="Add equal groups",
    ican="I can add equal groups. I can write a number sentence for them.",
    ccss="K.OA.A.1, 3.OA.A.1 (readiness)",
    wrm="WRM Year 1 · Summer Block 1 · Step 5",
    prereq=[
        dict(q=wq("Circle the group that is not the same.", P([3, 3, 2], s=30)), a="the plate with 2",
             slide="Which group is not the same as the others?"),
        dict(q=wq("Count in 2s.", trk([2, 4, 6, None], cell=64, h=60, fs=30)), a="8", slide="Count in 2s: 2, 4, 6, ___"),
        dict(q=wq("Count in 5s.", trk([5, 10, 15, None], cell=64, h=60, fs=30)), a="20", slide="Count in 5s: 5, 10, 15, ___"),
    ],
    intro=dict(
        vocab=[("equal groups", "the same number in each group"), ("altogether", "all of them"), ("number sentence", "the math we write")],
        svg=P([2, 2, 2]),
        rule="Check the groups are equal. Write one number for each group. Add them.",
        stem="There are ___ groups of ___. ___ + ___ + ___ = ___",
    ),
    ido=[
        dict(prompt="Count the groups. Add the groups.", svg=P([2, 2, 2]), work=frs("{B} groups of {B}", "2 + 2 + 2 = {B}"),
             a="3 groups of 2; 6", notes="3 plates, 2 candies on each: 3 groups of 2. Count in 2s: 2, 4, 6. 2 + 2 + 2 = 6."),
        dict(prompt="Add the groups. Count in 5s.", svg=P([5, 5, 5, 5], kind="apple", s=30), work=fr("5 + 5 + 5 + 5 = {B}"), a="20",
             notes="4 groups of 5. One 5 for each plate. Count in 5s: 5, 10, 15, 20."),
    ],
    wedo=[
        dict(prompt="Each rod is 10 cubes. Add the groups.", svg=rods(3, 0, s=26), work=fr("10 + 10 + 10 = {B}"), a="30",
             notes="3 groups of 10. Count in 10s: 10, 20, 30."),
        dict(wide=True, prompt="Circle the picture for 3 + 3.", svg=labeled([P([2, 2, 2], s=30), P([3, 3], s=30)], gap=70), work=choices(["A", "B"]),
             a="B", notes="3 + 3 is 2 groups of 3. B has 2 plates with 3 on each."),
        dict(prompt="Add the groups. Count in 2s.", svg=P([2, 2, 2, 2, 2], kind="ball", s=30), work=fr("2 + 2 + 2 + 2 + 2 = {B}"), a="10",
             notes="5 groups of 2. Count in 2s: 2, 4, 6, 8, 10."),
        dict(prompt="Jack says: “2 + 2 + 2 + 2 = 8.” Circle True or False.", svg=P([2, 3, 2, 2]), work=TF,
             a="False. The groups are not equal. 2 + 3 + 2 + 2 = 9.",
             notes="One plate has 3. The groups are not equal, so we cannot write 2 four times. The total is 9."),
    ],
    youdo=[
        dict(stars=1, prompt="Add the groups.", svg=P([2, 2, 2, 2]), work=fr("2 + 2 + 2 + 2 = {B}"), a="8"),
        dict(stars=1, prompt="Add the groups.", svg=P([5, 5], kind="apple", s=30), work=fr("5 + 5 = {B}"), a="10"),
        dict(stars=1, prompt="Count the groups. Count in each group.", svg=P([3, 3, 3]), work=fr("{B} groups of {B}"), a="3 groups of 3"),
        dict(stars=2, prompt="Add the groups. Count in 10s.", svg=loops("ball", 4, 0, s=26, gpr=2), work=fr("10 + 10 + 10 + 10 = {B}"), a="40"),
        dict(stars=2, prompt="Write the number sentence.", svg=P([5, 5, 5], kind="star", s=30), work=fr("{B} + {B} + {B} = {B}"), a="5 + 5 + 5 = 15"),
        dict(wide=True, stars=2, prompt="Circle all the pictures with equal groups.",
             svg=labeled([P([2, 2, 2], s=24), P([3, 1, 2], s=24), P([4, 4], s=24)], gap=40), work=choices(["A", "B", "C"]), a="A and C"),
        dict(wide=True, stars=3, prompt="Tiny says: “10 + 10 and 5 + 5 + 5 + 5 make the same total.” Circle True or False.",
             svg=named([rods(2, 0, s=20), P([5, 5, 5, 5], kind="counter", s=22)], ["10 + 10", "5 + 5 + 5 + 5"], gap=50), work=TF,
             a="True. Both make 20."),
        dict(stars=3, multistep=True, prompt="There are 7 equal groups of 5. How many altogether? Count in 5s.", work=fr("{B} altogether"),
             a="35"),
    ],
    exit=[
        dict(wide=True, prompt="Write the number sentence.", svg=P([2, 2, 2]), work=fr("{B} + {B} + {B} = {B}"), a="2 + 2 + 2 = 6"),
        dict(wide=True, prompt="Each hand has 5 fingers. How many fingers altogether?", svg=handsx(2), work=fr("5 + 5 + 5 + 5 = {B}"), a="20"),
    ],
)
L["student_intro"] = "In this lesson we will add equal groups. We write one number for each group. Then we add."
finish_warm(L, WARM4, "Touch each dot once; trace each shape; point to the side that is up; count on 2 from 7.")

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 1 · Step 5 · Add equal groups"
L["guide_url"] = "https://drive.google.com/file/d/1amrTZjeQVuoMucCoKsPdu6fx8Wd47xhW/view"
L["guide"] = guide(
    one="Equal groups can be added: “There are 3 groups of 2. 2 + 2 + 2 = 6 altogether.”",
    dnm="check the groups are EQUAL first. Write one number for each group, then count in the group size.",
    model="Counters on plates (equal groups) beside a number line; skip count the jumps (2, 4, 6) as each group is added.",
    avoid="The × sign and the word “times” (later). Adding unequal groups this way.",
    strands=["counting (fluency)", "shape (last term)", "mass (last week)", "addition (last month)"],
    checks=["2, 4, 6, 8.", "5, 10, 15, 20.", "Not equal: one group has 2."],
    gate="if equal and unequal groups are not secure, share 10 counters onto 5 plates first and check each plate.",
    vocab=[("equal groups", "the same number in each group"), ("altogether", "all of them"), ("number sentence", "the math we write")],
    words=["“How many groups? How many in each group?”", "“There are 2 in each group, so we count in 2s.”",
           "“Write one number for each group, then add.”"],
    routine="See it, touch each group, say it, write it.",
    route=["Check the groups are equal.", "Say “3 groups of 2” (groups first, then how many in each).",
           "Count in the group size to find the total.", "Write the number sentence: one number for each group.", "Say “... altogether.”"],
    ido_watch=["<b>Says “2 groups of 3” for 3 plates of 2:</b> “Count the plates first. Then count on one plate.”",
               "<b>Writes too few 2s:</b> “Touch each plate as you write a 2.”"],
    talk="Partner A touches each group and counts in the group size. Partner B writes the number sentence. Swap.",
    wedo_watch=["<b>Agrees with Jack:</b> “Are all the groups the same? Count each plate.”",
                "<b>Picks A for 3 + 3:</b> “3 + 3 is 2 groups of 3. How many plates?”"],
    stuck="Give the forced choice “count in 2s or in 5s?” Use counters on plates and a number line.",
    indep="Check every student's first ★ problem within 2 minutes. Keep plates, counters and a number line on the tables.",
    skip="Protect: equal groups, the number sentence and the total. Leave Tiny's 10s and 5s and 7 groups of 5 until that is secure.",
    exits=["2 + 2 + 2 = 6: writes the addition from a picture.", "20: adds 4 groups of 5."],
    show="5 vases with 5 flowers each. “Write the number sentence. How many altogether?” (5 + 5 + 5 + 5 + 5 = 25.)",
    stems="“There are ___ groups of ___.” “___ + ___ + ___ = ___.” “There are ___ altogether.”",
    support="Paper plates, counters, a number line to 40, a hundred square with the 2s, 5s and 10s shaded.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: equal groups, altogether, number sentence.",
                      point="Equal groups have the same number in each group. We add one number for each group. That number sentence gives how many altogether.",
                      ell="Point to each plate: “2, 2, 2: equal groups.” Sweep a hand over all: “altogether.” Students echo.",
                      student="“There are 3 groups of 2. 2 + 2 + 2 = 6.” Rehearse: choral, partner, on your own.",
                      tier2="Put counters on real plates. Write a 2 card under each plate before adding.")

EG = lambda g, e, item="sweets": {"k": "equalgroups", "groups": g, "each": e, "item": item}
NL = lambda to, step: {"k": "numberline", "from": 0, "to": to, "step": step}
HS = lambda m: {"k": "hundred", "multiples": m}
attach(L, {
    "prereq": [
        N("In this problem we check the groups.", "Equal means the same number in each group. One plate has 2, so not equal.",
          ["Count each plate: 3, 3, 2.", "The last plate has 2.", "Circle it."], "Frame: “The groups are not equal.”",
          "Put real counters on 3 plates.", "Circling a plate of 3. Response: “Count each plate.”", tools=[EG(3, 3)]),
        N("In this problem we count in 2s.", "Counting in 2s helps us add groups of 2.", ["Say 2, 4, 6.", "Say the next number.", "Write 8."],
          "Choral count, whisper the odd numbers.", "Use a hundred square with the 2s shaded.", "Writing 7. Response: “Jump 2: 6, 7, 8.”",
          stuck="Gate: if counting in 2s and 5s is not secure, count real pairs of shoes first.", tools=[HS(2)]),
        N("In this problem we count in 5s.", "Counting in 5s helps us add groups of 5.", ["Say 5, 10, 15.", "Say the next number.", "Write 20."],
          "Choral count with a hand of 5 each time.", "Point to the 5s on a hundred square.", "Writing 16. Response: “Jump 5.”", tools=[HS(5)]),
    ],
    "ido": [
        N("In this problem we name the groups and add them.", "3 equal groups of 2. One 2 for each plate: 2 + 2 + 2 = 6.",
          ["Count the plates: 3.", "Count on one plate: 2.", "Count in 2s: 2, 4, 6.", "Write 6."], "Frame: “There are 3 groups of 2. 2 + 2 + 2 = 6.”",
          "Put 2 counters on each of 3 plates.", "Writing 2 groups of 3. Response: “Count the plates first.”",
          say="“How many groups? How many in each group?”", student="“There are 6 altogether.”", tools=[EG(3, 2), NL(10, 1)]),
        N("In this problem we add 4 groups of 5.", "One 5 for each plate. Count in 5s: 20.", ["Each plate has 5.", "Count in 5s: 5, 10, 15, 20.", "Write 20."],
          "Frame: “5 + 5 + 5 + 5 = 20.”", "Hold up a hand of 5 for each plate.", "Writing 4. Response: “What is on each plate?”",
          tools=[EG(4, 5, "apples"), NL(20, 5)]),
    ],
    "wedo": [
        N("In this problem each rod is a group of 10.", "3 groups of 10. Count in 10s: 10, 20, 30.", ["Count the rods in 10s.", "Write 30."],
          "Partner A points to each rod, partner B counts in 10s.", "Lay 10 cubes beside each rod.", "Writing 3. Response: “Each rod is 10.”",
          tools=[{"k": "bundles", "tens": 3, "ones": 0}]),
        N("In this problem we match a number sentence to a picture.", "3 + 3 is 2 groups of 3. B has 2 plates of 3.",
          ["3 + 3: 2 groups of 3.", "Look at A: 3 groups of 2.", "Look at B: 2 groups of 3.", "Circle B."], "Frame: “B shows 3 + 3.”",
          "Build 3 + 3 with counters on plates.", "Circling A (same total). Response: “How many in each group?”", tools=[EG(2, 3)]),
        N("In this problem we add 5 groups of 2.", "One 2 for each plate. Count in 2s: 2, 4, 6, 8, 10.", ["Count in 2s.", "Write 10."],
          "Frame: “2 + 2 + 2 + 2 + 2 = 10.”", "Touch each plate as you count.", "Writing 8 (misses a plate). Response: “Touch each plate.”",
          tools=[EG(5, 2, "balls"), NL(10, 2)]),
        N("In this problem we check Jack's sentence.", "One plate has 3, so the groups are not equal. The total is 9, not 8.",
          ["Count each plate.", "One has 3: not equal.", "Circle False."], "Frame: “False. The groups are not equal.”",
          "Count real counters on each plate.", "Circling True. Response: “Are all the groups the same?”", tools=[{"k": "counters", "n": 9}]),
    ],
    "youdo": [
        N("In this problem we add 4 groups of 2.", "Count in 2s: 2, 4, 6, 8.", ["Each plate has 2.", "Count in 2s.", "Write 8."],
          "Frame: “2 + 2 + 2 + 2 = 8.”", "Touch each plate.", "Writing 4. Response: “What is on each plate?”",
          tell="“Count in 2s.”", tools=[EG(4, 2)]),
        N("In this problem we add 2 groups of 5.", "5 and 5 is 10.", ["Each plate has 5.", "Count in 5s: 5, 10.", "Write 10."],
          "Frame: “5 + 5 = 10.”", "Hold up 2 hands.", "Writing 2. Response: “What is on each plate?”", tell="“Count in 5s.”", tools=[EG(2, 5, "apples")]),
        N("In this problem we name the groups.", "3 plates with 3 on each: 3 groups of 3.", ["Count the plates: 3.", "Count on one plate: 3.", "Write 3 and 3."],
          "Frame: “There are 3 groups of 3.”", "Put counters on real plates.", "Writing 9. Response: “How many groups?”",
          tell="“First the groups. Then how many in each.”", tools=[EG(3, 3)]),
        N("In this problem we add groups of 10.", "4 groups of 10. Count in 10s: 40.", ["Each loop is 10.", "Count in 10s: 10, 20, 30, 40.", "Write 40."],
          "Frame: “10 + 10 + 10 + 10 = 40.”", "Use 4 ten frames.", "Writing 4. Response: “Each loop is 10.”",
          tell="“Count in 10s.”", tools=[EG(4, 10, "balls"), HS(10)]),
        N("In this problem we write the number sentence.", "3 groups of 5: 5 + 5 + 5 = 15.", ["Write 5 for each plate.", "Count in 5s: 5, 10, 15.", "Write 15."],
          "Frame: “5 + 5 + 5 = 15.”", "Write a 5 card under each plate.", "Writing 3 + 5. Response: “One number for each group.”",
          tell="“Write one number for each plate.”", tools=[EG(3, 5, "stars")]),
        N("In this problem we find all the equal groups.", "A: 2, 2, 2 equal. B: 3, 1, 2 not equal. C: 4, 4 equal.",
          ["Count each plate in A.", "Then B.", "Then C.", "Circle A and C."], "Frame: “A and C have equal groups.”",
          "Count real counters.", "Circling only A. Response: “Check C too.”", tell="“There can be more than 1.”",
          tools=[EG(3, 2), EG(2, 4)]),
        N("In this problem we compare 2 number sentences.", "10 + 10 = 20 and 5 + 5 + 5 + 5 = 20. Same total, different groups.",
          ["Count in 10s: 20.", "Count in 5s: 20.", "Circle True."], "Frame: “True. Both make 20.”",
          "Build both with cubes.", "Circling False (more groups). Response: “Find each total.”",
          tell="“Find each total first.”", reveals="Same total, different groupings. Skip if overloaded.", tools=[NL(20, 5)]),
        N("In this problem there is no picture.", "7 groups of 5. Count in 5s 7 times: 35.",
          ["Hold up 1 hand for each group.", "Count in 5s: 5, 10, 15, 20, 25, 30, 35.", "Write 35."],
          "Frame: “There are 35 altogether.”", "Draw 7 circles in the working space. Write 5 in each.",
          "Stopping at 30. Response: “Count the groups as you go: 7.”", tell="“Draw the groups if you need to.”",
          reveals="Adds equal groups with no picture. Skip if overloaded.", tools=[EG(7, 5), HS(5)]),
    ],
    "exit": [
        N("In this problem we write the number sentence.", "3 groups of 2: 2 + 2 + 2 = 6.", ["Write 2 for each plate.", "Add."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 3 + 2 = 5. Note it.", reveals="Adds equal groups from a picture.", tools=[EG(3, 2)]),
        N("In this problem we add 4 groups of 5.", "4 hands of 5: 20.", ["Count in 5s."],
          "Read the question aloud.", "Read aloud.", "Writing 4 or 9. Note it.", reveals="Counts in the group size.", tools=[{"k": "fingers", "n": 10}, NL(20, 5)]),
    ],
})

# ---------- Visual / concrete support cards + warm-up wording and tools (QA qw1, 26 Nov additions) ----------
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            kw = dict(getattr(p["guide"], "kw", {}) or {}); kw["support"] = c; p["guide"] = gd(**kw)


def plates_card(g, e, item="counters", count="1s"):
    """hands-on and picture way for g equal groups of e."""
    return (["Put " + str(g) + " paper plates on the table.", f"Put {e} {item} on each plate.",
             f"Touch each plate and count in {count}.", f"Say: “{g} groups of {e} is {g * e}.”"],
            [f"Draw {g} circles.", f"Draw {e} dots in each circle.", f"Write {e} under each circle.", f"Add: {' + '.join([str(e)] * g)} = {g * e}."])


c = {k: plates_card(*v) for k, v in {"i1": (3, 2, "sweets", "2s"), "i2": (4, 5, "apples", "5s"), "w3": (5, 2, "balls", "2s"),
                                    "y1": (4, 2, "sweets", "2s"), "y2": (2, 5, "apples", "5s"), "y3": (3, 3, "sweets", "1s"),
                                    "y5": (3, 5, "stars", "5s"), "e1": (3, 2, "sweets", "2s")}.items()}
_support(L, {
    "prereq": [
        S(["Put 3, 3 and 2 counters on 3 plates.", "Count each plate.", "Move the plate that is different."],
          ["Draw the 3 plates as circles.", "Write the number on each: 3, 3, 2.", "Circle the number that is not the same."],
          "“Equal means the same. Is every plate the same?”", [EG(3, 3), {"k": "counters", "n": 8, "rows": 3}]),
        S(["Make cube pairs: 1 pair, 2 pairs, 3 pairs.", "Count the cubes in 2s: 2, 4, 6.", "Add 1 more pair: 8."],
          ["Draw 4 pairs of dots.", "Write 2, 4, 6, 8 under the pairs."], "“Each pair is 2. Count in 2s.”",
          [HS(2), {"k": "numbertrack", "from": 0, "to": 10, "hide": [8]}]),
        S(["Show 1 hand: 5.", "Add a hand each time: 10, 15.", "One more hand: 20."],
          ["Draw 4 hands (or 4 groups of 5 dots).", "Write 5, 10, 15, 20 under them."], "“Each hand is 5. Count in 5s.”",
          [{"k": "fingers", "n": 10}, HS(5)]),
    ],
    "ido": [
        S(c["i1"][0], c["i1"][1], "“3 groups of 2. One 2 for each group. 2, 4, 6.”", [EG(3, 2), NL(10, 2)]),
        S(c["i2"][0], c["i2"][1], "“4 groups of 5. One 5 for each group. 5, 10, 15, 20.”", [EG(4, 5, "apples"), NL(20, 5)],
          ideas="Hold up one hand for each plate."),
    ],
    "wedo": [
        S(["Make 3 towers of 10 cubes.", "Lay each tower next to a rod.", "Count the towers in 10s: 10, 20, 30."],
          ["Draw 3 long rods.", "Write 10 on each rod.", "Write 10 + 10 + 10 = 30."], "“Each rod is 10. Count in 10s.”",
          [{"k": "bundles", "tens": 3, "ones": 0}, NL(30, 10)]),
        S(["Build A: 3 plates of 2.", "Build B: 2 plates of 3.", "Which has a 3 on each plate? B."],
          ["Draw 2 circles with 3 dots each.", "Write 3 under each circle: 3 + 3.", "Find the picture that looks the same."],
          "“3 + 3 means 2 groups. Each group has 3.”", [EG(2, 3), EG(3, 2)]),
        S(c["w3"][0], c["w3"][1], "“5 groups of 2. 2, 4, 6, 8, 10.”", [EG(5, 2, "balls"), NL(10, 2)]),
        S(["Put 2, 3, 2, 2 counters on 4 plates.", "Count each plate.", "One plate has 3: not equal.", "Count all: 9."],
          ["Draw 4 circles with 2, 3, 2, 2 dots.", "Write the number under each.", "Is every number 2? No."],
          "“Jack wrote 2 four times. Is every group 2?”", [{"k": "counters", "n": 9}, NL(10, 1)]),
    ],
    "youdo": [
        S(c["y1"][0], c["y1"][1], "“4 groups of 2. 2, 4, 6, 8.”", [EG(4, 2), NL(10, 2)]),
        S(c["y2"][0], c["y2"][1], "“2 groups of 5. 5, 10.”", [EG(2, 5, "apples"), {"k": "fingers", "n": 10}]),
        S(c["y3"][0], c["y3"][1], "“Count the plates first: 3 groups. Then one plate: 3 in each.”", [EG(3, 3)]),
        S(["Fill 4 ten frames with 10 counters.", "Point to each full frame: 10, 20, 30, 40."],
          ["Draw 4 loops.", "Write 10 in each loop.", "Write 10, 20, 30, 40 under them."], "“Each loop is 10. Count in 10s.”",
          [EG(4, 10, "balls"), {"k": "bundles", "tens": 4, "ones": 0}, HS(10)]),
        S(c["y5"][0], c["y5"][1], "“One 5 for each plate: 5 + 5 + 5.”", [EG(3, 5, "stars"), NL(15, 5)]),
        S(["Build A (2, 2, 2), B (3, 1, 2) and C (4, 4) with counters.", "Count each plate.", "Keep the sets where every plate is the same."],
          ["Write the numbers under each picture: 2, 2, 2 / 3, 1, 2 / 4, 4.", "Circle the rows where all the numbers match."],
          "“Equal groups: every group has the same number.”", [EG(3, 2), EG(2, 4)]),
        S(["Make 2 towers of 10 cubes.", "Make 4 towers of 5 cubes.", "Stand them side by side: the same height, 20 each."],
          ["Draw a number line 0 to 20.", "Jump 10, 10.", "Jump 5, 5, 5, 5.", "Both land on 20."], "“Different groups can make the same total.”",
          [NL(20, 5), {"k": "bundles", "tens": 2, "ones": 0}]),
        S(["Put 7 hands up in the class (or 7 cube towers of 5).", "Count in 5s, touching each: 5, 10 ... 35."],
          ["Draw 7 circles.", "Write 5 in each.", "Count in 5s under them: 5, 10, 15, 20, 25, 30, 35."], "“7 groups of 5. Count the groups as you go.”",
          [EG(7, 5), HS(5)]),
    ],
    "exit": [
        S(c["e1"][0], c["e1"][1], "“One 2 for each plate.”", [EG(3, 2)]),
        S(["2 students hold up both hands.", "Count each hand in 5s: 5, 10, 15, 20."],
          ["Draw 4 hands as 4 groups of 5 dots.", "Write 5 under each and count in 5s."], "“4 hands. Each hand is 5.”",
          [{"k": "fingers", "n": 10}, NL(20, 5)]),
    ],
})

from lessons import _gd
L["warm4_guides"] = [
    _gd(intro="Count the dots.", steps=["Touch each dot once.", "Say one number for each dot.", "The last number is how many: 6."],
        point="The last number we say tells how many.", ell="Frame: “There are 6 dots.”", tier2="Put a counter on each dot as you count.",
        watch="Counting a dot twice. Response: “Touch each dot once.”", tools=[{"k": "dotcards", "n": 6, "layout": "dice"}],
        support=S(["Put 6 counters in 2 rows of 3.", "Move each counter as you count it."], ["Cross out each dot as you count it."],
                  "“Touch, then say the number.”", [{"k": "counters", "n": 6, "rows": 3}])),
    _gd(intro="Find the square.", steps=["Look at each shape.", "Count the sides: 4 equal sides.", "Circle the square."],
        point="A square has 4 straight sides, all the same length, and 4 corners.", ell="Frame: “This is a square. It has 4 sides.”",
        tier2="Hold a real square block. Run a finger along each side.", watch="Circling the triangle. Response: “Count the sides.”",
        tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"]}],
        support=S(["Feel a square block, a circle and a triangle.", "Count the sides of each."], ["Trace each shape with a finger.", "Mark each side of the square: 1, 2, 3, 4."],
                  "“A square has 4 sides the same.”", [{"k": "shapes2d", "shape": "square", "show": ["sides"]}])),
    _gd(intro="Which is lighter: the cup or the book?", steps=["Look at the scale.", "The heavy side goes down.", "The light side goes up.", "Circle the cup."],
        point="On a balance the lighter object goes up.", ell="Frame: “The cup is lighter.” Gesture: hands up and down.",
        tier2="Hold a cup in one hand and a book in the other.", watch="Circling the side that is down. Response: “Down is heavy. Up is light.”",
        tools=[{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["teddy"]}],
        support=S(["Hold a cup and a book, one in each hand.", "Which hand goes down? The book.", "The cup is lighter."],
                  ["Point to the high pan.", "Draw an up arrow by the cup."], "“The lighter one goes up.”",
                  [{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["teddy"]}])),
    _gd(intro="Add 7 and 2.", steps=["Start at 7.", "Count on 2: 8, 9.", "Write 9."],
        point="Start at the bigger number and count on.", ell="Frame: “7 and 2 make 9.”", tier2="Show 7 fingers, then 2 more.",
        watch="Counting from 1 again. Response: “Say 7. Then count on.”",
        tools=[{"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 8, "+1"], [8, 9, "+1"]]}],
        support=S(["Put 7 counters on a ten frame.", "Add 2 more.", "Count: 9."], ["Draw a number track 0 to 10.", "Start at 7. Hop 2: 8, 9."],
                  "“Start at 7. Count on 2.”", [{"k": "tenframe", "count": 9}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 7}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Adding equal groups (repeated addition) is Grade 2 (2.OA.C.4)."

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "dotcards", "n": 6, "layout": "dice"}, {"k": "flashdots", "n": 6, "style": "dice", "seconds": 2}, {"k": "tenframe", "count": 6}],
        [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["square"]}],
        [{"k": "scale", "mode": "balance", "left": ["cup"], "right": ["teddy"]}, {"k": "sorter", "items": ["cup", "teddy"], "groups": ["heavier", "lighter"]}],
        [{"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 8, "+1"], [8, 9, "+1"]]}, {"k": "numbertrack", "from": 0, "to": 10}, {"k": "tenframe", "count": 10}],
    ],
    "prereq": [
        [{"k": "equalgroups", "groups": 3, "each": 3, "total": "?", "answer": 9, "item": "sweets"}, {"k": "numberline", "from": 0, "to": 9, "labels": "all", "step": 3, "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"]]}, {"k": "counters", "n": 9, "rows": 3}],
        [{"k": "numberline", "from": 0, "to": 8, "labels": "all", "step": 2, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"]]}, {"k": "countingstick", "step": 2, "from": 0, "ask": [4]}, {"k": "cube", "towers": [2, 2, 2, 2]}],
        [{"k": "numberline", "from": 0, "to": 20, "labels": "all", "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}, {"k": "countingstick", "step": 5, "from": 0, "ask": [4]}, {"k": "fingers", "n": 10}],
    ],
    "ido": [
        [{"k": "equalgroups", "groups": 3, "each": 2, "total": "?", "answer": 6, "item": "sweets"}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "step": 2, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"]]}, {"k": "counters", "n": 6, "rows": 2}],
        [{"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20, "item": "apples"}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}, {"k": "countingstick", "step": 5, "from": 0, "ask": [4]}],
    ],
    "wedo": [
        [{"k": "bundles", "tens": 3, "ones": 0}, {"k": "equalgroups", "groups": 3, "each": 10, "total": "?", "answer": 30, "item": "cubes"}, {"k": "numberline", "from": 0, "to": 30, "labels": "all", "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"]]}],
        [{"k": "equalgroups", "groups": 2, "each": 3, "total": "?", "answer": 6, "item": "sweets"}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "step": 3, "jumps": [[0, 3, "+3"], [3, 6, "+3"]]}, {"k": "counters", "n": 6, "rows": 3}],
        [{"k": "equalgroups", "groups": 5, "each": 2, "total": "?", "answer": 10, "item": "balls"}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "step": 2, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"]]}, {"k": "counters", "n": 10, "rows": 2}],
        [{"k": "counters", "n": 9, "rows": 2}, {"k": "partwhole", "whole": 9, "parts": [2, 3, 2, 2]}, {"k": "equalgroups", "groups": 4, "each": 2, "total": 8, "answer": 8, "item": "counters"}],
    ],
    "youdo": [
        [{"k": "equalgroups", "groups": 4, "each": 2, "total": "?", "answer": 8, "item": "sweets"}, {"k": "numberline", "from": 0, "to": 8, "labels": "all", "step": 2, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"]]}, {"k": "counters", "n": 8, "rows": 2}],
        [{"k": "equalgroups", "groups": 2, "each": 5, "total": "?", "answer": 10, "item": "apples"}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"]]}, {"k": "counters", "n": 10, "rows": 5}],
        [{"k": "equalgroups", "groups": 3, "each": 3, "total": "?", "answer": 9, "item": "sweets"}, {"k": "numberline", "from": 0, "to": 9, "labels": "all", "step": 3, "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"]]}, {"k": "counters", "n": 9, "rows": 3}],
        [{"k": "equalgroups", "groups": 4, "each": 10, "total": "?", "answer": 40, "item": "balls"}, {"k": "numberline", "from": 0, "to": 40, "labels": "all", "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"]]}, {"k": "countingstick", "step": 10, "from": 0, "ask": [4]}],
        [{"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15, "item": "stars"}, {"k": "numberline", "from": 0, "to": 15, "labels": "all", "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"]]}, {"k": "countingstick", "step": 5, "from": 0, "ask": [3]}],
        [{"k": "equalgroups", "groups": 3, "each": 2, "total": "?", "answer": 6, "item": "sweets"}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "step": 2, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"]]}, {"k": "counters", "n": 6, "rows": 2}],
        [{"k": "numberline", "from": 0, "to": 20, "labels": "all", "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"]]}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}, {"k": "tenframe", "count": 10, "count2": 10, "frames": 2}],
        [{"k": "equalgroups", "groups": 7, "each": 5, "total": "?", "answer": 35, "item": "sweets"}, {"k": "numberline", "from": 0, "to": 35, "labels": "all", "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"]]}, {"k": "countingstick", "step": 5, "from": 0, "ask": [7]}],
    ],
    "exit": [
        [{"k": "equalgroups", "groups": 3, "each": 2, "total": "?", "answer": 6, "item": "sweets"}, {"k": "numberline", "from": 0, "to": 6, "labels": "all", "step": 2, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"]]}, {"k": "counters", "n": 6, "rows": 2}],
        [{"k": "fingers", "n": 10}, {"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20, "item": "fingers"}, {"k": "countingstick", "step": 5, "from": 0, "ask": [4]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 6, "kind": "counter", "layout": "line"}, {"k": "dotcards", "n": 6, "layout": "dice"}),
        ({"k": "shapes2d", "shapes": ["circle", "square", "triangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}),
        ({"k": "scale", "mode": "balance", "left": ["cup"], "right": ["teddy"]}, {"k": "jug", "scale": False, "jugs": [0.8, 0.3]}),
        ({"k": "tenframe", "count": 7}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 7}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 3, "each": 3, "total": "?", "answer": 9, "item": "sweets"}, {"k": "numberline", "from": 0, "to": 9, "labels": "all", "step": 3, "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"]]}),
        ({"k": "cube", "n": 1}, {"k": "matchline", "a": 4, "b": 2, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}),
        ({"k": "countingstick", "step": 5, "from": 0, "ask": [4]}, {"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}),
    ],
    "ido": [
        ({"k": "equalgroups", "groups": 3, "each": 2, "total": "?", "answer": 6}, {"k": "equalgroups", "groups": 3, "each": 2, "total": "?", "answer": 6, "item": "sweets"}),
        ({"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}, {"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20, "item": "apples"}),
    ],
    "wedo": [
        ({"k": "bundles", "tens": 3, "ones": 0}, {"k": "equalgroups", "groups": 3, "each": 10, "total": "?", "answer": 30, "item": "cubes"}),
        ({"k": "equalgroups", "groups": 3, "each": 3, "total": "?", "answer": 9}, {"k": "equalgroups", "groups": 2, "each": 3, "total": "?", "answer": 6, "item": "sweets"}),
        ({"k": "equalgroups", "groups": 5, "each": 2, "total": "?", "answer": 10}, {"k": "equalgroups", "groups": 5, "each": 2, "total": "?", "answer": 10, "item": "balls"}),
        ({"k": "equalgroups", "groups": 4, "each": 2, "total": 8, "answer": 8, "item": "counters"}, {"k": "counters", "n": 9, "rows": 2}),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 4, "each": 2, "total": "?", "answer": 8}, {"k": "equalgroups", "groups": 4, "each": 2, "total": "?", "answer": 8, "item": "sweets"}),
        ({"k": "equalgroups", "groups": 2, "each": 5, "total": "?", "answer": 10}, {"k": "equalgroups", "groups": 2, "each": 5, "total": "?", "answer": 10, "item": "apples"}),
        ({"k": "equalgroups", "groups": 3, "each": 3, "total": "?", "answer": 9}, {"k": "equalgroups", "groups": 3, "each": 3, "total": "?", "answer": 9, "item": "sweets"}),
        ({"k": "tenframe", "count": 40, "frames": 4}, {"k": "equalgroups", "groups": 4, "each": 10, "total": "?", "answer": 40}),
        ({"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15}, {"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15, "item": "stars"}),
        ({"k": "equalgroups", "groups": 3, "each": 2, "total": "?", "answer": 6, "item": "sweets"}, {"k": "matchline", "a": 2, "b": 2, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}),
        ({"k": "cube", "towers": [2, 10]}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"]]}),
        ({"k": "cube", "towers": [7, 7, 5]}, {"k": "equalgroups", "groups": 7, "each": 5, "total": "?", "answer": 35}),
    ],
    "exit": [
        ({"k": "equalgroups", "groups": 3, "each": 2, "total": "?", "answer": 6}, {"k": "equalgroups", "groups": 3, "each": 2, "total": "?", "answer": 6, "item": "sweets"}),
        ({"k": "fingers", "n": 2}, {"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'dotcards', 'n': 6, 'layout': 'dice'}),
        dict(mode='point', prompt='Point to the square.', correct_when='Points to the square', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle']}),
        dict(mode='hold_up', card='word', prompt='Show the cup card or the book card.', choices=['cup', 'book'], answer='cup', correct_when='Shows cup: the cup', tool={'k': 'scale', 'mode': 'balance', 'left': ['cup'], 'right': ['teddy']}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'numberline', 'from': 0, 'to': 10, 'jumps': [[7, 8, '+1'], [8, 9, '+1']]}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the group that is not the same.', correct_when='Points to the plate with 2', tool={'k': 'equalgroups', 'groups': 3, 'each': 3, 'total': '?', 'answer': 9, 'item': 'sweets'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 8, 10], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numberline', 'from': 0, 'to': 8, 'labels': 'all', 'step': 2, 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2']]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[15, 20, 25], answer=20, correct_when='Shows the 20 card: 20', tool={'k': 'numberline', 'from': 0, 'to': 20, 'labels': 'all', 'step': 5, 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5']]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 3 groups of 2; 6', tool={'k': 'equalgroups', 'groups': 3, 'each': 2, 'total': '?', 'answer': 6, 'item': 'sweets'}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[15, 20, 25], answer=20, correct_when='Shows the 20 card: 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': '?', 'answer': 20, 'item': 'apples'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[29, 30, 31], answer=30, correct_when='Shows the 30 card: 30', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
        dict(mode='point', prompt='Point to the picture for 3 + 3.', at=2, correct_when='Points to B', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': '?', 'answer': 6, 'item': 'sweets'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 10, 12], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'equalgroups', 'groups': 5, 'each': 2, 'total': '?', 'answer': 10, 'item': 'balls'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Jack right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. The groups are not equal. 2 + 3 + 2 + 2 = 9.', tool={'k': 'counters', 'n': 9, 'rows': 2}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': '?', 'answer': 8, 'item': 'sweets'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'total': '?', 'answer': 10, 'item': 'apples'}),
        dict(mode='say', prompt='Count out loud.', frame='3 groups of ___', correct_when='Says it (or points while the adult says it): 3 groups of 3', tool={'k': 'equalgroups', 'groups': 3, 'each': 3, 'total': '?', 'answer': 9, 'item': 'sweets'}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[30, 40, 50], answer=40, correct_when='Shows the 40 card: 40', tool={'k': 'equalgroups', 'groups': 4, 'each': 10, 'total': '?', 'answer': 40, 'item': 'balls'}),
        dict(mode='say', prompt='Say the number sentence.', frame='5 + 5 + 5 = ___', correct_when='Says it (or points while the adult says it): 5 + 5 + 5 = 15', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': '?', 'answer': 15, 'item': 'stars'}),
        dict(mode='point', prompt='Point to all the pictures with equal groups.', correct_when='Points to A and C', tool={'k': 'equalgroups', 'groups': 3, 'each': 2, 'total': '?', 'answer': 6, 'item': 'sweets'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True. Both make 20.', tool={'k': 'numberline', 'from': 0, 'to': 20, 'labels': 'all', 'step': 10, 'jumps': [[0, 10, '+10'], [10, 20, '+10']]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[30, 35, 40], answer=35, correct_when='Shows the 35 card: 35', tool={'k': 'equalgroups', 'groups': 7, 'each': 5, 'total': '?', 'answer': 35, 'item': 'sweets'}),
    ],
    "exit": [
        dict(mode='say', prompt='Say the number sentence.', frame='2 + 2 + 2 = ___', correct_when='Says it (or points while the adult says it): 2 + 2 + 2 = 6', tool={'k': 'equalgroups', 'groups': 3, 'each': 2, 'total': '?', 'answer': 6, 'item': 'sweets'}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many fingers.', choices=[19, 20, 21], answer=20, correct_when='Shows the 20 card: 20', tool={'k': 'fingers', 'n': 10}),
    ],
})
