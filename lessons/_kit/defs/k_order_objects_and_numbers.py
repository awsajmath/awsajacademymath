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
CU = lambda *ns: {"k": "cube", "towers": list(ns)}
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
        dict(prompt="Tiny says: “9, 4, 1 goes from smallest to greatest.” Circle True or False.", svg=CARDS(9, 4, 1), work=TF,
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
    gate="if a child cannot compare 2 numbers, ordering 3 is too much. Compare 2 towers with &lt;, &gt;, = first (TA pre-teach).",
    vocab=[("smallest", "the least"), ("greatest", "the most"), ("order", "smallest to greatest")],
    words=["“Which has the most? Which has the fewest?”", "“Find the smallest. Find the greatest.”", "“Where does the last one go?”",
           "“Say the order.”"],
    routine="Count it → build it with cubes → line the trains up → say the order → write it.",
    route=["Recap: compare 2 groups.", "Count each of 3 groups.", "Find the smallest and the greatest.", "Put the middle one between them.",
           "Say the order aloud.", "Numbers: build towers, then use the number track."],
    ido_watch=["<b>Copies the numbers as they are on the page:</b> “Is 9 the smallest? Build them.”", "<b>Mixes up smallest and greatest:</b> “Greatest is the longest train.”"],
    talk="Partner A builds 3 towers. Partner B points to the smallest and the greatest and says the order. Swap.",
    wedo_watch=["<b>Circles the group with the biggest pictures:</b> “Count them. How many?”", "<b>Agrees with Tiny:</b> “Is 9 the smallest?”"],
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
        N("In this problem we check Tiny.", "9 is the greatest, so it cannot come first in smallest to greatest. The order is 1, 4, 9.", ["Find the smallest: 1.", "Is 1 first? No.", "Circle False."],
          "Frame: “Tiny is not right. The smallest is 1.”", "Build the 3 towers.", "Circling True. Response: “Is 9 the smallest?”", tools=[CU(9, 4, 1)]),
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
