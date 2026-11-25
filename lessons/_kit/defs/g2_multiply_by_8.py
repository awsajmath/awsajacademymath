"""G2 · Multiply by 8.
Sources: WRM Y3 Autumn Block 3 (Multiplication and division) Step 12 teaching slides, worksheet, answers, true or
false, TA pre-teach and TA worksheet and its Guide D teaching guide (Curriculum Hub). Equal groups of 8 (bags of
apples, octopus arms), arrays and bar models; × 8 is double × 4 (and double, double, double). Test formats practiced:
true or false equations, circle 1 answer, Explain, 2-step word problems with their own working grid (work=True).
Pictures are our own: rings of 8 counters, arrays, bar models. Year build yb62."""
from lessons import yes_no, lines
from defs._yb43 import N, attach, finish_warm, guide, gd, fr, frs, wq, Wm, calc, mc, big, numbar, count5, finish36
from defs._yb40 import tf_rows
from defs._yb62 import ring_groups, array, gurl

X = lambda a, b: big(f"{a} × {b} = {{B}}")
G8 = lambda n: ring_groups(n, 8, r=13, per_row=(n if n <= 3 else (n + 1) // 2))
BAR8 = lambda n: numbar(n, ["8"] * n, whole="?", w=min(84 * n, 480), h=80, fs=34)

WARM4 = [
    calc("5 × 4 =", "20", "Multiply", "fluency"),
    Wm(wq("Count in 4s.", count5([4, 8, 12, None, None], cell=58, h=52, fs=26)), "16, 20", "4, 8, 12, ___, ___", "Counting", "last week"),
    calc("Double 6 =", "12", "Doubles", "last month"),
    calc("47 + 35 =", "82", "Add", "last term"),
]

L = dict(
    id="G2_Multiply_by_8", warm_h=30, check_h=46,
    tools=["equalgroups", "array", "barmodel", "multchart"],
    grade="Grade 2",
    title="Multiply by 8",
    ican="I can multiply by 8. I can use equal groups of 8.",
    ccss="3.OA.A.1, 3.OA.C.7",
    wrm="WRM Year 3 · Autumn Block 3 · Step 12",
    prereq=[
        dict(q=big("Double 4 = {B}"), a="8", slide="Double 4 = ___"),
        dict(q='<p class="big">3 × 4 =</p>', a="12", slide="3 × 4 = ___", calc=True),
        dict(q='<p class="big">5 × 2 =</p>', a="10", slide="5 × 2 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("equal groups", "groups with the same number in each"), ("multiply", "×: add equal groups"), ("double", "2 times as many")],
        svg=G8(3),
        rule="3 groups of 8 is 24. 3 × 8 = 24. 8 is double 4, so × 8 is double × 4.",
        stem="There are ___ groups of 8. ___ × 8 = ___.",
    ),
    ido=[
        dict(prompt="4 bags. 8 apples in each bag. How many apples?", svg=G8(4), work=fr("There are {B} groups of 8.") + X(4, 8), a="4; 4 × 8 = 32",
             notes="4 equal groups of 8. Count in 8s: 8, 16, 24, 32."),
        dict(prompt="Complete the bar model.", svg=BAR8(5), work=X(5, 8), a="40", notes="5 equal parts of 8. 5 × 8 = 40."),
        dict(prompt="Double the 4s to find the 8s.", work=frs("3 × 4 = {B}", "3 × 8 = {B}"), a="12. 24.", notes="3 × 4 = 12. 8 is double 4, so 3 × 8 is double 12: 24."),
    ],
    wedo=[
        dict(prompt="Complete.", svg=array(2, 8, r=14), work=X(2, 8), a="16"),
        dict(prompt="How many counters?", svg=G8(6), work=X(6, 8), a="48"),
        dict(prompt="Jack says: “To multiply by 8, multiply by 4. Then double.” Is Jack right? Explain with 6 × 8.", work=yes_no() + lines(1),
             a="Yes. 6 × 4 = 24. Double 24 is 48. 6 × 8 = 48."),
        dict(wide=True, work=True, prompt="Ali has 10 packets of seeds. Each packet has 8 seeds. Ron has 4 fewer packets. How many seeds does Ron have?",
             a="10 − 4 = 6 packets; 6 × 8 = 48 seeds"),
    ],
    youdo=[
        dict(stars=1, prompt="How many counters?", svg=G8(2), work=X(2, 8), a="16"),
        dict(stars=1, prompt="Complete the bar model.", svg=BAR8(3), work=X(3, 8), a="24"),
        dict(stars=1, prompt="Find.", q='<p class="big">5 × 8 =</p>', work='<p class="big">5 × 8 =</p>', calc=True, a="40"),
        dict(stars=2, prompt="Double the 4s to find the 8s.", work=frs("4 × 4 = {B}", "4 × 8 = {B}"), a="16. 32."),
        dict(stars=2, prompt="A spider has 8 legs. How many legs do 3 spiders have?", work=fr("{B} legs") + X(3, 8), a="24 legs; 3 × 8 = 24"),
        dict(stars=2, prompt="Which is the same as 7 × 8? Circle 1.", work=mc(["7 + 8", "8 × 7", "7 × 4"]), a="b) 8 × 7"),
        dict(stars=3, wide=True, prompt="Circle True or False for each one.", work=tf_rows("2 × 8 = 16", "8 × 3 = 3 × 8", "6 × 8 = 42"),
             a="True. True. False (6 × 8 = 48)."),
        dict(stars=3, wide=True, work=True, prompt="Sara buys 3 boxes of pens. Each box has 8 pens. She gives away 5 pens. How many pens are left?",
             a="3 × 8 = 24; 24 − 5 = 19 pens"),
    ],
    exit=[
        dict(wide=True, prompt="7 bags. 8 dates in each bag. How many dates?", work=fr("{B} dates") + X(7, 8), a="56 dates; 7 × 8 = 56"),
        dict(wide=True, prompt="Complete.", work=frs("9 × 4 = 36", "9 × 8 = {B}"), a="72"),
    ],
)
L["student_intro"] = "In this lesson we will multiply by 8. We use equal groups of 8."
finish_warm(L, WARM4, "Counters in groups of 4 for box 1; a number line in 4s for box 2; cubes for box 3; a hundred square for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 3 · Step 12 · Multiply by 8"
L["guide_url"] = gurl("G2", 3, 12)
L["guide"] = guide(
    one="Multiplying by 8 counts equal groups of 8, and because 8 is double 4, × 8 is double × 4: “There are ___ groups of 8. ___ × 8 = ___.”",
    dnm="say what the 8 means (8 in each group) and how many groups. 6 × 8 = double 6 × 4 = 48. Multiplication can be done in any order.",
    model="Rings of 8 counters, arrays with rows of 8, bar models with 8 in each part.",
    avoid="Counting every counter in ones. Calling 8 the number of groups. Division by 8 (the next step).",
    strands=["multiply (fluency)", "counting (last week)", "doubles (last month)", "add (last term)"],
    checks=["Double 4 is 8.", "3 × 4 = 12.", "5 × 2 = 10."],
    gate="if the 4 times-table is not secure, stay with groups of 4 and doubling. Run the TA pre-teach: build 2 groups of 4, then join them into 1 group of 8.",
    vocab=[("equal groups", "groups with the same number in each"), ("multiply", "×: add equal groups"), ("double", "2 times as many")],
    words=["“How many groups? How many in each group?”", "“Count in 8s: 8, 16, 24 …”", "“What is ___ × 4? Double it.”", "“Is 3 × 8 the same as 8 × 3?”"],
    routine="Say the groups and the size, count in 8s (or double the 4s), say the stem, write the multiplication.",
    route=["Equal groups of 8: bags of apples.", "Count in 8s; write ___ × 8.", "Arrays and bar models with 8 in each row or part.",
           "× 8 is double × 4.", "Word problems: find the groups and the size."],
    ido_watch=["<b>Writes 8 × 4 as 8 groups</b>: “How many bags? How many in each bag?”", "<b>Loses count in 8s</b>: “Double the 4s: 4 × 4 = 16, so 4 × 8 = 32.”"],
    talk="Partner A says a 4s fact (“5 × 4 = 20”). Partner B doubles it and says the 8s fact (“5 × 8 = 40”). Swap.",
    wedo_watch=["<b>Says Jack is wrong</b>: “Try it: 6 × 4 = 24. Double 24. Is it 6 × 8?”", "<b>Finds 10 × 8 and stops</b>: “Ron has 4 fewer packets. How many packets?”"],
    stuck="Build groups of 8 with cubes: 2 towers of 4 joined. Count in 4s, then double.",
    indep="Check every student's first ★ problem within 2 minutes. Counters and a multiplication chart on the tables. Read each question aloud. The ★★★ word problem has grid paper.",
    skip="Protect: groups of 8, count in 8s or double the 4s, write ___ × 8. Leave the true or false and the 2-step problem until the facts are secure.",
    exits=["7 × 8 = 56 from a story: groups and size.", "9 × 4 = 36, so 9 × 8 = 72: doubles the 4s."],
    show="Show 4 × 8 as 4 rings of 8. “How else can we find it?” (Double 4 × 4 = 16; 8 + 8 + 8 + 8.)",
    stems="“There are ___ groups of 8.” “___ × 8 = ___.” “___ × 4 = ___, so ___ × 8 = ___.”",
    support="Counters, cubes, a multiplication chart (read down the 8 column), bar model strips.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: equal groups, multiply, double.",
                      point="× 8 counts groups of 8. A group of 8 is 2 groups of 4, so × 8 is double × 4.",
                      ell="Point to a ring: “a group of 8.” Count the rings: “3 groups.” Students echo the stem.",
                      student="“There are 3 groups of 8. 3 × 8 = 24.” Rehearse: choral, partner, on your own.",
                      tier2="Give cubes: 2 towers of 4 make a tower of 8. Build 3 towers of 8 and count in 8s.")

EG = lambda g: {"k": "equalgroups", "groups": g, "each": 8}
AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
BM = lambda g: {"k": "barmodel", "mode": "equal", "groups": g, "each": 8, "total": "?"}
MC = {"k": "multchart", "col": 8}
attach(L, {
    "prereq": [
        N("In this problem we double 4.", "Double means 2 times as many: 4 and 4 make 8.", ["Show 4 fingers.", "Show 4 more.", "Write 8."],
          "Frame: “Double 4 is 8.”", "Use cubes.", "Writing 6. Response: “4 and 4 is?”", tools=[EG(1)],
          stuck="Gate: if the 4 times-table is not secure, practice 4s first."),
        N("In this problem we multiply by 4.", "3 groups of 4: 4, 8, 12.", ["Count in 4s 3 times.", "Write 12."], "Frame: “3 × 4 = 12.”",
          "Counters in 3 groups of 4.", "Writing 7. Response: “3 groups of 4, not 3 + 4.”", tools=[{"k": "equalgroups", "groups": 3, "each": 4}]),
        N("In this problem we multiply by 2.", "5 groups of 2: 10.", ["Count in 2s 5 times.", "Write 10."], "Frame: “5 × 2 = 10.”", "Counters in pairs.",
          "Writing 7. Response: “5 groups of 2.”", tools=[{"k": "equalgroups", "groups": 5, "each": 2}]),
    ],
    "ido": [
        N("In this problem 4 bags each have 8 apples.", "There are 4 equal groups of 8. Counting in 8s gives 32, so 4 × 8 = 32.",
          ["How many groups? 4.", "How many in each? 8.", "Count in 8s: 8, 16, 24, 32.", "Write 4 × 8 = 32."], "Frame: “There are 4 groups of 8.”",
          "Build 4 towers of 8 cubes.", "Writing 8 groups. Response: “How many bags?”", say="“How many groups? How many in each group?”",
          student="“There are 4 groups of 8. 4 × 8 = 32.”", tools=[EG(4)]),
        N("In this problem we use a bar model.", "5 parts of 8 make the whole: 5 × 8 = 40.", ["Count the parts: 5.", "Each part is 8.", "5 × 8 = 40."],
          "Frame: “5 parts of 8 is 40.”", "Lay 5 towers of 8 along the bar.", "Adding 5 + 8. Response: “5 parts of 8.”", tools=[BM(5)]),
        N("In this problem we double the 4s.", "A group of 8 is 2 groups of 4, so 3 × 8 is double 3 × 4: 24.",
          ["3 × 4 = 12.", "8 is double 4.", "Double 12 is 24.", "3 × 8 = 24."], "Frame: “3 × 4 = 12, so 3 × 8 = 24.”",
          "3 towers of 4, then 3 more towers of 4.", "Doubling the wrong number (3 × 16). Response: “Double the answer.”", tools=[AR(3, 8)]),
    ],
    "wedo": [
        N("In this problem we use an array.", "2 rows of 8: 16.", ["Count the rows: 2.", "8 in each row.", "2 × 8 = 16."], "Partner talk: “2 rows of 8 is 16.”",
          "Cover 1 row.", "Counting columns as rows. Response: “Rows go across.”", tools=[AR(2, 8)]),
        N("In this problem we count 6 groups of 8.", "6 × 8 = 48: double 6 × 4 = 24.", ["6 groups.", "6 × 4 = 24.", "Double: 48."],
          "Frame: “6 × 8 = 48.”", "Count in 8s on a number line.", "Writing 46. Response: “Check: double 24.”", tools=[EG(6)]),
        N("In this problem we check what Jack says.", "× 8 is double × 4 because a group of 8 is 2 groups of 4. 6 × 4 = 24, double 48.",
          ["6 × 4 = 24.", "Double 24: 48.", "6 × 8 = 48: Jack is right.", "Explain."], "Frame: “Jack is right because ___.”", "Cubes: 6 towers of 4, then join pairs.",
          "Saying no. Response: “Try it with cubes.”", tools=[AR(6, 8)]),
        N("In this problem we solve a 2-step problem.", "First Ron's packets: 10 − 4 = 6. Then 6 × 8 = 48 seeds.",
          ["Step 1: 10 − 4 = 6 packets.", "Step 2: 6 × 8 = 48.", "Write 48 seeds."], "Frame: “First ___. Then ___.”", "Draw 10 packets; cross out 4.",
          "Answering 80 or 76. Response: “How many packets does Ron have?”", tools=[BM(6)]),
    ],
    "youdo": [
        N("In this problem we count 2 groups of 8.", "★ 2 × 8 = 16.", ["1. Count the groups.", "2. Count in 8s.", "3. Write 16."], "Frame: “2 × 8 = 16.”",
          "Cubes.", "Writing 10. Response: “2 groups of 8.”", tell="“Count in 8s.”", tools=[EG(2)]),
        N("In this problem we use a bar model.", "★ 3 parts of 8: 24.", ["1. Count the parts.", "2. Count in 8s.", "3. Write 24."], "Frame: “3 × 8 = 24.”",
          "Cubes on the bar.", "Writing 11. Response: “3 parts of 8.”", tell="“Each part is 8.”", tools=[BM(3)]),
        N("In this problem we multiply 5 by 8.", "★ 5 × 8 = 40: double 5 × 4 = 20.", ["1. 5 × 4 = 20.", "2. Double: 40.", "3. Write 40."], "Frame: “5 × 8 = 40.”",
          "Multiplication chart down the 8 column.", "Writing 13. Response: “5 groups of 8.”", tell="“Use the 4s and double.”", tools=[MC]),
        N("In this problem we double the 4s.", "★★ 4 × 4 = 16, double 32.", ["1. 4 × 4 = 16.", "2. Double 16.", "3. Write 32."], "Frame: “4 × 4 = 16, so 4 × 8 = 32.”",
          "Cubes.", "Writing 20. Response: “Double 16.”", tell="“Do the 4s first.”", tools=[AR(4, 8)]),
        N("In this problem spiders have 8 legs each.", "★★ 3 groups of 8: 24 legs.", ["1. 3 spiders: 3 groups.", "2. 8 legs each.", "3. 3 × 8 = 24."],
          "Frame: “3 spiders have 24 legs.”", "Draw 3 circles with 8 lines.", "Writing 11. Response: “3 groups of 8.”", tell="“Find the groups and the size.”", tools=[EG(3)]),
        N("In this problem we choose the same multiplication.", "★★ 8 × 7 is the same as 7 × 8 (any order). A test format: circle 1 answer.",
          ["1. Read a, b and c.", "2. Turn the array round: 7 × 8 = 8 × 7.", "3. Circle b."], "Read the 3 choices aloud.", "Array of 7 rows of 8; turn it.",
          "Circling a. Response: “+ is not ×.”", tell="“Only 1 is the same.”", tools=[AR(7, 8)]),
        N("In this problem we check 3 number sentences.", "★★★ True, true, false: 6 × 8 = 48.", ["1. Find each answer.", "2. Compare.", "3. Circle True or False."],
          "Teach True = right, False = not right.", "Multiplication chart.", "Calling 6 × 8 = 42 true. Response: “Double 6 × 4 = 24.”",
          tell="“Check each one.”", reveals="Checks facts. Skip if overloaded.", tools=[MC]),
        N("In this problem we solve a 2-step problem.", "★★★ 3 × 8 = 24 pens, then 24 − 5 = 19.", ["Step 1: 3 × 8 = 24.", "Step 2: 24 − 5 = 19.", "Write 19 pens."],
          "Frame: “First ___. Then ___.”", "Draw 3 boxes of 8 on the grid.", "Stopping at 24. Response: “She gives 5 away.”",
          tell="“2 steps: multiply, then subtract.”", reveals="Solves a 2-step problem. Skip if overloaded.", tools=[BM(3)]),
    ],
    "exit": [
        N("In this problem 7 bags have 8 dates each.", "56.", ["7 groups of 8.", "Double 7 × 4 = 28: 56."], "Read the question aloud.", "Read aloud.",
          "Writing 15. Note it.", reveals="Groups and size in a story."),
        N("In this problem we double the 4s.", "72.", ["Double 36."], "Read the question aloud.", "Read aloud.", "Writing 36. Note it.", reveals="Uses × 8 = double × 4."),
    ],
})
finish36(L)
