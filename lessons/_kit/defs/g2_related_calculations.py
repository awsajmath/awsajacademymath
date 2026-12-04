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
    calc("4 × 5 =", "20", "Multiply", "fluency"),
    calc("30 ÷ 5 =", "6", "Divide", "last week"),
    Wm(big("10 tens = {B}"), "100", "10 tens = ___", "Place value", "last month"),
    calc("56 + 30 =", "86", "Add", "last term"),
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
finish_warm(L, WARM4, "Count in 5s for boxes 1 and 2; 10 ten rods for box 3; a hundred square or rods for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 1 · Step 2 · Related calculations"
L["guide_url"] = gurl("G2", 4, 2)
L["guide"] = guide(
    one="A fact with ones gives a related fact with tens because the groups are the same, only the units change: “3 × 2 = 6, so 3 × 2 tens = 6 tens = 60.”",
    dnm="say the unit: “2 tens”, “6 tens”. Never “add a zero”. Division works the same way: 14 tens ÷ 2 = 7 tens = 70.",
    model="Base 10 in equal groups: the same groups with ones cubes, then with ten rods.",
    avoid="“Add a zero” or “move the digits” (no reasoning). Hundreds facts (later).",
    strands=["multiply (fluency)", "divide (last week)", "place value (last month)", "add (last term)"],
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
        N("In this problem we count tens.", "Each rod is 10, so 6 tens is 10 counted 6 times: 60.", ["Count in 10s 6 times.", "Write 60."], "Frame: “6 tens = 60.”", "6 ten rods.", "Writing 6. Response: “Count in 10s.”",
          tools=[BU(6)], stuck="Gate: if tens are not secure, practice with ten rods first."),
        N("In this problem we multiply by 3.", "4 × 3 means 4 equal groups of 3, so we count in 3s 4 times: 12.", ["Count in 3s 4 times.", "Write 12."], "Frame: “4 × 3 = 12.”", "Counters.", "Writing 7. Response: “4 groups of 3.”",
          tools=[EG(4, 3)]),
        N("In this problem we divide by 5.", "15 ÷ 5 asks how many 5s make 15: 3 × 5 = 15, so 3.", ["Count in 5s to 15.", "Count the 5s: 3."], "Frame: “15 ÷ 5 = 3.”", "Counters.", "Writing 5. Response: “How many 5s?”",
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
        N("In this problem we choose the related fact.", "★★ 4 × 8 tens = 32 tens = 320 (an assessment format: circle 1 answer).", ["1. 4 × 8 = 32.", "2. 32 tens = 320.", "3. Circle c."],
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
        N("In this problem we multiply tens.", "4 groups of 2 tens are 8 tens, because 4 × 2 = 8; 8 tens = 80.", ["4 × 2 = 8.", "8 tens = 80."], "Read the question aloud.", "Read aloud.", "Writing 8 twice. Note it.",
          reveals="Uses a ones fact for a tens fact.", tools=[BU(8), EG(4, 2)]),
        N("In this problem we divide tens.", "120 is 12 tens, and 12 ÷ 3 = 4, so 12 tens ÷ 3 = 4 tens = 40.", ["12 tens ÷ 3 = 4 tens."], "Read the question aloud.", "Read aloud.", "Writing 4. Note it.", reveals="Divides tens with a reason.", tools=[BU(12)]),
    ],
})
# ---------------------------------------------------------------- 26 Nov: support card on every problem + warm-up guides
from lessons import _gd as _gd0


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = p["guide"] + _gd0(support=s)


def _mul(g, e):
    return _S([f"Put {g} plates out. Put {e} cubes on each: {g * e} ones.", f"Swap every cube for a ten rod: {g} plates of {e} tens.", f"Count the rods: {g * e} tens = {g * e * 10}."],
              [f"Draw {g} rings with {e} sticks (tens) in each.", f"Count in tens: {g * e} tens.", f"Write {g} × {e * 10} = {g * e * 10}."],
              f"“I know {g} × {e} = {g * e}, so {g} × {e * 10} = {g * e * 10}.”", [EG(g, e), BU(g * e)])


def _div(t, d):
    return _S([f"Count out {t} ten rods: {t * 10}.", f"Share them onto {d} plates.", f"Each plate has {t // d} rods: {t // d * 10}."],
              [f"Draw a bar of {t} tens split into {d} equal parts.", f"Each part is {t // d} tens."],
              f"“{t} ÷ {d} = {t // d}, so {t} tens ÷ {d} = {t // d} tens.”", [BU(t), {"k": "barmodel", "mode": "share", "total": t * 10, "groups": d, "each": "?", "answer": t * 10 // d}])


_add_support(L, {
    "prereq": [
        _S(["Lay out 6 ten rods.", "Count in 10s: 60."], ["Draw 6 sticks. Write 10, 20 ... 60 under them."], "“6 tens is 60.”", [BU(6)]),
        _S(["Put 3 cubes on each of 4 plates.", "Count in 3s: 12."], ["Draw 4 rings with 3 dots each."], "“4 groups of 3 is 12.”", [EG(4, 3)]),
        _S(["Count out 15 counters.", "Make groups of 5.", "Count the groups: 3."], ["Draw 15 dots in rows of 5: 3 rows."], "“How many 5s in 15?”", [EG(3, 5)]),
    ],
    "ido": [
        _S(["Put 2 cubes on each of 3 plates.", "Count: 6 ones."], ["Draw 3 rings with 2 dots each."], "“3 groups of 2 ones are 6 ones.”", [EG(3, 2)]),
        _mul(3, 2), _div(14, 2),
    ],
    "wedo": [_mul(4, 3),
             _S(["Build 5 × 7 with ten rods: 5 plates of 7 rods = 35 tens = 350.", "Share the 35 rods onto 5 plates: 7 rods each, 70.", "Make plates of 7 rods: 5 plates, 50."],
                ["Draw a fact triangle 5, 7, 35.", "Write “tens” on each: 5, 7 tens, 35 tens."], "“350 is 35 tens.”", [BU(35), MC]),
             _S(["Put 2 ten rods on each of 3 plates.", "Count the rods: 6 tens. 6 tens is 60, not 6."], ["Draw 3 rings with 2 sticks each.", "Count in 10s: 60."], "“Is a rod 1 or 10?”", [EG(3, 2), BU(6)])],
    "youdo": [_mul(2, 4), _mul(5, 2), _div(8, 2), _mul(6, 3),
              _S(["Put 8 rods on each of 4 plates.", "Count: 32 tens = 320."], ["Draw 4 rings with 8 sticks each.", "32 tens is 320."], "“4 × 8 tens = 32 tens.”", [EG(4, 8), BU(32)]),
              _S(["Make 210 as 21 ten rods. Share them onto 3 plates: 7 rods each, 70.", "Make 240 as 24 ten rods. Share them onto 6 plates: 4 rods each, 40."],
                 ["Bar of 21 tens in 3 parts: 7 tens each.", "Bar of 24 tens in 6 parts: 4 tens each."], "“Find the ones fact first.”", [BU(21), BU(24)]),
              _S(["Build 4 × 90: 4 plates of 9 rods = 36 tens = 360: true.", "Share 12 rods onto 4 plates: 3 rods = 30, not 3: false.", "6 plates of 3 rods and 3 plates of 6 rods: both 18 tens: true."],
                 ["Write each in tens: 36 tens, 12 tens ÷ 4 = 3 tens, 18 tens = 18 tens."], "“Say each one in tens.”", [BU(36), BU(12), BU(18)]),
              _S(["Put 3 ten-dirham coins (30 dh) in each of 4 boxes: 120 dh.", "Pay with 200 dh: count on from 120 to 200: 80."],
                 ["Bar 1: 4 parts of 30 = 120.", "Bar 2: 200 split into 120 and ?: 80."], "“First the cost. Then the change.”",
                 [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 30, "total": "?", "unit": "dirhams", "answer": 120},
                  {"k": "barmodel", "mode": "partwhole", "whole": 200, "parts": [120, "?"], "unit": "dirhams", "answer": 80}])],
    "exit": [_mul(4, 2), _div(12, 3)],
})

L["warm4_guides"] = [
    _gd0(intro="Box 1: we multiply 4 by 5.", steps=["4 × 5 is 4 groups of 5.", "Count in 5s: 5, 10, 15, 20."], point="4 groups of 5: count in 5s 4 times.", ell="Frame: “4 groups of 5 is ___.”",
         tier2="Use 4 hands.", watch="Writing 9. Response: “× means groups.”", tools=[EG(4, 5)],
         support=_S(["Make 4 towers of 5 cubes.", "Count in 5s: 20."], ["Draw 4 rings of 5 dots."], "“4 fives is 20.”", [EG(4, 5)])),
    _gd0(intro="Box 2: we divide 30 by 5.", steps=["How many 5s make 30?", "Count in 5s: 5, 10 ... 30.", "6 fives."], point="30 ÷ 5 asks how many groups of 5 make 30: 6 × 5 = 30.", ell="Frame: “30 ÷ 5 = ___.”",
         tier2="Count in 5s on fingers.", watch="Writing 5. Response: “How many groups?”", tools=[EG(6, 5)],
         support=_S(["Count out 30 counters.", "Make groups of 5.", "Count the groups: 6."], ["Number line 0 to 30 in jumps of 5: 6 jumps."], "“How many 5s in 30?”",
                    [{"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all", "jumps": [[5 * i, 5 * i + 5, "+5"] for i in range(6)]}])),
    _gd0(intro="Box 3: we count 10 tens.", steps=["Count in 10s: 10, 20 ... 100.", "Write 100."], point="10 tens make 1 hundred: 100.", ell="Frame: “10 tens = 100.”",
         tier2="Lay 10 rods on a flat.", watch="Writing 10. Response: “Count in 10s.”", tools=[BU(10)],
         support=_S(["Lay 10 ten rods side by side.", "Put a hundreds flat next to them: the same size."], ["Draw 10 sticks. Count in 10s to 100."], "“10 tens is 1 hundred.”", [BU(10)])),
    _gd0(intro="Box 4: we add 30 to 56.", steps=["56 and 3 tens.", "66, 76, 86."], point="30 is 3 tens, so only the tens change: 5 tens + 3 tens = 8 tens.", ell="Frame: “56 + 30 = ___.”",
         tier2="Use a hundred square.", watch="Writing 59. Response: “30 is 3 tens.”", tools=[{"k": "hundred", "shade": [56, 66, 76, 86]}],
         support=_S(["Make 56 with 5 rods and 6 cubes.", "Add 3 rods: 86."], ["Hundred square: start at 56, go down 3 rows."], "“Add the tens.”", [{"k": "hundred", "shade": [56, 66, 76, 86]}])),
]

finish36(L)

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Multiplying by multiples of 10 (3 x 40) is Grade 3 (3.NBT.A.3)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 5 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 30 ÷ 5 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'equalgroups', 'groups': 6, 'each': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[0, 100, 200], answer=100, correct_when='Shows 100 (number cards, arrow cards or base ten): 100', tool={'k': 'bundles', 'tens': 10, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 56 + 30 with your number cards.', choices=[85, 86, 87], answer=86, correct_when='Shows 86 (the number cards): 86', tool={'k': 'hundred', 'shade': [56, 66, 76, 86]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 3 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'equalgroups', 'groups': 4, 'each': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 15 ÷ 5 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'equalgroups', 'groups': 3, 'each': 5}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 3 × 2 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'equalgroups', 'groups': 3, 'each': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 20 with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 6. 60.', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 140 ÷ 2 with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 7. 70.', tool={'k': 'bundles', 'tens': 14, 'ones': 0}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 3 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12. 120.', tool={'k': 'bundles', 'tens': 12, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 350 ÷ 7 with your number cards.', choices=[40, 50, 60], answer=50, correct_when='Shows 50 (the number cards): 350. 70. 50.', tool={'k': 'multchart'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 3 × 2 tens = 6 tens = 60.', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 2 × 4 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8. 80.', tool={'k': 'bundles', 'tens': 8, 'ones': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 5 × 2 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10. 100.', tool={'k': 'bundles', 'tens': 10, 'ones': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 8 ÷ 2 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. 40.', tool={'k': 'bundles', 'tens': 8, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 3 with your number cards.', choices=[17, 18, 19], answer=18, correct_when='Shows 18 (the number cards): 18. 180.', tool={'k': 'bundles', 'tens': 18, 'ones': 0}),
        dict(mode='tap', card='number', prompt='Point to the right answer.', choices=[32, 84, 320], answer=320, correct_when='Points to or taps 320: c) 320', tool={'k': 'bundles', 'tens': 32, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70. 40.', tool={'k': 'multchart'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. False (120 ÷ 4 = 30). True.', tool={'k': 'bundles', 'tens': 12, 'ones': 0}),
        dict(mode='tap', card='word', prompt='Point to the change.', choices=['110 dirhams', '120 dirhams', '130 dirhams'], answer='120 dirhams', correct_when='Points to or taps 120 dirhams: 4 × 30 = 120 dirhams; 200 − 120 = 80 dirhams change', tool={'k': 'coins', 'bills': [100, 100], 'price': '120 dh'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 4 × 2 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8. 80.', tool={'k': 'bundles', 'tens': 8, 'ones': 0}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 40. 12 tens ÷ 3 = 4 tens.', tool={'k': 'bundles', 'tens': 12, 'ones': 0}),
    ],
})
