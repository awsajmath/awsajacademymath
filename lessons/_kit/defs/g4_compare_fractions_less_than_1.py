"""G4 · Compare fractions less than 1.
Sources: WRM Y5 Autumn Block 4 (Fractions A) Step 6 teaching slides, worksheet, TA pre-teach, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn as svg: aligned fraction bars of the same
length, < > = circles, a 0 to 1 number line with one half marked."""
import svg
from lessons import BOX, SBOX, lines, choices, _gd
from defs.g4_recognise_equivalent_fractions import bar
from defs._g4_fractions_b import bubble, xeq, fbars, R, nline, says, row, col, C1, C2, C3, C4

O = "o"


def cmp(a, b, fs=40, sym=None):
    """a ○ b to fill with < > =."""
    return xeq([a, ("o", sym) if sym else O, b], fs=fs, write=sym is None)


def pair(a, b, fill=(C1, C2), unit=330, h=48, write=False, fs=34):
    """Two aligned bars: a = (n, d), b = (n, d)."""
    rows = [R(a[1], 0 if write else a[0], fill=fill[0], lab=a), R(b[1], 0 if write else b[0], fill=fill[1], lab=b)]
    return fbars(rows, unit=unit, h=h, gap=12, fs=fs, write=write)


L = dict(
    id="G4_Compare_fractions_less_than_1", warm_h=30, check_h=50,
    tools=["fractionbar", "fractionlines", "numberline", "multchart"],
    grade="Grade 4",
    title="Compare fractions less than 1",
    ican="I can compare two fractions and use <, > or =.",
    ccss="4.NF.A.2",
    wrm="WRM Year 5 · Autumn Block 4 · Step 6",
    prereq=[
        dict(q=f'Complete. {xeq([(2, 5), "=", (None, 20)], fs=26)}', a="8/20", slide="2/5 = ___/20"),
        dict(q=f'Circle the numerator of 3/8.{choices(["3", "8"])}', a="3", slide="Which number is the numerator in 3/8?"),
        dict(q=f'Is 3/8 less than 1/2?{choices(["Yes", "No"])}', a="Yes (half of 8 is 4, and 3 is less than 4)",
             slide="Is 3/8 less than 1/2?"),
    ],
    intro=dict(
        vocab=[("compare", "find which is greater or smaller"), ("greater than", "&gt; : the open side faces the greater fraction"),
               ("less than", "&lt; : the point faces the smaller fraction")],
        svg=row(pair((2, 5), (4, 5), unit=300), cmp((2, 5), (4, 5), sym="&lt;", fs=44), gap=40),
        rule="Same denominator: the greater numerator is the greater fraction. Same numerator: the greater denominator is the smaller fraction.",
        stem="___ is greater than ___ because ___.",
    ),
    ido=[
        dict(wide=True, prompt="Same denominator. Compare 2/5 and 4/5.",
             svg=row(pair((2, 5), (4, 5), unit=340), cmp((2, 5), (4, 5), fs=46), gap=40),
             work="", a="2/5 < 4/5",
             notes="DO: Point to the two bars: 'Same length, same size parts: fifths.' Count the shaded parts: 2 and 4. SAY: 'The denominators are the same, so the greater numerator is the greater fraction. 4/5 is greater.' Write < with the open side facing 4/5."),
        dict(prompt="Same numerator. Compare 1/3 and 1/7.", svg=col(pair((1, 3), (1, 7)), cmp((1, 3), (1, 7), fs=44), gap=12),
             a="1/3 > 1/7",
             notes="THINK ALOUD: 'Both have 1 part shaded. But the bar in 7 parts has smaller parts.' Trace one third, then one seventh. 'More parts means smaller parts. So 1/3 is greater.'"),
        dict(prompt="Make the denominators the same. Compare 7/10 and 3/5.",
             svg=col(pair((7, 10), (3, 5)), row(xeq([(3, 5), "=", (None, 10)], fs=40), cmp((7, 10), (3, 5), fs=40), gap=40), gap=12),
             a="3/5 = 6/10, so 7/10 > 3/5",
             notes="SAY: 'Tenths and fifths are different sizes. Let us make them the same.' 5 × 2 = 10, so 3 × 2 = 6: 3/5 = 6/10. 'Now the denominators are the same. 7 tenths is more than 6 tenths.'"),
    ],
    wedo=[
        dict(prompt="Write &lt;, &gt; or =.", svg=col(pair((3, 8), (7, 8)), cmp((3, 8), (7, 8), fs=44), gap=12),
             a="3/8 < 7/8",
             notes="ASK: 'Are the denominators the same?' (Yes.) 'Which numerator is greater?' Partners say the stem: '7/8 is greater than 3/8 because the parts are the same size and 7 is more than 3.'"),
        dict(prompt="Write &lt;, &gt; or =.", svg=col(pair((3, 10), (3, 4)), cmp((3, 10), (3, 4), fs=44), gap=12),
             a="3/10 < 3/4",
             notes="ASK: 'What is the same?' (The numerators.) 'Which bar has the bigger parts?' (Quarters.) 'So 3 quarters is more than 3 tenths.' Choral: 'Same numerator, the greater denominator is smaller.'"),
        dict(prompt="Make the denominators the same. Then compare.",
             svg=col(xeq([(2, 5), "=", (None, 15)], fs=36), cmp((2, 5), (7, 15), fs=38), gap=10),
             a="2/5 = 6/15, so 2/5 < 7/15",
             notes="ASK: '5 × what = 15?' (× 3.) 'So 2 × 3 = 6.' 2/5 = 6/15. 'Now compare 6/15 and 7/15.' Partner A finds the equivalent fraction, partner B writes the sign."),
        dict(prompt="Tiny is comparing. Is Tiny right? Circle Yes or No.",
             svg=col(bubble("Tiny", [(4, 5), "&lt;", (4, 9)], fs=40), pair((4, 5), (4, 9)), gap=8),
             work=f'<p class="choices"><span class="ch">Yes</span><span class="ch">No</span></p>', a="No. 4/5 > 4/9 (fifths are bigger than ninths).",
             notes="Cold call: 'Tiny says 4/5 is less. Look at the bars. Which shaded part is longer?' 'Tiny looked at the 9 and thought bigger. More parts means smaller parts.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Shade the bars. Then write &lt;, &gt; or =.", svg=col(pair((1, 4), (3, 4), write=True), cmp((1, 4), (3, 4), fs=44), gap=12),
             a="Shade 1 and 3 quarters: 1/4 < 3/4"),
        dict(stars=1, prompt="Shade the bars. Then write &lt;, &gt; or =.", svg=col(pair((1, 4), (1, 3), write=True), cmp((1, 4), (1, 3), fs=44), gap=12),
             a="Shade 1 quarter and 1 third: 1/4 < 1/3"),
        dict(stars=1, prompt="Same denominator. Write &lt;, &gt; or =.", svg=col(cmp((7, 9), (4, 9)), cmp((5, 12), (7, 12)), gap=14),
             a="7/9 > 4/9 and 5/12 < 7/12"),
        dict(stars=2, prompt="Same numerator. Write &lt;, &gt; or =.", svg=col(cmp((4, 10), (4, 7)), cmp((5, 9), (5, 6)), gap=14),
             a="4/10 < 4/7 and 5/9 < 5/6"),
        dict(stars=2, prompt="Use the bars. Complete. Then compare 2/3 and 5/6.",
             svg=col(pair((2, 3), (5, 6)), row(xeq([(2, 3), "=", (None, 6)], fs=40), cmp((2, 3), (5, 6), fs=40), gap=40), gap=12),
             a="2/3 = 4/6, so 2/3 < 5/6"),
        dict(stars=2, prompt="Make the denominators the same. Write &lt;, &gt; or =.", svg=col(cmp((2, 3), (7, 12)), cmp((7, 10), (4, 5)), gap=14),
             a="2/3 = 8/12, so 2/3 > 7/12. 4/5 = 8/10, so 7/10 < 4/5"),
        dict(stars=3, prompt="Ebtisam takes 3/8 of the marbles. Scott takes 3/11 of the marbles. Who has more marbles?",
             svg=cmp((3, 8), (3, 11), fs=40), work=choices(["Ebtisam", "Scott"]),
             a="Ebtisam. Same numerator: eighths are bigger than elevenths, so 3/8 > 3/11."),
        dict(stars=3, prompt="Use 1/2 to compare 3/18 and 7/10.",
             svg=col(nline(2, w=360, fs=30), row(cmp((3, 18), (1, 2), fs=38), cmp((7, 10), (1, 2), fs=38), gap=40), cmp((3, 18), (7, 10), fs=40), gap=6),
             a="3/18 < 1/2 and 7/10 > 1/2, so 3/18 < 7/10"),
    ],
    exit=[
        dict(wide=True, prompt="Compare 3/4 and 5/8. Write &lt;, &gt; or =.", svg=row(xeq([(3, 4), "=", (None, 8)], fs=40), cmp((3, 4), (5, 8), fs=44), gap=60),
             work="", a="3/4 = 6/8, so 3/4 > 5/8"),
        dict(wide=True, prompt="Compare 3/10 and 3/23. Write &lt;, &gt; or =.", svg=cmp((3, 10), (3, 23), fs=44),
             work="", a="3/10 > 3/23"),
    ],
)

# ---------- Guide D (Y5 Aut B4 Step 6), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 6 · Compare fractions less than 1"
L["guide_url"] = "https://drive.google.com/file/d/1-xFZTlOjCHOnJCSTIRuU1mHVAKr9lHGM/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To compare two fractions below 1, make them easy to compare (same denominator, same numerator, or against one half): “When the denominators are the same, the greater the numerator, the greater the fraction.”</p>
<div class="dnm"><b>Do not miss:</b> only compare numerators when the denominators match. “Bigger denominator = bigger fraction” is the big error (Tiny: 2/3 &lt; 2/9).</div>
<h4>Key model</h4><p>Two aligned fraction bars of the same length, then a common denominator by equivalence.</p>
<h4>Avoid</h4><p>Cross-multiplying tricks. Adding or subtracting fractions (a later step).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: subtract, multiply, multiplicative comparison, rounding.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Equivalent fractions: 2/5 = 8/20.</li><li>Name the numerator.</li><li>Position against one half: 3/8 is less than 1/2.</li></ul>
<div class="dnm"><b>Gate:</b> if equivalent fractions are shaky, students cannot find a common denominator. Run the instructional assistant pre-teach: 10 cubes, “3 cubes or 7 cubes?”, then each cube is a tenth: 3/10 and 7/10.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>compare</b> = find which is greater or smaller</li><li><b>greater than</b> = &gt;: the open side faces the greater fraction</li><li><b>less than</b> = &lt;: the point faces the smaller fraction</li></ul>
<h4>Teacher words</h4><ul><li>“Are the denominators the same? Then just compare the numerators.”</li><li>“Same numerator: which has the smaller parts?”</li><li>“How can we make the denominators the same?”</li><li>“Is each fraction more or less than one half?”</li></ul>
<h4>Routine</h4><p>Read it, model it on bars, say the structure, solve it, justify it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Same denominator: 2/5 &lt; 4/5.</li><li>Same numerator: 1/3 &gt; 1/7, more parts means smaller parts.</li><li>Unlike: 3/5 = 6/10, so 7/10 &gt; 3/5.</li></ol>
<h4>Watch for</h4><ul><li><b>Bigger denominator = bigger:</b> “Shade both bars. More parts, each part is smaller.”</li><li><b>Mixes up &lt; and &gt;:</b> read it both ways; the open side faces the greater fraction.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A finds the equivalent fraction, partner B writes the sign and says the stem.</p>
<h4>Watch for</h4><ul><li><b>Compares numerators of unlike fractions:</b> “Make the denominators the same first.”</li><li><b>Adds to make the denominators match:</b> “Multiply top and bottom by the same number.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “More or less than one half?” Then explain.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Fraction walls and a times table square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: same denominator and common denominator comparisons with &lt; &gt; =. Leave the one half benchmark (★★★) until common denominators are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3/4 ○ 5/8: 3/4 = 6/8, so &gt;. Shows: common denominator by equivalence.</li><li>3/10 ○ 3/23: &gt;. Shows: same numerator, the greater denominator is smaller.</li></ul>
<h4>Show call</h4><p>Show Tiny's 2/3 &lt; 2/9: “Is Tiny right? How do you know?” (No, 2/3 &gt; 2/9.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is greater than ___ because ___.”</p><h4>Support</h4><p>Fraction strips, a fraction wall and a times table square.</p>""",
}
L["warm_guide"] = _gd(intro='In this warm-up we practice 4 skills from before.', steps=['Read each box aloud.', 'Students do box 1 and box 2.', 'Then box 3 and box 4.', 'Check the answers together.'], point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
                      tier2="Read the boxes aloud. Have a multiplication chart and a number line.")
for p, g in zip(L["prereq"], [
    _gd(intro='In this problem we make an equivalent fraction in twentieths.', steps=['5 × 4 = 20.', 'Multiply the numerator by 4 too.', '2 × 4 = 8: 8/20.'], tools=[{'k': 'fractionlines', 'dens': [5, 20], 'marks': ['2/5']}, {'k': 'multchart', 'col': 4}], point="Make an equivalent fraction: multiply top and bottom by the same number.", say="“5 × what = 20? So 2 × 4 = ?”", ell="Point to the top, then the bottom: “times 4, times 4”.", tier2="Times table square; give the × 4 arrow.", watch="Adding 15 to both. “We multiply, we never add.”", stuck="Gate: recap Steps 1 to 3 (equivalent fractions) before the lesson."),
    _gd(intro='In this problem we find the numerator.', steps=['The numerator is the top number.', 'It counts the parts.', 'Circle 3.'], tools=[{'k': 'fractionbar', 'den': 8, 'shaded': 3}], point="The numerator is the top number: how many parts.", say="“Which number tells how many parts we have?”", ell="Gesture: hand up high for numerator (top), low for denominator (bottom).", tier2="Forced choice: point to 3 or 8.", watch="Circling 8. “The bottom tells the size of the parts. The top counts them.”"),
    _gd(intro='In this problem we compare 3/8 with 1/2.', steps=['Half of 8 is 4: 1/2 = 4/8.', '3 is less than 4.', '3/8 is less than 1/2.'], tools=[{'k': 'fractionlines', 'dens': [2, 8], 'marks': ['3/8', '1/2']}], point="Compare to one half: half of 8 is 4.", say="“How many eighths make one half?”", ell="Frame: “3/8 is less than 1/2 because ___.”", tier2="Fold a paper strip into 8, then in half.", watch="Saying no because 8 is bigger than 2. “Look at the bar: is it less than half shaded?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro='In this lesson we will compare two fractions less than 1. We write &lt;, &gt; or =.', point="Make the fractions easy to compare: same denominator, same numerator, or against one half.", ell="Pre-teach 3 words only: compare, &lt; / &gt;, denominator. Say each, students repeat, point to the bars.", student="“___ is greater than ___ because ___.” Rehearse: choral, partner, on your own.", tier2="Model before procedure: two aligned fraction strips of the same length, never counters, so the wholes are equal.", watch="“Bigger denominator = bigger fraction.” Response: “More parts, each part is smaller.”")
for p, g in zip(L["ido"], [
    _gd(intro='In this problem the denominators are the same. We compare 2/5 and 4/5.', steps=['Same denominator: same size parts.', 'Compare the numerators: 2 and 4.', '4/5 is greater.', 'Write 2/5 &lt; 4/5.'], tools=[{'k': 'fractionlines', 'dens': [5], 'marks': ['2/5', '4/5']}, {'k': 'fractionbar', 'den': 5, 'shaded': 4}], point="Same denominator: compare the numerators.", say="“Are the denominators the same? Then just compare the numerators.”",
        student="“The denominators are the same, so the greater numerator is greater.”",
        ell="Point to the greater bar first, then say the stem; students echo.", tier2="Lay two fifths strips on the picture.",
        watch="Writing &gt; for &lt;. “The open side faces the greater fraction. Read it: 2/5 is less than 4/5.”"),
    _gd(intro='In this problem the numerators are the same. We compare 1/3 and 1/7.', steps=['Same numerator: 1 part each.', 'Sevenths are smaller parts than thirds.', '1/3 is greater.', 'Write 1/3 &gt; 1/7.'], tools=[{'k': 'fractionlines', 'dens': [3, 7], 'marks': ['1/3', '1/7']}], point="Same numerator: the greater denominator is the smaller fraction.", say="“Same numerator. Which has the smaller parts?”",
        student="“Same numerator, so the greater denominator is smaller.”", ell="Gesture: many small parts (fingers close), few big parts (hands wide).",
        tier2="Fold one strip in 3 and one in 7; hold them side by side.", watch="Saying 1/7 is bigger because 7 &gt; 3. “Look at the bars: which part is longer?”"),
    _gd(intro='In this problem we make the denominators the same. We compare 7/10 and 3/5.', steps=['5 × 2 = 10, so 3/5 = 6/10.', 'Compare 7/10 and 6/10.', '7 &gt; 6, so 7/10 &gt; 3/5.'], tools=[{'k': 'fractionlines', 'dens': [5, 10], 'marks': ['3/5', '7/10']}], point="Unlike fractions: make a common denominator, then compare.", say="“How can we make the denominators the same?”",
        student="“I made a common denominator: 3/5 = 6/10.”", ell="Frame: “___ is the same as ___ tenths.”",
        tier2="Give the × 2 arrows; times table square.", watch="Comparing 7 and 3 straight away. “Are the parts the same size yet?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro='In this problem we compare 3/8 and 7/8.', steps=['Same denominator.', 'Compare numerators: 3 and 7.', 'Write 3/8 &lt; 7/8.'], tools=[{'k': 'fractionlines', 'dens': [8], 'marks': ['3/8', '7/8']}], point="Same denominator: 3/8 &lt; 7/8.", say="“Are the denominators the same?”", ell="Partners say the stem together, then alone.",
        tier2="Count the shaded parts with a finger.", watch="Comparing the unshaded parts. “Count only the shaded parts.”"),
    _gd(intro='In this problem we compare 3/10 and 3/4.', steps=['Same numerator: 3 parts each.', 'Quarters are bigger than tenths.', 'Write 3/10 &lt; 3/4.'], tools=[{'k': 'fractionlines', 'dens': [4, 10], 'marks': ['3/4', '3/10']}], point="Same numerator: 3/10 &lt; 3/4.", say="“Which bar has the bigger parts?”", ell="Choral: “Same numerator, the greater denominator is smaller.”",
        tier2="Lay a quarters strip over a tenths strip.", watch="Choosing 3/10 because 10 is bigger. “More parts, smaller parts.”"),
    _gd(intro='In this problem we compare 2/5 and 7/15.', steps=['5 × 3 = 15, so 2/5 = 6/15.', 'Compare 6/15 and 7/15.', 'Write 2/5 &lt; 7/15.'], tools=[{'k': 'fractionlines', 'dens': [5, 15], 'marks': ['2/5', '7/15']}, {'k': 'multchart', 'col': 5}], point="Make a common denominator: 2/5 = 6/15, then 6/15 &lt; 7/15.", say="“5 × what = 15?”", ell="Partner A says the multiplier, partner B the new numerator.",
        tier2="Times table square: find 15 in the 5 column.", watch="Writing 2/5 = 12/15 (adding 10). “Multiply top and bottom by the same number.”",
        stuck="Forced choice: “× 3 or + 10?”"),
    _gd(intro='In this problem we check Tiny. Tiny says 4/5 &lt; 4/9.', steps=['Same numerator: 4 parts each.', 'Fifths are bigger than ninths.', '4/5 &gt; 4/9. Circle No.'], tools=[{'k': 'fractionlines', 'dens': [5, 9], 'marks': ['4/5', '4/9']}], point="Reject Tiny's rule: 4/5 &gt; 4/9.", say="“Tiny says 4/5 is less. Is Tiny right? How do you know?”",
        student="“Tiny is wrong. Fifths are bigger than ninths.”", ell="Frame: “Tiny is wrong because ___.”",
        tier2="Point to the two shaded lengths first, then decide.", watch="Agreeing with Tiny. “Which shaded part is longer?”",
        reveals="Whether students reject “bigger denominator = bigger”."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro='In this problem we shade quarters and compare.', tools=[{'k': 'fractionbar', 'den': 4, 'shaded': 1}, {'k': 'fractionbar', 'den': 4, 'shaded': 3}], point="Shade, then compare same denominators: 1/4 &lt; 3/4.", ell="Say: “I shade 1 quarter. I shade 3 quarters.”",
        tier2="Shade one part at a time and count aloud.", watch="Shading the wrong bar. “Read the fraction beside the bar first.”",
        steps="1. Read each fraction. 2. Shade that many parts. 3. Same denominator? Compare the numerators. 4. Write the sign.",
        tell="“Shade only the number on top. Check: are the parts the same size?”"),
    _gd(intro='In this problem we shade 1/4 and 1/3 and compare.', tools=[{'k': 'fractionlines', 'dens': [3, 4], 'marks': ['1/3', '1/4']}], point="Shade, then compare same numerators: 1/4 &lt; 1/3.", ell="Frame: “1/3 is greater because the parts are bigger.”",
        tier2="Shade, then put a finger at the end of each shaded part.", watch="Writing 1/4 &gt; 1/3. “Which shaded part is longer?”",
        steps="1. Shade 1 quarter and 1 third. 2. Put a finger at the end of each shaded part. 3. The longer one is greater. 4. Write the sign.",
        tell="“Look for the bigger parts. More parts means smaller parts.”"),
    _gd(intro='In this problem the denominators are the same.', tools=[{'k': 'fractionlines', 'dens': [9], 'marks': ['7/9', '4/9']}, {'k': 'fractionlines', 'dens': [12], 'marks': ['5/12', '7/12']}], point="Same denominator: compare the numerators.", ell="Read each answer aloud: “7/9 is greater than 4/9.”",
        tier2="Cover the denominators: compare 7 and 4.", watch="Mixing up the signs. “The open side faces the greater fraction.”",
        steps="1. Check: same denominator? 2. Compare the numerators. 3. Write the sign: the open side faces the greater.",
        tell="“Same bottom number? Just look at the top numbers.”"),
    _gd(intro='In this problem the numerators are the same.', tools=[{'k': 'fractionlines', 'dens': [7, 10], 'marks': ['4/7', '4/10']}, {'k': 'fractionlines', 'dens': [6, 9], 'marks': ['5/6', '5/9']}], point="★★ Same numerator: the greater denominator is smaller.", ell="Choral the rule before writing.",
        tier2="Draw two quick bars if unsure.", watch="Writing 4/10 &gt; 4/7. “Tenths are smaller than sevenths.”",
        steps="1. Check: same numerator? 2. Find the smaller denominator: bigger parts. 3. That fraction is greater. 4. Write the sign.",
        tell="“Look out: the bigger bottom number makes the parts smaller.”"),
    _gd(intro='In this problem we write 2/3 in sixths. Then we compare.', tools=[{'k': 'fractionlines', 'dens': [3, 6], 'marks': ['2/3', '5/6']}], point="★★ Use the bars to make sixths: 2/3 = 4/6 &lt; 5/6.", ell="Frame: “2/3 is the same as ___ sixths.”",
        tier2="Count the sixths under the shaded thirds.", watch="Writing 2/3 = 2/6. “Line up the bars: how many sixths?”",
        steps="1. Use the bars: how many sixths match 2 thirds? 2. Write 2/3 = ?/6. 3. Compare the sixths. 4. Write the sign.",
        tell="“Line up the bars. Same length means the same amount.”"),
    _gd(intro='In this problem we make the denominators the same.', tools=[{'k': 'fractionlines', 'dens': [3, 12], 'marks': ['2/3', '7/12']}, {'k': 'fractionlines', 'dens': [5, 10], 'marks': ['4/5', '7/10']}], point="★★ Common denominator: 8/12 &gt; 7/12 and 8/10 &gt; 7/10.", ell="Say each step: “3 × 4 = 12, so 2 × 4 = 8.”",
        tier2="Times table square; do one pair at a time.", watch="Changing only the denominator. “Whatever you do to the bottom, do to the top.”",
        steps="1. Find the multiplier: 3 × ? = 12. 2. Multiply the top by the same number. 3. Compare the numerators. 4. Write the sign for the first fractions.",
        tell="“Do the same to the top and the bottom. Then compare.”"),
    _gd(intro='In this problem Ebtisam and Scott take marbles.', tools=[{'k': 'fractionlines', 'dens': [8, 11], 'marks': ['3/8', '3/11']}], point="★★★ Same numerator in a story: 3/8 &gt; 3/11.", student="“Ebtisam has more because eighths are bigger than elevenths.”",
        ell="Underline the two fractions; the frame gives the reason.", tier2="Draw two quick bars.",
        watch="Choosing Scott because 11 is bigger. “More parts, smaller parts.”", reveals="Applies the same numerator rule. Skip if overloaded.",
        steps="1. Find the two fractions. 2. Same numerator? 3. Smaller denominator = bigger parts. 4. Finish the sentence.",
        tell="“Look out: 11 parts are smaller than 8 parts.”"),
    _gd(intro='In this problem we use 1/2 to compare.', tools=[{'k': 'fractionlines', 'dens': [2, 10], 'marks': ['1/2', '7/10']}, {'k': 'numberline', 'from': 0, 'to': 1, 'den': 2}], point="★★★ Benchmark one half: 3/18 &lt; 1/2 &lt; 7/10.", say="“Is each fraction more or less than one half?”",
        ell="Forced choice first: “more or less than one half?”", tier2="Halve each denominator: half of 18 is 9, half of 10 is 5.",
        watch="Converting to a huge common denominator. “Is there a quicker way? Look at one half.”", reveals="Chooses an efficient method. Skip if overloaded.",
        steps="1. Half of 18 is 9: is 3 more or less? 2. Half of 10 is 5: is 7 more or less? 3. The fraction above 1/2 is greater.",
        tell="“Use one half to help. Halve the bottom number, then look at the top.”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro='In this problem we compare 3/4 and 5/8.', steps=['4 × 2 = 8, so 3/4 = 6/8.', 'Compare 6/8 and 5/8.', 'Write 3/4 &gt; 5/8.'], tools=[{'k': 'fractionlines', 'dens': [4, 8], 'marks': ['3/4', '5/8']}], point="3/4 = 6/8, so 3/4 &gt; 5/8.", ell="Read the answer aloud with “greater than”.", tier2="Allow a fraction wall.",
        watch="Writing &lt; because 5 &gt; 3. “Make the denominators the same first.”", reveals="Common denominator by equivalence."),
    _gd(intro='In this problem we compare 3/10 and 3/23.', steps=['Same numerator: 3 parts each.', 'Tenths are bigger than twenty-thirds.', 'Write 3/10 &gt; 3/23.'], tools=[{'k': 'fractionlines', 'dens': [10], 'marks': ['3/10']}], point="3/10 &gt; 3/23: same numerator.", ell="Frame: “Same numerator, the greater denominator is smaller.”", tier2="Draw two quick bars.",
        watch="Writing &lt; because 23 is bigger. Note it: re-teach with two bars tomorrow.", reveals="Same numerator rule. Students who say 3/23 is greater need the bar pre-teach tomorrow."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov).
L["warm4"] = [
    dict(q='<p class="big">6 × 70 =</p>', a="420", slide="6 × 70 = ___", strand="Multiply", when="last month", calc=True),
    dict(q='<p class="big">800 − 250 =</p>', a="550", slide="800 − 250 = ___", strand="Add and subtract", when="fluency", calc=True),
    dict(q=f'Ali has 4 stickers. Sara has 3 times as many. How many stickers does Sara have?<p class="frame">{BOX}</p>', a="12",
         slide="Ali has 4 stickers. Sara has 3 times as many. How many does Sara have?", strand="Multiplicative comparison", when="last week"),
    dict(q=f'Round 7,481 to the nearest 100.<p class="frame">{BOX}</p>', a="7,500", slide="Round 7,481 to the nearest 100.",
         strand="Place value", when="last term"),
]
L["student_intro"] = "In this lesson we will compare two fractions less than 1. We write &lt;, &gt; or =."


# ---------------------------------------------------------------- 26 Nov: support cards + warm-up guides (QA qw5)
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = (p.get("guide") or "") + _gd(support=s)


FL = lambda dens, marks: {"k": "fractionlines", "dens": dens, "marks": marks}
FB = lambda d, n: {"k": "fractionbar", "den": d, "shaded": n}


def _cmp(a, b, why):
    """a, b = (n, d) fractions less than 1; why = the reason in words."""
    fa, fb = f"{a[0]}/{a[1]}", f"{b[0]}/{b[1]}"
    dens = sorted({a[1], b[1]}) if max(a[1], b[1]) <= 12 else [min(a[1], b[1])]
    return _S([f"Take 2 fraction strips of the same length (1 whole each).", f"Show {fa} on one strip and {fb} on the other.",
               "Line up the left ends. The longer shaded part is the greater fraction."],
              [f"Draw 2 bars of the same length, one under the other.", f"Split and shade {fa} and {fb}.", "Compare the shaded lengths."],
              f"“{why}”", [FL(dens, [m for m, d in ((fa, a[1]), (fb, b[1])) if d <= 12]), FB(a[1], a[0]) if a[1] <= 12 else FB(b[1], b[0])])


_add_support(L, {
    "prereq": [
        _S(["Take a fifths strip. Shade 2 fifths.", "Lay a twentieths strip under it.", "Count the twentieths under the shaded part: 8."], ["Draw a bar in 5 parts, shade 2.", "Split each fifth into 4: count 8 of 20."],
           "“Each fifth is 4 twentieths, so 2 fifths is 8 twentieths.”", [FL([5, 20], ["2/5"]), {"k": "multchart", "col": 4}]),
        _S(["Fold a strip into 8 equal parts.", "Shade 3. Point: 3 parts shaded (numerator), 8 parts in the whole (denominator)."], ["Draw a bar in 8 parts. Shade 3. Label 3 shaded, 8 in all."],
           "“The numerator counts the parts we have.”", [FB(8, 3)]),
        _S(["Fold a strip into 8, then fold it in half: 4 eighths in each half.", "Shade 3 eighths. Is it past the fold?"], ["Draw a 0 to 1 number line in eighths. Mark 1/2 and 3/8."],
           "“3/8 stops before the half, so it is less than 1/2.”", [FL([2, 8], ["3/8", "1/2"])]),
    ],
    "ido": [
        _cmp((2, 5), (4, 5), "Same size parts: 4 fifths is more than 2 fifths."),
        _cmp((1, 3), (1, 7), "More parts in the whole means smaller parts, so 1 third is more than 1 seventh."),
        _cmp((7, 10), (3, 5), "Each fifth is 2 tenths, so 3/5 = 6/10, and 7 tenths is more than 6 tenths."),
    ],
    "wedo": [
        _cmp((3, 8), (7, 8), "Same size parts: 7 eighths is more than 3 eighths."),
        _cmp((3, 10), (3, 4), "3 parts each, but quarters are bigger than tenths."),
        _S(["Take a fifths strip and a fifteenths strip.", "Shade 2 fifths. Count the fifteenths under it: 6.", "Compare 6 fifteenths with 7 fifteenths."],
           ["Draw a bar in 5 parts, split each into 3: 15 parts.", "Shade 2 fifths = 6 fifteenths. Shade 7 fifteenths on a second bar."], "“Each fifth is 3 fifteenths, so 2/5 = 6/15, less than 7/15.”",
           [FL([5, 15], ["2/5", "7/15"]), {"k": "multchart", "col": 5}]),
        _cmp((4, 5), (4, 9), "4 parts each, but fifths are bigger than ninths, so 4/5 is greater: Tiny is wrong."),
    ],
    "youdo": [
        _cmp((1, 4), (3, 4), "Same size parts: 3 quarters is more than 1 quarter."),
        _cmp((1, 4), (1, 3), "1 part each: thirds are bigger than quarters."),
        _cmp((7, 9), (4, 9), "Same size parts: compare 7 ninths and 4 ninths, then 5 and 7 twelfths."),
        _cmp((4, 10), (4, 7), "4 parts each: sevenths are bigger than tenths. Then 5/9 and 5/6 the same way."),
        _cmp((2, 3), (5, 6), "Each third is 2 sixths, so 2/3 = 4/6, less than 5/6."),
        _cmp((2, 3), (7, 12), "Each third is 4 twelfths, so 2/3 = 8/12, more than 7/12. Then 4/5 = 8/10."),
        _S(["Share 2 equal bags of cubes (88 cubes each): one into 8 groups, one into 11 groups.", "Take 3 groups from each. Which pile is bigger?"],
           ["Draw 2 bars the same length: 8 parts and 11 parts. Shade 3 of each."], "“Eighths are bigger than elevenths, so 3/8 is more: Ebtisam.”", [FL([8, 11], ["3/8", "3/11"])]),
        _S(["Fold a strip of 18 parts in half: 9 on each side. Shade 3: before the fold.", "Fold a tenths strip in half: 5 each side. Shade 7: past the fold."],
           ["Draw a 0 to 1 number line. Mark 1/2.", "Put 3/18 left of 1/2 and 7/10 right of it."], "“One is less than a half, one is more than a half.”",
           [FL([2, 10], ["1/2", "7/10"]), {"k": "numberline", "from": 0, "to": 1, "den": 2}]),
    ],
    "exit": [
        _cmp((3, 4), (5, 8), "Each quarter is 2 eighths, so 3/4 = 6/8, more than 5/8."),
        _cmp((3, 10), (3, 23), "3 parts each: tenths are bigger than twenty-thirds."),
    ],
})

L["warm4_guides"] = [
    _gd(intro="We find 6 × 70.", steps=["6 × 7 = 42.", "6 × 70 is 10 times as much.", "420."], point="70 is 7 tens, so 6 × 70 is 6 × 7 tens = 42 tens = 420.",
        ell="Frame: “6 × 7 tens is ___ tens.”", tier2="Place value counters: 6 groups of 7 tens.", watch="Writing 42. Response: “42 ones or 42 tens?”",
        tools=[{"k": "equalgroups", "groups": 6, "each": 70, "total": 420}],
        support=_S(["Make 6 groups of 7 tens counters.", "Count the tens: 42 tens. Exchange 40 tens for 4 hundreds."], ["Draw 6 bars of 70. Count in 70s."], "“42 tens is 420.”",
                   [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 420}])),
    _gd(intro="We subtract 250 from 800.", steps=["800 − 200 = 600.", "600 − 50 = 550."], point="Take away the hundreds, then the tens.", ell="Frame: “800 take away 250 is ___.”",
        tier2="Number line in 50s.", watch="Writing 650. Response: “Take 200, then 50.”", tools=[{"k": "numberline", "from": 500, "to": 800, "step": 50, "labels": "all", "jumps": [[800, 600, "−200"], [600, 550, "−50"]]}],
        support=_S(["Build 800 with 8 hundred flats.", "Exchange 1 flat for 10 tens. Take away 2 flats and 5 tens."], ["Draw a number line 500 to 800. Jump back 200, then 50."], "“800 − 250 = 550.”",
                   [{"k": "column", "op": "-", "a": 800, "b": 250}])),
    _gd(intro="We find 3 times as many as 4.", steps=["Sara has 3 groups of 4.", "3 × 4 = 12."], point="3 times as many means 3 equal bars the size of Ali's bar.", ell="Frame: “Sara has ___ stickers.”",
        tier2="Bar model.", watch="Writing 7 (4 + 3). Response: “3 times as many: 3 bars of 4.”", tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "Ali", "value": 4}, {"label": "Sara", "value": 12}], "diff": "?"}],
        support=_S(["Ali: 4 cubes in a row.", "Sara: make 3 rows of 4 cubes.", "Count: 12."], ["Draw Ali's bar of 4. Draw Sara's bar as 3 copies of it."], "“3 times as many is 3 groups of 4.”",
                   [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 4, "total": "?", "answer": 12}])),
    _gd(intro="We round 7,481 to the nearest 100.", steps=["7,481 is between 7,400 and 7,500.", "Halfway is 7,450.", "7,481 is past halfway: 7,500."], point="We round to the closer hundred.",
        ell="Frame: “7,481 is closer to ___.”", tier2="Number line 7,400 to 7,500.", watch="Writing 7,400. Response: “Is 81 past halfway?”",
        tools=[{"k": "numberline", "from": 7400, "to": 7500, "step": 10, "labels": [7400, 7450, 7500], "marks": [7481]}],
        support=_S(["Make a floor line 7,400 to 7,500.", "Stand on 7,481. Walk to the closer end."], ["Draw the line. Mark 7,450 and 7,481."], "“Past halfway rounds up to 7,500.”",
                   [{"k": "numberline", "from": 7400, "to": 7500, "step": 10, "labels": [7400, 7450, 7500], "marks": [7481]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "equalgroups", "groups": 6, "each": 70, "total": 420}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 70, "total": 420}, {"k": "column", "op": "x", "a": "6", "b": "70"}],
        [{"k": "numberline", "from": 500, "to": 800, "step": 50, "labels": "all", "jumps": [[800, 600, "−200"], [600, 550, "−50"]]}, {"k": "pvchart", "digits": "800"}, {"k": "barmodel", "mode": "partwhole", "whole": 800, "parts": [250, "?"], "answer": 550}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Ali", "value": 4}, {"label": "Sara", "value": 12}], "diff": "?"}, {"k": "barbuilder", "story": "Ali has 4 stickers. Sara has 3 times as many. How many stickers does Sara have?", "target": {"mode": "compare", "bars": [{"label": "Ali", "value": 4}, {"label": "Sara", "value": 12}], "diff": "?"}}],
        [{"k": "numberline", "from": 7400, "to": 7500, "step": 10, "labels": [7400, 7450, 7500], "marks": [7481]}, {"k": "pvchart", "digits": 7481}],
    ],
    "prereq": [
        [{"k": "fractionlines", "dens": [5, 20], "marks": ["2/5"]}, {"k": "fractionstrips", "dens": [1, 5, 20], "line": "2/5"}, {"k": "multchart", "col": 4}],
        [{"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 3}}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "3/8"}]}],
        [{"k": "fractionlines", "dens": [2, 8], "marks": ["3/8", "1/2"]}, {"k": "fractionstrips", "dens": [1, 2, 8], "line": "3/8"}],
    ],
    "ido": [
        [{"k": "fractionlines", "dens": [5], "marks": ["2/5", "4/5"]}, {"k": "fractionstrips", "dens": [1, 5], "line": "2/5"}, {"k": "fractionbar", "den": 5, "shaded": 4}],
        [{"k": "fractionlines", "dens": [3, 7], "marks": ["1/3", "1/7"]}, {"k": "fractionstrips", "dens": [1, 3, 7], "line": "1/3"}, {"k": "fractionbar", "den": 3, "shaded": 1}],
        [{"k": "fractionlines", "dens": [5, 10], "marks": ["3/5", "7/10"]}, {"k": "fractionstrips", "dens": [1, 5, 10], "line": "3/5"}, {"k": "fractionbar", "den": 10, "shaded": 7}],
    ],
    "wedo": [
        [{"k": "fractionlines", "dens": [8], "marks": ["3/8", "7/8"]}, {"k": "fractionstrips", "dens": [1, 8], "line": "3/8"}, {"k": "fractionbar", "den": 8, "shaded": 3}],
        [{"k": "fractionlines", "dens": [4, 10], "marks": ["3/4", "3/10"]}, {"k": "fractionstrips", "dens": [1, 4, 10], "line": "3/4"}, {"k": "fractionbar", "den": 10, "shaded": 3}],
        [{"k": "fractionlines", "dens": [5, 15], "marks": ["2/5", "7/15"]}, {"k": "fractionstrips", "dens": [1, 5, 15], "line": "2/5"}, {"k": "multchart", "col": 5}],
        [{"k": "fractionlines", "dens": [5, 9], "marks": ["4/5", "4/9"]}, {"k": "fractionstrips", "dens": [1, 5, 9], "line": "4/5"}, {"k": "fractionbar", "den": 5, "shaded": 4}],
    ],
    "youdo": [
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 1}}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "1/4"}]}],
        [{"k": "fractionlines", "dens": [3, 4], "marks": ["1/3", "1/4"]}, {"k": "fractionstrips", "dens": [1, 3, 4], "line": "1/3"}, {"k": "fractionbar", "den": 4, "shaded": 1}],
        [{"k": "fractionlines", "dens": [9], "marks": ["7/9", "4/9"]}, {"k": "fractionstrips", "dens": [1, 9, 12], "line": "7/9"}, {"k": "fractionbar", "den": 9, "shaded": 7}],
        [{"k": "fractionlines", "dens": [7, 10], "marks": ["4/7", "4/10"]}, {"k": "fractionstrips", "dens": [1, 6, 7, 9, 10], "line": "4/7"}, {"k": "fractionbar", "den": 10, "shaded": 4}],
        [{"k": "fractionlines", "dens": [3, 6], "marks": ["2/3", "5/6"]}, {"k": "fractionstrips", "dens": [1, 3, 6], "line": "2/3"}, {"k": "fractionbar", "den": 3, "shaded": 2}],
        [{"k": "fractionlines", "dens": [3, 12], "marks": ["2/3", "7/12"]}, {"k": "fractionstrips", "dens": [1, 3, 5, 10, 12], "line": "2/3"}, {"k": "fractionbar", "den": 3, "shaded": 2}],
        [{"k": "fractionlines", "dens": [8, 11], "marks": ["3/8", "3/11"]}, {"k": "fractionstrips", "dens": [1, 8, 11], "line": "3/8"}],
        [{"k": "fractionlines", "dens": [2, 10], "marks": ["1/2", "7/10"]}, {"k": "fractionstrips", "dens": [1, 2, 10], "line": "1/2"}, {"k": "numberline", "from": 0, "to": 1, "den": 2}],
    ],
    "exit": [
        [{"k": "fractionlines", "dens": [4, 8], "marks": ["3/4", "5/8"]}, {"k": "fractionstrips", "dens": [1, 4, 8], "line": "3/4"}, {"k": "fractionbar", "den": 4, "shaded": 3}],
        [{"k": "fractionlines", "dens": [10], "marks": ["3/10"]}, {"k": "fractionstrips", "dens": [1, 10], "line": "3/10"}, {"k": "fractionbar", "den": 10, "shaded": 3}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 6, "each": 70, "total": 420}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 70, "total": 420}),
        ([{"k": "base10", "a": 800, "b": 250, "op": "-"}, {"k": "pvchart", "digits": "800"}], {"k": "numberline", "from": 500, "to": 800, "step": 50, "labels": "all", "jumps": [[800, 600, "−200"], [600, 550, "−50"]]}),
        ({"k": "barmodel", "mode": "equal", "groups": 3, "each": 4, "total": "?", "answer": 12}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 4, "total": "?", "answer": 12}),
        ({"k": "numberline", "from": 7400, "to": 7500, "step": 10, "labels": [7400, 7450, 7500], "marks": [7481]}, {"k": "numberline", "from": 7400, "to": 7500, "step": 10, "labels": [7400, 7450, 7500], "marks": [7481]}),
    ],
    "prereq": [
        ({"k": "fractionlines", "dens": [5, 20], "marks": ["2/5"]}, {"k": "fractionlines", "dens": [5, 20], "marks": ["2/5"]}),
        ([{"k": "paperfold", "shape": "strip", "parts": 8, "shade": 3}, {"k": "fractionbar", "den": 8, "shaded": 3}], {"k": "fractionbar", "den": 8, "shaded": 3}),
        ([{"k": "fractionstrips", "dens": [1, 2, 8], "line": "3/8"}, {"k": "fractionlines", "dens": [2, 8], "marks": ["3/8", "1/2"]}], {"k": "fractionlines", "dens": [2, 8], "marks": ["3/8", "1/2"]}),
    ],
    "ido": [
        ([{"k": "fractionstrips", "dens": [1, 5], "line": "2/5"}, {"k": "fractionbar", "den": 5, "shaded": 4}], {"k": "fractionbar", "den": 5, "shaded": 2}),
        ([{"k": "fractionstrips", "dens": [1, 3, 7], "line": "1/3"}, {"k": "fractionbar", "den": 3, "shaded": 1}], {"k": "fractionbar", "den": 3, "shaded": 1}),
        ([{"k": "fractionstrips", "dens": [1, 5, 10], "line": "3/5"}, {"k": "fractionbar", "den": 10, "shaded": 7}], {"k": "fractionbar", "den": 10, "shaded": 7}),
    ],
    "wedo": [
        ([{"k": "fractionstrips", "dens": [1, 8], "line": "3/8"}, {"k": "fractionbar", "den": 8, "shaded": 3}], {"k": "fractionbar", "den": 8, "shaded": 3}),
        ([{"k": "fractionstrips", "dens": [1, 4, 10], "line": "3/4"}, {"k": "fractionbar", "den": 10, "shaded": 3}], {"k": "fractionbar", "den": 10, "shaded": 3}),
        ({"k": "fractionlines", "dens": [5, 15], "marks": ["2/5", "7/15"]}, {"k": "fractionlines", "dens": [5, 15], "marks": ["2/5", "7/15"]}),
        ([{"k": "fractionstrips", "dens": [1, 5, 9], "line": "4/5"}, {"k": "fractionbar", "den": 5, "shaded": 4}], {"k": "fractionbar", "den": 5, "shaded": 4}),
    ],
    "youdo": [
        ([{"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 1}}, {"k": "fractionbar", "den": 4, "shaded": 1}], {"k": "fractionbar", "den": 4, "shaded": 1}),
        ([{"k": "fractionstrips", "dens": [1, 3, 4], "line": "1/3"}, {"k": "fractionbar", "den": 4, "shaded": 1}], {"k": "fractionbar", "den": 4, "shaded": 1}),
        ([{"k": "fractionstrips", "dens": [1, 9], "line": "7/9"}, {"k": "fractionbar", "den": 9, "shaded": 7}], {"k": "fractionbar", "den": 9, "shaded": 7}),
        ([{"k": "fractionstrips", "dens": [1, 7, 10], "line": "4/7"}, {"k": "fractionbar", "den": 10, "shaded": 4}], {"k": "fractionbar", "den": 10, "shaded": 4}),
        ([{"k": "fractionstrips", "dens": [1, 3, 6], "line": "2/3"}, {"k": "fractionbar", "den": 3, "shaded": 2}], {"k": "fractionbar", "den": 3, "shaded": 2}),
        ([{"k": "fractionstrips", "dens": [1, 3, 12], "line": "2/3"}, {"k": "fractionbar", "den": 3, "shaded": 2}], {"k": "fractionbar", "den": 3, "shaded": 2}),
        ({"k": "fractionlines", "dens": [8, 11], "marks": ["3/8", "3/11"]}, {"k": "fractionlines", "dens": [8, 11], "marks": ["3/8", "3/11"]}),
        ([{"k": "fractionstrips", "dens": [1, 2, 10], "line": "1/2"}, {"k": "fractionlines", "dens": [2, 10], "marks": ["1/2", "7/10"]}], {"k": "numberline", "from": 0, "to": 1, "den": 2}),
    ],
    "exit": [
        ([{"k": "fractionstrips", "dens": [1, 4, 8], "line": "3/4"}, {"k": "fractionbar", "den": 4, "shaded": 3}], {"k": "fractionbar", "den": 4, "shaded": 3}),
        ([{"k": "fractionstrips", "dens": [1, 10], "line": "3/10"}, {"k": "fractionbar", "den": 10, "shaded": 3}], {"k": "fractionbar", "den": 10, "shaded": 3}),
    ],
})
# ---- end best tools ----
