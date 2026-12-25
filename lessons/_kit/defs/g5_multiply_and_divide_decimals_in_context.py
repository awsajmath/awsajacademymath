"""G5 · Multiply and divide decimals in context.
Sources: WRM Y6 Spring Block 3 (Decimals) Step 9 teaching slides, worksheet, TA pre-teach, true or false and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn: bar models (whole unknown → multiply, one part
unknown → divide), comparison bars, column multiplication and short division grids. Money is in Qatari riyals (QR)."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_problems import S, bar_model
from defs._w10_g4g5 import cmp_bars
from defs._g5_w09 import bus, colmul

L = dict(
    id="G5_Multiply_and_divide_decimals_in_context", warm_h=30, check_h=44,
    tools=["pvchart", "counters", "grid", "numberline"],
    grade="Grade 5",
    title="Multiply and divide decimals in context",
    ican="I can draw a bar model to decide whether to multiply or divide, then solve a decimal word problem.",
    ccss="5.NBT.B.7",
    wrm="WRM Year 6 · Spring Block 3 · Step 9",
    warm_domains=["Fractions", "Geometry", "Time", "Patterns"],
    warm=[
        dict(low=dict(q=f'<p class="big">1¾ = {BOX} quarters</p>', a="7", slide="1¾ = ___ quarters"),
             high=dict(q=f'<p class="big">2⅗ = {BOX} fifths</p>', a="13", slide="2⅗ = ___ fifths")),
        dict(low=dict(q=f'What is a shape with 8 sides called?{choices(["hexagon", "octagon", "pentagon"])}', a="octagon", slide="What is a shape with 8 sides called: hexagon, octagon or pentagon?"),
             high=dict(q=f'Which shape has 4 equal sides but no right angles?{choices(["square", "rhombus", "rectangle"])}', a="rhombus", slide="Which shape has 4 equal sides but no right angles: square, rhombus or rectangle?")),
        dict(low=dict(q=f'School starts at 7:30 and ends at 2:30. How many hours?<p class="big">{BOX} hours</p>', a="7", slide="School starts at 7:30 and ends at 2:30. How many hours?"),
             high=dict(q=f'A movie starts at 4:50 and ends at 6:25. How long is it?<p class="frame">{SBOX} hour {SBOX} minutes</p>', a="1 hour 35 minutes", slide="A movie starts at 4:50 and ends at 6:25. How long is it?")),
        dict(low=dict(q=f'Rule: add 9.<p class="big">7, 16, 25, {BOX}</p>', a="34", slide="Rule: add 9. 7, 16, 25, ___"),
             high=dict(q=f'What comes next?<p class="big">5, 12, 19, 26, {BOX}</p>', a="33 (add 7)", slide="What comes next? 5, 12, 19, 26, ___")),
    ],
    prereq=[
        dict(q=f'<p class="big">0.3 × 6 = {BOX}</p>', a="1.8", slide="0.3 × 6 = ___"),
        dict(q=f'<p class="big">8.4 ÷ 4 = {BOX}</p>', a="2.1", slide="8.4 ÷ 4 = ___"),
        dict(q=f'5 bags. Each is 0.3 kg. Find the total.{choices(["×", "÷"])}', a="× (the whole is unknown)", slide="5 bags of 0.3 kg. Find the total: × or ÷?"),
    ],
    intro=dict(
        vocab=[("total", "the whole amount"), ("each", "one equal part"),
               ("bar model", "a drawing of the whole and its parts")],
        svg=bar_model(["0.18"] * 7, total="?", fs=22, w=520),
        rule="Draw the bar. Whole unknown: multiply. One part unknown: divide. Keep the decimal point in line.",
        stem="When the whole is unknown, I multiply. When the parts are unknown, I divide.",
    ),
    ido=[
        dict(prompt="A banana has a mass of 0.18 kg. What is the mass of 7 bananas?",
             svg=bar_model(["0.18"] * 7, total="?", fs=22, w=520),
             work=S("0.18 × 7 = □ kg"), a="1.26 kg",
             notes="THINK ALOUD: “I know one part. The whole is missing, so I multiply.” Column: “8 hundredths × 7 = 56 hundredths: write 6, exchange 5 tenths. 1 tenth × 7 = 7, + 5 = 12 tenths: write 2, exchange 1 one. 0 × 7 + 1 = 1.” 1.26 kg."),
        dict(prompt="Rashid helped wash the car 7 times. Rashid earned QR 29.40 and got the same amount each time. How much did Rashid get each time?",
             svg=bar_model(["?"] * 7, total="QR 29.40", fs=22, w=520),
             work=S("QR 29.40 ÷ 7 = QR □"), a="QR 4.20",
             notes="SAY: “I know the whole. One part is missing, so I divide.” Short division: 29 ÷ 7 = 4 r 1, 14 ÷ 7 = 2, 0 ÷ 7 = 0. “Money keeps 2 places: QR 4.20, not QR 4.2.”"),
        dict(prompt="A box of chocolates costs 4 times as much as a chocolate bar. Together they cost QR 7.55. How much more is the box than the bar?",
             svg=cmp_bars([dict(name="Box", n=4, cell=""), dict(name="Bar", n=1, cell="")], unit=80, h=50, lw=80),
             work=S("5 parts = QR 7.55 &nbsp; 1 part = QR □", "3 parts = QR □"), a="1 part = QR 1.51. The box costs 3 parts more: QR 4.53.",
             notes="SAY: “Box and bar together are 5 equal parts: QR 7.55 ÷ 5 = QR 1.51.” Point: “The box is 3 parts longer than the bar.” QR 1.51 × 3 = QR 4.53."),
    ],
    wedo=[
        dict(prompt="3 identical marbles have a total mass of 12.6 g. What is the mass of one marble?",
             svg=bar_model(["?"] * 3, total="12.6 g", fs=24, w=420),
             work=S("12.6 ÷ 3 = □ g"), a="4.2 g",
             notes="ASK: “Whole or part missing?” Part: divide. 12 ÷ 3 = 4, 6 tenths ÷ 3 = 2 tenths. 4.2 g."),
        dict(prompt="A table is 0.7 m long. What is the length of 8 tables in a row?",
             svg=bar_model(["0.7"] * 8, total="?", fs=22, w=480),
             work=S("0.7 × 8 = □ m"), a="5.6 m",
             notes="ASK: “Whole or part missing?” Whole: multiply. 7 × 8 = 56, so 7 tenths × 8 = 56 tenths = 5.6 m."),
        dict(prompt="Comics cost QR 3.29 each. Saad buys 5 comics. Saad pays with a QR 20 note. How much change does Saad get?",
             work=S("QR 3.29 × 5 = QR □", "QR 20 − QR □ = QR □"), a="QR 16.45. QR 20 − QR 16.45 = QR 3.55.",
             notes="SAY: “Two steps. First the cost of 5 comics: multiply.” QR 16.45. “Then the change: subtract from QR 20.” Count on: QR 16.45 → QR 17 is QR 0.55, → QR 20 is QR 3: QR 3.55."),
        dict(prompt="The perimeter of a square is 0.64 m. What is the length of each side?",
             svg=bus("0.64", 4),
             work=S("0.64 ÷ 4 = □ m"), a="0.16 m",
             notes="ASK: “How many equal sides?” 4. “Perimeter is the whole. Divide by 4.” 6 tenths ÷ 4 = 1 r 2, 24 hundredths ÷ 4 = 6: 0.16 m."),
    ],
    youdo=[
        dict(stars=1, prompt="A cake has a mass of 0.3 kg. What is the mass of 6 cakes?",
             svg=bar_model(["0.3"] * 6, total="?", fs=24, w=420),
             work=S("0.3 × 6 = □ kg"), a="1.8 kg"),
        dict(stars=1, prompt="An apple has a mass of 0.12 kg. What is the mass of 9 apples?",
             svg=colmul("0.12", "9"),
             work=S("0.12 × 9 = □ kg"), a="1.08 kg"),
        dict(stars=1, prompt="Hamad saved the same amount each week for 5 weeks. Hamad saved QR 16.65 in all. How much did Hamad save each week?",
             svg=bar_model(["?"] * 5, total="QR 16.65", fs=24, w=420),
             work=S("QR 16.65 ÷ 5 = QR □"), a="QR 3.33"),
        dict(stars=2, prompt="4 cans of paint cost QR 19.80. How much does one can cost?",
             svg=bus("19.80", 4),
             work=S("One can costs QR □"), a="QR 4.95"),
        dict(stars=2, prompt="Eman jumped 4.6 m. Eman jumped twice as far as Jassim. How far did Jassim jump?",
             svg=cmp_bars([dict(name="Eman", n=2, cell="", right="4.6 m"), dict(name="Jassim", n=1, cell="", right="?")], unit=110, h=46, lw=86),
             work=S("Jassim jumped □ m"), a="2.3 m"),
        dict(stars=2, prompt="Shop A: 5 cans of paint for QR 23.40. Shop B: 3 cans for QR 14.01. Which shop is cheaper for one can?",
             work=S("A: one can QR □", "B: one can QR □") + choices(["Shop A", "Shop B"]), a="A: QR 4.68. B: QR 4.67. Shop B is cheaper (by 1 dirham)."),
        dict(stars=3, prompt="It costs QR 2.32 to make 8 key rings. They sell in boxes of 5 for QR 3.20. How much profit is made on each key ring?",
             work=S("Cost of 1: QR □", "Price of 1: QR □", "Profit: QR □"), a="Cost QR 0.29. Price QR 0.64. Profit QR 0.35."),
        dict(stars=3, prompt="A pear has 5 times the mass of a plum. Together they have a mass of 0.12 kg. How much heavier is the pear?",
             svg=cmp_bars([dict(name="Pear", n=5, cell=""), dict(name="Plum", n=1, cell="")], unit=62, h=44, lw=90),
             work=S("1 part = □ kg", "Difference = □ kg"), a="6 parts = 0.12 kg, so 1 part = 0.02 kg. The pear is 4 parts heavier: 0.08 kg."),
    ],
    exit=[
        dict(wide=True, prompt="7 rods have a total length of 0.84 m. How long is one rod? Draw the bar.",
             work='<div class="drawbox"></div>' + S("□ ÷ □ = □ m"), a="0.84 ÷ 7 = 0.12 m"),
        dict(wide=True, prompt="A bottle of milk costs QR 1.09. How much do 5 bottles cost?",
             work=S("□ × □ = QR □"), a="QR 1.09 × 5 = QR 5.45"),
    ],
)

# ---------- Guide D (Y6 Spr B3 Step 9), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 3 · Step 9 · Multiply and divide decimals in context"
L["guide_url"] = "https://drive.google.com/file/d/1sgS7n4qJb24e5zozLXdGh321S6m05dU6/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Draw a bar model to decide the operation: the whole is unknown → multiply; one equal part is unknown → divide; then calculate with the decimal point lined up. “When the whole is unknown, I multiply. When the parts are unknown, I divide.”</p>
<div class="dnm"><b>Do not miss:</b> money and measures keep their decimal places (QR 4.20, not QR 4.2). Two-step problems need both steps.</div>
<h4>Key model</h4><p>Bar model (equal parts and a total) and comparison bars.</p>
<h4>Avoid</h4><p>Guessing the operation from key words. Stopping after one step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, geometry, time, number patterns.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>0.3 × 6 = 1.8.</li><li>8.4 ÷ 4 = 2.1.</li><li>5 bags of 0.3 kg: the whole is unknown, so ×.</li></ul>
<div class="dnm"><b>Gate:</b> students must multiply and divide a decimal by a whole number. If not, go back to the counters from Divide decimals by integers.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>total</b> = the whole amount</li><li><b>each</b> = one equal part</li><li><b>bar model</b> = a drawing of the whole and its parts</li></ul>
<h4>Routine</h4><p>Read → draw the bar → mark what you know and the ? → choose × or ÷ → calculate → answer with units.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Bananas: whole unknown, 0.18 × 7 = 1.26 kg.</li><li>Car wash: part unknown, QR 29.40 ÷ 7 = QR 4.20.</li><li>Box and bar: 5 parts = QR 7.55, difference 3 parts = QR 4.53.</li></ol>
<h4>Watch for</h4><ul><li><b>Wrong operation:</b> “Draw the bar. Is the whole or a part missing?”</li><li><b>QR 4.2:</b> “Money needs 2 places: keep the 0.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says “The ___ is missing.” Partner B says “So we ___.” Then both calculate.</p>
<h4>Watch for</h4><ul><li><b>Stops after one step (comics):</b> “You found the cost. Now the change.”</li><li><b>Perimeter ÷ 2:</b> “How many sides does a square have?”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Whole missing or part missing?” then “× or ÷?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Squared paper and counters on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: one-step × and ÷ with a bar. Leave ★★★ (profit, pear and plum) until one-step problems are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>0.84 ÷ 7 = 0.12 m. Shows: chooses ÷ when a part is unknown.</li><li>QR 1.09 × 5 = QR 5.45. Shows: chooses × when the whole is unknown; 2 places for money.</li></ul>
<h4>Show call</h4><p>Show QR 18.60 ÷ 3 answered as QR 6.2. “Is this right for money? What is missing?” (QR 6.20)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“When the whole is unknown, I multiply. When the parts are unknown, I divide.” “I know ___, so I ___.” “The whole is ___. One part is ___.”</p><h4>Support</h4><p>Bar model mat, squared paper, place value counters.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow fraction strips and a clock.")
for p, g in zip(L["prereq"], [
    _gd(point="Multiply tenths by a whole number.", say="“3 tenths × 6 = 18 tenths.”",
        ell="Frame: “6 lots of 0.3 is 1.8.”", tier2="Six 0.1 counters, three times.",
        watch="Writing 0.18. “18 tenths is 1 whole and 8 tenths.”",
        stuck="Gate: if this fails, revisit decimal × whole number first."),
    _gd(point="Divide a decimal by a whole number.", say="“Share 8 ones, then 4 tenths.”",
        ell="Frame: “8.4 shared into 4 groups is 2.1.”", tier2="Counters on a place value chart.",
        watch="Writing 21. “Keep the point in line.”"),
    _gd(point="Whole unknown means multiply.", say="“Do we know each bag or the total?”",
        ell="Teach “each” and “total” with a picture.", tier2="Draw 5 boxes, write 0.3 in each.",
        watch="Choosing ÷. “The total is missing: put the parts together with ×.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Whole unknown: multiply. One part unknown: divide. Draw the bar first.",
                       ell="Pre-teach 3 words: total, each, bar model. Point to the whole bar, then one part.",
                       student="“When the whole is unknown, I multiply. When the parts are unknown, I divide.” Rehearse: choral, partner, on your own.",
                       tier2="Bar model mat on the desk. Write the ? before choosing × or ÷.")
for p, g in zip(L["ido"], [
    _gd(point="Whole unknown: 0.18 × 7 = 1.26 kg.", say="“I know one part. The whole is missing, so I multiply.”",
        student="“I know one banana, so I multiply.”",
        steps="1. Draw 7 parts of 0.18. 2. ? is the whole: ×. 3. Column: 56 hundredths, exchange. 4. 1.26 kg.",
        ell="Point to one part, then the whole bar.", tier2="Counters: seven groups of 0.18.",
        watch="Writing 0.126 or 12.6. “Estimate: about 0.2 × 7 = 1.4.”"),
    _gd(point="Part unknown: QR 29.40 ÷ 7 = QR 4.20.", say="“I know the whole. One part is missing, so I divide.”",
        student="“I know the total, so I divide.”",
        steps="1. Draw 7 parts, total QR 29.40. 2. ? is one part: ÷. 3. Short division. 4. QR 4.20.",
        ell="Teach “the same each time” = equal parts.", tier2="Play money shared into 7 piles.",
        watch="Writing QR 4.2. “Money needs 2 places: QR 4.20.”"),
    _gd(point="Box + bar = 5 equal parts.", say="“How many equal parts altogether?”",
        student="“The box is 3 parts more than the bar.”",
        steps="1. 5 parts = QR 7.55. 2. 1 part = QR 1.51. 3. Difference = 3 parts = QR 4.53.",
        ell="Teach “4 times as much” with the bars.", tier2="Cut 5 paper strips; share QR 7.55.",
        watch="Answering QR 6.04 (the box). “How much MORE? Compare the bars.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Part unknown: 12.6 ÷ 3 = 4.2 g.", say="“Whole or part missing?”",
        ell="Frame: “I know the total, so I divide.”", tier2="Counters: 12 ones, 6 tenths into 3.",
        watch="Multiplying (37.8). “Is one marble heavier than all 3?”"),
    _gd(point="Whole unknown: 0.7 × 8 = 5.6 m.", say="“7 tenths × 8 = 56 tenths.”",
        ell="Frame: “I know one table, so I multiply.”", tier2="Tenths strip: 8 lots of 0.7.",
        watch="Writing 0.56. “56 tenths is 5 wholes and 6 tenths.”"),
    _gd(point="Two steps: × then −.", say="“First the cost of 5. Then the change.”",
        ell="Teach “change” = money back. Teach “note” (a QR note).", tier2="Play money; count on from QR 16.45.",
        watch="Stopping at QR 16.45. “You found the cost. Now the change.”"),
    _gd(point="Square: 4 equal sides, ÷ 4.", say="“How many equal sides?”",
        ell="Teach “perimeter” = all the way around.", tier2="Draw the square; label each side ?.",
        watch="Dividing by 2. “A square has 4 sides.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Whole unknown: × 6.",
        steps="1. ? is the whole: ×. 2. 3 tenths × 6 = 18 tenths. 3. 1.8 kg.",
        tell="“The ? is over the whole bar. Multiply.”",
        ell="Frame: “I know one cake, so I multiply.”", tier2="Tenths counters: six groups of 3.",
        watch="Writing 0.18. “18 tenths = 1.8.”"),
    _gd(point="Whole unknown: 0.12 × 9.",
        steps="1. 2 hundredths × 9 = 18: write 8, exchange 1. 2. 1 tenth × 9 + 1 = 10: write 0, exchange 1. 3. 1.08.",
        tell="“Line up the point. Look out for the 0 in 1.08.”",
        ell="Say each column: “hundredths”, “tenths”, “ones”.", tier2="Fill the grid one column at a time.",
        watch="Writing 1.8. “Is it 1 and 8 hundredths or 8 tenths?”"),
    _gd(point="Part unknown: QR 16.65 ÷ 5.",
        steps="1. ? is one part: ÷. 2. 16 ÷ 5 = 3 r 1. 3. 16 tenths ÷ 5 = 3 r 1. 4. 15 hundredths ÷ 5 = 3.",
        tell="“The total is given. Find one week.”",
        ell="Teach “each week”.", tier2="Play money into 5 piles.",
        watch="Multiplying. “Is one week more than all 5?”"),
    _gd(point="★★ Part unknown: QR 19.80 ÷ 4.",
        steps="1. 19 ÷ 4 = 4 r 3. 2. 38 tenths ÷ 4 = 9 r 2. 3. 20 hundredths ÷ 4 = 5. 4. QR 4.95.",
        tell="“QR 19.80 has 0 hundredths. Exchange the 2 tenths left for 20 hundredths and keep dividing.”",
        ell="Frame: “I know the total, so I divide.”", tier2="Times table square: the 4 row.",
        watch="Writing QR 4.9 r 2. “Keep going into the hundredths.”"),
    _gd(point="★★ Twice as far: Jassim's bar is half Eman's.",
        steps="1. Eman = 2 parts = 4.6 m. 2. Jassim = 1 part. 3. 4.6 ÷ 2 = 2.3 m.",
        tell="“Look at the bars: who jumped further?”",
        ell="Teach “twice as far as” with the bars.", tier2="Fold a 4.6 strip in half.",
        watch="Multiplying (9.2 m). “Eman jumped further, so Jassim's is smaller.”"),
    _gd(point="★★ Find one can at each shop, then compare.",
        steps="1. QR 23.40 ÷ 5 = QR 4.68. 2. QR 14.01 ÷ 3 = QR 4.67. 3. The smaller is cheaper.",
        tell="“Compare one can, not the whole price.”",
        ell="Teach “cheaper” = costs less.", tier2="Do Shop A with the teacher first.",
        watch="Choosing B because QR 14.01 is less. “That is for 3 cans, not 1.”"),
    _gd(point="★★★ Two divisions, then subtract.",
        steps="1. QR 2.32 ÷ 8 = QR 0.29. 2. QR 3.20 ÷ 5 = QR 0.64. 3. QR 0.64 − QR 0.29 = QR 0.35.",
        tell="“Profit = price − cost. Find both for ONE key ring.”",
        ell="Teach “cost”, “price”, “profit”.", tier2="Give the 3-row plan; do one row at a time.",
        watch="Subtracting the totals (QR 0.88). “Make both for one key ring first.”", reveals="Plans a multi-step problem. Skip if overloaded."),
    _gd(point="★★★ 6 parts = 0.12 kg; difference is 4 parts.",
        steps="1. Count parts: 6. 2. 0.12 ÷ 6 = 0.02. 3. Difference: 4 parts × 0.02 = 0.08 kg.",
        tell="“Count all the parts first. Then compare the bars.”",
        ell="Teach “5 times the mass”.", tier2="Give 12 hundredths counters to share into 6 parts.",
        watch="Dividing by 5. “Count every part in both bars: 6.”", reveals="Uses comparison bars. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Part unknown: 0.84 ÷ 7 = 0.12 m.", reveals="Chooses ÷ and computes.",
        ell="Read it aloud. Point to “one rod”.", tier2="Bar model mat allowed. No other help.",
        watch="Multiplying. Note it: re-teach “whole or part missing?”."),
    _gd(point="Whole unknown: QR 1.09 × 5 = QR 5.45.", reveals="Chooses × and keeps 2 places for money.",
        ell="Read it aloud. Teach “bottle”.", tier2="Allow squared paper.",
        watch="QR 5.405 or QR 0.545. Note it: re-teach lining up the point."),
]): p["guide"] = g


# ---------- New design (yb28, 24 Nov): spaced 4-box warm-up, intro lines, tools, landscape boxes, test formats ----------
from defs._yb28 import upgrade28, swap, Wm, calc, fr, mc, circ, tf_rows, fillpics

BAR = lambda mode, **k: dict(k="barmodel", mode=mode, **k)
COL = lambda op, a, b: {"k": "column", "op": op, "a": a, "b": b, "mode": "steps"}
DG = lambda n: {"k": "decimalgrid", "shaded": n}
swap(L, "youdo", 1, dict(stars=1, prompt="Circle True or False for each one.",
                          work=tf_rows("0.12 × 9 = 1.08", "9.6 ÷ 4 = 2.4", "0.7 × 8 = 0.56"), a="True. True. False (0.7 × 8 = 5.6).", wide=True),
     intro="In this problem we check 3 calculations.", point="★ Use a known fact and place value: 7 × 8 = 56, and 7 tenths × 8 = 56 tenths = 5.6.",
     steps="1. Do the fact with whole numbers. 2. Count the tenths or hundredths. 3. Same as the answer shown: True. Different: False.",
     tell="“56 tenths is 5.6, not 0.56.”", ell="Teach True = right, False = not right.",
     tier2="Place value counters: 8 groups of 7 tenths.", watch="Calling 0.7 × 8 = 0.56 true. Response: “Is 0.7 × 8 more or less than 1? 8 groups of almost 1.”",
     tools=[COL("x", "0.12", "9"), {"k": "pvchart", "cols": ["O", "t"], "digits": "5.6"}])
swap(L, "youdo", 3, dict(stars=2, prompt="4 cans of paint cost QR 19.80. Which calculation finds the cost of 1 can? Circle it.",
                          svg=bar_model(["?"] * 4, total="QR 19.80", fs=24, w=420),
                          work=mc(["19.80 × 4", "19.80 ÷ 4", "19.80 − 4", "19.80 + 4"]), a="b) 19.80 ÷ 4 (= QR 4.95)"),
     intro="In this problem we choose the operation for one can.", point="★★ The whole (QR 19.80) is known and one part is missing, so we divide by 4.",
     steps="1. Look at the bar: the total is known. 2. One part is missing. 3. Part missing: divide. 4. Circle b.",
     tell="“Whole known, part missing: divide.”", ell="Frame: “One part is missing, so I divide.”",
     tier2="Forced choice first: × or ÷? Then find the line.", watch="Circling 19.80 × 4. Response: “Is one can more or less than QR 19.80? Less: divide.”",
     tools=[BAR("share", total=19.8, groups=4, each="?", unit="QR"), COL("÷", "19.80", 4)])
for _s, _i in (("ido", 2), ("wedo", 2), ("youdo", 5), ("youdo", 6), ("youdo", 7)):
    L[_s][_i]["multistep"] = True

upgrade28(L,
    warm4=[
        Wm(calc("6 × 7 ="), "42", "6 × 7 = ___", "Times facts", "fluency", calc=True),
        Wm(f'Circle all the prime numbers.{circ(["15", "17", "21", "23"])}', "17 and 23", "Which are prime: 15, 17, 21, 23?", "Primes", "last week"),
        Wm(calc("3,456 × 3 ="), "10,368", "3,456 × 3 = ___", "Multiply", "last month", calc=True),
        Wm(f'Find 2/5 of 30.{fr("{B}")}', "12", "Find 2/5 of 30.", "Fractions", "last term"),
    ],
    student_intro="In this lesson we will draw a bar model. It shows us when to multiply and when to divide decimals.",
    warm_tier2="Multiplication chart for box 1; arrays for box 2; grid paper for box 3; fraction strips for box 4.",
    intros=dict(
        prereq=["In this problem we find 0.3 × 6.", "In this problem we find 8.4 ÷ 4.", "In this problem we choose × or ÷."],
        ido=["In this problem we find the mass of 7 bananas.", "In this problem we find how much Rashid got each time.",
             "In this problem we find how much more the box costs."],
        wedo=["In this problem we find the mass of one marble.", "In this problem we find the length of 8 tables.",
              "In this problem we find Saad's change.", "In this problem we find the side of a square."],
        youdo=["In this problem we find the mass of 6 cakes.", "", "In this problem we find how much Hamad saved each week.", "",
               "In this problem we find how far Jassim jumped.", "In this problem we find which shop is cheaper for one can.",
               "In this problem we find the profit on each key ring.", "In this problem we find how much heavier the pear is."],
        exit=["In this problem we find the length of one rod.", "In this problem we find the cost of 5 bottles."]),
    tools=dict(
        prereq=[[DG(30), {"k": "multchart", "col": 3}], [COL("÷", "8.4", 4)], [BAR("equal", groups=5, each=0.3, total="?", unit="kg")]],
        ido=[[BAR("equal", groups=7, each=0.18, total="?", unit="kg"), COL("x", "0.18", "7")],
             [BAR("share", total=29.4, groups=7, each="?", unit="QR"), COL("÷", "29.40", 7)],
             [BAR("compare", bars=[{"label": "Box", "value": 6.04}, {"label": "Bar", "value": 1.51}], diff="?", unit="QR"), COL("÷", "7.55", 5)]],
        wedo=[[BAR("share", total=12.6, groups=3, each="?", unit="g"), COL("÷", "12.6", 3)], [BAR("equal", groups=8, each=0.7, total="?", unit="m")],
              [COL("x", "3.29", "5"), COL("-", "20.00", "16.45")], [COL("÷", "0.64", 4)]],
        youdo=[[BAR("equal", groups=6, each=0.3, total="?", unit="kg")], None, [BAR("share", total=16.65, groups=5, each="?", unit="QR"), COL("÷", "16.65", 5)], None,
               [BAR("compare", bars=[{"label": "Eman", "value": 4.6}, {"label": "Jassim", "value": 2.3}], diff="?", unit="m")],
               [COL("÷", "23.40", 5), COL("÷", "14.01", 3)], [COL("÷", "2.32", 8), COL("÷", "3.20", 5)],
               [BAR("compare", bars=[{"label": "Pear", "value": 0.1}, {"label": "Plum", "value": 0.02}], diff="?", unit="kg")]],
        exit=[[BAR("share", total=0.84, groups=7, each="?", unit="m"), COL("÷", "0.84", 7)], [COL("x", "1.09", "5")]]))
fillpics(L)
L["ido"][2]["multistep"] = False   # modeled by the teacher on the board; We Do 3 and You Do 7 practise with grid space
L["ido"][2]["wide"] = True
L["ido"][0]["svg"] = bar_model(["0.18"] * 7, total="?", fs=20, w=380)
L["ido"][1]["svg"] = bar_model(["?"] * 7, total="QR 29.40", fs=20, w=340)
fillpics(L)
L["wedo"].pop(3)    # perimeter of a square: same ÷ step as We Do 1; keeps the sheet within 5 pages
L["youdo"].pop(7)   # pear and plum: the same model as I Do 3 (box and bar)
L["exit"][0].update(prompt="7 rods have a total length of 0.84 m. How long is one rod?",
                    svg=bar_model(["?"] * 7, total="0.84 m", fs=20, w=380), work=fr("{B} ÷ {B} = {B} m"))
fillpics(L, secs=("exit",))
L["exit"][0].pop("svg", None)
L["exit"][0]["work"] = fr("{B} ÷ {B} = {B} m")
L["wedo"][2]["multistep"] = False   # solved together on the board (2 steps written as 2 frames); You Do 6 and 7 carry the grid
L["youdo"][1]["wide"] = False
# page cap (5): the We Do comics problem keeps its grid working area; the ★★★ profit problem keeps its 3 step frames
L["youdo"][1]["wide"] = True
L["wedo"][2]["multistep"] = True
L["youdo"][6]["multistep"] = False


# ---- 26 Nov additions: support card on every problem, warm-up guides, tools pre-loaded with each problem's numbers ----
from lessons import _gd as _gdl


def SC(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards, warm):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = getattr(g, "kw", None)
            if kw is not None:
                kw = dict(kw, support=s); kw.setdefault("tools", s["tools"])
                g2 = type(g)(_gdl(**kw)); g2.kw = kw; p["guide"] = g2
            else:
                p["guide"] = ("" if "gtools" in g else _gdl(tools=s["tools"])) + g + _gdl(support=s)
    assert len(warm) == 4
    L["warm4_guides"] = [_gdl(**w) for w in warm]
    for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

def _mul(each, n, tot, unit, what):
    return SC([f"Make 1 {what} with place value counters: {each} {unit}.", f"Make {n} of them. Join the counters; exchange 10 of a place for 1 of the next.", f"Total: {tot} {unit}."],
              [f"Bar model: {n} equal parts of {each}; the whole is ?.", f"Whole unknown, so multiply: {each} × {n} = {tot}."],
              "“We know one part and the whole is missing, so we multiply.”",
              [BAR("equal", groups=n, each=float(each), total="?", unit=unit), COL("x", each, str(n))])
def _div(tot, n, each, unit, what):
    return SC([f"Show {tot} {unit} with place value counters (or play money).", f"Share them into {n} equal groups. Exchange a counter when it will not share.", f"Each group: {each} {unit}."],
              [f"Bar model: the whole {tot} split into {n} equal parts; one part is ?.", f"Part unknown, so divide: {tot} ÷ {n} = {each}."],
              f"“We know the whole and the number of equal parts, so we divide to find 1 {what}.”",
              [BAR("share", total=float(tot), groups=n, each="?", unit=unit), COL("÷", tot, n)])
_support(L, {
    "prereq": [_mul("0.3", 6, "1.8", "", "group"), _div("8.4", 4, "2.1", "", "group"),
               SC(["5 bags of 0.3 kg: put 3 tenth counters in each of 5 cups.", "We want all of them together: the whole."], ["Bar of 5 equal parts of 0.3; the whole is ?.", "Whole unknown: ×."],
                  "“Whole missing: multiply. Part missing: divide.”", [BAR("equal", groups=5, each=0.3, total="?", unit="kg")])],
    "ido": [_mul("0.18", 7, "1.26", "kg", "banana"), _div("29.40", 7, "4.20", "QR", "wash"),
            SC(["Play money: QR 7.55. Share it into 5 equal piles: QR 1.51 each.", "The box is 4 piles, the bar is 1 pile: the box has 3 more piles."], ["Comparison bars: box 4 parts, bar 1 part; together 5 parts = QR 7.55.", "1 part = QR 1.51; 3 parts = QR 4.53."],
               "“Find 1 part first. The difference is 3 parts.”", [BAR("compare", bars=[{"label": "Box", "value": 6.04}, {"label": "Bar", "value": 1.51}], diff="?", unit="QR"), COL("÷", "7.55", 5)])],
    "wedo": [_div("12.6", 3, "4.2", "g", "marble"), _mul("0.7", 8, "5.6", "m", "table"),
             SC(["Play money: 5 comics of QR 3.29: QR 16.45.", "Pay with QR 20. Count on to 20: QR 0.55 to QR 17, then QR 3: change QR 3.55."], ["Bar: 5 parts of 3.29 = 16.45.", "Number line from 16.45 to 20: jumps 0.55 and 3."],
                "“Step 1: the cost. Step 2: the change.”", [COL("x", "3.29", "5"), {"k": "numberline", "from": 16, "to": 20, "step": 0.05, "labels": [16, 17, 20], "open": True, "jumps": [[16.45, 17, "+0.55"], [17, 20, "+3"]]}])],
    "youdo": [_mul("0.3", 6, "1.8", "kg", "cake"),
              SC(["Check each with counters: 9 groups of 12 hundredths = 108 hundredths = 1.08.", "9.6 shared by 4: 2 each, 16 tenths left, 4 tenths each: 2.4.", "8 groups of 7 tenths = 56 tenths = 5.6, not 0.56."],
                 ["Estimate first: 0.7 × 8 is about 1 × 8 = 8, so 0.56 is too small."], "“Do the fact, then think: tenths or hundredths?”",
                 [COL("x", "0.12", "9"), COL("÷", "9.6", 4), {"k": "pvchart", "cols": ["O", "t"], "digits": "5.6"}]),
              _div("16.65", 5, "3.33", "QR", "week"), _div("19.80", 4, "4.95", "QR", "can"),
              SC(["Measure 4.6 m with a tape (or 46 cubes for tenths). Fold it in half: 2.3 m.", "Eman is 2 parts, Jassim is 1 part."], ["Comparison bars: Eman 2 parts = 4.6, Jassim 1 part = ?.", "4.6 ÷ 2 = 2.3."],
                 "“Twice as far means 2 equal parts. Jassim is 1 part.”", [BAR("compare", bars=[{"label": "Eman", "value": 4.6}, {"label": "Jassim", "value": 2.3}], diff="?", unit="m"), COL("÷", "4.6", 2)]),
              SC(["Play money: share QR 23.40 into 5 piles and QR 14.01 into 3 piles.", "Compare one pile from each: QR 4.68 and QR 4.67."], ["Two bars: 5 parts of 23.40, 3 parts of 14.01.", "4.67 < 4.68: Shop B."],
                 "“Find the price of 1 can in each shop, then compare.”", [COL("÷", "23.40", 5), COL("÷", "14.01", 3)]),
              SC(["Play money: share QR 2.32 into 8 piles: QR 0.29 each (cost).", "Share QR 3.20 into 5 piles: QR 0.64 each (price).", "0.64 − 0.29 = QR 0.35 profit."],
                 ["Bar 1: 8 parts of 2.32. Bar 2: 5 parts of 3.20.", "Compare 1 part of each: the difference is the profit."], "“Profit is the price minus the cost for 1 key ring.”",
                 [COL("÷", "2.32", 8), COL("÷", "3.20", 5), COL("-", "0.64", "0.29")])],
    "exit": [_div("0.84", 7, "0.12", "m", "rod"), _mul("1.09", 5, "5.45", "QR", "bottle")],
}, [
    dict(intro="In this box we multiply 6 by 7.", point="6 × 7 is 6 groups of 7: 5 sevens (35) and 1 more seven: 42.", steps=["5 × 7 = 35.", "35 + 7 = 42."],
         ell="Frame: “6 times 7 is ___.”", tier2="Multiplication chart: the 7 column.", watch="Saying 48 or 36. Response: “5 sevens and 1 more.”",
         tools=[{"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}],
         support=SC(["Make 6 rows of 7 cubes.", "Split off 5 rows (35) and 1 row (7): 42."], ["Array 6 by 7 split after 5 rows.", "35 + 7 = 42."], "“6 sevens is 5 sevens and 1 more seven.”",
                    [{"k": "array", "rows": 6, "cols": 7, "showTotal": True}])),
    dict(intro="In this box we circle the prime numbers.", point="A prime number has exactly 2 factors: 1 and itself. 15 = 3 × 5 and 21 = 3 × 7 are not prime.",
         steps=["Try to make each number as a rectangle (array).", "Only 1 row works: prime.", "Circle 17 and 23."], ell="Frame: “___ is prime because ___.”", tier2="Counters: try to make arrays.",
         watch="Circling 21 (odd). Response: “Odd is not the same as prime. 3 × 7 = 21.”", tools=[{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "array", "rows": 3, "cols": 7, "showTotal": True}],
         support=SC(["Take 15 counters. Make rows: 3 rows of 5 work, so 15 is not prime.", "Try 17: only 1 row of 17 works. Prime."], ["Draw arrays: 3 by 5, 3 by 7.", "17 and 23 make only a 1-row array."],
                    "“A prime number makes only one rectangle: 1 row.”", [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "counters", "n": 17}])),
    dict(intro="In this box we multiply a 4-digit number by 3.", point="Multiply each place: 6 × 3 = 18 ones: regroup 1 ten; 5 × 3 + 1 = 16 tens; 4 × 3 + 1 = 13 hundreds; 3 × 3 + 1 = 10 thousands.",
         steps=["Ones: 18. Write 8, regroup 1.", "Tens: 15 + 1 = 16. Write 6, regroup 1.", "Hundreds: 12 + 1 = 13. Write 3, regroup 1.", "Thousands: 9 + 1 = 10."],
         ell="Frame: “3,456 times 3 is ___.”", tier2="Place value counters: 3 groups of 3,456.", watch="Forgetting a regrouped 1. Response: “Did you add the 1 you carried?”",
         tools=[{"k": "column", "op": "x", "a": "3,456", "b": "3"}],
         support=SC(["Make 3,456 with counters 3 times.", "Join each place and exchange 10 for 1 of the next place."], ["Area model: 3 × 3,000, 3 × 400, 3 × 50, 3 × 6.", "9,000 + 1,200 + 150 + 18 = 10,368."],
                    "“We multiply every place, then regroup.”", [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "3,456"}, {"k": "column", "op": "x", "a": "3,456", "b": "3"}])),
    dict(intro="In this box we find 2 fifths of 30.", point="1 fifth of 30 is 6, so 2 fifths is 12.", steps=["30 ÷ 5 = 6.", "6 × 2 = 12."],
         ell="Frame: “2 fifths of 30 is ___.”", tier2="30 counters in 5 cups.", watch="Writing 6 (1 fifth only). Response: “How many fifths?”",
         tools=[{"k": "barmodel", "mode": "share", "total": 30, "groups": 5, "each": 6}],
         support=SC(["Share 30 counters into 5 cups: 6 each.", "Take 2 cups: 12."], ["Bar of 30 in 5 parts. Shade 2: 12."], "“Fifths: 5 equal parts. We take 2.”",
                    [{"k": "barmodel", "mode": "share", "total": 30, "groups": 5, "each": 6}, {"k": "fractionbar", "den": 5, "shaded": 2}])),
])

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# barmodel column pvchart decimalgrid (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}, {"k": "multchart", "col": 7, "hit": [6, 7]}, {"k": "areamodel", "a": 6, "b": 7, "split": [[6], [5, 2]]}],
        [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 5, "hit": [3, 5]}, {"k": "counters", "n": 17}],
        [{"k": "column", "op": "x", "a": "3,456", "b": "3"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "3,456"}, {"k": "base10", "a": 3456, "op": "show"}],
        [{"k": "barmodel", "mode": "share", "total": 30, "groups": 5, "each": 6}, {"k": "fractionbar", "den": 5, "shaded": 2}, {"k": "barbuilder", "target": {"mode": "share", "total": 30, "groups": 5, "each": 6, "k": "barmodel"}}],
    ],
    "prereq": [
        [{"k": "barmodel", "mode": "equal", "groups": 6, "each": 0.3, "total": "?", "unit": ""}, {"k": "column", "op": "x", "a": "0.3", "b": "6", "mode": "steps"}, {"k": "pvchart", "digits": "0.3", "cols": ["O", "t"]}],
        [{"k": "barmodel", "mode": "share", "total": 8.4, "groups": 4, "each": "?", "unit": ""}, {"k": "column", "op": "÷", "a": "8.4", "b": 4, "mode": "steps"}, {"k": "pvchart", "digits": "8.4", "cols": ["O", "t"]}],
        [{"k": "barmodel", "mode": "equal", "groups": 5, "each": 0.3, "total": "?", "unit": "kg"}, {"k": "barbuilder", "story": "5 bags. Each is 0.3 kg. Find the total. × ÷", "target": {"mode": "equal", "groups": 5, "each": 0.3, "total": "?", "unit": "kg", "k": "barmodel"}}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "equal", "groups": 7, "each": 0.18, "total": "?", "unit": "kg"}, {"k": "column", "op": "x", "a": "0.18", "b": "7", "mode": "steps"}, {"k": "pvchart", "digits": "0.18", "cols": ["O", "t", "h"]}],
        [{"k": "barbuilder", "story": "Rashid helped wash the car 7 times. Rashid earned QR 29.40 and got the same amount each time. How much did Rashid get each time?", "target": {"mode": "share", "total": 29.4, "groups": 7, "each": "?", "unit": "QR", "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": 29.4, "groups": 7, "each": "?", "unit": "QR"}, {"k": "column", "op": "÷", "a": "29.40", "b": 7, "mode": "steps"}],
        [{"k": "barbuilder", "story": "A box of chocolates costs 4 times as much as a chocolate bar. Together they cost QR 7.55. How much more is the box than the bar?", "target": {"mode": "compare", "bars": [{"label": "Box", "value": 6.04}, {"label": "Bar", "value": 1.51}], "diff": "?", "unit": "QR", "k": "barmodel"}}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Box", "value": 6.04}, {"label": "Bar", "value": 1.51}], "diff": "?", "unit": "QR"}, {"k": "column", "op": "÷", "a": "7.55", "b": 5, "mode": "steps"}],
    ],
    "wedo": [
        [{"k": "barbuilder", "story": "3 identical marbles have a total mass of 12.6 g. What is the mass of one marble?", "target": {"mode": "share", "total": 12.6, "groups": 3, "each": "?", "unit": "g", "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": 12.6, "groups": 3, "each": "?", "unit": "g"}, {"k": "column", "op": "÷", "a": "12.6", "b": 3, "mode": "steps"}],
        [{"k": "barmodel", "mode": "equal", "groups": 8, "each": 0.7, "total": "?", "unit": "m"}, {"k": "column", "op": "x", "a": "0.7", "b": "8", "mode": "steps"}, {"k": "pvchart", "digits": "0.7", "cols": ["O", "t"]}],
        [{"k": "column", "op": "x", "a": "3.29", "b": "5", "mode": "steps"}, {"k": "pvchart", "digits": "3.29", "cols": ["O", "t", "h"]}, {"k": "numberline", "from": 16, "to": 20, "step": 0.05, "labels": [16, 17, 20], "open": True, "jumps": [[16.45, 17, "+0.55"], [17, 20, "+3"]]}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "equal", "groups": 6, "each": 0.3, "total": "?", "unit": "kg"}, {"k": "column", "op": "x", "a": "0.3", "b": "6", "mode": "steps"}, {"k": "pvchart", "digits": "0.3", "cols": ["O", "t"]}],
        [{"k": "column", "op": "x", "a": "0.12", "b": "9", "mode": "steps"}, {"k": "pvchart", "cols": ["O", "t"], "digits": "5.6"}, {"k": "base10", "a": "5.6", "op": "show", "whole": "flat"}],
        [{"k": "barbuilder", "story": "Hamad saved the same amount each week for 5 weeks. Hamad saved QR 16.65 in all. How much did Hamad save each week?", "target": {"mode": "share", "total": 16.65, "groups": 5, "each": "?", "unit": "QR", "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": 16.65, "groups": 5, "each": "?", "unit": "QR"}, {"k": "column", "op": "÷", "a": "16.65", "b": 5, "mode": "steps"}],
        [{"k": "barbuilder", "story": "4 cans of paint cost QR 19.80. Which calculation finds the cost of 1 can? Circle it.", "target": {"mode": "share", "total": 19.8, "groups": 4, "each": "?", "unit": "QR", "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": 19.8, "groups": 4, "each": "?", "unit": "QR"}, {"k": "column", "op": "÷", "a": "19.80", "b": 4, "mode": "steps"}],
        [{"k": "barbuilder", "story": "Eman jumped 4.6 m. Eman jumped twice as far as Jassim. How far did Jassim jump?", "target": {"mode": "compare", "bars": [{"label": "Eman", "value": 4.6}, {"label": "Jassim", "value": 2.3}], "diff": "?", "unit": "m", "k": "barmodel"}}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Eman", "value": 4.6}, {"label": "Jassim", "value": 2.3}], "diff": "?", "unit": "m"}, {"k": "column", "op": "÷", "a": "4.6", "b": 2, "mode": "steps"}],
        [{"k": "column", "op": "÷", "a": "23.40", "b": 5, "mode": "steps"}, {"k": "pvchart", "digits": "23.40", "cols": ["T", "O", "t", "h"]}, {"k": "multchart", "col": 5}],
        [{"k": "column", "op": "÷", "a": "2.32", "b": 8, "mode": "steps"}, {"k": "pvchart", "digits": "2.32", "cols": ["O", "t", "h"]}, {"k": "multchart", "col": 8}],
    ],
    "exit": [
        [{"k": "barbuilder", "story": "7 rods have a total length of 0.84 m. How long is one rod?", "target": {"mode": "share", "total": 0.84, "groups": 7, "each": "?", "unit": "m", "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": 0.84, "groups": 7, "each": "?", "unit": "m"}, {"k": "column", "op": "÷", "a": "0.84", "b": 7, "mode": "steps"}],
        [{"k": "barmodel", "mode": "equal", "groups": 5, "each": 1.09, "total": "?", "unit": "QR"}, {"k": "column", "op": "x", "a": "1.09", "b": "5", "mode": "steps"}, {"k": "pvchart", "digits": "1.09", "cols": ["O", "t", "h"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 42, "rows": 7}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}),
        ({"k": "counters", "n": 17}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "3,456"}, {"k": "areamodel", "a": 3456, "b": 3, "split": "place"}),
        ({"k": "sharemat", "total": 30, "groups": 5, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 30, "groups": 5, "each": 6}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": "0.3", "cols": ["O", "t"]}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 0.3, "total": "?", "unit": ""}),
        ({"k": "pvchart", "digits": "8.4", "cols": ["O", "t"]}, {"k": "barmodel", "mode": "share", "total": 8.4, "groups": 4, "each": "?", "unit": ""}),
        ({"k": "barmodel", "mode": "equal", "groups": 5, "each": 0.3, "total": "?", "unit": "kg"}, {"k": "barbuilder", "story": "5 bags. Each is 0.3 kg. Find the total. × ÷", "target": {"mode": "equal", "groups": 5, "each": 0.3, "total": "?", "unit": "kg", "k": "barmodel"}}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "0.18", "cols": ["O", "t", "h"]}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": 0.18, "total": "?", "unit": "kg"}),
        ({"k": "pvchart", "digits": "29.40", "cols": ["T", "O", "t", "h"]}, {"k": "barmodel", "mode": "share", "total": 29.4, "groups": 7, "each": "?", "unit": "QR"}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Box", "value": 6.04}, {"label": "Bar", "value": 1.51}], "diff": "?", "unit": "QR"}, {"k": "column", "op": "÷", "a": "7.55", "b": 5, "mode": "steps"}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "12.6", "cols": ["T", "O", "t"]}, {"k": "barmodel", "mode": "share", "total": 12.6, "groups": 3, "each": "?", "unit": "g"}),
        ({"k": "pvchart", "digits": "0.7", "cols": ["O", "t"]}, {"k": "barmodel", "mode": "equal", "groups": 8, "each": 0.7, "total": "?", "unit": "m"}),
        ({"k": "pvchart", "digits": "3.29", "cols": ["O", "t", "h"]}, {"k": "numberline", "from": 16, "to": 20, "step": 0.05, "labels": [16, 17, 20], "open": True, "jumps": [[16.45, 17, "+0.55"], [17, 20, "+3"]]}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "0.3", "cols": ["O", "t"]}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 0.3, "total": "?", "unit": "kg"}),
        ({"k": "pvchart", "cols": ["O", "t"], "digits": "5.6"}, {"k": "column", "op": "x", "a": "0.12", "b": "9", "mode": "steps"}),
        ({"k": "pvchart", "digits": "16.65", "cols": ["T", "O", "t", "h"]}, {"k": "barmodel", "mode": "share", "total": 16.65, "groups": 5, "each": "?", "unit": "QR"}),
        ({"k": "pvchart", "digits": "19.80", "cols": ["T", "O", "t", "h"]}, {"k": "barmodel", "mode": "share", "total": 19.8, "groups": 4, "each": "?", "unit": "QR"}),
        ({"k": "pvchart", "digits": "4.6", "cols": ["O", "t"]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Eman", "value": 4.6}, {"label": "Jassim", "value": 2.3}], "diff": "?", "unit": "m"}),
        ({"k": "pvchart", "digits": "23.40", "cols": ["T", "O", "t", "h"]}, {"k": "column", "op": "÷", "a": "23.40", "b": 5, "mode": "steps"}),
        ({"k": "pvchart", "digits": "2.32", "cols": ["O", "t", "h"]}, {"k": "column", "op": "÷", "a": "2.32", "b": 8, "mode": "steps"}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "0.84", "cols": ["O", "t", "h"]}, {"k": "barmodel", "mode": "share", "total": 0.84, "groups": 7, "each": "?", "unit": "m"}),
        ({"k": "pvchart", "digits": "1.09", "cols": ["O", "t", "h"]}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 1.09, "total": "?", "unit": "QR"}),
    ],
})
