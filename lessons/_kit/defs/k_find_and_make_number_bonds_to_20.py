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
    gate="if bonds to 10 are not fluent, stay with 1 ten frame. Run the instructional assistant pre-teach: 10 counters, red and yellow, “how many more to 10?”",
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
          stuck="Gate: if bonds to 10 are not fluent, run the instructional assistant pre-teach first."),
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
        N("In this problem we choose the bond to 20.", "★★ 11 + 9 = 20 because 1 + 9 = 10 (an assessment format: circle 1 answer).",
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


# ---------- QA qw1 (27 Nov): visual / concrete support cards, warm-up teacher notes ----------
from lessons import _gd as _lgd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def b20(a, bar=False):                   # bond a + (20 - a) = 20
    b = 20 - a
    ten = f"{a % 10} + {b % 10} = 10" if a % 10 else f"{a} + {b} = 20: 2 full tens"
    return _S([f"Put {a} red counters on 2 ten frames, filling the top frame first.", f"Fill every empty box with yellow counters.",
               f"Count the yellow: {b}.", f"Both frames are full: {a} and {b} make 20."],
              ([f"Draw a bar of 20 on top. Below, a part {a} and a part {b}."] if bar else [f"Draw 2 ten frames. Draw {a} red dots.", f"Draw yellow dots in the empty boxes: {b}."])
              + [f"Use the bond to 10: {ten}."],
              f"“20 is 2 full ten frames. The empty boxes show how many more to make 20.”",
              [TFT(a, b)] + ([BM(20, [a, b])] if bar else []))


def b10(a):
    b = 10 - a
    return _S([f"Put {a} red counters on a ten frame.", f"Fill the empty boxes with {b} yellow counters.", "The frame is full: 10."],
              [f"Draw a ten frame with {a} dots. Count the empty boxes: {b}."], f"“{a} and {b} fill a ten frame, so they make 10.”",
              [{"k": "tenframe", "count": a, "count2": b}, {"k": "fingers", "n": a}])


for p, s in zip(L["prereq"], [b10(6), b10(2), b10(7)]): p["guide"] += _lgd(support=s)
i1 = b20(16); i1["concrete"].insert(0, "First fill 1 frame: 6 red and 4 yellow make 10. Then put a full red frame on top: 16 and 4.")
for p, s in zip(L["ido"], [i1, b20(13, True)]): p["guide"] += _lgd(support=s)
t14 = _S(["Put 14 red counters on 2 ten frames.", "Count the empty boxes: 6.", "16 yellow will not fit: 14 + 16 needs 3 frames."],
         ["Draw 2 ten frames with 14 dots. 6 boxes are empty, not 16."], "“Only 6 more fill the frames. 14 + 6 = 20, so 14 + 16 = 20 is false.”", [TFT(14, 6)])
pat = b20(17); pat["concrete"] = ["Put 18 red and 2 yellow on 2 frames.", "Turn 1 red counter to yellow: 17 red, 3 yellow.", "Still 20: 1 less red, 1 more yellow."]
for p, s in zip(L["wedo"], [b20(15), b20(18, True), t14, pat]): p["guide"] += _lgd(support=s)
y4 = _S(["Put 5 red and 5 yellow on 1 ten frame: 10.", "Add a full frame of yellow: 5 red, 15 yellow: 20."], ["Draw 2 frames: 5 red dots, then 15 yellow dots."],
        "“5 + 5 = 10. One part gets 1 more ten, so 5 + 15 = 20.”", [TFT(5, 15)])
y6 = _S(["Put 11 red on 2 frames. Count the empty boxes: 9.", "So 11 + 9 makes 20. 11 + 8 is 19, 11 + 10 is 21."], ["Draw 2 frames with 11 dots. Count the empty boxes."],
        "“1 + 9 = 10, so 11 + 9 = 20.”", [TFT(11, 9)])
y7 = _S(["Build each one on 2 ten frames.", "Are both frames full? 10 + 10, 18 + 2, 15 + 5: yes. 13 + 6: 1 box empty."],
        ["For each one, use the bond to 10: 0 + 10, 8 + 2, 5 + 5 make 10; 3 + 6 makes 9."], "“A bond to 20 fills both frames. 13 + 6 leaves 1 box empty: 19.”", [TFT(13, 6), TFT(18, 2)])
y8 = _S(["Put 20 counters on 2 frames, 19 red and 1 yellow.", "Then 3 red and 17 yellow."], ["Draw a bar of 20 split into 19 and 1, then 3 and 17."],
        "“20 = 19 + 1 means 20 is the same as 19 and 1. 3 + 7 = 10, so 3 + 17 = 20.”", [BM(20, [19, 1]), BM(20, [3, 17])])
for p, s in zip(L["youdo"], [b20(12), b20(17), b20(10, True), y4, b20(16, True), y6, y7, y8]): p["guide"] += _lgd(support=s)
for p, s in zip(L["exit"], [b20(15), b20(8, True)]): p["guide"] += _lgd(support=s)

L["warm4_guides"] = [
    _lgd(intro="In this box we count.", steps=["Touch each one once.", "Count: 1 to 8.", "Write 8."], point="The last number we say is how many.",
         ell="Frame: “There are ___.”", tier2="Move each counter as you count.", watch="Counting one twice. Response: “Touch each one once.”", tools=[{"k": "counters", "n": 8}],
         support=_S(["Put 8 counters in a line. Move each one as you count."], ["Draw a dot on each one as you count."], "“The last number tells how many: 8.”",
                    [{"k": "counters", "n": 8}, {"k": "tenframe", "count": 8}])),
    _lgd(intro="In this box we double 4.", steps=["Count 4 in one frame.", "Count 4 more in the other.", "4 and 4 make 8. Write 8."], point="Double means 2 groups the same: 4 and 4.",
         ell="Frame: “Double 4 is ___.”", tier2="Show 4 fingers on each hand.", watch="Writing 4. Response: “Double means 2 of them.”", tools=[{"k": "tenframe", "count": 4, "count2": 4}],
         support=_S(["Show 4 fingers on each hand.", "Count all the fingers: 8."], ["Draw 4 dots and 4 dots. Count them all."], "“Double 4 is 4 and 4 again: 8.”",
                    [{"k": "fingers", "n": 8}, {"k": "tenframe", "count": 4, "count2": 4}])),
    _lgd(intro="In this box we find the greater number.", steps=["Read 17 and 13.", "Both have 1 ten. 7 ones is more than 3 ones.", "Circle 17."],
         point="Same tens, so the ones decide: 17 is greater.", ell="Frame: “17 is greater than 13.”", tier2="Find both on a number track.",
         watch="Circling 13. Response: “Which comes later when we count?”", tools=[{"k": "compare", "a": 17, "b": 13}],
         support=_S(["Build 17 and 13 on double ten frames. Compare the second frames: 7 and 3."], ["Number track 10 to 20: 17 is further right."],
                    "“17 comes after 13 when we count, so 17 is greater.”", [{"k": "compare", "a": 17, "b": 13}, {"k": "numbertrack", "from": 10, "to": 20}])),
    _lgd(intro="In this box we find the square.", steps=["Look at each shape.", "A square has 4 sides, all the same.", "Circle the square."],
         point="A square has 4 straight sides, all the same length, and 4 corners.", ell="Frame: “This is a square. It has 4 sides.”", tier2="Trace each shape with a finger and count the sides.",
         watch="Circling the triangle. Response: “Count the sides: 3 or 4?”", tools=[{"k": "shapes2d", "shapes": ["triangle", "circle", "square"], "show": ["sides"]}],
         support=_S(["Hold a real square tile. Run a finger along each side: 4.", "Match it to the shape on the page."], ["Number the sides of each shape. The one with 4 equal sides is the square."],
                    "“A square has 4 sides the same length.”", [{"k": "shapes2d", "shapes": ["triangle", "circle", "square"], "show": ["sides"]}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Number bonds to 20 are Grade 1 (1.OA.C.6); Kindergarten makes 10 (K.OA.A.4)."

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "counters", "n": 8}, {"k": "countmat", "n": 8, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 8}],
        [{"k": "tenframe", "count": 4, "count2": 4}, {"k": "dotcards", "n": 8, "layout": "frame", "parts": [4, 4]}, {"k": "rekenrek", "beads": 20, "show": 8}],
        [{"k": "cube", "towers": [17, 13, 17]}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [17, 13, 17]}, {"k": "compare", "a": 17, "b": 13}],
        [{"k": "shapes2d", "shapes": ["triangle", "circle", "square"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["square"]}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 6, "count2": 4}, {"k": "partwhole", "whole": 10, "parts": [6, "?"], "answer": 4}, {"k": "equationbalance", "left": "6 + ?", "right": "10", "show": "cubes", "answer": 4}],
        [{"k": "tenframe", "count": 2, "count2": 8}, {"k": "partwhole", "whole": "?", "parts": [2, 8], "answer": 10}, {"k": "rekenrek", "beads": 20, "show": 10}],
        [{"k": "tenframe", "count": 7, "count2": 3}, {"k": "partwhole", "whole": "?", "parts": [7, 3], "answer": 10}, {"k": "rekenrek", "beads": 20, "show": 10}],
    ],
    "ido": [
        [{"k": "tenframe", "count": 6, "count2": 4}, {"k": "partwhole", "whole": "?", "parts": [6, 4], "answer": 10}, {"k": "rekenrek", "beads": 20, "show": 10}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [13, "?"]}, {"k": "partwhole", "whole": 20, "parts": [13, "?"]}, {"k": "cube", "n": 13}],
    ],
    "wedo": [
        [{"k": "tenframe", "count": 20, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 20}, {"k": "cube", "n": 20}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [18, "?"]}, {"k": "partwhole", "whole": 20, "parts": [18, "?"]}, {"k": "cube", "n": 18}],
        [{"k": "tenframe", "count": 20, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 20}, {"k": "cube", "n": 20}],
        [{"k": "tenframe", "count": 18, "count2": 2, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [18, 2], "answer": 20}, {"k": "rekenrek", "beads": 20, "show": 20}],
    ],
    "youdo": [
        [{"k": "tenframe", "count": 12, "count2": 8, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [12, 8], "answer": 20}, {"k": "rekenrek", "beads": 20, "show": 20}],
        [{"k": "tenframe", "count": 20, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 20}, {"k": "cube", "n": 20}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [10, "?"]}, {"k": "partwhole", "whole": 20, "parts": [10, "?"]}, {"k": "cube", "n": 10}],
        [{"k": "tenframe", "count": 5, "count2": 5}, {"k": "partwhole", "whole": "?", "parts": [5, 5], "answer": 10}, {"k": "rekenrek", "beads": 20, "show": 10}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": ["?", 4]}, {"k": "partwhole", "whole": 20, "parts": ["?", 4]}, {"k": "cube", "n": 4}],
        [{"k": "tenframe", "count": 11, "count2": 8, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [11, 8], "answer": 19}, {"k": "rekenrek", "beads": 20, "show": 19}],
        [{"k": "tenframe", "count": 10, "count2": 10, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [10, 10], "answer": 20}, {"k": "rekenrek", "beads": 20, "show": 20}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": ["?", 1]}, {"k": "partwhole", "whole": 20, "parts": ["?", 1]}, {"k": "cube", "n": 1}],
    ],
    "exit": [
        [{"k": "tenframe", "count": 5}, {"k": "numbertrack", "from": 2, "to": 8, "marker": 5}],
        [{"k": "tenframe", "count": 12, "frames": 2}, {"k": "numbertrack", "from": 9, "to": 15, "marker": 12}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 8, "kind": "counter", "layout": "line"}, {"k": "counters", "n": 8}),
        ({"k": "fingers", "n": 4}, {"k": "dotcards", "n": 4, "layout": "line", "parts": [4, 4]}),
        ({"k": "tenframe", "count": 17, "frames": 2}, {"k": "numbertrack", "from": 10, "to": 20}),
        ({"k": "shapes2d", "shapes": ["triangle", "circle", "square"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 6}, {"k": "tenframe", "count": 6, "count2": 4}),
        ({"k": "tenframe", "count": 2}, {"k": "tenframe", "count": 2, "count2": 8}),
        ({"k": "tenframe", "count": 7}, {"k": "tenframe", "count": 7, "count2": 3}),
    ],
    "ido": [
        ({"k": "tenframe", "count": 6, "count2": 4}, {"k": "tenframe", "count": 2}),
        ({"k": "tenframe", "count": 13, "frames": 2}, {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [13, "?"]}),
    ],
    "wedo": [
        ({"k": "tenframe", "count": 15, "frames": 2}, {"k": "tenframe", "count": 2}),
        ({"k": "tenframe", "count": 18, "frames": 2}, {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [18, "?"]}),
        ({"k": "tenframe", "count": 14, "frames": 2}, {"k": "tenframe", "count": 2}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "tenframe", "count": 2}),
    ],
    "youdo": [
        ({"k": "tenframe", "count": 12, "frames": 2}, {"k": "tenframe", "count": 2}),
        ({"k": "tenframe", "count": 17, "frames": 2}, {"k": "tenframe", "count": 2}),
        ({"k": "tenframe", "count": 10}, {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [10, "?"]}),
        ({"k": "tenframe", "count": 5, "count2": 5}, {"k": "dotcards", "n": 2, "layout": "line"}),
        ({"k": "tenframe", "count": 16, "frames": 2}, {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": ["?", 4]}),
        ({"k": "partwhole", "whole": "?", "parts": [11, 8], "answer": 19}, {"k": "dotcards", "n": 2, "layout": "line"}),
        ({"k": "tenframe", "count": 2}, {"k": "tenframe", "count": 10, "count2": 10, "frames": 2}),
        ({"k": "partmat", "whole": 20, "parts": [19, 1], "start": "parts"}, {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": ["?", 1]}),
    ],
    "exit": [
        ({"k": "tenframe", "count": 15, "frames": 2}, {"k": "tenframe", "count": 2}),
        ({"k": "tenframe", "count": 8}, {"k": "tenframe", "count": 12, "frames": 2}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'counters', 'n': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 4, 'count2': 4}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[17, 13], answer=17, correct_when='Points to or taps 17: 17', tool={'k': 'cube', 'towers': [17, 13, 17]}),
        dict(mode='point', prompt='Point to the square.', at=3, correct_when='Points to the square (3rd shape)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'circle', 'square'], 'show': ['sides']}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'tenframe', 'count': 6, 'count2': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 2, 'count2': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 7, 'count2': 3}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10. 20.', tool={'k': 'tenframe', 'count': 6, 'count2': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 20, 'parts': [13, '?']}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 20, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 20, 'parts': [18, '?']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 14 + 6 = 20.', tool={'k': 'tenframe', 'count': 20, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 18, 'count2': 2, 'frames': 2}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[19, 20, 21], answer=20, correct_when='Shows the 20 card: 20', tool={'k': 'tenframe', 'count': 12, 'count2': 8, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 20, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 20, 'parts': [10, '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10. 20.', tool={'k': 'tenframe', 'count': 5, 'count2': 5}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[15, 16, 17], answer=16, correct_when='Shows the 16 card: 16', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 20, 'parts': ['?', 4]}),
        dict(mode='point', prompt='Point to the makes that 20.', correct_when='Points to b) 11 + 9', tool={'k': 'tenframe', 'count': 11, 'count2': 8, 'frames': 2}),
        dict(mode='point', prompt='Point to all that make 20.', correct_when='Points to 10 + 10, 18 + 2, 15 + 5', tool={'k': 'tenframe', 'count': 10, 'count2': 10, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1. 17.', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 20, 'parts': ['?', 1]}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 5}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[11, 12, 13], answer=12, correct_when='Shows the 12 card: 12', tool={'k': 'tenframe', 'count': 12, 'frames': 2}),
    ],
})
