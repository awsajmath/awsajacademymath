"""G3 · Subtract two fractions.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 13 teaching slides, worksheet, TA pre-teach and TA worksheet,
true or false, answers, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn as svg: bars with parts
crossed out (take away), two bars compared (difference), part-whole models, a number line counting back, and
stacked-fraction sentences with write-in boxes (FR toolkit in defs/g3_add_fractions_and_mixed_numbers.py).
Upgraded by year batch yb30 in the new design (warm4, intros, tools, test formats, no slash fractions)."""
import svg
from lessons import BOX, lines, yes_no, choices, _gd
from defs.g3_add_fractions_and_mixed_numbers import (EQ, TF, MC, STORY, SAYS, PW, NL, BARS, M, pic, _t, _wr, ntool, fbar,
                                                     INK, BLUE, ORANGE, YEL, LBLUE)
from defs._g4_fractions import row
side = lambda *s: row(*s, gap=44)
from defs._yb30 import add_intros, add_tools, calc, big_boxes, warm_text, warm_guide, fix_prompts, fr

MINUS = "−"


def DIFF(d, a, b, w=440, h=50, gap=46):
    """difference: a top bar with a parts shaded and a bottom bar with b parts shaded (same length); a blue arrow with
    a ? over the gap from b to a."""
    x0, cw = 6, w / d
    body = ""
    for r, (k, c) in enumerate(((a, YEL), (b, LBLUE))):
        y = 6 + r * (h + gap)
        for i in range(d):
            body += f'<rect x="{x0 + i * cw:.1f}" y="{y}" width="{cw:.1f}" height="{h}" fill="{c if i < k else "white"}" stroke="{INK}" stroke-width="2.4" data-cell="0"/>'
    yb = 6 + h + gap / 2
    x1, x2 = x0 + b * cw, x0 + a * cw
    body += (f'<line x1="{x1:.1f}" y1="{yb}" x2="{x2:.1f}" y2="{yb}" stroke="{BLUE}" stroke-width="3"/>'
             f'<polygon points="{x1:.1f},{yb} {x1 + 12:.1f},{yb - 7} {x1 + 12:.1f},{yb + 7}" fill="{BLUE}"/>'
             f'<polygon points="{x2:.1f},{yb} {x2 - 12:.1f},{yb - 7} {x2 - 12:.1f},{yb + 7}" fill="{BLUE}"/>'
             f'<line x1="{x2:.1f}" y1="6" x2="{x2:.1f}" y2="{6 + 2 * h + gap}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 5"/>'
             + _t((x1 + x2) / 2, yb - 8, "?", 26, BLUE))
    return svg._svg(round(w + 2 * x0), round(12 + 2 * h + gap), body)


L = dict(
    id="G3_Subtract_two_fractions", warm_h=30, check_h=48,
    tools=["fractionbar", "numberline", "partwhole", "grid"],
    grade="Grade 3",
    title="Subtract two fractions",
    ican="I can subtract fractions with the same denominator.",
    ccss="3.NF.A.1, 4.NF.B.3",
    wrm="WRM Year 4 · Spring Block 3 · Step 13",
    student_intro="In this lesson we will subtract fractions with the same denominator.",
    warm4=[
        dict(q=f'You have QR 20. You spend QR 7. How much is left?<p class="frame">QR {BOX}</p>', a="QR 13",
             slide="You have QR 20. You spend QR 7. How much is left?", strand="Money", when="last term", calc=False),
        dict(q=calc("9 × 3 ="), a="27", slide="9 × 3 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=calc("612 − 347 ="), a="265", slide="612 − 347 = ___", strand="Subtract", when="last term", calc=True),
        dict(q=f'Circle the factor pair of 20.{choices(["4 × 5", "3 × 7", "2 × 9"])}', a="4 × 5",
             slide="Which is a factor pair of 20: 4 × 5, 3 × 7 or 2 × 9?", strand="Factor pairs", when="last month", calc=False),
    ],
    prereq=[
        dict(q=f'Add.<div class="vis">{pic(EQ((3, 7), "+", (2, 7), fs=44), EQ("=", (None, 7), fs=44))}</div>', a="5 sevenths", slide="Add the sevenths."),
        dict(q=f'3 parts are crossed out. How many parts are left?<div class="vis">{BARS(4, [4], cross=3, w=260, h=50)}</div><p class="frame">{BOX} parts</p>',
             a="1 part", slide="4 parts. 3 are crossed out. How many parts are left?"),
        dict(q=f'Circle the numerator.<div class="vis">{EQ((3, 5), fs=44)}</div>{choices(["3", "5"])}', a="3 (how many parts)",
             slide="Circle the numerator: 3 or 5?"),
    ],
    intro=dict(
        vocab=[("numerator", "how many parts (subtract these)"), ("denominator", "the size of the parts (stays the same)"),
               ("difference", "how much more one amount is than the other")],
        svg=pic(BARS(8, [6], cross=2, cols=(YEL,), w=380, h=44), EQ((6, 8), MINUS, (2, 8), "=", (4, 8), fs=40)),
        rule="Same denominator: subtract the numerators. Keep the denominator.",
        stem="___ eighths subtract ___ eighths is ___ eighths.",
    ),
    ido=[
        dict(wide=True, prompt="Take away. Cross out 1 eighth.", svg=side(BARS(8, [7], cross=1, cols=(YEL,), w=380), EQ((7, 8), MINUS, (1, 8), "=", (None, 8))), work="",
             a="6 eighths"),
        dict(wide=True, prompt="Find the difference between the 2 bars.", svg=side(DIFF(8, 7, 3, w=380), EQ((7, 8), MINUS, (3, 8), "=", (None, 8))), work="",
             a="4 eighths"),
        dict(wide=True, prompt="Start at the blue dot. Count back 5 sixths.",
             svg=side(NL(6, 0, 2, start=7, hops=[(5, ORANGE, None)], back=True, marks={7: (7, 6)}, w=560), EQ((7, 6), MINUS, (5, 6), "=", (None, 6))), work="",
             a="2 sixths"),
    ],
    wedo=[
        dict(wide=True, prompt="Take away. Cross out 2 fifths.", svg=side(BARS(5, [4], cross=2, cols=(YEL,), w=380), EQ((4, 5), MINUS, (2, 5), "=", (None, None))), work="",
             a="2 fifths"),
        dict(wide=True, prompt="Find the difference between the 2 bars.", svg=side(DIFF(10, 9, 3, w=380), EQ((9, 10), MINUS, (3, 10), "=", (None, None))), work="",
             a="6 tenths"),
        dict(prompt="Complete the part-whole model. Then subtract.", svg=pic(PW((5, 9), [(1, 9), (None, 9)], fs=32), EQ((5, 9), MINUS, (1, 9), "=", (None, 9), fs=40)),
             work="", a="4 ninths"),
        dict(prompt="Tiny subtracts. Is Tiny right? Explain why.",
             svg=side(SAYS("Tiny", [(7, 10), MINUS, (4, 10), "=", (3, 0)]), EQ((7, 10), MINUS, (4, 10), "=", (None, None), fs=40)),
             work=yes_no() + fr("Tiny is not right because") + lines(1),
             a="No. The answer is 3 tenths. Tiny subtracted the denominators too. The parts are still tenths."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Take away. Cross out 1 fifth.", svg=side(BARS(5, [4], cross=1, cols=(YEL,), w=380), EQ((4, 5), MINUS, (1, 5), "=", (None, None))), work="",
             a="3 fifths"),
        dict(stars=1, prompt="Circle True or False for each one.",
             svg=TF([(6, 8), MINUS, (2, 8), "=", (4, 8)], [(9, 10), MINUS, (4, 10), "=", (5, 0)], [(11, 12), MINUS, (5, 12), "=", (6, 12)]), work="",
             a="True. False (9 tenths − 4 tenths = 5 tenths). True."),
        dict(stars=1, prompt="Shade 7 parts. Cross out 4 parts. Then subtract.", svg=pic(BARS(9, [], n=1, write=True), EQ((7, 9), MINUS, (4, 9), "=", (None, None))),
             work="", a="3 ninths"),
        dict(stars=2, prompt="Omar subtracts. Is Omar right? Explain why.",
             svg=side(SAYS("Omar", [(8, 9), MINUS, (3, 9), "=", "5"]), EQ((8, 9), MINUS, (3, 9), "=", (None, None), fs=40)),
             work=yes_no() + fr("Omar is not right because") + lines(1),
             a="No. The answer is 5 ninths, not 5 wholes. The parts are still ninths, so the denominator stays 9."),
        dict(stars=2, prompt="Find the difference. Circle the answer.",
             wide=True, svg=pic(side(DIFF(10, 9, 4, w=380, h=40, gap=40), EQ((9, 10), MINUS, (4, 10), "=", "?")), MC([(5, 10), (5, 0), (13, 10), (5, 20)], per=4)),
             work="", a="a) 5 tenths"),
        dict(stars=2, wide=True, prompt="Start at the blue dot. Count back 6 eighths.",
             svg=side(NL(8, 0, 2, start=13, hops=[(6, ORANGE, None)], back=True, marks={13: (13, 8)}, w=560), EQ((13, 8), MINUS, (6, 8), "=", (None, 8))), work="",
             a="7 eighths"),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="People at a show are adults or children. Some children wear glasses. Find the fraction of children with no glasses.",
             svg=_wr(STORY(["Adults:", (7, 12)], ["With glasses:", (2, 12)], fs=40)),
             a="Children: 12 twelfths − 7 twelfths = 5 twelfths. No glasses: 5 twelfths − 2 twelfths = 3 twelfths."),
        dict(stars=3, prompt="Find the missing numerators.",
             svg=pic(EQ((10, 11), MINUS, (None, 11), "=", (7, 11), fs=40), EQ((15, 4), MINUS, (None, 4), "=", "2", fs=40)), work="",
             a="3 (10 − 3 = 7) and 7 (15 fourths − 7 fourths = 8 fourths = 2)"),
    ],
    exit=[
        dict(prompt="Subtract. Then write it as a whole number.", svg=EQ((11, 6), MINUS, (5, 6), "=", (None, 6), "=", None), work="", a="6 sixths = 1"),
        dict(prompt="Subtract.", svg=EQ((7, 9), MINUS, (5, 9), "=", (None, None)), work="", a="2 ninths"),
    ],
)

# ---------- Guide D (Y4 Spr B3 Step 13), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 13 · Subtract two fractions"
L["guide_url"] = "https://drive.google.com/file/d/1vb-XX0XQUP5yHYqpVIcJFuba-bO-6MQR/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To subtract fractions with the same denominator, subtract the numerators and keep the denominator: “If the denominators are the same, to subtract the fractions I subtract the numerators.”</p>
<div class="dnm"><b>Do not miss:</b> the denominator names the size of the parts and never changes (5 eighths − 3 eighths = 2 eighths, not 2 over 0). Show it as take away (cross out), difference (compare 2 bars) and part-whole.</div>
<h4>Key model</h4><p>Bars (or a folded paper strip); a number line for counting back.</p>
<h4>Avoid</h4><p>Subtracting from whole or mixed numbers, or different denominators. They come later.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Add fractions with the same denominator: 3 sevenths + 2 sevenths = 5 sevenths.</li><li>Take away: cross out 3 of 4 parts, 1 part is left.</li><li>The numerator tells how many parts.</li></ul>
<div class="dnm"><b>Gate:</b> if students subtract the denominators too, stop and run the TA pre-teach: cross out parts on a bar and complete the “sixths subtract sixths” stem.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>numerator</b> = how many parts (subtract these)</li><li><b>denominator</b> = the size of the parts (stays the same)</li><li><b>difference</b> = how much more one amount is than the other</li></ul>
<h4>Teacher words</h4><ul><li>“Are the denominators the same? Why does that matter?”</li><li>“What is the same when we add and when we subtract? What is different?”</li><li>“Show the subtraction on bars or a number line.”</li><li>“Is your answer greater or less than 1?”</li></ul>
<h4>Routine</h4><p>Read, model (fold or cross out), say the structure, solve, explain. Say “seven eighths subtract three eighths”.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Take away on one bar: cross out 1 eighth from 7 eighths.</li><li>Difference: compare 2 bars; the gap is the answer (same as take away).</li><li>Count back on a number line from an improper fraction (7 sixths − 5 sixths).</li></ol>
<h4>Watch for</h4><ul><li><b>Subtracting the denominators:</b> “The parts are still eighths.”</li><li><b>Crossing out from the wrong amount:</b> “Shade the first fraction first.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A crosses out or points; partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Writing a whole number (5) for 5 ninths:</b> “5 what? 5 ninths.”</li><li><b>Adding instead of subtracting:</b> “Is the answer smaller than the first fraction?”</li></ul>
<h4>If stuck</h4><p>Fold a paper strip into the parts and tear off the parts you take away.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips and colored pencils on the tables.</p>
<h4>Test formats practiced</h4><p>True or false equations (★ 2), “Explain why” (★★ 4 and We Do 4), multiple choice (★★ 5), a 2-step word problem with a working grid (★★★ 7).</p>
<h4>Skip if overloaded</h4><p>Protect: take away on one bar. Leave counting back past 1, the word problem and missing numerators until that is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>11 sixths − 5 sixths = 6 sixths = 1. Shows: subtracts from an improper fraction and sees a whole.</li><li>7 ninths − 5 ninths = 2 ninths. Shows: subtracts the numerators, keeps the denominator.</li></ul>
<h4>Show call</h4><p>Tiny: 5 eighths − 3 eighths = 2 over 0. “What has Tiny done?” (Tiny subtracted the denominators; the parts are still eighths: 2 eighths.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ eighths subtract ___ eighths is ___ eighths.” · “The denominators are the same, so I subtract the numerators.”</p><h4>Support</h4><p>Fraction strips and a number line.</p>""",
}
warm_text(L, "money (last term), multiply facts (fluency), column subtraction (last term), factor pairs (last month)")
L["warm_guide"] = warm_guide("Play QR notes for box 1; a multiplication chart for box 2; grid paper for box 3; 20 counters to make arrays for box 4.")
L["learn_guide"] = _gd(intro="In this lesson we will subtract fractions with the same denominator.",
                       point="Same-size parts: subtract how many parts, keep the part size. The denominator names the size of the parts, so it does not change.",
                       ell="Pre-teach 3 words only: numerator, denominator, difference. Say the unit: “6 eighths subtract 2 eighths”.",
                       student="“___ eighths subtract ___ eighths is ___ eighths.” Choral, partner, alone.",
                       tier2="Fold a paper strip into eighths; shade 6, tear or cross out 2. Keep the strip out all lesson.")

for p, g in zip(L["prereq"], [
    _gd(point="Add the numerators, keep the denominator: 5 sevenths. Subtracting works the same way.", say="“Which number stays the same?”",
        ell="Frame: “3 sevenths + 2 sevenths = ___ sevenths.”", tier2="Shade 3, then 2 more, on one sevenths strip.",
        watch="Writing 5 fourteenths. Response: “The parts are still sevenths.”"),
    _gd(point="Take away: 4 parts, 3 crossed out, 1 part left.", say="“Count the parts that are not crossed out.”",
        ell="Gesture: a cross with your fingers for “cross out”. Frame: “___ parts are left.”", tier2="Cover the crossed-out parts with a card.",
        watch="Writing 3 (counting the crossed-out parts). Response: “Which parts are still there?”"),
    _gd(point="The numerator tells how many parts we have; the denominator tells the size of the parts.", say="“Which number tells how many parts?”",
        ell="Point to the top number: numerator. Frame: “The numerator is ___.”", tier2="Forced choice with a bar: 3 parts shaded of 5.",
        watch="Circling 5. Response: “5 tells how many parts make 1 whole. How many do we have?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Take away on one bar: 7 eighths, cross out 1 eighth, 6 eighths left. The parts stay eighths.",
        say="“7 eighths subtract 1 eighth is 6 eighths.”", steps="1. Shade 7 eighths. 2. Cross out 1. 3. Count what is left: 6. 4. Keep eighths.",
        ell="Students echo the stem twice.", tier2="Fold a strip into eighths; tear off 1 part.",
        watch="Writing 6 over 0. Response: “Did the parts change size? Still eighths.”"),
    _gd(point="Difference: compare 7 eighths and 3 eighths. The gap is 4 eighths, the same as taking away.",
        say="“How many more eighths in the top bar?”", steps="1. Line up the 2 bars. 2. Find where the blue bar stops. 3. Count the yellow parts past it: 4.",
        ell="Teach “difference” with 2 towers of cubes. Frame: “The difference is ___ eighths.”", tier2="Put a ruler on the dashed line; count the parts in the gap.",
        watch="Adding (10 eighths). Response: “Difference means how many more, so we subtract.”"),
    _gd(point="Count back on the number line: start at 7 sixths, 5 jumps back, land on 2 sixths.",
        say="“Start at 7 sixths. Count back: 6, 5, 4, 3, 2 sixths.”", student="“7 sixths subtract 5 sixths is 2 sixths.”",
        steps="1. Put a finger on 7 sixths. 2. Jump back 5 sixths. 3. Read where you land: 2 sixths.",
        ell="Count back together with a finger on each tick.", tier2="Draw each jump; count the arcs aloud.",
        watch="Counting the start tick as a jump (3 sixths). Response: “A jump goes from tick to tick.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="4 fifths, cross out 2 fifths, 2 fifths left.", say="“Cross out 2. What is left?”",
        ell="Partners: A crosses out, B says the stem: “4 fifths subtract 2 fifths is 2 fifths.”", tier2="Fifths strip; cover the crossed parts.",
        watch="Writing 2 over 0 or 2 tenths. Response: “The parts are still fifths.”"),
    _gd(point="Difference: 9 tenths and 3 tenths; the gap is 6 tenths.", say="“How many more tenths does the top bar have?”",
        ell="Frame: “The difference is ___ tenths.”", tier2="Count the gap with a finger on each part.",
        watch="Writing 12 tenths. Response: “Is the difference bigger than both bars? Subtract.”"),
    _gd(point="Part-whole: the whole is 5 ninths, one part is 1 ninth, so the other part is 4 ninths. A part-whole model is a subtraction.",
        say="“The whole is 5 ninths. What is the missing part?”", ell="Frame: “The whole is ___. One part is ___. The other part is ___.”",
        tier2="Ninths strip: 5 shaded, cover 1.", watch="Writing 6 ninths (adding). Response: “The parts are smaller than the whole.”"),
    _gd(point="Explain why: Tiny subtracted the denominators. The parts are still tenths, so 7 tenths − 4 tenths = 3 tenths.",
        student="“Tiny is not right because the denominator stays the same.”", ell="Frame: “Tiny is not right because ___.”",
        tier2="Tenths strip: 7 shaded, cross out 4: what size are the parts left?",
        watch="Agreeing with Tiny. Response: “Can a whole have 0 parts? The parts are still tenths.”", reveals="Knows the denominator names the part size."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="★ 4 fifths, cross out 1, 3 fifths left.", steps="1. Count the shaded parts: 4. 2. Cross out 1. 3. Count what is left: 3. 4. Keep fifths.",
        tell="“Only cross out shaded parts. Keep the denominator.”", ell="Frame: “4 fifths subtract 1 fifth is ___ fifths.”",
        tier2="Fifths strip; cover the crossed-out part.", watch="Writing 3 over 0. Response: “Still fifths.”"),
    _gd(point="★ True or false: row 2 is false because the denominator stays 10: 5 tenths.",
        steps="1. Read one row. 2. Subtract the numerators. 3. Check the denominator stays the same. 4. Circle True or False.",
        tell="“Check the denominator in every row.”", ell="Teach True = right, False = not right.", tier2="Cover 2 rows; check one at a time.",
        watch="Circling True for row 2. Response: “Can the parts be zeroths? The parts are tenths.”"),
    _gd(point="★ Shade 7 ninths, cross out 4: 3 ninths left. The picture shows why the denominator stays 9.",
        steps="1. Shade 7 parts. 2. Cross out 4 of them. 3. Count what is left: 3. 4. Write 3 over 9.",
        tell="“Shade first. Then cross out shaded parts.”", ell="Frame: “I shaded ___. I crossed out ___. ___ are left.”",
        tier2="Shade with the student first.", watch="Crossing out white parts. Response: “Take away from the parts you have.”"),
    _gd(point="★★ Explain why: 8 ninths − 3 ninths = 5 ninths, not 5. The parts are ninths, so the answer is 5 ninths.",
        steps="1. Subtract the numerators: 8 − 3 = 5. 2. Keep the denominator 9. 3. Write 5 ninths. 4. Write why Omar is not right.",
        tell="“5 wholes would be much more than 8 ninths.”", ell="Frame: “Omar is not right because ___.”",
        tier2="Ninths strip: 8 shaded, cross out 3, count the ninths.", watch="Agreeing with Omar. Response: “5 what? 5 ninths.”",
        reveals="Keeps the unit (ninths) in the answer."),
    _gd(point="★★ Multiple choice: the difference is 5 tenths (a). The denominator stays 10.",
        steps="1. Count the gap: 5. 2. Keep tenths. 3. Circle a.", tell="“Look out: b, c and d change the denominator or add.”",
        ell="Read the 4 choices aloud.", tier2="Cross out the choices that are not tenths first.",
        watch="Circling c (adding). Response: “Difference means subtract.”"),
    _gd(point="★★ Count back 6 eighths from 13 eighths: land on 7 eighths.",
        steps="1. Put a finger on 13 eighths. 2. Jump back 6 eighths. 3. Read where you land: 7 eighths.",
        tell="“Count the jumps, not the ticks.”", ell="Count back aloud: 12, 11, 10, 9, 8, 7 eighths.",
        tier2="Mark each jump with a pencil arc.", watch="Landing on 8 eighths. Response: “Start counting with the first jump.”"),
    _gd(point="★★★ 2 steps: children = 12 twelfths − 7 twelfths = 5 twelfths; no glasses = 5 twelfths − 2 twelfths = 3 twelfths.",
        steps="1. All the people are 12 twelfths. 2. Subtract the adults: 5 twelfths are children. 3. Subtract the children with glasses: 3 twelfths.",
        tell="“Use the grid. Draw a bar of 12 parts. Do step 1, then step 2.”",
        ell="Pre-teach “adults”, “children”, “glasses” with pictures. Frame: “___ twelfths are children.”",
        tier2="Draw a bar of 12; color 7 for adults, 2 for glasses; count the rest.",
        watch="Stopping at 5 twelfths. Response: “Some children wear glasses. Take them away too.”", reveals="Solves a 2-step fraction problem. Skip if overloaded."),
    _gd(point="★★★ Missing numerators: 10 − 3 = 7, so 3; 2 wholes = 8 fourths, and 15 − 7 = 8, so 7.",
        steps="1. Think: 10 − ? = 7. 2. Write 3. 3. 2 = 8 fourths. 4. 15 − ? = 8. 5. Write 7.",
        tell="“Change the 2 into fourths first.”", ell="Frame: “10 subtract ___ is 7.”", tier2="Fourths strips: build 15 fourths, take away until 2 wholes are left.",
        watch="Writing 13 for the second (15 − 2). Response: “2 is 2 wholes. How many fourths is that?”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="11 sixths − 5 sixths = 6 sixths = 1 whole.", ell="Read it aloud once.", tier2="Fraction strips on the table; no prompting.",
        watch="Writing 6 over 0, or not seeing 6 sixths = 1. Note it; reteach 6 sixths = 1 whole.", reveals="Subtracts from an improper fraction and sees a whole."),
    _gd(point="7 ninths − 5 ninths = 2 ninths.", ell="Read it aloud once.", tier2="Fraction strips on the table.",
        watch="Writing 2 over 0. Note who subtracts the denominators.", reveals="Keeps the denominator."),
]): p["guide"] = g

add_intros(L,
    prereq=["In this problem we add 2 fractions.", "In this problem we count the parts left.", "In this problem we find the numerator."],
    ido=["In this problem we take away on a bar.", "In this problem we find the difference between 2 bars.", "In this problem we count back on a number line."],
    wedo=["In this problem we take away 2 fifths.", "In this problem we find the difference in tenths.",
          "In this problem we find a missing part.", "In this problem we check Tiny's answer and explain why."],
    youdo=["In this problem we take away 1 fifth.", "In this problem we check if each equation is true.", "In this problem we shade and cross out.",
           "In this problem we check Omar's answer and explain why.", "In this problem we choose the difference.",
           "In this problem we count back 6 eighths.", "In this problem we find the children with no glasses.", "In this problem we find missing numerators."],
    exit=["In this problem we subtract and find 1 whole.", "In this problem we subtract 2 fractions."])
add_tools(L, "prereq", [[fbar(7, 5)], [fbar(4, 4)], [fbar(5, 3)]])
add_tools(L, "ido", [[fbar(8, 7)], [fbar(8, 7)], [ntool(6, 0, 2, 7, [(7 / 6, 2 / 6)])]])
add_tools(L, "wedo", [[fbar(5, 4)], [fbar(10, 9)], [fbar(9, 5)], [fbar(10, 7)]])
add_tools(L, "youdo", [[fbar(5, 4)], [fbar(10, 9)], [fbar(9, 7)], [fbar(9, 8)], [fbar(10, 9)], [ntool(8, 0, 2, 13, [(13 / 8, 7 / 8)])],
                       [fbar(12, 7), {"k": "grid", "cols": 16, "rows": 10}], [fbar(4, 15, 4)]])
add_tools(L, "exit", [[fbar(6, 11, 2)], [fbar(9, 7)]])
big_boxes(L)
fix_prompts(L)
