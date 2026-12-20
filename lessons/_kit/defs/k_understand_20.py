"""Kindergarten · Understand 20.
Sources: WRM Y1 Spring Block 1 (Place value within 20) Step 6 teaching slides, worksheet and its Guide D teaching guide.
20 is 2 full ten frames: 2 tens and 0 ones, and also 20 ones. 19 and 1 more fills the second frame. Write 20 with a 0
(not 2 or 02). Both frames must be FULL: Rashid's 2 frames with 1 counter each show 2, not 20. Year build yb40 (24 Nov)."""
import svg
from lessons import SBOX
from defs._k_w09 import trk
from defs._yb40 import (N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, nc, calc, mc, choices, tf1, teen_v, frames,
                        frames_v, rods, cubes, beadstring, pencil_packs, named, labeled, shape, svgw, plates4, GRN, RED)


def one(kind, s=120):
    return nc(svgw(s + 10, s + 10, shape(kind, 5 + s / 2, 5 + s / 2, s)))


def nineteen_1(cell=46):
    """19 red and yellow counters on two ten frames, and 1 green counter (1 more) in the last space."""
    return nc(svg.stack(tf1(10, cell), tf1(9, cell, col="#f2c300", col2=GRN, n2=1), gap=22))


WARM4 = [
    Wm(wq("Count the dots.", nc(svg.dots(9, per_row=5, r=14, gap=38)), "{B}"), "9", "Count the dots.", "Counting", "fluency"),
    Wm(wq("Count the corners.", one("square"), "{B}"), "4", "How many corners does a square have?", "Shape", "last term"),
    Wm(wq("4 counters are shared on 4 plates. How many on each plate?", plates4([1, 1, 1, 1], r=46, s=30), "{B}"), "1",
       "4 counters on 4 plates. How many on each plate?", "Fractions", "last week"),
    calc("7 − 2 =", "5", "Subtraction", "last month"),
]

L = dict(
    id="K_Understand_20", warm_h=30, check_h=48,
    tools=["tenframe", "bundles", "rekenrek", "numbertrack"],
    grade="Kindergarten",
    title="Understand 20",
    ican="I can show 20 as 2 full tens. I can say 20 is 20 ones.",
    ccss="K.CC.A.3, K.NBT.A.1",
    wrm="WRM Year 1 · Spring Block 1 · Step 6",
    prereq=[
        dict(q=wq("How many in a full ten frame?", tf1(10, cell=44), "{B}"), a="10", slide="How many counters fill a ten frame?"),
        dict(q=f'What comes next?<p class="big">16, 17, 18, {SBOX}</p>', a="19", slide="16, 17, 18, ___"),
        dict(q=wq("Write the number.", teen_v(14, cell=40), "{B}"), a="14", slide="1 full ten and 4 ones. Write the number."),
    ],
    intro=dict(
        vocab=[("ten", "1 full ten frame"), ("ones", "single counters"), ("twenty", "2 full tens")],
        svg=frames([10, 10]),
        rule="2 full ten frames make 20. 20 is 2 tens and 0 ones. 20 is also 20 ones.",
        stem="There are ___ tens in 20. There are ___ ones in 20.",
    ),
    ido=[
        dict(prompt="19 and 1 more. Write the number.", svg=nineteen_1(), work=fr("{B}"), a="20",
             notes="19 counters and 1 more (green). Now both frames are full: 20."),
        dict(prompt="Complete the sentences.", svg=frames_v([10, 10]), work=frs("20 is {B} tens.", "20 is {B} ones."), a="2; 20",
             notes="Count the full frames: 1 ten, 2 tens. Count every counter: 20 ones. Same 20."),
    ],
    wedo=[
        dict(prompt="2 tens. Write the number.", svg=rods(2, s=26), work=fr("{B}"), a="20",
             notes="Each rod is 1 ten. 2 tens is 20. Count in tens: 10, 20."),
        dict(prompt="Circle the ten frames that show 20.", svg=labeled([frames_v([10, 10], cell=30), frames_v([10, 8], cell=30)], gap=70),
             work=choices(["A", "B"]), a="A", notes="A: both frames are full, 20. B has 2 empty spaces: 18."),
        dict(prompt="Write the missing number.", svg=trk([16, 17, 18, 19, None], cell=64, h=60, fs=30), a="20",
             notes="After 19 comes 20. 19 and 1 more is 20."),
        dict(prompt="Circle the number.", svg=rods(2, s=26), work=mc(["2", "02", "20"]), a="c) 20",
             notes="2 tens and 0 ones. The 0 shows 0 ones: 20. Not 2, not 02."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the number.", svg=frames_v([10, 10]), work=fr("{B}"), a="20"),
        dict(stars=1, wide=True, prompt="Count the beads. Write the number.", svg=beadstring(20, r=17, gap=3), work=fr("{B}"), a="20"),
        dict(stars=1, prompt="How many tens?", svg=pencil_packs(2, 0, s=1.4), work=fr("{B} tens"), a="2"),
        dict(stars=2, prompt="Draw 10 more counters. Make 20.", svg=teen_v(20, write=True), a="10 counters in the second frame"),
        dict(stars=2, prompt="Rashid says: “This shows 20.” Circle True or False.", svg=frames([1, 1], cell=46),
             work=TF + fr("It shows {B}."), a="False. It shows 2."),
        dict(stars=2, prompt="Complete the number sentence.", svg=frames([10, 10], cell=40), work=fr("10 + {B} = 20"), a="10"),
        dict(stars=3, wide=True, prompt="Circle all the pictures that show 20.",
             svg=labeled([frames_v([10, 10], cell=34), rods(2, s=24), frames_v([10, 9], cell=34)], gap=60),
             work=choices(["A", "B", "C"]), a="A and B"),
        dict(stars=3, prompt="Amir has 20 ones. Noor has 2 tens. Who has 20?",
             svg=named([cubes(20, s=24, per=5), rods(2, s=24)], ["Amir", "Noor"], gap=70), work=mc(["Amir", "Noor", "both"]),
             a="c) both"),
    ],
    exit=[
        dict(wide=True, prompt="Complete the sentence.", svg=frames([10, 10], cell=44), work=fr("20 is {B} tens and {B} ones."),
             a="2; 0"),
        dict(wide=True, prompt="Circle the ten frames that show 20.", svg=labeled([frames_v([10, 9], cell=30), frames_v([10, 10], cell=30)], gap=70),
             work=choices(["A", "B"]), a="B"),
    ],
)
L["student_intro"] = "In this lesson we will make 20. 20 is 2 full tens. 20 is also 20 ones."
finish_warm(L, WARM4, "Touch each dot once; trace the square and count the corners; share 4 cubes on 4 plates; take 2 away from 7 cubes.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 1 · Step 6 · Understand 20"
L["guide_url"] = "https://drive.google.com/file/d/1mfK3gJ6O-egn2A0J_Ij2-ZbpGxmuhpBG/view"
L["guide"] = guide(
    one="20 is 2 full tens and also 20 ones: “Two ten frames are full, so I have made 20.”",
    dnm="both frames must be FULL to show 20. Write 20 with a 0: 2 tens, 0 ones.",
    model="Two full ten frames; 2 ten rods beside 20 single cubes; a bead string to 20.",
    avoid="The number line to 20 and 1 more / 1 less (later steps).",
    strands=["counting (fluency)", "shape (last term)", "fractions (last week)", "subtraction (last month)"],
    checks=["A full ten frame: 10.", "1 ten and 4 ones: 14.", "16, 17, 18, 19."],
    gate="if “a full ten frame is 10” is not secure, fill one frame together and count to 10 before 20.",
    vocab=[("ten", "1 full ten frame"), ("ones", "single counters"), ("twenty", "2 full tens")],
    words=["“19 and 1 more: now both frames are full.”", "“How many tens are in 20? How many ones?”",
           "“20 has 2 tens and 0 ones. That is why we write a 0.”"],
    routine="Build it, touch and count, say the stem, write 20.",
    route=["Start from 19 on two ten frames.", "Add 1 more: the second frame is full.", "Say “Two ten frames are full, so I have made 20.”",
           "Count all: 20 ones. Count the frames: 2 tens.", "Show 20 with rods and a bead string. Write 20."],
    ido_watch=["<b>Writes 2 or 02:</b> “2 tens, 0 ones. The 0 shows there are no ones: 20.”",
               "<b>Says only “2 tens”:</b> “Count every counter too: 20 ones. Same amount.”"],
    talk="Partner A shows 20 on ten frames. Partner B shows 20 with rods. Say: “Both are 20.”",
    wedo_watch=["<b>Picks the 18 frames:</b> “Are both frames full? Count the empty spaces.”",
                "<b>Writes 02:</b> “The tens come first: 2, then 0.”"],
    stuck="Lay a tower of 10 cubes beside each ten rod and count all the cubes: 20.",
    indep="Check every student's first ★ problem within 2 minutes. Keep two ten frames, rods and cubes on the tables.",
    skip="Protect: 20 is 2 full frames, 2 tens, 20 ones, and writing 20. Leave the ★★★ problems until that is secure.",
    exits=["2 and 0: says 20 as 2 tens and 0 ones.", "B: both frames must be full."],
    show="Show Rashid's 2 frames with 1 counter each. “Does this show 20? How do you know?” (No: it shows 2.)",
    stems="“Two ten frames are full, so I have made 20.” “There are 2 tens in 20.” “There are 20 ones in 20.”",
    support="Two ten frames, counters, ten rods and cubes, a bead string and a number track to 20.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: ten, ones, twenty.",
                      point="1 full ten frame is 1 ten. 2 full frames are 2 tens: twenty. Count every counter and it is 20 ones. Same amount, 2 ways.",
                      ell="Hold up 1 full frame: “ten.” Hold up 2: “twenty.” Say “ten, twenty” with clear endings. Students echo.",
                      student="“There are 2 tens in 20. There are 20 ones in 20.” Rehearse: choral, partner, on your own.",
                      tier2="Fill 2 ten frames with real counters. Then put a 10-cube tower on each frame.")

TF_ = lambda n: {"k": "tenframe", "count": n}
BU = lambda t, o=0: {"k": "bundles", "tens": t, "ones": o}
NT = lambda a, b: {"k": "numbertrack", "from": a, "to": b}
attach(L, {
    "prereq": [
        N("In this problem we fill a ten frame.", "A ten frame has 10 spaces, so a full ten frame holds 10: 1 ten.", ["Count the counters.", "Write 10."],
          "Frame: “A full ten frame is 10.”", "Count with a finger on each counter.", "Writing 5 (one row). Response: “Count both rows.”",
          stuck="Gate: fill a frame together and count 1 to 10.", tools=[TF_(10)]),
        N("In this problem we count on to 19.", "Counting on, each number is 1 more: after 18 comes 19.", ["Say 16, 17, 18.", "Say the next number.", "Write 19."],
          "Choral count with a clap on 19.", "Point along a number track.", "Writing 91. Response: “Say nine-teen: 1, then 9.”", tools=[NT(15, 20)]),
        N("In this problem we read 1 ten and 4 ones.", "1 full ten and 4 ones is 14.", ["Full frame: 10.", "Count on: 11 to 14.", "Write 14."],
          "Frame: “14 is 1 ten and 4 ones.”", "Build 14 on two ten frames.", "Writing 41. Response: “Write the ten first.”", tools=[TF_(14)]),
    ],
    "ido": [
        N("In this problem 19 and 1 more makes 20.", "19 has 1 empty space. 1 more fills it: both frames are full, 20.",
          ["Count: 19.", "Add 1 more.", "Both frames are full.", "Write 20."], "Frame: “Two ten frames are full, so I have made 20.”",
          "Put 19 counters on two frames, then add 1.", "Writing 19. Response: “Count the green one too.”",
          say="“19 and 1 more: now both frames are full.”", student="“Two ten frames are full, so I have made 20.”", tools=[TF_(19)]),
        N("In this problem we see 20 as tens and as ones.", "2 full frames are 2 tens. Every counter is 1 one: 20 ones. Same 20.",
          ["Count the full frames: 1 ten, 2 tens.", "Write 2.", "Count every counter: 20.", "Write 20."],
          "Frames: “There are 2 tens in 20.” “There are 20 ones in 20.”", "Point to each frame, then touch each counter.",
          "Writing 2 for the ones. Response: “Count every counter. Each one is 1 one.”", tools=[TF_(20)]),
    ],
    "wedo": [
        N("In this problem we read 2 ten rods.", "Each rod is 1 ten. 2 tens is 20.", ["Count the rods in tens: 10, 20.", "Write 20."],
          "Frame: “2 tens is 20.”", "Lay 10 cubes beside each rod.", "Writing 2. Response: “Each rod is 10.”", tools=[BU(2)]),
        N("In this problem we find the 20 frames.", "A: both frames are full, 20. B has 2 empty spaces, 18.",
          ["Look at A: both full?", "Look at B: both full?", "Circle A."], "Partner talk: “Are both frames full?”",
          "Count the empty spaces in B.", "Circling B. Response: “Point to the empty spaces.”", tools=[TF_(20), TF_(18)]),
        N("In this problem we count on to 20.", "After 19 comes 20.", ["Read 16 to 19.", "Say the next number.", "Write 20."],
          "Choral: “19 and 1 more is 20.”", "Walk along a floor number track.", "Writing 110 or 21. Response: “19, then 20.”", tools=[NT(15, 20)]),
        N("In this problem we choose how to write 20.", "2 tens and 0 ones. The 0 shows no ones: 20.",
          ["2 rods: 2 tens.", "No single cubes: 0 ones.", "Circle 20."], "Forced choice: “2 or 20?”",
          "Use a tens and ones mat: 2 in tens, 0 in ones.", "Circling 02. Response: “Tens first: 2, then 0.”", tools=[BU(2)]),
    ],
    "youdo": [
        N("In this problem we write 20.", "Each full frame is 1 ten, so 2 full frames are 2 tens: 20.", ["Both frames full.", "Count in tens: 10, 20.", "Write 20."],
          "Frame: “Two full frames make 20.”", "Touch each frame.", "Writing 2. Response: “Write 2 tens and 0 ones: 20.”",
          tell="“Check: are both frames full?”", tools=[TF_(20)]),
        N("In this problem we count 20 beads.", "10 red and 10 white: 20.", ["10 red beads: 10.", "Count on the white: 11 to 20.", "Write 20."],
          "Frame: “There are 20 beads.”", "Slide beads on a real bead string.", "Losing count. Response: “Start at 10 after the red.”",
          tell="“The red beads are 10. Count on.”", tools=[{"k": "rekenrek", "beads": 20, "show": 20}]),
        N("In this problem we count packs of 10.", "Each pack has 10 pencils: 1 ten. 2 packs are 2 tens.",
          ["Count the packs: 1, 2.", "Write 2."], "Frame: “There are 2 tens.”", "Use real bundles of 10 straws.",
          "Writing 20 (counts pencils). Response: “How many packs?”", tell="“Count the packs, not the pencils.”", tools=[BU(2)]),
        N("In this problem we draw 10 more to make 20.", "1 full frame is 10. Fill the second frame: 20.",
          ["Draw 1 counter in each empty space.", "Stop when the frame is full.", "Count: 20."], "Frame: “Now both frames are full.”",
          "Use real counters first.", "Drawing 1 counter. Response: “Fill every space.”", tell="“Fill the whole frame.”", tools=[TF_(10)]),
        N("In this problem we check Rashid's idea.", "Each frame has only 1 counter. 1 and 1 is 2, not 20.",
          ["Count the counters: 2.", "Circle False.", "Write 2."], "Frame: “False. It shows 2.”",
          "Put 1 counter in each real frame and count.", "Circling True. Response: “Are both frames full?”",
          tell="“Count every counter.”", tools=[TF_(2)]),
        N("In this problem we write 20 as 10 + 10.", "1 full frame is 10. The other full frame is 10 more. 10 + 10 = 20.",
          ["First frame: 10.", "Second frame: 10.", "Write 10."], "Frame: “10 + 10 = 20.”",
          "Cover one frame, then the other.", "Writing 20. Response: “How many in the second frame?”",
          tell="“The box is one frame.”", tools=[TF_(20)]),
        N("In this problem we find all the pictures of 20.", "A: 2 full frames. B: 2 tens. C has 1 empty space: 19.",
          ["Check A: 20.", "Check B: 20.", "Check C: 19.", "Circle A and B."], "Frame: “A and B show 20.”",
          "Build each picture with cubes.", "Circling only A. Response: “Count the rods in tens.”",
          tell="“Circle all the pictures that show 20. There can be more than 1.”", reveals="Knows 20 in 2 forms. Skip if overloaded.",
          tools=[TF_(20), BU(2)]),
        N("In this problem we compare Amir and Noor.", "20 ones and 2 tens are the same amount: both make 20.",
          ["Count Amir's cubes: 20.", "Count Noor's rods: 10, 20.", "Circle both."], "Frame: “Both made 20.”",
          "Lay Amir's cubes along Noor's rods.", "Circling Amir (more pieces). Response: “Count Noor's rods in tens.”",
          tell="“Count each one. Can both be right?”", reveals="Sees 20 ones = 2 tens. Skip if overloaded.", tools=[BU(2)]),
    ],
    "exit": [
        N("In this problem we say 20 as tens and ones.", "2 full frames are 2 tens and nothing is left over, so 20 is 2 tens and 0 ones.", ["Count the full frames: 2.", "No extra ones: 0."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 0 and 2 swapped. Note it.", reveals="2 and 0: 20 as tens and ones."),
        N("In this problem we find the frames that show 20.", "B: both full. A has 1 empty space: 19.", ["Check each pair.", "Circle B."],
          "Read the question aloud.", "Read aloud.", "Circling A. Note it.", reveals="Both frames must be full."),
    ],
})

# ---------- 26 Nov (Tim 1, 2, 3, 9): Visual / concrete support card on every problem, warm-up guides, pre-loaded tools ----------
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None, ptools=None):
    """one support card; ptools (optional) replaces the problem's own tools with pre-loaded ones."""
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    if ptools: d["_ptools"] = ptools
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            kw = dict(p["guide"].kw)
            c = dict(c)
            if "_ptools" in c: kw["tools"] = c.pop("_ptools")
            kw["support"] = c
            p["guide"] = gd(**kw)


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)


TF2 = lambda n: {"k": "tenframe", "count": 10, "frames": 2, "count2": n - 10}
FILL = ["Fill one ten frame with 10 counters: 1 ten.", "Fill a second ten frame: 2 tens.", "Count in tens: 10, 20. Then count every counter: 20 ones."]
DRAWF = ["Draw 2 ten frames.", "Draw a dot in every space of both.", "Write 10 under each frame, then 20."]
add_support(L, {
    "prereq": [
        S(["Put a counter in each space of a ten frame.", "Count them: 10."], ["Draw a ten frame.", "Draw a dot in every space and count: 10."], "“A full ten frame is 10.”", [TF_(10)]),
        S(["Stand on 16 on a floor track.", "Step and say 17, 18, 19."], ["Draw boxes 16, 17, 18 and an empty box.", "Write 19."], "“After 18 comes 19.”",
          [{"k": "numbertrack", "from": 15, "to": 20, "marker": 18, "hide": [19]}], ptools=[{"k": "numbertrack", "from": 15, "to": 20, "marker": 18, "hide": [19]}]),
        S(["Fill a ten frame. Put 4 counters in a second frame.", "Touch the full one: 10. Count on: 11, 12, 13, 14."], ["Draw a full frame and 4 dots.", "Write 10, then count on to 14."],
          "“1 ten and 4 ones is 14.”", [TF2(14), BU(1, 4)], ptools=[TF2(14)]),
    ],
    "ido": [
        S(["Put 19 counters on 2 ten frames.", "Find the 1 empty space.", "Add 1 counter: both frames full, 20."], ["Draw 2 frames with 19 dots.", "Draw 1 more dot in the empty space.", "Write 20."],
          "“19 and 1 more fills the frame: 20.”", [TF2(19), {"k": "numbertrack", "from": 15, "to": 20, "marker": 19}], ptools=[TF2(19)]),
        S(FILL, DRAWF, "“2 tens, or 20 ones: the same 20.”", [TF2(20), BU(2)], ptools=[TF2(20)]),
    ],
    "wedo": [
        S(["Hold 2 ten rods.", "Lay 10 cubes beside each rod.", "Count the cubes: 20."], ["Draw 2 sticks.", "Write 10 on each.", "10, 20: write 20."], "“Each rod is 10. 2 tens is 20.”", [BU(2)]),
        S(["Build A (2 full frames) and B (10 and 8).", "Point to the empty spaces in B: 2.", "Only A is 20."], ["Draw both pairs of frames.", "Cross out the empty spaces.", "No empty spaces: A."],
          "“Both frames must be full.”", [TF2(20), TF2(18)]),
        S(["Walk a floor track: 16, 17, 18, 19.", "One more step: 20."], ["Draw the track.", "Write 20 in the last box."], "“19 and 1 more is 20.”",
          [{"k": "numbertrack", "from": 15, "to": 20, "marker": 19, "hide": [20]}], ptools=[{"k": "numbertrack", "from": 15, "to": 20, "marker": 19, "hide": [20]}]),
        S(["Put 2 ten rods in the tens column of a mat and nothing in the ones column.", "Read it: 2 tens, 0 ones.", "Write 2 then 0: 20."], ["Draw a tens and ones table.", "Write 2 under tens and 0 under ones.", "Circle 20."],
          "“The 0 shows there are no ones.”", [BU(2), {"k": "pvchart", "cols": ["T", "O"], "digits": 20}]),
    ],
    "youdo": [
        S(FILL, DRAWF, "“2 full frames are 20.”", [TF2(20)]),
        S(["Slide 10 red beads, then 10 white beads, on a bead string.", "10, then count on: 11 ... 20."], ["Draw 10 red and 10 white dots.", "Ring the 10 red: 10. Count on the white."],
          "“The red beads are 10. Count on to 20.”", [{"k": "rekenrek", "beads": 20, "show": 20}]),
        S(["Give 2 bundles of 10 straws.", "Count the bundles: 1, 2.", "2 tens."], ["Draw 2 bundles.", "Write 1, 2 under them."], "“Count the packs: 2 tens.”", [BU(2)]),
        S(["Fill one ten frame (10).", "Fill the second frame, 1 counter in each space.", "Count all: 20."], ["Draw a dot in each empty space.", "Count the dots you drew: 10."],
          "“10 and 10 more is 20.”", [TF2(20), TF_(10)]),
        S(["Put 1 counter in each of 2 ten frames.", "Count: 2.", "The frames are not full: not 20."], ["Draw 2 frames with 1 dot each.", "Count the dots: 2. Circle False."],
          "“Only full frames make tens. This is 2.”", [TF_(2)]),
        S(["Fill 2 ten frames.", "Cover one frame: 10. Uncover: 10 more.", "10 + 10 = 20."], ["Draw 2 full frames.", "Write 10 under each.", "Write 10 in the box."], "“10 and 10 make 20.”",
          [TF2(20), {"k": "partwhole", "whole": 20, "parts": [10, "?"]}]),
        S(["Build A, B and C with frames and rods.", "Count each: 20, 20, 19.", "A and B show 20."], ["Write the number under each picture.", "Circle each 20."], "“20 can look different.”",
          [TF2(20), BU(2), TF2(19)]),
        S(["Make 20 single cubes (Amir) and 2 ten rods (Noor).", "Lay the cubes along the rods: the same length.", "Both made 20."], ["Draw 20 dots in rows of 5; draw 2 sticks.", "Count both: 20 and 20."],
          "“20 ones and 2 tens are the same amount.”", [BU(2), {"k": "counters", "n": 20, "rows": 5}]),
    ],
    "exit": [
        S(FILL + ["(Reteach after the exit ticket.)"], DRAWF, "“2 tens and 0 ones is 20.”", [TF2(20), {"k": "pvchart", "cols": ["T", "O"], "digits": 20}], ptools=[TF2(20)]),
        S(["Build A (10 and 9) and B (2 full frames).", "Find the empty space in A.", "(Reteach after the exit ticket.)"], ["Cross out the empty spaces.", "No empty spaces: B."],
          "“Both frames must be full: B.”", [TF2(19), TF2(20)], ptools=[TF2(19), TF2(20)]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we count dots.", ["Touch each dot once.", "Say one number for each.", "Write 9."], "The top row is 5, then count on: 6, 7, 8, 9.",
       "Frame: “There are ___ dots.”", "Cross out each dot as you count.", "Counting a dot twice. Response: “Touch each one once.”", [{"k": "dotcards", "n": 9, "layout": "dice"}],
       S(["Put 9 counters: 5 on top, 4 below.", "Touch the top row: 5. Count on: 6, 7, 8, 9."], ["Draw 5 dots and 4 dots.", "Count on from 5: 9."], "“5 and 4 more is 9.”", [{"k": "tenframe", "count": 9, "frames": 1}])),
    WG("In this box we count the corners of a square.", ["Touch each corner.", "Count: 1, 2, 3, 4.", "Write 4."], "A square has 4 corners where 2 sides meet.",
       "Frame: “A square has ___ corners.”", "Trace the square and stop at each corner.", "Writing 3. Response: “Touch each corner once.”", [{"k": "shapes2d", "shape": "square", "show": ["vertices"]}],
       S(["Hold a square tile.", "Put a counter on each corner: 4."], ["Draw a square.", "Dot each corner and count: 4."], "“4 corners.”", [{"k": "shapes2d", "shape": "square", "show": ["vertices"]}])),
    WG("In this box we share 4 counters on 4 plates.", ["Put 1 counter on each plate.", "All 4 are used.", "Write 1."], "Sharing fairly gives every plate the same number: 1 each.",
       "Frame: “Each plate has ___.”", "Share 4 real cubes on 4 plates.", "Writing 4. Response: “How many on 1 plate?”", [{"k": "equalgroups", "groups": 4, "each": 1, "total": 4}],
       S(["Put 4 paper plates out.", "Give 1 counter to each plate in turn.", "Count 1 plate: 1."], ["Draw 4 plates.", "Draw 1 dot on each."], "“4 shared on 4 is 1 each.”", [{"k": "equalgroups", "groups": 4, "each": 1, "total": 4}])),
    WG("In this box we take 2 away from 7.", ["Show 7.", "Take away 2.", "Count what is left: 5.", "Write 5."], "Taking away makes the group smaller; we count what is left.",
       "Frame: “7 take away 2 is ___.”", "Use 7 cubes and push 2 away.", "Writing 9. Response: “Take away makes it smaller.”", [{"k": "tenframe", "count": 7, "frames": 1}],
       S(["Put 7 counters out.", "Take 2 away.", "Count what is left: 5."], ["Draw 7 dots.", "Cross out 2.", "Count the dots left: 5."], "“7 take away 2 leaves 5.”", [{"k": "fingers", "n": 7}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# A teen number is 1 ten and some ones: the double ten frame (a full frame is the ten, the ones in the second frame;
# the lesson's model) first; the ten rod (bundle) and loose ones second; the third view is the 20 bead rekenrek (10 red
# beads and the white ones), the part-whole of 10 and the ones, or the tens-and-ones arrow cards (planned: 10 and 3 stack
# to 13, never 103 or 31) when the digits are the trap.
from lessons import set_best, set_support_tools  # noqa: E402
T2 = lambda o: {"k": "tenframe", "count": 10, "count2": o, "frames": 2}
BU = lambda o, t=1: {"k": "bundles", "tens": t, "ones": o}
RK = lambda n: {"k": "rekenrek", "beads": 20, "show": n}
PW = lambda o, q="o": {"k": "partwhole", "whole": "?" if q == "w" else 10 + o, "parts": [10, "?" if q == "o" else o], "answer": 10 + o if q == "w" else o}
PF = lambda o: {"k": "partwhole", "whole": 10 + o, "parts": [10, o]}
AC = lambda n: {"k": "arrowcards", "n": n, "split": True}
TEEN = lambda o: [T2(o), BU(o), RK(10 + o)]
PART = lambda o: [T2(o), BU(o), PW(o)]
DIG = lambda o: [T2(o), AC(10 + o), BU(o)]
SUP = lambda o: ([T2(o), BU(o)], PF(o))
BEAD = lambda o: (RK(10 + o), T2(o))
T20 = {"k": "tenframe", "count": 10, "count2": 10, "frames": 2}
B20 = BU(0, 2)
set_best(L, {
    "warm": [
        [{"k": "dotcards", "n": 9, "layout": "dice"}, {"k": "flashdots", "n": 9, "style": "dice", "seconds": 2}, {"k": "tenframe", "count": 9, "frames": 1}],
        [{"k": "shapes2d", "shape": "square", "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}],
        [{"k": "sharemat", "mode": "share", "total": 4, "groups": 4, "item": "counter", "answer": 1}, {"k": "equalgroups", "groups": 4, "each": "?", "total": 4, "answer": 1}],
        [{"k": "tenframe", "count": 7, "frames": 1}, {"k": "fingers", "n": 7}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 6, ""], [6, 5, ""]], "marks": [{"at": 5, "show": "?", "answer": 5}]}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 10}, {"k": "rod", "n": 1}, {"k": "fingers", "n": 10}],
        [{"k": "numbertrack", "from": 15, "to": 20, "marker": 18, "hide": [19]}, T2(8), RK(19)],
        TEEN(4),
    ],
    "ido": [[T2(9), {"k": "numbertrack", "from": 15, "to": 20, "marker": 19, "hide": [20]}, RK(20)], [T20, B20, {"k": "counters", "n": 20, "rows": 10}]],
    "wedo": [[B20, T20, {"k": "rod", "n": 2}], [T20, T2(8), {"k": "matchline", "a": 20, "b": 18, "kind_a": "counter", "kind_b": "counter", "spread": "even"}],
             [{"k": "numbertrack", "from": 15, "to": 20, "marker": 19, "hide": [20]}, T2(9), {"k": "numberline", "from": 10, "to": 20, "labels": "all", "marks": [19, {"at": 20, "show": "?", "answer": 20}]}],
             [B20, AC(20), {"k": "pvchart", "cols": ["T", "O"], "digits": 20}]],
    "youdo": [[T20, B20, RK(20)], [RK(20), T20, B20], [B20, {"k": "rod", "n": 2}, T20], [{"k": "tenframe", "count": 10, "frames": 2}, {"k": "partwhole", "whole": 20, "parts": [10, "?"], "answer": 10}, B20],
              [{"k": "tenframe", "count": 2}, T20, AC(20)], [T20, {"k": "partwhole", "whole": 20, "parts": [10, "?"], "answer": 10}, B20], [T20, B20, T2(9)],
              [B20, {"k": "counters", "n": 20, "rows": 10}, {"k": "bundles", "tens": 0, "ones": 20}]],
    "exit": [[T20, {"k": "pvchart", "cols": ["T", "O"], "digits": 20}, B20], [T20, T2(9), {"k": "matchline", "a": 19, "b": 20, "kind_a": "counter", "kind_b": "counter", "spread": "even"}]],
})
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 9, "frames": 1}, {"k": "dotcards", "n": 9, "layout": "dice"}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}, {"k": "shapes2d", "shape": "square", "show": ["vertices"]}),
        ({"k": "sharemat", "mode": "share", "total": 4, "groups": 4, "item": "counter"}, {"k": "equalgroups", "groups": 4, "each": 1, "total": 4}),
        ({"k": "fingers", "n": 7}, {"k": "tenframe", "count": 7, "frames": 1}),
    ],
    "prereq": [({"k": "tenframe", "count": 10}, {"k": "tenframe", "count": 10}), (T2(8), {"k": "numbertrack", "from": 15, "to": 20, "marker": 18, "hide": [19]}), SUP(4)],
    "ido": [(T2(9), [T2(9), T20]), ([T20, B20], T20)],
    "wedo": [(B20, T20), ([T20, T2(8)], [T20, T2(8)]), (T2(9), {"k": "numbertrack", "from": 15, "to": 20, "marker": 19, "hide": [20]}), (B20, {"k": "pvchart", "cols": ["T", "O"], "digits": 20})],
    "youdo": [(T20, T20), (RK(20), T20), (B20, B20), ({"k": "tenframe", "count": 10, "frames": 2}, T20), ({"k": "tenframe", "count": 2}, [{"k": "tenframe", "count": 2}, T20]),
              (T20, {"k": "partwhole", "whole": 20, "parts": [10, 10]}), ([T20, B20], [T20, T2(9)]), ([B20, {"k": "counters", "n": 20, "rows": 10}], T20)],
    "exit": [(T20, {"k": "pvchart", "cols": ["T", "O"], "digits": 20}), ([T2(9), T20], [T2(9), T20])],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'dotcards', 'n': 9, 'layout': 'dice'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many corners with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on with your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1', tool={'k': 'sharemat', 'mode': 'share', 'total': 4, 'groups': 4, 'item': 'counter', 'answer': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 7, 'frames': 1}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[18, 19, 20], answer=19, correct_when='Points to or taps 19: 19', tool={'k': 'numbertrack', 'from': 15, 'to': 20, 'marker': 18, 'hide': [19]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[13, 14, 15], answer=14, correct_when='Shows the 14 card: 14', tool={'k': 'tenframe', 'count': 10, 'count2': 4, 'frames': 2}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[19, 20, 21], answer=20, correct_when='Shows the 20 card: 20', tool={'k': 'tenframe', 'count': 10, 'count2': 9, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[19, 20, 21], answer=20, correct_when='Shows the 20 card: 2; 20', tool={'k': 'tenframe', 'count': 10, 'count2': 10, 'frames': 2}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[19, 20, 21], answer=20, correct_when='Shows the 20 card: 20', tool={'k': 'bundles', 'tens': 2, 'ones': 0}),
        dict(mode='point', prompt='Point to the ten frames that show 20.', at=1, correct_when='Points to A', tool={'k': 'tenframe', 'count': 10, 'count2': 10, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[19, 20, 21], answer=20, correct_when='Shows the 20 card: 20', tool={'k': 'numbertrack', 'from': 15, 'to': 20, 'marker': 19, 'hide': [20]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[19, 20, 21], answer=20, correct_when='Points to or taps 20: c) 20', tool={'k': 'bundles', 'tens': 2, 'ones': 0}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[19, 20, 21], answer=20, correct_when='Shows the 20 card: 20', tool={'k': 'tenframe', 'count': 10, 'count2': 10, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many beads.', choices=[19, 20, 21], answer=20, correct_when='Shows the 20 card: 20', tool={'k': 'rekenrek', 'beads': 20, 'show': 20}),
        dict(mode='hold_up', card='fingers', prompt='Show how many tens with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'bundles', 'tens': 2, 'ones': 0}),
        dict(mode='build', prompt='Use counters on the ten frame to make 20.', correct_when='Builds it: 10 counters in the second frame', tool={'k': 'tenframe', 'count': 10, 'frames': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Rashid right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. It shows 2.', tool={'k': 'tenframe', 'count': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10, 'count2': 10, 'frames': 2}),
        dict(mode='point', prompt='Point to all the pictures that show 20.', correct_when='Points to A and B', tool={'k': 'tenframe', 'count': 10, 'count2': 10, 'frames': 2}),
        dict(mode='point', prompt='Point to the answer.', correct_when='Points to c) both', tool={'k': 'bundles', 'tens': 2, 'ones': 0}),
    ],
    "exit": [
        dict(mode='say', prompt='Say the number sentence.', frame='2; ___', correct_when='Says it (or points while the adult says it): 2; 0', tool={'k': 'tenframe', 'count': 10, 'count2': 10, 'frames': 2}),
        dict(mode='point', prompt='Point to the ten frames that show 20.', at=2, correct_when='Points to B', tool={'k': 'tenframe', 'count': 10, 'count2': 10, 'frames': 2}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402
_TENS = lambda tool: dict(mode='hold_up', card='fingers', prompt='Show how many tens with your fingers or a card.', choices=[1, 2, 3], answer=2,
                          correct_when='Shows 2 (fingers or the 2 card): 2', tool=tool)
# decision 7: a partly worked We Do 1 (the I Do 2 type): "20 is 2 tens" is already written; students write the ones
add_problem(L, "wedo", dict(prompt="Complete the sentences.", svg=frames([10, 10], cell=44), work=fr("20 is 2 tens.") + fr("20 is {B} ones."), a="20",
                            notes="Partly worked: 20 is 2 tens is written. Students count the ones: 20."),
            dict(intro="In this problem we finish the last step.", point="2 full frames are 2 tens: it is written. Every counter is 1 one: 20 ones. Same 20.",
                 steps=["Read the first line: 20 is 2 tens.", "Count every counter: 10, then 11 to 20.", "Students write 20."],
                 say="“2 full frames: 2 tens. Now count every counter. How many ones?”", student="“There are 20 ones in 20.”",
                 ell="Frame: “20 is ___ ones.”", tier2="Fill 2 real ten frames with counters and count them all.",
                 watch="Writing 2 (copies the tens). Response: “Count every counter. Each one is 1 one.”",
                 stuck="Reteach the prerequisite: a full ten frame is 10. Fill one frame with counters, count to 10, then count on with the second frame.", tools=[TF2(20)]),
            S(FILL, DRAWF, "“2 tens. Count every counter: 20 ones.”", [TF2(20), BU(0, 2)]),
            best=[T20, B20, {"k": "counters", "n": 20, "rows": 10}], tools=(T20, T20),
            nopencil=dict(mode='hold_up', card='number', prompt='Hold up the number card for how many ones.', choices=[2, 10, 20], answer=20,
                          correct_when='Shows the 20 card: 20', tool=T20), at=0)
# decision 7: 3 ★ problems of one type in a row ("How many tens?"): 2 packs of 10 pencils, and a new 2 ten rods and 2 full ten frames
move(L, "youdo", 2, 0)
for _at, _pic, _what, _tool in ((1, rods(2, s=26), "Each rod is 1 ten.", B20), (2, frames([10, 10], cell=40), "Each full frame is 1 ten.", T20)):
    add_problem(L, "youdo", dict(stars=1, prompt="How many tens?", svg=_pic, work=fr("{B} tens"), a="2"),
                dict(intro="In this problem we count the tens.", point=f"★ {_what} 2 tens make 20.", steps=["Touch each ten: 10, 20.", "Write 2."],
                     tell="“Count the tens: 1 ten, 2 tens.”", ell="Frame: “There are 2 tens.”", tier2="Lay 2 ten rods on the table.",
                     watch="Writing 20 (the number, not the tens). Response: “How many tens? Count them: 1, 2.”",
                     stuck="Reteach the prerequisite: 10 ones make 1 ten. Snap 10 cubes into 1 rod, then make a second rod.", tools=[_tool]),
                S(FILL, DRAWF, "“1 ten, 2 tens. 20 is 2 tens.”", [T20, B20]), best=[B20, {"k": "rod", "n": 2}, T20], tools=(B20, T20),
                nopencil=_TENS(_tool), at=_at)
set_stars(L["youdo"][3], 2)     # write the number (2 full frames) and count the beads follow as ★★
set_stars(L["youdo"][4], 2)
_F = "Reteach the prerequisite: a full ten frame is 10. Fill one frame with counters and count to 10."
_T = "Reteach the prerequisite: 10 ones make 1 ten. Snap 10 cubes into 1 rod, then make a second rod: 2 tens."
_N = "Reteach the prerequisite: count to 20 on a number track. Touch each box: 16, 17, 18, 19, 20."
_Z = "Reteach the prerequisite: write 20. 2 tens and 0 ones: lay number card 20 and point to the 2 and the 0."
fill_teacher(L, {
    "prereq": [("“How many counters fill a ten frame?”", None), ("“16, 17, 18. What comes next?”", _N), ("“1 full ten and 4 ones. Write the ten first.”", "Reteach the prerequisite: write the teen numbers. Lay card 10, put card 4 over the 0: 14.")],
    "ido": [(None, _N), ("“How many full frames? How many counters in all?”", _F)],
    "wedo": [(None, None), ("“Each rod is 1 ten. Count in tens: 10, 20.”", _T), ("“Are both frames full?”", _F), ("“What comes after 19?”", _N),
             ("“2 tens and 0 ones. Which number?”", _Z)],
    "youdo": [(None, _T), (None, None), (None, None), (None, _F), (None, _N), (None, _F), (None, _F), (None, _F), (None, _T), (None, _T)],
    "exit": [("“Read it yourself. How many tens? How many ones?”", _Z), ("“Read it yourself. Are both frames full?”", _F)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "How many tens?" problems
# M13 (option B): "16, 17, 18, [box]" stays on one line, so on the K sheet it takes a whole row; as the last check it shares
# no row with a later one (checks 5 and 6 share a row, 7 has its own), so page 1 keeps its height
move(L, "prereq", 1, 2)        # (checks= above lists them in this order too)
