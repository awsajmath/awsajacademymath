"""G3 · Compare and order non-unit fractions.
Sources: WRM Y3 Spring Block 3 (Fractions A) Step 5 teaching slides, worksheet, TA pre-teach, answers, true or false
and its Guide D teaching guide (Curriculum Hub; the files sit under the site's Grade 2 resources). Pictures are
redrawn (defs/_yb24.py, as the G2 lesson of the same step): two bars of the same length stacked and split into equal
parts, < > = circles, and fraction cards with write-in order rows. CCSS 3.NF.A.3.D: compare two fractions with the
same numerator or the same denominator by reasoning about their size, only when they refer to the same whole (bars of
the same length), record with <, > or =, and justify with a fraction model. Fractions are always stacked.
New design (27 Nov): 4-box spaced warm-up, student intro, teacher notes with a visual / concrete support card and
pre-loaded tools on every problem."""
from lessons import _gd, coins_svg, lines
from defs._yb24 import (vstack, cmpc, bars, pair, ordr, xeq, cards2, choices, fr, finish, calc, Wm, wq, FBT, FLT, CMPT)

TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
FR = lambda fs=32: xeq([(None, None)], fs=fs, write=True)


def S(concrete, visual, say, tools, ideas):
    return dict(concrete=concrete, visual=visual, say=say, tools=tools, ideas=ideas)


def SAME_D(a, b, d, ideas="Line the strips up at the left edge before comparing."):
    return S([f"Fold 2 paper strips of the same length into {d} equal parts.", f"Shade {a} parts on one, {b} parts on the other.", "Lay them together: which is longer?"],
             [f"Draw 2 bars of the same length, each in {d} parts.", f"Shade {a} and {b}.", "The longer shading is the greater fraction."],
             "“Same size parts, so more parts is more.”", [FBT(d, a), FBT(d, b), CMPT(f"{a}/{d}", f"{b}/{d}")], ideas)


def SAME_N(n, d1, d2, ideas="Ask: which strip has fewer parts in the whole? Its parts are bigger."):
    return S([f"Fold one strip into {d1} parts, one into {d2} parts.", f"Shade {n} parts on each.", "Lay them together: which is longer?"],
             [f"Draw 2 bars of the same length: {d1} parts and {d2} parts.", f"Shade {n} of each.", "Fewer parts in the whole make bigger parts."],
             "“Same number of parts. Which parts are bigger?”", [FLT(d1, d2), CMPT(f"{n}/{d1}", f"{n}/{d2}")], ideas)


L = dict(
    id="G3_Compare_and_order_non_unit_fractions", warm_h=30, check_h=48,
    tools=["fractionbar", "fractionlines", "compare", "numberline"],
    grade="Grade 3",
    title="Compare and order non-unit fractions",
    ican="I can compare and order fractions with the same denominator or the same numerator.",
    ccss="3.NF.A.1, 3.NF.A.3.D",
    wrm="WRM Year 3 · Spring Block 3 · Step 5",
    student_intro="In this lesson we will compare and order fractions. We use bars of the same length and look at the numerators or the denominators.",
    prereq=[
        dict(q=f'Write the fraction that is shaded.<div class="vis">{bars([(2, 7)], unit=300, label=False)}</div>' + FR(), a="2/7",
             slide="2 of 7 equal parts are shaded. What fraction is shaded?"),
        dict(q=f'Write the fraction that is NOT shaded.<div class="vis">{bars([(2, 7)], unit=300, label=False)}</div>' + FR(), a="5/7",
             slide="What fraction is not shaded?"),
        dict(q='Circle the numerator.' + xeq([(3, 8)], fs=40) + choices(["3", "8"]), a="3 (the top number)", slide="In 3/8, which number is the numerator?"),
    ],
    intro=dict(
        vocab=[("numerator", "how many equal parts we have"), ("denominator", "how many equal parts in 1 whole"), ("compare", "find which is greater or smaller")],
        svg=bars([(5, 7), (2, 7)], unit=340),
        rule="Use the same whole. Same denominator: the greater the numerator, the greater the fraction. Same numerator: the greater the denominator, the smaller the fraction.",
        stem="___ is greater than ___ because ___.",
    ),
    ido=[
        dict(prompt="Compare 5/7 and 2/7. Write &lt; or &gt;.", svg=pair((5, 7), (2, 7)), work="", a="5/7 > 2/7"),
        dict(prompt="Compare 5/8 and 5/7. Write &lt; or &gt;.", svg=pair((5, 8), (5, 7)), work="", a="5/8 < 5/7"),
        dict(prompt="Order from smallest to greatest.", svg=ordr([(3, 9), (8, 9), (1, 9), (5, 9)]), work="", a="1/9, 3/9, 5/9, 8/9"),
    ],
    wedo=[
        dict(prompt="Use the bars. Write &lt; or &gt;.", svg=pair((3, 10), (7, 10)), work="", a="3/10 < 7/10"),
        dict(prompt="Shade the bars. Write &lt; or &gt;.", svg=pair((4, 5), (4, 6), write=True), work="", a="4/5 > 4/6"),
        dict(prompt="Dexter says 5/8 is greater than 5/6 because 8 is greater than 6. Circle True or False.", svg=bars([(5, 8), (5, 6)], unit=280, h=40), work=TF,
             a="False. Eighths are smaller parts, so 5/8 < 5/6."),
        dict(prompt="Order from smallest to greatest.", svg=ordr([(2, 9), (2, 3), (2, 7), (2, 5)]), work="", a="2/9, 2/7, 2/5, 2/3"),
    ],
    youdo=[
        dict(stars=1, prompt="Use the bars. Write &lt; or &gt;.", svg=pair((5, 8), (3, 8)), work="", a="5/8 > 3/8"),
        dict(stars=1, prompt="Use the bars. Write &lt; or &gt;.", svg=pair((2, 6), (5, 6)), work="", a="2/6 < 5/6"),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", svg=vstack(cmpc((3, 6), (4, 6), fs=46), cmpc((5, 8), (5, 8), fs=46), gap=16), work="", a="3/6 < 4/6 and 5/8 = 5/8"),
        dict(stars=2, prompt="Shade the bars. Write &lt; or &gt;.", svg=pair((3, 4), (3, 5), write=True), work="", a="3/4 > 3/5"),
        dict(stars=2, prompt="Same numerator. Write &lt; or &gt;.", svg=vstack(cmpc((4, 6), (4, 10), fs=46), cmpc((4, 12), (4, 9), fs=46), gap=16), work="", a="4/6 > 4/10 and 4/12 < 4/9"),
        dict(stars=2, prompt="Order from smallest to greatest.", svg=ordr([(7, 9), (2, 9), (4, 9), (1, 9)]), work="", a="1/9, 2/9, 4/9, 7/9"),
        dict(stars=3, prompt="Order from smallest to greatest.", svg=ordr([(3, 8), (3, 4), (3, 10), (3, 5)]), work="", a="3/10, 3/8, 3/5, 3/4"),
        dict(stars=3, prompt="Circle a digit card that could be the missing numerator.", svg=xeq([(2, 9), "&lt;", (None, 9), "&lt;", (6, 9)], fs=44),
             work=choices(["1", "4", "5", "8", "9"]), a="4 or 5 (the numerator must be more than 2 and less than 6)"),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", svg=vstack(cmpc((5, 6), (2, 6), fs=44), cmpc((3, 7), (3, 7), fs=44), gap=14), work="", a="5/6 > 2/6 and 3/7 = 3/7"),
        dict(wide=True, prompt="Which is greater, 4/5 or 4/7? Circle it. Explain why.", svg="", work=choices(["4/5", "4/7"]) + fr("because") + lines(1),
             a="4/5: fifths are bigger parts than sevenths"),
    ],
)

L["warm4"] = [
    calc("2 × 9 =", "18", "Multiply", "fluency"),
    calc("83 − 47 =", "36", "Subtraction", "last term"),
    Wm("What is the <b>4</b> worth in 247?" + choices(["4", "40", "400"]), "40", "What is the 4 worth in 247? 4, 40 or 400?", "Place value", "last month"),
    Wm(wq("Count the money.", coins_svg([25, 25, 10, 5], grade="Grade 3"), "{B} dirhams"), "65 dirhams",
       "Count the money: 25 dh, 25 dh, 10 dh, 5 dh. ___ dirhams", "Money", "last week"),
]

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 3 · Step 5 · Compare and order non-unit fractions"
L["guide_url"] = "https://drive.google.com/file/d/1WgqmSLH1l5V36be4TCmgGJce3KDFsDV4/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Compare non-unit fractions of the same whole with bars of the same length: “When the denominators are the same, the greater the numerator, the greater the fraction.”</p>
<div class="dnm"><b>Do not miss:</b> same denominator: compare the numerators. Same numerator: the greater denominator is the SMALLER fraction. Only compare parts of the same whole (bars of the same length).</div>
<h4>Key model</h4><p>Two bars of the same length, stacked, split into equal parts; shade and line up.</p>
<h4>Avoid</h4><p>Bars of different sizes. Equivalent fractions. Fractions with different numerators AND denominators.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply facts, subtraction, place value, money in dirhams.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a shaded fraction: 2/7.</li><li>Name the part not shaded: 5/7.</li><li>Find the numerator.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot name 2/7 from a bar, stay here. Run the instructional assistant pre-teach: count all the equal parts, then the shaded parts.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>numerator</b> = how many equal parts we have</li><li><b>denominator</b> = how many equal parts in 1 whole</li><li><b>compare</b> = find which is greater or smaller</li></ul>
<h4>Teacher words</h4><ul><li>“Are the bars the same size?”</li><li>“Same denominator: which has more parts?”</li><li>“Same numerator: which parts are bigger?”</li></ul>
<h4>Routine</h4><p>Check the bars, shade, line up, write the sign, say the rule.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Same denominator: 5/7 &gt; 2/7.</li><li>Same numerator: 5/8 &lt; 5/7.</li><li>Order a set with the same denominator.</li></ol>
<h4>Watch for</h4><ul><li><b>Bigger denominator = bigger fraction:</b> fold two equal strips: “More parts, each part smaller.”</li><li><b>&lt; and &gt; mixed up:</b> “The open side faces the greater fraction.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A shades or counts; partner B writes the sign; both say the rule.</p>
<h4>Watch for</h4><ul><li><b>Agreeing with Dexter:</b> “Which parts are bigger?”</li><li><b>Shading parts of different sizes:</b> “Use the lines on the bar.”</li></ul>
<h4>If stuck</h4><p>Fold paper strips of the same length.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: same denominator, compare and order. Leave the ★★★ same-numerator order and the digit cards until same denominator is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5/6 &gt; 2/6 and 3/7 = 3/7. Shows: same denominator, compare numerators; knows =.</li><li>4/5 is greater than 4/7. Shows: same numerator, greater denominator is smaller.</li></ul>
<h4>Show call</h4><p>“True or false: 3/8 &gt; 3/5?” (False.) Fold two strips to check. Then: a short bar shows 3/4, a long bar shows 2/4. “Can we compare these?” (No: not the same whole.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“When the denominators are the same, the greater the numerator, the greater the fraction.” “When the numerators are the same, the greater the denominator, the smaller the fraction.”</p><h4>Support</h4><p>Fraction strips of the same length.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier, 3 and 4 harder.",
    ell="Read each box aloud once. Point to the key word.", tier2="Counters for 2 × 9, base 10 for 83 and 247, play dirham coins.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = _gd(intro="In this lesson we will compare and order fractions of the same whole.",
    point="Same-size parts: more parts is more. Same number of parts: bigger parts is more, and fewer equal parts in the whole makes bigger parts. The wholes must be the same size.",
    ell="Point to the top number: “numerator”. Bottom: “denominator”. Students point and say.",
    student="“5/7 is greater than 2/7 because 5 parts is more than 2 parts.” Choral, partner, alone.",
    tier2="Two paper strips of the same length: shade 5 sevenths and 2 sevenths and lay them together.",
    watch="Students who say 5/8 &gt; 5/7 because 8 &gt; 7. Response: “More parts, so each part is smaller.”")

notes = {
    "prereq": [
        dict(intro="In this problem we name the shaded fraction.", steps=["Count all the equal parts: 7.", "Count the shaded parts: 2.", "Write 2 over 7."], tools=[FBT(7, 2)],
             point="Denominator: all the equal parts. Numerator: the shaded parts.", ell="Frame: “2 out of 7 equal parts are shaded.”", tier2="Touch and count each part.",
             watch="Writing 2/5 (shaded over white). Response: “The bottom is ALL the parts: 7.”",
             stuck="Gate: if naming a fraction is not secure, shade and name bars before the lesson.",
             support=S(["Fold a strip into 7 equal parts.", "Color 2 parts.", "Count all parts: 7. Count colored: 2."], ["Draw a bar in 7 parts.", "Shade 2.", "Write 2 over 7."],
                       "“2 of 7 equal parts are shaded.”", [FBT(7, 2)], "Use 2 seventh pieces from a fraction set.")),
        dict(intro="In this problem we name the part not shaded.", steps=["All the parts: 7.", "White parts: 5.", "Write 5 over 7."], tools=[FBT(7, 5)],
             point="The white parts are a fraction of the same whole: 5/7. 2/7 and 5/7 make 7/7, 1 whole.", ell="Frame: “5 out of 7 parts are not shaded.”", tier2="Cover the shaded parts with a hand.",
             watch="Writing 2/7 again. Response: “Count the white parts only.”",
             support=S(["Use the strip from the last problem.", "Count the parts not colored: 5."], ["Put a dot in each white part.", "Count the dots: 5. Write 5 over 7."],
                       "“5 of 7 parts are not shaded.”", [FBT(7, 5)], "Ask: 2 sevenths and 5 sevenths make how many sevenths? (7)")),
        dict(intro="In this problem we find the numerator.", steps=["The numerator is the top number.", "It tells how many parts we have.", "Circle 3."], tools=[FBT(8, 3)],
             point="The numerator counts the parts we have; the denominator names the size of the parts.", ell="Point and say: “numerator, top; denominator, bottom.”", tier2="Color the top number one color.",
             watch="Circling 8. Response: “Which number tells how many parts we have?”",
             support=S(["Fold a strip into 8 parts. Shade 3.", "Put a 3 card on top, an 8 card below."], ["Draw the bar: 3 of 8 shaded.", "Point: 3 shaded parts is the numerator."],
                       "“The numerator tells how many parts we have.”", [FBT(8, 3)], "Gesture: point up for numerator, down for denominator.")),
    ],
    "ido": [
        dict(intro="In this problem we compare 5 sevenths and 2 sevenths.", steps=["Check: the bars are the same length.", "Both are sevenths: same-size parts.", "5 parts is more than 2 parts.", "Write &gt;."],
             tools=[FBT(7, 5), FBT(7, 2), CMPT("5/7", "2/7")], point="The parts are the same size, so the fraction with more parts is greater.",
             say="“Same denominator. Which has more parts?”", student="“5/7 is greater than 2/7.”",
             ell="Frame: “5/7 is greater than 2/7 because 5 parts is more than 2 parts.”", tier2="Two strips folded in 7.",
             watch="Writing &lt;. Response: “Which bar has more shaded?”", support=SAME_D(5, 2, 7)),
        dict(intro="In this problem we compare 5 eighths and 5 sevenths.", steps=["Same numerator: 5 parts each.", "Eighths are smaller parts than sevenths.", "The 5/7 bar is longer.", "Write &lt;."],
             tools=[FLT(7, 8), CMPT("5/8", "5/7")], point="Same number of parts, so the bigger parts win: sevenths are bigger than eighths because the whole is split into fewer parts.",
             say="“Same numerator. Which parts are bigger?”", student="“5/8 is less than 5/7.”",
             ell="Gesture: a big piece and a small piece with your hands.", tier2="Strips of 8 and 7; shade 5 of each.",
             watch="Writing &gt; because 8 &gt; 7. Response: “Look at the shaded bars. Which is longer?”", support=SAME_N(5, 8, 7)),
        dict(intro="In this problem we order 4 fractions in ninths.", steps=["All ninths: same-size parts.", "Order the numerators: 1, 3, 5, 8.", "Write them with &lt;."],
             tools=[{"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "all", "marks": [0.1111, 0.3333, 0.5556, 0.8889]}],
             point="Same denominator: the order of the numerators is the order of the fractions.", say="“All ninths. So I just order the numerators.”", student="“1/9 is the smallest.”",
             ell="Frame: “The smallest is ___.”", tier2="Cut the cards and lay them in order.",
             watch="Writing 8/9 first. Response: “Smallest first. Which has the fewest parts?”",
             support=S(["Fold 4 strips into 9 parts each.", "Shade 3, 8, 1 and 5 parts.", "Line them up from shortest to longest."],
                       ["Draw a 0 to 1 number line in ninths.", "Mark 1/9, 3/9, 5/9, 8/9.", "Read them left to right."], "“All ninths: order the numerators.”",
                       [{"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "all", "marks": [0.1111, 0.3333, 0.5556, 0.8889]}], "Students stand in order holding the cards.")),
    ],
    "wedo": [
        dict(intro="In this problem we compare 3 tenths and 7 tenths.", steps=["Both are tenths.", "3 parts is less than 7 parts.", "Write &lt;."], tools=[FBT(10, 3), FBT(10, 7), CMPT("3/10", "7/10")],
             point="Same denominator: compare the numerators.", student="“3/10 is less than 7/10.”",
             ell="Partners say the stem together, then alone.", tier2="Count the shaded parts with a finger.",
             watch="Writing &gt;. Response: “Which bar has more shaded?”", support=SAME_D(3, 7, 10)),
        dict(intro="In this problem we shade 4 fifths and 4 sixths.", steps=["Shade 4 parts of each bar.", "Fifths are bigger parts.", "4/5 is longer: write &gt;."], tools=[FLT(5, 6), CMPT("4/5", "4/6")],
             point="Same numerator: bigger parts make the greater fraction.", student="“4/5 is greater than 4/6.”",
             ell="Frame: “Fifths are bigger than sixths.”", tier2="Fold strips into 5 and 6.",
             watch="Shading 5 and 6 parts. Response: “The numerator says how many to shade.”", support=SAME_N(4, 5, 6)),
        dict(intro="In this problem we check Dexter's idea.", steps=["Look at the two bars.", "5/6 is longer.", "Dexter is wrong: circle False."], tools=[FLT(6, 8), CMPT("5/8", "5/6")],
             point="Dexter compared 8 and 6 like whole numbers; the denominator names the size of the parts.",
             student="“False. 5/8 is smaller because eighths are smaller parts.”",
             ell="Pre-teach “true” and “false” with a thumbs up and down. Frame: “Dexter is wrong because ___.”", tier2="Fold two strips: 8 and 6.",
             watch="Agreeing with Dexter. Response: “Which parts are bigger?”", support=SAME_N(5, 8, 6, "Share a cake in 8 or in 6: which piece is bigger?")),
        dict(intro="In this problem we order fractions with the same numerator.", steps=["All have 2 parts.", "Smallest parts: ninths.", "Then sevenths, fifths, thirds.", "Write them with &lt;."],
             tools=[FLT(3, 5, 7, 9)], point="Same numerator: the greatest denominator is the smallest fraction.", student="“2/9 is the smallest.”",
             ell="Frame: “Ninths are the smallest parts.”", tier2="Draw 4 quick bars of the same length.",
             watch="Writing 2/3 first. Response: “Thirds are big parts.”",
             support=S(["Fold 4 strips: in 3, 9, 5 and 7 parts.", "Shade 2 parts on each.", "Line them up: shortest first."], ["Draw 4 bars of the same length.", "Shade 2 parts of each.", "Order by the length shaded."],
                       "“Same numerator: the smallest parts make the smallest fraction.”", [FLT(3, 5, 7, 9)], "Order the denominators first: 9, 7, 5, 3.")),
    ],
    "youdo": [
        dict(intro="In this problem we compare 5 eighths and 3 eighths.", tools=[FBT(8, 5), FBT(8, 3), CMPT("5/8", "3/8")], point="Same denominator: more parts is greater.",
             steps="1. Both are eighths. 2. 5 parts is more than 3 parts. 3. Write &gt;.", tell="“Same denominator: look at the numerators.”",
             ell="Frame: “5/8 is greater than 3/8.”", tier2="Count the shaded parts.", watch="Writing &lt;. Response: “Which bar has more shaded?”", support=SAME_D(5, 3, 8)),
        dict(intro="In this problem we compare 2 sixths and 5 sixths.", tools=[FBT(6, 2), FBT(6, 5), CMPT("2/6", "5/6")], point="Same denominator: fewer parts is smaller.",
             steps="1. Both are sixths. 2. 2 parts is less than 5 parts. 3. Write &lt;.", tell="“The open side faces the greater fraction.”",
             ell="Frame: “2/6 is less than 5/6.”", tier2="Count the shaded parts.", watch="Writing &gt;. Response: “Which is greater?”", support=SAME_D(2, 5, 6)),
        dict(intro="In this problem we write &lt;, &gt; or =.", tools=[CMPT("3/6", "4/6"), CMPT("5/8", "5/8")], point="Same denominator: compare numerators. The same fraction on both sides is equal: =.",
             steps="1. 3/6 and 4/6: 3 parts is less: &lt;. 2. 5/8 and 5/8 are the same: write =.",
             tell="“Look carefully: sometimes they are equal.”", ell="Frame: “5/8 is equal to 5/8.”", tier2="Draw quick bars.",
             watch="Writing &lt; or &gt; for 5/8 and 5/8. Response: “Are they the same?”",
             support=S(["Fold 2 strips in 6: shade 3 and 4. Compare.", "Fold 2 strips in 8: shade 5 on each. They match: =."], ["Draw 2 bars for each pair.", "Same length shaded: write =."],
                       "“The same fraction is equal.”", [CMPT("3/6", "4/6"), CMPT("5/8", "5/8"), FBT(8, 5)], "Hold the two 5/8 strips on top of each other: they match.")),
        dict(intro="In this problem we shade 3 quarters and 3 fifths.", tools=[FLT(4, 5), CMPT("3/4", "3/5")], point="Same numerator: quarters are bigger parts than fifths.",
             steps="1. Shade 3 quarters. 2. Shade 3 fifths. 3. Which bar is longer? 4. Write &gt;.", tell="“Shade the number of parts in the numerator.”",
             ell="Frame: “3/4 is greater than 3/5.”", tier2="Fold strips into 4 and 5.", watch="Shading 4 and 5 parts. Response: “Shade 3 parts.”", support=SAME_N(3, 4, 5)),
        dict(intro="In this problem we compare fractions with the same numerator.", tools=[FLT(6, 10), FLT(9, 12)], point="Same numerator: the greater the denominator, the smaller the fraction.",
             steps="1. 4/6 and 4/10: tenths are smaller: &gt;. 2. 4/12 and 4/9: twelfths are smaller: &lt;.", tell="“Same numerator: which parts are bigger?”",
             ell="Frame: “Tenths are smaller than sixths.”", tier2="Draw quick bars of the same length.", watch="4/6 &lt; 4/10. Response: “More parts, smaller parts.”",
             support=S(["Fold strips into 6 and 10. Shade 4 of each.", "Fold strips into 12 and 9. Shade 4 of each."], ["Draw same-length bars for each pair.", "Shade. The longer shading wins."],
                       "“Same numerator: bigger parts make the greater fraction.”", [FLT(6, 10), FLT(9, 12)], "Circle the smaller denominator first: its parts are bigger.")),
        dict(intro="In this problem we order 4 fractions in ninths.", tools=[{"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "all", "marks": [0.1111, 0.2222, 0.4444, 0.7778]}],
             point="All ninths: order the numerators 1, 2, 4, 7.",
             steps="1. All are ninths. 2. Order the numerators: 1, 2, 4, 7. 3. Write the fractions in that order.",
             tell="“Smallest first.”", ell="Frame: “The smallest is ___.”", tier2="Cut the cards and lay them in order.",
             watch="Writing 7/9 first. Response: “Smallest first. Which has the fewest parts?”",
             support=S(["Fold 4 strips into 9 parts.", "Shade 7, 2, 4 and 1 parts.", "Line them up, shortest first."], ["Draw a 0 to 1 number line in ninths.", "Mark the 4 fractions.", "Read left to right."],
                       "“Same denominator: order the numerators.”", [{"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "all", "marks": [0.1111, 0.2222, 0.4444, 0.7778]}],
                       "Check: the greatest is nearest to 1.")),
        dict(intro="In this problem we order fractions with the same numerator.", tools=[FLT(4, 5, 8, 10)], point="Same numerator: the greatest denominator is the smallest fraction.",
             steps="1. All have 3 parts. 2. Smallest parts: tenths. 3. Then eighths, fifths, quarters. 4. Write them with &lt;.",
             tell="“Smallest first: look for the smallest parts.”", ell="Frame: “3/10 is the smallest because tenths are the smallest parts.”", tier2="Draw 4 quick bars.",
             watch="Writing 3/4 first. Response: “Quarters are big parts.”", reveals="Orders with the same-numerator rule. Skip if overloaded.",
             support=S(["Fold 4 strips: in 8, 4, 10 and 5 parts.", "Shade 3 parts on each.", "Line them up: shortest first."], ["Draw 4 bars of the same length.", "Shade 3 parts of each.", "Order by the length shaded."],
                       "“Same numerator: the smallest parts make the smallest fraction.”", [FLT(4, 5, 8, 10)], "Order the denominators from greatest to smallest first: 10, 8, 5, 4.")),
        dict(intro="In this problem we find a missing numerator.", tools=[FBT(9, 2), FBT(9, 6)], point="All ninths: the missing numerator is more than 2 and less than 6. From the cards: 4 or 5.",
             steps="1. All are ninths: compare numerators. 2. More than 2 and less than 6. 3. Check each card. 4. Circle 4 or 5.",
             tell="“Try each card. Is it between 2 and 6?”", ell="Frame: “It could be ___ because ___ is between 2 and 6.”", tier2="A strip of 9: shade 2, then 6. Which fit between?",
             watch="Circling 8 or 9. Response: “Is 8/9 less than 6/9?”", reveals="Reasons with numerators, not guessing. Skip if overloaded.",
             support=S(["Fold a strip into 9. Shade 2 parts, then up to 6 parts.", "Fractions between are 3, 4 or 5 ninths."], ["Draw a 0 to 1 number line in ninths.", "Mark 2/9 and 6/9.", "Circle the ninths between them."],
                       "“Between 2 ninths and 6 ninths.”", [FBT(9, 2), FBT(9, 6), {"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "all", "marks": [0.2222, 0.6667]}],
                       "Ask: is there another answer not on the cards? (3)")),
    ],
    "exit": [
        dict(intro="In this problem we write &lt;, &gt; or =.", steps=["5/6 and 2/6: &gt;.", "3/7 and 3/7: =."], tools=[CMPT("5/6", "2/6"), CMPT("3/7", "3/7")],
             point="Same denominator, and the same fraction.", ell="Read the task aloud once.", tier2="No adult prompting.",
             watch="Not using =. Note it for the warm-up tomorrow.", reveals="Compares numerators; knows equal.",
             support=S(["Fold 2 strips in 6: shade 5 and 2.", "Fold 2 strips in 7: shade 3 and 3."], ["Draw same-length bars.", "Compare the shading."], "“Same denominator: compare the numerators.”",
                       [CMPT("5/6", "2/6"), CMPT("3/7", "3/7")], "Reteach tomorrow with strips if needed.")),
        dict(intro="In this problem we find which is greater and say why.", steps=["Same numerator: 4 parts.", "Fifths are bigger than sevenths.", "Circle 4/5. Write why."], tools=[FLT(5, 7), CMPT("4/5", "4/7")],
             point="Same numerator: greater denominator is smaller.", ell="Read the task aloud once. Frame on the board: “Fifths are ___ parts.”", tier2="No adult prompting.",
             watch="Choosing 4/7. Note who for tomorrow.", reveals="Uses the same-numerator rule and explains it.", support=SAME_N(4, 5, 7, "Reteach tomorrow with strips of 5 and 7.")),
    ],
}
for sec, lst in notes.items():
    assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
    for p, g in zip(L[sec], lst):
        p["guide"] = _gd(**g)
finish(L)

_B10 = lambda n: {"k": "pvchart", "cols": ["H", "T", "O"], "digits": n}
L["warm4_guides"] = [
    _gd(intro="In this box we find 2 × 9.", steps=["2 groups of 9.", "Double 9: 9 + 9.", "18."], point="× 2 is double: 2 groups of 9 is 9 + 9 = 18.",
        ell="Frame: “2 times 9 is ___.”", tier2="2 ten frames with 9 counters each.", watch="Writing 11 (adds 2). Response: “2 groups of 9. Double 9.”",
        tools=[{"k": "equalgroups", "groups": 2, "each": 9, "total": 18}],
        support=dict(concrete=["Make 2 rows of 9 counters.", "Count all: 18."], visual=["Draw 2 bars of 9.", "9 + 9 = 18."],
                     say="“Double 9 is 18.”", ideas="Use 10 + 10 = 20, then take away 2.", tools=[{"k": "array", "rows": 2, "cols": 9, "showTotal": True}])),
    _gd(intro="In this box we subtract 47 from 83.", steps=["Take away 40: 43.", "Take away 3: 40.", "Take away 4: 36."], point="Taking 47 in parts (40, 3, 4) keeps each jump easy; stopping at 40 avoids an exchange.",
        ell="Frame: “83 take away 47 is ___.”", tier2="Base 10 for 83: exchange 1 ten for 10 ones.", watch="Writing 44 (7 − 3). Response: “3 take away 7? Exchange a ten.”",
        tools=[{"k": "numberline", "from": 30, "to": 85, "step": 1, "labels": "all", "open": True, "jumps": [[83, 43, "−40"], [43, 40, "−3"], [40, 36, "−4"]]}, {"k": "column", "op": "−", "a": 83, "b": 47}],
        support=dict(concrete=["Make 83: 8 rods, 3 cubes.", "Swap 1 rod for 10 cubes.", "Take away 4 rods and 7 cubes: 36."], visual=["Draw a number line from 83.", "Jump back 40, 3, then 4."],
                     say="“Take 47 away in small jumps.”", ideas="Check: 36 + 47 = 83.", tools=[_B10(83)])),
    _gd(intro="In this box we find what the 4 is worth.", steps=["Find the place of the 4: tens.", "4 tens = 40.", "Circle 40."], point="A digit's value depends on its place: the 4 is in the tens place, so it is 4 tens.",
        ell="Frame: “The 4 is in the tens. It is worth 40.”", tier2="Build 247 with base 10.", watch="Circling 4. Response: “Which place is it in?”", tools=[_B10(247)],
        support=dict(concrete=["Build 247: 2 flats, 4 rods, 7 cubes.", "Point to the 4 rods: 40."], visual=["Draw a place value chart: H, T, O.", "Write 2, 4, 7.", "The 4 under T is 40."],
                     say="“4 tens is 40.”", ideas="Ask: what is the 2 worth? (200)", tools=[_B10(247)])),
    _gd(intro="In this box we count dirham coins.", steps=["Start with the biggest: 25, 50.", "Add 10: 60.", "Add 5: 65."], point="Count on from the biggest coin so we count fewer steps.",
        ell="Frame: “There are ___ dirhams.”", tier2="Real or paper coins to touch.", watch="Writing 4 (counts coins). Response: “Read each coin.”",
        tools=[{"k": "coins", "coins": [25, 25, 10, 5], "grade": "Grade 3"}],
        support=dict(concrete=["Lay out 25 dh, 25 dh, 10 dh, 5 dh.", "Touch each coin and count on: 25, 50, 60, 65."], visual=["Draw a number line.", "Jump 25, 25, 10, 5."],
                     say="“Count on from the biggest coin.”", ideas="Ask: how many more to make 100 dirhams? (35)",
                     tools=[{"k": "numberline", "from": 0, "to": 70, "step": 5, "labels": "all", "jumps": [[0, 25, "+25"], [25, 50, "+25"], [50, 60, "+10"], [60, 65, "+5"]]}])),
]

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "equalgroups", "groups": 2, "each": 9, "total": 18}, {"k": "array", "rows": 2, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9}],
        [{"k": "numberline", "from": 30, "to": 85, "step": 1, "labels": "all", "open": True, "jumps": [[83, 43, "−40"], [43, 40, "−3"], [40, 36, "−4"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 83, "parts": [47, "?"], "answer": 36}, {"k": "column", "op": "-", "a": 83, "b": 47, "mode": "steps"}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 247}, {"k": "base10", "a": 247, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 247, "split": True}],
        [{"k": "coins", "coins": [25, 25, 10, 5], "grade": "Grade 3"}, {"k": "numberline", "from": 0, "to": 70, "step": 10, "labels": "ends", "jumps": [[0, 25, "+25"], [25, 50, "+25"], [50, 60, "+10"], [60, 65, "+5"]], "label": "dh"}, {"k": "countingstick", "step": 5}],
    ],
    "prereq": [
        [{"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 2}}, {"k": "fractionbar", "den": 7, "shaded": 2}, {"k": "numberline", "from": 0, "to": 1, "den": 7, "labels": "ends", "marks": [{"at": "2/7", "show": "?"}]}],
        [{"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 5}}, {"k": "fractionbar", "den": 7, "shaded": 5}, {"k": "numberline", "from": 0, "to": 1, "den": 7, "labels": "ends", "marks": [{"at": "5/7", "show": "?"}]}],
        [{"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 3}}, {"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "3/8", "show": "?"}]}],
    ],
    "ido": [
        [{"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 2}}, {"k": "fractionbar", "den": 7, "shaded": 5}, {"k": "compare", "a": "5/7", "b": "2/7"}],
        [{"k": "fractionstrips", "dens": [1, 7, 8]}, {"k": "fractionbar", "den": 7, "shaded": 0, "labelParts": True}, {"k": "fractionlines", "dens": [7, 8]}],
        [{"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "all", "marks": ["1/9", "1/3", "5/9", "8/9"]}, {"k": "fractionbar", "den": 9, "shaded": 0, "labelParts": True}],
    ],
    "wedo": [
        [{"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 7}}, {"k": "fractionbar", "den": 10, "shaded": 3}, {"k": "compare", "a": "3/10", "b": "7/10"}],
        [{"k": "fractionstrips", "dens": [1, 5, 6]}, {"k": "fractionbar", "den": 5, "shaded": 0, "labelParts": True}, {"k": "fractionlines", "dens": [5, 6]}],
        [{"k": "fractionstrips", "dens": [1, 6, 8]}, {"k": "fractionbar", "den": 6, "shaded": 0, "labelParts": True}, {"k": "fractionlines", "dens": [6, 8]}],
        [{"k": "fractionstrips", "dens": [1, 3, 5, 7, 9]}, {"k": "fractionbar", "den": 3, "shaded": 0, "labelParts": True}, {"k": "fractionlines", "dens": [3, 5, 7, 9]}],
    ],
    "youdo": [
        [{"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 3}}, {"k": "fractionbar", "den": 8, "shaded": 5}, {"k": "compare", "a": "5/8", "b": "3/8"}],
        [{"k": "fractionstrips", "dens": [1, 6], "shade": {"6": 5}}, {"k": "fractionbar", "den": 6, "shaded": 2}, {"k": "compare", "a": "2/6", "b": "5/6"}],
        [{"k": "fractionbar", "den": 6, "shaded": 4, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends", "marks": ["3/6", "4/6"]}, {"k": "compare", "a": "3/6", "b": "4/6"}],
        [{"k": "fractionstrips", "dens": [1, 4, 5]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}, {"k": "fractionlines", "dens": [4, 5]}],
        [{"k": "fractionstrips", "dens": [1, 6, 9, 10, 12]}, {"k": "fractionbar", "den": 6, "shaded": 0, "labelParts": True}, {"k": "fractionlines", "dens": [6, 10]}],
        [{"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "all", "marks": ["1/9", "2/9", "4/9", "7/9"]}, {"k": "fractionbar", "den": 9, "shaded": 0, "labelParts": True}],
        [{"k": "fractionstrips", "dens": [1, 4, 5, 8, 10]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}, {"k": "fractionlines", "dens": [4, 5, 8, 10]}],
        [{"k": "fractionstrips", "dens": [1, 9], "shade": {"9": 6}}, {"k": "fractionbar", "den": 9, "shaded": 2}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "all", "marks": ["2/9", "2/3"]}],
    ],
    "exit": [
        [{"k": "fractionbar", "den": 6, "shaded": 5, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends", "marks": ["5/6", "2/6"]}, {"k": "compare", "a": "5/6", "b": "2/6"}],
        [{"k": "fractionstrips", "dens": [1, 5, 7]}, {"k": "fractionbar", "den": 5, "shaded": 0, "labelParts": True}, {"k": "fractionlines", "dens": [5, 7]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 2, "cols": 9, "showTotal": True}, {"k": "barmodel", "mode": "group", "total": 18, "groups": 2, "each": 9}),
        ({"k": "base10", "a": 83, "b": 47, "op": "-", "cols": ["T", "O"]}, {"k": "numberline", "from": 30, "to": 85, "step": 1, "labels": "all", "open": True, "jumps": [[83, 43, "−40"], [43, 40, "−3"], [40, 36, "−4"]]}),
        ({"k": "base10", "a": 247, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 247}),
        ({"k": "coins", "coins": [25, 25, 10, 5], "grade": "Grade 3"}, {"k": "numberline", "from": 0, "to": 70, "step": 5, "labels": "all", "jumps": [[0, 25, "+25"], [25, 50, "+25"], [50, 60, "+10"], [60, 65, "+5"]]}),
    ],
    "prereq": [
        ({"k": "paperfold", "shape": "strip", "parts": 7, "shade": 2}, {"k": "fractionbar", "den": 7, "shaded": 2}),
        ({"k": "paperfold", "shape": "strip", "parts": 7, "shade": 5}, {"k": "fractionstrips", "dens": [1, 7], "shade": {"7": 5}}),
        ({"k": "paperfold", "shape": "strip", "parts": 8, "shade": 3}, {"k": "fractionbar", "den": 8, "shaded": 3}),
    ],
    "ido": [
        ({"k": "paperfold", "shape": "strip", "parts": 7, "shade": 5}, {"k": "fractionbar", "den": 7, "shaded": 5}),
        ({"k": "paperfold", "shape": "strip", "parts": 7}, {"k": "fractionbar", "den": 7, "shaded": 0, "labelParts": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 9}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "all", "marks": ["1/9", "1/3", "5/9", "8/9"]}),
    ],
    "wedo": [
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 3}, {"k": "fractionbar", "den": 10, "shaded": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 5}, {"k": "fractionbar", "den": 5, "shaded": 0, "labelParts": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 6}, {"k": "fractionbar", "den": 6, "shaded": 0, "labelParts": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 3}, {"k": "fractionbar", "den": 3, "shaded": 0, "labelParts": True}),
    ],
    "youdo": [
        ({"k": "paperfold", "shape": "strip", "parts": 8, "shade": 5}, {"k": "fractionbar", "den": 8, "shaded": 5}),
        ({"k": "paperfold", "shape": "strip", "parts": 6, "shade": 2}, {"k": "fractionbar", "den": 6, "shaded": 2}),
        ({"k": "paperfold", "shape": "strip", "parts": 8, "shade": 5}, {"k": "fractionbar", "den": 8, "shaded": 5}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 6}, {"k": "fractionbar", "den": 6, "shaded": 0, "labelParts": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 9}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "all", "marks": ["1/9", "2/9", "4/9", "7/9"]}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 9, "shade": 2}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "all", "marks": ["2/9", "2/3"]}),
    ],
    "exit": [
        ({"k": "paperfold", "shape": "strip", "parts": 6, "shade": 5}, {"k": "fractionbar", "den": 6, "shaded": 5, "labelParts": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 5}, {"k": "fractionbar", "den": 5, "shaded": 0, "labelParts": True}),
    ],
})
