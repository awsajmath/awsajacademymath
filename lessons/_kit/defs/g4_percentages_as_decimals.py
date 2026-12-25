"""G4 · Percentages as decimals.
Sources: WRM Y5 Spring Block 3 (Decimals and percentages) Step 14 teaching slides, worksheet, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Percent means out of 100, so 10% is 10 hundredths = 1 tenth = 0.1 and 1% is
1 hundredth = 0.01. A hundred square reads as a percent and a decimal (45% = 0.45). The 0 holds a place: 5% = 0.05,
not 0.5; 0.6 = 60%, not 6%. To compare a percent and a decimal, make them the same form first. Pictures are redrawn:
a bar of 10 tenths labeled 0.1 above a bar labeled 10%, hundred squares, a part-whole model. Test formats: multiple
choice, compare with <, > or =, "circle all that apply", "Explain why". Year build yb45 (24 Nov). We never say
"move the decimal point": we say the value of each digit."""
from defs._yb45 import (N, attach, finish_warm, guide, gd, fr, frs, big, calc, Wm, vis, sf, lines, yes_no, mc, tf_rows,
                        choices, big_boxes, finish, hsq, pbar, pcards, pvd, MS)
from lessons import BOX
import svg

DG = lambda n: {"k": "decimalgrid", "shaded": n}
PV = lambda d: {"k": "pvchart", "cols": ["O", "t", "h"], "digits": d}
CMP = lambda a, b: f'<p class="frame">{a}&nbsp; {BOX} &nbsp;{b}</p>'
TWO = lambda sh=0, w=600: svg.stack(pbar(sh, lab="dec", w=w, h=54), pbar(sh, lab="pct", w=w, h=54), gap=10)

WARM4 = [
    calc("6 × 8 =", "48", "Multiply facts", "fluency"),
    Wm(f'Write the percent.{big("3 tenths = {B}%")}', "30%", "3 tenths = ___%", "Percentages", "last week"),
    calc("460 + 350 =", "810", "Add", "last month"),
    calc("34 × 3 =", "102", "Multiply", "last term"),
]

L = dict(
    id="G4_Percentages_as_decimals", warm_h=40, check_h=46,
    tools=["decimalgrid", "pvchart", "rekenrek", "numberline", "grid"],
    grade="Grade 4",
    title="Percentages as decimals",
    ican="I can write a percent as a decimal and a decimal as a percent.",
    ccss="4.NF.C.6, 6.RP.A.3",
    wrm="WRM Year 5 · Spring Block 3 · Step 14",
    prereq=[
        dict(q=big("1 tenth = {B}"), a="0.1", slide="Write 1 tenth as a decimal."),
        dict(q=f'Write the shaded part<br>as a decimal.{vis(hsq(34, cell=30))}{big("{B}")}', a="0.34", slide="34 hundredths are shaded. Write it as a decimal."),
        dict(q=big("1 hundredth = {B}"), a="0.01", slide="Write 1 hundredth as a decimal."),
    ],
    intro=dict(
        vocab=[("percent", "parts out of 100; the sign is %"), ("decimal", "a number with a decimal point: 0.45"),
               ("hundredths", "1 whole split into 100 equal parts")],
        svg=TWO(0),
        rule="Percent means out of 100. 10% = 10 hundredths = 1 tenth = 0.1. 1% = 1 hundredth = 0.01. So 45% = 0.45.",
        stem="___ out of 100 parts are shaded. This is equal to ___% and ___.",
    ),
    ido=[
        dict(prompt="The bars are the same length. Use them to complete.", svg=TWO(3), wide=True,
             work=frs("0.1 = {B}%", "0.3 = {B}%", "{B} = 50%"), a="10%. 30%. 0.5."),
        dict(prompt="Write the shaded part as a percent and as a decimal.", svg=hsq(45, cell=30),
             work=frs("{B} out of 100 are shaded.", "{B}% = {B}"), a="45. 45% = 0.45."),
    ],
    wedo=[
        dict(prompt="Write 0.67 as a percent.", svg=pvd([0, 6, 7], cw=120, r=15), work=fr("0.67 = {B} hundredths = {B}%"), a="67. 67%."),
        dict(prompt="Which decimal is equal to 5%? Circle it.", work=mc(["0.5", "0.05", "5.0", "0.005"]), a="b) 0.05 (5 hundredths)"),
        dict(prompt="Laith says: “0.6 is 6%.” Is Laith right?", svg=hsq(60, cell=30),
             work=yes_no() + fr("0.6 = {B}%"), a="No. 0.6 = 6 tenths = 60 hundredths = 60%."),
        dict(prompt="Write &lt;, &gt; or = in each box.", wide=True, work=CMP("0.34", "87%") + CMP("0.24", "42%") + CMP("60%", "0.6"),
             a="0.34 < 87% (34%). 0.24 < 42% (24%). 60% = 0.6."),
    ],
    youdo=[
        dict(stars=1, prompt="Use the bars. Complete.", svg=TWO(4, w=560), wide=True, work=frs("0.4 = {B}%", "{B} = 90%"), a="40%. 0.9."),
        dict(stars=1, prompt="Write the shaded part as a percent and as a decimal.", svg=hsq(23, cell=30),
             work=fr("{B}% = {B}"), a="23% = 0.23"),
        dict(stars=1, prompt="Complete.", work=frs("7% = {B}", "0.81 = {B}%"), a="0.07. 81%."),
        dict(stars=2, prompt="Write &lt;, &gt; or = in each box.", wide=True, work=CMP("0.2", "20%") + CMP("0.01", "10%") + CMP("0.56", "51%"),
             a="0.2 = 20%. 0.01 < 10%. 0.56 > 51%."),
        dict(stars=2, prompt="Order from smallest to greatest. Change each to a percent first.",
             svg=pcards(["13%", "0.03", "30%", "0.33"], w=130, h=86, fs=40, gap=22), work=fr("{B}, {B}, {B}, {B}"),
             a="0.03 (3%), 13%, 30%, 0.33 (33%)."),
        dict(stars=2, prompt="Circle all the decimals that are greater than 50%.",
             work=choices(["0.5", "0.6", "0.49", "0.05", "0.55", "0.9"]), a="0.6 (60%), 0.55 (55%) and 0.9 (90%). Not 0.5 (equal to 50%), 0.49 or 0.05."),
        MS(stars=3, prompt="The whole is 1. One part is 32%. One part is 0.6. Find the missing part as a decimal.",
           svg=svg.part_whole("1", ["32%", "0.6", None], r=40), work=fr("The missing part is {B}."),
           a="0.08 (8%). 0.32 + 0.6 = 0.92. 1 − 0.92 = 0.08."),
        dict(stars=3, prompt="Saad says: “4% is 0.4.” Is Saad right? Explain why.", work=yes_no() + lines(1),
             a="No. 4% = 4 hundredths = 0.04. 0.4 is 4 tenths = 40%."),
    ],
    exit=[
        dict(wide=True, prompt="Write each percent as a decimal.", work=fr("30% = {B}&nbsp;&nbsp;&nbsp; 7% = {B}"), a="0.3 (or 0.30). 0.07."),
        dict(wide=True, prompt="Write &lt;, &gt; or = in each box.", work=CMP("0.6", "60%") + CMP("0.05", "5%"), a="= and ="),
    ],
)
L["student_intro"] = "In this lesson we will write percents as decimals and decimals as percents."
finish_warm(L, WARM4, "Multiplication chart for box 1; a tenths bar for box 2; base 10 blocks for box 3; grid paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 3 · Step 14 · Percentages as decimals"
L["guide_url"] = ""
L["guide"] = guide(
    one="A percent is a number out of 100, so it can be written as a decimal: “10% is 10 out of 100, which is 0.1. 1% is 1 out of 100, which is 0.01.”",
    dnm="the column of a digit gives its value. 0.6 = 6 tenths = 60%, not 6%. 5% = 0.05: the 0 holds the tenths place.",
    model="A bar of 10 tenths labeled 0.1 above a bar of the same length labeled 10%; then the hundred square.",
    avoid="“Move the decimal point 2 places” as a rule with no meaning. Comparing 0.24 and 42% before both are in the same form.",
    strands=["multiply facts (fluency)", "percentages (last week)", "add (last month)", "multiply (last term)"],
    checks=["1 tenth = 0.1.", "34 hundredths shaded = 0.34.", "1 hundredth = 0.01."],
    gate="if 0.1 = 1 tenth and 0.01 = 1 hundredth are not secure, shade a 10-part bar and a hundred square and name each part as a decimal first.",
    vocab=[("percent", "parts out of 100; the sign is %"), ("decimal", "a number with a decimal point"), ("hundredths", "1 whole split into 100 equal parts")],
    words=["“Percent means out of one hundred.”", "“10% is 10 out of 100. What is that as a decimal?”", "“Does the 0 hold a place? 0.05, not 0.5.”"],
    routine="Read it → shade or place it → say “___ out of 100” → write the percent and the decimal → check the columns.",
    route=["Two bars the same length: 0.1 sits over 10%, 0.3 over 30%.", "Hundred square: 45 out of 100 = 45% = 0.45."],
    ido_watch=["<b>Says 0.3 = 3%:</b> “3 tenths of the bar. Look at the 10% bar under it.”",
               "<b>Writes 0.45 as 4.5:</b> “No ones. 4 tenths, 5 hundredths.”"],
    talk="A says a percent. B writes the decimal on a place value chart. Swap. Check on the hundred square.",
    wedo_watch=["<b>Circles 0.5 for 5%:</b> “5 out of 100 is 5 hundredths. Which column?”",
                "<b>Compares 0.24 and 42% by the digits:</b> “Make both percents first: 24% and 42%.”"],
    stuck="Go back to “___ out of 100” on the hundred square, then write the decimal in a place value chart.",
    indep="Check every student's first ★ problem within 2 minutes. Hundred squares and place value charts (O, t, h) on every desk.",
    skip="Protect: 10% = 0.1, 1% = 0.01 and reading the hundred square. Leave the ordering and the part-whole (★★★) until those are secure.",
    exits=["30% = 0.3 and 7% = 0.07: the 0 holds the tenths place.", "0.6 = 60% and 0.05 = 5%: compares in the same form."],
    show="Show a hundred square with 60 shaded. “What percent? What decimal?” (60%, 0.6.) “So is 0.6 equal to 6%?”",
    stems="“___ out of 100 parts are shaded. This is equal to ___.” “10% is 1 tenth, which is 0.1.” “To compare, I make them the same form first.”",
    support="Hundred squares, tenths bars, a place value chart (ones, tenths, hundredths), a decimal grid on the board.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: percent, decimal and hundredths.",
                      point="Percent and decimals both count hundredths: 45% is 45 out of 100, and 0.45 is 4 tenths and 5 hundredths, the same 45 out of 100.",
                      ell="Point to the % sign: “out of 100”. Point to the decimal point: “point”. Do not mix them: % is not a point.",
                      student="“45 out of 100 parts are shaded. This is equal to 45% and 0.45.” Choral, partner, alone.",
                      tier2="Hold the 0.1 bar over the 10% bar: the parts match.",
                      watch="Students who write 0.6 = 6%. Response: “6 tenths is how many hundredths?”")

attach(L, {
    "prereq": [
        N("In this problem we write 1 tenth as a decimal.", "1 tenth goes in the first column after the point: 0.1.", "1. No ones: write 0. 2. Point. 3. 1 tenth: 1.",
          "Frame: “1 tenth is zero point one.”", "Show 1 part of a 10-part bar.", "Writing 0.01. Response: “Tenths is the first place after the point.”", tools=[PV("0.1")]),
        N("In this problem we write hundredths as a decimal.", "34 hundredths = 3 tenths and 4 hundredths = 0.34.",
          "1. Count the columns: 3 tenths. 2. Count the squares: 4 hundredths. 3. Write 0.34.", "Frame: “34 hundredths is 0.34.”",
          "Count columns then squares.", "Writing 34 or 3.4. Response: “No ones. Tenths, then hundredths.”", tools=[DG(34)]),
        N("In this problem we write 1 hundredth as a decimal.", "1 hundredth is in the second column after the point: 0.01. The 0 holds the tenths place.",
          "1. 0 ones. 2. 0 tenths. 3. 1 hundredth: 0.01.", "Frame: “1 hundredth is 0.01.”", "Use a place value chart.",
          "Writing 0.1. Response: “0.1 is a whole column. 1 hundredth is 1 square.”",
          stuck="Gate: if tenths and hundredths as decimals are not secure, shade them on a bar and a hundred square before the lesson.", tools=[PV("0.01")]),
    ],
    "ido": [
        N("In this problem we use two bars.", "The bars are the same whole. Each part is 1 tenth: 0.1 on top, 10% below. 3 parts are 0.3 = 30%; half is 0.5 = 50%.",
          "1. Find the part. 2. Read the label above and below. 3. Count the parts.", "Frame: “10% is 1 tenth, which is 0.1.”",
          "Put a ruler down the bars to line up each part.", "Writing 0.3 = 3%. Response: “Read the bar under it: 30%.”",
          say="“10% is 10 out of 100. What is that as a decimal?”", tools=[{"k": "fractionbar", "den": 10, "shaded": 3}]),
        N("In this problem we read a hundred square.", "45 of 100 shaded: 45% and 4 tenths and 5 hundredths = 0.45.",
          "1. Count: 45. 2. Write 45%. 3. Write 0.45 (4 columns, 5 squares).", "Frame: “45 out of 100 parts are shaded. This is equal to 45% and 0.45.”",
          "Cover the unshaded part.", "Writing 4.5. Response: “No ones. 4 tenths, 5 hundredths.”", tools=[DG(45)]),
    ],
    "wedo": [
        N("In this problem we write 0.67 as a percent.", "0.67 = 6 tenths and 7 hundredths = 67 hundredths = 67%.",
          "1. Read the chart. 2. Say the hundredths: 67. 3. Write 67%.", "Frame: “0.67 is 67 hundredths, so it is 67%.”",
          "Shade 0.67 on a hundred square.", "Writing 6.7%. Response: “How many hundredths in all?”", tools=[PV("0.67")]),
        N("In this problem we find 5% as a decimal.", "5% = 5 hundredths: 0 tenths, so 0.05.", "1. 5 out of 100 = 5 hundredths. 2. Put 5 in the hundredths. 3. 0 in the tenths.",
          "Read each choice aloud: “zero point five, zero point zero five ...”.", "Forced choice first: “0.05 or 0.5?”",
          "Circling 0.5. Response: “0.5 is 5 tenths = 50%.”", tools=[PV("0.05")]),
        N("In this problem we check Laith.", "0.6 = 6 tenths = 60 hundredths = 60%. 6% is only 6 squares.",
          "1. Shade 0.6: 6 columns. 2. Count the squares: 60. 3. Write 60%.", "Frame: “Laith is not right because 0.6 is ___%.”",
          "Shade 6 columns and 6 squares side by side.", "Agreeing with Laith. Response: “How many squares are in 6 columns?”", tools=[DG(60)]),
        N("In this problem we compare a decimal and a percent.", "Make both percents: 0.34 = 34% < 87%; 0.24 = 24% < 42%; 60% = 0.6.",
          "1. Change the decimal to a percent. 2. Compare. 3. Write &lt;, &gt; or =.", "Frame: “I make them the same form first.”",
          "Shade both on hundred squares.", "Writing 0.24 > 42% (looks at digits). Response: “Change 0.24 to a percent first.”", tools=[DG(24)]),
    ],
    "youdo": [
        N("In this problem we use the bars.", "★ 4 parts = 0.4 = 40%. 9 parts = 90% = 0.9.", "1. Count the parts. 2. Read the label on each bar.",
          "Frame: “0.4 is 40%.”", "Line the bars up with a ruler.", "Writing 4%. Response: “Each part of the bottom bar is 10%.”",
          tell="“Read the top bar and the bottom bar.”", tools=[{"k": "fractionbar", "den": 10, "shaded": 4}]),
        N("In this problem we read a hundred square.", "★ 23 of 100 = 23% = 0.23.", "1. Count the shaded. 2. Write the percent. 3. Write the decimal.",
          "Frame: “23 out of 100 is 23% and 0.23.”", "Count columns then squares.", "Writing 2.3. Response: “2 tenths, 3 hundredths: 0.23.”",
          tell="“Count the columns first.”", tools=[DG(23)]),
        N("In this problem we change both ways.", "★ 7% = 7 hundredths = 0.07. 0.81 = 81 hundredths = 81%.",
          "1. Say “___ out of 100”. 2. Write it in the other form. 3. Check the 0.", "Frame: “7% is 7 hundredths, so 0.07.”",
          "Use a place value chart.", "Writing 0.7 for 7%. Response: “Is 7 in the tenths or the hundredths?”",
          tell="“Does the 0 hold a place?”", tools=[PV("0.07")]),
        N("In this problem we compare.", "★★ Make both percents: 0.2 = 20% (=); 0.01 = 1% < 10%; 0.56 = 56% > 51%.",
          "1. Change the decimal to a percent. 2. Compare. 3. Write the sign.", "Frame: “___ is greater than ___.”",
          "Shade both on hundred squares.", "Writing 0.01 = 10%. Response: “0.01 is 1 square: 1%.”", tell="“Same form first.”", tools=[DG(56)]),
        N("In this problem we order decimals and percents.", "★★ As percents: 13%, 3%, 30%, 33%. Order: 0.03, 13%, 30%, 0.33.",
          "1. Write each card as a percent. 2. Order the percents. 3. Write the cards in order.", "Frame: “I change them all to percents first.”",
          "Write the percent under each card.", "Putting 13% first. Response: “0.03 is 3%. Which is smaller?”", tell="“Change every card to a percent.”",
          tools=[DG(33)]),
        N("In this problem we find all decimals greater than 50%.", "★★ 50% = 0.5. Greater: 0.6, 0.55, 0.9. 0.5 is equal, not greater.",
          "1. 50% = 0.50. 2. Write each card with 2 digits after the point. 3. Circle the greater ones.",
          "Frame: “0.6 is greater than 50% because 0.6 is 60%.”", "Shade each on a hundred square.",
          "Circling 0.5 or 0.49. Response: “Is it greater, or equal?”", tell="“Circle all that apply. Equal is not greater.”", tools=[DG(50)]),
        N("In this problem we find the missing part.", "★★★ Use one form: 0.32 + 0.6 = 0.92, and 1 − 0.92 = 0.08 = 8%.",
          "1. Change 32% to 0.32. 2. Add the parts. 3. Take the sum from 1.", "Frame: “The missing part is ___ because ___.”",
          "Shade the parts on a hundred square: 32 and 60.", "Writing 0.62 or 62%. Response: “Add 32 and 60 first. What is left of 100?”",
          tell="“Change everything to one form first.”", tools=[DG(92)]),
        N("In this problem we check Saad and explain why.", "★★★ 4% = 4 hundredths = 0.04. 0.4 is 40%.",
          "1. 4% = 4 out of 100. 2. Write it in a chart. 3. Write why Saad is not right.", "Frame: “Saad is not right because ___.”",
          "Shade 4% and 0.4 on two hundred squares.", "Agreeing with Saad. Response: “0.4 is 4 columns. 4% is 4 squares.”",
          tell="“Show it on a hundred square.”", tools=[DG(4)]),
    ],
    "exit": [
        N("In this problem we write percents as decimals.", "30% = 0.3; 7% = 0.07.", "1. Say “out of 100”. 2. Write the decimal.", "Read it aloud.",
          "Allow a place value chart.", "Writing 0.7 for 7%. Note it; reteach the 0 placeholder.", reveals="Changes a percent to a decimal."),
        N("In this problem we compare.", "0.6 = 60% and 0.05 = 5%: both equal.", "1. Change the decimal to a percent. 2. Compare.", "Read it aloud.",
          "Allow a hundred square.", "Writing > for 0.6 and 60%. Note it; reteach the same form first.", reveals="Compares in the same form."),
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

TB = lambda n: {"k": "fractionbar", "den": 10, "shaded": n}
_sup(L, {
    "prereq": [
        S(["Cut a strip into 10 equal parts.", "Color 1 part: 1 tenth."], ["Write 0.1 in a chart: 0 ones, 1 tenth."], "“1 of 10 equal parts is 0.1.”", [TB(1), PV("0.1")]),
        S(["Cover 34 squares of a hundred square with counters: 3 full columns and 4 more.", "Say: 3 tenths and 4 hundredths."],
          ["Write 0.34 in a chart: 3 tenths, 4 hundredths."], "“34 out of 100 is 0.34.”", [DG(34)]),
        S(["Put 1 counter on 1 square of a hundred square."], ["Write 0.01 in a chart. 0 tenths hold the place."], "“1 of 100 equal parts is 0.01.”", [DG(1), PV("0.01")]),
    ],
    "ido": [
        S(["Lay a tenths strip over a 100-square strip the same length.", "1 tenth covers 10 small squares: 10%.", "Count 3 tenths: 30 squares."],
          ["Draw the 2 bars. Write 0.1 above and 10% below each part."], "“1 tenth is 10 out of 100: 10%.”", [TB(3), DG(30), DG(50)]),
        S(["Cover 45 squares with counters: 4 columns and 5 more.", "Count: 45 out of 100."], ["Write 45% and 0.45 under the square."],
          "“45 out of 100 is 45% and 0.45.”", [DG(45), PV("0.45")]),
    ],
    "wedo": [
        S(["Build 0.67 with 6 tenth counters and 7 hundredth counters.", "Exchange each tenth for 10 hundredths: 67 hundredths."],
          ["Shade 0.67 on a hundred square: 6 columns and 7 squares."], "“67 hundredths is 67 out of 100: 67%.”", [PV("0.67"), DG(67)]),
        S(["Put 5 counters on 5 squares of a hundred square.", "Put 0.05 in a chart: 0 tenths, 5 hundredths."], ["Shade 5% and 0.5 on 2 squares. Compare."],
          "“5 out of 100 is 5 hundredths: 0.05.”", [DG(5), DG(50), PV("0.05")]),
        S(["Shade 6 columns of a hundred square.", "Count the small squares: 60."], ["Shade 6 squares on a second square. Compare: 6% is much less."],
          "“0.6 is 6 tenths, which is 60 hundredths: 60%.”", [DG(60), DG(6)]),
        S(["Shade each decimal on a hundred square.", "Shade each percent on another. Compare the areas."], ["Write each decimal as a percent first: 34%, 24%, 60%."],
          "“Same form first, then compare.”", [DG(34), DG(87), DG(24), DG(42), DG(60)], ptools=[DG(34), DG(87), DG(24), DG(42), DG(60)]),
    ],
    "youdo": [
        S(["Lay the tenths strip over the 100-square strip.", "Count 4 tenths: 40 squares."], ["Write 0.4 above and 40% below."], "“Each tenth is 10%.”", [TB(4), DG(40), DG(90)]),
        S(["Cover 23 squares: 2 columns and 3 more."], ["Write 23% and 0.23."], "“23 out of 100 is 23% and 0.23.”", [DG(23)]),
        S(["Put 7 counters on 7 squares.", "Put 0.07 in a chart."], ["Shade 81 squares: 8 columns and 1 square. Write 81%."], "“7 hundredths is 0.07. 81 hundredths is 81%.”",
          [DG(7), DG(81), PV("0.07")], ptools=[PV("0.07"), DG(81)]),
        S(["Shade each pair on 2 hundred squares.", "Which shading is bigger?"], ["Write each decimal as a percent: 20%, 1%, 56%."], "“Same form first.”",
          [DG(20), DG(1), DG(10), DG(56), DG(51)], ptools=[DG(20), DG(1), DG(10), DG(56), DG(51)]),
        S(["Shade each card on a hundred square.", "Line the squares up from least to most shaded."], ["Number line 0% to 40%: mark 3%, 13%, 30%, 33%."],
          "“Change every card to a percent, then order.”", [{"k": "numberline", "from": 0, "to": 40, "step": 5, "marks": [3, 13, 30, 33]}, DG(3), DG(33)],
          ptools=[DG(13), DG(3), DG(30), DG(33)]),
        S(["Shade 50 squares on a hundred square (5 columns).", "Shade each decimal. Is it more than 5 columns?"], ["Number line 0 to 1: mark 0.5. Circle the numbers to its right."],
          "“Greater than 50% means more than half.”", [DG(50), {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "marks": [0.05, 0.49, 0.5, 0.55, 0.6, 0.9], "decimals": 2}]),
        S(["Shade 32 squares in one color and 60 in another.", "Count the empty squares: 8."], ["Bar model: whole 1 (100%), parts 32% and 60% and ?."],
          "“The parts make 100. 100 − 92 = 8, so 0.08.”", [{"k": "decimalgrid", "shaded": 32, "shaded2": 60}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [32, 60, "?"], "answer": 8, "unit": "%"}],
          ptools=[{"k": "decimalgrid", "shaded": 32, "shaded2": 60}]),
        S(["Shade 4 squares on one hundred square.", "Shade 4 columns on another."], ["Write 0.04 and 0.4 in a chart."], "“4% is 4 squares, 0.04. 0.4 is 4 columns, 40%.”",
          [DG(4), DG(40)], ptools=[DG(4), DG(40)]),
    ],
    "exit": [
        S(["Shade 30 squares and 7 squares on 2 hundred squares."], ["Write 0.3 and 0.07 in a chart."], "“30 out of 100 is 0.3. 7 out of 100 is 0.07.”",
          [DG(30), DG(7)], ptools=[PV("0.30"), PV("0.07")]),
        S(["Shade 0.6 (6 columns) and 60% (60 squares). Same?"], ["Write 0.05 as 5 hundredths: 5%."], "“Same form first.”", [DG(60), DG(5)], ptools=[DG(60), DG(5)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 6 × 8.", steps=["Think 6 × 4 = 24.", "Double it: 48.", "Write 48."],
        point="6 × 8 is 6 groups of 8; 2 groups of 6 × 4 give the same total.", ell="Frame: “6 times 8 is ___.”",
        tier2="Use the multiplication chart: row 6, column 8.", watch="Writing 42 or 56. Response: “Count in 8s 6 times.”",
        tools=[{"k": "multchart", "hit": [6, 8]}],
        support=dict(concrete=["Make 6 rows of 8 counters.", "Count in 8s."], visual=["Draw a 6 by 8 array split after 4 columns: 24 + 24."],
                     say="“6 groups of 8 make 48.”", tools=[{"k": "array", "rows": 6, "cols": 8, "split": 4, "showTotal": True}])),
    _gd(intro="In this box we write 3 tenths as a percent.", steps=["1 tenth is 10 out of 100.", "3 tenths are 30 out of 100.", "Write 30%."],
        point="Each tenth is 10 hundredths, so 3 tenths are 30 hundredths: 30%.", ell="Frame: “3 tenths is ___%.”",
        tier2="Shade 3 columns of a hundred square and count.", watch="Writing 3%. Response: “How many squares in 3 columns?”",
        tools=[DG(30)], support=dict(concrete=["Shade 3 columns of a hundred square.", "Count the squares: 30."], visual=["Draw a tenths bar over a 100% bar."],
                                     say="“3 tenths cover 30 out of 100.”", tools=[DG(30), TB(3)])),
    _gd(intro="In this box we add 460 + 350.", steps=["Hundreds: 400 + 300 = 700.", "Tens: 60 + 50 = 110.", "700 + 110 = 810."],
        point="We add the same places; 11 tens exchange for 1 hundred and 1 ten.", ell="Frame: “460 + 350 = ___.”",
        tier2="Build both with base 10 blocks.", watch="Writing 710 (no exchange). Response: “11 tens: exchange 10 tens.”",
        tools=[{"k": "column", "op": "+", "a": 460, "b": 350}],
        support=dict(concrete=["Build 460 and 350 with base 10 blocks.", "Put the rods together: 11 tens. Exchange 10 tens for 1 hundred."],
                     visual=["Number line: 460 + 300 = 760, + 50 = 810."], say="“10 tens make 1 hundred.”",
                     tools=[{"k": "numberline", "from": 450, "to": 850, "step": 50, "marks": [460, 810], "jumps": [[460, 760, "+ 300"], [760, 810, "+ 50"]]}])),
    _gd(intro="In this box we multiply 34 × 3.", steps=["Break apart 34: 30 and 4.", "30 × 3 = 90. 4 × 3 = 12.", "90 + 12 = 102."],
        point="We multiply each part of 34 by 3, then add the parts.", ell="Frame: “34 × 3 = ___.”",
        tier2="Build 3 groups of 34 with base 10 blocks.", watch="Writing 92 (lost the exchange). Response: “12 ones: exchange 10 ones.”",
        tools=[{"k": "column", "op": "x", "a": 34, "b": 3}],
        support=dict(concrete=["Make 3 groups of 34 with rods and cubes.", "Rods: 9 tens. Cubes: 12 ones. Exchange 10 ones."],
                     visual=["Area model: 30 and 4 by 3."], say="“3 groups of 30 and 3 groups of 4 make 102.”",
                     tools=[{"k": "column", "op": "x", "a": 34, "b": 3}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [6, 8]}, {"k": "array", "rows": 6, "cols": 8, "split": 4, "showTotal": True}, {"k": "column", "op": "x", "a": "6", "b": "8"}],
        [{"k": "decimalgrid", "shaded": 30}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.3"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.3"]}],
        [{"k": "column", "op": "+", "a": 460, "b": 350}, {"k": "base10", "a": 460, "b": 350, "op": "+"}, {"k": "pvchart", "digits": "460"}],
        [{"k": "column", "op": "x", "a": 34, "b": 3}, {"k": "areamodel", "a": 34, "b": 3, "split": "place"}, {"k": "array", "rows": 3, "cols": 34, "showTotal": True}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.1"}, {"k": "decimalgrid", "grid": 10, "shaded": 1}, {"k": "fractionbar", "den": 10, "shaded": 1}],
        [{"k": "decimalgrid", "shaded": 34}, {"k": "percentgrid", "shaded": 34}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.34"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.01"}, {"k": "percentgrid", "shaded": 1}, {"k": "decimalgrid", "shaded": 1}],
    ],
    "ido": [
        [{"k": "fractionbar", "den": 10, "shaded": 3}, {"k": "percentgrid", "shaded": 30}, {"k": "decimalgrid", "shaded": 30}],
        [{"k": "decimalgrid", "shaded": 45}, {"k": "percentgrid", "shaded": 45}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}],
    ],
    "wedo": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.67"}, {"k": "percentgrid", "shaded": 67}, {"k": "decimalgrid", "shaded": 67}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.05"}, {"k": "percentgrid", "shaded": 5}, {"k": "decimalgrid", "shaded": 5}],
        [{"k": "decimalgrid", "shaded": 60}, {"k": "percentgrid", "shaded": 60}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.6"}],
        [{"k": "decimalgrid", "shaded": 34}, {"k": "percentgrid", "shaded": 34}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.34"}],
    ],
    "youdo": [
        [{"k": "fractionbar", "den": 10, "shaded": 4}, {"k": "percentgrid", "shaded": 40}, {"k": "decimalgrid", "shaded": 40}],
        [{"k": "decimalgrid", "shaded": 23}, {"k": "percentgrid", "shaded": 23}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.23"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.07"}, {"k": "percentgrid", "shaded": 81}, {"k": "decimalgrid", "shaded": 81}],
        [{"k": "decimalgrid", "shaded": 20}, {"k": "percentgrid", "shaded": 20}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.2"}],
        [{"k": "decimalgrid", "shaded": 13}, {"k": "percentgrid", "shaded": 13}, {"k": "pvchart", "digits": 13}],
        [{"k": "decimalgrid", "shaded": 50}, {"k": "percentgrid", "shaded": 50}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.5"}],
        [{"k": "decimalgrid", "shaded": 32, "shaded2": 60}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.92"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.32", "+0.32"], ["0.32", "0.92", "+0.6"]]}],
        [{"k": "decimalgrid", "shaded": 4}, {"k": "percentgrid", "shaded": 4}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.04"}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.30"}, {"k": "percentgrid", "shaded": 30}, {"k": "decimalgrid", "shaded": 30}],
        [{"k": "decimalgrid", "shaded": 60}, {"k": "percentgrid", "shaded": 60}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.6"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 8, "split": 4, "showTotal": True}, {"k": "array", "rows": 6, "cols": 8, "split": 4, "showTotal": True}),
        ({"k": "decimalgrid", "shaded": 30}, {"k": "fractionbar", "den": 10, "shaded": 3}),
        ([{"k": "base10", "a": 460, "b": 350, "op": "+"}, {"k": "pvchart", "digits": "460"}], {"k": "numberline", "from": 450, "to": 850, "step": 50, "marks": [460, 810], "jumps": [[460, 760, "+ 300"], [760, 810, "+ 50"]]}),
        ({"k": "array", "rows": 3, "cols": 34, "showTotal": True}, [{"k": "areamodel", "a": 34, "b": 3, "split": "place"}, {"k": "array", "rows": 3, "cols": 34, "showTotal": True}]),
    ],
    "prereq": [
        ({"k": "fractionbar", "den": 10, "shaded": 1}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.1"}),
        ({"k": "decimalgrid", "shaded": 34}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.34"}),
        ({"k": "decimalgrid", "shaded": 1}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.01"}),
    ],
    "ido": [
        ({"k": "fractionbar", "den": 10, "shaded": 3}, {"k": "fractionbar", "den": 10, "shaded": 3}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}, {"k": "decimalgrid", "shaded": 45}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.67"}, {"k": "decimalgrid", "shaded": 67}),
        ({"k": "decimalgrid", "shaded": 5}, {"k": "decimalgrid", "shaded": 5}),
        ({"k": "decimalgrid", "shaded": 60}, {"k": "decimalgrid", "shaded": 60}),
        ({"k": "decimalgrid", "shaded": 34}, {"k": "decimalgrid", "shaded": 87}),
    ],
    "youdo": [
        ({"k": "fractionbar", "den": 10, "shaded": 4}, {"k": "decimalgrid", "shaded": 40}),
        ({"k": "decimalgrid", "shaded": 23}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.23"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.07"}, {"k": "decimalgrid", "shaded": 7}),
        ({"k": "decimalgrid", "shaded": 20}, {"k": "decimalgrid", "shaded": 1}),
        ({"k": "decimalgrid", "shaded": 3}, {"k": "numberline", "from": 0, "to": 40, "step": 5, "marks": [3, 13, 30, 33]}),
        ({"k": "decimalgrid", "shaded": 50}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "marks": [0.05, 0.49, 0.5, 0.55, 0.6, 0.9], "decimals": 2}),
        ({"k": "decimalgrid", "shaded": 32, "shaded2": 60}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [32, 60, "?"], "answer": 8, "unit": "%"}),
        ({"k": "decimalgrid", "shaded": 4}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.04"}),
    ],
    "exit": [
        ({"k": "decimalgrid", "shaded": 30}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.30"}),
        ({"k": "decimalgrid", "shaded": 60}, {"k": "decimalgrid", "shaded": 5}),
    ],
})
# ---- end best tools ----

# Off-grade audit (Tim, 28 Nov: GCF/LCM and percent are Grade 6; "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: Percentages are Grade 6 (6.RP.A.3); not in the K-5 CCSS."
