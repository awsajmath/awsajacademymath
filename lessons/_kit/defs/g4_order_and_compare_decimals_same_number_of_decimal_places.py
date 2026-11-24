"""G4 · Order and compare decimals (same number of decimal places).
Sources: WRM Y5 Spring Block 3 (Decimals and percentages) Step 8 teaching slides, worksheet, TA pre-teach and its
Guide D teaching guide. Pictures are redrawn: numbers lined up in one place value chart with the deciding column
highlighted, a number line from 3.62 to 3.64 in thousandths, number cards to order.
CCSS test type added (NF test Q12): write >, < or = (0.63 and 0.7; 0.4 and 0.40; 0.5 and 0.29), in You Do and Exit.
Built by year batch yb42 in the new design (warm4, intros, tools, calc cells, test formats)."""
from defs._yb42 import (_gd, fr, frs, big, calc, Wm, vis, lines, yes_no, mc, choices, sf, warm_guide, big_boxes, finish)
from defs._yb42_dec import pvrows, nline, cards
import svg

PV = lambda d: {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": d}

L = dict(
    id="G4_Order_and_compare_decimals_same_number_of_decimal_places", warm_h=40, check_h=46,
    tools=["pvchart", "numberline", "decimalgrid", "counters", "grid"],
    grade="Grade 4",
    title="Order and compare decimals (same number of decimal places)",
    ican="I can compare and order decimals with the same number of decimal places.",
    ccss="4.NF.C.7, 5.NBT.A.3",
    wrm="WRM Year 5 · Spring Block 3 · Step 8",
    student_intro="In this lesson we will compare and order decimals.",
    warm4=[
        calc("63 ÷ 7 =", "9", "Divide", "fluency"),
        Wm(f'Write {sf(9, 1000)} as a decimal.{big("{B}")}', "0.009", "Write 9 thousandths as a decimal.", "Decimals", "last week"),
        Wm(f'{sf(1, 4)} of a number is 6.<br>Find the number.{big("{B}")}', "24", "1 quarter of a number is 6. Find the number.", "Fractions", "last month"),
        calc("456 × 3 =", "1,368", "Multiply", "last term"),
    ],
    prereq=[
        dict(q=big("26 {B} 41") + '<p>Write &lt; or &gt;.</p>', a="<", slide="Write < or >. 26 ___ 41"),
        dict(q=f'Write the tenths digit<br>in 8.63.{big("{B}")}', a="6", slide="Write the tenths digit in 8.63."),
        dict(q=f'Order from smallest.<br>52, 25, 205{big("{B}, {B}, {B}")}', a="25, 52, 205", slide="Order from smallest: 52, 25, 205"),
    ],
    intro=dict(
        vocab=[("compare", "find which number is greater"), ("ascending", "smallest to greatest"), ("descending", "greatest to smallest")],
        svg=pvrows(["0.712", "0.199"], hl="t", cw=110),
        rule="Line up the decimal points. Start at the column with the greatest value. If the digits are the same, look at the next column. 7 tenths are more than 1 tenth, so 0.712 &gt; 0.199.",
        stem="I look at the ___ column first. ___ is greater than ___.",
    ),
    ido=[
        dict(prompt="Compare. Write &lt; or &gt;.", svg=pvrows(["0.712", "0.199"], hl="t", cw=100), work=big("0.712 {B} 0.199"),
             a="> (7 tenths are more than 1 tenth)"),
        dict(prompt="Compare. Write &lt; or &gt;.", svg=pvrows(["0.814", "0.816"], hl="th", cw=100), work=big("0.814 {B} 0.816"),
             a="< (tenths and hundredths are the same; 4 thousandths are less than 6 thousandths)"),
    ],
    wedo=[
        dict(prompt="Flour: 0.542 kg. Sugar: 0.508 kg. Which bag has a smaller mass? Circle it.", svg=pvrows(["0.542", "0.508"], labels=["flour", "sugar"], cw=90),
             work=choices(["flour", "sugar"]), a="sugar (0 hundredths are less than 4 hundredths)"),
        dict(prompt="Order the numbers in ascending order.", svg=cards(["0.538", "0.385", "0.853", "0.358"]),
             work=big("{B}, {B}, {B}, {B}"), a="0.358, 0.385, 0.538, 0.853"),
        dict(prompt="Tiny says: “0.299 is greater than 0.312.” Is Tiny right?", svg=svg.speech("Tiny", "0.299 is greater|than 0.312", 170),
             work=yes_no() + fr("{B} tenths are more than {B} tenths"), a="No. 3 tenths are more than 2 tenths, so 0.312 is greater."),
        dict(prompt="Use the number line. A = 3.628, B = 3.631, C = 3.639, D = 3.624. Write the numbers in descending order.", wide=True,
             svg=nline(3.62, 3.64, 20, dp=2, labels={0, 10, 20}, mid=10, letters={3.628: "A", 3.631: "B", 3.639: "C", 3.624: "D"}, w=700, fs=20),
             work=big("{B}, {B}, {B}, {B}"), a="3.639, 3.631, 3.628, 3.624"),
    ],
    youdo=[
        dict(stars=1, prompt="Compare. Write &lt; or &gt;.", work=frs("0.932 {B} 0.798", "0.423 {B} 0.413"), a="&gt;. &gt;."),
        dict(stars=1, prompt="Which number is greater? Circle it.", svg=pvrows(["0.458", "0.406"], cw=100), work=choices(["0.458", "0.406"]),
             a="0.458 (5 hundredths are more than 0 hundredths)"),
        dict(stars=1, prompt="Write &gt;, &lt; or =.", work=frs("0.63 {B} 0.7", "0.4 {B} 0.40", "0.5 {B} 0.29"), a="&lt;. =. &gt;."),
        dict(stars=2, prompt="Compare. Write &lt; or &gt;.", work=frs("0.026 {B} 0.206", "1.208 {B} 1.198", "3.087 {B} 3.102"), a="&lt;. &gt;. &lt;."),
        dict(stars=2, wide=True, prompt="Order the distances. Start with the shortest.", svg=cards(["2.002 km", "1.985 km", "2.214 km", "2.212 km"]),
             work=lines(1), a="1.985 km, 2.002 km, 2.212 km, 2.214 km"),
        dict(stars=2, prompt="Which number is the greatest? Circle it.", work=mc(["0.719", "0.791", "0.917", "0.197"]), a="c) 0.917"),
        dict(stars=3, prompt="Write a number greater than 1.236 and less than 1.241.", work=fr("1.236 &lt; {B} &lt; 1.241"),
             a="1.237, 1.238, 1.239 or 1.240"),
        dict(stars=3, prompt="Which is greater, 0.565 or 0.556? Explain how you know.", work=choices(["0.565", "0.556"]) + lines(1),
             a="0.565. The tenths are the same. 6 hundredths are more than 5 hundredths."),
    ],
    exit=[
        dict(wide=True, prompt="Write &gt;, &lt; or =.", work=frs("0.756 {B} 0.719", "0.4 {B} 0.40"), a="&gt;. =."),
        dict(wide=True, prompt="Order in ascending order: 0.379, 0.209, 0.693, 0.172", work=big("{B}, {B}, {B}, {B}"), a="0.172, 0.209, 0.379, 0.693"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 3 · Step 8 · Order and compare decimals (same number of decimal places)"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To compare decimals, start at the column with the greatest value and move right: “I look at the ___ column first. If the digits are the same, I look at the next column.”</p>
<div class="dnm"><b>Do not miss:</b> line up the decimal points. More digits or more counters does not mean greater (0.299 &lt; 0.312).</div>
<h4>Key model</h4><p>Numbers lined up in one place value chart, the deciding column highlighted; a number line for ordering.</p>
<h4>Avoid</h4><p>Reading the decimal part as a whole number (“299 is more than 12”).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: division facts (fluency), thousandths as decimals (last week), find the whole (last month), 3-digit × 1-digit (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>26 &lt; 41.</li><li>The tenths digit in 8.63 is 6.</li><li>25, 52, 205.</li></ul>
<div class="dnm"><b>Gate:</b> if students compare by the number of digits, line both numbers up in a chart and compare the tenths first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>compare</b> = find which number is greater</li><li><b>ascending</b> = smallest to greatest</li><li><b>descending</b> = greatest to smallest</li></ul>
<h4>Teacher words</h4><ul><li>“Which column do you look at first? Why?”</li><li>“The tenths are the same. Where do you look next?”</li></ul>
<h4>Routine</h4><p>Line up the points → compare the first column → same? move right → the first different digit decides → say it with the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>0.712 and 0.199: tenths decide (7 &gt; 1).</li><li>0.814 and 0.816: tenths and hundredths are the same; thousandths decide.</li></ol>
<h4>Watch for</h4><ul><li><b>“0.199 is greater, it has 9s”:</b> “Which column is worth the most? Start there.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A names the deciding column. B says “___ is greater because ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Mixing ascending and descending:</b> “Ascending goes up: smallest first.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Blank place value charts on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: compare 2 numbers from the greatest column. Leave the between-numbers problem (★★★) until comparing is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>0.756 &gt; 0.719 and 0.4 = 0.40: compare from the left; a 0 at the end.</li><li>0.172, 0.209, 0.379, 0.693: order a set.</li></ul>
<h4>Show call</h4><p>Show Tiny's “0.299 is greater than 0.312.” “Do you agree? Explain.” (No: 3 tenths are more than 2 tenths.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I look at the ___ column first.” “If the ___ are the same, I look at the next column.” “___ is greater because ___.”</p><h4>Support</h4><p>Blank place value charts, counters, number lines.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for box 1; place value chart for box 2; bar model for box 3; grid paper for box 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: compare, ascending and descending.",
                       point="The column on the left is worth the most, so it decides first, the same as with whole numbers.",
                       ell="Gesture: arm going up for “ascending”, down for “descending”. Choral, partner, alone.",
                       student="“I look at the tenths column first. 0.712 is greater than 0.199.”",
                       tier2="Cover every column except the tenths. Uncover one more column only when the digits match.",
                       watch="Comparing the last digits first. Response: “Which column is worth the most? Start there.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we compare whole numbers.", point="2 tens are less than 4 tens, so 26 &lt; 41.", say="“Which column do we look at first?”",
        ell="Frame: “26 is less than 41.” The sign opens to the greater number.", tier2="Build both with tens and ones.",
        watch="Writing &gt; because 6 &gt; 1. Response: “The tens column decides first.”"),
    _gd(intro="In this problem we find the tenths digit.", point="Tenths is the first place after the point: 6.", say="“Find the point. Look one place right.”",
        ell="Frame: “The tenths digit is ___.”", tier2="Write 8.63 in a chart.", watch="Writing 3. Response: “Hundredths is the second place.”", tools=[PV("8.63")]),
    _gd(intro="In this problem we order whole numbers.", point="205 has hundreds, so it is greatest. 25 has 2 tens, 52 has 5 tens.", say="“Which column is worth the most?”",
        ell="Frame: “The smallest is ___.”", tier2="Write the numbers lined up in a chart.", watch="Putting 205 first. Response: “205 has 2 hundreds.”",
        stuck="Gate: if students judge by length or digits, line up in a chart first."),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we compare 2 decimals.", point="The tenths decide: 7 tenths are more than 1 tenth, so 0.712 &gt; 0.199.",
        steps="1. Line up the points. 2. Ones are the same (0). 3. Tenths: 7 and 1. 4. 7 is more, so 0.712 is greater.",
        say="“We start at the greatest column. The 9s do not matter.”", student="“I look at the tenths column first. 0.712 is greater than 0.199.”",
        ell="Point to the highlighted column; students say its name.", tier2="Build both on charts with counters.",
        watch="Choosing 0.199 for its 9s. Response: “7 tenths or 1 tenth: which is more?”", tools=[PV("0.712")]),
    _gd(intro="In this problem we compare when the first digits match.", point="Tenths and hundredths are the same, so the thousandths decide: 4 &lt; 6.",
        steps="1. Tenths: same. 2. Hundredths: same. 3. Thousandths: 4 and 6. 4. 0.814 &lt; 0.816.",
        say="“Same? Move one column right.”", student="“The tenths are the same, so I look at the next column.”",
        ell="Frame: “The ___ are the same, so I look at the ___.”", tier2="Cover the columns; uncover one at a time.",
        watch="Saying they are equal. Response: “Look at every column to the end.”", tools=[PV("0.816")]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the smaller mass.", point="Tenths are the same (5). Hundredths: 0 &lt; 4, so sugar (0.508 kg) is smaller.",
        say="“We want the smaller one. Which column decides?”", ell="Teach “smaller mass” = lighter.", tier2="Line up the digits in a chart.",
        watch="Choosing flour because 8 &gt; 2 in the thousandths. Response: “The hundredths decide first.”", tools=[PV("0.508")]),
    _gd(intro="In this problem we order 4 decimals.", point="Compare the tenths first: 3, 3, 5, 8. Then the 2 numbers with 3 tenths: 0.358 &lt; 0.385.",
        say="“Ascending: smallest first.”", ell="Frame: “The smallest is ___. Next is ___.”", tier2="Write all 4 in one chart; cross out each one used.",
        watch="Ordering by the last digit. Response: “Tenths first, then hundredths.”", tools=[PV("0.358")]),
    _gd(intro="In this problem we check Tiny.", point="2 tenths are less than 3 tenths, so 0.299 &lt; 0.312. The 9s do not matter.",
        say="“Which column decides?”", student="“Tiny is not right. 3 tenths are more than 2 tenths.”", ell="Frame: “Tiny is not right because ___.”",
        tier2="Shade both on decimal grids: 0.312 covers more.", watch="Agreeing because 299 &gt; 312 looks bigger. Response: “Start at the tenths.”",
        tools=[{"k": "decimalgrid", "shaded": 31}]),
    _gd(intro="In this problem we order numbers on a number line.", point="Numbers further right are greater: 3.639, 3.631, 3.628, 3.624.",
        say="“Descending: greatest first. Which dot is furthest right?”", ell="Gesture down for descending.", tier2="Read the dots from right to left.",
        watch="Writing ascending order. Response: “Descending starts with the greatest.”", tools=[{"k": "numberline", "from": 3.62, "to": 3.64, "step": 0.001}]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we compare 2 decimals.", point="★ 9 tenths &gt; 7 tenths. 0.423 and 0.413: hundredths decide (2 &gt; 1).",
        steps="1. Line up the points. 2. Compare the tenths. 3. Same? Compare the next column. 4. Write the sign.",
        tell="“The sign opens to the greater number.”", ell="Frame: “___ is greater than ___.”", tier2="Write both in a chart.",
        watch="Writing &lt; for 0.932 and 0.798. Response: “Tenths first: 9 or 7?”", tools=[PV("0.932")]),
    _gd(intro="In this problem we circle the greater number.", point="★ Tenths are the same (4). Hundredths: 5 &gt; 0, so 0.458.",
        steps="1. Look at the tenths. 2. Same, so look at the hundredths. 3. Circle the greater.", tell="“Use the chart. Go column by column.”",
        ell="Frame: “The tenths are the same, so I look at the ___.”", tier2="Cover the columns; uncover one at a time.",
        watch="Circling 0.406 for the 6. Response: “The hundredths decide first.”", tools=[PV("0.458")]),
    _gd(intro="In this problem we compare with &gt;, &lt; or =.", point="★ 0.63 &lt; 0.70 (6 tenths &lt; 7 tenths). 0.4 = 0.40. 0.5 &gt; 0.29 (5 tenths &gt; 2 tenths).",
        steps="1. Write a 0 at the end so both have 2 places. 2. Compare the tenths. 3. Same? Compare the hundredths. 4. All the same: =.",
        tell="“A 0 at the end does not change the value.”", ell="Teach “=” as “is equal to”.", tier2="Shade both on decimal grids.",
        watch="0.63 &gt; 0.7 because 63 &gt; 7. Response: “Write 0.7 as 0.70. Tenths first.”", tools=[{"k": "decimalgrid", "shaded": 63, "shaded2": 7}]),
    _gd(intro="In this problem we compare 3-place decimals.", point="★★ The first column that is different decides: 0 tenths &lt; 2 tenths; 2 tenths &gt; 1 tenth; 0 tenths &lt; 1 tenth.",
        steps="1. Compare the ones. 2. Same? Compare the tenths. 3. Keep going until the digits are different.",
        tell="“Start with the ones when there are ones.”", ell="Frame: “The ___ are different. ___ is greater.”", tier2="Write each pair in a chart.",
        watch="1.208 &lt; 1.198 because 9 &gt; 0. Response: “Tenths first: 2 or 1?”", tools=[PV("1.208")]),
    _gd(intro="In this problem we order distances.", point="★★ 1 km is less than 2 km. Then 2.002, then 2.212, then 2.214.",
        steps="1. Compare the ones. 2. Compare the tenths. 3. Compare the hundredths, then the thousandths. 4. Write shortest first.",
        tell="“Shortest is the smallest number.”", ell="Teach “shortest” = smallest.", tier2="Write the 4 numbers in one chart.",
        watch="Starting with 2.002 because of the 0s. Response: “Ones first: 1 or 2?”", tools=[PV("1.985")]),
    _gd(intro="In this problem we choose the greatest number.", point="★★ The tenths decide: 9 tenths is the most, so 0.917.",
        steps="1. Look at the tenths of each. 2. The most tenths is greatest. 3. Circle it.", tell="“All the digits are 1, 7 and 9. Where is the 9?”",
        ell="Read each choice with column names.", tier2="Write the 4 numbers in a chart.", watch="Circling 0.791. Response: “Tenths first: 9 tenths beats 7 tenths.”", tools=[PV("0.917")]),
    _gd(intro="In this problem we find a number between 2 numbers.", point="★★★ 1.236 &lt; 1.237 &lt; 1.241. Any of 1.237, 1.238, 1.239, 1.240 works.",
        steps="1. Ones, tenths, hundredths: count on from 1.236 in thousandths. 2. Stop before 1.241. 3. Choose one.",
        tell="“Count on in thousandths.”", ell="Frame: “___ is between 1.236 and 1.241.”", tier2="A number line from 1.23 to 1.25 in thousandths.",
        watch="Writing 1.2365. Response: “Keep 3 decimal places.”", reveals="Uses thousandths to find a number between.",
        tools=[{"k": "numberline", "from": 1.23, "to": 1.25, "step": 0.001}]),
    _gd(intro="In this problem we compare and explain.", point="★★★ Tenths are the same (5). Hundredths: 6 &gt; 5, so 0.565 is greater.",
        steps="1. Line up the numbers. 2. Find the first column that is different. 3. Write why.", tell="“Use the column name in your reason.”",
        ell="Frame: “0.565 is greater because ___ hundredths are more than ___ hundredths.”", tier2="Build both on charts.",
        watch="Choosing 0.556 for its 6 thousandths. Response: “Hundredths decide first.”", reveals="Explains a comparison with place value."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we compare 2 pairs.", point="0.756 &gt; 0.719 (5 hundredths &gt; 1 hundredth). 0.4 = 0.40.", reveals="Compares from the greatest column; a 0 at the end.",
        ell="Read it aloud.", tier2="Allow a chart.", watch="Writing 0.4 &lt; 0.40. Note it; reteach equal values."),
    _gd(intro="In this problem we order 4 decimals.", point="0.172, 0.209, 0.379, 0.693: tenths 1, 2, 3, 6.", reveals="Orders a set by place value.",
        ell="Read it aloud. Point to the boxes.", tier2="Allow a chart.", watch="Descending order. Note it; reteach ascending."),
]): p["guide"] = g
big_boxes(L)
finish(L)
