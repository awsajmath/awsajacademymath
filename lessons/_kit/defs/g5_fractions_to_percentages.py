"""G5 · Fractions to percentages.
Sources: WRM Y6 Spring Block 4 (Fractions, decimals and percentages) Step 4 teaching slides, worksheet, answers,
TA pre-teach and its Guide D teaching guide (Curriculum Hub). A percentage is a fraction out of 100: find the number that
makes the denominator 100, multiply the numerator AND the denominator by it, then read the new numerator as the percent
(4 tenths = 40 hundredths = 40%; 3 fifths × 20 = 60 hundredths = 60%). 3 tenths is 30%, not 3%. Finding a percentage of
an amount is a later step. Pictures are our own (a fraction with the same × arrow on top and bottom, hundred squares,
100% bars). Test formats: 4-option multiple choice, circle all that apply, True / False, Explain why, a multi-step
problem with a work grid. Year build yb69."""
from defs._yb69 import (unstack, N, attach, finish_warm, guide, gd, fr, frs, big, calc, Wm, vis, sf, lines, yes_no, mc, tf_rows,
                        choices, big_boxes, finish, hsq, pbar, pcards, MS, scale100, pick)

DG = lambda n: {"k": "decimalgrid", "grid": 100, "shaded": n}
FB = lambda d, s: {"k": "fractionbar", "den": d, "shaded": s}
MC = {"k": "multchart"}

WARM4 = [
    calc("25 × 4 =", "100", "Multiply facts", "fluency"),
    Wm(big("3 m = {B} cm"), "300", "3 m = ___ cm", "Measurement", "last week"),
    Wm(big("Solve: 3<i>b</i> = 21") + big("<i>b</i> = {B}"), "7", "Solve: 3b = 21", "Algebra", "last month"),
    calc("1,250 + 3,680 =", "4,930", "Addition", "last term"),
]

L = dict(
    id="G5_Fractions_to_percentages", warm_h=40, check_h=46,
    tools=["decimalgrid", "fractionbar", "multchart", "barmodel", "grid"],
    grade="Grade 5",
    title="Fractions to percentages",
    ican="I can change a fraction to a percentage by making the denominator 100.",
    ccss="6.RP.A.3",
    wrm="WRM Year 6 · Spring Block 4 · Step 4",
    prereq=[
        dict(q=big("5 × {B} = 100"), a="20", slide="5 × ___ = 100"),
        dict(q=big(f'{sf(17, 100)} = {{B}}%'), a="17%", slide="17 hundredths = ___%"),
        dict(q=big(f'{sf(3, 4)} = {sf("{B}", 8)}'), a="6", slide="3 fourths = ___ eighths"),
    ],
    intro=dict(
        vocab=[("equivalent fractions", "fractions with the same value, different numbers"), ("denominator", "the bottom number: equal parts in 1 whole"),
               ("percent", "parts out of 100; the sign is %")],
        svg=scale100(4, 10, 10),
        rule="Make the denominator 100. Do the same to the numerator. The new numerator is the percent.",
        stem="___ over ___ = ___ over 100, so it is ___%.",
    ),
    ido=[
        dict(prompt="Change 4 tenths to a percentage.", svg=scale100(4, 10, 10, show=()), work="", a="× 10 top and bottom: 40 hundredths = 40%."),
        dict(prompt="Change 3 fifths to a percentage.", svg=scale100(3, 5, 20, show=()), work="", a="× 20 top and bottom: 60 hundredths = 60%."),
    ],
    wedo=[
        dict(prompt="Change 1 fourth to a percentage.", svg=scale100(1, 4, 25, show=()), work="", a="× 25: 25 hundredths = 25%."),
        dict(prompt="Faisal says: “3 tenths is 3%.” Is Faisal right? Circle Yes or No.", svg=pbar(3, lab=None, top="100%"),
             work=yes_no() + big(f'{sf(3, 10)} = {sf("{B}", 100)} = {{B}}%'), a="No. 3 tenths = 30 hundredths = 30%."),
        dict(prompt="Which percent is equal to the fraction? Circle it.", svg=None, work=big(sf(17, 20)) + mc(["17%", "20%", "85%", "37%"]), a="c) 85% (× 5: 85 hundredths)."),
        dict(prompt="Circle True or False for each one.", wide=True,
             work=tf_rows(f"{sf(1, 2)} = 50%", f"{sf(7, 10)} = 7%", f"{sf(2, 5)} = 40%"), a="True. False (70%). True."),
    ],
    youdo=[
        dict(stars=1, prompt="Change 7 tenths to a percentage.", svg=scale100(7, 10, 10, show=("k",)), work="", a="70 hundredths = 70%."),
        dict(stars=1, prompt="Shade 9 tenths of the hundred square. Write the percent.", svg=hsq(0, cell=28).replace("<svg ", '<svg data-write="1" ', 1),
             work=big(f'{sf(9, 10)} = {{B}}%'), a="9 columns shaded. 90%."),
        dict(stars=1, prompt="Change to a percentage.", svg=None, work=big(f'{sf(43, 100)} = {{B}}%'), a="43%"),
        dict(stars=2, prompt="Change 4 fifths to a percentage.", svg=scale100(4, 5, 20, show=()), work="", a="× 20: 80 hundredths = 80%."),
        dict(stars=2, prompt="Change 3 fourths to a percentage.", svg=scale100(3, 4, 25, show=()), work="", a="× 25: 75 hundredths = 75%."),
        dict(stars=2, prompt="Circle all the fractions that equal 20%.", wide=True,
             work=choices([sf(1, 5), sf(2, 10), sf(20, 100), sf(2, 100)]), a=f"1/5, 2/10, 20/100. Not 2/100 (2%)."),
        dict(stars=3, prompt="Look at the fraction. Juan says: “It is 18%.” Dana says: “It is 36%.” Circle who is right. Explain why.", wide=True,
             work=fr(f'{pick("Juan", "Dana")}') + big(f'{sf(18, 50)} = {sf("{B}", 100)} = {{B}}%') + lines(1), a="Dana. × 2 top and bottom: 36 hundredths = 36%."),
        MS(stars=3, prompt="2 fifths of the students come by car. 37% come by bus. The rest walk. Find the percent who walk.",
           work=fr("{B}% walk."), a="2/5 = 40%. 40% + 37% = 77%. 100% − 77% = 23% walk."),
    ],
    exit=[
        dict(prompt="Change 7 tenths to a percentage.", work=fr(f'{sf(7, 10)} = {sf("{B}", 100)} = {{B}}%'), a="70 hundredths = 70%."),
        dict(prompt="Change 3 fifths to a percentage. Show the × number.", work=fr(f'{sf(3, 5)} = {sf("{B}", 100)} = {{B}}%') + fr("I multiplied by {B}."),
             a="× 20: 60 hundredths = 60%."),
    ],
)
L["student_intro"] = "In this lesson we will change fractions to percentages."
finish_warm(L, WARM4, "Multiplication chart for box 1; a meter stick for box 2; a bar model for box 3; the column method for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 4 · Step 4 · Fractions to percentages"
L["guide_url"] = "https://drive.google.com/file/d/1Hbn5k6z5gTK5f2S62mH5yRXGGrIJ6_ac/view"
L["guide"] = guide(
    one="A fraction becomes a percentage when we find an equivalent fraction with denominator 100: “___ over ___ = ___ over 100, so it is ___%.”",
    dnm="multiply the numerator AND the denominator by the same number. The numerator is the percent only when the denominator is 100 (3 tenths is 30%, not 3%).",
    model="The fraction with the same orange × arrow over the top and under the bottom, next to a hundred square.",
    avoid="Finding a percentage of an amount (a later step). Copying the numerator as the percent. Multiplying only the top.",
    strands=["multiply facts (fluency)", "measurement (last week)", "algebra (last month)", "addition (last term)"],
    checks=["5 × 20 = 100.", "17 hundredths = 17%.", "3 fourths = 6 eighths (× 2 top and bottom)."],
    gate="if students say “the numerator is the percent” (3 tenths → 3%), shade 3 tenths on a hundred square first: 30 squares = 30% (instructional assistant pre-teach).",
    vocab=[("equivalent fractions", "same value, different numbers"), ("denominator", "the bottom number"), ("percent", "parts out of 100")],
    words=["“A percentage is a fraction out of how many?”", "“What do we multiply the denominator by to make 100?”",
           "“Do the same to the top. What is the new numerator?”", "“Is the numerator the percent? Only when it is out of 100.”"],
    routine="Read it → find “× what makes 100” → multiply top and bottom → say “___ over 100” → write the %.",
    route=["Recap: 17 over 100 = 17%.", "4 tenths: × 10 top and bottom = 40 hundredths = 40%.", "3 fifths: 5 × 20 = 100, so × 20: 60%.",
           "Practice tenths, then fifths, fourths and twentieths.", "18 fiftieths: × 2 = 36%.", "Multi-step: change to %, add, take from 100%."],
    ido_watch=["<b>Multiplies only the top:</b> “What you do to the bottom, do to the top. Draw both arrows.”",
               "<b>Writes 3% for 3 fifths:</b> “Is it out of 100 yet? Make it out of 100 first.”"],
    talk="A says the × number: “5 × 20 = 100.” B multiplies the top: “3 × 20 = 60, so 60%.” Swap for the next fraction.",
    wedo_watch=["<b>Agrees with Faisal:</b> “Shade 3 tenths on a hundred square. How many squares?”", "<b>Picks 17% for 17 twentieths:</b> “Out of 20, not 100. × 5 first.”",
                "<b>Stuck on fourths:</b> “What × 4 = 100? Count in 25s.”"],
    stuck="Shade the fraction on a hundred square and count the squares, then link it to the × rule.",
    indep="Check every student's first ★ problem within 2 minutes. Hundred squares and multiplication charts on every desk.",
    skip="Protect: tenths and fifths with the × arrows. Leave Juan and Dana and the car problem (★★★) until simple changes are secure.",
    exits=["7 tenths = 70 hundredths = 70% (× 10).", "3 fifths = 60 hundredths = 60% (× 20, shows the × number)."],
    show="Show “3 tenths is 30%” and “3 tenths is 3%”. “Which is right? Prove it with a hundred square.”",
    stems="“___ over ___ = ___ over 100, so it is ___%.” “I multiply the top and the bottom by ___.” “3 tenths is not 3%.”",
    support="Hundred squares, 100% bars, a multiplication chart (find × what = 100), the × arrow picture on the board.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: equivalent fractions, denominator and percent.",
                      point="Equivalent fractions have the same value. A percent is a fraction out of 100, so we make the denominator 100 and read the top.",
                      ell="Point to the bottom number: “denominator.” Trace both × arrows: “same on the top, same on the bottom.” Students echo.",
                      student="“4 over 10 = 40 over 100, so it is 40%.” Choral, partner, alone.",
                      tier2="Shade 4 tenths (4 columns) on a hundred square. Count the squares: 40. “40 out of 100 is 40%.”",
                      watch="Multiplying only the top. Response: “What you do to the bottom, you do to the top.”")


attach(L, {
    "prereq": [
        N("In this problem we find what makes 100.", "Count in 20s: 20, 40, 60, 80, 100. That is 5 jumps, so 5 × 20 = 100.", ["Count in 20s to 100.", "Count the jumps: 5.", "Write 20."],
          "Frame: “5 × 20 = 100.”", "Use a multiplication chart: find 100 in the 5 column.", "Writing 95. Response: “It is ×, not +.”", tools=[{"k": "barmodel", "mode": "equal", "groups": 5, "each": "?", "total": 100, "answer": 20}, {"k": "numberline", "from": 0, "to": 100, "step": 20, "labels": "all"}]),
        N("In this problem we read hundredths as a percent.", "17 out of 100 is 17 hundredths: 17%.", ["The denominator is 100.", "The top is the percent: 17%."],
          "Frame: “17 out of 100 is 17%.”", "Shade 17 squares on a hundred square.", "Writing 0.17%. Response: “Percent means out of 100: just 17.”", tools=[DG(17)]),
        N("In this problem we find an equivalent fraction.", "4 × 2 = 8, so multiply the top by 2 too: 3 × 2 = 6. Same value, smaller parts.",
          ["The bottom: 4 × 2 = 8.", "Same to the top: 3 × 2 = 6.", "Write 6."], "Frame: “3 fourths is 6 eighths.”", "Use a fraction wall.",
          "Writing 7 (adding 4). Response: “The bottom was × 2. Do × 2 to the top.”",
          stuck="Gate: if the numerator is read as the percent, shade fractions on a hundred square first.", tools=[FB(8, 6)]),
    ],
    "ido": [
        N("In this problem we change tenths to a percent.", "10 × 10 = 100, so multiply both by 10: 4 tenths = 40 hundredths. Each tenth is a column of 10 squares.",
          ["What × 10 makes 100? × 10.", "Write × 10 on both arrows.", "4 × 10 = 40.", "40 hundredths = 40%."], "Frame: “4 over 10 = 40 over 100, so it is 40%.”",
          "Shade 4 columns on a hundred square.", "Writing 4%. Response: “Is 4 tenths out of 100? Make it out of 100.”",
          say="“What do we multiply the denominator by to make 100?”", tools=[DG(40), FB(10, 4)]),
        N("In this problem we change fifths to a percent.", "5 × 20 = 100, so multiply both by 20: 3 × 20 = 60. 3 fifths = 60 hundredths = 60%.",
          ["What × 5 makes 100? × 20.", "Write × 20 on both arrows.", "3 × 20 = 60.", "60%."], "Frame: “3 over 5 = 60 over 100, so it is 60%.”",
          "Use a multiplication chart to find 5 × 20.", "Multiplying only the bottom. Response: “Do the same to the top.”",
          say="“Do the same to the top. What is the new numerator?”", tools=[FB(5, 3), {"k": "barmodel", "mode": "equal", "groups": 5, "each": 20, "total": 100}, DG(60)]),
    ],
    "wedo": [
        N("In this problem we change fourths to a percent.", "4 × 25 = 100, so × 25 on both: 1 × 25 = 25. 1 fourth = 25%.", ["What × 4 makes 100? × 25.", "1 × 25 = 25.", "25%."],
          "Frame: “1 over 4 = 25 over 100, so it is 25%.”", "Count in 25s: 25, 50, 75, 100.", "Writing 4% or 1%. Response: “Make it out of 100 first.”", tools=[FB(4, 1)]),
        N("In this problem we check Faisal.", "3 tenths = 30 hundredths: 3 columns of 10 squares. 3% is only 3 squares.", ["× 10 top and bottom.", "30 hundredths = 30%.", "Faisal is not right."],
          "Frame: “Faisal is not right because 3 tenths is 30 hundredths.”", "Shade 3 columns on a hundred square.",
          "Agreeing with Faisal. Response: “Is 3 tenths out of 100?”", tools=[DG(30)]),
        N("In this problem we pick the equal percent.", "20 × 5 = 100, so × 5: 17 × 5 = 85. 17 twentieths = 85%.", ["What × 20 makes 100? × 5.", "17 × 5 = 85.", "Circle 85%."],
          "Read each choice aloud.", "Use a multiplication chart for 17 × 5.", "Picking 17%. Response: “Is it out of 100?”", tools=[{"k": "column", "op": "x", "a": "17", "b": "5"}, DG(85)]),
        N("In this problem we check 3 sentences.", "1 half = 50 hundredths = 50%; 7 tenths = 70%, not 7%; 2 fifths = 40%.", ["Make each fraction out of 100.", "Compare.", "Circle True or False."],
          "Teach True = right, False = not right.", "Use a hundred square for each one.", "Calling line 2 true. Response: “7 tenths is 70 hundredths.”", tools=[FB(5, 2)]),
    ],
    "youdo": [
        N("In this problem we change tenths to a percent.", "★ × 10 on top and bottom: 7 tenths = 70 hundredths = 70%.", ["The × is 10.", "7 × 10 = 70.", "Write 70 and 70%."],
          "Frame: “7 over 10 = 70 over 100, so it is 70%.”", "Shade 7 columns.", "Writing 7%. Response: “Multiply the top by 10 too.”",
          tell="“The × number is the same on the top and the bottom.”", tools=[DG(70)]),
        N("In this problem we shade and write the percent.", "★ 9 tenths is 9 columns of 10: 90 squares = 90%.", ["Shade 9 columns.", "Count: 90 squares.", "Write 90%."],
          "Frame: “9 tenths is 90%.”", "Shade 1 column at a time.", "Shading 9 squares. Response: “1 tenth is a whole column.”",
          tell="“1 tenth is 1 column of 10 squares.”", tools=[DG(90)]),
        N("In this problem the denominator is already 100.", "★ 43 out of 100 = 43%.", ["Is it out of 100? Yes.", "Write 43%."], "Frame: “43 over 100 is 43%.”",
          "Shade 43 squares.", "Multiplying again. Response: “It is already out of 100.”", tell="“Look at the denominator first.”", tools=[DG(43)]),
        N("In this problem we change fifths to a percent.", "★★ 5 × 20 = 100, so × 20: 4 × 20 = 80. 80%.", ["Find × what makes 100.", "Write it on both arrows.", "Multiply the top.", "Write the %."],
          "Frame: “4 over 5 = 80 over 100.”", "Count in 20s.", "Writing × 95. Response: “It is ×, not +.”", tell="“5 × ___ = 100.”", tools=[FB(5, 4), {"k": "barmodel", "mode": "equal", "groups": 5, "each": 20, "total": 100}, DG(80)]),
        N("In this problem we change fourths to a percent.", "★★ 4 × 25 = 100, so × 25: 3 × 25 = 75. 75%.", ["Find × what makes 100.", "Multiply both.", "Write the %."],
          "Frame: “3 over 4 = 75 over 100.”", "Count in 25s: 25, 50, 75.", "Writing 34%. Response: “× 25, not + 25.”", tell="“Count in 25s to 100.”", tools=[FB(4, 3)]),
        N("In this problem we find every fraction equal to 20%.", "★★ 1 fifth × 20, 2 tenths × 10 and 20 hundredths are all 20 hundredths. 2 hundredths is 2%.",
          ["Make each one out of 100.", "Is it 20 out of 100?", "Circle all that are."], "Read each card aloud.", "Use a hundred square: shade 20.",
          "Circling only 1. Response: “Circle all that apply: check every card.”", tell="“There can be more than 1 answer.”", tools=[DG(20)]),
        N("In this problem we explain who is right.", "★★★ 50 × 2 = 100, so × 2: 18 × 2 = 36. 18 fiftieths = 36%. Juan read the top as the percent.",
          ["Find × what makes 100: × 2.", "18 × 2 = 36.", "Circle Dana.", "Write why."], "Frame: “Dana is right because 18 over 50 = 36 over 100.”",
          "Shade 18 squares, then double them.", "Picking Juan. Response: “Is it out of 100?”", tell="“Check the denominator before you read the top.”", tools=[{"k": "column", "op": "x", "a": "18", "b": "2"}, DG(36)]),
        N("In this problem we solve a 2-step problem.", "★★★ 2 fifths = 40%. Car and bus: 40% + 37% = 77%. Walk: 100% − 77% = 23%.",
          ["Change 2 fifths to a %.", "Add the car and bus.", "Take it from 100%."], "Frame: “___% walk.”", "Shade car and bus on a hundred square.",
          "Adding 2 + 37. Response: “Change the fraction to a % first.”", tell="“Step 1: change the fraction. Step 2: add. Step 3: take from 100%.”",
          reveals="Uses the change to % in a problem. Skip if overloaded.", tools=[DG(77)]),
    ],
    "exit": [
        N("In this problem we change 7 tenths.", "× 10: 70 hundredths = 70%.", ["× 10 top and bottom."], "Read it aloud.", "Allow a hundred square.",
          "Writing 7%. Note it; reteach “out of 100 first”.", reveals="Multiplies tenths by 10."),
        N("In this problem we change 3 fifths.", "× 20: 60 hundredths = 60%.", ["5 × 20 = 100.", "3 × 20 = 60."], "Read it aloud.", "Allow a multiplication chart.",
          "× 20 only on the bottom. Note it; reteach the 2 arrows.", reveals="Finds the × number and multiplies both parts."),
    ],
})
big_boxes(L)
finish(L)
unstack(L)


# ---- 26 Nov additions: Visual / concrete support card on every problem + warm-up notes (qw6 part 3) ----
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _pc(n, d):
    f = 100 // d; p = n * f
    return _S([f"Lay a 100 square. Split it into {d} equal parts ({f} squares each), e.g. with string or color.", f"Shade {n} of the parts.",
               f"Count the shaded squares: {n} × {f} = {p}. {p} out of 100 = {p}%."],
              [f"Draw the fraction with × {f} arrows on the top and the bottom.", f"Draw a 100% bar split into {d} parts of {f}%. Shade {n}: {p}%."],
              f"“{d} × {f} = 100, so each part is {f} squares. The same × on the top.”",
              [DG(p), FB(d, n), {"k": "barmodel", "mode": "equal", "groups": d, "each": f, "total": 100, "unit": "%"}])


SUP = {
    "prereq": [
        _S(["Count out 100 cubes in towers of 20.", "Count the towers: 5."], ["Draw a 100 bar in 5 equal parts. Each part is 20."], "“5 equal groups make 100. How big is each group?”",
           [{"k": "barmodel", "mode": "equal", "groups": 5, "each": "?", "total": 100, "answer": 20}]),
        _S(["Shade 17 squares of a hundred square.", "17 out of 100 is 17 percent."], ["Draw a 100% bar. Mark 17."], "“Percent means out of 100.”", [DG(17)]),
        _S(["Shade 3 fourths of a strip.", "Fold every fourth in half: 6 eighths are shaded."], ["Draw × 2 arrows on the top and the bottom."], "“Same amount, cut into more parts.”",
           [{"k": "fractionlines", "dens": [4, 8], "marks": ["3/4", "6/8"]}, FB(8, 6)]),
    ],
    "ido": [_pc(4, 10), _pc(3, 5)],
    "wedo": [_pc(1, 4),
             _S(["Shade 3 tenths: 3 whole columns of a hundred square.", "Count the squares: 30, not 3."], ["Draw a 100% bar in 10 parts of 10%. Shade 3: 30%."],
                "“1 tenth is 10 squares, so 3 tenths is 30 squares.”", [DG(30), DG(3)]),
             _S(["Split a hundred square into 20 parts of 5 squares.", "Shade 17 parts: 17 × 5 = 85 squares."], ["Draw × 5 arrows: 17 × 5 = 85, 20 × 5 = 100."],
                "“20 × 5 = 100, so × 5 on the top too.”", [DG(85), {"k": "column", "op": "x", "a": "17", "b": "5"}]),
             _S(["Shade 1 half, 7 tenths and 2 fifths on 3 hundred squares.", "Count: 50, 70, 40 squares."], ["Write each with × arrows to 100."], "“Make it out of 100, then compare.”",
                [DG(50), DG(70), DG(40)])],
    "youdo": [_pc(7, 10), _pc(9, 10),
              _S(["Shade 43 squares on a hundred square."], ["It is already out of 100: 43%."], "“Out of 100 already: the top is the percent.”", [DG(43)]),
              _pc(4, 5), _pc(3, 4),
              _S(["Shade 20 squares of a hundred square.", "Check each card: 1 fifth (20 squares), 2 tenths (2 columns = 20), 20 hundredths (20). 2 hundredths is only 2."],
                 ["Write each card × to 100: 20, 20, 20, 2."], "“Every card that makes 20 out of 100.”", [DG(20), DG(2)]),
              _S(["Split a hundred square into 50 parts of 2 squares.", "Shade 18 parts: 36 squares."], ["Draw × 2 arrows: 18 × 2 = 36, 50 × 2 = 100."], "“50 × 2 = 100.”",
                 [DG(36), {"k": "column", "op": "x", "a": "18", "b": "2"}]),
              _S(["On a hundred square, shade 2 fifths (40 squares) red and 37 squares blue.", "Count the white squares: 23."], ["Draw a 100% bar: 40%, 37%, ?. 100 − 77 = 23."],
                 "“All the students are 100%.”", [{"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [40, 37, "?"], "answer": 23, "unit": "%"}, DG(77)])],
    "exit": [_pc(7, 10), _pc(3, 5)],
}
for _k, _lst in SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="We multiply 25 by 4.", steps=["25 + 25 = 50.", "50 + 50 = 100."], point="4 groups of 25 is 2 fifties, which is 100.", ell="Frame: “25 times 4 is ___.”",
        tier2="Count in 25s: 25, 50, 75, 100.", watch="Writing 80. Response: “Count in 25s.”",
        tools=[{"k": "barmodel", "mode": "equal", "groups": 4, "each": 25, "total": "?", "answer": 100}],
        support=_S(["Put 4 groups of 25 counters (or 4 quarter coins of QR 0.25).", "Count: QR 1 = 100 dirhams."], ["Draw a bar of 4 parts of 25."], "“4 quarters make 1 whole.”",
                   [{"k": "coins", "coins": [25, 25, 25, 25]}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 25, "total": "?", "answer": 100}])),
    _gd(intro="We change meters to centimeters.", steps=["1 m = 100 cm.", "3 × 100 = 300.", "Write 300."], point="Each meter is 100 centimeters, so 3 meters is 3 groups of 100.",
        ell="Frame: “3 meters is ___ centimeters.”", tier2="Use the conversion table.", watch="Writing 30. Response: “1 m is 100 cm.”",
        tools=[{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}],
        support=_S(["Lay 3 meter sticks end to end.", "Count in 100s: 100, 200, 300 cm."], ["Draw 3 bars of 100 cm."], "“1 meter is 100 centimeters.”",
                   [{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}])),
    _gd(intro="We solve an equation.", steps=["3 times b is 21.", "3 × 7 = 21.", "b = 7."], point="3b means 3 groups of b; 21 shared into 3 equal groups is 7.", ell="Frame: “b is ___.”",
        tier2="Share 21 counters into 3 groups.", watch="Writing 18 (21 − 3). Response: “3b means 3 times b.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 21, "groups": 3, "each": "?", "answer": 7}],
        support=_S(["Share 21 counters into 3 cups.", "Each cup is b: 7."], ["Draw a bar of 21 in 3 equal parts, each b."], "“3 equal parts make 21.”",
                   [{"k": "barmodel", "mode": "share", "total": 21, "groups": 3, "each": "?", "answer": 7}, {"k": "counters", "n": 21, "rows": 7}])),
    _gd(intro="We add 4-digit numbers.", steps=["Ones 0 + 0 = 0. Tens 5 + 8 = 13: exchange.", "Hundreds 2 + 6 + 1 = 9.", "Thousands 1 + 3 = 4: 4,930."], point="Same columns hold the same value; 13 tens is 1 hundred and 3 tens.",
        ell="Frame: “1,250 add 3,680 is ___.”", tier2="Use the column method.", watch="Writing 4,830. Response: “Where did the exchanged hundred go?”",
        tools=[{"k": "column", "op": "+", "a": "1250", "b": "3680"}],
        support=_S(["Build both numbers with base-10.", "Join each column; swap 10 tens for 1 hundred."], ["Write the column method, ones under ones."], "“10 tens make 1 hundred.”",
                   [{"k": "column", "op": "+", "a": "1250", "b": "3680"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "1250"}])),
]

# the renderer shows a warm-up box note from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# percentgrid decimalgrid fractionbar barmodel (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 25, "total": "?", "answer": 100}, {"k": "coins", "coins": [25, 25, 25, 25]}, {"k": "barbuilder", "story": "25 × 4 =", "target": {"mode": "equal", "groups": 4, "each": 25, "total": "?", "answer": 100, "k": "barmodel"}}],
        [{"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200], [3, 300]]}, {"k": "ratiotable", "rows": ["m", "cm"], "pairs": [[1, 100], [2, 200], [3, 300]], "moves": True}],
        [{"k": "barmodel", "mode": "share", "total": 21, "groups": 3, "each": "?", "answer": 7}, {"k": "counters", "n": 21, "rows": 7}, {"k": "barbuilder", "story": "Solve: 3 b = 21 b =", "target": {"mode": "share", "total": 21, "groups": 3, "each": "?", "answer": 7, "k": "barmodel"}}],
        [{"k": "column", "op": "+", "a": "1250", "b": "3680"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "1250"}, {"k": "base10", "a": 1250, "b": 3680, "op": "+"}],
    ],
    "prereq": [
        [{"k": "barmodel", "mode": "equal", "groups": 5, "each": "?", "total": 100, "answer": 20}, {"k": "numberline", "from": 0, "to": 100, "step": 20, "labels": "all"}, {"k": "barbuilder", "story": "5 × = 100", "target": {"mode": "equal", "groups": 5, "each": "?", "total": 100, "answer": 20, "k": "barmodel"}}],
        [{"k": "percentgrid", "shaded": 17}, {"k": "decimalgrid", "grid": 100, "shaded": 17}, {"k": "thousandgrid", "shaded": 170}],
        [{"k": "fractionbar", "den": 8, "shaded": 6}, {"k": "fractionlines", "dens": [4, 8], "marks": ["3/4", "6/8"]}, {"k": "fractionstrips", "dens": [1, 4, 8], "line": "3/4"}],
    ],
    "ido": [
        [{"k": "percentgrid", "shaded": 40}, {"k": "decimalgrid", "grid": 100, "shaded": 40}, {"k": "fractionbar", "den": 10, "shaded": 4}],
        [{"k": "percentgrid", "shaded": 60}, {"k": "decimalgrid", "grid": 100, "shaded": 60}, {"k": "fractionbar", "den": 5, "shaded": 3}],
    ],
    "wedo": [
        [{"k": "percentgrid", "shaded": 25}, {"k": "decimalgrid", "grid": 100, "shaded": 25}, {"k": "fractionbar", "den": 4, "shaded": 1}],
        [{"k": "percentgrid", "shaded": 30}, {"k": "decimalgrid", "grid": 100, "shaded": 30}, {"k": "fractionbar", "den": 10, "shaded": 3, "bars": 1}],
        [{"k": "percentgrid", "shaded": 85}, {"k": "decimalgrid", "grid": 100, "shaded": 85}, {"k": "pvchart", "digits": "17", "cols": ["T", "O"]}],
        [{"k": "percentgrid", "shaded": 50}, {"k": "decimalgrid", "grid": 100, "shaded": 50}, {"k": "fractionbar", "den": 5, "shaded": 2}],
    ],
    "youdo": [
        [{"k": "percentgrid", "shaded": 70}, {"k": "decimalgrid", "grid": 100, "shaded": 70}, {"k": "fractionbar", "den": 10, "shaded": 7}],
        [{"k": "percentgrid", "shaded": 90}, {"k": "decimalgrid", "grid": 100, "shaded": 90}, {"k": "fractionbar", "den": 10, "shaded": 9}],
        [{"k": "percentgrid", "shaded": 43}, {"k": "decimalgrid", "grid": 100, "shaded": 43}, {"k": "thousandgrid", "shaded": 430}],
        [{"k": "percentgrid", "shaded": 80}, {"k": "decimalgrid", "grid": 100, "shaded": 80}, {"k": "fractionbar", "den": 5, "shaded": 4}],
        [{"k": "percentgrid", "shaded": 75}, {"k": "decimalgrid", "grid": 100, "shaded": 75}, {"k": "fractionbar", "den": 4, "shaded": 3}],
        [{"k": "percentgrid", "shaded": 20}, {"k": "decimalgrid", "grid": 100, "shaded": 20}, {"k": "fractionbar", "den": 5, "shaded": 1, "bars": 1}],
        [{"k": "percentgrid", "shaded": 36}, {"k": "decimalgrid", "grid": 100, "shaded": 36}, {"k": "pvchart", "digits": "18", "cols": ["T", "O"]}],
        [{"k": "percentgrid", "shaded": 77}, {"k": "decimalgrid", "grid": 100, "shaded": 77}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [40, 37, "?"], "answer": 23, "unit": "%"}],
    ],
    "exit": [
        [{"k": "percentgrid", "shaded": 70}, {"k": "decimalgrid", "grid": 100, "shaded": 70}, {"k": "fractionbar", "den": 10, "shaded": 7}],
        [{"k": "percentgrid", "shaded": 60}, {"k": "decimalgrid", "grid": 100, "shaded": 60}, {"k": "fractionbar", "den": 5, "shaded": 3}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "coins", "coins": [25, 25, 25, 25]}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 25, "total": "?", "answer": 100}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200], [3, 300]]}),
        ({"k": "sharemat", "total": 21, "groups": 3, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 21, "groups": 3, "each": "?", "answer": 7}),
        ({"k": "base10", "a": 1250, "b": 3680, "op": "+"}, {"k": "column", "op": "+", "a": "1250", "b": "3680"}),
    ],
    "prereq": [
        ({"k": "barmodel", "mode": "equal", "groups": 5, "each": "?", "total": 100, "answer": 20}, {"k": "numberline", "from": 0, "to": 100, "step": 20, "labels": "all"}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 17}, {"k": "percentgrid", "shaded": 17}),
        ({"k": "paperfold", "shape": "strip", "parts": 8, "shade": 6}, {"k": "fractionlines", "dens": [4, 8], "marks": ["3/4", "6/8"]}),
    ],
    "ido": [
        ({"k": "decimalgrid", "grid": 100, "shaded": 40}, {"k": "barmodel", "mode": "equal", "groups": 10, "each": 10, "total": 100, "unit": "%"}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 60}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 20, "total": 100, "unit": "%"}),
    ],
    "wedo": [
        ({"k": "decimalgrid", "grid": 100, "shaded": 25}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 25, "total": 100, "unit": "%"}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 30}, {"k": "fractionbar", "den": 10, "shaded": 3, "bars": 1}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 85}, {"k": "column", "op": "x", "a": "17", "b": "5"}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 50}, {"k": "fractionbar", "den": 5, "shaded": 2}),
    ],
    "youdo": [
        ({"k": "decimalgrid", "grid": 100, "shaded": 70}, {"k": "barmodel", "mode": "equal", "groups": 10, "each": 10, "total": 100, "unit": "%"}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 90}, {"k": "barmodel", "mode": "equal", "groups": 10, "each": 10, "total": 100, "unit": "%"}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 43}, {"k": "percentgrid", "shaded": 43}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 80}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 20, "total": 100, "unit": "%"}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 75}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 25, "total": 100, "unit": "%"}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 20}, {"k": "fractionbar", "den": 5, "shaded": 1, "bars": 1}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 36}, {"k": "column", "op": "x", "a": "18", "b": "2"}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 77}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [40, 37, "?"], "answer": 23, "unit": "%"}),
    ],
    "exit": [
        ({"k": "decimalgrid", "grid": 100, "shaded": 70}, {"k": "barmodel", "mode": "equal", "groups": 10, "each": 10, "total": 100, "unit": "%"}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 60}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 20, "total": 100, "unit": "%"}),
    ],
})

# Off-grade audit (Tim, 28 Nov: GCF/LCM and percent are Grade 6; "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Percentages are Grade 6 (6.RP.A.3); not in the K-5 CCSS."
