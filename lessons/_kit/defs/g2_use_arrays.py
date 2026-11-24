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
    return frame(f'There are {BOX} {word} of {BOX}.')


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
        dict(q=f'<p class="big">5 + 5 + 5 = {SBOX}</p>', a="15", slide="5 + 5 + 5 = ___"),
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
             work=rows_of("rows") + add(3) + mult(), a="3 rows of 5. 5 + 5 + 5 = 15. 3 × 5 = 15",
             notes="DO: Sweep a hand across each row. SAY: 'A row goes across.' ASK: 'How many rows?' (3). 'How many in each row?' (5). Write 5 + 5 + 5 = 15. SAY: '3 rows of 5. 3 × 5 = 15.'"),
        dict(prompt="Now read the columns.", svg=arr(3, 5, r=13, gap=38, lines="cols"),
             work=rows_of("columns") + add(5) + mult(), a="5 columns of 3. 3 + 3 + 3 + 3 + 3 = 15. 5 × 3 = 15",
             notes="DO: Sweep a hand down each column. SAY: 'A column goes down.' ASK: 'How many columns? How many in each?' Write 3 + 3 + 3 + 3 + 3 = 15. SAY: '5 columns of 3. 5 × 3 = 15.' ASK: 'Same counters. Same total?' (Yes: 3 × 5 = 5 × 3.)"),
    ],
    wedo=[
        dict(prompt="Write two multiplications for the array.", svg=arr(3, 4, r=13, gap=38, color=GRN),
             work=frame(f'{BOX} rows of {BOX}: {BOX} × {BOX} = {BOX}') + frame(f'{BOX} columns of {BOX}: {BOX} × {BOX} = {BOX}'),
             a="3 rows of 4: 3 × 4 = 12. 4 columns of 3: 4 × 3 = 12",
             notes="Partner A sweeps across and says the rows fact. Partner B sweeps down and says the columns fact. ASK: 'Are the totals the same?' (12 and 12.)"),
        dict(prompt="14 counters. Can you make 4 equal rows?", svg=scatter(14, w=320, h=120),
             work=yes_no() + frame(f'I can make {BOX} rows of {BOX}.'), a="No (4 rows of 3 is 12, 2 left over). Yes: 2 rows of 7 or 7 rows of 2",
             notes="DO: Deal 14 counters into 4 rows: 4, 4, 3, 3. ASK: 'Are the rows equal?' (No.) SAY: 'Not every number of rows works. Every row must be the same.' Then find one that works together: 2 rows of 7."),
        dict(prompt="Draw an array for 2 × 6.", svg=WR(draw_box(300, 170)),
             work=frame(f'There are {BOX} rows of {BOX}.') + frame(f'2 × 6 = {BOX}'), a="2 rows of 6. 2 × 6 = 12",
             notes="SAY: '2 × 6: 2 rows of 6.' Draw the first row of 6 dots together, then the second row lined up under it. ASK: 'Is every row the same? Are the columns straight?'"),
        dict(prompt="Tiny says 5 × 5 = 24. What mistake has Tiny made?", svg=arr(5, 5, r=12, gap=32, counts=[5, 5, 5, 5, 4]),
             work=choices(["The rows are not equal.", "Tiny counted wrong."]) + frame(f'5 × 5 = {BOX}'), a="The rows are not equal (the last row has 4). It is not an array. 5 × 5 = 25",
             notes="ASK: 'Count each row.' (5, 5, 5, 5, 4.) SAY: 'The last row has 4. The rows are not equal, so it is not an array, and it is not 5 × 5.' ASK: 'What is 5 × 5?' (25.)"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the sentences for the rows.", svg=arr(4, 6, r=11, gap=30, color=ORG, lines="rows"),
             work=rows_of("rows") + mult(), a="4 rows of 6. 4 × 6 = 24"),
        dict(stars=1, prompt="Complete the sentences for the columns.", svg=arr(3, 4, r=12, gap=34, color=BLUE, lines="cols"),
             work=rows_of("columns") + mult(), a="4 columns of 3. 4 × 3 = 12"),
        dict(stars=1, prompt="Complete the number sentences.", svg=arr(2, 4, r=13, gap=38),
             work=add(4) + mult() + add(2) + mult(), a="2 + 2 + 2 + 2 = 8, 4 × 2 = 8. 4 + 4 = 8, 2 × 4 = 8"),
        dict(stars=2, prompt="Draw an array to show 5 × 3.", svg=WR(draw_box(260, 220)),
             work=frame(f'There are {BOX} rows of {BOX}.') + frame(f'5 × 3 = {BOX}'), a="5 rows of 3. 5 × 3 = 15"),
        dict(stars=2, prompt="Draw an array to show 3 × 10. Write both facts.", svg=WR(draw_box(320, 200)),
             work=mult() + mult(), a="3 rows of 10. 3 × 10 = 30 and 10 × 3 = 30"),
        dict(stars=2, prompt="Circle the cards that match the array.",
             svg=svg.stack(arr(4, 5, r=10, gap=27, color=GRN), card_row(["5 + 5 + 5 + 5", "4 × 5", "4 × 4"]), card_row(["5 × 4", "4 + 4 + 4 + 4 + 4", "25"]), gap=12),
             work=frame(f'The total is {BOX}.'), a="5 + 5 + 5 + 5, 4 × 5, 5 × 4, 4 + 4 + 4 + 4 + 4. The total is 20"),
        dict(stars=3, prompt="Tiny says 4 × 5 = 14. What mistake has Tiny made?", svg=arr(4, 5, r=12, gap=32, hollow=True),
             work=frame(f'The middle is {BOX}.') + frame(f'4 × 5 = {BOX}'), a="The middle is empty, so it is not an array. 4 × 5 = 20"),
        dict(stars=3, prompt="Mo has 8 counters. Mo gets 10 more. What arrays can Mo make with all of them?", svg=arr(2, 4, r=12, gap=34),
             work=frame(f'Mo has {BOX} counters.') + mult() + mult(), a="18 counters. 2 × 9, 9 × 2, 3 × 6, 6 × 3 (also 1 × 18, 18 × 1)"),
    ],
    exit=[
        dict(wide=True, prompt="Write two multiplications for the array: 4 rows of 10.",
             work=vis(arr(4, 10, r=10, gap=27, color=BLUE)) + mult() + mult(), a="4 × 10 = 40 and 10 × 4 = 40"),
        dict(wide=True, prompt="Can you make 5 equal rows with 12 counters? Why?",
             work=vis(scatter(12, w=300, h=100)) + yes_no() + frame(f'Because {BOX}'), a="No: the rows would not be equal (2 rows of 5 is 10, 3 rows of 5 is 15)"),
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
<div class="dnm"><b>Gate:</b> if “groups of” and repeated addition are not secure, stay here. Run the TA pre-teach: 2 rows of 3 beside 6 loose counters. “Which is easier to count? Why?”</div>""",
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
        steps="1. Count the rows. 2. Count one row. 3. Write “___ rows of ___”. 4. Write rows × in each.",
        tell="“A row goes across. Count along one line.”",
        ell="Sweep across with a finger: “one row, two rows…”",
        tier2="Cover all but one row with paper.",
        watch="Writing 6 rows of 4. Response: “How many lines across? That is the rows.”"),
    _gd(point="Read an array by columns.",
        steps="1. Count the columns. 2. Count one column. 3. Write “___ columns of ___”. 4. Write columns × in each.",
        tell="“A column goes down. Count down one line.”",
        ell="Sweep down with a finger: “one column, two columns…”",
        tier2="Give a ruler to hold down each column.",
        watch="Writing 3 columns of 4 (reading rows). Response: “Columns go down. Count the lines down.”"),
    _gd(point="Both repeated additions and both facts.",
        steps="1. Columns: add 2 for each column. 2. Write the ×. 3. Rows: add 4 for each row. 4. Write the ×.",
        tell="“Count the columns: four columns means four 2s.”",
        ell="Frame: “4 columns of 2 is ___. 2 rows of 4 is ___.”",
        tier2="Build it with 8 counters; move a column apart at a time.",
        watch="Writing 2 × 4 = 6 (adding the numbers). Response: “2 rows of 4. Count them: 8.”"),
    _gd(point="★★ Draw an array for a fact.",
        steps="1. 5 × 3 means 5 rows of 3. 2. Draw a row of 3 dots. 3. Draw 4 more rows under it. 4. Count all.",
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
        ("In this problem we draw an array for 5 × 3.", None, [{"k": "array", "rows": 5, "cols": 3, "showTotal": True}]),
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
