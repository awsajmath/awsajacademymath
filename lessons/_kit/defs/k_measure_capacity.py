"""Kindergarten · Measure capacity (support block).
Sources: WRM Y1 Spring Block 5 (Mass and volume) Step 6 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). The capacity of a container is how many full cups of water fill it to the
top: “4 cups fill the jug. The capacity of the jug is 4 cups.” Every cup must be full, and we use the same cup every
time. Scale up: 4 cups fill 1 jug, so 8 cups fill 2 jugs. No mL or L yet. Pictures are our own: a container, "=" and
a row of cups. Test formats: True / False, "circle all that apply". At most 2 number lines per problem (K). Year
build yb45 (24 Nov)."""
from defs._yb45 import (N, attach, finish_warm, guide, gd, wq, Wm, TF, choices, fr, big_boxes, finish, glass, glasses,
                        cups_fill, cupline, labeled, pics, MS)
from defs._yb01 import group, domino
from defs._k_w09 import trk
from defs._yb38 import balance

YN = choices(["Yes", "No"])
JUG = lambda jugs: {"k": "jug", "scale": False, "jugs": jugs}
CT = lambda n: {"k": "counters", "n": n}

WARM4 = [
    Wm(wq("How many apples?", group("apple", 6, s=46, per=3), "{B}"), "6", "Count the apples.", "Count", "fluency"),
    Wm(wq("Count the cubes.", balance("apple", ["cube"] * 3, "level", s=70, W=300), "{B} cubes"), "3", "The scale is level. How many cubes?",
       "Measure mass", "last week"),
    Wm(wq("What comes next?", trk([17, 18, 19, None], cell=64, h=60, fs=30)), "20", "17, 18, 19, ___", "Count to 20", "last month"),
    Wm(wq("Add.", group("ball", 8, s=40, per=5), "5 + 3 = {B}"), "8", "5 + 3 = ___", "Add within 10", "last term"),
]

L = dict(
    id="K_Measure_capacity", warm_h=30, check_h=48,
    tools=["jug", "counters", "cube"],
    grade="Kindergarten",
    title="Measure capacity",
    ican="I can count how many cups fill a container.",
    ccss="K.MD.A.1, K.MD.A.2 (readiness)",
    wrm="WRM Year 1 · Spring Block 5 · Step 6",
    prereq=[
        dict(q=wq("Is the glass full?", glass(1.0, "glass", s=0.7)) + YN, a="Yes", slide="Is the glass full?"),
        dict(q=wq("How many cups?", cupline(5, s=0.6), "{B}"), a="5", slide="Count the cups."),
        dict(q=wq("Which holds more?", glasses([0, 0], kinds=["bucket", "cup"], s=0.6, labels=None)) + choices(["bucket", "cup"]), a="the bucket",
             slide="Which holds more: the bucket or the cup?"),
    ],
    intro=dict(
        vocab=[("capacity", "how much a container holds when it is full"), ("full", "filled to the top"),
               ("unit", "the same cup we use each time")],
        svg=cups_fill("jug", 4),
        rule="Fill the cup to the top each time. Pour it in. Count the full cups. That is the capacity.",
        stem="___ cups fill the ___. The capacity is ___ cups.",
    ),
    ido=[
        dict(prompt="Count the full cups that fill the jug.", svg=cups_fill("jug", 4), wide=True, work=fr("{B} cups fill the jug."), a="4"),
        dict(prompt="Count the full cups that fill the bucket.", svg=cups_fill("bucket", 6), wide=True, work=fr("{B} cups fill the bucket."), a="6"),
    ],
    wedo=[
        dict(prompt="Count the full cups that fill the bottle.", svg=cups_fill("bottle", 3), wide=True, work=fr("The capacity is {B} cups."), a="3"),
        dict(prompt="Tiny says: “The capacity of the jug is 3 cups.” Look at the cups. Circle True or False.",
             svg=cups_fill("jug", 3, full=False), wide=True, work=TF, a="False. The cups are not full."),
        dict(prompt="4 cups fill 1 jug. How many cups fill 2 jugs?", svg=cups_fill("jug", 4, s=0.7), wide=True, work=fr("{B} cups"),
             a="8 (4 and 4 more)"),
        dict(prompt="Which has the greater capacity? Circle it.", svg=labeled([cups_fill("jug", 4, s=0.6), cups_fill("bottle", 2, s=0.6)], gap=40),
             wide=True, work=choices(["A", "B"]), a="A (4 cups is more than 2 cups)"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the full cups.", svg=cups_fill("pot", 5, s=0.7), wide=True, work=fr("The capacity is {B} cups."), a="5"),
        dict(stars=1, prompt="Count the full cups.", svg=cups_fill("tall", 2, s=0.8), wide=True, work=fr("The capacity is {B} cups."), a="2"),
        dict(stars=1, prompt="Count the full cups.", svg=cups_fill("bucket", 7, s=0.7), wide=True, work=fr("The capacity is {B} cups."), a="7"),
        dict(stars=2, prompt="Tiny says: “The capacity of the bottle is 6 cups.” Look at the cups. Circle True or False.",
             svg=cups_fill("bottle", 6, full=False, s=0.7), wide=True, work=TF, a="False. The cups are not full."),
        dict(stars=2, prompt="4 cups fill 1 jug. How many cups fill 2 jugs?", svg=cups_fill("jug", 4, s=0.7), wide=True, work=fr("{B} cups"), a="8"),
        dict(stars=2, prompt="Which has the greater capacity? Circle it.", svg=labeled([cups_fill("tank", 9, s=0.55), cups_fill("jug", 4, s=0.55)], gap=40),
             wide=True, work=choices(["A", "B"]), a="A (9 cups)"),
        dict(stars=3, prompt="Circle all the rows of full cups.",
             svg=labeled([cupline(3, True, s=0.7), cupline(3, False, s=0.7), cupline(3, True, s=0.7)], gap=50), wide=True,
             work=choices(["A", "B", "C"]), a="A and C"),
        MS(stars=3, prompt="5 cups fill a jug. 3 jugs fill a bucket. How many cups fill the bucket?", work=fr("{B} cups"),
           a="15 (5, 10, 15)"),
    ],
    exit=[
        dict(wide=True, prompt="4 cups fill 1 jug. How many cups fill 2 jugs?", svg=cups_fill("jug", 4, s=0.6), work=fr("{B} cups"), a="8"),
        dict(wide=True, prompt="Tiny says: “The capacity of the jug is 3 cups.” The cups are not full. Is Tiny right?",
             svg=cups_fill("jug", 3, full=False, s=0.6), work=YN, a="No. Each cup must be full."),
    ],
)
L["student_intro"] = "In this lesson we will count how many cups fill a container."
finish_warm(L, WARM4, "Give cups or counters for box 1, a balance scale and cubes for box 2, a number track for box 3 and counters for box 4.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 5 · Step 6 · Measure capacity"
L["guide_url"] = ""
L["guide"] = guide(
    one="The capacity of a container is how many full cups fill it to the top: “4 cups fill the jug. The capacity of the jug is 4 cups.”",
    dnm="every cup must be full, and we use the same cup every time. A cup that is not full does not count as 1 cup.",
    model="Pour real cups of water (or sand or rice) into a jug and count them; the same cup each time.",
    avoid="mL, L and measuring jugs with numbers: cups only.",
    strands=["count (fluency)", "measure mass (last week)", "count to 20 (last month)", "add within 10 (last term)"],
    checks=["The full glass is A.", "5 cups.", "The bucket holds more."],
    gate="if full and empty are not secure, stop: pour into a container and ask “Is it full? Is it full to the top?” first.",
    vocab=[("capacity", "how much a container holds when it is full"), ("full", "filled to the top"), ("unit", "the same cup we use each time")],
    words=["“How many cups fill it?”", "“Is the cup full? Fill it to the top.”", "“3 for 1 jug, and 3 more for the next: count them all.”"],
    routine="Fill the cup to the top → pour it in → count 1 → repeat until the container is full → say the stem.",
    route=["Jug: pour 4 full cups: 4 cups fill the jug.", "Bucket: 6 full cups: the capacity is 6 cups."],
    ido_watch=["<b>Counts cups that are not full:</b> “Is the cup full? Fill it to the top.”",
               "<b>Loses count:</b> “Put a cube in a pot for each cup you pour.”"],
    talk="A pours, B counts. B says the stem: “___ cups fill the jug.” Swap.",
    wedo_watch=["<b>Agrees with Tiny (cups not full):</b> “Look at each cup. Is it full to the top?”",
                "<b>Says 4 for 2 jugs:</b> “4 for 1 jug and 4 more for the next. Count them all.”"],
    stuck="Use real cups and a jug. Pour one cup at a time and put a cube aside for each cup.",
    indep="Check every student's first ★ problem within 2 minutes. Cups, a jug and water or rice on a tray. Read each problem aloud.",
    skip="Protect: count full cups and say the stem. Leave the ★★★ problems until counting full cups is secure.",
    exits=["4 cups for 1 jug, 8 for 2 jugs: scales up.", "Cups not full: Tiny is not right (every cup must be full)."],
    show="Pour 3 cups that are not full into a jug. “Is the capacity 3 cups? How do you know?” (No: the cups are not full.)",
    stems="“___ cups fill the ___.” “The capacity of the ___ is ___ cups.”",
    support="Plastic cups (all the same), a jug, a bucket, a bottle, water or rice, a tray, cubes to tally.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: capacity, full and unit.",
                      point="Capacity is how much a container holds. We measure it with the same full cup each time, so every cup counts the same.",
                      ell="Act it out: “fill” (pour), “full” (hand flat at the top). Students say “full to the top”.",
                      student="“4 cups fill the jug. The capacity of the jug is 4 cups.” Choral, partner, on your own.",
                      tier2="Pour real cups into a jug; drop a cube in a pot for each cup and count the cubes.",
                      watch="Students who count cups that are not full. Response: “Is it full to the top?”")

attach(L, {
    "prereq": [
        N("In this problem we look for a full glass.", "Full means water to the top: yes.", ["Look at the top of the glass.", "Circle Yes."],
          "Frame: “The glass is full.”", "Show a real full and half full glass.", "Circling No. Response: “Is the water at the top?”", tools=[JUG([1.0, 0.35])]),
        N("In this problem we count cups.", "Touch each cup once: 5.", ["Touch and count.", "Write 5."], "Frame: “There are 5 cups.”",
          "Cross off each cup.", "Counting a cup twice. Response: “Touch, count, cross off.”", tools=[CT(5)]),
        N("In this problem we find which holds more.", "A bucket holds more than a cup.", ["Look at both.", "Circle the bucket."],
          "Frame: “The bucket holds more.”", "Pour a cup into a bucket.", "Circling the cup. Response: “Which is bigger inside?”",
          stuck="Gate: if full is not secure, pour and ask “Is it full to the top?” first.", tools=[JUG([0.9, 0.3])]),
    ],
    "ido": [
        N("In this problem 4 full cups fill the jug.", "Each full cup is 1 unit. 4 full cups fill the jug, so the capacity is 4 cups.",
          ["Check each cup is full.", "Count: 1, 2, 3, 4.", "Say the stem."], "Frame: “4 cups fill the jug.”", "Pour real cups.",
          "Counting the jug too. Response: “Count only the cups.”", say="“How many cups fill it?”", tools=[CT(4)]),
        N("In this problem 6 full cups fill the bucket.", "6 full cups: the capacity is 6 cups.", ["Count the cups.", "Write 6."],
          "Frame: “6 cups fill the bucket.”", "Cross off each cup.", "Writing 5. Response: “Count the second row too.”", tools=[CT(6)]),
    ],
    "wedo": [
        N("In this problem 3 cups fill the bottle.", "3 full cups: capacity 3 cups.", ["Count the full cups.", "Write 3."], "Partner says the stem.",
          "Point and count.", "Writing 4. Response: “Touch each cup.”", tools=[CT(3)]),
        N("In this problem we check Tiny.", "The cups are not full, so they do not count as 3 full cups. Tiny is not right.",
          ["Look at each cup.", "Full? No.", "Circle False."], "Frame: “False. The cups are not full.”", "Pour 3 half cups into a real jug.",
          "Circling True. Response: “Is each cup full to the top?”", tools=[JUG([1.0, 0.5])]),
        N("In this problem we fill 2 jugs.", "4 cups for 1 jug and 4 more for the next: 8 cups.", ["4 for the first jug.", "Count on 4 more: 5, 6, 7, 8."],
          "Frame: “8 cups fill 2 jugs.”", "Use 8 counters in 2 groups of 4.", "Saying 4. Response: “There are 2 jugs. Count them all.”", tools=[CT(8)]),
        N("In this problem we compare capacity.", "The jug holds 4 cups, the bottle 2 cups: the jug has the greater capacity.",
          ["Count the cups for each.", "Circle the one with more cups."], "Frame: “The jug holds more. 4 is more than 2.”",
          "Build cube towers of 4 and 2.", "Circling B. Response: “Which needs more cups?”", tools=[JUG([0.9, 0.45])]),
    ],
    "youdo": [
        N("In this problem 5 cups fill the pot.", "★ 5 full cups: capacity 5 cups.", ["Count the cups.", "Write 5."], "Frame: “The capacity is 5 cups.”",
          "Cross off each cup.", "Writing 4. Response: “Count again slowly.”", tell="“Count only full cups.”", tools=[CT(5)]),
        N("In this problem 2 cups fill the tall glass.", "★ 2 full cups: capacity 2 cups.", ["Count the cups.", "Write 2."],
          "Frame: “The capacity is 2 cups.”", "Point and count.", "Writing 1. Response: “Touch each cup.”", tell="“Touch each cup.”", tools=[CT(2)]),
        N("In this problem 7 cups fill the bucket.", "★ 7 full cups: capacity 7 cups.", ["Count the top row: 5.", "Count on: 6, 7."],
          "Frame: “The capacity is 7 cups.”", "Cross off each cup.", "Writing 5. Response: “Count the second row too.”", tell="“Count both rows.”", tools=[CT(7)]),
        N("In this problem we check Tiny.", "★★ The cups are not full: Tiny is not right.", ["Is each cup full?", "Circle False."],
          "Frame: “False. The cups are not full.”", "Show half cups with real water.", "Circling True. Response: “Look at the top of each cup.”",
          tell="“Every cup must be full.”", tools=[JUG([1.0, 0.55])]),
        N("In this problem we fill 2 jugs.", "★★ 4 and 4 more: 8 cups.", ["4 for 1 jug.", "4 more for the next.", "Count all: 8."],
          "Frame: “8 cups fill 2 jugs.”", "8 counters in 2 groups.", "Writing 4. Response: “2 jugs. Count them all.”", tell="“Count the cups for each jug.”", tools=[CT(8)]),
        N("In this problem we compare capacity.", "★★ The tank holds 9 cups, the jug 4 cups: A.", ["Count the cups for each.", "Circle the one with more."],
          "Frame: “A holds more. 9 is more than 4.”", "Cube towers of 9 and 4.", "Circling B. Response: “Which needs more cups?”",
          tell="“More cups means more capacity.”", tools=[JUG([0.9, 0.4])]),
        N("In this problem we find full cups.", "★★★ A and C are full to the top. B is not full.", ["Look at each row.", "Full to the top?", "Circle all the full rows."],
          "Frame: “Row A is full.”", "Cover the other rows.", "Circling B. Response: “Is the water at the top?”", tell="“Circle all that apply.”",
          reveals="Knows every unit must be full. Skip if overloaded.", tools=[JUG([1.0, 0.55])]),
        N("In this problem we fill a bucket with jugs.", "★★★ 1 jug is 5 cups. 3 jugs: 5, 10, 15 cups.", ["Draw 3 jugs.", "Write 5 cups in each.", "Count in 5s: 15."],
          "Frame: “15 cups fill the bucket.”", "15 counters in 3 groups of 5.", "Writing 8 (5 + 3). Response: “Each jug is 5 cups. Count them all.”",
          tell="“Draw it first.”", reveals="Scales up. Skip if overloaded.", tools=[CT(15)]),
    ],
    "exit": [
        N("In this problem we fill 2 jugs.", "4 and 4 more: 8.", ["Count 4 and 4 more."], "Read it aloud.", "Read aloud; allow counters.",
          "Writing 4. Note it.", reveals="Scales the unit count up."),
        N("In this problem we check Tiny.", "The cups are not full: Tiny is not right.", ["Look at the cups.", "Circle No."], "Read it aloud.",
          "Read aloud.", "Circling Yes. Note it; reteach full cups.", reveals="Knows every unit must be full."),
    ],
})
big_boxes(L)
finish(L)
