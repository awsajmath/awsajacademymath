"""Kindergarten · Understand 10.
Sources: WRM Y1 Spring Block 1 (Place value within 20) Step 2 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). A full ten frame is 10; 10 ones make 1 ten; 10 can be made in different ways
(4 and 6, 5 and 5, 3 and 7, three dice). No teen numbers yet. Pictures are our own: ten frames, scattered counters,
a ten rod, dice. Year build yb38 (24 Nov)."""
from defs._yb38 import (N, attach, finish_warm, guide, gd, vis, big, fr, choices, TF, wq, Wm, calc, nc, labeled,
                        tf1, scatter, dice, domino, group, rod_cubes, svg, RED, YEL, BLU, GRN)
from defs._cc_b1 import row as xrow
from defs._yb18 import wshapes


def rod10(s=40):
    """one ten rod lying down (10 cubes joined)."""
    b = "".join(f'<rect x="{4+i*s}" y="4" width="{s}" height="{s}" fill="#f2c300" stroke="#222" stroke-width="2" data-cell="0"/>' for i in range(10))
    return nc(svg._svg(8 + 10 * s, s + 8, b))


def dice3(a, b, c):
    return nc(svg.side_by_side(dice(a, s=34), dice(b, s=34), dice(c, s=34), gap=26))


YN = choices(["yes", "no"])

WARM4 = [
    Wm(wq("Add.", domino(4, 1), "4 + 1 = {B}"), "5", "4 + 1 = ___", "Add within 5", "fluency"),
    Wm(wq("Circle the greater number.", None, None) + choices(["6", "9"]), "9", "Circle the greater number: 6 or 9.", "Compare", "last term"),
    Wm(wq("Count. Cross out 2. How many are left?", xrow("apple", 6, take=2, s=56), "6 − 2 = {B}"), "4",
       "6 apples. Cross out 2. 6 − 2 = ___", "Subtract", "last term"),
    Wm(wq("Circle the rectangle.", wshapes("circle", "rect", "tri")), "the rectangle (in the middle)", "Circle the rectangle.", "Shape", "last term"),
]

L = dict(
    id="K_Understand_10", warm_h=30, check_h=48,
    tools=["tenframe", "counters", "dice", "bundles"],
    grade="Kindergarten",
    title="Understand 10",
    ican="I can show 10 on a ten frame. I can say 10 ones make 1 ten.",
    ccss="K.NBT.A.1",
    wrm="WRM Year 1 · Spring Block 1 · Step 2",
    prereq=[
        dict(q=wq("Count the dots.", dice(5, s=40), "{B}"), a="5", slide="How many dots? Say it without counting."),
        dict(q=wq("Count the counters.", nc(tf1(8, cell=40)), "{B}"), a="8", slide="Count the counters. Touch each one."),
        dict(q=wq("Count the stars.", group("star", 9, s=40, per=5), "{B}"), a="9", slide="Count the stars. Touch each one."),
    ],
    intro=dict(
        vocab=[("ten frame", "a frame with 10 spaces"), ("full", "no empty spaces"), ("ten", "10 ones together")],
        svg=nc(svg.side_by_side(tf1(10, cell=50), rod10(s=30), gap=50)),
        rule="A full ten frame is 10. 10 ones make 1 ten.",
        stem="The ten frame is full, so I have made 10. There are 10 ones in 1 ten.",
    ),
    ido=[
        dict(prompt="Is the ten frame full? Circle yes or no.", svg=tf1(10, cell=64), work=YN + fr("There are {B}."), a="yes. There are 10.",
             notes="Every space has a counter. The ten frame is full, so there are 10."),
        dict(prompt="Count the counters.", svg=tf1(4, cell=64, col2=YEL, n2=6), work=fr("4 and 6 make {B}."), a="10",
             notes="4 red and 6 yellow fill the frame. Full: 10."),
        dict(prompt="Count the counters. Touch each one.", svg=scatter(10, seed=2), work=big("{B}"), a="10",
             notes="No frame, so we must count. Touch and move each one: 10."),
    ],
    wedo=[
        dict(prompt="Is the ten frame full? Circle yes or no.", svg=tf1(9, cell=64), work=YN + fr("{B} more makes 10."), a="no. 1 more makes 10.",
             notes="1 space is empty. 9 and 1 more make 10."),
        dict(prompt="Count the counters.", svg=tf1(5, cell=64, col2=YEL, n2=5), work=fr("5 and 5 make {B}."), a="10",
             notes="5 on top, 5 below. Full ten frame: 10."),
        dict(prompt="Amna says: “A full ten frame is 10 tens.” Circle True or False.", svg=tf1(10, cell=56),
             work=TF + fr("There are {B} ones in 1 ten."), a="False. There are 10 ones in 1 ten.",
             notes="Each counter is 1 one. 10 ones fill the frame: that is 1 ten, not 10 tens."),
        dict(prompt="Draw counters to fill the ten frame.", svg=tf1(6, cell=64, empty_write=True), work=fr("6 and {B} make 10."), a="4",
             notes="4 spaces are empty. Draw 4. 6 and 4 make 10."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the apples.", svg=group("apple", 10, s=58, per=5), work=big("{B}"), a="10"),
        dict(stars=1, prompt="Is the ten frame full? Circle yes or no.", svg=tf1(8, cell=60), work=YN, a="no (8)"),
        dict(stars=1, prompt="Circle the ten frame that shows 10.", svg=labeled([tf1(10, cell=40), tf1(7, cell=40)], gap=50),
             work=choices(["A", "B"]), a="A"),
        dict(stars=2, prompt="Count the counters.", svg=tf1(3, cell=60, col2=YEL, n2=7), work=fr("3 and 7 make {B}."), a="10"),
        dict(stars=2, prompt="Draw counters to fill the ten frame.", svg=tf1(7, cell=60, empty_write=True), work=fr("7 and {B} make 10."), a="3"),
        dict(stars=2, prompt="Count the cubes in the ten.", svg=rod10(s=46), work=fr("There are {B} ones in 1 ten."), a="10"),
        dict(stars=3, prompt="Circle all the sets that show 10.",
             svg=labeled([tf1(10, cell=36), scatter(10, r=16, w=200, h=120, seed=27), tf1(9, cell=36)], gap=12),
             work=choices(["A", "B", "C"]), a="A and B"),
        dict(stars=3, prompt="Tariq rolls 3 dice. Tariq says: “I made 10.” Circle True or False.", svg=dice3(5, 3, 2),
             work=TF + fr("The total is {B}."), a="True. 5, 3 and 2 make 10."),
    ],
    exit=[
        dict(wide=True, prompt="Does the ten frame show 10? Circle yes or no.", svg=tf1(2, cell=60, col2=YEL, n2=8), work=YN, a="yes. 2 and 8 fill it."),
        dict(wide=True, prompt="Draw counters to fill the ten frame.", svg=tf1(1, cell=60, empty_write=True), work=fr("1 and {B} make 10."), a="9"),
    ],
)
L["student_intro"] = "In this lesson we will make 10. A full ten frame is 10. 10 ones make 1 ten."
finish_warm(L, WARM4, "Give counters for box 1, a number track for box 2, real apples to cross out for box 3 and shape blocks for box 4.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 1 · Step 2 · Understand 10"
L["guide_url"] = "https://drive.google.com/file/d/1geNKBAOwmUDb8P7y7vyM2K9tirhsN7Ug/view"
L["guide"] = guide(
    one="10 ones grouped together make 1 ten, and a full ten frame shows 10: “The ten frame is full, so I have made 10.”",
    dnm="10 is 10 however it is arranged (4 and 6, 5 and 5, scattered). A full ten frame is 10 ones, which is 1 ten, not “10 tens”.",
    model="A ten frame filled cube by cube, next to the same 10 counters scattered on the table (see it vs count it).",
    avoid="Teen numbers, tens and ones columns, “1 ten and some ones” (next steps).",
    strands=["add within 5 (fluency)", "compare (last term)", "subtract (last term)", "shape (last term)"],
    checks=["Subitize 5 on a die.", "Count 8 counters on a ten frame.", "Count 9 stars, touching each once."],
    gate="if counting to 10 is not reliable, run the pre-teach: 1 cube in each space, count to 10, “The ten frame is full, so I have made 10.”",
    vocab=[("ten frame", "a frame with 10 spaces"), ("full", "no empty spaces"), ("ten", "10 ones together")],
    words=["“Is the ten frame full? So how many have we made?”", "“How many ones are there? How many full tens?”",
           "“These are loose, so I have to count them.”"],
    routine="See it, touch it, say it, write it.",
    route=["Fill a ten frame cube by cube.", "Say “The ten frame is full, so I have made 10.”", "Name the unit: “10 ones in 1 ten.”",
           "Count 10 scattered counters: we must count.", "Make 10 in different ways (4 and 6, 5 and 5)."],
    ido_watch=["<b>Counts a nearly full frame as 10:</b> “Is every space full? How many more?”",
               "<b>Skips a scattered counter:</b> “Touch it and move it as you count.”"],
    talk="Partner A fills a ten frame. Partner B checks every space and says the stem. Swap.",
    wedo_watch=["<b>Agrees with Amna (10 tens):</b> “Each counter is 1 one. 10 ones make 1 ten.”",
                "<b>Draws too many:</b> “Draw 1 in each empty space only.”"],
    stuck="Give a real ten frame and cubes: fill it together, then go back to the picture.",
    indep="Check every student's first ★ problem within 2 minutes. Ten frames and cubes on the tables. Read each question aloud.",
    skip="Protect: a full ten frame is 10, 10 ones make 1 ten. Leave the dice problem until the frame idea is secure.",
    exits=["Yes, full (2 and 8): knows a full frame is 10.", "1 and 9 make 10: fills the frame."],
    show="Show a full ten frame and 10 scattered counters. “Which can you just see is 10? How do you know the other is 10?”",
    stems="“The ten frame is full, so I have made 10.” “There are 10 ones in 1 ten.” “___ and ___ make 10.”",
    support="Ten frames, two-color counters, cubes, a ten rod, dice.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: ten frame, full, ten.",
                      point="A full ten frame shows 10 at a glance. 10 single ones grouped together make 1 ten.",
                      ell="Point to each empty space: “empty”. Fill it: “full”. Students echo with a gesture (hands wide = full).",
                      student="“The ten frame is full, so I have made 10.” Rehearse: choral, partner, on your own.",
                      tier2="Students put 1 cube in each space, then snap the 10 cubes into one ten rod.",
                      watch="Students who call the full frame “10 tens”. Response: “10 ones make 1 ten.”")

TF_ = lambda n, n2=0: {"k": "tenframe", "count": n + n2, "frames": 1}
CT = lambda n: {"k": "counters", "n": n}
attach(L, {
    "prereq": [
        N("In this problem we see 5 dots.", "We can see 5 without counting: the dice pattern.", ["Look at the dots.", "Say the number.", "Write 5."],
          "Frame: “I see 5.”", "Count with a finger if needed.", "Counting from 1 every time. Response: “Look at the pattern: 5.”",
          tools=[{"k": "dice", "n": 1, "value": 5}]),
        N("In this problem we count 8 counters.", "Counting in the frame row by row keeps track: 5 and 3.", ["Count the top row: 5.", "Count on: 6, 7, 8.", "Write 8."],
          "Frame: “There are 8.”", "Touch each counter.", "Writing 10 (frame looks full). Response: “Are any spaces empty?”", tools=[TF_(8)]),
        N("In this problem we count 9 stars.", "Touch each star once; the last number we say is how many.", ["Touch and count.", "Say 9.", "Write 9."],
          "Frame: “There are 9 stars.”", "Cross off each star as you count.", "Counting one star twice. Response: “Touch each one once.”",
          tools=[{"k": "objects", "kind": "star", "n": 9}]),
    ],
    "ido": [
        N("In this problem we look at a full ten frame.", "No empty spaces means full; a full frame is always 10.",
          ["Check every space.", "Say “It is full.”", "Circle yes. Write 10."], "Frame: “The ten frame is full, so I have made 10.”",
          "Fill a real frame cube by cube.", "Counting again from 1. Response: “It is full: we know it is 10.”",
          say="“Is the ten frame full? So how many have we made?”", tools=[TF_(10)]),
        N("In this problem 4 red and 6 yellow fill the frame.", "Two colors, still 10: the frame is full.",
          ["Count red: 4.", "Count yellow: 6.", "The frame is full: 10."], "Frame: “4 and 6 make 10.”",
          "Use 2 colors of cubes.", "Writing 6 (only yellow). Response: “Count all the counters.”", tools=[TF_(4, 6), CT(10)]),
        N("In this problem the counters are not in a frame.", "Scattered, we cannot just see 10: we count and move each one.",
          ["Touch one, move it, say 1.", "Keep going.", "Write 10."], "Frame: “I counted 10.”",
          "Move each counter into a ten frame.", "Missing one or counting one twice. Response: “Move it as you count.”",
          student="“These are loose, so I have to count them.”", tools=[CT(10), TF_(10)]),
    ],
    "wedo": [
        N("In this problem 1 space is empty.", "9 is not full; 1 more makes 10.", ["Find the empty space.", "Circle no.", "1 more makes 10."],
          "Frame: “It is not full. 1 more makes 10.”", "Put 1 cube in the gap.", "Saying 10. Response: “Is every space full?”", tools=[TF_(9)]),
        N("In this problem 5 and 5 fill the frame.", "5 and 5 is another way to make 10.", ["Top row: 5.", "Bottom row: 5.", "Full: 10."],
          "Partner says the stem.", "Show 5 fingers and 5 fingers.", "Writing 5. Response: “Count both rows.”", tools=[TF_(5, 5)]),
        N("In this problem we check Amna's idea.", "Each counter is 1 one; 10 ones are 1 ten, not 10 tens.",
          ["Each counter is 1 one.", "10 ones fill it.", "Circle False. Write 10."], "Frame: “False. There are 10 ones in 1 ten.”",
          "Snap 10 cubes into 1 rod.", "Circling True. Response: “Is each counter a ten or a one?”", tools=[TF_(10), {"k": "bundles", "tens": 1, "ones": 0}]),
        N("In this problem we fill the frame.", "6 and the empty spaces make 10.", ["Count the empty spaces: 4.", "Draw 4.", "Write 4."],
          "Frame: “6 and 4 make 10.”", "Put cubes in the spaces first.", "Drawing extra outside the frame. Response: “1 in each space.”", tools=[TF_(6)]),
    ],
    "youdo": [
        N("In this problem we count 10 apples.", "2 rows of 5 make 10.", ["Count the top row: 5.", "Count on: 6 to 10.", "Write 10."],
          "Frame: “There are 10 apples.”", "Touch each apple.", "Writing 5. Response: “Count both rows.”",
          tell="“Count both rows.”", tools=[{"k": "objects", "kind": "apple", "n": 10}]),
        N("In this problem the frame has 8.", "2 spaces are empty, so it is not full.", ["Look for empty spaces.", "Circle no."],
          "Frame: “It is not full.”", "Put a finger on each empty space.", "Circling yes. Response: “Are any spaces empty?”",
          tell="“Look for empty spaces.”", tools=[TF_(8)]),
        N("In this problem we find the full frame.", "Only the full frame shows 10.", ["Look at A and B.", "Find the full one.", "Circle A."],
          "Frame: “A is full.”", "Cover B with a hand.", "Circling B. Response: “Is B full?”", tell="“Full means no empty spaces.”", tools=[TF_(10)]),
        N("In this problem 3 red and 7 yellow fill the frame.", "3 and 7 is a way to make 10.", ["Count red: 3.", "Count yellow: 7.", "Full: 10."],
          "Frame: “3 and 7 make 10.”", "Use 2 colors of cubes.", "Writing 7. Response: “Count them all.”",
          tell="“Count all the counters.”", tools=[TF_(3, 7)]),
        N("In this problem we fill the frame.", "7 and 3 make 10.", ["Count the empty spaces: 3.", "Draw 3.", "Write 3."],
          "Frame: “7 and 3 make 10.”", "Put cubes in first.", "Writing 10. Response: “How many did you draw?”",
          tell="“Draw 1 in each empty space.”", tools=[TF_(7)]),
        N("In this problem we count the ones in a ten.", "The ten rod is 10 ones joined: 1 ten.", ["Count the cubes.", "Write 10."],
          "Frame: “There are 10 ones in 1 ten.”", "Build the rod with 10 cubes.", "Writing 1. Response: “How many cubes?”",
          tell="“Count each cube in the ten.”", tools=[{"k": "bundles", "tens": 1, "ones": 0}]),
        N("In this problem we find all the sets of 10.", "A is full: 10. B is loose: count it, 10. C is 9.",
          ["Check A: full.", "Count B: 10.", "Check C: 1 empty.", "Circle A and B."], "Frame: “A and B show 10.”",
          "Move B's counters into a frame.", "Circling only A. Response: “Count B too.”",
          tell="“There can be more than 1 answer.”", reveals="10 in any arrangement. Skip if overloaded.", tools=[CT(10)]),
        N("In this problem Tariq rolls 3 dice.", "5, 3 and 2 make 10, so Tariq is right.", ["Count 5.", "Count on 3: 8.", "Count on 2: 10.", "Circle True."],
          "Frame: “5, 3 and 2 make 10.”", "Put counters on a ten frame for each dice.", "Counting dice (3). Response: “Count the dots.”",
          tell="“Count all the dots.”", reveals="Makes 10 from 3 parts. Skip if overloaded.", tools=[TF_(10), {"k": "dotcards", "n": 10, "layout": "scatter"}]),
    ],
    "exit": [
        N("In this problem we check a ten frame.", "2 red and 8 yellow: no empty spaces, so the frame is full and shows 10.", ["Check every space.", "Circle yes."], "Read the question aloud.",
          "Read aloud; no prompting.", "Circling no (2 colors). Note it.", reveals="Full frame = 10, in any colors.", tools=[TF_(2, 8)]),
        N("In this problem we fill the frame.", "1 counter and 9 empty spaces: 1 and 9 make 10.", ["Count the empty spaces: 9.", "Draw 9.", "Write 9."], "Read the question aloud.",
          "Read aloud.", "Writing 10. Note it.", reveals="Makes 10 from 1 and 9.", tools=[TF_(1)]),
    ],
})

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw1)
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)

ROD = {"k": "bundles", "tens": 1, "ones": 0}


def FILLC(a):
    return [f"Put {a} cubes on a ten frame, 1 in each space.", f"Fill the empty spaces with cubes of a new color: {10 - a}.", "The frame is full: 10."]


def FILLV(a):
    return [f"Draw a ten frame with {a} dots.", f"Draw a dot in each empty space: {10 - a}.", f"Say: “{a} and {10 - a} make 10.”"]


add_support(L, {
    "prereq": [
        S(["Put 5 counters in the dice pattern.", "Cover it, then show it: “5”."], ["Draw the dice 5 pattern.", "Say 5 without counting."], "“4 corners and 1 in the middle: 5.”", [{"k": "dice", "n": 1, "value": 5}, {"k": "dotcards", "n": 5}]),
        S(["Put 8 counters on a ten frame.", "Top row 5, then 6, 7, 8."], ["Draw 8 dots on a ten frame.", "Cross the 2 empty spaces."], "“2 spaces are empty, so it is 8, not 10.”", [TF_(8)]),
        S(["Put a counter on each star.", "Move each one as you count: 9."], ["Draw 9 stars.", "Check off each one."], "“Touch each once. The last number is 9.”", [{"k": "objects", "kind": "star", "n": 9}]),
    ],
    "ido": [
        S(["Put 1 cube in each space of a ten frame.", "No empty spaces: full.", "Snap the 10 cubes into 1 rod."], ["Draw a ten frame.", "Draw a dot in every space. Write 10."], "“The ten frame is full, so I have made 10.”", [TF_(10), ROD]),
        S(FILLC(4), FILLV(4), "“Two colors, still full: 4 and 6 make 10.”", [TF_(4, 6), {"k": "partwhole", "whole": 10, "parts": [4, 6]}]),
        S(["Spill 10 counters on the table.", "Move each one into a ten frame as you count.", "The frame is full: 10."], ["Draw the loose dots.", "Check off each dot as you count: 10."], "“Loose counters must be counted. In the frame we can see 10.”", [CT(10), TF_(10)]),
    ],
    "wedo": [
        S(["Put 9 cubes on a ten frame.", "Find the empty space. Add 1 cube: 10."], ["Draw 9 dots on a ten frame.", "Draw 1 more dot in the gap."], "“9 is not full. 1 more makes 10.”", [TF_(9)]),
        S(["Show 5 fingers and 5 fingers.", "Put 5 red and 5 yellow on a ten frame."], ["Draw 5 dots on top and 5 below.", "The frame is full: 10."], "“5 and 5 make 10.”", [TF_(5, 5), {"k": "fingers", "n": 10}]),
        S(["Put 10 cubes on a ten frame: each cube is 1 one.", "Snap them into 1 rod: 1 ten."], ["Draw 10 dots in a frame.", "Draw a ring around all 10: 1 ten."], "“10 ones make 1 ten, not 10 tens.”", [TF_(10), ROD]),
        S(FILLC(6), FILLV(6), "“6 and 4 make 10.”", [TF_(6)]),
    ],
    "youdo": [
        S(["Put 10 apples (or counters) in 2 rows of 5.", "Count the top row: 5. Count on: 6 to 10."], ["Draw 2 rows of 5 dots.", "Count both rows: 10."], "“5 and 5 more is 10.”", [{"k": "objects", "kind": "apple", "n": 10}]),
        S(["Put 8 cubes on a ten frame.", "Put a finger on each empty space: 2."], ["Draw the frame with 8 dots.", "Cross the 2 empty spaces."], "“Empty spaces mean not full.”", [TF_(8)]),
        S(["Build a full frame and a frame of 7.", "Find the frame with no empty spaces."], ["Draw both frames.", "Ring the full one."], "“Only a full frame shows 10.”", [TF_(10), TF_(7)]),
        S(FILLC(3), FILLV(3), "“3 and 7 make 10.”", [TF_(3, 7), {"k": "partwhole", "whole": 10, "parts": [3, 7]}]),
        S(FILLC(7), FILLV(7), "“7 and 3 make 10.”", [TF_(7)]),
        S(["Snap 10 cubes into a rod.", "Count each cube: 10."], ["Draw a rod of 10 squares.", "Number the squares 1 to 10."], "“1 ten is 10 ones joined.”", [ROD, TF_(10)]),
        S(["Build A (full frame), B (10 loose) and C (9 in a frame).", "Move B's counters into a frame: full."], ["Draw each set.", "Count B. Cross the empty space in C."], "“A and B both show 10. C is 9.”", [CT(10), TF_(9)]),
        S(["Roll or set 3 dice: 5, 3, 2.", "Put that many counters on a ten frame for each dice."], ["Draw 5 dots, 3 dots and 2 dots on a ten frame.", "The frame is full: 10."], "“5, 3 and 2 make 10.”", [TF_(10), {"k": "dotcards", "n": 10, "layout": "scatter"}]),
    ],
    "exit": [
        S(FILLC(2), FILLV(2), "“2 and 8 fill the frame: 10.”", [TF_(2, 8)]),
        S(FILLC(1), FILLV(1), "“1 and 9 make 10.”", [TF_(1)]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we add 4 and 1.", ["Count the dots on one side: 4.", "Count on 1: 5.", "Write 5."], "Add means put together: 4 and 1 make 5.",
       "Frame: “4 and 1 make 5.”", "Show 4 fingers and 1 more.", "Writing 41. Response: “Put them together and count.”", [{"k": "dotcards", "n": 5, "layout": "domino", "parts": [4, 1]}],
       S(["Put 4 red and 1 yellow counter in a line.", "Count all: 5."], ["Draw 4 dots and 1 dot.", "Count on from 4: 5."], "“1 more than 4 is 5.”", [{"k": "fingers", "n": 5}])),
    WG("In this box we find the greater number.", ["Build 6 cubes and 9 cubes.", "Which tower is taller?", "Circle 9."], "9 is greater than 6: 9 cubes make a taller tower.",
       "Frame: “9 is greater than 6.”", "Build the two cube towers.", "Circling 6. Response: “Which has more?”", [{"k": "compare", "a": 6, "b": 9}],
       S(["Build towers of 6 and 9 cubes.", "Stand them side by side."], ["Draw 6 dots and 9 dots in rows.", "Match them. 9 has more."], "“9 is greater than 6.”", [{"k": "compare", "a": 6, "b": 9}])),
    WG("In this box we take away 2.", ["Count the apples: 6.", "2 are crossed out.", "Count what is left: 4."], "Take away makes fewer: 6 take away 2 leaves 4.",
       "Frame: “6 take away 2 is 4.”", "Use 6 real counters; take 2 away.", "Writing 8. Response: “Take away: fewer.”", [{"k": "objects", "kind": "apple", "n": 6}],
       S(["Put 6 counters out.", "Take 2 away. Count the rest: 4."], ["Draw 6 dots.", "Cross out 2. Count the rest: 4."], "“6 take away 2 leaves 4.”", [{"k": "tenframe", "count": 6}])),
    WG("In this box we find the rectangle.", ["Look at the 3 shapes.", "Find 4 sides: 2 long, 2 short.", "Circle it."], "A rectangle has 4 straight sides and 4 square corners.",
       "Frame: “This is a rectangle.”", "Trace each shape with a finger.", "Circling the triangle. Response: “Count the sides.”",
       [{"k": "shapes2d", "shapes": ["circle", "rectangle", "triangle"], "hideNames": True}],
       S(["Hold a circle, rectangle and triangle block.", "Count the sides of each."], ["Draw a rectangle.", "Number its 4 sides."], "“4 sides, 4 corners: a rectangle.”", [{"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# 10 as a full ten frame and as 1 ten: the ten frame (the lesson's model: no empty space is 10; the empty spaces are
# what is missing) first; 10 cubes snapped into 1 rod / a bundle of 10 straws (10 ones are 1 ten) second; 10 fingers
# (two hands of 5) or the part-whole of 10 third.
from lessons import set_best, set_support_tools  # noqa: E402
TF = lambda a, b=None: dict({"k": "tenframe", "count": a, "frames": 1}, **({"count2": b} if b else {}))
TEN = {"k": "bundles", "tens": 1, "ones": 0}
FG = {"k": "fingers", "n": 10}
PW = lambda a: {"k": "partwhole", "whole": 10, "parts": [a, "?"], "answer": 10 - a}
FILL = lambda a: [TF(a), PW(a), {"k": "rekenrek", "beads": 20, "show": a}]
MAKE = lambda a: [TF(a, 10 - a), {"k": "partwhole", "whole": "?", "parts": [a, 10 - a], "answer": 10}, {"k": "cube", "towers": [a, 10 - a]}]
set_best(L, {
    "warm": [
        [{"k": "dotcards", "n": 5, "layout": "domino", "parts": [4, 1]}, {"k": "fingers", "n": 5}, {"k": "tenframe", "count": 4, "count2": 1}],
        [{"k": "compare", "a": 6, "b": 9}, {"k": "cube", "towers": [6, 9]}, {"k": "matchline", "a": 6, "b": 9, "kind_a": "counter", "kind_b": "counter", "spread": "even"}],
        [{"k": "objects", "kind": "apple", "n": 6}, TF(6), {"k": "storymat", "scene": "plate", "item": "apple", "start": 6, "change": 2, "action": "leave", "answer": 4}],
        [{"k": "shapes2d", "shapes": ["circle", "rectangle", "triangle"], "show": ["sides"], "hideNames": True}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
    ],
    "prereq": [
        [{"k": "dice", "n": 1, "value": 5}, {"k": "flashdots", "n": 5, "style": "dice", "seconds": 2}, {"k": "dotcards", "n": 5, "layout": "dice"}],
        [TF(8), {"k": "flashdots", "n": 8, "style": "tenframe", "seconds": 2}, {"k": "fingers", "n": 8}],
        [{"k": "countmat", "n": 9, "kind": "star", "layout": "scatter"}, {"k": "objects", "kind": "star", "n": 9}, TF(9)],
    ],
    "ido": [[TF(10), TEN, FG], MAKE(4), [{"k": "countmat", "n": 10, "kind": "counter", "layout": "scatter"}, TF(10), {"k": "counters", "n": 10}]],
    "wedo": [FILL(9), [TF(5, 5), FG, {"k": "cube", "towers": [5, 5]}], [TF(10), TEN, {"k": "rod", "n": 1}], FILL(6)],
    "youdo": [
        [{"k": "countmat", "n": 10, "kind": "apple", "layout": "array"}, {"k": "objects", "kind": "apple", "n": 10}, TF(10)],
        FILL(8),
        [TF(10), TF(7), {"k": "matchline", "a": 10, "b": 7, "kind_a": "counter", "kind_b": "counter", "spread": "even"}],
        MAKE(3), FILL(7),
        [TEN, {"k": "rod", "n": 1}, TF(10)],
        [TF(10), {"k": "counters", "n": 10}, TF(9)],
        [{"k": "dice", "n": 3, "values": [5, 3, 2]}, TF(10), {"k": "partwhole", "whole": "?", "parts": [5, 3, 2], "answer": 10}],
    ],
    "exit": [MAKE(2), FILL(1)],
})
set_support_tools(L, {
    "warm": [
        ({"k": "counters", "n": 5, "rows": 5}, {"k": "dotcards", "n": 5, "layout": "line", "parts": [4, 1]}),
        ({"k": "cube", "towers": [6, 9]}, {"k": "matchline", "a": 6, "b": 9, "kind_a": "counter", "kind_b": "counter", "spread": "even"}),
        (TF(6), {"k": "objects", "kind": "apple", "n": 6}),
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "shapes2d", "shape": "rectangle", "show": ["sides"]}),
    ],
    "prereq": [({"k": "counters", "n": 5, "rows": 3}, {"k": "dotcards", "n": 5, "layout": "dice"}), (TF(8), TF(8)), ({"k": "counters", "n": 9, "rows": 5}, {"k": "objects", "kind": "star", "n": 9})],
    "ido": [([TF(10), {"k": "cube", "n": 10}], TF(10)), (TF(4, 6), TF(4, 6)), ({"k": "counters", "n": 10}, {"k": "countmat", "n": 10, "kind": "counter", "layout": "scatter"})],
    "wedo": [(TF(9), TF(9, 1)), (FG, TF(5, 5)), ([TF(10), {"k": "cube", "n": 10}], TEN), (TF(6), TF(6, 4))],
    "youdo": [({"k": "counters", "n": 10, "rows": 5}, {"k": "objects", "kind": "apple", "n": 10}), (TF(8), TF(8)), ([TF(10), TF(7)], [TF(10), TF(7)]), (TF(3), TF(3, 7)), (TF(7), TF(7, 3)),
              ({"k": "cube", "n": 10}, TEN), ({"k": "counters", "n": 10}, [TF(10), TF(9)]), ({"k": "dice", "n": 3, "values": [5, 3, 2]}, TF(10))],
    "exit": [(TF(2), TF(2, 8)), (TF(1), TF(1, 9))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dotcards', 'n': 5, 'layout': 'domino', 'parts': [4, 1]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[6, 9], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'compare', 'a': 6, 'b': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'objects', 'kind': 'apple', 'n': 6}),
        dict(mode='point', prompt='Point to the rectangle.', at='middle', correct_when='Points to the rectangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'rectangle', 'triangle'], 'show': ['sides'], 'hideNames': True}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dice', 'n': 1, 'value': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 8, 'frames': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show how many stars with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'countmat', 'n': 9, 'kind': 'star', 'layout': 'scatter'}),
    ],
    "ido": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the ten frame full?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): yes. There are 10.', tool={'k': 'tenframe', 'count': 10, 'frames': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 4, 'frames': 1, 'count2': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'countmat', 'n': 10, 'kind': 'counter', 'layout': 'scatter'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the ten frame full?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): no. 1 more makes 10.', tool={'k': 'tenframe', 'count': 9, 'frames': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 5, 'frames': 1, 'count2': 5}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Amna right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. There are 10 ones in 1 ten.', tool={'k': 'tenframe', 'count': 10, 'frames': 1}),
        dict(mode='build', prompt='Put counters to fill the ten frame.', correct_when='Builds it: 4', tool={'k': 'tenframe', 'count': 6, 'frames': 1}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'countmat', 'n': 10, 'kind': 'apple', 'layout': 'array'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the ten frame full?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): no (8)', tool={'k': 'tenframe', 'count': 8, 'frames': 1}),
        dict(mode='point', prompt='Point to the ten frame that shows 10.', at=1, correct_when='Points to A', tool={'k': 'tenframe', 'count': 10, 'frames': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 3, 'frames': 1, 'count2': 7}),
        dict(mode='build', prompt='Put counters to fill the ten frame.', correct_when='Builds it: 3', tool={'k': 'tenframe', 'count': 7, 'frames': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'bundles', 'tens': 1, 'ones': 0}),
        dict(mode='point', prompt='Point to all the sets that show 10.', correct_when='Points to A and B', tool={'k': 'tenframe', 'count': 10, 'frames': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tariq right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True. 5, 3 and 2 make 10.', tool={'k': 'dice', 'n': 3, 'values': [5, 3, 2]}),
    ],
    "exit": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: does the ten frame show 10?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): yes. 2 and 8 fill it.', tool={'k': 'tenframe', 'count': 2, 'frames': 1, 'count2': 8}),
        dict(mode='build', prompt='Put counters to fill the ten frame.', correct_when='Builds it: 9', tool={'k': 'tenframe', 'count': 1, 'frames': 1}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402
_FULL = lambda a, b=0, ans=None: dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the ten frame full?', choices=['yes', 'no'],
                                       answer='yes' if a + b == 10 else 'no', correct_when=f'Shows {"yes" if a + b == 10 else "no"} (card or thumb): {ans or a + b}',
                                       tool=TF(a, b) if b else TF(a))
# decision 7: a partly worked We Do 1 (the I Do 1 type): "yes, it is full" is already written; students write how many
add_problem(L, "wedo", dict(prompt="Is the ten frame full? How many?", svg=tf1(7, cell=64, col2=YEL, n2=3),
                            work=fr("Yes. The ten frame is full.") + fr("There are {B}."), a="10",
                            notes="Partly worked: yes, the ten frame is full. Students write how many: 10."),
            dict(intro="In this problem we finish the last step.", point="7 red and 3 yellow: no empty spaces. A full ten frame is 10.",
                 steps=["Read the first line: yes, the ten frame is full.", "Full means 10.", "Students write 10."],
                 say="“The ten frame is full. So how many are there? Write it.”", student="“The ten frame is full, so I have made 10.”",
                 ell="Frame: “The ten frame is full. There are 10.”", tier2="Put 7 red and 3 yellow cubes on a real ten frame.",
                 watch="Writing 7 or 3 (counts 1 color). Response: “Count all the counters. Full is 10.”",
                 stuck="Reteach the prerequisite: count to 10 with 1 touch for each counter. Put 1 cube in each space and count 1 to 10.", tools=[TF(7, 3)]),
            dict(concrete=FILLC(7), visual=FILLV(7), say="“Two colors, still full: 10.”", tools=[TF(7, 3)]),
            best=[TF(7, 3), TEN, FG], tools=(TF(7), TF(7, 3)),
            nopencil=dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[9, 10, 11], answer=10,
                          correct_when='Shows 10 (fingers or the 10 card): 10', tool=TF(7, 3)), at=0)
# decision 7: 3 ★ problems of one type in a row (the I Do 1 type: is the ten frame full?): 8, and a new 10 and a new 4 and 5
move(L, "youdo", 1, 0)
for _n, _a, _b, _ans, _say in ((1, 10, 0, "yes (10)", "No empty spaces: full. 10."), (2, 4, 5, "no (9)", "1 space is empty: not full. 9.")):
    _pic = tf1(_a, cell=60) if not _b else tf1(_a, cell=60, col2=YEL, n2=_b)
    add_problem(L, "youdo", dict(stars=1, prompt="Is the ten frame full? Circle yes or no.", svg=_pic, work=YN, a=_ans),
                dict(intro=f"In this problem the frame has {_a + _b}.", point=f"★ {_say}", steps=["Look for empty spaces.", f"Circle {_ans.split()[0]}."],
                     tell="“Look for empty spaces.”", ell=f"Frame: “It is {'full' if _a + _b == 10 else 'not full'}.”", tier2="Put a finger on each space.",
                     watch=f"Circling {'no' if _a + _b == 10 else 'yes'}. Response: “Are any spaces empty?”",
                     stuck="Reteach the prerequisite: full and empty. Fill a real ten frame with cubes, then take 1 out: “Now it is not full.”", tools=[TF(_a, _b) if _b else TF(_a)]),
                dict(concrete=[f"Put {_a + _b} cubes on a ten frame.", "Put a finger on each empty space."], visual=["Draw the frame.", "Cross each empty space."],
                     say="“Empty spaces mean not full.”", tools=[TF(_a, _b) if _b else TF(_a)]),
                best=FILL(_a + _b) if _a + _b < 10 else [TF(10), TEN, FG], tools=(TF(_a + _b), TF(_a, _b) if _b else TF(_a)),
                nopencil=_FULL(_a, _b, _ans), at=_n)
set_stars(L["youdo"][3], 2)     # count the apples, then circle the ten frame that shows 10, follow as ★★
set_stars(L["youdo"][4], 2)
_C = "Reteach the prerequisite: count to 10 with 1 touch for each object. Put 1 cube in each space of a ten frame and count 1 to 10."
_E = "Reteach the prerequisite: full and empty. Fill a real ten frame with cubes, then take 1 out: “Now it is not full.”"
_M = "Reteach the prerequisite: make 10 on a ten frame. Put 6 red cubes on it, fill the gaps with yellow and count all: 10."
_T = "Reteach the prerequisite: 10 ones make 1 ten. Snap 10 cubes into 1 rod and count the cubes: 10."
fill_teacher(L, {
    "prereq": [("“How many dots? Say it without counting.”", "Reteach the prerequisite: dice patterns to 5. Show 1 to 5 on a die and say each one."),
               ("“Count the counters. Touch each one.”", _C), ("“Touch each star once. How many?”", _C)],
    "ido": [(None, _E), ("“4 red and 6 yellow. Is the frame full? How many?”", _M), (None, _C)],
    "wedo": [(None, None), ("“Is every space full? How many more make 10?”", _E), ("“5 on top, 5 below. How many?”", _M),
             ("“Is each counter a one or a ten?”", _T), ("“How many spaces are empty? Draw 1 in each.”", _M)],
    "youdo": [(None, _E), (None, None), (None, None), (None, _C), (None, _E), (None, _M), (None, _M), (None, _T), (None, _C), (None, _M)],
    "exit": [("“Read it yourself. Is every space full?”", _E), ("“Read it yourself. Draw 1 in each empty space.”", _M)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Is the ten frame full?" problems
