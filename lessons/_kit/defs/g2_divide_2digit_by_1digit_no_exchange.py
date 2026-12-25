"""Grade 2 · Divide a 2-digit number by a 1-digit number - no exchange.
Sources: WRM Y3 Spring Block 1 (Multiplication and division B) Step 7 teaching slides, worksheet, answers, true or
false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). Break apart into tens and ones, divide the tens
first (a known fact: 6 tens ÷ 3 = 2 tens), then the ones, then add the 2 answers. Models: a Tens | Ones chart with one
row per group (every row worth the same) and a part-whole model with "÷" on each part. No short division, no
exchange, no remainders. Test formats: multiple choice, True / False with "Explain", a word problem with a hidden
divisor ("Omar and his 2 friends"). Year build yb66."""
from defs._yb66 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, share, pwd, cq)

PVC = lambda n: {"k": "pvchart", "cols": ["T", "O"], "digits": n}
PW = lambda w, p: {"k": "partwhole", "whole": w, "parts": p}
SH = lambda t, g: {"k": "barmodel", "mode": "share", "total": t, "groups": g, "each": t // g}
MC = lambda col: {"k": "multchart", "col": col, "upTo": 10}

WARM4 = [
    calc("5 × 3 =", "15", "Multiplication facts", "fluency"),
    calc("10 × 4 =", "40", "Multiply by 10", "last week"),
    Wm(wq("Write the missing number.") + big("40 + {B} = 100"), "60", "40 + ___ = 100", "Number bonds to 100", "last month"),
    Wm(wq("Write the number. 3 hundreds, 4 tens and 6 ones.") + big("{B}"), "346", "3 hundreds, 4 tens and 6 ones. Write the number.",
       "Place value", "last term"),
]

L = dict(
    id="G2_Divide_2digit_by_1digit_no_exchange", warm_h=30, check_h=46,
    tools=["pvchart", "partwhole", "counters", "multchart", "barmodel"],
    grade="Grade 2",
    title="Divide a 2-digit number by a 1-digit number - no exchange",
    ican="I can divide a 2-digit number. I divide the tens first, then the ones.",
    ccss="3.OA.A.2, 4.NBT.B.6",
    wrm="WRM Year 3 · Spring Block 1 · Step 7",
    prereq=[
        dict(q=wq("Break apart 63 into tens and ones.") + fr("63 = {B} + {B}"), a="60 + 3", slide="Break apart 63 into tens and ones."),
        calc("6 ÷ 3 =", "2", "Divide", "check"),
        calc("60 ÷ 3 =", "20", "Divide", "check"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts: 63 = 60 + 3"), ("divide", "share into equal groups"),
               ("tens", "the 6 in 63 is 6 tens = 60")],
        svg=share(3, 2, 1),
        rule="63 ÷ 3: share the 6 tens, 2 tens in each row. Share the 3 ones, 1 in each row. Each row is 21.",
        stem="___ divided by ___ is equal to ___.",
    ),
    ido=[
        dict(prompt="Share 39 into 3 equal rows. Count 1 row.", svg=share(3, 1, 3), work=fr("39 ÷ 3 = {B}"), a="13",
             notes="3 tens: 1 ten in each row. 9 ones: 3 ones in each row. Each row is 10 + 3 = 13."),
        dict(prompt="Find 84 ÷ 4. Divide each part.", svg=pwd(84, [80, 4], 4), a="20 + 1 = 21",
             notes="84 is 80 and 4. 80 ÷ 4 = 20 (8 ÷ 4 = 2, so 8 tens ÷ 4 = 2 tens). 4 ÷ 4 = 1. 20 + 1 = 21."),
        dict(prompt="3 friends share 36 dates equally. How many dates does each friend get?", svg=pwd(36, [30, 6], 3),
             work=fr("Each friend gets {B} dates."), a="12 (30 ÷ 3 = 10, 6 ÷ 3 = 2)",
             notes="Share means divide: 36 ÷ 3. 30 ÷ 3 = 10 and 6 ÷ 3 = 2. 10 + 2 = 12 dates each."),
    ],
    wedo=[
        dict(prompt="Share 48 into 4 equal rows. Draw the counters.", svg=share(4, 1, 2, blank=True), work=fr("48 ÷ 4 = {B}"),
             a="12 (1 ten and 2 ones in each row)"),
        dict(prompt="Find 66 ÷ 2. Divide each part.", svg=pwd(66, [60, 6], 2), a="30 + 3 = 33"),
        dict(prompt="Dalal says: “44 ÷ 4 = 22.” Circle True or False. Explain.", work=TF + fr("44 ÷ 4 = {B}") + '<div class="wline"></div>',
             a="False. 4 tens ÷ 4 = 1 ten, 4 ones ÷ 4 = 1 one. 44 ÷ 4 = 11."),
        dict(prompt="Which fact helps you find 60 ÷ 3? Circle it.", work=mc(["6 + 3 = 9", "6 ÷ 3 = 2", "60 − 3 = 57"]),
             a="b) 6 ÷ 3 = 2, so 6 tens ÷ 3 = 2 tens = 20"),
    ],
    youdo=[
        dict(stars=1, prompt="Count 1 row. Complete.", svg=share(2, 3, 4), work=fr("68 ÷ 2 = {B}"), a="34"),
        dict(stars=1, prompt="Find 69 ÷ 3. Divide each part.", svg=pwd(69, [60, 9], 3), a="20 + 3 = 23"),
        dict(stars=1, prompt="Break apart 86. Then divide each part by 2.", svg=pwd(86, [None, None], 2), a="80 and 6; 40 + 3 = 43"),
        cq("Find 96 ÷ 3.", "96 ÷ 3 =", "32 (90 ÷ 3 = 30, 6 ÷ 3 = 2)", stars=2),
        dict(stars=2, prompt="Circle all the answers that are 11.", work=mc(["22 ÷ 2", "55 ÷ 5", "64 ÷ 4", "88 ÷ 8"]),
             a="a) 22 ÷ 2, b) 55 ÷ 5 and d) 88 ÷ 8 (64 ÷ 4 = 16)"),
        dict(stars=2, prompt="4 teachers share 48 pencils equally. How many pencils does each teacher get?",
             work=fr("{B} pencils"), a="12 (40 ÷ 4 = 10, 8 ÷ 4 = 2)", multistep=True),
        dict(stars=3, prompt="Omar and his 2 friends share 63 stickers equally. How many stickers does each child get?",
             work=fr("{B} stickers"), a="21 (3 children: 60 ÷ 3 = 20, 3 ÷ 3 = 1)", multistep=True),
        dict(stars=3, prompt="Compare. Write &lt;, &gt; or =.", work=big("88 ÷ 4 {B} 66 ÷ 3"), a="= (both are 22)"),
    ],
    exit=[
        dict(wide=True, prompt="Find 64 ÷ 2. Divide each part.", svg=pwd(64, [60, 4], 2), a="30 + 2 = 32"),
        dict(wide=True, prompt="Do we divide the tens or the ones first? Circle it.", work=mc(["the tens", "the ones"]), a="a) the tens"),
    ],
)
L["student_intro"] = "In this lesson we will divide a 2-digit number. We divide the tens first, then the ones."
finish_warm(L, WARM4, "Give a multiplication chart for boxes 1 and 2, a 100 square for box 3 and base 10 for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 1 · Step 7 · Divide a 2-digit number by a 1-digit number - no exchange"
L["guide_url"] = "https://drive.google.com/file/d/1Lhcz-Z3YvkX0H0t6xLXZpGFbV6yIL8E_/view"
L["guide"] = guide(
    one="We break apart into tens and ones, divide the tens first, then the ones, then add: “___ divided by ___ is equal to ___.”",
    dnm="tens first: 63 ÷ 3 is 60 ÷ 3 = 20 and 3 ÷ 3 = 1, so 21. Every group must be worth the same, not just have the same number of counters.",
    model="A Tens | Ones chart with one row per group (share the tens counters, then the ones), then a part-whole model with ÷ on each part.",
    avoid="Short division; numbers that need an exchange; remainders.",
    strands=["multiplication facts (fluency)", "multiply by 10 (last week)", "number bonds to 100 (last month)",
             "place value (last term)"],
    checks=["63 = 60 + 3.", "6 ÷ 3 = 2.", "60 ÷ 3 = 20."],
    gate="if 60 ÷ 3 is shaky, stop. Build 6 tens with base 10 and share them into 3 rows: 2 tens = 20 in each row.",
    vocab=[("partition", "split a number into parts: 63 = 60 + 3"), ("divide", "share into equal groups"),
           ("tens", "the 6 in 63 is 6 tens = 60")],
    words=["“Break it apart. How many tens? How many ones?”", "“Divide the tens first. Which fact helps you?”",
           "“Now divide the ones. Add the 2 answers.”", "“Is every row worth the same? How do you know?”"],
    routine="Break apart, divide the tens, divide the ones, add, say the stem.",
    route=["Break apart: “63 is 60 and 3.”", "Divide the tens with a fact: 6 ÷ 3 = 2, so 60 ÷ 3 = 20.", "Divide the ones: 3 ÷ 3 = 1.",
           "Add: 20 + 1 = 21.", "Say: “63 divided by 3 is equal to 21.”", "Show it on the chart, then on the part-whole model."],
    ido_watch=["<b>Starts with the ones:</b> “In division we share the tens first.”", "<b>Writes 20 and stops:</b> “Add the ones answer: 20 + 1.”"],
    talk="Partner A breaks apart and divides the tens. Partner B divides the ones and says the stem.",
    wedo_watch=["<b>Agrees with Dalal (22):</b> “Is each row worth 22? 44 is 4 tens and 4 ones. 1 ten and 1 one in each row.”",
                "<b>Circles 6 + 3:</b> “We divide. Which fact divides?”"],
    stuck="Give place value counters on a Tens | Ones chart. Share the tens one row at a time, then the ones.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Word problems have a grid to work on.",
    skip="Protect: break apart, tens first, ones, add on one model. Leave the compare problem (★★★) until the method is secure.",
    exits=["64 ÷ 2 = 30 + 2 = 32.", "The tens first."],
    show="Show Dalal's “44 ÷ 4 = 22.” “Is Dalal correct? How do you know?”",
    stems="“___ is ___ tens and ___ ones.” “___ ÷ ___ = ___.” “___ divided by ___ is equal to ___.”",
    support="Place value counters, a Tens | Ones chart, a part-whole mat, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: break apart, divide and tens.",
                      point="63 ÷ 3: the 6 tens share into 3 rows, 2 tens in each. The 3 ones share, 1 in each. Every row is worth 21, so 63 ÷ 3 = 21.",
                      ell="Point to the Tens column, then the Ones column. Say “tens”, “ones”. Students echo.",
                      student="“63 divided by 3 is equal to 21.” Choral, partner, alone.",
                      tier2="Build 63 with place value counters. Share the tens, then the ones, into 3 rows.",
                      watch="Students who count counters, not their value. Response: “What is this counter worth? 10.”")

attach(L, {
    "prereq": [
        N("In this problem we break apart a number.", "63 is 6 tens and 3 ones: 60 + 3.", ["Find the tens: 6 tens = 60.", "Find the ones: 3."],
          "Frame: “63 is ___ tens and ___ ones.”", "Base 10: 6 rods and 3 cubes.", "Writing 6 + 3. Response: “6 tens is 60.”", tools=[PVC(63)]),
        N("In this problem we divide.", "6 shared into 3 equal groups: 2 in each.", ["Share 6 counters into 3 groups.", "2 in each."],
          "Frame: “6 ÷ 3 = 2.”", "6 counters and 3 circles.", "Writing 3. Response: “How many in each group?”", tools=[MC(3)]),
        N("In this problem we divide tens.", "6 tens ÷ 3 = 2 tens, so 60 ÷ 3 = 20. The fact 6 ÷ 3 helps.", ["Think 6 ÷ 3 = 2.", "6 tens ÷ 3 = 2 tens = 20."],
          "Frame: “6 tens ÷ 3 = 2 tens.”", "Share 6 ten rods into 3 groups.", "Writing 2. Response: “2 tens. What is 2 tens?”", tools=[PVC(60)]),
    ],
    "ido": [
        N("In this problem we share on a chart.", "3 tens share 1 to each row; 9 ones share 3 to each row. Every row is worth 13.",
          ["Share the tens: 1 ten in each row.", "Share the ones: 3 in each row.", "1 row: 10 + 3 = 13."], "Frame: “39 divided by 3 is equal to 13.”",
          "Real counters on a Tens | Ones mat, one row at a time.", "Writing 3 (one column only). Response: “Count the whole row.”",
          say="“Tens first. Then the ones. What is 1 row worth?”", tools=[PVC(39)]),
        N("In this problem we use a part-whole model.", "84 is 80 and 4. 8 tens ÷ 4 = 2 tens = 20. 4 ÷ 4 = 1. 20 + 1 = 21.",
          ["Break apart: 80 and 4.", "80 ÷ 4 = 20.", "4 ÷ 4 = 1.", "20 + 1 = 21."], "Frame: “84 divided by 4 is equal to 21.”",
          "Cover the ones part while you divide the tens.", "Writing 2 for 80 ÷ 4. Response: “8 tens ÷ 4 = 2 tens. 2 tens is 20.”", tools=[PW(84, [80, 4])]),
        N("In this problem we share dates.", "Share equally means divide: 36 ÷ 3. 30 ÷ 3 = 10, 6 ÷ 3 = 2, so 12 each.",
          ["Write 36 ÷ 3.", "30 ÷ 3 = 10.", "6 ÷ 3 = 2.", "10 + 2 = 12."], "Point to “share equally”. Frame: “Each friend gets ___ dates.”",
          "Act it out: 3 students share 36 counters.", "Writing 33 (subtracted). Response: “Share means divide.”", tools=[SH(36, 3)]),
    ],
    "wedo": [
        N("In this problem we draw on a chart.", "4 tens: 1 ten in each of 4 rows. 8 ones: 2 in each row. Each row is 12.",
          ["Draw 1 ten in each row.", "Draw 2 ones in each row.", "1 row: 12."], "Frame: “48 divided by 4 is equal to 12.”",
          "Use real counters first, then draw.", "Drawing 4 ones in each row. Response: “8 ones into 4 rows: 2 each.”", tools=[PVC(48)]),
        N("In this problem we divide each part.", "66 is 60 and 6. 60 ÷ 2 = 30, 6 ÷ 2 = 3. 30 + 3 = 33.", ["60 ÷ 2 = 30.", "6 ÷ 2 = 3.", "30 + 3 = 33."],
          "Frame: “66 divided by 2 is equal to 33.”", "Halve: 6 tens in 2 groups is 3 tens.", "Writing 3 for 60 ÷ 2. Response: “6 tens ÷ 2 = 3 tens.”",
          tools=[PW(66, [60, 6])]),
        N("In this problem we test Dalal's answer.", "44 is 4 tens and 4 ones. In 4 rows each row gets 1 ten and 1 one: 11. Dalal counted 2 counters, not their value.",
          ["Break apart: 40 and 4.", "40 ÷ 4 = 10. 4 ÷ 4 = 1.", "11. Circle False."], "Frame: “Dalal is wrong because ___.”",
          "Share 44 on the chart.", "Circling True. Response: “Is each row worth 22?”", tools=[PVC(44)]),
        N("In this problem we choose a helpful fact.", "60 ÷ 3 is 6 tens ÷ 3. The fact 6 ÷ 3 = 2 gives 2 tens = 20.",
          ["Look for ÷ 3.", "6 ÷ 3 = 2.", "Circle b)."], "Frame: “6 ÷ 3 = 2, so 60 ÷ 3 = 20.”", "Read each choice aloud. Point to the ÷ sign.",
          "Circling c). Response: “We divide. Find the ÷ fact.”"),
    ],
    "youdo": [
        N("In this problem we read a chart.", "Each row has 3 tens and 4 ones: 34.", ["Count the tens in 1 row: 30.", "Count the ones: 4.", "34."],
          "Frame: “1 row is ___.”", "Cover 1 row with a strip.", "Writing 68. Response: “That is all the rows. Count 1 row.”",
          tell="“Count 1 row only.”", tools=[PVC(68)]),
        N("In this problem we divide each part.", "69 is 60 and 9. 60 ÷ 3 = 20, 9 ÷ 3 = 3. 23.", ["60 ÷ 3 = 20.", "9 ÷ 3 = 3.", "20 + 3 = 23."],
          "Frame: “69 divided by 3 is equal to ___.”", "Multiplication chart: the 3 column.", "Writing 20 only. Response: “Add the ones answer.”",
          tell="“Tens first, then ones, then add.”", tools=[PW(69, [60, 9])]),
        N("In this problem we break apart, then divide.", "86 is 80 and 6. 80 ÷ 2 = 40, 6 ÷ 2 = 3. 43.",
          ["Write 80 and 6 in the parts.", "80 ÷ 2 = 40.", "6 ÷ 2 = 3.", "40 + 3 = 43."], "Frame: “86 is ___ and ___.”",
          "Base 10: 8 rods and 6 cubes.", "Writing 8 and 6. Response: “8 tens is 80.”", tell="“The tens part ends in 0.”", tools=[PW(86, [80, 6])]),
        N("In this problem we divide on the grid.", "96 is 90 and 6. 90 ÷ 3 = 30, 6 ÷ 3 = 2. 32.", ["Break apart: 90 and 6.", "90 ÷ 3 = 30.", "6 ÷ 3 = 2.", "32."],
          "Frame: “96 divided by 3 is equal to ___.”", "Draw a part-whole model on the grid.", "Writing 3 for 90 ÷ 3. Response: “9 tens ÷ 3 = 3 tens.”",
          tell="“Draw a part-whole model first.”", tools=[PW(96, [90, 6])]),
        N("In this problem we circle all the answers that are 11.", "22 ÷ 2, 55 ÷ 5 and 88 ÷ 8 are each 1 ten and 1 one. 64 ÷ 4 = 16.",
          ["Divide each one.", "Tens first, then ones.", "Circle every 11."], "Frame: “___ ÷ ___ = 11.”", "Do each on a part-whole mat.",
          "Circling only 1. Response: “There may be more than 1.”", tell="“Check every choice.”"),
        N("In this problem we share pencils.", "Share equally: 48 ÷ 4. 40 ÷ 4 = 10, 8 ÷ 4 = 2. 12 each.", ["Write 48 ÷ 4.", "40 ÷ 4 = 10.", "8 ÷ 4 = 2.", "12."],
          "Point to “share equally”. Frame: “Each teacher gets ___ pencils.”", "Act it out with 4 cups.", "Writing 44. Response: “Share means divide.”",
          tell="“Share equally means divide.”", tools=[SH(48, 4)]),
        N("In this problem we find the hidden number of children.", "Omar and his 2 friends are 3 children. 63 ÷ 3: 20 + 1 = 21.",
          ["Count the children: Omar + 2 = 3.", "63 ÷ 3.", "60 ÷ 3 = 20, 3 ÷ 3 = 1.", "21."], "Frame: “There are ___ children.”",
          "Draw 3 stick people.", "Dividing by 2. Response: “Count Omar too.”", tell="“Count Omar too.”", tools=[SH(63, 3)],
          reveals="Finds the hidden divisor (assessment format)."),
        N("In this problem we compare 2 divisions.", "88 ÷ 4 = 22 and 66 ÷ 3 = 22, so they are equal.", ["Find 88 ÷ 4 = 22.", "Find 66 ÷ 3 = 22.", "Write =."],
          "Frame: “___ is equal to ___.”", "Work each one on the grid first.", "Writing > because 88 is bigger. Response: “Work out both.”",
          tell="“Work out both sides first.”", reveals="Uses division to compare."),
    ],
    "exit": [
        N("In this problem we divide each part.", "60 ÷ 2 = 30, 4 ÷ 2 = 2. 32.", ["60 ÷ 2 = 30.", "4 ÷ 2 = 2.", "32."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 30 only. Note it.", reveals="Break apart, divide each part, add."),
        N("In this problem we choose the first step.", "We share the tens first, then the ones.", ["Read both choices.", "Circle the tens."],
          "Read the choices aloud.", "Read aloud.", "Circling the ones. Note it.", reveals="Knows the order: tens first."),
    ],
})

# ---------- qw3 (27 Nov): visual / concrete support card on every problem, warm-up guides, tools preloaded ----------
from lessons import _gd as _g0  # noqa: E402


def _S(c, v, s, *t, i=None):
    d = dict(concrete=c, visual=v, say=s, tools=list(t))
    if i: d["ideas"] = i
    return d


def _sup(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = getattr(p.get("guide"), "kw", None)
            if kw is not None:
                kw = dict(kw); kw.setdefault("tools", s["tools"])
                p["guide"] = _g0(**{**kw, "support": s})
            else:
                p["guide"] = p.get("guide", "") + _g0(support=s)


def _dv(n, d):
    """support card: n ÷ d with no exchange, tens first, then ones"""
    t, o = n // 10, n % 10
    return _S([f"Build {n} with base 10: {t} rods and {o} cubes.", f"Share the rods into {d} groups: {t // d} in each.",
               f"Share the cubes: {o // d} in each.", f"Count 1 group: {t // d} tens and {o // d} ones = {n // d}."],
              [f"Draw {d} rows on a Tens | Ones chart.", f"Draw the tens 1 at a time in each row, then the ones.", "Every row is worth the same: read 1 row."],
              f"“Each group gets the same. {t} tens ÷ {d} = {t // d} tens. {o} ones ÷ {d} = {o // d} ones.”",
              {"k": "equalgroups", "groups": d, "each": n // d, "total": n}, PW(n, [t * 10, o]))


_sup(L, {
    "prereq": [_S(["Build 63 with 6 rods and 3 cubes.", "Put the rods in one pile, the cubes in another.", "Count the rods in 10s: 60. The cubes: 3."],
                  ["Draw 6 sticks and 3 dots.", "Write 60 under the sticks and 3 under the dots."], "“63 is 6 tens and 3 ones: 60 + 3.”", PVC(63), PW(63, [60, 3])),
               _S(["Share 6 counters into 3 cups, 1 at a time.", "Count 1 cup: 2."], ["Draw 3 circles. Draw 6 dots, 1 in each circle in turn."],
                  "“6 shared into 3 equal groups is 2 in each.”", {"k": "equalgroups", "groups": 3, "each": 2, "total": 6}),
               _S(["Share 6 rods into 3 groups: 2 rods each.", "2 rods is 20."], ["Draw 6 sticks in 3 groups of 2 sticks.", "Count 1 group in 10s: 10, 20."],
                  "“6 tens ÷ 3 = 2 tens. 2 tens is 20.”", {"k": "equalgroups", "groups": 3, "each": 20, "total": 60})],
    "ido": [_dv(39, 3), _dv(84, 4), _dv(36, 3)],
    "wedo": [_dv(48, 4), _dv(66, 2),
             _S(["Build 44: 4 rods, 4 cubes.", "Share into 4 groups: 1 rod and 1 cube each.", "1 group is 11, not 22."],
                ["Draw 4 rows. Put 1 ten and 1 one in each.", "Read 1 row: 11."], "“Count the value of the counters in a row, not how many.”",
                {"k": "equalgroups", "groups": 4, "each": 11, "total": 44}, PVC(44)),
             _S(["Share 6 rods into 3 groups: 2 rods each.", "Now say it: 6 tens ÷ 3 = 2 tens."], ["Draw 6 sticks split into 3 groups.", "Match it to 6 ÷ 3 = 2."],
                "“6 ÷ 3 = 2 helps, because 60 is 6 tens.”", {"k": "multchart", "col": 3, "upTo": 10})],
    "youdo": [_dv(68, 2), _dv(69, 3), _dv(86, 2), _dv(96, 3),
              _S(["Build each number with rods and cubes.", "Share it. Does each group get 1 rod and 1 cube?"], ["Draw each one on a Tens | Ones chart.", "Circle the ones that make 11."],
                 "“11 is 1 ten and 1 one in each group.”", {"k": "equalgroups", "groups": 2, "each": 11, "total": 22}, {"k": "equalgroups", "groups": 5, "each": 11, "total": 55},
                 {"k": "equalgroups", "groups": 8, "each": 11, "total": 88}),
              _dv(48, 4), _dv(63, 3), _S(["Build 88 and share into 4 groups: 22.", "Build 66 and share into 3 groups: 22."], ["Draw both part-whole models.", "Compare the answers."],
                                        "“Work out both sides. Then compare.”", PW(88, [80, 8]), PW(66, [60, 6]))],
    "exit": [_dv(64, 2), _S(["Build 64 with rods and cubes.", "Share the rods first, then the cubes."], ["Draw the chart. Fill the Tens column first."],
                            "“We share the tens first: they are the biggest parts.”", PVC(64))],
})

L["warm4_guides"] = [
    gd(intro="We multiply by 5.", steps=["5 × 3 is 5 groups of 3, or 3 groups of 5.", "Count in 5s: 5, 10, 15.", "Write 15."],
       point="Multiplying counts equal groups, so counting in 5s 3 times gives the total.", ell="Frame: “3 groups of 5 is ___.”", tier2="Count 5s on a hand: 5, 10, 15.",
       watch="Writing 8 (added). Response: “× means groups.”", tools=[{"k": "array", "rows": 3, "cols": 5, "showTotal": True}],
       support=_S(["Make 3 groups of 5 cubes.", "Count in 5s."], ["Draw 3 rows of 5 dots.", "Count in 5s: 5, 10, 15."], "“3 groups of 5 is 15.”", {"k": "equalgroups", "groups": 3, "each": 5, "total": 15})),
    gd(intro="We multiply by 10.", steps=["10 × 4 is 4 groups of 10.", "Count in 10s: 10, 20, 30, 40.", "Write 40."],
       point="4 groups of 10 is 4 tens, which is 40.", ell="Frame: “4 tens is ___.”", tier2="Count 4 rods in 10s.",
       watch="Writing 14. Response: “Count in 10s.”", tools=[{"k": "equalgroups", "groups": 4, "each": 10, "total": 40}],
       support=_S(["Put out 4 rods.", "Count in 10s."], ["Draw 4 sticks.", "Count 10, 20, 30, 40."], "“4 tens is 40.”", {"k": "bundles", "tens": 4, "ones": 0})),
    gd(intro="We find the number to make 100.", steps=["Start at 40.", "Count on in 10s to 100: 50, 60, 70, 80, 90, 100.", "6 tens: 60."],
       point="40 and 60 make 100 because 4 tens and 6 tens make 10 tens.", ell="Frame: “40 and ___ make 100.”", tier2="Use a 100 square: count the rows from 40.",
       watch="Writing 6. Response: “6 tens is 60.”", tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[40, 100, "?"]]}],
       support=_S(["Put 4 rods on a 100 flat.", "Add rods until it is covered: 6 more."], ["Draw a bar of 100: 40 and ? parts.", "Count the tens in the ? part."],
                  "“4 tens and 6 tens make 10 tens: 100.”", {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [40, "?"], "answer": 60})),
    gd(intro="We write a number from hundreds, tens and ones.", steps=["3 hundreds: write 3 in the hundreds.", "4 tens: write 4.", "6 ones: write 6. 346."],
       point="Each digit shows how many of that place, so 3 hundreds, 4 tens, 6 ones is 346.", ell="Frame: “___ hundreds, ___ tens, ___ ones is ___.”",
       tier2="Build it with base 10 on a chart.", watch="Writing 30046. Response: “One digit in each column.”", tools=[{"k": "pvchart", "digits": 346}],
       support=_S(["Build 3 flats, 4 rods and 6 cubes on a chart.", "Write the digit under each column."], ["Draw squares, sticks and dots in H, T, O.", "Read the number."],
                  "“3 hundreds, 4 tens and 6 ones is 346.”", {"k": "pvchart", "digits": 346})),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: 2-digit ÷ 1-digit is Grade 3-4 (3.OA.C.7, 4.NBT.B.6)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 3 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'array', 'rows': 3, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 10 × 4 with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'equalgroups', 'groups': 4, 'each': 10, 'total': 40}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'jumps': [[40, 100, '?']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[345, 346, 347], answer=346, correct_when='Shows 346 (number cards, arrow cards or base ten): 346', tool={'k': 'pvchart', 'digits': 346}),
    ],
    "prereq": [
        dict(mode='build', prompt='Use counters on the place value chart to break apart 63 into tens and ones.', correct_when='Builds it: 60 + 3', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 63}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 6 ÷ 3 on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'multchart', 'col': 3, 'upTo': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 60 ÷ 3 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 60}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 39 ÷ 3 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 39}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 84 ÷ 4 with your number cards.', choices=[20, 21, 22], answer=21, correct_when='Shows 21 (the number cards): 20 + 1 = 21', tool={'k': 'partwhole', 'whole': 84, 'parts': [80, 4]}),
        dict(mode='hold_up', card='number', prompt='Show how many dates with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12 (30 ÷ 3 = 10, 6 ÷ 3 = 2)', tool={'k': 'barmodel', 'mode': 'share', 'total': 36, 'groups': 3, 'each': 12}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 48 ÷ 4 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12 (1 ten and 2 ones in each row)', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 48}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 66 ÷ 2 with your number cards.', choices=[32, 33, 34], answer=33, correct_when='Shows 33 (the number cards): 30 + 3 = 33', tool={'k': 'partwhole', 'whole': 66, 'parts': [60, 6]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 4 tens ÷ 4 = 1 ten, 4 ones ÷ 4 = 1 one. 44 ÷ 4 = 11.', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 44}),
        dict(mode='tap', card='word', prompt='Point to the right answer.', choices=['6 + 3 = 9', '6 ÷ 3 = 2', '60 − 3 = 57'], answer='6 ÷ 3 = 2', correct_when='Points to or taps 6 ÷ 3 = 2: b) 6 ÷ 3 = 2, so 6 tens ÷ 3 = 2 tens = 20', tool={'k': 'multchart', 'col': 3, 'upTo': 10}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 68 ÷ 2 with your number cards.', choices=[33, 34, 35], answer=34, correct_when='Shows 34 (the number cards): 34', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 68}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 69 ÷ 3 with your number cards.', choices=[22, 23, 24], answer=23, correct_when='Shows 23 (the number cards): 20 + 3 = 23', tool={'k': 'partwhole', 'whole': 69, 'parts': [60, 9]}),
        dict(mode='build', prompt='Use the part-whole model to break apart 86.', correct_when='Builds it: 80 and 6; 40 + 3 = 43', tool={'k': 'partwhole', 'whole': 86, 'parts': [80, 6]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 96 ÷ 3 with your number cards.', choices=[31, 32, 33], answer=32, correct_when='Shows 32 (the number cards): 32 (90 ÷ 3 = 30, 6 ÷ 3 = 2)', tool={'k': 'partwhole', 'whole': 96, 'parts': [90, 6]}),
        dict(mode='point', prompt='Point to all the answers that are 11.', correct_when='Points to a) 22 ÷ 2, b) 55 ÷ 5 and d) 88 ÷ 8 (64 ÷ 4 = 16)', tool={'k': 'equalgroups', 'groups': 2, 'each': 11, 'total': 22}),
        dict(mode='hold_up', card='number', prompt='Show how many pencils with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12 (40 ÷ 4 = 10, 8 ÷ 4 = 2)', tool={'k': 'barmodel', 'mode': 'share', 'total': 48, 'groups': 4, 'each': 12}),
        dict(mode='hold_up', card='number', prompt='Show how many stickers with your number cards.', choices=[20, 21, 22], answer=21, correct_when='Shows 21 (the number cards): 21 (3 children: 60 ÷ 3 = 20, 3 ÷ 3 = 1)', tool={'k': 'barmodel', 'mode': 'share', 'total': 63, 'groups': 3, 'each': 21}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='=', correct_when='Shows = (equal to): = (both are 22)', tool={'k': 'partwhole', 'whole': 88, 'parts': [80, 8]}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 64 ÷ 2 with your number cards.', choices=[31, 32, 33], answer=32, correct_when='Shows 32 (the number cards): 30 + 2 = 32', tool={'k': 'equalgroups', 'groups': 2, 'each': 32, 'total': 64}),
        dict(mode='say', prompt='Tell me your answer.', frame='a) the ___.', correct_when='Says it (or points while the adult says it): a) the tens', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 64}),
    ],
})
