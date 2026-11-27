"""G2 · Related calculations.
Sources: WRM Y3 Spring Block 1 (Multiplication and division B) Step 2 teaching slides, worksheet, answers, true or
false and its Guide D teaching guide (Curriculum Hub). A known fact gives a related fact 10 times bigger: 3 × 2 = 6, so
3 × 20 = 60, because 3 groups of 2 TENS are 6 tens. The same for division: 14 ÷ 2 = 7, so 140 ÷ 2 = 70 (14 tens ÷ 2 =
7 tens). Base 10 ones and tens in equal groups show why. Never "add a zero". Test formats practiced: circle 1 answer,
true or false, Explain, a 2-step word problem with its own working grid (work=True). Year build yb62."""
from lessons import yes_no, lines
from defs._yb43 import N, attach, finish_warm, guide, gd, fr, frs, wq, Wm, calc, mc, big, finish36
from defs._yb40 import tf_rows
from defs._yb62 import b10_groups, gurl

WARM4 = [
    calc("4 × 8 =", "32", "Multiply", "fluency"),
    calc("56 ÷ 8 =", "7", "Divide", "last week"),
    Wm(big("10 tens = {B}"), "100", "10 tens = ___", "Place value", "last month"),
    calc("150 + 70 =", "220", "Add", "last term"),
]

L = dict(
    id="G2_Related_calculations", warm_h=30, check_h=46,
    tools=["bundles", "equalgroups", "pvchart", "multchart"],
    grade="Grade 2",
    title="Related calculations",
    ican="I can use a fact I know to multiply and divide tens. 3 × 2 = 6, so 3 × 20 = 60.",
    ccss="3.NBT.A.3, 3.OA.B.5",
    wrm="WRM Year 3 · Spring Block 1 · Step 2",
    prereq=[
        dict(q=big("6 tens = {B}"), a="60", slide="6 tens = ___"),
        dict(q='<p class="big">4 × 3 =</p>', a="12", slide="4 × 3 = ___", calc=True),
        dict(q='<p class="big">15 ÷ 5 =</p>', a="3", slide="15 ÷ 5 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("related", "linked: one fact helps with another"), ("tens", "groups of 10"), ("10 times bigger", "each one becomes 10 of them")],
        svg=b10_groups(3, 2, tens=True, s=16),
        rule="3 × 2 = 6. 3 groups of 2 tens are 6 tens. 6 tens = 60. So 3 × 20 = 60.",
        stem="I know ___ × ___ = ___, so ___ × ___ = ___.",
    ),
    ido=[
        dict(prompt="Complete.", svg=b10_groups(3, 2, s=24), work=frs("3 × 2 = {B}"), a="6",
             notes="3 groups of 2 ones: 6 ones."),
        dict(prompt="Complete.", svg=b10_groups(3, 2, tens=True, s=16), work=frs("3 × 2 tens = {B} tens", "3 × 20 = {B}"), a="6. 60.",
             notes="The same picture with tens: 3 groups of 2 tens are 6 tens. 6 tens = 60."),
        dict(prompt="Use the fact to divide.", work=frs("14 ÷ 2 = 7", "14 tens ÷ 2 = {B} tens", "140 ÷ 2 = {B}"), a="7. 70.",
             notes="14 tens shared into 2 is 7 tens. 7 tens = 70."),
    ],
    wedo=[
        dict(prompt="Complete.", svg=b10_groups(4, 3, tens=True, s=14, per_row=2), work=frs("4 × 3 = {B}", "4 × 30 = {B}"), a="12. 120."),
        dict(calc=False, prompt="Dora knows 5 × 7 = 35. Use it. Complete.", work=frs("5 × 70 = {B}", "350 ÷ 5 = {B}", "350 ÷ 7 = {B}"), a="350. 70. 50."),
        dict(prompt="Tiny says: “3 × 20 = 6 because 3 × 2 = 6.” Is Tiny right? Explain.", work=yes_no() + lines(1),
             a="No. 3 × 2 tens = 6 tens = 60."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg=b10_groups(2, 4, tens=True, s=14), work=frs("2 × 4 = {B}", "2 × 40 = {B}"), a="8. 80."),
        dict(stars=1, calc=False, prompt="Complete.", work=frs("5 × 2 = {B}", "5 × 20 = {B}"), a="10. 100."),
        dict(stars=1, calc=False, prompt="Complete.", work=frs("8 ÷ 2 = {B}", "80 ÷ 2 = {B}"), a="4. 40."),
        dict(stars=2, calc=False, prompt="Complete.", work=frs("6 × 3 = {B}", "6 × 30 = {B}"), a="18. 180."),
        dict(stars=2, prompt="4 × 8 = 32. Which is 4 × 80? Circle 1.", work=mc(["32", "84", "320"]), a="c) 320"),
        dict(stars=2, calc=False, prompt="Find the missing numbers.", work=frs("3 × {B} = 210", "240 ÷ 6 = {B}"), a="70. 40."),
        dict(stars=3, wide=True, prompt="Circle True or False for each one.", work=tf_rows("4 × 90 = 360", "120 ÷ 4 = 3", "6 × 30 = 3 × 60"),
             a="True. False (120 ÷ 4 = 30). True."),
        dict(stars=3, wide=True, work=True, prompt="Mr. Ali buys 4 boxes of pens. Each box costs 30 dirhams. He pays with 200 dirhams. How much change does he get?",
             a="4 × 30 = 120 dirhams; 200 − 120 = 80 dirhams change"),
    ],
    exit=[
        dict(wide=True, calc=False, prompt="Complete.", work=frs("4 × 2 = {B}", "4 × 20 = {B}"), a="8. 80."),
        dict(wide=True, prompt="I know 12 ÷ 3 = 4. Find 120 ÷ 3. Explain.", work=big("120 ÷ 3 = {B}") + lines(1), a="40. 12 tens ÷ 3 = 4 tens."),
    ],
)
L["student_intro"] = "In this lesson we will use a fact we know to multiply and divide tens."
finish_warm(L, WARM4, "A multiplication chart for boxes 1 and 2; 10 ten rods for box 3; a hundred square or rods for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 1 · Step 2 · Related calculations"
L["guide_url"] = gurl("G2", 4, 2)
L["guide"] = guide(
    one="A fact with ones gives a related fact with tens because the groups are the same, only the units change: “3 × 2 = 6, so 3 × 2 tens = 6 tens = 60.”",
    dnm="say the unit: “2 tens”, “6 tens”. Never “add a zero”. Division works the same way: 14 tens ÷ 2 = 7 tens = 70.",
    model="Base 10 in equal groups: the same groups with ones cubes, then with ten rods.",
    avoid="“Add a zero” or “move the digits” (no reasoning). Hundreds facts (later).",
    strands=["multiply (fluency)", "divide by 8 (last week)", "place value (last month)", "add (last term)"],
    checks=["6 tens = 60.", "4 × 3 = 12.", "15 ÷ 5 = 3."],
    gate="if “___ tens = ___” is not secure, practice with ten rods first: 4 tens = 40, 12 tens = 120.",
    vocab=[("related", "linked: one fact helps with another"), ("tens", "groups of 10"), ("10 times bigger", "each one becomes 10 of them")],
    words=["“What fact do you know?”", "“What is the same? What is different?”", "“How many tens?”", "“So ___ tens is ___.”"],
    routine="Say the ones fact, build it with cubes, swap each cube for a ten rod, say the tens fact, write the number.",
    route=["3 × 2 ones with cubes: 6 ones.", "3 × 2 tens with rods: 6 tens = 60.", "Compare: same groups, tens not ones.",
           "Division: 14 ÷ 2 = 7, so 14 tens ÷ 2 = 7 tens.", "Use 1 fact for many related facts (5 × 7 = 35)."],
    ido_watch=["<b>Writes 6 for 3 × 20</b>: “How many tens? 6 tens is what number?”", "<b>Says “add a zero”</b>: “Say it with tens: 3 groups of 2 tens.”"],
    talk="Partner A says a ones fact (“4 × 3 = 12”). Partner B says the tens fact (“4 × 30 = 120: 12 tens”). Swap.",
    wedo_watch=["<b>Agrees with Tiny</b>: “Build 3 groups of 2 ten rods. Count the tens.”", "<b>Mixes the divisions for 350</b>: “350 is 35 tens. 35 tens ÷ 5 = 7 tens.”"],
    stuck="Build the fact with cubes. Then swap every cube for a ten rod and count the rods.",
    indep="Check every student's first ★ problem within 2 minutes. Ten rods and cubes on the tables. Read each question aloud. The ★★★ word problem has grid paper.",
    skip="Protect: the ones fact, then the tens fact, said in tens. Leave the missing numbers, true or false and the 2-step problem until the pairs are secure.",
    exits=["4 × 2 = 8, so 4 × 20 = 80.", "12 ÷ 3 = 4, so 120 ÷ 3 = 40, with a reason."],
    show="Show 3 × 2 in cubes and 3 × 20 in rods side by side. “What is the same? What is different?” (Same groups; tens instead of ones.)",
    stems="“I know ___ × ___ = ___, so ___ × ___ = ___.” “___ tens = ___.”",
    support="Base 10 cubes and ten rods, paper plates, a place value chart, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: related, tens, 10 times bigger.",
                      point="3 groups of 2 tens are 6 tens, so 3 × 20 = 60. The groups are the same; each one is now a ten, so the answer is 10 times bigger.",
                      ell="Hold up a cube: “1 one.” A rod: “1 ten.” Chorus “3 × 2 tens = 6 tens = 60.”",
                      student="“I know 3 × 2 = 6, so 3 × 20 = 60.” Rehearse: choral, partner, on your own.",
                      tier2="Build with cubes, then swap each cube for a rod. Count the rods in tens.")

BU = lambda t: {"k": "bundles", "tens": t, "ones": 0}
EG = lambda g, e: {"k": "equalgroups", "groups": g, "each": e}
MC = {"k": "multchart"}
attach(L, {
    "prereq": [
        N("In this problem we count tens.", "6 tens is 60.", ["Count in 10s 6 times.", "Write 60."], "Frame: “6 tens = 60.”", "6 ten rods.", "Writing 6. Response: “Count in 10s.”",
          tools=[BU(6)], stuck="Gate: if tens are not secure, practice with ten rods first."),
        N("In this problem we multiply by 3.", "4 groups of 3: 12.", ["Count in 3s 4 times.", "Write 12."], "Frame: “4 × 3 = 12.”", "Counters.", "Writing 7. Response: “4 groups of 3.”",
          tools=[EG(4, 3)]),
        N("In this problem we divide by 5.", "15 in groups of 5: 3.", ["Count in 5s to 15.", "Count the 5s: 3."], "Frame: “15 ÷ 5 = 3.”", "Counters.", "Writing 5. Response: “How many 5s?”",
          tools=[EG(3, 5)]),
    ],
    "ido": [
        N("In this problem we multiply ones.", "3 groups of 2 ones are 6 ones.", ["Count the groups: 3.", "2 ones in each.", "6 ones: 3 × 2 = 6."],
          "Frame: “3 × 2 ones = 6 ones.”", "Cubes on 3 plates.", "Writing 5. Response: “3 groups of 2.”", say="“What fact do you know?”", tools=[EG(3, 2)]),
        N("In this problem we multiply tens.", "The same 3 groups, but each one is a ten: 3 × 2 tens = 6 tens = 60. So 3 × 20 = 60.",
          ["Count the groups: 3.", "2 tens in each.", "6 tens.", "6 tens = 60."], "Frame: “I know 3 × 2 = 6, so 3 × 20 = 60.”",
          "Swap each cube for a ten rod.", "Writing 6. Response: “6 tens is what number?”", say="“What is the same? What is different?”",
          student="“3 × 2 tens = 6 tens. 6 tens = 60.”", tools=[BU(6)]),
        N("In this problem we divide tens.", "14 tens shared into 2 is 7 tens, because 14 ÷ 2 = 7. 7 tens = 70.",
          ["14 ÷ 2 = 7.", "140 is 14 tens.", "14 tens ÷ 2 = 7 tens.", "7 tens = 70."], "Frame: “14 tens ÷ 2 = 7 tens = 70.”",
          "14 ten rods onto 2 plates.", "Writing 7. Response: “7 tens is what number?”", tools=[BU(14)]),
    ],
    "wedo": [
        N("In this problem we multiply 3 tens.", "4 × 3 = 12, so 4 × 3 tens = 12 tens = 120.", ["4 × 3 = 12.", "4 × 3 tens = 12 tens.", "12 tens = 120."],
          "Partner talk: “I know 4 × 3 = 12, so 4 × 30 = 120.”", "Ten rods on 4 plates.", "Writing 12. Response: “12 tens is?”", tools=[BU(12)]),
        N("In this problem we use 1 fact for 3 facts.", "5 × 7 = 35, so 5 × 70 = 350; 350 is 35 tens, so 350 ÷ 5 = 70 and 350 ÷ 7 = 50.",
          ["5 × 7 tens = 35 tens = 350.", "35 tens ÷ 5 = 7 tens = 70.", "35 tens ÷ 7 = 5 tens = 50."], "Frame: “I know ___, so ___.”",
          "Fact family triangle 5, 7, 35.", "Writing 7 for 350 ÷ 5. Response: “7 tens.”", tools=[MC]),
        N("In this problem we check Tiny's idea.", "3 × 20 is 3 groups of 2 tens: 6 tens = 60, not 6.", ["Build 3 groups of 2 ten rods.", "Count: 6 tens.", "60, so Tiny is not right."],
          "Frame: “Tiny is not right because ___.”", "Ten rods.", "Agreeing. Response: “Is a rod 1 or 10?”", tools=[BU(6)]),
    ],
    "youdo": [
        N("In this problem we multiply 4 tens.", "★ 2 × 4 = 8, so 2 × 40 = 80.", ["1. 2 × 4 = 8.", "2. 8 tens = 80."], "Frame: “2 × 40 = 80.”", "Ten rods.",
          "Writing 8. Response: “8 tens.”", tell="“Say it in tens.”", tools=[BU(8)]),
        N("In this problem we multiply 2 tens.", "★ 5 × 2 = 10, so 5 × 20 = 100 (10 tens).", ["1. 5 × 2 = 10.", "2. 10 tens = 100."], "Frame: “5 × 20 = 100.”", "Ten rods.",
          "Writing 10. Response: “10 tens is 100.”", tell="“Use the first fact.”", tools=[BU(10)]),
        N("In this problem we divide tens.", "★ 8 ÷ 2 = 4, so 8 tens ÷ 2 = 4 tens = 40.", ["1. 8 ÷ 2 = 4.", "2. 4 tens = 40."], "Frame: “80 ÷ 2 = 40.”", "8 ten rods onto 2 plates.",
          "Writing 4. Response: “4 tens.”", tell="“Share the tens.”", tools=[BU(8)]),
        N("In this problem we multiply 3 tens.", "★★ 6 × 3 = 18, so 6 × 30 = 180.", ["1. 6 × 3 = 18.", "2. 18 tens = 180."], "Frame: “6 × 30 = 180.”", "Ten rods.",
          "Writing 18. Response: “18 tens.”", tell="“Say it in tens.”", tools=[BU(18)]),
        N("In this problem we choose the related fact.", "★★ 4 × 8 tens = 32 tens = 320 (a test format: circle 1 answer).", ["1. 4 × 8 = 32.", "2. 32 tens = 320.", "3. Circle c."],
          "Read the 3 choices aloud.", "Ten rods.", "Circling 84. Response: “Is it 4 groups of 80?”", tell="“32 tens.”", tools=[BU(32)]),
        N("In this problem numbers are missing.", "★★ 3 × 70 = 210 (21 tens); 240 ÷ 6 = 40 (24 tens ÷ 6 = 4 tens).", ["1. 21 tens: 3 × 7 tens.", "2. 24 tens ÷ 6 = 4 tens."],
          "Frame: “I know ___, so ___.”", "Multiplication chart.", "Writing 7 for the first. Response: “3 × 7 = 21, but 210 is 21 tens.”",
          tell="“Find the ones fact first.”", tools=[MC]),
        N("In this problem we check 3 sentences.", "★★★ True, false (120 ÷ 4 = 30), true (both 180).", ["1. Say each in tens.", "2. Circle True or False."],
          "Teach True = right, False = not right.", "Ten rods.", "Calling 120 ÷ 4 = 3 true. Response: “12 tens ÷ 4 = 3 tens.”", tell="“Say it in tens.”",
          reveals="Checks related facts. Skip if overloaded.", tools=[BU(12)]),
        N("In this problem we solve a 2-step problem.", "★★★ 4 × 30 = 120 dirhams, then 200 − 120 = 80 dirhams.", ["Step 1: 4 × 30 = 120.", "Step 2: 200 − 120 = 80.", "Write 80 dirhams."],
          "Frame: “First ___. Then ___.”", "Draw 4 boxes of 30 on the grid.", "Stopping at 120. Response: “He pays 200. What is the change?”",
          tell="“2 steps: multiply, then subtract.”", reveals="Solves a 2-step problem. Skip if overloaded.", tools=[{"k": "coins", "bills": [100, 100], "price": "120 dh"}]),
    ],
    "exit": [
        N("In this problem we multiply tens.", "8 and 80.", ["4 × 2 = 8.", "8 tens = 80."], "Read the question aloud.", "Read aloud.", "Writing 8 twice. Note it.",
          reveals="Uses a ones fact for a tens fact."),
        N("In this problem we divide tens.", "40.", ["12 tens ÷ 3 = 4 tens."], "Read the question aloud.", "Read aloud.", "Writing 4. Note it.", reveals="Divides tens with a reason."),
    ],
})
finish36(L)
