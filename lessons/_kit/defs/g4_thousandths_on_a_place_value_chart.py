"""G4 · Thousandths on a place value chart.
Sources: WRM Y5 Spring Block 3 (Decimals and percentages) Step 7 teaching slides, worksheet, TA pre-teach and its
Guide D teaching guide. Pictures are redrawn: a Ones / Tenths / Hundredths / Thousandths chart with labeled counters
(1, 0.1, 0.01, 0.001), an empty chart to draw counters in, a chart to write digits in, digit cards.
Test formats: circle all that apply, true / false with Explain why.
Built by year batch yb42 in the new design (warm4, intros, tools, calc cells, test formats)."""
from defs._yb42 import (_gd, fr, frs, big, calc, Wm, lines, yes_no, tf_rows, choices, sf, warm_guide,
                        big_boxes, finish)
from defs._yb42_dec import pvd, pvrows
import svg

PV = lambda d: {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": d}

L = dict(
    id="G4_Thousandths_on_a_place_value_chart", warm_h=40, check_h=46,
    tools=["pvchart", "decimalgrid", "numberline", "counters", "grid"],
    grade="Grade 4",
    title="Thousandths on a place value chart",
    ican="I can show and read numbers with thousandths on a place value chart.",
    ccss="4.NBT.A.1, 5.NBT.A.3",
    wrm="WRM Year 5 · Spring Block 3 · Step 7",
    student_intro="In this lesson we will show numbers with thousandths on a place value chart.",
    warm4=[
        calc("7 × 8 =", "56", "Multiply", "fluency"),
        Wm(f'Write {sf(3, 100)} as a decimal.{big("{B}")}', "0.03", "Write 3 hundredths as a decimal.", "Decimals", "last week"),
        Wm(f'Find {sf(2, 5)} of 30.{big("{B}")}', "12", "Find 2 fifths of 30.", "Fractions", "last month"),
        calc("4,000 − 1,365 =", "2,635", "Subtract", "last term"),
    ],
    prereq=[
        dict(q=f'What number is this?{pvd([0, 4, 2], cols=("O", "t", "h"), cw=90, r=13)}{big("{B}")}', a="0.42", slide="What number is on the chart?"),
        dict(q=big("1 tenth = {B} hundredths"), a="10", slide="1 tenth = ___ hundredths"),
        dict(q=f'What is the 7 worth<br>in 3.07?{big("{B}")}', a="0.07", slide="What is the 7 worth in 3.07?"),
    ],
    intro=dict(
        vocab=[("thousandth", "1 of 1,000 equal parts: 0.001"), ("column", "each place on the chart"),
               ("partition", "split a number into parts")],
        svg=pvd([1, 2, 4, 6], cw=100, r=19),
        rule="The thousandths column is on the right of the hundredths. 10 thousandths = 1 hundredth. An empty column gets a 0.",
        stem="There are ___ ones, ___ tenths, ___ hundredths and ___ thousandths. The number is ___.",
    ),
    ido=[
        dict(prompt="Write the number on the chart.", svg=pvd([1, 2, 4, 6], cw=100, r=19), work=fr("The number is {B}"),
             a="1.246 (1 one, 2 tenths, 4 hundredths, 6 thousandths)"),
        dict(prompt="Write the number. Look at the empty column.", svg=pvd([3, 1, 0, 2], cw=100, r=19), work=fr("The number is {B}"),
             a="3.102 (0 hundredths)"),
    ],
    wedo=[
        dict(prompt="Count the thousandths. Complete.", svg=pvd([0, 0, 0, 10], cw=100, r=19, per=5),
             work=frs("10 thousandths = {B} hundredth", "The number is {B}"), a="1. 0.01 (or 0.010)."),
        dict(prompt="Partition 0.016. Complete.", work=frs("0.016 = 0.01 + {B}", "0.016 = {B} thousandths"), a="0.006. 16 thousandths."),
        dict(prompt="Tiny writes 45 thousandths as 0.0045. Is Tiny right?", svg=svg.speech("Tiny", "45 thousandths|is 0.0045", 170),
             work=yes_no() + fr("The number is {B}"), a="No. 0.045 (4 hundredths and 5 thousandths)."),
        dict(prompt="Draw counters to show 0.508.", svg=pvd(["", "", "", ""], mode="blank", cw=100), work="",
             a="5 counters of 0.1, 0 counters of 0.01, 8 counters of 0.001"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the number on the chart.", svg=pvd([0, 2, 5, 3], cw=100, r=19), work=fr("The number is {B}"), a="0.253"),
        dict(stars=1, prompt="Write the number: 5 tenths and 7 thousandths.", work=fr("The number is {B}"), a="0.507"),
        dict(stars=1, prompt="Write 1.057 in the chart. One digit in each column.", svg=pvrows([], blank_rows=1, cw=100), work="",
             a="Ones 1, tenths 0, hundredths 5, thousandths 7"),
        dict(stars=2, prompt="Partition 0.235 in 2 ways. Complete.", work=frs("0.235 = 0.2 + 0.03 + {B}", "0.235 = 0.2 + {B} + 0.015"),
             a="0.005. 0.02."),
        dict(stars=2, prompt="Circle all the numbers with 4 thousandths.", work=choices(["0.004", "0.4", "1.024", "0.040", "3.104"]),
             a="0.004, 1.024 and 3.104"),
        dict(stars=2, prompt="Write the value of the 6 in each number.", work=frs("0.006: {B}", "2.165: {B}", "6.34: {B}"),
             a="0.006 (6 thousandths). 0.06 (6 hundredths). 6 (6 ones)."),
        dict(stars=3, prompt="Use the cards 0, 4, 7 and 2 once each. Make numbers with 3 decimal places.",
             svg=svg.digit_cards(["0", "4", "7", "2"], w=60, h=78), work=frs("The greatest number is {B}", "The smallest number is {B}"),
             a="7.420. 0.247."),
        dict(stars=3, prompt="Circle True or False. Then explain why.", wide=True,
             work=tf_rows("0.4 = 0.400", "0.4 = 0.004") + lines(1),
             a="True. False. 0.4 is 4 tenths = 400 thousandths. 0.004 is only 4 thousandths."),
    ],
    exit=[
        dict(wide=True, prompt="Write the number: 6 tenths and 3 thousandths.", work=fr("The number is {B}"), a="0.603"),
        dict(wide=True, prompt="Partition 0.348 in 2 ways. Complete.", work=frs("0.348 = 0.3 + {B} + {B}", "0.348 = 0.3 + 0.03 + {B}"),
             a="0.04 + 0.008. 0.018."),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 3 · Step 7 · Thousandths on a place value chart"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The thousandths column sits on the right of the hundredths: “There are ___ ones, ___ tenths, ___ hundredths and ___ thousandths.”</p>
<div class="dnm"><b>Do not miss:</b> 10 thousandths = 1 hundredth. An empty column needs a 0 (5 tenths and 7 thousandths = 0.507, not 0.57).</div>
<h4>Key model</h4><p>A place value chart (Ones, Tenths, Hundredths, Thousandths) with counters 1, 0.1, 0.01 and 0.001.</p>
<h4>Avoid</h4><p>Comparing or ordering decimals (next lesson). The rule “1,000 has 3 zeros, so write 3 zeros first” (0.0045 for 45 thousandths).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply facts (fluency), hundredths as decimals (last week), fraction of an amount (last month), subtract across zeros (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>The chart shows 0.42.</li><li>1 tenth = 10 hundredths.</li><li>The 7 in 3.07 is 0.07.</li></ul>
<div class="dnm"><b>Gate:</b> if students think 0.2 is less than 0.15, stop: build 0.2 = 0.20 on the chart first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>thousandth</b> = 1 of 1,000 equal parts: 0.001</li><li><b>column</b> = each place on the chart</li><li><b>partition</b> = split a number into parts</li></ul>
<h4>Teacher words</h4><ul><li>“How many thousandths make 1 hundredth?”</li><li>“What do you write when a column is empty?”</li></ul>
<h4>Routine</h4><p>Build it on the chart → count each column → write one digit per column → 0 for an empty column → read it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read 1.246 column by column.</li><li>3.102: the hundredths column is empty, so write 0.</li></ol>
<h4>Watch for</h4><ul><li><b>3.12 for 3.102:</b> “Nothing in the hundredths. What holds the place?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A exchanges ten 0.001 counters for one 0.01 counter. B says “10 thousandths = 1 hundredth.” Swap.</p>
<h4>Watch for</h4><ul><li><b>0.0045 for 45 thousandths:</b> “Put 45 thousandths on the chart: 4 hundredths and 5 thousandths. 0.045.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Charts and counters on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: read a chart, write numbers with an empty column. Leave the digit cards (★★★) until reading is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>6 tenths and 3 thousandths = 0.603: placeholder zero.</li><li>0.348 partitioned 2 ways: flexible partitioning.</li></ul>
<h4>Show call</h4><p>Show Tiny's “45 thousandths is 0.0045.” “Do you agree? Explain.” (No: 0.045.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ ones, ___ tenths, ___ hundredths and ___ thousandths.” “The column is empty, so I write a 0.”</p><h4>Support</h4><p>Place value chart to thousandths, counters (1, 0.1, 0.01, 0.001).</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for box 1; place value chart for box 2; bar model for box 3; place value counters for box 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: thousandth, column and partition.",
                       point="Each column is worth 10 of the column on its right: 10 thousandths make 1 hundredth.",
                       ell="Say “thousandth” and “thousand” slowly with the value: “one thousandth, zero point zero zero one.”",
                       student="“There are 1 one, 2 tenths, 4 hundredths and 6 thousandths. The number is 1.246.”",
                       tier2="Exchange ten 0.001 counters for one 0.01 counter on a real chart.",
                       watch="Mixing up thousandths and thousands. Response: “Thousandths are after the point. They are tiny parts.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we read a chart.", point="0 ones, 4 tenths, 2 hundredths = 0.42.", say="“Count each column.”",
        ell="Frame: “There are ___ tenths and ___ hundredths.”", tier2="Touch and count each counter.",
        watch="Writing 42. Response: “Where is the point? 0 ones first.”", tools=[{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.42"}]),
    _gd(intro="In this problem we exchange a tenth.", point="1 tenth splits into 10 hundredths.", say="“How many hundredths make 1 tenth?”",
        ell="Frame: “1 tenth is 10 hundredths.”", tier2="Exchange a 0.1 counter for ten 0.01 counters.",
        watch="Writing 100. Response: “Look at a hundred square: 1 column is 10 squares.”", tools=[{"k": "decimalgrid", "shaded": 10}]),
    _gd(intro="In this problem we find the value of a digit.", point="The 7 in 3.07 is in the hundredths column: 0.07.", say="“Which column is the 7 in?”",
        ell="Frame: “The 7 is worth ___.”", tier2="Write 3.07 in a chart.", watch="Saying 7 tenths. Response: “The 0 holds the tenths.”",
        stuck="Gate: if 0.2 &lt; 0.15 comes up, build both on the chart before thousandths.", tools=[PV("3.07")]),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we read a chart to thousandths.", point="1 one, 2 tenths, 4 hundredths, 6 thousandths = 1.246.",
        steps="1. Count each column. 2. Write one digit for each column. 3. Put the point after the ones.",
        say="“The new column is thousandths. It is on the right of hundredths.”", student="“There are 1 one, 2 tenths, 4 hundredths and 6 thousandths.”",
        ell="Point to each heading; students echo the column name.", tier2="Write the digit under each column as you count.",
        watch="Writing 1246. Response: “Where does the point go? After the ones.”", tools=[PV("1.246")]),
    _gd(intro="In this problem we write a number with an empty column.", point="3 ones, 1 tenth, 0 hundredths, 2 thousandths = 3.102. The 0 holds the place.",
        steps="1. Count each column. 2. Empty column: write 0. 3. Read it back.",
        say="“There are no counters in the hundredths. What do we write?”", student="“The column is empty, so I write a 0.”",
        ell="Teach “empty” with a gesture: open hands.", tier2="Put a 0 card in the empty column.",
        watch="Writing 3.12. Response: “3.12 has 2 hundredths. Where are our hundredths?”", tools=[PV("3.102")]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we exchange thousandths.", point="10 thousandths = 1 hundredth, so the chart shows 0.010 = 0.01.",
        say="“We have 10 thousandths. Can we exchange?”", ell="Frame: “10 thousandths make 1 hundredth.”",
        tier2="Exchange ten 0.001 counters for one 0.01 counter.", watch="Writing 0.10. Response: “Exchange to the next column only: hundredths.”", tools=[PV("0.010")]),
    _gd(intro="In this problem we partition 0.016.", point="0.016 = 0.01 + 0.006, and 1 hundredth = 10 thousandths, so 0.016 is 16 thousandths.",
        say="“How many thousandths is 1 hundredth?”", ell="Frame: “0.016 is ___ thousandths.”", tier2="Exchange the 0.01 counter and count all the thousandths.",
        watch="Writing 0.6. Response: “6 thousandths is 0.006.”", tools=[PV("0.016")]),
    _gd(intro="In this problem we check Tiny's number.", point="45 thousandths = 4 hundredths and 5 thousandths = 0.045. The last digit is in the thousandths.",
        say="“Put 45 thousandths on the chart. Which columns?”", student="“Tiny is not right. 45 thousandths is 0.045.”",
        ell="Frame: “Tiny is not right because ___.”", tier2="Exchange 40 thousandths for 4 hundredths.",
        watch="Agreeing with Tiny. Response: “Read 0.0045: the 5 is in the fourth place. Is that thousandths?”", tools=[PV("0.045")]),
    _gd(intro="In this problem we draw counters for 0.508.", point="5 tenths, 0 hundredths, 8 thousandths: the hundredths column stays empty.",
        say="“What goes in the hundredths?”", ell="Frame: “I draw ___ counters in the ___ column.”", tier2="Place real counters, then draw them.",
        watch="Drawing 8 hundredths. Response: “Which column is the 8 in?”", tools=[PV("0.508")]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we write the number on the chart.", point="★ 2 tenths, 5 hundredths, 3 thousandths = 0.253.",
        steps="1. Count each column. 2. Write 0 ones and the point. 3. Write 2, 5, 3.", tell="“One digit for each column.”",
        ell="Frame: “There are ___ tenths, ___ hundredths and ___ thousandths.”", tier2="Counters on a real chart.",
        watch="Writing 253. Response: “Show the 0 ones and the point.”", tools=[PV("0.253")]),
    _gd(intro="In this problem we write a number from words.", point="★ 5 tenths, 0 hundredths, 7 thousandths = 0.507.",
        steps="1. Draw the chart. 2. Put 5 in tenths, 7 in thousandths. 3. Write 0 in the empty column.",
        tell="“Look out: is a column empty?”", ell="Read it aloud, pointing to each column.", tier2="Build it with counters.",
        watch="Writing 0.57. Response: “0.57 has 7 hundredths. We need 7 thousandths.”", tools=[PV("0.507")]),
    _gd(intro="In this problem we write digits in the chart.", point="★ 1.057: 1 one, 0 tenths, 5 hundredths, 7 thousandths.",
        steps="1. Find the point. 2. The digit before it goes in Ones. 3. Write the digits after it in order.",
        tell="“The 0 goes in the chart too.”", ell="Frame: “The ___ goes in the ___ column.”", tier2="Say each column name as you write.",
        watch="Leaving tenths empty. Response: “0 is a digit. Write it.”", tools=[PV("1.057")]),
    _gd(intro="In this problem we partition 0.235 in 2 ways.", point="★★ 0.2 + 0.03 + 0.005. Change 1 hundredth into 10 thousandths: 0.2 + 0.02 + 0.015.",
        steps="1. Partition by column. 2. Then take 1 hundredth away. 3. Add 10 thousandths to the 5.",
        tell="“Check: add your parts. Is it 0.235?”", ell="Frame: “0.235 = ___ + ___ + ___.”", tier2="Exchange a 0.01 counter for ten 0.001 counters.",
        watch="Writing 0.03 again in line 2. Response: “Add 0.2 + 0.03 + 0.015. Is it 0.235?”", tools=[PV("0.235")]),
    _gd(intro="In this problem we circle all the numbers with 4 thousandths.", point="★★ The 4 must be in the third place after the point: 0.004, 1.024, 3.104.",
        steps="1. Read one number. 2. Find the third place after the point. 3. Is it 4? Circle it.", tell="“There can be more than one answer.”",
        ell="Teach “circle all”: there may be 2 or 3.", tier2="Write each number in a chart.",
        watch="Circling 0.040. Response: “Which column is the 4 in? Hundredths.”", tools=[PV("1.024")]),
    _gd(intro="In this problem we find the value of the 6.", point="★★ The column gives the value: 0.006, 0.06, 6.",
        steps="1. Find the 6. 2. Name its column. 3. Write its value.", tell="“Find the point first. Then count the places.”",
        ell="Frame: “The 6 in ___ is worth ___.”", tier2="Write each number in a chart.",
        watch="Writing 6 every time. Response: “Which column? Then what is it worth?”", tools=[PV("2.165")]),
    _gd(intro="In this problem we make the greatest and smallest numbers.", point="★★★ Greatest: the biggest digit in the ones: 7.420. Smallest: 0 in the ones: 0.247.",
        steps="1. Draw a chart O . t h th. 2. Greatest: biggest digits first. 3. Smallest: smallest digits first.",
        tell="“The ones column is worth the most.”", ell="Frame: “The greatest number is ___ because ___.”", tier2="Move real digit cards on a chart.",
        watch="Writing 0.247 as greatest. Response: “Which column is worth most?”", reveals="Uses place value to build numbers. Skip if overloaded."),
    _gd(intro="In this problem we check 2 statements and explain.", point="★★★ 0.4 = 0.400: 4 tenths = 400 thousandths. 0.004 is only 4 thousandths.",
        steps="1. Write each number in a chart. 2. Same value: True. 3. Write why.", tell="“Zeros at the end do not change the value.”",
        ell="Frame: “It is ___ because ___.”", tier2="Build 0.4 and 0.004 with counters.",
        watch="Saying 0.4 = 0.004. Response: “Which column is the 4 in each one?”", reveals="Understands placeholder and trailing zeros."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write a number from words.", point="6 tenths, 0 hundredths, 3 thousandths = 0.603.", reveals="Placeholder zero in an empty column.",
        ell="Read it aloud.", tier2="Allow a chart.", watch="Writing 0.63. Note it; reteach the empty column."),
    _gd(intro="In this problem we partition 0.348 in 2 ways.", point="0.3 + 0.04 + 0.008, or 0.3 + 0.03 + 0.018.", reveals="Flexible partitioning to 3 places.",
        ell="Read it aloud. Point to the boxes.", tier2="Allow counters.", watch="Writing 0.008 in line 2. Note it; reteach the exchange."),
]): p["guide"] = g
big_boxes(L)
finish(L)
