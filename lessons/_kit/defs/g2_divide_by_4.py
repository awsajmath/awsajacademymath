"""G2 · Divide by 4.
Sources: WRM Y3 Autumn Block 3 (Multiplication and division) Step 10 teaching slides, worksheet, answers, true or false
and its Guide D teaching guide (Curriculum Hub). Dividing by 4 has 2 meanings: share into 4 equal groups, or make
groups of 4 (the same answer); an array of 4s; the 4 times-table fact (8 × 4 = 32, so 32 ÷ 4 = 8); halve and halve
again. Test formats practiced: How many groups of 4 can be made from N (with and without a picture), circle 1 answer,
true or false, Explain, a 2-step word problem with its own working grid (work=True). Pictures are our own: plates,
rings of 4 counters, arrays, bar models, a number line with jumps of 4. Year build yb62."""
from lessons import yes_no, lines
from defs._yb43 import N, attach, finish_warm, guide, gd, fr, frs, wq, Wm, calc, mc, big, numbar, plates, loose, count5, finish36
from defs._yb40 import tf_rows
from defs._yb62 import ring_groups, array, nl0, gurl

D = lambda a: big(f"{a} ÷ 4 = {{B}}")
G4 = lambda n, **k: ring_groups(n, 4, r=15, **k)

WARM4 = [
    calc("6 × 4 =", "24", "Multiply", "fluency"),
    Wm(wq("Share 10 into 2 equal groups.", plates([5, 5], r=11)) + big("{B} in each group"), "5", "10 shared into 2 groups. How many in each?", "Divide", "last week"),
    calc("Half of 16 =", "8", "Halves", "last month"),
    calc("72 − 28 =", "44", "Subtract", "last term"),
]

L = dict(
    id="G2_Divide_by_4", warm_h=30, check_h=46,
    tools=["equalgroups", "array", "barmodel", "numberline", "multchart"],
    grade="Grade 2",
    title="Divide by 4",
    ican="I can divide by 4. I can share into 4 groups or make groups of 4.",
    ccss="3.OA.A.2, 3.OA.C.7",
    wrm="WRM Year 3 · Autumn Block 3 · Step 10",
    prereq=[
        dict(q='<p class="big">5 × 4 =</p>', a="20", slide="5 × 4 = ___", calc=True),
        dict(q=wq("Count in 4s.", count5([4, 8, 12, None], cell=58, h=52, fs=26)), a="16", slide="Count in 4s: 4, 8, 12, ___"),
        dict(q='<p class="big">12 ÷ 2 =</p>', a="6", slide="12 ÷ 2 = ___ (half of 12)", calc=True),
    ],
    intro=dict(
        vocab=[("divide", "÷: split into equal groups"), ("share", "give the same number to each group"), ("groups of", "how many in each group")],
        svg=plates([3, 3, 3, 3], r=13),
        rule="12 ÷ 4 = 3. Share 12 into 4 groups: 3 in each. Or make groups of 4: 3 groups. 3 × 4 = 12.",
        stem="___ shared into 4 equal groups is ___. There are ___ groups of 4 in ___.",
    ),
    ido=[
        dict(prompt="Share 12 cakes onto 4 plates.", svg=plates([3, 3, 3, 3], r=13), work=fr("Each plate has {B} cakes.") + D(12), a="3; 12 ÷ 4 = 3",
             notes="Deal 1 cake to each plate, again and again. 3 on each plate."),
        dict(prompt="Circle groups of 4.", svg=loose(16, per=8, r=15), work=fr("There are {B} groups of 4.") + D(16), a="4; 16 ÷ 4 = 4",
             notes="Ring 4, then 4 more. 4 groups. 16 ÷ 4 = 4: the same answer both ways."),
        dict(prompt="Use the fact to divide.", svg=array(8, 4, r=11, gap=8), work=frs("8 × 4 = 32") + D(32), a="8",
             notes="8 rows of 4 make 32. So 32 in groups of 4 makes 8 groups."),
    ],
    wedo=[
        dict(prompt="24 apples go into 4 bags equally. How many in each bag?", svg=plates([0, 0, 0, 0], empty=True), work=fr("{B} apples in each bag") + D(24),
             a="6; 24 ÷ 4 = 6"),
        dict(wide=True, prompt="20 muffins. 4 muffins fit in 1 box. How many boxes?", svg=nl0(0, 20, 4, W_=460, fs=28, jumps=[(20, 16, "4")]),
             work=fr("{B} boxes") + D(20), a="5 boxes; 20 ÷ 4 = 5"),
        dict(prompt="Halve. Then halve again.", work=frs("16 ÷ 2 = {B}", "8 ÷ 2 = {B}", "16 ÷ 4 = {B}"), a="8. 4. 4."),
        dict(prompt="Mo says: “Every even number makes groups of 4.” Is Mo right? Explain with 10.", work=yes_no() + lines(1),
             a="No. 10 makes 2 groups of 4 and 2 are left over."),
    ],
    youdo=[
        dict(stars=1, prompt="How many groups of 4?", svg=G4(5, per_row=3), work=D(20), a="5"),
        dict(stars=1, prompt="Share 8 onto 4 plates.", svg=plates([2, 2, 2, 2], r=13), work=D(8), a="2"),
        dict(stars=1, prompt="Complete the bar model.", svg=numbar(4, [None] * 4, whole="28", w=400, h=76, fs=32), work=D(28), a="7 (each part is 7)"),
        dict(stars=2, prompt="Use the fact to divide.", work=frs("9 × 4 = 36") + D(36), a="9"),
        dict(stars=2, prompt="How many groups of 4 can you make from 28? Circle 1.", work=mc(["4", "7", "24"]), a="b) 7"),
        dict(stars=2, prompt="40 pencils go into 4 pots equally. How many in each pot?", work=fr("{B} pencils") + D(40), a="10 pencils"),
        dict(stars=3, wide=True, prompt="Circle True or False for each one.", work=tf_rows("24 ÷ 4 = 6", "18 ÷ 4 = 4", "48 ÷ 4 = 12"),
             a="True. False (18 does not make equal groups of 4). True."),
        dict(stars=3, wide=True, work=True, prompt="Sara has 20 stickers. She buys 12 more. She puts them in 4 equal rows. How many stickers are in each row?",
             a="20 + 12 = 32; 32 ÷ 4 = 8 stickers"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=frs("24 shared into 4 equal groups is {B}.", "There are {B} groups of 4 in 24."), a="6. 6."),
        dict(wide=True, prompt="Use halving to find 16 ÷ 4.", work=frs("16 ÷ 2 = {B}", "{B} ÷ 2 = {B}", "16 ÷ 4 = {B}"), a="8. 8 ÷ 2 = 4. 4."),
    ],
)
L["student_intro"] = "In this lesson we will divide by 4. We share into 4 groups or make groups of 4."
finish_warm(L, WARM4, "Counters in groups of 4 for box 1; deal counters onto 2 plates for box 2; fold 16 counters into 2 rows for box 3; a number line for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 3 · Step 10 · Divide by 4"
L["guide_url"] = gurl("G2", 3, 10)
L["guide"] = guide(
    one="Dividing by 4 shares a total into 4 equal groups or makes groups of 4, and both give the same answer: “24 shared into 4 equal groups is 6. There are 6 groups of 4 in 24.”",
    dnm="link to the 4 times-table: 8 × 4 = 32, so 32 ÷ 4 = 8. Halve and halve again also divides by 4.",
    model="Counters dealt onto 4 plates; rings of 4; arrays with rows of 4; a number line with jumps of 4.",
    avoid="Remainders (only say “2 are left over” in Mo's problem). Saying “every even number divides by 4.”",
    strands=["multiply (fluency)", "divide by 2 (last week)", "halves (last month)", "subtract (last term)"],
    checks=["5 × 4 = 20.", "Count in 4s: 4, 8, 12, 16.", "12 ÷ 2 = 6: half of 12."],
    gate="if the 4 times-table is not secure, count in 4s with counters first. Use the TA worksheet: share 12 into 4 groups, one at a time.",
    vocab=[("divide", "÷: split into equal groups"), ("share", "give the same number to each group"), ("groups of", "how many in each group")],
    words=["“Share into 4 groups: how many in each?”", "“Make groups of 4: how many groups?”", "“Which 4s fact helps?”", "“Halve it. Halve it again.”"],
    routine="Say the total, share into 4 (or ring groups of 4), count, say the stem, check with the 4 times-table.",
    route=["Share 12 onto 4 plates: 3 each.", "Ring groups of 4 in 16: 4 groups.", "Both meanings: the same ÷ 4.",
           "Use a 4s fact (8 × 4 = 32, so 32 ÷ 4 = 8).", "Halve and halve again."],
    ido_watch=["<b>Deals unequally</b>: “One at a time, round all 4 plates.”", "<b>Writes the 4 as the answer</b>: “How many in EACH group?”"],
    talk="Partner A says a 4s fact (“6 × 4 = 24”). Partner B says the division (“24 ÷ 4 = 6”). Swap.",
    wedo_watch=["<b>Counts the marks, not the jumps of 4</b>: “Each jump of 4 is 1 box.”", "<b>Agrees with Mo</b>: “Try 10 with counters. Are any left over?”"],
    stuck="Real counters and 4 paper plates; deal one at a time, then count 1 plate.",
    indep="Check every student's first ★ problem within 2 minutes. Counters, plates and a multiplication chart on the tables. Read each question aloud. The ★★★ word problem has grid paper.",
    skip="Protect: share into 4, groups of 4, use the 4s fact. Leave the true or false and the 2-step problem until ÷ 4 is secure.",
    exits=["24 ÷ 4 both ways: 6 and 6.", "16 ÷ 4 by halving twice: 4."],
    show="Show 12 on 4 plates and 12 in groups of 4. “What is the same?” (Both 12 ÷ 4 = 3.)",
    stems="“___ shared into 4 equal groups is ___.” “There are ___ groups of 4 in ___.” “___ × 4 = ___, so ___ ÷ 4 = ___.”",
    support="Counters, 4 paper plates, cubes, a multiplication chart (read down the 4 column), a number line in 4s.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: divide, share, groups of.",
                      point="÷ 4 has 2 meanings: share into 4 groups, or make groups of 4. 12 ÷ 4 = 3 both ways, because 3 × 4 = 12.",
                      ell="Deal counters: “share into 4.” Ring 4 counters: “a group of 4.” Students echo the stems.",
                      student="“12 shared into 4 equal groups is 3. There are 3 groups of 4 in 12.”",
                      tier2="Real counters and 4 plates first; then the picture; then the number sentence.")

EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e}
SH = lambda t: {"k": "barmodel", "mode": "share", "total": t, "groups": 4, "each": "?"}
GRP = lambda t: {"k": "barmodel", "mode": "group", "total": t, "each": 4, "groups": "?"}
AR = lambda r: {"k": "array", "rows": r, "cols": 4, "showTotal": True}
NL = lambda t: {"k": "numberline", "from": 0, "to": t, "step": 1, "labels": "all", "jumps": [[t - i, t - i - 4, ""] for i in range(0, t, 4)]}
attach(L, {
    "prereq": [
        N("In this problem we multiply by 4.", "5 groups of 4: 20.", ["Count in 4s 5 times.", "Write 20."], "Frame: “5 × 4 = 20.”", "Counters in groups of 4.",
          "Writing 9. Response: “5 groups of 4.”", tools=[EG(5, 4)], stuck="Gate: if 4s are not secure, count in 4s with counters first."),
        N("In this problem we count in 4s.", "4 more each time: 16.", ["Say 4, 8, 12.", "4 more: 16."], "Chorus with a clap.", "Number line in 4s.",
          "Writing 13. Response: “We jump 4.”", tools=[NL(16)]),
        N("In this problem we halve 12.", "Half of 12 is 6: 2 equal groups.", ["Share 12 into 2.", "Write 6."], "Frame: “Half of 12 is 6.”", "12 counters in 2 rows.",
          "Writing 24. Response: “Half is smaller.”", tools=[EG(2, 6)]),
    ],
    "ido": [
        N("In this problem we share 12 cakes onto 4 plates.", "Dealing 1 at a time keeps the plates equal: 3 on each, so 12 ÷ 4 = 3.",
          ["12 altogether, 4 plates.", "Deal 1 to each plate, round and round.", "Count 1 plate: 3.", "Write 12 ÷ 4 = 3."], "Frame: “12 shared into 4 equal groups is 3.”",
          "Real counters and 4 plates.", "Writing 4. Response: “How many on ONE plate?”", say="“Share into 4 groups: how many in each?”", tools=[SH(12)]),
        N("In this problem we make groups of 4.", "16 in groups of 4 makes 4 groups: 16 ÷ 4 = 4. This is the other meaning of ÷ 4.",
          ["Ring 4.", "Ring 4 more until none are left.", "Count the rings: 4."], "Frame: “There are 4 groups of 4 in 16.”", "Push real counters into fours.",
          "Rings of different sizes. Response: “4 in every ring.”", say="“Make groups of 4: how many groups?”", tools=[GRP(16)]),
        N("In this problem we use a 4s fact.", "8 rows of 4 make 32, so 32 makes 8 groups of 4: 32 ÷ 4 = 8.", ["Read 8 × 4 = 32.", "Turn it round.", "32 ÷ 4 = 8."],
          "Frame: “8 × 4 = 32, so 32 ÷ 4 = 8.”", "Count the rows of the array.", "Writing 4. Response: “How many rows of 4?”", tools=[AR(8)]),
    ],
    "wedo": [
        N("In this problem 24 apples go into 4 bags.", "Share into 4: 6 in each bag (6 × 4 = 24).", ["Draw 1 on each plate, round again.", "Stop at 24.", "Count 1 plate: 6."],
          "Partner talk: “24 shared into 4 is 6.”", "Real counters.", "Writing 4. Response: “How many in each bag?”", tools=[SH(24)]),
        N("In this problem muffins go in boxes of 4.", "Jumps of 4 back from 20 reach 0 in 5 jumps: 5 boxes.", ["Start at 20.", "Jump back 4 each time.", "Count the jumps: 5."],
          "Frame: “20 ÷ 4 = 5.”", "Draw the jumps on the line.", "Counting the numbers. Response: “Count the jumps.”", tools=[NL(20)]),
        N("In this problem we halve and halve again.", "Halving twice makes 4 equal parts: 16 → 8 → 4, so 16 ÷ 4 = 4.", ["Half of 16: 8.", "Half of 8: 4.", "16 ÷ 4 = 4."],
          "Frame: “Halve, then halve again.”", "16 counters: split in 2, then split each half.", "Stopping at 8. Response: “Halve again.”", tools=[EG(4, 4)]),
        N("In this problem we check what Mo says.", "10 makes 2 groups of 4 with 2 left over, so not every even number works.", ["Make groups of 4 from 10.", "2 are left over.", "Mo is not right."],
          "Frame: “Mo is not right because ___.”", "10 real counters.", "Agreeing with Mo. Response: “Try 10.”", tools=[EG(2, 4)]),
    ],
    "youdo": [
        N("In this problem we count groups of 4.", "★ 5 groups: 20 ÷ 4 = 5.", ["1. Count the rings.", "2. Write 5."], "Frame: “There are 5 groups of 4 in 20.”",
          "Real counters.", "Writing 4. Response: “How many rings?”", tell="“Count the groups.”", tools=[GRP(20)]),
        N("In this problem we share 8 onto 4 plates.", "★ 2 on each plate.", ["1. Count 1 plate.", "2. Write 2."], "Frame: “8 ÷ 4 = 2.”", "4 plates.",
          "Writing 4. Response: “How many on 1 plate?”", tell="“Count 1 plate.”", tools=[SH(8)]),
        N("In this problem we use a bar model.", "★ 28 in 4 equal parts: 7 each (7 × 4 = 28).", ["1. The whole is 28.", "2. 4 equal parts.", "3. Try 7: 7 × 4 = 28."],
          "Frame: “28 ÷ 4 = 7.”", "Deal 28 counters onto the 4 parts.", "Writing 24. Response: “Each part is the same.”", tell="“Use the 4s.”", tools=[SH(28)]),
        N("In this problem we use a 4s fact.", "★★ 9 × 4 = 36, so 36 ÷ 4 = 9.", ["1. Read the fact.", "2. Turn it round.", "3. Write 9."], "Frame: “9 × 4 = 36, so 36 ÷ 4 = 9.”",
          "Multiplication chart down the 4 column.", "Writing 4. Response: “How many 4s?”", tell="“Use the fact.”", tools=[AR(9)]),
        N("In this problem we choose the number of groups.", "★★ 28 makes 7 groups of 4 (a test format: circle 1 answer).", ["1. Count in 4s to 28.", "2. Count the 4s: 7.", "3. Circle b."],
          "Read the 3 choices aloud.", "Counters in groups of 4.", "Circling 24. Response: “Count the 4s.”", tell="“Count in 4s.”", tools=[GRP(28)]),
        N("In this problem pencils go into 4 pots.", "★★ 40 ÷ 4 = 10 (10 × 4 = 40).", ["1. Total: 40.", "2. 4 pots.", "3. 10 × 4 = 40: 10 each."], "Frame: “There are 10 pencils in each pot.”",
          "4 ten rods.", "Writing 4. Response: “How many in each pot?”", tell="“Find the total and the groups.”", tools=[SH(40)]),
        N("In this problem we check 3 divisions.", "★★★ True, false, true: 18 does not make equal groups of 4.", ["1. Check each with the 4s.", "2. Circle True or False."],
          "Teach True = right, False = not right.", "Multiplication chart.", "Calling 18 ÷ 4 = 4 true. Response: “Is 4 × 4 = 18?”", tell="“Check with the 4s.”",
          reveals="Checks divisions. Skip if overloaded.", tools=[{"k": "multchart", "col": 4}]),
        N("In this problem we solve a 2-step problem.", "★★★ 20 + 12 = 32, then 32 ÷ 4 = 8.", ["Step 1: 20 + 12 = 32.", "Step 2: 32 ÷ 4 = 8.", "Write 8 stickers."],
          "Frame: “First ___. Then ___.”", "Draw 4 rows on the grid.", "Dividing 20 only. Response: “How many stickers altogether?”",
          tell="“2 steps: add, then divide.”", reveals="Solves a 2-step problem. Skip if overloaded.", tools=[SH(32)]),
    ],
    "exit": [
        N("In this problem we divide 24 both ways.", "6 and 6.", ["Share; then group."], "Read the question aloud.", "Read aloud.", "Different answers. Note it.",
          reveals="Both meanings of ÷ 4."),
        N("In this problem we halve twice.", "8, then 4.", ["Halve 16.", "Halve 8."], "Read the question aloud.", "Read aloud.", "Stopping at 8. Note it.",
          reveals="Halve and halve again."),
    ],
})
finish36(L)
