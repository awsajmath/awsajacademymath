"""Grade 2 · Divide a 2-digit number by a 1-digit number - breaking apart in different ways.
Sources: WRM Y3 Spring Block 1 (Multiplication and division B) Step 8 teaching slides, worksheet, answers, true or
false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). When the tens and ones split does not divide
(42 = 40 + 8, and 40 ÷ 3 has some left), break apart another way so BOTH parts are multiples of the divisor
(42 = 30 + 12), divide each part, then add. Models: a part-whole model with ÷ on each part, a Tens | Ones chart with
one ten exchanged for 10 ones. No short division, no remainders. Test formats: multiple choice, "circle all that
apply", True / False with "Explain", a word problem with a hidden divisor. Year build yb66."""
from defs._yb66 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, pwd, cq)

PW = lambda w, p: {"k": "partwhole", "whole": w, "parts": p}
SH = lambda t, g: {"k": "barmodel", "mode": "share", "total": t, "groups": g, "each": t // g}
MC = lambda col: {"k": "multchart", "col": col, "upTo": 10}
PVC = lambda n: {"k": "pvchart", "cols": ["T", "O"], "digits": n}

WARM4 = [
    calc("5 × 4 =", "20", "Multiplication facts", "fluency"),
    Wm(wq("Find half.") + big("Half of 18 = {B}"), "9", "Half of 18 = ___", "Fractions (halves)", "last term"),
    calc("34 + 25 =", "59", "Add 2-digit numbers", "last month"),
    Wm(wq("Write the missing number.") + big("86 − {B} = 60"), "26", "86 − ___ = 60", "Subtract", "last week"),
]

L = dict(
    id="G2_Divide_2digit_by_1digit_flexible_partitioning", warm_h=30, check_h=46,
    tools=["partwhole", "multchart", "pvchart", "counters", "barmodel"],
    grade="Grade 2",
    title="Divide a 2-digit number by a 1-digit number - breaking apart in different ways",
    ican="I can break apart a number in a new way to divide it.",
    ccss="3.OA.A.2, 4.NBT.B.6",
    wrm="WRM Year 3 · Spring Block 1 · Step 8",
    prereq=[
        dict(q=wq("Circle all the multiples of 3.") + mc(["12", "18", "20", "30"]), a="12, 18 and 30",
             slide="Circle all the multiples of 3: 12, 18, 20, 30."),
        calc("12 ÷ 3 =", "4", "Divide", "check"),
        calc("63 ÷ 3 =", "21", "Divide", "check"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts: 42 = 30 + 12"), ("multiple", "a number in the times table: 30 and 12 are multiples of 3"),
               ("divide", "share into equal groups")],
        svg=pwd(42, [30, 12], 3, res=(10, 4), ans=14),
        rule="42 = 40 + 2 does not work for ÷ 3. Break apart 42 into 30 and 12. Both are multiples of 3. 10 + 4 = 14.",
        stem="___ can be broken apart into ___ and ___, as these are both multiples of ___.",
    ),
    ido=[
        dict(prompt="Find 42 ÷ 3. 40 ÷ 3 does not work. Break apart 42 into 30 and 12.", svg=pwd(42, [30, 12], 3), a="10 + 4 = 14",
             notes="4 tens do not share into 3 equal groups. Exchange 1 ten for 10 ones: 30 and 12. 30 ÷ 3 = 10, 12 ÷ 3 = 4. 14."),
        dict(prompt="Find 51 ÷ 3. Break apart 51 into 30 and 21.", svg=pwd(51, [30, 21], 3), a="10 + 7 = 17",
             notes="30 and 21 are both in the 3 times table. 30 ÷ 3 = 10, 21 ÷ 3 = 7. 17."),
        dict(prompt="Find 96 ÷ 4. Break apart 96 into 80 and 16.", svg=pwd(96, [80, 16], 4), a="20 + 4 = 24",
             notes="9 tens do not share into 4 groups. 80 and 16 are multiples of 4. 80 ÷ 4 = 20, 16 ÷ 4 = 4. 24."),
    ],
    wedo=[
        dict(prompt="Find 48 ÷ 3. Break apart 48 into 30 and 18.", svg=pwd(48, [30, 18], 3), a="10 + 6 = 16"),
        dict(prompt="Find 72 ÷ 4. Complete the parts.", svg=pwd(72, [40, None], 4), a="32; 10 + 8 = 18"),
        dict(prompt="Which way to break apart helps you find 54 ÷ 3? Circle it.", work=mc(["50 and 4", "30 and 24", "40 and 14"]),
             a="b) 30 and 24 (both multiples of 3: 10 + 8 = 18)"),
        dict(prompt="Jaber says: “78 ÷ 3 = 25. I did 70 ÷ 3 and 8 ÷ 3.” Circle True or False. Explain.",
             work=TF + fr("78 ÷ 3 = {B}"), a="False. 70 and 8 are not multiples of 3. 60 and 18: 20 + 6 = 26."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 45 ÷ 3. Break apart 45 into 30 and 15.", svg=pwd(45, [30, 15], 3), a="10 + 5 = 15"),
        dict(stars=1, prompt="Find 56 ÷ 4. Break apart 56 into 40 and 16.", svg=pwd(56, [40, 16], 4), a="10 + 4 = 14"),
        dict(stars=1, prompt="Find 38 ÷ 2. Complete the parts.", svg=pwd(38, [20, None], 2), a="18; 10 + 9 = 19"),
        dict(stars=2, prompt="Circle all the ways to break apart 64 for ÷ 4.", work=mc(["54 and 10", "40 and 24", "32 and 32", "50 and 14"]),
             a="b) 40 and 24 and c) 32 and 32 (64 ÷ 4 = 16)"),
        cq("", "57 ÷ 3 =", "19 (30 ÷ 3 = 10, 27 ÷ 3 = 9)", stars=2),
        dict(stars=2, prompt="5 boxes hold 75 crayons. Each box holds the same. How many crayons are in each box?",
             work=fr("{B} crayons"), a="15 (50 ÷ 5 = 10, 25 ÷ 5 = 5)", multistep=True),
        dict(stars=3, prompt="Huda and her 3 friends share 92 beads equally. How many beads does each girl get?",
             work=fr("{B} beads"), a="23 (4 girls: 80 ÷ 4 = 20, 12 ÷ 4 = 3)", multistep=True),
        dict(stars=3, prompt="Jassim breaks apart 75 into 70 and 5 to divide by 3. Explain a better way.",
             work=frs("75 = {B} + {B}", "75 ÷ 3 = {B}"), a="60 and 15 (both multiples of 3); 20 + 5 = 25"),
    ],
    exit=[
        dict(wide=True, prompt="Find 81 ÷ 3. Break apart 81 into 2 multiples of 3.", svg=pwd(81, [None, None], 3), a="60 and 21; 20 + 7 = 27"),
        dict(wide=True, prompt="Why break apart 87 into 60 and 27 to divide by 3? Circle it.",
             work=mc(["60 and 27 are multiples of 3", "60 and 27 are even", "87 is big"]), a="a) both are multiples of 3"),
    ],
)
L["student_intro"] = "In this lesson we will break apart a number in a new way. Each part divides with none left."
finish_warm(L, WARM4, "Give counters for boxes 1 and 2, base 10 for box 3 and a number line for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 1 · Step 8 · Divide a 2-digit number by a 1-digit number - breaking apart in different ways"
L["guide_url"] = "https://drive.google.com/file/d/1HYXlsk8qb5urBO4-CXbCr_oGdLQUkw1s/view"
L["guide"] = guide(
    one="When tens and ones do not divide, we break apart so both parts are multiples of the number we divide by: “___ can be broken apart into ___ and ___, as these are both multiples of ___.”",
    dnm="each part must be a multiple of the divisor (42 ÷ 3: 30 and 12, not 40 and 2). Then divide each part and add.",
    model="A part-whole model with ÷ on each part. Show why on a Tens | Ones chart: 1 ten is exchanged for 10 ones.",
    avoid="Short division; remainders; insisting on the tens and ones split every time.",
    strands=["multiplication facts (fluency)", "halves (last term)", "add 2-digit numbers (last month)", "subtract (last week)"],
    checks=["12, 18 and 30 are multiples of 3.", "12 ÷ 3 = 4.", "63 ÷ 3 = 21."],
    gate="if students cannot list multiples of 3 and 4, stop. Count in 3s on a number line and ring the multiples first.",
    vocab=[("partition", "split a number into parts: 42 = 30 + 12"), ("multiple", "a number in the times table: 30 and 12 are multiples of 3"),
           ("divide", "share into equal groups")],
    words=["“Try tens and ones. Does each part divide?”", "“Break apart so each part is a multiple of ___.”",
           "“Divide each part. Then add.”", "“Is there another way? How do you know it works?”"],
    routine="Try tens and ones, test each part, break apart again into multiples, divide each part, add.",
    route=["Try the usual split: “42 is 40 and 2.”", "Test it: “Does 40 divide by 3? No, 1 ten is left.”",
           "Exchange that ten for 10 ones: “42 is 30 and 12.”", "Check: both are multiples of 3.", "Divide each: 10 and 4. Add: 14.",
           "Say the stem. Then show that more than 1 split can work (96 = 80 + 16)."],
    ido_watch=["<b>Keeps 40 and 2:</b> “Does 40 share into 3 equal groups? Find a part in the 3 times table.”",
               "<b>Forgets to add:</b> “Put the 2 answers together.”"],
    talk="Partner A says the way to break apart and why it works. Partner B divides each part and adds.",
    wedo_watch=["<b>Agrees with Jaber:</b> “Is 70 a multiple of 3? Count in 3s: 69, 72.”", "<b>Circles 50 and 4:</b> “Test each part. Does 4 divide by 3?”"],
    stuck="Give a multiplication chart. Read down the column for the divisor and find 2 numbers that add to the whole.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Word problems have a grid to work on.",
    skip="Protect: break apart into multiples, divide, add, on one model. Leave the Jassim problem (★★★) until the split is secure.",
    exits=["81 = 60 + 21; 20 + 7 = 27.", "60 and 27 are both multiples of 3."],
    show="Show Jassim: “75 ÷ 3, I break apart 70 and 5.” “Improve Jassim's method.”",
    stems="“___ can be broken apart into ___ and ___.” “Both are multiples of ___.” “___ ÷ ___ = ___.”",
    support="Base 10, a part-whole mat, a multiplication chart, a list of multiples.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: break apart, multiple and divide.",
                      point="40 ÷ 3 leaves 1 ten. Exchange it for 10 ones: 42 is 30 and 12. Both are in the 3 times table, so both divide with none left.",
                      ell="Point to 30, then 12: “multiple of 3”. Students echo. Count in 3s on fingers to 12.",
                      student="“42 can be broken apart into 30 and 12.” Choral, partner, alone.",
                      tier2="Base 10: 4 rods and 2 cubes. Share into 3 groups. Exchange the last rod for 10 cubes.",
                      watch="Students who split into tens and ones every time. Response: “Does each part divide? Test it.”")

attach(L, {
    "prereq": [
        N("In this problem we find multiples of 3.", "Multiples of 3 are in the 3 times table: 3, 6, 9, 12, 15, 18 ... 30.",
          ["Count in 3s.", "Circle each number you say.", "20 is not there."], "Frame: “___ is a multiple of 3.”", "Multiplication chart: the 3 column.",
          "Circling 20. Response: “Count in 3s: 18, 21. Is 20 there?”", tools=[MC(3)]),
        N("In this problem we divide.", "12 shared into 3 groups: 4 in each.", ["Share 12 counters into 3 groups.", "4 each."], "Frame: “12 ÷ 3 = 4.”",
          "12 counters and 3 circles.", "Writing 9. Response: “How many in each group?”", tools=[MC(3)]),
        N("In this problem we divide tens and ones.", "60 ÷ 3 = 20, 3 ÷ 3 = 1. 21.", ["Break apart: 60 and 3.", "20 + 1 = 21."],
          "Frame: “63 divided by 3 is equal to 21.”", "Part-whole mat.", "Writing 20. Response: “Divide the ones too.”", tools=[PW(63, [60, 3])]),
    ],
    "ido": [
        N("In this problem we break apart in a new way.", "4 tens do not share into 3 equal groups: 1 ten is left. Exchange it for 10 ones: 30 and 12. Both divide by 3.",
          ["Try 40 and 2. 40 ÷ 3 does not work.", "Use 30 and 12.", "30 ÷ 3 = 10, 12 ÷ 3 = 4.", "10 + 4 = 14."],
          "Frame: “42 can be broken apart into 30 and 12.”", "Base 10: share 4 rods into 3 groups, exchange the last rod.",
          "Writing 13 (40 ÷ 3 as 13). Response: “Does 40 share equally? Test it with rods.”", say="“Does each part divide by 3?”",
          tools=[PVC(42), PW(42, [30, 12])]),
        N("In this problem we break apart into multiples of 3.", "51 = 30 + 21. 30 ÷ 3 = 10, 21 ÷ 3 = 7. 17.", ["30 ÷ 3 = 10.", "21 ÷ 3 = 7.", "10 + 7 = 17."],
          "Frame: “51 divided by 3 is equal to 17.”", "Multiplication chart: find 21 in the 3 column.", "Writing 17 for 21 ÷ 3. Response: “How many 3s make 21?”",
          tools=[PW(51, [30, 21])]),
        N("In this problem we break apart into multiples of 4.", "9 tens do not share into 4 groups. 80 and 16 are multiples of 4: 20 + 4 = 24.",
          ["80 ÷ 4 = 20.", "16 ÷ 4 = 4.", "20 + 4 = 24."], "Frame: “96 can be broken apart into 80 and 16.”", "Count in 4s to 16.",
          "Writing 2 for 80 ÷ 4. Response: “8 tens ÷ 4 = 2 tens = 20.”", tools=[PW(96, [80, 16])]),
    ],
    "wedo": [
        N("In this problem we divide each part.", "30 and 18 are multiples of 3. 10 + 6 = 16.", ["30 ÷ 3 = 10.", "18 ÷ 3 = 6.", "16."],
          "Frame: “48 divided by 3 is equal to 16.”", "Multiplication chart: 18 in the 3 column.", "Writing 6 only. Response: “Add the tens answer.”",
          tools=[PW(48, [30, 18])]),
        N("In this problem we find the missing part.", "72 − 40 = 32. 40 ÷ 4 = 10, 32 ÷ 4 = 8. 18.", ["Missing part: 72 − 40 = 32.", "40 ÷ 4 = 10, 32 ÷ 4 = 8.", "18."],
          "Frame: “72 is 40 and ___.”", "Count on from 40 to 72 on a number line.", "Writing 2 (tens and ones). Response: “40 and what make 72?”",
          tools=[PW(72, [40, 32])]),
        N("In this problem we choose a way to break apart.", "Both parts must be multiples of 3. 30 and 24 are; 50 and 4 are not; 40 and 14 are not.",
          ["Test each part.", "30 and 24 both divide by 3.", "Circle b)."], "Frame: “___ and ___ are both multiples of 3.”",
          "Multiplication chart: is the number in the 3 column?", "Circling a). Response: “Does 4 divide by 3?”", tools=[MC(3)]),
        N("In this problem we test Jaber's way.", "70 and 8 are not multiples of 3, so they do not divide. 60 and 18 do: 20 + 6 = 26.",
          ["Is 70 a multiple of 3? No.", "Use 60 and 18.", "26. Circle False."], "Frame: “Jaber is wrong because ___.”", "Count in 3s to 18.",
          "Circling True. Response: “Does 8 share into 3 groups?”", tools=[PW(78, [60, 18])]),
    ],
    "youdo": [
        N("In this problem we divide each part.", "30 ÷ 3 = 10, 15 ÷ 3 = 5. 15.", ["30 ÷ 3 = 10.", "15 ÷ 3 = 5.", "10 + 5 = 15."],
          "Frame: “45 divided by 3 is equal to ___.”", "Multiplication chart: the 3 column.", "Writing 5. Response: “Add the 2 answers.”",
          tell="“Divide each part. Then add.”", tools=[PW(45, [30, 15])]),
        N("In this problem we divide each part.", "40 ÷ 4 = 10, 16 ÷ 4 = 4. 14.", ["40 ÷ 4 = 10.", "16 ÷ 4 = 4.", "14."],
          "Frame: “56 divided by 4 is equal to ___.”", "Count in 4s to 16.", "Writing 4. Response: “What about the 40?”",
          tell="“2 answers, then add.”", tools=[PW(56, [40, 16])]),
        N("In this problem we find the missing part.", "38 − 20 = 18. 20 ÷ 2 = 10, 18 ÷ 2 = 9. 19.", ["38 − 20 = 18.", "10 + 9 = 19."],
          "Frame: “38 is 20 and ___.”", "Base 10: 3 rods, 8 cubes. Exchange 1 rod.", "Writing 8. Response: “20 and 8 is only 28.”",
          tell="“The 2 parts add to 38.”", tools=[PW(38, [20, 18])]),
        N("In this problem we circle all the good partitions.", "40 and 24, and 32 and 32, are multiples of 4. 54 and 10, and 50 and 14, are not multiples of 4.",
          ["Test each part: in the 4 times table?", "Circle every pair that works."], "Frame: “___ and ___ are multiples of 4.”",
          "Multiplication chart: the 4 column.", "Circling only 1. Response: “More than 1 split can work.”", tell="“More than 1 answer.”", tools=[MC(4)]),
        N("In this problem we divide on the grid.", "57 = 30 + 27. 10 + 9 = 19.", ["Break apart: 30 and 27.", "30 ÷ 3 = 10.", "27 ÷ 3 = 9.", "19."],
          "Frame: “57 can be broken apart into ___ and ___.”", "Draw a part-whole model on the grid.", "Using 50 and 7. Response: “Is 7 a multiple of 3?”",
          tell="“Find 2 multiples of 3.”", tools=[PW(57, [30, 27])]),
        N("In this problem we share crayons.", "Each box holds the same: 75 ÷ 5. 50 ÷ 5 = 10, 25 ÷ 5 = 5. 15.", ["Write 75 ÷ 5.", "50 and 25.", "10 + 5 = 15."],
          "Point to “the same”. Frame: “Each box holds ___ crayons.”", "Draw 5 boxes.", "Writing 70. Response: “Share means divide.”",
          tell="“The same in each means divide.”", tools=[SH(75, 5)]),
        N("In this problem we find the hidden number of girls.", "Huda and her 3 friends are 4 girls. 92 ÷ 4: 80 and 12. 20 + 3 = 23.",
          ["Count: Huda + 3 = 4.", "92 = 80 + 12.", "20 + 3 = 23."], "Frame: “There are ___ girls.”", "Draw 4 stick people.",
          "Dividing by 3. Response: “Count Huda too.”", tell="“Count Huda too.”", tools=[SH(92, 4)], reveals="Finds the hidden divisor (assessment format)."),
        N("In this problem we improve Jassim's method.", "70 and 5 are not multiples of 3. 60 and 15 are: 20 + 5 = 25.", ["Test 70 and 5: no.", "Use 60 and 15.", "20 + 5 = 25."],
          "Frame: “A better way is ___ and ___ because ___.”", "Count in 3s to 15.", "Writing 70 and 5. Response: “Does 5 divide by 3?”",
          tell="“Both parts must be in the 3 times table.”", reveals="Explains the different ways to break apart.", tools=[PW(75, [60, 15])]),
    ],
    "exit": [
        N("In this problem we break apart and divide.", "60 and 21 are multiples of 3. 20 + 7 = 27.", ["Choose 60 and 21.", "20 + 7 = 27."], "Read the question aloud.",
          "Read aloud; no prompting.", "Using 80 and 1. Note it.", reveals="Chooses a multiple split and adds.", tools=[PW(81, [60, 21])]),
        N("In this problem we explain the way to break apart.", "60 and 27 are both multiples of 3, so both divide with none left.", ["Read the choices.", "Circle a)."],
          "Read the choices aloud.", "Read aloud.", "Circling b). Note it.", reveals="Justifies the flexible split.", tools=[MC(3)]),
    ],
})


# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides (def-only)
from lessons import _gd as _gd_s


class _Gs(str):
    pass


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _G(**kw):
    g = _Gs(_gd_s(**kw)); g.kw = kw
    return g


def _add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide")
            kw = dict(getattr(g, "kw", None) or {})
            if kw:
                kw["support"] = s
                p["guide"] = _G(**kw)
            else:                                   # an older note string: add the card after it
                assert g, (L["id"], sec, "no guide")
                p["guide"] = str(g) + _gd_s(support=s)


def _dv(n, a, b, d):
    """support card: n ÷ d by breaking apart n into a and b (both multiples of d)."""
    t, o = divmod(n, 10)
    return _S([f"Show {n}: {t} ten rods and {o} cubes.", f"Share the rods into {d} groups. If a rod is left, swap it for 10 cubes.",
               f"Now the parts are {a} and {b}. Share them: {a // d} and {b // d} in each group.", f"Count 1 group: {n // d}."],
              [f"Draw a part-whole model: {n} into {a} and {b}.", f"Write ÷ {d} under each part: {a // d} and {b // d}.", f"Add: {a // d} + {b // d} = {n // d}."],
              f"“{a} and {b} are both multiples of {d}, so each part shares with none left.”",
              [PVC(n), PW(n, [a, b]), SH(n, d)])


L["warm4_guides"] = [
    _G(intro="In this box we multiply 5 by 4.", steps=["Make 4 groups of 5.", "Count in 5s: 5, 10, 15, 20.", "Write 20."],
       point="5 × 4 is 4 groups of 5, so we count in 5s 4 times.", ell="Frame: “4 groups of 5 is ___.”", tier2="Counters on 4 plates.",
       watch="Writing 9 (adds). Response: “× means groups of.”", tools=[{"k": "array", "rows": 4, "cols": 5}],
       support=_S(["Put 5 counters on each of 4 plates.", "Count in 5s: 20."], ["Draw 4 rows of 5 dots.", "Count each row: 5, 10, 15, 20."],
                  "“4 groups of 5 is 20.”", [{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "array", "rows": 4, "cols": 5}])),
    _G(intro="In this box we find half of 18.", steps=["Share 18 into 2 equal groups.", "Count 1 group: 9.", "Write 9."],
       point="Half means 2 equal parts, so we share 18 into 2 equal groups.", ell="Frame: “Half of 18 is ___.”", tier2="18 counters and 2 plates.",
       watch="Writing 8 (takes 10). Response: “Are the 2 groups equal?”", tools=[{"k": "counters", "n": 18, "rows": 9}],
       support=_S(["Take 18 counters.", "Share them onto 2 plates, 1 at a time.", "Count 1 plate: 9."], ["Draw a bar of 18 split into 2 equal parts.", "Each part is 9."],
                  "“Half: 2 equal parts.”", [{"k": "barmodel", "mode": "share", "total": 18, "groups": 2, "each": 9}])),
    _G(intro="In this box we add 34 and 25.", steps=["Add the tens: 30 + 20 = 50.", "Add the ones: 4 + 5 = 9.", "50 + 9 = 59."],
       point="We add tens to tens and ones to ones because they are the same kind of thing.", ell="Frame: “34 + 25 = ___.”", tier2="Rods and cubes.",
       watch="Writing 5 9 as 14 (adds all digits). Response: “Tens with tens, ones with ones.”", tools=[{"k": "column", "op": "+", "a": 34, "b": 25}],
       support=_S(["Show 34 and 25 with rods and cubes.", "Put rods together: 5 tens.", "Put cubes together: 9 ones."], ["Draw a line from 34.", "Jump +20 to 54, then +5 to 59."],
                  "“Tens with tens, ones with ones.”", [{"k": "bundles", "tens": 3, "ones": 4}, {"k": "numberline", "from": 30, "to": 60, "step": 1, "jumps": [[34, 54, "+20"], [54, 59, "+5"]]}])),
    _G(intro="In this box we find the missing number.", steps=["Start at 60.", "Count on to 86: 26.", "Write 26."],
       point="Take away and the part left make the whole: 60 + 26 = 86, so 86 − 26 = 60.", ell="Frame: “86 − ___ = 60.”", tier2="A number line 60 to 86.",
       watch="Writing 146 (adds). Response: “Is 60 more or less than 86?”", tools=[{"k": "numberline", "from": 60, "to": 90, "step": 1, "jumps": [[60, 80, "+20"], [80, 86, "+6"]]}],
       support=_S(["Show 86 with rods and cubes.", "Take away cubes and rods until 60 is left.", "Count what you took: 26."], ["Draw a bar: 86 split into 60 and ?.", "Count on from 60: +20, +6."],
                  "“86 is 60 and 26.”", [{"k": "partwhole", "whole": 86, "parts": [60, "?"]}, {"k": "numberline", "from": 60, "to": 90, "step": 1, "jumps": [[60, 80, "+20"], [80, 86, "+6"]]}])),
]

_add_support(L, {
    "prereq": [
        _S(["Count in 3s with cubes: make towers of 3.", "Stop at 12, 18 and 30: these are multiples.", "20 cubes leave 2 over: not a multiple."],
           ["Draw a number line 0 to 30. Jump in 3s.", "Ring the numbers you land on."], "“A multiple of 3 is a number we land on when we count in 3s.”",
           [MC(3), {"k": "numberline", "from": 0, "to": 30, "step": 3, "marks": [12, 18, 20, 30]}]),
        _S(["Share 12 counters onto 3 plates, 1 at a time.", "Count 1 plate: 4."], ["Draw 3 circles. Put 12 dots in turn.", "Each has 4."], "“12 shared into 3 is 4 each.”",
           [SH(12, 3), {"k": "equalgroups", "groups": 3, "each": 4, "total": 12}]),
        _dv(63, 60, 3, 3),
    ],
    "ido": [_dv(42, 30, 12, 3), _dv(51, 30, 21, 3), _dv(96, 80, 16, 4)],
    "wedo": [_dv(48, 30, 18, 3), _dv(72, 40, 32, 4),
             _S(["Show 54 with rods and cubes.", "Try each split: can each part share into 3 groups?", "Only 30 and 24 share with none left."],
                ["Write each pair. Ring the parts in the 3 times table.", "Both ringed: 30 and 24."], "“Both parts must be multiples of 3.”", [MC(3), PW(54, [30, 24])]),
             _dv(78, 60, 18, 3)],
    "youdo": [_dv(45, 30, 15, 3), _dv(56, 40, 16, 4), _dv(38, 20, 18, 2),
              _S(["Show 64 with rods and cubes.", "Try each split: share each part into 4 groups.", "40 and 24, 32 and 32 share with none left."],
                 ["Write each pair. Ring the parts in the 4 times table.", "Both ringed: it works."], "“Both parts must be multiples of 4.”", [MC(4), PW(64, [40, 24])]),
              _dv(57, 30, 27, 3), _dv(75, 50, 25, 5), _dv(92, 80, 12, 4), _dv(75, 60, 15, 3)],
    "exit": [_dv(81, 60, 21, 3),
             _S(["Show 87 with rods and cubes.", "Share 60 into 3 groups: 20 each. Share 27: 9 each.", "No cubes left over."], ["Draw 87 into 60 and 27.", "Ring both in the 3 times table."],
                "“Multiples of 3 share into 3 with none left.”", [MC(3), PW(87, [60, 27])])],
})

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: 2-digit ÷ 1-digit with breaking apart is Grade 4 (4.NBT.B.6)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 4 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'array', 'rows': 4, 'cols': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'counters', 'n': 18, 'rows': 9}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 34 + 25 with your number cards.', choices=[58, 59, 60], answer=59, correct_when='Shows 59 (the number cards): 59'),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[25, 26, 27], answer=26, correct_when='Shows 26 (the number cards): 26', tool={'k': 'numberline', 'from': 60, 'to': 90, 'step': 1, 'jumps': [[60, 80, '+20'], [80, 86, '+6']]}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to all the multiples of 3: 12, 18, 20, 30.', correct_when='Points to 12, 18 and 30', tool={'k': 'multchart', 'col': 3, 'upTo': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 12 ÷ 3 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'multchart', 'col': 3, 'upTo': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 63 ÷ 3 with your number cards.', choices=[20, 21, 22], answer=21, correct_when='Shows 21 (the number cards): 21', tool={'k': 'partwhole', 'whole': 63, 'parts': [60, 3]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 42 ÷ 3 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 10 + 4 = 14', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 42}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 51 ÷ 3 with your number cards.', choices=[16, 17, 18], answer=17, correct_when='Shows 17 (the number cards): 10 + 7 = 17', tool={'k': 'partwhole', 'whole': 51, 'parts': [30, 21]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 96 ÷ 4 with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 (the number cards): 20 + 4 = 24', tool={'k': 'partwhole', 'whole': 96, 'parts': [80, 16]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 48 ÷ 3 with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 10 + 6 = 16', tool={'k': 'partwhole', 'whole': 48, 'parts': [30, 18]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 72 ÷ 4 with your number cards.', choices=[17, 18, 19], answer=18, correct_when='Shows 18 (the number cards): 32; 10 + 8 = 18', tool={'k': 'partwhole', 'whole': 72, 'parts': [40, 32]}),
        dict(mode='point', prompt='Point to the one: which way to break apart helps you find 54 ÷ 3?', correct_when='Points to b) 30 and 24 (both multiples of 3: 10 + 8 = 18)', tool={'k': 'multchart', 'col': 3, 'upTo': 10}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 70 and 8 are not multiples of 3. 60 and 18: 20 + 6 = 26.', tool={'k': 'partwhole', 'whole': 78, 'parts': [60, 18]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 ÷ 3 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 10 + 5 = 15', tool={'k': 'partwhole', 'whole': 45, 'parts': [30, 15]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 56 ÷ 4 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 10 + 4 = 14', tool={'k': 'partwhole', 'whole': 56, 'parts': [40, 16]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 38 ÷ 2 with your number cards.', choices=[18, 19, 20], answer=19, correct_when='Shows 19 (the number cards): 18; 10 + 9 = 19', tool={'k': 'partwhole', 'whole': 38, 'parts': [20, 18]}),
        dict(mode='point', prompt='Point to all the ways to break apart 64 for ÷ 4.', correct_when='Points to b) 40 and 24 and c) 32 and 32 (64 ÷ 4 = 16)', tool={'k': 'multchart', 'col': 4, 'upTo': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 57 ÷ 3 with your number cards.', choices=[18, 19, 20], answer=19, correct_when='Shows 19 (the number cards): 19 (30 ÷ 3 = 10, 27 ÷ 3 = 9)', tool={'k': 'partwhole', 'whole': 57, 'parts': [30, 27]}),
        dict(mode='hold_up', card='number', prompt='Show how many crayons with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15 (50 ÷ 5 = 10, 25 ÷ 5 = 5)', tool={'k': 'barmodel', 'mode': 'share', 'total': 75, 'groups': 5, 'each': 15}),
        dict(mode='hold_up', card='number', prompt='Show how many beads with your number cards.', choices=[22, 23, 24], answer=23, correct_when='Shows 23 (the number cards): 23 (4 girls: 80 ÷ 4 = 20, 12 ÷ 4 = 3)', tool={'k': 'barmodel', 'mode': 'share', 'total': 92, 'groups': 4, 'each': 23}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 60 and 15 (both multiples of 3); 20 + 5 = 25', tool={'k': 'partwhole', 'whole': 75, 'parts': [60, 15]}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 81 ÷ 3 with your number cards.', choices=[26, 27, 28], answer=27, correct_when='Shows 27 (the number cards): 60 and 21; 20 + 7 = 27', tool={'k': 'partwhole', 'whole': 81, 'parts': [60, 21]}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): a) both are multiples of 3', tool={'k': 'multchart', 'col': 3, 'upTo': 10}),
    ],
})
