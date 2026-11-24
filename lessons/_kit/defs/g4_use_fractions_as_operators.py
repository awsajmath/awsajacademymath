"""G4 · Use fractions as operators.
Sources: WRM Y5 Spring Block 2 (Fractions B) Step 7 teaching slides, worksheet, TA pre-teach and its Guide D teaching
guide (Curriculum Hub). Pictures are redrawn: the same bar model read two ways, 6 lots of 1/3 (6 thirds = 2) and
1/3 of 6 (6 ÷ 3 = 2), fractions stacked (never a slash).
Built by year batch yb37 in the new design (warm4, intros, tools, calc cells, test formats, work grids)."""
from defs._yb37 import (_gd, fr, frs, big, calc, Wm, pick, lines, yes_no, mc, tf_rows, choices, warm_guide, big_boxes, finish,
                        frac_bar)
from defs._yb37_frac import bar2
import svg

L = dict(
    id="G4_Use_fractions_as_operators", warm_h=30, check_h=46,
    tools=["barmodel", "fractionbar", "counters", "multchart", "grid"],
    grade="Grade 4",
    title="Use fractions as operators",
    ican="I can see that × a fraction and “of” give the same answer, and choose the easier way.",
    ccss="4.NF.B.4",
    wrm="WRM Year 5 · Spring Block 2 · Step 7",
    student_intro="In this lesson we will see that × a fraction and “of” give the same answer, and choose the easier way.",
    warm4=[
        calc("7 × 8 =", "56", "Multiply", "fluency"),
        Wm(big("3/5 of 20 = {B}"), "12", "3/5 of 20 = ___", "Fractions", "last week"),
        Wm("Write 9/4 as a mixed number." + big("{B} {F}"), "2 1/4", "Write 9/4 as a mixed number.", "Fractions", "last month"),
        calc("4,000 − 1,265 =", "2,735", "Subtract", "last term"),
    ],
    prereq=[
        dict(q=big("12 ÷ 3 = {B}"), a="4", slide="12 ÷ 3 = ___"),
        dict(q=big("8/4 = {B}"), a="2", slide="8/4 = ___ wholes"),
        dict(q=big("2 × 3/5 = {F}"), a="6/5", slide="2 × 3/5 = ___"),
    ],
    intro=dict(
        vocab=[("unit fraction", "1 part of the whole, like 1/3"), ("product", "the answer when we multiply"),
               ("commutative", "we can multiply in any order: 1/3 × 6 = 6 × 1/3")],
        svg=bar2(3, ["2", "2", "2"], total="6", shade=1, frac=(1, 3)),
        rule="1/3 × 6 is 6 thirds: 6/3 = 2. 1/3 of 6 is 6 ÷ 3 = 2. Same answer! × a fraction and “of” mean the same.",
        stem="___ × ___ is the same as ___ of ___.",
    ),
    ido=[
        dict(wide=True, prompt="Find 1/3 × 6 and 1/3 of 6.", svg=bar2(3, ["2", "2", "2"], total="6", shade=1, frac=(1, 3)),
             work=frs("1/3 × 6 = 6/3 = {B}", "1/3 of 6 = 6 ÷ 3 = {B}"), a="2. 2."),
        dict(wide=True, prompt="Find 2/3 of 6 and 2/3 × 6.", svg=bar2(3, ["2", "2", "2"], total="6", shade=2, frac=(2, 3)),
             work=frs("2/3 of 6 = 6 ÷ 3 × 2 = {B}", "2/3 × 6 = 12/3 = {B}"), a="4. 4."),
    ],
    wedo=[
        dict(prompt="Complete.", work=frs("1/4 × 12 = {B}", "1/4 of 12 = {B}"), a="3. 3."),
        dict(prompt="Complete.", work=frs("3/4 × 12 = {B}", "3/4 of 12 = {B}"), a="9. 9."),
        dict(prompt="Which is easier to work out: 1/5 × 7 or 1/5 of 7? Circle. Explain.", work=f'<p class="frame">{pick("1/5 × 7", "1/5 of 7")}</p>' + lines(1),
             a="1/5 × 7 = 7/5 = 1 2/5. 5 is not a factor of 7, so 7 ÷ 5 is hard. Multiplying is easier."),
        dict(prompt="A water bottle holds 750 ml. Mona drinks 2/5 of it. How much does she drink?", work=fr("{B} ml"),
             a="300 ml (750 ÷ 5 = 150, 150 × 2 = 300)"),
    ],
    youdo=[
        dict(stars=1, prompt="Use the bar model. Complete.", svg=bar2(4, ["?", "?", "?", "?"], total="20", shade=1, frac=(1, 4)),
             work=frs("1/4 of 20 = {B}", "1/4 × 20 = {B}"), a="5. 5."),
        dict(stars=1, prompt="Complete.", work=frs("5/6 × 12 = {B}", "5/6 of 12 = {B}"), a="10. 10."),
        dict(stars=1, prompt="Find 3/4 of 24.", work=fr("3/4 of 24 = {B}"), a="18 (24 ÷ 4 = 6, 6 × 3 = 18)"),
        dict(stars=2, prompt="Which is the same as 2/3 × 9? Circle all that apply.",
             work=choices(["2/3 of 9", "9 × 2/3", "18/3", "9 ÷ 2 × 3"]), a="2/3 of 9. 9 × 2/3. 18/3. (All are 6.)"),
        dict(stars=2, prompt="Circle True or False for each one.", wide=True,
             work=tf_rows("1/5 × 10 = 1/5 of 10", "3/4 of 8 = 8", "4 × 3/10 = 12/10"), a="True. False (6). True."),
        dict(stars=2, prompt="What is 3/10 of 5? Circle one.", work=mc(["15/10", "1 1/2", "both a) and b)", "15"]),
             a="c) both: 3/10 × 5 = 15/10 = 1 1/2"),
        dict(stars=3, prompt="Teddy says: “To find 3/7 × 42, I multiply 42 by 3, then divide by 7.” Annie says: “I divide 42 by 7, then multiply by 3.” Who is right? Explain.",
             work=f'<p class="frame">{pick("Teddy", "Annie", "both")}</p>' + lines(1),
             a="Both: 126 ÷ 7 = 18 and 6 × 3 = 18. Annie's way uses smaller numbers."),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="A shop has 120 boxes of dates. It sells 3/8 of the boxes on Monday and 1/4 of the boxes on Tuesday. How many boxes are left?",
             a="3/8 of 120 = 45. 1/4 of 120 = 30. Sold 75. Left: 120 − 75 = 45 boxes."),
    ],
    exit=[
        dict(wide=True, prompt="Find 2/3 of 6 and 6 × 2/3. Same or different?",
             work=frs("2/3 of 6 = {B}", "6 × 2/3 = {B}") + f'<p class="frame">{pick("same", "different")}</p>', a="4. 4. Same."),
        dict(wide=True, prompt="Find 3/4 of 24.", work=fr("3/4 of 24 = {B}"), a="18 (24 ÷ 4 × 3)"),
    ],
)

# ---------- Guide D (Y5 Spr B2 Step 7), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 2 · Step 7 · Use fractions as operators"
L["guide_url"] = "https://drive.google.com/file/d/1jnsEbJStFVOMNH21pIBGycxENvGrTVxc/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Multiplying by a fraction and finding a fraction “of” an amount give the same answer: “1/3 × 6 is the same as 1/3 of 6.”</p>
<div class="dnm"><b>Do not miss:</b> both ways give the same answer. If the denominator is a factor of the number, “of” (divide, then multiply) is easier; if not, multiply and write a fraction.</div>
<h4>Key model</h4><p>One bar model read two ways: 6 lots of 1/3, and 1/3 of 6.</p>
<h4>Avoid</h4><p>“Of always means divide.” Show both ways on the bar.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply facts (fluency), fraction of an amount (last week), improper fractions (last month), column subtraction (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>12 ÷ 3 = 4.</li><li>8/4 = 2 wholes.</li><li>2 × 3/5 = 6/5.</li></ul>
<div class="dnm"><b>Gate:</b> if fraction × whole number or improper fractions to wholes are not secure, recap them on the fraction bar first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>unit fraction</b> = 1 part of the whole</li><li><b>product</b> = the answer when we multiply</li><li><b>commutative</b> = we can multiply in any order</li></ul>
<h4>Teacher words</h4><ul><li>“What is the same about 1/3 × 6 and 1/3 of 6?”</li><li>“Is 3 a factor of 6? Then divide first.”</li><li>“Which way is easier? How do you know?”</li></ul>
<h4>Routine</h4><p>Read the calculation → is the denominator a factor of the number? → yes: divide, then multiply → no: multiply, write the fraction, then a mixed number.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>1/3 × 6 = 6/3 = 2 and 1/3 of 6 = 2.</li><li>2/3 of 6 = 4 and 2/3 × 6 = 12/3 = 4.</li></ol>
<h4>Watch for</h4><ul><li><b>Multiplies the denominator too (6/18):</b> “6 lots of 1 third is 6 thirds.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A works out “×”. B works out “of”. Compare: “Same!” Swap.</p>
<h4>Watch for</h4><ul><li><b>1/5 of 7 by dividing:</b> “Is 5 a factor of 7? Multiply instead: 7/5.”</li></ul>
<h4>If stuck</h4><p>Draw the bar and count the unit fractions.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction bars and multiplication charts on every desk. The word problem has grid paper.</p>
<h4>Skip if overloaded</h4><p>Protect: × and “of” give the same answer. Leave Teddy and Annie and the dates problem (★★★) until both ways are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>2/3 of 6 and 6 × 2/3: same, 4.</li><li>3/4 of 24 = 18: chooses divide first.</li></ul>
<h4>Show call</h4><p>Show 3/4 × 12 = 36/48. “What went wrong?” (Multiplied the denominator.) “What is it?” (36/4 = 9.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ × ___ is the same as ___ of ___.” “___ is a factor of ___, so I can divide ___ by ___.”</p><h4>Support</h4><p>Fraction bars, a multiplication chart, grid paper.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for box 1; fraction bars for boxes 2 and 3; grid paper for box 4.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: unit fraction, product and commutative.",
                       point="6 lots of 1 third make 6 thirds = 2 wholes; 1 third of 6 is 6 shared into 3 = 2. One bar shows both, so the answers match.",
                       ell="Point to the bar: “6 lots of 1 third”, then “1 third of 6”. Frame: “___ × ___ is the same as ___ of ___.”",
                       student="“1/3 × 6 is the same as 1/3 of 6.” Choral, partner, alone.",
                       tier2="6 counters: share into 3 groups (of). Then 6 one-third pieces make 2 wholes (×).",
                       watch="Students who say × makes bigger. Response: “× a fraction less than 1 makes it smaller.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we divide 12 by 3.", point="12 ÷ 3 = 4.", say="“3 times what is 12?”", ell="Frame: “12 ÷ 3 = 4.”",
        tier2="12 counters in 3 groups.", watch="Writing 9. Response: “Share, do not take away.”", tools=[{"k": "counters", "n": 12, "rows": 4}]),
    _gd(intro="In this problem we write 8 quarters as wholes.", point="4 quarters make 1 whole, so 8 quarters make 2 wholes.",
        say="“How many quarters in 1 whole?”", ell="Frame: “8 quarters = 2 wholes.”", tier2="Fraction bars: 2 bars of 4 quarters.",
        watch="Writing 4. Response: “8 ÷ 4: how many wholes?”", tools=[{"k": "fractionbar", "den": 4, "shaded": 8, "bars": 2}]),
    _gd(intro="In this problem we multiply a fraction by 2.", point="2 lots of 3 fifths = 6 fifths. The denominator stays 5.",
        say="“3 fifths, 2 times. How many fifths?”", ell="Frame: “2 × 3 fifths = 6 fifths.”", tier2="Fraction bar: shade 3 fifths twice.",
        watch="Writing 6/10. Response: “The parts are still fifths.”", stuck="Gate: if fraction × whole number is not secure, recap it first.",
        tools=[{"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}]),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find 1/3 × 6 and 1/3 of 6.", point="1/3 × 6 is 6 thirds = 2 wholes. 1/3 of 6 is 6 ÷ 3 = 2. Same answer.",
        steps="1. × way: 6 lots of 1 third = 6 thirds. 6/3 = 2. 2. “Of” way: 6 ÷ 3 = 2. 3. Compare: same.",
        say="“Same bar, 2 ways. What do you notice?”", student="“1/3 × 6 is the same as 1/3 of 6.”",
        ell="Point to the bar for each way. Frame: “___ × ___ is the same as ___ of ___.”", tier2="6 counters shared into 3 parts.",
        watch="Writing 6/18. Response: “6 lots of 1 third: the parts stay thirds.”", tools=[{"k": "barmodel", "mode": "share", "total": 6, "groups": 3, "each": "?"}]),
    _gd(intro="In this problem we find 2/3 of 6 and 2/3 × 6.", point="2/3 of 6: 1 part 2, 2 parts 4. 2/3 × 6 = 12 thirds = 4. Same.",
        steps="1. “Of”: 6 ÷ 3 = 2, 2 × 2 = 4. 2. ×: 2 × 6 = 12 thirds; 12/3 = 4. 3. Same answer.",
        say="“Which way was easier here? Why?”", student="“3 is a factor of 6, so I can divide 6 by 3.”",
        ell="Frame: “___ is a factor of ___, so I can divide.”", tier2="Count the shaded parts: 2, 4.",
        watch="Writing 2. Response: “That is 1 part. We want 2 parts.”", tools=[{"k": "fractionbar", "den": 3, "shaded": 2}]),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we compare 1/4 × 12 and 1/4 of 12.", point="12 quarters = 3 wholes; 12 ÷ 4 = 3. Same.", say="“Work out both. Same?”",
        ell="Frame: “1/4 × 12 is the same as 1/4 of 12.”", tier2="12 counters in 4 groups.", watch="Writing 48. Response: “A quarter of 12 is less than 12.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": "?"}]),
    _gd(intro="In this problem we compare 3/4 × 12 and 3/4 of 12.", point="36 quarters = 9; 12 ÷ 4 × 3 = 9. Same.", say="“Which way has smaller numbers?”",
        ell="Frame: “4 is a factor of 12, so I divide first.”", tier2="Bar with 4 parts of 3.", watch="Writing 36/48. Response: “Only the numerator is multiplied.”",
        tools=[{"k": "fractionbar", "den": 4, "shaded": 3}]),
    _gd(intro="In this problem we choose the easier way.", point="5 is not a factor of 7, so multiply: 7/5 = 1 2/5.", say="“Can you share 7 into 5 equal whole numbers?”",
        student="“1/5 × 7 is easier because 5 is not a factor of 7.”", ell="Frame: “___ is easier because ___.”", tier2="Try sharing 7 counters into 5 groups.",
        watch="Choosing “of”. Response: “7 ÷ 5 is not a whole number. Multiply instead.”", tools=[{"k": "fractionbar", "den": 5, "shaded": 7, "bars": 2}]),
    _gd(intro="In this problem we find how much Mona drinks.", point="2/5 of 750: 750 ÷ 5 = 150, 150 × 2 = 300 ml.", say="“Is 5 a factor of 750?”",
        ell="Pre-teach “holds” and “drinks”. Frame: “Mona drinks ___ ml.”", tier2="Bar with 5 parts of 150.",
        watch="Writing 150. Response: “That is 1 part. She drinks 2 parts.”", tools=[{"k": "barmodel", "mode": "share", "total": 750, "groups": 5, "each": "?"}]),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we use the bar for “of” and ×.", point="★ 20 ÷ 4 = 5 in each part; 1/4 × 20 = 20 quarters = 5.",
        steps="1. Write 5 in each part. 2. 1/4 of 20 = 5. 3. 1/4 × 20 is the same: 5.", tell="“Both answers are the same.”",
        ell="Frame: “1/4 of 20 = ___.”", tier2="20 counters into 4 parts.", watch="Writing 80. Response: “A quarter is less than the whole.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?"}]),
    _gd(intro="In this problem we find 5/6 × 12 and 5/6 of 12.", point="★ 12 ÷ 6 = 2, 2 × 5 = 10. Both are 10.",
        steps="1. 12 ÷ 6 = 2. 2. 2 × 5 = 10. 3. Write 10 twice.", tell="“6 is a factor of 12: divide first.”",
        ell="Frame: “5/6 of 12 = ___.”", tier2="Bar with 6 parts.", watch="Writing 2. Response: “That is 1 sixth. We want 5.”",
        tools=[{"k": "fractionbar", "den": 6, "shaded": 5}]),
    _gd(intro="In this problem we find 3/4 of 24.", point="★ 24 ÷ 4 = 6, 6 × 3 = 18.", steps="1. 24 ÷ 4 = 6. 2. 6 × 3 = 18.",
        tell="“Divide, then multiply.”", ell="Frame: “I divide by 4 and multiply by 3.”", tier2="Draw a 4-part bar on the grid.",
        watch="Writing 6. Response: “That is 1 part.”", tools=[{"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": "?"}]),
    _gd(intro="In this problem we circle all the same calculations.", point="★★ 2/3 × 9 = 18/3 = 6; 2/3 of 9 = 6; 9 × 2/3 = 6. 9 ÷ 2 × 3 is not.",
        steps="1. Work out 2/3 × 9 = 6. 2. Work out each card. 3. Circle every card that is 6.", tell="“There is more than one answer.”",
        ell="Read each card aloud. Teach “circle all”.", tier2="One card at a time.",
        watch="Circling 9 ÷ 2 × 3. Response: “Divide by the denominator, 3, not 2.”", tools=[{"k": "fractionbar", "den": 3, "shaded": 6, "bars": 3}]),
    _gd(intro="In this problem we check if each equation is true.", point="★★ 1/5 × 10 = 2 = 1/5 of 10 ✓. 3/4 of 8 = 6. 4 × 3/10 = 12/10 ✓.",
        steps="1. Work out each side. 2. Same: True. Not the same: False.", tell="“Work out both sides.”",
        ell="Teach True = right, False = not right.", tier2="Fraction bars for each line.",
        watch="Calling 3/4 of 8 = 8 true. Response: “3/4 of 8 is less than 8.”", tools=[{"k": "fractionbar", "den": 4, "shaded": 3}]),
    _gd(intro="In this problem we choose the answer.", point="★★ 3/10 × 5 = 15/10 = 1 5/10 = 1 1/2. a) and b) are the same number.",
        steps="1. Multiply: 3 × 5 = 15 tenths. 2. 15/10 = 1 and 5/10 = 1 1/2. 3. Circle c.", tell="“10 is not a factor of 5: multiply.”",
        ell="Read the 4 choices aloud.", tier2="Fraction bars in tenths: 15 tenths.", watch="Circling 15. Response: “15 what? 15 tenths.”",
        tools=[{"k": "fractionbar", "den": 10, "shaded": 15, "bars": 2}]),
    _gd(intro="In this problem we check Teddy's and Annie's ways.", point="★★★ Both ways give 18. Annie divides first: smaller numbers, easier.",
        steps="1. Teddy: 42 × 3 = 126, 126 ÷ 7 = 18. 2. Annie: 42 ÷ 7 = 6, 6 × 3 = 18. 3. Both are right.",
        tell="“Try both ways.”", ell="Frame: “Both are right because ___.”", tier2="Multiplication chart for 7s.",
        watch="Choosing only one. Response: “Work out both. Compare.”", reveals="Sees that the order does not change the answer."),
    _gd(intro="In this problem we find how many boxes are left.", point="★★★ 3/8 of 120 = 45; 1/4 of 120 = 30; sold 75; left 45.",
        steps="1. 120 ÷ 8 = 15, 15 × 3 = 45. 2. 120 ÷ 4 = 30. 3. Sold: 45 + 30 = 75. 4. Left: 120 − 75 = 45.",
        tell="“There are 3 steps. Write each on the grid.”", ell="Pre-teach “sells” and “left”. Frame: “First ___. Then ___. Last ___.”",
        tier2="Bar of 120 on the grid split into eighths.", watch="Adding the fractions to 5/12. Response: “Find each amount first.”",
        reveals="Uses fractions of amounts in a multi-step problem. Skip if overloaded.",
        tools=[{"k": "barmodel", "mode": "share", "total": 120, "groups": 8, "each": "?"}]),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we compare 2/3 of 6 and 6 × 2/3.", point="Both are 4: same.", reveals="Sees × a fraction as “of”.",
        ell="Read it aloud.", tier2="Allow a fraction bar.", watch="Saying different. Note it; reteach with one bar."),
    _gd(intro="In this problem we find 3/4 of 24.", point="24 ÷ 4 = 6, 6 × 3 = 18.", reveals="Chooses divide first when the denominator is a factor.",
        ell="Read it aloud.", tier2="Allow a fraction bar.", watch="Writing 72/96. Note it; reteach multiplying the numerator only."),
]): p["guide"] = g
big_boxes(L)
finish(L)

# warm-up slide text and answers go to the player as raw text: fractions in words, never a slash (Tim, 24 Nov)
from defs._yb24 import fwords as _fw
for _w in L["warm4"]:
    _w["slide"], _w["a"] = _fw(_w["slide"]), _fw(_w["a"])
