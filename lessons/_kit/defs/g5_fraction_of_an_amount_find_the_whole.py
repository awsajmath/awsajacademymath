"""G5 · Fraction of an amount - find the whole (G5 W18).
Sources: WRM Year 6 Autumn Block 4 (Fractions B) Step 7 teaching slides, worksheet, TA pre-teach, answers, true or
false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_yb39.py): bar models with the
whole as "?" above, the known amount under the numerator's parts (a brace), the value of one part written in. Route
(Guide D): the known amount is part of the whole; divide by the numerator to find one part, multiply by the
denominator to build the whole. Money is in riyals (QR)."""
from defs._yb08 import row as _row  # picture fixes (G5)
from defs._yb39 import (BOX, SFB, big, fr, vis, fbar, col, choices, mc, tf_rows, done, guide, C, Wb, BAR_T, FB_T, MC_T, EQG_T, PV_T, COL_T, NL_T)

FW = lambda d, k, known, parts=None, w=None: fbar(d, "?", parts=parts or [""] * d, shade=k, under=(0, k - 1, known), w=min(40 * d + 120, 320), h=80, fs=44)

L = dict(
    id="G5_Fraction_of_an_amount_find_the_whole", warm_h=30, check_h=48,
    tools=["barmodel", "fractionbar", "multchart"],
    grade="Grade 5",
    title="Fraction of an amount - find the whole",
    ican="I can find the whole when I know a fraction of it.",
    ccss="5.NF.B.4",
    wrm="WRM Year 6 · Autumn Block 4 · Step 7",
    student_intro="In this lesson we will work back from a part to the whole. We find one part first.",
    warm4=[
        C("9 × 8 =", "72", "Multiply", "fluency"),
        C("7,205 − 3,468 =", "3,737", "Subtract", "last month"),
        Wb(f'A rectangle is 7 cm by 5 cm. Find the area.{big(f"{BOX} square cm")}', "35", "Area of a 7 cm by 5 cm rectangle: ___ square cm", "Area", "last month"),
        Wb(f'Round 6,749 to the nearest 10.{big(BOX)}', "6,750", "Round 6,749 to the nearest 10.", "Place value", "last term"),
    ],
    prereq=[
        dict(q=f'1/3 of 18 = ? Circle.{choices(["6", "15", "54"])}', a="6", slide="1/3 of 18 = ? 6, 15 or 54?"),
        dict(q=f'50 × 5 = ? Circle.{choices(["10", "55", "250"])}', a="250", slide="50 × 5 = ? 10, 55 or 250?"),
        dict(q=f'1 part is 30. Is 30 the whole? Circle.{vis(FW(6, 1, "30", w=360))}{choices(["Yes", "No"])}', a="No: 30 is one part. The whole is 6 parts.",
             slide="1 part of the bar is 30. Is 30 the whole?"),
    ],
    intro=dict(
        vocab=[("whole", "all of it"), ("equal parts", "parts that are the same size"), ("numerator", "the number of parts we know")],
        svg=FW(5, 2, "100", parts=["50", "50", "50", "50", "50"]),
        rule="The amount we know is part of the whole. Divide by the numerator to find one part. Multiply by the denominator to find the whole.",
        stem="If ___ is ___, then one part is ___, so the whole is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Compare. Find the part. Then find the whole.", svg=_row(fbar(3, "18", parts=["?", "", ""], shade=1, w=320, h=80, fs=44), FW(3, 1, "18"), gap=70),  # picture fixes (G5): a bar for each line
             work=fr(f"1/3 of 18 = {BOX}") + fr(f"1/3 of {BOX} = 18"), a="6 and 54",
             notes="SAY: “First line: the whole is 18. One part is 18 ÷ 3 = 6.” “The bar: the whole is ?. One part is 18.” “3 parts: 18 × 3 = 54.” ASK: “Which line has the whole missing?”"),
        dict(prompt="1/6 of a number is 30. Find the number.", svg=FW(6, 1, "30", w=480), work=fr(f"The whole is {BOX}"), a="30 × 6 = 180",
             notes="SAY: “30 is one part, not the whole.” “6 equal parts: 30 × 6 = 180.” Check: 180 ÷ 6 = 30."),
        dict(prompt="2/5 of a number is 100. Find the number.", svg=FW(5, 2, "100", w=480), work=fr(f"One part is {BOX}") + fr(f"The whole is {BOX}"), a="100 ÷ 2 = 50. 50 × 5 = 250.",
             notes="SAY: “100 is 2 parts. Divide by the numerator: 100 ÷ 2 = 50.” “The whole is 5 parts: 50 × 5 = 250.”"),
    ],
    wedo=[
        dict(prompt="5/8 of a number is 75. Find the number.", svg=FW(8, 5, "75", w=520), work=fr(f"One part is {BOX}") + fr(f"The whole is {BOX}"), a="15 and 120",
             notes="Partner A: “75 is 5 parts: 75 ÷ 5 = 15.” Partner B: “8 parts: 15 × 8 = 120.” Swap the roles."),
        dict(prompt="1/4 of the people in a town voted. 125 people voted. Find how many people are in the town.", svg=FW(4, 1, "125", w=440), work=fr(f"{BOX} people"), a="125 × 4 = 500",
             notes="ASK: “Is 125 the whole town?” (No, 1 part.) “4 parts: 500.”"),
        dict(prompt="Dawood says, “3/4 of a number is 24, so the number is 18.” Circle Agree or Disagree.", svg=FW(4, 3, "24", w=440),
             work=choices(["Agree", "Disagree"]) + fr(f"The number is {BOX}"), a="Disagree. 24 ÷ 3 = 8, 8 × 4 = 32. Dawood found 3/4 of 24.",
             notes="ASK: “Is the whole bigger or smaller than 24?” (Bigger: 24 is only part.) “24 ÷ 3 = 8. 8 × 4 = 32.” Dawood found 3/4 OF 24 instead."),
        dict(prompt="2/3 of a number is 40. Circle the number.", work=mc(["60", "20", "80", "27"]), a="a) 60 (40 ÷ 2 = 20, 20 × 3 = 60)",
             notes="ASK: “One part?” (40 ÷ 2 = 20.) “Whole?” (3 × 20 = 60.) 20 is one part; 80 multiplies by 2; 27 is 2/3 of 40."),
    ],
    youdo=[
        dict(stars=1, prompt="1/4 of a number is 9. Find the number.", svg=FW(4, 1, "9", w=440), work=fr(f"The whole is {BOX}"), a="36"),
        dict(stars=1, prompt="1/5 of a number is 12. Find the number.", svg=FW(5, 1, "12", w=460), work=fr(f"The whole is {BOX}"), a="60"),
        dict(stars=1, prompt="2/3 of a number is 18. Find the number.", svg=FW(3, 2, "18", w=420), work=fr(f"One part is {BOX}") + fr(f"The whole is {BOX}"), a="9 and 27"),
        dict(stars=2, prompt="4/7 of a number is 32. Find the number.", svg=FW(7, 4, "32", w=500), work=fr(f"The whole is {BOX}"), a="56 (32 ÷ 4 = 8, 8 × 7 = 56)"),
        dict(stars=2, prompt="Complete.", work=big(f"1/2 of {BOX} = 30") + big(f"1/5 of {BOX} = 30") + big(f"3/5 of {BOX} = 30"), a="60, 150, 50"),
        dict(stars=2, prompt="3/4 of a number is 45. Circle the number.", work=mc(["60", "15", "33.75", "180"]), a="a) 60 (45 ÷ 3 = 15, 15 × 4 = 60)"),
        dict(stars=3, prompt="Noor spends 3/8 of her money on a book. She has QR 40 left. Find the cost of the book.", work=True,
             a="QR 40 is 5/8. 40 ÷ 5 = 8 in one part. The book is 3 parts: 3 × 8 = QR 24."),
        dict(stars=3, prompt="True or false? Circle.", work=tf_rows("1/3 of 60 = 20", "2/5 of 40 = 20"), a="True. False (2/5 of 40 = 16; 2/5 of 50 = 20)."),
    ],
    exit=[
        dict(wide=True, prompt="1/3 of an amount is 20. Find the whole.", svg=FW(3, 1, "20", w=420), work=fr(f"The whole is {BOX}"), a="60"),
        dict(wide=True, prompt="4/5 of an amount is 20. Find one part. Then find the whole.", svg=FW(5, 4, "20", w=460),
             work=fr(f"One part is {BOX}") + fr(f"The whole is {BOX}"), a="5 and 25"),
    ],
)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 4 · Step 7 · Fraction of an amount: find the whole"
L["guide_url"] = "https://drive.google.com/file/d/11Oc5YiaeQ6QQFjB4gsU_wezLWQBADryV/view"
L["guide"] = guide(
    one="If a fraction of an amount is known, find the whole: divide by the numerator to get one part, then multiply by the denominator: “If ___ is ___, then one part is ___, so the whole is ___.”",
    dnm="The amount given is PART of the whole, not the whole. Divide by the numerator (one part), multiply by the denominator (the whole).",
    model="A bar model: the whole is ?, the known amount fills the numerator's parts, one part is found and the empty parts complete the whole.",
    avoid="Multiplying the amount by the fraction (finding a part again). Skipping the bar in word problems.",
    rotate="multiply facts (fluency), subtraction (last month), area (last month), rounding (last term)",
    checks=["1/3 of 18 = 6.", "50 × 5 = 250.", "One part is not the whole."],
    gate="students must be fluent finding a unit fraction OF an amount: if not, rehearse “If 1/4 is ___, then the whole is ___” on a 4-part bar (instructional assistant pre-teach).",
    vocab=[("whole", "all of it"), ("equal parts", "parts the same size"), ("numerator", "the number of parts we know")],
    words=["“Is this amount the whole, or just part of it?”", "“How many equal parts does the bar have?”",
           "“What is one part worth?”", "“How do you build the whole from one part?”"],
    routine="Read it, draw the bar, say “one part is ___”, find the whole, check by finding the fraction of it.",
    route=["Contrast: 1/3 of 18 = 6, but 1/3 of ? = 18 gives 54.", "1/6 is 30: whole 180.", "2/5 is 100: one part 50, whole 250."],
    ido_watch=["<b>Treats the amount as the whole:</b> “Shade what you know. Is the bar full?”", "<b>Multiplies by the numerator:</b> “One part × how many parts in the whole?”"],
    talk="Partner A finds one part (÷ numerator), partner B builds the whole (× denominator). Swap.",
    wedo_watch=["<b>Dawood finds 3/4 OF 24:</b> “Here 24 is the part. The answer is the whole.”", "<b>Forgets one part first for 5/8:</b> “75 is 5 parts. Divide by 5.”"],
    stuck="Forced choice: “Is this the whole or a part?” then “What is one part worth?” Unit fractions first.",
    indep="Check every student's first ★ problem within 2 minutes. Bar strips and a multiplication chart on the tables.",
    skip="Protect: unit and simple non-unit fractions with a bar (★). Leave the ★★★ money problem until the 2 steps are secure.",
    exits=["1/3 is 20: whole 60. Shows: unit fraction × denominator.", "4/5 is 20: one part 5, whole 25. Shows: the 2-step method."],
    show="Show 5/8 of an amount = 75 with a bar. “What is one part? What is the whole? How do you know?” (15, 120.)",
    stems="“It is only part of the whole.” “One part is ___, because I divided by the numerator.” “The whole is ___, because I multiplied by the denominator.”",
    support="Bar strips, a multiplication chart, grid paper.",
)

for p, g in zip(L["prereq"], [
    dict(intro="In this problem we find a third of 18.", point="18 ÷ 3 = 6.", ell="Frame: “1/3 of 18 is ___.”",
         tier2="18 counters in 3 groups.", watch="Circling 54. Response: “A third is smaller than 18.”", stuck="Gate: rehearse unit fractions of amounts first.", tools=[BAR_T(18, 3, 6)]),
    dict(intro="In this problem we multiply 50 by 5.", point="5 × 5 tens = 25 tens = 250.", ell="Frame: “50 × 5 = ___.”",
         tier2="Count in 50s.", watch="Circling 55. Response: “× means groups of.”", tools=[MC_T(5)]),
    dict(intro="In this problem we decide if 30 is the whole.", point="30 fills 1 of 6 parts: it is one part, not the whole.", ell="Frame: “30 is one ___.”",
         tier2="Point to the shaded part, then the whole bar.", watch="Circling Yes. Response: “Is the bar full?”", tools=[FB_T(6, 1)]),
]): p["g"] = g
for p, g in zip(L["ido"], [
    dict(intro="In this problem we compare finding a part and finding the whole.", point="First line: the whole is known, find a part (÷). Second line and the bar: a part is known, find the whole (×). They are inverses.",
         steps=["First line: 18 ÷ 3 = 6.", "Second line: one part is 18.", "3 parts: 18 × 3 = 54."],
         say="“Which line has the whole missing?”", student="“1/3 of 54 is 18.”",
         ell="Point to the ? on the bottom bar.", tier2="Draw a bar for the first line too: 18 split into 3.", watch="Writing 6 for both. Response: “In the second line, 18 is one part.”", tools=[BAR_T(18, 3, 6), BAR_T(54, 3, 18)]),
    dict(intro="In this problem 1/6 of a number is 30.", point="30 is one of 6 equal parts, so the whole is 6 × 30 = 180.",
         steps=["30 is 1 part.", "The whole has 6 parts.", "30 × 6 = 180.", "Check: 180 ÷ 6 = 30."],
         say="“Is 30 the whole, or part of it?”", student="“If 1/6 is 30, the whole is 180.”",
         ell="Frame: “It is only part of the whole.”", tier2="Write 30 in every part, then add.", watch="Writing 5 (30 ÷ 6). Response: “Is the whole bigger or smaller than 30?”", tools=[BAR_T(180, 6, 30)]),
    dict(intro="In this problem 2/5 of a number is 100.", point="100 covers 2 parts: 100 ÷ 2 = 50 in one part; 5 parts make 250.",
         steps=["100 is 2 parts.", "100 ÷ 2 = 50.", "5 parts: 50 × 5 = 250."],
         say="“How many parts does 100 cover?”", student="“If 2/5 is 100, one fifth is 50 and the whole is 250.”",
         ell="Frame: “One part is ___.”", tier2="Write 50 in each part.", watch="Writing 500 (100 × 5). Response: “100 is TWO parts. Divide by 2 first.”", tools=[BAR_T(250, 5, 50)]),
]): p["g"] = g
for p, g in zip(L["wedo"], [
    dict(intro="In this problem 5/8 of a number is 75.", point="75 ÷ 5 = 15; 15 × 8 = 120.",
         steps=["75 is 5 parts.", "75 ÷ 5 = 15.", "15 × 8 = 120."],
         ell="Partners say the stem.", tier2="Write 15 in each part.", watch="Writing 75 × 8. Response: “Find one part first.”", tools=[BAR_T(120, 8, 15)]),
    dict(intro="In this problem 125 people voted.", point="125 is 1/4 of the town: 125 × 4 = 500.",
         steps=["125 is 1 part.", "4 parts in the whole.", "500 people."],
         ell="Pre-teach “voted” and “town”.", tier2="Count in 125s.", watch="Writing 31.25. Response: “Is 125 the whole town?”", tools=[BAR_T(500, 4, 125)]),
    dict(intro="In this problem we check Dawood.", point="24 is the part. 24 ÷ 3 = 8, 8 × 4 = 32. Dawood found 3/4 of 24.",
         steps=["24 is 3 parts.", "24 ÷ 3 = 8.", "8 × 4 = 32. Disagree."],
         ell="Frame: “I disagree because ___.”", tier2="Bar on the table.", watch="Agreeing. Response: “Can the whole be smaller than its part?”", tools=[BAR_T(32, 4, 8)]),
    dict(intro="In this problem we choose the whole.", point="40 ÷ 2 = 20, 20 × 3 = 60.",
         steps=["40 is 2 parts.", "One part: 20.", "Whole: 60. Circle a)."],
         ell="Read the choices aloud.", tier2="Draw a 3-part bar.", watch="Circling 20. Response: “That is one part.”", tools=[BAR_T(60, 3, 20)]),
]): p["g"] = g
for p, g in zip(L["youdo"], [
    dict(intro="In this problem 1/4 of a number is 9.", point="9 is one part: 9 × 4 = 36.",
         steps=["1. 9 is 1 part.", "2. 4 parts.", "3. 9 × 4 = 36."], tell="“Is 9 the whole? No: it is one part.”",
         ell="Frame: “If 1/4 is 9, the whole is ___.”", tier2="Write 9 in each part.", watch="Writing 2.25. Response: “The whole is bigger.”", tools=[BAR_T(36, 4, 9)]),
    dict(intro="In this problem 1/5 of a number is 12.", point="12 × 5 = 60.",
         steps=["1. 12 is 1 part.", "2. 5 parts.", "3. 60."], tell="“Multiply by the denominator.”",
         ell="Frame: “The whole is ___.”", tier2="Count in 12s.", watch="Writing 17 (12 + 5). Response: “5 parts of 12.”", tools=[BAR_T(60, 5, 12)]),
    dict(intro="In this problem 2/3 of a number is 18.", point="18 ÷ 2 = 9; 9 × 3 = 27.",
         steps=["1. 18 is 2 parts.", "2. One part: 9.", "3. Whole: 27."], tell="“Find one part first.”",
         ell="Frame: “One part is ___.”", tier2="Write 9 in each part.", watch="Writing 54 (18 × 3). Response: “18 is 2 parts.”", tools=[BAR_T(27, 3, 9)]),
    dict(intro="In this problem 4/7 of a number is 32.", point="32 ÷ 4 = 8; 8 × 7 = 56.",
         steps=["1. 32 ÷ 4 = 8.", "2. 8 × 7 = 56."], tell="“Divide by the numerator, multiply by the denominator.”",
         ell="Frame: “If 4/7 is 32, one part is ___.”", tier2="Multiplication chart.", watch="Writing 224 (32 × 7). Response: “One part first.”", tools=[BAR_T(56, 7, 8)]),
    dict(intro="In this problem we find 3 wholes for 30.", point="1/2 of 60, 1/5 of 150 and 3/5 of 50 are all 30.",
         steps=["1. 30 × 2 = 60.", "2. 30 × 5 = 150.", "3. 30 ÷ 3 = 10, 10 × 5 = 50."], tell="“Each line is a new bar.”",
         ell="Frame: “If ___ is 30, the whole is ___.”", tier2="Draw a small bar for each.", watch="Writing 150 for 3/5. Response: “30 is 3 parts here.”", tools=[BAR_T(50, 5, 10)]),
    dict(intro="In this problem we choose the whole.", point="45 ÷ 3 = 15; 15 × 4 = 60.",
         steps=["1. 45 is 3 parts.", "2. One part: 15.", "3. Whole: 60. Circle a)."], tell="“The whole is bigger than 45.”",
         ell="Read the choices aloud.", tier2="Draw a 4-part bar.", watch="Circling 33.75 (3/4 of 45). Response: “45 is the part, not the whole.”", tools=[BAR_T(60, 4, 15)]),
    dict(intro="In this problem Noor buys a book.", point="QR 40 left is 5/8: one part QR 8; the book is 3 parts: QR 24.",
         steps=["1. Left: 8 − 3 = 5 parts.", "2. 40 ÷ 5 = 8 in one part.", "3. Book: 3 × 8 = QR 24."], tell="“The QR 40 is what is LEFT, not the book.”",
         ell="Pre-teach “left” and “cost”.", tier2="Draw an 8-part bar; shade 3 for the book.", watch="Answering 15 (3/8 of 40). Response: “40 is 5 parts.”",
         reveals="Works back from the remainder.", tools=[BAR_T(64, 8, 8)]),
    dict(intro="In this problem we decide true or false.", point="1/3 of 60 = 20: true. 2/5 of 40 = 16, not 20: false.",
         steps=["1. 60 ÷ 3 = 20. True.", "2. 40 ÷ 5 = 8, 8 × 2 = 16.", "3. False."], tell="“Check each one.”",
         ell="Frame: “It is false because ___.”", tier2="Bars.", watch="True for both. Response: “Work out 2/5 of 40.”", reveals="Checks by finding the part.", tools=[BAR_T(40, 5, 8)]),
]): p["g"] = g
for p, g in zip(L["exit"], [
    dict(intro="In this problem 1/3 of an amount is 20.", point="20 × 3 = 60.", ell="Read the task aloud once.",
         tier2="No prompting.", watch="6.67 or 23. Note it.", reveals="Unit fraction × denominator.", tools=[BAR_T(60, 3, 20)]),
    dict(intro="In this problem 4/5 of an amount is 20.", point="20 ÷ 4 = 5; 5 × 5 = 25.", ell="Read the task aloud once.",
         tier2="No prompting.", watch="16 or 100. Note who multiplies the part.", reveals="The 2-step method.", tools=[BAR_T(25, 5, 5)]),
]): p["g"] = g

done(L, ["multiply facts", "subtraction", "area", "rounding"],
     "Read the boxes aloud. Have a multiplication chart, place value counters, squared paper and a number line.",
     dict(intro="In this lesson we will work back from a part to the whole. We find one part first.",
          point="Finding the whole is the inverse of finding a fraction of an amount. The bar shows the known amount fills some parts; one part times the number of parts gives the whole.",
          ell="Pre-teach 3 words with the bar: whole (sweep the bar), equal parts (tap each), numerator (the parts we know).",
          student="“If ___ is ___, then one part is ___, so the whole is ___.” Choral, partner, alone.",
          tier2="Draw the bar for every problem: shade what you know, write one part in every box.",
          watch="Students who multiply the amount by the fraction. Response: “Is this the whole or a part?”"))


# ---------- 26 Nov: visual / concrete support card on every problem + warm-up guides (def-only) ----------
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            ng = type(g)(g + _gd(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


def WS(k, d, known, unit="", say=None):
    """k/d of a number is known: counters on a strip of d boxes, then the bar model."""
    one = known // k
    u = f" {unit}" if unit else ""
    first = (f"Put {known}{u} counters in the first box: that is 1 part." if k == 1 else
             f"Share {known}{u} counters equally into the first {k} boxes: {one} in each.")
    return _S([f"Draw a strip of {d} equal boxes on paper (or use {d} cups).", first, f"Put {one} in every other box. Count all the counters: {one} × {d} = {one * d}."],
              [f"Bar of {d} equal parts with ? above.", f"Shade {k} part{'s' if k > 1 else ''} = {known}. Write {one} in every part.", f"Whole: {one} × {d} = {one * d}."],
              say or f"“{known} is only part of the whole. One part is {one}, so the whole is {one * d}.”",
              [{"k": "barmodel", "mode": "equal", "groups": d, "each": one, "total": "?", "answer": one * d}, FB_T(d, k)])


_add_support(L, {
    "prereq": [
        _S(["Take 18 counters.", "Share them into 3 cups.", "Count one cup: 6."], ["Bar of 18 in 3 equal parts: 6 each."], "“1 third of 18: 3 equal parts, take 1.”",
           [BAR_T(18, 3, "?"), EQG_T(3, 6)]),
        _S(["Make 5 groups of 5 ten rods.", "Count the rods: 25 tens.", "25 tens = 250."], ["Draw 5 bars of 50. Count in 50s: 50, 100, 150, 200, 250."], "“5 groups of 50 is 250.”",
           [{"k": "barmodel", "mode": "equal", "groups": 5, "each": 50, "total": "?", "answer": 250}, {"k": "bundles", "tens": 25, "ones": 0}]),
        _S(["Draw a strip of 6 boxes. Put 30 counters in the first box.", "The other 5 boxes are empty: the strip is not full.", "30 is 1 part, not the whole."],
           ["Shade 1 of 6 parts. Write 30 in it."], "“Is the bar full? No, so 30 is one part.”", [FB_T(6, 1), {"k": "barmodel", "mode": "equal", "groups": 6, "each": 30, "total": "?", "answer": 180}]),
    ],
    "ido": [
        _S(["Line 1: share 18 counters into 3 cups: 6 in one cup.", "Line 2: put 18 counters in 1 cup. Fill 3 cups the same: 54."],
           ["Draw 2 bars: 18 split into 3 parts; then 3 parts of 18 with ? above."], "“First line: the whole is 18. Second line: one part is 18.”",
           [BAR_T(18, 3, "?"), {"k": "barmodel", "mode": "equal", "groups": 3, "each": 18, "total": "?", "answer": 54}]),
        WS(1, 6, 30), WS(2, 5, 100),
    ],
    "wedo": [WS(5, 8, 75), WS(1, 4, 125, "people"), WS(3, 4, 24, say="“24 is 3 parts. The whole must be bigger than 24: 32.”"), WS(2, 3, 40)],
    "youdo": [WS(1, 4, 9), WS(1, 5, 12), WS(2, 3, 18), WS(4, 7, 32),
              _S(["Draw 3 strips: 2 boxes, 5 boxes, 5 boxes.", "Strip 1: 30 in 1 box: whole 60. Strip 2: 30 in 1 box: whole 150.", "Strip 3: share 30 into 3 boxes (10 each): whole 50."],
                 ["Draw 3 bars with ? above. Write one part in every box."], "“Each line is a new bar. Find one part, then the whole.”",
                 [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 30, "total": "?", "answer": 60}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 10, "total": "?", "answer": 50}]),
              WS(3, 4, 45),
              _S(["Draw 8 boxes. Shade 3 for the book.", "Share QR 40 (QR 1 notes) into the 5 empty boxes: QR 8 each.", "The book: 3 boxes × QR 8 = QR 24."],
                 ["Bar of 8 parts: 3 parts book, 5 parts = QR 40.", "One part: QR 8."], "“The QR 40 left is 5 parts.”",
                 [{"k": "barmodel", "mode": "equal", "groups": 8, "each": 8, "total": "?", "unit": "QR", "answer": 64}, {"k": "coins", "bills": [5, 1, 1, 1], "price": "QR 8"}]),
              _S(["Share 60 counters into 3 cups: 20. True.", "Share 40 counters into 5 cups: 8. Take 2 cups: 16, not 20. False."], ["Draw both bars and write one part in each."],
                 "“Check each line by finding the part.”", [BAR_T(60, 3, "?"), BAR_T(40, 5, "?")])],
    "exit": [WS(1, 3, 20), WS(4, 5, 20)],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 9 × 8.", steps=["Think 10 × 8 = 80.", "Take away one 8: 72.", "Write 72."],
        point="9 groups of 8 is one group less than 10 groups of 8.", ell="Frame: “9 times 8 is ___.”", tier2="Multiplication chart: column 8, down to row 9.",
        watch="Writing 64 or 81. Response: “10 eights is 80. Take one 8 away.”", tools=[MC_T(8), {"k": "array", "rows": 9, "cols": 8}],
        support=_S(["Make 9 rows of 8 counters.", "Count 10 rows of 8 would be 80; take 1 row: 72."], ["Draw a 9 by 8 array."], "“9 × 8 = 10 × 8 − 8.”", [{"k": "array", "rows": 9, "cols": 8}])),
    _gd(intro="In this box we subtract 3,468 from 7,205.", steps=["Ones: 5 − 8. 0 tens, so exchange 1 hundred for 10 tens, then 1 ten for 10 ones. 15 − 8 = 7.", "Tens: 9 − 6 = 3.", "Hundreds: 1 − 4: exchange 1 thousand. 11 − 4 = 7.", "Thousands: 6 − 3 = 3. Write 3,737."],
        point="When a place does not have enough, we exchange 1 from the next place.", ell="Frame: “7,205 minus 3,468 is ___.”", tier2="Place value counters on a chart.",
        watch="Writing 4,263 (smaller digit from bigger). Response: “5 − 8: do we have enough ones? Exchange.”",
        tools=[COL_T("-", "7,205", "3,468"), PV_T(7205, ("Th", "H", "T", "O"))],
        support=_S(["Show 7,205 with place value counters.", "Exchange where a place does not have enough.", "Take away 3,468 one place at a time."],
                   ["Number line: 3,468 to 3,500 (32), to 7,000 (3,500), to 7,205 (205).", "32 + 3,500 + 205 = 3,737."], "“We exchange when a place does not have enough.”",
                   [PV_T(7205, ("Th", "H", "T", "O")), NL_T(3400, 7300, 100, labels=[3468, 3500, 7000, 7205], jumps=[[3468, 3500, "+ 32"], [3500, 7000, "+ 3,500"], [7000, 7205, "+ 205"]])])),
    _gd(intro="In this box we find the area of a 7 cm by 5 cm rectangle.", steps=["Area is the squares inside.", "5 rows of 7.", "7 × 5 = 35 square cm."],
        point="A rectangle's area is rows × squares in each row.", ell="Frame: “The area is ___ square cm.”", tier2="Squared paper: draw the rectangle and count.",
        watch="Writing 24 (perimeter). Response: “Area is inside: count the squares.”", tools=[{"k": "array", "rows": 5, "cols": 7, "showTotal": True}, {"k": "grid", "cols": 9, "rows": 7}],
        support=_S(["Cover a 7 by 5 rectangle with square tiles.", "Count the rows: 5 rows of 7."], ["Draw the rectangle on squared paper. 7 × 5 = 35."], "“Area counts the squares inside.”",
                   [{"k": "array", "rows": 5, "cols": 7, "showTotal": True}])),
    _gd(intro="In this box we round 6,749 to the nearest 10.", steps=["The tens before and after: 6,740 and 6,750.", "Halfway is 6,745.", "6,749 is past halfway: 6,750."],
        point="We round to the closer ten; 6,749 is 1 from 6,750.", ell="Frame: “6,749 is closer to ___.”", tier2="Number line 6,740 to 6,750.",
        watch="Writing 6,700 or 6,740. Response: “Nearest 10: look at the ones digit.”", tools=[NL_T(6740, 6750, 1, labels=[6740, 6745, 6750], marks=[6749])],
        support=_S(["Show 6,749 on a place value chart.", "Look at the ones: 9 ones is 5 or more, so go up."], ["Number line 6,740 to 6,750. Mark 6,749."], "“6,749 is closer to 6,750.”",
                   [PV_T(6749, ("Th", "H", "T", "O")), NL_T(6740, 6750, 1, labels=[6740, 6745, 6750], marks=[6749])])),
]

# the renderer reads each warm-up box guide from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# fractionofset barmodel fractionbar equalgroups (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8}, {"k": "array", "rows": 9, "cols": 8}, {"k": "areamodel", "a": 8, "b": 9, "split": [[8], [5, 4]]}],
        [{"k": "column", "op": "-", "a": "7,205", "b": "3,468", "mode": "steps"}, {"k": "pvchart", "digits": 7205, "cols": ["Th", "H", "T", "O"]}, {"k": "base10", "a": 7205, "b": 3468, "op": "-"}],
        [{"k": "array", "rows": 5, "cols": 7, "showTotal": True}, {"k": "grid", "cols": 9, "rows": 7}, {"k": "multchart", "col": 7, "hit": [5, 7]}],
        [{"k": "numberline", "from": 6740, "to": 6750, "step": 1, "labels": [6740, 6745, 6750], "marks": [6749]}, {"k": "pvchart", "digits": 6749, "cols": ["Th", "H", "T", "O"]}, {"k": "zoomline", "n": "6,749", "round": "10"}],
    ],
    "prereq": [
        [{"k": "fractionofset", "total": 18, "num": 1, "den": 3, "answer": 6}, {"k": "barmodel", "mode": "share", "total": 18, "groups": 3, "each": 6}, {"k": "fractionbar", "den": 3, "shaded": 1, "bars": 1}],
        [{"k": "barmodel", "mode": "equal", "groups": 5, "each": 50, "total": "?", "answer": 250}, {"k": "multchart", "col": 5}, {"k": "barbuilder", "story": "50 × 5 = ? Circle. 10 55 250", "target": {"mode": "equal", "groups": 5, "each": 50, "total": "?", "answer": 250, "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "equal", "groups": 6, "each": 30, "total": "?", "answer": 180}, {"k": "fractionbar", "den": 6, "shaded": 1}, {"k": "barbuilder", "target": {"mode": "equal", "groups": 6, "each": 30, "total": "?", "answer": 180, "k": "barmodel"}}],
    ],
    "ido": [
        [{"k": "fractionofset", "total": 18, "num": 1, "den": 3, "answer": 6}, {"k": "barmodel", "mode": "share", "total": 18, "groups": 3, "each": 6}, {"k": "fractionbar", "den": 3, "shaded": 1, "bars": 1}],
        [{"k": "fractionofset", "total": "?", "num": 1, "den": 6, "unknown": "whole", "answer": 180}, {"k": "barmodel", "mode": "share", "total": 180, "groups": 6, "each": 30}, {"k": "fractionbar", "den": 6, "shaded": 1}],
        [{"k": "fractionofset", "total": "?", "num": 2, "den": 5, "unknown": "whole", "answer": 250}, {"k": "barmodel", "mode": "share", "total": 250, "groups": 5, "each": 50}, {"k": "fractionbar", "den": 5, "shaded": 2}],
    ],
    "wedo": [
        [{"k": "fractionofset", "total": "?", "num": 5, "den": 8, "unknown": "whole", "answer": 120}, {"k": "barmodel", "mode": "share", "total": 120, "groups": 8, "each": 15}, {"k": "fractionbar", "den": 8, "shaded": 5}],
        [{"k": "fractionofset", "total": 500, "num": 1, "den": 4}, {"k": "barmodel", "mode": "share", "total": 500, "groups": 4, "each": 125}, {"k": "fractionbar", "den": 4, "shaded": 1}],
        [{"k": "fractionofset", "total": "?", "num": 3, "den": 4, "unknown": "whole", "answer": 32}, {"k": "barmodel", "mode": "share", "total": 32, "groups": 4, "each": 8}, {"k": "fractionbar", "den": 4, "shaded": 3}],
        [{"k": "fractionofset", "total": "?", "num": 2, "den": 3, "unknown": "whole", "answer": 60}, {"k": "barmodel", "mode": "share", "total": 60, "groups": 3, "each": 20}, {"k": "fractionbar", "den": 3, "shaded": 2}],
    ],
    "youdo": [
        [{"k": "fractionofset", "total": "?", "num": 1, "den": 4, "unknown": "whole", "answer": 36}, {"k": "barmodel", "mode": "share", "total": 36, "groups": 4, "each": 9}, {"k": "fractionbar", "den": 4, "shaded": 1}],
        [{"k": "fractionofset", "total": "?", "num": 1, "den": 5, "unknown": "whole", "answer": 60}, {"k": "barmodel", "mode": "share", "total": 60, "groups": 5, "each": 12}, {"k": "fractionbar", "den": 5, "shaded": 1}],
        [{"k": "fractionofset", "total": "?", "num": 2, "den": 3, "unknown": "whole", "answer": 27}, {"k": "barmodel", "mode": "share", "total": 27, "groups": 3, "each": 9}, {"k": "fractionbar", "den": 3, "shaded": 2}],
        [{"k": "fractionofset", "total": "?", "num": 4, "den": 7, "unknown": "whole", "answer": 56}, {"k": "barmodel", "mode": "share", "total": 56, "groups": 7, "each": 8}, {"k": "fractionbar", "den": 7, "shaded": 4}],
        [{"k": "fractionofset", "total": "?", "num": 1, "den": 2, "unknown": "whole", "answer": 60}, {"k": "barmodel", "mode": "share", "total": 50, "groups": 5, "each": 10}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}],
        [{"k": "fractionofset", "total": "?", "num": 3, "den": 4, "unknown": "whole", "answer": 60}, {"k": "barmodel", "mode": "share", "total": 60, "groups": 4, "each": 15}, {"k": "fractionbar", "den": 4, "shaded": 3}],
        [{"k": "fractionofset", "total": 64, "num": 3, "den": 8}, {"k": "barmodel", "mode": "share", "total": 64, "groups": 8, "each": 8}, {"k": "fractionbar", "den": 8, "shaded": 3, "bars": 1}],
        [{"k": "fractionofset", "total": 60, "num": 1, "den": 3, "answer": 20}, {"k": "barmodel", "mode": "share", "total": 40, "groups": 5, "each": 8}, {"k": "fractionbar", "den": 3, "shaded": 1, "bars": 1}],
    ],
    "exit": [
        [{"k": "fractionofset", "total": "?", "num": 1, "den": 3, "unknown": "whole", "answer": 60}, {"k": "barmodel", "mode": "share", "total": 60, "groups": 3, "each": 20}, {"k": "fractionbar", "den": 3, "shaded": 1}],
        [{"k": "fractionofset", "total": "?", "num": 4, "den": 5, "unknown": "whole", "answer": 25}, {"k": "barmodel", "mode": "share", "total": 25, "groups": 5, "each": 5}, {"k": "fractionbar", "den": 5, "shaded": 4}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 72, "rows": 8}, {"k": "array", "rows": 9, "cols": 8}),
        ({"k": "pvchart", "digits": 7205, "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 3400, "to": 7300, "step": 100, "labels": [3468, 3500, 7000, 7205], "jumps": [[3468, 3500, "+ 32"], [3500, 7000, "+ 3,500"], [7000, 7205, "+ 205"]]}),
        ({"k": "areatiles", "cols": 7, "rows": 5}, {"k": "array", "rows": 5, "cols": 7, "showTotal": True}),
        ({"k": "pvchart", "digits": 6749, "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 6740, "to": 6750, "step": 1, "labels": [6740, 6745, 6750], "marks": [6749]}),
    ],
    "prereq": [
        ({"k": "sharemat", "total": 18, "groups": 3, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 18, "groups": 3, "each": "?"}),
        ({"k": "pvchart", "digits": "50", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 50, "total": "?", "answer": 250}),
        ({"k": "fractionbar", "den": 6, "shaded": 1}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 30, "total": "?", "answer": 180}),
    ],
    "ido": [
        ({"k": "sharemat", "total": 18, "groups": 3, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 18, "groups": 3, "each": "?"}),
        ({"k": "fractionofset", "total": "?", "num": 1, "den": 6, "unknown": "whole", "answer": 180}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 30, "total": "?", "answer": 180}),
        ({"k": "fractionofset", "total": "?", "num": 2, "den": 5, "unknown": "whole", "answer": 250}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 50, "total": "?", "answer": 250}),
    ],
    "wedo": [
        ({"k": "fractionofset", "total": "?", "num": 5, "den": 8, "unknown": "whole", "answer": 120}, {"k": "barmodel", "mode": "equal", "groups": 8, "each": 15, "total": "?", "answer": 120}),
        ({"k": "barmodel", "mode": "equal", "groups": 4, "each": 125, "total": "?", "answer": 500}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "equalgroups", "groups": 4, "each": 8, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 8, "total": "?", "answer": 32}),
        ({"k": "equalgroups", "groups": 3, "each": 20, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 20, "total": "?", "answer": 60}),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 4, "each": 9, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 9, "total": "?", "answer": 36}),
        ({"k": "equalgroups", "groups": 5, "each": 12, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 12, "total": "?", "answer": 60}),
        ({"k": "equalgroups", "groups": 3, "each": 9, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 9, "total": "?", "answer": 27}),
        ({"k": "equalgroups", "groups": 7, "each": 8, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": 8, "total": "?", "answer": 56}),
        ({"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 30, "total": "?", "answer": 60}),
        ({"k": "equalgroups", "groups": 4, "each": 15, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 15, "total": "?", "answer": 60}),
        ({"k": "coins", "bills": [5, 1, 1, 1], "price": "QR 8"}, {"k": "barmodel", "mode": "equal", "groups": 8, "each": 8, "total": "?", "unit": "QR", "answer": 64}),
        ({"k": "sharemat", "total": 60, "groups": 3, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 60, "groups": 3, "each": "?"}),
    ],
    "exit": [
        ({"k": "equalgroups", "groups": 3, "each": 20, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 20, "total": "?", "answer": 60}),
        ({"k": "equalgroups", "groups": 5, "each": 5, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 5, "total": "?", "answer": 25}),
    ],
})
