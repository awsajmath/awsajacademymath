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
        Wm(f'Find {sf(1, 3)} of 18.{big("{B}")}', "6", "Find 1 third of 18.", "Fractions", "last month"),
        calc("46 × 3 =", "138", "Multiply", "last term"),
    ],
    prereq=[
        dict(q='<p>Write &lt; or &gt;.</p>' + big("26 {B} 41"), a="<", slide="Write < or >. 26 ___ 41"),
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
        dict(prompt="Joud says: “0.299 is greater than 0.312.” Is Joud right?", svg=svg.speech("Joud", "0.299 is greater|than 0.312", 170),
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: division facts (fluency), thousandths as decimals (last week), unit fraction of an amount (last month), 2-digit × 1-digit (last term).</p>""",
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
<h4>Show call</h4><p>Show Joud's “0.299 is greater than 0.312.” “Do you agree? Explain.” (No: 3 tenths are more than 2 tenths.)</p>""",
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
    _gd(intro="In this problem we check Joud.", point="2 tenths are less than 3 tenths, so 0.299 &lt; 0.312. The 9s do not matter.",
        say="“Which column decides?”", student="“Joud is not right. 3 tenths are more than 2 tenths.”", ell="Frame: “Joud is not right because ___.”",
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

# ---- 27 Nov QA (qw5 b05): visual / concrete support cards, warm-up notes and pre-loaded tools
from defs._yb24 import fwords as _fw  # noqa: E402


def S(concrete, visual, say, tools, ideas=None, ptools=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas:
        d["ideas"] = ideas
    return (d, ptools)


def _sup(L, d):
    """append the support card to each (plain html) note; ptools adds a tools row on top of a note that had none."""
    for sec, lst in d.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (s, pt) in zip(L[sec], lst):
            g = p["guide"]
            if pt is not None:
                g = _gd(tools=pt) + g
            p["guide"] = _fw(g + _gd(support=s))

DG = lambda n: {"k": "decimalgrid", "shaded": n}
NLd = lambda a, b, st, m, pl=3: {"k": "numberline", "from": a, "to": b, "step": st, "marks": m, "decimals": pl}
PVw = lambda d: {"k": "pvchart", "cols": ["H", "T", "O"], "digits": d}
_sup(L, {
    "prereq": [
        S(["Build 26 and 41 with base 10 blocks.", "Compare the rods first: 2 tens and 4 tens."], ["Number line 20 to 50: 26 is left of 41."],
          "“The tens decide: 2 tens are less than 4 tens.”", [{"k": "compare", "a": 26, "b": 41}, PVw(26)],
          ptools=[{"k": "compare", "a": 26, "b": 41}, PVw(41)]),
        S(["Put 8.63 on a chart with counters.", "Point to the first column after the point: tenths."], ["Write 8 + 0.6 + 0.03. Ring the 0.6."],
          "“The first place after the point is tenths.”", [PV("8.63")]),
        S(["Build 52, 25 and 205 with base 10 blocks.", "Who has a flat (hundred)? Then compare rods."], ["Write all 3 in a H T O chart, ones lined up."],
          "“Line up the ones. The greatest place decides.”", [PVw(205), {"k": "numberline", "from": 0, "to": 220, "step": 10, "labels": [0, 100, 200], "marks": [25, 52, 205]}],
          ptools=[PVw(52), PVw(25), PVw(205)]),
    ],
    "ido": [
        S(["Build 0.712 and 0.199 with counters, one under the other.", "Compare the tenths counters: 7 and 1."], ["Number line 0 to 1: 0.199 is near 0.2, 0.712 is past 0.7."],
          "“7 tenths are more than 1 tenth, so the 9s do not matter.”", [PV("0.712"), PV("0.199"), NLd(0, 1, 0.1, [0.199, 0.712])]),
        S(["Build 0.814 and 0.816 with counters.", "Tenths: same. Hundredths: same. Thousandths: 4 and 6."], ["Number line 0.81 to 0.82 in thousandths: mark both."],
          "“When the digits match, move one column right.”", [NLd(0.81, 0.82, 0.001, [0.814, 0.816])]),
    ],
    "wedo": [
        S(["Put 0.542 and 0.508 on the chart with counters.", "Tenths: 5 and 5. Hundredths: 4 and 0."], ["Number line 0.50 to 0.55: mark both. Sugar is further left."],
          "“0 hundredths are less than 4 hundredths, so sugar is lighter.”", [PV("0.542"), PV("0.508"), NLd(0.5, 0.55, 0.005, [0.508, 0.542])]),
        S(["Write the 4 numbers on cards. Put them on a chart.", "Sort by tenths: 3, 3, 5, 8.", "The 2 with 3 tenths: compare hundredths."],
          ["Number line 0.3 to 0.9: mark all 4."], "“Tenths first, then hundredths.”", [NLd(0.3, 0.9, 0.05, [0.358, 0.385, 0.538, 0.853])]),
        S(["Build 0.299 and 0.312 with counters, one under the other.", "Count the tenths counters: 2 and 3."],
          ["Write both in a chart. Ring the tenths."], "“3 tenths are more than 2 tenths.”", [PV("0.299"), PV("0.312")]),
        S(["Tape a number line 3.620 to 3.640 on the floor.", "Stand on each letter. Who is furthest right?"],
          ["Read each point: count the tick marks in thousandths from 3.62."], "“Further right is greater.”",
          [NLd(3.62, 3.64, 0.001, [3.624, 3.628, 3.631, 3.639])], ptools=[NLd(3.62, 3.64, 0.001, [3.624, 3.628, 3.631, 3.639])]),
    ],
    "youdo": [
        S(["Build each pair with counters, one under the other.", "Find the first column that is different."], ["Write each pair in a chart. Ring the deciding column."],
          "“9 tenths are more than 7 tenths. 2 hundredths are more than 1 hundredth.”", [PV("0.932"), PV("0.798"), PV("0.423"), PV("0.413")]),
        S(["Build 0.458 and 0.406 with counters.", "Tenths: same. Hundredths: 5 and 0."], ["Number line 0.40 to 0.46: mark both."],
          "“5 hundredths are more than 0 hundredths.”", [NLd(0.4, 0.46, 0.005, [0.406, 0.458])]),
        S(["Shade 0.63 and 0.7 on 2 hundredths grids.", "Shade 0.4 and 0.40: the same area."], ["Write 0.7 as 0.70 and 0.5 as 0.50 in a chart."],
          "“6 tenths are less than 7 tenths.”", [DG(63), DG(70), DG(40), DG(50), DG(29)], ptools=[DG(63), DG(70), DG(40), DG(50), DG(29)]),
        S(["Build each pair with counters.", "Compare from the left: ones, tenths ..."], ["Write each pair in a chart. Ring the first column that is different."],
          "“The first different column decides.”", [PV("0.026"), PV("0.206"), PV("1.208"), PV("1.198"), PV("3.087"), PV("3.102")]),
        S(["Write the 4 distances on cards.", "Sort by ones: 1 then 2s.", "Then tenths, hundredths, thousandths."],
          ["Number line 1.9 to 2.3: mark all 4."], "“1 km is less than 2 km, so 1.985 is shortest.”", [NLd(1.9, 2.3, 0.05, [1.985, 2.002, 2.212, 2.214])]),
        S(["Write the 4 numbers on a chart.", "Look down the tenths column. Which is 9?"], ["Number line 0 to 1: mark all 4."],
          "“9 tenths is the most.”", [NLd(0, 1, 0.1, [0.197, 0.719, 0.791, 0.917])]),
        S(["Count on in thousandths from 1.236 on a chart: 1.237, 1.238 ...", "Stop before 1.241."], ["Number line 1.236 to 1.241 in thousandths."],
          "“The numbers between are 1.237 to 1.240.”", [NLd(1.235, 1.242, 0.001, [1.236, 1.241])], ptools=[NLd(1.235, 1.242, 0.001, [1.236, 1.241])]),
        S(["Build 0.565 and 0.556 with counters.", "Tenths: same. Hundredths: 6 and 5."], ["Number line 0.55 to 0.57: mark both."],
          "“6 hundredths are more than 5 hundredths.”", [PV("0.565"), PV("0.556")], ptools=[PV("0.565"), PV("0.556")]),
    ],
    "exit": [
        S(["Build 0.756 and 0.719 with counters.", "Tenths: same. Hundredths: 5 and 1."], ["Shade 0.4 and 0.40 on grids: the same."],
          "“The first different column decides.”", [PV("0.756"), PV("0.719"), DG(40)], ptools=[PV("0.756"), PV("0.719")]),
        S(["Write the 4 numbers on cards. Sort by tenths: 1, 2, 3, 6."], ["Number line 0 to 1: mark all 4."], "“Tenths first.”",
          [NLd(0.1, 0.7, 0.05, [0.172, 0.209, 0.379, 0.693])], ptools=[NLd(0.1, 0.7, 0.05, [0.172, 0.209, 0.379, 0.693])]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we divide 63 by 7.", steps=["Think: 7 times what is 63?", "7 × 9 = 63.", "Write 9."],
        point="Division undoes multiplication: 63 in 7 equal groups is 9 in each.", ell="Frame: “63 ÷ 7 = ___ because 7 × ___ = 63.”",
        tier2="Find 63 in the 7 column of a multiplication chart.", watch="Writing 8. Response: “Check: 7 × 8 = 56.”",
        tools=[{"k": "multchart", "col": 7, "hit": [9, 7]}],
        support=dict(concrete=["Share 63 counters into 7 cups.", "Count 1 cup: 9."], visual=["Draw 7 groups. Count in 9s: 9, 18 ... 63."],
                     say="“7 equal groups of 9 make 63.”", tools=[{"k": "equalgroups", "groups": 7, "each": 9, "total": 63}])),
    _gd(intro="In this box we write 9 thousandths as a decimal.", steps=["Thousandths is the 3rd place after the point.", "Write 0 tenths, 0 hundredths, 9 thousandths.", "0.009."],
        point="9 thousandths has no tenths and no hundredths, so 0s hold those places: 0.009.", ell="Frame: “9 thousandths is ___.”",
        tier2="Write the digits in a chart: O, t, h, th.", watch="Writing 0.9 or 0.09. Response: “Which column is thousandths?”",
        tools=[PV("0.009")], support=dict(concrete=["Put 9 counters in the thousandths column.", "Write 0 in each empty column."],
                                          visual=["Draw the chart: 0 . 0 0 9."], say="“The 9 is in the thousandths.”", tools=[PV("0.009")])),
    _gd(intro="In this box we find 1 third of 18.", steps=["Share 18 into 3 equal groups.", "Count 1 group: 6.", "Write 6."],
        point="1 third is 1 of 3 equal parts, so we divide 18 by 3.", ell="Frame: “1 third of 18 is ___.”",
        tier2="Share 18 counters into 3 cups.", watch="Writing 54. Response: “A third is smaller than the whole.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 18, "groups": 3, "each": "?", "answer": 6}],
        support=dict(concrete=["Share 18 counters into 3 cups.", "Count 1 cup."], visual=["Draw a bar of 18 in 3 equal parts."],
                     say="“3 equal parts of 18 are 6 each.”", tools=[{"k": "equalgroups", "groups": 3, "each": 6, "total": 18}])),
    _gd(intro="In this box we multiply 46 × 3.", steps=["Break apart 46: 40 and 6.", "40 × 3 = 120. 6 × 3 = 18.", "120 + 18 = 138."],
        point="We multiply each part of 46 by 3, then add the parts.", ell="Frame: “46 × 3 = ___.”",
        tier2="Build 3 groups of 46 with base 10 blocks.", watch="Writing 128 (forgot to exchange). Response: “18 ones: exchange 10 ones.”",
        tools=[{"k": "column", "op": "x", "a": 46, "b": 3}],
        support=dict(concrete=["Make 3 groups of 46 with rods and cubes.", "Put the rods together: 12 tens. Cubes: 18 ones.", "Exchange 10 ones for 1 ten."],
                     visual=["Draw an area model: 40 and 6 by 3."], say="“3 groups of 40 and 3 groups of 6 make 138.”",
                     tools=[{"k": "column", "op": "x", "a": 46, "b": 3}, {"k": "array", "rows": 3, "cols": 46, "split": 40}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [9, 7]}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "equalgroups", "groups": 7, "each": 9, "total": 63}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.009"}, {"k": "numberline", "from": 0, "to": "0.01", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.009"]}, {"k": "thousandgrid", "shaded": 9}],
        [{"k": "barmodel", "mode": "share", "total": 18, "groups": 3, "each": "?", "answer": 6}, {"k": "barbuilder", "story": "Find 1 3 of 18.", "target": {"mode": "share", "total": 18, "groups": 3, "each": "?", "answer": 6}}, {"k": "equalgroups", "groups": 3, "each": 6, "total": 18}],
        [{"k": "column", "op": "x", "a": 46, "b": 3}, {"k": "areamodel", "a": 46, "b": 3, "split": "place"}, {"k": "array", "rows": 3, "cols": 46, "split": 40}],
    ],
    "prereq": [
        [{"k": "compare", "a": 26, "b": 41}, {"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "ends", "marks": [41]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 41}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "8.63"}, {"k": "zoomline", "n": "8.63", "from": 8, "to": 9, "levels": 2}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 52}, {"k": "numberline", "from": 0, "to": 220, "step": 10, "labels": [0, 100, 200], "marks": [25, 52, 205]}, {"k": "arrowcards", "n": 52, "split": True}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.712"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "marks": [0.199, 0.712], "decimals": 3}, {"k": "thousandgrid", "shaded": 712}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.816"}, {"k": "numberline", "from": 0.81, "to": 0.82, "step": 0.001, "marks": [0.814, 0.816], "decimals": 3}, {"k": "thousandgrid", "shaded": 816}],
    ],
    "wedo": [
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.508"}, {"k": "numberline", "from": 0.5, "to": 0.55, "step": 0.005, "marks": [0.508, 0.542], "decimals": 3}, {"k": "thousandgrid", "shaded": 508}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.358"}, {"k": "numberline", "from": 0.3, "to": 0.9, "step": 0.05, "marks": [0.358, 0.385, 0.538, 0.853], "decimals": 3}, {"k": "thousandgrid", "shaded": 358}],
        [{"k": "decimalgrid", "shaded": 31}, {"k": "numberline", "from": "0.29", "to": "0.3", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.299"]}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.299"}],
        [{"k": "numberline", "from": 3.62, "to": 3.64, "step": 0.001, "marks": [3.624, 3.628, 3.631, 3.639], "decimals": 3}, {"k": "pvchart", "digits": "3.624"}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.932"}, {"k": "numberline", "from": "0.93", "to": "0.94", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.932"]}, {"k": "thousandgrid", "shaded": 932}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.458"}, {"k": "numberline", "from": 0.4, "to": 0.46, "step": 0.005, "marks": [0.406, 0.458], "decimals": 3}, {"k": "thousandgrid", "shaded": 458}],
        [{"k": "decimalgrid", "shaded": 63}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.63"]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.63"}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "1.208"}, {"k": "numberline", "from": "1.2", "to": "1.21", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["1.208"]}, {"k": "thousandgrid", "shaded": 26}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "1.985"}, {"k": "numberline", "from": 1.9, "to": 2.3, "step": 0.05, "marks": [1.985, 2.002, 2.212, 2.214], "decimals": 3}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.917"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "marks": [0.197, 0.719, 0.791, 0.917], "decimals": 3}, {"k": "thousandgrid", "shaded": 917}],
        [{"k": "numberline", "from": 1.235, "to": 1.242, "step": 0.001, "marks": [1.236, 1.241], "decimals": 3}, {"k": "pvchart", "digits": "1.236"}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.565"}, {"k": "numberline", "from": "0.56", "to": "0.57", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.565"]}, {"k": "thousandgrid", "shaded": 565}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.756"}, {"k": "decimalgrid", "shaded": 40}, {"k": "numberline", "from": "0.75", "to": "0.76", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.756"]}],
        [{"k": "numberline", "from": 0.1, "to": 0.7, "step": 0.05, "marks": [0.172, 0.209, 0.379, 0.693], "decimals": 3}, {"k": "pvchart", "digits": "0.172"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 7, "each": 9, "total": 63}, {"k": "equalgroups", "groups": 7, "each": 9, "total": 63}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.009"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.009"}),
        ([{"k": "sharemat", "total": 18, "groups": 3, "mode": "share", "answer": 6}, {"k": "equalgroups", "groups": 3, "each": 6, "total": 18}], {"k": "barmodel", "mode": "share", "total": 18, "groups": 3, "each": "?", "answer": 6}),
        ({"k": "array", "rows": 3, "cols": 46, "split": 40}, [{"k": "areamodel", "a": 46, "b": 3, "split": "place"}, {"k": "array", "rows": 3, "cols": 46, "split": 40}]),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 26}, {"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "ends", "marks": [41]}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "8.63"}, [{"k": "zoomline", "n": "8.63", "from": 8, "to": 9, "levels": 2}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "8.63"}]),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 205}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 205}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.712"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "marks": [0.199, 0.712], "decimals": 3}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.816"}, {"k": "numberline", "from": 0.81, "to": 0.82, "step": 0.001, "marks": [0.814, 0.816], "decimals": 3}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.542"}, {"k": "numberline", "from": 0.5, "to": 0.55, "step": 0.005, "marks": [0.508, 0.542], "decimals": 3}),
        ({"k": "numberline", "from": 0.3, "to": 0.9, "step": 0.05, "marks": [0.358, 0.385, 0.538, 0.853], "decimals": 3}, {"k": "numberline", "from": 0.3, "to": 0.9, "step": 0.05, "marks": [0.358, 0.385, 0.538, 0.853], "decimals": 3}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.299"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.299"}),
        ({"k": "numberline", "from": 3.62, "to": 3.64, "step": 0.001, "marks": [3.624, 3.628, 3.631, 3.639], "decimals": 3}, {"k": "pvchart", "digits": "3.624"}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.932"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.932"}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.458"}, {"k": "numberline", "from": 0.4, "to": 0.46, "step": 0.005, "marks": [0.406, 0.458], "decimals": 3}),
        ({"k": "decimalgrid", "shaded": 63}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.63"}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.026"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.026"}),
        ({"k": "numberline", "from": 1.9, "to": 2.3, "step": 0.05, "marks": [1.985, 2.002, 2.212, 2.214], "decimals": 3}, {"k": "numberline", "from": 1.9, "to": 2.3, "step": 0.05, "marks": [1.985, 2.002, 2.212, 2.214], "decimals": 3}),
        ({"k": "numberline", "from": 0, "to": 1, "step": 0.1, "marks": [0.197, 0.719, 0.791, 0.917], "decimals": 3}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "marks": [0.197, 0.719, 0.791, 0.917], "decimals": 3}),
        ({"k": "numberline", "from": 1.235, "to": 1.242, "step": 0.001, "marks": [1.236, 1.241], "decimals": 3}, {"k": "numberline", "from": 1.235, "to": 1.242, "step": 0.001, "marks": [1.236, 1.241], "decimals": 3}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.565"}, {"k": "numberline", "from": "0.56", "to": "0.57", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.565"]}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.756"}, {"k": "decimalgrid", "shaded": 40}),
        ({"k": "numberline", "from": 0.1, "to": 0.7, "step": 0.05, "marks": [0.172, 0.209, 0.379, 0.693], "decimals": 3}, {"k": "numberline", "from": 0.1, "to": 0.7, "step": 0.05, "marks": [0.172, 0.209, 0.379, 0.693], "decimals": 3}),
    ],
})
# ---- end best tools ----
