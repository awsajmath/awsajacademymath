"""G4 · Equivalent fractions and decimals (tenths).
Sources: WRM Y5 Spring Block 3 (Decimals and percentages) Step 2 teaching slides, worksheet, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn: bars of 10 tenths labeled with stacked fractions or 0.1,
ten frames as wholes, a hundred square (Huan's mistake), decimal number lines in tenths.
Built by year batch yb37 in the new design (warm4, intros, tools, calc cells, test formats, work grids)."""
from defs._yb37 import (W, _gd, fr, frs, big, calc, Wm, vis, lines, yes_no, tf_rows, choices, sf, warm_guide,
                        big_boxes, finish)
from defs._yb37_dec import hsq, dline, tbar, tframes
import svg

FB = {"k": "fractionbar", "den": 10}
DG = lambda n: {"k": "decimalgrid", "grid": 10, "shaded": n}
NL = lambda a, b: {"k": "numberline", "from": a, "to": b, "step": 0.1, "labels": "all"}

L = dict(
    id="G4_Equivalent_fractions_and_decimals_tenths", warm_h=30, check_h=46,
    tools=["fractionbar", "decimalgrid", "numberline", "pvchart", "grid"],
    grade="Grade 4",
    title="Equivalent fractions and decimals (tenths)",
    ican="I can write tenths as fractions and as decimals.",
    ccss="4.NF.C.6",
    wrm="WRM Year 5 · Spring Block 3 · Step 2",
    student_intro="In this lesson we will write tenths as fractions and as decimals.",
    warm4=[
        calc("9 × 6 =", "54", "Multiply", "fluency"),
        Wm(f'Multiply.{big("4 × " + sf(1, 5) + " = {F}")}', "4 fifths", "4 × 1 fifth = ___", "Fractions", "last week"),
        calc("216 × 3 =", "648", "Multiply", "last month"),
        calc("2,418 + 1,365 =", "3,783", "Add", "last term"),
    ],
    prereq=[
        dict(q=big("10 tenths = {B} whole"), a="1", slide="10 tenths = ___ whole"),
        dict(q=f'What fraction is shaded?{vis(tbar(4, w=300, h=44))}{big("{F}")}', a="4/10", slide="4 tenths of the bar are shaded. What fraction is shaded?"),
        dict(q=f'0.6 is how many<br>tenths?{big("{B} tenths")}', a="6 tenths", slide="0.6 is how many tenths?"),
    ],
    intro=dict(
        vocab=[("tenths", "1 whole split into 10 equal parts"), ("equivalent", "the same amount, written another way"),
               ("decimal", "a number with a decimal point")],
        svg=svg.stack(tbar(0, lab="frac", w=560, h=66), tbar(0, lab="dec", w=560, h=50)),
        rule="1 whole is 10 equal parts. Each part is 1/10 or 0.1. They are equivalent. 7/10 = 0.7 and 1 4/10 = 1.4.",
        stem="The fraction ___ is equivalent to the decimal ___.",
    ),
    ido=[
        dict(wide=True, prompt="The bar is 1 whole. What fraction and decimal are shaded?", svg=tbar(7, lab="frac", w=600, h=70),
             work=frs("fraction = {F}", "decimal = {B}"), a="7/10. 0.7."),
        dict(wide=True, prompt="Write the missing decimals on the number line.", svg=dline(w=680, boxes=(3, 7)), work="", a="0.3. 0.7."),
        dict(wide=True, prompt="Each bar is 1 whole. How much is shaded?", svg=tbar(14, wholes=2, w=560, h=56),
             work=frs("mixed number = {B}{F}", "decimal = {B}"), a="1 4/10. 1.4."),
    ],
    wedo=[
        dict(prompt="Each ten frame is 1 whole. Write the fraction and the decimal.", svg=tframes(3, cell=36),
             work=frs("fraction = {F}", "decimal = {B}"), a="3/10. 0.3."),
        dict(prompt="Shade 0.6 of the bar. Then write 0.6 as a fraction.", svg=W(tbar(0, w=300, h=50)), work=fr("0.6 = {F}"), a="Shade 6 parts. 6/10."),
        dict(prompt="Huan says he shaded 0.6 of the square. Explain his mistake.", svg=hsq(6, cell=20), work=lines(2),
             a="Huan shaded 6 hundredths: 0.06. 0.6 is 6 tenths: 6 full columns."),
        dict(prompt="Count in tenths. Complete.", work=fr("0.8, 0.9, {B}, 1.1, {B}"), a="1, 1.2"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the shaded part as a fraction and as a decimal.", svg=tbar(5, w=300, h=50),
             work=frs("fraction = {F}", "decimal = {B}"), a="5/10. 0.5."),
        dict(stars=1, prompt="Write as a decimal.", work=frs(sf(3, 10) + " = {B}", sf(9, 10) + " = {B}"), a="0.3. 0.9."),
        dict(stars=1, prompt="Write as a fraction.", work=frs("0.4 = {F}", "0.8 = {F}"), a="4/10. 8/10."),
        dict(stars=2, wide=True, prompt="Write each arrow as a decimal and as a mixed number.",
             svg=dline(lo=2, hi=3, w=680, labels="ends", arrows={2.3: "A", 2.8: "B"}, top=90),
             work=frs("A = {B} = {B}{F}", "B = {B} = {B}{F}"), a="A = 2.3 = 2 3/10. B = 2.8 = 2 8/10."),
        dict(stars=2, prompt="Which are equal to 0.7? Circle all that apply.", work=choices([sf(7, 10), "7 tenths", "0.07", sf(7, 100)]),
             a="7/10 and 7 tenths."),
        dict(stars=2, wide=True, prompt="Circle True or False for each one.",
             work=tf_rows(sf(1, 10) + " = 0.1", sf(2, 10, 1) + " = 1.2", sf(5, 10) + " = 0.05"), a="True. True. False (5/10 = 0.5)."),
        dict(stars=3, work=True, multistep=True,
             prompt="A ribbon is 1 meter long. Sara cuts it into 10 equal pieces. She uses 3 pieces. How much ribbon is left? Write it as a fraction and as a decimal.",
             a="10 − 3 = 7 pieces. 7/10 m = 0.7 m."),
        dict(stars=3, prompt="Tiny counts: “0.8, 0.9, 0.10.” Is Tiny right? Explain.", svg=svg.speech("Tiny", "0.8, 0.9, 0.10", 230),
             work=yes_no() + lines(1), a="No. 10 tenths make 1 whole, so after 0.9 comes 1. 0.10 is 1 tenth."),
    ],
    exit=[
        dict(wide=True, prompt="Write the fraction as a decimal.", work=fr(sf(3, 10) + " = {B}"), a="0.3"),
        dict(wide=True, prompt="Write the mixed number as a decimal.", work=fr(sf(4, 10, 1) + " = {B}"), a="1.4"),
    ],
)

# ---------- Guide D (Y5 Spr B3 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 3 · Step 2 · Equivalent fractions and decimals (tenths)"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A tenth can be written as a fraction or a decimal: “The fraction 7/10 is equivalent to the decimal 0.7.”</p>
<div class="dnm"><b>Do not miss:</b> 10 tenths make 1 whole, so after 0.9 comes 1 (not 0.10). Beyond 1: 1 4/10 = 1.4. Tenths are not tens.</div>
<h4>Key model</h4><p>A bar of 10 equal parts labeled 1/10 and 0.1, and a number line in tenths.</p>
<h4>Avoid</h4><p>“Zero point ten.” Mixing up “tens” and “tenths”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply facts (fluency), fraction × whole number (last week), 3-digit × 1-digit (last month), column addition (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>10 tenths = 1 whole.</li><li>4 tenths of a bar shaded.</li><li>0.6 = 6 tenths.</li></ul>
<div class="dnm"><b>Gate:</b> if a tenth is not seen as 1 of 10 equal parts, start with the bar and fold paper strips into 10.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>tenths</b> = 1 whole split into 10 equal parts</li><li><b>equivalent</b> = the same amount, written another way</li><li><b>decimal</b> = a number with a decimal point</li></ul>
<h4>Teacher words</h4><ul><li>“The whole is split into 10 equal parts. What is each part worth?”</li><li>“What comes after 0.9? How many tenths is that?”</li></ul>
<h4>Routine</h4><p>Count the parts in the whole (10) → count the shaded parts → write the fraction → write the decimal → read both aloud.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>7 of 10 parts: 7/10 = 0.7.</li><li>The number line 0 to 1 in tenths.</li><li>Beyond 1: 1 whole and 4 tenths = 1 4/10 = 1.4.</li></ol>
<h4>Watch for</h4><ul><li><b>0.07 for 7 tenths:</b> “Tenths is the first place after the point.”</li><li><b>“Tens” for “tenths”:</b> “Say it slowly: ten-THS. A tenth is small.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says the fraction. B says the equivalent decimal with the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>0.9, 0.10:</b> “10 tenths make 1 whole: 0.9, 1.”</li></ul>
<h4>If stuck</h4><p>Go back to the bar: count the shaded parts aloud.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction bars and a 0 to 1 number line on every desk. The ribbon problem has grid paper.</p>
<h4>Skip if overloaded</h4><p>Protect: fraction to decimal and back within 1. Leave the ribbon and Tiny (★★★) until within 1 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3/10 = 0.3: fraction to decimal for tenths.</li><li>1 4/10 = 1.4: a mixed number beyond 1.</li></ul>
<h4>Show call</h4><p>Show Huan's hundred square with 6 squares shaded. “He says this is 0.6. What mistake has he made?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The fraction ___ is equivalent to the decimal ___.” “There are 10 tenths in 1 whole.”</p><h4>Support</h4><p>Fraction bars in tenths, ten frames, a 0 to 1 number line, a place value chart.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for box 1; fraction bars for box 2; grid paper for boxes 3 and 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: tenths, equivalent and decimal.",
                       point="Each of 10 equal parts is 1 tenth: 1/10 and 0.1 name the same part, so they are equivalent.",
                       ell="Point to one part: “1 tenth, one over ten, zero point one.” Students echo. Frame: “___ is equivalent to ___.”",
                       student="“The fraction 7/10 is equivalent to the decimal 0.7.” Choral, partner, alone.",
                       tier2="Fold a paper strip into 10 equal parts; label each part on both sides: 1/10 and 0.1.",
                       watch="Saying “tens” for “tenths”. Response: “A tenth is a small part of 1. Say ten-THS.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find how many tenths make 1 whole.", point="10 tenths fill 1 whole.", say="“Count the tenths in 1 bar.”",
        ell="Frame: “10 tenths make 1 whole.”", tier2="Count 10 parts on a bar.", watch="Writing 10. Response: “10 tenths is 1 whole bar.”",
        tools=[dict(FB, shaded=10)]),
    _gd(intro="In this problem we name the shaded fraction.", point="4 of 10 equal parts are shaded: 4 tenths.", say="“How many parts? How many shaded?”",
        ell="Frame: “4 out of 10 parts are shaded.”", tier2="Touch and count each part.", watch="Writing 4 over 6. Response: “The bottom is all the parts: 10.”",
        tools=[dict(FB, shaded=4)]),
    _gd(intro="In this problem we read 0.6 as tenths.", point="The 6 is in the tenths place: 6 tenths.", say="“The first place after the point is tenths.”",
        ell="Frame: “0.6 is 6 tenths.”", tier2="Place value chart: 6 in the tenths column.", watch="Writing 60. Response: “Tenths, not tens.”",
        stuck="Gate: fold a strip into 10 to rebuild a tenth before the lesson.", tools=[{"k": "pvchart", "cols": ["O", "t"], "digits": "0.6"}]),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we write the shaded part 2 ways.", point="7 of 10 equal parts = 7/10 = 0.7. Same amount, 2 ways.",
        steps="1. Count all parts: 10. 2. Count shaded: 7. 3. Write 7/10. 4. 7 tenths as a decimal: 0.7.",
        say="“Each part is 1 tenth. 7 parts are 7 tenths.”", student="“The fraction 7/10 is equivalent to the decimal 0.7.”",
        ell="Point to each part and count “1 tenth, 2 tenths ...”.", tier2="Students shade a paper bar with you.",
        watch="Writing 0.07. Response: “Tenths is the first place after the point.”", tools=[dict(FB, shaded=7)]),
    _gd(intro="In this problem we fill in a number line in tenths.", point="0 to 1 is split into 10 equal jumps; each jump is 0.1.",
        steps="1. Count the jumps from 0 to 1: 10. 2. Each jump is 0.1. 3. Count on: 0.1, 0.2, 0.3 ...", say="“Count in tenths with me.”",
        student="“The 3rd mark is 0.3, or 3/10.”", ell="Choral count in tenths, pointing to each mark.", tier2="Lay a 10-part bar along the line.",
        watch="Counting 0.10 at the end. Response: “10 tenths is 1 whole.”", tools=[NL(0, 1)]),
    _gd(intro="In this problem we write a number greater than 1.", point="1 whole and 4 tenths = 1 4/10 = 1.4.",
        steps="1. Count full bars: 1 whole. 2. Count the shaded tenths in the next bar: 4. 3. Write 1 4/10. 4. Write 1.4.",
        say="“1 whole. Then 4 tenths more.”", student="“1 and 4 tenths is 1.4.”", ell="Frame: “___ whole and ___ tenths.”",
        tier2="Cover the second bar first; count the whole, then uncover.", watch="Writing 0.14 or 14/10 as the decimal. Response: “The whole goes before the point.”",
        tools=[dict(FB, shaded=14, bars=2)]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we read a ten frame as 1 whole.", point="A ten frame has 10 spaces: each counter is 1 tenth. 3 counters = 3/10 = 0.3.",
        say="“How many spaces make the whole?”", ell="Frame: “3 out of 10 spaces have counters.”", tier2="Real ten frame and counters.",
        watch="Writing 3/7. Response: “The whole is all 10 spaces.”", tools=[{"k": "tenframe", "count": 3}]),
    _gd(intro="In this problem we shade 0.6 of a bar.", point="0.6 is 6 tenths: shade 6 of the 10 parts. 0.6 = 6/10.", say="“How many tenths is 0.6?”",
        ell="Frame: “0.6 is 6 tenths.”", tier2="Count the parts aloud as you shade.", watch="Shading 6 small pieces of one part. Response: “Each part is 1 tenth. Shade 6 parts.”",
        tools=[dict(FB, shaded=6)]),
    _gd(intro="In this problem we find Huan's mistake.", point="A hundred square has 100 parts: 6 squares are 6 hundredths, 0.06. 0.6 is 6 columns.",
        say="“How many small squares in the whole? So what is 1 square worth?”", student="“Huan shaded 0.06. 0.6 is 6 full columns.”",
        ell="Frame: “Huan's mistake is ___.”", tier2="Shade 1 column: “10 squares is 1 tenth.”", watch="Agreeing with Huan. Response: “0.6 is more than half. Is 6 squares more than half?”",
        tools=[DG(6)]),
    _gd(intro="In this problem we count in tenths across 1.", point="10 tenths make 1 whole: 0.8, 0.9, 1, 1.1, 1.2.", say="“What do 10 tenths make?”",
        ell="Choral count with a finger on the number line.", tier2="Number line 0 to 2 in tenths.", watch="Writing 0.10. Response: “0.10 is smaller than 0.9. After 0.9 comes 1.”",
        tools=[NL(0, 2)]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we write the shaded part 2 ways.", point="★ 5 of 10 parts: 5/10 = 0.5.",
        steps="1. Count all the parts. 2. Count the shaded parts. 3. Write the fraction. 4. Write the decimal.",
        tell="“Count all the parts first. That is the bottom number.”", ell="Frame: “5/10 is equivalent to 0.5.”", tier2="Touch each part as you count.",
        watch="Writing 0.05. Response: “5 tenths: 1 place after the point.”", tools=[dict(FB, shaded=5)]),
    _gd(intro="In this problem we write fractions as decimals.", point="★ 3/10 = 0.3 and 9/10 = 0.9.",
        steps="1. Read the fraction: 3 tenths. 2. Write 0, the point, then 3.", tell="“The top number goes in the tenths place.”",
        ell="Frame: “3 tenths is zero point three.”", tier2="Place value chart with O and t.", watch="Writing 3.10. Response: “Read it as 3 tenths. Where do tenths go?”",
        tools=[{"k": "pvchart", "cols": ["O", "t"], "digits": "0.3"}]),
    _gd(intro="In this problem we write decimals as fractions.", point="★ 0.4 = 4/10 and 0.8 = 8/10.",
        steps="1. Read the decimal: 4 tenths. 2. Top: 4. 3. Bottom: 10.", tell="“Tenths means the bottom number is 10.”",
        ell="Frame: “0.4 is 4 tenths.”", tier2="Fraction bar in tenths.", watch="Writing 4/100. Response: “1 place after the point is tenths: 10.”",
        tools=[dict(FB, shaded=4)]),
    _gd(intro="In this problem we read arrows on a number line from 2 to 3.", point="★★ Each mark is 0.1: A is 2.3 = 2 3/10, B is 2.8 = 2 8/10.",
        steps="1. Count the jumps from 2 to 3: 10. 2. Count on from 2 to the arrow. 3. Write the decimal. 4. Write the mixed number.",
        tell="“The whole number stays in front: 2 and some tenths.”", ell="Frame: “A is 2 and ___ tenths.”", tier2="Count each mark aloud with a finger.",
        watch="Writing 0.3 for A. Response: “The line starts at 2. 2 and 3 tenths.”", tools=[NL(2, 3)]),
    _gd(intro="In this problem we circle everything equal to 0.7.", point="★★ 0.7 = 7 tenths = 7/10. 0.07 and 7/100 are hundredths.",
        steps="1. Read each card. 2. Is it 7 tenths? 3. Circle it if yes.", tell="“More than one card is right. Check every card.”",
        ell="Read each card aloud.", tier2="Shade 0.7 on a bar; compare each card.", watch="Circling 0.07. Response: “0.07 is 7 hundredths. Much smaller.”",
        tools=[DG(7)]),
    _gd(intro="In this problem we check if each equation is true.", point="★★ 1/10 = 0.1 and 1 2/10 = 1.2 are true; 5/10 is 0.5, not 0.05.",
        steps="1. Read one line. 2. Say the fraction in tenths. 3. Write the decimal. 4. Same: True.", tell="“Tenths go 1 place after the point.”",
        ell="Teach True = right, False = not right.", tier2="Fraction bar for each line.", watch="Calling 5/10 = 0.05 true. Response: “5 tenths is 0.5.”",
        tools=[dict(FB, shaded=5)]),
    _gd(intro="In this problem we solve a 2-step ribbon problem.", point="★★★ 10 − 3 = 7 pieces are left. Each piece is 1/10 m, so 7/10 m = 0.7 m.",
        steps="1. Draw a bar of 10 parts on the grid. 2. Cross out 3 parts. 3. Count what is left: 7 tenths. 4. Write 7/10 m and 0.7 m.",
        tell="“Find what is left first. Then write it 2 ways.”", ell="Pre-teach “ribbon”, “meter”, “pieces”. Frame: “___ pieces are left.”",
        tier2="A paper strip folded into 10; tear off 3.", watch="Writing 3/10 (what she used). Response: “The question asks what is left.”",
        tools=[dict(FB, shaded=7)]),
    _gd(intro="In this problem we check Tiny's count and explain.", point="★★★ After 0.9 comes 1: 10 tenths make 1 whole. 0.10 is only 1 tenth.",
        steps="1. Count in tenths on a number line. 2. See what comes after 0.9. 3. Write why Tiny is not right.",
        tell="“Look at the number line. What comes after 0.9?”", ell="Frame: “Tiny is not right because ___.”", tier2="Number line 0 to 2 in tenths.",
        watch="Agreeing with Tiny. Response: “Is 0.10 bigger than 0.9? Put both on the line.”", reveals="Knows 10 tenths = 1 whole.", tools=[NL(0, 2)]),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write a fraction as a decimal.", point="3/10 = 0.3.", reveals="Converts a tenths fraction to a decimal.",
        ell="Read it aloud.", tier2="Allow a fraction bar.", watch="Writing 0.03. Note it; reteach tenths on the chart."),
    _gd(intro="In this problem we write a mixed number as a decimal.", point="1 4/10 = 1.4.", reveals="Converts a mixed number beyond 1.",
        ell="Read it aloud. Point to the box.", tier2="Allow 2 fraction bars.", watch="Writing 0.14. Note it; reteach the whole before the point."),
]): p["guide"] = g
L["ido"].pop(1)  # the tenths number line is practised in You Do 4 (arrows) and You Do 8 (Tiny's count); keeps 5 pages
L["youdo"].pop(2)  # decimal to fraction (0.4, 0.8) is We Do 2 (0.6 = 6 tenths) and You Do 5 (circle all equal to 0.7)
L["wedo"].pop(3)  # counting in tenths across 1 is You Do 8 (Tiny: 0.8, 0.9, 0.10) and the Learn talk
L["wedo"].pop(2)  # Huan's hundred square (0.06 is not 0.6) is the exit Show call; keeps the sheet at 5 pages
big_boxes(L)
finish(L)

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False
