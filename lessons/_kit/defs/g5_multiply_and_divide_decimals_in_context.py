"""G5 · Multiply and divide decimals in context.
Sources: WRM Y6 Spring Block 3 (Decimals) Step 9 teaching slides, worksheet, TA pre-teach, true or false and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn: bar models (whole unknown → multiply, one part
unknown → divide), comparison bars, column multiplication and short division grids. Money is in US dollars."""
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
             high=dict(q=f'A film starts at 4:50 and ends at 6:25. How long is it?<p class="frame">{SBOX} hour {SBOX} minutes</p>', a="1 hour 35 minutes", slide="A film starts at 4:50 and ends at 6:25. How long is it?")),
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
        dict(prompt="Ron helped wash the car 7 times. Ron earned $29.40 and got the same amount each time. How much did Ron get each time?",
             svg=bar_model(["?"] * 7, total="$29.40", fs=22, w=520),
             work=S("$29.40 ÷ 7 = $□"), a="$4.20",
             notes="SAY: “I know the whole. One part is missing, so I divide.” Short division: 29 ÷ 7 = 4 r 1, 14 ÷ 7 = 2, 0 ÷ 7 = 0. “Money keeps 2 places: $4.20, not $4.2.”"),
        dict(prompt="A box of chocolates costs 4 times as much as a chocolate bar. Together they cost $7.55. How much more is the box than the bar?",
             svg=cmp_bars([dict(name="Box", n=4, cell=""), dict(name="Bar", n=1, cell="")], unit=80, h=50, lw=80),
             work=S("5 parts = $7.55 &nbsp; 1 part = $□", "3 parts = $□"), a="1 part = $1.51. The box costs 3 parts more: $4.53.",
             notes="SAY: “Box and bar together are 5 equal parts: $7.55 ÷ 5 = $1.51.” Point: “The box is 3 parts longer than the bar.” $1.51 × 3 = $4.53."),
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
        dict(prompt="Comics cost $3.29 each. Sam buys 5 comics. Sam pays with a $20 bill. How much change does Sam get?",
             work=S("$3.29 × 5 = $□", "$20 − $□ = $□"), a="$16.45. $20 − $16.45 = $3.55.",
             notes="SAY: “Two steps. First the cost of 5 comics: multiply.” $16.45. “Then the change: subtract from $20.” Count on: $16.45 → $17 is $0.55, → $20 is $3: $3.55."),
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
        dict(stars=1, prompt="Huan saved the same amount each week for 5 weeks. Huan saved $16.65 in all. How much did Huan save each week?",
             svg=bar_model(["?"] * 5, total="$16.65", fs=24, w=420),
             work=S("$16.65 ÷ 5 = $□"), a="$3.33"),
        dict(stars=2, prompt="4 cans of paint cost $19.80. How much does one can cost?",
             svg=bus("19.80", 4),
             work=S("One can costs $□"), a="$4.95"),
        dict(stars=2, prompt="Eva jumped 4.6 m. Eva jumped twice as far as Jack. How far did Jack jump?",
             svg=cmp_bars([dict(name="Eva", n=2, cell="", right="4.6 m"), dict(name="Jack", n=1, cell="", right="?")], unit=110, h=46, lw=86),
             work=S("Jack jumped □ m"), a="2.3 m"),
        dict(stars=2, prompt="Shop A: 5 cans of paint for $23.40. Shop B: 3 cans for $14.01. Which shop is cheaper for one can?",
             work=S("A: one can $□", "B: one can $□") + choices(["Shop A", "Shop B"]), a="A: $4.68. B: $4.67. Shop B is cheaper (by 1 cent)."),
        dict(stars=3, prompt="It costs $2.32 to make 8 key rings. They sell in boxes of 5 for $3.20. How much profit is made on each key ring?",
             work=S("Cost of 1: $□", "Price of 1: $□", "Profit: $□"), a="Cost $0.29. Price $0.64. Profit $0.35."),
        dict(stars=3, prompt="A pear has 5 times the mass of a plum. Together they have a mass of 0.12 kg. How much heavier is the pear?",
             svg=cmp_bars([dict(name="Pear", n=5, cell=""), dict(name="Plum", n=1, cell="")], unit=62, h=44, lw=90),
             work=S("1 part = □ kg", "Difference = □ kg"), a="6 parts = 0.12 kg, so 1 part = 0.02 kg. The pear is 4 parts heavier: 0.08 kg."),
    ],
    exit=[
        dict(wide=True, prompt="7 rods have a total length of 0.84 m. How long is one rod? Draw the bar.",
             work='<div class="drawbox"></div>' + S("□ ÷ □ = □ m"), a="0.84 ÷ 7 = 0.12 m"),
        dict(wide=True, prompt="A bottle of milk costs $1.09. How much do 5 bottles cost?",
             work=S("□ × □ = $□"), a="$1.09 × 5 = $5.45"),
    ],
)

# ---------- Guide D (Y6 Spr B3 Step 9), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 3 · Step 9 · Multiply and divide decimals in context"
L["guide_url"] = "https://drive.google.com/file/d/1sgS7n4qJb24e5zozLXdGh321S6m05dU6/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Draw a bar model to decide the operation: the whole is unknown → multiply; one equal part is unknown → divide; then calculate with the decimal point lined up. “When the whole is unknown, I multiply. When the parts are unknown, I divide.”</p>
<div class="dnm"><b>Do not miss:</b> money and measures keep their decimal places ($4.20, not $4.2). Two-step problems need both steps.</div>
<h4>Key model</h4><p>Bar model (equal parts and a total) and comparison bars.</p>
<h4>Avoid</h4><p>Guessing the operation from key words. Stopping after one step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, geometry, time, number patterns.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>0.3 × 6 = 1.8.</li><li>8.4 ÷ 4 = 2.1.</li><li>5 bags of 0.3 kg: the whole is unknown, so ×.</li></ul>
<div class="dnm"><b>Gate:</b> students must multiply and divide a decimal by a whole number. If not, go back to the counters from Divide decimals by integers.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>total</b> = the whole amount</li><li><b>each</b> = one equal part</li><li><b>bar model</b> = a drawing of the whole and its parts</li></ul>
<h4>Routine</h4><p>Read → draw the bar → mark what you know and the ? → choose × or ÷ → calculate → answer with units.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Bananas: whole unknown, 0.18 × 7 = 1.26 kg.</li><li>Car wash: part unknown, $29.40 ÷ 7 = $4.20.</li><li>Box and bar: 5 parts = $7.55, difference 3 parts = $4.53.</li></ol>
<h4>Watch for</h4><ul><li><b>Wrong operation:</b> “Draw the bar. Is the whole or a part missing?”</li><li><b>$4.2:</b> “Money needs 2 places: keep the 0.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says “The ___ is missing.” Partner B says “So we ___.” Then both calculate.</p>
<h4>Watch for</h4><ul><li><b>Stops after one step (comics):</b> “You found the cost. Now the change.”</li><li><b>Perimeter ÷ 2:</b> “How many sides does a square have?”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Whole missing or part missing?” then “× or ÷?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Squared paper and counters on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: one-step × and ÷ with a bar. Leave ★★★ (profit, pear and plum) until one-step problems are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>0.84 ÷ 7 = 0.12 m. Shows: chooses ÷ when a part is unknown.</li><li>$1.09 × 5 = $5.45. Shows: chooses × when the whole is unknown; 2 places for money.</li></ul>
<h4>Show call</h4><p>Show $18.60 ÷ 3 answered as $6.2. “Is this right for money? What is missing?” ($6.20)</p>""",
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
    _gd(point="Part unknown: $29.40 ÷ 7 = $4.20.", say="“I know the whole. One part is missing, so I divide.”",
        student="“I know the total, so I divide.”",
        steps="1. Draw 7 parts, total $29.40. 2. ? is one part: ÷. 3. Short division. 4. $4.20.",
        ell="Teach “the same each time” = equal parts.", tier2="Play money shared into 7 piles.",
        watch="Writing $4.2. “Money needs 2 places: $4.20.”"),
    _gd(point="Box + bar = 5 equal parts.", say="“How many equal parts altogether?”",
        student="“The box is 3 parts more than the bar.”",
        steps="1. 5 parts = $7.55. 2. 1 part = $1.51. 3. Difference = 3 parts = $4.53.",
        ell="Teach “4 times as much” with the bars.", tier2="Cut 5 paper strips; share $7.55.",
        watch="Answering $6.04 (the box). “How much MORE? Compare the bars.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Part unknown: 12.6 ÷ 3 = 4.2 g.", say="“Whole or part missing?”",
        ell="Frame: “I know the total, so I divide.”", tier2="Counters: 12 ones, 6 tenths into 3.",
        watch="Multiplying (37.8). “Is one marble heavier than all 3?”"),
    _gd(point="Whole unknown: 0.7 × 8 = 5.6 m.", say="“7 tenths × 8 = 56 tenths.”",
        ell="Frame: “I know one table, so I multiply.”", tier2="Tenths strip: 8 lots of 0.7.",
        watch="Writing 0.56. “56 tenths is 5 wholes and 6 tenths.”"),
    _gd(point="Two steps: × then −.", say="“First the cost of 5. Then the change.”",
        ell="Teach “change” = money back. Teach “bill”.", tier2="Play money; count on from $16.45.",
        watch="Stopping at $16.45. “You found the cost. Now the change.”"),
    _gd(point="Square: 4 equal sides, ÷ 4.", say="“How many equal sides?”",
        ell="Teach “perimeter” = all the way round.", tier2="Draw the square; label each side ?.",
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
    _gd(point="Part unknown: $16.65 ÷ 5.",
        steps="1. ? is one part: ÷. 2. 16 ÷ 5 = 3 r 1. 3. 16 dimes ÷ 5 = 3 r 1. 4. 15 cents ÷ 5 = 3.",
        tell="“The total is given. Find one week.”",
        ell="Teach “each week”.", tier2="Play money into 5 piles.",
        watch="Multiplying. “Is one week more than all 5?”"),
    _gd(point="★★ Part unknown: $19.80 ÷ 4.",
        steps="1. 19 ÷ 4 = 4 r 3. 2. 38 dimes ÷ 4 = 9 r 2. 3. 20 cents ÷ 4 = 5. 4. $4.95.",
        tell="“$19.80 has 0 cents. Exchange the 2 dimes left for 20 cents and keep dividing.”",
        ell="Frame: “I know the total, so I divide.”", tier2="Times table square: the 4 row.",
        watch="Writing $4.9 r 2. “Keep going into the cents.”"),
    _gd(point="★★ Twice as far: Jack's bar is half Eva's.",
        steps="1. Eva = 2 parts = 4.6 m. 2. Jack = 1 part. 3. 4.6 ÷ 2 = 2.3 m.",
        tell="“Look at the bars: who jumped further?”",
        ell="Teach “twice as far as” with the bars.", tier2="Fold a 4.6 strip in half.",
        watch="Multiplying (9.2 m). “Eva jumped further, so Jack's is smaller.”"),
    _gd(point="★★ Find one can at each shop, then compare.",
        steps="1. $23.40 ÷ 5 = $4.68. 2. $14.01 ÷ 3 = $4.67. 3. The smaller is cheaper.",
        tell="“Compare one can, not the whole price.”",
        ell="Teach “cheaper” = costs less.", tier2="Do Shop A with the teacher first.",
        watch="Choosing B because $14.01 is less. “That is for 3 cans, not 1.”"),
    _gd(point="★★★ Two divisions, then subtract.",
        steps="1. $2.32 ÷ 8 = $0.29. 2. $3.20 ÷ 5 = $0.64. 3. $0.64 − $0.29 = $0.35.",
        tell="“Profit = price − cost. Find both for ONE key ring.”",
        ell="Teach “cost”, “price”, “profit”.", tier2="Give the 3-row plan; do one row at a time.",
        watch="Subtracting the totals ($0.88). “Make both for one key ring first.”", reveals="Plans a multi-step problem. Skip if overloaded."),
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
    _gd(point="Whole unknown: $1.09 × 5 = $5.45.", reveals="Chooses × and keeps 2 places for money.",
        ell="Read it aloud. Teach “bottle”.", tier2="Allow squared paper.",
        watch="$5.405 or $0.545. Note it: re-teach lining up the point."),
]): p["guide"] = g
