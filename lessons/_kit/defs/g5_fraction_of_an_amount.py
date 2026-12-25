"""G5 · Fraction of an amount (G5 W18).
Sources: WRM Year 6 Autumn Block 4 (Fractions B) Step 6 teaching slides, worksheet, TA pre-teach, answers, true or
false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_yb39.py): bar models split into
the denominator's equal parts, the whole above, the value of each part written in, the parts we need shaded. Route
(Guide D): divide by the denominator to find one part, then multiply by the numerator. Money is in riyals (QR).
Multi-step problems (fraction of the remainder) get grid paper (work=True)."""
from defs._yb39 import (BOX, SFB, big, fr, vis, fbar, choices, mc, tf_rows, done, guide, C, Wb, BAR_T, FB_T, MC_T, COL_T)

FD = lambda d: f'<span class="sfrac fbox"><span class="fn">{BOX}</span><span class="fd">{d}</span></span>'

from defs._g5_pics import timeline as _tl  # noqa: E402

L = dict(
    id="G5_Fraction_of_an_amount", warm_h=30, check_h=48,
    tools=["barmodel", "fractionbar", "multchart", "column"],
    grade="Grade 5",
    title="Fraction of an amount",
    ican="I can find a fraction of an amount: divide by the denominator, then multiply by the numerator.",
    ccss="5.NF.B.4",
    wrm="WRM Year 6 · Autumn Block 4 · Step 6",
    student_intro="In this lesson we will find fractions of amounts, like 5/6 of 30. We find one part, then the parts we need.",
    warm4=[      # picture fixes (G5): the time problem shows a labeled time line (the sheet drew a bare line)
        C("56 ÷ 8 =", "7", "Divide", "fluency"),
        Wb(f'Convert to grams.{big(f"3 kg = {BOX} g")}', "3,000", "3 kg = ___ g", "Measurement", "last month"),
        Wb(f'Write 11/4 as a mixed number.{big(f"11/4 = {BOX} {SFB}")}', "2 3/4", "Write 11/4 as a mixed number.", "Fractions", "last month"),
        Wb(f'How many minutes from 2:45 to 3:30?<div class="vis">{_tl("2:45", "3:30", ["3:00"])}</div>{big(f"{BOX} minutes")}', "45", "How many minutes from 2:45 to 3:30?", "Time", "last term"),
    ],
    prereq=[
        dict(q=f'2,100 ÷ 7 = ? Circle.{choices(["30", "300", "3,000"])}', a="300", slide="2,100 ÷ 7 = ? 30, 300 or 3,000?"),
        dict(q=f'1/3 of 12 = ? Circle.{choices(["3", "4", "36"])}', a="4", slide="1/3 of 12 = ? 3, 4 or 36?"),
        dict(q=f'In 5/6, which number is the denominator? Circle.{choices(["5", "6"])}', a="6", slide="In 5/6, which number is the denominator?"),
    ],
    intro=dict(
        vocab=[("denominator", "the number of equal parts in the whole"), ("numerator", "the number of parts we need"),
               ("equal parts", "parts that are the same size")],
        svg=fbar(6, 30, parts=["5"] * 6, shade=5, w=480),
        rule="Divide by the denominator to find one part. Multiply by the numerator.",
        stem="The whole is divided into ___ equal parts. Each part is worth ___. ___ parts are worth ___.",
    ),
    ido=[
        dict(prompt="Find 1/6 of 30.", svg=fbar(6, 30, parts=["5"] + [""] * 5, shade=1, w=480), work=fr(f"1/6 of 30 = {BOX}"), a="30 ÷ 6 = 5",
             notes="SAY: “The denominator is 6: 6 equal parts.” “30 ÷ 6 = 5. Each part is worth 5.” “1/6 of 30 is 5.”"),
        dict(prompt="Find 5/6 of 30.", svg=fbar(6, 30, parts=["5"] * 6, shade=5, w=480), work=fr(f"5/6 of 30 = {BOX}"), a="5 × 5 = 25",
             notes="SAY: “One part is 5. We need 5 parts.” “5 × 5 = 25.” ASK: “Why divide by 6 but multiply by 5?” (6 parts in the whole; we need 5 of them.)"),
        dict(prompt="Find 3/8 of QR 176.", svg=fbar(8, "QR 176", parts=["22"] * 8, shade=3, w=520), work=fr(f"QR {BOX}"), a="176 ÷ 8 = 22. 22 × 3 = 66. QR 66.",
             notes="SAY: “176 ÷ 8: 160 ÷ 8 = 20, 16 ÷ 8 = 2. 22.” “3 parts: 22 × 3 = 66.” Answer in riyals: QR 66."),
    ],
    wedo=[
        dict(prompt="Find 2/3 of 36.", svg=fbar(3, 36, parts=[None] * 3, w=440), work=fr(f"2/3 of 36 = {BOX}"), a="36 ÷ 3 = 12. 12 × 2 = 24.",
             notes="Partner A divides (36 ÷ 3 = 12) and writes 12 in each part. Partner B multiplies (2 × 12 = 24). Swap."),
        dict(prompt="Find 4/5 of 300.", svg=fbar(5, 300, parts=[None] * 5, w=480), work=fr(f"4/5 of 300 = {BOX}"), a="300 ÷ 5 = 60. 60 × 4 = 240.",
             notes="ASK: “300 ÷ 5?” (60.) “4 parts?” (240.) Check: the 1 part left is 60; 240 + 60 = 300."),
        dict(prompt="Find 7/10 of 490 g.", work=big("7/10 of 490 g ="), calc=True, a="490 ÷ 10 = 49. 49 × 7 = 343 g.",
             notes="SAY: “Divide by 10: 49.” “Multiply by 7: 49 × 7 = 343.” Use the column method for 49 × 7 on the grid."),
        dict(prompt="Dana has QR 120. She spends 1/2 of it. Then she spends 1/4 of what is left. How much does Dana have now?", work=True,
             a="1/2 of 120 = 60, so 60 is left. 1/4 of 60 = 15. 60 − 15 = QR 45.",
             notes="SAY: “Step 1: half of 120 is 60. 60 is left.” “Step 2: draw a NEW bar for 60. 1/4 of 60 = 15.” “60 − 15 = 45.” Do not use 120 in step 2."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 1/4 of 28.", svg=fbar(4, 28, parts=[None] * 4, w=440), work=fr(f"1/4 of 28 = {BOX}"), a="7"),
        dict(stars=1, prompt="Find 3/4 of 28.", svg=fbar(4, 28, parts=["7"] * 4, shade=3, w=440), work=fr(f"3/4 of 28 = {BOX}"), a="21"),
        dict(stars=1, prompt="Find the answer.", work=big("2/5 of 45 ="), calc=True, a="18 (45 ÷ 5 = 9, 9 × 2 = 18)"),
        dict(stars=2, prompt="Find the answer.", work=big("5/8 of 96 ="), calc=True, a="60 (96 ÷ 8 = 12, 12 × 5 = 60)"),
        dict(stars=2, prompt="3/7 of 63 = ? Circle.", work=mc(["27", "9", "21", "147"]), a="a) 27 (63 ÷ 7 = 9, 9 × 3 = 27)"),
        dict(stars=2, prompt="Find the missing numerator.", work=big(f"{FD(12)} of 960 = 560"), a="7 (960 ÷ 12 = 80, 560 ÷ 80 = 7)"),
        dict(stars=3, prompt="A school has 540 students. 4/9 of them are girls. 1/2 of the boys play football. How many boys play football?", work=True,
             a="540 ÷ 9 = 60, 4 × 60 = 240 girls. 540 − 240 = 300 boys. 1/2 of 300 = 150 boys."),
        dict(stars=3, prompt="True or false? Circle.", work=tf_rows("2/3 of 18 = 12", "3/4 of 20 = 16"), a="True. False (3/4 of 20 = 15)."),
    ],
    exit=[
        dict(wide=True, prompt="Find the answer.", work=big("3/5 of 200 ="), calc=True, a="120 (200 ÷ 5 = 40, 40 × 3 = 120)"),
        dict(wide=True, prompt="Find 5/6 of 240 m. Use the bar.", svg=fbar(6, "240 m", parts=[None] * 6, w=480), work=fr(f"{BOX} m"), a="200 m (240 ÷ 6 = 40, 40 × 5)"),
    ],
)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 4 · Step 6 · Fraction of an amount"
L["guide_url"] = "https://drive.google.com/file/d/1bNquxP_zyPj2eFRvGaM5VGFuXSPFHy4M/view"
L["guide"] = guide(
    one="To find a fraction of an amount, divide by the denominator to find one part, then multiply by the numerator: “The whole is divided into ___ equal parts. Each part is worth ___.”",
    dnm="Divide by the DENOMINATOR (the parts in the whole), multiply by the NUMERATOR (the parts we need). In 2-step problems, the second fraction is of what is LEFT.",
    model="A bar model split into the denominator's equal parts, the whole above, each part labeled, the parts we need shaded.",
    avoid="A rule with no bar. Dividing by the numerator. Stopping at one part. Using the original whole in step 2.",
    rotate="division facts (fluency), measurement (last month), mixed numbers (last month), time (last term)",
    checks=["2,100 ÷ 7 = 300.", "1/3 of 12 = 4.", "The denominator of 5/6 is 6."],
    gate="if dividing by the denominator is shaky, students cannot find one part: secure the division facts first (instructional assistant pre-teach: 1/3 of 12, 1/5 of 10 with an array).",
    vocab=[("denominator", "the parts in the whole"), ("numerator", "the parts we need"), ("equal parts", "parts the same size")],
    words=["“How many equal parts is the whole divided into?”", "“What is one part worth? How do we find it?”",
           "“Now how many of those parts do we need?”", "“Divide by the denominator, multiply by the numerator.”"],
    routine="Read it, draw the bar, divide for one part, multiply for the parts we need, check.",
    route=["1/6 of 30 = 5.", "5/6 of 30: 5 × 5 = 25.", "3/8 of QR 176: 22 × 3 = QR 66."],
    ido_watch=["<b>Divides by the numerator</b> (30 ÷ 5 for 5/6): “Which number is the parts in the whole?”", "<b>Stops at one part:</b> “How many parts do we need?”"],
    talk="Partner A divides and labels the parts, partner B shades and multiplies. Swap.",
    wedo_watch=["<b>Uses 120 in Dana's step 2:</b> “A fraction of what is LEFT: draw a new bar of 60.”", "<b>Division slips:</b> keep the concept moving with a multiplication chart."],
    stuck="Shade one part and count up in that part (5, 10, 15, 20, 25) before writing × 5.",
    indep="Check every student's first ★ problem within 2 minutes. Bar strips, a multiplication chart and grid paper on the tables.",
    skip="Protect: divide by the denominator, multiply by the numerator (★ and ★★). Leave the missing numerator and the ★★★ school problem until the 2 steps are secure.",
    exits=["3/5 of 200 = 120. Shows: divides, then multiplies.", "5/6 of 240 m = 200 m. Shows: uses the bar with a measure."],
    show="Show 5/6 of 30 on a bar. “Why do we divide by 6 but multiply by 5?”",
    stems="“The whole is divided into ___ equal parts.” “Each part is worth ___.” “To find 1/6, I divide by 6.” “If 1/6 is 5, then 5/6 is 25.”",
    support="Bar strips, a multiplication chart, grid paper, play riyal notes.",
)

for p, g in zip(L["prereq"], [
    dict(intro="In this problem we divide a big number.", point="21 hundreds ÷ 7 = 3 hundreds = 300.", ell="Frame: “21 ÷ 7 = 3, so 2,100 ÷ 7 = ___.”",
         tier2="Place value counters: 21 hundreds.", watch="Circling 30. Response: “21 HUNDREDS ÷ 7.”", stuck="Gate: secure division facts first.", tools=[COL_T("÷", "2100", "7")]),
    dict(intro="In this problem we find a unit fraction of 12.", point="12 ÷ 3 = 4 in one part.", ell="Frame: “One part is ___.”",
         tier2="12 counters in 3 groups.", watch="Circling 36. Response: “A third is smaller than the whole.”", tools=[BAR_T(12, 3, 4)]),
    dict(intro="In this problem we find the denominator.", point="The denominator is the bottom number: 6 equal parts.", ell="Point: numerator top, denominator bottom.",
         tier2="Fraction bar of 6 parts.", watch="Circling 5. Response: “The bottom number.”", tools=[FB_T(6, 5)]),
]): p["g"] = g
for p, g in zip(L["ido"], [
    dict(intro="In this problem we find 1/6 of 30.", point="6 equal parts, so 30 ÷ 6 = 5 in each part.",
         steps=["Draw 6 equal parts.", "30 ÷ 6 = 5.", "1/6 of 30 = 5."],
         say="“How many equal parts?”", student="“The whole is divided into 6 equal parts. Each part is worth 5.”",
         ell="Point to the 6, then the parts.", tier2="30 counters into 6 parts.", watch="Writing 180 (× 6). Response: “A sixth is smaller than the whole.”", tools=[BAR_T(30, 6, 5), FB_T(6, 1)]),
    dict(intro="In this problem we find 5/6 of 30.", point="One part is 5 and we need 5 parts: 5 × 5 = 25. The bar shows 5 shaded parts of 5.",
         steps=["One part: 30 ÷ 6 = 5.", "Shade 5 parts.", "5 × 5 = 25."],
         say="“Now how many parts do we need?”", student="“If 1/6 is 5, then 5/6 is 25.”",
         ell="Frame: “5 parts are worth ___.”", tier2="Count up in 5s: 5, 10, 15, 20, 25.", watch="Writing 6 (30 ÷ 5). Response: “Divide by the parts in the whole: 6.”", tools=[BAR_T(30, 6, 5), FB_T(6, 5)]),
    dict(intro="In this problem we find 3/8 of QR 176.", point="Same 2 steps with money: 176 ÷ 8 = 22, 22 × 3 = 66.",
         steps=["176 ÷ 8 = 22 (160 ÷ 8 and 16 ÷ 8).", "Shade 3 parts.", "22 × 3 = 66: QR 66."],
         say="“Break apart 176 to divide.”", student="“Each part is worth 22. 3 parts are worth 66.”",
         ell="Pre-teach QR = riyals.", tier2="Column method for 176 ÷ 8.", watch="Writing QR 22. Response: “That is one part. We need 3.”", tools=[BAR_T(176, 8, 22), COL_T("÷", "176", "8")]),
]): p["g"] = g
for p, g in zip(L["wedo"], [
    dict(intro="In this problem we find 2/3 of 36.", point="36 ÷ 3 = 12; 2 parts are 24.",
         steps=["36 ÷ 3 = 12.", "Write 12 in each part.", "2 × 12 = 24."],
         ell="Partners say the stem.", tier2="Multiplication chart.", watch="Writing 18 (36 ÷ 2). Response: “Divide by the denominator: 3.”", tools=[BAR_T(36, 3, 12)]),
    dict(intro="In this problem we find 4/5 of 300.", point="300 ÷ 5 = 60; 4 parts are 240.",
         steps=["300 ÷ 5 = 60.", "4 × 60 = 240.", "Check: 240 + 60 = 300."],
         ell="Frame: “Each part is worth ___.”", tier2="Think 30 ÷ 5 = 6.", watch="Writing 75 (÷ 4). Response: “How many parts in the whole?”", tools=[BAR_T(300, 5, 60)]),
    dict(intro="In this problem we find 7/10 of 490 g on the grid.", point="490 ÷ 10 = 49; 49 × 7 = 343 g.",
         steps=["490 ÷ 10 = 49.", "49 × 7 = 343.", "343 g."],
         ell="Say “grams”.", tier2="Column method for 49 × 7.", watch="Writing 70 (490 ÷ 7). Response: “Divide by 10, the denominator.”", tools=[COL_T("×", "49", "7")]),
    dict(intro="In this problem Dana spends money in 2 steps.", point="The second fraction is of what is LEFT: 1/4 of 60, not of 120.",
         steps=["1/2 of 120 = 60. 60 is left.", "New bar: 1/4 of 60 = 15.", "60 − 15 = QR 45."],
         ell="Teach “what is left”.", tier2="Cover step 2 until step 1 is done.", watch="Using 120 in step 2 (QR 30). Response: “1/4 of what is left.”", tools=[BAR_T(120, 2, 60), BAR_T(60, 4, 15)]),
]): p["g"] = g
for p, g in zip(L["youdo"], [
    dict(intro="In this problem we find 1/4 of 28.", point="28 ÷ 4 = 7.",
         steps=["1. 4 equal parts.", "2. 28 ÷ 4 = 7.", "3. Write 7."], tell="“Write the value in each part.”",
         ell="Frame: “Each part is worth ___.”", tier2="28 counters.", watch="Writing 112. Response: “A quarter is smaller than 28.”", tools=[BAR_T(28, 4, 7)]),
    dict(intro="In this problem we find 3/4 of 28.", point="One part is 7; 3 parts are 21.",
         steps=["1. One part: 7.", "2. 3 shaded parts.", "3. 3 × 7 = 21."], tell="“Look at the shaded parts.”",
         ell="Frame: “3 parts are worth ___.”", tier2="Count up in 7s.", watch="Writing 7. Response: “We need 3 parts.”", tools=[BAR_T(28, 4, 7)]),
    dict(intro="In this problem we find 2/5 of 45 on the grid.", point="45 ÷ 5 = 9; 9 × 2 = 18.",
         steps=["1. 45 ÷ 5 = 9.", "2. 9 × 2 = 18."], tell="“Draw a bar if it helps.”",
         ell="Say the 2 steps aloud.", tier2="Draw a 5-part bar.", watch="Writing 22.5 (÷ 2). Response: “Divide by 5.”", tools=[BAR_T(45, 5, 9)]),
    dict(intro="In this problem we find 5/8 of 96 on the grid.", point="96 ÷ 8 = 12; 12 × 5 = 60.",
         steps=["1. 96 ÷ 8 = 12.", "2. 12 × 5 = 60."], tell="“Break apart 96 to divide: 80 and 16.”",
         ell="Say the 2 steps aloud.", tier2="Multiplication chart, column 8.", watch="Writing 12. Response: “That is 1 part. We need 5.”", tools=[BAR_T(96, 8, 12)]),
    dict(intro="In this problem we choose the answer.", point="63 ÷ 7 = 9, 9 × 3 = 27. 9 is one part; 21 divides by 3; 147 multiplies first.",
         steps=["1. 63 ÷ 7 = 9.", "2. 9 × 3 = 27.", "3. Circle a)."], tell="“Is your answer less than 63?”",
         ell="Read the choices aloud.", tier2="Draw a 7-part bar.", watch="Circling 21. Response: “Divide by the denominator: 7.”", tools=[BAR_T(63, 7, 9)]),
    dict(intro="In this problem we find a missing numerator.", point="Work backward: one part = 960 ÷ 12 = 80; 560 ÷ 80 = 7 parts.",
         steps=["1. One part: 960 ÷ 12 = 80.", "2. How many 80s make 560?", "3. 560 ÷ 80 = 7."], tell="“Find one part first.”",
         ell="Frame: “560 is ___ parts of 80.”", tier2="Count in 80s.", watch="Writing 560/960. Response: “The denominator is 12.”", tools=[BAR_T(960, 12, 80)]),
    dict(intro="In this problem we find how many boys play football.", point="3 steps: girls (4/9 of 540 = 240), boys (300), half of the boys (150).",
         steps=["1. 540 ÷ 9 = 60. 4 × 60 = 240 girls.", "2. 540 − 240 = 300 boys.", "3. 1/2 of 300 = 150."], tell="“Find the boys first. Then half of the boys.”",
         ell="Pre-teach “girls”, “boys”, “play football”.", tier2="Draw a 9-part bar, then a new bar for the boys.", watch="Half of 240 or of 540. Response: “Half of the BOYS.”",
         reveals="Carries a remainder into the next step.", tools=[BAR_T(540, 9, 60), BAR_T(300, 2, 150)]),
    dict(intro="In this problem we decide true or false.", point="2/3 of 18 = 12: true. 3/4 of 20 = 15, not 16: false.",
         steps=["1. 18 ÷ 3 = 6, 6 × 2 = 12. True.", "2. 20 ÷ 4 = 5, 5 × 3 = 15.", "3. False."], tell="“Work out the left side first.”",
         ell="Frame: “It is false because ___.”", tier2="Bars.", watch="True for 16. Response: “Check: 20 ÷ 4.”", reveals="Checks a statement.", tools=[BAR_T(20, 4, 5)]),
]): p["g"] = g
for p, g in zip(L["exit"], [
    dict(intro="In this problem we find 3/5 of 200.", point="40 × 3 = 120.", ell="Read the task aloud once.",
         tier2="Grid paper only.", watch="40 or 66. Note it.", reveals="Divides, then multiplies.", tools=[BAR_T(200, 5, 40)]),
    dict(intro="In this problem we find 5/6 of 240 m.", point="240 ÷ 6 = 40; 40 × 5 = 200 m.", ell="Read the task aloud once.",
         tier2="No prompting.", watch="48 (÷ 5) or 40. Note it.", reveals="Uses the bar with a measure.", tools=[BAR_T(240, 6, 40)]),
]): p["g"] = g

done(L, ["division facts", "measurement", "mixed numbers", "time"],
     "Read the boxes aloud. Have a multiplication chart, a conversion table, fraction strips and a clock.",
     dict(intro="In this lesson we will find fractions of amounts, like 5/6 of 30. We find one part, then the parts we need.",
          point="The denominator tells how many equal parts make the whole, so dividing by it gives one part. The numerator tells how many parts we need, so we multiply.",
          ell="Pre-teach 3 words with the bar: denominator (count all the parts), numerator (count the shaded parts), equal parts.",
          student="“The whole is divided into ___ equal parts. Each part is worth ___.” Choral, partner, alone.",
          tier2="Draw the bar for every problem. Give a multiplication chart so division facts do not block the method.",
          watch="Students who divide by the numerator. Response: “Which number is the parts in the whole? Divide by that.”"))


# ---------- qw7 (27 Nov): every problem's tools pre-loaded + a visual / concrete support card; warm-up guides ----------
import json as _json, html as _html, re as _re


def _sup(L, S):
    """S: {part: [(tools, concrete, visual, say), ...]} one per problem. tools None keeps the problem's own pre-loaded
    tools row. Tools row first, support card last (def-only)."""
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (tools, conc, vis, say) in zip(L[sec], lst):
            g0 = p.get("guide", "")
            m = _re.match(r'^<div class="gtools" data-tools="([^"]*)"></div>', str(g0))
            if tools is None:
                tools = _json.loads(_html.unescape(m.group(1)))
            g = str(g0)[m.end():] if m else str(g0)
            g = (f'<div class="gtools" data-tools="{_html.escape(_json.dumps(tools))}"></div>' + g
                 + _gd(support=dict(concrete=conc, visual=vis, say=say, tools=tools)))
            ng = type(g0)(g) if isinstance(g0, str) else g
            if hasattr(g0, "kw"): ng.kw = dict(g0.kw, tools=tools, support=dict(concrete=conc, visual=vis, say=say, tools=tools))
            p["guide"] = ng


_W = lambda intro, steps, point, ell, tier2, watch, tools, sup: _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch,
                                                                     tools=tools, support=dict(zip(("concrete", "visual", "say"), sup), tools=tools))
from lessons import _gd
_sup(L, {
    "prereq": [
        (None, ["Show 21 hundreds with place value counters.", "Share them into 7 groups: 3 hundreds each."], ["Write 21 ÷ 7 = 3.", "Hundreds stay hundreds: 300."], "“21 hundreds shared into 7 is 3 hundreds.”"),
        (None, ["Share 12 counters into 3 equal groups.", "Count one group: 4."], ["Draw a bar of 12 in 3 equal parts.", "Write 4 in each part."], "“One third is one of 3 equal parts.”"),
        (None, ["Cut a strip into 6 equal parts.", "Shade 5. The 6 parts are the denominator."], ["Draw a bar in 6 parts. Shade 5.", "Label: 6 parts in the whole, 5 we need."], "“The denominator counts the equal parts in the whole.”"),
    ],
    "ido": [
        (None, ["Share 30 counters into 6 equal groups.", "Count one group: 5."], ["Bar of 30 in 6 equal parts.", "Write 5 in one part."], "“Dividing by 6 gives one sixth.”"),
        (None, ["Share 30 counters into 6 groups of 5.", "Push 5 groups together.", "Count: 25."], ["Bar of 30 in 6 parts of 5.", "Shade 5 parts: 5, 10, 15, 20, 25."], "“One part is 5. We need 5 parts.”"),
        (None, ["Share QR 176 in play notes into 8 piles (exchange notes as needed): QR 22 each.", "Take 3 piles: QR 66."], ["Bar of 176 in 8 parts of 22.", "Shade 3 parts: 22 + 22 + 22."], "“Find one eighth first, then take 3 of them.”"),
    ],
    "wedo": [
        (None, ["Share 36 counters into 3 groups: 12 each.", "Take 2 groups: 24."], ["Bar of 36 in 3 parts.", "Write 12 in each. Shade 2."], "“Divide by the denominator, then take the numerator's parts.”"),
        (None, ["Show 300 with 3 hundred flats.", "Exchange for 30 tens. Share into 5 groups: 6 tens = 60.", "Take 4 groups: 240."], ["Bar of 300 in 5 parts of 60.", "Shade 4: 240. Check: 1 part left is 60."], "“One fifth of 300 is 60. Four fifths is 4 lots of 60.”"),
        (None, ["Show 490 g as 49 tens.", "Share into 10 groups: 49 each.", "Take 7 groups: 49 × 7."], ["Bar of 490 in 10 parts of 49.", "Shade 7. Work out 49 × 7 = 343."], "“One tenth is 49 g. Seven tenths is 7 lots of 49.”"),
        (None, ["Use QR 120 in play notes.", "Spend half: QR 60 is left.", "Share the 60 into 4 piles: spend 1 pile (15). QR 45 is left."], ["Draw a bar of 120 cut in 2.", "Draw a NEW bar of 60 cut in 4. Cross out 1 part."], "“The second fraction is of what is left, so we draw a new bar.”"),
    ],
    "youdo": [
        (None, ["Share 28 counters into 4 groups.", "Count one group: 7."], ["Bar of 28 in 4 parts.", "Write 7 in each."], "“One quarter is one of 4 equal parts.”"),
        (None, ["Make 4 groups of 7 counters.", "Push 3 groups together: 21."], ["Shade 3 parts of the bar: 7 + 7 + 7."], "“One part is 7. We need 3 parts.”"),
        (None, ["Share 45 counters into 5 groups: 9 each.", "Take 2 groups: 18."], ["Bar of 45 in 5 parts of 9.", "Shade 2 parts."], "“Divide by 5, then multiply by 2.”"),
        (None, ["Show 96 as 9 tens and 6 ones. Share into 8 groups: exchange to get 12 each.", "Take 5 groups: 60."], ["Bar of 96 in 8 parts of 12.", "Shade 5 parts: 60."], "“One eighth of 96 is 12.”"),
        (None, ["Share 63 counters into 7 groups: 9 each.", "Take 3 groups: 27."], ["Bar of 63 in 7 parts of 9.", "Shade 3 parts."], "“Find one seventh, then 3 of them.”"),
        (None, ["Make a bar of 960 in 12 parts: 80 each.", "Count parts of 80 until you reach 560: 7."], ["Bar of 960 in 12 parts of 80.", "Shade parts: 80, 160 ... 560. Count them."], "“One part is 80. How many 80s make 560?”"),
        (None, ["Use a bar of 540 in 9 parts of 60.", "Shade 4 parts: 240 girls. The other 5 parts: 300 boys.", "Cut the boys' bar in half: 150."], ["Bar of 540 in 9 parts.", "A NEW bar of 300 boys cut in 2."], "“Half of the boys, not half of all the students.”"),
        (None, ["Share 18 counters into 3: 6 each. 2 groups: 12. True.", "Share 20 counters into 4: 5 each. 3 groups: 15, not 16."], ["Bar of 20 in 4 parts of 5.", "Shade 3: 15."], "“Work it out, then compare with the number given.”"),
    ],
    "exit": [
        (None, ["Show 200 as 20 tens. Share into 5 groups: 4 tens each (40).", "Take 3 groups: 120."], ["Bar of 200 in 5 parts of 40.", "Shade 3 parts."], "“One fifth is 40. Three fifths is 120.”"),
        (None, ["Share 240 m (24 tens) into 6 groups: 40 each.", "Take 5 groups: 200 m."], ["Bar of 240 m in 6 parts of 40.", "Shade 5 parts."], "“One sixth is 40 m. Five sixths is 200 m.”"),
    ],
})

L["warm4_guides"] = [
    _W("In this box we divide 56 by 8.", ["Think: 8 times what is 56?", "8 × 7 = 56.", "Write 7."],
       "Division undoes multiplication: 56 shared into 8 equal groups is 7 in each.", "Frame: “56 divided by 8 is ___.”", "Multiplication chart: column 8, find 56.",
       "Writing 6 or 8. Response: “Count in 8s to 56. How many 8s?”", [{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "barmodel", "mode": "share", "total": 56, "groups": 8, "each": "?", "answer": 7}],
       (["Share 56 counters into 8 equal groups.", "Count one group: 7."], ["Draw a bar of 56 in 8 equal parts.", "Count in 8s: 7 jumps."], "“How many 8s make 56?”")),
    _W("In this box we change 3 kg to grams.", ["1 kg = 1,000 g.", "3 kg = 3 × 1,000.", "Write 3,000."],
       "A kilogram is 1,000 grams, so 3 kilograms is 3 groups of 1,000 grams.", "Frame: “3 kilograms is ___ grams.”", "Conversion table kg to g.",
       "Writing 300 or 30. Response: “1 kg is 1,000 g. How many thousands?”",
       [{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 1000, "total": "?", "answer": 3000, "unit": "g"}],
       (["Hold three 1 kg bags.", "Count in thousands: 1,000, 2,000, 3,000 g."], ["Bar of 3 equal parts, each 1,000 g."], "“Each kilogram is 1,000 grams.”")),
    _W("In this box we write 11 quarters as a mixed number.", ["4 quarters make 1 whole.", "8 quarters make 2 wholes. 3 quarters are left.", "Write 2 and 3 quarters."],
       "Every 4 quarters make 1 whole, so we group the quarters into wholes.", "Frame: “11 quarters is ___ wholes and ___ quarters.”", "Fraction strips in quarters.",
       "Writing 2 and 3 elevenths, or 11 and 4. Response: “How many quarters make a whole? Group them.”",
       [{"k": "mixedfrac", "num": 11, "den": 4}, {"k": "fractionbar", "den": 4, "shaded": 11, "bars": 3}],
       (["Take 11 quarter pieces.", "Make wholes of 4 pieces: 2 wholes.", "3 pieces are left: 2 and 3 quarters."], ["Draw 3 bars in quarters. Shade 11 parts.", "2 full bars and 3 parts."], "“4 quarters make a whole.”")),
    _W("In this box we find the time from 2:45 to 3:30.", ["Count on from 2:45 to 3:00: 15 minutes.", "Count on from 3:00 to 3:30: 30 minutes.", "Add: 45 minutes."],
       "We bridge to the hour because an hour has 60 minutes, not 100.", "Frame: “From 2:45 to 3:30 is ___ minutes.”", "A clock and a time number line.",
       "Writing 85 (3:30 − 2:45 as numbers). Response: “Stop at 3:00 first.”",
       [{"k": "clock", "time": "2:45", "to": "3:30"}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "jumps": [[0, 15, "to 3:00"], [15, 45, "to 3:30"]]}],
       (["Set a clock to 2:45.", "Move the minute hand to 3:00: 15 minutes.", "Move on to 3:30: 30 more. 45 in all."], ["Draw a time line 2:45, 3:00, 3:30.", "Label the jumps 15 and 30."], "“Jump to the hour first, then on.”")),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# fractionofset barmodel equalgroups column fractionbar (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "barmodel", "mode": "share", "total": 56, "groups": 8, "each": "?", "answer": 7}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}],
        [{"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 1000, "total": "?", "answer": 3000, "unit": "g"}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "g"}, "pairs": [[1, 1000], [2, 2000], [3, 3000]]}],
        [{"k": "mixedfrac", "num": 11, "den": 4}, {"k": "fractionbar", "den": 4, "shaded": 11, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 4, "labels": "ends", "marks": [{"at": "11/4", "show": "?", "answer": "11/4"}]}],
        [{"k": "clock", "time": "2:45", "to": "3:30"}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "jumps": [[0, 15, "to 3:00"], [15, 45, "to 3:30"]]}, {"k": "timeline", "start": "2:45", "end": "3:30", "ticks": 5}],
    ],
    "prereq": [
        [{"k": "column", "op": "÷", "a": "2100", "b": "7", "mode": "steps"}, {"k": "pvchart", "digits": "2100", "cols": ["Th", "H", "T", "O"]}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 7, "area": 2100, "answer": 300}],
        [{"k": "fractionofset", "total": 12, "num": 1, "den": 3, "answer": 4}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 3, "each": 4}, {"k": "equalgroups", "groups": 3, "each": 4, "total": 12}],
        [{"k": "fractionbar", "den": 6, "shaded": 5}, {"k": "fractionstrips", "dens": [1, 6], "shade": {"6": 5}}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends", "marks": [{"at": "5/6", "show": "?", "answer": "5/6"}]}],
    ],
    "ido": [
        [{"k": "fractionofset", "total": 30, "num": 1, "den": 6, "answer": 5}, {"k": "barmodel", "mode": "share", "total": 30, "groups": 6, "each": 5}, {"k": "equalgroups", "groups": 6, "each": 5, "total": 30}],
        [{"k": "fractionofset", "total": 30, "num": 5, "den": 6, "answer": 25}, {"k": "barmodel", "mode": "share", "total": 30, "groups": 6, "each": 5}, {"k": "equalgroups", "groups": 6, "each": 5, "total": 30}],
        [{"k": "fractionofset", "total": 176, "num": 3, "den": 8, "answer": 66}, {"k": "barmodel", "mode": "share", "total": 176, "groups": 8, "each": 22}, {"k": "column", "op": "÷", "a": "176", "b": "8", "mode": "steps"}],
    ],
    "wedo": [
        [{"k": "fractionofset", "total": 36, "num": 2, "den": 3, "answer": 24}, {"k": "barmodel", "mode": "share", "total": 36, "groups": 3, "each": 12}, {"k": "equalgroups", "groups": 3, "each": 12, "total": 36}],
        [{"k": "fractionofset", "total": 300, "num": 4, "den": 5, "answer": 240}, {"k": "barmodel", "mode": "share", "total": 300, "groups": 5, "each": 60}, {"k": "fractionbar", "den": 5, "shaded": 4, "bars": 1}],
        [{"k": "fractionofset", "total": 490, "num": 7, "den": 10, "answer": 343}, {"k": "column", "op": "×", "a": "49", "b": "7", "mode": "steps"}, {"k": "pvchart", "digits": "49", "cols": ["T", "O"]}],
        [{"k": "fractionofset", "total": 120, "num": 1, "den": 2}, {"k": "barmodel", "mode": "share", "total": 120, "groups": 2, "each": 60}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}],
    ],
    "youdo": [
        [{"k": "fractionofset", "total": 28, "num": 1, "den": 4, "answer": 7}, {"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": 7}, {"k": "equalgroups", "groups": 4, "each": 7, "total": 28}],
        [{"k": "fractionofset", "total": 28, "num": 3, "den": 4, "answer": 21}, {"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": 7}, {"k": "equalgroups", "groups": 4, "each": 7, "total": 28}],
        [{"k": "fractionofset", "total": 45, "num": 2, "den": 5, "answer": 18}, {"k": "barmodel", "mode": "share", "total": 45, "groups": 5, "each": 9}, {"k": "equalgroups", "groups": 5, "each": 9, "total": 45}],
        [{"k": "fractionofset", "total": 96, "num": 5, "den": 8, "answer": 60}, {"k": "barmodel", "mode": "share", "total": 96, "groups": 8, "each": 12}, {"k": "equalgroups", "groups": 8, "each": 12, "total": 96}],
        [{"k": "fractionofset", "total": 63, "num": 3, "den": 7, "answer": 27}, {"k": "barmodel", "mode": "share", "total": 63, "groups": 7, "each": 9}, {"k": "equalgroups", "groups": 7, "each": 9, "total": 63}],
        [{"k": "barmodel", "mode": "share", "total": 960, "groups": 12, "each": 80}, {"k": "barbuilder", "story": "Find the missing numerator.", "target": {"mode": "share", "total": 960, "groups": 12, "each": 80, "k": "barmodel"}}],
        [{"k": "fractionofset", "total": 540, "num": 4, "den": 9}, {"k": "barmodel", "mode": "share", "total": 540, "groups": 9, "each": 60}, {"k": "fractionbar", "den": 9, "shaded": 4, "bars": 1}],
        [{"k": "fractionofset", "total": 18, "num": 2, "den": 3, "answer": 12}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": 5}, {"k": "equalgroups", "groups": 4, "each": 5, "total": 20}],
    ],
    "exit": [
        [{"k": "fractionofset", "total": 200, "num": 3, "den": 5, "answer": 120}, {"k": "barmodel", "mode": "share", "total": 200, "groups": 5, "each": 40}, {"k": "fractionbar", "den": 5, "shaded": 3, "bars": 1}],
        [{"k": "fractionofset", "total": 240, "num": 5, "den": 6, "answer": 200}, {"k": "barmodel", "mode": "share", "total": 240, "groups": 6, "each": 40}, {"k": "fractionbar", "den": 6, "shaded": 5, "bars": 1}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "sharemat", "total": 56, "groups": 8, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 56, "groups": 8, "each": "?", "answer": 7}),
        ({"k": "barmodel", "mode": "equal", "groups": 3, "each": 1000, "total": "?", "answer": 3000, "unit": "g"}, {"k": "convert", "pair": "kg-g", "rows": [1, 2, 3]}),
        ({"k": "fractionbar", "den": 4, "shaded": 11, "bars": 3}, {"k": "mixedfrac", "num": 11, "den": 4}),
        ({"k": "clock", "time": "2:45", "to": "3:30"}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "jumps": [[0, 15, "to 3:00"], [15, 45, "to 3:30"]]}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": "2100", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": "2100", "b": "7", "mode": "steps"}),
        ({"k": "sharemat", "total": 12, "groups": 3, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 3, "each": 4}),
        ({"k": "fractionbar", "den": 6, "shaded": 5}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends", "marks": [{"at": "5/6", "show": "?", "answer": "5/6"}]}),
    ],
    "ido": [
        ({"k": "sharemat", "total": 30, "groups": 6, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 30, "groups": 6, "each": 5}),
        ({"k": "sharemat", "total": 30, "groups": 6, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 30, "groups": 6, "each": 5}),
        ({"k": "fractionofset", "total": 176, "num": 3, "den": 8, "answer": 66}, {"k": "barmodel", "mode": "share", "total": 176, "groups": 8, "each": 22}),
    ],
    "wedo": [
        ({"k": "sharemat", "total": 36, "groups": 3, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 36, "groups": 3, "each": 12}),
        ({"k": "fractionofset", "total": 300, "num": 4, "den": 5, "answer": 240}, {"k": "barmodel", "mode": "share", "total": 300, "groups": 5, "each": 60}),
        ({"k": "fractionofset", "total": 490, "num": 7, "den": 10, "answer": 343}, {"k": "column", "op": "×", "a": "49", "b": "7", "mode": "steps"}),
        ({"k": "fractionofset", "total": 120, "num": 1, "den": 2}, {"k": "barmodel", "mode": "share", "total": 120, "groups": 2, "each": 60}),
    ],
    "youdo": [
        ({"k": "sharemat", "total": 28, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": 7}),
        ({"k": "sharemat", "total": 28, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": 7}),
        ({"k": "sharemat", "total": 45, "groups": 5, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 45, "groups": 5, "each": 9}),
        ({"k": "equalgroups", "groups": 8, "each": 12, "total": 96}, {"k": "barmodel", "mode": "share", "total": 96, "groups": 8, "each": 12}),
        ({"k": "equalgroups", "groups": 7, "each": 9, "total": 63}, {"k": "barmodel", "mode": "share", "total": 63, "groups": 7, "each": 9}),
        ({"k": "barmodel", "mode": "share", "total": 960, "groups": 12, "each": 80}, {"k": "barbuilder", "story": "Find the missing numerator.", "target": {"mode": "share", "total": 960, "groups": 12, "each": 80, "k": "barmodel"}}),
        ({"k": "fractionbar", "den": 9, "shaded": 4, "bars": 1}, {"k": "barmodel", "mode": "share", "total": 540, "groups": 9, "each": 60}),
        ({"k": "sharemat", "total": 20, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": 5}),
    ],
    "exit": [
        ({"k": "fractionofset", "total": 200, "num": 3, "den": 5, "answer": 120}, {"k": "barmodel", "mode": "share", "total": 200, "groups": 5, "each": 40}),
        ({"k": "fractionofset", "total": 240, "num": 5, "den": 6, "answer": 200}, {"k": "barmodel", "mode": "share", "total": 240, "groups": 6, "each": 40}),
    ],
})
