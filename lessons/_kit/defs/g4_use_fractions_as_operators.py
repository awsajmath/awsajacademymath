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
        Wm("Round 3,482 to the nearest 100." + big("{B}"), "3,500", "Round 3,482 to the nearest 100.", "Rounding", "last week"),
        Wm("Write 9/4 as a mixed number." + big("{B} {F}"), "2 1/4", "Write 9/4 as a mixed number.", "Fractions", "last month"),
        calc("400 − 165 =", "235", "Subtract", "last term"),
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
        dict(wide=True, prompt="Find 3/5 of 10 and 10 × 3/5. Same or different?",
             work=frs("3/5 of 10 = {B}", "10 × 3/5 = {B}") + f'<p class="frame">{pick("same", "different")}</p>', a="6. 6. Same."),
        dict(wide=True, prompt="Find 4/5 of 25.", work=fr("4/5 of 25 = {B}"), a="20 (25 ÷ 5 × 4)"),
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply facts (fluency), rounding (last week), improper fractions (last month), column subtraction (last term).</p>""",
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
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3/5 of 10 and 10 × 3/5: same, 6.</li><li>4/5 of 25 = 20: chooses divide first.</li></ul>
<h4>Show call</h4><p>Show 3/4 × 12 = 36/48. “What went wrong?” (Multiplied the denominator.) “What is it?” (36/4 = 9.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ × ___ is the same as ___ of ___.” “___ is a factor of ___, so I can divide ___ by ___.”</p><h4>Support</h4><p>Fraction bars, a multiplication chart, grid paper.</p>""",
}
L["warm_guide"] = warm_guide("Multiplication chart for box 1; a number line 3,400 to 3,500 for box 2; fraction bars for box 3; grid paper for box 4.")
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
        steps=["× way: 6 lots of 1 third = 6 thirds. 6/3 = 2.", "“Of” way: 6 ÷ 3 = 2.", "Compare: same."],
        say="“Same bar, 2 ways. What do you notice?”", student="“1/3 × 6 is the same as 1/3 of 6.”",
        ell="Point to the bar for each way. Frame: “___ × ___ is the same as ___ of ___.”", tier2="6 counters shared into 3 parts.",
        watch="Writing 6/18. Response: “6 lots of 1 third: the parts stay thirds.”", tools=[{"k": "barmodel", "mode": "share", "total": 6, "groups": 3, "each": "?"}]),
    _gd(intro="In this problem we find 2/3 of 6 and 2/3 × 6.", point="2/3 of 6: 1 part 2, 2 parts 4. 2/3 × 6 = 12 thirds = 4. Same.",
        steps=["“Of”: 6 ÷ 3 = 2, 2 × 2 = 4.", "×: 2 × 6 = 12 thirds; 12/3 = 4.", "Same answer."],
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
        steps=["Write 5 in each part.", "1/4 of 20 = 5.", "1/4 × 20 is the same: 5."], tell="“Both answers are the same.”",
        ell="Frame: “1/4 of 20 = ___.”", tier2="20 counters into 4 parts.", watch="Writing 80. Response: “A quarter is less than the whole.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?"}]),
    _gd(intro="In this problem we find 5/6 × 12 and 5/6 of 12.", point="★ 12 ÷ 6 = 2, 2 × 5 = 10. Both are 10.",
        steps=["12 ÷ 6 = 2.", "2 × 5 = 10.", "Write 10 twice."], tell="“6 is a factor of 12: divide first.”",
        ell="Frame: “5/6 of 12 = ___.”", tier2="Bar with 6 parts.", watch="Writing 2. Response: “That is 1 sixth. We want 5.”",
        tools=[{"k": "fractionbar", "den": 6, "shaded": 5}]),
    _gd(intro="In this problem we find 3/4 of 24.", point="★ 24 ÷ 4 = 6, 6 × 3 = 18.", steps=["24 ÷ 4 = 6.", "6 × 3 = 18."],
        tell="“Divide, then multiply.”", ell="Frame: “I divide by 4 and multiply by 3.”", tier2="Draw a 4-part bar on the grid.",
        watch="Writing 6. Response: “That is 1 part.”", tools=[{"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": "?"}]),
    _gd(intro="In this problem we circle all the same calculations.", point="★★ 2/3 × 9 = 18/3 = 6; 2/3 of 9 = 6; 9 × 2/3 = 6. 9 ÷ 2 × 3 is not.",
        steps=["Work out 2/3 × 9 = 6.", "Work out each card.", "Circle every card that is 6."], tell="“There is more than one answer.”",
        ell="Read each card aloud. Teach “circle all”.", tier2="One card at a time.",
        watch="Circling 9 ÷ 2 × 3. Response: “Divide by the denominator, 3, not 2.”", tools=[{"k": "fractionbar", "den": 3, "shaded": 6, "bars": 3}]),
    _gd(intro="In this problem we check if each equation is true.", point="★★ 1/5 × 10 = 2 = 1/5 of 10 ✓. 3/4 of 8 = 6. 4 × 3/10 = 12/10 ✓.",
        steps=["Work out each side.", "Same: True. Not the same: False."], tell="“Work out both sides.”",
        ell="Teach True = right, False = not right.", tier2="Fraction bars for each line.",
        watch="Calling 3/4 of 8 = 8 true. Response: “3/4 of 8 is less than 8.”", tools=[{"k": "fractionbar", "den": 4, "shaded": 3}]),
    _gd(intro="In this problem we choose the answer.", point="★★ 3/10 × 5 = 15/10 = 1 5/10 = 1 1/2. a) and b) are the same number.",
        steps=["Multiply: 3 × 5 = 15 tenths.", "15/10 = 1 and 5/10 = 1 1/2.", "Circle c."], tell="“10 is not a factor of 5: multiply.”",
        ell="Read the 4 choices aloud.", tier2="Fraction bars in tenths: 15 tenths.", watch="Circling 15. Response: “15 what? 15 tenths.”",
        tools=[{"k": "fractionbar", "den": 10, "shaded": 15, "bars": 2}]),
    _gd(intro="In this problem we check Teddy's and Annie's ways.", point="★★★ Both ways give 18. Annie divides first: smaller numbers, easier.",
        steps=["Teddy: 42 × 3 = 126, 126 ÷ 7 = 18.", "Annie: 42 ÷ 7 = 6, 6 × 3 = 18.", "Both are right."],
        tell="“Try both ways.”", ell="Frame: “Both are right because ___.”", tier2="Multiplication chart for 7s.",
        watch="Choosing only one. Response: “Work out both. Compare.”", reveals="Sees that the order does not change the answer."),
    _gd(intro="In this problem we find how many boxes are left.", point="★★★ 3/8 of 120 = 45; 1/4 of 120 = 30; sold 75; left 45.",
        steps=["120 ÷ 8 = 15, 15 × 3 = 45.", "120 ÷ 4 = 30.", "Sold: 45 + 30 = 75.", "Left: 120 − 75 = 45."],
        tell="“There are 3 steps. Write each on the grid.”", ell="Pre-teach “sells” and “left”. Frame: “First ___. Then ___. Last ___.”",
        tier2="Bar of 120 on the grid split into eighths.", watch="Adding the fractions to 5/12. Response: “Find each amount first.”",
        reveals="Uses fractions of amounts in a multi-step problem. Skip if overloaded.",
        tools=[{"k": "barmodel", "mode": "share", "total": 120, "groups": 8, "each": "?"}]),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we compare 3/5 of 10 and 10 × 3/5.", point="10 ÷ 5 × 3 = 6 and 30 fifths = 6: same.", reveals="Sees × a fraction as “of”.",
        ell="Read it aloud.", tier2="Allow a fraction bar.", watch="Saying different. Note it; reteach with one bar."),
    _gd(intro="In this problem we find 4/5 of 25.", point="25 ÷ 5 = 5, 5 × 4 = 20.", reveals="Chooses divide first when the denominator is a factor.",
        ell="Read it aloud.", tier2="Allow a fraction bar.", watch="Writing 5 (1 part only) or 100/125. Note it; reteach with a 5-part bar."),
]): p["guide"] = g
big_boxes(L)
finish(L)

# warm-up slide text and answers go to the player as raw text: fractions in words, never a slash (Tim, 24 Nov)
from defs._yb24 import fwords as _fw
for _w in L["warm4"]:
    _w["slide"], _w["a"] = _fw(_w["slide"]), _fw(_w["a"])


# ---------- QA qw5 b07 (27 Nov): tools pre-loaded, Visual / concrete support cards, warm-up teacher wording ----------
from lessons import _gd as _gd0


def _qa(p, tools, concrete, visual, say, ideas=None):
    """this problem's pre-loaded tools first in its note, then the Visual / concrete support card."""
    import re as _re
    g = _re.sub(r'^<div class="gtools"[^>]*></div>', '', str(p.get("guide", "")))
    p["guide"] = _gd0(tools=tools) + g + _gd0(support=dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools))


def _of(n, d, total):
    """support for n/d of total (and n/d × total) with its own numbers."""
    part = total // d
    tools = [{"k": "barmodel", "mode": "share", "total": total, "groups": d, "each": "?", "answer": part},
             {"k": "equalgroups", "groups": d, "each": part, "total": total}]
    return (tools,
            [f"Take {total} counters.", f"Share them into {d} equal groups: {part} in each.",
             f"Take {n} group{'s' if n > 1 else ''}: {n * part}.", f"× way: {n} × {total} = {n * total} pieces of 1/{d}; {n * total} ÷ {d} = {n * part}."],
            [f"Draw a bar of {total} split into {d} equal parts.", f"Write {part} in each part.", f"Shade {n} part{'s' if n > 1 else ''}: {n * part}."],
            f"“{n}/{d} of {total} and {n}/{d} × {total} give the same answer: {n * part}.”")


_SUP = {
    "prereq": [
        ([{"k": "equalgroups", "groups": 3, "each": 4, "total": 12}, {"k": "multchart", "col": 3, "hit": [4, 3]}],
         ["Take 12 counters.", "Share them into 3 groups.", "Count one group: 4."],
         ["Draw 3 circles.", "Draw dots in turn until there are 12.", "Count one circle: 4."],
         "“Share 12 into 3 equal groups. Each group has 4.”"),
        ([{"k": "fractionbar", "den": 4, "shaded": 8, "bars": 2}, {"k": "mixedfrac", "num": 8, "den": 4}],
         ["Take 8 quarter pieces of fraction circles.", "Make whole circles: 4 quarters each.", "Count the wholes: 2."],
         ["Draw 2 bars split into quarters.", "Shade 8 quarters.", "2 whole bars are shaded: 2."],
         "“4 quarters make 1 whole, so 8 quarters make 2 wholes.”"),
        ([{"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}],
         ["Take 3 fifth strips. Take 3 more.", "Count the fifths: 6.", "Write 6/5."],
         ["Draw 2 bars in fifths.", "Shade 3 fifths, then 3 more fifths.", "6 fifths are shaded: 6/5."],
         "“2 lots of 3 fifths is 6 fifths. The parts stay fifths.”"),
    ],
    "ido": [_of(1, 3, 6), _of(2, 3, 6)],
    "wedo": [_of(1, 4, 12), _of(3, 4, 12),
             ([{"k": "fractionbar", "den": 5, "shaded": 7, "bars": 2}, {"k": "mixedfrac", "num": 7, "den": 5}],
              ["Try to share 7 counters into 5 groups: 2 are left over.", "Use fifth strips instead: 7 lots of 1/5.", "7 fifths make 1 whole and 2 fifths."],
              ["Draw 2 bars in fifths.", "Shade 7 fifths.", "1 whole and 2 fifths: 1 2/5."],
              "“5 is not a factor of 7. Multiplying is easier: 7 lots of 1/5 is 7/5.”"),
             ([{"k": "barmodel", "mode": "share", "total": 750, "groups": 5, "each": "?", "answer": 150}, {"k": "jug", "value": 300, "max": 750, "step": 150}],
              ["Fill a jug to 750 ml (or use 750 counters as 7 hundreds, 5 tens).", "Share into 5 equal cups: 150 ml each.", "Mona drinks 2 cups: 300 ml."],
              ["Draw a bar of 750 in 5 parts.", "Write 150 in each part.", "Shade 2 parts: 300 ml."],
              "“Find 1 fifth first: 750 ÷ 5. Then 2 fifths.”")],
    "youdo": [_of(1, 4, 20), _of(5, 6, 12), _of(3, 4, 24),
              ([{"k": "barmodel", "mode": "share", "total": 9, "groups": 3, "each": "?", "answer": 3}, {"k": "fractionbar", "den": 3, "shaded": 6, "bars": 2}],
               ["Take 9 counters. Share into 3 groups: 3 each. 2 groups: 6.", "Make 9 lots of 2/3 with third strips: 18 thirds = 6.", "Check each card: is it 6?"],
               ["Draw a bar of 9 in 3 parts. Shade 2: 6.", "Write each card's answer under it.", "Circle the cards that make 6."],
               "“2/3 × 9, 9 × 2/3, 2/3 of 9 and 18/3 are all 6.”"),
              ([{"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": "?", "answer": 2}, {"k": "fractionbar", "den": 10, "shaded": 12, "bars": 2}],
               ["Share 10 counters into 5: 2 each. 1/5 of 10 = 2 and 1/5 × 10 = 2.", "Share 8 into 4: 2 each. 3 groups: 6, not 8.", "4 lots of 3 tenths strips: 12 tenths."],
               ["Draw a bar for each line.", "Work out both sides.", "Same: True. Different: False."],
               "“Work out both sides before you circle.”"),
              ([{"k": "fractionbar", "den": 10, "shaded": 15, "bars": 2}, {"k": "mixedfrac", "num": 15, "den": 10}],
               ["Take 5 lots of 3 tenth strips: 15 tenths.", "Make 1 whole from 10 tenths. 5 tenths are left.", "5 tenths is 1 half: 1 1/2."],
               ["Draw 2 bars in tenths.", "Shade 15 tenths.", "1 whole and 5 tenths = 1 1/2 = 15/10."],
               "“15/10 and 1 1/2 are the same number.”"),
              ([{"k": "barmodel", "mode": "share", "total": 42, "groups": 7, "each": "?", "answer": 6}, {"k": "multchart", "col": 7, "hit": [6, 7]}],
               ["Take 42 counters. Share into 7 groups: 6 each. Take 3 groups: 18.", "Teddy: make 3 lots of 42 (126), share into 7: 18.", "Both get 18."],
               ["Draw a bar of 42 in 7 parts. Write 6 in each.", "Shade 3 parts: 18.", "Write Teddy's way below: 126 ÷ 7 = 18."],
               "“Both ways give 18. Dividing first keeps the numbers small.”"),
              ([{"k": "barmodel", "mode": "share", "total": 120, "groups": 8, "each": "?", "answer": 15}, {"k": "barmodel", "mode": "share", "total": 120, "groups": 4, "each": "?", "answer": 30}],
               ["Show 120 as 12 ten rods. Share into 8: 15 each. 3 parts: 45.", "Share 120 into 4: 30 each. 1 part: 30.", "Sold 45 + 30 = 75. Left: 120 − 75 = 45."],
               ["Draw a bar of 120 in 8 parts. Shade 3: 45.", "Draw a bar of 120 in 4 parts. Shade 1: 30.", "Draw a bar of 120: parts 75 and ?. 45 left."],
               "“Find each amount first, then add, then take away.”")],
    "exit": [_of(3, 5, 10), _of(4, 5, 25)],
}
for _k, _rows in _SUP.items():
    for _p_, (_t, _c, _v, _s) in zip(L[_k], _rows):
        _qa(_p_, _t, _c, _v, _s)

L["warm4_guides"] = [
    _gd0(intro="In this box we recall a multiplication fact.", steps=["Read 7 × 8.", "Use 5 × 8 = 40 and 2 × 8 = 16.", "Write 56."],
         point="7 × 8 is 7 groups of 8: 5 groups is 40, 2 more groups is 16: 56.",
         ell="Frame: “7 times 8 is ___.”", tier2="Multiplication chart: column 8, down to row 7.",
         watch="Writing 54 or 48. Response: “5 eights is 40. Add 2 more eights.”", tools=[{"k": "multchart", "col": 8, "row": 7}],
         support=dict(concrete=["Make 7 rows of 8 cubes.", "Count 5 rows: 40.", "Count on 2 rows: 48, 56."],
                      visual=["Draw a 7 by 8 array.", "Split it after 5 rows.", "40 + 16 = 56."],
                      say="“Split the array: 5 eights and 2 eights.”", tools=[{"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}])),
    _gd0(intro="In this box we round to the nearest 100.", steps=["3,482 is between 3,400 and 3,500.", "Look at the tens: 8.", "5 or more: round up to 3,500."],
         point="3,482 is past the halfway point 3,450, so it is closer to 3,500.",
         ell="Frame: “3,482 rounds to ___.”", tier2="Number line 3,400 to 3,500.",
         watch="Writing 3,400 or 3,480. Response: “Which hundred is closer?”",
         tools=[{"k": "numberline", "from": 3400, "to": 3500, "step": 10, "labels": [3400, 3450, 3500], "marks": [3482]}],
         support=dict(concrete=["Make 3,482 with place value counters.", "Look at the tens: 8 counters.", "8 tens is more than half of 100: round up."],
                      visual=["Draw a number line 3,400 to 3,500.", "Mark 3,450 halfway.", "Mark 3,482: closer to 3,500."],
                      say="“3,482 is closer to 3,500 than to 3,400.”",
                      tools=[{"k": "numberline", "from": 3400, "to": 3500, "step": 10, "labels": [3400, 3450, 3500], "marks": [3482]}])),
    _gd0(intro="In this box we write an improper fraction as a mixed number.", steps=["4 quarters make 1 whole.", "8 quarters make 2 wholes. 1 quarter is left.", "Write 2 1/4."],
         point="9 quarters is more than 1 whole: we make as many wholes as we can, and the rest is a fraction.",
         ell="Frame: “9 quarters is ___ wholes and ___ quarter.”", tier2="Fraction circles in quarters.",
         watch="Writing 9 1/4 or 2 1/9. Response: “How many wholes? How many quarters are left?”",
         tools=[{"k": "mixedfrac", "num": 9, "den": 4}],
         support=dict(concrete=["Take 9 quarter pieces.", "Make whole circles: 2 wholes.", "1 quarter is left: 2 1/4."],
                      visual=["Draw 3 bars in quarters.", "Shade 9 quarters.", "2 full bars and 1 quarter: 2 1/4."],
                      say="“Every 4 quarters is 1 whole.”", tools=[{"k": "fractionbar", "den": 4, "shaded": 9, "bars": 3}])),
    _gd0(intro="In this box we subtract with the column method.", steps=["Ones: 0 − 5? Exchange 1 ten: 10 − 5 = 5.", "Tens: 9 − 6 = 3 (after the exchange from the hundreds).", "Hundreds: 3 − 1 = 2. Answer 235."],
         point="400 has no tens or ones, so we exchange 1 hundred for 10 tens, then 1 ten for 10 ones.",
         ell="Frame: “400 subtract 165 equals ___.”", tier2="Grid paper with place value headings.",
         watch="Writing 365 (165 subtracted from the zeros backwards). Response: “Top subtract bottom. 0 − 5? Exchange.”",
         tools=[{"k": "column", "op": "-", "a": "400", "b": "165"}],
         support=dict(concrete=["Make 400 with 4 hundred flats.", "Exchange 1 hundred for 10 tens, 1 ten for 10 ones.", "Take away 165: 235 is left."],
                      visual=["Draw an open number line from 165 to 400.", "Jump + 35 to 200, then + 200 to 400.", "35 + 200 = 235."],
                      say="“The zeros cannot give, so we exchange from the hundreds.”",
                      tools=[{"k": "numberline", "from": 150, "to": 400, "step": 25, "labels": [165, 200, 400], "open": True, "jumps": [[165, 200, "+ 35"], [200, 400, "+ 200"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):   # render_site.py reads each warm-up box's note from warm4[i]["guide"]
    _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "row": 7}, {"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 8}],
        [{"k": "numberline", "from": 3400, "to": 3500, "step": 10, "labels": [3400, 3450, 3500], "marks": [3482]}, {"k": "pvchart", "digits": 3482}],
        [{"k": "mixedfrac", "num": 9, "den": 4}, {"k": "numberline", "from": 0, "to": 3, "den": 4, "labels": "ends", "marks": [{"at": "9/4"}]}, {"k": "fractionbar", "den": 4, "shaded": 9, "bars": 3}],
        [{"k": "column", "op": "-", "a": "400", "b": "165"}, {"k": "base10", "a": 400, "b": 165, "op": "-"}, {"k": "pvchart", "digits": "400"}],
    ],
    "prereq": [
        [{"k": "equalgroups", "groups": 3, "each": 4, "total": 12}, {"k": "sharemat", "total": 12, "groups": 3, "mode": "share", "answer": 4}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 3, "each": "?", "answer": 4}],
        [{"k": "fractionbar", "den": 4, "shaded": 8, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 4, "labels": "ends", "marks": [{"at": "8/4"}]}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}],
        [{"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 5, "labels": "ends", "jumps": [[0, "3/5", "3/5"], ["3/5", "1 1/5", "3/5"]]}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "share", "total": 6, "groups": 3, "each": "?", "answer": 2}, {"k": "fractionofset", "total": 6, "num": 1, "den": 3}, {"k": "fractionbar", "den": 3, "shaded": 6, "bars": 2}],
        [{"k": "barmodel", "mode": "share", "total": 6, "groups": 3, "each": "?", "answer": 2}, {"k": "fractionofset", "total": 6, "num": 2, "den": 3}, {"k": "fractionbar", "den": 3, "shaded": 12, "bars": 4}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": "?", "answer": 3}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "sharemat", "total": 12, "groups": 4, "mode": "share", "answer": 3}],
        [{"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": "?", "answer": 3}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "sharemat", "total": 12, "groups": 4, "mode": "share", "answer": 3}],
        [{"k": "fractionbar", "den": 5, "shaded": 7, "bars": 2}, {"k": "fractionofset", "total": 7, "num": 1, "den": 5}, {"k": "numberline", "from": 0, "to": 2, "den": 5, "labels": "ends", "jumps": [[0, "1/5", "1/5"], ["1/5", "2/5", "1/5"], ["2/5", "3/5", "1/5"], ["3/5", "4/5", "1/5"], ["4/5", 1, "1/5"], [1, "1 1/5", "1/5"], ["1 1/5", "1 2/5", "1/5"]]}],
        [{"k": "barmodel", "mode": "share", "total": 750, "groups": 5, "each": "?", "answer": 150}, {"k": "barbuilder", "story": "A water bottle holds 750 ml. Mona drinks 2/5 of it. How much does she drink?", "target": {"mode": "share", "total": 750, "groups": 5, "each": "?", "answer": 150}}, {"k": "numberline", "from": 0, "to": 750, "step": 150, "labels": "all", "marks": [300]}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}, {"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "sharemat", "total": 20, "groups": 4, "mode": "share", "answer": 5}],
        [{"k": "barmodel", "mode": "share", "total": 12, "groups": 6, "each": "?", "answer": 2}, {"k": "equalgroups", "groups": 6, "each": 2, "total": 12}, {"k": "sharemat", "total": 12, "groups": 6, "mode": "share", "answer": 2}],
        [{"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": "?", "answer": 6}, {"k": "fractionofset", "total": 24, "num": 3, "den": 4}, {"k": "equalgroups", "groups": 4, "each": 6, "total": 24}],
        [{"k": "barmodel", "mode": "share", "total": 9, "groups": 3, "each": "?", "answer": 3}, {"k": "fractionbar", "den": 3, "shaded": 6, "bars": 2}, {"k": "barbuilder", "story": "Which is the same as 2/3 × 9? Circle all that apply.", "target": {"mode": "share", "total": 9, "groups": 3, "each": "?", "answer": 3}}],
        [{"k": "barmodel", "mode": "share", "total": 8, "groups": 4, "each": "?", "answer": 2}, {"k": "fractionbar", "den": 10, "shaded": 12, "bars": 2}, {"k": "barbuilder", "story": "Circle True or False for each one.", "target": {"mode": "share", "total": 8, "groups": 4, "each": "?", "answer": 2}}],
        [{"k": "fractionbar", "den": 10, "shaded": 15, "bars": 2}, {"k": "fractionofset", "total": 5, "num": 3, "den": 10}, {"k": "numberline", "from": 0, "to": 2, "den": 10, "labels": "ends", "marks": [{"at": "15/10"}]}],
        [{"k": "barmodel", "mode": "share", "total": 42, "groups": 7, "each": "?", "answer": 6}, {"k": "barbuilder", "story": "Teddy says: “To find 3/7 × 42, I multiply 42 by 3, then divide by 7.” Annie says: “I divide 42 by 7, then multiply by 3.” Who is right? Explain.", "target": {"mode": "share", "total": 42, "groups": 7, "each": "?", "answer": 6}}, {"k": "multchart", "col": 7, "hit": [6, 7]}],
        [{"k": "barmodel", "mode": "share", "total": 120, "groups": 8, "each": "?", "answer": 15}, {"k": "barbuilder", "story": "A shop has 120 boxes of dates. It sells 3/8 of the boxes on Monday and 1/4 of the boxes on Tuesday. How many boxes are left?", "target": {"mode": "share", "total": 120, "groups": 8, "each": "?", "answer": 15}}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "share", "total": 10, "groups": 5, "each": "?", "answer": 2}, {"k": "fractionofset", "total": 10, "num": 3, "den": 5}, {"k": "fractionbar", "den": 5, "shaded": 30, "bars": 6}],
        [{"k": "barmodel", "mode": "share", "total": 25, "groups": 5, "each": "?", "answer": 5}, {"k": "fractionofset", "total": 25, "num": 4, "den": 5}, {"k": "equalgroups", "groups": 5, "each": 5, "total": 25}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}, {"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}),
        ({"k": "pvchart", "digits": 3482}, {"k": "numberline", "from": 3400, "to": 3500, "step": 10, "labels": [3400, 3450, 3500], "marks": [3482]}),
        ({"k": "fractionbar", "den": 4, "shaded": 9, "bars": 3}, {"k": "fractionbar", "den": 4, "shaded": 9, "bars": 3}),
        ([{"k": "base10", "a": 400, "b": 165, "op": "-"}, {"k": "pvchart", "digits": "400"}], {"k": "numberline", "from": 150, "to": 400, "step": 25, "labels": [165, 200, 400], "open": True, "jumps": [[165, 200, "+ 35"], [200, 400, "+ 200"]]}),
    ],
    "prereq": [
        ([{"k": "sharemat", "total": 12, "groups": 3, "mode": "share", "answer": 4}, {"k": "equalgroups", "groups": 3, "each": 4, "total": 12}], {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "fractionbar", "den": 4, "shaded": 8, "bars": 2}, {"k": "fractionbar", "den": 4, "shaded": 8, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}, {"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}], {"k": "fractionbar", "den": 5, "shaded": 6, "bars": 2}),
    ],
    "ido": [
        ([{"k": "fractionofset", "total": 6, "num": 1, "den": 3}, {"k": "equalgroups", "groups": 3, "each": 2, "total": 6}], {"k": "fractionbar", "den": 3, "shaded": 6, "bars": 2}),
        ([{"k": "fractionofset", "total": 6, "num": 2, "den": 3}, {"k": "equalgroups", "groups": 3, "each": 2, "total": 6}], {"k": "fractionbar", "den": 3, "shaded": 12, "bars": 4}),
    ],
    "wedo": [
        ([{"k": "sharemat", "total": 12, "groups": 4, "mode": "share", "answer": 3}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12}], {"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": "?", "answer": 3}),
        ([{"k": "sharemat", "total": 12, "groups": 4, "mode": "share", "answer": 3}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12}], {"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": "?", "answer": 3}),
        ([{"k": "fractionofset", "total": 7, "num": 1, "den": 5}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": "1/5", "total": "?", "answer": "1 2/5"}], {"k": "fractionbar", "den": 5, "shaded": 7, "bars": 2}),
        ({"k": "jug", "value": 300, "max": 750, "step": 150}, {"k": "barmodel", "mode": "share", "total": 750, "groups": 5, "each": "?", "answer": 150}),
    ],
    "youdo": [
        ([{"k": "sharemat", "total": 20, "groups": 4, "mode": "share", "answer": 5}, {"k": "equalgroups", "groups": 4, "each": 5, "total": 20}], {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}),
        ([{"k": "sharemat", "total": 12, "groups": 6, "mode": "share", "answer": 2}, {"k": "equalgroups", "groups": 6, "each": 2, "total": 12}], {"k": "barmodel", "mode": "share", "total": 12, "groups": 6, "each": "?", "answer": 2}),
        ([{"k": "fractionofset", "total": 24, "num": 3, "den": 4}, {"k": "equalgroups", "groups": 4, "each": 6, "total": 24}], {"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": "?", "answer": 6}),
        ([{"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 3}}, {"k": "fractionbar", "den": 3, "shaded": 6, "bars": 2}], {"k": "fractionbar", "den": 3, "shaded": 6, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 10}}, {"k": "fractionbar", "den": 10, "shaded": 12, "bars": 2}], {"k": "fractionbar", "den": 10, "shaded": 12, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 10}}, {"k": "fractionbar", "den": 10, "shaded": 15, "bars": 2}], {"k": "fractionbar", "den": 10, "shaded": 15, "bars": 2}),
        ({"k": "barmodel", "mode": "share", "total": 42, "groups": 7, "each": "?", "answer": 6}, {"k": "barmodel", "mode": "share", "total": 42, "groups": 7, "each": "?", "answer": 6}),
        ({"k": "barmodel", "mode": "share", "total": 120, "groups": 8, "each": "?", "answer": 15}, {"k": "barmodel", "mode": "share", "total": 120, "groups": 8, "each": "?", "answer": 15}),
    ],
    "exit": [
        ([{"k": "fractionofset", "total": 10, "num": 3, "den": 5}, {"k": "equalgroups", "groups": 5, "each": 2, "total": 10}], {"k": "fractionbar", "den": 5, "shaded": 30, "bars": 6}),
        ([{"k": "fractionofset", "total": 25, "num": 4, "den": 5}, {"k": "equalgroups", "groups": 5, "each": 5, "total": 25}], {"k": "barmodel", "mode": "share", "total": 25, "groups": 5, "each": "?", "answer": 5}),
    ],
})
# ---- end best tools ----
