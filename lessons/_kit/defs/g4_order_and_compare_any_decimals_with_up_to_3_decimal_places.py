"""G4 · Order and compare any decimals with up to 3 decimal places.
Sources: WRM Y5 Spring Block 3 (Decimals and percentages) Step 9 teaching slides, worksheet, TA pre-teach and its
Guide D teaching guide. Pictures are redrawn: numbers lined up in one place value chart with placeholder zeros in red
and the deciding column highlighted, number cards to order.
CCSS test type added (NBT test Q4): write >, < or = with a trailing zero (135.40 and 135.4) and different lengths
(289.68 and 289.7), in You Do and Exit. Test formats: multiple choice, circle all that apply, true / false, Explain.
Built by year batch yb42 in the new design (warm4, intros, tools, calc cells, test formats)."""
from defs._yb42 import (_gd, fr, frs, big, calc, Wm, lines, yes_no, mc, tf_rows, choices, sf, warm_guide, big_boxes, finish)
from defs._yb42_dec import pvrows, cards
import svg

PV = lambda d, cols=None: {"k": "pvchart", "cols": cols or ["O", "t", "h", "th"], "digits": d}

L = dict(
    id="G4_Order_and_compare_any_decimals_with_up_to_3_decimal_places", warm_h=40, check_h=46,
    tools=["pvchart", "numberline", "decimalgrid", "counters", "grid"],
    grade="Grade 4",
    title="Order and compare any decimals with up to 3 decimal places",
    ican="I can compare and order decimals with different numbers of decimal places.",
    ccss="4.NF.C.7, 5.NBT.A.3",
    wrm="WRM Year 5 · Spring Block 3 · Step 9",
    student_intro="In this lesson we will compare and order decimals with different numbers of decimal places.",
    warm4=[
        calc("8 × 9 =", "72", "Multiply", "fluency"),
        Wm(f'Write the value of<br>the 5 in 2.035.{big("{B}")}', "0.005", "Write the value of the 5 in 2.035.", "Decimals", "last week"),
        Wm(f'Find {sf(5, 6)} of 24.{big("{B}")}', "20", "Find 5 sixths of 24.", "Fractions", "last month"),
        calc("5,203 − 2,476 =", "2,727", "Subtract", "last term"),
    ],
    prereq=[
        dict(q=big("965 {B} 987") + '<p>Write &lt; or &gt;.</p>', a="<", slide="Write < or >. 965 ___ 987"),
        dict(q=f'0.3 is how many<br>hundredths?{big("{B}")}', a="30", slide="0.3 = ___ hundredths"),
        dict(q=f'Write the value of<br>the 6 in 0.463.{big("{B}")}', a="0.06", slide="Write the value of the 6 in 0.463."),
    ],
    intro=dict(
        vocab=[("placeholder zero", "a 0 that keeps the columns lined up"), ("greater than (&gt;)", "more than"), ("less than (&lt;)", "not as much as")],
        svg=pvrows(["0.32", "0.302"], zeros={0: ["th"]}, hl="h", cw=110),
        rule="Line up the decimal points. Write placeholder zeros so both numbers have the same decimal places: 0.32 = 0.320. Then compare from the left. 2 hundredths are more than 0 hundredths, so 0.32 &gt; 0.302.",
        stem="___ tenths are greater than ___ tenths, so ___ is greater than ___.",
    ),
    ido=[
        dict(prompt="Compare. Write &lt; or &gt;.", svg=pvrows(["0.441", "0.463"], hl="h", cw=100), work=big("0.441 {B} 0.463"),
             a="< (4 hundredths are less than 6 hundredths)"),
        dict(prompt="Compare. Write &lt; or &gt;.", svg=pvrows(["3.41", "3.063"], zeros={0: ["th"]}, hl="t", cw=100), work=big("3.41 {B} 3.063"),
             a="> (4 tenths are more than 0 tenths)"),
    ],
    wedo=[
        dict(prompt="Tiny says: “0.13 is greater than 0.2. It has more digits.” Is Tiny right?",
             svg=svg.speech("Tiny", "0.13 is greater than 0.2.|It has more digits.", 200), work=yes_no() + fr("0.2 {B} 0.13"),
             a="No. 0.2 > 0.13 (2 tenths are more than 1 tenth)."),
        dict(prompt="1. Write 0.32 with 3 decimal places. 2. Compare.", work=frs("0.32 = {B}", "0.32 {B} 0.302"), a="0.320. &gt;."),
        dict(prompt="Order the heights. Start with the smallest.", svg=cards(["1.5 m", "1.45 m", "1.405 m", "1.54 m"]), wide=True,
             work=lines(1), a="1.405 m, 1.45 m, 1.5 m, 1.54 m"),
        dict(prompt="Circle all the numbers equal to 2.5.", work=choices(["2.50", "2.05", "2.500", "2.005", "2 and 5 tenths"]),
             a="2.50, 2.500 and 2 and 5 tenths"),
    ],
    youdo=[
        dict(stars=1, prompt="Write &gt;, &lt; or =.", work=frs("4.8 {B} 4.75", "0.6 {B} 0.600"), a="&gt;. =."),
        dict(stars=1, prompt="Which number is greater? Circle it.", svg=pvrows(["0.5", "0.48"], zeros={0: ["h"]}, cols=("O", "t", "h"), cw=90, rh=80, fs=50),
             work=choices(["0.5", "0.48"]), a="0.5 (5 tenths are more than 4 tenths)"),
        dict(stars=1, prompt="Write &gt;, &lt; or =.", work=frs("135.40 {B} 135.4", "289.68 {B} 289.7"), a="=. &lt;."),
        dict(stars=2, wide=True, prompt="Order the masses. Start with the smallest.", svg=cards(["3.2 kg", "3.02 kg", "3.202 kg", "3.022 kg"]),
             work=lines(1), a="3.02 kg, 3.022 kg, 3.2 kg, 3.202 kg"),
        dict(stars=2, prompt="Which number is less than 0.7? Circle it.", work=mc(["0.71", "0.698", "0.8", "0.70"]), a="b) 0.698"),
        dict(stars=2, prompt="Circle True or False for each one.", wide=True,
             work=tf_rows("0.09 &gt; 0.1", "4.3 = 4.30", "0.25 &lt; 0.205"), a="False. True. False."),
        dict(stars=3, prompt="Write a number greater than 0.4 and less than 0.41.", work=fr("0.4 &lt; {B} &lt; 0.41"),
             a="Any number from 0.401 to 0.409, e.g. 0.405"),
        dict(stars=3, prompt="Noor says: “0.8 is less than 0.75 because 8 is less than 75.” Is Noor right? Explain.", work=yes_no() + lines(1),
             a="No. 0.8 = 0.80. 8 tenths are more than 7 tenths, so 0.8 &gt; 0.75."),
    ],
    exit=[
        dict(wide=True, prompt="Write &gt;, &lt; or =.", work=frs("2.7 {B} 2.55", "46.30 {B} 46.3"), a="&gt;. =."),
        dict(wide=True, prompt="Order from smallest to greatest: 0.45, 0.654, 0.546, 0.405", work=big("{B}, {B}, {B}, {B}"),
             a="0.405, 0.45, 0.546, 0.654"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 3 · Step 9 · Order and compare any decimals with up to 3 decimal places"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Compare digit by digit from the greatest place value, with placeholder zeros so every number has the same decimal places: “___ tenths are greater than ___ tenths, so ___ is greater than ___.”</p>
<div class="dnm"><b>Do not miss:</b> more digits does not mean greater (0.2 &gt; 0.13). 0.32 = 0.320. The first column that is different decides.</div>
<h4>Key model</h4><p>Numbers lined up in one place value chart, the points under each other, placeholder zeros in red.</p>
<h4>Avoid</h4><p>Reading the decimal part as a whole number (“0.441 as 441”). Comparing before lining up.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply facts (fluency), value of a thousandths digit (last week), fraction of an amount (last month), column subtraction (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>965 &lt; 987.</li><li>0.3 = 30 hundredths.</li><li>The 6 in 0.463 is 0.06.</li></ul>
<div class="dnm"><b>Gate:</b> if students think more decimal places means greater (0.36 &gt; 0.4), line up 0.40 and 0.36 in a chart and compare from the left first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>placeholder zero</b> = a 0 that keeps the columns lined up</li><li><b>greater than (&gt;)</b> = more than</li><li><b>less than (&lt;)</b> = not as much as</li></ul>
<h4>Teacher words</h4><ul><li>“Write a placeholder zero so both have the same decimal places.”</li><li>“More digits does not always mean a bigger number. How do you know?”</li></ul>
<h4>Routine</h4><p>Line up the points → add placeholder zeros → compare from the left → the first different digit decides → say the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>0.441 and 0.463: tenths the same, hundredths decide.</li><li>3.41 and 3.063: write 3.410; the tenths decide (4 &gt; 0).</li></ol>
<h4>Watch for</h4><ul><li><b>3.063 &gt; 3.41 because it is longer:</b> “Line them up. Tenths: 4 or 0?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A lines the numbers up and adds zeros. B names the deciding column and says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>2.05 = 2.5:</b> “Which column is the 5 in each one?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Blank place value charts on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: compare 2 numbers with a chart and placeholder zeros. Leave the between-numbers problem (★★★) until comparing is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>2.7 &gt; 2.55 and 46.30 = 46.3: placeholder zeros.</li><li>0.405, 0.45, 0.546, 0.654: order a set.</li></ul>
<h4>Show call</h4><p>Show 0.32 and 0.302 in the chart. “Which is greater? Add a placeholder zero and prove it.” (0.320 &gt; 0.302.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I write a placeholder zero in the ___ column.” “___ tenths are greater than ___ tenths, so ___ is greater than ___.”</p><h4>Support</h4><p>Blank place value charts, decimal grids, counters.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for box 1; place value chart for box 2; bar model for box 3; grid paper for box 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: placeholder zero, greater than and less than.",
                       point="A zero at the end does not change the value (0.32 = 0.320), so we can give both numbers the same places and compare column by column.",
                       ell="Gesture the sign: the open side faces the greater number. Choral, partner, alone.",
                       student="“2 hundredths are greater than 0 hundredths, so 0.32 is greater than 0.302.”",
                       tier2="Shade 0.32 and 0.302 on grids: 0.32 covers more.",
                       watch="“0.302 is greater, it has more digits.” Response: “Add the zero: 0.320. Now compare from the left.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we compare whole numbers.", point="Hundreds are the same. 6 tens &lt; 8 tens, so 965 &lt; 987.", say="“Same hundreds? Look at the tens.”",
        ell="Frame: “965 is less than 987.”", tier2="Write both in a chart.", watch="Comparing the ones first (5 and 7). Response: “The hundreds are the same, so the tens decide.”"),
    _gd(intro="In this problem we change tenths to hundredths.", point="1 tenth = 10 hundredths, so 3 tenths = 30 hundredths: 0.3 = 0.30.", say="“How many hundredths in 1 tenth?”",
        ell="Frame: “0.3 is 30 hundredths.”", tier2="Shade 3 columns on a hundred square and count the squares.",
        watch="Writing 3. Response: “Count the small squares: 30.”", tools=[{"k": "decimalgrid", "shaded": 30}]),
    _gd(intro="In this problem we find the value of a digit.", point="The 6 in 0.463 is in the hundredths: 0.06.", say="“Which column is the 6 in?”",
        ell="Frame: “The 6 is worth ___.”", tier2="Write 0.463 in a chart.", watch="Writing 0.006. Response: “Count: tenths, hundredths.”",
        stuck="Gate: if 0.36 &gt; 0.4 comes up, add the zero (0.40) and compare tenths first.", tools=[PV("0.463")]),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we compare 2 decimals.", point="Tenths are the same (4). Hundredths: 4 &lt; 6, so 0.441 &lt; 0.463.",
        steps="1. Line up the points. 2. Tenths: same. 3. Hundredths: 4 and 6. 4. Write &lt;.",
        say="“Same tenths? Look one column right.”", student="“4 hundredths are less than 6 hundredths, so 0.441 is less than 0.463.”",
        ell="Point to the highlighted column and name it.", tier2="Cover the columns; uncover one at a time.",
        watch="Reading 441 and 463 as whole numbers. Response: “Name the columns: tenths, hundredths.”", tools=[PV("0.463")]),
    _gd(intro="In this problem we compare numbers with different places.", point="3.41 = 3.410. Ones the same. Tenths: 4 &gt; 0, so 3.41 &gt; 3.063.",
        steps="1. Line up the points. 2. Add a placeholder zero: 3.410. 3. Ones: same. 4. Tenths: 4 and 0. 5. Write &gt;.",
        say="“3.063 has more digits. Is it greater?”", student="“4 tenths are greater than 0 tenths, so 3.41 is greater.”",
        ell="Teach “placeholder zero” with the red 0 on the chart.", tier2="Build both with counters.",
        watch="3.063 &gt; 3.41 because 63 &gt; 41. Response: “Tenths first: 0 tenths or 4 tenths?”", tools=[PV("3.41")]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we check Tiny.", point="0.2 = 0.20. 2 tenths are more than 1 tenth, so 0.2 &gt; 0.13.",
        say="“Does more digits mean greater?”", student="“Tiny is not right. 2 tenths are more than 1 tenth.”", ell="Frame: “Tiny is not right because ___.”",
        tier2="Shade 0.2 and 0.13 on decimal grids.", watch="Agreeing with Tiny. Response: “Write 0.2 as 0.20. Now compare.”",
        tools=[{"k": "decimalgrid", "shaded": 20}]),
    _gd(intro="In this problem we add a zero and compare.", point="0.32 = 0.320. Hundredths: 2 &gt; 0, so 0.32 &gt; 0.302.",
        say="“Write a zero so both have 3 places.”", ell="Frame: “I write a placeholder zero in the thousandths.”", tier2="Write both in one chart.",
        watch="Writing 0.302 for 0.32. Response: “The zero goes at the end, after the 2.”", tools=[PV("0.320")]),
    _gd(intro="In this problem we order heights.", point="Add zeros: 1.500, 1.450, 1.405, 1.540. Order: 1.405, 1.45, 1.5, 1.54.",
        say="“Give every number 3 decimal places first.”", ell="Frame: “The smallest is ___.”", tier2="Write all 4 in one chart with zeros in red.",
        watch="Putting 1.5 first because it is short. Response: “1.5 = 1.500. Compare the tenths.”", tools=[PV("1.405")]),
    _gd(intro="In this problem we find numbers equal to 2.5.", point="Zeros at the end do not change the value: 2.50 = 2.500 = 2.5. 2.05 has 0 tenths.",
        say="“Which column is the 5 in?”", ell="Teach “circle all”: there may be more than one.", tier2="Write each number in a chart.",
        watch="Circling 2.05. Response: “2.05 has 0 tenths and 5 hundredths.”", tools=[PV("2.5")]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we compare with &gt;, &lt; or =.", point="★ 4.80 &gt; 4.75 (8 tenths &gt; 7 tenths). 0.6 = 0.600.",
        steps="1. Line up the points. 2. Add zeros so both have the same places. 3. Compare from the left. 4. All the same: =.",
        tell="“Add zeros first. Then compare.”", ell="Frame: “___ is greater than ___.”", tier2="Write both in a chart.",
        watch="4.8 &lt; 4.75 because 8 &lt; 75. Response: “4.8 = 4.80. Tenths first.”", tools=[PV("4.8")]),
    _gd(intro="In this problem we circle the greater number.", point="★ 0.5 = 0.50. Tenths: 5 &gt; 4, so 0.5 is greater.",
        steps="1. Look at the red zero. 2. Compare the tenths. 3. Circle the greater.", tell="“The red 0 keeps the columns lined up.”",
        ell="Frame: “5 tenths are greater than 4 tenths.”", tier2="Shade both on decimal grids.",
        watch="Circling 0.48 because 48 &gt; 5. Response: “Tenths first: 5 or 4?”", tools=[{"k": "decimalgrid", "shaded": 50}]),
    _gd(intro="In this problem we compare numbers with tens and hundreds.", point="★ 135.40 = 135.4 (a zero at the end). 289.68 &lt; 289.70 (6 tenths &lt; 7 tenths).",
        steps="1. Line up the points. 2. Hundreds, tens, ones are the same. 3. Add a zero. 4. Compare the tenths.",
        tell="“The whole numbers are the same. Look after the point.”", ell="Teach “=” as “is equal to”.", tier2="Write each pair in a chart with H T O.",
        watch="289.68 &gt; 289.7 because 68 &gt; 7. Response: “Write 289.70. Tenths: 6 or 7?”", tools=[PV("289.68", ["H", "T", "O", "t", "h"])]),
    _gd(intro="In this problem we order masses.", point="★★ Add zeros: 3.200, 3.020, 3.202, 3.022. Order: 3.02, 3.022, 3.2, 3.202.",
        steps="1. Give every number 3 places. 2. Compare the tenths. 3. Then the hundredths and thousandths. 4. Write smallest first.",
        tell="“Write the zeros in pencil above each card.”", ell="Frame: “The smallest is ___. Next is ___.”", tier2="Write all 4 in one chart.",
        watch="Putting 3.2 first because it is short. Response: “3.2 = 3.200. Compare the tenths.”", tools=[PV("3.022")]),
    _gd(intro="In this problem we find a number less than 0.7.", point="★★ 0.698 has 6 tenths, less than 7 tenths. 0.70 = 0.7, so it is not less.",
        steps="1. Write 0.7 as 0.700. 2. Compare each choice from the tenths. 3. Circle the one that is less.",
        tell="“Look out: 0.70 is equal to 0.7.”", ell="Read each choice with column names.", tier2="Write each choice in a chart.",
        watch="Circling 0.71. Response: “7 tenths and 1 hundredth is more than 7 tenths.”", tools=[PV("0.698")]),
    _gd(intro="In this problem we check if each statement is true.", point="★★ 0.09 &lt; 0.10. 4.3 = 4.30. 0.25 = 0.250 &gt; 0.205.",
        steps="1. Add zeros so both sides match. 2. Compare from the left. 3. Circle True or False.", tell="“Read the sign first: greater, less or equal.”",
        ell="Teach True = right, False = not right.", tier2="Shade both sides on decimal grids.",
        watch="0.09 &gt; 0.1 because 9 &gt; 1. Response: “Tenths first: 0 or 1?”", tools=[PV("0.205")]),
    _gd(intro="In this problem we find a number between 0.4 and 0.41.", point="★★★ 0.4 = 0.400 and 0.41 = 0.410, so 0.401 to 0.409 are between.",
        steps="1. Write both with 3 places: 0.400 and 0.410. 2. Count on in thousandths. 3. Choose one.",
        tell="“Use thousandths.”", ell="Frame: “___ is between 0.4 and 0.41.”", tier2="A number line from 0.40 to 0.41 in thousandths.",
        watch="Saying there is no number between. Response: “Write 0.400 and 0.410. What is in between?”", reveals="Uses placeholder zeros to find numbers between.",
        tools=[{"k": "numberline", "from": 0.4, "to": 0.41, "step": 0.001}]),
    _gd(intro="In this problem we check Noor and explain.", point="★★★ 0.8 = 0.80. 8 tenths are more than 7 tenths, so 0.8 &gt; 0.75.",
        steps="1. Write 0.8 as 0.80. 2. Compare the tenths. 3. Write why Noor is not right.", tell="“Use the word tenths in your reason.”",
        ell="Frame: “Noor is not right because ___ tenths are more than ___ tenths.”", tier2="Shade both on decimal grids.",
        watch="Agreeing with Noor. Response: “Is 8 tenths less than 7 tenths?”", reveals="Explains why more digits is not greater."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we compare 2 pairs.", point="2.70 &gt; 2.55 (7 tenths &gt; 5 tenths). 46.30 = 46.3.", reveals="Placeholder zeros and comparing from the left.",
        ell="Read it aloud.", tier2="Allow a chart.", watch="2.7 &lt; 2.55. Note it; reteach the placeholder zero."),
    _gd(intro="In this problem we order 4 decimals.", point="0.405, 0.450, 0.546, 0.654.", reveals="Orders a set by place value.",
        ell="Read it aloud. Point to the boxes.", tier2="Allow a chart.", watch="Putting 0.45 first. Note it; reteach 0.45 = 0.450."),
]): p["guide"] = g
big_boxes(L)
finish(L)
