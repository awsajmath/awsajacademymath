"""G5 · Multiply decimals by decimals (custom CCSS lesson, 5.NBT.B.7).
No White Rose step exists. Problems are written from the standard, its Essential Element and the idea of the
MW4K 'Multiplying Decimals with Models' sheet (reworded and redrawn). Pictures: 10 × 10 hundredths grids (one
tenths factor shaded blue as columns, the other yellow as rows, the overlap dark green = the product) and
×10 / ÷100 arrows that link a decimal product to a whole-number fact."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_problems import S
from defs._g4_fractions import row
from defs._g5_w09 import hgrid

L = dict(
    id="G5_Multiply_decimals_by_decimals", warm_h=30, check_h=44,
    tools=["grid", "pvchart", "flat", "counters"],
    grade="Grade 5",
    title="Multiply decimals by decimals",
    ican="I can multiply decimals using a hundredths grid and a whole-number fact: tenths × tenths = hundredths.",
    ccss="5.NBT.B.7",
    wrm="Custom CCSS lesson · #52",
    warm_domains=["Fractions", "Measurement", "Geometry", "Time"],
    warm=[
        dict(low=dict(q=f'<p class="big">¾ = {BOX} eighths</p>', a="6", slide="¾ = ___ eighths"),
             high=dict(q=f'<p class="big">⅔ = {BOX} twelfths</p>', a="8", slide="⅔ = ___ twelfths")),
        dict(low=dict(q=f'<p class="big">4 m = {BOX} cm</p>', a="400", slide="4 m = ___ cm"),
             high=dict(q=f'<p class="big">3 km 250 m = {BOX} m</p>', a="3,250", slide="3 km 250 m = ___ m")),
        dict(low=dict(q=f'Is a 120° angle acute, right or obtuse?{choices(["acute", "right", "obtuse"])}', a="obtuse (more than 90°)", slide="Is a 120° angle acute, right or obtuse?"),
             high=dict(q=f'Angles on a straight line add to 180°.<p class="big">65° + {BOX}° = 180°</p>', a="115°", slide="Angles on a straight line add to 180°. 65° + ___° = 180°")),
        dict(low=dict(q=f'<p class="big">3 hours = {BOX} minutes</p>', a="180", slide="3 hours = ___ minutes"),
             high=dict(q=f'<p class="frame">150 minutes = {SBOX} hours {SBOX} minutes</p>', a="2 hours 30 minutes", slide="150 minutes = ___ hours ___ minutes")),
    ],
    prereq=[
        dict(q=f'<p class="big">3 × 4 = {BOX}</p>', a="12", slide="3 × 4 = ___"),
        dict(q=f'<p class="frame">12 hundredths = {SBOX}</p>', a="0.12", slide="12 hundredths = ___"),
        dict(q=f'<p class="big">0.3 × 4 = {BOX}</p>', a="1.2", slide="0.3 × 4 = ___"),
    ],
    intro=dict(
        vocab=[("tenth", "0.1: one column of the grid"), ("hundredth", "0.01: one small square"),
               ("product", "the answer: the overlap")],
        svg=hgrid(cols=3, rows=4, top_lab="0.3", side_lab="0.4", cell=22),
        rule="The grid is 1 whole. Shade one decimal as columns and one as rows. The overlap is the product: tenths × tenths = hundredths.",
        stem="___ tenths × ___ tenths = ___ hundredths, so ___ × ___ = ___.",
    ),
    ido=[
        dict(prompt="Use the grid to find 0.3 × 0.4.",
             svg=hgrid(cols=3, rows=4, top_lab="0.3", side_lab="0.4", write=True),
             work=S("3 tenths × 4 tenths = □ hundredths", "0.3 × 0.4 = □"), a="12 hundredths. 0.3 × 0.4 = 0.12.",
             notes="DO: “The whole grid is 1.” Shade 3 columns blue: “0.3.” Shade 4 rows yellow: “0.4.” Point to the green overlap: “0.3 of 0.4. Count: 12 small squares, 12 hundredths.” Write 0.12. “The product is smaller than both: we took part of a part.”"),
        dict(prompt="Use the grid to find 0.5 × 0.7.",
             svg=hgrid(cols=5, rows=7, top_lab="0.5", side_lab="0.7", write=True),
             work=S("5 × 7 = □", "0.5 × 0.7 = □"), a="35. 0.5 × 0.7 = 0.35.",
             notes="THINK ALOUD: “5 columns, 7 rows. The overlap is 5 by 7: 35 squares, 35 hundredths.” Link: “5 × 7 = 35. Tenths × tenths gives hundredths: 0.35.”"),
        dict(prompt="Use a whole-number fact: 1.2 × 0.3",
             work=S("12 × 3 = □", "12 tenths × 3 tenths = □ hundredths", "1.2 × 0.3 = □"), a="36. 1.2 × 0.3 = 0.36.",
             notes="SAY: “1.2 is 12 tenths. 0.3 is 3 tenths. 12 × 3 = 36. Tenths × tenths = hundredths: 36 hundredths = 0.36.” Estimate: “1.2 × 0.3 is about 1 × 0.3 = 0.3. 0.36 is close.”"),
    ],
    wedo=[
        dict(prompt="Shade 6 columns blue and 4 rows yellow. What is 0.6 × 0.4?",
             svg=hgrid(write=True),
             work=S("0.6 × 0.4 = □"), a="0.24",
             notes="Partners shade. ASK: “How many squares in the overlap?” 24. “24 hundredths: 0.24.”"),
        dict(prompt="Use a whole-number fact.",
             work=S("2 × 9 = □", "0.2 × 0.9 = □"), a="18. 0.18.",
             notes="ASK: “2 tenths × 9 tenths = ?” 18 hundredths. Partners say the stem: “2 tenths × 9 tenths = 18 hundredths.”"),
        dict(prompt="Work out 2.4 × 0.2. Estimate first.",
             work=S("Estimate: 2 × 0.2 = □", "24 × 2 = □", "2.4 × 0.2 = □"), a="0.4. 48. 0.48.",
             notes="ASK: “24 tenths × 2 tenths = ?” 48 hundredths = 0.48. “Is 0.48 close to our estimate 0.4? Yes.”"),
        dict(prompt="Apples cost $1.20 a pound. Majid buys 2.5 pounds. How much does Majid pay?",
             work=S("12 × 25 = □", "$1.20 × 2.5 = $□"), a="300. $3.00.",
             notes="SAY: “1.2 × 2.5: 12 × 25 = 300 hundredths = 3.00.” Estimate: “about $1 × 2.5 = $2.50, a bit more.” Write money with 2 places: $3.00."),
    ],
    youdo=[
        dict(stars=1, prompt="Use the grid. 0.2 × 0.3 = ?",
             svg=hgrid(cols=2, rows=3, top_lab="0.2", side_lab="0.3"),
             work=S("0.2 × 0.3 = □"), a="0.06"),
        dict(stars=1, prompt="Use the grid. 0.4 × 0.7 = ?",
             svg=hgrid(cols=4, rows=7, top_lab="0.4", side_lab="0.7"),
             work=S("0.4 × 0.7 = □"), a="0.28"),
        dict(stars=1, prompt="Complete.",
             work=S("3 × 3 = □ &nbsp;&nbsp; 0.3 × 0.3 = □", "1 × 1 = □ &nbsp;&nbsp; 0.1 × 0.1 = □"), a="9, 0.09. 1, 0.01."),
        dict(stars=2, prompt="Shade the grid. 0.8 × 0.5 = ?",
             svg=hgrid(write=True), work=S("0.8 × 0.5 = □"), a="0.40 = 0.4"),
        dict(stars=2, prompt="Work out 1.3 × 0.2.",
             work=S("13 × 2 = □", "1.3 × 0.2 = □"), a="26. 0.26."),
        dict(stars=2, prompt="Work out 3.5 × 0.4.",
             work=S("35 × 4 = □", "3.5 × 0.4 = □"), a="140. 1.40 = 1.4."),
        dict(stars=3, prompt="Khadija says: “0.3 × 0.2 = 0.6.” Is Khadija correct? Explain.",
             work=yes_no() + lines(2), a="No. 3 tenths × 2 tenths = 6 hundredths = 0.06. The answer must be smaller than 0.2."),
        dict(stars=3, prompt="Ribbon costs $2.40 a yard. Esraa buys 1.5 yards. How much does Esraa pay?",
             work=S("24 × 15 = □", "$2.40 × 1.5 = $□"), a="360. $3.60."),
    ],
    exit=[
        dict(wide=True, prompt="Work out 0.6 × 0.3. Use a grid or a fact.",
             svg=hgrid(write=True, cell=18), work=S("0.6 × 0.3 = □"), a="0.18"),
        dict(wide=True, prompt="Work out 1.4 × 0.2.",
             work=S("14 × 2 = □", "1.4 × 0.2 = □"), a="28. 0.28."),
    ],
)

# ---------- Awsaj custom guide (Guide D format), keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 5.NBT.B.7"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Multiply two decimals with a hundredths grid (one factor as columns, one as rows, the overlap is the product), then with a whole-number fact: tenths × tenths = hundredths. “___ tenths × ___ tenths = ___ hundredths.”</p>
<div class="dnm"><b>Do not miss:</b> tenths × tenths gives HUNDREDTHS (0.3 × 0.2 = 0.06, not 0.6). Multiplying two numbers less than 1 gives a smaller answer.</div>
<h4>Key model</h4><p>The 10 × 10 grid = 1 whole; columns = tenths; the green overlap = the product. Then the whole-number fact and ÷ 100.</p>
<h4>Avoid</h4><p>“Count the decimal places” as a trick before the grid makes sense. Estimating is the check.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, measurement, geometry, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>3 × 4 = 12.</li><li>12 hundredths = 0.12.</li><li>0.3 × 4 = 1.2.</li></ul>
<div class="dnm"><b>Gate:</b> students must write hundredths as a decimal. If not, shade 12 squares of a grid and say “12 hundredths, 0.12” first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>tenth</b> = 0.1, one column</li><li><b>hundredth</b> = 0.01, one small square</li><li><b>product</b> = the answer to ×, the overlap</li></ul>
<h4>Routine</h4><p>Estimate → shade columns → shade rows → count the overlap in hundredths → write the decimal → check with the estimate.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>0.3 × 0.4 on the grid: 12 hundredths.</li><li>0.5 × 0.7: link to 5 × 7 = 35.</li><li>1.2 × 0.3: 12 × 3 = 36, then hundredths: 0.36.</li></ol>
<h4>Watch for</h4><ul><li><b>0.3 × 0.4 = 1.2 or 0.12 read as 0.012:</b> “Count the overlap squares. Each is 0.01.”</li><li><b>Counts all shaded squares:</b> “Only the green overlap.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A shades or says the whole-number fact. Partner B says “___ tenths × ___ tenths = ___ hundredths.” Swap.</p>
<h4>Watch for</h4><ul><li><b>0.2 × 0.9 = 1.8:</b> “Tenths × tenths = hundredths.”</li><li><b>Money:</b> write 2 places: $3.00.</li></ul>
<h4>If stuck</h4><p>Back to the grid. Forced choice: “Is the answer more or less than 0.9?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Hundredths grids and colored pencils on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: the grid problems and tenths × tenths facts. Leave ★★★ until those are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>0.6 × 0.3 = 0.18. Shows: tenths × tenths = hundredths.</li><li>1.4 × 0.2 = 0.28. Shows: uses a whole-number fact and place value.</li></ul>
<h4>Show call</h4><p>A student writes 0.4 × 0.2 = 0.8. “Shade it. How many squares? Is 0.8 smaller than 0.2?” (0.08)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ tenths × ___ tenths = ___ hundredths.” “My estimate is ___, so my answer makes sense.”</p><h4>Support</h4><p>Hundredths grids, colored pencils, a place value chart.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow fraction strips and a clock.")
for p, g in zip(L["prereq"], [
    _gd(point="Recall the whole-number fact.", say="“3 × 4?”",
        ell="Frame: “3 times 4 is 12.”", tier2="Draw a 3 by 4 array.",
        watch="Writing 7 (adding). “Times, not plus.”",
        stuck="Gate: if facts are slow, give a times table square."),
    _gd(point="Hundredths as a decimal.", say="“12 hundredths: 0 ones, 1 tenth, 2 hundredths.”",
        ell="Frame: “12 hundredths is zero point one two.”", tier2="Shade 12 squares on a grid.",
        watch="Writing 0.012 or 1.2. “Hundredths: two places after the point.”"),
    _gd(point="Tenths × a whole number.", say="“3 tenths, 4 times.”",
        ell="Frame: “4 lots of 0.3 is 1.2.”", tier2="Tenths counters: 4 groups of 3.",
        watch="Writing 0.12. “12 tenths = 1.2.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="The grid is 1 whole. The overlap of the columns and rows is the product, in hundredths.",
                       ell="Pre-teach 3 words: tenth, hundredth, product. Point to a column, a square, the overlap.",
                       student="“___ tenths × ___ tenths = ___ hundredths.” Rehearse: choral, partner, on your own.",
                       tier2="EE access: use the grid only; count squares; give the factors already shaded.")
for p, g in zip(L["ido"], [
    _gd(point="0.3 × 0.4: the overlap is 12 hundredths.", say="“0.3 of 0.4. Count the green squares.”",
        student="“3 tenths × 4 tenths = 12 hundredths, so 0.3 × 0.4 = 0.12.”",
        steps="1. Shade 3 columns. 2. Shade 4 rows. 3. Count the overlap: 12. 4. Write 0.12.",
        ell="Point and say “columns”, “rows”, “overlap”.", tier2="Real grid and two colors.",
        watch="Writing 1.2 or 0.7. “Count the green squares: each is one hundredth.”"),
    _gd(point="Link the grid to 5 × 7 = 35.", say="“The overlap is 5 by 7.”",
        student="“5 tenths × 7 tenths = 35 hundredths.”",
        steps="1. 5 columns, 7 rows. 2. Overlap 5 × 7 = 35. 3. 35 hundredths = 0.35.",
        ell="Teach “overlap” with two crossed hands.", tier2="Count the overlap in rows of 5.",
        watch="Counting all shaded squares (85 or so). “Only the green.”"),
    _gd(point="Whole-number fact, then hundredths.", say="“12 tenths × 3 tenths = 36 hundredths.”",
        student="“1.2 × 0.3 = 0.36 because 12 × 3 = 36.”",
        steps="1. Estimate: about 0.3. 2. 12 × 3 = 36. 3. Tenths × tenths: hundredths. 4. 0.36.",
        ell="Point to each line and say “tenths”, “hundredths”.", tier2="Place value chart: put 36, slide the digits 2 places right.",
        watch="Writing 3.6. “Check the estimate: about 0.3.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Shade and count: 0.24.", say="“How many squares are in both colors?”",
        ell="Frame: “The overlap is 24 hundredths.”", tier2="Give the grid with columns shaded.",
        watch="Shading 6 rows instead of 6 columns. “Columns go up and down.”"),
    _gd(point="2 tenths × 9 tenths = 18 hundredths.", say="“Is the answer more or less than 0.9?”",
        ell="Partners say the stem together.", tier2="Grid: shade 2 columns, 9 rows.",
        watch="Writing 1.8. “Tenths × tenths = hundredths: 0.18.”"),
    _gd(point="Estimate, fact, place value: 0.48.", say="“24 tenths × 2 tenths = ?”",
        ell="Teach “estimate” = about.", tier2="Give the estimate; students do the fact.",
        watch="Writing 4.8. “Our estimate was 0.4. Is 4.8 close?”"),
    _gd(point="Money: 12 × 25 = 300, so $3.00.", say="“About $1 × 2.5. A bit more.”",
        ell="Teach “a pound” (weight) and “per pound”.", tier2="Add: $1.20 + $1.20 + $0.60.",
        watch="Writing $30.00 or $0.30. “Check: about $2.50.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Count the overlap: 6 hundredths.",
        steps="1. Find the green squares. 2. Count them: 6. 3. Write 0.06.",
        tell="“Count only the green squares. Each one is 0.01.”",
        ell="Frame: “2 tenths × 3 tenths = 6 hundredths.”", tier2="Point and count each green square.",
        watch="Writing 0.6. “6 squares are 6 hundredths: 0.06.”"),
    _gd(point="Count the overlap: 28 hundredths.",
        steps="1. The overlap is 4 by 7. 2. 4 × 7 = 28. 3. Write 0.28.",
        tell="“Use 4 × 7 to count the green fast.”",
        ell="Frame: “4 tenths × 7 tenths = 28 hundredths.”", tier2="Count the green in rows of 4.",
        watch="Writing 2.8. “Is 2.8 smaller than 0.7? It must be.”"),
    _gd(point="Tenths × tenths = hundredths.",
        steps="1. Do the whole fact. 2. Tenths × tenths: hundredths. 3. Write with 2 places.",
        tell="“Look out: 0.3 × 0.3 is 9 hundredths, so 0.09.”",
        ell="Frame: “3 tenths × 3 tenths = 9 hundredths.”", tier2="Shade 0.3 × 0.3 on a grid.",
        watch="Writing 0.9. “Hundredths need two places: 0.09.”"),
    _gd(point="★★ Shade 8 columns, 5 rows: 40 hundredths.",
        steps="1. Shade 8 columns blue. 2. Shade 5 rows yellow. 3. Count the overlap: 40. 4. 0.40 = 0.4.",
        tell="“Columns first, then rows. 0.40 and 0.4 are the same.”",
        ell="Say “columns” and “rows” with arm gestures.", tier2="Give the grid with columns shaded.",
        watch="Writing 4.0. “Is the answer less than 1? It must be.”"),
    _gd(point="★★ 13 × 2 = 26, so 0.26.",
        steps="1. Estimate: about 1 × 0.2 = 0.2. 2. 13 × 2 = 26. 3. Hundredths: 0.26.",
        tell="“Estimate first. Your answer should be near 0.2.”",
        ell="Frame: “13 tenths × 2 tenths = 26 hundredths.”", tier2="Place value chart for 26 hundredths.",
        watch="Writing 2.6. “Is 2.6 near 0.2?”"),
    _gd(point="★★ 35 × 4 = 140, so 1.40.",
        steps="1. Estimate: about 4 × 0.4 = 1.6. 2. 35 × 4 = 140. 3. 140 hundredths = 1.4.",
        tell="“140 hundredths is 1 whole and 40 hundredths.”",
        ell="Frame: “35 tenths × 4 tenths = 140 hundredths.”", tier2="Give 35 × 4 = 140; students place the point.",
        watch="Writing 14 or 0.14. “Check the estimate: between 1 and 2.”"),
    _gd(point="★★★ Khadija forgot that tenths × tenths = hundredths.",
        steps="1. Shade 0.3 × 0.2. 2. Count: 6 squares. 3. 0.06, not 0.6.",
        tell="“The product must be smaller than both 0.3 and 0.2.”",
        ell="Frame: “Khadija is not correct because ___.”", tier2="Use a grid to show it.",
        watch="Agreeing with Khadija. “Is 0.6 smaller than 0.2?”", reveals="Understands the size of a decimal product. Skip if overloaded."),
    _gd(point="★★★ Money: 24 × 15 = 360, so $3.60.",
        steps="1. Estimate: about $2.40 + $1.20 = $3.60. 2. 24 × 15 = 360. 3. $3.60.",
        tell="“1.5 yards is 1 yard and half a yard.”",
        ell="Teach “yard” and “per yard”.", tier2="Add $2.40 and half of $2.40.",
        watch="Writing $36.00. “Does 1.5 yards cost $36?”", reveals="Applies decimal × decimal to money. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="0.6 × 0.3 = 0.18.", reveals="Knows tenths × tenths = hundredths.",
        ell="Read it aloud. Point to the grid.", tier2="Grid allowed. No other help.",
        watch="Writing 1.8. Note it: re-teach counting the overlap."),
    _gd(point="14 × 2 = 28, so 0.28.", reveals="Uses a fact and place value.",
        ell="Read it aloud.", tier2="Allow a place value chart.",
        watch="Writing 2.8. Note it: re-teach estimating first."),
]): p["guide"] = g


# ---------- Upgrade (year batch yb25, 24 Nov rules): 4 spaced warm-up boxes, student lines, Qatari money (QR, not
# US money), test formats (true or false, multiple choice), a multi-step money problem with grid paper beside it.
from defs._yb25 import up, mc, tf_rows, split_frames
FR = lambda t: f'<p class="frame">{t}</p>'
NW = lambda t: f'<span style="white-space:nowrap">{t}</span>'
L["wedo"][3] = dict(prompt="Dates cost QR 1.20 for 1 kg. Majid buys 2.5 kg. How much does Majid pay?",
                    work=FR(f"12 × 25 = {BOX}") + FR(f"1.20 × 2.5 = {NW('QR ' + BOX)}"), a="300. QR 3.00",
                    notes="ASK: “Estimate: about QR 1 × 2.5 = QR 2.50, a bit more.” Whole-number fact: 12 × 25 = 300. “1.2 is 12 tenths and 2.5 is 25 tenths. Tenths × tenths = hundredths: 300 hundredths = 3.00, so QR 3.00.” Write money with 2 places.",
                    guide=_gd(point="Money: 12 × 25 = 300, so 1.20 × 2.5 = 3.00: QR 3.00.",
                              say="“About QR 1 × 2.5. A bit more.”", ell="Teach “for 1 kg” = the price of 1 kilogram. Frame: “Majid pays QR ___.”",
                              tier2="Add: QR 1.20 + QR 1.20 + QR 0.60 (half of 1.20).",
                              watch="Writing QR 30.00 or QR 0.30. Response: “Check: about QR 2.50.”"))
L["youdo"][2] = dict(stars=1, wide=True, prompt="Circle True or False.",
                     work=tf_rows("0.3 × 0.3 = 0.9", "0.1 × 0.1 = 0.01", "0.5 × 0.4 = 0.2"),
                     a="False (0.09), True, True (20 hundredths = 0.2)",
                     guide=_gd(point="★ True or false: tenths × tenths = hundredths, so the product has 2 decimal places.",
                               steps="1. Multiply the digits: 3 × 3 = 9. 2. Tenths × tenths = hundredths: 0.09. 3. Compare. 4. Circle.",
                               tell="“The answer is smaller than both numbers.”",
                               ell="Frame: “3 tenths × 3 tenths = ___ hundredths.”", tier2="Shade a 10 × 10 grid for 0.3 × 0.3.",
                               watch="Circling True for 0.3 × 0.3 = 0.9. Response: “Tenths × tenths: tenths or hundredths?”"))
L["youdo"][5] = dict(stars=2, prompt="Find 3.5 × 0.4. Circle the answer.", work=mc(["14", "1.4", "0.14", "140"]), a="b) 1.4 (35 × 4 = 140, 1.40)",
                     guide=_gd(point="★★ Use the fact 35 × 4 = 140; 35 tenths × 4 tenths = 140 hundredths = 1.40 = 1.4. Estimate: 3.5 × 0.4 is a bit more than 1.",
                               steps="1. 35 × 4 = 140. 2. Tenths × tenths = hundredths: 140 hundredths = 1.40. 3. Estimate: about 4 × 0.4 = 1.6. 4. Circle b) 1.4.",
                               tell="“Estimate first. Which choice is close?”", ell="Read the choices aloud. Frame: “3.5 × 0.4 = ___.”",
                               tier2="Allow a multiplication chart for 35 × 4.",
                               watch="Circling 0.14. Response: “140 hundredths is more than 1. Check the estimate: about 1.6.”"))
L["youdo"][7] = dict(stars=3, prompt="Ribbon costs QR 2.40 for 1 m. Esraa buys 1.5 m. She pays with QR 5. How much change does she get?",
                     work=FR(f"Cost: {NW('QR ' + BOX)}") + FR(f"Change: {NW('QR ' + BOX)}"), multistep=True,
                     a="2.40 × 1.5 = QR 3.60. 5 − 3.60 = QR 1.40 change",
                     guide=_gd(point="★★★ Two steps: multiply to find the cost (24 × 15 = 360, so QR 3.60), then subtract for the change: QR 1.40.",
                               steps="1. 24 × 15 = 360. 2. Tenths × tenths = hundredths: 360 hundredths = 3.60. 3. 5 − 3.60 = 1.40. 4. QR 1.40.",
                               tell="“2 steps: find the cost first. Then the change.”",
                               ell="Teach “change” = money back. Frame: “Esraa gets QR ___ back.”",
                               tier2="Step 1 with the fact 24 × 15. Step 2 with play coins.",
                               watch="Stopping at QR 3.60. Response: “That is the cost. What does she get back?”",
                               reveals="Multi-step money problem with decimal × decimal."))
L["guide"]["We Do"] = L["guide"]["We Do"].replace("<li><b>Money:</b> write 2 places: $3.00.</li>", "<li><b>Money:</b> write 2 places: QR 3.00.</li>")
up(L,
   warm4=[
       dict(q='<p class="big">6 × 7 =</p>', a="42", slide="6 × 7 = ___", strand="Multiply", when="fluency", calc=True),
       dict(q=f'Write &lt;, &gt; or =.<p class="big">0.8 {BOX} 0.75</p>', a=">", slide="0.8 ___ 0.75", strand="Decimals", when="last week", calc=False),
       dict(q='<p class="big">2,345 × 6 =</p>', a="14,070", slide="2,345 × 6 = ___", strand="Multiply", when="last month", calc=True),
       dict(q=f'A rectangle is 8 m long and 6 m wide. Find the area.<p class="frame">{BOX} m²</p>', a="48 m²",
            slide="A rectangle is 8 m long and 6 m wide. Find the area.", strand="Measurement", when="last term"),
   ],
   student_intro="In this lesson we will multiply a decimal by a decimal. Tenths × tenths make hundredths.",
   strands=["multiply facts", "decimals", "multiply", "measurement"],
   tier2="Read each box aloud. Allow a multiplication chart and grid paper; draw the rectangle for box 4.",
   learn_intro="In this part we learn 3 words: tenth, hundredth and product.",
   prereq=["In this problem we recall a multiplication fact.", "In this problem we write hundredths as a decimal.",
           "In this problem we multiply tenths by a whole number."],
   ido=["In this problem we find 0.3 × 0.4 on a grid.", "In this problem we find 0.5 × 0.7 on a grid.",
        "In this problem we use a whole-number fact for 1.2 × 0.3."],
   wedo=["In this problem we shade a grid for 0.6 × 0.4.", "In this problem we use 2 × 9 to find 0.2 × 0.9.",
         "In this problem we estimate, then find 2.4 × 0.2.", "In this problem we find how much Majid pays for dates."],
   youdo=["In this problem we find 0.2 × 0.3 on a grid.", "In this problem we find 0.4 × 0.7 on a grid.",
          "In this problem we decide true or false.", "In this problem we shade a grid for 0.8 × 0.5.",
          "In this problem we use 13 × 2 to find 1.3 × 0.2.", "In this problem we choose the answer to 3.5 × 0.4.",
          "In this problem we check what Khadija says.", "In this problem we find Esraa's change."],
   exit=["In this problem we find 0.6 × 0.3.", "In this problem we find 1.4 × 0.2."])
split_frames(L)
# page cap (G5: 5): each hundredths grid fills half a page, so one grid problem per part is kept;
# the exit is answered with a grid OR a fact (no printed grid).
L["ido"].pop(1)                    # 0.5 × 0.7: same model as 0.3 × 0.4
L["youdo"].pop(3)                  # shade 0.8 × 0.5: same model as You Do 1 and 2
L["exit"][0].pop("svg", None)
L["exit"][0]["prompt"] = "Find 0.6 × 0.3. Use a fact."
L["exit"][0]["work"] = FR(f"6 × 3 = {BOX}") + FR(f"0.6 × 0.3 = {BOX}")
L["wedo"][2]["work"] = FR("Estimate:") + FR(f"2 × 0.2 = {BOX}") + FR(f"24 × 2 = {BOX}") + FR(f"2.4 × 0.2 = {BOX}")
L["wedo"][0]["svg"] = L["wedo"][0]["svg"].replace('<svg ', '<svg data-cell="0" ', 1) if 'data-cell' not in L["wedo"][0]["svg"][:200] else L["wedo"][0]["svg"]
L["wedo"].pop(1)                   # 0.2 × 0.9 by a fact: the same move as I Do 2 (1.2 × 0.3) and We Do 3 (2.4 × 0.2)
L["youdo"].pop(1)                  # 0.4 × 0.7 grid: You Do 1 (0.2 × 0.3) keeps the grid model
# the true or false item goes first so the grid problem can move to Extra Practice when the sheet is full
_tf = next(i for i, p in enumerate(L["youdo"]) if "True or False" in p.get("prompt", ""))
L["youdo"].insert(0, L["youdo"].pop(_tf))
L["wedo"].pop(0)                   # shading 0.6 × 0.4: the grid model stays in I Do 1 and You Do 2
L["guide"]["I Do"] = L["guide"]["I Do"].replace("<li>0.5 × 0.7: link to 5 × 7 = 35.</li>", "")
L["guide"]["We Do"] = L["guide"]["We Do"].replace("<li><b>0.2 × 0.9 = 1.8:</b>", "<li><b>2.4 × 0.2 = 4.8:</b>").replace("less than 0.9?", "less than 2.4?")

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False


# ---------- 26 Nov (qw7): visual / concrete support card on every problem + warm-up guides (def-only) ----------
from lessons import _gd as _gd_s


def _S(concrete, visual, say, tools, ideas=None, pt=None):
    """pt: the problem's own tools (pre-loaded), added in front of the note when the note has none."""
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    if pt: d["_pt"] = pt
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            pt = s.pop("_pt", None)
            top = _gd_s(tools=pt) if pt and "gtools" not in str(g) else ""
            ng = type(g)(top + g + _gd_s(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


DG = lambda a, b=0: {"k": "decimalgrid", "shaded": a, **({"shaded2": b} if b else {})}
AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
PV = lambda d: {"k": "pvchart", "cols": ["O", "t", "h"], "digits": d}
COL = lambda a, b: {"k": "column", "op": "×", "a": a, "b": b}
_add_support(L, {
    "prereq": [
        _S(["Make 3 rows of 4 counters.", "Count: 12."], ["Draw an array 3 by 4.", "Count in 4s: 4, 8, 12."], "“3 × 4 is 3 equal rows of 4.”", [AR(3, 4)], pt=[AR(3, 4)]),
        _S(["Take a hundred flat (1 whole).", "Put 12 small cubes on it: 12 hundredths.", "1 ten stick and 2 cubes: 1 tenth, 2 hundredths."],
           ["Shade 12 squares on a hundred grid.", "Write 0.12 on a chart: O 0, t 1, h 2."], "“Each small square is 1 hundredth.”", [DG(12), PV("0.12")], pt=[DG(12), PV("0.12")]),
        _S(["Make 4 groups of 3 tenth sticks.", "Count the tenths: 12.", "10 tenths make 1 whole: 1.2."], ["Number line 0 to 2 in tenths.", "4 jumps of 0.3: 0.3, 0.6, 0.9, 1.2."],
           "“4 lots of 3 tenths is 12 tenths: 1.2.”", [{"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 1, 2], "jumps": [[0, 0.3, "0.3"], [0.3, 0.6, "0.3"], [0.6, 0.9, "0.3"], [0.9, 1.2, "0.3"]]}],
           pt=[{"k": "pvchart", "cols": ["O", "t"], "digits": "1.2"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 0.3, "total": "?", "answer": 1.2}]),
    ],
    "ido": [
        _S(["Lay a clear 10 by 10 grid on paper: 1 whole.", "Cover 3 columns with blue strips: 0.3.", "Cover 4 rows with yellow strips: 0.4. Count the overlap: 12."],
           ["Draw the grid. Shade 3 columns, then 4 rows.", "The green overlap is 12 hundredths: 0.12."], "“0.3 of 0.4 is part of a part, so it is small: 12 hundredths.”",
           [DG(30, 40), AR(3, 4)], pt=[DG(30, 40), AR(3, 4)]),
        _S(["Show 1.2 as 12 tenth sticks.", "Take 3 tenths of each: think 12 × 3 = 36.", "Tenths of tenths are hundredths: 36 hundredths."],
           ["Area model: 1.2 by 0.3 on grid paper (1 whole and 2 tenths across).", "Count the small squares: 36 hundredths = 0.36."],
           "“12 tenths × 3 tenths = 36 hundredths.”", [AR(3, 12), PV("0.36")], pt=[COL(12, 3), PV("0.36")]),
    ],
    "wedo": [
        _S(["Estimate: 2 × 0.2 = 0.4.", "Think 24 × 2 = 48.", "24 tenths × 2 tenths = 48 hundredths: 0.48."],
           ["Area model: 2.4 across, 0.2 down, on grid paper.", "Count the small squares: 48 hundredths."], "“Our estimate was 0.4. 0.48 is close.”",
           [AR(2, 24), PV("0.48")], pt=[COL(24, 2), PV("0.48")]),
        _S(["Put QR 1.20 in coins for each kg: 2 kg is QR 2.40.", "Half a kg is half of QR 1.20: QR 0.60.", "QR 2.40 + QR 0.60 = QR 3.00."],
           ["Bar model: 2.5 bars of QR 1.20.", "1.20 + 1.20 + 0.60 = 3.00."], "“2.5 kg is 2 kg and half a kg.”",
           [{"k": "coins", "bills": [1, 1], "coins": [50, 50], "price": "QR 3.00"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [1.2, 1.2, 0.6], "unit": "QR", "answer": 3}],
           pt=[COL(12, 25), {"k": "coins", "bills": [1], "coins": [10, 10], "price": "QR 1.20"}]),
    ],
    "youdo": [
        _S(["Line 1: shade 3 columns and 3 rows on a hundred grid. Count: 9 squares.", "Line 2: 1 column and 1 row: 1 square.", "Line 3: 5 columns and 4 rows: 20 squares."],
           ["Draw 3 small grids, one for each line.", "Write the overlap as hundredths."], "“Tenths × tenths = hundredths. The answer is smaller than both.”",
           [DG(30, 30), DG(10, 10), DG(50, 40)], pt=[DG(30, 30), DG(50, 40)]),
        _S(["Cover 2 columns blue and 3 rows yellow on a hundred grid.", "Count the green overlap: 6."], ["Shade the grid: 2 columns, 3 rows.", "6 hundredths: 0.06."],
           "“6 small squares are 6 hundredths.”", [DG(20, 30), AR(2, 3)], pt=[DG(20, 30)]),
        _S(["Estimate: about 1 × 0.2 = 0.2.", "Think 13 × 2 = 26.", "13 tenths × 2 tenths = 26 hundredths."],
           ["Area model: 1.3 across, 0.2 down.", "26 small squares: 0.26."], "“Tenths × tenths = hundredths: 0.26.”", [AR(2, 13), PV("0.26")], pt=[COL(13, 2), PV("0.26")]),
        _S(["Estimate: about 4 × 0.4 = 1.6.", "Think 35 × 4 = 140.", "140 hundredths = 1 whole and 40 hundredths: 1.4."],
           ["Area model: 3.5 across, 0.4 down.", "Count: 140 hundredths. Circle 1.4."], "“Which choice is close to 1.6? 1.4.”", [AR(4, 35), PV("1.40")], pt=[COL(35, 4), PV("1.40")]),
        _S(["Shade 3 columns and 2 rows on a hundred grid.", "Count the overlap: 6 squares.", "6 hundredths is 0.06, not 0.6."],
           ["Draw the grid and the overlap.", "0.6 would be 60 squares: too many."], "“The product is smaller than 0.2, so 0.6 cannot be right.”",
           [DG(30, 20), DG(6)], pt=[DG(30, 20)]),
        _S(["Put QR 2.40 for 1 m, then half of it (QR 1.20) for half a meter.", "Cost: QR 3.60.", "From QR 5, count on from QR 3.60 to QR 5: QR 1.40."],
           ["Bar model: 2.40 + 1.20 = 3.60.", "Bar model: whole 5, parts 3.60 and ?: 1.40."], "“First the cost. Then the change from QR 5.”",
           [{"k": "barmodel", "mode": "partwhole", "whole": 5, "parts": [3.6, "?"], "unit": "QR", "answer": 1.4}, {"k": "coins", "bills": [5], "price": "QR 3.60"}],
           pt=[COL(24, 15), {"k": "column", "op": "-", "a": "5.00", "b": "3.60"}]),
    ],
    "exit": [
        _S(["Shade 6 columns and 3 rows on a hundred grid.", "Count the overlap: 18."], ["Think 6 × 3 = 18.", "18 hundredths: 0.18."], "“6 tenths × 3 tenths = 18 hundredths.”",
           [DG(60, 30), AR(3, 6)], pt=[DG(60, 30)]),
        _S(["Estimate: about 1 × 0.2 = 0.2.", "Think 14 × 2 = 28: 28 hundredths."], ["Area model: 1.4 across, 0.2 down.", "28 small squares: 0.28."],
           "“14 tenths × 2 tenths = 28 hundredths.”", [AR(2, 14), PV("0.28")], pt=[COL(14, 2), PV("0.28")]),
    ],
})

L["warm4_guides"] = [
    _gd_s(intro="In this box we multiply 6 × 7.", steps=["Think 5 × 7 = 35.", "Add one more 7: 42.", "Write 42."],
          point="6 groups of 7 is 5 groups of 7 and 1 more group.", ell="Frame: “6 times 7 is ___.”", tier2="Multiplication chart: column 7, row 6.",
          watch="Writing 48 or 36. Response: “5 sevens is 35. Add one 7.”", tools=[{"k": "multchart", "col": 7, "hit": [6, 7]}, AR(6, 7)],
          support=_S(["Make 6 rows of 7 counters.", "Count 5 rows (35) and 1 more row: 42."], ["Draw an array 6 by 7.", "Split it into 5 rows and 1 row."],
                     "“6 × 7 is 6 equal rows of 7.”", [AR(6, 7)])),
    _gd_s(intro="In this box we compare 0.8 and 0.75.", steps=["Write 0.8 as 0.80.", "Compare tenths: 8 and 7.", "8 tenths is more: write >."],
          point="We compare the biggest place first: 8 tenths is more than 7 tenths.", ell="Frame: “0.8 is greater than 0.75.”", tier2="Decimal grid: 80 and 75 hundredths.",
          watch="Writing < because 75 is more than 8. Response: “Compare the tenths first.”", tools=[DG(80), DG(75)],
          support=_S(["Show 0.8 and 0.75 with place value counters.", "Line up the tenths: 8 and 7."], ["Shade 0.8 and 0.75 on two hundred grids.", "0.8 covers more squares."],
                     "“0.8 is 80 hundredths. 80 is more than 75.”", [PV("0.80"), PV("0.75")])),
    _gd_s(intro="In this box we multiply 2,345 × 6.", steps=["5 × 6 = 30: write 0, exchange 3 tens.", "4 tens × 6 = 24 tens, + 3 = 27: write 7, exchange 2.", "3 hundreds × 6 = 18, + 2 = 20: write 0, exchange 2.", "2 thousands × 6 = 12, + 2 = 14: write 14,070."],
          point="We multiply each place by 6 and exchange 10 of a place for 1 of the next.", ell="Frame: “2,345 times 6 is ___.”", tier2="Place value counters: 6 rows of 2,345.",
          watch="Forgetting the exchanged digits. Response: “Write the exchange small, then add it.”", tools=[COL("2,345", 6), {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2345}],
          support=_S(["Show 2,345 with place value counters, 6 times.", "Count each column; exchange groups of 10."], ["Area model: 2,000 + 300 + 40 + 5 by 6.", "12,000 + 1,800 + 240 + 30 = 14,070."],
                     "“6 groups of 2,345: each place times 6.”", [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 14070}, COL("2,345", 6)])),
    _gd_s(intro="In this box we find the area of a rectangle 8 m by 6 m.", steps=["Area = length × width.", "8 × 6 = 48.", "Write 48 m²."],
          point="Area counts the squares inside: 6 rows of 8 squares.", ell="Frame: “The area is ___ square meters.”", tier2="Grid paper: draw 8 by 6 and count.",
          watch="Writing 28 m (the perimeter). Response: “Area is the squares inside.”", tools=[AR(6, 8), {"k": "grid", "cols": 8, "rows": 6}],
          support=_S(["Cover a rectangle with square tiles: 6 rows of 8.", "Count the tiles: 48."], ["Draw it on grid paper.", "Count in 8s: 8, 16 ... 48."],
                     "“Area is how many squares cover the shape.”", [{"k": "grid", "cols": 8, "rows": 6}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# decimalgrid areamodel array pvchart column (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [6, 7]}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "areamodel", "a": 6, "b": 7, "split": [[6], [5, 2]]}],
        [{"k": "decimalgrid", "shaded": 80}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.80"}, {"k": "thousandgrid", "shaded": 800}],
        [{"k": "column", "op": "×", "a": "2,345", "b": 6}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2345}, {"k": "base10", "a": 2345, "op": "show"}],
        [{"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "grid", "cols": 8, "rows": 6}, {"k": "multchart", "col": 8, "hit": [6, 8]}],
    ],
    "prereq": [
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "pvchart", "digits": "3", "cols": ["O"]}, {"k": "column", "op": "x", "a": "3", "b": "4", "mode": "steps"}],
        [{"k": "decimalgrid", "shaded": 12}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.12"}, {"k": "thousandgrid", "shaded": 120}],
        [{"k": "pvchart", "cols": ["O", "t"], "digits": "1.2"}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 0.3, "total": "?", "answer": 1.2}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 1, 2], "jumps": [[0, 0.3, "0.3"], [0.3, 0.6, "0.3"], [0.6, 0.9, "0.3"], [0.9, 1.2, "0.3"]]}],
    ],
    "ido": [
        [{"k": "decimalgrid", "shaded": 30, "shaded2": 40}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "pvchart", "digits": "0.30", "cols": ["O", "t", "h"]}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 36}, {"k": "areamodel", "a": 12, "b": 3, "split": "place"}, {"k": "array", "rows": 3, "cols": 12, "showTotal": True}],
    ],
    "wedo": [
        [{"k": "decimalgrid", "grid": 100, "shaded": 48}, {"k": "areamodel", "a": 24, "b": 2, "split": "place"}, {"k": "array", "rows": 2, "cols": 24, "showTotal": True}],
        [{"k": "barbuilder", "story": "Dates cost QR 1.20 for 1 kg. Majid buys 2.5 kg. How much does Majid pay?", "target": {"mode": "partwhole", "whole": "?", "parts": [1.2, 1.2, 0.6], "unit": "QR", "answer": 3, "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [1.2, 1.2, 0.6], "unit": "QR", "answer": 3}, {"k": "areamodel", "a": 12, "b": 25, "split": "place"}],
    ],
    "youdo": [
        [{"k": "decimalgrid", "shaded": 30, "shaded2": 30}, {"k": "pvchart", "digits": "0.30", "cols": ["O", "t", "h"]}, {"k": "thousandgrid", "shaded": 300, "shaded2": 300}],
        [{"k": "decimalgrid", "shaded": 20, "shaded2": 30}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "pvchart", "digits": "0.20", "cols": ["O", "t", "h"]}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 26}, {"k": "areamodel", "a": 13, "b": 2, "split": "place"}, {"k": "array", "rows": 2, "cols": 13, "showTotal": True}],
        [{"k": "areamodel", "a": 35, "b": 4, "split": "place"}, {"k": "array", "rows": 4, "cols": 35, "showTotal": True}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.40"}],
        [{"k": "decimalgrid", "shaded": 30, "shaded2": 20}, {"k": "pvchart", "digits": "0.30", "cols": ["O", "t", "h"]}, {"k": "thousandgrid", "shaded": 300, "shaded2": 200}],
        [{"k": "barbuilder", "story": "Ribbon costs QR 2.40 for 1 m. Esraa buys 1.5 m. She pays with QR 5. How much change does she get?", "target": {"mode": "partwhole", "whole": 5, "parts": [3.6, "?"], "unit": "QR", "answer": 1.4, "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": 5, "parts": [3.6, "?"], "unit": "QR", "answer": 1.4}, {"k": "areamodel", "a": 24, "b": 15, "split": "place"}],
    ],
    "exit": [
        [{"k": "decimalgrid", "shaded": 60, "shaded2": 30}, {"k": "areamodel", "a": 3, "b": 6, "split": [[3], [5, 1]]}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 28}, {"k": "areamodel", "a": 14, "b": 2, "split": "place"}, {"k": "array", "rows": 2, "cols": 14, "showTotal": True}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 42, "rows": 7}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.80"}, {"k": "decimalgrid", "shaded": 80}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 14070}, {"k": "areamodel", "a": 2345, "b": 6, "split": "place"}),
        ({"k": "areatiles", "cols": 8, "rows": 6}, {"k": "grid", "cols": 8, "rows": 6}),
    ],
    "prereq": [
        ({"k": "counters", "n": 12, "rows": 4}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "base10", "a": "0.12", "op": "show", "whole": "flat"}, {"k": "decimalgrid", "shaded": 12}),
        ({"k": "barmodel", "mode": "equal", "groups": 4, "each": 0.3, "total": "?", "answer": 1.2}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 1, 2], "jumps": [[0, 0.3, "0.3"], [0.3, 0.6, "0.3"], [0.6, 0.9, "0.3"], [0.9, 1.2, "0.3"]]}),
    ],
    "ido": [
        ({"k": "counters", "n": 12, "rows": 4}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.36"}, {"k": "areamodel", "a": 12, "b": 3, "split": "place"}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.48"}, {"k": "areamodel", "a": 24, "b": 2, "split": "place"}),
        ({"k": "coins", "bills": [1, 1], "coins": [50, 50], "price": "QR 3.00"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [1.2, 1.2, 0.6], "unit": "QR", "answer": 3}),
    ],
    "youdo": [
        ({"k": "decimalgrid", "shaded": 30, "shaded2": 30}, {"k": "pvchart", "digits": "0.30", "cols": ["O", "t", "h"]}),
        ({"k": "counters", "n": 6, "rows": 3}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.26"}, {"k": "areamodel", "a": 13, "b": 2, "split": "place"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.40"}, {"k": "areamodel", "a": 35, "b": 4, "split": "place"}),
        ({"k": "decimalgrid", "shaded": 30, "shaded2": 20}, {"k": "pvchart", "digits": "0.30", "cols": ["O", "t", "h"]}),
        ({"k": "coins", "bills": [5], "price": "QR 3.60"}, {"k": "barmodel", "mode": "partwhole", "whole": 5, "parts": [3.6, "?"], "unit": "QR", "answer": 1.4}),
    ],
    "exit": [
        ({"k": "counters", "n": 18, "rows": 6}, {"k": "decimalgrid", "shaded": 60, "shaded2": 30}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.28"}, {"k": "areamodel", "a": 14, "b": 2, "split": "place"}),
    ],
})
