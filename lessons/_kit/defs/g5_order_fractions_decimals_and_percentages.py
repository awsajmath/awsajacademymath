"""G5 · Order fractions, decimals and percentages.
Sources: WRM Y6 Spring Block 4 (Fractions, decimals and percentages) Step 6 teaching slides, worksheet, answers,
TA pre-teach and its Guide D teaching guide (Curriculum Hub). To compare or order fractions, decimals and percents,
first write them all in the same form (hundredths), then compare; 1 half (0.5, 50%) is a quick benchmark; a 0 to 1
number line shows the order. Never compare by the raw digits (11% is less than 0.6). Ascending = smallest first,
descending = greatest first. Pictures are our own (a 0 to 1 number line, value cards). Test formats: <, >, = boxes,
4-option multiple choice, circle all that apply, True / False, Explain why, a multi-step problem with a work grid.
Year build yb69."""
from defs._yb69 import (unstack, N, attach, finish_warm, guide, gd, fr, frs, big, calc, Wm, vis, sf, lines, yes_no, mc, tf_rows,
                        choices, big_boxes, finish, hsq, pcards, MS, pick, fdp_line, ftab)

DG = lambda n: {"k": "decimalgrid", "grid": 100, "shaded": n}
NL = {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all"}
PV = {"k": "pvchart"}

WARM4 = [
    calc("12 × 5 =", "60", "Multiply facts", "fluency"),
    Wm(big("0.35 = {B}%"), "35%", "0.35 = ___%", "Percentages", "last week"),
    Wm(big("Solve: <i>d</i> ÷ 4 = 9") + big("<i>d</i> = {B}"), "36", "Solve: d ÷ 4 = 9", "Algebra", "last month"),
    calc("2,508 × 3 =", "7,524", "Multiply", "last term"),
]

L = dict(
    id="G5_Order_fractions_decimals_and_percentages", warm_h=40, check_h=46,
    tools=["numberline", "decimalgrid", "pvchart", "fractionbar", "grid"],
    grade="Grade 5",
    title="Order fractions, decimals and percentages",
    ican="I can compare and order fractions, decimals and percents.",
    ccss="4.NF.A.2, 6.RP.A.3",
    wrm="WRM Year 6 · Spring Block 4 · Step 6",
    prereq=[
        dict(q=big(f'{sf(3, 5)} = {{B}}%'), a="60%", slide="3 fifths = ___%"),
        dict(q=f'Write &lt;, &gt; or =.{big("0.45 {B} 0.5")}', a="<", slide="0.45 ___ 0.5"),
        dict(q=big(f'{sf(1, 2)} = {{B}} = {{B}}%'), a="0.5 = 50%", slide="1 half = ___ = ___%"),
    ],
    intro=dict(
        vocab=[("order", "put in size order"), ("ascending", "smallest to greatest"), ("descending", "greatest to smallest")],
        svg=fdp_line([(0.1, "10%"), (0.55, "0.55"), (0.75, "3/4")]),
        rule="Write them all as hundredths first. Then compare. Then order.",
        stem="I write them all as hundredths. In order, smallest to greatest: ___, ___, ___.",
    ),
    ido=[
        dict(prompt="Order from smallest to greatest. Write each as hundredths first.", wide=True,
             svg=ftab([("0.97", None), ("95%", None), ((3, 4), None)], heads=("Amount", "Hundredths")),
             work=big("{B}, {B}, {B}"), a="97, 95, 75 hundredths. Order: 3/4, 95%, 0.97."),
        dict(prompt="Is each amount more or less than 1 half? Circle.", svg=None,
             work=fr(f'0.45 {pick("more", "less")}') + fr(f'51% {pick("more", "less")}'), a="0.45 is less (45 hundredths). 51% is more."),
    ],
    wedo=[
        dict(prompt="Write each letter in the right box on the number line.", wide=True,
             svg=fdp_line(boxes=[0.1, 0.55, 0.75, 0.9]),
             work=big("A: 0.55 · B: 90% · C: 3 fourths · D: 1 tenth"), a="0.1 = D, 0.55 = A, 0.75 = C, 0.9 = B"),
        dict(prompt="Dora says: “11% is the greatest because 11 is the greatest number.” Is Dora right? Explain why.", svg=pcards(["0.6", (2, 5), "11%"]),
             work=yes_no() + lines(1), a="No. 11% = 11 hundredths, 2 fifths = 40 hundredths, 0.6 = 60 hundredths. 0.6 is the greatest."),
        dict(prompt="Write &lt;, &gt; or =.", svg=None, work=big(f'{sf(3, 5)} {{B}} 35%'), a="> (3 fifths = 60%)"),
        dict(prompt="Which is the greatest? Circle it.", svg=None, work=mc(["0.3", sf(7, 20), "33%", "0.29"]), a="b) 7/20 = 35 hundredths."),
    ],
    youdo=[
        dict(stars=1, prompt="Write &lt;, &gt; or =.", svg=None, work=big("0.7 {B} 65%"), a="> (0.7 = 70%)"),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", svg=None, work=big(f'{sf(1, 2)} {{B}} 50%'), a="="),
        dict(stars=1, prompt="Circle all the amounts that are less than 1 half.", wide=True, svg=None,
             work=choices(["0.45", "51%", sf(2, 5), "0.6", "9%"]), a="0.45, 2/5, 9%"),
        dict(stars=2, prompt="Order in ascending order (smallest first).", wide=True, svg=pcards(["0.7", (3, 5), "18%"]),
             work=big("{B}, {B}, {B}"), a="18%, 3/5, 0.7"),
        dict(stars=2, prompt="Order in descending order (greatest first).", wide=True, svg=pcards([(3, 4), "0.8", "72%"]),
             work=big("{B}, {B}, {B}"), a="0.8, 3/4, 72%"),
        dict(stars=2, prompt="Circle True or False for each one.", wide=True,
             work=tf_rows("0.4 is greater than 14%.", f"{sf(3, 10)} = 0.3", "0.09 is greater than 10%."), a="True. True. False (0.09 = 9%)."),
        dict(stars=3, prompt="Aisha says: “78% is more than 40 fiftieths because 78 is more than 40.” Is Aisha right? Explain why.", svg=None,
             work=yes_no() + big(f'{sf(40, 50)} = {{B}}%') + lines(1), a="No. 40 fiftieths = 80 hundredths = 80%, and 80% is more than 78%."),
        MS(stars=3, prompt="Ali eats 1 fourth of a cake. Bea eats 0.3 of it. Cal eats 20%. 1. Who eats the most? 2. What percent is left?",
           work=fr("{B} eats the most.") + fr("{B}% is left."), a="25%, 30%, 20%: Bea eats the most. 25 + 30 + 20 = 75, so 25% is left."),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=big(f'{sf(4, 5)} {{B}} 85%'), a="< (4 fifths = 80%)"),
        dict(wide=True, prompt="Order from smallest to greatest.", svg=pcards(["21%", "0.9", (7, 10), (13, 100)]), work=big("{B}, {B}, {B}, {B}"),
             a="13/100, 21%, 7/10, 0.9"),
    ],
)
L["student_intro"] = "In this lesson we will compare and order fractions, decimals and percents."
finish_warm(L, WARM4, "Multiplication chart for box 1; a hundred square for box 2; a bar model for box 3; place value counters for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 4 · Step 6 · Order fractions, decimals and percentages"
L["guide_url"] = "https://drive.google.com/file/d/1z0DmUXHs33hNrwymyn_Ia8RFyRFewZ2Y/view"
L["guide"] = guide(
    one="To order fractions, decimals and percents, first put them in the same form (hundredths), then compare: “I write them all as hundredths, then order from smallest to greatest.”",
    dnm="same form before comparing, never the raw digits (11% is less than 0.6). 1 half = 0.5 = 50% is a quick benchmark. Ascending = smallest first; descending = greatest first.",
    model="A 0 to 1 number line with 0.5 marked, and a table that writes every amount as hundredths.",
    avoid="Comparing 3 fifths and 35% without changing them first. Mixed numbers and improper fractions.",
    strands=["multiply facts (fluency)", "percentages (last week)", "algebra (last month)", "multiply (last term)"],
    checks=["3 fifths = 60%.", "0.45 is less than 0.5.", "1 half = 0.5 = 50%."],
    gate="if changing between forms (yesterday) is not secure, compare 3 fifths and 0.3 by making both tenths first (instructional assistant pre-teach).",
    vocab=[("order", "put in size order"), ("ascending", "smallest first"), ("descending", "greatest first")],
    words=["“Are they in the same form? Change them first.”", "“Write them all as hundredths.”", "“Is it more or less than a half?”",
           "“Where does it go on the number line?”"],
    routine="Read it → change each to hundredths → place it on the line → say the order → check with &lt; or &gt;.",
    route=["Say the rule: same form first, then compare.", "Change every amount to hundredths.", "Compare 2 amounts with &lt;, &gt;, =.",
           "Use 1 half as a benchmark.", "Place the amounts on a 0 to 1 number line.", "Order the whole set; read it back."],
    ido_watch=["<b>Orders by the digits:</b> “Write them all as hundredths first.”", "<b>Says 0.45 is more than a half:</b> “1 half is 50 hundredths. Is 45 more?”"],
    talk="A changes an amount to hundredths. B places it on the number line and says “more or less than a half”. Swap.",
    wedo_watch=["<b>Agrees with Dora:</b> “11% is 11 hundredths. 0.6 is 60 hundredths.”", "<b>Writes 3 fifths &lt; 35%:</b> “3 fifths is 60%. Which is greater?”",
                "<b>Picks 33%:</b> “7 twentieths × 5 = 35 hundredths.”"],
    stuck="Order 0.2, 0.4 and 0.6 first, then 0.5, 1 half and 50% (all the same), then come back.",
    indep="Check every student's first ★ problem within 2 minutes. Number lines and hundred squares on every desk.",
    skip="Protect: change to hundredths, compare, order on the line. Leave Aisha and the cake (★★★) until ordering is secure.",
    exits=["4 fifths &lt; 85% (80% is less than 85%).", "13 hundredths, 21%, 7 tenths, 0.9: all as hundredths first."],
    show="Show 0.6, 2 fifths and 11%. “Order smallest to greatest. Show your work.” (11%, 2 fifths, 0.6: 11, 40, 60 hundredths.)",
    stems="“I write them all as hundredths first.” “___ is ___ hundredths, so it is greater.” “It is more than a half.” “In order: ___, ___, ___.”",
    support="A 0 to 1 number line, hundred squares, a place value chart, value cards to move.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: order, ascending and descending.",
                      point="To order we compare sizes. Ascending goes up: smallest first. Descending goes down: greatest first.",
                      ell="Walk a hand up a ramp: “ascending, going up.” Walk it down: “descending, going down.” Students copy and echo.",
                      student="“In order, smallest to greatest: 10%, 0.55, 3 fourths.” Choral, partner, alone.",
                      tier2="Give 3 value cards. Change each to hundredths on a sticky note, then lay them on a 0 to 1 line.",
                      watch="Mixing up ascending and descending. Response: “Ascending goes up: start with the smallest.”")

attach(L, {
    "prereq": [
        N("In this problem we change fifths to a percent.", "5 × 20 = 100, so × 20: 3 fifths = 60 hundredths = 60%.", ["× 20 top and bottom.", "Write 60%."],
          "Frame: “3 fifths = 60%.”", "Count in 20s.", "Writing 3%. Response: “Make it out of 100 first.”", tools=[{"k": "fractionbar", "den": 5, "shaded": 3}]),
        N("In this problem we compare 2 decimals.", "0.5 is 50 hundredths. 45 hundredths is less, so 0.45 &lt; 0.5.", ["Write both as hundredths: 45 and 50.", "45 is less: &lt;."],
          "Frame: “0.45 is less than 0.5.”", "Shade both on hundred squares.", "Saying 45 &gt; 5. Response: “0.5 is 50 hundredths.”", tools=[DG(45), {"k": "pvchart", "digits": "0.45", "cols": ["O", "t", "h"]}]),
        N("In this problem we name 1 half 3 ways.", "1 half = 5 tenths = 50 hundredths: 0.5 and 50%.", ["Half of 100 is 50.", "Write 0.5 and 50%."],
          "Frame: “1 half = 0.5 = 50%.”", "Shade half a hundred square.", "Writing 0.2. Response: “Half of 1 whole is 0.5.”",
          stuck="Gate: if changing between forms is not secure, compare by making tenths first.", tools=[DG(50)]),
    ],
    "ido": [
        N("In this problem we order 3 amounts.", "Hundredths make them easy to compare: 0.97 = 97, 95% = 95, 3 fourths = 75 hundredths.",
          ["Write 0.97 as 97 hundredths.", "Write 95% as 95 hundredths.", "3 fourths × 25 = 75 hundredths.", "Order: 75, 95, 97."],
          "Frame: “I write them all as hundredths first.”", "Use a hundred square for each.", "Putting 95% last. Response: “95 or 97: which is greater?”",
          say="“Are they in the same form? Change them first.”", tools=[DG(75), NL]),
        N("In this problem we use 1 half.", "1 half is 50 hundredths. 0.45 is 45 hundredths: less. 51% is 51 hundredths: more.",
          ["1 half = 50 hundredths.", "0.45 = 45: less.", "51% = 51: more."], "Frame: “0.45 is less than a half.”", "Mark 0.5 on a number line.",
          "Saying 0.45 is more. Response: “Is 45 more than 50?”", say="“Is it more or less than a half?”", tools=[NL]),
    ],
    "wedo": [
        N("In this problem we place amounts on a number line.", "Each small jump is 1 tenth. 1 tenth = 0.1; 0.55 is halfway between 0.5 and 0.6; 3 fourths = 0.75; 90% = 0.9.",
          ["Change each to a decimal.", "Find it on the line.", "Write the letter in the box."], "Frame: “___ goes at ___.”", "Count the tenths with a finger.",
          "Putting 90% near 0.09. Response: “90% is 90 hundredths = 0.9.”", tools=[NL]),
        N("In this problem we check Dora.", "Same form: 11% = 11, 2 fifths = 40, 0.6 = 60 hundredths. 0.6 is the greatest.",
          ["Write each as hundredths.", "Compare.", "Write why Dora is not right."], "Frame: “Dora is not right because 0.6 = 60 hundredths.”",
          "Shade each on a hundred square.", "Agreeing with Dora. Response: “11 hundredths or 60 hundredths?”", tools=[DG(60)]),
        N("In this problem we compare a fraction and a percent.", "3 fifths × 20 = 60 hundredths = 60%. 60% &gt; 35%.", ["Change 3 fifths to 60%.", "Compare 60% and 35%.", "Write &gt;."],
          "Frame: “3 fifths is greater than 35%.”", "Use a 5-part bar: each part 20%.", "Writing &lt;. Response: “Change the fraction first.”",
          tools=[{"k": "fractionbar", "den": 5, "shaded": 3}]),
        N("In this problem we find the greatest.", "0.3 = 30, 7 twentieths = 35, 33% = 33, 0.29 = 29 hundredths. 35 is the greatest.",
          ["Change each to hundredths.", "Find the greatest: 35.", "Circle b."], "Read each choice aloud.", "Write the hundredths under each choice.",
          "Picking 33%. Response: “7 twentieths × 5 = ?”", tools=[DG(35)]),
    ],
    "youdo": [
        N("In this problem we compare.", "★ 0.7 = 70 hundredths = 70%. 70% &gt; 65%.", ["Change 0.7 to 70%.", "Compare.", "Write &gt;."],
          "Frame: “0.7 is greater than 65%.”", "Shade 0.7 on a hundred square.", "Writing &lt; (7 &lt; 65). Response: “0.7 is 70 hundredths.”",
          tell="“Make them the same form first.”", tools=[DG(70)]),
        N("In this problem we compare.", "★ 1 half = 50 hundredths = 50%: they are equal.", ["Change 1 half to 50%.", "Write =."], "Frame: “1 half is equal to 50%.”",
          "Shade half a hundred square.", "Writing &lt;. Response: “Half of 100 is 50.”", tell="“Equal means the same amount.”", tools=[DG(50)]),
        N("In this problem we use 1 half.", "★ Less than 50 hundredths: 0.45 (45), 2 fifths (40), 9% (9). 51% and 0.6 are more.",
          ["Change each to hundredths.", "Is it less than 50?", "Circle all that are."], "Read each card aloud.", "Mark 0.5 on a number line.",
          "Circling only 1. Response: “Check every card.”", tell="“There can be more than 1 answer.”", tools=[NL]),
        N("In this problem we order ascending.", "★★ 18% = 18, 3 fifths = 60, 0.7 = 70 hundredths: 18%, 3 fifths, 0.7.", ["Write each as hundredths.", "Smallest first."],
          "Frame: “In ascending order: ___, ___, ___.”", "Place them on a number line.", "Starting with 0.7. Response: “Ascending: smallest first.”",
          tell="“Ascending: smallest first.”", tools=[NL]),
        N("In this problem we order descending.", "★★ 3 fourths = 75, 0.8 = 80, 72% = 72 hundredths: 0.8, 3 fourths, 72%.", ["Write each as hundredths.", "Greatest first."],
          "Frame: “In descending order: ___, ___, ___.”", "Place them on a number line.", "Smallest first. Response: “Descending: greatest first.”",
          tell="“Descending: greatest first.”", tools=[NL]),
        N("In this problem we check 3 sentences.", "★★ 0.4 = 40% &gt; 14%: true. 3 tenths = 0.3: true. 0.09 = 9%, less than 10%: false.",
          ["Change to the same form.", "Compare.", "Circle True or False."], "Teach True = right, False = not right.", "Use a place value chart.",
          "Calling line 3 true. Response: “0.09 is 9 hundredths: 9%.”", tell="“Same form first.”", tools=[{"k": "pvchart", "digits": "0.09", "cols": ["O", "t", "h"]}, DG(9)]),
        N("In this problem we explain why.", "★★★ 40 fiftieths × 2 = 80 hundredths = 80%. 80% &gt; 78%, so Aisha is not right.",
          ["Change 40 fiftieths to a %: × 2.", "Compare 80% and 78%.", "Write why."], "Frame: “Aisha is not right because 40 fiftieths = 80%.”",
          "Use a multiplication chart for × 2.", "Agreeing with Aisha. Response: “Is 40 fiftieths out of 100?”", tell="“Check what each number is out of.”",
          reveals="Compares after changing to 1 form. Skip if overloaded.", tools=[DG(80)]),
        N("In this problem we solve a 2-step problem.", "★★★ 1 fourth = 25%, 0.3 = 30%, 20%. Bea eats the most. Eaten: 75%, so 25% is left.",
          ["Change each to a %.", "Find the most.", "Add the 3.", "Take it from 100%."], "Frame: “___ eats the most. ___% is left.”",
          "Shade each part on a hundred square.", "Picking Ali (1 fourth). Response: “1 fourth is 25%. 0.3 is 30%.”",
          tell="“Step 1: same form. Step 2: compare. Step 3: what is left.”", reveals="Uses ordering in a problem. Skip if overloaded.", tools=[DG(75)]),
    ],
    "exit": [
        N("In this problem we compare.", "4 fifths = 80%: &lt; 85%.", ["Change 4 fifths: × 20 = 80%.", "Compare 80% and 85%."], "Read it aloud.", "Allow a 5-part bar.",
          "Writing &gt; (4 fifths looks big). Note it; reteach “same form first”.", reveals="Compares after changing.", tools=[{"k": "fractionbar", "den": 5, "shaded": 4}]),
        N("In this problem we order 4 amounts.", "13, 21, 70, 90 hundredths: 13 hundredths, 21%, 7 tenths, 0.9.", ["Change all to hundredths."], "Read it aloud.",
          "Allow a number line.", "Ordering by the digits. Note it for tomorrow.", reveals="Orders a mixed set."),
    ],
})
big_boxes(L)
finish(L)
unstack(L)


# ---------- 26 Nov: Visual / concrete support card on every problem + warm-up guides (QA qw6 part 4)
from lessons import _gd as _gd26
def _S(c, v, s, t, i=None):
    return dict(concrete=c, visual=v, say=s, tools=t, **({"ideas": i} if i else {}))
NLM = lambda marks: {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": marks}
def _HS(items, res, say="“Same form first: hundredths. Then compare.”"):
    """items: [(label, hundredths)]"""
    shade = "; ".join(f"{a}: {h}" for a, h in items)
    return _S(["Give a hundred square for each amount.", f"Shade the hundredths: {shade}.", f"Lay the squares side by side and compare: {res}."],
              ["Draw a 0 to 1 number line in tenths.", "Mark each amount as hundredths.", f"Read from left to right: {res}."],
              say, [DG(items[0][1]), NLM([round(h / 100, 2) for _, h in items])])
_SUP = {
    "prereq": [
        _S(["Take a strip of 5 parts on a hundred square: each part is 20 squares.", "Shade 3 parts: 60 squares = 60%."], ["Draw a bar of 5 parts. Write 20% in each.", "3 parts: 60%."],
           "“Each fifth is 20 hundredths.”", [{"k": "fractionbar", "den": 5, "shaded": 3}, DG(60)]),
        _HS([("0.45", 45), ("0.5", 50)], "0.45 < 0.5"),
        _S(["Fold a hundred square in half.", "Count the squares in half: 50 = 0.5 = 50%."], ["Shade half a hundred square. Write 50 hundredths, 0.5, 50%."], "“Half of 100 is 50.”", [DG(50)]),
    ],
    "ido": [
        _HS([("3 fourths", 75), ("95%", 95), ("0.97", 97)], "3 fourths, 95%, 0.97"),
        _HS([("0.45", 45), ("1 half", 50), ("51%", 51)], "0.45 is less than a half, 51% is more", "“1 half is 50 hundredths: the benchmark.”"),
    ],
    "wedo": [
        _HS([("1 tenth", 10), ("0.55", 55), ("3 fourths", 75), ("90%", 90)], "D, A, C, B"),
        _HS([("11%", 11), ("2 fifths", 40), ("0.6", 60)], "0.6 is the greatest", "“Compare hundredths, not digits.”"),
        _HS([("35%", 35), ("3 fifths", 60)], "3 fifths > 35%"),
        _HS([("0.29", 29), ("0.3", 30), ("33%", 33), ("7 twentieths", 35)], "7 twentieths is the greatest"),
    ],
    "youdo": [
        _HS([("65%", 65), ("0.7", 70)], "0.7 > 65%"),
        _HS([("1 half", 50), ("50%", 50)], "1 half = 50%", "“Equal: the same amount shaded.”"),
        _HS([("9%", 9), ("2 fifths", 40), ("0.45", 45), ("51%", 51), ("0.6", 60)], "9%, 2 fifths and 0.45 are less than 50", "“Is it less than 50 hundredths?”"),
        _HS([("18%", 18), ("3 fifths", 60), ("0.7", 70)], "18%, 3 fifths, 0.7"),
        _HS([("72%", 72), ("3 fourths", 75), ("0.8", 80)], "descending: 0.8, 3 fourths, 72%"),
        _HS([("0.09", 9), ("10%", 10), ("14%", 14), ("0.3", 30), ("0.4", 40)], "0.4 > 14%, 3 tenths = 0.3, 0.09 < 10%"),
        _S(["Take 50 cubes in 2 colors: 40 red (40 fiftieths).", "Double everything to make it out of 100: 80 red out of 100 = 80%.", "80% is more than 78%."],
           ["Bar of 50 parts with 40 shaded; double to 100 parts with 80 shaded.", "Compare 80 and 78."], "“Check what each number is out of.”", [DG(80), DG(78)]),
        _S(["Shade a hundred square in 3 colors: Ali 25, Bea 30, Cal 20.", "Count the white squares: 25 = 25% left."], ["Bar of 100: 25, 30, 20 and ? left.", "100 − 75 = 25."],
           "“Same form first, then compare, then what is left.”", [{"k": "decimalgrid", "shaded": 25, "shaded2": 50}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [25, 30, 20, "?"], "unit": "%", "answer": 25}]),
    ],
    "exit": [
        _HS([("4 fifths", 80), ("85%", 85)], "4 fifths < 85%"),
        _HS([("13 hundredths", 13), ("21%", 21), ("7 tenths", 70), ("0.9", 90)], "13 hundredths, 21%, 7 tenths, 0.9"),
    ],
}
for _k, _rows in _SUP.items():
    assert len(_rows) == len(L[_k]), (_k, len(_rows), len(L[_k]))
    for _p, _s in zip(L[_k], _rows):
        _p["guide"] = _p["guide"] + _gd26(support=_s)
L["warm4_guides"] = [
    _gd26(intro="In this box we multiply 12 by 5.", steps=["10 × 5 = 50.", "2 × 5 = 10.", "50 + 10 = 60."], point="12 fives is 10 fives and 2 fives.",
          ell="Frame: “12 times 5 is ___.”", tier2="Multiplication chart.", watch="Writing 17. Response: “5 groups of 12.”", tools=[{"k": "array", "rows": 5, "cols": 12, "split": 10}],
          support=_S(["Make 5 rows of 12 counters.", "Split after 10: 50 and 10."], ["Draw a 5 by 12 array split at 10."], "“10 fives and 2 fives.”", [{"k": "array", "rows": 5, "cols": 12, "split": 10}])),
    _gd26(intro="In this box we write 0.35 as a percent.", steps=["0.35 is 35 hundredths.", "Percent means out of 100.", "35%."], point="0.35 and 35% are both 35 out of 100.",
          ell="Frame: “0.35 is ___%.”", tier2="Hundred square: shade 35.", watch="Writing 3.5% or 0.35%. Response: “How many hundredths?”", tools=[DG(35)],
          support=_S(["Shade 35 squares of a hundred square.", "Read it: 35 hundredths = 0.35 = 35%."], ["Draw a hundred square. Shade 3 columns and 5 more squares."], "“35 out of 100.”", [DG(35)])),
    _gd26(intro="In this box we solve d ÷ 4 = 9.", steps=["d shared into 4 groups gives 9 in each.", "So d = 4 × 9.", "d = 36."], point="Multiplying undoes dividing: 4 groups of 9 make d.",
          ell="Frame: “d is ___.”", tier2="Counters: 4 groups of 9.", watch="Writing 13 (9 + 4). Response: “4 groups of 9.”",
          tools=[{"k": "barmodel", "mode": "share", "total": "?", "groups": 4, "each": 9, "answer": 36}],
          support=_S(["Make 4 groups of 9 counters.", "Put them together: 36."], ["Draw a bar of 4 parts with 9 in each. The whole is d."], "“4 groups of 9 make d.”",
                     [{"k": "equalgroups", "groups": 4, "each": 9, "total": 36}])),
    _gd26(intro="In this box we multiply 2,508 by 3.", steps=["8 × 3 = 24: write 4, exchange 2 tens.", "0 tens × 3 = 0, + 2 = 2. 5 hundreds × 3 = 15: write 5, exchange 1.", "2 thousands × 3 = 6, + 1 = 7: 7,524."],
          point="We multiply each place by 3 and exchange 10 of a place for 1 of the next.", ell="Frame: “2,508 times 3 is ___.”", tier2="Place value counters: 3 rows of 2,508.",
          watch="Writing 6,524 (lost the exchanged thousand). Response: “15 hundreds: exchange 10.”", tools=[{"k": "column", "op": "x", "a": 2508, "b": 3}],
          support=_S(["Make 2,508 with place value counters 3 times.", "Put each place together and exchange: 7,524."], ["Area model: 2,000, 500, 8 across, 3 down.", "6,000 + 1,500 + 24 = 7,524."],
                     "“Multiply each place, then add.”", [{"k": "pvchart", "digits": "2,508", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "x", "a": 2508, "b": 3}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):
    _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# numberline percentgrid decimalgrid fractionbar pvchart (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "array", "rows": 5, "cols": 12, "split": 10}, {"k": "multchart", "col": 12, "hit": [5, 12]}, {"k": "areamodel", "a": 12, "b": 5, "split": "place"}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 35}, {"k": "thousandgrid", "shaded": 350}, {"k": "percentgrid", "shaded": 35}],
        [{"k": "barmodel", "mode": "share", "total": "?", "groups": 4, "each": 9, "answer": 36}, {"k": "equalgroups", "groups": 4, "each": 9, "total": 36}, {"k": "barbuilder", "story": "Solve: d ÷ 4 = 9 d =", "target": {"mode": "share", "total": "?", "groups": 4, "each": 9, "answer": 36, "k": "barmodel"}}],
        [{"k": "column", "op": "x", "a": 2508, "b": 3}, {"k": "pvchart", "digits": "2,508", "cols": ["Th", "H", "T", "O"]}, {"k": "base10", "a": 2508, "op": "show"}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "3/5", "show": "?", "answer": "3/5"}]}, {"k": "percentgrid", "shaded": 60}, {"k": "decimalgrid", "grid": 100, "shaded": 60}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.45, 0.5]}, {"k": "percentgrid", "shaded": 45}, {"k": "decimalgrid", "grid": 100, "shaded": 45}],
        [{"k": "percentgrid", "shaded": 50}, {"k": "decimalgrid", "grid": 100, "shaded": 50}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}],
    ],
    "ido": [
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all"}, {"k": "percentgrid", "shaded": 75}, {"k": "decimalgrid", "grid": 100, "shaded": 75}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all"}, {"k": "percentgrid", "shaded": 45}, {"k": "decimalgrid", "grid": 100, "shaded": 45}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all"}, {"k": "percentgrid", "shaded": 10}, {"k": "decimalgrid", "grid": 100, "shaded": 10}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.11, 0.4, 0.6]}, {"k": "percentgrid", "shaded": 60}, {"k": "decimalgrid", "grid": 100, "shaded": 60}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.35, 0.6]}, {"k": "percentgrid", "shaded": 35}, {"k": "decimalgrid", "grid": 100, "shaded": 35}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.29, 0.3, 0.33, 0.35]}, {"k": "percentgrid", "shaded": 35}, {"k": "decimalgrid", "grid": 100, "shaded": 35}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.65, 0.7]}, {"k": "percentgrid", "shaded": 70}, {"k": "decimalgrid", "grid": 100, "shaded": 70}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.5, 0.5]}, {"k": "percentgrid", "shaded": 50}, {"k": "decimalgrid", "grid": 100, "shaded": 50}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all"}, {"k": "percentgrid", "shaded": 9}, {"k": "decimalgrid", "grid": 100, "shaded": 9}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all"}, {"k": "percentgrid", "shaded": 18}, {"k": "decimalgrid", "grid": 100, "shaded": 18}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all"}, {"k": "percentgrid", "shaded": 72}, {"k": "decimalgrid", "grid": 100, "shaded": 72}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.09, 0.1, 0.14, 0.3, 0.4]}, {"k": "percentgrid", "shaded": 9}, {"k": "decimalgrid", "grid": 100, "shaded": 9}],
        [{"k": "percentgrid", "shaded": 80}, {"k": "decimalgrid", "grid": 100, "shaded": 80}, {"k": "thousandgrid", "shaded": 800}],
        [{"k": "barbuilder", "story": "Ali eats 1 fourth of a cake. Bea eats 0.3 of it. Cal eats 20%. 1. Who eats the most? 2. What percent is left?", "target": {"mode": "partwhole", "whole": 100, "parts": [25, 30, 20, "?"], "unit": "%", "answer": 25, "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [25, 30, 20, "?"], "unit": "%", "answer": 25}, {"k": "percentgrid", "shaded": 75}],
    ],
    "exit": [
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.8, 0.85]}, {"k": "percentgrid", "shaded": 80}, {"k": "decimalgrid", "grid": 100, "shaded": 80}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.13, 0.21, 0.7, 0.9]}, {"k": "percentgrid", "shaded": 13}, {"k": "decimalgrid", "grid": 100, "shaded": 13}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 60, "rows": 12}, {"k": "array", "rows": 5, "cols": 12, "split": 10}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 35}, {"k": "thousandgrid", "shaded": 350}),
        ({"k": "sharemat", "total": 36, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": "?", "groups": 4, "each": 9, "answer": 36}),
        ({"k": "pvchart", "digits": "2,508", "cols": ["Th", "H", "T", "O"]}, {"k": "areamodel", "a": 2508, "b": 3, "split": "place"}),
    ],
    "prereq": [
        ({"k": "decimalgrid", "grid": 100, "shaded": 60}, {"k": "fractionbar", "den": 5, "shaded": 3}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 45}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.45, 0.5]}),
        ({"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}, {"k": "decimalgrid", "grid": 100, "shaded": 50}),
    ],
    "ido": [
        ({"k": "decimalgrid", "grid": 100, "shaded": 75}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.75, 0.95, 0.97]}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 45}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.45, 0.5, 0.51]}),
    ],
    "wedo": [
        ({"k": "decimalgrid", "grid": 100, "shaded": 10}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.1, 0.55, 0.75, 0.9]}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 11}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.11, 0.4, 0.6]}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 35}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.35, 0.6]}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 29}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.29, 0.3, 0.33, 0.35]}),
    ],
    "youdo": [
        ({"k": "decimalgrid", "grid": 100, "shaded": 65}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.65, 0.7]}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 50}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.5, 0.5]}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 9}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.09, 0.4, 0.45, 0.51, 0.6]}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 18}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.18, 0.6, 0.7]}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 72}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.72, 0.75, 0.8]}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 9}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.09, 0.1, 0.14, 0.3, 0.4]}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 80}, {"k": "decimalgrid", "grid": 100, "shaded": 78}),
        ({"k": "decimalgrid", "shaded": 25, "shaded2": 50}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [25, 30, 20, "?"], "unit": "%", "answer": 25}),
    ],
    "exit": [
        ({"k": "decimalgrid", "grid": 100, "shaded": 80}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.8, 0.85]}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 13}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.13, 0.21, 0.7, 0.9]}),
    ],
})

# Off-grade audit (Tim, 28 Nov: GCF/LCM and percent are Grade 6; "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Percentages are Grade 6 (6.RP.A.3); not in the K-5 CCSS."
