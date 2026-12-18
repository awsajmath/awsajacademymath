"""G4 · Percentages as fractions.
Sources: WRM Y5 Spring Block 3 (Decimals and percentages) Step 13 teaching slides, worksheet, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Percent means out of 100, so a percent is a fraction with denominator 100
(35% = 35 hundredths), which can be simplified (50 hundredths = 1 half). Tenths and fifths become hundredths first
(3 tenths = 30 hundredths = 30%). To compare, change all to hundredths or percents. Decimals are the next step.
Pictures are redrawn: hundred squares, bars of 10 and of 5 equal parts. Every fraction is stacked. Test formats:
multiple choice, compare with <, > or =, "circle all that apply", "Explain why". Year build yb45 (24 Nov)."""
from defs._yb45 import (N, attach, finish_warm, guide, gd, fr, frs, big, calc, Wm, vis, sf, lines, yes_no, mc, tf_rows,
                        choices, big_boxes, finish, hsq, pbar, pcards, MS)
from lessons import BOX

DG = lambda n: {"k": "decimalgrid", "shaded": n}
FB = lambda d, s: {"k": "fractionbar", "den": d, "shaded": s}
H = lambda n: sf(n, 100)
CMP = lambda a, b: f'<p class="frame">{a}&nbsp; {BOX} &nbsp;{b}</p>'

WARM4 = [
    calc("7 × 8 =", "56", "Multiply facts", "fluency"),
    Wm(f'Write the percent.{big("37 out of 100 = {B}%")}', "37%", "37 out of 100 = ___%", "Percentages", "last week"),
    Wm(big(f"Find {sf(1, 4)} of 20.") + big("{B}"), "5", "Find 1 fourth of 20.", "Fraction of an amount", "last month"),
    calc("532 − 164 =", "368", "Subtract", "last term"),
]

L = dict(
    id="G4_Percentages_as_fractions", warm_h=40, check_h=46,
    tools=["decimalgrid", "fractionbar", "fractionlines", "hundred", "grid"],
    grade="Grade 4",
    title="Percentages as fractions",
    ican="I can write a percent as a fraction out of 100.",
    ccss="4.NF.C.6, 6.RP.A.3",
    wrm="WRM Year 5 · Spring Block 3 · Step 13",
    prereq=[
        dict(q=f'Count the shaded<br>hundredths.{vis(hsq(21, cell=30))}{fr("{B} hundredths")}', a="21 hundredths", slide="Count the shaded hundredths. ___ hundredths"),
        dict(q=big("3 tenths =<br>{B} hundredths"), a="30",
             slide="3 tenths = ___ hundredths"),
        dict(q=f'Find the percent shaded.{vis(hsq(56, cell=30))}{big("{B}%")}', a="56%", slide="56 small squares are shaded. What percent?"),
    ],
    intro=dict(
        vocab=[("percent", "parts out of 100; the sign is %"), ("fraction", "equal parts of a whole, written as one number over another"),
               ("simplify", "write a fraction with smaller numbers that is equal")],
        svg=hsq(35, cell=24),
        rule=f"Percent means out of 100. So 35% = 35 out of 100 = {H(35)}. For tenths, make hundredths first: {sf(3, 10)} = {H(30)} = 30%.",
        stem="___% = ___ out of 100 = ___ hundredths.",
    ),
    ido=[
        dict(prompt="Write the shaded part as a fraction and as a percent.", svg=hsq(50, cell=30),
             work=fr("{F} = {B}%") + fr("Simplify: {F} = {F}"), a="50/100 = 50%. 50/100 = 1/2."),
        dict(prompt="Write 3 tenths as a percent. Each part is 1 tenth of the bar.", svg=pbar(3, lab=None, top="1 whole"),
             work=fr(f"{sf(3, 10)} = {{F}} = {{B}}%"), a="3/10 = 30/100 = 30%."),
    ],
    wedo=[
        dict(prompt="Write 41% as a fraction. Then compare.", work=fr("41% = {F}") + CMP("41%", H(41)), a="41/100. 41% = 41/100 (=)."),
        dict(prompt="Fatima says: “3 tenths is 3%.” Is Fatima right?", svg=pbar(3, lab="pct", w=560),
             work=yes_no() + fr(f"{sf(3, 10)} = {{B}}%"), a="No. 3/10 = 30/100 = 30%."),
        dict(prompt="Each part is 1 fifth of the bar. Write 1 fifth as a percent.", svg=pbar(1, parts=5, lab=None, top="100%"),
             work=fr(f"{sf(1, 5)} = {{F}} = {{B}}%"), a="1/5 = 20/100 = 20%."),
        dict(prompt="Order from smallest to greatest. Change each to a percent first.", svg=pcards([(42, 100), "35%", (4, 10), "43%"], w=130, h=100, fs=44, gap=24),
             work=fr("{B}, {B}, {B}, {B}"), a="35%, 4/10 (40%), 42/100 (42%), 43%."),
    ],
    youdo=[
        dict(stars=1, prompt="Write 24% as a fraction.", work=big("24% = {F}"), a="24/100"),
        dict(stars=1, prompt="Write the shaded part as a fraction and as a percent.", svg=hsq(70, cell=30),
             work=fr("{F} = {B}%"), a="70/100 = 70%"),
        dict(stars=1, prompt="Write 9 tenths as hundredths. Then write it as a percent.", work=big(f"{sf(9, 10)} = {{F}} = {{B}}%"),
             a="9/10 = 90/100 = 90%"),
        dict(stars=2, prompt="Write &lt;, &gt; or = in each box.", wide=True,
             work=CMP("50%", H(5)) + CMP("25%", H(50)) + CMP(H(40), "40%"), a="50% > 5/100. 25% < 50/100. 40/100 = 40%."),
        dict(stars=2, prompt="Which percent is equal to 1 fourth? Circle it.", svg=pbar(1, parts=4, lab=None, w=480),
             work=mc(["4%", "14%", "25%", "40%"]), a="c) 25% (1/4 = 25/100)"),
        dict(stars=2, prompt="Circle all the fractions that are equal to 50%.", svg=pcards([(50, 100), (5, 100), (1, 2), (5, 10)], w=150, h=110, fs=46, gap=26, per=2, letters=True),
             work=choices(["A", "B", "C", "D"]), a="A, C and D (50/100, 1/2, 5/10). Not B (5/100 = 5%)."),
        MS(stars=3, prompt="Jassim and Dana have the same amount of money. Jassim spends 1 fifth of his money. Dana spends 30% of her money. "
                           "Who spends more?", work=fr("{B} spends more."), a=f"Dana. 1/5 = 20/100 = 20%, and 30% > 20%."),
        dict(stars=3, prompt="Hamad says: “To change a fraction to a percent, write % after the top number.” Is Hamad always right? Explain why.",
             work=yes_no() + lines(1), a=f"No. It works only when the denominator is 100 (37/100 = 37%). 3/10 is 30%, not 3%."),
    ],
    exit=[
        dict(wide=True, prompt="Write 24% as a fraction.", work=big("24% = {F}"), a="24/100"),
        dict(wide=True, prompt="Is 3 tenths equal to 30%? Explain why.", work=yes_no() + lines(1), a="Yes. 3/10 = 30/100 = 30%."),
    ],
)
L["student_intro"] = "In this lesson we will write a percent as a fraction out of 100."
finish_warm(L, WARM4, "Multiplication chart for box 1; a 10-part bar for box 2; 20 counters in 4 groups for box 3; grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 3 · Step 13 · Percentages as fractions"
L["guide_url"] = ""
L["guide"] = guide(
    one="Percent means out of 100, so any percent is a fraction over 100: “35% = 35 out of 100 = 35 hundredths.”",
    dnm="writing % after the top number only works when the denominator is 100. 3 tenths = 30 hundredths = 30%, not 3%.",
    model="A hundred square (shade, count, write over 100) beside a bar of tenths or fifths.",
    avoid="Decimals (that is the next step). Comparing a percent and a fraction before both are out of 100.",
    strands=["multiply facts (fluency)", "percentages (last week)", "fraction of an amount (last month)", "subtract (last term)"],
    checks=["21 squares shaded: 21 hundredths.", "3 tenths = 30 hundredths.", "56 squares shaded = 56%."],
    gate="if 3 tenths = 30 hundredths (multiply the top and bottom by 10) is not secure, practice it on a tenths bar and a hundred square first.",
    vocab=[("percent", "parts out of 100; the sign is %"), ("fraction", "equal parts of a whole"), ("simplify", "write an equal fraction with smaller numbers")],
    words=["“Percent means out of a hundred. How many out of 100 are shaded?”", "“Write that over 100. Can you simplify it?”",
           "“This fraction is not over 100 yet. How can we make it hundredths?”"],
    routine="Read it → shade or picture it → say “out of 100” → write it over 100 → simplify or compare.",
    route=["50 shaded: 50 hundredths = 50% = 1 half.", "3 tenths: each tenth is 10 hundredths, so 30 hundredths = 30%."],
    ido_watch=["<b>Writes 50 over 10:</b> “How many parts in the whole square? 100.”",
               "<b>Says 3 tenths is 3%:</b> “Is the denominator 100? Make it hundredths first.”"],
    talk="A says the percent. B writes it over 100. Then they swap and check on a hundred square.",
    wedo_watch=["<b>Compares 41% and 41 hundredths as different:</b> “Percent means out of 100. They are the same.”",
                "<b>Orders by the digits only (4 tenths smallest):</b> “Change every card to a percent first.”"],
    stuck="Shade both amounts on two hundred squares side by side: “Same amount shaded?”",
    indep="Check every student's first ★ problem within 2 minutes. Hundred squares and fraction bars on every desk.",
    skip="Protect: percent as a fraction over 100 and tenths as percents. Leave Jassim and Dana and Hamad (★★★) until those are secure.",
    exits=["24% = 24 hundredths: percent to a fraction over 100.", "3 tenths = 30%: tenths to hundredths, and explains why."],
    show="Show 41% and 41 hundredths. “Which is greater?” (Equal.) Then “Is 3 tenths the same as 3%?” (No: 30%.)",
    stems="“___% = ___ out of 100.” “3 tenths = 30 hundredths, so 3 tenths = 30%.” “They are equal because ___.”",
    support="Hundred squares, tenths and fifths bars, a decimal grid on the board.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: percent, fraction and simplify.",
                      point="Percent means out of 100, so 35% is 35 of the 100 parts: the fraction 35 hundredths. The picture is the same; only the way we write it changes.",
                      ell="Say “per cent” and point to 100 squares: “cent means 100”. Students echo “35 percent, 35 hundredths”.",
                      student="“35% = 35 out of 100 = 35 hundredths.” Choral, partner, alone.",
                      tier2="Shade on a hundred square first, then write the fraction under it.",
                      watch="Students who write % after any top number. Response: “Is the denominator 100?”")

attach(L, {
    "prereq": [
        N("In this problem we write the shaded part as a fraction.", "21 of 100 equal parts are shaded: 21 hundredths.",
          "1. Count the shaded: 21. 2. Count all: 100. 3. Write 21 over 100.", "Frame: “21 out of 100 are shaded.”",
          "Count the full columns first: 10, 20, then 21.", "Writing 21 over 79. Response: “The bottom number is all the parts.”", tools=[DG(21)]),
        N("In this problem we change tenths to hundredths.", "Each tenth is a column of 10 hundredths, so 3 tenths = 30 hundredths.",
          "1. 10 × 10 = 100. 2. 3 × 10 = 30.", "Frame: “3 tenths = 30 hundredths.”", "Lay a tenths bar on a hundred square.",
          "Writing 3 over 100. Response: “Each tenth is a column of 10 squares.”",
          stuck="Gate: if this is not secure, practice tenths to hundredths on a hundred square before the lesson.", tools=[FB(10, 3)]),
        N("In this problem we find the percent shaded.", "56 out of 100 = 56%.", "1. Count the columns: 50. 2. Count on: 56. 3. Write 56%.",
          "Frame: “56 out of 100 is 56%.”", "Count the columns with a finger.", "Writing 44%. Response: “Count the shaded squares.”", tools=[DG(56)]),
    ],
    "ido": [
        N("In this problem we write a fraction and a percent.", "50 out of 100: 50 hundredths = 50%. Half the square is shaded, so it also equals 1 half.",
          "1. Count the shaded: 50. 2. Write 50 over 100 and 50%. 3. Divide the top and bottom by 50: 1 half.",
          "Frame: “50% = 50 hundredths = 1 half.”", "Fold a hundred square in half.", "Writing 50 over 10. Response: “How many parts in the whole?”",
          say="“Write that over 100. Can you simplify it?”", tools=[DG(50)]),
        N("In this problem we write tenths as a percent.", "3 tenths of the bar is 3 columns of a hundred square: 30 hundredths = 30%.",
          "1. Make hundredths: multiply the top and bottom by 10. 2. 30 hundredths = 30%.", "Frame: “3 tenths = 30 hundredths = 30%.”",
          "Put the tenths bar on the hundred square.", "Writing 3%. Response: “Is the denominator 100 yet?”",
          say="“This fraction is not over 100 yet. How can we make it hundredths?”", tools=[FB(10, 3)]),
    ],
    "wedo": [
        N("In this problem we compare 41% and 41 hundredths.", "41% means 41 out of 100: the same as 41 hundredths, so =.",
          "1. Write 41% over 100. 2. Compare: same numbers, same denominator.", "Frame: “They are equal because 41% means 41 out of 100.”",
          "Shade both on one hundred square.", "Writing < or >. Response: “Percent means out of 100.”", tools=[DG(41)]),
        N("In this problem we check Fatima.", "3 tenths = 30 hundredths = 30%. 3% is only 3 small squares.",
          "1. Make hundredths. 2. Write the percent. 3. Compare with Fatima.", "Frame: “Fatima is not right because 3 tenths is ___%.”",
          "Shade 3 tenths and 3 hundredths side by side.", "Agreeing with Fatima. Response: “Is the denominator 100?”", tools=[FB(10, 3)]),
        N("In this problem we write a fifth as a percent.", "5 equal parts make 100%, so each part is 100 ÷ 5 = 20%: 1 fifth = 20 hundredths.",
          "1. Multiply the top and bottom by 20. 2. 20 hundredths = 20%.", "Frame: “1 fifth = 20 hundredths = 20%.”",
          "Lay the bar on a hundred square: 1 part covers 2 columns.", "Writing 5% or 15%. Response: “5 parts make 100%. What is each?”", tools=[FB(5, 1)]),
        N("In this problem we order percents and fractions.", "Change all to percents: 42%, 35%, 40%, 43%. Then order.",
          "1. Write each as a percent. 2. Order the percents.", "Frame: “I change them all to percents first.”",
          "Write the percent under each card.", "Putting 4 tenths first (4 looks small). Response: “4 tenths is 40%.”", tools=[DG(42)]),
    ],
    "youdo": [
        N("In this problem we write a percent as a fraction.", "★ 24% = 24 out of 100 = 24 hundredths.", "1. Write 24 on top. 2. Write 100 under it.",
          "Frame: “24% = 24 out of 100.”", "Shade 24 on a hundred square.", "Writing 24 over 10. Response: “Percent means out of 100.”",
          tell="“The denominator is always 100.”", tools=[DG(24)]),
        N("In this problem we write a fraction and a percent.", "★ 7 columns = 70 out of 100: 70 hundredths = 70%.",
          "1. Count the shaded. 2. Write it over 100. 3. Write the percent.", "Frame: “70 hundredths = 70%.”", "Count the columns in tens.",
          "Writing 7 over 100. Response: “Each column is 10 squares.”", tell="“Count in tens down the columns.”", tools=[DG(70)]),
        N("In this problem we write tenths as a percent.", "★ 9 tenths = 90 hundredths = 90%.", "1. Multiply the top and bottom by 10. 2. Write the percent.",
          "Frame: “9 tenths = 90 hundredths = 90%.”", "Use a tenths bar on a hundred square.", "Writing 9%. Response: “Make hundredths first.”",
          tell="“Make the denominator 100 first.”", tools=[FB(10, 9)]),
        N("In this problem we compare with <, > or =.", "★★ Change both to hundredths: 50 > 5; 25 < 50; 40 = 40.",
          "1. Write each percent over 100. 2. Compare the top numbers. 3. Write &lt;, &gt; or =.", "Frame: “___ is greater than ___.”",
          "Shade both on hundred squares.", "Writing = for 50% and 5 hundredths. Response: “50 out of 100 or 5 out of 100?”",
          tell="“Make both out of 100. Then compare.”", tools=[DG(50)]),
        N("In this problem we find the percent equal to 1 fourth.", "★★ 4 equal parts make 100%, so 1 part is 25%: 1 fourth = 25 hundredths = 25%.",
          "1. 100 ÷ 4 = 25. 2. Circle 25%.", "Read each choice aloud.", "Fold a hundred square into 4 equal parts.",
          "Circling 4% or 14%. Response: “Make hundredths first: 1 fourth = 25 hundredths.”", tell="“4 parts make 100%. What is 1 part?”", tools=[FB(4, 1)]),
        N("In this problem we find all the fractions equal to 50%.", "★★ 50% is half: 50 hundredths, 1 half and 5 tenths are all half. 5 hundredths is 5%.",
          "1. Change each card to hundredths. 2. Circle every one that is 50.", "Frame: “This is 50% because ___.”",
          "Shade each on a hundred square.", "Circling 5 hundredths. Response: “5 out of 100 is 5%.”", tell="“Circle all that apply: there is more than 1.”",
          tools=[DG(50)]),
        N("In this problem we compare Jassim and Dana.", "★★★ Change 1 fifth to a percent: 20%. Dana spends 30%, so Dana spends more.",
          "1. 1 fifth = 20 hundredths = 20%. 2. Compare 20% and 30%. 3. Write the name.", "Frame: “___ spends more because ___% > ___%.”",
          "Draw a bar of 5 parts and a hundred square.", "Choosing Jassim because 5 > 3. Response: “Change both to percents first.”",
          tell="“Change the fraction to a percent first.”", tools=[FB(5, 1)]),
        N("In this problem we check Hamad and explain why.", "★★★ The rule works only when the denominator is 100: 37 hundredths = 37%, but 3 tenths = 30%.",
          "1. Try a fraction over 100. 2. Try 3 tenths. 3. Write when it works.", "Frame: “Hamad is not always right because ___.”",
          "Shade 3 tenths on a hundred square.", "Agreeing with Hamad. Response: “Try 3 tenths. Is it 3%?”", tell="“Test the rule with tenths.”",
          tools=[FB(10, 3)]),
    ],
    "exit": [
        N("In this problem we write 24% as a fraction.", "24% = 24 hundredths.", "1. Write 24 over 100.", "Read it aloud.", "Allow a hundred square.",
          "Writing 24 over 10. Note it; reteach “out of 100”.", reveals="Changes a percent to a fraction over 100."),
        N("In this problem we explain why.", "3 tenths = 30 hundredths = 30%.", "1. Make hundredths. 2. Explain.", "Frame: “Yes, because ___.”",
          "Allow a hundred square.", "Saying no (3%). Note it; reteach tenths to hundredths.", reveals="Changes tenths to a percent and explains."),
    ],
})
big_boxes(L)
finish(L)

# ---- 27 Nov QA (qw5 b05): visual / concrete support cards, warm-up notes and pre-loaded tools
from defs._yb24 import fwords as _fw  # noqa: E402
from lessons import _gd  # noqa: E402


def S(concrete, visual, say, tools, ideas=None, ptools=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas:
        d["ideas"] = ideas
    return (d, ptools)


def _sup(L, d):
    """append the support card to each (plain html) note; ptools adds a tools row on top of a note that had none."""
    for sec, lst in d.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (s, pt) in zip(L[sec], lst):
            g = p["guide"]
            if pt is not None:
                g = _gd(tools=pt) + g
            p["guide"] = _fw(g + _gd(support=s))

FL = lambda dens, marks: {"k": "fractionlines", "dens": dens, "marks": marks}
_sup(L, {
    "prereq": [
        S(["Cover 21 squares of a hundred square with counters: 2 columns and 1 more."], ["Write 21 over 100 under the square."], "“21 of 100 equal parts: 21 hundredths.”", [DG(21)]),
        S(["Lay a tenths strip on a hundred square.", "Each tenth covers a column of 10 squares. Count 3 columns: 30."], ["Draw a tenths bar over a hundredths bar."],
          "“1 tenth is 10 hundredths, so 3 tenths are 30 hundredths.”", [FB(10, 3), DG(30)]),
        S(["Count the shaded columns in tens: 10, 20 ... 50. Count on: 56."], ["Write 56 over 100 = 56%."], "“56 out of 100 is 56%.”", [DG(56)]),
    ],
    "ido": [
        S(["Shade 50 squares. Fold the square in half.", "The shaded part covers 1 half."], ["Write 50 over 100 = 50% = 1 half."], "“Half of 100 is 50, so 50% is 1 half.”",
          [DG(50), FL([2, 100], ["1/2"])]),
        S(["Lay the tenths bar on a hundred square.", "3 tenths cover 3 columns: 30 squares."], ["Write 3 over 10 = 30 over 100 = 30%."], "“Make hundredths first, then write the percent.”",
          [FB(10, 3), DG(30)]),
    ],
    "wedo": [
        S(["Shade 41 squares on a hundred square.", "Point: 41%. Point: 41 hundredths. Same squares."], ["Write 41% = 41 over 100."], "“Percent means out of 100.”", [DG(41)]),
        S(["Shade 3 columns (3 tenths) on one square.", "Shade 3 squares (3%) on another. Compare."], ["Draw the tenths bar labeled 10% on each part."],
          "“3 tenths cover 30 squares: 30%.”", [FB(10, 3), DG(30), DG(3)]),
        S(["Fold a hundred square into 5 equal strips.", "1 strip covers 2 columns: 20 squares."], ["Draw a bar of 5 parts. Write 20% in each part."],
          "“5 parts make 100%, so each part is 20%.”", [FB(5, 1), DG(20)]),
        S(["Shade each card on a hundred square: 42, 35, 40, 43.", "Line the squares up from least to most shaded."], ["Number line 30% to 45%: mark each card."],
          "“Change every card to a percent, then order.”", [{"k": "numberline", "from": 30, "to": 45, "step": 1, "marks": [35, 40, 42, 43]}, DG(40)],
          ptools=[DG(42), DG(35), DG(40), DG(43)]),
    ],
    "youdo": [
        S(["Shade 24 squares on a hundred square."], ["Write 24 over 100."], "“24% is 24 out of 100.”", [DG(24)]),
        S(["Count the shaded columns in tens: 70."], ["Write 70 over 100 = 70%."], "“7 columns are 70 squares.”", [DG(70)]),
        S(["Lay the tenths bar on a hundred square. 9 tenths cover 9 columns."], ["Write 9 over 10 = 90 over 100 = 90%."], "“9 tenths are 90 hundredths.”", [FB(10, 9), DG(90)]),
        S(["Shade each pair on 2 hundred squares.", "Which shading is bigger?"], ["Write each percent over 100. Compare the top numbers."], "“Both out of 100, then compare.”",
          [DG(50), DG(5), DG(25), DG(40)], ptools=[DG(50), DG(5), DG(25), DG(40)]),
        S(["Fold a hundred square into 4 equal parts.", "Count the squares in 1 part: 25."], ["Draw a bar of 4 parts. Write 25% in each."], "“4 parts make 100%, so 1 part is 25%.”",
          [FB(4, 1), DG(25)]),
        S(["Shade each card on a hundred square.", "Which ones cover half?"], ["Fraction lines in halves, tenths and hundredths: mark 1 half."],
          "“50 hundredths, 1 half and 5 tenths all cover half.”", [FL([2, 10, 100], ["1/2", "5/10"]), DG(5)], ptools=[DG(50), DG(5), FL([2, 10], ["1/2", "5/10"])]),
        S(["Fold a hundred square into 5 strips: 1 strip is Jassim, 20 squares.", "Shade 30 squares for Dana. Compare."], ["Bar of 5 parts (20% each) next to a 30% bar."],
          "“1 fifth is 20%. 30% is more.”", [FB(5, 1), DG(30)], ptools=[FB(5, 1), DG(20), DG(30)]),
        S(["Shade 37 squares: 37 hundredths is 37%.", "Shade 3 tenths: 30 squares, not 3."], ["Write 3 over 10 = 30 over 100 = 30%."],
          "“The rule works only when the denominator is 100.”", [DG(37), FB(10, 3), DG(30)], ptools=[FB(10, 3), DG(30), DG(37)]),
    ],
    "exit": [
        S(["Shade 24 squares."], ["Write 24 over 100."], "“24 out of 100.”", [DG(24)], ptools=[DG(24)]),
        S(["Lay 3 tenths on a hundred square: 30 squares."], ["Write 3 over 10 = 30 over 100."], "“3 tenths are 30 hundredths: 30%.”", [FB(10, 3), DG(30)],
          ptools=[FB(10, 3), DG(30)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 7 × 8.", steps=["Think 7 × 4 = 28.", "Double it: 56.", "Write 56."],
        point="7 × 8 is 7 groups of 8; doubling 7 × 4 gives the same total.", ell="Frame: “7 times 8 is ___.”",
        tier2="Use the multiplication chart: row 7, column 8.", watch="Writing 54 or 63. Response: “Count in 8s 7 times.”",
        tools=[{"k": "multchart", "hit": [7, 8]}],
        support=dict(concrete=["Make 7 rows of 8 counters.", "Split after 4 columns: 28 and 28."], visual=["Draw a 7 by 8 array split in 2."],
                     say="“28 and 28 make 56.”", tools=[{"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}])),
    _gd(intro="In this box we write 37 out of 100 as a percent.", steps=["Percent means out of 100.", "37 out of 100 is 37%.", "Write 37."],
        point="Percent means out of 100, so 37 out of 100 is 37%.", ell="Frame: “37 out of 100 is ___%.”",
        tier2="Shade 37 squares of a hundred square.", watch="Writing 63%. Response: “How many are counted, 37 or 63?”",
        tools=[DG(37)], support=dict(concrete=["Shade 37 squares: 3 columns and 7 more."], visual=["Write 37 over 100 = 37%."],
                                     say="“37 of 100 squares is 37%.”", tools=[DG(37)])),
    _gd(intro="In this box we find 1 fourth of 20.", steps=["Share 20 into 4 equal groups.", "Count 1 group: 5.", "Write 5."],
        point="1 fourth means 1 of 4 equal parts, so we divide 20 by 4.", ell="Frame: “1 fourth of 20 is ___.”",
        tier2="Share 20 counters into 4 cups.", watch="Writing 80. Response: “A fourth is smaller than the whole.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}],
        support=dict(concrete=["Share 20 counters into 4 cups.", "Count 1 cup."], visual=["Draw a bar of 20 in 4 equal parts."],
                     say="“4 equal parts of 20 are 5 each.”", tools=[{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}])),
    _gd(intro="In this box we subtract 532 − 164.", steps=["Ones: 2 − 4: exchange 1 ten. 12 − 4 = 8.", "Tens: 2 − 6: exchange 1 hundred. 12 − 6 = 6.", "Hundreds: 4 − 1 = 3. Write 368."],
        point="We exchange so each column has enough; 532 stays the same value.", ell="Frame: “532 − 164 = ___.”",
        tier2="Build 532 with base 10 blocks and exchange.", watch="Writing 432 (took the small digit from the big one). Response: “Can we take 4 from 2? Exchange.”",
        tools=[{"k": "column", "op": "-", "a": 532, "b": 164}],
        support=dict(concrete=["Build 532 with base 10 blocks.", "Exchange 1 ten for 10 ones, then 1 hundred for 10 tens.", "Take away 164."],
                     visual=["Number line: count on from 164 to 200 (36), then to 532 (332). 36 + 332 = 368."], say="“We exchange so each column has enough.”",
                     tools=[{"k": "column", "op": "-", "a": 532, "b": 164}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}, {"k": "column", "op": "x", "a": "7", "b": "8"}],
        [{"k": "decimalgrid", "shaded": 37}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.37"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.37"]}],
        [{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}, {"k": "barbuilder", "story": "Find 1 4 of 20.", "target": {"mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}}, {"k": "equalgroups", "groups": 4, "each": 5, "total": 20}],
        [{"k": "column", "op": "-", "a": 532, "b": 164}, {"k": "base10", "a": 532, "b": 164, "op": "-"}, {"k": "pvchart", "digits": "532"}],
    ],
    "prereq": [
        [{"k": "decimalgrid", "shaded": 21}, {"k": "percentgrid", "shaded": 21}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.21"}],
        [{"k": "fractionbar", "den": 10, "shaded": 3}, {"k": "percentgrid", "shaded": 30}, {"k": "decimalgrid", "shaded": 30}],
        [{"k": "decimalgrid", "shaded": 56}, {"k": "percentgrid", "shaded": 56}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.56"}],
    ],
    "ido": [
        [{"k": "decimalgrid", "shaded": 50}, {"k": "percentgrid", "shaded": 50}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.5"}],
        [{"k": "fractionbar", "den": 10, "shaded": 3}, {"k": "percentgrid", "shaded": 30}, {"k": "decimalgrid", "shaded": 30}],
    ],
    "wedo": [
        [{"k": "decimalgrid", "shaded": 41}, {"k": "percentgrid", "shaded": 41}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.41"}],
        [{"k": "fractionbar", "den": 10, "shaded": 3}, {"k": "percentgrid", "shaded": 30}, {"k": "decimalgrid", "shaded": 30}],
        [{"k": "fractionbar", "den": 5, "shaded": 1}, {"k": "percentgrid", "shaded": 20}, {"k": "decimalgrid", "shaded": 20}],
        [{"k": "decimalgrid", "shaded": 42}, {"k": "percentgrid", "shaded": 42}, {"k": "pvchart", "digits": 35}],
    ],
    "youdo": [
        [{"k": "decimalgrid", "shaded": 24}, {"k": "percentgrid", "shaded": 24}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.24"}],
        [{"k": "decimalgrid", "shaded": 70}, {"k": "percentgrid", "shaded": 70}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.7"}],
        [{"k": "fractionbar", "den": 10, "shaded": 9}, {"k": "percentgrid", "shaded": 90}, {"k": "decimalgrid", "shaded": 90}],
        [{"k": "decimalgrid", "shaded": 50}, {"k": "percentgrid", "shaded": 50}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.5"}],
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "percentgrid", "shaded": 25}, {"k": "decimalgrid", "shaded": 25}],
        [{"k": "decimalgrid", "shaded": 50}, {"k": "percentgrid", "shaded": 50}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.5"}],
        [{"k": "fractionbar", "den": 5, "shaded": 1}, {"k": "percentgrid", "shaded": 20}, {"k": "decimalgrid", "shaded": 20}],
        [{"k": "fractionbar", "den": 10, "shaded": 3}, {"k": "percentgrid", "shaded": 30}, {"k": "decimalgrid", "shaded": 30}],
    ],
    "exit": [
        [{"k": "decimalgrid", "shaded": 24}, {"k": "percentgrid", "shaded": 24}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.24"}],
        [{"k": "fractionbar", "den": 10, "shaded": 3}, {"k": "percentgrid", "shaded": 30}, {"k": "decimalgrid", "shaded": 30}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}, {"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}),
        ({"k": "decimalgrid", "shaded": 37}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.37"}),
        ([{"k": "sharemat", "total": 20, "groups": 4, "mode": "share", "answer": 5}, {"k": "equalgroups", "groups": 4, "each": 5, "total": 20}], {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}),
        ([{"k": "base10", "a": 532, "b": 164, "op": "-"}, {"k": "pvchart", "digits": "532"}], {"k": "numberline", "from": 368, "to": 532, "open": True, "jumps": [[532, 368, "−164"]]}),
    ],
    "prereq": [
        ({"k": "decimalgrid", "shaded": 21}, {"k": "decimalgrid", "shaded": 21}),
        ({"k": "decimalgrid", "shaded": 30}, {"k": "fractionbar", "den": 10, "shaded": 3}),
        ({"k": "decimalgrid", "shaded": 56}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.56"}),
    ],
    "ido": [
        ([{"k": "fractionstrips", "dens": [1, 2, 100], "line": "1/2"}, {"k": "fractionlines", "dens": [2, 100], "marks": ["1/2"]}], {"k": "decimalgrid", "shaded": 50}),
        ({"k": "decimalgrid", "shaded": 30}, {"k": "fractionbar", "den": 10, "shaded": 3}),
    ],
    "wedo": [
        ({"k": "decimalgrid", "shaded": 41}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.41"}),
        ({"k": "fractionbar", "den": 10, "shaded": 3}, {"k": "fractionbar", "den": 10, "shaded": 3}),
        ([{"k": "paperfold", "shape": "strip", "parts": 5, "shade": 1}, {"k": "fractionbar", "den": 5, "shaded": 1}], {"k": "fractionbar", "den": 5, "shaded": 1}),
        ({"k": "decimalgrid", "shaded": 40}, {"k": "numberline", "from": 30, "to": 45, "step": 1, "marks": [35, 40, 42, 43]}),
    ],
    "youdo": [
        ({"k": "decimalgrid", "shaded": 24}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.24"}),
        ({"k": "decimalgrid", "shaded": 70}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.7"}),
        ({"k": "decimalgrid", "shaded": 90}, {"k": "fractionbar", "den": 10, "shaded": 9}),
        ({"k": "decimalgrid", "shaded": 50}, {"k": "decimalgrid", "shaded": 5}),
        ([{"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1}], {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "decimalgrid", "shaded": 5}, {"k": "fractionlines", "dens": [2, 10, 100], "marks": ["1/2", "5/10"]}),
        ([{"k": "paperfold", "shape": "strip", "parts": 5, "shade": 1}, {"k": "fractionbar", "den": 5, "shaded": 1}], {"k": "fractionbar", "den": 5, "shaded": 1}),
        ({"k": "decimalgrid", "shaded": 37}, {"k": "fractionbar", "den": 10, "shaded": 3}),
    ],
    "exit": [
        ({"k": "decimalgrid", "shaded": 24}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.24"}),
        ({"k": "decimalgrid", "shaded": 30}, {"k": "fractionbar", "den": 10, "shaded": 3}),
    ],
})
# ---- end best tools ----

# Off-grade audit (Tim, 28 Nov: GCF/LCM and percent are Grade 6; "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: Percentages are Grade 6 (6.RP.A.3); not in the K-5 CCSS."
