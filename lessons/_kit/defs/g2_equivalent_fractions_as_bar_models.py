"""G2 · Equivalent fractions as bar models (support block lesson).
Sources: WRM Year 3 Spring Block 3 (Fractions A) Step 10 teaching slides, worksheet, TA pre-teach, answers and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: bars of the SAME length stacked so the
shaded amounts line up, a bar split again with dashed lines (split every part the same way), and a fraction wall
(halves, quarters, fifths, tenths). No multiply or divide rule (Guide D: not this step)."""
import svg
from lessons import BOX, SBOX, choices, coins_svg, _gd
from defs._g4_fractions_b import fbars, R, C1, C2, C3
from defs._g4_fractions import split_bars, eqm, col, row
from defs.g4_recognise_equivalent_fractions import wall
from defs._cc_b2 import measure, finish, sheet_guide

E = lambda *items, fs=60: eqm(list(items), fs=fs)
pic = lambda *s: col(*s, gap=16)
# bar parts are drawn #fefefe (looks white) so the sheet does not read them as write-in number boxes: only the
# answer boxes in the equations set the number-space height, and the picture can sit in a half-width cell.
NW = lambda s: s.replace('fill="white"', 'fill="#fefefe"')
B = lambda rows, unit=240, h=56, write=False: NW(fbars(rows, unit=unit, h=h, gap=14, fs=32, write=write))
SB = lambda *a, **k: NW(split_bars(*a, **k))
WL = lambda *a, **k: NW(wall(*a, **k))


def unequal_bar(w=300, h=46):
    """a bar cut into 4 parts that are NOT equal (for the check)."""
    xs = [round(w * f) for f in (0, 0.13, 0.5, 0.7, 1)]
    b = "".join(f'<rect x="{6 + xs[i]}" y="6" width="{xs[i+1] - xs[i]}" height="{h}" fill="white" stroke="#222" stroke-width="2.5"/>' for i in range(4))
    return NW(svg._svg(w + 12, h + 12, b))


def equal_bar(d=4, w=300, h=46):
    b = "".join(f'<rect x="{6 + i * w / d:.1f}" y="6" width="{w / d:.1f}" height="{h}" fill="white" stroke="#222" stroke-width="2.5"/>' for i in range(d))
    return NW(svg._svg(w + 12, h + 12, b))


def lab_bars(items, w=300, h=46, fs=30):
    """bars of the same length with a letter on the left: items = [(letter, d)], all parts blank (students shade)."""
    b, y = "", 6
    for lt, d in items:
        b += f'<text x="4" y="{y + h * 0.72:.0f}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700">{lt}</text>'
        for i in range(d):
            b += f'<rect x="{44 + i * w / d:.1f}" y="{y}" width="{w / d:.1f}" height="{h}" fill="white" stroke="#222" stroke-width="2.2"/>'
        y += h + 16
    return NW(svg._svg(w + 50, y - 10, b)).replace('<svg ', '<svg data-write="1" ', 1)


WALL4 = lambda labels=True: WL([(2, 0), (4, 0), (5, 0), (10, 0)], w=320, h=44, whole=True, labels=labels, fs=17)

L = dict(
    id="G2_Equivalent_fractions_as_bar_models", warm_h=30, check_h=48,
    tools=["fractionbar", "fractionstrips", "partition", "numberline"],
    grade="Grade 2",
    title="Equivalent fractions as bar models",
    ican="I can use bar models to find equivalent fractions.",
    ccss="3.NF.A.3.B",
    wrm="WRM Year 3 · Spring Block 3 · Step 10",
    student_intro="In this lesson we will use bars to find fractions that are the same amount.",
    warm4=[
        dict(q='<p class="big">4 × 5 =</p>', a="20", slide="4 × 5 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Count the money.<div class="vis">{coins_svg([25, 25, 10], grade="Grade 2")}</div><p class="frame">{BOX} dirhams</p>', a="60 dirhams",
             slide="25 dh + 25 dh + 10 dh = ___ dirhams", strand="Money", when="last term", calc=False),
        dict(q='<p class="big">63 − 27 =</p>', a="36", slide="63 − 27 = ___", strand="Add and subtract", when="last month", calc=True),
        dict(q=f'Find the length.<div class="vis">{measure("crayon", 7, "cm", n=9)}</div><p class="frame">{BOX} cm</p>', a="7 cm",
             slide="How long is the crayon? ___ cm", strand="Length", when="last week", calc=False),
    ],
    prereq=[
        dict(q=f'Write the fraction shaded.<div class="vis">{col(B([R(4, 1, lab=None)], unit=200, h=60), E((None, None), fs=64), gap=10)}</div>', a="1/4", slide="What fraction is shaded?"),
        dict(q=f'Count the eighths in 1 whole.<div class="vis">{B([R(8, 0, lab=None)], unit=230, h=46)}</div><p class="frame">{SBOX} eighths</p>', a="8", slide="How many eighths are there in 1 whole?"),
        dict(q=f'Circle the bar with equal parts.<div class="vis">{col(unequal_bar(w=220), equal_bar(w=220), gap=14)}</div>{choices(["top", "bottom"])}',
             a="bottom", slide="Which bar has 4 equal parts?"),
    ],
    intro=dict(
        vocab=[("equivalent", "the same amount"), ("equal parts", "parts that are the same size"), ("whole", "the whole bar")],
        svg=pic(B([R(2, 1), R(4, 2, fill=C2)], unit=250), E((1, 2), "=", (2, 4))),
        rule="Use bars that are the same length. If the same amount is shaded, the fractions are equivalent.",
        stem="I know ___ is equivalent to ___ because the same amount is shaded.",
    ),
    ido=[
        dict(prompt="Compare 1/2 and 2/4. Is the same amount shaded?", svg=pic(B([R(2, 1), R(4, 2, fill=C2)], unit=250), E((1, 2), "=", (None, 4))), a="Yes. 1/2 = 2/4",
             notes="SAY: 'Two bars. The same length.' Run a finger down from the end of the top shading. 'The shading ends in the same place. 1/2 is equivalent to 2/4.'"),
        dict(prompt="How many eighths are equivalent to 1/2?", svg=pic(B([R(2, 1), R(8, 4, fill=C2)], unit=250), E((1, 2), "=", (None, 8))), a="1/2 = 4/8",
             notes="SAY: 'Top bar: 1/2. Bottom bar: eighths.' Count the shaded eighths: 1, 2, 3, 4. 'Same amount, so 1/2 is equivalent to 4/8.'"),
        dict(prompt="Split each third into 3 equal parts.", svg=pic(SB(3, 1, 3, w=250, h=56), E((1, 3), "=", (None, 9))), a="1/3 = 3/9",
             notes="THINK ALOUD: 'Every third gets 2 dashed lines. Now 9 equal parts. 3 are shaded.' SAY: '1/3 is equivalent to 3/9. The shaded amount did not change.'"),
    ],
    wedo=[
        dict(prompt="Shade 2/4 on the bottom bar. Is it the same amount as 1/2?", svg=B([R(2, 1), R(4, 0, lab=(2, 4))], unit=250, write=True),
             work=choices(["Yes", "No"]), a="Yes. 1/2 = 2/4",
             notes="Partner A shades 2 quarters. Partner B checks the end of the shading with a ruler. Both say: 'I know 1/2 is equivalent to 2/4 because the same amount is shaded.'"),
        dict(prompt="Split each third into 2 equal parts.", svg=pic(SB(3, 2, 2, w=250, h=56), E((2, 3), "=", (None, 6))), a="2/3 = 4/6",
             notes="ASK: 'How many parts now?' (6.) 'How many shaded?' (4.) Chorus: '2/3 is equivalent to 4/6.'"),
        dict(prompt="Use the fraction wall. Is 1/2 equivalent to 3/5?", svg=WL([(2, 1), (4, 0), (5, 3), (10, 0)], w=320, h=44, whole=True, fs=17),
             work=choices(["is", "is not"]), a="is not (3/5 is more than 1/2)",
             notes="Run a ruler down from the end of 1/2. ASK: 'Does 3/5 end in the same place?' (No, it goes past.) SAY: '1/2 is not equivalent to 3/5.'"),
        dict(prompt="Fatima says 2/5 is equivalent to 2/4. Do you agree?", svg=B([R(5, 2), R(4, 2, fill=C2)], unit=250),
             work=choices(["I agree", "I do not agree"]), a="I do not agree. The shaded amounts are different.",
             notes="ASK: 'Same length bars? Does the shading end in the same place?' (No.) SAY: 'Both have 2 shaded, but the parts are different sizes. Not equivalent.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Shade the bottom bar to show the same amount.", svg=pic(B([R(2, 1), R(4, 0, lab=None)], unit=240, write=True), E((1, 2), "=", (None, 4))), a="2/4"),
        dict(stars=1, prompt="Shade the bottom bar to show the same amount.", svg=pic(SB(3, 1, 2, w=250, h=56, shade_bottom=False), E((1, 3), "=", (None, 6))), a="2/6"),
        dict(stars=1, prompt="Shade the bottom bar to show the same amount.", svg=pic(SB(2, 1, 3, w=250, h=56, shade_bottom=False), E((1, 2), "=", (None, 6))), a="3/6"),
        dict(stars=2, prompt="Shade the bottom bar. Complete.", svg=pic(SB(3, 2, 3, w=250, h=56, shade_bottom=False), E((2, 3), "=", (None, 9))), a="6/9"),
        dict(stars=2, prompt="Use the fraction wall. Is 1/4 equivalent to 2/10?", svg=WL([(2, 0), (4, 1), (5, 0), (10, 2)], w=320, h=44, whole=True, fs=17),
             work=choices(["is", "is not"]), a="is not (2/10 is less than 1/4)"),
        dict(stars=2, prompt="Use the fraction wall. Complete.", svg=pic(WL([(2, 0), (4, 0), (5, 2), (10, 4)], w=320, h=44, whole=True, fs=17), E((2, 5), "=", (None, 10))), a="4/10"),
        dict(stars=3, prompt="Which bars can show a fraction equivalent to 3/4? Circle.", svg=pic(B([R(4, 3, lab=(3, 4))], unit=300, h=46), lab_bars([("A", 8), ("B", 6), ("C", 12)])),
             work=choices(["A", "B", "C"]), a="A (6/8) and C (9/12). B does not work: 6 parts cannot make 3/4."),
        dict(stars=3, prompt="Complete the fractions equivalent to 1/2.", svg=pic(B([R(2, 1), R(4, 2, fill=C2, lab=None), R(6, 3, fill=C3, lab=None), R(8, 4, fill=C2, lab=None)], unit=260, h=40),
                                                                                 E((1, 2), "=", (None, 4), "=", (None, 6), "=", (None, 8), fs=34)), a="2/4, 3/6, 4/8"),
    ],
    exit=[
        dict(wide=True, prompt="Split each quarter into 2 equal parts. Complete.", svg=pic(SB(4, 1, 2, w=250, h=56), E((1, 4), "=", (None, 8))), a="2/8"),
        dict(wide=True, prompt="Is 1/3 equivalent to 2/6? Circle.", svg=B([R(3, 1), R(6, 2, fill=C2)], unit=250, h=46), work=choices(["Yes", "No"]),
             a="Yes. The same amount is shaded."),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 3 · Step 10 · Equivalent fractions as bar models"
L["guide_url"] = "https://drive.google.com/file/d/1Rgd5Go_ebSKR_UWXyVmSwq-DriIdYx3E/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Two fractions are equivalent when the same amount of an equal-length bar is shaded: “I know ___ is equivalent to ___ because the same amount is shaded.”</p>
<div class="dnm"><b>Do not miss:</b> the bars must be the same length. Split EVERY part into the same number of smaller equal parts. Compare the shaded amount, not the number of shaded parts.</div>
<h4>Key model</h4><p>Equal-length bars stacked so the ends line up; a bar split again with dashed lines; a fraction wall.</p>
<h4>Avoid</h4><p>A written multiply or divide rule. Comparing bars of different lengths.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Read every box aloud. Rotate: multiply facts, money, subtract 2-digit numbers, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a fraction of a bar: 1/4.</li><li>Eighths in 1 whole: 8.</li><li>Equal parts: the parts are the same size.</li></ul>
<div class="dnm"><b>Gate:</b> if “equal parts” is not secure, fold paper strips in half and in half again before the lesson (instructional assistant pre-teach).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>equivalent</b> = the same amount</li><li><b>equal parts</b> = parts that are the same size</li><li><b>whole</b> = the whole bar</li></ul>
<h4>Teacher words</h4><ul><li>“How many equal parts? What fraction is shaded?”</li><li>“Why must the bars be the same length?”</li><li>“Is the same amount shaded? Then they are equivalent.”</li><li>“Split each part into the same number of smaller parts.”</li></ul>
<h4>Routine</h4><p>Read it, fold or shade it, say the stem, check the end of the shading, write it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>1/2 over 2/4: same length bars, same amount shaded.</li><li>1/2 over eighths: count 4 eighths.</li><li>Split each third into 3: 1/3 = 3/9.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts shaded parts only:</b> “Is the same AMOUNT shaded? Look where the shading ends.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A shades, B checks the end of the shading with a ruler; both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Same numerator = equivalent (Fatima):</b> “The parts are different sizes. Does the shading end in the same place?”</li></ul>
<h4>If stuck</h4><p>Give the second strip already folded, so students only compare the shaded amount.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Paper strips and a fraction wall on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: equal-length bars, same amount shaded, name the pair. Leave the ★★★ problems until the two-bar comparison is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>1/4 = 2/8. Shows: splits each part equally.</li><li>1/3 and 2/6: Yes. Shows: judges the shaded amount, not the digits.</li></ul>
<h4>Show call</h4><p>Show a 1/5 bar above an equal-length bar in tenths. “Which fraction of the second bar is equivalent to 1/5? How do you know?” (2/10.)</p>""",
    "Sheet": sheet_guide("“The bar is split into ___ equal parts.” “I know ___ is equivalent to ___ because the same amount is shaded.”",
                         "Paper strips of one length, a fraction wall, colored pencils and a ruler to check the end of the shading."),
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to the key word in each box: “times”, “dirhams”, “minus”, “cm”.",
    tier2="Read the boxes aloud. Have counters, play dirham coins, base ten blocks and a real ruler.",
    watch="Students who count the coins (3) instead of the dirhams. Response: “Count the dirhams: 25, 50, 60.”")
L["learn_guide"] = _gd(intro="In this lesson we will use bars to find fractions that are the same amount.",
    point="Equivalent fractions cover the same amount of the same-length bar. They look different (more, smaller parts) but are worth the same.",
    ell="Pre-teach 3 words: equivalent, equal parts, whole. Gesture “same amount” with two flat hands at the same height.",
    student="“I know ___ is equivalent to ___ because the same amount is shaded.” Choral, partner, alone.",
    tier2="Fold two paper strips of one length: one in halves, one in quarters. Lay them on top of each other before any numbers.",
    watch="Students who think “equivalent” means the same numbers. Response: “Different numbers, same amount. Look at the shading.”")

FB = lambda d, k=0: {"k": "fractionbar", "den": d, "shaded": k, "bars": 1, "labelParts": True}
finish(L, {
    "prereq": [
        dict(intro="In this problem we write the fraction shaded.", point="Count all the equal parts for the denominator: 4. Count the shaded part: 1.",
             steps=["Count all the parts: 4.", "Count the shaded parts: 1.", "Write 1/4."],
             ell="Frame: “The bar is split into ___ equal parts. ___ is shaded.”", tier2="Touch and count each part with a finger.",
             watch="Writing 1/3 (counting only the white parts). Response: “Count ALL the parts for the bottom number.”", tools=[FB(4, 1)]),
        dict(intro="In this problem we count the eighths in 1 whole.", point="8 eighths make 1 whole bar.",
             steps=["Count each part.", "Say “8 eighths”."], ell="Frame: “There are ___ eighths in 1 whole.”",
             tier2="Count with a finger on each part.", watch="Counting the lines (9). Response: “Count the spaces, not the lines.”", tools=[FB(8)]),
        dict(intro="In this problem we find the bar with equal parts.", point="Equal parts are the same size. Only then can we name quarters.",
             steps=["Look at each part.", "Are they the same size?", "Circle the bar with equal parts."],
             ell="Pre-teach “equal” with two same-size blocks. Frame: “The parts are equal.”", tier2="Forced choice: point to one small and one big part: “Same size?”",
             watch="Choosing the top bar because it has 4 parts. Response: “4 parts, but are they the same size?”",
             stuck="Gate: fold a paper strip in half, then in half again."),
    ],
    "ido": [
        dict(intro="In this problem we compare 1/2 and 2/4.", point="Same length bars, and the shading ends in the same place, so 1/2 and 2/4 are the same amount.",
             steps=["Check the bars are the same length.", "Look where each shading ends.", "Same place: equivalent."],
             say="“The shading ends in the same place.”", student="“I know 1/2 is equivalent to 2/4 because the same amount is shaded.”",
             ell="Gesture “same” with flat hands. Choral stem.", tier2="Two paper strips: fold one in half, one in quarters, lay one on top.",
             watch="“2/4 is more because 2 is more than 1.” Response: “More parts, but smaller parts. Same amount.”", tools=[FB(2, 1), FB(4, 2)]),
        dict(intro="In this problem we find how many eighths are equivalent to 1/2.", point="Count the eighths under the half: 4. 1/2 = 4/8.",
             steps=["Look at the top shading.", "Count the eighths under it: 4.", "Write 4/8."],
             say="“How many eighths fit under the half?”", student="“1/2 is equivalent to 4/8.”",
             ell="Frame: “1/2 is equivalent to ___ eighths.”", tier2="Lay a ruler down from the end of the half.",
             watch="Writing 1/8 (copying the 1). Response: “Count the shaded eighths.”", tools=[FB(8)]),
        dict(intro="In this problem we split each third into 3 equal parts.", point="Split EVERY third the same way: 9 parts, 3 shaded. The shaded amount stays the same.",
             steps=["Draw 2 dashed lines in each third.", "Count all the parts: 9.", "Count the shaded parts: 3.", "Write 3/9."],
             say="“Split each part into the same number of smaller parts.”", student="“1/3 is equivalent to 3/9.”",
             ell="Gesture “split” with a chopping hand.", tier2="Fold a thirds strip into 3 again; count.",
             watch="Splitting only the shaded third. Response: “Split ALL the parts the same way.”", tools=[FB(9)]),
    ],
    "wedo": [
        dict(intro="In this problem we shade 2/4 and compare it to 1/2.", point="2 quarters fill the same space as 1 half.",
             steps=["Shade 2 quarters.", "Check the end of the shading.", "Circle Yes."],
             ell="Partners: A shades, B says the stem.", tier2="Shade on a real quarters strip first.",
             watch="Shading 1 quarter (copying 1). Response: “Shade 2 quarters. Does it reach the end of the half?”", tools=[FB(4)]),
        dict(intro="In this problem we split each third into 2 equal parts.", point="Each third becomes 2 sixths: 2 thirds become 4 sixths.",
             steps=["Count all the parts: 6.", "Count the shaded parts: 4.", "Write 4/6."],
             ell="Frame: “2/3 is equivalent to ___.”", tier2="Count each shaded small part with a finger.",
             watch="Writing 2/6. Response: “Count the shaded small parts again: 4.”", tools=[FB(6)]),
        dict(intro="In this problem we use the fraction wall to compare 1/2 and 3/5.", point="3/5 ends past 1/2, so they are not equivalent.",
             steps=["Find 1/2. Put a ruler at the end.", "Find 3/5.", "Same place? No: is not."],
             ell="Frame: “1/2 ___ equivalent to 3/5.”", tier2="Lay a ruler straight down.",
             watch="“The marks are close, so is.” Response: “Close is not the same. Do they line up?”"),
        dict(intro="In this problem we check what Fatima says.", point="2/5 and 2/4 both have 2 shaded, but fifths are smaller, so 2/5 is less.",
             steps=["Look at both bars.", "Does the shading end in the same place?", "No: I do not agree."],
             say="“Same number shaded. Same amount?”", student="“I do not agree. The shaded amounts are different.”",
             ell="Frame: “I do not agree because ___.”", tier2="Cut out both bars and lay one on top.",
             watch="Agreeing because both have 2. Response: “Are the parts the same size?”", tools=[FB(5, 2), FB(4, 2)]),
    ],
    "youdo": [
        dict(intro="Shade the bottom bar to show 1/2.", point="2 quarters are the same amount as 1 half.",
             steps=["1. Look at the top shading.", "2. Shade the bottom bar to the same place.", "3. Count the shaded quarters.", "4. Write it."],
             tell="“Your shading must end in the same place as the top bar.”", ell="Frame: “1/2 is equivalent to ___.”",
             tier2="Lay a ruler down from the end of the top shading.", watch="Shading 1 quarter. Response: “Shade to the end of the half.”", tools=[FB(4)]),
        dict(intro="Shade the bottom bar to show 1/3.", point="Each third splits into 2 sixths: 1/3 = 2/6.",
             steps=["1. Shade under the top shading.", "2. Count all the parts: 6.", "3. Count the shaded parts.", "4. Write it."],
             tell="“Count the small parts, not the lines.”", ell="Frame: “1/3 is equivalent to ___.”",
             tier2="Number the small parts 1 to 6.", watch="Writing 1/6. Response: “The shaded third is now 2 small parts.”", tools=[FB(6)]),
        dict(intro="Shade the bottom bar to show 1/2.", point="Each half splits into 3 sixths: 1/2 = 3/6.",
             steps=["1. Shade under the top shading.", "2. Count all the parts: 6.", "3. Count the shaded parts.", "4. Write it."],
             tell="“Look at the top bar first. How much is shaded?”", ell="Frame: “1/2 is equivalent to ___.”",
             tier2="Use a ruler down the end of the half.", watch="Writing 2/6. Response: “Count the shaded sixths again: 3.”", tools=[FB(6)]),
        dict(intro="Shade the bottom bar. Complete 2/3 = ?/9.", point="Each third splits into 3 ninths, so 2 thirds = 6 ninths.",
             steps=["1. Shade under the 2 thirds.", "2. Count all the parts: 9.", "3. Count the shaded parts: 6.", "4. Write 6/9."],
             tell="“2 thirds are shaded. Shade all the small parts under them.”", ell="Frame: “2/3 is equivalent to ___.”",
             tier2="Cover the white third. Count only under the shading.", watch="Writing 3/9 (one third only). Response: “2 thirds are shaded. Count under both.”", tools=[FB(9)]),
        dict(intro="Use the fraction wall. Compare 1/4 and 2/10.", point="2/10 ends before 1/4, so 1/4 is not equivalent to 2/10.",
             steps=["1. Find 1/4.", "2. Find 2/10.", "3. Do the ends line up?", "4. Circle is or is not."],
             tell="“Use a ruler. Look straight down.”", ell="Frame: “1/4 ___ equivalent to 2/10.”",
             tier2="Lay a ruler at the end of 1/4.", watch="Circling is (close enough). Response: “Close is not the same. Do the ends line up?”"),
        dict(intro="Use the fraction wall. Complete 2/5 = ?/10.", point="Each fifth is 2 tenths, so 2 fifths are 4 tenths.",
             steps=["1. Find 2/5.", "2. Look straight down to the tenths.", "3. Count the shaded tenths.", "4. Write it."],
             tell="“Count the tenths under the 2 fifths.”", ell="Frame: “2/5 is equivalent to ___ tenths.”",
             tier2="Lay a ruler at the end of 2/5.", watch="Writing 2/10. Response: “Count the shaded tenths: 4.”", tools=[FB(10)]),
        dict(intro="Find the bars that can show a fraction equivalent to 3/4.", point="A works (6/8) and C works (9/12): the end of 3/4 lands on a line. On B (sixths) it lands in the middle of a part.",
             steps=["1. Shade bar A to the end of 3/4.", "2. Does it end on a line?", "3. Try B, then C.", "4. Circle the bars that work."],
             tell="“The shading must end on a line, at the same place as 3/4.”", ell="Frame: “Bar ___ works. It shows ___.”",
             tier2="Lay a ruler down from the end of 3/4 across all 3 bars.", watch="Circling B. Response: “Does the ruler land on a line in bar B?”",
             reveals="Sees that the end of the shading must line up."),
        dict(intro="Complete the fractions equivalent to 1/2.", point="Every bar is shaded to the middle: 2/4, 3/6, 4/8 are all the same amount as 1/2.",
             steps=["1. Count the shaded quarters.", "2. Count the shaded sixths.", "3. Count the shaded eighths.", "4. Write each one."],
             tell="“All the shading ends in the same place, half way.”", ell="Frame: “1/2 = ___ = ___ = ___.”",
             tier2="Cover the bars and show one at a time.", watch="Writing 2/6 (counting on by 1). Response: “Count the shaded sixths: 3.”",
             reveals="Sees a family of fractions equal to 1/2."),
    ],
    "exit": [
        dict(intro="Split each quarter into 2 equal parts. Complete.", point="Split every quarter the same way: 8 parts, 2 shaded. The shaded amount stays the same, so 1/4 = 2/8.",
             ell="Read aloud once. Frame: “1/4 is equivalent to ___.”", tier2="Allow a paper strip.",
             watch="Writing 1/8. Response: note it; reteach “count the shaded small parts”.", reveals="Splits each part equally: 2/8.", tools=[FB(8)]),
        dict(intro="Compare 1/3 and 2/6.", point="The shading ends in the same place, so the same amount is shaded: Yes.",
             ell="Frame: “Yes, because ___.”", tier2="Allow a ruler.",
             watch="No because the numbers are different. Response: note it; reteach with the bars: look where the shading ends.", reveals="Judges the amount, not the digits."),
    ],
})


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; tools on every problem; warm-up wording
from defs._g2gap import S, close_gaps, FBAR, ARR, COL, BUN  # noqa: E402

STRIP = "Fold 2 paper strips the same length."


def _w(*dens, marks=None):
    t = {"k": "fractionlines", "dens": list(dens)}
    if marks: t["marks"] = marks
    return t


def _eq(top, tn, bot, bn, why):
    """support card: shade tn of top parts on one strip; find bn of bot parts on the other."""
    return S([STRIP, f"Fold one into {top} parts. Color {tn}.", f"Fold the other into {bot} parts. Color the same length: {bn} parts."],
             ["Draw the 2 bars the same length, one above the other.", "Draw a line down where the shading ends."],
             why, [FBAR(top, tn), FBAR(bot, bn)])


close_gaps(L, {
    "prereq": [
        S(["Fold a paper strip into 4 equal parts. Color 1."], ["Draw a bar of 4. Shade 1."], "“1 of 4 equal parts: 1 quarter.”", [FBAR(4, 1)]),
        S(["Fold a strip in half, half again, half again: 8 parts.", "Count the parts: 8."], ["Draw a bar. Split it into 8."], "“8 eighths make 1 whole.”", [FBAR(8, 0)]),
        S(["Fold a strip into 4 equal parts. Lay it on each bar.", "Which bar matches?"], ["Look at each part. Are they all the same size?"], "“Equal parts are all the same size.”", [FBAR(4, 0)]),
    ],
    "ido": [
        _eq(2, 1, 4, 2, "“The shading ends in the same place, so 1 half is 2 quarters.”"),
        _eq(2, 1, 8, 4, "“Each half is 4 eighths.”"),
        S([STRIP + " Fold one into 3 parts.", "Fold each third into 3 again: 9 parts.", "1 third covers 3 small parts."], ["Draw a bar of 3. Split each part into 3."], "“Each third is 3 ninths.”", [FBAR(3, 1), FBAR(9, 3)]),
    ],
    "wedo": [
        _eq(2, 1, 4, 2, "“Same amount: 1 half is 2 quarters.”"),
        S([STRIP + " Fold one into 3. Color 2.", "Fold each third in 2: 6 parts. 2 thirds cover 4."], ["Draw a bar of 3. Split each part in 2."], "“Each third is 2 sixths.”", [FBAR(3, 2), FBAR(6, 4)]),
        S(["Fold strips into halves and fifths. Lay them one above the other.", "3 fifths goes past the half."], ["Draw a line down from the half. Where do 3 fifths end?"], "“Equivalent means the same amount.”", [_w(2, 5), FBAR(5, 3)]),
        S([STRIP + " Color 2 fifths on one, 2 quarters on the other.", "Lay them one above the other: not the same."], ["Draw both bars. Draw a line where each shading ends."], "“Same top number is not the same amount.”", [FBAR(5, 2), FBAR(4, 2)]),
    ],
    "youdo": [
        _eq(2, 1, 4, 2, "“1 half is 2 quarters.”"),
        _eq(3, 1, 6, 2, "“1 third is 2 sixths.”"),
        _eq(2, 1, 6, 3, "“1 half is 3 sixths.”"),
        _eq(3, 2, 9, 6, "“Each third is 3 ninths, so 2 thirds is 6 ninths.”"),
        S(["Fold strips into quarters and tenths. Lay them one above the other.", "2 tenths stops before 1 quarter."], ["Draw a line down from the end of 1 quarter."], "“Not the same amount: not equivalent.”", [_w(4, 10), FBAR(10, 2)]),
        _eq(5, 2, 10, 4, "“Each fifth is 2 tenths.”"),
        S(["Fold strips into 4, 8, 6 and 12 parts.", "Lay each under 3 quarters. Does a fold land on the end?"], ["Draw a line down from 3 quarters. Does it hit a line on each bar?"], "“The line must land on a part line.”", [FBAR(4, 3), FBAR(8, 6), FBAR(12, 9), FBAR(6, 0)]),
        S([STRIP + " Fold into 2, 4, 6 and 8 parts.", "Color half of each one."], ["Draw the 4 bars. Draw a line down the middle."], "“Half of the parts is 1 half.”", [_w(2, 4, 6, 8), FBAR(8, 4)]),
    ],
    "exit": [
        _eq(4, 1, 8, 2, "“Each quarter is 2 eighths.”"),
        _eq(3, 1, 6, 2, "“Same amount: equivalent.”"),
    ],
}, [
    dict(intro="In this box we find 4 × 5.", steps=["4 groups of 5.", "Count in 5s: 5, 10, 15, 20."], point="4 × 5 is 4 groups of 5.",
         ell="Frame: “4 groups of 5 is ___.”", tier2="Count in 5s on fingers.", watch="Writing 9 (adds). Response: “4 groups. Count in 5s.”", tools=[ARR(4, 5)],
         support=S(["Make 4 towers of 5 cubes. Count in 5s."], ["Draw 4 rows of 5 dots."], "“4 fives is 20.”", [ARR(4, 5)])),
    dict(intro="In this box we count the money.", steps=["25 + 25 = 50.", "50 + 10 = 60.", "Write 60."], point="Count the biggest coins first.",
         ell="Frame: “There are ___ dirhams.”", tier2="Use play coins.", watch="Writing 3. Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [25, 25, 10]}],
         support=S(["Use play coins: 25, 25, 10. Count on: 25, 50, 60."], ["Draw the coins. Write the total under each."], "“2 twenty-fives make 50.”", [{"k": "coins", "coins": [25, 25, 10]}])),
    dict(intro="In this box we find 63 − 27.", steps=["Ones: 3 − 7 cannot. Exchange 1 ten.", "13 − 7 = 6.", "Tens: 5 − 2 = 3. 36."], point="Exchange 1 ten for 10 ones.",
         ell="Frame: “63 − 27 = ___.”", tier2="Build 63 with base 10.", watch="Writing 44. Response: “Top number first. Exchange.”", tools=[COL("-", 63, 27)],
         support=S(["Build 63. Swap 1 rod for 10 cubes.", "Take 7 cubes and 2 rods: 36."], ["Draw sticks and dots. Break 1 stick."], "“1 ten is 10 ones.”", [BUN(63), COL("-", 63, 27)])),
    dict(intro="In this box we measure a crayon.", steps=["The crayon starts at 0.", "It ends at 7.", "Write 7 cm."], point="Start at 0. The end mark is the length.",
         ell="Frame: “The crayon is ___ cm long.”", tier2="Count the spaces from 0.", watch="Writing 8 (counts marks). Response: “Count the spaces, not the marks.”",
         tools=[{"k": "ruler", "unit": "cm", "start": 0, "end": 7, "length": 10, "object": "crayon"}],
         support=S(["Lay a crayon on a ruler at 0. Read the end."], ["Draw the crayon on a line from 0. Count the spaces."], "“Start at 0.”", [{"k": "ruler", "unit": "cm", "start": 0, "end": 7, "length": 10, "object": "crayon"}])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 2 CCSS: Equivalent fractions are Grade 3 (3.NF.A.3b)."


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 5 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'array', 'rows': 4, 'cols': 5, 'showTotal': True}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['50 dirhams', '60 dirhams', '70 dirhams'], answer='60 dirhams', correct_when='Points to or taps 60 dirhams: 60 dirhams', tool={'k': 'coins', 'coins': [25, 25, 10]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 63 − 27 with your number cards.', choices=[35, 36, 37], answer=36, correct_when='Shows 36 (the number cards): 36'),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 cm (fingers or the 7 card): 7 cm', tool={'k': 'ruler', 'unit': 'cm', 'start': 0, 'end': 7, 'length': 10, 'object': 'crayon'}),
    ],
    "prereq": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='1 quarter', correct_when='Points to or taps 1 quarter: 1 quarter', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1, 'bars': 1, 'labelParts': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many eighths on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'fractionbar', 'den': 8, 'shaded': 0, 'bars': 1, 'labelParts': True}),
        dict(mode='point', prompt='Point to the one: which bar has 4 equal parts?', at='bottom', correct_when='Points to bottom', tool={'k': 'fractionbar', 'den': 4, 'shaded': 0}),
    ],
    "ido": [
        dict(mode='tap', card='picture', prompt='Point to the equal fraction.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='2 quarters', correct_when='Points to or taps 2 quarters: 1 half = 2 quarters', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1, 'bars': 1, 'labelParts': True}),
        dict(mode='tap', card='picture', prompt='Point to the equal fraction.', choices=['3 eighths', '4 eighths', '5 eighths'], answer='4 eighths', correct_when='Points to or taps 4 eighths: 1 half = 4 eighths', tool={'k': 'fractionbar', 'den': 8, 'shaded': 0, 'bars': 1, 'labelParts': True}),
        dict(mode='tap', card='picture', prompt='Point to the equal fraction.', choices=['2 ninths', '3 ninths', '4 ninths'], answer='3 ninths', correct_when='Points to or taps 3 ninths: 1 third = 3 ninths', tool={'k': 'fractionbar', 'den': 9, 'shaded': 0, 'bars': 1, 'labelParts': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it the same amount as 1 half?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. 1 half = 2 quarters', tool={'k': 'fractionbar', 'den': 4, 'shaded': 0, 'bars': 1, 'labelParts': True}),
        dict(mode='tap', card='picture', prompt='Point to the equal fraction.', choices=['3 sixths', '4 sixths', '5 sixths'], answer='4 sixths', correct_when='Points to or taps 4 sixths: 2 thirds = 4 sixths', tool={'k': 'fractionbar', 'den': 6, 'shaded': 0, 'bars': 1, 'labelParts': True}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is 1 half equivalent to 3 fifths?', choices=['yes', 'no'], answer='no', correct_when='Shows no: is not (3 fifths is more than 1 half)', tool={'k': 'fractionlines', 'dens': [2, 5]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: do you agree?', choices=['yes', 'no'], answer='no', correct_when='Shows no: I do not agree. The shaded amounts are different.', tool={'k': 'fractionbar', 'den': 5, 'shaded': 2, 'bars': 1, 'labelParts': True}),
    ],
    "youdo": [
        dict(mode='build', prompt='Use the fraction bars to show the bottom bar to show the same amount.', correct_when='Builds it: 2 quarters', tool={'k': 'fractionbar', 'den': 4, 'shaded': 0, 'bars': 1, 'labelParts': True}),
        dict(mode='build', prompt='Use the fraction bars to show the bottom bar to show the same amount.', correct_when='Builds it: 2 sixths', tool={'k': 'fractionbar', 'den': 6, 'shaded': 0, 'bars': 1, 'labelParts': True}),
        dict(mode='build', prompt='Use the fraction bars to show the bottom bar to show the same amount.', correct_when='Builds it: 3 sixths', tool={'k': 'fractionbar', 'den': 6, 'shaded': 0, 'bars': 1, 'labelParts': True}),
        dict(mode='say', prompt='Tell me your answer.', frame='My answer is ___.', correct_when='Says it (or points while the adult says it): 6 ninths', tool={'k': 'fractionbar', 'den': 9, 'shaded': 0, 'bars': 1, 'labelParts': True}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is 1 quarter equivalent to 2 tenths?', choices=['yes', 'no'], answer='no', correct_when='Shows no: is not (2 tenths is less than 1 quarter)', tool={'k': 'fractionlines', 'dens': [4, 10]}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['3 tenths', '4 tenths', '5 tenths'], answer='4 tenths', correct_when='Points to or taps 4 tenths: 4 tenths', tool={'k': 'fractionbar', 'den': 10, 'shaded': 0, 'bars': 1, 'labelParts': True}),
        dict(mode='point', prompt='Point to the one: which bars can show a fraction equivalent to 3 quarters?', correct_when='Points to A (6 eighths) and C (9 twelfths). B does not work: 6 parts cannot make 3 quarters.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='say', prompt='Tell me the fractions.', frame='___, ___, ___.', correct_when='Says them (or points to them on the line): 2 quarters, 3 sixths, 4 eighths', tool={'k': 'fractionlines', 'dens': [2, 4, 6, 8]}),
    ],
    "exit": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 eighth', '2 eighths', '3 eighths'], answer='2 eighths', correct_when='Points to or taps 2 eighths: 2 eighths', tool={'k': 'fractionbar', 'den': 8, 'shaded': 0, 'bars': 1, 'labelParts': True}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is 1 third equivalent to 2 sixths?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. The same amount is shaded.'),
    ],
})
