"""G5 · Decimal and fraction equivalents.
Sources: WRM Y6 Spring Block 4 (Fractions, decimals and percentages) Step 1 teaching slides, worksheet, TA pre-teach
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a bar of 10 tenths, a hundred square shaded down
the columns. The method: make the denominator 10, 100 or 1,000 (multiply or divide the numerator and the denominator
by the same number), then read the decimal.
Built by year batch yb42 in the new design (warm4, intros, tools, calc cells, test formats)."""
from defs._yb42 import (_gd, fr, frs, big, calc, Wm, vis, lines, yes_no, mc, tf_rows, sf, warm_guide, big_boxes,
                        finish)
from defs._yb42_g5 import hsq, tbar, fbx, W
import svg

DG = lambda n: {"k": "decimalgrid", "shaded": n}
FB = lambda d, n: {"k": "fractionbar", "den": d, "shaded": n}
PV = lambda d: {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": d}

L = dict(
    id="G5_Decimal_and_fraction_equivalents", warm_h=30, check_h=46,
    tools=["decimalgrid", "fractionbar", "pvchart", "multchart", "grid"],
    grade="Grade 5",
    title="Decimal and fraction equivalents",
    ican="I can write a fraction as a decimal and a decimal as a fraction.",
    ccss="5.NF.B.3, 4.NF.C.6",
    wrm="WRM Year 6 · Spring Block 4 · Step 1",
    student_intro="In this lesson we will write fractions as decimals and decimals as fractions.",
    warm4=[
        calc("72 ÷ 8 =", "9", "Divide", "fluency"),
        Wm(f'Find the answer.{big("6/7 ÷ 3 = {F}")}', "2/7", "6/7 ÷ 3 = ___", "Fractions", "last week"),
        Wm(f'Find the answer.{big("2/3 × 4/5 = {F}")}', "8/15", "2/3 × 4/5 = ___", "Fractions", "last month"),
        calc("4.56 × 10 =", "45.6", "Decimals", "last term"),
    ],
    prereq=[
        dict(q=f'Write 7 tenths<br>as a decimal.{big("{B}")}', a="0.7", slide="Write 7 tenths as a decimal."),
        dict(q=f'Complete.{big(sf(2, 5) + " = " + fbx(d=10))}', a="4/10", slide="2/5 = ___ tenths"),
        dict(q=f'Write {sf(1, 2)}<br>as a decimal.{big("{B}")}', a="0.5", slide="Write 1/2 as a decimal."),
    ],
    intro=dict(
        vocab=[("equivalent", "the same value, written another way"), ("hundredth", "1 of 100 equal parts"),
               ("thousandth", "1 of 1,000 equal parts")],
        svg=hsq(40, cell=24),
        rule="Make the denominator 10, 100 or 1,000. Multiply the numerator and the denominator by the same number. Then read the decimal. 2/5 = 40/100 = 0.40 = 0.4.",
        stem="I multiply the numerator and the denominator by ___ to make ___.",
    ),
    ido=[
        dict(prompt="The bar is 1 whole. Write the shaded part as a fraction and as a decimal.", svg=tbar(7, lab="dec", w=560, h=60),
             work=fr("{F} = {B}"), a="7/10 = 0.7"),
        dict(prompt="Each small square is 1 hundredth. Write the shaded part as a fraction and as a decimal.", svg=W(hsq(9, cell=30)),
             work=fr("{F} = {B}"), a="9/100 = 0.09"),
        dict(wide=True, prompt="Write 2/5 as a decimal. Make the denominator 100.",
             work=fr(sf(2, 5) + " = " + fbx(d=100) + " = {B}"), a="× 20: 40/100 = 0.40 = 0.4"),
    ],
    wedo=[
        dict(prompt="Write 7/20 as a decimal.", work=fr(sf(7, 20) + " = " + fbx(d=100) + " = {B}"), a="× 5: 35/100 = 0.35"),
        dict(prompt="Simplify first. Then write the decimal.", work=fr(sf(146, 200) + " = " + fbx(d=100) + " = {B}"),
             a="÷ 2: 73/100 = 0.73"),
        dict(prompt="8 does not go into 100. Make the denominator 1,000.", work=fr(sf(1, 8) + " = " + fbx(d="1,000") + " = {B}"),
             a="× 125: 125/1,000 = 0.125"),
        dict(prompt="Tiny says: “3/100 = 0.3.” Is Tiny right?",
             work=yes_no() + fr(sf(3, 100) + " = {B}"), a="No. 3 hundredths is 0.03."),
    ],
    youdo=[
        dict(stars=1, prompt="Each small square is 1 hundredth. Write the shaded part as a fraction and as a decimal.", svg=W(hsq(23, cell=30)),
             work=fr("{F} = {B}"), a="23/100 = 0.23"),
        dict(stars=1, prompt="Write each fraction as a decimal.", work=frs(sf(3, 10) + " = {B}", sf(9, 100) + " = {B}", sf(41, 100) + " = {B}"),
             a="0.3. 0.09. 0.41."),
        dict(stars=1, prompt="Write each decimal as a fraction.", work=frs("0.7 = {F}", "0.07 = {F}"), a="7/10. 7/100."),
        dict(stars=2, prompt="Make the denominator 100. Then write the decimal.",
             work=frs(sf(3, 5) + " = " + fbx(d=100) + " = {B}", sf(11, 25) + " = " + fbx(d=100) + " = {B}"),
             a="60/100 = 0.6. 44/100 = 0.44."),
        dict(stars=2, prompt="Which are equal to 0.75? Circle all that apply.",
             work=mc([sf(3, 4), sf(75, 100), sf(7, 5), sf(75, 10)]), a="a) 3/4 and b) 75/100"),
        dict(stars=2, prompt="Circle True or False for each one.", wide=True,
             work=tf_rows(sf(1, 4) + " = 0.25", sf(2, 5) + " = 0.25", sf(94, 200) + " > 0.37"),
             a="True. False (2/5 = 0.4). True (94/200 = 47/100 = 0.47)."),
        dict(stars=3, prompt="8 does not go into 100. Make the denominator 1,000.",
             work=fr(sf(3, 8) + " = " + fbx(d="1,000") + " = {B}"), a="× 125: 375/1,000 = 0.375"),
        dict(stars=3, prompt="Which is greater: 3/5 or 0.58? Explain.", work=fr("{B} is greater.") + lines(1),
             a="3/5. 3/5 = 60/100 = 0.6, and 0.6 > 0.58."),
    ],
    exit=[
        dict(wide=True, prompt="Write 17/20 as a decimal.", work=fr(sf(17, 20) + " = " + fbx(d=100) + " = {B}"), a="85/100 = 0.85"),
        dict(wide=True, prompt="Write 137/500 as a decimal.", work=fr(sf(137, 500) + " = " + fbx(d="1,000") + " = {B}"), a="274/1,000 = 0.274"),
    ],
)

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 4 · Step 1 · Decimal and fraction equivalents"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A fraction and a decimal can name the same value: make the denominator 10, 100 or 1,000, then read the decimal. “I multiply the numerator and the denominator by the same number to make 100.”</p>
<div class="dnm"><b>Do not miss:</b> do the SAME to the numerator and the denominator. If 100 will not work (1/8), use 1,000. Simplify a big denominator first (146/200 = 73/100).</div>
<h4>Key model</h4><p>A bar of 10 tenths and a hundred square, then the × loop: 2/5 × 20 = 40/100 = 0.4.</p>
<h4>Avoid</h4><p>Digit shuffling tricks with no equivalent fraction. Saying “point three” for 0.03.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: division facts (fluency), fraction ÷ integer (last week), fraction × fraction (last month), × 10 with decimals (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>7 tenths = 0.7.</li><li>2/5 = 4/10.</li><li>1/2 = 0.5.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot make an equivalent fraction (× the numerator and the denominator), practice that first with fraction strips.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>equivalent</b> = the same value, written another way</li><li><b>hundredth</b> = 1 of 100 equal parts</li><li><b>thousandth</b> = 1 of 1,000 equal parts</li></ul>
<h4>Teacher words</h4><ul><li>“What denominator do we want: 10, 100 or 1,000?”</li><li>“What do I multiply the denominator by? Now do the same to the numerator.”</li></ul>
<h4>Routine</h4><p>Choose 10, 100 or 1,000 → find the × number → multiply the numerator and the denominator → read the decimal → check with the hundred square.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Tenths bar: 7/10 = 0.7.</li><li>Hundred square: 9/100 = 0.09 (the 9 is in the hundredths).</li><li>2/5: × 20 makes 40/100 = 0.4.</li></ol>
<h4>Watch for</h4><ul><li><b>2/5 = 2/100:</b> “Did you do the same to the numerator?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says the × number. B says the stem “I multiply the numerator and the denominator by ___ to make ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Stuck on 1/8:</b> “8 does not go into 100. Does it go into 1,000?”</li><li><b>Tiny's 0.3:</b> “3 hundredths: the second place after the point.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “100 or 1,000?”, then “How do you know?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Hundred squares and a known-facts card (1/2 = 0.5, 1/4 = 0.25, 1/10 = 0.1) on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: the hundred square and the × loop to 100. Leave the 1,000 problems and the comparison (★★★) until 100 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>17/20 = 85/100 = 0.85: × to make 100.</li><li>137/500 = 274/1,000 = 0.274: uses 1,000 when 100 will not work.</li></ul>
<h4>Show call</h4><p>True or false: 94/200 > 0.37. “Simplify, then compare.” (47/100 = 0.47, so true.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I multiply the numerator and the denominator by ___ to make ___.” “___ out of 100 is ___.”</p><h4>Support</h4><p>Hundred squares, a place value chart with tenths, hundredths and thousandths, a multiplication chart.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for box 1; fraction strips for boxes 2 and 3; a place value chart for box 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: equivalent, hundredth and thousandth.",
                       point="Equivalent fractions name the same amount. When the denominator is 10, 100 or 1,000, the fraction reads straight off as a decimal.",
                       ell="Point to 40 shaded squares: “40 out of 100. 40 hundredths. 0.40.” Students echo. Frame: “___ out of 100 is ___.”",
                       student="“I multiply the numerator and the denominator by 20 to make 100.” Choral, partner, alone.",
                       tier2="A hundred square to shade. A known-facts card: 1/2 = 0.5, 1/4 = 0.25, 1/10 = 0.1.",
                       watch="Multiplying only the denominator. Response: “Do the same to the top and the bottom, or the value changes.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we write tenths as a decimal.", point="7 tenths = 0.7: the 7 is in the first place after the point.",
        say="“No ones. 7 tenths.”", ell="Frame: “7 tenths is zero point seven.”", tier2="Place value chart with 7 tenth counters.",
        watch="Writing 0.07. Response: “Tenths is the first place after the point.”", tools=[PV("0.7")]),
    _gd(intro="In this problem we find an equivalent fraction.", point="Fifths to tenths: × 2. Do the same to the numerator: 2 × 2 = 4.",
        say="“5 times what is 10? Do the same to the top.”", ell="Frame: “I multiply by 2.”", tier2="Fraction strips: fifths under tenths.",
        watch="Writing 2/10. Response: “Each fifth is 2 tenths. 2 fifths is?”", tools=[FB(10, 4)],
        stuck="Gate: if equivalent fractions are not secure, practice with fraction strips first."),
    _gd(intro="In this problem we write a half as a decimal.", point="1/2 = 5/10 = 0.5.", say="“How many tenths make a half?”",
        ell="Frame: “A half is 5 tenths. That is 0.5.”", tier2="A tenths bar: shade half.", watch="Writing 1.2 or 0.2. Response: “Shade half of 10 tenths.”",
        tools=[FB(10, 5)]),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we read tenths on a bar.", point="The whole is 10 equal parts. Each part is 1/10 = 0.1. 7 parts = 7/10 = 0.7.",
        steps="1. Count all the parts: 10. 2. Count the shaded: 7. 3. Write 7/10. 4. Write 0.7.",
        say="“Each part is worth 0.1. 7 of them is 0.7.”", student="“7 out of 10 parts are shaded. 7/10 = 0.7.”",
        ell="Point to 1 part: “1 tenth”. Students echo.", tier2="Count the parts with a finger.",
        watch="Writing 7/3 (shaded over not shaded). Response: “The denominator is all the parts.”", tools=[FB(10, 7)]),
    _gd(intro="In this problem we read hundredths on a hundred square.", point="1 square = 1/100 = 0.01. 9 squares = 9/100 = 0.09. No full column, so 0 tenths.",
        steps="1. Count full columns: 0 tenths. 2. Count squares: 9 hundredths. 3. Write 9/100 = 0.09.",
        say="“Is there a full column? So how many tenths?”", student="“9 out of 100 is 0.09.”",
        ell="Teach “hundredth”: 1 of 100 squares.", tier2="Cover the square column by column.",
        watch="Writing 0.9. Response: “0.9 is 9 full columns. We have 9 squares.”", tools=[DG(9)]),
    _gd(intro="In this problem we change fifths to hundredths.", point="5 × 20 = 100, so × 20 top and bottom: 40/100 = 0.40 = 0.4. Same value, new name.",
        steps="1. Choose 100. 2. 5 × ___ = 100: 20. 3. 2 × 20 = 40. 4. 40/100 = 0.40 = 0.4.",
        say="“What do I multiply 5 by to make 100? Now do the same to the top.”", student="“I multiply the numerator and the denominator by 20 to make 100.”",
        ell="Point: top, then bottom, then say “× 20”.", tier2="Shade 2/5 of a hundred square: 2 of 5 equal strips of 20 squares.",
        watch="Writing 2/100. Response: “Do the same to the top. Is 2/100 the same as 2/5?”", tools=[DG(40)]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we write 7/20 as a decimal.", point="20 × 5 = 100, so 7 × 5 = 35: 35/100 = 0.35.",
        say="“20 times what is 100?”", ell="Frame: “I multiply by 5 to make 100.”", tier2="Count in 20s to 100 on fingers: 5 jumps.",
        watch="Writing 0.7. Response: “7/20 is not 7 tenths. Make 100 first.”", tools=[DG(35)]),
    _gd(intro="In this problem we simplify first.", point="200 is too big. ÷ 2 top and bottom: 73/100 = 0.73.",
        say="“Can we halve to get 100?”", ell="Frame: “I divide the numerator and the denominator by 2.”",
        tier2="Halve each number with a partner.", watch="Writing 1.46. Response: “146 out of 200 is less than 1 whole.”", tools=[DG(73)]),
    _gd(intro="In this problem we use 1,000 as the denominator.", point="8 does not go into 100, but 8 × 125 = 1,000. 1/8 = 125/1,000 = 0.125.",
        say="“8 does not go into 100. What about 1,000?”", student="“8 does not go into 100, so I use 1,000.”",
        ell="Teach “thousandths”: 3 places after the point.", tier2="Give 8 × 125 = 1,000 on a card.",
        watch="Writing 0.8 or 0.18. Response: “Make 1,000 first, then read 3 places.”", tools=[PV("0.125")]),
    _gd(intro="In this problem we check Tiny's decimal.", point="3/100 is 3 hundredths: the 3 is in the second place. 0.03, not 0.3.",
        say="“Which place is hundredths?”", student="“Tiny is not right. 3/100 = 0.03.”", ell="Frame: “Tiny is not right because ___.”",
        tier2="Shade 3 squares and 3 columns on two hundred squares.", watch="Agreeing with Tiny. Response: “0.3 is 30 squares. 3/100 is 3 squares.”",
        tools=[DG(3)]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we read a hundred square.", point="★ 2 full columns and 3 squares: 23 hundredths = 23/100 = 0.23.",
        steps="1. Count full columns: 2 tenths. 2. Count extra squares: 3 hundredths. 3. Write 23/100 = 0.23.",
        tell="“A full column is 1 tenth. A square is 1 hundredth.”", ell="Frame: “23 out of 100 is ___.”",
        tier2="A hundred square to touch and count.", watch="Writing 0.023. Response: “Hundredths has 2 places after the point.”", tools=[DG(23)]),
    _gd(intro="In this problem we write tenths and hundredths as decimals.", point="★ Tenths: 1 place after the point. Hundredths: 2 places: 9/100 = 0.09.",
        steps="1. Read the denominator. 2. 10: 1 place. 100: 2 places. 3. Write the digits, 0 if a place is empty.",
        tell="“Look at the denominator first.”", ell="Frame: “___ tenths is ___. ___ hundredths is ___.”",
        tier2="Place value chart: write each digit in its column.", watch="Writing 0.9 for 9/100. Response: “9 hundredths: is the tenths place empty?”",
        tools=[PV("0.41")]),
    _gd(intro="In this problem we write decimals as fractions.", point="★ 0.7 = 7 tenths = 7/10. 0.07 = 7 hundredths = 7/100.",
        steps="1. Find the last digit's place. 2. That place is the denominator. 3. Write the fraction.",
        tell="“The place of the last digit gives the denominator.”", ell="Frame: “0.07 is 7 hundredths.”",
        tier2="Shade both on hundred squares.", watch="Writing 7/10 for both. Response: “Is the 7 in the tenths or the hundredths?”", tools=[DG(7)]),
    _gd(intro="In this problem we make the denominator 100.", point="★★ 5 × 20 = 100: 60/100 = 0.6. 25 × 4 = 100: 44/100 = 0.44.",
        steps="1. Denominator × ___ = 100. 2. Numerator × the same number. 3. Read the decimal.",
        tell="“Do the same to the top and the bottom.”", ell="Frame: “I multiply by ___ to make 100.”",
        tier2="Multiplication chart for 25 × 4 and 5 × 20.", watch="Writing 3/100. Response: “Did you multiply the numerator too?”", tools=[DG(44)]),
    _gd(intro="In this problem we find all the fractions equal to 0.75.", point="★★ 0.75 = 75/100 = 3/4. 7/5 is more than 1; 75/10 = 7.5.",
        steps="1. Write 0.75 as 75/100. 2. Check each choice: make it out of 100. 3. Circle all that are equal.",
        tell="“There can be more than one answer.”", ell="Read each choice aloud.", tier2="Shade 75 squares; check each choice on it.",
        watch="Circling only one. Response: “Circle all that apply: check every choice.”", tools=[DG(75)]),
    _gd(intro="In this problem we check if each statement is true.", point="★★ 1/4 = 0.25. 2/5 = 0.4, not 0.25. 94/200 = 47/100 = 0.47, more than 0.37.",
        steps="1. Make each fraction out of 100. 2. Write it as a decimal. 3. Compare. 4. Circle True or False.",
        tell="“Make it out of 100 before you decide.”", ell="Teach True = right, False = not right.", tier2="Hundred squares to shade.",
        watch="Calling 94/200 > 0.37 false because 94 is big. Response: “Simplify first: 47/100.”", tools=[DG(47)]),
    _gd(intro="In this problem we use 1,000 as the denominator.", point="★★★ 8 × 125 = 1,000, so 3 × 125 = 375: 375/1,000 = 0.375.",
        steps="1. 8 × 125 = 1,000. 2. 3 × 125 = 375. 3. 375/1,000 = 0.375.", tell="“1/8 = 125/1,000. 3/8 is 3 times that.”",
        ell="Frame: “8 does not go into 100, so I use 1,000.”", tier2="Give 1/8 = 0.125; add 0.125 three times.",
        watch="Writing 0.38 or 0.3. Response: “Thousandths have 3 places after the point.”", tools=[PV("0.375")],
        reveals="Uses 1,000 when 100 will not work. Skip if overloaded."),
    _gd(intro="In this problem we compare a fraction and a decimal.", point="★★★ 3/5 = 60/100 = 0.6. 0.6 = 0.60 > 0.58.",
        steps="1. Write 3/5 as a decimal. 2. Compare the tenths: 6 > 5. 3. Write which is greater and why.",
        tell="“Make them both decimals first.”", ell="Frame: “___ is greater because ___.”", tier2="Shade both on hundred squares.",
        watch="Choosing 0.58 because 58 > 3 or 5. Response: “Write 3/5 out of 100 first.”", tools=[DG(60)],
        reveals="Uses equivalence to compare. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write 17/20 as a decimal.", point="× 5: 85/100 = 0.85.", reveals="× to make 100.",
        ell="Read it aloud.", tier2="Allow a multiplication chart.", watch="Writing 0.17. Note it; reteach the × loop."),
    _gd(intro="In this problem we write 137/500 as a decimal.", point="500 × 2 = 1,000, so 137 × 2 = 274: 274/1,000 = 0.274.",
        reveals="Uses 1,000 when 100 will not work.", ell="Read it aloud.", tier2="Allow a place value chart.",
        watch="Writing 0.137. Note it; reteach making 1,000."),
]): p["guide"] = g
big_boxes(L)
finish(L)
