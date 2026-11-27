"""G4 · Decimals up to 2 decimal places.
Sources: WRM Y5 Spring Block 3 (Decimals and percentages) Step 1 teaching slides, worksheet, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a hundred square as 1 whole shaded down the columns,
a Ones / Tenths / Hundredths chart with labeled counters (1, 0.1, 0.01), a 0 to 1 number line in tenths.
CCSS test type added (NF test Q10): mark and label tenths and hundredths on a 0 to 1 number line.
Built by year batch yb37 in the new design (warm4, intros, tools, calc cells, test formats)."""
from defs._yb37 import (W, _gd, fr, frs, big, calc, Wm, vis, lines, yes_no, mc, tf_rows, choices, sf, warm_guide,
                        big_boxes, finish)
from defs._yb37_dec import pvd, hsq, dline, tbar
import svg

PV = lambda d: {"k": "pvchart", "cols": ["O", "t", "h"], "digits": d}
DG = lambda n: {"k": "decimalgrid", "shaded": n}
NL = {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all"}

L = dict(
    id="G4_Decimals_up_to_2_decimal_places", warm_h=40, check_h=46,
    tools=["decimalgrid", "pvchart", "numberline", "counters", "grid"],
    grade="Grade 4",
    title="Decimals up to 2 decimal places",
    ican="I can read, write and partition numbers with tenths and hundredths.",
    ccss="4.NF.C.6",
    wrm="WRM Year 5 · Spring Block 3 · Step 1",
    student_intro="In this lesson we will read and write numbers with tenths and hundredths.",
    warm4=[
        calc("8 × 7 =", "56", "Multiply", "fluency"),
        Wm(f'Multiply.{big("3 × " + sf(2, 5) + " = {F}")}', "6 fifths = 1 and 1 fifth", "3 × 2 fifths = ___", "Fractions", "last week"),
        calc("125 × 4 =", "500", "Multiply", "last month"),
        calc("3,406 − 1,258 =", "2,148", "Subtract", "last term"),
    ],
    prereq=[
        dict(q=f'What fraction is shaded?{vis(tbar(3, w=300, h=44))}{big("{F}")}', a="3/10", slide="3 tenths of the bar are shaded. What fraction is shaded?"),
        dict(q=big("10 tenths = {B} whole"), a="1", slide="10 tenths = ___ whole"),
        dict(q=f'Write 7 tenths<br>as a decimal.{big("{B}")}', a="0.7", slide="Write 7 tenths as a decimal."),
    ],
    intro=dict(
        vocab=[("tenths", "1 whole split into 10 equal parts"), ("hundredths", "1 whole split into 100 equal parts"),
               ("decimal point", "the dot after the ones")],
        svg=pvd([3, 1, 4], cw=130, r=17),
        rule="1 whole = 10 tenths. 1 tenth = 10 hundredths. The decimal point goes after the ones. 3 ones, 1 tenth and 4 hundredths is 3.14.",
        stem="There are ___ ones, ___ tenths and ___ hundredths. The number is ___.",
    ),
    ido=[
        dict(prompt="The whole square is 1. Each small square is 1 hundredth. How much is shaded?", svg=hsq(35, cell=22),
             work=frs("{B} tenths and {B} hundredths", "The decimal is {B}"), a="3 tenths and 5 hundredths. 0.35."),
        dict(prompt="Write the number on the chart.", svg=pvd([4, 0, 6], cw=120, r=16),
             work=frs("{B} ones, {B} tenths, {B} hundredths", "The number is {B}"), a="4, 0, 6. 4.06."),
    ],
    wedo=[
        dict(prompt="Complete. Use the chart.", svg=pvd([0, 8, 3], cw=120, r=16),
             work=frs("83 hundredths = 80 hundredths + {B} hundredths", "0.83 = {B} tenths and {B} hundredths"), a="3. 8 tenths and 3 hundredths."),
        dict(prompt="Partition 0.83 another way. Complete.", work=frs("83 hundredths = 70 hundredths + {B} hundredths", "0.83 = 7 tenths and {B} hundredths"),
             a="13. 13 hundredths."),
        dict(prompt="Tiny says: “7 ones and 2 hundredths is 7.2.” Is Tiny right?", svg=svg.speech("Tiny", "7 ones and 2 hundredths is 7.2", 300),
             work=yes_no() + fr("The number is {B}"), a="No. There are 0 tenths: 7.02."),
        dict(prompt="Which number has 5 in the tenths? Circle it.", work=mc(["53", "5.3", "0.53", "0.35"]), a="b) 5.3"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the number on the chart.", svg=pvd([0, 2, 3], cw=110, r=15), work=fr("The number is {B}"), a="0.23"),
        dict(stars=1, prompt="Each small square is 1 hundredth. Write the shaded part as a decimal.", svg=hsq(8, cell=22),
             work=frs("{B} hundredths", "The decimal is {B}"), a="8 hundredths. 0.08."),
        dict(stars=1, prompt="Complete.", work=frs("3 tenths and 5 hundredths = {B}", "6 hundredths and 8 tenths = {B}"), a="0.35. 0.86."),
        dict(stars=2, prompt="Write the value of the 4 in each number.", work=frs("14.8: {B}", "8.04: {B}", "42.03: {B}"),
             a="4 ones (4). 4 hundredths (0.04). 4 tens (40)."),
        dict(stars=2, wide=True, prompt="Mark and label each point on the number line: A 0.4, B 0.53, C 0.02, D 0.86",
             svg=W(dline(w=680, top=120)), work="", a="A on the 0.4 mark. B just past 0.5 (3 hundredths). C just after 0. D just before 0.9."),
        dict(stars=2, prompt="Circle True or False for each one.", wide=True,
             work=tf_rows("0.5 = 0.50", "3 tenths = 0.03", "1.07 = 1 one and 7 hundredths"), a="True. False (3 tenths = 0.3). True."),
        dict(stars=3, prompt="Use the cards 0, 2 and 5 once each. Make numbers with 2 decimal places.",
             svg=svg.digit_cards(["0", "2", "5"], w=60, h=78), work=frs("The greatest number is {B}", "The smallest number is {B}"),
             a="5.20. 0.25."),
        dict(stars=3, prompt="Huan says: “4.06 has 6 tenths.” Is Huan right? Explain.", work=yes_no() + lines(1),
             a="No. The 6 is in the hundredths column: 6 hundredths. 4.06 has 0 tenths."),
    ],
    exit=[
        dict(wide=True, prompt="Write the number: 0 ones, 5 tenths and 6 hundredths.", work=fr("The number is {B}"), a="0.56"),
        dict(wide=True, prompt="What is the value of the 4 in 8.04?", work=fr("The value is {B}"), a="0.04 (4 hundredths)"),
    ],
)

# ---------- Guide D (Y5 Spr B3 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 3 · Step 1 · Decimals up to 2 decimal places"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Numbers with tenths and hundredths are read by column: “There are 4 ones, 0 tenths and 6 hundredths. The number is 4.06.”</p>
<div class="dnm"><b>Do not miss:</b> 1 whole = 10 tenths = 100 hundredths. An empty tenths column needs a 0 placeholder (7.02, not 7.2). Read 1.35 as “one point three five”.</div>
<h4>Key model</h4><p>A hundred square as 1 whole (a column is 1 tenth, a square is 1 hundredth) and a Ones / Tenths / Hundredths chart with counters.</p>
<h4>Avoid</h4><p>“One point thirty-five”. Saying “tens” for “tenths”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply facts (fluency), fraction × whole number (last week), 3-digit × 1-digit (last month), column subtraction (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>3 tenths of a bar shaded: 3 out of 10.</li><li>10 tenths = 1 whole.</li><li>7 tenths = 0.7.</li></ul>
<div class="dnm"><b>Gate:</b> if tenths as a fraction and as a decimal are not secure, start with the tenths bar and counters before hundredths.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>tenths</b> = 1 whole split into 10 equal parts</li><li><b>hundredths</b> = 1 whole split into 100 equal parts</li><li><b>decimal point</b> = the dot after the ones</li></ul>
<h4>Teacher words</h4><ul><li>“How many tenths make 1 whole? How many hundredths make 1 tenth?”</li><li>“Which column is the digit in? So what is its value?”</li></ul>
<h4>Routine</h4><p>Count the ones → the tenths → the hundredths → write the digits in the columns → put the decimal point after the ones → read it back digit by digit.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Hundred square: 35 hundredths = 3 tenths and 5 hundredths = 0.35.</li><li>Chart 4.06: an empty tenths column gets a 0.</li></ol>
<h4>Watch for</h4><ul><li><b>4.6 for 4.06:</b> “Is the tenths column empty? Write 0 to hold it.”</li><li><b>“Point thirty-five”:</b> “Say each digit after the point: three five.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A makes the number with counters. B says the stem “There are ___ ones, ___ tenths and ___ hundredths.” Swap.</p>
<h4>Watch for</h4><ul><li><b>0.83 = 7 tenths and 3 hundredths:</b> “You took 1 tenth away. Where did it go? It is 10 hundredths: 0.13.”</li></ul>
<h4>If stuck</h4><p>Exchange a real 0.1 counter for 10 counters of 0.01 on the chart.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Charts, counters and hundred squares on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: read and write numbers from the chart and the number line. Leave the digit cards and Huan (★★★) until reading is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>0 ones, 5 tenths, 6 hundredths = 0.56: reads a chart into a number.</li><li>The 4 in 8.04 is 0.04: value by column.</li></ul>
<h4>Show call</h4><p>Show Tiny's “7 ones and 2 hundredths is 7.2.” “True or false? How do you know?” (False: 7.02.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ ones, ___ tenths and ___ hundredths. The number is ___.” “The value of the digit ___ in ___ is ___.”</p><h4>Support</h4><p>Ones / Tenths / Hundredths chart, place value counters (1, 0.1, 0.01), hundred squares.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for box 1; fraction bars for box 2; place value counters for box 3; grid paper for box 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: tenths, hundredths and decimal point.",
                       point="1 whole splits into 10 tenths; 1 tenth splits into 10 hundredths. The column shows the value of a digit.",
                       ell="Say “tenths” and “tens” slowly: “ten-THS”. Point to a column of the hundred square: “1 tenth”; a square: “1 hundredth”.",
                       student="“There are 3 ones, 1 tenth and 4 hundredths. The number is 3.14.” Choral, partner, alone.",
                       tier2="A hundred square to fold or cover: 1 column is 1 tenth, 1 square is 1 hundredth.",
                       watch="Saying “three point fourteen”. Response: “After the point we say each digit: three point one four.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we name the shaded fraction.", point="The bar has 10 equal parts; 3 are shaded: 3 tenths.",
        say="“How many equal parts? How many shaded?”", ell="Frame: “3 out of 10 parts are shaded.”", tier2="Count the parts with a finger.",
        watch="Writing 3 over 7 (shaded over not shaded). Response: “The bottom number is all the parts: 10.”", tools=[{"k": "fractionbar", "den": 10, "shaded": 3}]),
    _gd(intro="In this problem we find how many tenths make 1 whole.", point="10 tenths fill the whole bar: 10 tenths = 1.",
        say="“Count the tenths in the whole bar.”", ell="Frame: “10 tenths make 1 whole.”", tier2="Count 10 tenth-counters onto a whole bar.",
        watch="Writing 10. Response: “10 tenths is 1 whole bar.”", tools=[{"k": "fractionbar", "den": 10, "shaded": 10}]),
    _gd(intro="In this problem we write 7 tenths as a decimal.", point="7 tenths = 0.7: the 7 goes in the tenths column after the point.",
        say="“No ones. 7 tenths.”", ell="Frame: “7 tenths is zero point seven.”", tier2="Place 7 tenth-counters on the chart.",
        watch="Writing 0.07 or 7.0. Response: “Which column is tenths? The first after the point.”",
        stuck="Gate: if tenths are not secure, teach the tenths bar first.", tools=[PV("0.7")]),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we read a hundred square.", point="1 column is 1 tenth; 1 square is 1 hundredth. 3 columns and 5 squares = 0.35.",
        steps="1. Count the full columns: 3 tenths. 2. Count the extra squares: 5 hundredths. 3. Write 0.35.",
        say="“A full column is 10 hundredths. That is 1 tenth.”", student="“There are 3 tenths and 5 hundredths. The number is 0.35.”",
        ell="Point to a column: “tenth”. Point to a square: “hundredth”. Students echo.", tier2="Cover the shaded part column by column.",
        watch="Writing 0.53 or 35. Response: “Tenths first, then hundredths, after the point.”", tools=[DG(35)]),
    _gd(intro="In this problem we write the number from the chart.", point="4 ones, 0 tenths, 6 hundredths: the empty tenths column needs a 0. 4.06.",
        steps="1. Count each column. 2. Write a digit for each column, 0 if empty. 3. Put the point after the ones.",
        say="“The tenths column is empty. What do we write?”", student="“There are 4 ones, 0 tenths and 6 hundredths. The number is 4.06.”",
        ell="Teach “placeholder”: the 0 holds the place.", tier2="Write the digits in a blank chart under the counters.",
        watch="Writing 4.6. Response: “4.6 has 6 tenths. Where are our 6 counters?”", tools=[PV("4.06")]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we partition 0.83.", point="0.83 is 8 tenths and 3 hundredths: 80 hundredths and 3 hundredths.", say="“What are the tenths worth? The hundredths?”",
        ell="Frame: “0.83 is ___ tenths and ___ hundredths.”", tier2="Move the counters into 2 groups.",
        watch="Writing 30. Response: “Count the hundredths counters: 3.”", tools=[PV("0.83")]),
    _gd(intro="In this problem we partition 0.83 another way.", point="Take 1 tenth from 8 tenths and change it to 10 hundredths: 7 tenths and 13 hundredths.",
        say="“We only have 7 tenths. Where did the other tenth go?”", ell="Frame: “1 tenth is 10 hundredths.”",
        tier2="Exchange a real 0.1 counter for 10 counters of 0.01.", watch="Writing 3. Response: “Check: 7 tenths and 3 hundredths is 0.73, not 0.83.”",
        tools=[DG(83)]),
    _gd(intro="In this problem we check Tiny's number.", point="7 ones, 0 tenths, 2 hundredths is 7.02. 7.2 has 2 tenths.",
        say="“Where is the 2 in 7.2?”", student="“Tiny is not right. The number is 7.02.”", ell="Frame: “Tiny is not right because ___.”",
        tier2="Build 7.2 and 7.02 on 2 charts.", watch="Agreeing with Tiny. Response: “Read the columns: tenths first.”", tools=[PV("7.02")]),
    _gd(intro="In this problem we find 5 in the tenths.", point="The tenths column is the first one after the point: 5.3.", say="“Find the point. Look one place right.”",
        ell="Read each choice: “fifty-three, five point three ...”.", tier2="Write each number in a chart.",
        watch="Circling 0.53 or 0.35. Response: “Which column is the 5 in? Tenths is first after the point.”", tools=[PV("5.3")]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we write the number on the chart.", point="★ 0 ones, 2 tenths, 3 hundredths = 0.23.",
        steps="1. Count each column. 2. Write 0 for the ones. 3. Put the point after the 0. 4. Write 2 then 3.",
        tell="“No ones? Write 0 before the point.”", ell="Frame: “There are ___ ones, ___ tenths and ___ hundredths.”",
        tier2="Counters on a real chart.", watch="Writing .23 or 23. Response: “Show the 0 ones and the point.”", tools=[PV("0.23")]),
    _gd(intro="In this problem we write the shaded part as a decimal.", point="★ 8 squares = 8 hundredths = 0.08 (0 tenths).",
        steps="1. Full columns? 0, so 0 tenths. 2. Count squares: 8 hundredths. 3. Write 0.08.",
        tell="“No full column means 0 tenths.”", ell="Frame: “8 hundredths is zero point zero eight.”", tier2="Count the squares with a pencil.",
        watch="Writing 0.8. Response: “0.8 is 8 columns. We have 8 squares.”", tools=[DG(8)]),
    _gd(intro="In this problem we add tenths and hundredths.", point="★ 3 tenths and 5 hundredths = 0.35; 8 tenths and 6 hundredths = 0.86.",
        steps="1. Say the value of each part. 2. Put each digit in its column. 3. Read the number.",
        tell="“Look at the column of each digit, not the order.”", ell="Frame: “___ tenths and ___ hundredths is ___.”",
        tier2="Counters on a chart for each part.", watch="Writing 0.68 for 6 hundredths and 8 tenths. Response: “Which part is tenths?”", tools=[PV("0.86")]),
    _gd(intro="In this problem we find the value of the 4.", point="★★ The column gives the value: 4 ones, 4 hundredths, 4 tens.",
        steps="1. Find the 4. 2. Name its column. 3. Write its value.", tell="“Find the point first. Then count the columns.”",
        ell="Frame: “The value of the 4 in ___ is ___.”", tier2="Write each number in a chart with T, O, t, h.",
        watch="Writing 4 for 8.04. Response: “The 4 is 2 places after the point: hundredths.”", tools=[{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "42.03"}]),
    _gd(intro="In this problem we mark decimals on a number line.", point="★★ Each mark is 1 tenth. Hundredths sit between the marks: 0.53 is a little past 0.5.",
        steps="1. Read the tenths on the line. 2. Find the tenth before the number. 3. Hundredths: go a little further (0.05 is halfway). 4. Dot and letter.",
        tell="“0.02 is very close to 0. 0.86 is close to 0.9.”", ell="Frame: “0.53 is between 0.5 and 0.6.”",
        tier2="Mark the tenth first, then nudge on. Use a hundred square beside the line.",
        watch="Putting 0.02 at 0.2. Response: “0.2 is 2 tenths. 0.02 is only 2 hundredths.”", tools=[NL]),
    _gd(intro="In this problem we check if each equation is true.", point="★★ 0.5 = 0.50 (5 tenths = 50 hundredths). 3 tenths is 0.3, not 0.03.",
        steps="1. Read one line. 2. Put both sides on a chart. 3. Same: True. Not the same: False.", tell="“A 0 at the end does not change the value.”",
        ell="Teach True = right, False = not right.", tier2="Shade both sides on hundred squares.",
        watch="Calling 0.5 = 0.50 false. Response: “Shade both. Same amount?”", tools=[DG(50)]),
    _gd(intro="In this problem we make the greatest and smallest numbers.", point="★★★ Greatest: biggest digit in the ones: 5.20. Smallest: 0 in the ones: 0.25.",
        steps="1. Draw a chart: O . t h. 2. Greatest: 5, then 2, then 0. 3. Smallest: 0, then 2, then 5.",
        tell="“The ones column matters most.”", ell="Frame: “The greatest number is ___ because ___.”", tier2="Move real digit cards on a chart.",
        watch="Writing 5.02 as greatest. Response: “Compare the tenths: 2 tenths or 0 tenths?”", reveals="Uses place value to order. Skip if overloaded."),
    _gd(intro="In this problem we check Huan and explain.", point="★★★ The 6 in 4.06 is in the hundredths: 6 hundredths, 0 tenths.",
        steps="1. Write 4.06 in a chart. 2. Find the 6. 3. Name its column. 4. Write why Huan is not right.",
        tell="“Look at the column, not the order of the digits.”", ell="Frame: “Huan is not right because the 6 is in the ___.”",
        tier2="Counters on a chart.", watch="Agreeing with Huan. Response: “What is in the tenths column?”", reveals="Values digits by column."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write a number from its parts.", point="0 ones, 5 tenths, 6 hundredths = 0.56.", reveals="Reads place value into a number.",
        ell="Read it aloud.", tier2="Allow a chart.", watch="Writing 56 or 5.6. Note it; reteach the columns."),
    _gd(intro="In this problem we find the value of a digit.", point="The 4 in 8.04 is 4 hundredths = 0.04.", reveals="Values a digit by its column.",
        ell="Read it aloud. Point to the box.", tier2="Allow a chart.", watch="Writing 4 tenths. Note it; reteach the placeholder 0."),
]): p["guide"] = g
L["youdo"].insert(3, L["youdo"].pop(4))  # the number line (CCSS test type) is the first ★★, so it stays on the sheet
big_boxes(L)
finish(L)
