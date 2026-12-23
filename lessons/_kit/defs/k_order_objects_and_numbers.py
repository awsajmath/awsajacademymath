"""Kindergarten · Order objects and numbers. Support block lesson (K W36).
Sources: WRM Y1 Autumn Block 1 (Place value within 10) Step 14 teaching slides, worksheet, answers, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). To order 3 groups or numbers: count each one, find the smallest and the
greatest, then put the last one between them; say the order aloud (smallest to greatest, or greatest to smallest).
Cube trains line up on the left; a 0 to 10 number track shows the order by position. Order by value, never by where the
number sits on the page. Numbers stay within 10. Pictures are our own (groups in boxes, cube trains, number cards and a
number track). Test formats: circle 1 answer, circle all that apply, True / False. K rules: at most 2 frame lines a
problem, 4-page sheet. Year build yb69."""
from defs._yb69 import N, attach, finish_warm, guide, gd, big, fr, frs, pick, Wm, nc, W, choices, kgroups, trains
from defs._yb18 import towers, cards, TF, wq
from defs._yb01 import group
from defs._k_w09 import trk, tfn
from defs._yb13 import sized

NT = {"k": "numbertrack", "from": 0, "to": 10}
COLS = ["red", "blue", "green", "yellow"]
CU = lambda *ns: {"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True,          # cube towers of these heights (QA qw1: was "cube", which has no towers setup)
                  "items": [{"name": f"{n} cube{'' if n == 1 else 's'}", "len": n, "color": COLS[i]} for i, n in enumerate(ns)]}
ORD = big("{B}, {B}, {B}")
CARDS = lambda *ns: cards([str(n) for n in ns], w=100, h=90, fs=54, gap=28)

WARM4 = [
    Wm(wq("Count the stars.", nc(group("star", 6, s=46, per=3)), "{B}"), "6", "Count the stars.", "Counting", "fluency"),
    Wm(f'Circle the greater number.{choices([4, 7])}', "7", "Which is greater, 4 or 7?", "Compare", "last week"),
    Wm(wq("Count on. What comes next?", trk([7, 8, 9, None], cell=70, h=66, fs=34)), "10", "7, 8, 9, ___", "Count on", "last month"),
    Wm(wq("How many counters?", nc(tfn(8, cell=48)), "{B}"), "8", "How many counters in the ten frame?", "Ten frame", "last term"),
]

L = dict(
    id="K_Order_objects_and_numbers", warm_h=30, check_h=48,
    tools=["cube", "numbertrack", "counters", "tenframe"],
    grade="Kindergarten",
    title="Order objects and numbers",
    ican="I can put 3 groups or 3 numbers in order.",
    ccss="",
    wrm="WRM Year 1 · Autumn Block 1 · Step 14",
    prereq=[
        dict(q=f'Which number is greater? Circle it.{choices([4, 6])}', a="6", slide="Which is greater, 4 or 6?"),
        dict(q=wq("Circle the shorter tower.", towers(5, 3, s=40, gap=80)), a="the 2nd tower (3 cubes)", slide="Which tower is shorter?"),
        dict(q=wq("Count the apples.", nc(group("apple", 7, s=50, per=4)), "{B}"), a="7", slide="Count the apples."),
    ],
    intro=dict(
        vocab=[("smallest", "the one that is the least"), ("greatest", "the one that is the most"), ("order", "put numbers from smallest to greatest")],
        svg=trains([3, 5, 9]),
        rule="Find the smallest. Find the greatest. The last one goes between them.",
        stem="The smallest is ___. The greatest is ___. In order: ___, ___, ___.",
    ),
    ido=[
        dict(prompt="Count each group. Circle the greatest group.", svg=kgroups([("star", 2, "A"), ("apple", 5, "B"), ("ball", 3, "C")]),
             work="", a="B (5)", notes="A has 2, B has 5, C has 3. 5 is the most, so B is the greatest group. A is the smallest."),
        dict(prompt="Order the cube trains from greatest to smallest.", svg=trains([5, 9, 3]), work=ORD, a="9, 5, 3",
             notes="The longest train is 9: greatest. The shortest is 3: smallest. 5 goes between: 9, 5, 3."),
    ],
    wedo=[
        dict(prompt="Count each group. Circle the smallest group.", svg=kgroups([("apple", 4, "A"), ("star", 1, "B"), ("ball", 6, "C")]),
             work="", a="B (1)"),
        dict(prompt="Order from smallest to greatest.", svg=CARDS(6, 3, 9), work=ORD, a="3, 6, 9"),
        dict(prompt="Luay says: “9, 4, 1 goes from smallest to greatest.” Circle True or False.", svg=CARDS(9, 4, 1), work=TF,
             a="False. 9 is the greatest, not the smallest. Smallest to greatest is 1, 4, 9."),
    ],
    youdo=[
        dict(stars=1, prompt="Order the cube trains from smallest to greatest.", svg=trains([2, 7, 4]), work=ORD, a="2, 4, 7"),
        dict(stars=1, prompt="Circle the greatest number.", svg=None, work=choices([8, 3, 5]), a="8"),
        dict(stars=1, prompt="Count each group. Circle the greatest group.", svg=kgroups([("ball", 3, "A"), ("apple", 2, "B"), ("star", 6, "C")]),
             work="", a="C (6)"),
        dict(stars=2, prompt="Order from smallest to greatest.", svg=CARDS(1, 9, 4), work=ORD, a="1, 4, 9"),
        dict(stars=2, prompt="Order from greatest to smallest.", svg=sized(CARDS(0, 6, 5), 2.4), work=ORD, a="6, 5, 0"),
        dict(stars=3, prompt="The order is 2, ___, 8. Circle all the numbers that fit.", svg=None, work=choices([1, 5, 7, 9]), a="5 and 7"),
        dict(stars=3, wide=True, prompt="Draw a cube train between 3 and 6 cubes long.", svg=trains([3, 0, 6], blank_row=1), work=fr("My train has {B} cubes."),
             a="4 or 5 cubes"),
    ],
    exit=[
        dict(wide=True, prompt="Order from smallest to greatest.", svg=CARDS(5, 2, 8), work=ORD, a="2, 5, 8"),
        dict(wide=True, prompt="Circle the smallest number.", work=choices([7, 4, 9]), a="4"),
    ],
)
L["student_intro"] = "In this lesson we will put groups and numbers in order: smallest to greatest."

L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 1 · Step 14 · Order objects and numbers"
L["guide_url"] = "https://drive.google.com/file/d/1U4mfOkoULsYJ-JQuDp9wiJaw22sXZmaM/view"
L["guide"] = guide(
    one="A set of groups or numbers can be put in order by size: “The smallest is ___. The greatest is ___. In order: ___, ___, ___.”",
    dnm="ordering is comparing again and again: find the smallest and the greatest first, then the middle one. Order by the number, not by where it sits on the page.",
    model="Cube trains of 5, 9 and 3 lined up on the left; a 0 to 10 number track for numbers.",
    avoid="Numbers over 10. Thinking there is only 1 right answer for the “draw a train between” task.",
    strands=["counting (fluency)", "compare (last week)", "count on (last month)", "ten frame (last term)"],
    checks=["6 is greater than 4.", "The 3 tower is shorter.", "Count 7 apples."],
    gate="if a child cannot compare 2 numbers, ordering 3 is too much. Compare 2 towers with &lt;, &gt;, = first (instructional assistant pre-teach).",
    vocab=[("smallest", "the least"), ("greatest", "the most"), ("order", "smallest to greatest")],
    words=["“Which has the most? Which has the fewest?”", "“Find the smallest. Find the greatest.”", "“Where does the last one go?”",
           "“Say the order.”"],
    routine="Count it → build it with cubes → line the trains up → say the order → write it.",
    route=["Recap: compare 2 groups.", "Count each of 3 groups.", "We Do 1, partly worked: A and B are counted; students count C and circle the greatest.", "Find the smallest and the greatest.", "Put the middle one between them.",
           "Say the order aloud.", "Numbers: build towers, then use the number track."],
    ido_watch=["<b>Copies the numbers as they are on the page:</b> “Is 9 the smallest? Build them.”", "<b>Mixes up smallest and greatest:</b> “Greatest is the longest train.”"],
    talk="Partner A builds 3 towers. Partner B points to the smallest and the greatest and says the order. Swap.",
    wedo_watch=["<b>Circles the group with the biggest pictures:</b> “Count them. How many?”", "<b>Agrees with Luay:</b> “Is 9 the smallest?”"],
    stuck="Build each number with cubes and stand the towers side by side.",
    indep="Check every child's first ★ problem within 2 minutes. Cubes and a number track on every table. Read each question aloud.",
    skip="Protect: order 3 towers and 3 numbers smallest to greatest. Leave the ★★★ problems until ordering is secure.",
    exits=["5, 2, 8 → 2, 5, 8.", "The smallest of 7, 4, 9 is 4."],
    show="Show 9, 4, 1. “Is this smallest to greatest? How do you know?” (No: 1, 4, 9.)",
    stems="“The smallest is ___.” “The greatest is ___.” “In order: ___, ___, ___.”",
    support="Cubes, a 0 to 10 number track, counters, number cards to move.",
)
finish_warm(L, WARM4, "Touch each star; build 4 and 7 with cubes; count on with fingers; a ten frame with counters.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: smallest, greatest and order.",
                      point="The shortest train has the fewest cubes: it is the smallest. The longest train is the greatest. In order they grow like steps.",
                      ell="Point to the shortest train: “smallest.” The longest: “greatest.” Walk fingers up the steps: “in order.” Students echo.",
                      student="“The smallest is 3. The greatest is 9. In order: 3, 5, 9.” Choral, partner, alone.",
                      tier2="Build the 3 trains with real cubes and line them up from shortest to longest.",
                      watch="Children who read the trains top to bottom as the order. Response: “Which is the shortest? Start there.”")

attach(L, {
    "prereq": [
        N("In this problem we find the greater number.", "6 comes after 4 when we count, so 6 is greater.", ["Count to 6.", "6 comes after 4."], "Frame: “6 is greater than 4.”",
          "Build 4 and 6 with cubes.", "Circling 4. Response: “Which tower is taller?”", tools=[CU(4, 6)]),
        N("In this problem we find the shorter tower.", "The tower with fewer cubes is shorter: 3.", ["Look at both towers.", "Circle the short one."], "Frame: “3 is shorter than 5.”",
          "Build both towers.", "Circling the tall one. Response: “Shorter means less tall.”", tools=[CU(5, 3)]),
        N("In this problem we count.", "Touch each apple once: 7.", ["Touch and count.", "Write 7."], "Frame: “There are 7 apples.”", "Move a counter onto each apple.",
          "Counting one twice. Response: “Touch each one once.”", stuck="Gate: if comparing 2 numbers is not secure, compare 2 towers first.",
          tools=[{"k": "counters", "n": 7}]),
    ],
    "ido": [
        N("In this problem we find the greatest group.", "Count each group: 2, 5, 3. 5 is the most, so B is the greatest.", ["Count A: 2.", "Count B: 5.", "Count C: 3.", "5 is the most: circle B."],
          "Frame: “The greatest group is B.”", "Put a counter on each picture.", "Circling the group that looks biggest. Response: “Count each group.”",
          say="“Which has the most? Which has the fewest?”", tools=[{"k": "counters", "n": 5}]),
        N("In this problem we order cube trains.", "The longest train is 9 (greatest), the shortest is 3 (smallest), 5 is between: 9, 5, 3.",
          ["Find the longest: 9.", "Find the shortest: 3.", "5 goes between.", "Say “9, 5, 3.”"], "Frame: “The greatest is 9. The smallest is 3.”",
          "Build the 3 trains with cubes.", "Writing 5, 9, 3 (as on the page). Response: “Greatest first: which is longest?”", say="“Find the greatest. Find the smallest.”",
          tools=[CU(5, 9, 3)]),
    ],
    "wedo": [
        N("In this problem we find the smallest group.", "Count: 4, 1, 6. 1 is the fewest, so B is the smallest.", ["Count each group.", "Find the fewest.", "Circle B."],
          "Frame: “The smallest group is B.”", "Put a counter on each picture.", "Circling C. Response: “Smallest means the fewest.”", tools=[{"k": "counters", "n": 6}]),
        N("In this problem we order numbers.", "3 is the smallest, 9 is the greatest, 6 goes between: 3, 6, 9.", ["Find the smallest: 3.", "Find the greatest: 9.", "6 between."],
          "Frame: “In order: 3, 6, 9.”", "Build each with cubes.", "Writing 6, 3, 9. Response: “Which is smallest?”", tools=[CU(6, 3, 9)]),
        N("In this problem we check Luay.", "9 is the greatest, so it cannot come first in smallest to greatest. The order is 1, 4, 9.", ["Find the smallest: 1.", "Is 1 first? No.", "Circle False."],
          "Frame: “Luay is not right. The smallest is 1.”", "Build the 3 towers.", "Circling True. Response: “Is 9 the smallest?”", tools=[CU(9, 4, 1)]),
    ],
    "youdo": [
        N("In this problem we order cube trains.", "★ Shortest 2, then 4, longest 7: 2, 4, 7.", ["Find the shortest.", "Find the longest.", "Middle one between."],
          "Frame: “In order: 2, 4, 7.”", "Build the trains.", "Writing 2, 7, 4. Response: “Which train is shortest?”", tell="“Smallest first.”", tools=[CU(2, 7, 4)]),
        N("In this problem we find the greatest.", "★ 8 comes last when we count: 8 is the greatest.", ["Find each on the track.", "Circle the last one: 8."],
          "Frame: “The greatest is 8.”", "Number track.", "Circling 3. Response: “Greatest means the most.”", tell="“Greatest is the most.”", tools=[NT]),
        N("In this problem we find the greatest group.", "★ Count: 3, 2, 6. 6 is the most: C.", ["Count each group.", "Find the most.", "Circle C."],
          "Frame: “The greatest group is C.”", "Counters.", "Circling A. Response: “Count each group.”", tell="“Count every group first.”", tools=[{"k": "counters", "n": 6}]),
        N("In this problem we order numbers.", "★★ 1 is the smallest, 9 the greatest, 4 between: 1, 4, 9.", ["Smallest first.", "Greatest last.", "Middle between."],
          "Frame: “In order: 1, 4, 9.”", "Number track.", "Copying 1, 9, 4. Response: “Is 9 before 4?”", tell="“Do not copy the cards: put them in order.”", tools=[NT]),
        N("In this problem we order greatest first.", "★★ 6 is the greatest, 0 the smallest: 6, 5, 0.", ["Greatest first: 6.", "Then 5.", "Smallest last: 0."],
          "Frame: “In order: 6, 5, 0.”", "Build towers (0 is no cubes).", "Writing 0, 5, 6. Response: “Read the question: greatest first.”",
          tell="“This time the greatest goes first.”", tools=[NT]),
        N("In this problem we find numbers between.", "★★★ Numbers between 2 and 8 fit: 5 and 7. 1 is too small, 9 is too big.", ["Find 2 and 8 on the track.", "Which are between?", "Circle all that fit."],
          "Frame: “5 is between 2 and 8.”", "Number track: cover the numbers outside 2 to 8.", "Circling 9. Response: “Is 9 between 2 and 8?”",
          tell="“There can be more than 1 answer.”", reveals="Reasons from smallest and greatest. Skip if overloaded.", tools=[NT]),
        N("In this problem we draw a cube train.", "★★★ Between 3 and 6: 4 or 5 cubes long.", ["Look at 3 and 6.", "Pick 4 or 5.", "Draw it."], "Frame: “My train has 4 cubes.”",
          "Build it with cubes first.", "Drawing 7. Response: “Is it shorter than 6?”", tell="“Longer than 3, shorter than 6.”",
          reveals="Sees more than 1 answer. Skip if overloaded.", tools=[CU(3, 4, 6)]),
    ],
    "exit": [
        N("In this problem we order numbers.", "2, 5, 8.", ["Smallest first."], "Read the question aloud.", "Read aloud; no prompting.",
          "Copying 5, 2, 8. Note it.", reveals="Orders 3 numbers."),
        N("In this problem we find the smallest.", "4.", ["Circle 4."], "Read the question aloud.", "Read aloud.", "Circling 9. Note it.", reveals="Knows smallest."),
    ],
})


# ---------- QA qw1 (27 Nov): tools preloaded, visual / concrete support cards, warm-up teacher notes ----------
from lessons import _gd as _lgd


def _set(p, **upd):
    kw = dict(getattr(p.get("guide"), "kw", None) or {})
    assert kw, p.get("prompt") or p.get("q")
    kw.update(upd); p["guide"] = gd(**kw)


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


NTM = lambda *ns: {"k": "numbertrack", "from": 0, "to": 10, "label": "Number track 0 to 10: " + ", ".join(map(str, ns))}
OBJ = lambda gs: {"k": "objects", "items": [{"kind": k, "n": n, "color": c} for (k, n), c in zip(gs, ["yellow", "red", "blue"])]}


def order(ns, up=True, what="numbers"):        # order 3 numbers
    s = sorted(ns, reverse=not up)
    lo, hi = min(ns), max(ns)
    return _S([f"Build a cube tower for each number: {', '.join(map(str, ns))}.", "Stand the towers side by side on the table, bottoms lined up.",
               f"Move the shortest ({lo}) to the {'left' if up else 'right'} and the tallest ({hi}) to the {'right' if up else 'left'}.", f"Put the last tower between. Read: {', '.join(map(str, s))}."],
              [f"Find each number on a 0 to 10 number track and ring it.", f"Read the rings from {'left to right' if up else 'right to left'}: {', '.join(map(str, s))}."],
              f"“{lo} is the smallest: fewest cubes. {hi} is the greatest: most cubes. Numbers further along the track are greater.”", [CU(*ns), NTM(*ns)])


def groups(gs, most=True):                     # gs = [(kind, n, letter)]
    pick_ = max(gs, key=lambda g: g[1]) if most else min(gs, key=lambda g: g[1])
    return _S([f"Put a counter on each picture. Make a tower of counters for each group: {', '.join(str(g[1]) for g in gs)}.", "Stand the towers side by side.",
               f"The {'tallest' if most else 'shortest'} tower is group {pick_[2]} ({pick_[1]})."],
              ["Write the number under each group.", f"Ring the {'biggest' if most else 'smallest'} number: {pick_[1]}."],
              f"“Count each group: the {'greatest' if most else 'smallest'} group has the {'most' if most else 'fewest'}, not the biggest pictures.”",
              [OBJ([(g[0], g[1]) for g in gs]), CU(*[g[1] for g in gs])])


for p, s in zip(L["prereq"], [
    _S(["Build towers of 4 and 6 cubes. Stand them side by side.", "The taller tower has more: 6."], ["Number track 0 to 10: 6 is after 4."], "“6 comes after 4 when we count, so 6 is greater.”",
       [CU(4, 6), {"k": "compare", "a": 4, "b": 6}]),
    _S(["Build towers of 5 and 3 cubes, bottoms lined up.", "Run a finger across the tops: 3 is lower."], ["Draw both towers on squared paper and count the squares."],
       "“The tower with fewer cubes is shorter: 3 cubes.”", [CU(5, 3)]),
    _S(["Put a counter on each apple, then count the counters in a line: 7."], ["Draw a dot on each apple as you count."], "“The last number tells how many: 7.”",
       [{"k": "objects", "kind": "apple", "n": 7}]),
]): _set(p, support=s, tools=s["tools"])
_set(L["ido"][0], support=groups([("star", 2, "A"), ("apple", 5, "B"), ("ball", 3, "C")]), tools=[OBJ([("star", 2), ("apple", 5), ("ball", 3)]), CU(2, 5, 3)])
_set(L["ido"][1], support=order([5, 9, 3], up=False))
_set(L["wedo"][0], support=groups([("apple", 4, "A"), ("star", 1, "B"), ("ball", 6, "C")], most=False), tools=[OBJ([("apple", 4), ("star", 1), ("ball", 6)]), CU(4, 1, 6)])
_set(L["wedo"][1], support=order([6, 3, 9]))
t = order([9, 4, 1]); t["say"] = "“Smallest to greatest starts with the fewest cubes: 1. Luay started with 9, the greatest, so Luay is not right.”"
_set(L["wedo"][2], support=t)
y = [order([2, 7, 4]),
     _S(["Build towers of 8, 3 and 5 cubes. The tallest is 8."], ["Ring 8, 3 and 5 on a number track. 8 is the furthest along."], "“8 comes last when we count, so 8 is the greatest.”",
        [CU(8, 3, 5), NTM(8, 3, 5)]),
     groups([("ball", 3, "A"), ("apple", 2, "B"), ("star", 6, "C")]),
     order([1, 9, 4]), order([0, 6, 5], up=False),
     _S(["Build towers of 2 and 8. Try towers of 1, 5, 7 and 9 between them.", "Taller than 2 and shorter than 8 fits: 5 and 7."],
        ["Number track 0 to 10: cover the numbers before 2 and after 8. Which cards are still showing? 5 and 7."], "“Between 2 and 8 means greater than 2 and smaller than 8.”",
        [CU(2, 5, 7, 8), NTM(1, 2, 5, 7, 8, 9)]),
     _S(["Build towers of 3 and 6 cubes.", "Build a tower taller than 3 and shorter than 6: 4 or 5 cubes."], ["Draw your train between the 3 train and the 6 train."],
        "“Between 3 and 6 means more than 3 cubes and fewer than 6: 4 or 5.”", [CU(3, 4, 6)])]
for i, s in enumerate(y): _set(L["youdo"][i], support=s, tools=s["tools"])
_set(L["exit"][0], support=order([5, 2, 8]), tools=[CU(5, 2, 8)])
e = _S(["Build towers of 7, 4 and 9 cubes. The shortest is 4."], ["Ring 7, 4 and 9 on a number track. 4 comes first."], "“4 comes first when we count, so 4 is the smallest.”",
       [CU(7, 4, 9), NTM(7, 4, 9)])
_set(L["exit"][1], support=e, tools=[CU(7, 4, 9)])

L["warm4_guides"] = [
    _lgd(intro="In this box we count the stars.", steps=["Touch each star once.", "Count: 1 to 6.", "Write 6."], point="The last number we say is how many stars.",
         ell="Frame: “There are ___ stars.”", tier2="Put a counter on each star.", watch="Counting one twice. Response: “Touch each one once.”",
         tools=[{"k": "objects", "kind": "star", "n": 6}],
         support=_S(["Put 6 counters in a line. Move each one as you count."], ["Draw a dot on each star: 3 and 3."], "“The last number tells how many: 6.”",
                    [{"k": "objects", "kind": "star", "n": 6}, {"k": "dotcards", "n": 6}])),
    _lgd(intro="In this box we find the greater number.", steps=["Build 4 and 7 with cubes.", "The taller tower is greater.", "Circle 7."], point="7 comes after 4 when we count, so 7 is greater.",
         ell="Frame: “7 is greater than 4.”", tier2="Build 2 cube towers side by side.", watch="Circling 4. Response: “Which tower has more?”", tools=[{"k": "compare", "a": 4, "b": 7}],
         support=_S(["Build towers of 4 and 7 cubes.", "Stand them side by side: 7 is taller."], ["Ring 4 and 7 on a number track: 7 is further along."], "“7 has 3 more than 4, so 7 is greater.”",
                    [{"k": "compare", "a": 4, "b": 7}, CU(4, 7)])),
    _lgd(intro="In this box we count on.", steps=["Read 7, 8, 9.", "Say the next number: 10.", "Write 10."], point="Counting on, each number is 1 more: after 9 comes 10.",
         ell="Frame: “After 9 comes ___.”", tier2="Count along a number track with a finger.", watch="Writing 1 or 0. Response: “9, then 10.”",
         tools=[{"k": "numbertrack", "from": 5, "to": 10, "marker": 9}],
         support=_S(["Put 9 counters on a ten frame. Add 1: the frame is full, 10."], ["Number track 5 to 10: step 1 right from 9."], "“1 more than 9 fills the ten frame: 10.”",
                    [{"k": "tenframe", "count": 9}, {"k": "numbertrack", "from": 5, "to": 10, "marker": 9}])),
    _lgd(intro="In this box we count the counters in a ten frame.", steps=["The top row is full: 5.", "Count on the bottom row: 6, 7, 8.", "Write 8."], point="A full row is 5, so we count on from 5.",
         ell="Frame: “There are ___ counters.”", tier2="Touch each counter.", watch="Counting the empty boxes. Response: “Count only the counters.”", tools=[{"k": "tenframe", "count": 8}],
         support=_S(["Put 8 counters on a ten frame: 5 on top, 3 below."], ["Count the empty boxes: 2. 10 take away 2 is 8."], "“5 and 3 more is 8. 2 empty boxes, so 2 less than 10.”",
                    [{"k": "tenframe", "count": 8}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Ordering 3 groups or numbers to 10: cube towers stood side by side with the bottoms lined up (the lesson's model; the
# heights show the order) first; the 0 to 10 number line with the numbers marked (left is smaller) second; the groups
# as pictures or number cards third. Group problems: the picture groups first, then their towers.
from lessons import set_best, set_support_tools  # noqa: E402
COL = ["red", "blue", "green", "yellow"]
UH = lambda *ns: {"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True, "items": [{"name": f"{n} cube{'' if n == 1 else 's'}", "len": n, "color": COL[i]} for i, n in enumerate(ns)]}
NL = lambda *ns: {"k": "numberline", "from": 0, "to": 10, "marks": list(ns)}
GR = lambda *g: {"k": "objects", "items": [{"kind": k, "n": n, "color": c} for k, n, c in g]}
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 6, "kind": "star", "layout": "scatter"}, {"k": "objects", "kind": "star", "n": 6}, {"k": "dotcards", "n": 6, "layout": "dice", "parts": [3, 3]}],
        [{"k": "compare", "a": 4, "b": 7}, UH(4, 7), {"k": "numbertrack", "from": 0, "to": 10, "marker": 7}],
        [{"k": "numbertrack", "from": 5, "to": 10, "marker": 9, "hide": [10]}, {"k": "tenframe", "count": 9}, {"k": "numcards", "from": 5, "to": 10, "hide": [10]}],
        [{"k": "tenframe", "count": 8}, {"k": "flashdots", "n": 8, "style": "tenframe", "seconds": 2}, {"k": "fingers", "n": 8}],
    ],
    "prereq": [
        [UH(4, 6), {"k": "compare", "a": 4, "b": 6}, NL(4, 6)],
        [UH(5, 3), {"k": "matchline", "a": 5, "b": 3, "mode": "towers"}],
        [{"k": "countmat", "n": 7, "kind": "apple", "layout": "scatter"}, {"k": "objects", "kind": "apple", "n": 7}, {"k": "tenframe", "count": 7}],
    ],
    "ido": [
        [GR(("star", 2, "yellow"), ("apple", 5, "red"), ("ball", 3, "blue")), UH(2, 5, 3), NL(2, 5, 3)],
        [UH(5, 9, 3), NL(5, 9, 3), {"k": "numcards", "from": 3, "to": 9, "order": "shuffle"}],
    ],
    "wedo": [
        [GR(("apple", 4, "yellow"), ("star", 1, "red"), ("ball", 6, "blue")), UH(4, 1, 6), NL(4, 1, 6)],
        [UH(6, 3, 9), NL(6, 3, 9), {"k": "numcards", "from": 3, "to": 9, "order": "shuffle"}],
        [UH(9, 4, 1), NL(9, 4, 1), {"k": "numcards", "from": 1, "to": 9}],
    ],
    "youdo": [
        [UH(2, 7, 4), NL(2, 7, 4), {"k": "cube", "towers": [2, 4, 7]}],
        [UH(8, 3, 5), NL(8, 3, 5), {"k": "compare", "a": 8, "b": 5}],
        [GR(("ball", 3, "yellow"), ("apple", 2, "red"), ("star", 6, "blue")), UH(3, 2, 6), {"k": "matchline", "a": 6, "b": 3, "kind_a": "star", "kind_b": "ball", "spread": "even"}],
        [UH(1, 9, 4), NL(1, 9, 4), {"k": "cube", "towers": [1, 4, 9]}],
        [UH(0, 6, 5), NL(0, 6, 5), {"k": "numcards", "from": 0, "to": 6}],
        [UH(2, 5, 7, 8), NL(2, {"at": 5, "show": "?", "answer": "5 or 7"}, 8), {"k": "numcards", "from": 1, "to": 9}],
        [UH(3, 4, 6), NL(3, {"at": 4, "show": "?", "answer": "4 or 5"}, 6), {"k": "cube", "towers": [3, 5, 6]}],
    ],
    "exit": [[UH(5, 2, 8), NL(5, 2, 8), {"k": "cube", "towers": [2, 5, 8]}], [UH(7, 4, 9), NL(7, 4, 9), {"k": "compare", "a": 7, "b": 4}]],
})
CT = lambda *ns: {"k": "cube", "towers": list(ns)}
set_support_tools(L, {
    "warm": [
        ({"k": "counters", "n": 6, "rows": 6}, {"k": "dotcards", "n": 6, "layout": "dice", "parts": [3, 3]}),
        (CT(4, 7), {"k": "numbertrack", "from": 0, "to": 10, "marker": 4}),
        ({"k": "tenframe", "count": 9}, {"k": "numbertrack", "from": 5, "to": 10, "marker": 9}),
        ({"k": "tenframe", "count": 8}, {"k": "tenframe", "count": 8}),
    ],
    "prereq": [(CT(4, 6), NL(4, 6)), (CT(5, 3), {"k": "grid", "cols": 4, "rows": 6}), ({"k": "counters", "n": 7, "rows": 7}, {"k": "objects", "kind": "apple", "n": 7})],
    "ido": [(CT(2, 5, 3), GR(("star", 2, "yellow"), ("apple", 5, "red"), ("ball", 3, "blue"))), (CT(9, 5, 3), NL(5, 9, 3))],
    "wedo": [(CT(4, 1, 6), GR(("apple", 4, "yellow"), ("star", 1, "red"), ("ball", 6, "blue"))), (CT(3, 6, 9), NL(6, 3, 9)), (CT(1, 4, 9), NL(9, 4, 1))],
    "youdo": [(CT(2, 4, 7), NL(2, 7, 4)), (CT(8, 3, 5), NL(8, 3, 5)), (CT(3, 2, 6), GR(("ball", 3, "yellow"), ("apple", 2, "red"), ("star", 6, "blue"))),
              (CT(1, 4, 9), NL(1, 9, 4)), (CT(6, 5, 0), NL(0, 6, 5)), (CT(2, 5, 7, 8), {"k": "numbertrack", "from": 0, "to": 10, "hide": [0, 1, 9, 10]}),
              (CT(3, 4, 6), UH(3, 4, 6))],
    "exit": [(CT(2, 5, 8), NL(5, 2, 8)), (CT(7, 4, 9), NL(7, 4, 9))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stars with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'star', 'layout': 'scatter'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[4, 7], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'compare', 'a': 4, 'b': 7}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[9, 10, 11], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'numbertrack', 'from': 5, 'to': 10, 'marker': 9, 'hide': [10]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 8}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[4, 6], answer=6, correct_when='Points to or taps 6: 6', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'units': True, 'items': [{'name': '4 cubes', 'len': 4, 'color': 'red'}, {'name': '6 cubes', 'len': 6, 'color': 'blue'}]}),
        dict(mode='point', prompt='Point to the shorter tower.', at=2, correct_when='Points to the 2nd tower (3 cubes)', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'units': True, 'items': [{'name': '5 cubes', 'len': 5, 'color': 'red'}, {'name': '3 cubes', 'len': 3, 'color': 'blue'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'countmat', 'n': 7, 'kind': 'apple', 'layout': 'scatter'}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the greatest group.', at=2, correct_when='Points to B (5)', tool={'k': 'objects', 'items': [{'kind': 'star', 'n': 2, 'color': 'yellow'}, {'kind': 'apple', 'n': 5, 'color': 'red'}, {'kind': 'ball', 'n': 3, 'color': 'blue'}]}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 9, 5, 3', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'units': True, 'items': [{'name': '5 cubes', 'len': 5, 'color': 'red'}, {'name': '9 cubes', 'len': 9, 'color': 'blue'}, {'name': '3 cubes', 'len': 3, 'color': 'green'}]}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the smallest group.', at=2, correct_when='Points to B (1)', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 4, 'color': 'yellow'}, {'kind': 'star', 'n': 1, 'color': 'red'}, {'kind': 'ball', 'n': 6, 'color': 'blue'}]}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 3, 6, 9', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'units': True, 'items': [{'name': '6 cubes', 'len': 6, 'color': 'red'}, {'name': '3 cubes', 'len': 3, 'color': 'blue'}, {'name': '9 cubes', 'len': 9, 'color': 'green'}]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Luay right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 9 is the greatest, not the smallest. Smallest to greatest is 1, 4, 9.', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'units': True, 'items': [{'name': '9 cubes', 'len': 9, 'color': 'red'}, {'name': '4 cubes', 'len': 4, 'color': 'blue'}, {'name': '1 cube', 'len': 1, 'color': 'green'}]}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 2, 4, 7', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'units': True, 'items': [{'name': '2 cubes', 'len': 2, 'color': 'red'}, {'name': '7 cubes', 'len': 7, 'color': 'blue'}, {'name': '4 cubes', 'len': 4, 'color': 'green'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'units': True, 'items': [{'name': '8 cubes', 'len': 8, 'color': 'red'}, {'name': '3 cubes', 'len': 3, 'color': 'blue'}, {'name': '5 cubes', 'len': 5, 'color': 'green'}]}),
        dict(mode='point', prompt='Point to the greatest group.', at=3, correct_when='Points to C (6)', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 3, 'color': 'yellow'}, {'kind': 'apple', 'n': 2, 'color': 'red'}, {'kind': 'star', 'n': 6, 'color': 'blue'}]}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 1, 4, 9', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'units': True, 'items': [{'name': '1 cube', 'len': 1, 'color': 'red'}, {'name': '9 cubes', 'len': 9, 'color': 'blue'}, {'name': '4 cubes', 'len': 4, 'color': 'green'}]}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 6, 5, 0', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'units': True, 'items': [{'name': '0 cubes', 'len': 0, 'color': 'red'}, {'name': '6 cubes', 'len': 6, 'color': 'blue'}, {'name': '5 cubes', 'len': 5, 'color': 'green'}]}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 5 and 7', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'units': True, 'items': [{'name': '2 cubes', 'len': 2, 'color': 'red'}, {'name': '5 cubes', 'len': 5, 'color': 'blue'}, {'name': '7 cubes', 'len': 7, 'color': 'green'}, {'name': '8 cubes', 'len': 8, 'color': 'yellow'}]}),
        dict(mode='build', prompt='Use cubes to show a cube train between 3 and 6 cubes long.', correct_when='Builds it: 4 or 5 cubes', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'units': True, 'items': [{'name': '3 cubes', 'len': 3, 'color': 'red'}, {'name': '4 cubes', 'len': 4, 'color': 'blue'}, {'name': '6 cubes', 'len': 6, 'color': 'green'}]}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 2, 5, 8', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'units': True, 'items': [{'name': '5 cubes', 'len': 5, 'color': 'red'}, {'name': '2 cubes', 'len': 2, 'color': 'blue'}, {'name': '8 cubes', 'len': 8, 'color': 'green'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'units': True, 'items': [{'name': '7 cubes', 'len': 7, 'color': 'red'}, {'name': '4 cubes', 'len': 4, 'color': 'blue'}, {'name': '9 cubes', 'len': 9, 'color': 'green'}]}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402
_COLS = ["yellow", "red", "blue"]


def _grp_problem(gs, intro, stars=None, work="", partly=False):
    """a "count each group, circle the greatest group" problem: gs = [(kind, n, letter)], with its note, support card, tools and No writing way."""
    big = max(gs, key=lambda g: g[1])
    cnt = ", ".join(str(g[1]) for g in gs)
    prob = dict(prompt="Count each group. Circle the greatest group.", svg=kgroups(gs), work=work, a=f"{big[2]} ({big[1]})")
    if stars: prob["stars"] = stars
    note = dict(intro=intro, point=("★ " if stars else "") + f"Count: {cnt}. {big[1]} is the most: {big[2]}.",
                steps=["Count each group.", "Find the most.", f"Circle {big[2]}."], ell=f"Frame: “The greatest group is {big[2]}.”", tier2="Put a counter on each picture.",
                watch="Circling the group that looks biggest. Response: “Count each group.”",
                stuck="Reteach the prerequisite: compare 2 groups. Make a cube tower for each group and stand them side by side.",
                tools=[OBJ([(g[0], g[1]) for g in gs]), CU(*[g[1] for g in gs])])
    if stars: note["tell"] = "“Count every group first.”"
    return prob, note, groups(gs), [GR(*[(g[0], g[1], c) for g, c in zip(gs, _COLS)]), UH(*[g[1] for g in gs]), NL(*[g[1] for g in gs])], \
        (CT(*[g[1] for g in gs]), GR(*[(g[0], g[1], c) for g, c in zip(gs, _COLS)])), \
        dict(mode='point', prompt='Point to the greatest group.', at=1 + [g[2] for g in gs].index(big[2]), correct_when=f'Points to {big[2]} ({big[1]})',
             tool={'k': 'objects', 'items': [{'kind': g[0], 'n': g[1], 'color': c} for g, c in zip(gs, _COLS)]})


# decision 7: a partly worked We Do 1 (the I Do 1 type): A and B are counted; students count C and circle the greatest group
_p, _n, _s, _b, _t, _np = _grp_problem([("ball", 3, "A"), ("apple", 6, "B"), ("star", 4, "C")], "In this problem we finish the last step.",
                                       work='<p class="frame">A has 3. B has 6.</p>')
_p["notes"] = "Partly worked: A and B are counted (3 and 6). Students count C (4) and circle the greatest group, B."
_n.update(point="A has 3 and B has 6: done. Count C: 4. 6 is the most, so B is the greatest group.",
          steps=["Read the line: A has 3. B has 6.", "Count C: 4.", "6 is the most: students circle B."],
          say="“A and B are counted. Count C. Which group has the most?”", student="“The greatest group is B.”")
add_problem(L, "wedo", _p, _n, _s, best=_b, tools=_t, nopencil=_np, at=0)
# decision 7: 3 ★ problems of one type in a row (count each group, circle the greatest group: the I Do 1 type): 3, 2, 6 and new 4, 2, 5 and 6, 3, 1.
move(L, "youdo", 2, 0)
for _at, _gs in ((1, [("apple", 4, "A"), ("star", 2, "B"), ("ball", 5, "C")]), (2, [("ball", 6, "A"), ("apple", 3, "B"), ("star", 1, "C")])):
    _p, _n, _s, _b, _t, _np = _grp_problem(_gs, "In this problem we find the greatest group.", stars=1)
    add_problem(L, "youdo", _p, _n, _s, best=_b, tools=_t, nopencil=_np, at=_at)
_C = "Reteach the prerequisite: count to 10 with 1 touch for each object. Put a counter on each picture as you count."
_G = "Reteach the prerequisite: compare 2 numbers. Build 2 cube towers and stand them side by side: the taller one is greater."
_O = "Reteach the prerequisite: find the smallest and the greatest. Build 3 towers and line them up, shortest first."
fill_teacher(L, {
    "prereq": [("“Which comes after when we count, 4 or 6?”", _G), ("“Which tower has fewer cubes?”", _G), ("“Touch each apple once.”", None)],
    "ido": [(None, _C), (None, _O)],
    "wedo": [(None, None), ("“Count each group. Which has the fewest?”", _C), ("“Find the smallest. Find the greatest.”", _O), ("“Is 9 the smallest?”", _O)],
    "youdo": [(None, _C), (None, None), (None, None), (None, _O), (None, _G), (None, _O), (None, _O),
              (None, "Reteach the prerequisite: between. Find 2 and 8 on a track and cover the numbers outside them."),
              (None, "Reteach the prerequisite: between. Build towers of 3 and 6 and try a tower that fits between them.")],
    "exit": [("“Read it yourself. Smallest first.”", _O), ("“Read it yourself. Which is the smallest?”", _G)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Count each group. Circle the greatest group." problems
