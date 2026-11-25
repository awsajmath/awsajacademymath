"""Kindergarten · Understand 10.
Sources: WRM Y1 Spring Block 1 (Place value within 20) Step 2 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). A full ten frame is 10; 10 ones make 1 ten; 10 can be made in different ways
(4 and 6, 5 and 5, 3 and 7, three dice). No teen numbers yet. Pictures are our own: ten frames, scattered counters,
a ten rod, dice. Year build yb38 (24 Nov)."""
from defs._yb38 import (N, attach, finish_warm, guide, gd, vis, big, fr, choices, TF, wq, Wm, calc, nc, labeled,
                        tf1, scatter, dice, domino, group, rod_cubes, svg, RED, YEL, BLU, GRN)
from defs._cc_b1 import row as xrow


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
       "6 apples. Cross out 2. 6 − 2 = ___", "Subtract", "last month"),
    Wm(wq("Complete.", domino(4, 4), "Double 4 is {B}."), "8", "Double 4 is ___.", "Doubles", "last week"),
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
        dict(prompt="Tiny says: “A full ten frame is 10 tens.” Circle True or False.", svg=tf1(10, cell=56),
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
             svg=labeled([tf1(10, cell=36), scatter(10, r=16, w=200, h=120, seed=7), tf1(9, cell=36)], gap=36),
             work=choices(["A", "B", "C"]), a="A and B"),
        dict(stars=3, prompt="Tiny rolls 3 dice. Tiny says: “I made 10.” Circle True or False.", svg=dice3(5, 3, 2),
             work=TF + fr("The total is {B}."), a="True. 5, 3 and 2 make 10."),
    ],
    exit=[
        dict(wide=True, prompt="Does the ten frame show 10? Circle yes or no.", svg=tf1(10, cell=60), work=YN, a="yes. It is full."),
        dict(wide=True, prompt="Complete the sentence.", svg=rod10(s=44), work=fr("There are {B} ones in 1 ten."), a="10"),
    ],
)
L["student_intro"] = "In this lesson we will make 10. A full ten frame is 10. 10 ones make 1 ten."
finish_warm(L, WARM4, "Give counters for box 1, a number track for box 2 and real apples to cross out for box 3.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 1 · Step 2 · Understand 10"
L["guide_url"] = "https://drive.google.com/file/d/1geNKBAOwmUDb8P7y7vyM2K9tirhsN7Ug/view"
L["guide"] = guide(
    one="10 ones grouped together make 1 ten, and a full ten frame shows 10: “The ten frame is full, so I have made 10.”",
    dnm="10 is 10 however it is arranged (4 and 6, 5 and 5, scattered). A full ten frame is 10 ones, which is 1 ten, not “10 tens”.",
    model="A ten frame filled cube by cube, next to the same 10 counters scattered on the table (see it vs count it).",
    avoid="Teen numbers, tens and ones columns, “1 ten and some ones” (next steps).",
    strands=["add within 5 (fluency)", "compare (last term)", "subtract (last month)", "doubles (last week)"],
    checks=["Subitise 5 on a dice.", "Count 8 counters on a ten frame.", "Count 9 stars, touching each once."],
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
    wedo_watch=["<b>Agrees with Tiny (10 tens):</b> “Each counter is 1 one. 10 ones make 1 ten.”",
                "<b>Draws too many:</b> “Draw 1 in each empty space only.”"],
    stuck="Give a real ten frame and cubes: fill it together, then go back to the picture.",
    indep="Check every student's first ★ problem within 2 minutes. Ten frames and cubes on the tables. Read each question aloud.",
    skip="Protect: a full ten frame is 10, 10 ones make 1 ten. Leave the dice problem until the frame idea is secure.",
    exits=["Yes, full: knows a full frame is 10.", "10 ones in 1 ten: 10 as a unit."],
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
          tools=[{"k": "dice", "n": 5}]),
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
        N("In this problem we check Tiny's idea.", "Each counter is 1 one; 10 ones are 1 ten, not 10 tens.",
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
        N("In this problem Tiny rolls 3 dice.", "5, 3 and 2 make 10, so Tiny is right.", ["Count 5.", "Count on 3: 8.", "Count on 2: 10.", "Circle True."],
          "Frame: “5, 3 and 2 make 10.”", "Put counters on a ten frame for each dice.", "Counting dice (3). Response: “Count the dots.”",
          tell="“Count all the dots.”", reveals="Makes 10 from 3 parts. Skip if overloaded.", tools=[TF_(10), {"k": "dice", "n": 5}]),
    ],
    "exit": [
        N("In this problem we check a ten frame.", "Full frame: 10.", ["Check every space.", "Circle yes."], "Read the question aloud.",
          "Read aloud; no prompting.", "Circling no. Note it.", reveals="Full frame = 10."),
        N("In this problem we count the ones in a ten.", "10 ones make 1 ten.", ["Count the cubes.", "Write 10."], "Read the question aloud.",
          "Read aloud.", "Writing 1. Note it.", reveals="10 as a unit."),
    ],
})
