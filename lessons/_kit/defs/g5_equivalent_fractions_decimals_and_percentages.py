"""G5 · Equivalent fractions, decimals and percentages.
Sources: WRM Y6 Spring Block 4 (Fractions, decimals and percentages) Step 5 teaching slides, worksheet, answers,
TA pre-teach and its Guide D teaching guide (Curriculum Hub). A fraction, a decimal and a percent can name the same
amount; hundredths are the bridge: 56% = 56 out of 100 = 56 hundredths = 0.56. Make the denominator 10 or 100 first
(4 fifths = 80 hundredths = 0.8 = 80%), simplify at the end (75 hundredths = 3 fourths), and compare only after
writing both in the same form (14% = 0.14, so 14% is less than 0.4). Ordering a whole set is the next step. Pictures are
our own (hundred squares, a fraction, decimal and percent table). Test formats: circle all that apply, 4-option
multiple choice, True / False, Explain why, a multi-step problem with a work grid. Year build yb69."""
from defs._yb69 import (unstack, N, attach, finish_warm, guide, gd, fr, frs, big, calc, Wm, vis, sf, lines, yes_no, mc, tf_rows,
                        choices, big_boxes, finish, hsq, pbar, MS, scale100, pick, ftab)

DG = lambda n: {"k": "decimalgrid", "grid": 100, "shaded": n}
FB = lambda d, s: {"k": "fractionbar", "den": d, "shaded": s}
PV = {"k": "pvchart"}
PVD = lambda d: {"k": "pvchart", "cols": ["O", "t", "h"], "digits": d}

WARM4 = [
    calc("48 ÷ 6 =", "8", "Divide facts", "fluency"),
    Wm(big('50% of 36 = {B}'), "18", "50% of 36 = ___", "Percent of an amount", "last week"),
    Wm(big("Solve: <i>c</i> − 9 = 26") + big("<i>c</i> = {B}"), "35", "Solve: c − 9 = 26", "Algebra", "last month"),
    calc("5.2 − 1.7 =", "3.5", "Decimals", "last term"),
]

L = dict(
    id="G5_Equivalent_fractions_decimals_and_percentages", warm_h=40, check_h=46,
    tools=["decimalgrid", "pvchart", "fractionbar", "multchart", "grid"],
    grade="Grade 5",
    title="Equivalent fractions, decimals and percentages",
    ican="I can write the same amount as a fraction, a decimal and a percent.",
    ccss="4.NF.C.6, 6.RP.A.3",
    wrm="WRM Year 6 · Spring Block 4 · Step 5",
    prereq=[
        dict(q=big("31% = 31 out of {B}"), a="100", slide="31% means 31 out of ___."),
        dict(q=big(f'{sf(4, 5)} = {sf("{B}", 100)}'), a="80", slide="4 fifths = ___ hundredths"),
        dict(q=big("0.1 = {B} hundredths"), a="10", slide="0.1 = ___ hundredths"),
    ],
    intro=dict(
        vocab=[("percent", "parts out of 100; the sign is %"), ("decimal", "a number with a decimal point: 0.56"),
               ("hundredths", "1 whole split into 100 equal parts")],
        svg=hsq(56, cell=30),
        rule="Hundredths are the bridge. 56% = 56 hundredths = 0.56. Make the denominator 100 first.",
        stem="___% means ___ out of 100. That is ___ hundredths = 0.___.",
    ),
    ido=[
        dict(prompt="Write the shaded part 3 ways.", svg=hsq(56, cell=30),
             work=big(f'{{B}}% = {sf("{B}", 100)} = {{B}}'), a="56% = 56/100 = 0.56"),
        dict(prompt="Write 4 fifths as a decimal and a percent.", svg=None,
             work=big(f'{sf(4, 5)} = {sf("{B}", 100)}') + big("= {B} = {B}%"), a="× 20: 80/100 = 0.8 = 80%"),
    ],
    wedo=[
        dict(prompt="Write 9% as a fraction and a decimal.", svg=None, work=big(f'9% = {sf("{B}", 100)} = {{B}}'), a="9/100 = 0.09 (not 0.9)"),
        dict(prompt="Write 0.7 as a fraction and a percent.", svg=None, work=big(f'0.7 = {sf("{B}", 10)} = {sf("{B}", 100)} = {{B}}%'),
             a="7/10 = 70/100 = 70%"),
        dict(prompt="Amir says: “14% is greater than 0.4 because 14 is greater than 4.” Is Amir right?", svg=None,
             work=yes_no() + big("0.4 = {B}%") + lines(1), a="No. 0.4 = 40%, and 14% is less than 40%."),
        dict(prompt="Circle all the amounts that are equal to 75%.", wide=True, svg=None,
             work=choices(["0.75", sf(3, 4), "7.5", sf(75, 100), "0.075"]), a="0.75, 3/4, 75/100."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the shaded part 3 ways.", svg=hsq(31, cell=30),
             work=big(f'{{B}}% = {sf("{B}", 100)} = {{B}}'), a="31% = 31/100 = 0.31"),
        dict(stars=1, prompt="Write the decimal as a percent.", svg=None, work=big("0.45 = {B}%"), a="45%"),
        dict(stars=1, prompt="Write the percent as a decimal.", svg=None, work=big("27% = {B}"), a="0.27"),
        dict(stars=2, prompt="Complete the table.", wide=True, svg=ftab([((1, 2), "0.5", None), (None, "0.3", "30%"), ((1, 4), None, "25%")]),
             work="", a="50%; 3/10; 0.25"),
        dict(stars=2, prompt="Which is equal to 3%? Circle it.", svg=None, work=mc(["0.3", "0.03", "3.0", "30"]), a="b) 0.03"),
        dict(stars=2, prompt="Write 3 fourths as a fraction out of 100, a decimal and a percent.", svg=None,
             work=big(f'{sf(3, 4)} = {sf("{B}", 100)}') + big("= {B} = {B}%"), a="75/100 = 0.75 = 75%"),
        MS(stars=3, prompt=f"Ali scored 85%. Bea scored 0.84. Cal scored 4 fifths. Who scored the most? Write each as a percent first.",
           work=fr("{B} scored the most."), a="Ali 85%, Bea 84%, Cal 80%. Ali scored the most."),
        dict(stars=3, prompt="Write 44% as a decimal. Then write it as a fraction in simplest form.", svg=None,
             work=big("44% = {B}") + big(f'{sf(44, 100)} = {sf("{B}", "{B}")}'), a="0.44. 44/100 = 11/25 (÷ 4)."),
    ],
    exit=[
        dict(wide=True, prompt="Write 36% as a decimal and as a fraction out of 100.", work=big(f'36% = {{B}} = {sf("{B}", 100)}'), a="0.36 = 36/100"),
        dict(wide=True, prompt="Which is greater, 35% or 0.6? Circle it.", work=fr(pick("35%", "0.6")) + big("0.6 = {B}%"),
             a="0.6 (0.6 = 60%, which is greater than 35%)."),
    ],
)
L["student_intro"] = "In this lesson we will write the same amount as a fraction, a decimal and a percent."
finish_warm(L, WARM4, "Multiplication chart for box 1; a hundred square for box 2; a bar model for box 3; a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 4 · Step 5 · Equivalent fractions, decimals and percentages"
L["guide_url"] = "https://drive.google.com/file/d/1Q8dlHUQgerM2f7GJrGQHaao2ZxbmblT8/view"
L["guide"] = guide(
    one="A fraction, a decimal and a percent can name the same amount: “___% means ___ out of 100, which is ___ hundredths = 0.___ = ___ over 100.”",
    dnm="hundredths are the bridge. Make the denominator 10 or 100 first, simplify at the end. Put 2 amounts in the same form before you compare (14% is less than 0.4).",
    model="A hundred square (percent and fraction) next to a place value chart (decimal).",
    avoid="Ordering a whole set (next step). Comparing 14% and 0.4 by the digits. Mixed numbers and improper fractions.",
    strands=["divide facts (fluency)", "percentages (last week)", "algebra (last month)", "decimals (last term)"],
    checks=["31% means 31 out of 100.", "4 fifths = 80 hundredths (× 20).", "0.1 = 10 hundredths."],
    gate="if “percent = out of 100” is not secure, shade 31 on a hundred square, then 1 fourth → 25 hundredths → 0.25 → 25% (instructional assistant pre-teach).",
    vocab=[("percent", "out of 100"), ("decimal", "a number with a decimal point"), ("hundredths", "1 whole split into 100 equal parts")],
    words=["“What does the percent mean? Out of how many?”", "“How many hundredths is that? So what is the decimal?”",
           "“Can we make the denominator 10 or 100?”", "“Before you compare, put them in the same form.”"],
    routine="Read it → show it on the hundred square or place value chart → say “___ hundredths” → write the 3 forms.",
    route=["Anchor: percent = out of 100 on the hundred square.", "Read a percent as hundredths: write the decimal and the fraction.",
           "Go the other way: decimal → hundredths → %.", "Fifths and fourths: make the denominator 100 first.", "Simplify only at the end.",
           "Compare only after writing both in the same form."],
    ido_watch=["<b>Writes 9% as 0.9:</b> “9% is 9 hundredths. The 9 goes in the hundredths column: 0.09.”",
               "<b>Writes 4 fifths as 0.4:</b> “Make the denominator 100 first: × 20.”"],
    talk="A says the percent: “70%.” B says the hundredths and the decimal: “70 hundredths, 0.7.” Swap.",
    wedo_watch=["<b>Agrees with Amir:</b> “Same form first: 0.4 is 40%.”", "<b>Circles 7.5:</b> “Is 7.5 less than 1 whole?”",
                "<b>0.7 = 7%:</b> “7 tenths is 70 hundredths.”"],
    stuck="Give 1 half = 0.5 = 50% first, then come back to the problem.",
    indep="Check every student's first ★ problem within 2 minutes. Hundred squares and place value charts on every desk.",
    skip="Protect: percent → hundredths → decimal and fraction on the hundred square. Leave the ★★★ problems until the change is secure.",
    exits=["36% = 0.36 = 36 hundredths.", "0.6 is greater: 0.6 = 60%."],
    show="Show “0.7 and 9%”. “Write each as a fraction, a decimal and a percent.” (7 tenths = 0.7 = 70%; 9 hundredths = 0.09 = 9%.)",
    stems="“___% means ___ out of 100.” “That is ___ hundredths, so 0.___.” “They are equivalent because they name the same amount.”",
    support="Hundred squares, a place value chart (ones, tenths, hundredths), a multiplication chart, the table on the board.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: percent, decimal and hundredths.",
                      point="A percent, a decimal and a fraction can name the same amount. 56 small squares are 56 hundredths: 56%, 0.56 and 56 over 100.",
                      ell="Point to the shaded part: “56 hundredths.” Then to each form: “56 percent, zero point 5 6, 56 over 100.” Students echo.",
                      student="“56% means 56 out of 100. That is 56 hundredths = 0.56.” Choral, partner, alone.",
                      tier2="Shade on a hundred square, then put the digits in a place value chart: 5 tenths, 6 hundredths.",
                      watch="Reading 0.56 as “fifty-six percent point”. Response: “0.56 is 56 hundredths. 56% is 56 out of 100: the same amount.”")

attach(L, {
    "prereq": [
        N("In this problem we say what percent means.", "Percent means out of 100: 31% is 31 out of 100.", ["Say “percent means out of 100.”", "Write 100."],
          "Frame: “31% means 31 out of 100.”", "Shade 31 squares on a hundred square.", "Writing 31. Response: “Out of how many?”", tools=[DG(31)]),
        N("In this problem we make the denominator 100.", "5 × 20 = 100, so × 20 on the top too: 4 × 20 = 80.", ["5 × ___ = 100: 20.", "4 × 20 = 80."],
          "Frame: “4 fifths = 80 hundredths.”", "Count in 20s to 100.", "Writing 4. Response: “Do the same to the top.”", tools=[FB(5, 4)]),
        N("In this problem we change tenths to hundredths.", "1 tenth is 1 column of 10 small squares: 0.1 = 10 hundredths.", ["Look at 1 column.", "Count the squares: 10."],
          "Frame: “0.1 is 10 hundredths.”", "Shade 1 column on a hundred square.", "Writing 1. Response: “How many small squares in 1 column?”",
          stuck="Gate: if percent = out of 100 is not secure, shade amounts on a hundred square first.", tools=[DG(10), PVD("0.1")]),
    ],
    "ido": [
        N("In this problem we write 1 amount 3 ways.", "56 small squares out of 100: 56%, 56 over 100, 0.56. 3 names, the same amount.",
          ["Count: 5 columns and 6 squares = 56.", "Write 56%.", "Write 56 over 100.", "Write 0.56: 5 tenths, 6 hundredths."],
          "Frame: “56% means 56 out of 100. That is 0.56.”", "Put 0.56 in a place value chart.", "Writing 5.6. Response: “Is it more than 1 whole?”",
          say="“How many hundredths is that? So what is the decimal?”", tools=[DG(56), PVD("0.56")]),
        N("In this problem we change fifths.", "Make the denominator 100: × 20. 4 fifths = 80 hundredths = 0.80 = 0.8 = 80%.",
          ["5 × 20 = 100: × 20.", "4 × 20 = 80: 80 hundredths.", "Write 0.8.", "Write 80%."], "Frame: “4 fifths = 80 hundredths = 0.8 = 80%.”",
          "Shade 4 fifths of a bar, then lay it on a hundred square.", "Writing 0.4. Response: “Make the denominator 100 first.”",
          say="“Can we make the denominator 10 or 100?”", tools=[FB(5, 4), DG(80)]),
    ],
    "wedo": [
        N("In this problem we write 9% 2 ways.", "9% is 9 hundredths, so the 9 goes in the hundredths column: 0.09.", ["9% = 9 out of 100.", "Write 9 over 100.", "Write 0.09."],
          "Frame: “9% is 9 hundredths = 0.09.”", "Put 9 in the hundredths column of a place value chart.", "Writing 0.9. Response: “0.9 is 9 tenths: 90%.”",
          tools=[PVD("0.09"), DG(9)]),
        N("In this problem we write 0.7 2 ways.", "0.7 is 7 tenths = 70 hundredths = 70%.", ["0.7 = 7 tenths.", "× 10: 70 hundredths.", "70%."],
          "Frame: “0.7 = 7 tenths = 70%.”", "Shade 7 columns.", "Writing 7%. Response: “7 tenths is 70 hundredths.”", tools=[DG(70)]),
        N("In this problem we check Amir.", "Compare in the same form: 0.4 = 40%. 14% is less than 40%, so Amir is not right.",
          ["Change 0.4 to a %: 40%.", "Compare 14% and 40%.", "Write why."], "Frame: “Amir is not right because 0.4 = 40%.”",
          "Shade both on 2 hundred squares.", "Agreeing with Amir. Response: “Same form first.”", tools=[DG(40)]),
        N("In this problem we find every amount equal to 75%.", "75% = 75 hundredths = 0.75 = 3 fourths. 7.5 is more than 1 whole; 0.075 is too small.",
          ["Change each to hundredths.", "Is it 75 hundredths?", "Circle all that are."], "Read each card aloud.", "Use a hundred square: 75 squares.",
          "Circling 7.5. Response: “Is 7.5 less than 1 whole?”", tools=[DG(75)]),
    ],
    "youdo": [
        N("In this problem we write 1 amount 3 ways.", "★ 31 squares: 31%, 31 over 100, 0.31.", ["Count the squares.", "Write the %.", "Write the fraction and the decimal."],
          "Frame: “31% means 31 out of 100.”", "Count columns first.", "Writing 3.1. Response: “Is it more than 1 whole?”",
          tell="“Each form uses the same 31 hundredths.”", tools=[DG(31)]),
        N("In this problem we change a decimal to a percent.", "★ 0.45 is 45 hundredths: 45%.", ["Read 0.45 as 45 hundredths.", "Write 45%."],
          "Frame: “0.45 is 45 hundredths = 45%.”", "Put 0.45 in a place value chart.", "Writing 0.45%. Response: “45 hundredths is 45%.”",
          tell="“Read the decimal as hundredths.”", tools=[PVD("0.45"), DG(45)]),
        N("In this problem we change a percent to a decimal.", "★ 27% is 27 hundredths: 0.27.", ["27% = 27 hundredths.", "Write 0.27."],
          "Frame: “27% is 0.27.”", "Use a place value chart.", "Writing 2.7. Response: “Is 27% more than 1 whole?”", tell="“Hundredths: 2 digits after the decimal point.”",
          tools=[PVD("0.27"), DG(27)]),
        N("In this problem we complete a table.", "★★ 1 half = 0.5 = 50%; 0.3 = 3 tenths = 30%; 1 fourth = 25% = 0.25.", ["Read 1 row.", "Find the missing form.", "Next row."],
          "Frame: “___ = ___ = ___%.”", "Do 1 row at a time.", "Writing 0.4 for 1 fourth. Response: “Make it 25 hundredths first.”",
          tell="“Each row is 1 amount.”", tools=[DG(50)]),
        N("In this problem we pick the decimal for 3%.", "★★ 3% is 3 hundredths: 0.03. 0.3 is 30%.", ["3% = 3 hundredths.", "Circle 0.03."],
          "Read each choice aloud.", "Use a place value chart.", "Picking 0.3. Response: “0.3 is 3 tenths: 30%.”", tell="“3% is very small: 3 out of 100.”", tools=[PVD("0.03"), DG(3)]),
        N("In this problem we change 3 fourths.", "★★ × 25: 75 hundredths = 0.75 = 75%.", ["4 × 25 = 100.", "3 × 25 = 75.", "Write 0.75 and 75%."],
          "Frame: “3 fourths = 75 hundredths.”", "Count in 25s.", "Writing 0.34. Response: “Make the denominator 100 first.”", tell="“4 × ___ = 100.”",
          tools=[FB(4, 3)]),
        N("In this problem we compare 3 scores.", "★★★ Same form first: Ali 85%, Bea 0.84 = 84%, Cal 4 fifths = 80%. 85% is the most.",
          ["Change each score to a %.", "Compare.", "Write the name."], "Frame: “___ scored the most because ___.”", "Write each % on a sticky note.",
          "Picking Bea (84 looks big). Response: “Write them all as percents.”", tell="“Step 1: change all to %. Step 2: compare.”",
          reveals="Compares only after changing to 1 form. Skip if overloaded.", tools=[DG(85)]),
        N("In this problem we simplify.", "★★★ 44% = 0.44 = 44 over 100. Divide the top and bottom by 4: 11 over 25.",
          ["Write 0.44.", "Find a number that divides 44 and 100: 4.", "44 ÷ 4 = 11, 100 ÷ 4 = 25."], "Frame: “44 over 100 = 11 over 25.”",
          "Use a multiplication chart for the 4s.", "Dividing only the top. Response: “Do the same to the bottom.”", tell="“Divide the top and bottom by the same number.”",
          reveals="Simplifies hundredths. Skip if overloaded.", tools=[{"k": "multchart", "col": 4}, DG(44)]),
    ],
    "exit": [
        N("In this problem we write 36% 2 ways.", "36% is 36 hundredths: 0.36 and 36 over 100.", ["36 hundredths."], "Read it aloud.", "Allow a place value chart.",
          "Writing 3.6. Note it; reteach hundredths.", reveals="Changes a percent to a decimal and a fraction.", tools=[DG(36), PVD("0.36")]),
        N("In this problem we compare 35% and 0.6.", "0.6 = 60%, so 0.6 is greater.", ["Change 0.6 to a %."], "Read it aloud.", "Allow a hundred square.",
          "Circling 35%. Note it; reteach “same form first”.", reveals="Compares by changing to 1 form, not by the digits.", tools=[DG(60), DG(35)]),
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


def H(n, extra=None, tools=None):
    """support: n hundredths three ways."""
    d = f"0.{n:02d}"
    return _sup([f"Shade {n} small squares on a hundred square (whole columns of 10 first).", f"{n} out of 100: {n}% and {n}/100.",
                 f"Put {n // 10} tenths and {n % 10} hundredths counters on a place value chart: {d}."] + ([extra] if extra else []),
                [f"Hundred square with {n} shaded.", f"Write under it: {n}% = {n}/100 = {d}."],
                f"“{n} hundredths. 3 names for the same amount.”", tools or [DG(n), PVD(d)])


_cards("prereq", [
    _sup(["Take a hundred square: 100 small squares.", "Shade 31.", "31 out of the 100: 31%."], ["Hundred square, 3 columns and 1 more shaded."], "“Percent means out of 100.”", [DG(31)]),
    _sup(["Take a fifths strip, 4 shaded, under a hundred square.", "Each fifth covers 20 small squares.", "4 fifths cover 80: 80/100."],
         ["Bar of 5 parts, each labeled 20. 4 parts: 80."], "“5 × 20 = 100, so each fifth is 20 hundredths.”", [FB(5, 4), DG(80)]),
    _sup(["Put 1 tenth counter on the place value chart.", "Exchange it for 10 hundredth counters.", "0.1 = 10 hundredths."],
         ["Hundred square: 1 column = 10 small squares."], "“1 column is 1 tenth. It has 10 small squares.”", [DG(10), PVD("0.1")]),
])
_cards("ido", [H(56),
               _sup(["Fifths strip with 4 shaded over a hundred square.", "Each fifth = 20 small squares; 4 fifths = 80.", "80/100 = 0.80 = 0.8 = 80%."],
                    ["Bar of 5 parts of 20; double number line 0 to 1 and 0% to 100%."], "“Make the denominator 100 first. Then read the decimal and percent.”",
                    [FB(5, 4), DG(80), {"k": "numberline", "from": 0, "to": 1, "step": 0.2, "decimals": 1, "marks": [0.8]}])])
_cards("wedo", [H(9, "9 hundredths: the tenths column is 0, so 0.09, not 0.9."),
                _sup(["Shade 7 columns on a hundred square: 7 tenths.", "Count the small squares: 70.", "70 out of 100 = 70%."],
                     ["Hundred square, 7 columns shaded."], "“7 tenths is 70 hundredths.”", [DG(70), PVD("0.7")]),
                _sup(["Shade 0.4 = 4 columns on one hundred square.", "Shade 14% = 14 squares on another.", "Put them side by side: 40 is more than 14."],
                     ["Two hundred squares: 40 shaded and 14 shaded."], "“Same form first: 0.4 is 40%.”", [DG(40), DG(14)]),
                _sup(["Shade 75 squares on a hundred square.", "It is 3 of 4 equal blocks of 25: 3/4.", "75/100 = 0.75. 7.5 and 0.075 are not the same."],
                     ["Hundred square with 75 shaded, split into quarters."], "“All the names for 75 hundredths.”", [DG(75), FB(4, 3)])])
_cards("youdo", [H(31), H(45, tools=[DG(45), PVD("0.45")]), H(27),
                 _sup(["1/2: shade half a hundred square: 50 squares, 50%.", "0.3: 3 columns = 30 squares = 3/10 = 30%.", "25%: 25 squares = 1 quarter = 0.25."],
                      ["3 hundred squares: 50, 30 and 25 shaded."], "“Hundredths are the bridge between the 3 forms.”", [DG(50), DG(30), DG(25)]),
                 _sup(["Shade 3 small squares on a hundred square: 3%.", "3 hundredths: 0 tenths, 3 hundredths: 0.03.", "0.3 would be 3 whole columns: 30%."],
                      ["Hundred square: 3 shaded next to 3 columns shaded."], "“3 out of 100 is very small.”", [DG(3), PVD("0.03")]),
                 _sup(["Quarters strip with 3 shaded over a hundred square.", "Each quarter covers 25 squares: 3 cover 75.", "75/100 = 0.75 = 75%."],
                      ["Hundred square split into 4 blocks of 25. Shade 3 blocks."], "“4 × 25 = 100, so each quarter is 25 hundredths.”", [FB(4, 3), DG(75)]),
                 _sup(["Shade 3 hundred squares: Ali 85, Bea 84 (0.84), Cal 80 (4 fifths).", "Compare the shaded squares.", "85 is the most."],
                      ["Number line 75% to 90%: mark 80, 84, 85."], "“Change all to percent first. Then compare.”",
                      [DG(85), DG(84), DG(80), {"k": "numberline", "from": 75, "to": 90, "step": 1, "labels": [75, 80, 85, 90], "marks": [80, 84, 85]}]),
                 _sup(["Shade 44 squares on a hundred square: 0.44.", "Group them in 4s: 11 groups of 4. The 100 squares make 25 groups of 4.", "11 out of 25 groups: 11/25."],
                      ["Hundred square split into 25 blocks of 4; 11 blocks shaded."], "“Same amount, bigger parts: 11 parts out of 25.”", [DG(44), {"k": "multchart", "col": 4}])])
_cards("exit", [H(36),
                _sup(["Shade 0.6 = 6 columns on one hundred square.", "Shade 35% = 35 squares on another.", "60 is more than 35."],
                     ["Two hundred squares: 60 and 35 shaded."], "“Same form first: 0.6 is 60%.”", [DG(60), DG(35)])])

L["warm4_guides"] = [
    _gd(intro="In this box we use a division fact.", steps=["Think: 6 × ? = 48.", "6 × 8 = 48.", "48 ÷ 6 = 8."], point="Division undoes multiplication.",
        ell="Frame: “48 divided by 6 is ___.”", tier2="Multiplication chart: column 6.", watch="Writing 7 or 9.", tools=[{"k": "multchart", "col": 6}],
        support=dict(concrete=["Take 48 counters.", "Make rows of 6.", "Count the rows: 8."], visual=["Array 8 rows of 6."], say="“How many 6s make 48?”",
                     tools=[{"k": "array", "rows": 8, "cols": 6, "showTotal": True}])),
    _gd(intro="In this box we find 50% of an amount.", steps=["50% is half.", "Half of 36 = 18."], point="50 out of 100 is 1 out of 2: half.",
        ell="Frame: “50% of 36 is ___.”", tier2="Bar of 36 in 2 parts.", watch="Writing 50 or 86.",
        tools=[{"k": "barmodel", "mode": "share", "total": 36, "groups": 2, "each": "?", "answer": 18}],
        support=dict(concrete=["Take 36 counters.", "Share them into 2 equal groups.", "1 group: 18."], visual=["Bar of 36 in 2 halves."], say="“50% is half.”",
                     tools=[{"k": "barmodel", "mode": "share", "total": 36, "groups": 2, "each": "?", "answer": 18}, DG(50)])),
    _gd(intro="In this box we solve an equation.", steps=["c − 9 = 26.", "Undo − 9: + 9.", "26 + 9 = 35."], point="c take away 9 leaves 26, so c is 9 more than 26.",
        ell="Frame: “c is ___.”", tier2="Bar model: c split into 9 and 26.", watch="Writing 17 (26 − 9).",
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [26, 9], "answer": 35}],
        support=dict(concrete=["Make c with 26 cubes and 9 cubes.", "Take the 9 away: 26 left.", "So c = 35."], visual=["Bar: c on top, 26 and 9 below."],
                     say="“The whole is the two parts together.”", tools=[{"k": "numberline", "from": 20, "to": 40, "step": 1, "marks": [26, 35], "jumps": [[26, 35, "+ 9"]]}])),
    _gd(intro="In this box we subtract decimals.", steps=["Line up the decimal points.", "Tenths: 2 − 7: exchange 1 one for 10 tenths.", "12 − 7 = 5; 4 − 1 = 3.", "3.5."],
        point="1 one is 10 tenths, so we exchange when there are not enough tenths.", ell="Frame: “5.2 take away 1.7 is ___.”",
        tier2="Number line: count on from 1.7.", watch="Writing 4.5 (7 − 2).", tools=[{"k": "column", "op": "-", "a": 5.2, "b": 1.7}],
        support=dict(concrete=["Make 5.2 with counters: 5 ones, 2 tenths.", "Exchange 1 one for 10 tenths.", "Take 1 one and 7 tenths: 3.5."],
                     visual=["Number line: 1.7 + 0.3 = 2, + 3 = 5, + 0.2 = 5.2. Jumps: 3.5."], say="“Exchange, then take away.”",
                     tools=[{"k": "pvchart", "cols": ["O", "t"], "digits": 5.2}, {"k": "numberline", "from": 1, "to": 6, "step": 0.5, "decimals": 1, "marks": [1.7, 5.2]}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# percentgrid decimalgrid pvchart fractionbar numberline (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6}, {"k": "array", "rows": 8, "cols": 6, "showTotal": True}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 6, "area": 48, "answer": 8}],
        [{"k": "barmodel", "mode": "share", "total": 36, "groups": 2, "each": "?", "answer": 18}, {"k": "decimalgrid", "grid": 100, "shaded": 50}, {"k": "barbuilder", "story": "50% of 36 =", "target": {"mode": "share", "total": 36, "groups": 2, "each": "?", "answer": 18, "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [26, 9], "answer": 35}, {"k": "numberline", "from": 20, "to": 40, "step": 1, "marks": [26, 35], "jumps": [[26, 35, "+ 9"]]}, {"k": "barbuilder", "story": "Solve: c − 9 = 26 c =", "target": {"mode": "partwhole", "whole": "?", "parts": [26, 9], "answer": 35, "k": "barmodel"}}],
        [{"k": "column", "op": "-", "a": 5.2, "b": 1.7}, {"k": "pvchart", "cols": ["O", "t"], "digits": 5.2}, {"k": "base10", "a": 5.2, "b": 1.7, "op": "-", "whole": "flat"}],
    ],
    "prereq": [
        [{"k": "percentgrid", "shaded": 31}, {"k": "decimalgrid", "grid": 100, "shaded": 31}, {"k": "thousandgrid", "shaded": 310}],
        [{"k": "percentgrid", "shaded": 80}, {"k": "decimalgrid", "grid": 100, "shaded": 80}, {"k": "pvchart", "digits": "0.80", "cols": ["O", "t", "h"]}],
        [{"k": "percentgrid", "shaded": 10}, {"k": "decimalgrid", "grid": 100, "shaded": 10}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.1"}],
    ],
    "ido": [
        [{"k": "percentgrid", "shaded": 56}, {"k": "decimalgrid", "grid": 100, "shaded": 56}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.56"}],
        [{"k": "percentgrid", "shaded": 80}, {"k": "decimalgrid", "grid": 100, "shaded": 80}, {"k": "fractionbar", "den": 5, "shaded": 4}],
    ],
    "wedo": [
        [{"k": "percentgrid", "shaded": 9}, {"k": "decimalgrid", "grid": 100, "shaded": 9}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.09"}],
        [{"k": "percentgrid", "shaded": 70}, {"k": "decimalgrid", "grid": 100, "shaded": 70}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.7"}],
        [{"k": "percentgrid", "shaded": 40}, {"k": "decimalgrid", "grid": 100, "shaded": 40}, {"k": "thousandgrid", "shaded": 400}],
        [{"k": "percentgrid", "shaded": 75}, {"k": "decimalgrid", "grid": 100, "shaded": 75}, {"k": "fractionbar", "den": 4, "shaded": 3}],
    ],
    "youdo": [
        [{"k": "percentgrid", "shaded": 31}, {"k": "decimalgrid", "grid": 100, "shaded": 31}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.31"}],
        [{"k": "percentgrid", "shaded": 45}, {"k": "decimalgrid", "grid": 100, "shaded": 45}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}],
        [{"k": "percentgrid", "shaded": 27}, {"k": "decimalgrid", "grid": 100, "shaded": 27}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.27"}],
        [{"k": "percentgrid", "shaded": 50}, {"k": "decimalgrid", "grid": 100, "shaded": 50}, {"k": "thousandgrid", "shaded": 500}],
        [{"k": "percentgrid", "shaded": 3}, {"k": "decimalgrid", "grid": 100, "shaded": 3}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.03"}],
        [{"k": "percentgrid", "shaded": 75}, {"k": "decimalgrid", "grid": 100, "shaded": 75}, {"k": "fractionbar", "den": 4, "shaded": 3}],
        [{"k": "percentgrid", "shaded": 85}, {"k": "decimalgrid", "grid": 100, "shaded": 85}, {"k": "numberline", "from": 75, "to": 90, "step": 1, "labels": [75, 80, 85, 90], "marks": [80, 84, 85]}],
        [{"k": "percentgrid", "shaded": 44}, {"k": "decimalgrid", "grid": 100, "shaded": 44}, {"k": "thousandgrid", "shaded": 440}],
    ],
    "exit": [
        [{"k": "percentgrid", "shaded": 36}, {"k": "decimalgrid", "grid": 100, "shaded": 36}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.36"}],
        [{"k": "percentgrid", "shaded": 60}, {"k": "decimalgrid", "grid": 100, "shaded": 60}, {"k": "thousandgrid", "shaded": 600}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 48, "rows": 6}, {"k": "array", "rows": 8, "cols": 6, "showTotal": True}),
        ({"k": "sharemat", "total": 36, "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 36, "groups": 2, "each": "?", "answer": 18}),
        ({"k": "numberline", "from": 20, "to": 40, "step": 1, "marks": [26, 35], "jumps": [[26, 35, "+ 9"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [26, 9], "answer": 35}),
        ({"k": "pvchart", "cols": ["O", "t"], "digits": 5.2}, {"k": "numberline", "from": 1, "to": 6, "step": 0.5, "decimals": 1, "marks": [1.7, 5.2]}),
    ],
    "prereq": [
        ({"k": "decimalgrid", "grid": 100, "shaded": 31}, {"k": "percentgrid", "shaded": 31}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 80}, {"k": "fractionbar", "den": 5, "shaded": 4}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.1"}, {"k": "decimalgrid", "grid": 100, "shaded": 10}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.56"}, {"k": "decimalgrid", "grid": 100, "shaded": 56}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 80}, {"k": "numberline", "from": 0, "to": 1, "step": 0.2, "decimals": 1, "marks": [0.8]}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.09"}, {"k": "decimalgrid", "grid": 100, "shaded": 9}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 70}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.7"}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 40}, {"k": "decimalgrid", "grid": 100, "shaded": 14}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 75}, {"k": "fractionbar", "den": 4, "shaded": 3}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.31"}, {"k": "decimalgrid", "grid": 100, "shaded": 31}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}, {"k": "decimalgrid", "grid": 100, "shaded": 45}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.27"}, {"k": "decimalgrid", "grid": 100, "shaded": 27}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 50}, {"k": "decimalgrid", "grid": 100, "shaded": 30}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 3}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.03"}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 75}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 85}, {"k": "numberline", "from": 75, "to": 90, "step": 1, "labels": [75, 80, 85, 90], "marks": [80, 84, 85]}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 44}, {"k": "multchart", "col": 4}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.36"}, {"k": "decimalgrid", "grid": 100, "shaded": 36}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 60}, {"k": "decimalgrid", "grid": 100, "shaded": 35}),
    ],
})

# Off-grade audit (Tim, 28 Nov: GCF/LCM and percent are Grade 6; "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Percentages are Grade 6 (6.RP.A.3); not in the K-5 CCSS."
