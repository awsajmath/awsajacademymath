"""G2 · Compare and order non-unit fractions (G2 W08).
Sources: WRM Y3 Spring Block 3 (Fractions A) Step 5 teaching slides and its Guide D teaching guide (Curriculum Hub;
site Grade 2 resources, block 6 step 5). Pictures are redrawn (defs/_yb24.py): bars of the same length stacked and
lined up, < > = circles, fraction cards and write-in order rows. Same denominator: compare the numerators. Same
numerator: the greater the denominator, the smaller the fraction. Fractions are always stacked. (G3 has its own
lesson for this step with other numbers: defs/g3_compare_order_non_unit_fractions.py.)"""
from lessons import _gd, coins_svg, lines
from defs._yb24 import (vstack, cmpc, bars, pair, ordr, xeq, choices, fr, finish, calc, Wm, wq, FBT, FLT, CMPT)

TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'

L = dict(
    id="G2_Compare_and_order_non_unit_fractions", warm_h=30, check_h=48,
    tools=["fractionbar", "fractionlines", "compare", "numberline"],
    grade="Grade 2",
    title="Compare and order non-unit fractions",
    ican="I can compare and order fractions with the same denominator or the same numerator.",
    ccss="3.NF.A.1, 3.NF.A.3.D",
    wrm="WRM Year 3 · Spring Block 3 · Step 5",
    warm_domains=["Addition facts", "Money", "Place value", "Subtraction"],
    prereq=[
        dict(q=f'Find the fraction shaded.<div class="vis">{bars([(3, 7)], unit=300, label=False)}</div>' + xeq([(None, None)], fs=30, write=True), a="3/7",
             slide="3 of 7 equal parts are shaded. What fraction is shaded?"),
        dict(q='Circle the numerator.' + xeq([(5, 8)], fs=40) + choices(["5", "8"]), a="5 (the top number)", slide="In 5/8, which number is the numerator?"),
        dict(q='Write &lt;, &gt; or =.' + xeq([(1, 4), "o", (1, 6)], fs=36, write=True), a="1/4 > 1/6", slide="1/4 ○ 1/6. Write <, > or =."),
    ],
    intro=dict(
        vocab=[("numerator", "how many equal parts we have"), ("denominator", "how many equal parts in 1 whole"), ("compare", "find which is greater or smaller")],
        svg=bars([(4, 7), (2, 7)], unit=340),
        rule="Same denominator: the greater the numerator, the greater the fraction. Same numerator: the greater the denominator, the smaller the fraction.",
        stem="___ is greater than ___ because ___.",
    ),
    ido=[
        dict(prompt="Compare 4/7 and 2/7. Write &lt; or &gt;.", svg=pair((4, 7), (2, 7)), work="", a="4/7 > 2/7",
             notes="SAY: 'Same whole. Both bars are in sevenths: the parts are the same size.' Count the shaded parts: 4 and 2. 'When the denominators are the same, the greater the numerator, the greater the fraction.' Write >."),
        dict(prompt="Compare 3/8 and 3/5. Write &lt; or &gt;.", svg=pair((3, 8), (3, 5)), work="", a="3/8 < 3/5",
             notes="THINK ALOUD: 'Same numerator: 3 parts each. But eighths are smaller parts than fifths.' Point to the bars: the 3/5 bar is longer. 'When the numerators are the same, the greater the denominator, the smaller the fraction.' Write <."),
    ],
    wedo=[
        dict(prompt="Use the bars. Write &lt; or &gt;.", svg=pair((5, 9), (7, 9)), work="", a="5/9 < 7/9",
             notes="Partner A counts the shaded parts in each bar; partner B writes the sign. Both say: '5/9 is less than 7/9 because 5 parts is less than 7 parts.'"),
        dict(prompt="Shade the bars. Write &lt; or &gt;.", svg=pair((2, 3), (2, 5), write=True), work="", a="2/3 > 2/5",
             notes="ASK: 'Same numerator. Which parts are bigger, thirds or fifths?' (Thirds.) Shade 2 of each. 'The 2/3 bar is longer.'"),
        dict(prompt="Dexter says 5/8 is greater than 5/6 because 8 is greater than 6. True or false?", svg=bars([(5, 8), (5, 6)], unit=300, h=48, big=True), work=TF,
             a="False. Eighths are smaller parts, so 5/8 < 5/6.",
             notes="Fold two equal strips: one into 8, one into 6. SAY: 'More parts, so each part is smaller.' The 5/6 bar is longer."),
        dict(prompt="Order from smallest to greatest.", svg=ordr([(3, 10), (7, 10), (1, 10), (9, 10)]), work="", a="1/10, 3/10, 7/10, 9/10",
             notes="SAY: 'All tenths: the parts are the same size. So I order the numerators: 1, 3, 7, 9.' Write 1/10 < 3/10 < 7/10 < 9/10."),
    ],
    youdo=[
        dict(stars=1, prompt="Use the bars. Write &lt; or &gt;.", svg=pair((4, 6), (1, 6)), work="", a="4/6 > 1/6"),
        dict(stars=1, prompt="Use the bars. Write &lt; or &gt;.", svg=pair((2, 5), (4, 5)), work="", a="2/5 < 4/5"),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", svg=vstack(cmpc((5, 7), (2, 7), fs=46), cmpc((3, 8), (3, 8), fs=46), gap=16), work="", a="5/7 > 2/7 and 3/8 = 3/8"),
        dict(stars=2, prompt="Shade the bars. Write &lt; or &gt;.", svg=pair((3, 4), (3, 8), write=True), work="", a="3/4 > 3/8"),
        dict(stars=2, prompt="Same numerator. Write &lt; or &gt;.", svg=vstack(cmpc((2, 9), (2, 5), fs=46), cmpc((4, 7), (4, 12), fs=46), gap=16), work="", a="2/9 < 2/5 and 4/7 > 4/12"),
        dict(stars=2, prompt="Circle all the fractions that are greater than 3/8.", svg="", work=choices(["5/8", "1/8", "7/8", "2/8"]), a="5/8 and 7/8"),
        dict(stars=3, prompt="Order from smallest to greatest.", svg=ordr([(2, 3), (2, 9), (2, 5), (2, 7)]), work="", a="2/9, 2/7, 2/5, 2/3"),
        dict(stars=3, prompt="Which is greater, 5/6 or 5/9? Explain why.", svg=bars([(5, 6), (5, 9)], unit=300, h=46, big=True),
             work=fr("{B} is greater because") + lines(1), a="5/6: sixths are bigger parts than ninths."),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", svg=vstack(cmpc((6, 8), (3, 8), fs=44), cmpc((4, 9), (4, 9), fs=44), gap=14), work="", a="6/8 > 3/8 and 4/9 = 4/9"),
        dict(wide=True, prompt="Which is greater, 3/5 or 3/7?", svg="", work=fr("{B} is greater because") + lines(1), a="3/5: fifths are bigger parts than sevenths"),
    ],
)

L["warm4"] = [
    calc("8 + 5 =", "13", "Addition facts", "fluency"),
    Wm(wq("Count the money.", coins_svg([25, 25, 10, 1], grade="Grade 2"), "{B} dirhams"), "61 dirhams",
       "Count the money: 25 dh, 25 dh, 10 dh, 1 dh. ___ dirhams", "Money", "last term"),
    Wm("What is the <b>4</b> worth in 347?" + choices(["4", "40", "400"]), "40", "What is the 4 worth in 347? 4, 40 or 400?", "Place value", "last month"),
    calc("52 − 17 =", "35", "Subtraction", "last week"),
]
L["student_intro"] = "In this lesson we will compare and order fractions. We look at the numerators or the denominators, and we use bars of the same length."

# ---------- Guide D (Y3 Spr B3 Step 5), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 3 · Step 5 · Compare and order non-unit fractions"
L["guide_url"] = "https://drive.google.com/file/d/1WgqmSLH1l5V36be4TCmgGJce3KDFsDV4/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Compare fractions with bars of the same length: “When the denominators are the same, the greater the numerator, the greater the fraction.”</p>
<div class="dnm"><b>Do not miss:</b> same denominator: compare the numerators. Same numerator: the greater denominator is the SMALLER fraction.</div>
<h4>Key model</h4><p>Two bars of the same length, stacked, split into equal parts; shade and line up.</p>
<h4>Avoid</h4><p>Bars of different sizes. Equivalent fractions. Fractions with different numerators AND denominators.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: addition facts (fluency), money (last term), place value (last month), subtraction (last week).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a shaded fraction: 3 sevenths.</li><li>Find the numerator.</li><li>Compare 2 unit fractions.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot name 3 sevenths from a bar, stay here: count all the equal parts, then the shaded parts.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>numerator</b> = how many equal parts we have</li><li><b>denominator</b> = how many equal parts in 1 whole</li><li><b>compare</b> = find which is greater or smaller</li></ul>
<h4>Teacher words</h4><ul><li>“Are the bars the same size?”</li><li>“Same denominator: which has more parts?”</li><li>“Same numerator: which parts are bigger?”</li></ul>
<h4>Routine</h4><p>Check the bars, shade, line up, write the sign, say the rule.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Same denominator: 4 sevenths &gt; 2 sevenths.</li><li>Same numerator: 3 eighths &lt; 3 fifths.</li></ol>
<h4>Watch for</h4><ul><li><b>Bigger denominator = bigger fraction:</b> fold two equal strips: “More parts, each part smaller.”</li><li><b>&lt; and &gt; mixed up:</b> “The open side faces the greater fraction.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A shades or counts; partner B writes the sign; both say the rule. We Do 4: order a set with the same denominator.</p>
<h4>Watch for</h4><ul><li><b>Agreeing with Dexter:</b> “Which parts are bigger?”</li><li><b>Shading parts of different sizes:</b> “Use the lines on the bar.”</li></ul>
<h4>If stuck</h4><p>Fold paper strips of the same length.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: same denominator, compare and order. Leave the same-numerator order and the explain item (★★★) until same denominator is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>6/8 &gt; 3/8 and 4/9 = 4/9. Shows: same denominator, compare numerators; knows =.</li><li>3/5 is greater. Shows: same numerator, greater denominator is smaller.</li></ul>
<h4>Show call</h4><p>“True or false: 3/8 &gt; 3/5?” (False.) Fold two strips to check.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“When the denominators are the same, the greater the numerator, the greater the fraction.” “When the numerators are the same, the greater the denominator, the smaller the fraction.”</p><h4>Support</h4><p>Fraction strips of the same length.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier, 3 and 4 harder.",
    ell="Read each box aloud once. Point to the key word.", tier2="Cubes for 8 + 5, play dirham coins, base 10 for 347 and 52.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: numerator, denominator, compare.",
    point="Same-size parts: more parts is more. Same number of parts: bigger parts is more, and fewer equal parts in the whole makes bigger parts.",
    ell="Point to the top number: “numerator”. Bottom: “denominator”. Students point and say.",
    student="“4/7 is greater than 2/7 because 4 parts is more than 2 parts.” Choral, partner, alone.",
    tier2="Two paper strips of the same length: shade 4 sevenths and 2 sevenths and lay them together.")

for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we name the shaded fraction.", steps=["Count all the equal parts: 7.", "Count the shaded parts: 3.", "Write 3 over 7."], tools=[FBT(7, 3)],
        point="Denominator: all the equal parts. Numerator: the shaded parts.", ell="Frame: “3 out of 7 equal parts are shaded.”", tier2="Touch and count each part.",
        watch="Writing 7 over 3. Response: “The denominator is all the parts. It goes on the bottom.”",
        stuck="Gate: if naming a fraction is not secure, shade and name bars before the lesson."),
    _gd(intro="In this problem we find the numerator.", steps=["The numerator is the top number.", "It tells how many parts we have.", "Circle 5."], tools=[FBT(8, 5)],
        point="The numerator counts the parts we have; the denominator names the size of the parts.", ell="Point and say: “numerator, top; denominator, bottom.”", tier2="Color the top number one color.",
        watch="Circling 8. Response: “Which number tells how many parts we have?”"),
    _gd(intro="In this problem we compare 1 quarter and 1 sixth.", steps=["Picture 2 bars of the same length.", "Sixths are smaller parts.", "1 quarter is greater: write &gt;."], tools=[FLT(4, 6)],
        point="Last lesson: more parts in the whole make smaller parts.", ell="Frame: “1/4 is greater than 1/6.”", tier2="Strips of 4 and 6.",
        watch="Writing &lt; because 4 &lt; 6. Response: “Which part is bigger?”"),
]): p["guide"] = g

for p, g in zip(L["ido"], [
    _gd(intro="In this problem we compare 4 sevenths and 2 sevenths.", steps=["Check: the bars are the same length.", "Both are sevenths: same-size parts.", "4 parts is more than 2 parts.", "Write &gt;."],
        tools=[FBT(7, 4), FBT(7, 2), CMPT("4/7", "2/7")], point="The parts are the same size, so the fraction with more parts is greater.",
        say="“Same denominator. Which has more parts?”", student="“4/7 is greater than 2/7.”",
        ell="Frame: “4/7 is greater than 2/7 because 4 parts is more than 2 parts.”", tier2="Two strips folded in 7.",
        watch="Writing &lt;. Response: “Which bar has more shaded?”"),
    _gd(intro="In this problem we compare 3 eighths and 3 fifths.", steps=["Same numerator: 3 parts each.", "Eighths are smaller parts than fifths.", "The 3/5 bar is longer.", "Write &lt;."],
        tools=[FLT(5, 8)], point="Same number of parts, so the bigger parts win: fifths are bigger than eighths because the whole is split into fewer parts.",
        say="“Same numerator. Which parts are bigger?”", student="“3/8 is less than 3/5.”",
        ell="Gesture: a big piece and a small piece with your hands.", tier2="Strips of 8 and 5; shade 3 of each.",
        watch="Writing &gt; because 8 &gt; 5. Response: “Look at the shaded bars. Which is longer?”"),
]): p["guide"] = g

for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we compare 5 ninths and 7 ninths.", steps=["Both are ninths.", "5 parts is less than 7 parts.", "Write &lt;."], tools=[FBT(9, 5), FBT(9, 7)],
        point="Same denominator: compare the numerators.", student="“5/9 is less than 7/9.”",
        ell="Partners say the stem together, then alone.", tier2="Count the shaded parts with a finger.",
        watch="Writing &gt;. Response: “Which bar has more shaded?”"),
    _gd(intro="In this problem we shade 2 thirds and 2 fifths.", steps=["Shade 2 parts of each bar.", "Thirds are bigger parts.", "2/3 is longer: write &gt;."], tools=[FLT(3, 5)],
        point="Same numerator: bigger parts make the greater fraction.", student="“2/3 is greater than 2/5.”",
        ell="Frame: “Thirds are bigger than fifths.”", tier2="Fold strips into 3 and 5.",
        watch="Shading 3 and 5 parts. Response: “The numerator says how many to shade.”"),
    _gd(intro="In this problem we check Dexter's idea.", steps=["Look at the two bars.", "5/6 is longer.", "Dexter is wrong: circle False."], tools=[FLT(6, 8)],
        point="Dexter compared 8 and 6 like whole numbers; the denominator names the size of the parts.",
        student="“False. 5/8 is smaller because eighths are smaller parts.”",
        ell="Pre-teach “true” and “false” with a thumbs up and down. Frame: “Dexter is wrong because ___.”", tier2="Fold two strips: 8 and 6.",
        watch="Agreeing with Dexter. Response: “Which parts are bigger?”"),
    _gd(intro="In this problem we order 4 fractions in tenths.", steps=["All tenths: same-size parts.", "Order the numerators: 1, 3, 7, 9.", "Write them with &lt;."], tools=[FBT(10, 3)],
        point="Same denominator: the order of the numerators is the order of the fractions.", student="“1/10 is the smallest.”",
        ell="Frame: “The smallest is ___.”", tier2="Cut the cards and lay them in order.",
        watch="Writing 9/10 first. Response: “Smallest first. Which has the fewest parts?”"),
]): p["guide"] = g

for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we compare 4 sixths and 1 sixth.", tools=[FBT(6, 4)], point="Same denominator: more parts is greater.",
        steps="1. Both are sixths. 2. 4 parts is more than 1 part. 3. Write &gt;.", tell="“Same denominator: look at the numerators.”",
        ell="Frame: “4/6 is greater than 1/6.”", tier2="Count the shaded parts.", watch="Writing &lt;. Response: “Which bar has more shaded?”"),
    _gd(intro="In this problem we compare 2 fifths and 4 fifths.", tools=[FBT(5, 2)], point="Same denominator: fewer parts is smaller.",
        steps="1. Both are fifths. 2. 2 parts is less than 4 parts. 3. Write &lt;.", tell="“The open side faces the greater fraction.”",
        ell="Frame: “2/5 is less than 4/5.”", tier2="Count the shaded parts.", watch="Writing &gt;. Response: “Which is greater?”"),
    _gd(intro="In this problem we write &lt;, &gt; or =.", tools=[CMPT("5/7", "2/7"), CMPT("3/8", "3/8")], point="The same fraction on both sides is equal: =.",
        steps="1. 5/7 and 2/7: compare the numerators: &gt;. 2. 3/8 and 3/8 are the same: write =.",
        tell="“Look carefully: sometimes they are equal.”", ell="Frame: “3/8 is equal to 3/8.”", tier2="Draw quick bars.",
        watch="Writing &lt; or &gt; for 3/8 and 3/8. Response: “Are they the same?”"),
    _gd(intro="In this problem we shade 3 quarters and 3 eighths.", tools=[FLT(4, 8)], point="Same numerator: quarters are bigger parts than eighths.",
        steps="1. Shade 3 quarters. 2. Shade 3 eighths. 3. Which bar is longer? 4. Write &gt;.", tell="“Shade the number of parts in the numerator.”",
        ell="Frame: “3/4 is greater than 3/8.”", tier2="Fold strips into 4 and 8.", watch="Shading 4 and 8 parts. Response: “Shade 3 parts.”"),
    _gd(intro="In this problem we compare fractions with the same numerator.", tools=[FLT(5, 9), FLT(7, 12)], point="Same numerator: the greater the denominator, the smaller the fraction.",
        steps="1. 2/9 and 2/5: ninths are smaller: &lt;. 2. 4/7 and 4/12: twelfths are smaller: &gt;.", tell="“Same numerator: which parts are bigger?”",
        ell="Frame: “Ninths are smaller than fifths.”", tier2="Draw quick bars of the same length.", watch="2/9 &gt; 2/5. Response: “More parts, smaller parts.”"),
    _gd(intro="In this problem we circle all the fractions greater than 3 eighths.", tools=[FBT(8, 3)], point="All eighths: greater means more than 3 parts.",
        steps="1. All are eighths. 2. Find the numerators greater than 3: 5 and 7. 3. Circle 5/8 and 7/8. 4. Check every one.",
        tell="“Circle ALL the right ones. There is more than one.”", ell="Frame: “5/8 is greater than 3/8.”", tier2="A strip of 8: shade 3, then compare.",
        watch="Circling only 7/8. Response: “Is 5/8 greater than 3/8 too?”"),
    _gd(intro="In this problem we order fractions with the same numerator.", tools=[FLT(3, 5, 7, 9)], point="Same numerator: the greatest denominator is the smallest fraction.",
        steps="1. All have 2 parts. 2. Smallest parts: ninths. 3. Then sevenths, fifths, thirds. 4. Write them with &lt;.",
        tell="“Smallest first: look for the smallest parts.”", ell="Frame: “2/9 is the smallest.”", tier2="Draw 4 quick bars.",
        watch="Writing 2/3 first. Response: “Thirds are big parts.”", reveals="Orders with the same-numerator rule. Skip if overloaded."),
    _gd(intro="In this problem we explain which is greater.", tools=[FLT(6, 9)], point="Explain with the size of the parts.",
        steps="1. Same numerator: 5 parts each. 2. Sixths are bigger than ninths. 3. Write 5/6. 4. Write why.",
        tell="“Say your reason to a partner first.”", ell="Frame: “5/6 is greater because sixths are bigger parts.”", tier2="Point to the two bars, then say the frame.",
        watch="Writing 5/9 because 9 is bigger. Response: “Look at the bars. Which is longer?”", reveals="Explains, not only compares. Skip if overloaded."),
]): p["guide"] = g

for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write &lt;, &gt; or =.", steps=["6/8 and 3/8: &gt;.", "4/9 and 4/9: =."], tools=[CMPT("6/8", "3/8")],
        point="Same denominator, and the same fraction.", ell="Read the task aloud once.", tier2="No adult prompting.",
        watch="Not using =. Note it for the warm-up tomorrow.", reveals="Compares numerators; knows equal."),
    _gd(intro="In this problem we find which is greater.", steps=["Same numerator: 3 parts.", "Fifths are bigger than sevenths.", "3/5 is greater."], tools=[FLT(5, 7)],
        point="Same numerator: greater denominator is smaller.", ell="Read the task aloud once.", tier2="No adult prompting.",
        watch="Choosing 3/7. Note who for tomorrow.", reveals="Uses the same-numerator rule."),
]): p["guide"] = g
finish(L)
