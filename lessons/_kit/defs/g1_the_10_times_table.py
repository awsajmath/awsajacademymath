"""Grade 1 · The 10 times-table.
Sources: WRM Y2 Spring Block 2 (Multiplication and division) Step 13 teaching slides, worksheet, answers, true or false,
TA pre-teach and its Guide D teaching guide (Curriculum Hub). Pictures redrawn: jars of 10 cookies, tens rods, bar
models of 10s and a number line counting in 10s. CCSS test formats added: 3-option multiple choice, true or false,
"circle all". Year build yb19 (24 Nov)."""
from defs._yb19 import (gd, N, attach, finish_warm, guide, vis, big, fr, frs, wq, Wm, calc, TF, choices,
                        jars, rods, bar10, tens_line, num_row)
from defs.g1_unit_fractions import hexagon

WARM4 = [
    calc("9 + 6 =", "15", "Addition", "fluency"),
    Wm(big("Double 7 = {B}"), "14", "Double 7 = ___", "Doubling", "last week"),
    Wm(wq("Count in 5s.", None, "10, 15, {B}"), "20", "Count in 5s: 10, 15, ___", "Counting", "last month"),
    Wm(wq("How many sides?", hexagon(48), "{B}"), "6", "How many sides does the shape have?", "Shape", "last term"),
]

L = dict(
    id="G1_The_10_times_table", warm_h=30, check_h=46,
    tools=["multchart", "numberline", "equalgroups", "barmodel", "hundred"],
    grade="Grade 1",
    title="The 10 times-table",
    ican="I can use the 10 times-table.",
    ccss="2.NBT.A.2, 3.OA.C.7",
    wrm="WRM Year 2 · Spring Block 2 · Step 13",
    prereq=[
        dict(q=wq("Count in 10s.", None, "10, 20, 30, {B}"), a="40", slide="Count in 10s: 10, 20, 30, ___"),
        dict(q=wq("How many cubes?", rods(3), "{B}"), a="30", slide="3 rods of 10. How many cubes?"),
        dict(q=wq("2 jars. 5 in each jar.", jars(2, per=5), "2 × 5 = {B}"), a="10", slide="2 jars, 5 in each. 2 × 5 = ___"),
    ],
    intro=dict(
        vocab=[("times-table", "facts in order"), ("equal groups", "groups the same size"), ("multiply", "add equal groups")],
        svg=jars(3),
        rule="3 jars of 10: 3 × 10 = 30. Count in 10s: 10, 20, 30.",
        stem="There are ___ groups of 10. ___ × 10 = ___.",
    ),
    ido=[
        dict(prompt="How many cookies are there?", svg=jars(6), work=frs("{S} × 10 = {B}"), a="6 × 10 = 60. There are 60 cookies.",
             notes="6 jars. 10 in each jar. Count in 10s, 1 finger for each jar: 10, 20, 30, 40, 50, 60. 6 × 10 = 60."),
        dict(prompt="Write the multiplication fact.", svg=bar10(4, whole=40), work=fr("{S} × {S} = {B}"), a="4 × 10 = 40",
             notes="Count the parts: 4. Each part is 10. 4 groups of 10: 4 × 10 = 40. The whole is 40."),
        dict(prompt="Complete the number line.", svg=tens_line(7, blanks=(3, 4, 5, 6)), work=fr("7 × 10 = {B}"), a="30, 40, 50, 60. 7 × 10 = 70.",
             notes="Each jump is 10. Count the jumps: 7. The numbers end in 0. 7 jumps of 10 land on 70."),
    ],
    wedo=[
        dict(prompt="How many cubes?", svg=rods(5), work=fr("5 × 10 = {B}"), a="50", notes="5 rods of 10. Count in 10s: 50."),
        dict(prompt="Complete the bar model.", svg=bar10(7, whole=None), work=fr("7 × 10 = {B}"), a="70 (the whole is 70)",
             notes="7 parts of 10. Count in 10s: 70. Write 70 at the top."),
        dict(prompt="Find the missing number.", work=big("{B} × 10 = 80"), a="8", notes="How many 10s make 80? Count in 10s to 80: 8 tens."),
        dict(prompt="Khadija is 7 years old. Grandma is 10 times as old. How old is Grandma?", svg=bar10(7, whole=""), work=fr("7 × 10 = {B}"), a="70 years old",
             notes="10 times as old means 10 groups of 7, or 7 groups of 10. 7 × 10 = 70."),
    ],
    youdo=[
        dict(stars=1, prompt="How many cookies are there?", svg=jars(3), work=fr("3 × 10 = {B}"), a="30"),
        dict(stars=1, prompt="Work it out.", work=big("2 × 10 = {B}"), a="20", calc=True),
        dict(stars=1, prompt="Complete the bar model.", svg=bar10(5, whole=None), work=fr("5 × 10 = {B}"), a="50 (the whole is 50)"),
        dict(stars=2, prompt="Fill in the missing numbers.", svg=tens_line(6, blanks=(2, 4, 5)), a="20, 40, 50"),
        dict(stars=2, prompt="What is 9 × 10? Circle.", work=choices(["19", "90", "910"]), a="90"),
        dict(stars=2, prompt="True or false? 10 × 0 = 10", work=TF, a="False. 0 groups of 10 is 0."),
        dict(stars=3, prompt="Circle all the numbers in the 10 times-table.", svg=num_row([35, 40, 70, 15, 100, 64]), a="40, 70 and 100"),
        dict(stars=3, prompt="Ali has 3 bags of 10 pens. Sara has 2 bags of 10 pens. How many pens altogether?",
             work=frs("3 × 10 = {B}", "2 × 10 = {B}", "{B} + {B} = {B}"), a="30 + 20 = 50 pens", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="How many cookies are there?", svg=jars(4), work=fr("4 × 10 = {B}"), a="40"),
        dict(wide=True, prompt="Khadija is 6. Grandma is 10 times as old. How old is Grandma?", work=fr("6 × 10 = {B}"), a="60 years old"),
    ],
)
L["student_intro"] = "In this lesson we will use the 10 times-table. We will count in 10s to find the answer."
finish_warm(L, WARM4, "Use cubes for 9 + 6; build double 7 with 2 towers; count in 5s on fingers; count the sides with a counter.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 2 · Step 13 · The 10 times-table"
L["guide_url"] = "https://drive.google.com/file/d/1awOOhPgSxPkgn2Dz_K6e4xeL7ZwlMrFm/view"
L["guide"] = guide(
    one="Every fact in the 10 times-table is equal groups of 10, so we count in 10s: “There are ___ groups of 10. ___ × 10 = ___.”",
    dnm="the number of groups is the number of tens: 6 groups of 10 is 6 tens, 60. Every answer ends in 0.",
    model="Jars of 10 cookies, tens rods, a bar model of 10s and a number line with jumps of 10.",
    avoid="“Just add a zero”: say “6 tens is 60”. Counting in 1s inside each jar.",
    strands=["addition (fluency)", "doubling (last week)", "counting (last month)", "shape (last term)"],
    checks=["Count in 10s: 10, 20, 30, 40.", "3 rods of 10 = 30.", "2 × 5 = 10 (equal groups)."],
    gate="if a student cannot count in 10s to 100, stop: run the instructional assistant pre-teach (count rods in 10s on a hundred square).",
    vocab=[("times-table", "facts in order"), ("equal groups", "groups the same size"), ("multiply", "add equal groups")],
    words=["“How many groups? How many in each group?”", "“Count in 10s.”", "“___ groups of 10 is ___ tens.”", "“What do you notice about the answers?”"],
    routine="Count the groups, say “10 in each”, count in 10s, write the fact.",
    route=["Count the jars: 6.", "Say “10 in each jar”.", "Count in 10s: 10 to 60.", "Write 6 × 10 = 60.", "Bar model and number line: the same idea."],
    ido_watch=["<b>Writes 6 × 10 = 16:</b> “6 groups of 10, not 6 and 10 more.”", "<b>Counts each cookie:</b> “Each jar has 10. Count in 10s.”"],
    talk="Partner A points to each group, partner B counts in 10s. Swap and say the fact together.",
    wedo_watch=["<b>Missing factor 8 × 10 = 80 written as 80:</b> “How many 10s make 80?”", "<b>10 times as old = 17:</b> “10 groups of 7.”"],
    stuck="Give real tens rods: one rod for each group, count in 10s along the rods.",
    indep="Check every student's first ★ problem within 2 minutes. Keep tens rods and a hundred square on the tables. Read each question aloud.",
    skip="Protect: count groups of 10 and write the fact. Leave the ★★★ “circle all” and the two-step bag problem until the facts are secure.",
    exits=["4 × 10 = 40: counts equal groups of 10.", "6 × 10 = 60: uses “10 times as old”."],
    show="Show 5 rods. “How many cubes? How do you know?” (5 tens is 50: 10, 20, 30, 40, 50.)",
    stems="“There are ___ groups of 10.” “___ × 10 = ___.” “The answers end in 0 because we count in 10s.”",
    support="Tens rods, jars or cups of 10 counters, a hundred square and number lines in 10s on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: times-table, equal groups, multiply.",
                      point="Multiply means add equal groups. In the 10 times-table every group has 10, so we count in 10s.",
                      ell="Hold up 3 cups of 10 counters: “equal groups”. Point to each cup and count in 10s. Students echo “3 times 10 is 30”.",
                      student="“There are 3 groups of 10. 3 × 10 = 30.” Choral, partner, alone.",
                      tier2="Build each group with a tens rod before writing. The rods show why 3 × 10 is 3 tens.")

EG = lambda g: {"k": "equalgroups", "groups": g, "each": 10, "item": "cookies"}
NL = lambda n: {"k": "numberline", "from": 0, "to": n * 10, "step": 10, "labels": "all", "jumps": [[i * 10, i * 10 + 10, "+10"] for i in range(n)]}
MC = {"k": "multchart", "col": 10}
attach(L, {
    "prereq": [
        N("In this problem we count in 10s.", "Each step adds 1 ten: 30 and 10 more is 40.", ["Say 10, 20, 30.", "Add 1 ten.", "Write 40."],
          "Count in 10s together with hand claps.", "Count rods on a hundred square.", "Writing 31. Response: “We count in 10s, not 1s.”",
          tools=[{"k": "hundred", "multiples": 10}]),
        N("In this problem we count rods of 10.", "Each rod is 1 ten. 3 rods are 3 tens: 30.", ["Count the rods: 3.", "Count in 10s: 10, 20, 30.", "Write 30."],
          "Frame: “3 tens is 30.”", "Touch each rod as you count.", "Writing 3. Response: “How many cubes in 1 rod?”", tools=[{"k": "bundles", "tens": 3, "ones": 0}]),
        N("In this problem we use equal groups.", "2 groups of 5 is 10: 5, 10.", ["Count the jars: 2.", "5 in each.", "Count in 5s: 5, 10."],
          "Frame: “2 groups of 5 is 10.”", "Put 5 counters in each of 2 cups.", "Writing 7 (2 + 5). Response: “2 groups OF 5.”",
          stuck="Gate: if equal groups are not secure, run the instructional assistant pre-teach first.", tools=[{"k": "equalgroups", "groups": 2, "each": 5}]),
    ],
    "ido": [
        N("In this problem we count jars of cookies.", "6 jars of 10 is 6 tens, so 60.", ["Count the jars: 6.", "10 in each jar.", "Count in 10s to 60.", "Write 6 × 10 = 60."],
          "Say “6 times 10”. Frame: “There are 60 cookies.”", "Put up 1 finger for each jar as you count in 10s.", "Writing 16. Response: “6 groups OF 10.”",
          say="“There are 6 groups of 10. 6 × 10 = 60.”", student="“6 × 10 = 60.”", tools=[EG(6), MC]),
        N("In this problem we read a bar model.", "4 parts of 10 make the whole, 40.", ["Count the parts: 4.", "Each part is 10.", "4 × 10 = 40.", "Check: the whole is 40."],
          "Point to 1 part: “10”. Point to the top: “the whole”.", "Lay 4 rods under the bar.", "Writing 10 × 10. Response: “How many parts?”",
          student="“4 × 10 = 40.”", tools=[{"k": "barmodel", "mode": "equal", "groups": 4, "each": 10, "total": 40}]),
        N("In this problem we count on a number line.", "Each jump is 10, so the numbers are the 10 times-table.", ["Start at 0.", "Jump 10 each time.", "Write 30, 40, 50, 60.", "7 jumps: 70."],
          "Frame: “7 jumps of 10 is 70.”", "Count the jumps with a finger.", "Writing 31, 32. Response: “Each jump is 10.”", student="“7 × 10 = 70.”", tools=[NL(7)]),
    ],
    "wedo": [
        N("In this problem we count rods.", "5 rods are 5 tens: 50.", ["Count the rods: 5.", "Count in 10s.", "50."], "Partner A counts, partner B writes.",
          "Use real rods.", "Writing 15. Response: “5 rods of 10.”", tools=[{"k": "bundles", "tens": 5, "ones": 0}]),
        N("In this problem we find the whole of a bar.", "7 parts of 10 make 70.", ["Count the parts: 7.", "Count in 10s.", "Write 70 at the top."],
          "Frame: “The whole is 70.”", "Touch each part and count.", "Writing 17. Response: “Each part is 10.”",
          tools=[{"k": "barmodel", "mode": "equal", "groups": 7, "each": 10, "total": "?"}]),
        N("In this problem we find how many 10s.", "80 is 8 tens, so 8 × 10 = 80.", ["Count in 10s to 80.", "Count your fingers: 8.", "Write 8."],
          "Frame: “8 tens make 80.”", "Count rods until you reach 80.", "Writing 80 or 70. Response: “How many 10s?”", tools=[NL(8), MC]),
        N("In this problem Grandma is 10 times as old as Khadija.", "10 times as old means 10 groups of 7. That is the same as 7 groups of 10: 70.",
          ["Khadija is 7.", "10 times means × 10.", "7 × 10 = 70."], "Pre-teach “10 times as old”. Frame: “Grandma is 70 years old.”",
          "Show 7 rods: 7 groups of 10.", "Writing 17 (adding 10). Response: “10 times, not 10 more.”", tools=[{"k": "barmodel", "mode": "equal", "groups": 7, "each": 10}]),
    ],
    "youdo": [
        N("In this problem we count jars.", "3 jars of 10: 30.", ["Count the jars: 3.", "Count in 10s.", "Write 30."], "Frame: “3 × 10 = 30.”",
          "1 finger for each jar.", "Writing 13. Response: “3 groups of 10.”", tell="“Count in 10s, not 1s.”", tools=[EG(3)]),
        N("In this problem we work out 2 × 10.", "2 groups of 10 is 2 tens: 20.", ["Say 2 tens.", "Count 10, 20.", "Write 20."], "Say “2 times 10”.",
          "Use 2 rods.", "Writing 12. Response: “2 tens.”", tell="“2 groups of 10.”", tools=[MC]),
        N("In this problem we find the whole of a bar.", "5 parts of 10: 50.", ["Count the parts: 5.", "Count in 10s.", "Write 50."], "Frame: “The whole is 50.”",
          "Lay 5 rods under the bar.", "Writing 15. Response: “Each part is 10.”", tell="“Count every part.”",
          tools=[{"k": "barmodel", "mode": "equal", "groups": 5, "each": 10, "total": "?"}]),
        N("In this problem we fill a number line.", "The jumps are 10, so the missing numbers are 20, 40, 50.", ["Count in 10s from 0.", "Write 20.", "Write 40 and 50."],
          "Read the numbers aloud.", "Point to each jump as you count.", "Writing 21. Response: “Each jump is 10.”", tell="“Say the numbers as you jump.”", tools=[NL(6)]),
        N("In this problem we choose 9 × 10.", "9 groups of 10 is 9 tens: 90.", ["Count in 10s 9 times.", "90.", "Circle 90."], "Read each choice aloud.",
          "Count 9 rods.", "Circling 19 (9 + 10). Response: “9 GROUPS of 10.”", tell="“Work it out first. Then circle.”", tools=[MC]),
        N("In this problem we check 10 × 0.", "0 groups of 10 is nothing: 0. So 10 is false.", ["0 groups.", "Nothing to count: 0.", "Circle false."],
          "Frame: “It is false because 0 groups is 0.”", "Show 0 cups: nothing.", "Circling true. Response: “How many groups?”", tell="“0 groups means nothing.”",
          tools=[{"k": "equalgroups", "groups": 0, "each": 10}]),
        N("In this problem we find 10 times-table numbers.", "10 times-table numbers end in 0: 40, 70, 100.", ["Look at the ones digit.", "Is it 0?", "Circle 40, 70 and 100."],
          "Frame: “It ends in 0.”", "Check each number on a hundred square.", "Missing 100. Response: “10 × 10 = 100.”", tell="“Look at the last digit.”",
          reveals="Sees the pattern of the 10s. Skip if overloaded.", tools=[{"k": "hundred", "multiples": 10}]),
        N("In this problem we add 2 groups of bags.", "Two steps: 3 bags of 10 is 30, 2 bags is 20, then add: 50.",
          ["Ali: 3 × 10 = 30.", "Sara: 2 × 10 = 20.", "30 + 20 = 50."], "Pre-teach “altogether”. Frame: “There are 50 pens altogether.”",
          "Use 5 rods: 3 for Ali, 2 for Sara.", "Stopping at 30. Response: “What about Sara's pens?”", tell="“Find Ali's pens. Then Sara's. Then add.”",
          reveals="Plans 2 steps. Skip if overloaded.", tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [30, 20]}]),
    ],
    "exit": [
        N("In this problem we count jars of 10.", "4 jars of 10: 40.", ["Count the jars.", "Count in 10s.", "Write 40."], "Read the question aloud.", "Read aloud.",
          "Writing 14. Note it; do not correct now.", reveals="Counts groups of 10."),
        N("In this problem Grandma is 10 times as old.", "6 × 10 = 60.", ["6 groups of 10.", "Write 60."], "Read the question aloud.", "Read aloud.",
          "Writing 16. Note it for tomorrow.", reveals="Understands “10 times as old”."),
    ],
})


# ---- 27 Nov (content gaps): Visual / concrete support and tools on every problem, warm-up box notes
from defs._gapg1 import S, add_support, warm_guides, W, TF, NL, BUN, HUND, EQG, MULT, BARPW, SH2  # noqa: E402
_J10 = lambda n: NL(0, max(n, 10), *[[i, i + 10, "+10"] for i in range(0, n, 10)], step=10, labels="all")
_EQB = lambda g: {"k": "barmodel", "mode": "equal", "groups": g, "each": 10, "total": "?", "answer": g * 10}


def _t10(g, thing="cubes", say=None):
    return S([f"Make {g} rods of 10 {thing} (or {g} bags of 10).", f"Count in 10s: {', '.join(str(10 * i) for i in range(1, g + 1))}." if g else "There are no groups: 0.",
              f"{g} groups of 10 is {10 * g}."], [f"Draw {g} sticks of 10.", f"Jump in 10s on a number line to {10 * g}."],
             say or f"“{g} × 10 = {10 * g}. {g} groups of 10.”", [EQG(g, 10, total=10 * g), _J10(10 * g), MULT(10, g)])


add_support(L, {
    "prereq": [
        S(["Put out rods one at a time.", "Count in 10s: 10, 20, 30, 40."], ["Draw a number line in 10s.", "Fill in 40."], "“10 more each time.”", [_J10(40), HUND(multiples=10)]),
        S(["Put out 3 rods.", "Count in 10s: 10, 20, 30."], ["Draw 3 sticks of 10."], "“3 rods of 10 is 30 cubes.”", [BUN(30), EQG(3, 10, total=30)]),
        S(["Put 5 counters in each of 2 jars (cups).", "Count: 5, 10."], ["Draw 2 jars with 5 dots in each.", "Count in 5s."], "“2 groups of 5 is 10.”", [EQG(2, 5, total=10)]),
    ],
    "ido": [
        _t10(6, "cookies (counters)", "“6 plates of 10: 6 × 10 = 60.”"),
        _t10(4, say="“4 groups of 10: 4 × 10 = 40.”"),
        _t10(7),
    ],
    "wedo": [
        _t10(5),
        _t10(7, say="“7 groups of 10. The whole is 70.”"),
        S(["Count out rods in 10s until you reach 80.", "Count the rods: 8."], ["Draw jumps of 10 from 0 to 80.", "Count the jumps: 8."], "“8 groups of 10 make 80.”", [_J10(80), MULT(10, 8)]),
        S(["Make Khadija's age: 7 cubes.", "10 times as old: 7 rods of 10.", "Count in 10s: 70."], ["Draw 7 sticks of 10.", "Count in 10s: 70."], "“10 times as old: 7 × 10 = 70.”", [_EQB(7), _J10(70)]),
    ],
    "youdo": [
        _t10(3, "cookies (counters)"),
        _t10(2),
        _t10(5, say="“5 groups of 10. The whole is 50.”"),
        S(["Make a floor number line in 10s.", "Jump 10 at a time. Say each number.", "Fill the gaps: 20, 40, 50."], ["Draw jumps of 10 from 0 to 60."], "“10 more each time.”", [_J10(60), HUND(multiples=10)]),
        _t10(9, say="“9 × 10 is 9 tens: 90.”"),
        S(["Put out 0 bags of 10.", "How many cubes? None: 0."], ["Draw 0 groups.", "There is nothing to count."], "“0 groups of 10 is 0. False.”", [EQG(0, 10, total=0), MULT(10)]),
        S(["Shade the 10s on a hundred square: 10, 20, 30 ...", "Find each number. Is it shaded?", "40, 70 and 100 are."], ["Look at the ones digit.", "The 10 times-table ends in 0."],
          "“Numbers in the 10 times-table end in 0.”", [HUND([40, 70, 100], multiples=10)]),
        S(["Make Ali's 3 bags of 10: 30.", "Make Sara's 2 bags of 10: 20.", "Count all the bags in 10s: 50."], ["Draw 3 sticks and 2 sticks.", "Count in 10s: 50."],
          "“3 tens and 2 tens is 5 tens: 50.”", [BARPW("?", [30, 20], "pens"), EQG(5, 10, total=50)]),
    ],
    "exit": [
        _t10(4, "cookies (counters)"),
        S(["Make Khadija's age: 6 cubes.", "10 times as old: 6 rods of 10.", "Count in 10s: 60."], ["Draw 6 sticks of 10.", "Count in 10s: 60."], "“6 × 10 = 60.”", [_EQB(6), _J10(60)]),
    ],
})

warm_guides(L, [
    W("In this box we add 9 and 6.", ["Show 9 on a ten frame.", "Move 1 from the 6 to fill it.", "10 and 5 is 15."], "Make 10 first: 6 is 1 and 5.",
      "Frame: “9 + 6 = ___.”", "Use two ten frames.", "Writing 14 or 16. Response: “Fill the frame. How many are left?”", [TF(9, 6)],
      S(["Put 9 and 6 counters on two ten frames.", "Move 1 to fill the first frame.", "10 and 5 is 15."], ["Draw a number line 0 to 20.", "Jump 1 to 10, then 5 more."],
        "“Make 10. 10 and 5 is 15.”", [TF(9, 6), NL(0, 20, [9, 10, "+1"], [10, 15, "+5"])])),
    W("In this box we double 7.", ["Double means 2 of the same.", "7 + 7.", "Write 14."], "Double 7 is 7 + 7 = 14.",
      "Frame: “Double 7 is ___.”", "Put 7 counters on each ten frame.", "Writing 77 or 9. Response: “Show 7 and 7 more. Count them.”", [TF(7, 7)],
      S(["Put 7 counters on each ten frame.", "Move 3 to fill the first frame: 10 and 4."], ["Draw 2 groups of 7 dots.", "Count: 14."], "“7 and 7 is 14.”", [TF(7, 7), EQG(2, 7, total=14)])),
    W("In this box we count in 5s.", ["Say 10, 15.", "Add 5 each time.", "Next is 20."], "Counting in 5s: 5 more each time.",
      "Frame: “After 15 comes ___.”", "Count fingers on hands: 5 each.", "Writing 16. Response: “We count in 5s.”", [NL(0, 25, [10, 15, "+5"], [15, 20, "+5"], step=5, labels="all")],
      S(["Hold up hands: count in 5s from 10.", "15, 20."], ["Draw jumps of 5 on a number line."], "“5 more each time.”", [HUND([5, 10, 15, 20])])),
    W("In this box we count the sides.", ["Put a finger on one side.", "Count each side as you go around: 6.", "Write 6."], "This shape (a hexagon) has 6 sides.",
      "Frame: “The shape has ___ sides.”", "Trace each side with a finger.", "Counting a side twice. Response: “Start at the dot. Stop when you get back.”", [SH2("hexagon", show=["sides"])],
      S(["Give a card hexagon.", "Lay a straw on each side. Count the straws: 6."], ["Mark each side on the picture.", "Count the marks."], "“6 sides.”", [SH2("hexagon", show=["sides"])])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Times tables are Grade 3 (3.OA.C.7)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 6 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 9, 'frames': 2, 'count2': 6}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'tenframe', 'count': 7, 'frames': 2, 'count2': 7}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[15, 20, 25], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'numberline', 'from': 0, 'to': 25, 'step': 5, 'labels': 'all', 'jumps': [[10, 15, '+5'], [15, 20, '+5']]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'shapes2d', 'shapes': ['hexagon'], 'show': ['sides']}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'hundred', 'multiples': 10}),
        dict(mode='hold_up', card='number', prompt='Show how many cubes with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 2 × 5 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'equalgroups', 'groups': 2, 'each': 5}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ × 10 = ___', correct_when='Says 6, 10, 60 and 60 (or holds up the cards): 6 × 10 = 60. There are 60 cookies.', tool={'k': 'equalgroups', 'groups': 6, 'each': 10, 'item': 'cookies'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 × ___ = ...', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': '4 × 10 = ___.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}], correct_when='Says 4, 10 and 40 (or holds up the cards): 4 × 10 = 40', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 4, 'each': 10, 'total': 40}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[69, 70, 71], answer=70, correct_when='Points to or taps 70: 30, 40, 50, 60. 7 × 10 = 70.', tool={'k': 'numberline', 'from': 0, 'to': 70, 'step': 10, 'labels': 'all', 'jumps': [[0, 10, '+10'], [10, 20, '+10'], [20, 30, '+10'], [30, 40, '+10'], [40, 50, '+10'], [50, 60, '+10'], [60, 70, '+10']]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show how many cubes with your number cards.', choices=[49, 50, 51], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 × 10 with your number cards.', choices=[69, 70, 71], answer=70, correct_when='Shows 70 (the number cards): 70 (the whole is 70)', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 7, 'each': 10, 'total': '?'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numberline', 'from': 0, 'to': 80, 'step': 10, 'labels': 'all', 'jumps': [[0, 10, '+10'], [10, 20, '+10'], [20, 30, '+10'], [30, 40, '+10'], [40, 50, '+10'], [50, 60, '+10'], [60, 70, '+10'], [70, 80, '+10']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 × 10 with your number cards.', choices=[69, 70, 71], answer=70, correct_when='Shows 70 (the number cards): 70 years old', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 7, 'each': 10}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show how many cookies with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'equalgroups', 'groups': 3, 'each': 10, 'item': 'cookies'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 2 × 10 with your number cards.', choices=[19, 20, 21], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'multchart', 'col': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 10 with your number cards.', choices=[49, 50, 51], answer=50, correct_when='Shows 50 (the number cards): 50 (the whole is 50)', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 5, 'each': 10, 'total': '?'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}], correct_when='Says 20, 40 and 50 (or holds up the cards): 20, 40, 50', tool={'k': 'numberline', 'from': 0, 'to': 60, 'step': 10, 'labels': 'all', 'jumps': [[0, 10, '+10'], [10, 20, '+10'], [20, 30, '+10'], [30, 40, '+10'], [40, 50, '+10'], [50, 60, '+10']]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[19, 90, 910], answer=90, correct_when='Points to or taps 90: 90', tool={'k': 'multchart', 'col': 10}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 0 groups of 10 is 0.', tool={'k': 'equalgroups', 'groups': 0, 'each': 10}),
        dict(mode='point', prompt='Point to all the numbers in the 10 times-table.', correct_when='Points to 40, 70 and 100', tool={'k': 'hundred', 'multiples': 10}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='3 × 10 = ___, 2 × 10 = ___, ___ + ___ = ___', correct_when='Says 30, 20 and 50 (or holds up the cards): 30 + 20 = 50 pens', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [30, 20]}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show how many cookies with your number cards.', choices=[39, 40, 41], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'equalgroups', 'groups': 4, 'each': 10, 'total': 40}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 10 with your number cards.', choices=[59, 60, 61], answer=60, correct_when='Shows 60 (the number cards): 60 years old', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 6, 'each': 10, 'total': '?', 'answer': 60}),
    ],
})
