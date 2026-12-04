"""G4 · Equivalent fractions, decimals and percentages.
Sources: WRM Y5 Spring Block 3 (Decimals and percentages) Step 15 teaching slides, worksheet, answers, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Pictures redrawn: hundred squares shaded down the columns, 100% bars split
into fifths and quarters with percentage labels, matching cards (fraction, decimal, percentage). CCSS test formats
added: 4-option multiple choice, circle all that apply, true or false, Explain why, a multi-step word problem with a
work grid. Year build yb44 (24 Nov)."""
import svg
from lessons import BOX
from defs._yb37 import (W, _gd, fr, frs, big, calc, Wm, vis, lines, yes_no, tf_rows, mc, choices, sf, pick, sfrac, _t,
                        warm_guide, big_boxes, finish, F, INK)
from defs._yb37_dec import hsq, SHADE

BOXF = lambda d: sf(BOX, d)          # a stacked fraction with an empty box over d


def pbar(d, shade=0, w=600, h=58, fs=24):
    """a 100% bar on top; under it the same whole split into d equal parts, each labeled with its percentage,
    the first `shade` parts shaded."""
    x0 = 4
    pw = (w - 8) / d
    b = (f'<rect data-cell="0" x="{x0}" y="4" width="{w - 8}" height="{h}" fill="#d6ecd0" stroke="{INK}" stroke-width="2.4"/>'
         + _t(w / 2, 4 + h / 2 + fs * 0.36, "100%", fs))
    for i in range(d):
        x = x0 + i * pw
        b += (f'<rect data-cell="0" x="{x:.1f}" y="{4 + h}" width="{pw:.1f}" height="{h}" fill="{SHADE if i < shade else "white"}" '
              f'stroke="{INK}" stroke-width="2.4"/>' + _t(x + pw / 2, 4 + h + h / 2 + fs * 0.36, f"{100 // d}%", fs))
    return svg._svg(w, 2 * h + 8, b)


def match_cards(cols, cw=120, ch=74, gap_x=90, gap_y=22, fs=28):
    """3 columns of cards to match with lines. cols: 3 lists; an item is a string or (n, d) for a stacked fraction."""
    b = ""
    for c, items in enumerate(cols):
        x = 4 + c * (cw + gap_x)
        for r, it in enumerate(items):
            y = 4 + r * (ch + gap_y)
            b += f'<rect data-cell="0" x="{x}" y="{y}" width="{cw}" height="{ch}" rx="10" fill="#fdf0c8" stroke="{INK}" stroke-width="2.2"/>'
            if isinstance(it, tuple):
                b += sfrac(x + cw / 2, y + ch / 2 - 2, it[0], it[1], fs * 0.9)
            else:
                b += _t(x + cw / 2, y + ch / 2 + fs * 0.36, it, fs)
            if c < 2:
                b += f'<circle cx="{x + cw + 8}" cy="{y + ch / 2}" r="5" fill="{INK}"/>'
            if c > 0:
                b += f'<circle cx="{x - 8}" cy="{y + ch / 2}" r="5" fill="{INK}"/>'
    n = max(len(c) for c in cols)
    return W(svg._svg(8 + 3 * cw + 2 * gap_x, 8 + n * (ch + gap_y) - gap_y, b))


DG = lambda n: {"k": "decimalgrid", "grid": 100, "shaded": n}
FB = lambda d, k: {"k": "fractionbar", "den": d, "shaded": k}

L = dict(
    id="G4_Equivalent_fractions_decimals_and_percentages", warm_h=30, check_h=46,
    tools=["decimalgrid", "fractionbar", "barmodel", "pvchart", "grid"],
    grade="Grade 4",
    title="Equivalent fractions, decimals and percentages",
    ican="I can write the same amount as a fraction, a decimal and a percentage.",
    ccss="4.NF.C.5, 4.NF.C.6, 6.RP.A.3",
    wrm="WRM Year 5 · Spring Block 3 · Step 15",
    student_intro="In this lesson we will write one amount 3 ways: as a fraction, a decimal and a percentage.",
    warm4=[
        calc("7 × 8 =", "56", "Multiply", "fluency"),
        Wm(f'A square has sides of 5 cm. Find the perimeter.{big("{B} cm")}', "20 cm", "A square has sides of 5 cm. Perimeter = ___ cm", "Measure", "earlier grade"),
        Wm(f'Write as a decimal.{big(sf(37, 100) + " = {B}")}', "0.37", "37 hundredths = ___ as a decimal", "Decimals", "last month"),
        calc("452 − 178 =", "274", "Subtract", "earlier grade"),
    ],
    prereq=[
        dict(q=big("30% = {B}"), a="0.3", slide="Write 30% as a decimal."),
        dict(q=f'Complete.{big(sf(1, 5) + " = " + BOXF(100))}', a="20/100", slide="1 fifth = ___ hundredths"),
        dict(q=f'What percentage is shaded?{vis(hsq(30, cell=15))}{big("{B}%")}', a="30%", slide="30 of 100 squares are shaded. What percentage?"),
    ],
    intro=dict(
        vocab=[("equivalent", "equal in value: the same amount"), ("percentage", "out of 100, written with %"),
               ("hundredth", "1 of 100 equal parts")],
        svg=hsq(25, cell=20),
        rule="25 of 100 squares are shaded. 1/4 = 25/100 = 0.25 = 25%. Make it out of 100 first. Then write the decimal and the percentage.",
        stem="___ = ___ out of 100 = ___ (decimal) = ___%.",
    ),
    ido=[
        dict(wide=True, prompt="Write the shaded part as a fraction, a decimal and a percentage.", svg=hsq(16, cell=20),
             work=fr("{F} = {B} = {B}%"), a="16/100 = 0.16 = 16%."),
        dict(wide=True, prompt="Write 3/5 as hundredths, a decimal and a percentage.", svg=pbar(5, 3, h=50),
             work=fr(sf(3, 5) + " = " + BOXF(100) + " = {B} = {B}%"), a="60/100 = 0.6 = 60%."),
    ],
    wedo=[
        dict(prompt="Write 3/4 as hundredths, a decimal and a percentage.", svg=pbar(4, 3, w=440, h=46),
             work=fr(sf(3, 4) + " = " + BOXF(100) + " = {B} = {B}%"), a="75/100 = 0.75 = 75%."),
        dict(prompt="Which is larger, 1/5 or 25%? Explain.", work=fr(sf(1, 5) + " = {B}%") + fr(pick(sf(1, 5), "25%")) + lines(1),
             a="1/5 = 20%. 25% is larger, because 25% is more than 20%."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the shaded part 3 ways.", svg=hsq(45, cell=17),
             work=fr("{F} = {B} = {B}%"), a="45/100 = 0.45 = 45%."),
        dict(stars=1, prompt="Complete.", work=frs(sf(1, 2) + " = {B}%", sf(7, 10) + " = {B}%", "9% = {F}"), a="50%. 70%. 9/100."),
        dict(stars=1, wide=True, prompt="Match the equal cards. Draw lines.",
             svg=match_cards([[(1, 4), (1, 2), (2, 5)], ["0.5", "0.4", "0.25"], ["40%", "25%", "50%"]]),
             work="", a="1/4 = 0.25 = 25%. 1/2 = 0.5 = 50%. 2/5 = 0.4 = 40%."),
        dict(stars=2, prompt="Which is equal to 4/5? Circle one.", work=mc(["0.45", "45%", "0.8", "48%"]), a="c) 0.8"),
        dict(stars=2, prompt="Which are equal to 3/4? Circle all that apply.", work=choices(["0.75", "34%", "75%", sf(75, 100)]),
             a="0.75, 75% and 75/100."),
        dict(stars=2, wide=True, prompt="Circle True or False for each one.",
             work=tf_rows(sf(1, 5) + " = 0.15", "0.3 = 30%", sf(2, 5) + " = 40%"), a="False (1/5 = 0.2). True. True."),
        dict(stars=3, work=True, multistep=True,
             prompt="There are 30 students in Class 4B. 2/5 of them walk to school. 50% come by bus. The rest come by car. What percentage come by car?",
             a="2/5 = 40%. 40% + 50% = 90%. 100% − 90% = 10%."),
        dict(stars=3, prompt="Tiny says 1/4 = 0.4 because the denominator is 4. Is Tiny right? Explain.",
             work=yes_no() + lines(2),
             a="No. 1/4 = 25/100 = 0.25. 0.4 is 4 tenths, which is 2/5."),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=fr(sf(1, 4) + " = {B} = {B}%") + fr(sf(9, 10) + " = {B} = {B}%"),
             a="0.25 = 25%. 0.9 = 90%."),
        dict(wide=True, prompt="Which is larger, 3/10 or 25%? Explain.", work=fr(pick(sf(3, 10), "25%")) + lines(1),
             a="3/10 = 30%. 3/10 is larger, because 30% is more than 25%."),
    ],
)

# ---------- Guide D (Y5 Spr B3 Step 15), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 3 · Step 15 · Equivalent fractions, decimals and percentages"
L["guide_url"] = "https://drive.google.com/file/d/1gc95MJVkJFskK4QeG1lTnzNGh87NU1dQ/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A fraction, a decimal and a percentage can name the same amount: “1/2 is 0.5 is 50%. 1/4 is 0.25 is 25%.”</p>
<div class="dnm"><b>Do not miss:</b> same value, 3 names. Route through hundredths: fraction → out of 100 → decimal and percentage. Fifths are × 20, quarters are × 25.</div>
<h4>Key model</h4><p>A hundred square shaded down the columns, and a 100% bar split into fifths (20% each) or quarters (25% each).</p>
<h4>Avoid</h4><p>Drilling “half = 50%” with no model. Reading 1/5 as 0.15 or 15%. Comparing a fraction with a percentage without changing one first.</p>""",
    "Warm-up": "",
    "Check": """<h4>Prerequisite check</h4><ul><li>30% = 0.3.</li><li>1/5 = 20/100.</li><li>30 of 100 squares shaded = 30%.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot make a fraction into hundredths, stay here: tenths on a 0 to 1 line, then 1/10 = 10/100 = 0.1 on a hundred square (instructional assistant pre-teach).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>equivalent</b> = equal in value: the same amount</li><li><b>percentage</b> = out of 100, written with %</li><li><b>hundredth</b> = 1 of 100 equal parts</li></ul>
<h4>Teacher words</h4><ul><li>“Equivalent means equal in value: the same amount, a different name.”</li><li>“How can we write this fraction out of 100?”</li><li>“The denominator is × 20, so the numerator is × 20 too.”</li></ul>
<h4>Routine</h4><p>Read it → shade it → make it out of 100 → write the decimal → write the percentage → say all 3.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>16 of 100 squares: 16/100 = 0.16 = 16%.</li><li>Fifths: each fifth is 20%, so 3/5 = 60/100 = 0.6 = 60%.</li></ol>
<h4>Watch for</h4><ul><li><b>3/5 = 35%:</b> “Make it out of 100 first. 5 × 20 = 100.”</li><li><b>0.16 written 1.6:</b> “16 hundredths: 2 places after the point.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says the fraction. B says the decimal and the percentage with the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>3/4 = 0.34:</b> “100 ÷ 4 = 25, so × 25: 75/100.”</li><li><b>1/5 is larger than 25% (5 vs 25):</b> “Change both to percentages first.”</li></ul>
<h4>If stuck</h4><p>Go back to the hundred square: shade the amount, count out of 100.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Hundred squares and 100% bars on every desk. The bus problem has grid paper.</p>
<h4>Skip if overloaded</h4><p>Protect: tenths, halves and quarters through hundredths. Leave the fifths true or false, the bus problem and Tiny (★★★) until the core set is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>1/4 = 0.25 = 25% and 9/10 = 0.9 = 90%: quarters and tenths through hundredths.</li><li>3/10 = 30%, larger than 25%: compares after changing to one form.</li></ul>
<h4>Show call</h4><p>Show a hundred square with 50 squares shaded. “Write this as a fraction, a decimal and a percentage.”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ = ___ out of 100 = ___ = ___%.” “They are equivalent because they are the same amount.”</p><h4>Support</h4><p>Hundred squares, 100% bars in fifths and quarters, fraction bars, a place value chart.</p>""",
}
L["guide"]["Warm-up"] = ("<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. "
                         "Rotate: multiply facts (fluency), perimeter (earlier grade), hundredths as decimals (last month), column subtraction (earlier grade).</p>")
L["warm_guide"] = warm_guide("Multiplication chart for box 1; a hundred square for boxes 2 and 3; grid paper for box 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: equivalent, percentage and hundredth.",
                       point="1 amount has 3 names. 25 of 100 squares is 25/100, 0.25 and 25%: they are equivalent because the shaded part is the same.",
                       ell="Point to the shaded squares: “25 hundredths, zero point two five, 25 percent.” Students echo. “Per cent” = “out of 100”.",
                       student="“1/4 = 25/100 = 0.25 = 25%.” Choral, partner, alone.",
                       tier2="Shade 1 quarter of a paper hundred square (25 squares). Label it 3 ways on sticky notes.",
                       watch="Thinking 1/4 and 25% are different amounts. Response: “Shade both. Is the same part shaded?”")

for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we write a percentage as a decimal.", point="30% is 30 out of 100 = 30 hundredths = 3 tenths = 0.3.",
        say="“Percent means out of 100.”", ell="Frame: “30% is 30 out of 100.”", tier2="Shade 30 squares on a hundred square.",
        watch="Writing 30.0 or 3.0. Response: “30 out of 100 is less than 1 whole.”", tools=[DG(30)]),
    _gd(intro="In this problem we make fifths into hundredths.", point="5 × 20 = 100, so 1 × 20 = 20: 1/5 = 20/100.",
        say="“What do we multiply 5 by to make 100?”", ell="Frame: “5 times 20 is 100.”", tier2="A 100% bar in fifths: each fifth is 20.",
        watch="Writing 5/100 or 15/100. Response: “Multiply the top and bottom by the same number.”", tools=[FB(5, 1)]),
    _gd(intro="In this problem we read a hundred square as a percentage.", point="30 of 100 squares = 30%.",
        say="“How many squares in all? How many shaded?”", ell="Frame: “30 out of 100 is 30%.”", tier2="Count the shaded columns in 10s.",
        watch="Writing 3%. Response: “Each column is 10 squares.”", stuck="Gate: if out of 100 is not secure, run the instructional assistant pre-teach first.", tools=[DG(30)]),
]): p["guide"] = g

for p, g in zip(L["ido"], [
    _gd(intro="In this problem we write the shaded part 3 ways.", point="16 of 100 squares: 16/100 = 0.16 = 16%. Same squares, 3 names.",
        steps="1. Count all squares: 100. 2. Count shaded: 16. 3. Write 16/100. 4. 16 hundredths = 0.16. 5. Out of 100 = 16%.",
        say="“The square is out of 100, so the percentage is the shaded number.”", student="“16/100 = 0.16 = 16%.”",
        ell="Point and say each name. Students echo.", tier2="Count the full column (10), then 6 more.",
        watch="Writing 1.6. Response: “Hundredths: 2 places after the point.”", tools=[DG(16)]),
    _gd(intro="In this problem we change fifths to hundredths.", point="The 100% bar shows each fifth is 20%. 3 fifths = 60/100 = 0.6 = 60%.",
        steps="1. 5 × 20 = 100. 2. So 3 × 20 = 60: 60/100. 3. 60 hundredths = 0.6. 4. 60%.",
        say="“The denominator is × 20, so the numerator is × 20 too.”", student="“3/5 = 60/100 = 0.6 = 60%.”",
        ell="Frame: “Each fifth is 20%.”", tier2="Count the shaded parts in 20s: 20, 40, 60.",
        watch="Writing 35%. Response: “Make it out of 100 first. Look at the bar.”", tools=[FB(5, 3)]),
]): p["guide"] = g

for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we change quarters to hundredths.", point="100 ÷ 4 = 25, so each quarter is 25%. 3 quarters = 75/100 = 0.75 = 75%.",
        steps="1. 4 × 25 = 100. 2. 3 × 25 = 75. 3. 0.75. 4. 75%.", say="“What do we multiply 4 by to make 100?”",
        ell="Frame: “Each quarter is 25%.”", tier2="Count the shaded parts in 25s: 25, 50, 75.",
        watch="Writing 0.34. Response: “Make it out of 100 first.”", tools=[FB(4, 3)]),
    _gd(intro="In this problem we compare a fraction and a percentage.", point="Change to one form first: 1/5 = 20%. 25% is more than 20%, so 25% is larger.",
        steps="1. Change 1/5 to a percentage: 20%. 2. Compare 20% and 25%. 3. Circle the larger. 4. Explain with both percentages.",
        say="“We can only compare when both are in the same form.”", student="“25% is larger because 25% is more than 20%.”",
        ell="Frame: “___ is larger because ___ is more than ___.”", tier2="Shade 1/5 and 25% on 2 hundred squares.",
        watch="Saying 1/5 is larger (5 vs 25). Response: “Change both to percentages first.”", tools=[DG(20)]),
]): p["guide"] = g

for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we write the shaded part 3 ways.", point="★ 45 of 100: 45/100 = 0.45 = 45%.",
        steps="1. Count shaded squares. 2. Write it out of 100. 3. Write the decimal. 4. Write the percentage.",
        tell="“Count the full columns in 10s first.”", ell="Frame: “45 out of 100 is 45%.”", tier2="Count 10, 20, 30, 40, then 5 more.",
        watch="Writing 4.5. Response: “45 hundredths: 0.45.”", tools=[DG(45)]),
    _gd(intro="In this problem we change between fractions and percentages.", point="★ 1/2 = 50/100 = 50%. 7/10 = 70/100 = 70%. 9% is 9 out of 100 = 9/100.",
        steps="1. Make it out of 100 (× 50 or × 10). 2. Write the top number with %. 3. For 9%: 9 out of 100.", tell="“Percent means out of 100.”",
        ell="Frame: “1/2 is 50 out of 100.”", tier2="Hundred square: shade half, shade 7 columns, shade 9 squares.",
        watch="Writing 7% for 7/10, or 9/10 for 9%. Response: “7 tenths is 70 hundredths. Percent is out of 100.”", tools=[DG(70)]),
    _gd(intro="In this problem we match equal amounts.", point="★ 1/4 = 0.25 = 25%; 1/2 = 0.5 = 50%; 2/5 = 0.4 = 40%.",
        steps="1. Take one fraction. 2. Make it out of 100. 3. Find its decimal. 4. Find its percentage. 5. Draw lines.",
        tell="“Each fraction has one decimal and one percentage. Use a ruler.”", ell="Read each card aloud.",
        tier2="Shade each fraction on a hundred square first.", watch="Matching 2/5 with 0.25 (digits). Response: “2/5 out of 100 is 40.”",
        tools=[FB(5, 2)]),
    _gd(intro="In this problem we choose the equal decimal.", point="★★ 4/5 = 80/100 = 0.8. The other options read the digits.",
        steps="1. 5 × 20 = 100. 2. 4 × 20 = 80. 3. 0.80 = 0.8. 4. Circle it.", tell="“Do not read the digits. Make it out of 100.”",
        ell="Read each option aloud.", tier2="100% bar in fifths: count 4 parts in 20s.",
        watch="Circling 0.45 or 45%. Response: “Is 4/5 less than half?”", tools=[FB(5, 4)]),
    _gd(intro="In this problem we circle every amount equal to 3/4.", point="★★ 3/4 = 75/100 = 0.75 = 75%. 34% reads the digits.",
        steps="1. 3/4 out of 100: 75. 2. Check each card. 3. Circle all that are 75 out of 100.", tell="“More than one card is right. Check every card.”",
        ell="Read each card aloud.", tier2="Shade 3/4 on a hundred square; compare each card.",
        watch="Circling 34%. Response: “3 out of 4 is not 34 out of 100.”", tools=[DG(75)]),
    _gd(intro="In this problem we check if each equation is true.", point="★★ 1/5 = 0.2, not 0.15. 0.3 = 30%. 2/5 = 40%.",
        steps="1. Read one line. 2. Make both sides out of 100. 3. Same: True. Not the same: False.", tell="“Change both sides to out of 100.”",
        ell="Teach True = right, False = not right.", tier2="100% bar in fifths for lines 1 and 3.",
        watch="Calling 1/5 = 0.15 true. Response: “1/5 is 20 out of 100.”", tools=[FB(5, 1)]),
    _gd(intro="In this problem we solve a 2-step percentage problem.", point="★★★ 2/5 = 40%. Walk and bus: 40% + 50% = 90%. The rest: 100% − 90% = 10%. 30 students is not needed.",
        steps="1. Change 2/5 to a percentage: 40%. 2. Add the walk and bus: 90%. 3. Take it from 100%: 10%.",
        tell="“The whole class is 100%. Find what is left.”", ell="Pre-teach “walk”, “bus”, “the rest”. Frame: “___% come by car.”",
        tier2="Draw a 100% bar on the grid in 10 parts; shade walk and bus.", watch="Answering 90% (stops at step 2). Response: “The question asks about the rest.”",
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": "100%", "parts": ["40%", "50%", "?"]}]),
    _gd(intro="In this problem we check Tiny's idea and explain.", point="★★★ 1/4 = 25/100 = 0.25. 0.4 is 4 tenths (2/5). The denominator is not the decimal digit.",
        steps="1. Make 1/4 out of 100: 25. 2. Write 0.25. 3. Compare with 0.4. 4. Write why Tiny is not right.",
        tell="“Make it out of 100 first. Then check Tiny.”", ell="Frame: “Tiny is not right because ___.”",
        tier2="Shade 1/4 and 0.4 on 2 hundred squares.", watch="Agreeing with Tiny. Response: “Shade 0.4. Is that 1 quarter?”",
        reveals="Uses the value, not the digits.", tools=[DG(25)]),
]): p["guide"] = g

for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write quarters and tenths 2 more ways.", point="1/4 = 25/100 = 0.25 = 25%. 9/10 = 90/100 = 0.9 = 90%.",
        reveals="Routes quarters and tenths through hundredths.", ell="Read it aloud.", tier2="Allow a 100% bar.",
        watch="Writing 0.14 for 1/4 or 9% for 9/10. Note it; reteach making it out of 100.", tools=[FB(4, 1), DG(90)]),
    _gd(intro="In this problem we compare a fraction and a percentage.", point="3/10 = 30%. 30% is more than 25%.",
        reveals="Compares after changing to one form.", ell="Read it aloud. Point to the 2 choices.", tier2="Allow a hundred square.",
        watch="Choosing 25% (25 bigger than 3 or 10). Note it; reteach changing to one form.", tools=[DG(30), DG(25)]),
]): p["guide"] = g

big_boxes(L)
finish(L)


# ---- 26 Nov additions (qw7): visual / concrete support card on every problem, warm-up guides, tools pre-loaded
def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _hs(n, word):
    """support for n hundredths on a hundred square."""
    return _sup([f"Give a paper hundred square. Color {n} squares, down the columns.", f"Count: {n // 10} full columns ({n // 10 * 10}) and {n % 10} more squares: {n}.", f"{n} out of 100: {n} hundredths, 0.{n:02d}, {n}%."],
                [f"Draw a 100 bar split into 10 tens. Shade {n}.", f"Write {n} out of 100 three ways."], word, [DG(n)])


SUP = {
    "prereq": [
        _hs(30, "“Percent means out of 100. 30 out of 100 is 30 hundredths, or 3 tenths: 0.3.”"),
        _sup(["Use a 100% strip cut into 5 equal parts.", "Each part covers 20 squares of a hundred square.", "1 fifth = 20 hundredths."], ["Bar of 100 split into 5 parts. Write 20 in each part."],
             "“5 × 20 = 100, so 1 fifth is 20 out of 100.”", [FB(5, 1), {"k": "barmodel", "mode": "share", "total": 100, "groups": 5, "each": "?", "answer": 20}]),
        _hs(30, "“Each column is 10 squares. 3 columns: 30 out of 100.”"),
    ],
    "ido": [
        _hs(16, "“The square is out of 100, so 16 squares are 16 hundredths and 16%.”"),
        _sup(["Use a 100% strip cut into 5 parts of 20.", "Color 3 parts: 20, 40, 60.", "60 out of 100: 0.6 and 60%."], ["Bar of 100 in 5 parts. Shade 3. Count in 20s."],
             "“Each fifth is 20 out of 100.”", [FB(5, 3), DG(60)]),
    ],
    "wedo": [
        _sup(["Use a 100% strip cut into 4 parts of 25.", "Color 3 parts: 25, 50, 75.", "75 out of 100: 0.75 and 75%."], ["Bar of 100 in 4 parts. Shade 3. Count in 25s."],
             "“Each quarter is 25 out of 100.”", [FB(4, 3), DG(75)]),
        _sup(["Color 1 fifth (20 squares) on one hundred square and 25 squares on another.", "Compare: 25 is more."], ["Two bars of 100: shade 20 and 25."],
             "“Change both to out of 100. Then compare.”", [DG(20), DG(25)]),
    ],
    "youdo": [
        _hs(45, "“4 columns and 5 squares: 45 out of 100.”"),
        _sup(["Color half a hundred square: 50 squares, 50%.", "Color 7 columns: 70 squares, 70%.", "Color 9 squares: 9 out of 100."], ["Three bars of 100: shade 50, 70 and 9."],
             "“Percent means out of 100.”", [DG(50), DG(70), DG(9)]),
        _sup(["Color 1 quarter (25), 1 half (50) and 2 fifths (40) on 3 hundred squares.", "Write the decimal and percentage under each one. Draw the lines."],
             ["Bars of 100 in quarters, halves and fifths. Write 25, 50, 40."], "“Find out of 100 first. Then the match is easy.”", [FB(4, 1), FB(2, 1), FB(5, 2)]),
        _sup(["Use a 100% strip in 5 parts of 20. Color 4: 80.", "80 out of 100 is 0.80 = 0.8."], ["Bar of 100 in 5 parts. Shade 4. Count in 20s: 80."],
             "“4 fifths is 80 out of 100, not 45.”", [FB(5, 4), DG(80)]),
        _sup(["Color 3 quarters of a hundred square: 75 squares.", "Check each card: is it 75 out of 100?"], ["Bar of 100 in quarters. Shade 3: 75."],
             "“3 quarters is 75 out of 100.”", [FB(4, 3), DG(75)]),
        _sup(["1 fifth: color 20 squares. 0.15 is only 15: not the same.", "0.3: color 3 columns = 30 squares = 30%.", "2 fifths: 40 squares = 40%."],
             ["Bars of 100: 20 vs 15, 30 vs 30, 40 vs 40."], "“Change both sides to out of 100.”", [DG(20), DG(30), FB(5, 2)]),
        _sup(["Use a 100% strip in 10 parts of 10%.", "Color 4 parts for walk (2 fifths = 40%) and 5 parts for bus (50%).", "1 part is left: 10% by car."],
             ["Bar of 100%: 40%, 50% and ?.", "100 − 90 = 10."], "“The whole class is 100%. Find the part that is left.”",
             [{"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [40, 50, "?"], "unit": "%", "answer": 10}, FB(5, 2)]),
        _sup(["Color 1 quarter of a hundred square: 25 squares.", "Color 0.4 on another: 4 columns, 40 squares.", "They are not the same."], ["Two bars of 100: 25 and 40."],
             "“1 quarter is 25 out of 100: 0.25.”", [DG(25), DG(40)]),
    ],
    "exit": [
        _sup(["Color 1 quarter of a hundred square: 25.", "Color 9 tenths: 9 columns, 90."], ["Bars of 100: shade 25 and 90."], "“Out of 100 first: 25 and 90.”", [FB(4, 1), DG(90)]),
        _sup(["Color 3 tenths: 3 columns, 30 squares.", "Color 25 squares on another square. 30 is more."], ["Two bars of 100: 30 and 25."], "“Change to out of 100, then compare.”", [DG(30), DG(25)]),
    ],
}
for _sec, _lst in SUP.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] += _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 7 × 8.", steps=["Find 5 × 8 = 40.", "Add 2 more groups of 8: 16.", "40 + 16 = 56."],
        point="7 × 8 is 7 groups of 8: 5 eights (40) and 2 eights (16) make 56.", ell="Frame: “7 groups of 8 is 56.”",
        tier2="Multiplication chart: column 8, down to row 7.", watch="Writing 54 or 48. Response: “7 groups of 8.”", tools=[{"k": "multchart", "col": 8, "hit": [7, 8]}],
        support=_sup(["Make 7 rows of 8 counters.", "Count 5 rows: 40. Add 2 rows: 16. 56."], ["Draw a 7 by 8 array. Split after 5 rows: 40 + 16."], "“7 eights: 5 eights and 2 eights.”",
                     [{"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}])),
    _gd(intro="In this box we find the perimeter of a square with sides of 5 cm.", steps=["A square has 4 equal sides.", "5 + 5 + 5 + 5 = 20.", "Write 20 cm."],
        point="Perimeter is the distance all the way around: 4 sides of 5 cm, 4 × 5 = 20 cm.", ell="Frame: “The perimeter is 20 cm.”",
        tier2="Trace the 4 sides with a finger and count.", watch="Writing 25 (area) or 10. Response: “Go all the way around: 4 sides.”",
        tools=[{"k": "grid", "cols": 7, "rows": 7}],
        support=_sup(["Make a square with 4 straws of 5 cm.", "Lay the straws end to end and measure: 20 cm."], ["Draw the square on grid paper, 5 squares a side.", "Write 5 on each side. Add: 20."],
                     "“Perimeter: all the way around.”", [{"k": "grid", "cols": 7, "rows": 7}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 5, "total": "?", "unit": "cm", "answer": 20}])),
    _gd(intro="In this box we write 37 hundredths as a decimal.", steps=["37 hundredths is 3 tenths and 7 hundredths.", "Write 0, the point, 3, 7.", "Write 0.37."],
        point="Hundredths fill 2 places after the point: 37 hundredths is 0.37.", ell="Frame: “37 hundredths is 0.37.”",
        tier2="Shade 37 squares on a hundred square.", watch="Writing 3.7 or 0.037. Response: “Hundredths: 2 places after the point.”",
        tools=[{"k": "decimalgrid", "shaded": 37}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.37"}],
        support=_sup(["Color 37 squares on a hundred square: 3 columns and 7 squares.", "3 tenths and 7 hundredths: 0.37."], ["Place value chart O . t h: 0, 3, 7."],
                     "“3 columns are 3 tenths. 7 squares are 7 hundredths.”", [{"k": "decimalgrid", "shaded": 37}])),
    _gd(intro="In this box we subtract 452 − 178.", steps=["Ones: 2 − 8: exchange 1 ten for 10 ones. 12 − 8 = 4.", "Tens: 4 − 7: exchange 1 hundred. 14 − 7 = 7.", "Hundreds: 3 − 1 = 2. Write 274."],
        point="We exchange when a column does not have enough; 452 is still 452, made of 3 hundreds, 14 tens and 12 ones.", ell="Frame: “452 − 178 = 274.”",
        tier2="Base 10 blocks on a place value chart.", watch="Writing 326 (smaller from bigger in each column). Response: “Top number first. Exchange.”",
        tools=[{"k": "column", "op": "-", "a": 452, "b": 178}],
        support=_sup(["Build 452 with base 10.", "Exchange 1 ten for 10 ones and 1 hundred for 10 tens.", "Take away 178. Count: 274."], ["Number line: 178 + 22 = 200, + 252 = 452. 22 + 252 = 274."],
                     "“Count up from 178 to 452: 274.”", [{"k": "numberline", "from": 170, "to": 460, "open": True, "jumps": [[178, 200, "+22"], [200, 452, "+252"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 8}],
        [{"k": "grid", "cols": 7, "rows": 7}, {"k": "array", "rows": 7, "cols": 7, "showTotal": True}, {"k": "areatiles", "cols": 7, "rows": 7}],
        [{"k": "decimalgrid", "shaded": 37}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.37"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.37"]}],
        [{"k": "column", "op": "-", "a": 452, "b": 178}, {"k": "base10", "a": 452, "b": 178, "op": "-"}, {"k": "pvchart", "digits": "452"}],
    ],
    "prereq": [
        [{"k": "decimalgrid", "grid": 100, "shaded": 30}, {"k": "percentgrid", "shaded": 30}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.3"}],
        [{"k": "fractionbar", "den": 5, "shaded": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "1/5"}]}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 1}}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 30}, {"k": "percentgrid", "shaded": 30}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.3"}],
    ],
    "ido": [
        [{"k": "decimalgrid", "grid": 100, "shaded": 16}, {"k": "percentgrid", "shaded": 16}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.16"}],
        [{"k": "fractionbar", "den": 5, "shaded": 3}, {"k": "percentgrid", "shaded": 60}, {"k": "decimalgrid", "grid": 100, "shaded": 60}],
    ],
    "wedo": [
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "percentgrid", "shaded": 75}, {"k": "decimalgrid", "grid": 100, "shaded": 75}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 20}, {"k": "percentgrid", "shaded": 20}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.2"}],
    ],
    "youdo": [
        [{"k": "decimalgrid", "grid": 100, "shaded": 45}, {"k": "percentgrid", "shaded": 45}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 70}, {"k": "percentgrid", "shaded": 70}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.7"}],
        [{"k": "fractionbar", "den": 5, "shaded": 2}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "2/5"}]}, {"k": "fractionstrips", "dens": [1, 2, 4, 5], "shade": {"5": 2}}],
        [{"k": "fractionbar", "den": 5, "shaded": 4}, {"k": "percentgrid", "shaded": 80}, {"k": "decimalgrid", "grid": 100, "shaded": 80}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 75}, {"k": "percentgrid", "shaded": 75}, {"k": "fractionbar", "den": 4, "shaded": 3}],
        [{"k": "fractionbar", "den": 5, "shaded": 1}, {"k": "percentgrid", "shaded": 20}, {"k": "decimalgrid", "grid": 100, "shaded": 20}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "100%", "parts": ["40%", "50%", "?"]}, {"k": "fractionbar", "den": 5, "shaded": 2}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "2/5"}]}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 25}, {"k": "percentgrid", "shaded": 25}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.25"}],
    ],
    "exit": [
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "percentgrid", "shaded": 90}, {"k": "decimalgrid", "grid": 100, "shaded": 90}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 30}, {"k": "percentgrid", "shaded": 30}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.3"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}, {"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}),
        ({"k": "grid", "cols": 7, "rows": 7}, {"k": "grid", "cols": 7, "rows": 7}),
        ({"k": "decimalgrid", "shaded": 37}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.37"}),
        ([{"k": "base10", "a": 452, "b": 178, "op": "-"}, {"k": "pvchart", "digits": "452"}], {"k": "numberline", "from": 170, "to": 460, "open": True, "jumps": [[178, 200, "+22"], [200, 452, "+252"]]}),
    ],
    "prereq": [
        ({"k": "decimalgrid", "grid": 100, "shaded": 30}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.3"}),
        ({"k": "fractionbar", "den": 5, "shaded": 1}, {"k": "barmodel", "mode": "share", "total": 100, "groups": 5, "each": "?", "answer": 20}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 30}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.3"}),
    ],
    "ido": [
        ({"k": "decimalgrid", "grid": 100, "shaded": 16}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.16"}),
        ({"k": "fractionbar", "den": 5, "shaded": 3}, {"k": "fractionbar", "den": 5, "shaded": 3}),
    ],
    "wedo": [
        ({"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 20}, {"k": "decimalgrid", "grid": 100, "shaded": 25}),
    ],
    "youdo": [
        ({"k": "decimalgrid", "grid": 100, "shaded": 45}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 50}, {"k": "decimalgrid", "grid": 100, "shaded": 70}),
        ({"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "fractionbar", "den": 5, "shaded": 4}, {"k": "fractionbar", "den": 5, "shaded": 4}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 75}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 20}, {"k": "fractionbar", "den": 5, "shaded": 2}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [40, 50, "?"], "unit": "%", "answer": 10}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [40, 50, "?"], "unit": "%", "answer": 10}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 25}, {"k": "decimalgrid", "grid": 100, "shaded": 40}),
    ],
    "exit": [
        ({"k": "decimalgrid", "grid": 100, "shaded": 90}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 30}, {"k": "decimalgrid", "grid": 100, "shaded": 25}),
    ],
})
# ---- end best tools ----

# Off-grade audit (Tim, 28 Nov: GCF/LCM and percent are Grade 6; "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: Percentages are Grade 6 (6.RP.A.3); not in the K-5 CCSS."
