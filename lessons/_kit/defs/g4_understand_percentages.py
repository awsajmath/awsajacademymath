"""G4 · Understand percentages.
Sources: WRM Y5 Spring Block 3 (Decimals and percentages) Step 12 teaching slides, worksheet, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Percent means parts out of 100: a hundred square is the whole (100%), each
small square is 1%, each column is 10%; a bar of 10 equal parts has 10% in each part (6 parts = 60%, not 6%).
Pictures are redrawn: hundred squares shaded down the columns, percent bars. Test formats: multiple choice,
True / False, "circle all that apply", "Explain why". Year build yb45 (24 Nov)."""
from defs._yb45 import (N, attach, finish_warm, guide, gd, fr, frs, big, calc, Wm, vis, sf, lines, yes_no, mc, tf_rows,
                        choices, big_boxes, finish, hsq, pbar, pcards, MS)
import svg

DG = lambda n, n2=None: {"k": "decimalgrid", "shaded": n, **({"shaded2": n2} if n2 else {})}
FB = lambda s: {"k": "fractionbar", "den": 10, "shaded": s}

WARM4 = [
    calc("9 × 6 =", "54", "Multiply facts", "fluency"),
    Wm(f'Write the decimal.{big("7 tenths = {B}")}', "0.7", "7 tenths = ___", "Decimals", "last week"),
    Wm(big(f"Find {sf(1, 4)} of 32.") + big("{B}"), "8", "Find 1 fourth of 32.", "Fraction of an amount", "last month"),
    calc("465 + 378 =", "843", "Add", "last term"),
]

L = dict(
    id="G4_Understand_percentages", warm_h=40, check_h=46,
    tools=["decimalgrid", "fractionbar", "barmodel", "hundred", "grid"],
    grade="Grade 4",
    title="Understand percentages",
    ican="I can read, write and shade percentages as parts out of 100.",
    ccss="4.NF.C.6, 6.RP.A.3",
    wrm="WRM Year 5 · Spring Block 3 · Step 12",
    prereq=[
        dict(q=f'How many small squares are shaded?{vis(hsq(23, cell=30))}{fr("{B} out of 100")}', a="23", slide="How many small squares out of 100 are shaded?"),
        dict(q=big("100 ÷ 10 = {B}"), a="10", slide="100 ÷ 10 = ___"),
        dict(q=f'Write the shaded part<br>as a fraction.{vis(hsq(30, cell=30))}{big("{F}")}', a="30/100 (or 3/10)",
             slide="3 full columns are shaded. Write it as a fraction."),
    ],
    intro=dict(
        vocab=[("percent", "parts out of 100; the sign is %"), ("whole", "all of it: 100 out of 100 = 100%"),
               ("hundredths", "1 whole split into 100 equal parts")],
        svg=hsq(37, cell=30),
        rule="Percent means out of 100. Each small square is 1%. Each column is 10%. The whole square is 100%.",
        stem="There are ___ parts out of a hundred shaded. This is ___%.",
    ),
    ido=[
        dict(prompt="Find the percent that is shaded.", svg=hsq(49, cell=30),
             work=frs("There are {B} parts out of 100 shaded.", "This is {B}%."), a="49 parts. 49%."),
        dict(prompt="Each part of the bar is 1 tenth of the whole. Find the percent that is shaded.", svg=pbar(6, lab=None, top="100%"),
             work=frs("Each part is {B}%.", "6 parts are {B}%."), a="10%. 60% (not 6%)."),
    ],
    wedo=[
        dict(prompt="Shade 74% of the hundred square.", svg=hsq(0, cell=30).replace("<svg ", '<svg data-write="1" ', 1),
             work=fr("74% = {B} full columns and {B} more squares."), a="7 columns and 4 squares."),
        dict(prompt="Tiny says: “6 out of 10 parts are shaded. That is 6%.” Is Tiny right?", svg=pbar(6, lab="pct"),
             work=yes_no() + fr("The bar shows {B}%."), a="No. Each part is 10%: 60%."),
        dict(prompt="Find the percent that is <b>not</b> shaded.", wide=True,
             work=vis(hsq(65, cell=30)) + frs("Shaded: {B}%", "Not shaded: 100% − 65% = {B}%"), a="65%. 35%."),
        dict(prompt="Which bar shows 50%? Circle it.", svg=svg.stack(pbar(5, lab=None, w=520, h=48), pbar(4, parts=4, lab=None, w=520, h=48),
                                                                     pbar(1, parts=2, lab=None, w=520, h=48), gap=18),
             work=mc(["the top bar", "the middle bar", "the bottom bar", "the top and bottom bars"]),
             a="d) the top and bottom bars (5 of 10 parts and 1 of 2 parts are both half)."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the percent that is shaded.", svg=hsq(28, cell=30),
             work=frs("There are {B} parts out of 100 shaded.", "This is {B}%."), a="28 parts. 28%."),
        dict(stars=1, prompt="Find the percent that is shaded.", svg=hsq(90, cell=30), work=fr("This is {B}%."), a="90%"),
        dict(stars=1, prompt="Each part is 10%. Find the percent that is shaded.", svg=pbar(3, lab="pct"),
             work=fr("This is {B}%."), a="30%"),
        dict(stars=2, prompt="Shade 45% of the hundred square.", svg=hsq(0, cell=30).replace("<svg ", '<svg data-write="1" ', 1),
             work=fr("45% = {B} columns and {B} squares."), a="4 columns and 5 squares."),
        dict(stars=2, prompt="Circle True or False for each one.", wide=True,
             work=tf_rows("100% is the whole.", "50% is half.", "3 tenths of a bar is 3%."), a="True. True. False (3 tenths = 30%)."),
        dict(stars=2, prompt="Circle all the pictures that show 25%.",
             svg=svg.stack(pbar(1, parts=4, lab=None, w=480, h=46), pbar(25, parts=100, lab=None, w=480, h=46).replace('stroke-width="2.4"', 'stroke-width="0.6"'),
                           pbar(2, parts=10, lab=None, w=480, h=46), gap=16),
             work=choices(["top", "middle", "bottom"]), a="top and middle (1 of 4 parts; 25 of 100 parts). Not the bottom (20%)."),
        MS(stars=3, prompt="A plane has 100 seats. 15% of the seats are empty. How many seats are full?",
           work=fr("{B} seats are full."), a="100 − 15 = 85 seats (85%)."),
        dict(stars=3, prompt="Hamad shades 7 parts of a 10-part bar. Hamad says: “That is 7%.” Is Hamad right? Explain why.",
             svg=pbar(7, lab=None, w=520, h=50), work=yes_no() + lines(1), a="No. Each part is 10%, so 7 parts are 70%."),
    ],
    exit=[
        dict(wide=True, prompt="24 small squares are shaded on a hundred square. What percent is shaded?", work=fr("{B}%"), a="24%"),
        dict(wide=True, prompt="A bar has 10 equal parts. 3 parts are shaded. What percent is shaded?", svg=pbar(3, lab=None, w=440, h=46),
             work=fr("{B}%"), a="30% (not 3%)"),
    ],
)
L["student_intro"] = "In this lesson we will learn that percent means parts out of 100."
finish_warm(L, WARM4, "Multiplication chart for box 1; tenths bar for box 2; 32 counters in 4 groups for box 3; grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 3 · Step 12 · Understand percentages"
L["guide_url"] = ""
L["guide"] = guide(
    one="Percent means parts out of 100: “There are 37 parts out of a hundred shaded. This is 37%.”",
    dnm="the whole is always 100%. Each small square is 1%, each column is 10%. 6 out of 10 parts is 60%, not 6%.",
    model="A hundred square (each column 10%) and a bar of 10 equal parts (each part 10%).",
    avoid="Percent of an amount and rules for changing between fractions, decimals and percents (later steps).",
    strands=["multiply facts (fluency)", "decimals (last week)", "fraction of an amount (last month)", "add (last term)"],
    checks=["23 squares shaded: 23 out of 100.", "100 ÷ 10 = 10.", "3 columns shaded: 30 hundredths (3 tenths)."],
    gate="if a student does not see 100 equal parts, each worth 1, shade 5, 10, 30 and 63 squares and say “___ out of 100” before the word percent.",
    vocab=[("percent", "parts out of 100; the sign is %"), ("whole", "all of it: 100%"), ("hundredths", "1 whole split into 100 equal parts")],
    words=["“What does percent mean?”", "“How many parts out of a hundred are shaded?”", "“Is that 6% or 60%? How do you know?”"],
    routine="Read it → count full columns (10% each) → count single squares (1% each) → say “out of 100” → write the %.",
    route=["Hundred square: 100 parts, each 1%.", "49 shaded: 4 columns and 9 squares: 49%.",
           "Bar of 10 parts: each part is 10%, so 6 parts are 60%."],
    ido_watch=["<b>Counts one square at a time:</b> “Count the full columns first. Each is 10%.”",
               "<b>Writes 6% for 6 of 10 parts:</b> “Is the whole 100? Each part is 10%.”"],
    talk="A points to the full columns and says “10, 20, 30 ...”. B counts on the single squares. Both say the stem.",
    wedo_watch=["<b>Shades 74 single squares one by one:</b> “74% is 7 columns and 4 squares.”",
                "<b>Not shaded = shaded:</b> “The whole is 100%. 100 − 65 = ?”"],
    stuck="Shade a friendly percent first (10%, 50%), then return to the problem.",
    indep="Check every student's first ★ problem within 2 minutes. Hundred squares and 10-part bars on every desk.",
    skip="Protect: read and shade percents on a hundred square with the stem. Leave the plane and Hamad (★★★) until reading is secure.",
    exits=["24 squares = 24%: reads “out of 100”.", "3 of 10 parts = 30%: each part is 10%, not 1%."],
    show="Show a hundred square with 6 columns and 5 squares shaded. “What percent? How did you count?” (65%.)",
    stems="“There are ___ parts out of a hundred shaded. This is ___%.” “Each part is worth ___%.”",
    support="Hundred squares, 10-part bars, colored pencils, a decimal grid on the board.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: percent, whole and hundredths.",
                      point="Percent means out of 100. The whole square is 100 parts, so each small square is 1% and each column of 10 is 10%.",
                      ell="Point to the % sign and say “percent: out of 100”. Students echo. Link: cent = 100 (century = 100 years).",
                      student="“There are 37 parts out of a hundred shaded. This is 37%.” Choral, partner, alone.",
                      tier2="A hundred square: cover all but one column: “This column is 10 out of 100: 10%.”",
                      watch="Students who count the whole square, not the shaded parts. Response: “How many of the 100 are shaded?”")

attach(L, {
    "prereq": [
        N("In this problem we count the shaded squares.", "Count full columns (10 each) then single squares: 2 columns and 3 squares = 23 out of 100.",
          "1. Count the full columns: 10, 20. 2. Count on the squares: 21, 22, 23.", "Frame: “23 out of 100 are shaded.”",
          "Count with a finger, column by column.", "Counting one by one and losing track. Response: “Count the full columns first.”", tools=[DG(23)]),
        N("In this problem we divide 100 by 10.", "100 split into 10 equal groups is 10 in each: each column of the square has 10.",
          "1. Think: 10 groups of what make 100? 2. Write 10.", "Frame: “100 ÷ 10 = 10.”", "Show 10 columns of 10 on the hundred square.",
          "Writing 1 or 1,000. Response: “10 × 10 = 100, so 100 ÷ 10 = 10.”", tools=[{"k": "hundred", "start": 1, "end": 100}]),
        N("In this problem we write the shaded part as a fraction.", "3 columns are 30 small squares out of 100: 30 hundredths (3 tenths).",
          "1. Count the shaded squares: 30. 2. Count all the squares: 100. 3. Write 30 over 100.", "Frame: “30 out of 100 are shaded.”",
          "Count the columns: 10, 20, 30.", "Writing 3 over 100. Response: “Each column has 10 squares.”",
          stuck="Gate: if 100 equal parts is not secure, shade 5, 10 and 30 squares and say “___ out of 100” first.", tools=[DG(30)]),
    ],
    "ido": [
        N("In this problem we find the percent shaded.", "4 full columns are 40%, 9 more squares are 9%: 49 out of 100 = 49%.",
          "1. Count the full columns: 40. 2. Count on the squares: 49. 3. Say “49 out of 100 is 49%.”", "Point to the % sign: “percent: out of 100”.",
          "Cover the unshaded part with paper.", "Writing 51 (the unshaded part). Response: “How many are shaded?”",
          say="“How many parts out of a hundred are shaded?”", tools=[DG(49)]),
        N("In this problem the bar has 10 parts.", "The whole bar is 100%. 10 equal parts, so each part is 100 ÷ 10 = 10%. 6 parts are 60%.",
          "1. The whole is 100%. 2. 10 parts: each is 10%. 3. Count 10, 20 ... 60%.", "Frame: “Each part is 10%. 6 parts are 60%.”",
          "Lay the bar on a hundred square: each part covers a column.", "Saying 6%. Response: “6 out of 10 is 60 out of 100.”",
          say="“Is that 6% or 60%? How do you know?”", tools=[FB(6)]),
    ],
    "wedo": [
        N("In this problem we shade 74%.", "74% = 70% + 4%: 7 full columns and 4 single squares.", "1. Shade 7 columns: 70%. 2. Shade 4 squares: 74%.",
          "Frame: “74% is 7 columns and 4 squares.”", "Shade with two colors: columns, then squares.",
          "Shading 74 squares one by one. Response: “Use the columns: 10% each.”", tools=[DG(74)]),
        N("In this problem we check Tiny.", "Each part of a 10-part bar is 10%, so 6 parts are 60%. 6% would be only 6 small squares.",
          "1. Find the value of each part: 10%. 2. Count in tens to 60%.", "Frame: “Tiny is not right because each part is ___.”",
          "Compare the bar with a hundred square.", "Agreeing with Tiny. Response: “Is the whole 10 or 100?”", tools=[FB(6)]),
        N("In this problem we find the part not shaded.", "The whole is 100%. 65% shaded, so 100% − 65% = 35% not shaded.",
          "1. Find the shaded percent. 2. Take it from 100%.", "Frame: “___% is not shaded.”", "Count the white squares by columns.",
          "Writing 65%. Response: “Which part does the question ask for?”", tools=[DG(65)]),
        N("In this problem we find 50%.", "50% is half. 5 of 10 parts and 1 of 2 parts are both half; 4 equal parts with 4 shaded is 100%.",
          "1. Is half the bar shaded? 2. Check each bar.", "Read each choice aloud.", "Fold a paper bar in half.",
          "Circling only the top bar. Response: “Check every bar: is half shaded?”", tools=[FB(5)]),
    ],
    "youdo": [
        N("In this problem we find the percent shaded.", "★ 2 columns and 8 squares = 28 out of 100 = 28%.",
          "1. Count full columns. 2. Count on the squares. 3. Write the %.", "Frame: “There are 28 parts out of a hundred shaded.”",
          "Count columns with a finger.", "Writing 72. Response: “Count the shaded squares.”",
          tell="“Count the full columns first: 10, 20.”", tools=[DG(28)]),
        N("In this problem we find the percent shaded.", "★ 9 full columns = 90 out of 100 = 90%.", "1. Count the columns in tens. 2. Write 90%.",
          "Frame: “This is 90%.”", "Count in tens on a hundred chart.", "Writing 9%. Response: “Each column is 10%.”",
          tell="“Each column is 10%.”", tools=[DG(90)]),
        N("In this problem the bar has 10 parts.", "★ Each part is 10%. 3 parts = 30%.", "1. Each part is 10%. 2. Count 10, 20, 30.",
          "Frame: “3 parts are 30%.”", "Point and count in tens.", "Writing 3%. Response: “Each part is worth 10%.”",
          tell="“The labels tell you: 10% in each part.”", tools=[FB(3)]),
        N("In this problem we shade 45%.", "★★ 45% = 4 columns (40%) and 5 squares (5%).", "1. Shade 4 columns. 2. Shade 5 squares.",
          "Frame: “45% is 4 columns and 5 squares.”", "Shade the columns in one color, the squares in another.",
          "Shading 45 single squares in a row. Response: “Columns first.”", tell="“Use full columns. Each is 10%.”", tools=[DG(45)]),
        N("In this problem we check if each sentence is true.", "★★ 100% is the whole; 50% is half; 3 tenths of a bar is 30%, not 3%.",
          "1. Read a line. 2. Picture the bar or square. 3. Circle True or False.", "Teach True = right, False = not right.",
          "Use a 10-part bar for line 3.", "Calling line 3 true. Response: “3 parts of 10: each part is 10%.”",
          tell="“Think of a bar of 10 parts.”", tools=[FB(3)]),
        N("In this problem we find every picture that shows 25%.", "★★ 1 of 4 equal parts is 25%; 25 of 100 parts is 25%; 2 of 10 parts is 20%.",
          "1. Check each picture. 2. Ask: is it 25 out of 100? 3. Circle all that fit.", "Frame: “This shows 25% because ___.”",
          "Lay each bar on a hundred square.", "Circling only one. Response: “Circle all that apply: check every picture.”",
          tell="“There can be more than 1 answer.”", tools=[DG(25)]),
        N("In this problem we find the full seats.", "★★★ The whole plane is 100 seats (100%). 15% empty, so 85% = 85 seats are full.",
          "1. The whole is 100. 2. Empty: 15. 3. Full: 100 − 15.", "Frame: “___ seats are full.”", "Shade 15 squares for empty seats.",
          "Writing 15. Response: “Which seats does the question ask for?”", tell="“The whole is 100 seats.”", tools=[DG(85)]),
        N("In this problem we check Hamad and explain why.", "★★★ 7 of 10 parts: each part is 10%, so 70%.",
          "1. Find the value of each part. 2. Count to 7 parts. 3. Write why Hamad is not right.",
          "Frame: “Hamad is not right because each part is ___.”", "Compare the bar with a hundred square.",
          "Agreeing with Hamad. Response: “Is the whole 10 or 100?”", tell="“Explain with the bar: what is each part worth?”", tools=[FB(7)]),
    ],
    "exit": [
        N("In this problem we read 24 out of 100.", "24 out of 100 = 24%.", "1. Write 24%.", "Read it aloud.", "Allow a hundred square.",
          "Writing 76%. Note it; reteach “shaded out of 100”.", reveals="Reads “out of 100” as a percent.", tools=[DG(24)]),
        N("In this problem we read a 10-part bar.", "Each part is 10%: 3 parts = 30%.", "1. Each part is 10%. 2. Write 30%.", "Read it aloud.",
          "Allow a hundred square.", "Writing 3%. Note it; reteach the value of each part.", reveals="Knows 3 tenths = 30 hundredths = 30%.", tools=[FB(3), DG(30)]),
    ],
})
big_boxes(L)
finish(L)


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = dict(getattr(g, "kw", {}) or {})
            if kw:
                kw.setdefault("tools", s["tools"]); kw["support"] = s
                p["guide"] = gd(**kw)
            else:
                p["guide"] = g + _gd0(support=s)


def HS(n):
    """hundred square support for n out of 100."""
    c, r = n // 10, n % 10
    return _sup([f"Cover a hundred square with counters: {c} full column{'s' if c != 1 else ''} of 10" + (f" and {r} more." if r else "."), f"Count in 10s, then 1s: {n}."],
                ["Shade the hundred square down the columns.", f"Write: {n} out of 100 = {n}%."],
                f"“{n} parts out of 100 is {n}%.”", [DG(n)])


def BAR(k):
    return _sup([f"Lay 10 tenth strips under 1 whole strip. Each strip is 10%.", f"Pick up {k} strips. Count in 10s: {k * 10}%."],
                [f"Draw a bar of 10 equal parts. Shade {k}.", f"Put a hundred square beside it: {k} columns = {k * 10} squares."],
                f"“The whole is 100%, so each part is 10%. {k} parts is {k * 10}%.”", [FB(k), DG(k * 10)])


_add_support(L, {
    "prereq": [HS(23),
               _sup(["Share 100 counters into 10 equal rows.", "Count one row: 10."], ["Hundred square: 10 columns of 10."], "“10 × 10 = 100, so 100 ÷ 10 = 10.”",
                    [{"k": "array", "rows": 10, "cols": 10, "showTotal": True}]),
               _sup(["Cover 3 columns of a hundred square with counters.", "Count: 30 out of 100."], ["Shade 3 columns. Write 30/100 = 3/10."],
                    "“3 columns are 30 hundredths, or 3 tenths.”", [DG(30)])],
    "ido": [HS(49), BAR(6)],
    "wedo": [HS(74), BAR(6),
             _sup(["Cover 65 squares with red counters. Put yellow counters on the rest.", "Count the yellow: 35."], ["Shade 65. Count the white squares: 35.", "65 + 35 = 100."],
                  "“Shaded and not shaded make 100%.”", [DG(65, 35)]),
             _sup(["Fold 3 same-size paper strips: into 10, 4 and 2 parts.", "Shade 5 tenths, 1 fourth, 1 half. Lay them on top of each other."],
                  ["Draw a line at the middle of each bar. Which bars are shaded to the line?"], "“50% is half.”", [FB(5), {"k": "fractionbar", "den": 2, "shaded": 1}])],
    "youdo": [HS(28), HS(90), BAR(3), HS(45),
              _sup(["Cover the whole hundred square: 100%.", "Cover half: 50 squares.", "Cover 3 columns: 30 squares, 30%."], ["Shade a 10-part bar: 3 parts. Shade a hundred square: 3 columns."],
                   "“3 tenths is 30 out of 100.”", [FB(3), DG(30)]),
              _sup(["Fold a strip into 4 parts. Shade 1: lay it on a hundred square: 25 squares.", "2 tenths covers 20 squares only."],
                   ["Shade 25 on a hundred square. Compare each bar with it."], "“25% is 25 out of 100, the same as 1 fourth.”", [DG(25), {"k": "fractionbar", "den": 4, "shaded": 1}]),
              _sup(["100 counters are the seats. Take away 15 empty ones.", "Count the rest: 85."], ["Bar model: whole 100, parts 15 and ?."],
                   "“100% − 15% = 85%. 85 of 100 seats are full.”", [{"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [15, "?"], "unit": "seats", "answer": 85}, DG(85)]),
              BAR(7)],
    "exit": [HS(24), BAR(3)],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 9 × 6.", steps=["Think 9 groups of 6.", "10 sixes are 60.", "Take 1 six away: 54."],
       point="9 × 6 is 9 groups of 6: 10 groups are 60, so 9 groups are 6 less, 54.", ell="Frame: “9 groups of 6 is 54.”",
       tier2="Read down the 6 column of the multiplication chart to row 9.", watch="Writing 56. Response: “10 sixes take away 1 six.”",
       tools=[{"k": "multchart", "col": 6, "hit": [9, 6]}],
       support=_sup(["Make 9 rows of 6 counters.", "Count 5 rows: 30. Then 4 rows: 24. 54."], ["Draw a 9 by 6 array. Split it after 5 rows."],
                    "“5 sixes and 4 sixes.”", [{"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}])),
    gd(intro="In this box we write 7 tenths as a decimal.", steps=["Tenths is the first place after the point.", "Write 0, the point, 7.", "0.7."],
       point="7 tenths means 7 of 10 equal parts. The 7 goes in the tenths place: 0.7.", ell="Frame: “7 tenths is 0.7.”",
       tier2="Shade 7 parts of a 10-part bar.", watch="Writing 0.07 or 7. Response: “Tenths is the first place.”",
       tools=[{"k": "fractionbar", "den": 10, "shaded": 7}, {"k": "pvchart", "cols": ["O", "t"], "digits": "0.7"}],
       support=_sup(["Put 7 tenth counters on an O | t chart.", "Read it: 0.7."], ["Shade 7 parts of a 10-part bar."], "“7 parts out of 10 is 0.7.”",
                    [{"k": "fractionbar", "den": 10, "shaded": 7}])),
    gd(intro="In this box we find 1 fourth of 32.", steps=["Share 32 into 4 equal groups.", "Each group has 8.", "Write 8."],
       point="1 fourth is 1 of 4 equal parts: 32 ÷ 4 = 8.", ell="Frame: “1 fourth of 32 is 8.”",
       tier2="Share 32 counters onto 4 plates.", watch="Writing 4 or 128. Response: “Share 32 into 4 equal parts.”",
       tools=[{"k": "barmodel", "mode": "share", "total": 32, "groups": 4, "each": "?", "answer": 8}],
       support=_sup(["Share 32 counters onto 4 plates.", "Count one plate: 8."], ["Bar of 32 cut into 4 equal parts. Write 8 in each."],
                    "“A fourth is 1 of 4 equal parts.”", [{"k": "equalgroups", "groups": 4, "each": 8, "total": 32}])),
    gd(intro="In this box we add 465 + 378.", steps=["Ones: 5 + 8 = 13. Write 3, regroup 1 ten.", "Tens: 6 + 7 + 1 = 14. Write 4, regroup 1 hundred.", "Hundreds: 4 + 3 + 1 = 8. Write 843."],
       point="10 ones make 1 ten and 10 tens make 1 hundred, so we exchange twice.", ell="Frame: “10 ones make 1 ten.”",
       tier2="Base 10 on a place value chart.", watch="Writing 7,313. Response: “Can a column hold 13?”",
       tools=[{"k": "column", "op": "+", "a": 465, "b": 378}],
       support=_sup(["Build 465 and 378 with base 10.", "Join the ones: 13, swap 10 for a ten. Join the tens: 14, swap 10 for a hundred.", "Count: 843."],
                    ["Column method on grid paper with the regrouped 1s written small."], "“A column of 10 or more: regroup.”",
                    [{"k": "column", "op": "+", "a": 465, "b": 378}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 6}],
        [{"k": "fractionbar", "den": 10, "shaded": 7}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "7/10"}]}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 7}}],
        [{"k": "barmodel", "mode": "share", "total": 32, "groups": 4, "each": "?", "answer": 8}, {"k": "barbuilder", "story": "Find 1 4 of 32.", "target": {"mode": "share", "total": 32, "groups": 4, "each": "?", "answer": 8}}, {"k": "equalgroups", "groups": 4, "each": 8, "total": 32}],
        [{"k": "column", "op": "+", "a": 465, "b": 378}, {"k": "base10", "a": 465, "b": 378, "op": "+"}, {"k": "pvchart", "digits": "465"}],
    ],
    "prereq": [
        [{"k": "decimalgrid", "shaded": 23}, {"k": "percentgrid", "shaded": 23}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.23"}],
        [{"k": "hundred", "start": 1, "end": 100}, {"k": "pvchart", "digits": "100"}, {"k": "multchart", "col": 10, "hit": [10, 10]}],
        [{"k": "decimalgrid", "shaded": 30}, {"k": "percentgrid", "shaded": 30}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.3"}],
    ],
    "ido": [
        [{"k": "decimalgrid", "shaded": 49}, {"k": "percentgrid", "shaded": 49}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.49"}],
        [{"k": "fractionbar", "den": 10, "shaded": 6}, {"k": "percentgrid", "shaded": 60}, {"k": "decimalgrid", "shaded": 60}],
    ],
    "wedo": [
        [{"k": "decimalgrid", "shaded": 74}, {"k": "percentgrid", "shaded": 74}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.74"}],
        [{"k": "fractionbar", "den": 10, "shaded": 6}, {"k": "percentgrid", "shaded": 60}, {"k": "decimalgrid", "shaded": 60}],
        [{"k": "decimalgrid", "shaded": 65}, {"k": "percentgrid", "shaded": 65}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 1}],
        [{"k": "fractionbar", "den": 10, "shaded": 5}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "5/10"}]}, {"k": "fractionstrips", "dens": [1, 2, 10], "shade": {"10": 5}}],
    ],
    "youdo": [
        [{"k": "decimalgrid", "shaded": 28}, {"k": "percentgrid", "shaded": 28}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.28"}],
        [{"k": "decimalgrid", "shaded": 90}, {"k": "percentgrid", "shaded": 90}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.9"}],
        [{"k": "fractionbar", "den": 10, "shaded": 3}, {"k": "percentgrid", "shaded": 30}, {"k": "decimalgrid", "shaded": 30}],
        [{"k": "decimalgrid", "shaded": 45}, {"k": "percentgrid", "shaded": 45}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}],
        [{"k": "fractionbar", "den": 10, "shaded": 3}, {"k": "percentgrid", "shaded": 30}, {"k": "decimalgrid", "shaded": 30}],
        [{"k": "decimalgrid", "shaded": 25}, {"k": "percentgrid", "shaded": 25}, {"k": "fractionbar", "den": 4, "shaded": 1}],
        [{"k": "decimalgrid", "shaded": 85}, {"k": "percentgrid", "shaded": 85}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.85"}],
        [{"k": "fractionbar", "den": 10, "shaded": 7}, {"k": "percentgrid", "shaded": 70}, {"k": "decimalgrid", "shaded": 70}],
    ],
    "exit": [
        [{"k": "decimalgrid", "shaded": 24}, {"k": "percentgrid", "shaded": 24}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.24"}],
        [{"k": "fractionbar", "den": 10, "shaded": 3}, {"k": "percentgrid", "shaded": 30}, {"k": "decimalgrid", "shaded": 30}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}, {"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}),
        ({"k": "pvchart", "cols": ["O", "t"], "digits": "0.7"}, {"k": "fractionbar", "den": 10, "shaded": 7}),
        ([{"k": "sharemat", "total": 32, "groups": 4, "mode": "share", "answer": 8}, {"k": "equalgroups", "groups": 4, "each": 8, "total": 32}], {"k": "barmodel", "mode": "share", "total": 32, "groups": 4, "each": "?", "answer": 8}),
        ([{"k": "base10", "a": 465, "b": 378, "op": "+"}, {"k": "pvchart", "digits": "465"}], {"k": "column", "op": "+", "a": 465, "b": 378}),
    ],
    "prereq": [
        ({"k": "decimalgrid", "shaded": 23}, {"k": "decimalgrid", "shaded": 23}),
        ({"k": "barmodel", "mode": "share", "total": 100, "groups": 10, "each": "?", "answer": 10}, {"k": "hundred", "start": 1, "end": 100}),
        ({"k": "decimalgrid", "shaded": 30}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.3"}),
    ],
    "ido": [
        ({"k": "decimalgrid", "shaded": 49}, {"k": "decimalgrid", "shaded": 49}),
        ([{"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 6}}, {"k": "fractionbar", "den": 10, "shaded": 6}], {"k": "fractionbar", "den": 10, "shaded": 6}),
    ],
    "wedo": [
        ({"k": "decimalgrid", "shaded": 74}, {"k": "decimalgrid", "shaded": 74}),
        ([{"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 6}}, {"k": "fractionbar", "den": 10, "shaded": 6}], {"k": "fractionbar", "den": 10, "shaded": 6}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": 1}, {"k": "decimalgrid", "shaded": 65, "shaded2": 35}),
        ([{"k": "paperfold", "shape": "strip", "parts": 10, "shade": 5}, {"k": "fractionbar", "den": 10, "shaded": 5}], {"k": "fractionbar", "den": 10, "shaded": 5}),
    ],
    "youdo": [
        ({"k": "decimalgrid", "shaded": 28}, {"k": "decimalgrid", "shaded": 28}),
        ({"k": "decimalgrid", "shaded": 90}, {"k": "decimalgrid", "shaded": 90}),
        ([{"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 3}}, {"k": "fractionbar", "den": 10, "shaded": 3}], {"k": "fractionbar", "den": 10, "shaded": 3}),
        ({"k": "decimalgrid", "shaded": 45}, {"k": "decimalgrid", "shaded": 45}),
        ({"k": "decimalgrid", "shaded": 30}, {"k": "fractionbar", "den": 10, "shaded": 3}),
        ([{"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1}], {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.85"}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [15, "?"], "unit": "seats", "answer": 85}),
        ([{"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 7}}, {"k": "fractionbar", "den": 10, "shaded": 7}], {"k": "fractionbar", "den": 10, "shaded": 7}),
    ],
    "exit": [
        ({"k": "decimalgrid", "shaded": 24}, {"k": "decimalgrid", "shaded": 24}),
        ([{"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 3}}, {"k": "fractionbar", "den": 10, "shaded": 3}], {"k": "fractionbar", "den": 10, "shaded": 3}),
    ],
})
# ---- end best tools ----

# Off-grade audit (Tim, 28 Nov: GCF/LCM and percent are Grade 6; "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: Percentages are Grade 6 (6.RP.A.3); not in the K-5 CCSS."
