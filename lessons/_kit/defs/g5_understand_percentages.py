"""G5 · Understand percentages.
Sources: WRM Y6 Spring Block 4 (Fractions, decimals and percentages) Step 3 teaching slides, worksheet, answers,
TA pre-teach and its Guide D teaching guide (Curriculum Hub). Percent means parts out of 100: a hundred square is the
whole (100%), each small square is 1%; a 100% bar split into 2, 4, 5 or 10 equal parts has 50%, 25%, 20% or 10% in each
part (6 of 10 parts = 60%, not 6%); the part not shaded is 100% minus the part shaded; a percentage can be made many
ways (75% = 50% + 25% = 3 × 25% = 100% − 25%). Finding a percentage of an amount is a later step. Pictures are our own.
Test formats: 4-option multiple choice, circle all that apply, True / False, Explain why, a multi-step problem with a
work grid. Year build yb69."""
import svg
from defs._yb69 import (unstack, N, attach, finish_warm, guide, gd, fr, frs, big, calc, Wm, vis, sf, lines, yes_no, mc, tf_rows,
                        choices, big_boxes, finish, hsq, pbar, pcards, MS)

DG = lambda n: {"k": "decimalgrid", "grid": 100, "shaded": n}
FB = lambda d, s: {"k": "fractionbar", "den": d, "shaded": s}
BM = {"k": "barmodel"}
WHB = lambda: hsq(0, cell=30).replace("<svg ", '<svg data-write="1" ', 1)

WARM4 = [
    calc("7 × 8 =", "56", "Multiply facts", "fluency"),
    Wm(big("Solve: <i>a</i> + 15 = 42") + big("<i>a</i> = {B}"), "27", "Solve: a + 15 = 42", "Algebra", "last week"),
    Wm(big(f"Simplify {sf(6, 8)}.") + big("{F}"), "3 quarters", "Simplify 6 eighths.", "Fractions", "last month"),
    calc("3.6 × 10 =", "36", "Decimals", "last term"),
]

L = dict(
    id="G5_Understand_percentages", warm_h=40, check_h=46,
    tools=["decimalgrid", "fractionbar", "barmodel", "hundred", "grid"],
    grade="Grade 5",
    title="Understand percentages",
    ican="I can read, write and shade percentages as parts out of 100.",
    ccss="6.RP.A.3",
    wrm="WRM Year 6 · Spring Block 4 · Step 3",
    prereq=[
        dict(q=big("200 ÷ 100 = {B}"), a="2", slide="200 ÷ 100 = ___", calc=True),
        dict(q=f'Write the shaded part as a decimal.{vis(hsq(23, cell=28))}{big("{B}")}', a="0.23", slide="23 out of 100 are shaded. Write the decimal."),
        dict(q=big(f'{sf(6, 10)} = {sf("{B}", 100)}'.replace("{B}", "{B}")), a="60 (6/10 = 60/100)", slide="6 tenths = ___ hundredths"),
    ],
    intro=dict(
        vocab=[("percent", "parts out of 100; the sign is %"), ("whole", "all of it: 100 out of 100 = 100%"),
               ("hundredths", "1 whole split into 100 equal parts")],
        svg=hsq(37, cell=30),
        rule="Percent means out of 100. Each small square is 1%. The whole is 100%.",
        stem="There are ___ parts out of 100 shaded. This is ___%.",
    ),
    ido=[
        dict(prompt="Find the percent that is shaded. The squares are not in order.",
             svg=hsq(0, cell=30).replace('fill="white"', 'fill="white"'), work=frs("There are {B} parts out of 100 shaded.", "This is {B}%."),
             a="49 parts. 49%."),
        dict(prompt="The bar is 100%. It has 4 equal parts. Find each part.", svg=pbar(0, parts=4, lab=None, top="100%", blank=(0, 1, 2, 3)),
             work=fr("100% ÷ 4 = {B}%"), a="25% in each part (100 ÷ 4 = 25)."),
    ],
    wedo=[
        dict(prompt="Dana says: “6 parts are shaded. That is 6%.” Is Dana right?", svg=pbar(6, lab=None, top="100%"),
             work=yes_no() + fr("Each part is {B}%. The bar shows {B}%."), a="No. Each part is 10%: 60%."),
        dict(prompt="Find the percent that is shaded. Then find the percent that is <b>not</b> shaded.", wide=True,
             work=vis(hsq(38, cell=30)) + fr("Shaded: {B}%") + big("100% − 38% = {B}%"), a="38%. 62%."),
        dict(prompt="The bar is 100%. It has 5 equal parts. 3 parts are shaded. What percent is shaded?",
             svg=pbar(3, parts=5, lab=None, top="100%"), work=mc(["3%", "20%", "35%", "60%"]), a="d) 60% (each part 20%)."),
        dict(prompt="Circle True or False for each one.", wide=True,
             work=tf_rows("75% = 50% + 25%", "75% = 3 × 25%", "75% = 100% − 20%"), a="True. True. False (100% − 25% = 75%)."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the percent that is shaded.", svg=hsq(81, cell=30),
             work=frs("There are {B} parts out of 100 shaded.", "This is {B}%."), a="81 parts. 81%."),
        dict(stars=1, prompt="Each part is 10%. Find the percent that is shaded.", svg=pbar(9, lab="pct"),
             work=fr("This is {B}%."), a="90%"),
        dict(stars=1, prompt="Shade 85% of the bar. Each part is 10%.", svg=pbar(0, lab=None, write=True),
             work=fr("85% = {B} parts and a half part."), a="8 parts and half of the 9th part."),
        dict(stars=2, prompt="Shade 36% of the hundred square.", svg=WHB(),
             work=fr("Not shaded: {B}%"), a="3 columns and 6 squares shaded. 64% not shaded."),
        dict(stars=2, prompt="Is 1% of this bar shaded? Explain why.", svg=pbar(1, lab=None, w=620, h=56),
             work=yes_no() + fr("1 part is {B}% because the bar has {B} parts."), a="No. The bar has 10 parts, so 1 part is 10%."),
        dict(stars=2, prompt="Circle all the ways to make 80%.", wide=True,
             work=choices(["4 × 20%", "100% − 20%", "50% + 30%", "8 × 1%"]), a="4 × 20%, 100% − 20%, 50% + 30%. Not 8 × 1% (8%)."),
        MS(stars=3, prompt="A class has 100 students. 45% walk to school. 30% come by bus. The rest come by car. What percent come by car?",
           work=fr("{B}% come by car."), a="45% + 30% = 75%. 100% − 75% = 25% by car."),
        dict(stars=3, prompt="Write 2 ways to make 65%.", wide=True,
             work=frs("65% = {B}% + {B}%", "65% = {B}% − {B}%"), a="For example 50% + 15% (or 60% + 5%); 100% − 35% (or 75% − 10%)."),
    ],
    exit=[
        dict(wide=True, prompt="54 squares are shaded on a hundred square.", work=frs("Shaded: {B}%", "Not shaded: {B}%"), a="54%. 46%."),
        dict(wide=True, prompt="A bar has 5 equal parts. 2 parts are shaded. What percent is shaded?", svg=pbar(2, parts=5, lab=None, w=520, h=50),
             work=fr("{B}%"), a="40% (each part is 20%)."),
    ],
)


def _rand49():
    """a hundred square with 49 squares shaded in a scattered pattern (whole columns and single squares), for I Do 1."""
    import re
    s = hsq(0, cell=30)
    pick_ = set(range(0, 30)) | {31, 34, 37, 42, 45, 48, 53, 56, 59, 61, 64, 67, 72, 75, 78, 81, 84, 87, 93}
    assert len(pick_) == 49
    i = [-1]

    def f(m):
        i[0] += 1
        return m.group(0).replace('fill="white"', 'fill="#bfe0f5"') if i[0] in pick_ else m.group(0)
    return re.sub(r'<rect data-cell="0"[^>]*/>', f, s)


L["ido"][0]["svg"] = _rand49()
L["student_intro"] = "In this lesson we will learn that percent means parts out of 100."
finish_warm(L, WARM4, "Multiplication chart for box 1; a bar model for box 2; a fraction wall for box 3; a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 4 · Step 3 · Understand percentages"
L["guide_url"] = "https://drive.google.com/file/d/19JsRQFVbF6i86e6PsmqnWuPYkwr8SpyJ/view"
L["guide"] = guide(
    one="Percent means parts out of 100, so a shaded hundred square shows a percentage: “There are ___ parts out of 100 shaded. This is ___%.”",
    dnm="the whole is always 100%. 6 out of 10 parts is 60%, not 6%: make it out of 100 first. Not shaded = 100% − shaded.",
    model="A hundred square (each small square 1%) and a 100% bar split into 2, 4, 5 or 10 equal parts.",
    avoid="Finding a percentage of an amount (a later step). Calling “out of 10” a percent without making it out of 100.",
    strands=["multiply facts (fluency)", "algebra (last week)", "fractions (last month)", "decimals (last term)"],
    checks=["200 ÷ 100 = 2.", "23 out of 100 shaded = 0.23.", "6 tenths = 60 hundredths."],
    gate="if a hundred square is not read as 100 equal parts, shade 10 squares (“each square is 1%”), then complements to 100% (instructional assistant pre-teach).",
    vocab=[("percent", "parts out of 100; the sign is %"), ("whole", "all of it: 100%"), ("hundredths", "1 whole split into 100 equal parts")],
    words=["“Percent means out of how many?”", "“How many parts of 100 are shaded? So what percent?”", "“Is this out of 100? If not, make it out of 100 first.”",
           "“What percent is NOT shaded? How do you know?”"],
    routine="Read it → shade or point on the hundred square → say “___ out of 100” → write the %.",
    route=["Fix the meaning: percent = out of 100.", "Count shaded parts on a hundred square → say the %.", "Find the not-shaded % with a bond to 100.",
           "Dana's bar: 6 of 10 parts is 60%, not 6%.", "Split a 100% bar into 2, 4, 5, 10 parts.", "Make a % several ways (add, subtract, multiply)."],
    ido_watch=["<b>Counts only full columns:</b> “Order does not matter. Count all the shaded squares.”",
               "<b>Says each part is 1%:</b> “1 part of how many? Only 1 of 100 is 1%.”"],
    talk="A points to the shaded part and says “___ out of 100”. B says the percent and the percent not shaded. Swap.",
    wedo_watch=["<b>Agrees with Dana:</b> “Is the whole 10 or 100? Each part is 10%.”", "<b>Counts the white squares one by one:</b> “100 − 38 = ?”",
                "<b>Picks 3%:</b> “5 parts make 100%. Each part is 20%.”"],
    stuck="Use a friendly percent first (10%, 50%) on the bar, then return to the problem.",
    indep="Check every student's first ★ problem within 2 minutes. Hundred squares and 10-part bars on every desk.",
    skip="Protect: read and shade percents and the not-shaded part. Leave the ★★★ problems (ways to make a %) until reading is secure.",
    exits=["54 shaded: 54%, 46% not shaded (bond to 100).", "2 of 5 parts: 40% (each part 20%)."],
    show="Show a 10-part bar with 4 parts shaded. “Is this 4%? Prove it.” (4 tenths = 40 hundredths = 40%.)",
    stems="“There are ___ parts out of 100 shaded. This is ___%.” “Each part is ___%.” “100% − ___% = ___% not shaded.”",
    support="Hundred squares, 100% bars (2, 4, 5 and 10 parts), colored pencils, a decimal grid on the board.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: percent, whole and hundredths.",
                      point="Percent means out of 100. The whole square is 100 equal parts, so each small square is 1% and the whole is 100%.",
                      ell="Point to the % sign: “percent: out of 100.” Students echo. Link “cent” = 100: a century is 100 years.",
                      student="“There are 37 parts out of 100 shaded. This is 37%.” Choral, partner, alone.",
                      tier2="A hundred square: shade 10 squares and say “10 out of 100 is 10%.” Then 37.",
                      watch="Students who count the whole square, not the shaded parts. Response: “How many of the 100 are shaded?”")

attach(L, {
    "prereq": [
        N("In this problem we divide by 100.", "200 is 2 hundreds. 200 shared into 100 equal groups is 2 in each.", ["Think: 100 × ? = 200.", "Write 2."],
          "Frame: “200 ÷ 100 = 2.”", "Use a place value chart: the digits move 2 places to the right.",
          "Writing 20. Response: “100 × 20 = 2,000. Is that 200?”", tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 200}, {"k": "barmodel", "mode": "share", "total": 200, "groups": 100, "each": "?", "answer": 2}]),
        N("In this problem we read hundredths.", "2 full columns and 3 squares: 23 out of 100 = 23 hundredths = 0.23.",
          ["Count the columns: 10, 20.", "Count on: 21, 22, 23.", "Write 0.23."], "Frame: “23 out of 100 is 0.23.”", "Count with a finger, column by column.",
          "Writing 2.3. Response: “Is it more than 1 whole? No: 0.23.”", tools=[DG(23)]),
        N("In this problem we find an equivalent fraction.", "Each tenth is 10 hundredths, so 6 tenths are 60 hundredths: × 10 top and bottom.",
          ["The bottom: 10 × 10 = 100.", "Do the same to the top: 6 × 10.", "Write 60."], "Frame: “6 tenths is 60 hundredths.”", "Lay a tenths bar on a hundred square.",
          "Writing 6. Response: “What did you do to the bottom? Do it to the top.”",
          stuck="Gate: if 100 equal parts is not secure, shade 10 squares and say “10 out of 100” first.", tools=[FB(10, 6)]),
    ],
    "ido": [
        N("In this problem we find the percent shaded.", "Order does not matter: 3 full columns are 30, then 19 single squares: 49 out of 100 = 49%.",
          ["Count the full columns: 10, 20, 30.", "Count on the single squares: 31 ... 49.", "Say “49 out of 100 is 49%.”"],
          "Point to the % sign: “percent: out of 100.”", "Check off each square as you count it.", "Counting only full columns. Response: “Count every shaded square.”",
          say="“How many parts out of 100 are shaded?”", tools=[DG(49)]),
        N("In this problem we split 100% into 4 parts.", "The whole bar is 100%. 4 equal parts, so each part is 100 ÷ 4 = 25%. 4 × 25% = 100%.",
          ["The whole is 100%.", "4 equal parts: 100 ÷ 4 = 25.", "Write 25% in each part.", "Check: 25 + 25 + 25 + 25 = 100."],
          "Frame: “Each part is 25%.”", "Fold a paper strip into 4.", "Writing 4% or 1%. Response: “The parts must add to 100%.”",
          say="“The whole is 100%. How much is each part?”", tools=[FB(4, 0), {"k": "barmodel", "mode": "share", "total": 100, "groups": 4, "each": "?", "answer": 25, "unit": "%"}]),
    ],
    "wedo": [
        N("In this problem we check Dana.", "Each part of a 10-part bar is 10%, so 6 parts are 60%. 6% is only 6 small squares.",
          ["Find each part: 100 ÷ 10 = 10%.", "Count in tens: 10, 20 ... 60.", "Dana is not right."], "Frame: “Dana is not right because each part is 10%.”",
          "Lay the bar on a hundred square: each part covers a column.", "Agreeing with Dana. Response: “Is the whole 10 or 100?”", tools=[FB(10, 6)]),
        N("In this problem we find the part not shaded.", "The whole is 100%. 38% is shaded, so 100% − 38% = 62% is not shaded.",
          ["Count the shaded: 38%.", "Take it from 100%: 62%.", "Check: 38 + 62 = 100."], "Frame: “100% − 38% = 62% not shaded.”",
          "Count on from 38 to 100 on a number line.", "Counting the white squares one by one. Response: “Use 100 − 38.”", tools=[DG(38)]),
        N("In this problem the bar has 5 parts.", "5 equal parts make 100%, so each part is 20%. 3 parts = 60%.",
          ["100 ÷ 5 = 20: each part is 20%.", "Count 20, 40, 60.", "Circle 60%."], "Read each choice aloud.", "Write 20% in each part first.",
          "Picking 3%. Response: “Each part is 20%, not 1%.”", tools=[FB(5, 3)]),
        N("In this problem we check 3 ways to make 75%.", "75% can be made many ways: 50% + 25%, 3 × 25%, 100% − 25%. 100% − 20% is 80%.",
          ["Work out each side.", "Is it 75%?", "Circle True or False."], "Teach True = right, False = not right.", "Use a 4-part bar: each part 25%.",
          "Calling line 3 true. Response: “100 − 20 = ?”", tools=[FB(4, 3)]),
    ],
    "youdo": [
        N("In this problem we find the percent shaded.", "★ 8 columns and 1 square = 81 out of 100 = 81%.", ["Count full columns.", "Count on the squares.", "Write the %."],
          "Frame: “There are 81 parts out of 100 shaded.”", "Count columns with a finger.", "Writing 19. Response: “Count the shaded squares.”",
          tell="“Count the full columns first: 10, 20, 30 ...”", tools=[DG(81)]),
        N("In this problem the bar has 10 parts.", "★ Each part is 10%. 9 parts = 90%.", ["Each part is 10%.", "Count in tens to 9 parts."],
          "Frame: “9 parts are 90%.”", "Point and count in tens.", "Writing 9%. Response: “Each part is worth 10%.”",
          tell="“The labels tell you: 10% in each part.”", tools=[FB(10, 9)]),
        N("In this problem we shade 85%.", "★ 85% = 8 parts (80%) and half a part (5%), because each part is 10%.", ["Shade 8 parts: 80%.", "Shade half of the next part: 5%."],
          "Frame: “85% is 8 parts and a half part.”", "Write 10% in each part first.", "Shading 8 or 9 parts. Response: “What is half of 10%?”",
          tell="“Half of 1 part is 5%.”", tools=[FB(10, 8)]),
        N("In this problem we shade 36%.", "★★ 36% = 3 columns (30%) and 6 squares (6%). Not shaded = 100% − 36% = 64%.",
          ["Shade 3 columns.", "Shade 6 squares.", "100 − 36 = 64."], "Frame: “64% is not shaded.”", "Shade columns in one color, squares in another.",
          "Writing 36% for not shaded. Response: “Which part does the question ask for?”", tell="“Columns first. Then find what is left.”", tools=[DG(36)]),
        N("In this problem we explain why.", "★★ The bar has 10 equal parts, so 1 part is 10%, not 1%. 1% is 1 part out of 100.",
          ["Count the parts: 10.", "100% ÷ 10 = 10%.", "Write why it is not 1%."], "Frame: “1 part is 10% because the bar has 10 parts.”",
          "Compare the bar with a hundred square.", "Saying yes. Response: “1 part of how many?”", tell="“Count the parts in the bar first.”", tools=[FB(10, 1)]),
        N("In this problem we find every way to make 80%.", "★★ 4 × 20% = 80%; 100% − 20% = 80%; 50% + 30% = 80%; 8 × 1% is only 8%.",
          ["Work out each one.", "Is it 80%?", "Circle all that are 80%."], "Read each card aloud.", "Use a 10-part bar: 80% is 8 parts.",
          "Circling 8 × 1%. Response: “8 × 1 = 8. Is 8% the same as 80%?”", tell="“There can be more than 1 answer. Check every card.”", tools=[FB(10, 8)]),
        N("In this problem we solve a 2-step problem.", "★★★ The whole class is 100%. Walk and bus: 45% + 30% = 75%. The rest: 100% − 75% = 25% by car.",
          ["Add the parts you know: 45 + 30.", "Take it from 100%.", "Write the answer."], "Frame: “___% come by car.”", "Draw a 100% bar split into 3 parts.",
          "Writing 75%. Response: “75% walk or take the bus. What is left?”", tell="“Step 1: add. Step 2: take from 100%.”", tools=[DG(75), {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [45, 30, "?"], "answer": 25, "unit": "%"}]),
        N("In this problem we make 65% 2 ways.", "★★★ A percentage can be made many ways: 50% + 15%, 60% + 5%, 100% − 35%.",
          ["Pick a friendly %: 50% or 100%.", "Find what to add or take.", "Check each way makes 65."], "Frame: “65% = ___% + ___%.”",
          "Use a 10-part bar: 6 parts and a half part.", "Both lines the same way. Response: “Line 2 takes away from a bigger %.”",
          tell="“Start from 50% or 100%.”", reveals="Sees a % as a number that can be made many ways. Skip if overloaded.", tools=[FB(10, 6)]),
    ],
    "exit": [
        N("In this problem we read a hundred square.", "54 out of 100 = 54%. 100 − 54 = 46% not shaded.", ["Write 54%.", "100 − 54."], "Read it aloud.",
          "Allow a hundred square.", "Not shaded = 54%. Note it; reteach the bond to 100.", reveals="Reads % and uses a bond to 100.", tools=[DG(54)]),
        N("In this problem we read a 5-part bar.", "Each part is 100 ÷ 5 = 20%: 2 parts = 40%.", ["Each part is 20%.", "Count 20, 40."], "Read it aloud.",
          "Allow a hundred square.", "Writing 2%. Note it; reteach “each part is ___%”.", reveals="Makes “out of 5” into out of 100.", tools=[FB(5, 2)]),
    ],
})
big_boxes(L)
finish(L)
unstack(L)


# ---------- 26 Nov additions (qw6): support card on every problem, warm-up guides with tools ----------
from lessons import _gd


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def _cards(kind, cards):
    assert len(cards) == len(L[kind]), (kind, len(cards), len(L[kind]))
    for p, c in zip(L[kind], cards):
        p["guide"] = p.get("guide", "") + c


def _tools(kind, i, tools):
    """give a problem with no Tools row its pre-loaded tools (qw6)."""
    import json as _j, html as _h
    p = L[kind][i]
    if 'class="gtools"' not in p.get("guide", "").split("<h4>")[0]:
        p["guide"] = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>' + p.get("guide", "")


def HS(n, extra=None):
    return _sup([f"Use a hundred square (or 100 cubes): 100 small squares is the whole, 100%.", f"Shade (or count) {n} squares: whole columns of 10 first.",
                 f"{n} out of 100 = {n}%." + (f" Not shaded: 100 − {n} = {100 - n}%." if extra is None else "")] + ([extra] if extra else []),
                [f"Hundred square with {n} shaded in columns of 10.", f"Bar of 100%: {n}% and {100 - n}%."], "“Percent means out of 100. Each small square is 1%.”",
                [DG(n), {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [n, "?"], "answer": 100 - n, "unit": "%"}])


def BP(parts, shaded, extra=None):
    each = 100 // parts
    return _sup([f"Cut a 100 cm strip (100%) into {parts} equal parts: {each} cm each.", f"Lay {shaded} parts end to end: {shaded} × {each} = {shaded * each}."] + ([extra] if extra else []),
                [f"Bar of 100% in {parts} parts. Write {each}% in each part.", f"Count: " + ", ".join(str(each * (i + 1)) for i in range(shaded)) + "%."],
                f"“The whole bar is 100%. {parts} equal parts: each is {each}%.”", [FB(parts, shaded), DG(shaded * each)])


_cards("prereq", [
    _sup(["Make 200 with 2 hundred flats.", "Each flat is 100: 2 hundreds."], ["Number line 0 to 200 in jumps of 100."], "“How many 100s make 200?”", [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 200}]),
    _sup(["Count the shaded squares: 2 columns of 10 and 3 more: 23.", "23 hundredths = 0.23."], ["Hundred square with 23 shaded."], "“2 tenths and 3 hundredths.”", [DG(23)]),
    _sup(["Lay a tenths strip with 6 shaded over a hundred square.", "Each tenth covers 10 small squares: 60."], ["Hundred square: 6 columns shaded."], "“1 tenth is 10 hundredths.”", [FB(10, 6), DG(60)]),
])
_cards("ido", [HS(49, "The squares are not in order: count them in 10s with a pencil check."), BP(4, 1, "We find 1 part: 100 ÷ 4 = 25%.")])
_cards("wedo", [BP(10, 6, "Dana counted parts, not percent: each part is 10%, so 60%."), HS(38), BP(5, 3),
                _sup(["Use a 100% strip cut into 4 parts of 25%.", "75% = 3 parts: 50% + 25% and 3 × 25% work.", "100% − 20% = 80%, not 75%."],
                     ["Bar of 100% in quarters; shade 3."], "“Check each one on the bar.”", [FB(4, 3), DG(75)])])
_cards("youdo", [HS(81), BP(10, 9),
                 _sup(["Cut a strip into 10 parts of 10%.", "Shade 8 parts: 80%.", "Shade half of the next part: 5% more. 85%."], ["Bar of 10 parts; 8 shaded and a half."],
                      "“Half of 10% is 5%.”", [FB(20, 17), DG(85)]),
                 HS(36), BP(10, 1, "The bar has 10 parts, so 1 part is 10%, not 1%."),
                 _sup(["Use a 100% strip in parts of 10%.", "Test each: 4 × 20 = 80, 100 − 20 = 80, 50 + 30 = 80, 8 × 1 = 8."], ["Bars for each way."], "“Which ones fill 80 of 100?”",
                      [FB(10, 8), DG(80)]),
                 _sup(["Shade 45 squares (walk) and 30 more (bus) on a hundred square: 75.", "The squares left: 25%."], ["Bar: 100% = 45% + 30% + ?."], "“The 3 groups make the whole class, 100%.”",
                      [DG(75), {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [45, 30, "?"], "answer": 25, "unit": "%"}]),
                 _sup(["Shade 65 squares on a hundred square.", "Split it: 50 + 15, or 60 + 5.", "Or start at 100 and take away 35."], ["Bar of 100%: 65% and 35%."], "“Many ways make the same 65 out of 100.”",
                      [DG(65), {"k": "barmodel", "mode": "partwhole", "whole": 65, "parts": [50, 15], "unit": "%"}])])
_cards("exit", [HS(54), BP(5, 2)])

L["warm4_guides"] = [
    _gd(intro="In this box we use a times fact.", steps=["7 × 8: 7 × 4 = 28.", "Double it: 56."], point="8 sevens is 2 lots of 4 sevens.", ell="Frame: “7 times 8 is ___.”",
        tier2="Multiplication chart: row 7, column 8.", watch="Writing 54.", tools=[{"k": "multchart", "row": 7, "col": 8}],
        support=dict(concrete=["Make 7 rows of 8 counters.", "Split in half: 28 and 28."], visual=["Array 7 by 8 split at 4."], say="“Double 28.”",
                     tools=[{"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}])),
    _gd(intro="In this box we solve an equation.", steps=["a + 15 = 42.", "Undo + 15: 42 − 15.", "a = 27."], point="a and 15 are the parts; 42 is the whole.",
        ell="Frame: “a is ___.”", tier2="Bar: 42 = a + 15.", watch="Writing 57 (adding).", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 42, "parts": ["?", 15], "answer": 27}],
        support=dict(concrete=["Take 42 counters. Take away 15.", "27 are left: a = 27."], visual=["Bar: 42 on top, a and 15 below."], say="“Whole take away the part we know.”",
                     tools=[{"k": "numberline", "from": 10, "to": 45, "step": 1, "labels": [15, 20, 30, 40, 42], "marks": [15, 42], "jumps": [[15, 42, "a"]]}])),
    _gd(intro="In this box we simplify a fraction.", steps=["6 and 8 can both be divided by 2.", "6 ÷ 2 = 3, 8 ÷ 2 = 4.", "3/4."], point="6/8 and 3/4 are the same amount with bigger parts.",
        ell="Frame: “6/8 is the same as ___.”", tier2="Fraction strips: eighths under quarters.", watch="Dividing only the top.",
        tools=[{"k": "fractionlines", "dens": [4, 8], "marks": ["6/8", "3/4"]}],
        support=dict(concrete=["Lay 6 eighth pieces under a quarters strip.", "They match 3 quarters."], visual=["Bar of 8 with 6 shaded; group the parts in 2s."],
                     say="“Same amount, bigger parts.”", tools=[{"k": "fractionlines", "dens": [4, 8], "marks": ["6/8", "3/4"]}])),
    _gd(intro="In this box we multiply a decimal by 10.", steps=["× 10: every digit is worth 10 times as much.", "3 ones become 3 tens; 6 tenths become 6 ones.", "36."],
        point="Each digit moves 1 place to the left because it is worth 10 times as much.", ell="Frame: “3.6 times 10 is ___.”", tier2="Place value chart.", watch="Writing 3.60.",
        tools=[{"k": "pvchart", "cols": ["T", "O", "t"], "digits": 3.6}],
        support=dict(concrete=["Show 3.6 with counters: 3 ones, 6 tenths.", "Swap each counter for one in the next column left: 3 tens, 6 ones."], visual=["Place value chart with arrows 1 place left."],
                     say="“10 times as much.”", tools=[{"k": "pvchart", "cols": ["T", "O", "t"], "digits": 3.6}, {"k": "pvchart", "cols": ["T", "O", "t"], "digits": 36}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# percentgrid decimalgrid fractionbar barmodel (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "row": 7, "col": 8}, {"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}, {"k": "areamodel", "a": 7, "b": 8, "split": [[7], [5, 3]]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 42, "parts": ["?", 15], "answer": 27}, {"k": "numberline", "from": 10, "to": 45, "step": 1, "labels": [15, 20, 30, 40, 42], "marks": [15, 42], "jumps": [[15, 42, "a"]]}, {"k": "barbuilder", "story": "Solve: a + 15 = 42 a =", "target": {"mode": "partwhole", "whole": 42, "parts": ["?", 15], "answer": 27, "k": "barmodel"}}],
        [{"k": "fractionlines", "dens": [4, 8], "marks": ["6/8", "3/4"]}, {"k": "fractionstrips", "dens": [1, 4, 8], "line": "6/8"}, {"k": "fractionbar", "den": 8, "shaded": 6, "bars": 1}],
        [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": 3.6}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [3.6]}, {"k": "base10", "a": "3.6", "op": "show", "whole": "flat"}],
    ],
    "prereq": [
        [{"k": "barmodel", "mode": "share", "total": 200, "groups": 100, "each": "?", "answer": 2}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 200}, {"k": "barbuilder", "story": "200 ÷ 100 =", "target": {"mode": "share", "total": 200, "groups": 100, "each": "?", "answer": 2, "k": "barmodel"}}],
        [{"k": "percentgrid", "shaded": 23}, {"k": "decimalgrid", "grid": 100, "shaded": 23}, {"k": "pvchart", "digits": "0.23", "cols": ["O", "t", "h"]}],
        [{"k": "percentgrid", "shaded": 60}, {"k": "decimalgrid", "grid": 100, "shaded": 60}, {"k": "fractionbar", "den": 10, "shaded": 6}],
    ],
    "ido": [
        [{"k": "percentgrid", "shaded": 49}, {"k": "decimalgrid", "grid": 100, "shaded": 49}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [49, "?"], "answer": 51, "unit": "%"}],
        [{"k": "percentgrid", "shaded": 25}, {"k": "decimalgrid", "grid": 100, "shaded": 25}, {"k": "fractionbar", "den": 4, "shaded": 0}],
    ],
    "wedo": [
        [{"k": "percentgrid", "shaded": 60}, {"k": "decimalgrid", "grid": 100, "shaded": 60}, {"k": "fractionbar", "den": 10, "shaded": 6}],
        [{"k": "percentgrid", "shaded": 38}, {"k": "decimalgrid", "grid": 100, "shaded": 38}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [38, "?"], "answer": 62, "unit": "%"}],
        [{"k": "percentgrid", "shaded": 60}, {"k": "decimalgrid", "grid": 100, "shaded": 60}, {"k": "fractionbar", "den": 5, "shaded": 3}],
        [{"k": "percentgrid", "shaded": 75}, {"k": "decimalgrid", "grid": 100, "shaded": 75}, {"k": "fractionbar", "den": 4, "shaded": 3}],
    ],
    "youdo": [
        [{"k": "percentgrid", "shaded": 81}, {"k": "decimalgrid", "grid": 100, "shaded": 81}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [81, "?"], "answer": 19, "unit": "%"}],
        [{"k": "percentgrid", "shaded": 90}, {"k": "decimalgrid", "grid": 100, "shaded": 90}, {"k": "fractionbar", "den": 10, "shaded": 9}],
        [{"k": "percentgrid", "shaded": 85}, {"k": "decimalgrid", "grid": 100, "shaded": 85}, {"k": "fractionbar", "den": 10, "shaded": 8}],
        [{"k": "percentgrid", "shaded": 36}, {"k": "decimalgrid", "grid": 100, "shaded": 36}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [36, "?"], "answer": 64, "unit": "%"}],
        [{"k": "percentgrid", "shaded": 10}, {"k": "decimalgrid", "grid": 100, "shaded": 10}, {"k": "fractionbar", "den": 10, "shaded": 1}],
        [{"k": "percentgrid", "shaded": 80}, {"k": "decimalgrid", "grid": 100, "shaded": 80}, {"k": "fractionbar", "den": 10, "shaded": 8}],
        [{"k": "percentgrid", "shaded": 75}, {"k": "decimalgrid", "grid": 100, "shaded": 75}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [45, 30, "?"], "answer": 25, "unit": "%"}],
        [{"k": "percentgrid", "shaded": 65}, {"k": "decimalgrid", "grid": 100, "shaded": 65}, {"k": "fractionbar", "den": 10, "shaded": 6}],
    ],
    "exit": [
        [{"k": "percentgrid", "shaded": 54}, {"k": "decimalgrid", "grid": 100, "shaded": 54}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [54, "?"], "answer": 46, "unit": "%"}],
        [{"k": "percentgrid", "shaded": 40}, {"k": "decimalgrid", "grid": 100, "shaded": 40}, {"k": "fractionbar", "den": 5, "shaded": 2}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 56, "rows": 8}, {"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}),
        ({"k": "numberline", "from": 10, "to": 45, "step": 1, "labels": [15, 20, 30, 40, 42], "marks": [15, 42], "jumps": [[15, 42, "a"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 42, "parts": ["?", 15], "answer": 27}),
        ({"k": "fractionbar", "den": 8, "shaded": 6, "bars": 1}, {"k": "fractionlines", "dens": [4, 8], "marks": ["6/8", "3/4"]}),
        ({"k": "pvchart", "cols": ["T", "O", "t"], "digits": 3.6}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [3.6]}),
    ],
    "prereq": [
        ({"k": "base10", "a": 200, "op": "show"}, {"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": "ends", "marks": [200]}),
        ({"k": "pvchart", "digits": "0.23", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "grid": 100, "shaded": 23}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 60}, {"k": "fractionbar", "den": 10, "shaded": 6}),
    ],
    "ido": [
        ({"k": "decimalgrid", "grid": 100, "shaded": 49}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [49, "?"], "answer": 51, "unit": "%"}),
        ({"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "barmodel", "mode": "share", "total": 100, "groups": 4, "each": "?", "answer": 25, "unit": "%"}),
    ],
    "wedo": [
        ({"k": "fractionbar", "den": 10, "shaded": 6}, {"k": "decimalgrid", "grid": 100, "shaded": 60}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 38}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [38, "?"], "answer": 62, "unit": "%"}),
        ({"k": "fractionbar", "den": 5, "shaded": 3}, {"k": "decimalgrid", "grid": 100, "shaded": 60}),
        ({"k": "pvchart", "digits": "3", "cols": ["O"]}, {"k": "fractionbar", "den": 4, "shaded": 3}),
    ],
    "youdo": [
        ({"k": "decimalgrid", "grid": 100, "shaded": 81}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [81, "?"], "answer": 19, "unit": "%"}),
        ({"k": "fractionbar", "den": 10, "shaded": 9}, {"k": "decimalgrid", "grid": 100, "shaded": 90}),
        ({"k": "fractionbar", "den": 20, "shaded": 17}, {"k": "decimalgrid", "grid": 100, "shaded": 85}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 36}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [36, "?"], "answer": 64, "unit": "%"}),
        ({"k": "fractionbar", "den": 10, "shaded": 1}, {"k": "decimalgrid", "grid": 100, "shaded": 10}),
        ({"k": "pvchart", "digits": "4", "cols": ["O"]}, {"k": "fractionbar", "den": 10, "shaded": 8}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 75}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [45, 30, "?"], "answer": 25, "unit": "%"}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 65}, {"k": "barmodel", "mode": "partwhole", "whole": 65, "parts": [50, 15], "unit": "%"}),
    ],
    "exit": [
        ({"k": "decimalgrid", "grid": 100, "shaded": 54}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [54, "?"], "answer": 46, "unit": "%"}),
        ({"k": "fractionbar", "den": 5, "shaded": 2}, {"k": "decimalgrid", "grid": 100, "shaded": 40}),
    ],
})

# Off-grade audit (Tim, 28 Nov: GCF/LCM and percent are Grade 6; "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Percentages are Grade 6 (6.RP.A.3); not in the K-5 CCSS."
