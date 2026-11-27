"""Kindergarten · Find and make number bonds to 20.
Sources: WRM Y1 Spring Block 2 (Addition and subtraction within 20) Step 3 teaching slides, worksheet, answers, true or
false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). A bond to 20 fills 2 full ten frames; every bond to
20 is built on a bond to 10 (6 + 4 = 10, so 16 + 4 = 20); 20 is always the whole in a bar model. Test formats: circle 1
answer (a, b, c), True / False, circle all that apply. Pictures are our own: 2 ten frames (red + yellow), a bar model
with 20 on top. K: at most 2 number sentences per problem. Year build yb62."""
from defs._yb35 import vis, big, fr, choices, TF, w4, wshape, wcmp, mc, fin, N, guide, learn_guide, warm_guide, wide3
from defs._k_w09 import tfn, trk
from defs._yb01 import wcount, dbl_frame
from defs._yb62 import bar2, gurl
from defs._yb18 import nc

TF20 = lambda n, add=0, cell=46: nc(tfn(n, cell=cell, add=add, frames=2, per=1))
TEN = lambda n, add=0, cell=50: nc(tfn(n, cell=cell, add=add, frames=1))
B2 = lambda w, a, b: bar2(w, a, b, w=300, h=80, fs=36)
TFT = lambda r, y=0: {"k": "tenframe", "count": r + y, "frames": 2}
BM = lambda w, p: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": p}
EQ = lambda t: fr(t)

W4, WARM = w4([
    wcount(8),
    dict(q=f'Double 4 is{vis(dbl_frame(4, cell=38))}{big("{B}")}', a="8", slide="Double 4 is ___", strand="Doubles", when="last week"),
    wcmp("greater", [17, 13], 17),
    wshape("square", ("tri", "circle", "square"), "the square (3rd shape)"),
])

L = dict(
    id="K_Find_and_make_number_bonds_to_20", warm_h=30, check_h=48,
    tools=["tenframe", "counters", "barmodel", "partwhole"],
    grade="Kindergarten",
    title="Find and make number bonds to 20",
    ican="I can find 2 numbers that make 20.",
    ccss="K.OA.A.1, 1.OA.C.6",
    wrm="WRM Year 1 · Spring Block 2 · Step 3",
    student_intro="In this lesson we will find 2 numbers that make 20. We fill 2 ten frames.",
    warm4=W4, warm=WARM, warm_domains=["Counting", "Doubles", "Compare", "Shape"],
    prereq=[
        dict(q=f'Complete.{vis(TEN(6))}{big("6 and {B} make 10.")}', a="4", slide="6 + ___ = 10"),
        dict(q='<p class="big">2 + 8 =</p>', a="10", slide="2 + 8 = ___", calc=True),
        dict(q='<p class="big">7 + 3 =</p>', a="10", slide="7 + 3 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("number bond", "2 parts that make a number"), ("altogether", "all of them together"), ("whole", "the total: all of it")],
        svg=TF20(16, 4),
        rule="Fill 2 ten frames. 16 red and 4 yellow. Both frames are full, so altogether there are 20.",
        stem="There are ___ red and ___ yellow. Altogether there are 20.",
    ),
    ido=[
        dict(prompt="Complete the additions.", svg=TF20(16, 4), work=EQ("6 + 4 = {B}") + EQ("16 + 4 = {B}"), a="10. 20.",
             notes="6 + 4 fills 1 ten frame: 10. Add 1 full ten: 16 + 4 fills 2 frames: 20."),
        dict(prompt="Complete the bar model.", svg=B2(20, 13, None), work=EQ("13 and {B} make 20."), a="7",
             notes="20 is the whole, on top. 13 is 1 part. 3 + 7 = 10, so 13 + 7 = 20."),
    ],
    wedo=[
        dict(prompt="Complete the addition.", svg=TF20(15), work=EQ("15 and {B} make 20."), a="5"),
        dict(prompt="Complete the bar model.", svg=B2(20, 18, None), work=EQ("18 and {B} make 20."), a="2"),
        dict(prompt="Tiny says: “14 + 16 = 20.” Circle True or False.", svg=nc(tfn(14, cell=52, frames=2, per=2)), work=TF, a="False. 14 + 6 = 20."),
        dict(prompt="Find the pattern. Complete.", svg=TF20(17), work=EQ("18 + 2 = 20") + EQ("17 and {B} make 20."), a="3"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the addition.", svg=TF20(12, 8), work=EQ("12 + 8 = {B}"), a="20"),
        dict(stars=1, prompt="Complete the addition.", svg=TF20(17), work=EQ("17 and {B} make 20."), a="3"),
        dict(stars=1, prompt="Complete the bar model.", svg=B2(20, 10, None), work=EQ("10 and {B} make 20."), a="10"),
        dict(stars=2, prompt="Complete.", work=EQ("5 + 5 = {B}") + EQ("5 + 15 = {B}"), a="10. 20."),
        dict(stars=2, prompt="Complete the bar model.", svg=B2(20, None, 4), work=EQ("{B} and 4 make 20."), a="16"),
        dict(stars=2, prompt="Which makes 20? Circle 1.", work=mc(["11 + 8", "11 + 9", "11 + 10"]), a="b) 11 + 9"),
        dict(stars=3, prompt="Circle all that make 20.", work=choices(["10 + 10", "13 + 6", "18 + 2", "15 + 5"]), a="10 + 10, 18 + 2, 15 + 5"),
        dict(stars=3, prompt="Complete.", work=EQ("20 = 19 + {B}") + EQ("20 = 3 + {B}"), a="1. 17."),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", svg=TF20(15), work=EQ("15 and {B} make 20."), a="5"),
        dict(wide=True, prompt="Complete the bar model.", svg=B2(20, 8, None), work=EQ("8 and {B} make 20."), a="12"),
    ],
)

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 2 · Step 3 · Find and make number bonds to 20"
L["guide_url"] = gurl("K", 5, 3)
L["guide"] = guide(
    one="A bond to 20 is 2 parts that fill 2 full ten frames, and each one is built on a bond to 10: “There are ___ red and ___ yellow. Altogether there are 20.”",
    dnm="20 is always the whole. Only ONE part gains a ten: 6 + 4 = 10, so 16 + 4 = 20 (not 16 + 14). Both frames must be full.",
    model="2 ten frames with red and yellow counters; a bar model with 20 on top and 2 parts below.",
    avoid="Counting all 20 in ones. Putting 20 as a part. Subtraction bonds and doubles (later steps).",
    strands=["counting (fluency)", "doubles (last week)", "compare numbers (last month)", "shapes (last term)"],
    checks=["6 and 4 make 10 on a ten frame.", "2 + 8 = 10.", "7 + 3 = 10."],
    gate="if bonds to 10 are not fluent, stay with 1 ten frame. Run the TA pre-teach: 10 counters, red and yellow, “how many more to 10?”",
    vocab=[("number bond", "2 parts that make a number"), ("altogether", "all of them together"), ("whole", "the total: all of it")],
    words=["“How many red? How many yellow? Altogether?”", "“Are both ten frames full? Then it makes 20.”", "“Which number is the whole?”",
           "“What comes next in the pattern?”"],
    routine="Fill the frames, touch red then yellow, sweep both for “altogether”, say the bond, write it. Choral, partner, on your own.",
    route=["Recap a bond to 10 on 1 frame: 6 + 4 = 10.", "Add a full ten frame: 16 + 4 = 20.", "Say “altogether there are 20.”",
           "Show the same bond in a bar model: 20 on top.", "List bonds in order: 20 + 0, 19 + 1, 18 + 2 …"],
    ido_watch=["<b>Stops at 10</b>: “Are both frames full? Fill them to make 20.”",
               "<b>Writes 20 as a part</b>: “20 is the whole. It goes on top.”"],
    talk="Partner A puts red counters in 2 frames. Partner B fills the rest with yellow and says “___ red and ___ yellow. Altogether there are 20.” Swap.",
    wedo_watch=["<b>Agrees 14 + 16 = 20</b>: “Build it. 14 + 16 fills 3 tens. Only 1 part gets the ten: 14 + 6.”",
                "<b>Skips a bond in the pattern</b>: “1 less red, 1 more yellow, each time.”"],
    stuck="Start from the bond to 10 on 1 frame (6 + 4). Then put a full ten frame beside it.",
    indep="Check every student's first ★ problem within 2 minutes. Counters and 2 ten frames on the tables. Read each problem aloud.",
    skip="Protect: 2 full frames = 20, say “altogether 20”, 20 stays the whole. Leave the circle-all and the 20 = __ + __ problems until frames are secure.",
    exits=["15 + 5 = 20 on 2 frames: makes a bond to 20.", "Bar model 20 and 8: 12. Keeps 20 as the whole."],
    show="Show 7 + 3 = 10 and 17 + 3 = 20 side by side. “What is the same? What is different?” (3 is the same; 1 ten more.)",
    stems="“There are ___ red and ___ yellow.” “Altogether there are 20.” “20 is the whole.”",
    support="2 ten frames, red and yellow counters, a bar model strip, a number track.",
)
L["warm_guide"] = warm_guide(["counting", "doubles", "compare numbers", "shapes"],
                             "Touch each counter once; build the double with cubes; find both numbers on a number track; trace each shape.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we find 2 numbers that make 20.",
    point="A bond to 20 fills 2 whole ten frames. 6 + 4 fills 1 frame, so 16 + 4 fills 2 frames: the extra ten is in one part only.",
    ell="Pre-teach number bond, altogether, whole. Point to red, then yellow, then sweep both frames: “altogether”. Chorus the stem.",
    student="“There are 16 red and 4 yellow. Altogether there are 20.” Rehearse: choral, partner, on your own.",
    tier2="Concrete first: fill 2 real ten frames, then the picture, then the number sentence.",
    watch="Students who stop at 10. Response: “Are both frames full?”")

fin(L, {
    "prereq": [
        N("In this problem we make 10.", "6 red and 4 empty: 4 more fills the frame.", ["Count the red: 6.", "Count the empty boxes: 4.", "Write 4."],
          "Frame: “6 and 4 make 10.”", "Fill a real ten frame.", "Writing 10. Response: “How many MORE to fill it?”", tools=[TFT(6, 4)],
          stuck="Gate: if bonds to 10 are not fluent, run the TA pre-teach first."),
        N("In this problem we add a bond to 10.", "2 and 8 fill a ten frame: 10.", ["Put 2 red on a ten frame.", "Add 8 yellow.", "The frame is full: write 10."],
          "Frame: “2 and 8 make 10.”", "Fill a real ten frame.", "Writing 9. Response: “Is the frame full?”", tools=[TFT(2, 8)]),
        N("In this problem we add a bond to 10.", "7 and 3 make 10.", ["Show 7 fingers.", "Count on 3: 8, 9, 10.", "Write 10."],
          "Frame: “7 and 3 make 10.”", "Use fingers or a ten frame.", "Writing 9. Response: “Count on from 7.”", tools=[TFT(7, 3)]),
    ],
    "ido": [
        N("In this problem we go from 10 to 20.", "6 + 4 fills 1 frame. Add a full ten to the 6: 16 + 4 fills 2 frames, 20.",
          ["Look at 1 frame: 6 + 4 = 10.", "Add a full frame of red: 16.", "16 + 4 = 20."],
          "Point to red, yellow, then sweep: “altogether”.", "Real frames and counters; add a full ten.",
          "Writing 16 + 14. Response: “Only the red gets a ten.”", say="“Are both ten frames full? Then it makes 20.”",
          student="“There are 16 red and 4 yellow. Altogether there are 20.”", tools=[TFT(16, 4)]),
        N("In this problem we complete a bar model.", "20 is the whole on top. 3 + 7 = 10, so 13 + 7 = 20.",
          ["Point to the whole: 20.", "Point to the part: 13.", "Think: 3 + 7 = 10.", "Write 7."],
          "Frame: “20 is the whole. 13 and 7 are the parts.”", "Build 13 on 2 frames; fill the rest.",
          "Writing 20 in the part. Response: “20 is the whole. It is on top.”", tools=[BM(20, [13, "?"])]),
    ],
    "wedo": [
        N("In this problem we complete 15 + __ = 20.", "15 red; 5 empty boxes fill the frames: 5.", ["Count the empty boxes.", "Write 5."],
          "Partner talk: “15 and 5 make 20.”", "Fill 2 real frames.", "Writing 10. Response: “Count the empty boxes.”", tools=[TFT(15, 5)]),
        N("In this problem we complete a bar model.", "18 + 2 = 20 because 8 + 2 = 10.", ["Whole: 20.", "Part: 18.", "Think 8 + 2 = 10.", "Write 2."],
          "Frame: “18 and 2 make 20.”", "18 counters on 2 frames.", "Writing 12. Response: “Count on from 18.”", tools=[BM(20, [18, "?"])]),
        N("In this problem we check Tiny's idea.", "14 + 16 fills 3 tens (30). Only 1 part gets the ten: 14 + 6 = 20.",
          ["Build 14 on the frames.", "Count the empty boxes: 6.", "16 is too many: circle False."], "Frame: “It is false. 14 + 6 = 20.”",
          "Build 14 + 16 with counters: 3 frames!", "Circling True. Response: “How many empty boxes?”", tools=[TFT(14, 6)]),
        N("In this problem we continue a pattern.", "1 less red, 1 more yellow: 18 + 2, then 17 + 3.",
          ["Read 18 + 2 = 20.", "17 is 1 less than 18.", "So 1 more than 2: 3."], "Chorus the pattern.", "Move 1 counter at a time from red to yellow.",
          "Writing 2. Response: “1 less red, so 1 more yellow.”", tools=[TFT(17, 3)]),
    ],
    "youdo": [
        N("In this problem we add 12 and 8.", "★ 12 red and 8 yellow fill 2 frames: 20.", ["1. Count red: 12.", "2. Count yellow: 8.", "3. Both frames full: 20."],
          "Frame: “12 and 8 make 20.”", "Real frames and counters.", "Writing 18. Response: “Are both frames full?”",
          tell="“Both frames full means 20.”", tools=[TFT(12, 8)]),
        N("In this problem we complete 17 + __ = 20.", "★ 3 empty boxes: 3.", ["1. Find the empty boxes.", "2. Count them: 3.", "3. Write 3."],
          "Frame: “17 and 3 make 20.”", "Fill the empty boxes with yellow counters.", "Writing 13. Response: “Count the empty boxes.”",
          tell="“Count the empty boxes.”", tools=[TFT(17, 3)]),
        N("In this problem we complete a bar model.", "★ 10 + 10 = 20: 2 tens.", ["1. Whole: 20.", "2. Part: 10.", "3. 1 more ten: 10."],
          "Frame: “10 and 10 make 20.”", "2 ten frames: one full red.", "Writing 20. Response: “20 is the whole.”",
          tell="“20 is on top. Find the other part.”", tools=[BM(20, [10, "?"])]),
        N("In this problem we go from 10 to 20.", "★★ 5 + 5 = 10, so 5 + 15 = 20.", ["1. 5 + 5 = 10.", "2. Add a ten to 1 part: 5 + 15.", "3. Write 20."],
          "Frame: “5 + 15 = 20.”", "Use 2 ten frames.", "Writing 30. Response: “Only 1 part gets the ten.”",
          tell="“Use the bond to 10.”", tools=[TFT(5, 15)]),
        N("In this problem the first part is missing.", "★★ 16 + 4 = 20 because 6 + 4 = 10.", ["1. Whole: 20.", "2. Part: 4.", "3. Think 6 + 4 = 10.", "4. Write 16."],
          "Frame: “16 and 4 make 20.”", "Put 4 yellow, fill the rest red.", "Writing 6. Response: “Is 6 + 4 = 20?”",
          tell="“The box can be first.”", tools=[BM(20, ["?", 4])]),
        N("In this problem we choose the bond to 20.", "★★ 11 + 9 = 20 because 1 + 9 = 10 (a test format: circle 1 answer).",
          ["1. Read a, b and c.", "2. Think 1 + 9 = 10.", "3. Circle b."], "Read the 3 choices aloud.", "Build each on 2 frames.",
          "Circling c (21). Response: “Count: is it 20?”", tell="“Only 1 makes 20.”", tools=[TFT(11, 9)]),
        N("In this problem we circle all the bonds to 20.", "★★★ 10 + 10, 18 + 2 and 15 + 5 make 20; 13 + 6 makes 19.",
          ["1. Check each one.", "2. Think the bond to 10.", "3. Circle each one that makes 20."], "Read: “all” means more than 1.",
          "Build each one on 2 frames.", "Circling 13 + 6. Response: “3 + 6 is 9, not 10.”", tell="“There can be more than 1 answer.”",
          reveals="Recognizes bonds to 20. Skip if overloaded.", tools=[TFT(13, 6)]),
        N("In this problem the = is first.", "★★★ 20 = 19 + 1 and 20 = 3 + 17: = means “is the same as”.",
          ["1. Read: 20 is the same as 19 + ___.", "2. Write 1.", "3. 3 + 7 = 10, so write 17."], "Read “=” as “is the same as”.",
          "2 frames with 20 counters; split them.", "Writing 39. Response: “20 is the whole.”", tell="“20 is the whole, even when it is first.”",
          reveals="Reads = both ways. Skip if overloaded.", tools=[BM(20, ["?", 1])]),
    ],
    "exit": [
        N("In this problem we make 20.", "15 + 5 = 20.", ["Count the empty boxes."], "Read the problem aloud.", "Allow counters; no prompting.",
          "Writing 10. Note it for tomorrow.", reveals="Makes a bond to 20."),
        N("In this problem we complete a bar model.", "8 + 12 = 20.", ["Whole 20, part 8.", "8 + 2 = 10, then 1 more ten."], "Read the problem aloud.",
          "Allow counters; no prompting.", "Writing 20 as the part. Note it for tomorrow.", reveals="Keeps 20 as the whole."),
    ],
})
wide3(L)
