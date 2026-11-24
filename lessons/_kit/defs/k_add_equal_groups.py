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
    return nc(plates(groups, kind=kind, s=s, per=per or (5 if max(groups) >= 5 else 3)))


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
             a="3 groups of 2; 6", notes="3 plates, 2 sweets on each: 3 groups of 2. Count in 2s: 2, 4, 6. 2 + 2 + 2 = 6."),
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
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 3 + 2 = 5. Note it.", reveals="Adds equal groups from a picture."),
        N("In this problem we add 4 groups of 5.", "4 hands of 5: 20.", ["Count in 5s."],
          "Read the question aloud.", "Read aloud.", "Writing 4 or 9. Note it.", reveals="Counts in the group size."),
    ],
})
