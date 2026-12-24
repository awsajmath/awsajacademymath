"""G2 · The 8 times-table.
Sources: WRM Y3 Autumn Block 3 (Multiplication and division) Step 14 teaching slides, worksheet, answers, true or
false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). Count in 8s on a track and a number line (jumps
from 0), multiplication and division facts of the 8 times-table, arrays (fact families), derive a fact from a known
one (5 × 8 = 40, so 7 × 8 is 2 more 8s), the 4s and 8s tracks (8s are double 4s). CCSS test item added (3.OA.A.3): a
rows word problem with no picture (8 rows of 4 seeds). Test formats: missing-number facts, true or false, circle 1
answer, Explain, a 2-step word problem with its own working grid (work=True). Pictures are our own. Year build yb62."""
from lessons import yes_no, lines
from defs._yb43 import N, attach, finish_warm, guide, gd, fr, frs, wq, Wm, calc, mc, big, finish36
from defs._yb40 import tf_rows
from defs._yb62 import ring_groups, array, nl0, ctrack, track2, gurl

WARM4 = [
    calc("7 × 2 =", "14", "Multiply", "fluency"),
    calc("40 ÷ 10 =", "4", "Divide", "last week"),
    calc("3 × 5 =", "15", "Multiply", "last month"),
    calc("83 − 46 =", "37", "Subtract", "last term"),
]

L = dict(
    id="G2_The_8_times_table", warm_h=30, check_h=46,
    tools=["multchart", "numberline", "array", "equalgroups"],
    grade="Grade 2",
    title="The 8 times-table",
    ican="I can count in 8s. I can use the 8 times-table to multiply and divide.",
    ccss="3.OA.C.7, 3.OA.A.3",
    wrm="WRM Year 3 · Autumn Block 3 · Step 14",
    prereq=[
        dict(q='<p class="big">2 × 8 =</p>', a="16", slide="2 × 8 = ___", calc=True),
        dict(q='<p class="big">16 ÷ 8 =</p>', a="2", slide="16 ÷ 8 = ___", calc=True),
        dict(q='<p class="big">4 × 4 =</p>', a="16", slide="4 × 4 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("times-table", "the facts for 1 number: 1 × 8, 2 × 8 …"), ("multiple", "a number in a times-table: 8, 16, 24 …"),
               ("fact family", "the × and ÷ facts made from 3 numbers")],
        svg=track2(4, 8, 6),
        rule="Count in 8s: 8, 16, 24, 32, 40. Each 8s number is double the 4s number above it.",
        stem="___ × 8 = ___. ___ ÷ 8 = ___. I know ___, so ___.",
    ),
    ido=[
        dict(wide=True, prompt="Count in 8s. Complete the track.", svg=ctrack([0, 8, 16, 24, None, None, None, None, None]), a="32, 40, 48, 56, 64",
             notes="Add 8 each time. Check with double the 4s: 4 × 4 = 16, so 4 × 8 = 32."),
        dict(prompt="Write 2 × and 2 ÷ facts.", svg=array(3, 8, r=12, gap=9), work=frs("3 × 8 = {B}", "8 × 3 = {B}", "24 ÷ 8 = {B}", "24 ÷ 3 = {B}"),
             a="24. 24. 3. 8.", notes="3 rows of 8 is 24. Turn it around: 8 × 3. Divide: 24 ÷ 8 = 3 rows, 24 ÷ 3 = 8 in each row."),
        dict(prompt="Use a fact you know.", work=frs("5 × 8 = 40", "7 × 8 = {B}"), a="56", notes="7 × 8 is 2 more 8s than 5 × 8: 40 + 8 + 8 = 56."),
    ],
    wedo=[
        dict(wide=True, prompt="Amir draws 7 jumps of 8. Where does he end?", svg=nl0(0, 56, 8, W_=520, fs=24, jumps=[(i, i + 8, "") for i in range(0, 56, 8)], blanks=(56,)),
             work=big("7 × 8 = {B}"), a="56"),
        dict(prompt="Complete.", work=frs("6 × 8 = {B}", "{B} × 8 = 56", "72 ÷ 8 = {B}"), a="48. 7. 9."),
        dict(prompt="5 boats. 8 people in each boat. How many people?", work=fr("{B} people") + big("5 × 8 = {B}"), a="40 people"),
        dict(prompt="Khadija says: “32 is in the 4 times-table and the 8 times-table.” Is Khadija right? Explain.", work=yes_no() + lines(1),
             a="Yes. 8 × 4 = 32 and 4 × 8 = 32."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Count back in 8s. Complete the track.", svg=ctrack([96, 88, 80, None, None, None, None]), a="72, 64, 56, 48"),
        dict(stars=1, prompt="Complete.", work=frs("4 × 8 = {B}", "8 × 8 = {B}"), a="32. 64."),
        dict(stars=1, prompt="How many?", svg=ring_groups(4, 8, r=12, per_row=2), work=big("4 × 8 = {B}"), a="32"),
        dict(stars=2, prompt="Complete.", work=frs("{B} ÷ 8 = 5", "8 × {B} = 80"), a="40. 10."),
        dict(stars=2, prompt="Ali plants 8 rows of seeds. Each row has 4 seeds. How many seeds does Ali plant?", work=fr("{B} seeds") + big("8 × 4 = {B}"),
             a="32 seeds"),
        dict(stars=2, prompt="Which number is in the 8 times-table? Circle 1.", work=mc(["36", "48", "60"]), a="b) 48"),
        dict(stars=3, wide=True, prompt="Circle True or False for each one.", work=tf_rows("9 × 8 = 72", "64 ÷ 8 = 7", "6 × 8 = 8 × 6"),
             a="True. False (64 ÷ 8 = 8). True."),
        dict(stars=3, wide=True, work=True,
             prompt="5 big boats hold 8 people each. 8 small boats hold 4 people each. How many people is that altogether?",
             a="5 × 8 = 40; 8 × 4 = 32; 40 + 32 = 72 people"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=frs("8 × 6 = {B}", "48 ÷ 8 = {B}"), a="48. 6."),
        dict(wide=True, prompt="10 × 8 = 80. Use it to find 9 × 8. Explain.", work=big("9 × 8 = {B}") + lines(1), a="72. 1 less 8: 80 − 8 = 72."),
    ],
)
L["student_intro"] = "In this lesson we will learn the 8 times-table. We use it to multiply and divide."
finish_warm(L, WARM4, "Pairs of cubes for box 1; rods of 10 for box 2; hands of 5 for box 3; a number line for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 3 · Step 14 · The 8 times-table"
L["guide_url"] = gurl("G2", 3, 14)
L["guide"] = guide(
    one="The 8 times-table is counting in 8s from 0, and each fact gives a division too: “5 × 8 = 40, so 40 ÷ 8 = 5”; a known fact finds a new one (7 × 8 is 2 more 8s than 5 × 8).",
    dnm="count in 8s from 0 (not from 1). Every 8s fact is double the 4s fact. Each × fact has ÷ facts in its family.",
    model="A 4s track over an 8s track (double), a number line with jumps of 8, arrays with rows of 8.",
    avoid="Counting every 8s fact from 0 each time; use an anchor fact (5 × 8 = 40, 10 × 8 = 80).",
    strands=["multiply by 2 (fluency)", "divide by 10 (last week)", "multiply by 5 (last month)", "subtract (last term)"],
    checks=["2 × 8 = 16.", "16 ÷ 8 = 2.", "4 × 4 = 16."],
    gate="if × 8 and ÷ 8 are not secure, go back to the last 2 steps with cube towers of 8. Run the instructional assistant pre-teach: count in 8s on a track.",
    vocab=[("times-table", "the facts for 1 number: 1 × 8, 2 × 8 …"), ("multiple", "a number in a times-table: 8, 16, 24 …"),
           ("fact family", "the × and ÷ facts made from 3 numbers")],
    words=["“Count in 8s from 0.”", "“What fact do you know? How many more 8s?”", "“What is the double of the 4s fact?”", "“What division goes with it?”"],
    routine="Count in 8s, find the fact, say the family (×, ×, ÷, ÷), check with the 4s doubled.",
    route=["Count in 8s on a track (forwards and back).", "Arrays: the 4 facts in a family.", "Anchor facts: 5 × 8 = 40, 10 × 8 = 80.",
           "Derive: 7 × 8 = 40 + 16 = 56.", "Number line: 7 jumps of 8 from 0."],
    ido_watch=["<b>Adds 8 wrongly at the tens (24 → 31)</b>: “Make 10: 24 + 6 + 2.”", "<b>Starts the number line at 1</b>: “Jumps start at 0.”"],
    talk="Partner A says an 8s fact. Partner B says a division in the same family. Swap.",
    wedo_watch=["<b>Says Khadija is wrong</b>: “Find 32 in the 4s track and in the 8s track.”", "<b>Writes 9 for 64 ÷ 8</b>: “What is 8 × 8?”"],
    stuck="Use the 4s track over the 8s track. Find the 4s fact, then double it.",
    indep="Check every student's first ★ problem within 2 minutes. A multiplication chart (read down the 8 column) on the tables. Read each question aloud. The ★★★ word problem has grid paper.",
    skip="Protect: count in 8s, the facts and their divisions. Leave the true or false and the 2-step problem until the facts are secure.",
    exits=["8 × 6 = 48 and 48 ÷ 8 = 6: recalls a fact and its inverse.", "9 × 8 from 10 × 8: derives a fact."],
    show="Show the 4s track over the 8s track. “What do you notice?” (Each 8s number is double the 4s number.)",
    stems="“___ × 8 = ___.” “___ ÷ 8 = ___.” “I know ___, so ___.”",
    support="A multiplication chart, cube towers of 8, a number line in 8s, a 4s and 8s track.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: times-table, multiple, fact family.",
                      point="The 8s are double the 4s, because a group of 8 is 2 groups of 4. Each × fact also gives ÷ facts.",
                      ell="Point down the 2 tracks: “4, double 8. 8, double 16.” Students chorus the 8s.",
                      student="“3 × 8 = 24. 24 ÷ 8 = 3.” Rehearse: choral, partner, on your own.",
                      tier2="Cube towers of 8: count in 8s as each tower is added.")

NL = lambda n: {"k": "numberline", "from": 0, "to": 8 * n, "step": 8, "labels": "all", "jumps": [[8 * i, 8 * i + 8, ""] for i in range(n)]}
AR = lambda r: {"k": "array", "rows": r, "cols": 8, "showTotal": True}
MC = {"k": "multchart", "col": 8}
attach(L, {
    "prereq": [
        N("In this problem we multiply by 8.", "2 groups of 8: 16.", ["8, 16.", "Write 16."], "Frame: “2 × 8 = 16.”", "2 cube towers of 8.", "Writing 10. Response: “2 groups of 8.”",
          tools=[AR(2)], stuck="Gate: if × 8 is not secure, go back to multiply by 8."),
        N("In this problem we divide by 8.", "16 in groups of 8: 2.", ["Count in 8s to 16.", "Count the 8s: 2."], "Frame: “16 ÷ 8 = 2.”", "Cube towers.",
          "Writing 8. Response: “How many groups?”", tools=[AR(2)]),
        N("In this problem we multiply by 4.", "4 groups of 4: 16.", ["4, 8, 12, 16.", "Write 16."], "Frame: “4 × 4 = 16.”", "Counters.", "Writing 8. Response: “4 groups of 4.”",
          tools=[{"k": "array", "rows": 4, "cols": 4}]),
    ],
    "ido": [
        N("In this problem we count in 8s.", "Each number is 8 more: 32, 40, 48, 56, 64. 8 more is 10 more, 2 less.",
          ["Start at 0.", "Add 8 each time.", "Check: 4 × 8 = double 16 = 32."], "Chorus the 8s with a clap.", "Add a cube tower of 8 each time.",
          "24 + 8 = 31. Response: “Make 10: 24 + 6 = 30, then 2 more.”", say="“Count in 8s from 0.”", tools=[NL(8)]),
        N("In this problem we find a fact family.", "3 rows of 8 is 24, so 3 × 8, 8 × 3, 24 ÷ 8 and 24 ÷ 3 all use the same 3 numbers.",
          ["Count the rows: 3.", "8 in each row: 24.", "Turn it around: 8 × 3.", "Divide: 24 ÷ 8 = 3, 24 ÷ 3 = 8."], "Frame: “3, 8 and 24 make a fact family.”",
          "Turn the array paper round.", "Writing 24 ÷ 8 = 8. Response: “How many rows of 8?”", say="“What division goes with it?”", tools=[AR(3)]),
        N("In this problem we use a fact we know.", "7 × 8 is 2 more 8s than 5 × 8: 40 + 16 = 56.", ["Start at 5 × 8 = 40.", "2 more 8s: 16.", "40 + 16 = 56."],
          "Frame: “I know 5 × 8 = 40, so 7 × 8 = 56.”", "5 towers, add 2 more.", "Adding 2, not 2 eights. Response: “2 more GROUPS of 8.”", tools=[AR(7)]),
    ],
    "wedo": [
        N("In this problem we jump in 8s from 0.", "7 jumps of 8 from 0 end on 56.", ["Start at 0.", "Count the jumps: 7.", "Write 56."], "Partner talk: “7 jumps of 8 is 56.”",
          "Point to each jump.", "Starting at 1 (57). Response: “Jumps start at 0.”", tools=[NL(7)]),
        N("In this problem we use 8s facts.", "48, 7 and 9.", ["6 × 8: double 24 = 48.", "Which × 8 is 56? 7.", "72 ÷ 8: 9 × 8 = 72."], "Frame: “___ × 8 = ___.”",
          "Multiplication chart down the 8 column.", "Writing 8 for 72 ÷ 8. Response: “What × 8 = 72?”", tools=[MC]),
        N("In this problem boats hold 8 people.", "5 groups of 8: 40.", ["5 boats.", "8 in each.", "5 × 8 = 40."], "Frame: “There are 40 people.”", "Count in 8s on fingers.",
          "Writing 13. Response: “5 groups of 8.”", tools=[AR(5)]),
        N("In this problem we check what Khadija says.", "32 is 8 × 4 and 4 × 8, so it is in both tables. Khadija is right.", ["Count in 4s to 32.", "Count in 8s to 32.", "Explain."],
          "Frame: “Khadija is right because ___.”", "The 4s and 8s tracks.", "Saying no. Response: “Find 32 in both.”", tools=[MC]),
    ],
    "youdo": [
        N("In this problem we count back in 8s.", "★ 72, 64, 56, 48.", ["1. 8 less each time.", "2. Write each number."], "Chorus back.", "Multiplication chart.",
          "80 − 8 = 70. Response: “8 less is 10 less, 2 more.”", tell="“8 less each time.”", tools=[NL(12)]),
        N("In this problem we use 8s facts.", "★ 32 and 64.", ["1. Double 4 × 4: 32.", "2. Double 8 × 4: 64."], "Frame: “4 × 8 = 32.”", "Chart.",
          "Writing 60. Response: “Double 32.”", tell="“Double the 4s.”", tools=[MC]),
        N("In this problem we count groups of 8.", "★ 4 groups of 8: 32.", ["1. Count the groups: 4.", "2. 4 × 8 = 32."], "Frame: “4 × 8 = 32.”", "Cube towers.",
          "Writing 12. Response: “Count in 8s.”", tell="“Count in 8s.”", tools=[AR(4)]),
        N("In this problem numbers are missing.", "★★ 40 ÷ 8 = 5 and 8 × 10 = 80.", ["1. Which number ÷ 8 is 5? 5 × 8.", "2. 8 × what = 80? 10."], "Frame: “5 × 8 = 40, so 40 ÷ 8 = 5.”",
          "Chart.", "Writing 3 for the first box. Response: “What ÷ 8 = 5?”", tell="“Use the fact family.”", tools=[MC]),
        N("In this problem Ali plants rows of seeds.", "★★ 8 rows of 4: 32 seeds (an assessment item: rows with no picture).", ["1. 8 rows.", "2. 4 in each row.", "3. 8 × 4 = 32."],
          "Frame: “Ali plants 32 seeds.”", "Draw 8 rows of 4 dots.", "Writing 12. Response: “8 rows of 4, not 8 + 4.”", tell="“Rows are equal groups.”",
          tools=[{"k": "array", "rows": 8, "cols": 4, "showTotal": True}]),
        N("In this problem we find an 8s number.", "★★ 48 = 6 × 8 (an assessment format: circle 1 answer).", ["1. Count in 8s.", "2. 48 is there.", "3. Circle b."],
          "Read the 3 choices aloud.", "Chart.", "Circling 36. Response: “Is 36 in the 8s?”", tell="“Count in 8s.”", tools=[MC]),
        N("In this problem we check 3 sentences.", "★★★ True, false, true.", ["1. Check each fact.", "2. Circle True or False."], "Teach True = right, False = not right.",
          "Chart.", "Calling 64 ÷ 8 = 7 true. Response: “What is 7 × 8?”", tell="“Check with the 8s.”", reveals="Checks facts. Skip if overloaded.", tools=[MC]),
        N("In this problem we solve a 2-step problem.", "★★★ 5 × 8 = 40, 8 × 4 = 32, 40 + 32 = 72.", ["Step 1: 5 × 8 = 40.", "Step 2: 8 × 4 = 32.", "Step 3: 40 + 32 = 72."],
          "Frame: “First ___. Then ___.”", "Draw the boats on the grid.", "Only 1 kind of boat. Response: “Big AND small boats.”",
          tell="“Find each kind of boat. Then add.”", reveals="Solves a multi-step problem. Skip if overloaded.", tools=[AR(5)]),
    ],
    "exit": [
        N("In this problem we recall a fact and its inverse.", "48 and 6: 8 × 6 = 48, so 48 ÷ 8 = 6.", ["Double 4 × 6 = 24: 48.", "48 ÷ 8: 6 × 8 = 48, so 6."], "Read the question aloud.", "Read aloud.", "Writing 8 for 48 ÷ 8. Note it.",
          reveals="Recalls a fact and its inverse."),
        N("In this problem we use 10 × 8 = 80.", "72: 9 × 8 is 1 less 8 than 10 × 8.", ["1 less 8: 80 − 8."], "Read the question aloud.", "Read aloud.", "Writing 79 (took 1). Note it.", reveals="Derives a fact from a known one."),
    ],
})
finish36(L)


# ---------------- 26 Nov: visual / concrete support card on every problem, warm-up teacher wording + tools (def-only)
from lessons import _gd as _gd_s


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide") or ""
            ng = type(g)(g + _gd_s(support=s))
            if hasattr(g, "kw"): ng.kw = {**g.kw, "support": s}
            p["guide"] = ng


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd_s(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)


def _x8(n, word="towers"):
    return S([f"Make {n} cube towers of 8.", f"Count in 8s as you touch each tower: {', '.join(str(8 * i) for i in range(1, n + 1))}."],
             [f"Number line from 0: draw {n} jumps of 8.", f"Or draw {n} rows of 8 dots (an array).", f"{n} × 8 = {8 * n}."],
             f"“{n} groups of 8 is {8 * n}. Each 8 is double 4, so it is double {n} × 4 = {4 * n}.”", [AR(n), NL(n)])


def _d8(t):
    n = t // 8
    return S([f"Take {t} cubes. Snap them into towers of 8.", f"Count the towers: {n}."], [f"Number line 0 to {t}: jumps of 8. Count the jumps: {n}."],
             f"“{t} ÷ 8 asks how many 8s make {t}. {n} × 8 = {t}.”", [NL(n), AR(n)])


_add_support(L, {
    "prereq": [_x8(2), _d8(16),
               S(["Make 4 towers of 4 cubes. Count in 4s: 16."], ["Draw 4 rows of 4 dots."], "“4 groups of 4 is 16.”", [{"k": "array", "rows": 4, "cols": 4}])],
    "ido": [S(["Add a cube tower of 8 at a time. Say the total each time.", "8, 16, 24, 32 … 64."], ["Number line 0 to 64 in jumps of 8.", "Under the 4s track, double each 4s number."],
              "“Each step adds one more group of 8.”", [NL(8)]),
            S(["Make 3 rows of 8 counters.", "Turn the mat: 8 rows of 3.", "Split into rows: 24 ÷ 8 = 3; into columns: 24 ÷ 3 = 8."], ["Draw the 3 by 8 array. Write all 4 facts."],
              "“One array shows 2 × facts and 2 ÷ facts.”", [AR(3)]),
            S(["Make 5 towers of 8: 40.", "Add 2 more towers: 16 more.", "Count: 56."], ["Array: 5 rows of 8, then 2 more rows. 40 + 16 = 56."],
              "“7 eights is 5 eights and 2 eights.”", [AR(7), {"k": "numberline", "from": 0, "to": 56, "step": 8, "labels": "all", "jumps": [[0, 40, "5 × 8"], [40, 56, "2 × 8"]]}])],
    "wedo": [_x8(7),
             S(["Towers of 8: make 6 (48). Make towers until 56 (7). Snap 72 cubes into 8s (9)."], ["Use the 8s number line: 48, 56, 72 are at jumps 6, 7, 9."],
               "“Use the 8s to find the missing number.”", [MC, NL(9)]),
             _x8(5),
             S(["Make 32 cubes as towers of 4: 8 towers.", "Make 32 cubes as towers of 8: 4 towers."], ["Mark 32 on a 4s track and on the 8s track."],
               "“32 is 8 fours and 4 eights.”", [{"k": "array", "rows": 4, "cols": 8}, {"k": "array", "rows": 8, "cols": 4}])],
    "youdo": [S(["Start with 12 towers of 8 (96). Take away 1 tower at a time.", "Say the totals: 88, 80, 72, 64, 56, 48."], ["Number line: jump back 8 from 96."],
                "“Counting back takes away one 8 each time.”", [NL(12)]),
              S(["Make 4 towers of 8: 32. Make 8 towers of 8: 64."], ["Double the 4s: 4 × 4 = 16, so 4 × 8 = 32."], "“8s are double 4s.”", [AR(4), AR(8)]),
              _x8(4),
              S(["Snap 40 cubes into 8s: 5 towers.", "8 × ? = 80: make towers of 8 until 80: 10."], ["Number line in 8s: 40 at jump 5, 80 at jump 10."], "“Use the fact family.”", [NL(10), MC]),
              S(["Make 8 rows of 4 seeds (counters).", "Count in 4s or 8s: 32."], ["Draw 8 rows of 4 dots."], "“8 rows of 4 is the same as 4 rows of 8.”", [{"k": "array", "rows": 8, "cols": 4, "showTotal": True}]),
              S(["Snap 36, 48 and 60 cubes into towers of 8.", "Only 48 makes towers with none left: 6 towers."], ["Number line in 8s: 48 is on a jump; 36 and 60 are not."],
                "“A number in the 8s makes equal groups of 8.”", [NL(8)]),
              S(["Build each fact with towers of 8: 9 towers is 72; 8 towers is 64; 6 rows of 8 turned is 8 rows of 6."], ["Array 6 by 8: turn it to 8 by 6."],
                "“64 ÷ 8 = 8, so 7 is false.”", [AR(9), AR(8), AR(6)]),
              S(["Make 5 boats of 8 counters: 40.", "Make 8 boats of 4 counters: 32.", "Put them together: 72."], ["Bar model: 40 and 32 make 72."],
                "“Find each kind of boat, then add.”", [AR(5), {"k": "array", "rows": 8, "cols": 4}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [40, 32], "answer": 72}])],
    "exit": [_x8(6),
             S(["Make 10 towers of 8: 80.", "Take 1 tower away: 72."], ["Array: 10 rows of 8, cover 1 row."], "“9 eights is 1 eight less than 10 eights.”", [AR(9), AR(10)])],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply: 7 groups of 2.", steps=["Count in 2s 7 times.", "2, 4 … 14.", "Write 14."], point="7 × 2 is double 7.", ell="Frame: “7 groups of 2 is ___.”",
       tier2="Use 7 pairs of cubes.", watch="Writing 9. Response: “× means groups of.”", tools=[{"k": "equalgroups", "groups": 7, "each": 2, "total": 14}],
       support=S(["Make 7 pairs of cubes. Count in 2s."], ["Draw 7 pairs of dots."], "“Double 7 is 14.”", [{"k": "array", "rows": 7, "cols": 2}])),
    gd(intro="In this box we divide 40 by 10.", steps=["40 is 4 tens.", "How many 10s in 40? 4.", "Write 4."], point="40 ÷ 10 asks how many tens make 40.", ell="Frame: “There are ___ tens in 40.”",
       tier2="Use 4 rods.", watch="Writing 30. Response: “Divide, not take away.”", tools=[{"k": "bundles", "tens": 4, "ones": 0}],
       support=S(["Take 40 cubes as rods of 10. Count the rods: 4."], ["Number line: jumps of 10 to 40. Count the jumps."], "“4 tens make 40.”",
                 [{"k": "numberline", "from": 0, "to": 40, "step": 10, "labels": "all", "jumps": [[0, 10, ""], [10, 20, ""], [20, 30, ""], [30, 40, ""]]}])),
    gd(intro="In this box we multiply: 3 groups of 5.", steps=["Count in 5s 3 times.", "5, 10, 15.", "Write 15."], point="3 × 5 is 3 equal groups of 5.", ell="Frame: “3 groups of 5 is ___.”",
       tier2="Show 3 hands.", watch="Writing 8. Response: “× means groups of.”", tools=[{"k": "equalgroups", "groups": 3, "each": 5, "total": 15}],
       support=S(["Make 3 towers of 5 cubes. Count in 5s."], ["Draw 3 rows of 5 dots."], "“3 fives is 15.”", [{"k": "array", "rows": 3, "cols": 5}])),
    gd(intro="In this box we subtract 83 − 46.", steps=["83 − 40 = 43.", "43 − 3 = 40.", "40 − 3 = 37."], point="Taking 46 as 40, 3 and 3 uses 40 as a stop.",
       ell="Frame: “83 take away 46 is ___.”", tier2="Use base 10.", watch="Writing 43 (6 − 3). Response: “Can we take 6 ones from 3 ones?”",
       tools=[{"k": "column", "op": "-", "a": 83, "b": 46, "mode": "steps"}],
       support=S(["Build 83 with rods and cubes. Swap 1 rod for 10 cubes.", "Take away 4 rods and 6 cubes.", "Count: 37."], ["Number line: back 40, back 3, back 3."],
                 "“A ten can be split into 10 ones.”", [{"k": "numberline", "from": 30, "to": 85, "step": 5, "labels": "all", "jumps": [[83, 43, "−40"], [43, 40, "−3"], [40, 37, "−3"]]}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: The 8 times table is Grade 3 (3.OA.C.7)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 × 2 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'equalgroups', 'groups': 7, 'each': 2, 'total': 14}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 40 ÷ 10 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'bundles', 'tens': 4, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 5 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': 15}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 83 − 46 with your number cards.', choices=[36, 37, 38], answer=37, correct_when='Shows 37 (the number cards): 37'),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 2 × 8 with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'array', 'rows': 2, 'cols': 8, 'showTotal': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 16 ÷ 8 on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'array', 'rows': 2, 'cols': 8, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 4 with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'array', 'rows': 4, 'cols': 4}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me the missing numbers.', frame='The missing numbers are ___, ___, ___, ___.', correct_when='Says them (or points while the adult says them): 32, 40, 48, 56, 64', tool={'k': 'numberline', 'from': 0, 'to': 64, 'step': 8, 'labels': 'all', 'jumps': [[0, 8, ''], [8, 16, ''], [16, 24, ''], [24, 32, ''], [32, 40, ''], [40, 48, ''], [48, 56, ''], [56, 64, '']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 8 with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 (the number cards): 24. 24. 3. 8.', tool={'k': 'array', 'rows': 3, 'cols': 8, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 × 8 with your number cards.', choices=[55, 56, 57], answer=56, correct_when='Shows 56 (the number cards): 56', tool={'k': 'array', 'rows': 7, 'cols': 8, 'showTotal': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 × 8 with your number cards.', choices=[55, 56, 57], answer=56, correct_when='Shows 56 (the number cards): 56', tool={'k': 'numberline', 'from': 0, 'to': 56, 'step': 8, 'labels': 'all', 'jumps': [[0, 8, ''], [8, 16, ''], [16, 24, ''], [24, 32, ''], [32, 40, ''], [40, 48, ''], [48, 56, '']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 8 with your number cards.', choices=[47, 48, 49], answer=48, correct_when='Shows 48 (the number cards): 48. 7. 9.', tool={'k': 'multchart', 'col': 8}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 8 with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40 people', tool={'k': 'array', 'rows': 5, 'cols': 8, 'showTotal': True}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Khadija right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. 8 × 4 = 32 and 4 × 8 = 32.', tool={'k': 'multchart', 'col': 8}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [71, 72, 73], 'answer': 72, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [63, 64, 65], 'answer': 64, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [55, 56, 57], 'answer': 56, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [47, 48, 49], 'answer': 48, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 72, 64, 56, 48', tool={'k': 'numberline', 'from': 0, 'to': 96, 'step': 8, 'labels': 'all', 'jumps': [[0, 8, ''], [8, 16, ''], [16, 24, ''], [24, 32, ''], [32, 40, ''], [40, 48, ''], [48, 56, ''], [56, 64, ''], [64, 72, ''], [72, 80, ''], [80, 88, ''], [88, 96, '']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 8 with your number cards.', choices=[31, 32, 33], answer=32, correct_when='Shows 32 (the number cards): 32. 64.', tool={'k': 'multchart', 'col': 8}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 8 with your number cards.', choices=[31, 32, 33], answer=32, correct_when='Shows 32 (the number cards): 32', tool={'k': 'array', 'rows': 4, 'cols': 8, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': '40 and ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 40. 10.', tool={'k': 'multchart', 'col': 8}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 × 4 with your number cards.', choices=[31, 32, 33], answer=32, correct_when='Shows 32 (the number cards): 32 seeds', tool={'k': 'array', 'rows': 8, 'cols': 4, 'showTotal': True}),
        dict(mode='tap', card='number', prompt='Point to the right answer.', choices=[36, 48, 60], answer=48, correct_when='Points to or taps 48: b) 48', tool={'k': 'multchart', 'col': 8}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. False (64 ÷ 8 = 8). True.', tool={'k': 'multchart', 'col': 8}),
        dict(mode='hold_up', card='number', prompt='Show how many people with your number cards.', choices=[71, 72, 73], answer=72, correct_when='Shows 72 people after the steps: 5 × 8 = 40; 8 × 4 = 32; 40 + 32 = 72 people', tool={'k': 'array', 'rows': 5, 'cols': 8, 'showTotal': True}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 × 6 with your number cards.', choices=[47, 48, 49], answer=48, correct_when='Shows 48 (the number cards): 48. 6.'),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 72. 1 less 8: 80 − 8 = 72.'),
    ],
})
