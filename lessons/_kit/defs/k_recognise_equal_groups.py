"""Kindergarten · Recognise equal groups.
Sources: WRM Y1 Summer Block 1 (Multiplication and division) Step 4 teaching slides, worksheet, TA pre-teach, true or
false and its Guide D teaching guide (Curriculum Hub). Groups are equal when each group has the same number, even
when they look different: “There are ___ equal groups of ___.” Count each group to check; make unequal groups equal
by moving objects. No × symbol and no word "times". Test formats: Yes / No, circle 1 answer (a, b, c), True / False.
Pictures are our own: plates of counters, rings of objects, pots of pencils drawn as plain counters. Year build yb63."""
import svg
from defs._yb35 import (vis, big, fr, choices, TF, w4, wshape, wcmp, wtrack, plates, rows_of, mc, fin, N, guide,
                        learn_guide, warm_guide, CNT, EQG, wide3)
from defs._k_w09 import trk
from defs._yb57 import ring_rows
from defs._yb63 import hands, labeled

TRK = lambda vals: trk(vals, cell=70, h=62, fs=30)
YN = choices(["Yes", "No"])
EQ = lambda: fr("{B} equal groups of {B}")


def looks(n, pers, kind="counter", s=34):
    """plates with the same number of objects arranged differently (pers = objects per row on each plate)."""
    return svg.side_by_side(*[plates([n], kind, s=s, per=p) for p in pers], gap=18)


W4, WARM = w4([
    dict(q=f'Count in 5s.{vis(TRK([5, 10, 15, None]))}', a="20", slide="Count in 5s: 5, 10, 15, ___", strand="Count in 5s", when="last week"),
    dict(q=big("4 + 4 = {B}"), a="8", slide="4 + 4 = ___", strand="Doubles", when="fluency", calc=True),
    wshape("circle", ("square", "circle", "tri"), "the circle (in the middle)"),
    wcmp("smaller", [12, 21], 12),
])

L = dict(
    id="K_Recognise_equal_groups", warm_h=30, check_h=48,
    tools=["equalgroups", "counters", "objects"],
    grade="Kindergarten",
    title="Recognize equal groups",
    slug="k-recognise-equal-groups",  # old title "Recognise equal groups" (UK spelling): the slug keeps the live URL
    ican="I can tell if groups are equal.",
    ccss="K.OA.A.1, 3.OA.A.1",
    wrm="WRM Year 1 · Summer Block 1 · Step 4",
    student_intro="In this lesson we will find equal groups. Equal groups have the same number in each group.",
    warm4=W4, warm=WARM, warm_domains=["Count in 5s", "Doubles", "Shape", "Compare"],
    prereq=[
        dict(q=f'Count the counters.{vis(plates([4], s=44))}{big("{B}")}', a="4", slide="How many counters on the plate?"),
        dict(q=f'Which plate has more? Circle it.{vis(plates([5, 3], s=34, names=["A", "B"]))}{choices(["A", "B"])}', a="A", slide="Which plate has more: A or B?"),
        dict(q=f'Is 3 the same as 3?{YN}', a="Yes", slide="Is 3 the same as 3?"),
    ],
    intro=dict(
        vocab=[("equal groups", "groups with the same number in each"), ("unequal", "the groups have different numbers"),
               ("group", "a set of things together")],
        svg=plates([3, 3, 3], s=40),
        rule="Count each group. Same number in every group: equal.",
        stem="There are ___ equal groups of ___.",
    ),
    ido=[
        dict(prompt="Are the groups equal? Circle Yes or No.", svg=plates([4, 4, 4, 3], s=34), work=YN, a="No. One plate has 3.",
             notes="Count each plate: 4, 4, 4, 3. One plate has 3, so the groups are unequal."),
        dict(prompt="The groups look different. Are they equal?", svg=looks(6, [3, 2, 6]), work=YN + EQ(), a="Yes. 3 equal groups of 6.",
             notes="They look different, so count each plate: 6, 6, 6. Same number: equal. 3 equal groups of 6."),
    ],
    wedo=[
        dict(prompt="Complete.", svg=ring_rows([2, 2, 2, 2], "ball", s=50), work=EQ(), a="4 equal groups of 2",
             notes="4 rings. Each ring has 2."),
        dict(prompt="Are the groups equal? Circle Yes or No.", svg=ring_rows([3, 4, 3], "apple", s=50), work=YN, a="No. The middle group has 4.",
             notes="Count each ring: 3, 4, 3. Not all the same."),
        dict(prompt="Amal says: “The groups look different, so they are not equal.” Circle True or False.", svg=looks(4, [2, 4, 1], s=32), work=TF,
             a="False. Each plate has 4.", notes="Look is not enough. Count each plate: 4, 4, 4."),
        dict(prompt="Draw 1 more counter to make the groups equal.", svg=plates([3, 3, 2], s=40), a="Draw 1 on the plate with 2: 3 equal groups of 3.",
             notes="Count: 3, 3, 2. The last plate needs 1 more."),
    ],
    youdo=[
        dict(stars=1, prompt="Are the groups equal? Circle Yes or No.", svg=plates([5, 5, 5], s=32), work=YN, a="Yes"),
        dict(stars=1, prompt="Complete.", svg=ring_rows([3, 3, 3], "star", s=50), work=EQ(), a="3 equal groups of 3"),
        dict(stars=1, prompt="Are the groups equal? Circle Yes or No.", svg=ring_rows([2, 2, 3], "apple", s=54), work=YN, a="No"),
        dict(stars=2, prompt="Complete.", svg=plates([4, 4, 4, 4, 4], s=28), work=EQ(), a="5 equal groups of 4"),
        dict(stars=2, wide=True, prompt="Which picture shows equal groups? Circle 1 answer.",
             svg=labeled([plates([2, 3], s=30), plates([3, 3], s=30), plates([1, 3], s=30)], ["a)", "b)", "c)"], gap=50, fs=40),
             work=choices(["a)", "b)", "c)"]), a="b)"),
        dict(stars=2, prompt="Draw 2 dots on each plate. Make 3 equal groups of 2.", svg=plates([0, 0, 0], s=40), a="2 dots on each plate"),
        dict(stars=3, prompt="The groups look different. Are they equal?", svg=looks(5, [5, 2, 3]), work=YN, a="Yes. Each has 5."),
        dict(stars=3, prompt="2 hands. Dhiyab says: “2 equal groups of 5.” Circle True or False.", svg=hands(2, s=0.8), work=TF, a="True. Each hand has 5 fingers."),
    ],
    exit=[
        dict(wide=True, prompt="Are the groups equal? Circle Yes or No.", svg=plates([5, 4, 5], s=36), work=YN, a="No"),
        dict(wide=True, prompt="Complete.", svg=ring_rows([4, 4], "ball", s=50), work=EQ(), a="2 equal groups of 4"),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 1 · Step 4 · Recognize equal groups"
L["guide_url"] = "https://drive.google.com/file/d/1yhau654DbqlsE4qQo_uFPTIsZZfIWhAh/view"
L["guide"] = guide(
    one="Groups are equal when each group has the same number of objects, even if they look different: “There are ___ equal groups of ___.”",
    dnm="count each group to check. Do not judge by how the groups look.",
    model="Real objects sorted into pots or onto plates; then pictures of plates and rings.",
    avoid="The × symbol and the word “times”. This lesson names and makes equal groups only.",
    strands=["count in 5s (last week)", "doubles (fluency)", "shapes (last term)", "compare numbers (last month)"],
    checks=["Counts 4 on a plate.", "5 is more than 3.", "3 is the same as 3."],
    gate="if a child cannot count one pot and say which pot has more, stop: 8 pencils, 4 pots, count each pot, “Which pot has more?”",
    vocab=[("equal groups", "groups with the same number in each"), ("unequal", "the groups have different numbers"), ("group", "a set of things together")],
    words=["“Equal or unequal? How do you know?”", "“Count each group. Same number in each?”",
           "“They look different, but are they equal?”", "“How can you make these groups equal?”"],
    routine="Touch each group, count it, say equal or unequal, say the stem.",
    route=["Count each plate.", "Same in each: equal. One different: unequal.", "Say the stem: ___ equal groups of ___.",
           "Groups that look different: still count.", "Make unequal groups equal by adding or moving."],
    ido_watch=["<b>Says equal by looking:</b> “Count each plate.”", "<b>Says unequal because they look different:</b> “Count them. Same number?”"],
    talk="Partner A counts each group aloud; partner B says “equal” or “unequal” and why. Swap.",
    wedo_watch=["<b>Agrees with Amal:</b> “Count each plate: 4, 4, 4.”", "<b>Draws on the wrong plate:</b> “Which plate has fewer?”"],
    stuck="Use 3 groups of 2 real counters first, then return to the picture.",
    indep="Check every student's first ★ problem within 2 minutes. Counters on the tables. Read each problem aloud.",
    skip="Protect: count each group and say equal or unequal. Leave the “look different” and find-the-mistake problems until counting groups is secure.",
    exits=["5, 4, 5: unequal: counts each group.", "2 equal groups of 4: describes equal groups."],
    show="Show 3 plates of 4 in different patterns. Amal says they are not equal. “Is Amal right? Count them.” (No.)",
    stems="“There are ___ equal groups of ___.” “They are equal because each group has the same number.” “They are unequal because ___ has more.”",
    support="Counters, paper plates or pots, cubes, mini whiteboards.",
)
L["warm_guide"] = warm_guide(["count in 5s", "doubles", "shapes", "compare numbers"],
                             "Hands for box 1; counters for box 2; trace each shape for box 3; a number track for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will find equal groups.",
    point="Equal groups have the same number in each group; we know by counting each group, not by how they look.",
    ell="Pre-teach equal groups, unequal, group. Gesture “same” with two flat hands level. Chorus the stem.",
    student="“There are 3 equal groups of 3.” Rehearse: choral, partner, on your own.",
    tier2="Real counters on paper plates first, then the picture.",
    watch="Students who judge by looks. Response: “Count each group.”")

fin(L, {
    "prereq": [
        N("In this problem we count a group.", "Touch each counter once: 4.", ["Touch each one.", "Say 4.", "Write 4."], "Frame: “There are 4.”",
          "Real counters on a plate.", "Counting one twice. Response: “Touch each one once.”", tools=[CNT(4)]),
        N("In this problem we find which has more.", "5 is more than 3, so plate A.", ["Count A: 5.", "Count B: 3.", "Circle A."], "Frame: “A has more.”",
          "Match counters 1 to 1.", "Circling B. Response: “Which number is bigger?”", tools=[CNT(8)]),
        N("In this problem we check same.", "3 and 3 are the same: equal.", ["Look at both numbers.", "Same: Yes."], "Gesture “same” with level hands.", "Two towers of 3 cubes.",
          "Circling No. Response: “Are the numbers the same?”", stuck="Gate: if same and more are not secure, compare real groups first.", tools=[CNT(6)]),
    ],
    "ido": [
        N("In this problem we check if groups are equal.", "Equal means the same number in each group; one plate has 3, so they are unequal.",
          ["Count plate 1: 4.", "Plate 2: 4. Plate 3: 4.", "Plate 4: 3.", "Not the same: No."], "Point to each plate; chorus the count.", "Real plates and counters.",
          "Saying Yes after 2 plates. Response: “Count every plate.”", say="“Count each group. Same number in each?”",
          student="“They are unequal because one plate has 3.”", tools=[{"k": "equalgroups", "groups": 4, "each": 4, "total": 15, "item": "counters"}]),
        N("In this problem the groups look different.", "Each plate has 6, so they are equal even though they look different.", ["Count plate 1: 6.", "Plate 2: 6.", "Plate 3: 6.", "Say: 3 equal groups of 6."],
          "Frame: “They look different, but they are equal.”", "Move counters into the same pattern to check.", "Saying No by looks. Response: “Count them.”", tools=[EQG(3, 6)]),
    ],
    "wedo": [
        N("In this problem we describe equal groups.", "4 rings, 2 in each: 4 equal groups of 2.", ["Count the rings: 4.", "Count in 1 ring: 2.", "Write 4 and 2."],
          "Partner A counts rings; B counts in a ring.", "Cover all rings but one.", "Writing 8. Response: “How many groups?”", tools=[EQG(4, 2, "balls")]),
        N("In this problem we check equal.", "3, 4, 3: equal groups need the same number in each, so No.", ["Count each ring.", "One has 4.", "Circle No."], "Frame: “They are unequal because one has 4.”",
          "Real apples or counters.", "Circling Yes. Response: “Count the middle ring.”", tools=[CNT(10)]),
        N("In this problem we check Amal.", "Each plate has 4, so they are equal. Amal is wrong.", ["Count each plate.", "4, 4, 4.", "Circle False."],
          "Frame: “Amal is wrong. Each plate has 4.”", "Move the counters into rows.", "Circling True. Response: “Did you count?”", tools=[EQG(3, 4)]),
        N("In this problem we make groups equal.", "3, 3, 2: the last plate needs 1 more.", ["Count each plate.", "Find the plate with fewer.", "Draw 1 more."],
          "Frame: “Now there are 3 equal groups of 3.”", "Real counters to add.", "Drawing on a plate with 3. Response: “Which plate has fewer?”", tools=[EQG(3, 3)]),
    ],
    "youdo": [
        N("In this problem we check equal.", "Every plate has 5, the same number, so the groups are equal.", ["Count each plate.", "All 5: Yes."], "Frame: “They are equal.”", "Counters.",
          "Circling No. Response: “Count each plate.”", tell="“Count every plate.”", tools=[EQG(3, 5)]),
        N("In this problem we describe groups.", "3 rings, each with the same number (3): 3 equal groups of 3.", ["Count the rings.", "Count in 1 ring.", "Write 3 and 3."], "Frame: “3 equal groups of 3.”",
          "Cover all rings but one.", "Writing 9. Response: “How many groups?”", tell="“Count the rings first.”", tools=[EQG(3, 3, "stars")]),
        N("In this problem we check equal.", "2, 2, 3: one ring has a different number, so the groups are not equal.", ["Count each ring.", "One has 3.", "Circle No."], "Frame: “They are unequal.”", "Counters.",
          "Circling Yes. Response: “Count the last ring.”", tell="“Count every group.”", tools=[CNT(7)]),
        N("In this problem we describe groups.", "★★ 5 plates of 4.", ["Count the plates: 5.", "Count on 1 plate: 4.", "Write 5 and 4."],
          "Frame: “5 equal groups of 4.”", "Touch each plate.", "Writing 4 and 5. Response: “Groups first.”", tell="“How many plates? How many on each?”", tools=[EQG(5, 4)]),
        N("In this problem we circle 1 answer.", "★★ Picture b) has 3 and 3: equal.", ["Count each plate in a), b), c).", "b) is 3 and 3.", "Circle b)."],
          "Read the choices aloud.", "Counters.", "Circling a). Response: “Is 2 the same as 3?”", tell="“Count both plates in each picture.”", tools=[EQG(2, 3)]),
        N("In this problem we make equal groups.", "★★ 2 dots on each of 3 plates.", ["Draw 2 dots on plate 1.", "Then plate 2.", "Then plate 3."],
          "Frame: “3 equal groups of 2.”", "Counters first.", "Drawing 3 on one plate. Response: “2 on each.”", tell="“Same number on every plate.”", tools=[EQG(3, 2)]),
        N("In this problem the groups look different.", "★★★ Each plate has 5: equal.", ["Count each plate.", "5, 5, 5.", "Circle Yes."],
          "Frame: “They look different, but they are equal.”", "Move counters into rows.", "Circling No by looks. Response: “Count them.”", tell="“Count, do not just look.”",
          reveals="Judges by number, not look. Skip if overloaded.", tools=[EQG(3, 5)]),
        N("In this problem we check Dhiyab.", "★★★ Each hand has 5 fingers: 2 equal groups of 5. True.", ["Count each hand.", "5 and 5.", "Circle True."],
          "Frame: “Dhiyab is right.”", "Students hold up 2 hands.", "Circling False. Response: “Count each hand.”", tell="“Count each hand.”", reveals="Sees equal groups in hands. Skip if overloaded.",
          tools=[{"k": "fingers", "n": 10}]),
    ],
    "exit": [
        N("In this problem we check equal.", "5, 4, 5: the middle plate has 4, not the same number, so No.", ["Count each plate.", "Circle."], "Read the problem aloud.", "No prompting.",
          "Circling Yes. Note it for tomorrow.", reveals="No. Counts each group."),
        N("In this problem we describe groups.", "2 rings with 4 in each: the same number, so 2 equal groups of 4.", ["Count the rings.", "Count in 1 ring."], "Read the problem aloud.", "No prompting.",
          "Writing 8. Note it for tomorrow.", reveals="2 equal groups of 4. Uses the stem."),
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



def PL(ns, thing="counters"):
    """hands-on: real plates; picture: count and write under each group."""
    n = len(ns)
    same = len(set(ns)) == 1
    return ([f"Put {n} paper plates out. Put {', '.join(map(str, ns))} {thing} on them.", "Line each plate's counters up in a row, one row under the other.",
             "The rows are all the same length: equal." if same else "One row is a different length: not equal."],
            [f"Draw {n} circles with the dots.", "Count each circle and write the number under it.",
             f"All {ns[0]}: equal." if same else f"{', '.join(map(str, ns))}: not all the same."])


add_support(L, {
    "prereq": [
        S(["Put 4 counters on a plate.", "Touch and count each: 4."], ["Draw a circle with 4 dots.", "Number the dots 1 to 4."], "“The last number tells how many.”", [CNT(4)]),
        S(["Put 5 counters on plate A and 3 on plate B.", "Match them 1 to 1.", "A has 2 left over: more."], ["Draw lines from each B dot to an A dot.", "Ring the A dots left over."],
          "“The plate with dots left over has more.”", [{"k": "compare", "a": 5, "b": 3}]),
        S(["Build 2 towers of 3 cubes.", "Stand them side by side: same height."], ["Draw 3 dots and 3 dots in 2 rows.", "Match them: none left over."], "“3 is the same as 3.”",
          [{"k": "compare", "a": 3, "b": 3}]),
    ],
    "ido": [
        S(*PL([4, 4, 4, 3]), "“Equal means the same number in every group. One plate has 3.”", [{"k": "equalgroups", "groups": 4, "each": 4, "total": 15, "item": "counters"}, CNT(15, 4)]),
        S(*PL([6, 6, 6]), "“They look different, but each has 6: 3 equal groups of 6.”", [EQG(3, 6)]),
    ],
    "wedo": [
        S(["Put 2 balls (or counters) in each of 4 hoops.", "Count the hoops: 4. Count in 1 hoop: 2."], ["Draw 4 rings with 2 dots.", "Write 4 under the rings, 2 in one ring."],
          "“4 equal groups of 2.”", [EQG(4, 2, "balls")]),
        S(*PL([3, 4, 3], "apples"), "“The middle group has 4, so they are not equal.”", [CNT(10, 4)]),
        S(*PL([4, 4, 4]), "“Each plate has 4. Amal is wrong: the look does not matter.”", [EQG(3, 4)]),
        S(["Put 3, 3 and 2 counters on 3 plates.", "Line them up in rows: the last row is short by 1.", "Add 1 counter to it."], ["Draw the plates.", "Write 3, 3, 2 under them.", "Draw 1 more dot on the plate with 2."],
          "“Add 1 to the plate with fewer. Now 3 equal groups of 3.”", [EQG(3, 3)]),
    ],
    "youdo": [
        S(*PL([5, 5, 5]), "“Every plate has 5: equal.”", [EQG(3, 5)]),
        S(["Put 3 stars (or counters) in each of 3 hoops.", "Count the hoops: 3. Count in 1 hoop: 3."], ["Draw 3 rings with 3 dots.", "Write 3 and 3."], "“3 equal groups of 3.”", [EQG(3, 3, "stars")]),
        S(*PL([2, 2, 3], "apples"), "“One ring has 3: not equal.”", [CNT(7, 3)]),
        S(["Put 4 counters on each of 5 plates.", "Count the plates: 5. Count on 1 plate: 4."], ["Draw 5 circles with 4 dots.", "Write 5 and 4."], "“5 equal groups of 4.”", [EQG(5, 4)]),
        S(["Make the 3 pictures with real plates: 2 and 3, 3 and 3, 1 and 3.", "Line up each pair of plates' counters.", "Only 3 and 3 match: b)."], ["Write the numbers under each plate.", "Circle the picture where both numbers are the same."],
          "“Equal groups have the same number: b) has 3 and 3.”", [EQG(2, 3)]),
        S(["Put 3 empty plates out.", "Put 2 counters on each plate.", "Check: 2, 2, 2."], ["Draw 2 dots on each plate.", "Write 2 under each."], "“Same number on every plate: 3 equal groups of 2.”", [EQG(3, 2)]),
        S(*PL([5, 5, 5]), "“They look different, but each has 5: equal.”", [EQG(3, 5)]),
        S(["Hold up 2 hands.", "Count the fingers on each hand: 5 and 5.", "Same number: 2 equal groups of 5. True."], ["Draw 2 hands.", "Write 5 under each."], "“Each hand is a group of 5.”",
          [{"k": "fingers", "n": 10}, EQG(2, 5)]),
    ],
    "exit": [
        S(PL([5, 4, 5])[0] + ["(Reteach after the exit ticket.)"], PL([5, 4, 5])[1], "“5, 4, 5: not equal.”", [CNT(14, 5)], ptools=[CNT(14, 5)]),
        S(["Put 4 counters in each of 2 hoops.", "Count the hoops: 2. Count in 1 hoop: 4.", "(Reteach after the exit ticket.)"], ["Draw 2 rings with 4 dots.", "Write 2 and 4."],
          "“2 equal groups of 4.”", [EQG(2, 4, "balls")], ptools=[EQG(2, 4, "balls")]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count in 5s.", steps=["Read 5, 10, 15.", "Say the next 5s number: 20.", "Write 20."], point="Counting in 5s adds one hand of 5 each time.",
        ell="Frame: “5, 10, 15, ___.”", tier2="Show one hand of 5 for each number.", watch="Writing 16. Response: “We jump 5, not 1.”",
        tools=[{"k": "hundred", "end": 20, "multiples": 5}],
        support=S(["Hold up 1 hand: 5. 2 hands: 10.", "A partner adds hands: 15, 20."], ["Draw 4 rows of 5 dots.", "Write 5, 10, 15, 20."], "“Each hand is 5 more.”", [{"k": "fingers", "n": 10}])),
    _gd(intro="In this box we double 4.", steps=["Show 4 fingers on each hand.", "Count all: 8.", "Write 8."], point="Double 4 is 4 and 4 again: 8.",
        ell="Frame: “4 + 4 = ___.”", tier2="Use 4 and 4 cubes.", watch="Writing 44. Response: “Count all the fingers.”", tools=[{"k": "tenframe", "count": 8, "frames": 1}],
        support=S(["Put 4 counters on the top row of a ten frame and 4 on the bottom.", "Count all: 8."], ["Draw 4 dots and 4 dots.", "Count all: 8."], "“4 and 4 make 8.”",
                  [{"k": "tenframe", "count": 8, "frames": 1}, {"k": "fingers", "n": 8}])),
    _gd(intro="In this box we find the circle.", steps=["Look at the 3 shapes.", "Find the round one with no corners.", "Circle it."], point="A circle is round: no straight sides, no corners.",
        ell="Frame: “It is a circle.”", tier2="Trace each shape.", watch="Circling the square. Response: “Does it have corners?”",
        tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}],
        support=S(["Hold a square, circle and triangle tile.", "Feel for corners.", "Hold up the one with none."], ["Draw the shapes.", "Dot each corner: no dots is the circle."],
                  "“A circle has no corners.”", [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}])),
    _gd(intro="In this box we find the smaller number.", steps=["Read 12 and 21.", "Look at the tens: 1 ten or 2 tens.", "Circle 12."], point="12 has 1 ten and 21 has 2 tens, so 12 is smaller.",
        ell="Frame: “12 is smaller than 21.”", tier2="Find both on a number track.", watch="Circling 21 (same digits). Response: “How many tens in each?”", tools=[{"k": "compare", "a": 12, "b": 21}],
        support=S(["Build 12 (1 ten stick, 2 cubes) and 21 (2 ten sticks, 1 cube).", "Compare the ten sticks.", "12 has fewer tens: smaller."], ["Draw 1 stick and 2 dots; 2 sticks and 1 dot.", "Circle the one with fewer sticks."],
                  "“The same digits, but 12 has only 1 ten.”", [{"k": "bundles", "tens": 1, "ones": 2}, {"k": "compare", "a": 12, "b": 21}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Equal groups are the start of multiplication (2.OA.C.4, 3.OA.A.1); not in the Kindergarten CCSS."

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Equal groups have the same number in each group, however they look: the plates (equal groups, the page's picture)
# first when they are equal; each plate's counters lined up as a cube tower (towers the same height = equal; the
# "line them up in rows" move) second; the array of those rows or counting the groups in steps third. Unequal groups:
# the towers first (one is a different height), then the fair-share mode (planned sharemat) that evens them out.
from lessons import set_best, set_support_tools  # noqa: E402
EG = lambda g, e, item="counters": {"k": "equalgroups", "groups": g, "each": e, "total": g * e, "item": item}
TW = lambda *s: {"k": "cube", "towers": list(s)}
FAIR = lambda *s: {"k": "sharemat", "mode": "fair", "start": list(s), "total": sum(s), "groups": len(s), "item": "counter"}
AR = lambda g, e: {"k": "array", "rows": g, "cols": e}
YES = lambda g, e, item="counters": [EG(g, e, item), TW(*[e] * g), AR(g, e)]
NO = lambda *s: [TW(*s), FAIR(*s), {"k": "counters", "n": sum(s), "rows": max(s)}]
set_best(L, {
    "warm": [
        [{"k": "hundred", "end": 20, "multiples": 5}, {"k": "fingers", "n": 10}, {"k": "numberline", "from": 0, "to": 20, "step": 5, "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}],
        [{"k": "tenframe", "count": 4, "count2": 4, "frames": 1}, TW(4, 4), {"k": "fingers", "n": 8}],
        [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "bundles", "tens": 1, "ones": 2}, {"k": "compare", "a": 12, "b": 21}, {"k": "hundred", "shade": [12, 21], "window": [1, 30]}],
    ],
    "prereq": [
        [{"k": "countmat", "n": 4, "kind": "cube", "layout": "ring"}, {"k": "counters", "n": 4}, {"k": "dotcards", "n": 4, "layout": "dice"}],
        [{"k": "matchline", "a": 5, "b": 3, "kind_a": "counter", "kind_b": "counter", "spread": "even"}, {"k": "compare", "a": 5, "b": 3}, TW(5, 3)],
        [TW(3, 3), {"k": "matchline", "a": 3, "b": 3, "kind_a": "counter", "kind_b": "counter", "spread": "even"}, {"k": "compare", "a": 3, "b": 3}],
    ],
    "ido": [NO(4, 4, 4, 3), YES(3, 6)],
    "wedo": [YES(4, 2, "balls"), NO(3, 4, 3), YES(3, 4), [TW(3, 3, 2), FAIR(3, 3, 2), EG(3, 3)]],
    "youdo": [
        YES(3, 5), YES(3, 3, "stars"), NO(2, 2, 3), YES(5, 4),
        [EG(2, 3), TW(3, 3), {"k": "cube", "towers": [2, 3]}],
        [EG(3, 2), TW(2, 2, 2), {"k": "counters", "n": 6, "rows": 2}],
        YES(3, 5),
        [{"k": "fingers", "n": 10}, EG(2, 5), TW(5, 5)],
    ],
    "exit": [NO(5, 4, 5), YES(2, 4, "balls")],
})
set_support_tools(L, {
    "warm": [
        ({"k": "fingers", "n": 10}, {"k": "array", "rows": 4, "cols": 5}),
        ({"k": "tenframe", "count": 4, "count2": 4, "frames": 1}, {"k": "dotcards", "n": 8, "layout": "domino", "parts": [4, 4]}),
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}),
        ({"k": "bundles", "tens": 1, "ones": 2}, {"k": "bundles", "tens": 2, "ones": 1}),
    ],
    "prereq": [({"k": "counters", "n": 4}, {"k": "dotcards", "n": 4, "layout": "dice"}), (TW(5, 3), {"k": "matchline", "a": 5, "b": 3, "kind_a": "counter", "kind_b": "counter", "spread": "even"}),
               (TW(3, 3), {"k": "matchline", "a": 3, "b": 3, "kind_a": "counter", "kind_b": "counter", "spread": "even"})],
    "ido": [(TW(4, 4, 4, 3), FAIR(4, 4, 4, 3)), (TW(6, 6, 6), EG(3, 6))],
    "wedo": [(EG(4, 2, "balls"), EG(4, 2, "balls")), (TW(3, 4, 3), FAIR(3, 4, 3)), (TW(4, 4, 4), EG(3, 4)), (TW(3, 3, 2), FAIR(3, 3, 2))],
    "youdo": [(TW(5, 5, 5), EG(3, 5)), (EG(3, 3, "stars"), EG(3, 3, "stars")), (TW(2, 2, 3), FAIR(2, 2, 3)), (EG(5, 4), EG(5, 4)), (TW(3, 3), EG(2, 3)),
              (EG(3, 2), EG(3, 2)), (TW(5, 5, 5), EG(3, 5)), ({"k": "fingers", "n": 10}, EG(2, 5))],
    "exit": [(TW(5, 4, 5), FAIR(5, 4, 5)), (EG(2, 4, "balls"), EG(2, 4, "balls"))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[15, 20, 25], answer=20, correct_when='Shows the 20 card: 20', tool={'k': 'hundred', 'end': 20, 'multiples': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 4, 'count2': 4, 'frames': 1}),
        dict(mode='point', prompt='Point to the circle.', at='middle', correct_when='Points to the circle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'triangle'], 'show': ['vertices']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[12, 21], answer=12, correct_when='Points to or taps 12: 12', tool={'k': 'bundles', 'tens': 1, 'ones': 2}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'countmat', 'n': 4, 'kind': 'cube', 'layout': 'ring'}),
        dict(mode='point', prompt='Point to the plate that has more.', at=1, correct_when='Points to A', tool={'k': 'matchline', 'a': 5, 'b': 3, 'kind_a': 'counter', 'kind_b': 'counter', 'spread': 'even'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is 3 the same as 3?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes', tool={'k': 'cube', 'towers': [3, 3]}),
    ],
    "ido": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. One plate has 3.', tool={'k': 'cube', 'towers': [4, 4, 4, 3]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are they equal?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. 3 equal groups of 6.', tool={'k': 'equalgroups', 'groups': 3, 'each': 6, 'total': 18, 'item': 'counters'}),
    ],
    "wedo": [
        dict(mode='say', prompt='Say the answer.', frame='4 equal groups of ___', correct_when='Says it (or points while the adult says it): 4 equal groups of 2', tool={'k': 'equalgroups', 'groups': 4, 'each': 2, 'total': 8, 'item': 'balls'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. The middle group has 4.', tool={'k': 'cube', 'towers': [3, 4, 3]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Amal right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. Each plate has 4.', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'total': 12, 'item': 'counters'}),
        dict(mode='build', prompt='Put 1 more counter.', correct_when='Builds it: Draw 1 on the plate with 2: 3 equal groups of 3.', tool={'k': 'cube', 'towers': [3, 3, 2]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups equal?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': 15, 'item': 'counters'}),
        dict(mode='say', prompt='Say the answer.', frame='3 equal groups of ___', correct_when='Says it (or points while the adult says it): 3 equal groups of 3', tool={'k': 'equalgroups', 'groups': 3, 'each': 3, 'total': 9, 'item': 'stars'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No', tool={'k': 'cube', 'towers': [2, 2, 3]}),
        dict(mode='say', prompt='Say the answer.', frame='5 equal groups of ___', correct_when='Says it (or points while the adult says it): 5 equal groups of 4', tool={'k': 'equalgroups', 'groups': 5, 'each': 4, 'total': 20, 'item': 'counters'}),
        dict(mode='point', prompt='Point to the picture that shows equal groups.', correct_when='Points to b)', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': 6, 'item': 'counters'}),
        dict(mode='build', prompt='Use counters in groups to make 3 equal groups of 2.', correct_when='Builds it: 2 dots on each plate', tool={'k': 'equalgroups', 'groups': 3, 'each': 2, 'total': 6, 'item': 'counters'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are they equal?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. Each has 5.', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': 15, 'item': 'counters'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Dhiyab right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True. Each hand has 5 fingers.', tool={'k': 'fingers', 'n': 10}),
    ],
    "exit": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No', tool={'k': 'cube', 'towers': [5, 4, 5]}),
        dict(mode='say', prompt='Say the answer.', frame='2 equal groups of ___', correct_when='Says it (or points while the adult says it): 2 equal groups of 4', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'total': 8, 'item': 'balls'}),
    ],
})
