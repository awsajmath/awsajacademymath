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
    ican="I can read, write and break apart numbers with tenths and hundredths.",
    ccss="4.NF.C.6",
    wrm="WRM Year 5 · Spring Block 3 · Step 1",
    student_intro="In this lesson we will read and write numbers with tenths and hundredths.",
    warm4=[
        calc("8 × 7 =", "56", "Multiply", "fluency"),
        Wm(f'Write &lt;, &gt; or =.{big(sf(1, 3) + " {B} " + sf(1, 5))}', "&gt; (1 third is bigger than 1 fifth)", "Write <, > or =: 1 third ___ 1 fifth", "Fractions", "last week"),
        calc("35 × 4 =", "140", "Multiply", "last month"),
        calc("406 − 258 =", "148", "Subtract", "last term"),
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
        dict(prompt="Break apart 0.83 another way. Complete.", work=frs("83 hundredths = 70 hundredths + {B} hundredths", "0.83 = 7 tenths and {B} hundredths"),
             a="13. 13 hundredths."),
        dict(prompt="Asma says: “7 ones and 2 hundredths is 7.2.” Is Asma right?", svg=svg.speech("Asma", "7 ones and 2 hundredths is 7.2", 300),
             work=yes_no() + fr("The number is {B}"), a="No. There are 0 tenths: 7.02."),
        dict(prompt="Which number has 5 in the tenths? Circle it.", work=mc(["53", "5.3", "0.53", "0.35"]), a="c) 0.53"),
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
        dict(stars=3, prompt="Hamad says: “5.08 has 8 tenths.” Is Hamad right? Explain.", work=yes_no() + lines(1),
             a="No. The 8 is in the hundredths column: 8 hundredths. 5.08 has 0 tenths."),
    ],
    exit=[
        dict(wide=True, prompt="Write the number: 0 ones, 5 tenths and 6 hundredths.", work=fr("The number is {B}"), a="0.56"),
        dict(wide=True, prompt="What is the value of the 7 in 3.07?", work=fr("The value is {B}"), a="0.07 (7 hundredths)"),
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply facts (fluency), compare unit fractions (last week), 2-digit × 1-digit (last month), column subtraction (last term).</p>""",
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
<h4>Skip if overloaded</h4><p>Protect: read and write numbers from the chart and the number line. Leave the digit cards and Hamad (★★★) until reading is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>0 ones, 5 tenths, 6 hundredths = 0.56: reads a chart into a number.</li><li>The 7 in 3.07 is 0.07: value by column.</li></ul>
<h4>Show call</h4><p>Show Asma's “7 ones and 2 hundredths is 7.2.” “True or false? How do you know?” (False: 7.02.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ ones, ___ tenths and ___ hundredths. The number is ___.” “The value of the digit ___ in ___ is ___.”</p><h4>Support</h4><p>Ones / Tenths / Hundredths chart, place value counters (1, 0.1, 0.01), hundred squares.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for box 1; fraction strips for box 2; place value counters for box 3; grid paper for box 4.")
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
    _gd(intro="In this problem we break apart 0.83.", point="0.83 is 8 tenths and 3 hundredths: 80 hundredths and 3 hundredths.", say="“What are the tenths worth? The hundredths?”",
        ell="Frame: “0.83 is ___ tenths and ___ hundredths.”", tier2="Move the counters into 2 groups.",
        watch="Writing 30. Response: “Count the hundredths counters: 3.”", tools=[PV("0.83")]),
    _gd(intro="In this problem we break apart 0.83 another way.", point="Take 1 tenth from 8 tenths and change it to 10 hundredths: 7 tenths and 13 hundredths.",
        say="“We only have 7 tenths. Where did the other tenth go?”", ell="Frame: “1 tenth is 10 hundredths.”",
        tier2="Exchange a real 0.1 counter for 10 counters of 0.01.", watch="Writing 3. Response: “Check: 7 tenths and 3 hundredths is 0.73, not 0.83.”",
        tools=[DG(83)]),
    _gd(intro="In this problem we check Asma's number.", point="7 ones, 0 tenths, 2 hundredths is 7.02. 7.2 has 2 tenths.",
        say="“Where is the 2 in 7.2?”", student="“Asma is not right. The number is 7.02.”", ell="Frame: “Asma is not right because ___.”",
        tier2="Build 7.2 and 7.02 on 2 charts.", watch="Agreeing with Asma. Response: “Read the columns: tenths first.”", tools=[PV("7.02")]),
    _gd(intro="In this problem we find 5 in the tenths.", point="The tenths column is the first one after the point: 0.53.", say="“Find the point. Look one place right.”",
        ell="Read each choice: “fifty-three, five point three ...”.", tier2="Write each number in a chart.",
        watch="Circling 5.3 or 0.35. Response: “Which column is the 5 in? Tenths is first after the point.”", tools=[PV("0.53")]),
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
        watch="Putting 0.02 at 0.2. Response: “0.2 is 2 tenths. 0.02 is only 2 hundredths.”", tools=[{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "marks": [0.4, 0.53, 0.02, 0.86]}]),
    _gd(intro="In this problem we check if each equation is true.", point="★★ 0.5 = 0.50 (5 tenths = 50 hundredths). 3 tenths is 0.3, not 0.03.",
        steps="1. Read one line. 2. Put both sides on a chart. 3. Same: True. Not the same: False.", tell="“A 0 at the end does not change the value.”",
        ell="Teach True = right, False = not right.", tier2="Shade both sides on hundred squares.",
        watch="Calling 0.5 = 0.50 false. Response: “Shade both. Same amount?”", tools=[DG(50)]),
    _gd(intro="In this problem we make the greatest and smallest numbers.", point="★★★ Greatest: biggest digit in the ones: 5.20. Smallest: 0 in the ones: 0.25.",
        steps="1. Draw a chart: O . t h. 2. Greatest: 5, then 2, then 0. 3. Smallest: 0, then 2, then 5.",
        tell="“The ones column matters most.”", ell="Frame: “The greatest number is ___ because ___.”", tier2="Move real digit cards on a chart.",
        watch="Writing 5.02 as greatest. Response: “Compare the tenths: 2 tenths or 0 tenths?”", reveals="Uses place value to order. Skip if overloaded.", tools=[PV("5.20"), PV("0.25")]),
    _gd(intro="In this problem we check Hamad and explain.", point="★★★ The 8 in 5.08 is in the hundredths: 8 hundredths, 0 tenths.",
        steps="1. Write 5.08 in a chart. 2. Find the 8. 3. Name its column. 4. Write why Hamad is not right.",
        tell="“Look at the column, not the order of the digits.”", ell="Frame: “Hamad is not right because the 8 is in the ___.”",
        tier2="Counters on a chart.", watch="Agreeing with Hamad. Response: “What is in the tenths column?”", reveals="Values digits by column.", tools=[PV("5.08")]),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write a number from its parts.", point="0 ones, 5 tenths, 6 hundredths = 0.56.", reveals="Reads place value into a number.",
        ell="Read it aloud.", tier2="Allow a chart.", watch="Writing 56 or 5.6. Note it; reteach the columns.", tools=[PV("0.56")]),
    _gd(intro="In this problem we find the value of a digit.", point="The 7 in 3.07 is 7 hundredths = 0.07: the 0 holds the tenths place.", reveals="Values a digit by its column.",
        ell="Read it aloud. Point to the box.", tier2="Allow a chart.", watch="Writing 0.7 (7 tenths). Note it; reteach the placeholder 0.", tools=[PV("3.07")]),
]): p["guide"] = g
L["youdo"].insert(3, L["youdo"].pop(4))  # the number line (CCSS test type) is the first ★★, so it stays on the sheet

def sup(c, v, say, tools):
    return dict(concrete=c, visual=v, say=say, tools=tools)


CH = "Ones / Tenths / Hundredths chart with place value counters (1, 0.1, 0.01)."
SUP = {
    "prereq": [
        sup(["Fraction strip in 10 parts; cover 3 parts."], ["Draw a bar in 10 parts and shade 3."], "“3 of 10 equal parts is 3 tenths.”", [{"k": "fractionbar", "den": 10, "shaded": 3}]),
        sup(["Lay 10 tenth strips on top of a whole strip: they fill it."], ["Draw a whole bar split into 10; count the parts."], "“10 tenths fill 1 whole.”", [{"k": "fractionbar", "den": 10, "shaded": 10}]),
        sup([CH, "Put 7 tenth counters in the tenths column."], ["Decimal grid: shade 7 columns."], "“7 tenths is 0.7.”", [PV("0.7"), DG(70)]),
    ],
    "ido": [
        sup(["Hundred square: lay 3 strips of 10 and 5 single squares on it."], ["Ring each full column (tenth) and count the extra squares."], "“A full column is 1 tenth. A square is 1 hundredth.”", [DG(35), PV("0.35")]),
        sup([CH, "Put 4 ones and 6 hundredths; leave tenths empty.", "Write a digit under each column: 4, 0, 6."], ["Draw the chart and write 0 in the empty column."], "“The 0 holds the tenths place.”", [PV("4.06")]),
    ],
    "wedo": [
        sup([CH, "Show 0.83; move the 8 tenths to one side and the 3 hundredths to the other."], ["Decimal grid: 8 columns (0.8) and 3 squares (0.03)."], "“0.83 is 0.8 and 0.03.”", [PV("0.83"), DG(83)]),
        sup([CH, "Show 0.83; exchange 1 tenth for 10 hundredths: 7 tenths and 13 hundredths."], ["Decimal grid: 7 columns and 13 squares."], "“1 tenth is 10 hundredths, so the value stays 0.83.”", [PV("0.83"), DG(83)]),
        sup([CH, "Build 7 ones and 2 hundredths; build 7.2 next to it.", "Compare the tenths columns."], ["Draw both charts; write 7.02 and 7.2."], "“7.2 has 2 tenths. Asma had 0 tenths.”", [PV("7.02"), PV("7.2")]),
        sup(["Write each number on a chart.", "Point to the tenths column for each."], ["Draw a chart; ring the tenths digit in each number."], "“Tenths is the first place after the point.”", [PV("5.3"), PV("0.53")]),
    ],
    "youdo": [
        sup([CH, "Copy the counters: 2 tenths, 3 hundredths."], ["Decimal grid: shade 2 columns and 3 squares."], "“No ones: write 0 before the point.”", [PV("0.23"), DG(23)]),
        sup(["Hundred square: put 8 single squares on it."], ["Count the shaded squares: no full column."], "“8 hundredths is 0.08.”", [DG(8), PV("0.08")]),
        sup([CH, "Put 3 tenths and 5 hundredths: read 0.35. Then 8 tenths and 6 hundredths."], ["Decimal grid for each sum."], "“Each digit goes in its own column.”", [PV("0.35"), PV("0.86"), DG(86)]),
        sup(["Number line on the floor 0 to 1 in tenths; stand on 0.5 and step a little on for 0.53."], ["Zoom: draw 0.5 to 0.6 split into 10 hundredths."], "“Find the tenth first, then the hundredths.”", [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "marks": [0.4, 0.53, 0.02, 0.86]}, {"k": "numberline", "from": 0.5, "to": 0.6, "step": 0.01, "decimals": 2, "marks": [0.53]}]),
        sup(["Tens / Ones / Tenths / Hundredths chart: write each number.", "Read the column above the 4."], ["Draw the chart and ring the 4."], "“The column gives the value.”", [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "42.03"}, PV("8.04")]),
        sup(["Decimal grids: shade 0.5 and 0.50; shade 3 tenths and 0.03."], ["Compare the shaded parts."], "“Same shaded amount means equal.”", [DG(50), DG(30)]),
        sup(["Digit cards 0, 2, 5 on a chart O . t h.", "Biggest card in the ones for the greatest; 0 in the ones for the smallest."], ["Write each try in a chart and compare from the left."], "“The ones column matters most.”", [PV("5.20"), PV("0.25")]),
        sup([CH, "Build 5.08: 5 ones, 0 tenths, 8 hundredths."], ["Draw the chart; write 5, 0, 8 in the columns."], "“The 8 is in the hundredths column.”", [PV("5.08")]),
    ],
    "exit": [
        sup([CH, "Put 5 tenths and 6 hundredths."], ["Decimal grid: 5 columns and 6 squares."], "“0 ones, 5 tenths, 6 hundredths is 0.56.”", [PV("0.56"), DG(56)]),
        sup([CH, "Build 3.07; read the column of the 7."], ["Draw the chart; ring the 7."], "“2 places after the point is hundredths.”", [PV("3.07")]),
    ],
}
for sec, lst in SUP.items():
    assert len(lst) == len(L[sec]), (sec, len(lst))
    for p, sp in zip(L[sec], lst):
        p["guide"] = p["guide"] + _gd(support=sp)

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 8 × 7.", steps=["8 × 7 is double 4 × 7.", "4 × 7 = 28.", "28 + 28 = 56."], point="8 sevens is 2 lots of 4 sevens.",
        ell="Frame: “8 × 7 = 56.”", tier2="Multiplication chart: row 8, column 7.", watch="Writing 54. Response: “Double 28.”", tools=[{"k": "multchart", "hit": [8, 7]}],
        support=sup(["8 rows of 7 counters; split after 4 rows."], ["Draw an 8 by 7 array split in half."], "“28 and 28 make 56.”", [{"k": "array", "rows": 8, "cols": 7, "showTotal": True}])),
    _gd(intro="In this box we compare 1 third and 1 fifth.", steps=["Both have 1 part.", "Thirds are bigger parts than fifths.", "Write &gt;."], point="With the same numerator, fewer parts in the whole means bigger parts.",
        ell="Frame: “1 third is greater than 1 fifth.”", tier2="Fraction strips: thirds and fifths.", watch="Writing &lt; because 3 &lt; 5. Response: “Which piece is bigger?”",
        tools=[{"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "fractionbar", "den": 5, "shaded": 1}],
        support=sup(["Fold 2 paper strips: one into 3, one into 5.", "Compare 1 part of each."], ["Draw 2 equal bars in 3 and 5 parts; shade 1 of each."], "“The more parts, the smaller each part.”", [{"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "fractionbar", "den": 5, "shaded": 1}])),
    _gd(intro="In this box we multiply 35 × 4.", steps=["30 × 4 = 120.", "5 × 4 = 20.", "120 + 20 = 140."], point="Split 35 into tens and ones and multiply each part.",
        ell="Frame: “35 × 4 = 140.”", tier2="Place value counters: 4 rows of 3 tens and 5 ones.", watch="Writing 125 (only 30 × 4 + 5). Response: “Multiply the ones too.”", tools=[{"k": "column", "op": "×", "a": 35, "b": 4}],
        support=sup(["Make 35 four times with place value counters: 12 tens and 20 ones.", "Exchange: 14 tens = 140."], ["Area model: 30 + 5 by 4."], "“4 lots of 30 and 4 lots of 5.”", [{"k": "array", "rows": 4, "cols": 35, "split": 30, "showTotal": True}])),
    _gd(intro="In this box we subtract 406 − 258.", steps=["Ones: 6 − 8: exchange; 0 tens, so exchange 1 hundred for 10 tens first.", "16 − 8 = 8; tens 9 − 5 = 4.", "Hundreds 3 − 2 = 1. Answer 148."],
        point="When the tens column is 0, we exchange 1 hundred for 10 tens, then 1 ten for 10 ones. The number stays 406.", ell="Frame: “406 minus 258 is 148.”", tier2="Place value counters.",
        watch="Writing 252 (smaller from bigger). Response: “Top minus bottom: exchange.”", tools=[{"k": "column", "op": "-", "a": 406, "b": 258}],
        support=sup(["Show 406 with counters; exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "Take away 258."], ["Number line: 258 to 406, count up 2, 40, 100, 6."], "“Exchange, do not change the number.”", [{"k": "pvchart", "digits": 406}, {"k": "numberline", "from": 250, "to": 410, "step": 10, "open": True, "jumps": [[258, 260, "2"], [260, 300, "40"], [300, 400, "100"], [400, 406, "6"]]}])),
]

big_boxes(L)
finish(L)


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [8, 7]}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "column", "op": "x", "a": "8", "b": "7"}],
        [{"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 3, "labels": "ends", "marks": [{"at": "1/3"}]}, {"k": "fractionstrips", "dens": [1, 3, 5], "shade": {"3": 1}}],
        [{"k": "column", "op": "×", "a": 35, "b": 4}, {"k": "areamodel", "a": 35, "b": 4, "split": "place"}, {"k": "array", "rows": 4, "cols": 35, "split": 30, "showTotal": True}],
        [{"k": "column", "op": "-", "a": 406, "b": 258}, {"k": "base10", "a": 406, "b": 258, "op": "-"}, {"k": "pvchart", "digits": 406}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 10, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "3/10"}]}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 3}}],
        [{"k": "fractionbar", "den": 10, "shaded": 10}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "10/10"}]}, {"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 10}}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.7"}, {"k": "decimalgrid", "shaded": 70}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.7"]}],
    ],
    "ido": [
        [{"k": "decimalgrid", "shaded": 35}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.35"]}, {"k": "zoomline", "n": "0.35", "from": 0, "to": 1, "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.06"}, {"k": "zoomline", "n": "4.06", "from": 4, "to": 5, "levels": 2}],
    ],
    "wedo": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.83"}, {"k": "decimalgrid", "shaded": 83}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.83"]}],
        [{"k": "decimalgrid", "shaded": 83}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.83"]}, {"k": "zoomline", "n": "0.83", "from": 0, "to": 1, "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "7.02"}, {"k": "zoomline", "n": "7.02", "from": 7, "to": 8, "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "5.3"}, {"k": "decimalgrid", "shaded": 53}, {"k": "zoomline", "n": "5.3", "from": 5, "to": 6, "levels": 1}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.23"}, {"k": "decimalgrid", "shaded": 23}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.23"]}],
        [{"k": "decimalgrid", "shaded": 8}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.08"]}, {"k": "zoomline", "n": "0.08", "from": 0, "to": 1, "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.86"}, {"k": "decimalgrid", "shaded": 86}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.86"]}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "marks": [0.4, 0.53, 0.02, 0.86]}, {"k": "zoomline", "n": "0.53", "from": "0.5", "to": "0.6", "levels": 2}, {"k": "pvchart", "digits": "0.53"}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "42.03"}, {"k": "zoomline", "n": "42.03", "from": 42, "to": 43, "levels": 2}],
        [{"k": "decimalgrid", "shaded": 50}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.5"]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.5"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "5.20"}, {"k": "decimalgrid", "shaded": 25}, {"k": "zoomline", "n": "5.2", "from": 5, "to": 6, "levels": 1}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "5.08"}, {"k": "zoomline", "n": "5.08", "from": 5, "to": 6, "levels": 2}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.56"}, {"k": "decimalgrid", "shaded": 56}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.56"]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.07"}, {"k": "zoomline", "n": "3.07", "from": 3, "to": 4, "levels": 2}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}),
        ([{"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1}, {"k": "fractionbar", "den": 3, "shaded": 1}], {"k": "fractionbar", "den": 3, "shaded": 1}),
        ({"k": "array", "rows": 4, "cols": 35, "split": 30, "showTotal": True}, [{"k": "areamodel", "a": 35, "b": 4, "split": "place"}, {"k": "array", "rows": 4, "cols": 35, "split": 30, "showTotal": True}]),
        ({"k": "pvchart", "digits": 406}, {"k": "numberline", "from": 250, "to": 410, "step": 10, "open": True, "jumps": [[258, 260, "2"], [260, 300, "40"], [300, 400, "100"], [400, 406, "6"]]}),
    ],
    "prereq": [
        ([{"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 3}}, {"k": "fractionbar", "den": 10, "shaded": 3}], {"k": "fractionbar", "den": 10, "shaded": 3}),
        ([{"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 10}}, {"k": "fractionbar", "den": 10, "shaded": 10}], {"k": "fractionbar", "den": 10, "shaded": 10}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.7"}, {"k": "decimalgrid", "shaded": 70}),
    ],
    "ido": [
        ({"k": "decimalgrid", "shaded": 35}, {"k": "decimalgrid", "shaded": 35}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.06"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.06"}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.83"}, {"k": "decimalgrid", "shaded": 83}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.83"}, {"k": "decimalgrid", "shaded": 83}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "7.02"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "7.02"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "5.3"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "5.3"}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.23"}, {"k": "decimalgrid", "shaded": 23}),
        ({"k": "decimalgrid", "shaded": 8}, {"k": "decimalgrid", "shaded": 8}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.35"}, {"k": "decimalgrid", "shaded": 86}),
        ([{"k": "zoomline", "n": "0.53", "from": "0.5", "to": "0.6", "levels": 2}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "marks": [0.4, 0.53, 0.02, 0.86]}], {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "marks": [0.4, 0.53, 0.02, 0.86]}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "42.03"}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "42.03"}),
        ({"k": "decimalgrid", "shaded": 50}, {"k": "decimalgrid", "shaded": 30}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "5.20"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "5.20"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "5.08"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "5.08"}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.56"}, {"k": "decimalgrid", "shaded": 56}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.07"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.07"}),
    ],
})
# ---- end best tools ----
