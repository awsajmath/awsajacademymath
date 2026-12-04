"""G2 · Use arrays.
Sources: WRM Y3 Autumn Block 3 Step 2 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
answers, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: counter arrays read
by rows and by columns (with a line through each row or column), loose counters, number cards and drawing boxes."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g2_mult import groups, label, draw_box, roomy, vis, frame, BLUE, RED, GRN, YEL, ORG, TEAL
from lessons import coins_svg
from defs._yb03 import W, eq, calc, picks, upgrade, pv3, shown
from defs._w10_g2g3 import arr, scatter, card_row, WR


def mult():
    return frame(f'{BOX} × {BOX} = {BOX}')


def rows_of(word="rows"):
    return frame(f'{BOX} {word} of {BOX}')


def add(k):
    return frame(' + '.join([SBOX] * k) + f' = {SBOX}')


ROWS_COLS = svg.side_by_side(label(arr(3, 5, r=12, gap=34, lines="rows"), "3 rows of 5", 22),
                             label(arr(3, 5, r=12, gap=34, lines="cols"), "5 columns of 3", 22), gap=40)

L = dict(
    id="G2_Use_arrays", warm_h=30, check_h=48,
    tools=["counters", "grid", "dots", "multchart"],
    grade="Grade 2",
    title="Use arrays",
    ican="I can read an array in rows and in columns.",
    ccss="2.OA.C.4",
    wrm="WRM Year 3 · Autumn Block 3 · Step 2",
    warm_domains=["Subtract", "Place value", "Money", "Time"],
    prereq=[
        dict(q=f'<div class="vis">{groups(4, 2, r=8)}</div><p class="big">4 groups of 2 = {SBOX}</p>', a="8", slide="4 groups of 2 = ___"),
        dict(q="Find the total." + eq("5 + 5 + 5 = {B}"), a="15", slide="Find the total. 5 + 5 + 5 = ___", calc=False),
        dict(q=f'Is it a row or a column?<div class="vis">{arr(1, 5, r=11, gap=30, color=BLUE)}</div>{choices(["row", "column"])}', a="row (it goes across)", slide="Is it a row or a column?"),
    ],
    intro=dict(
        vocab=[("row", "goes across ↔"), ("column", "goes down ↕"), ("array", "equal rows and equal columns")],
        svg=ROWS_COLS,
        rule="One array, two multiplications. 3 rows of 5: 3 × 5 = 15. 5 columns of 3: 5 × 3 = 15.",
        stem="There are ___ rows of ___. There are ___ columns of ___. ___ × ___ = ___ and ___ × ___ = ___.",
    ),
    ido=[
        dict(prompt="Tiny makes an array with 15 counters. Read the rows.", svg=arr(3, 5, r=13, gap=38, lines="rows"),
             work=frame(f'5 + 5 + 5 = {BOX}') + frame(f'3 × 5 = {BOX}'), a="3 rows of 5. 5 + 5 + 5 = 15. 3 × 5 = 15",
             notes="DO: Sweep a hand across each row. SAY: 'A row goes across.' ASK: 'How many rows?' (3). 'How many in each row?' (5). Write 5 + 5 + 5 = 15. SAY: '3 rows of 5. 3 × 5 = 15.'"),
        dict(prompt="Now read the columns.", svg=arr(3, 5, r=13, gap=38, lines="cols"),
             work=frame(f'3 + 3 + 3 + 3 + 3 = {BOX}') + frame(f'5 × 3 = {BOX}'), a="5 columns of 3. 3 + 3 + 3 + 3 + 3 = 15. 5 × 3 = 15",
             notes="DO: Sweep a hand down each column. SAY: 'A column goes down.' ASK: 'How many columns? How many in each?' Write 3 + 3 + 3 + 3 + 3 = 15. SAY: '5 columns of 3. 5 × 3 = 15.' ASK: 'Same counters. Same total?' (Yes: 3 × 5 = 5 × 3.)"),
    ],
    wedo=[
        dict(wide=True, prompt="Write two multiplications for the array.", svg=arr(3, 4, r=13, gap=38, color=GRN),
             work=mult() + mult(),
             a="3 rows of 4: 3 × 4 = 12. 4 columns of 3: 4 × 3 = 12",
             notes="Partner A sweeps across and says the rows fact. Partner B sweeps down and says the columns fact. ASK: 'Are the totals the same?' (12 and 12.)"),
        dict(prompt="14 counters. Can you make 4 equal rows?", svg=scatter(14, w=320, h=120),
             work=yes_no() + frame(f'{BOX} rows of {BOX}'), a="No (4 rows of 3 is 12, 2 left over). Yes: 2 rows of 7 or 7 rows of 2",
             notes="DO: Deal 14 counters into 4 rows: 4, 4, 3, 3. ASK: 'Are the rows equal?' (No.) SAY: 'Not every number of rows works. Every row must be the same.' Then find one that works together: 2 rows of 7."),
        dict(prompt="Draw an array for 2 × 6.", svg=WR(draw_box(300, 170)),
             work=frame(f'2 × 6 = {BOX}'), a="2 rows of 6. 2 × 6 = 12",
             notes="SAY: '2 × 6: 2 rows of 6.' Draw the first row of 6 dots together, then the second row lined up under it. ASK: 'Is every row the same? Are the columns straight?'"),
        dict(wide=True, prompt="Tiny says 5 × 5 = 24. What mistake has Tiny made?", svg=arr(5, 5, r=12, gap=32, counts=[5, 5, 5, 5, 4]),
             work=choices(["The rows are not equal.", "Tiny counted wrong."]) + frame(f'5 × 5 = {BOX}'), a="The rows are not equal (the last row has 4). It is not an array. 5 × 5 = 25",
             notes="ASK: 'Count each row.' (5, 5, 5, 5, 4.) SAY: 'The last row has 4. The rows are not equal, so it is not an array, and it is not 5 × 5.' ASK: 'What is 5 × 5?' (25.)"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the multiplication for the rows.", svg=arr(4, 6, r=11, gap=30, color=ORG, lines="rows"),
             work=mult(), a="4 rows of 6. 4 × 6 = 24"),
        dict(stars=1, prompt="Write the multiplication for the columns.", svg=arr(3, 4, r=12, gap=34, color=BLUE, lines="cols"),
             work=mult(), a="4 columns of 3. 4 × 3 = 12"),
        dict(stars=1, prompt="Write two multiplications for the array.", svg=arr(2, 4, r=13, gap=38),
             work=mult() + mult(), a="2 × 4 = 8 and 4 × 2 = 8"),
        dict(stars=2, prompt="Draw an array for 3 + 3 + 3 + 3 + 3 = 15.", svg=WR(draw_box(260, 220)),
             work=frame(f'{BOX} × 3 = 15'), a="5 rows of 3. 5 × 3 = 15"),
        dict(stars=2, prompt="Draw an array to show 3 × 10. Write both facts.", svg=WR(draw_box(320, 200)),
             work=mult() + mult(), a="3 rows of 10. 3 × 10 = 30 and 10 × 3 = 30"),
        dict(stars=2, wide=True, prompt="Circle the cards that match the array.",
             svg=svg.side_by_side(arr(4, 5, r=16, gap=42, color=GRN), svg.stack(card_row(["5 + 5 + 5 + 5", "4 × 5", "4 × 4"], fs=28, h=58), card_row(["5 × 4", "4 + 4 + 4 + 4 + 4", "25"], fs=28, h=58), gap=16), gap=36),
             work=frame(f'Total = {BOX}'), a="5 + 5 + 5 + 5, 4 × 5, 5 × 4, 4 + 4 + 4 + 4 + 4. The total is 20"),
        dict(stars=3, prompt="Tiny says 4 × 5 = 14. Circle Tiny's mistake.", svg=arr(4, 5, r=12, gap=32, hollow=True),
             work=picks("The middle is empty.", "The rows are equal.") + frame(f'4 × 5 = {BOX}'), a="The middle is empty, so it is not an array. 4 × 5 = 20"),
        dict(stars=3, multistep=True, prompt="Mo has 8 counters. Mo gets 10 more. Find 2 arrays Mo can make with all of them.",
             work="", a="18 counters. 2 × 9, 9 × 2, 3 × 6, 6 × 3 (also 1 × 18, 18 × 1)"),
    ],
    exit=[
        dict(wide=True, prompt="Write two multiplications for the array: 4 rows of 10.",
             work=vis(arr(4, 10, r=10, gap=27, color=BLUE)) + mult() + mult(), a="4 × 10 = 40 and 10 × 4 = 40"),
        dict(wide=True, prompt="Can you make 5 equal rows with 12 counters? Circle why.",
             work=vis(scatter(12, w=300, h=100)) + yes_no() + picks("The rows are not equal.", "The rows are equal."), a="No: the rows would not be equal (5 rows of 2 is 10, 5 rows of 3 is 15)"),
    ],
)

# ---------- Guide D (Y3 Aut B3 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 3 · Step 2 · Use arrays"
L["guide_url"] = "https://drive.google.com/file/d/1sDKojTe5RRL9eHda5xIkYbblAKcKIIum/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>An array has equal rows and equal columns, so one array can be read two ways: “There are ___ rows of ___ and ___ columns of ___; ___ × ___ = ___ and ___ × ___ = ___.”</p>
<div class="dnm"><b>Do not miss:</b> one array = two multiplications with the same total (3 × 5 = 5 × 3). Rows and columns must be equal and filled.</div>
<h4>Key model</h4><p>Counters in an array, read by rows, then by columns.</p>
<h4>Avoid</h4><p>Rushing to the × fact before saying the repeated addition. Saying the two facts give different totals.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: subtract, place value, money, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Equal groups: 4 groups of 2.</li><li>Repeated addition: 5 + 5 + 5.</li><li>Row or column?</li></ul>
<div class="dnm"><b>Gate:</b> if “groups of” and repeated addition are not secure, stay here. Run the instructional assistant pre-teach: 2 rows of 3 beside 6 loose counters. “Which is easier to count? Why?”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>row</b> = goes across ↔</li><li><b>column</b> = goes down ↕</li><li><b>array</b> = equal rows and equal columns</li></ul>
<h4>Teacher words</h4><ul><li>“How many rows? How many in each row?”</li><li>“Now look at the columns: how many, how many in each?”</li><li>“Write it as an addition, then as a multiplication.”</li><li>“What do you notice about 3 × 5 and 5 × 3?”</li></ul>
<h4>Routine</h4><p>Build it, point and count, say the two facts, write them. Gesture: sweep across for a row, down for a column.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Build the array in equal rows.</li><li>Count the rows and how many in each.</li><li>Write the repeated addition, then the × fact.</li><li>Read the columns; write the second fact.</li><li>Compare: same total, so 3 × 5 = 5 × 3.</li></ol>
<h4>Watch for</h4><ul><li><b>Row and column swapped:</b> gesture across and down; chorus.</li><li><b>Miscounting:</b> point and count one row, then one column.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A reads the rows, partner B reads the columns; swap.</p>
<h4>Watch for</h4><ul><li><b>Unequal rows (Tiny's 5 × 5 = 24):</b> “Does every row have the same number?”</li><li><b>3 × 4 and 4 × 3 thought different:</b> turn the array; recount.</li></ul>
<h4>If stuck</h4><p>Use a small 2 × 3 array first, then return.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters on the tables to build each array.</p>
<h4>Skip if overloaded</h4><p>Protect: read rows, read columns, write both facts, and one non-example. Leave the card match and Mo's 18 until reading one array both ways is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 rows of 10: 4 × 10 = 40 and 10 × 4 = 40. Shows: one array as two facts.</li><li>12 counters, 5 equal rows? No: the rows would not be equal. Shows: reasoning about non-examples.</li></ul>
<h4>Show call</h4><p>Show 2 rows of 7. “Say two multiplications for this array. How do you know they are equal?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ rows of ___.” “There are ___ columns of ___.” “I can see ___ × ___ and ___ × ___.” “They are equal because the total is the same.”</p><h4>Support</h4><p>Counters, squared paper and a ruler for drawing straight rows.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have base 10, play dirham coins (1, 5, 10, 25, 50 dh) and a clock on the table.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: row, column, array.", point="One array, two multiplications, same total: the counters do not change when we read them a different way.",
                       ell="Pre-teach 3 words only: row (sweep across), column (sweep down), array. Students copy the gesture as they say the word.",
                       student="“There are ___ rows of ___. There are ___ columns of ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: build the array with counters first. Keep it visible while writing both facts.")
for p, g in zip(L["prereq"], [
    _gd(point="“Groups of” means equal groups.", say="“4 groups of 2. Count in 2s.”",
        ell="Frame: “4 groups of 2 is ___.” Point to each group as you say it.",
        tier2="Count in 2s on fingers: 2, 4, 6, 8.",
        watch="Answering 6 (4 + 2). Response: “4 groups, 2 in each. Count them all.”",
        stuck="Gate: if equal groups are not secure, go back to making equal groups with counters."),
    _gd(point="Repeated addition of the same number.", say="“5 + 5 + 5. Count in 5s.”",
        ell="Read it chorally: “5 plus 5 plus 5.” Frame: “Three 5s is ___.”",
        tier2="Count in 5s on a hand: 5, 10, 15.",
        watch="Answering 10 (adding two 5s). Response: “Touch each 5. How many 5s?”"),
    _gd(point="A row goes across; a column goes down.", say="“Sweep your hand. Across or down?”",
        ell="Gesture: arm across for “row”, arm down for “column”. Chorus each word.",
        tier2="Forced choice with the gesture: “Across is a row. Is this across?”",
        watch="Calling it a column. Response: “It goes across, like a row of chairs.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Read the rows: repeated addition, then × fact.", say="“How many rows? How many in each row?”",
        student="“There are 3 rows of 5. 5 + 5 + 5 = 15. 3 × 5 = 15.”",
        ell="Sweep across each row while saying “row”. Frame: “There are ___ rows of ___.”",
        tier2="Cover all but the top row; count it, then uncover one row at a time.",
        steps="1. Count the rows. 2. Count one row. 3. Write the addition. 4. Write rows × in each.",
        watch="Writing 3 + 3 + 3. Response: “Each row has 5. Write 5 for each row.”"),
    _gd(point="Read the columns: the other fact, same total.", say="“Now look at the columns. Same counters, same total?”",
        student="“There are 5 columns of 3. 5 × 3 = 15. 3 × 5 = 5 × 3.”",
        ell="Sweep down each column while saying “column”. Frame: “3 × 5 and 5 × 3 are equal because ___.”",
        tier2="Turn the paper a quarter turn to show the columns become rows.",
        watch="Thinking 5 × 3 is a different total. Response: “Same counters. Count them: still 15.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="One array, two facts.", say="“Read across, then read down.”",
        student="“I can see 3 × 4 and 4 × 3. They are both 12.”",
        ell="Partners use the frame: “There are ___ rows of ___.” then “___ columns of ___.”",
        tier2="Give a 3 × 4 array of counters; move a ruler across, then down.",
        watch="Writing 3 × 4 twice. Response: “Now count the columns. How many columns?”"),
    _gd(point="Not every number of rows works: rows must be equal.", say="“Deal them into 4 rows. Are the rows equal?”",
        student="“No, I can't make 4 equal rows. I can make 2 rows of 7.”",
        ell="Pre-teach “left over”. Frame: “I can make ___ rows of ___.”",
        tier2="Give 14 real counters to deal into 4 rows.",
        watch="Saying yes and making rows of 4, 4, 3, 3. Response: “Is every row the same?”"),
    _gd(point="Draw an array: rows first, lined up.", say="“2 × 6 is 2 rows of 6.”",
        student="“I drew 2 rows of 6. 2 × 6 = 12.”",
        ell="Frame: “I drew ___ rows of ___.”",
        tier2="Give squared paper: one dot per square.",
        steps="1. Draw a row of 6 dots. 2. Draw the next row under it. 3. Check the columns line up.",
        watch="Drawing 6 rows of 2. Response: “The first number is the rows. How many rows?”"),
    _gd(point="An array must have equal rows.", say="“Count each row. Are they all 5?”",
        student="“The rows are not equal. 5 × 5 = 25.”",
        ell="Pre-teach “mistake”. Frame: “Tiny's mistake is ___.”",
        tier2="Write the count at the end of each row.",
        watch="Agreeing 5 × 5 = 24. Response: “Count each row: 5, 5, 5, 5, 4. Is it 5 rows of 5?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read an array by rows.",
        steps="1. Count the rows. 2. Count one row. 3. Write rows × in each. 4. Count all to check.",
        tell="“A row goes across. Count along one line.”",
        ell="Sweep across with a finger: “one row, two rows…”",
        tier2="Cover all but one row with paper.",
        watch="Writing 6 rows of 4. Response: “How many lines across? That is the rows.”"),
    _gd(point="Read an array by columns.",
        steps="1. Count the columns. 2. Count one column. 3. Write columns × in each. 4. Count all to check.",
        tell="“A column goes down. Count down one line.”",
        ell="Sweep down with a finger: “one column, two columns…”",
        tier2="Give a ruler to hold down each column.",
        watch="Writing 3 columns of 4 (reading rows). Response: “Columns go down. Count the lines down.”"),
    _gd(point="Both repeated additions and both facts.",
        steps="1. Count the rows: 2 rows of 4. 2. Write 2 × 4. 3. Count the columns: 4 columns of 2. 4. Write 4 × 2.",
        tell="“Count the columns: four columns means four 2s.”",
        ell="Frame: “4 columns of 2 is ___. 2 rows of 4 is ___.”",
        tier2="Build it with 8 counters; move a column apart at a time.",
        watch="Writing 2 × 4 = 6 (adding the numbers). Response: “2 rows of 4. Count them: 8.”"),
    _gd(point="★★ Draw an array for a fact.",
        steps="1. Count the 3s: there are 5. 2. Draw a row of 3 dots. 3. Draw 4 more rows under it. 4. Write 5 × 3 = 15.",
        tell="“Line up the dots so the columns are straight.”",
        ell="Frame: “I drew ___ rows of ___.”",
        tier2="Draw on squared paper, one dot per square.",
        watch="Rows with 2, 3, 4 dots. Response: “Every row must have 3. Check each row.”"),
    _gd(point="★★ Draw an array and write both facts.",
        steps="1. Draw 3 rows of 10. 2. Count in 10s. 3. Write 3 × 10. 4. Read the columns: 10 × 3.",
        tell="“Count in 10s for the rows. The columns fact has the same total.”",
        ell="Frame: “I can see ___ × ___ and ___ × ___.”",
        tier2="Use 3 ten frames or 3 tens rods as the rows.",
        watch="Writing 10 × 3 = 13. Response: “10 columns of 3. Count in 3s or use the rows: 30.”"),
    _gd(point="★★ Find every way to write the array.",
        steps="1. Count rows and in each: 4 rows of 5. 2. Find the total. 3. Circle each card that gives the same.",
        tell="“More than one card is right. Check every card.”",
        ell="Read each card aloud before deciding. Frame: “This matches because ___.”",
        tier2="Give the cards cut out; sort into “matches” and “does not match”.",
        watch="Circling 4 × 4 or 25. Response: “How many in each row? Count all: is it 16 or 25?”",
        reveals="Whether the student links repeated addition, both facts and the total."),
    _gd(point="★★★ An array is filled in, not just the outside.", student="“The middle is empty. A full array of 4 × 5 is 20.”",
        steps="1. Count each row. 2. Is every row full? 3. Say Tiny's mistake. 4. Work out 4 × 5.",
        tell="“Look at the middle. Is every row full?”",
        ell="Pre-teach “middle” and “empty”. Frame: “Tiny's mistake is ___.”",
        tier2="Give counters to fill the gaps, then count all.",
        watch="Agreeing 4 × 5 = 14. Response: “Fill every row and column. How many now?”",
        reveals="Whether the student knows an array is complete equal rows."),
    _gd(point="★★★ Find all the arrays for 18.", say="“8 and 10 more. Then try 2 rows, 3 rows…”",
        steps="1. Add: 8 + 10 = 18. 2. Try 2 rows. 3. Try 3 rows. 4. Write each fact.",
        tell="“Use all 18. Every row must be the same.”",
        ell="Frame: “Mo can make ___ rows of ___.”",
        tier2="Give 18 real counters to arrange.",
        watch="Using 8 counters only. Response: “Mo gets 10 more. How many now?”",
        reveals="Systematic search for arrays. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Read one array as two facts.",
        ell="Read the prompt aloud. Point to “rows” and sweep across.",
        tier2="Allow a ruler to cover rows.",
        watch="Writing 4 × 10 twice. Response: “Now read the columns.”",
        reveals="Reads one array as two facts: 4 × 10 = 40 and 10 × 4 = 40."),
    _gd(point="Rows must be equal.",
        ell="Frame: “No, because the rows are not ___.”",
        tier2="Allow 12 counters to try it.",
        watch="Saying yes with rows of 3, 3, 2, 2, 2. Response: “Are the rows equal?”",
        reveals="Reasons about non-examples."),
]): p["guide"] = g

L["warm4"] = [
    W(calc("14 − 6"), "8", "14 − 6 = ___", "Subtract", "fluency", calc=True),
    W(f'Write the number.<div class="vis">{shown(pv3(2, 5, 3, r=15))}</div>' + eq("{B}"), "253", "Write the number: 2 hundreds, 5 tens, 3 ones. ___", "Place value", "last week"),
    W(f'Count the money.<div class="vis">{coins_svg([10, 10, 5, 1, 1, 1], grade="Grade 2")}</div>' + eq("{B} dirhams"), "28 dirhams",
      "Count the money: 10 dh, 10 dh, 5 dh, 1 dh, 1 dh, 1 dh. ___ dirhams", "Money", "last term"),
    W(f'Write the time.<div class="vis">{svg.clock(11, 0)}</div>' + eq("{B} o’clock"), "11 o’clock", "Write the time. ___ o’clock", "Time", "last month"),
]
L["student_intro"] = "In this lesson we will read an array in rows and in columns. One array shows two multiplications."

# Upgrade (24 Nov): a student-facing Introduce line on every note, a 'why' on the teaching point, tools set up with the numbers.
upgrade(L, {
    "prereq": [
        ("In this problem we count 4 groups of 2.", "Equal groups are the start of an array: each row is one group.", [{"k": "equalgroups", "groups": 4, "each": 2, "total": "?", "answer": 8}]),
        ("In this problem we add 5 three times.", "Adding the same number again is what a row-by-row count does.", [{"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": [0, 5, 10, 15], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"]]}]),
        ("In this problem we decide: row or column?", "A row goes across, like a line of chairs; a column goes down.", [{"k": "array", "rows": 1, "cols": 5}]),
    ],
    "ido": [
        ("In this problem we read the rows of an array.", "Each row is an equal group, so 3 rows of 5 is 5 + 5 + 5 and 3 × 5.", [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}]),
        ("In this problem we read the columns of the same array.", "The same counters read down give 5 groups of 3, so the total stays 15.", [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [5, 3]}]),
    ],
    "wedo": [
        ("In this problem we write two multiplications for one array.", "Reading across and down uses the same counters, so 3 × 4 = 4 × 3.", [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}]),
        ("In this problem we try to make 4 equal rows with 14 counters.", "An array needs every row the same, so some numbers of rows do not work.", [{"k": "counters", "n": 14, "rows": 4}]),
        ("In this problem we draw an array for 2 × 6.", "The first number is the rows; lining up the dots makes the columns.", [{"k": "array", "rows": 2, "cols": 6, "showTotal": True}]),
        ("In this problem we find Tiny's mistake.", "If one row is short, it is not equal groups, so it is not 5 × 5.", [{"k": "array", "rows": 5, "cols": 5, "showTotal": True}]),
    ],
    "youdo": [
        ("In this problem we read the rows of an array.", None, [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}]),
        ("In this problem we read the columns of an array.", None, [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}]),
        ("In this problem we write both additions and both multiplications.", None, [{"k": "array", "rows": 2, "cols": 4, "showTotal": True}]),
        ("In this problem we draw an array for 3 + 3 + 3 + 3 + 3 = 15.", "Each 3 in the addition is one row of the array (CCSS assessment format: an array from a repeated addition).", [{"k": "array", "rows": 5, "cols": 3, "showTotal": True}]),
        ("In this problem we draw an array for 3 × 10.", None, [{"k": "array", "rows": 3, "cols": 10, "showTotal": True}]),
        ("In this problem we circle every card that matches the array.", None, [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}]),
        ("In this problem we find Tiny's mistake.", None, [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}]),
        ("In this problem we find arrays for 18 counters.", None, [{"k": "counters", "n": 18, "rows": 6}, {"k": "array", "rows": 3, "cols": 6}]),
    ],
    "exit": [
        ("In this problem we write two multiplications for 4 rows of 10.", None, [{"k": "array", "rows": 4, "cols": 10, "showTotal": True}]),
        ("In this problem we decide if 12 counters make 5 equal rows.", None, [{"k": "counters", "n": 12, "rows": 5}]),
    ],
})


# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides (def-only)
from lessons import _gd as _gd_s


class _Gs(str):
    pass


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _G(**kw):
    g = _Gs(_gd_s(**kw)); g.kw = kw
    return g


def _add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide")
            kw = dict(getattr(g, "kw", None) or {})
            if kw:
                kw["support"] = s
                p["guide"] = _G(**kw)
            else:                                   # an older note string: add the card after it
                assert g, (L["id"], sec, "no guide")
                p["guide"] = str(g) + _gd_s(support=s)


AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}


def _arr(r, c, both=True, extra=None):
    """support card: an r by c array read by rows (and by columns)."""
    t = r * c
    conc = [f"Put {t} counters in {r} rows of {c}.", f"Slide a ruler across each row: {' + '.join([str(c)] * r)} = {t}."]
    if both:
        conc.append(f"Slide the ruler down each column: {c} columns of {r}.")
    vis = [f"Draw {r} rows of {c} dots on squared paper.", f"Ring each row: {r} × {c} = {t}."]
    if both:
        vis.append(f"Ring each column: {c} × {r} = {t}.")
    return _S(conc, vis, f"“Same counters, so the same total: {t}.”", [AR(r, c), {"k": "multchart", "col": c, "hit": [r, c]}], extra)


L["warm4_guides"] = [
    _G(intro="In this box we take 6 from 14.", steps=["Take 4 to get to 10.", "Take 2 more: 8.", "Write 8."],
       point="6 is 4 and 2: taking 4 first stops at 10.", ell="Frame: “14 − 6 = ___.”", tier2="2 ten frames with 14 counters.",
       watch="Writing 12. Response: “Take away 6 in all.”", tools=[{"k": "tenframe", "count": 10, "count2": 4}],
       support=_S(["Put 14 counters on 2 ten frames.", "Take 4 from the second frame, then 2 from the first: 8."], ["Draw a line 8 to 14. Jump −4, then −2."], "“Back to 10 first.”",
                  [{"k": "tenframe", "count": 10, "count2": 4}])),
    _G(intro="In this box we read a place value chart.", steps=["Hundreds: 2.", "Tens: 5.", "Ones: 3. Write 253."],
       point="Each column tells how many of that place: 2 hundreds, 5 tens, 3 ones is 253.", ell="Frame: “2 hundreds, 5 tens and 3 ones is ___.”", tier2="Real counters on a chart.",
       watch="Writing 235. Response: “Hundreds, then tens, then ones.”", tools=[{"k": "pvchart", "digits": 253}],
       support=_S(["Put 2 flats, 5 rods, 3 cubes on a chart.", "Read each column."], ["Draw H | T | O. Write 2, 5, 3."], "“The 5 is in the tens: 50.”", [{"k": "pvchart", "digits": 253}])),
    _G(intro="In this box we count the money.", steps=["10 and 10 is 20.", "20 and 5 is 25.", "Count on 1, 1, 1: 28."],
       point="Start with the biggest coins and count on.", ell="Frame: “There are ___ dirhams.”", tier2="Coin circles.",
       watch="Writing 6. Response: “Count the dirhams.”", tools=[{"k": "coins", "coins": [10, 10, 5, 1, 1, 1]}],
       support=_S(["Lay the coins biggest first.", "Count on: 10, 20, 25, 26, 27, 28."], ["Draw a line 0 to 30. Jump +10, +10, +5, +1, +1, +1."], "“Count the dirhams.”",
                  [{"k": "coins", "coins": [10, 10, 5, 1, 1, 1]}])),
    _G(intro="In this box we read the clock.", steps=["The long hand points to 12.", "The short hand points to 11.", "Write 11 o’clock."],
       point="Long hand on 12 means o’clock; the short hand shows the hour.", ell="Frame: “It is ___ o’clock.”", tier2="A real clock.",
       watch="Writing 12. Response: “The short hand shows the hour.”", tools=[{"k": "clock", "time": "11:00"}],
       support=_S(["Set a real clock to 11 o’clock.", "Point to the short hand: 11."], ["Draw a clock: long hand to 12, short hand to 11."], "“The short hand tells the hour.”",
                  [{"k": "clock", "time": "11:00"}])),
]

_add_support(L, {
    "prereq": [_S(["Put 2 counters on each of 4 plates.", "Count in 2s: 2, 4, 6, 8."], ["Draw 4 circles with 2 dots each.", "Count in 2s."], "“4 groups, 2 in each.”",
                  [{"k": "equalgroups", "groups": 4, "each": 2, "total": 8}]),
               _S(["Make 3 towers of 5 cubes.", "Count in 5s: 5, 10, 15."], ["Draw a line 0 to 15. Jump 5 three times."], "“Three 5s is 15.”",
                  [{"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": [0, 5, 10, 15], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"]]}]),
               _S(["Line up 5 chairs (or counters) across the table: a row.", "Stack 5 cubes going down the page: a column."], ["Draw an arrow across: row. Draw an arrow down: column."],
                  "“A row goes across. A column goes down.”", [{"k": "array", "rows": 1, "cols": 5}])],
    "ido": [_arr(3, 5, False), _arr(3, 5, True, "Turn the array a quarter turn: the columns become rows.")],
    "wedo": [_arr(3, 4),
             _S(["Deal 14 counters into 4 rows, 1 at a time.", "The rows are 4, 4, 3, 3: not equal.", "Try 2 rows: 7 and 7. Equal."], ["Draw 4 rows and share 14 dots.", "Then draw 2 rows of 7."],
                "“An array needs every row the same.”", [{"k": "counters", "n": 14, "rows": 7}, AR(2, 7)]),
             _arr(2, 6, False, "Draw the first row of 6, then the next row under it."),
             _S(["Build 5 rows of 5 counters.", "Take 1 from the last row: 24, rows not equal.", "Put it back: 25."], ["Write the count at the end of each row: 5, 5, 5, 5, 4."],
                "“Unequal rows are not an array, so it is not 5 × 5.”", [AR(5, 5)])],
    "youdo": [_arr(4, 6, False), _S(["Put 12 counters in 3 rows of 4.", "Slide a ruler down each column: 4 columns of 3."], ["Ring each column: 3 + 3 + 3 + 3 = 12.", "4 × 3 = 12."],
                                    "“A column goes down.”", [AR(3, 4), {"k": "multchart", "col": 3, "hit": [4, 3]}]),
              _arr(2, 4), _arr(5, 3, False, "Each 3 in the addition is one row."), _arr(3, 10),
              _S(["Build 4 rows of 5 counters.", "Hold each card next to it: does it give 20?", "5 + 5 + 5 + 5, 4 × 5, 5 × 4 and 4 + 4 + 4 + 4 + 4 match."],
                 ["Draw the array. Ring rows, then columns.", "Write the total on each card that matches."], "“More than 1 card matches.”", [AR(4, 5)]),
              _S(["Build Tiny's shape: 14 counters round the edge.", "Fill the middle: 6 more.", "4 rows of 5 is 20."], ["Draw 4 rows of 5 dots. Shade the empty middle ones."],
                 "“An array is full: every row has 5.”", [AR(4, 5)]),
              _S(["Count out 8 counters, then 10 more: 18.", "Try 2 rows: 9 each. Try 3 rows: 6 each.", "Try 4 rows: not equal."], ["Draw 2 rows of 9 and 3 rows of 6.", "Write 2 × 9 = 18 and 3 × 6 = 18."],
                 "“Use all 18. Every row the same.”", [{"k": "counters", "n": 18, "rows": 6}, AR(2, 9), AR(3, 6)])],
    "exit": [_arr(4, 10),
             _S(["Deal 12 counters into 5 rows.", "The rows are 3, 3, 2, 2, 2: not equal."], ["Draw 5 rows and share 12 dots. Count each row."],
                "“12 does not share into 5 equal rows.”", [{"k": "counters", "n": 12, "rows": 5}])],
})

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The array first, then equal groups (each row), then the multiplication chart.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "count2": 4}, {"k": "partwhole", "whole": 14, "parts": [6, "?"], "answer": 8}, {"k": "rekenrek", "beads": 20, "show": 14}],
        [{"k": "pvchart", "digits": 253}, {"k": "base10", "a": 253, "op": "show"}, {"k": "arrowcards", "n": 253, "split": True}],
        [{"k": "coins", "coins": [10, 10, 5, 1, 1, 1]}, {"k": "numberline", "from": 10, "to": 28, "step": 1, "labels": [10, 20, 25, 26, 27, 28], "jumps": [[10, 20, "+10"], [20, 25, "+5"], [25, 26, "+1"], [26, 27, "+1"], [27, 28, "+1"]]}],
        [{"k": "clock", "time": "11:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [11]}],
    ],
    "prereq": [
        [{"k": "array", "rows": 4, "cols": 2}, {"k": "equalgroups", "groups": 4, "each": 2, "total": "?", "answer": 8}, {"k": "countingstick", "step": 2, "ask": [4]}],
        [{"k": "array", "rows": 3, "cols": 5}, {"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15}, {"k": "countingstick", "step": 5, "ask": [3]}],
        [{"k": "array", "rows": 1, "cols": 5}, {"k": "equalgroups", "groups": 1, "each": 5, "total": "?", "answer": 5}, {"k": "countingstick", "step": 5, "ask": [1]}],
    ],
    "ido": [
        [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15}, {"k": "multchart", "col": 5, "hit": [3, 5]}],
        [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15}, {"k": "multchart", "col": 3, "hit": [5, 3]}],
    ],
    "wedo": [
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 4, "total": "?", "answer": 12}, {"k": "multchart", "col": 4, "hit": [3, 4]}],
        [{"k": "array", "rows": 2, "cols": 7, "showTotal": True}, {"k": "equalgroups", "groups": 2, "each": 7, "total": "?", "answer": 14}, {"k": "counters", "n": 14, "rows": 4}],
        [{"k": "array", "rows": 2, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 2, "each": 6, "total": "?", "answer": 12}, {"k": "multchart", "col": 6, "hit": [2, 6]}],
        [{"k": "array", "rows": 5, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 5, "each": 5, "total": "?", "answer": 25}, {"k": "countingstick", "step": 5, "ask": [5]}],
    ],
    "youdo": [
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 6, "total": "?", "answer": 24}, {"k": "multchart", "col": 6, "hit": [4, 6]}],
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 4, "total": "?", "answer": 12}, {"k": "multchart", "col": 3, "hit": [4, 3]}],
        [{"k": "array", "rows": 2, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 2, "each": 4, "total": "?", "answer": 8}, {"k": "multchart", "col": 4, "hit": [2, 4]}],
        [{"k": "array", "rows": 5, "cols": 3, "showTotal": True}, {"k": "equalgroups", "groups": 5, "each": 3, "total": "?", "answer": 15}, {"k": "multchart", "col": 3, "hit": [5, 3]}],
        [{"k": "array", "rows": 3, "cols": 10, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 10, "total": "?", "answer": 30}, {"k": "multchart", "col": 10, "hit": [3, 10]}],
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}, {"k": "countingstick", "step": 5, "ask": [4]}],
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}, {"k": "countingstick", "step": 5, "ask": [4]}],
        [{"k": "array", "rows": 3, "cols": 6}, {"k": "equalgroups", "groups": 3, "each": 6, "total": "?", "answer": 18}, {"k": "counters", "n": 18, "rows": 6}],
    ],
    "exit": [
        [{"k": "array", "rows": 4, "cols": 10, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 10, "total": "?", "answer": 40}, {"k": "multchart", "col": 10, "hit": [4, 10]}],
        [{"k": "counters", "n": 12, "rows": 5}, {"k": "tenframe", "count": 12, "frames": 2}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "count2": 4}, {"k": "partwhole", "whole": 14, "parts": [6, "?"], "answer": 8}),
        ([{"k": "base10", "a": 253, "op": "show"}, {"k": "pvchart", "digits": 253}], {"k": "pvchart", "digits": 253}),
        ({"k": "coins", "coins": [10, 10, 5, 1, 1, 1]}, {"k": "numberline", "from": 10, "to": 28, "step": 1, "labels": [10, 20, 25, 26, 27, 28], "jumps": [[10, 20, "+10"], [20, 25, "+5"], [25, 26, "+1"], [26, 27, "+1"], [27, 28, "+1"]]}),
        ({"k": "clock", "time": "11:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [11]}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 4, "each": 2, "total": "?", "answer": 8}, {"k": "array", "rows": 4, "cols": 2}),
        ({"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": [0, 5, 10, 15], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"]]}),
        ({"k": "equalgroups", "groups": 1, "each": 5, "total": "?", "answer": 5}, {"k": "array", "rows": 1, "cols": 5}),
    ],
    "ido": [
        ({"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15}),
        ({"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 5, "total": "?", "answer": 15}),
    ],
    "wedo": [
        ({"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 4, "total": "?", "answer": 12}),
        ({"k": "array", "rows": 2, "cols": 7, "showTotal": True}, {"k": "equalgroups", "groups": 2, "each": 7, "total": "?", "answer": 14}),
        ({"k": "array", "rows": 2, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 2, "each": 6, "total": "?", "answer": 12}),
        ({"k": "array", "rows": 5, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 5, "each": 5, "total": "?", "answer": 25}),
    ],
    "youdo": [
        ({"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 6, "total": "?", "answer": 24}),
        ({"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 4, "total": "?", "answer": 12}),
        ({"k": "array", "rows": 2, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 2, "each": 4, "total": "?", "answer": 8}),
        ({"k": "array", "rows": 5, "cols": 3, "showTotal": True}, {"k": "equalgroups", "groups": 5, "each": 3, "total": "?", "answer": 15}),
        ({"k": "array", "rows": 3, "cols": 10, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 10, "total": "?", "answer": 30}),
        ({"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}),
        ({"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}),
        ({"k": "array", "rows": 3, "cols": 6}, {"k": "equalgroups", "groups": 3, "each": 6, "total": "?", "answer": 18}),
    ],
    "exit": [
        ({"k": "array", "rows": 4, "cols": 10, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 10, "total": "?", "answer": 40}),
        ({"k": "counters", "n": 12, "rows": 5}, {"k": "cube", "towers": [6, 6]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 14 − 6 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 10, 'count2': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[252, 253, 254], answer=253, correct_when='Shows 253 (number cards, arrow cards or base ten): 253', tool={'k': 'pvchart', 'digits': 253}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['18 dirhams', '28 dirhams', '38 dirhams'], answer='28 dirhams', correct_when='Points to or taps 28 dirhams: 28 dirhams', tool={'k': 'coins', 'coins': [10, 10, 5, 1, 1, 1]}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=["10 o'clock", "11 o'clock", "12 o'clock"], answer="11 o'clock", correct_when="Points to or taps 11 o'clock: 11 o'clock", tool={'k': 'clock', 'time': '11:00'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'array', 'rows': 4, 'cols': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 + 5 + 5 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'array', 'rows': 3, 'cols': 5}),
        dict(mode='hold_up', card='word', prompt='Show the card: row or a?', choices=['row', 'a'], answer='row', correct_when='Shows row: row (it goes across)', tool={'k': 'array', 'rows': 1, 'cols': 5}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 5 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 3 rows of 5. 5 + 5 + 5 = 15. 3 × 5 = 15', tool={'k': 'array', 'rows': 3, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 3 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 5 columns of 3. 3 + 3 + 3 + 3 + 3 = 15. 5 × 3 = 15', tool={'k': 'array', 'rows': 3, 'cols': 5, 'showTotal': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 after the steps: 3 rows of 4: 3 × 4 = 12. 4 columns of 3: 4 × 3 = 12', tool={'k': 'array', 'rows': 3, 'cols': 4, 'showTotal': True}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can you make 4 equal rows?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No (4 rows of 3 is 12, 2 left over). Yes: 2 rows of 7 or 7 rows of 2', tool={'k': 'array', 'rows': 2, 'cols': 7, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 2 × 6 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 2 rows of 6. 2 × 6 = 12', tool={'k': 'array', 'rows': 2, 'cols': 6, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 5 with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): The rows are not equal (the last row has 4). It is not an array. 5 × 5 = 25', tool={'k': 'array', 'rows': 5, 'cols': 5, 'showTotal': True}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 after the steps: 4 rows of 6. 4 × 6 = 24', tool={'k': 'array', 'rows': 4, 'cols': 6, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 after the steps: 4 columns of 3. 4 × 3 = 12', tool={'k': 'array', 'rows': 3, 'cols': 4, 'showTotal': True}),
        dict(mode='say', prompt='Tell me your answer.', frame='2 × 4 = 8 and 4 × 2 = ___.', correct_when='Says it (or points while the adult says it): 2 × 4 = 8 and 4 × 2 = 8', tool={'k': 'array', 'rows': 2, 'cols': 4, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 + 3 + 3 + 3 + 3 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 5 rows of 3. 5 × 3 = 15', tool={'k': 'array', 'rows': 5, 'cols': 3, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 10 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 3 rows of 10. 3 × 10 = 30 and 10 × 3 = 30', tool={'k': 'array', 'rows': 3, 'cols': 10, 'showTotal': True}),
        dict(mode='point', prompt='Point to the cards that match the array.', correct_when='Points to 5 + 5 + 5 + 5, 4 × 5, 5 × 4, 4 + 4 + 4 + 4 + 4. The total is 20', tool={'k': 'array', 'rows': 4, 'cols': 5, 'showTotal': True}),
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[10, 20, 30], answer=20, correct_when='Points to or taps 20: The middle is empty, so it is not an array. 4 × 5 = 20', tool={'k': 'array', 'rows': 4, 'cols': 5, 'showTotal': True}),
        dict(mode='point', prompt='Point to 2 arrays Mo can make with all of them.', correct_when='Points to 18 counters. 2 × 9, 9 × 2, 3 × 6, 6 × 3 (also 1 × 18, 18 × 1)', tool={'k': 'array', 'rows': 3, 'cols': 6}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me your answer.', frame='4 × 10 = 40 and 10 × 4 = ___.', correct_when='Says it (or points while the adult says it): 4 × 10 = 40 and 10 × 4 = 40', tool={'k': 'array', 'rows': 4, 'cols': 10, 'showTotal': True}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: can you make 5 equal rows with 12 counters?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No: the rows would not be equal (5 rows of 2 is 10, 5 rows of 3 is 15)', tool={'k': 'counters', 'n': 12, 'rows': 5}),
    ],
})
