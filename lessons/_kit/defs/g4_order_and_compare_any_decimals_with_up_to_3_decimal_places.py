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
        Wm(f'Find {sf(1, 4)} of 24.{big("{B}")}', "6", "Find 1 quarter of 24.", "Fractions", "last month"),
        calc("503 − 276 =", "227", "Subtract", "last term"),
    ],
    prereq=[
        dict(q='<p>Write &lt; or &gt;.</p>' + big("965 {B} 987"), a="<", slide="Write < or >. 965 ___ 987"),
        dict(q=f'Write the number of hundredths in 0.3.{big("{B}")}', a="30", slide="Write the number of hundredths in 0.3. ___"),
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
        dict(prompt="Rashid says: “0.13 is greater than 0.2. It has more digits.” Is Rashid right?",
             svg=svg.speech("Rashid", "0.13 is greater than 0.2.|It has more digits.", 200), work=yes_no() + fr("0.2 {B} 0.13"),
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
    _gd(intro="In this problem we check Rashid.", point="0.2 = 0.20. 2 tenths are more than 1 tenth, so 0.2 &gt; 0.13.",
        say="“Does more digits mean greater?”", student="“Rashid is not right. 2 tenths are more than 1 tenth.”", ell="Frame: “Rashid is not right because ___.”",
        tier2="Shade 0.2 and 0.13 on decimal grids.", watch="Agreeing with Rashid. Response: “Write 0.2 as 0.20. Now compare.”",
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

DG = lambda n, n2=None: {"k": "decimalgrid", "shaded": n, **({"shaded2": n2} if n2 is not None else {})}
NLd = lambda a, b, st, m, pl=2: {"k": "numberline", "from": a, "to": b, "step": st, "marks": m, "decimals": pl}
_sup(L, {
    "prereq": [
        S(["Build 965 and 987 with base 10 blocks.", "Hundreds: same. Compare the rods: 6 tens and 8 tens."],
          ["Write both in a H T O chart.", "Ring the tens column."], "“The first place that is different decides.”",
          [{"k": "compare", "a": 965, "b": 987}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 965}],
          ptools=[{"k": "compare", "a": 965, "b": 987}]),
        S(["Shade 3 columns on a hundredths grid.", "Count the small squares: 30."], ["Draw a 10 by 10 grid. Shade 3 columns.", "Write 0.3 = 0.30."],
          "“1 tenth is 10 hundredths, so 3 tenths are 30 hundredths.”", [DG(30)]),
        S(["Put 0.463 on a place value chart with counters.", "Point to the 6. Name the column."], ["Write 0.4 + 0.06 + 0.003."],
          "“6 hundredths are worth 0.06.”", [PV("0.463")]),
    ],
    "ido": [
        S(["Build 0.441 and 0.463 with counters, one under the other.", "Tenths: 4 and 4. Hundredths: 4 and 6."],
          ["Number line 0.44 to 0.47. Mark both numbers.", "0.441 is further left."], "“Same tenths, so the hundredths decide.”",
          [PV("0.441"), NLd(0.44, 0.47, 0.001, [0.441, 0.463], 3)]),
        S(["Build 3.41 and 3.063 with counters. Put a 0 card in the empty thousandths.", "Ones: same. Tenths: 4 counters and 0."],
          ["Write 3.410 and 3.063 in one chart.", "Ring the tenths."], "“4 tenths are more than 0 tenths.”",
          [PV("3.410"), PV("3.063"), {"k": "compare", "a": 3.41, "b": 3.063}]),
    ],
    "wedo": [
        S(["Shade 0.2 and 0.13 on 2 hundredths grids.", "Which grid has more shaded?"], ["Write 0.20 and 0.13 in a chart. Compare the tenths."],
          "“2 tenths cover more than 1 tenth and 3 hundredths.”", [DG(20), DG(13)]),
        S(["Build 0.32 with counters. Put a 0 card in the thousandths: 0.320.", "Build 0.302 under it. Compare the hundredths."],
          ["Write 0.320 and 0.302 in one chart. Ring the hundredths."], "“The 0 at the end does not change the value.”",
          [PV("0.320"), PV("0.302")]),
        S(["Cut 4 paper strips: 1.5 m, 1.45 m, 1.405 m, 1.54 m on a meter stick scale.", "Line them up from the shortest."],
          ["Write all 4 with 3 decimal places in one chart.", "Order by tenths, then hundredths."], "“Give every number 3 places first.”",
          [NLd(1.4, 1.55, 0.01, [1.405, 1.45, 1.5, 1.54], 3), PV("1.405")]),
        S(["Shade 2.5 on grids: 2 whole grids and 5 columns.", "Shade 2.05: 2 grids and 5 small squares. Compare."],
          ["Write each choice in a chart. Ring the tenths."], "“2.5, 2.50 and 2.500 all have 5 tenths.”", [PV("2.5"), PV("2.05")]),
    ],
    "youdo": [
        S(["Build 4.8 and 4.75 with counters.", "Put a 0 card after 4.8: 4.80. Compare the tenths."], ["Number line 4.7 to 4.9: mark 4.75 and 4.8."],
          "“8 tenths are more than 7 tenths.”", [PV("4.80"), NLd(4.7, 4.9, 0.01, [4.75, 4.8])]),
        S(["Shade 0.5 and 0.48 on 2 hundredths grids.", "Count the full columns: 5 and 4."], ["Write 0.50 and 0.48 in a chart."],
          "“5 tenths are more than 4 tenths.”", [DG(50), DG(48)]),
        S(["Write 135.40 and 135.4 on a chart with H, T, O.", "Cover the 0 at the end. Is anything different?"],
          ["Line up 289.68 and 289.70. Ring the tenths: 6 and 7."], "“A 0 at the end does not change the value.”",
          [PV("135.40", ["H", "T", "O", "t", "h"]), PV("289.70", ["H", "T", "O", "t", "h"])]),
        S(["Write each mass on a card with 3 decimal places (3.200, 3.020 ...).", "Put the cards in a chart, one under the other.", "Order by tenths, then hundredths."],
          ["Number line 3.0 to 3.3: mark the 4 masses."], "“Compare from the left: tenths first.”",
          [NLd(3.0, 3.25, 0.01, [3.02, 3.022, 3.2, 3.202], 3), PV("3.022")]),
        S(["Write 0.700 on a card.", "Put each choice under it on a chart.", "Which has fewer than 7 tenths?"],
          ["Number line 0.6 to 0.8: mark 0.698 and 0.7."], "“0.698 has only 6 tenths.”", [NLd(0.6, 0.8, 0.01, [0.698, 0.7, 0.71]), PV("0.698")]),
        S(["Shade 0.09 and 0.1 on grids.", "Shade 0.25 and 0.205: count the columns."], ["Write each pair in one chart with zeros added."],
          "“Make the places the same, then compare.”", [DG(9), DG(10), PV("0.250"), PV("0.205")]),
        S(["Write 0.400 and 0.410 on cards.", "Count on in thousandths: 0.401, 0.402 ..."], ["Number line 0.400 to 0.410 in thousandths."],
          "“There are 9 numbers between them in thousandths.”", [NLd(0.4, 0.41, 0.001, [0.4, 0.41], 3)]),
        S(["Shade 0.8 and 0.75 on 2 hundredths grids.", "Count the columns: 8 and 7."], ["Write 0.80 and 0.75 in a chart."],
          "“8 tenths are more than 7 tenths, so 0.8 is greater.”", [DG(80), DG(75)], ptools=[DG(80), DG(75), PV("0.80")]),
    ],
    "exit": [
        S(["Build 2.7 and 2.55 with counters. Add a 0 card: 2.70."], ["Line up 46.30 and 46.3. Cover the last 0."],
          "“Same tenths? Then hundredths.”", [PV("2.70"), PV("2.55")], ptools=[PV("2.70"), PV("2.55")]),
        S(["Write the 4 numbers on cards with 3 places.", "Order them by tenths."], ["Number line 0.4 to 0.7: mark all 4."],
          "“Tenths first: 4, 4, 5, 6.”", [NLd(0.4, 0.7, 0.01, [0.405, 0.45, 0.546, 0.654], 3)],
          ptools=[PV("0.405"), NLd(0.4, 0.7, 0.01, [0.405, 0.45, 0.546, 0.654], 3)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 8 × 9.", steps=["Think 8 × 10 = 80.", "Take away 1 group of 8.", "Write 72."],
        point="8 × 9 is 8 groups of 9, which is 8 less than 8 groups of 10.", ell="Frame: “8 times 9 is ___.”",
        tier2="Use the multiplication chart: row 8, column 9.", watch="Writing 63 or 81. Response: “Count in 9s 8 times.”",
        tools=[{"k": "multchart", "hit": [8, 9]}, {"k": "array", "rows": 8, "cols": 9, "showTotal": True}],
        support=dict(concrete=["Make 8 rows of 9 counters.", "Count in 9s."], visual=["Draw an 8 by 10 array. Cross out 1 column: 80 − 8 = 72."],
                     say="“8 groups of 9 make 72.”", tools=[{"k": "array", "rows": 8, "cols": 9, "split": 5}])),
    _gd(intro="In this box we find the value of the 5 in 2.035.", steps=["Write 2.035 in a chart.", "The 5 is in the thousandths.", "Write 0.005."],
        point="The thousandths is the 3rd place after the point, so 5 thousandths are 0.005.", ell="Frame: “The 5 is worth ___.”",
        tier2="Name each column: ones, tenths, hundredths, thousandths.", watch="Writing 5 or 0.05. Response: “Which column is the 5 in?”",
        tools=[PV("2.035")], support=dict(concrete=["Put 2.035 on a chart with counters.", "Point to the 5 counters: thousandths."],
                                          visual=["Write 2 + 0.03 + 0.005."], say="“5 thousandths are 0.005.”", tools=[PV("2.035")])),
    _gd(intro="In this box we find 1 quarter of 24.", steps=["Share 24 into 4 equal groups.", "Count 1 group: 6.", "Write 6."],
        point="1 quarter means 1 of 4 equal parts, so we divide 24 by 4.", ell="Frame: “1 quarter of 24 is ___.”",
        tier2="Share 24 counters into 4 cups.", watch="Writing 96 (multiplied). Response: “A quarter is smaller than the whole.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": "?", "answer": 6}],
        support=dict(concrete=["Share 24 counters into 4 cups, 1 at a time.", "Count 1 cup."], visual=["Draw a bar of 24 in 4 equal parts. Write 6 in each."],
                     say="“4 equal parts of 24 are 6 each.”", tools=[{"k": "equalgroups", "groups": 4, "each": 6, "total": 24}])),
    _gd(intro="In this box we subtract 503 − 276.", steps=["Ones: 3 − 6: exchange.", "Tens: 0 tens, so exchange 1 hundred first.", "Subtract each column: 227."],
        point="We exchange 1 hundred for 10 tens, then 1 ten for 10 ones; the value of 503 stays the same.", ell="Frame: “503 − 276 = ___.”",
        tier2="Build 503 with base 10 blocks and exchange.", watch="Writing 373 (took the small digit from the big one). Response: “Can we take 6 from 3? Exchange.”",
        tools=[{"k": "column", "op": "-", "a": 503, "b": 276}],
        support=dict(concrete=["Build 503 with base 10 blocks.", "Exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "Take away 276."],
                     visual=["Number line: 503 − 3 = 500, − 273 = 227."], say="“We exchange so each column has enough.”",
                     tools=[{"k": "column", "op": "-", "a": 503, "b": 276}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 503}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [8, 9]}, {"k": "array", "rows": 8, "cols": 9, "showTotal": True}, {"k": "column", "op": "x", "a": "8", "b": "9"}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "2.035"}, {"k": "numberline", "from": "2.03", "to": "2.04", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["2.035"]}],
        [{"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": "?", "answer": 6}, {"k": "barbuilder", "story": "Find 1 4 of 24.", "target": {"mode": "share", "total": 24, "groups": 4, "each": "?", "answer": 6}}, {"k": "equalgroups", "groups": 4, "each": 6, "total": 24}],
        [{"k": "column", "op": "-", "a": 503, "b": 276}, {"k": "base10", "a": 503, "b": 276, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 503}],
    ],
    "prereq": [
        [{"k": "compare", "a": 965, "b": 987}, {"k": "numberline", "from": 900, "to": 1000, "step": 10, "labels": "ends", "marks": [965]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 965}],
        [{"k": "decimalgrid", "shaded": 30}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.3"]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.3"}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.463"}, {"k": "numberline", "from": "0.46", "to": "0.47", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.463"]}, {"k": "thousandgrid", "shaded": 463}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.463"}, {"k": "numberline", "from": 0.44, "to": 0.47, "step": 0.001, "marks": [0.441, 0.463], "decimals": 3}, {"k": "thousandgrid", "shaded": 463}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "3.41"}, {"k": "numberline", "from": "3.06", "to": "3.07", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["3.063"]}, {"k": "zoomline", "n": "3.41", "from": 3, "to": 4, "levels": 2}],
    ],
    "wedo": [
        [{"k": "decimalgrid", "shaded": 20}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.2"]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.2"}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.320"}, {"k": "decimalgrid", "shaded": 32}, {"k": "numberline", "from": "0.3", "to": "0.31", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.302"]}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "1.405"}, {"k": "numberline", "from": 1.4, "to": 1.55, "step": 0.01, "marks": [1.405, 1.45, 1.5, 1.54], "decimals": 3}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "2.5"}, {"k": "zoomline", "n": "2.5", "from": 2, "to": 3, "levels": 1}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "4.8"}, {"k": "numberline", "from": 4.7, "to": 4.9, "step": 0.01, "marks": [4.75, 4.8], "decimals": 2}, {"k": "zoomline", "n": "4.75", "from": "4.7", "to": "4.9", "levels": 2}],
        [{"k": "decimalgrid", "shaded": 50}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.5"]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.5"}],
        [{"k": "pvchart", "cols": ["H", "T", "O", "t", "h"], "digits": "289.68"}, {"k": "pvchart", "cols": ["H", "T", "O", "t", "h"], "digits": "289.70"}, {"k": "zoomline", "n": 289.68, "from": 289, "to": 290, "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "3.022"}, {"k": "numberline", "from": 3.0, "to": 3.25, "step": 0.01, "marks": [3.02, 3.022, 3.2, 3.202], "decimals": 3}, {"k": "zoomline", "n": "3.02", "from": 3, "to": "3.25", "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.698"}, {"k": "numberline", "from": 0.6, "to": 0.8, "step": 0.01, "marks": [0.698, 0.7, 0.71], "decimals": 2}, {"k": "thousandgrid", "shaded": 698}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.205"}, {"k": "decimalgrid", "shaded": 9}, {"k": "numberline", "from": "0.2", "to": "0.21", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.205"]}],
        [{"k": "numberline", "from": 0.4, "to": 0.41, "step": 0.001}, {"k": "zoomline", "n": "0.4", "from": "0.4", "to": "0.41", "levels": 1}, {"k": "pvchart", "digits": "0.4"}],
        [{"k": "decimalgrid", "shaded": 80}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.8"]}, {"k": "zoomline", "n": "0.8", "from": 0, "to": 1, "levels": 1}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "2.70"}, {"k": "zoomline", "n": "2.7", "from": 2, "to": 3, "levels": 1}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.405"}, {"k": "numberline", "from": 0.4, "to": 0.7, "step": 0.01, "marks": [0.405, 0.45, 0.546, 0.654], "decimals": 3}, {"k": "thousandgrid", "shaded": 405}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 9, "split": 5}, {"k": "array", "rows": 8, "cols": 9, "split": 5}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "2.035"}, {"k": "numberline", "from": "2.03", "to": "2.04", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["2.035"]}),
        ([{"k": "sharemat", "total": 24, "groups": 4, "mode": "share", "answer": 6}, {"k": "equalgroups", "groups": 4, "each": 6, "total": 24}], {"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": "?", "answer": 6}),
        ([{"k": "base10", "a": 503, "b": 276, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 503}], {"k": "numberline", "from": 227, "to": 503, "open": True, "jumps": [[503, 227, "−276"]]}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 965}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 965}),
        ({"k": "decimalgrid", "shaded": 30}, {"k": "decimalgrid", "shaded": 30}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.463"}, {"k": "numberline", "from": "0.46", "to": "0.47", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.463"]}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.441"}, {"k": "numberline", "from": 0.44, "to": 0.47, "step": 0.001, "marks": [0.441, 0.463], "decimals": 3}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "3.410"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "3.410"}),
    ],
    "wedo": [
        ({"k": "decimalgrid", "shaded": 20}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.2"}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.320"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.320"}),
        ({"k": "numberline", "from": 1.4, "to": 1.55, "step": 0.01, "marks": [1.405, 1.45, 1.5, 1.54], "decimals": 3}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "1.405"}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "2.5"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "2.5"}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "4.80"}, {"k": "numberline", "from": 4.7, "to": 4.9, "step": 0.01, "marks": [4.75, 4.8], "decimals": 2}),
        ({"k": "decimalgrid", "shaded": 50}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.5"}),
        ({"k": "pvchart", "cols": ["H", "T", "O", "t", "h"], "digits": "135.40"}, {"k": "pvchart", "cols": ["H", "T", "O", "t", "h"], "digits": "289.70"}),
        ({"k": "numberline", "from": 3.0, "to": 3.25, "step": 0.01, "marks": [3.02, 3.022, 3.2, 3.202], "decimals": 3}, {"k": "numberline", "from": 3.0, "to": 3.25, "step": 0.01, "marks": [3.02, 3.022, 3.2, 3.202], "decimals": 3}),
        ({"k": "numberline", "from": 0.6, "to": 0.8, "step": 0.01, "marks": [0.698, 0.7, 0.71], "decimals": 2}, {"k": "numberline", "from": 0.6, "to": 0.8, "step": 0.01, "marks": [0.698, 0.7, 0.71], "decimals": 2}),
        ({"k": "decimalgrid", "shaded": 9}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.250"}),
        ({"k": "numberline", "from": 0.4, "to": 0.41, "step": 0.001, "marks": [0.4, 0.41], "decimals": 3}, {"k": "numberline", "from": 0.4, "to": 0.41, "step": 0.001, "marks": [0.4, 0.41], "decimals": 3}),
        ({"k": "decimalgrid", "shaded": 80}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.80"}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "2.70"}, [{"k": "zoomline", "n": "2.7", "from": 2, "to": 3, "levels": 1}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "2.70"}]),
        ({"k": "numberline", "from": 0.4, "to": 0.7, "step": 0.01, "marks": [0.405, 0.45, 0.546, 0.654], "decimals": 3}, {"k": "numberline", "from": 0.4, "to": 0.7, "step": 0.01, "marks": [0.405, 0.45, 0.546, 0.654], "decimals": 3}),
    ],
})
# ---- end best tools ----
