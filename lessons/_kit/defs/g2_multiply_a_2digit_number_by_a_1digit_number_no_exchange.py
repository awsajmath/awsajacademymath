"""Grade 2 · Multiply a 2-digit number by a 1-digit number - no exchange (G2 W32).
Sources: WRM Year 3 Spring Block 1 (Multiplication and division B) Step 4 teaching slides, worksheet, TA pre-teach,
answers and its Guide D teaching guide (Curriculum Hub). Multiply a multiple of 10 first (3 × 30 = 90), then break apart
a 2-digit number into tens and ones, multiply each part and add the parts (24 × 2 = 40 + 8 = 48). No exchange.
Pictures: a Tens | Ones chart with one row of counters for each group, a part-whole split, and a column grid with
the 2 partial products labeled. Simplified for Grade 2 (SPED / ELL). Test formats practised: a column grid, 4-option
multiple choice, True / False, a 2-step word problem with its own working grid, "Explain". Year build yb64."""
from defs._yb64 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, tf_rows, vis, pvc, cg, pwb,
                        MC_T, PV_T, EQG_T, COL_T, PW_T, BOX)

SP = "&nbsp;&nbsp;&nbsp;"
CH = lambda t, o, k: pvc([(t, o)] * k, n=2, sign="", cw=150, r=13)
EXP = lambda a, k, p1, p2, tot: cg([str(a), str(k), p1, p2, tot], n=3, op={1: "×"}, lines=(1, 3),
                                   side={2: f"{a % 10} × {k}", 3: f"{a // 10 * 10} × {k}"})

WARM4 = [
    calc("4 × 5 =", "20", "Multiply", "fluency"),
    calc("30 ÷ 10 =", "3", "Divide", "last week"),
    Wm(wq("Write the number.", None, "XI = {B}"), "11", "XI = ___", "Roman numerals", "last term"),
    calc("72 − 48 =", "24", "Subtract", "last month"),
]

L = dict(
    id="G2_Multiply_a_2digit_number_by_a_1digit_number_no_exchange", warm_h=30, check_h=46,
    tools=["pvchart", "column", "partwhole", "multchart", "equalgroups"],
    grade="Grade 2",
    title="Multiply a 2-digit number by a 1-digit number - no exchange",
    ican="I can multiply a 2-digit number by a 1-digit number: multiply the ones, multiply the tens, then add.",
    ccss="3.OA.B.5, 4.NBT.B.5",
    wrm="WRM Year 3 · Spring Block 1 · Step 4",
    prereq=[
        calc("3 × 30 =", "90", "Multiply tens", "check"),
        dict(q=wq("Break apart 24.", pwb(24, [None, None], r=44), None), a="20 and 4", slide="24 = ___ + ___"),
        calc("2 × 4 =", "8", "Multiply", "check"),
    ],
    intro=dict(
        vocab=[("multiply", "make equal groups: ×"), ("partition", "split into tens and ones: 24 = 20 + 4"),
               ("partial product", "the answer for one part")],
        svg=CH(2, 4, 2),
        rule="Multiply the ones. Multiply the tens. Add the 2 parts.",
        stem="___ ones × ___ = ___. ___ tens × ___ = ___ tens. ___ + ___ = ___.",
    ),
    ido=[
        dict(prompt="3 classes have 30 students each. Find 3 × 30.", svg=CH(3, 0, 3), work=fr("3 × 30 = {B}"), a="90",
             notes="3 rows of 3 tens. 3 × 3 tens = 9 tens = 90."),
        dict(prompt="Find 24 × 2. Use the chart.", svg=CH(2, 4, 2), work=fr(SP.join(["2 × 4 = {B}", "2 × 20 = {B}", "24 × 2 = {B}"])),
             a="8; 40; 48", notes="Ones: 2 × 4 = 8. Tens: 2 × 2 tens = 4 tens = 40. Add the parts: 40 + 8 = 48."),
    ],
    wedo=[
        dict(prompt="Find 31 × 3. Use the chart.", svg=CH(3, 1, 3), work=fr(SP.join(["3 × 1 = {B}", "3 × 30 = {B}", "31 × 3 = {B}"])),
             a="3; 90; 93"),
        dict(prompt="Find 22 × 4. Complete the column method.", svg=EXP(22, 4, "?", "??", "??"), work="", a="8; 80; 88"),
        dict(prompt="Dawood says: “34 × 2 = 14.” Circle True or False.", work=TF + fr(SP.join(["4 × 2 = {B}", "30 × 2 = {B}", "34 × 2 = {B}"])),
             a="False. 8 + 60 = 68."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 32 × 3. Use the chart.", svg=CH(3, 2, 3), work=fr(SP.join(["3 × 2 = {B}", "3 × 30 = {B}", "32 × 3 = {B}"])),
             a="6; 90; 96"),
        dict(stars=1, prompt="Find 21 × 4. Complete the column method.", svg=EXP(21, 4, "?", "??", "??"), work="", a="4; 80; 84"),
        dict(stars=1, prompt="Find the answers.", work=frs("43 × 2 = {B}", "12 × 4 = {B}"), a="86; 48"),
        dict(stars=2, prompt="33 × 3 = ? Circle the answer.", work=mc(["66", "99", "36", "909"]), a="b) 99"),
        dict(stars=2, prompt="Circle True or False.", work=tf_rows("11 × 5 = 55", "41 × 2 = 82", "23 × 3 = 66"), a="True, True, False (69)"),
        dict(stars=3, prompt="1 box has 13 pens. Mr. Ali buys 3 boxes. He gives away 9 pens. How many pens does he have now?",
             work=frs("13 × 3 = {B}", "{B} − 9 = {B} pens"), a="39; 39 − 9 = 30 pens", multistep=True),
        dict(stars=3, prompt="Find the missing digit. Explain how you know.", work=fr("2{B} × 3 = 69"), a="3. 20 × 3 = 60, so the ones give 9: 3 × 3 = 9.",
             multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find 23 × 2. Break apart.", work=fr(SP.join(["2 × 20 = {B}", "2 × 3 = {B}", "23 × 2 = {B}"])), a="40; 6; 46"),
        dict(wide=True, prompt="Find the answer.", work=fr("14 × 2 = {B}"), a="28"),
    ],
)
L["student_intro"] = "In this lesson we will multiply a 2-digit number. We multiply the ones, then the tens, then add."
finish_warm(L, WARM4, "Count in 5s for box 1, in 10s for box 2, a Roman numerals card for box 3 and grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 1 · Step 4 · Multiply a 2-digit number by a 1-digit number - no exchange"
L["guide"] = guide(
    one="Multiply a 2-digit number by breaking apart it into tens and ones, multiplying each part and adding: “___ ones × ___ = ___ ones, ___ tens × ___ = ___ tens, so ___ × ___ = ___.”",
    dnm="the tens digit is TENS: 3 tens × 2 = 6 tens = 60, not 6. Multiply BOTH parts, then add.",
    model="Place value counters in a Tens | Ones chart (one row per group), then the column method with the 2 partial products.",
    avoid="Exchange (next lesson); the short method before the parts make sense; “add a zero” (say “tens”).",
    strands=["multiply (fluency)", "divide by 10 (last week)", "Roman numerals (last term)", "subtract (last month)"],
    checks=["3 × 30 = 90 from 3 × 3 = 9.", "24 = 20 + 4.", "2 × 4 = 8."],
    gate="if a student cannot say 3 × 30 = 90 from 3 × 3 = 9, stay with tens counters (instructional assistant pre-teach) before 2-digit numbers.",
    vocab=[("multiply", "make equal groups"), ("partition", "split into tens and ones"), ("partial product", "the answer for one part")],
    words=["“How many tens? How many ones?”", "“Multiply the ones. Multiply the tens.”", "“Add the 2 parts.”"],
    routine="Build it, multiply the ones, multiply the tens, add, check with the chart.",
    route=["3 × 30 = 90 with tens counters.", "24 × 2: 2 × 4 = 8, 2 × 20 = 40, 48.", "31 × 3 in the chart.", "22 × 4 in columns: 8 + 80 = 88."],
    ido_watch=["<b>Writes 9 for 3 × 30:</b> “9 what? 9 tens.”", "<b>Multiplies only the ones:</b> “What about the tens?”"],
    talk="Partner A multiplies the ones, partner B multiplies the tens, both add. Swap each problem.",
    wedo_watch=["<b>Agrees with Dawood (14):</b> “The 3 is 3 tens. 30 × 2 = 60.”", "<b>Writes the tens product in the ones:</b> “80 has 8 tens.”"],
    stuck="Go back to the chart: build each group, count the ones, count the tens.",
    indep="Check every student's first ★ problem within 2 minutes. Counters, charts and a multiplication chart on the tables.",
    skip="Protect: the chart and column ★ problems. Leave the word problem and missing digit until the method is secure.",
    exits=["40, 6, 46. Shows: breaks apart and multiplies each part.", "28. Shows: the method without a picture."],
    show="Show Dawood: 34 × 2 = 14. “What did Dawood forget about the 3?” (The 3 is 30: 30 × 2 = 60; 60 + 8 = 68.)",
    stems="“24 is 2 tens and 4 ones.” “4 ones × 2 = 8 ones.” “2 tens × 2 = 4 tens.” “40 + 8 = 48.”",
    support="Place value counters, a Tens | Ones chart, base 10 blocks, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: multiply, break apart, partial product.",
                      point="24 × 2 is 2 groups of 24. Each group has 2 tens and 4 ones, so we multiply the tens and the ones and add them.",
                      ell="Point to the tens column, then the ones column. Students echo “2 tens and 4 ones”.",
                      student="“4 ones × 2 = 8 ones. 2 tens × 2 = 4 tens.” Rehearse: choral, partner, on your own.",
                      tier2="Build 24 twice with real counters on a paper chart.",
                      watch="Students who multiply only the ones. Response: “What about the tens?”")

attach(L, {
    "prereq": [
        N("In this problem we multiply tens.", "3 × 3 tens = 9 tens = 90.", ["3 × 3 = 9.", "9 tens = 90."], "Frame: “3 × 3 tens = ___ tens.”",
          "3 rows of 3 tens rods.", "Writing 9. Response: “9 tens.”", stuck="Gate: if this is not secure, run the instructional assistant pre-teach.", tools=[PV_T(90, ["T", "O"])]),
        N("In this problem we break apart 24.", "24 = 2 tens and 4 ones = 20 + 4.", ["Tens: 20.", "Ones: 4."], "Frame: “24 is ___ and ___.”",
          "Build 24 with base 10 blocks.", "Writing 2 and 4. Response: “2 tens is 20.”", tools=[PW_T(24, [20, 4])]),
        N("In this problem we recall a fact.", "2 × 4 = 8.", ["Count in 4s: 4, 8."], "Frame: “2 × 4 = ___.”", "Use the multiplication chart.",
          "Writing 6. Response: “× means groups of.”", tools=[MC_T(2)]),
    ],
    "ido": [
        N("In this problem we multiply a multiple of 10.", "3 groups of 3 tens is 9 tens: 90. The fact 3 × 3 = 9 helps.",
          ["Build 3 rows of 3 tens.", "3 × 3 = 9.", "9 tens = 90."], "Pre-teach “class”, “students”. Frame: “3 × 3 tens = 9 tens.”",
          "Tens rods.", "Writing 9. Response: “9 tens. What number is 9 tens?”", say="“3 groups of 30.”", tools=[EQG_T(3, 30)]),
        N("In this problem we find 24 × 2.", "2 groups of 24: 2 × 4 ones = 8 ones and 2 × 2 tens = 4 tens. 40 + 8 = 48.",
          ["Ones: 2 × 4 = 8.", "Tens: 2 × 20 = 40.", "Add: 40 + 8 = 48."], "Point to each column as you say it.", "Real counters on a chart.",
          "Writing 4 + 8 = 12. Response: “4 tens is 40.”", say="“Multiply the ones. Multiply the tens. Add.”", student="“24 × 2 = 48.”",
          tools=[PV_T(48, ["T", "O"]), EQG_T(2, 24)]),
    ],
    "wedo": [
        N("In this problem we find 31 × 3.", "3 × 1 = 3 ones; 3 × 3 tens = 9 tens; 90 + 3 = 93.", ["Ones: 3 × 1.", "Tens: 3 × 30.", "Add."],
          "Partners say the stem in turn.", "Counters on a chart.", "Writing 33. Response: “Multiply the tens too.”", tools=[PV_T(93, ["T", "O"])]),
        N("In this problem we use the column method.", "Each row is a partial product: 2 × 4 = 8, 20 × 4 = 80. Add: 88.",
          ["2 × 4 = 8.", "20 × 4 = 80.", "8 + 80 = 88."], "Point to the side labels.", "Build 22 four times.",
          "Writing 8 in the tens. Response: “8 ones goes in the ones.”", tools=[COL_T("×", "22", "4")]),
        N("In this problem we check Dawood.", "Dawood did 3 × 2 + 4 × 2 = 14. The 3 is 3 tens: 30 × 2 = 60. 60 + 8 = 68.",
          ["4 × 2 = 8.", "30 × 2 = 60.", "60 + 8 = 68. False."], "Frame: “I disagree because ___.”", "Build 34 twice.",
          "Agreeing. Response: “Is 14 bigger than 34?”", tools=[PV_T(68, ["T", "O"])]),
    ],
    "youdo": [
        N("In this problem we find 32 × 3.", "6 ones and 9 tens: 96.", ["Ones: 3 × 2.", "Tens: 3 × 30.", "Add."], "Frame: “___ ones × 3 = ___.”",
          "Counters.", "Writing 9 for 3 × 30. Response: “9 tens.”", tell="“Multiply the ones and the tens.”", tools=[PV_T(96, ["T", "O"])]),
        N("In this problem we use the column method.", "1 × 4 = 4; 20 × 4 = 80; 84.", ["1 × 4 = 4.", "20 × 4 = 80.", "Add: 84."],
          "Frame: “20 × 4 = ___.”", "Build 21 four times.", "Writing 8 for 20 × 4. Response: “2 tens × 4 = 8 tens.”", tell="“Ones first.”",
          tools=[COL_T("×", "21", "4")]),
        N("In this problem we multiply 2 numbers.", "43 × 2: 6 + 80 = 86. 12 × 4: 8 + 40 = 48.", ["Break apart.", "Multiply each part.", "Add."],
          "Frame: “___ × ___ = ___.”", "Draw the chart.", "Writing 46 or 16. Response: “Multiply the tens too.”", tell="“Write the 2 parts.”",
          tools=[COL_T("×", "43", "2"), COL_T("×", "12", "4")]),
        N("In this problem we choose the answer.", "3 × 3 = 9 ones; 30 × 3 = 90; 99.", ["Ones: 9.", "Tens: 90.", "Circle b)."],
          "Frame: “33 × 3 = ___.”", "Counters.", "Circling 909 (writes 9 and 90 side by side). Response: “Add the parts.”", tell="“Work it out first.”",
          tools=[PV_T(99, ["T", "O"])]),
        N("In this problem we check 3 facts.", "11 × 5 = 55 (True); 41 × 2 = 82 (True); 23 × 3 = 69, not 66 (False).", ["Work out each one.", "Circle."],
          "Frame: “This is false because ___.”", "Charts.", "Circling True for 23 × 3 = 66. Response: “3 × 3 = 9 ones.”", tell="“Check each line.”",
          tools=[MC_T(3)]),
        N("In this problem pens are bought and given away.", "13 × 3 = 39 pens; 39 − 9 = 30 pens.", ["13 × 3 = 39.", "39 − 9 = 30.", "Write 30 pens."],
          "Pre-teach “gives away”. Frame: “He has ___ pens now.”", "A bar model: 3 parts of 13.", "Stopping at 39. Response: “Did he give some away?”",
          tell="“2 steps: multiply, then subtract.”", reveals="Uses × in a 2-step story. Skip if overloaded.", tools=[EQG_T(3, 13)]),
        N("In this problem we find a missing digit.", "20 × 3 = 60, so the ones must make 9: 3 × 3 = 9. The digit is 3.",
          ["20 × 3 = 60.", "69 − 60 = 9.", "? × 3 = 9, so 3."], "Frame: “I know because ___.”", "Try digits 1, 2, 3.", "Writing 9. Response: “Check: 29 × 3.”",
          tell="“Do the tens first.”", reveals="Reasons with partial products. Skip if overloaded.", tools=[MC_T(3)]),
    ],
    "exit": [
        N("In this problem we break apart 23.", "40 + 6 = 46.", ["Tens, ones, add."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 4 for 2 × 20. Note it.", reveals="Breaks apart and multiplies each part."),
        N("In this problem we multiply.", "8 + 20 = 28.", ["Ones, tens, add."], "Read the question aloud.", "Read aloud.",
          "Writing 18 or 16. Note it.", reveals="The method without a picture."),
    ],
})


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


def _mul(a, k):
    t, o = a // 10, a % 10
    return S([f"Build {a} ({t} tens, {o} ones) with place value counters, {k} times: {k} rows on a Tens | Ones chart.",
              f"Count the ones: {k} × {o} = {k * o}. Count the tens: {k} × {t} tens = {k * t} tens = {k * t * 10}.", f"Add the parts: {k * t * 10} + {k * o} = {a * k}."],
             [f"Draw an area model: a rectangle {k} tall, split into {t * 10} and {o}.", f"Write {k} × {t * 10} = {k * t * 10} and {k} × {o} = {k * o} inside.", f"Add: {a * k}."],
             f"“{k} groups of {a} is {k} groups of {t} tens and {k} groups of {o} ones. We multiply both parts.”",
             [EQG_T(k, a), PV_T(a, ["T", "O"]), COL_T("×", str(a), str(k))])


_add_support(L, {
    "prereq": [S(["Make 3 rows of 3 tens rods.", "Count the rods: 9 tens = 90."], ["Draw 3 rings with 3 sticks of 10.", "Count in 10s: 90."], "“3 × 3 = 9, so 3 × 3 tens = 9 tens.”", [EQG_T(3, 30)]),
               S(["Build 24 with 2 rods and 4 cubes.", "Put the rods on one side, the cubes on the other."], ["Part-whole: 24 split into 20 and 4."], "“24 is 2 tens and 4 ones.”", [PW_T(24, [20, 4])]),
               S(["Make 2 groups of 4 cubes.", "Count: 8."], ["Draw 2 rings of 4 dots."], "“2 groups of 4 is 8.”", [EQG_T(2, 4)])],
    "ido": [S(["Make 3 rows of 3 tens counters.", "Count in tens: 90."], ["Draw 3 bars of 30. Count in 30s: 30, 60, 90."], "“3 groups of 3 tens is 9 tens.”", [EQG_T(3, 30)]),
            _mul(24, 2)],
    "wedo": [_mul(31, 3), _mul(22, 4),
             S(["Build 34 twice: 3 tens and 4 ones in each row.", "Ones: 8. Tens: 6 tens = 60.", "Total 68, not 14."], ["Area model: 2 × 30 = 60 and 2 × 4 = 8.", "Add: 68."],
               "“The 3 is 3 tens, so 2 × 3 tens = 60.”", [EQG_T(2, 34), PV_T(34, ["T", "O"])])],
    "youdo": [_mul(32, 3), _mul(21, 4),
              S(["Build 43 twice, then 12 four times.", "Multiply the ones, then the tens, add."], ["Area models: 2 × 40 + 2 × 3 = 86; 4 × 10 + 4 × 2 = 48."],
                "“Multiply both parts, then add.”", [COL_T("×", "43", "2"), COL_T("×", "12", "4")]),
              _mul(33, 3),
              S(["Build each one on a chart: 11 × 5, 41 × 2, 23 × 3.", "Count the tens and ones you made."], ["Area model for 23 × 3: 60 + 9 = 69, not 66."],
                "“Check every line with the parts.”", [EQG_T(3, 23), EQG_T(2, 41)]),
              S(["Make 3 boxes of 13 counters: 39.", "Take away 9: 30."], ["Bar model: 3 parts of 13 make 39.", "Number line: back 9 from 39 to 30."],
                "“First find all the pens. Then take away the ones he gives.”", [EQG_T(3, 13), {"k": "barmodel", "mode": "equal", "groups": 3, "each": 13, "total": 39}]),
              S(["Build 3 rows of 2 tens: 60.", "How many ones are needed to make 69? 9.", "9 ones in 3 rows: 3 in each row."], ["Area model: 3 × 20 = 60, 3 × ? = 9."],
                "“The tens make 60, so the ones must make 9.”", [MC_T(3), PV_T(69, ["T", "O"])])],
    "exit": [_mul(23, 2), _mul(14, 2)],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply: 4 groups of 5.", steps=["Count in 5s 4 times.", "5, 10, 15, 20.", "Write 20."],
       point="4 × 5 is 4 equal groups of 5.", ell="Frame: “4 groups of 5 is ___.”", tier2="Show 5 fingers 4 times.", watch="Writing 9. Response: “× means groups of.”",
       tools=[EQG_T(4, 5)], support=S(["Make 4 towers of 5 cubes. Count in 5s."], ["Draw 4 rows of 5 dots."], "“4 fives is 20.”", [{"k": "array", "rows": 4, "cols": 5}])),
    gd(intro="In this box we divide 30 by 10.", steps=["30 is 3 tens.", "How many 10s in 30? 3.", "Write 3."],
       point="30 ÷ 10 asks how many groups of 10 make 30.", ell="Frame: “There are ___ tens in 30.”", tier2="Use 30 cubes as rods.",
       watch="Writing 20. Response: “Divide, not take away.”", tools=[{"k": "barmodel", "mode": "group", "total": 30, "each": 10, "groups": 3}],
       support=S(["Take 30 cubes. Make rods of 10.", "Count the rods: 3."], ["Number line 0 to 30: jumps of 10. Count the jumps."], "“3 tens make 30.”", [{"k": "bundles", "tens": 3, "ones": 0}])),
    gd(intro="In this box we read a Roman numeral.", steps=["X is 10.", "I is 1.", "X then I: 10 + 1 = 11."],
       point="A smaller numeral after a bigger one adds on: XI = 10 + 1.", ell="Frame: “X is 10. I is 1. XI is ___.”", tier2="Use a Roman numerals card.",
       watch="Writing 9 (IX). Response: “I is after X, so add.”", tools=[{"k": "bundles", "tens": 1, "ones": 1}],
       support=S(["Lay a 10 rod and 1 cube under the X and the I.", "Count: 11."], ["Write 10 under X and 1 under I. Add."], "“XI is 10 and 1 more.”", [{"k": "bundles", "tens": 1, "ones": 1}])),
    gd(intro="In this box we subtract 72 − 48.", steps=["Count on from 48 to 50: 2.", "50 to 70: 20. 70 to 72: 2.", "2 + 20 + 2 = 24."],
       point="We can find the difference by counting on from 48 to 72.", ell="Frame: “The difference is ___.”", tier2="Use a number line.",
       watch="Writing 36 (8 − 2 and 7 − 4). Response: “Can we take 8 ones from 2 ones?”",
       tools=[{"k": "numberline", "from": 45, "to": 75, "step": 5, "labels": "all", "jumps": [[48, 50, "2"], [50, 70, "20"], [70, 72, "2"]]}],
       support=S(["Build 72 with 7 rods and 2 cubes.", "Swap 1 rod for 10 cubes. Take away 4 rods and 8 cubes.", "Count: 24."],
                 ["Number line: jump from 48 to 50, 70, 72. Add the jumps."], "“A ten can be split into 10 ones.”", [{"k": "column", "op": "-", "a": 72, "b": 48, "mode": "steps"}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: 2-digit x 1-digit multiplication is Grade 4 (4.NBT.B.5)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 5 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': 20}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 30 ÷ 10 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'barmodel', 'mode': 'group', 'total': 30, 'each': 10, 'groups': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[10, 11, 12], answer=11, correct_when='Shows 11 (the number cards): 11', tool={'k': 'bundles', 'tens': 1, 'ones': 1}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 72 − 48 with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 (the number cards): 24', tool={'k': 'numberline', 'from': 45, 'to': 75, 'step': 5, 'labels': 'all', 'jumps': [[48, 50, '2'], [50, 70, '20'], [70, 72, '2']]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 30 with your number cards.', choices=[80, 90, 100], answer=90, correct_when='Shows 90 (the number cards): 90', tool={'k': 'pvchart', 'digits': 90, 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says them (or points while the adult says them): 20 and 4', tool={'k': 'partwhole', 'whole': 24, 'parts': [20, 4]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 2 × 4 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'multchart', 'col': 2}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 30 with your number cards.', choices=[80, 90, 100], answer=90, correct_when='Shows 90 (the number cards): 90', tool={'k': 'equalgroups', 'groups': 3, 'each': 30, 'total': 90}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 2 × 4 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8; 40; 48', tool={'k': 'pvchart', 'digits': 48, 'cols': ['T', 'O']}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 3 × 1 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3; 90; 93', tool={'k': 'pvchart', 'digits': 93, 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 22 × 4 with your number cards.', choices=[87, 88, 89], answer=88, correct_when='Shows 88 (the number cards): 8; 80; 88'),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 8 + 60 = 68.', tool={'k': 'pvchart', 'digits': 68, 'cols': ['T', 'O']}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 3 × 2 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6; 90; 96', tool={'k': 'pvchart', 'digits': 96, 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 21 × 4 with your number cards.', choices=[83, 84, 85], answer=84, correct_when='Shows 84 (the number cards): 4; 80; 84'),
        dict(mode='hold_up', card='number', prompt='Show the answer to 43 × 2 with your number cards.', choices=[85, 86, 87], answer=86, correct_when='Shows 86 (the number cards): 86; 48'),
        dict(mode='tap', card='number', prompt='Point to the right answer.', choices=[66, 99, 36, 909], answer=99, correct_when='Points to or taps 99: b) 99', tool={'k': 'pvchart', 'digits': 99, 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True, True, False (69)', tool={'k': 'multchart', 'col': 3}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 13 × 3 with your number cards.', choices=[38, 39, 40], answer=39, correct_when='Shows 39 (the number cards): 39; 39 − 9 = 30 pens', tool={'k': 'equalgroups', 'groups': 3, 'each': 13, 'total': 39}),
        dict(mode='say', prompt='Tell me the missing digit.', frame='The missing digit is ___.', correct_when='Says them (or holds up the digit cards): 3. 20 × 3 = 60, so the ones give 9: 3 × 3 = 9.', tool={'k': 'multchart', 'col': 3}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 2 × 20 with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40; 6; 46'),
        dict(mode='hold_up', card='number', prompt='Show the answer to 14 × 2 with your number cards.', choices=[27, 28, 29], answer=28, correct_when='Shows 28 (the number cards): 28'),
    ],
})
