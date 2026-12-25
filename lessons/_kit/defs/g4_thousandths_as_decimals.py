"""G4 · Thousandths as decimals.
Sources: WRM Y5 Spring Block 3 (Decimals and percentages) Step 6 teaching slides, worksheet, TA pre-teach and its
Guide D teaching guide. Pictures are redrawn: a Ones / Tenths / Hundredths / Thousandths chart with labeled counters
(1, 0.1, 0.01, 0.001) and number lines split into thousandths.
CCSS test type added (NBT test Q3): expanded form with stacked unit fractions and the word form of a 3-place decimal.
Built by year batch yb42 in the new design (warm4, intros, tools, calc cells, test formats)."""
from defs._yb42 import (_gd, fr, frs, big, calc, Wm, vis, lines, yes_no, mc, tf_rows, choices, sf, warm_guide,
                        big_boxes, finish, W)
from defs._yb42_dec import pvd, nline
import re as _re


def pvd_wide(counts):
    """the chart with a wide Thousandths column, so 7 counters (3 across) stay inside it."""
    s = pvd(counts, cw=100, r=19)
    i = s.index('<rect data-cell="0" x="303"')
    t = s[i:].replace('width="100"', 'width="144"').replace('font-size="14.090909090909092"', 'font-size="18"')
    t = _re.sub(r'(<(?:text|circle)\b[^>]*? c?x=")([0-9.]+)', lambda m: f"{m.group(1)}{float(m.group(2)) + 22:.1f}" if float(m.group(2)) > 300 else m.group(0), t)
    return s[:i].replace('viewBox="0 0 406 ', 'viewBox="0 0 450 ').replace('width="406"', 'width="450"') + t

import svg

PV = lambda d: {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": d}
NL = lambda a, b: {"k": "numberline", "from": a, "to": b, "step": round((b - a) / 10, 4), "labels": "all"}

L = dict(
    id="G4_Thousandths_as_decimals", warm_h=40, check_h=46,
    tools=["pvchart", "numberline", "decimalgrid", "counters", "grid"],
    grade="Grade 4",
    title="Thousandths as decimals",
    ican="I can read and write thousandths as decimals.",
    ccss="4.NBT.A.1, 5.NBT.A.3",
    wrm="WRM Year 5 · Spring Block 3 · Step 6",
    student_intro="In this lesson we will write thousandths as decimals with 3 decimal places.",
    warm4=[
        calc("9 × 6 =", "54", "Multiply", "fluency"),
        Wm(f'Write 47 hundredths as a decimal.{big("{B}")}', "0.47", "Write 47 hundredths as a decimal.", "Decimals", "last week"),
        Wm(f'Find {sf(1, 4)} of 20.{big("{B}")}', "5", "Find 1 quarter of 20.", "Fractions", "last month"),
        calc("624 + 758 =", "1,382", "Add", "last term"),
    ],
    prereq=[
        dict(q=f'Write 23 hundredths<br>as a decimal.{big("{B}")}', a="0.23", slide="Write 23 hundredths as a decimal."),
        dict(q=big("10 hundredths = {B} tenth"), a="1", slide="10 hundredths = ___ tenth"),
        dict(q=f'What is the 4 worth<br>in 0.34?{big("{B}")}', a="0.04", slide="What is the 4 worth in 0.34?"),
    ],
    intro=dict(
        vocab=[("thousandths", "1 whole split into 1,000 equal parts"), ("placeholder zero", "a 0 that holds an empty place"),
               ("partition", "split a number into parts")],
        svg=pvd([0, 4, 3, 4], cw=100, r=19),
        rule="1 hundredth = 10 thousandths. The third place after the decimal point is thousandths. 1 thousandth = 0.001. 4 tenths, 3 hundredths and 4 thousandths is 0.434.",
        stem="The digit ___ is in the thousandths place, so it is worth ___.",
    ),
    ido=[
        dict(prompt="Write the number on the chart.", svg=pvd([0, 4, 3, 4], cw=100, r=19),
             work=fr("The decimal is {B}"), a="0.434 (4 tenths, 3 hundredths, 4 thousandths)"),
        dict(prompt="The line goes from 0.77 to 0.78. Find the number at the arrow.", svg=nline(0.77, 0.78, 10, arrows={0.773: "A"}, labels="ends", w=420, fs=24),
             work=fr("A = {B}"), a="0.773"),
    ],
    wedo=[
        dict(prompt="Break apart 0.137. Complete.", svg=pvd_wide([0, 1, 3, 7]), work=fr("0.137 = 0.1 + {B} + {B}"), a="0.03 + 0.007"),
        dict(prompt="Break apart 0.137 another way. Complete.", work=fr("0.137 = 0.1 + 0.02 + {B}"), a="0.017"),
        dict(prompt="Write the sum as a decimal.", work=big(f'{sf(7, 10)} + {sf(3, 100)} + {sf(9, 1000)} = {{B}}'), a="0.739"),
        dict(prompt="Dawood says: “3 ones, 5 tenths and 1 thousandth is 3.51.” Is Dawood right?",
             svg=svg.speech("Dawood", "3 ones, 5 tenths and|1 thousandth is 3.51", 190), work=yes_no() + fr("The number is {B}"),
             a="No. There are 0 hundredths: 3.501."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the number on the chart.", svg=pvd([0, 2, 1, 6], cw=100, r=19), work=fr("The decimal is {B}"), a="0.216"),
        dict(stars=1, prompt="Which decimal is 1 thousandth? Circle it.", work=mc(["0.1", "0.01", "0.001", "1,000"]), a="c) 0.001"),
        dict(stars=1, prompt="Complete.", work=frs("0.5 + 0.06 + 0.008 = {B}", "0.004 + 0.3 = {B}"), a="0.568. 0.304."),
        dict(stars=2, wide=True, prompt="Mark and label each point on the number line: A 0.532, B 0.535, C 0.538",
             svg=W(nline(0.53, 0.54, 10, labels="ends", w=680, top=60, fs=26)), work="",
             a="A on the 2nd mark after 0.53. B on the middle mark. C on the 8th mark."),
        dict(stars=2, prompt="Write each sum as a decimal.", work=big(f'2 + {sf(7, 100)} + {sf(1, 1000)} = {{B}}') + big(f'{sf(2, 10)} + {sf(7, 1000)} = {{B}}'),
             a="2.071. 0.207."),
        dict(stars=2, wide=True, prompt="Complete the expanded form of 7.462. Then write 7.462 in words.",
             work=big(f'7.462 = 7 × 1 + 4 × {sf(1, 10)}') + big(f'+ {{B}} × {sf(1, 100)} + {{B}} × {sf(1, 1000)}') + lines(1),
             a="6 and 2. Seven and four hundred sixty-two thousandths."),
        dict(stars=3, prompt="Circle True or False for each one.", wide=True,
             work=tf_rows("0.009 = 9 thousandths", "0.05 = 5 thousandths", "0.47 = 0.470"), a="True. False (0.05 = 5 hundredths). True."),
        dict(stars=3, prompt="Amir says: “0.504 = 0.5 + 0.004.” Noor says: “0.504 = 0.4 + 0.104.” Who is right? Explain.",
             work=choices(["Amir", "Noor", "both"]) + lines(1),
             a="Both. 0.5 + 0.004 = 0.504. 0.4 + 0.104 = 0.504 (1 tenth was changed to 100 thousandths)."),
    ],
    exit=[
        dict(wide=True, prompt="Write the sum as a decimal.", work=big(f'{sf(6, 10)} + {sf(2, 100)} + {sf(5, 1000)} = {{B}}'), a="0.625"),
        dict(wide=True, prompt="Write the number: 2 ones, 4 tenths and 2 thousandths.", work=fr("The number is {B}"), a="2.402"),
    ],
)

# ---------- Guide D (Y5 Spr B3 Step 6), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 3 · Step 6 · Thousandths as decimals"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The third place after the decimal point is thousandths: “The digit ___ is in the thousandths place, so it is worth ___.”</p>
<div class="dnm"><b>Do not miss:</b> 1 thousandth = 0.001 (not 0.01). 10 thousandths = 1 hundredth. An empty column needs a placeholder zero (2.402, not 2.42).</div>
<h4>Key model</h4><p>A Ones / Tenths / Hundredths / Thousandths chart with counters (0.1, 0.01, 0.001) and a number line split into thousandths.</p>
<h4>Avoid</h4><p>Reading digits with no place value (“point four three four” with no column names). Dropping the placeholder zero.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply facts (fluency), hundredths as decimals (last week), unit fraction of an amount (last month), column addition (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>23 hundredths = 0.23.</li><li>10 hundredths = 1 tenth.</li><li>The 4 in 0.34 is 0.04.</li></ul>
<div class="dnm"><b>Gate:</b> if tenths and hundredths on the chart are not secure, build 2-place numbers with counters first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>thousandths</b> = 1 whole split into 1,000 equal parts</li><li><b>placeholder zero</b> = a 0 that holds an empty place</li><li><b>break apart</b> = split a number into parts</li></ul>
<h4>Teacher words</h4><ul><li>“Is 1 thousandth 0.01 or 0.001?”</li><li>“There are no hundredths. What do we write to hold the place?”</li></ul>
<h4>Routine</h4><p>Count each column → write one digit per column → 0 for an empty column → read it back with the column names.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Chart: 4 tenths, 3 hundredths, 4 thousandths = 0.434.</li><li>Number line 0.77 to 0.78: 0.77 = 0.770, so each step is 1 thousandth. The arrow is 0.773.</li></ol>
<h4>Watch for</h4><ul><li><b>0.01 for 1 thousandth:</b> “Count the places: tenths, hundredths, thousandths. 0.001.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A builds 0.137 with counters. B breaks it apart. Then swap one 0.01 for ten 0.001 and break apart again.</p>
<h4>Watch for</h4><ul><li><b>3.51 for 3 ones, 5 tenths, 1 thousandth:</b> “Where are the hundredths? Write 0 to hold the place: 3.501.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Charts and counters on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: read counters, name each place, write to 3 places. Leave Amir and Noor (★★★) until reading is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>6 tenths + 2 hundredths + 5 thousandths = 0.625: fraction sum to decimal.</li><li>2 ones, 4 tenths, 2 thousandths = 2.402: placeholder zero.</li></ul>
<h4>Show call</h4><p>Show 3 ways to break apart of 0.504. “Who is right? Where are the hundredths?” (All right; the 0 holds the hundredths.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The digit ___ is in the thousandths place, so it is worth ___.” “___ = ___ + ___ + ___.”</p><h4>Support</h4><p>Place value chart to thousandths, counters (1, 0.1, 0.01, 0.001), number lines in thousandths.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for box 1; place value chart for box 2; bar model for box 3; grid paper for box 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: thousandths, placeholder zero and break apart.",
                       point="Each column is 10 times smaller than the one on its left: 1 hundredth splits into 10 thousandths. The column gives the value.",
                       ell="Say “thousandths” and “thousands” slowly; point to the column each time. Choral, partner, alone.",
                       student="“The digit 4 is in the thousandths place, so it is worth 0.004.”",
                       tier2="A chart with counters: exchange one 0.01 counter for ten 0.001 counters.",
                       watch="Writing 0.01 for 1 thousandth. Response: “Count the places after the point: 1, 2, 3. The third is thousandths.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we write hundredths as a decimal.", point="23 hundredths = 2 tenths and 3 hundredths = 0.23.",
        say="“How many tenths? How many hundredths?”", ell="Frame: “23 hundredths is zero point two three.”", tier2="Shade 23 squares on a hundred square.",
        watch="Writing 0.023. Response: “Hundredths is the second place after the point.”", tools=[{"k": "decimalgrid", "shaded": 23}]),
    _gd(intro="In this problem we exchange hundredths for a tenth.", point="10 hundredths fill 1 column of the hundred square: 1 tenth.",
        say="“How many hundredths make 1 tenth?”", ell="Frame: “10 hundredths make 1 tenth.”", tier2="Exchange 10 counters of 0.01 for 1 counter of 0.1.",
        watch="Writing 10. Response: “10 hundredths is 1 tenth. Show it on the grid.”", tools=[{"k": "decimalgrid", "shaded": 10}]),
    _gd(intro="In this problem we find the value of a digit.", point="The 4 in 0.34 is in the hundredths column: 0.04.",
        say="“Which column is the 4 in?”", ell="Frame: “The 4 is in the ___ column. It is worth ___.”", tier2="Write 0.34 in a chart.",
        watch="Saying 4 tenths. Response: “Tenths is the first place after the point.”",
        stuck="Gate: if place value to hundredths is not secure, build 2-place numbers with counters first.", tools=[PV("0.34")]),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we read a chart to thousandths.", point="4 tenths, 3 hundredths, 4 thousandths = 0.434. One digit for each column.",
        steps="1. Count the tenths. 2. Count the hundredths. 3. Count the thousandths. 4. Write 0, the point, then the digits.",
        say="“The third place after the point is thousandths.”", student="“There are 4 tenths, 3 hundredths and 4 thousandths. The decimal is 0.434.”",
        ell="Point to each column and name it. Students echo.", tier2="Counters on a real chart; write the digit under each column.",
        watch="Writing 0.4034 or 434. Response: “One digit for each column.”", tools=[PV("0.434")]),
    _gd(intro="In this problem we read a number line in thousandths.", point="0.77 = 0.770 and 0.78 = 0.780. 10 equal steps, so each step is 0.001. The arrow is 3 steps on: 0.773.",
        steps="1. Write the ends as thousandths: 0.770 and 0.780. 2. Count the steps: 10. 3. Count on from 0.770 to the arrow.",
        say="“0.77 is 770 thousandths. What is 1 step?”", student="“Each step is 1 thousandth. The arrow is at 0.773.”",
        ell="Count on together: “0.771, 0.772, 0.773.”", tier2="Number the marks 0 to 10 first.",
        watch="Reading 0.8 or 0.73. Response: “Count from 0.770 in thousandths.”", tools=[NL(0.77, 0.78)]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we break apart 0.137.", point="0.137 = 0.1 + 0.03 + 0.007: each column gives one part.",
        say="“What is each column worth?”", ell="Frame: “0.137 = ___ + ___ + ___.”", tier2="Move each column of counters into its own group.",
        watch="Writing 0.3 and 0.7. Response: “3 hundredths is 0.03. 7 thousandths is 0.007.”", tools=[PV("0.137")]),
    _gd(intro="In this problem we break apart 0.137 another way.", point="Change 1 hundredth into 10 thousandths: 0.1 + 0.02 + 0.017.",
        say="“We have 2 hundredths now. Where did the other hundredth go?”", ell="Frame: “1 hundredth is 10 thousandths.”",
        tier2="Exchange a real 0.01 counter for ten 0.001 counters.", watch="Writing 0.007. Response: “Check: 0.1 + 0.02 + 0.007 = 0.127, not 0.137.”",
        tools=[PV("0.137")]),
    _gd(intro="In this problem we write a fraction sum as a decimal.", point="7 tenths, 3 hundredths, 9 thousandths: one digit in each column, 0.739.",
        say="“Which column does each fraction go in?”", ell="Read each fraction: “7 tenths, 3 hundredths, 9 thousandths.”",
        tier2="Write each digit in a blank chart.", watch="Writing 7.39. Response: “No ones. Tenths start after the point.”", tools=[PV("0.739")]),
    _gd(intro="In this problem we check Dawood's number.", point="3 ones, 5 tenths, 0 hundredths, 1 thousandth = 3.501. 3.51 has 1 hundredth.",
        say="“Is there a hundredths digit? What holds the place?”", student="“Dawood is not right. The number is 3.501.”",
        ell="Frame: “Dawood is not right because ___.”", tier2="Build 3.51 and 3.501 on 2 charts.",
        watch="Agreeing with Dawood. Response: “Where is the 1 in 3.51? Which column?”", tools=[PV("3.501")]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we write the number on the chart.", point="★ 2 tenths, 1 hundredth, 6 thousandths = 0.216.",
        steps="1. Count each column. 2. Write 0 for the ones. 3. Point, then 2, 1, 6.",
        tell="“One digit for each column. Read it back with the column names.”", ell="Frame: “There are ___ tenths, ___ hundredths and ___ thousandths.”",
        tier2="Counters on a real chart.", watch="Writing 216. Response: “Show the 0 ones and the point.”", tools=[PV("0.216")]),
    _gd(intro="In this problem we choose 1 thousandth.", point="★ 1 thousandth is the third place after the point: 0.001.",
        steps="1. Say each choice with column names. 2. Find the 1 in the thousandths place. 3. Circle it.",
        tell="“Look out: 1,000 is one thousand, not one thousandth.”", ell="Say “thousandth” and “thousand”: point to the chart each time.",
        tier2="Write each choice in a chart.", watch="Circling 0.01. Response: “0.01 is 1 hundredth.”", tools=[PV("0.001")]),
    _gd(intro="In this problem we put parts together.", point="★ 0.5 + 0.06 + 0.008 = 0.568. 0.004 + 0.3 = 0.304 (0 hundredths).",
        steps="1. Name the column of each part. 2. Write each digit in its column. 3. Write 0 in an empty column.",
        tell="“Look at the column of each part, not the order.”", ell="Frame: “___ tenths and ___ thousandths is ___.”",
        tier2="Counters on a chart for each part.", watch="Writing 0.34 for 0.004 + 0.3. Response: “Where are the hundredths? Hold the place with 0.”", tools=[PV("0.304")]),
    _gd(intro="In this problem we mark thousandths on a number line.", point="★★ 0.53 = 0.530 and 0.54 = 0.540. Each step is 0.001.",
        steps="1. Write the ends as 0.530 and 0.540. 2. Each mark is 1 thousandth. 3. Count on and mark A, B, C.",
        tell="“0.535 is halfway between the ends.”", ell="Frame: “0.532 is 2 steps after 0.530.”", tier2="Number the marks 0 to 10 first.",
        watch="Putting 0.535 near 0.54. Response: “5 steps of 10 is halfway.”", tools=[NL(0.53, 0.54)]),
    _gd(intro="In this problem we write fraction sums as decimals.", point="★★ 2 + 7 hundredths + 1 thousandth = 2.071. 2 tenths + 7 thousandths = 0.207.",
        steps="1. Write the ones. 2. Put each fraction in its column. 3. 0 in any empty column.",
        tell="“Check every column after the point has a digit.”", ell="Read each fraction with its column name.",
        tier2="A blank chart to write the digits in.", watch="Writing 2.71 or 0.27. Response: “Which column is empty? Write 0.”", tools=[PV("2.071")]),
    _gd(intro="In this problem we write expanded form and word form.", point="★★ Each digit times its place value: 7 × 1 + 4 × one tenth + 6 × one hundredth + 2 × one thousandth.",
        steps="1. Find the digit in each column. 2. Write it times the place value. 3. Words: the whole number, “and”, then the digits after the point as thousandths.",
        tell="“Say “and” for the decimal point.”", ell="Frame: “Seven and ___ thousandths.” Read it chorally.",
        tier2="Write 7.462 in a chart above the expanded form.", watch="Writing 62 in a box. Response: “One digit for each place.”", tools=[PV("7.462")]),
    _gd(intro="In this problem we check if each statement is true.", point="★★★ 0.009 is 9 thousandths. 0.05 is 5 hundredths. 0.47 = 0.470 (47 hundredths = 470 thousandths).",
        steps="1. Read one line. 2. Write the number in a chart. 3. Same value: True. Not the same: False.",
        tell="“A 0 at the end does not change the value.”", ell="Teach True = right, False = not right.",
        tier2="Build each one with counters.", watch="Calling 0.05 = 5 thousandths true. Response: “Which column is the 5 in?”", tools=[PV("0.47")]),
    _gd(intro="In this problem we check 2 ways to break apart of 0.504.", point="★★★ Both are right. 1 tenth = 100 thousandths, so 0.4 + 0.104 = 0.504.",
        steps="1. Add Amir's parts. 2. Add Noor's parts. 3. Compare with 0.504. 4. Explain.",
        tell="“Add each one. Is it 0.504?”", ell="Frame: “___ is right because ___ + ___ = 0.504.”",
        tier2="Counters: swap one 0.1 for ten 0.01.", watch="Saying only Amir. Response: “Add 0.4 and 0.104. What do you get?”", reveals="Breaking apart in different ways with exchange."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write a fraction sum as a decimal.", point="6 tenths + 2 hundredths + 5 thousandths = 0.625.", reveals="Fraction sum to a 3-place decimal.",
        ell="Read it aloud.", tier2="Allow a chart.", watch="Writing 6.25. Note it; reteach the columns."),
    _gd(intro="In this problem we write a number with an empty column.", point="2 ones, 4 tenths, 0 hundredths, 2 thousandths = 2.402.", reveals="Placeholder zero.",
        ell="Read it aloud. Point to the box.", tier2="Allow a chart.", watch="Writing 2.42. Note it; reteach the placeholder zero."),
]): p["guide"] = g
big_boxes(L)
finish(L)


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add(L, sec, items):
    """items: one (tools or None, support) per problem. tools are added only to a note with no Tools row."""
    assert len(items) == len(L[sec]), (L["id"], sec, len(items), len(L[sec]))
    for p, (tools, sup) in zip(L[sec], items):
        g = p.get("guide", "")
        if tools and 'class="gtools"' not in g:
            g = _gd0(tools=tools) + g
        p["guide"] = g + _gd0(support=sup)

DG = lambda n: {"k": "decimalgrid", "shaded": n}
NLM = lambda a, b, m: {"k": "numberline", "from": a, "to": b, "step": round((b - a) / 10, 4), "labels": "ends", "marks": m, "decimals": 3}
_add(L, "prereq", [
    (None, _sup(["Shade 23 small squares on a hundred grid: 2 full columns and 3 more.", "2 columns are 2 tenths. 3 squares are 3 hundredths."],
                ["Draw an O | t | h chart. Write 0, 2, 3.", "Read it: 0.23."], "“23 hundredths is 2 tenths and 3 hundredths: 0.23.”", [DG(23), PV("0.23")])),
    (None, _sup(["Put 10 hundredths counters in a row.", "Swap them for 1 tenth counter."], ["Shade 10 small squares on a hundred grid: 1 full column."],
                "“10 hundredths fill 1 column. That is 1 tenth.”", [DG(10)])),
    (None, _sup(["Build 0.34 with counters: 3 tenths, 4 hundredths.", "Point to the 4 hundredths counters: 4 × 0.01 = 0.04."], ["Write 0.34 in a chart. Shade the hundredths column."],
                "“The 4 is in the hundredths column, so it is worth 0.04.”", [PV("0.34"), DG(34)])),
])
_add(L, "ido", [
    (None, _sup(["Build 0.434: 4 counters of 0.1, 3 of 0.01, 4 of 0.001.", "Write one digit under each column: 0.434."],
                ["Draw the O t h th chart. Write 0, 4, 3, 4 in the columns."], "“The third place after the point is thousandths.”", [PV("0.434")])),
    (None, _sup(["Write 0.770 and 0.780 on cards at the ends of a floor line with 10 steps.", "Walk 3 steps from 0.770: 0.771, 0.772, 0.773."],
                ["Number line 0.770 to 0.780. Number the steps 1 to 10.", "The arrow is on step 3."], "“Each step is 1 thousandth.”", [NLM(0.77, 0.78, [0.773])])),
])
_add(L, "wedo", [
    (None, _sup(["Build 0.137 with counters.", "Move each column into its own group: 0.1, 0.03, 0.007."], ["Draw a part-whole model: whole 0.137, parts 0.1, 0.03, 0.007."],
                "“Each column gives one part.”", [PV("0.137"), {"k": "partwhole", "whole": "0.137", "parts": ["0.1", "0.03", "0.007"]}])),
    (None, _sup(["Build 0.137. Swap 1 hundredth counter for 10 thousandths counters.", "Now 1 tenth, 2 hundredths, 17 thousandths."],
                ["Part-whole model: whole 0.137, parts 0.1, 0.02, ?."], "“1 hundredth is 10 thousandths. The total is the same.”",
                [PV("0.137"), {"k": "partwhole", "whole": "0.137", "parts": ["0.1", "0.02", "?"]}])),
    (None, _sup(["Put 7 tenths, 3 hundredths and 9 thousandths counters on a chart.", "Read the chart: 0.739."], ["Write each fraction's digit in its column of a blank chart."],
                "“Each fraction tells us the column.”", [PV("0.739")])),
    (None, _sup(["Build 3 ones, 5 tenths, 1 thousandth on a chart.", "The hundredths column is empty: write 0. Read 3.501.", "Build 3.51 too: the 1 is in the hundredths."],
                ["Draw 2 charts: 3.501 and 3.51. Compare the 1."], "“An empty column needs a placeholder zero.”", [PV("3.501"), PV("3.51")])),
])
_add(L, "youdo", [
    (None, _sup(["Build 0.216 with counters: 2 tenths, 1 hundredth, 6 thousandths.", "Write the digits in order: 0.216."], ["Chart with 0, 2, 1, 6 under O t h th."],
                "“One digit for each column.”", [PV("0.216")])),
    (None, _sup(["Write each choice in a chart with counters.", "Find the one with 1 counter in the thousandths column."], ["Chart: 0.1, 0.01, 0.001 in 3 rows. Shade the thousandths column."],
                "“Thousandths is the third place after the point.”", [PV("0.001"), PV("0.01")])),
    (None, _sup(["Put 5 tenths, 6 hundredths, 8 thousandths on a chart: 0.568.", "Then 3 tenths and 4 thousandths: the hundredths is empty, 0.304."],
                ["Write each part in its column of a blank chart.", "Write 0 in any empty column."], "“Look at the column of each part.”", [PV("0.568"), PV("0.304")])),
    (None, _sup(["Floor line with 10 steps from 0.530 to 0.540.", "Stand on step 2 (A), step 5 (B), step 8 (C)."],
                ["Number the marks 1 to 10 under the line.", "Mark A, B, C on marks 2, 5, 8."], "“Each mark is 1 thousandth. 0.535 is halfway.”", [NLM(0.53, 0.54, [0.532, 0.535, 0.538])])),
    (None, _sup(["Build 2 ones, 7 hundredths, 1 thousandth: 2.071.", "Build 2 tenths, 7 thousandths: 0.207."], ["Write each digit in its column. 0 in empty columns."],
                "“Check every column after the point has a digit.”", [PV("2.071"), PV("0.207")])),
    (None, _sup(["Build 7.462 with counters.", "Count each column: 7 ones, 4 tenths, 6 hundredths, 2 thousandths."], ["Chart above the expanded form: draw an arrow from each digit to its box."],
                "“Each digit times its place value.”", [PV("7.462")])),
    (None, _sup(["Build each number with counters on a chart.", "0.05: the 5 is in the hundredths. 0.47 and 0.470: the same counters."],
                ["Shade a hundred grid for 0.47: 47 squares. 0.470 shades the same."], "“A 0 at the end does not change the value.”", [PV("0.05"), DG(47)])),
    ([PV("0.504"), {"k": "partwhole", "whole": "0.504", "parts": ["0.4", "0.104"]}],
     _sup(["Build 0.504: 5 tenths, 4 thousandths.", "Amir: split off 0.004. Noor: swap 1 tenth for 100 thousandths, split 0.4 and 0.104."],
          ["Two part-whole models with whole 0.504.", "Check each: add the parts."], "“Both parts add to 0.504, so both are right.”",
          [{"k": "partwhole", "whole": "0.504", "parts": ["0.5", "0.004"]}, {"k": "partwhole", "whole": "0.504", "parts": ["0.4", "0.104"]}])),
])
_add(L, "exit", [
    ([PV("0.625")], _sup(["Put 6 tenths, 2 hundredths, 5 thousandths counters on a chart.", "Read it: 0.625."], ["Write each digit in its column of a blank chart."],
                        "“Each fraction tells us the column.”", [PV("0.625")])),
    ([PV("2.402")], _sup(["Build 2 ones, 4 tenths, 2 thousandths.", "The hundredths is empty: write 0. Read 2.402."], ["Chart with 2, 4, 0, 2. Circle the placeholder 0."],
                        "“An empty column needs a placeholder zero.”", [PV("2.402")])),
])

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 9 × 6.", steps=["Think 9 groups of 6.", "10 sixes are 60.", "Take 1 six away: 54."],
         point="9 × 6 is 9 groups of 6: 10 groups are 60, so 9 groups are 6 less, 54.", ell="Frame: “9 groups of 6 is 54.”",
         tier2="Read down the 6 column of the multiplication chart to row 9.", watch="Writing 56. Response: “10 sixes take away 1 six.”",
         tools=[{"k": "multchart", "col": 6, "hit": [9, 6]}],
         support=_sup(["Make 9 rows of 6 counters.", "Count 5 rows: 30, then 4 rows: 24. 54."], ["Draw a 9 by 6 array. Split it after 5 rows."],
                      "“5 sixes and 4 sixes make 9 sixes.”", [{"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}])),
    _gd0(intro="In this box we write 47 hundredths as a decimal.", steps=["47 hundredths = 4 tenths and 7 hundredths.", "Write 0, the point, 4, 7.", "0.47."],
         point="10 hundredths make 1 tenth, so 47 hundredths is 4 tenths and 7 hundredths: 0.47.", ell="Frame: “47 hundredths is 0.47.”",
         tier2="Shade 47 squares on a hundred grid.", watch="Writing 0.047 or 47. Response: “Hundredths is the second place.”",
         tools=[DG(47), {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.47"}],
         support=_sup(["Shade 47 squares on a hundred grid: 4 full columns and 7.", "4 columns are 4 tenths."], ["O t h chart: 0, 4, 7."],
                      "“47 hundredths is 4 tenths and 7 hundredths.”", [DG(47)])),
    _gd0(intro="In this box we find 1 quarter of 20.", steps=["Share 20 into 4 equal groups.", "Each group has 5.", "Write 5."],
         point="1 quarter means 1 of 4 equal parts. 20 ÷ 4 = 5.", ell="Frame: “1 quarter of 20 is 5.”",
         tier2="Share 20 counters onto 4 plates.", watch="Writing 4 or 80. Response: “Share 20 into 4 equal parts.”",
         tools=[{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}],
         support=_sup(["Share 20 counters onto 4 plates, 1 at a time.", "Count one plate: 5."], ["Draw a bar of 20 cut into 4 equal parts. Write 5 in each."],
                      "“A quarter is 1 of 4 equal parts.”", [{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}])),
    _gd0(intro="In this box we add 624 + 758.", steps=["Ones: 4 + 8 = 12. Write 2, regroup 1 ten.", "Tens: 2 + 5 + 1 = 8.", "Hundreds: 6 + 7 = 13. Write 1,382."],
         point="10 ones make 1 ten and 10 hundreds make 1 thousand, so we exchange.", ell="Frame: “10 ones make 1 ten.”",
         tier2="Base 10 on a place value chart.", watch="Writing 1,372 (forgot the regrouped ten). Response: “Where did the extra ten go?”",
         tools=[{"k": "column", "op": "+", "a": 624, "b": 758}],
         support=_sup(["Build 624 and 758 with base 10.", "Join the ones: 12. Swap 10 ones for 1 ten.", "Join the tens: 8. Join the hundreds: 13: swap 10 for 1 thousand."],
                      ["Column method on grid paper with the regrouped digits written small."], "“When a column makes 10 or more, we exchange.”",
                      [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 624}, {"k": "column", "op": "+", "a": 624, "b": 758}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 6}],
        [{"k": "decimalgrid", "shaded": 47}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.47"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.47"]}],
        [{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}, {"k": "barbuilder", "story": "Find 1 4 of 20.", "target": {"mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}}, {"k": "equalgroups", "groups": 4, "each": 5, "total": 20}],
        [{"k": "column", "op": "+", "a": 624, "b": 758}, {"k": "base10", "a": 624, "b": 758, "op": "+"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 624}],
    ],
    "prereq": [
        [{"k": "decimalgrid", "shaded": 23}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.23"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.23"]}],
        [{"k": "decimalgrid", "shaded": 10}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.1"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.1"]}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.34"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.34"]}, {"k": "decimalgrid", "shaded": 34}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.434"}, {"k": "thousandgrid", "shaded": 434}, {"k": "numberline", "from": "0.43", "to": "0.44", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.434"]}],
        [{"k": "numberline", "from": 0.77, "to": 0.78, "step": 0.001, "labels": "all"}, {"k": "pvchart", "digits": "0.77"}, {"k": "zoomline", "n": "0.77", "from": "0.77", "to": "0.78", "levels": 2}],
    ],
    "wedo": [
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.137"}, {"k": "thousandgrid", "shaded": 137}, {"k": "numberline", "from": "0.13", "to": "0.14", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.137"]}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.137"}, {"k": "thousandgrid", "shaded": 137}, {"k": "numberline", "from": "0.13", "to": "0.14", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.137"]}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.739"}, {"k": "thousandgrid", "shaded": 739}, {"k": "numberline", "from": "0.73", "to": "0.74", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.739"]}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "3.501"}, {"k": "numberline", "from": "3.5", "to": "3.51", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["3.501"]}, {"k": "zoomline", "n": "3.51", "from": 3, "to": 4, "levels": 2}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.216"}, {"k": "thousandgrid", "shaded": 216}, {"k": "numberline", "from": "0.21", "to": "0.22", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.216"]}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.001"}, {"k": "thousandgrid", "shaded": 1}, {"k": "numberline", "from": 0, "to": "0.01", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.001"]}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.304"}, {"k": "thousandgrid", "shaded": 304}, {"k": "numberline", "from": "0.3", "to": "0.31", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.304"]}],
        [{"k": "numberline", "from": 0.53, "to": 0.54, "step": 0.001, "labels": "all"}, {"k": "pvchart", "digits": "0.53"}, {"k": "zoomline", "n": "0.53", "from": "0.53", "to": "0.54", "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "2.071"}, {"k": "thousandgrid", "shaded": 207}, {"k": "numberline", "from": "2.07", "to": "2.08", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["2.071"]}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "7.462"}, {"k": "numberline", "from": "7.46", "to": "7.47", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["7.462"]}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.47"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.47"]}, {"k": "decimalgrid", "shaded": 47}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.504"}, {"k": "thousandgrid", "shaded": 504}, {"k": "numberline", "from": "0.5", "to": "0.51", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.504"]}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.625"}, {"k": "thousandgrid", "shaded": 625}, {"k": "numberline", "from": "0.62", "to": "0.63", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.625"]}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "2.402"}, {"k": "numberline", "from": "2.4", "to": "2.41", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["2.402"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}, {"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}),
        ({"k": "decimalgrid", "shaded": 47}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.47"}),
        ([{"k": "sharemat", "total": 20, "groups": 4, "mode": "share", "answer": 5}, {"k": "equalgroups", "groups": 4, "each": 5, "total": 20}], {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}),
        ([{"k": "base10", "a": 624, "b": 758, "op": "+"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 624}], {"k": "column", "op": "+", "a": 624, "b": 758}),
    ],
    "prereq": [
        ({"k": "decimalgrid", "shaded": 23}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.23"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.1"}, {"k": "decimalgrid", "shaded": 10}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.34"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.34"}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.434"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.434"}),
        ([{"k": "zoomline", "n": "0.77", "from": "0.77", "to": "0.78", "levels": 2}, {"k": "numberline", "from": 0.77, "to": 0.78, "step": 0.001, "labels": "all"}], {"k": "numberline", "from": 0.77, "to": 0.78, "step": 0.001, "labels": "ends", "marks": [0.773], "decimals": 3}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.137"}, {"k": "partwhole", "whole": "0.137", "parts": ["0.1", "0.03", "0.007"]}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.137"}, {"k": "partwhole", "whole": "0.137", "parts": ["0.1", "0.02", "?"]}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.739"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.739"}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "3.501"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "3.501"}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.216"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.216"}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.001"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.001"}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.568"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.568"}),
        ([{"k": "zoomline", "n": "0.53", "from": "0.53", "to": "0.54", "levels": 2}, {"k": "numberline", "from": 0.53, "to": 0.54, "step": 0.001, "labels": "all"}], {"k": "numberline", "from": 0.53, "to": 0.54, "step": 0.001, "labels": "ends", "marks": [0.532, 0.535, 0.538], "decimals": 3}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "2.071"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "2.071"}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "7.462"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "7.462"}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.05"}, {"k": "decimalgrid", "shaded": 47}),
        ({"k": "partwhole", "whole": "0.504", "parts": ["0.5", "0.004"]}, {"k": "partwhole", "whole": "0.504", "parts": ["0.5", "0.004"]}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.625"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.625"}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "2.402"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "2.402"}),
    ],
})
# ---- end best tools ----
