"""Kindergarten · Understand 20.
Sources: WRM Y1 Spring Block 1 (Place value within 20) Step 6 teaching slides, worksheet and its Guide D teaching guide.
20 is 2 full ten frames: 2 tens and 0 ones, and also 20 ones. 19 and 1 more fills the second frame. Write 20 with a 0
(not 2 or 02). Both frames must be FULL: Tiny's 2 frames with 1 counter each show 2, not 20. Year build yb40 (24 Nov)."""
import svg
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
    Wm(wq("8 counters are shared on 4 plates. How many on each plate?", plates4([2, 2, 2, 2], r=46, s=26), "{B}"), "2",
       "8 counters on 4 plates. How many on each plate?", "Fractions", "last week"),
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
        dict(q=wq("What comes next?", trk([16, 17, 18, None], cell=64, h=60, fs=30)), a="19", slide="16, 17, 18, ___"),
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
        dict(stars=1, prompt="Count the beads. Write the number.", svg=beadstring(20, r=13, gap=3), work=fr("{B}"), a="20"),
        dict(stars=1, prompt="How many tens?", svg=pencil_packs(2, 0, s=1.4), work=fr("{B} tens"), a="2"),
        dict(stars=2, prompt="Draw 10 more counters. Make 20.", svg=teen_v(20, write=True), a="10 counters in the second frame"),
        dict(stars=2, prompt="Tiny says: “This shows 20.” Circle True or False.", svg=frames([1, 1], cell=46),
             work=TF + fr("It shows {B}."), a="False. It shows 2."),
        dict(stars=2, prompt="Complete the number sentence.", svg=frames([10, 10], cell=40), work=fr("10 + {B} = 20"), a="10"),
        dict(stars=3, prompt="Circle all the pictures that show 20.",
             svg=labeled([frames_v([10, 10], cell=24), rods(2, s=17), frames_v([10, 9], cell=24)], gap=50),
             work=choices(["A", "B", "C"]), a="A and B"),
        dict(stars=3, prompt="Sam has 20 ones. Ron has 2 tens. Who made 20?",
             svg=named([cubes(20, s=24, per=5), rods(2, s=24)], ["Sam", "Ron"], gap=70), work=mc(["Sam", "Ron", "both"]),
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
finish_warm(L, WARM4, "Touch each dot once; trace the square and count the corners; share 8 cubes on 4 plates; take 2 away from 7 cubes.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 1 · Step 6 · Understand 20"
L["guide_url"] = "https://drive.google.com/file/d/1mfK3gJ6O-egn2A0J_Ij2-ZbpGxmuhpBG/view"
L["guide"] = guide(
    one="20 is 2 full tens and also 20 ones: “Two ten frames are full, so I have made 20.”",
    dnm="both frames must be FULL to show 20. Write 20 with a 0: 2 tens, 0 ones.",
    model="Two full ten frames; 2 ten rods beside 20 single cubes; a bead string to 20.",
    avoid="The number line to 20 and 1 more / 1 less (later steps).",
    strands=["counting (fluency)", "shape (last term)", "fractions (last week)", "subtraction (last month)"],
    checks=["A full ten frame: 10.", "16, 17, 18, 19.", "1 ten and 4 ones: 14."],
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
    show="Show Tiny's 2 frames with 1 counter each. “Does this show 20? How do you know?” (No: it shows 2.)",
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
        N("In this problem we fill a ten frame.", "A full ten frame holds 10.", ["Count the counters.", "Write 10."],
          "Frame: “A full ten frame is 10.”", "Count with a finger on each counter.", "Writing 5 (one row). Response: “Count both rows.”",
          stuck="Gate: fill a frame together and count 1 to 10.", tools=[TF_(10)]),
        N("In this problem we count on to 19.", "After 18 comes 19.", ["Say 16, 17, 18.", "Say the next number.", "Write 19."],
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
        N("In this problem we write 20.", "2 full frames are 20.", ["Both frames full.", "Count in tens: 10, 20.", "Write 20."],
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
        N("In this problem we check Tiny's idea.", "Each frame has only 1 counter. 1 and 1 is 2, not 20.",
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
        N("In this problem we compare Sam and Ron.", "20 ones and 2 tens are the same amount: both make 20.",
          ["Count Sam's cubes: 20.", "Count Ron's rods: 10, 20.", "Circle both."], "Frame: “Both made 20.”",
          "Lay Sam's cubes along Ron's rods.", "Circling Sam (more pieces). Response: “Count Ron's rods in tens.”",
          tell="“Count each one. Can both be right?”", reveals="Sees 20 ones = 2 tens. Skip if overloaded.", tools=[BU(2)]),
    ],
    "exit": [
        N("In this problem we say 20 as tens and ones.", "20 is 2 tens and 0 ones.", ["Count the full frames: 2.", "No extra ones: 0."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 0 and 2 swapped. Note it.", reveals="2 and 0: 20 as tens and ones."),
        N("In this problem we find the frames that show 20.", "B: both full. A has 1 empty space: 19.", ["Check each pair.", "Circle B."],
          "Read the question aloud.", "Read aloud.", "Circling A. Note it.", reveals="Both frames must be full."),
    ],
})
