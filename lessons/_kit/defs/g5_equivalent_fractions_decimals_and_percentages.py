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

WARM4 = [
    calc("48 ÷ 6 =", "8", "Divide facts", "fluency"),
    Wm(big(f'{sf(3, 5)} = {{B}}%'), "60%", "3 fifths = ___%", "Percentages", "last week"),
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
        dict(wide=True, prompt="Write 44% as a decimal and as a fraction out of 100.", work=big(f'44% = {{B}} = {sf("{B}", 100)}'), a="0.44 = 44/100 (= 11/25)"),
        dict(wide=True, prompt="Which is greater, 14% or 0.4? Circle it.", work=fr(pick("14%", "0.4")) + big("0.4 = {B}%"),
             a="0.4 (0.4 = 40%, which is greater than 14%)."),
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
    gate="if “percent = out of 100” is not secure, shade 31 on a hundred square, then 1 fourth → 25 hundredths → 0.25 → 25% (TA pre-teach).",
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
    exits=["44% = 0.44 = 44 hundredths (11 twenty-fifths).", "0.4 is greater: 0.4 = 40%."],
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
          stuck="Gate: if percent = out of 100 is not secure, shade amounts on a hundred square first.", tools=[DG(10), PV]),
    ],
    "ido": [
        N("In this problem we write 1 amount 3 ways.", "56 small squares out of 100: 56%, 56 over 100, 0.56. 3 names, the same amount.",
          ["Count: 5 columns and 6 squares = 56.", "Write 56%.", "Write 56 over 100.", "Write 0.56: 5 tenths, 6 hundredths."],
          "Frame: “56% means 56 out of 100. That is 0.56.”", "Put 0.56 in a place value chart.", "Writing 5.6. Response: “Is it more than 1 whole?”",
          say="“How many hundredths is that? So what is the decimal?”", tools=[DG(56), PV]),
        N("In this problem we change fifths.", "Make the denominator 100: × 20. 4 fifths = 80 hundredths = 0.80 = 0.8 = 80%.",
          ["5 × 20 = 100: × 20.", "4 × 20 = 80: 80 hundredths.", "Write 0.8.", "Write 80%."], "Frame: “4 fifths = 80 hundredths = 0.8 = 80%.”",
          "Shade 4 fifths of a bar, then lay it on a hundred square.", "Writing 0.4. Response: “Make the denominator 100 first.”",
          say="“Can we make the denominator 10 or 100?”", tools=[FB(5, 4), DG(80)]),
    ],
    "wedo": [
        N("In this problem we write 9% 2 ways.", "9% is 9 hundredths, so the 9 goes in the hundredths column: 0.09.", ["9% = 9 out of 100.", "Write 9 over 100.", "Write 0.09."],
          "Frame: “9% is 9 hundredths = 0.09.”", "Put 9 in the hundredths column of a place value chart.", "Writing 0.9. Response: “0.9 is 9 tenths: 90%.”",
          tools=[PV, DG(9)]),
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
          tell="“Read the decimal as hundredths.”", tools=[PV]),
        N("In this problem we change a percent to a decimal.", "★ 27% is 27 hundredths: 0.27.", ["27% = 27 hundredths.", "Write 0.27."],
          "Frame: “27% is 0.27.”", "Use a place value chart.", "Writing 2.7. Response: “Is 27% more than 1 whole?”", tell="“Hundredths: 2 digits after the decimal point.”",
          tools=[PV]),
        N("In this problem we complete a table.", "★★ 1 half = 0.5 = 50%; 0.3 = 3 tenths = 30%; 1 fourth = 25% = 0.25.", ["Read 1 row.", "Find the missing form.", "Next row."],
          "Frame: “___ = ___ = ___%.”", "Do 1 row at a time.", "Writing 0.4 for 1 fourth. Response: “Make it 25 hundredths first.”",
          tell="“Each row is 1 amount.”", tools=[DG(50)]),
        N("In this problem we pick the decimal for 3%.", "★★ 3% is 3 hundredths: 0.03. 0.3 is 30%.", ["3% = 3 hundredths.", "Circle 0.03."],
          "Read each choice aloud.", "Use a place value chart.", "Picking 0.3. Response: “0.3 is 3 tenths: 30%.”", tell="“3% is very small: 3 out of 100.”", tools=[PV]),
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
          reveals="Simplifies hundredths. Skip if overloaded.", tools=[{"k": "multchart"}]),
    ],
    "exit": [
        N("In this problem we write 44% 2 ways.", "0.44 and 44 over 100.", ["44 hundredths."], "Read it aloud.", "Allow a place value chart.",
          "Writing 4.4. Note it; reteach hundredths.", reveals="Changes a percent to a decimal and a fraction."),
        N("In this problem we compare 14% and 0.4.", "0.4 = 40%, so 0.4 is greater.", ["Change 0.4 to a %."], "Read it aloud.", "Allow a hundred square.",
          "Circling 14%. Note it; reteach “same form first”.", reveals="Compares by changing to 1 form, not by the digits."),
    ],
})
big_boxes(L)
finish(L)
unstack(L)
