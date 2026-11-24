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
    Wm(wq("Count in 5s.", None, "5, 10, 15, {B}"), "20", "Count in 5s: 5, 10, 15, ___", "Counting", "last month"),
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
        dict(prompt="Kim is 7 years old. Gran is 10 times as old. How old is Gran?", svg=bar10(7, whole=""), work=fr("7 × 10 = {B}"), a="70 years old",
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
        dict(wide=True, prompt="Kim is 6. Gran is 10 times as old. How old is Gran?", work=fr("6 × 10 = {B}"), a="60 years old"),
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
    gate="if a student cannot count in 10s to 100, stop: run the TA pre-teach (count rods in 10s on a hundred square).",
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
          stuck="Gate: if equal groups are not secure, run the TA pre-teach first.", tools=[{"k": "equalgroups", "groups": 2, "each": 5}]),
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
        N("In this problem Gran is 10 times as old as Kim.", "10 times as old means 10 groups of 7. That is the same as 7 groups of 10: 70.",
          ["Kim is 7.", "10 times means × 10.", "7 × 10 = 70."], "Pre-teach “10 times as old”. Frame: “Gran is 70 years old.”",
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
        N("In this problem Gran is 10 times as old.", "6 × 10 = 60.", ["6 groups of 10.", "Write 60."], "Read the question aloud.", "Read aloud.",
          "Writing 16. Note it for tomorrow.", reveals="Understands “10 times as old”."),
    ],
})
