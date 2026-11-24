"""G3 · Represent numbers to 10,000.
Sources: WRM Y4 Autumn Block 1 Step 5 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_g3_place_value.py): the
Thousands | Hundreds | Tens | Ones chart with base-10, place value counters or grey counters, and a Gattegno chart."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g3_place_value import pv4, gattegno, write

NUM = f'<p class="frame">The number is {BOX}</p>'

L = dict(
    id="G3_Represent_numbers_to_10000", warm_h=30, check_h=48,
    tools=["pvchart", "pv100", "pv10", "pv1", "flat"],
    grade="Grade 3",
    title="Represent numbers to 10,000",
    ican="I can show and read a 4-digit number in a place value chart.",
    ccss="4.NBT.A.2",
    wrm="WRM Year 4 · Autumn Block 1 · Step 5",
    warm_domains=["Fractions", "Money", "Times", "Length"],
    warm=[
        dict(low=dict(q=f'Circle the <b>bigger</b> fraction.{choices(["5/9", "7/9"])}', a="7/9", slide="Which is bigger: 5/9 or 7/9?"),
             high=dict(q=f'<p class="big">1 − 4/9 = {SBOX}</p>', a="5/9", slide="1 − 4/9 = ___")),
        dict(low=dict(q=f'6 dimes and 1 nickel.<p class="big">{SBOX} ¢</p>', a="65¢", slide="6 dimes and 1 nickel = ___ cents"),
             high=dict(q=f'A pen costs 45¢. An eraser costs 30¢. Total?<p class="big">{SBOX} ¢</p>', a="75¢", slide="A pen costs 45¢. An eraser costs 30¢. Total = ___ cents")),
        dict(low=dict(q=f'<p class="big">4 × 6 = {SBOX}</p>', a="24", slide="4 × 6 = ___"),
             high=dict(q=f'<p class="big">54 ÷ 9 = {SBOX}</p>', a="6", slide="54 ÷ 9 = ___")),
        dict(low=dict(q=f'A book is 24 cm. A box is 30 cm. How much longer is the box?<p class="big">{SBOX} cm</p>', a="6 cm", slide="A book is 24 cm. A box is 30 cm. How much longer is the box? ___ cm"),
             high=dict(q=f'Two sticks are 38 cm and 45 cm. How long are they together?<p class="big">{SBOX} cm</p>', a="83 cm", slide="Two sticks are 38 cm and 45 cm. How long are they together? ___ cm")),
    ],
    prereq=[
        dict(q=f'How many hundreds make 1,000?<p class="big">{SBOX}</p>', a="10", slide="How many hundreds make 1,000?"),
        dict(q=f'What number is shown? {svg.pv_chart(4, 1, 3, r=9)} {SBOX}', a="413", slide="What number is shown in the place value chart?"),
        dict(q=f'What digit is in the <b>tens</b> column of 807?<p class="big">{SBOX}</p>', a="0", slide="What digit is in the tens column of 807?"),
    ],
    intro=dict(
        vocab=[("digit", "one figure, 0 to 9"), ("value", "what a digit is worth"), ("place holder", "a 0 for an empty column")],
        svg=pv4(3, 2, 3, 5, "base10", foot=["3,000", "200", "30", "5"]),
        rule="Read the chart left to right: thousands, hundreds, tens, ones. An empty column gets a 0.",
        stem="There are ___ thousands, ___ hundreds, ___ tens and ___ ones. The number is ___.",
    ),
    ido=[
        dict(prompt="What number is shown?", svg=pv4(3, 2, 3, 5, "base10"), work=NUM, a="3 thousands, 2 hundreds, 3 tens, 5 ones. The number is 3,235.",
             notes="DO: Point to each column, left to right. SAY: '3 thousands, 2 hundreds, 3 tens, 5 ones.' Write one digit per column: 3,235. SAY: 'The comma comes after the thousands.' Read it: 'three thousand, two hundred and thirty-five.'"),
        dict(prompt="What number is shown?", svg=pv4(2, 0, 6, 4, "base10"), work=NUM, a="2 thousands, 0 hundreds, 6 tens, 4 ones. The number is 2,064.",
             notes="THINK ALOUD: '2 thousands. Hundreds: the column is empty. 0 hundreds. 6 tens, 4 ones.' SAY: 'The 0 is a place holder. Without it, 264 is a different number.' Write 2,064."),
        dict(prompt="Tiny says this number is 134. Tiny is wrong. What is the number?", svg=pv4(1, 3, 4, 0),
             work=NUM, a="1 thousand, 3 hundreds, 4 tens, 0 ones. The number is 1,340.",
             notes="ASK: 'How many columns are there?' (4). 'What is in the ones column?' (nothing, so 0). SAY: 'Tiny forgot the empty column. The number is 1,340.' Point to each counter: 'Its column tells you its value.'"),
    ],
    wedo=[
        dict(prompt="Draw counters to show 1,025.", svg=pv4(0, 0, 0, 0, "blank", body=128),
             work=f'<p class="frame">one thousand and twenty-five</p>', a="1 counter in thousands, 0 in hundreds, 2 in tens, 5 in ones",
             notes="SAY: 'One thousand and twenty-five.' ASK: 'How many thousands? Hundreds? Tens? Ones?' Partners build it with counters on a chart first, then draw. Check the empty hundreds column."),
        dict(prompt="The counters are all grey. What number is shown?", svg=pv4(5, 7, 4, 0, "grey"), work=NUM, a="5,740",
             notes="ASK: 'Are these counters worth 1?' (No.) 'The column tells us. Thousands column: 5 thousands.' Count each column, then read: 5,740. The ones column is empty, so 0."),
        dict(prompt="What number is shown?", svg=pv4(2, 3, 0, 4, "grey"), work=NUM, a="2,304",
             notes="Cold call: 'What is in the tens column?' (nothing). 'So we write…?' (0). Students write, then show. Watch for 234."),
        dict(prompt="Write the number.", work=f'<p class="frame">4 thousands, 2 hundreds, 7 tens, 1 one = {BOX}</p><p class="frame">6 thousands, 9 hundreds, 5 tens, 2 ones = {BOX}</p>',
             a="4,271 · 6,952",
             notes="SAY: 'One digit for each column.' Watch for 4000200701. Partners read each number aloud with the comma."),
    ],
    youdo=[
        dict(stars=1, prompt="What number is shown?", svg=pv4(1, 6, 5, 2, "base10"), work=NUM, a="1,652"),
        dict(stars=1, prompt="What number is shown?", svg=pv4(2, 3, 6, 5), work=NUM, a="2,365"),
        dict(stars=1, prompt="Draw counters to show 3,142.", svg=pv4(0, 0, 0, 0, "blank", body=128), work="", a="3 thousands, 1 hundred, 4 tens, 2 ones"),
        dict(stars=2, prompt="What number is shown?", svg=pv4(5, 0, 1, 6, "base10"), work=NUM, a="5,016"),
        dict(stars=2, prompt="Mo wants to make 3,250. Is Mo correct?", svg=pv4(3, 2, 0, 5, "grey"), work=yes_no() + f'<p class="frame">Mo made {BOX}</p>',
             a="No. Mo made 3,205. The 5 should be in the tens column."),
        dict(stars=2, prompt="Write the numbers.", work=f'<p class="frame">6 thousands, 0 hundreds, 3 tens, 7 ones = {BOX}</p><p class="frame">9 thousands, 5 tens = {BOX}</p>',
             a="6,037 · 9,050"),
        dict(stars=3, prompt="What number is shown on the Gattegno chart?", svg=gattegno([3000, 600, 40, 2], cw=58, ch=34), work=NUM, a="3,642"),
        dict(stars=3, prompt="Use all 4 cards. Make two different 4-digit numbers.", svg=svg.digit_cards([2, 0, 5, 3]),
             work=f'<p class="frame">{BOX} and {BOX}</p>', a="e.g. 2,053 and 5,320 (any order, but 0 cannot go first)"),
    ],
    exit=[
        dict(wide=True, prompt="Write the number: 3 thousands, 0 hundreds, 4 tens, 2 ones.", work=NUM, a="3,042"),
        dict(wide=True, prompt="What is the value of the 6 in 4,672?", work=f'<p class="frame">The 6 is worth {BOX}</p>', a="600 (six hundred)"),
    ],
)

# ---------- Guide D (Y4 Aut B1 Step 5), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 1 · Step 5 · Represent numbers to 10,000"
L["guide_url"] = "https://drive.google.com/file/d/1kUfetqz9WnS6g57UQ-uQgHcve4QMUdnf/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A 4-digit number goes in a place value chart and we read each digit's value: “There are ___ thousands, ___ hundreds, ___ tens and ___ ones. The number is ___.”</p>
<div class="dnm"><b>Do not miss:</b> a digit's value depends on its column (Th H T O). An empty column needs a 0: 3,042, not 342.</div>
<h4>Key model</h4><p>The Thousands | Hundreds | Tens | Ones chart with base-10 or place value counters.</p>
<h4>Avoid</h4><p>Partitioning, comparing or rounding. They are later steps.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, money, times, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Thousands: 10 hundreds make 1,000.</li><li>Read a 3-digit chart: 413.</li><li>Zero as a place holder: the tens digit of 807 is 0.</li></ul>
<div class="dnm"><b>Gate:</b> if the Th H T O columns are not secure, stay here. Run the TA pre-teach: on a counting stick, count in thousands to 10,000 and in hundreds through 2,000, cover a number and ask “What number is missing? How do you know?”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>digit</b> = one figure, 0 to 9</li><li><b>value</b> = what a digit is worth</li><li><b>place holder</b> = a 0 that holds an empty column</li></ul>
<h4>Teacher words</h4><ul><li>“What number is shown? What is the value of each digit?”</li><li>“Which column? So what is this counter worth?”</li><li>“This column is empty. What do we write?”</li><li>“Why is the thousands counter worth more than the ones?”</li></ul>
<h4>Routine</h4><p>Read it, place counters by column, say each value, write the number. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name the Th H T O columns and each column's value.</li><li>Read a number from base-10 in the chart (3,235).</li><li>Make the zero place holder explicit (2,064).</li><li>Swap to counters: count each column, then read the number.</li></ol>
<h4>Watch for</h4><ul><li><b>2,342 written as 2000300402:</b> “One digit per column. Th H T O: 2,342.”</li><li><b>Forgetting the 0 (3,42):</b> “Hundreds is empty: write 0. 3,042.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points column by column, left to right; partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Reading a grey counter as 1:</b> “Which column is it in? That is its value.”</li><li><b>Counters in the wrong column (Mo: 3,205):</b> “5 tens or 5 ones? Move it to the tens column.”</li></ul>
<h4>If stuck</h4><p>Use a 3-digit number first, then add the thousands column. Fill one column at a time.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a labelled Th | H | T | O chart and counters on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read and represent a 4-digit number in the chart, with the zero place holder. Leave the ★★★ Gattegno chart and digit cards until the chart model is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3 thousands, 0 hundreds, 4 tens, 2 ones = 3,042. Shows: representing with a zero place holder.</li><li>The 6 in 4,672 is worth 600. Shows: value depends on the column.</li></ul>
<h4>Show call</h4><p>Show counters in a chart with an empty hundreds column (7,083). “What number is this? Why do we need the zero?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“There are ___ thousands, ___ hundreds, ___ tens and ___ ones. The number is ___.”</p><h4>Support</h4><p>Keep a Th | H | T | O chart, base-10 and place value counters on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have fraction strips and real coins.")
L["learn_guide"] = _gd(point="A digit's value comes from its column: thousands, hundreds, tens, ones.", ell="Pre-teach 3 words only: digit, value, place holder. Point to the chart columns left to right and chorus the four names.",
                       student="“There are ___ thousands, ___ hundreds, ___ tens and ___ ones. The number is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: place counters into a labelled Th | H | T | O chart, never loose counters. Keep the chart visible.")
for p, g in zip(L["prereq"], [
    _gd(point="10 hundreds make 1,000 (yesterday's lesson).", say="“How many hundreds make one thousand?”",
        ell="Choral count in 100s to 1,000 with a finger for each hundred. Frame: “___ hundreds make 1,000.”",
        tier2="Show the ten frame of ten 100-counters.",
        watch="Answering 100. Response: “Count the hundreds: 100, 200 … 1,000. How many fingers?”",
        stuck="Gate: if this is not secure, recap the ten frame model before the lesson."),
    _gd(point="Read a 3-digit chart: count each column.", say="“How many hundreds? Tens? Ones?”",
        ell="Point and chorus: hundreds, tens, ones.",
        tier2="Cover all but one column; count it, then uncover the next.",
        watch="Writing 8 (counting all the counters). Response: “Count each column on its own.”"),
    _gd(point="Zero as a place holder.", say="“What digit is in the tens column of 807?”",
        ell="Forced choice: “0 or 8?”",
        tier2="Write 807 in an H | T | O chart and point to the middle box.",
        watch="Answering 8 or 7. Response: “Which column is the tens? Put your finger on it.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Read base-10 in the chart: one digit per column.", say="“3 thousands, 2 hundreds, 3 tens, 5 ones. The number is 3,235.”", student="Students echo the full stem.",
        ell="Point to each column before you say its name.",
        tier2="Build 3,235 with real base-10 (thousand cubes or pictures) in a labelled chart.",
        watch="Writing 3000200305. Response: “One digit per column.”"),
    _gd(point="Empty column = 0 place holder: 2,064.", say="“The hundreds column is empty. What do we write?”", student="“The empty column has zero, so I write 0.”",
        ell="Pre-teach “empty” with an open-hands gesture over the column. Students say “empty, write 0”.",
        tier2="Put a 0 card in the empty hundreds column before reading.",
        watch="Writing 264 (dropping the place holder). Response: “Is 264 bigger than 1,000? Where did the thousands go?”"),
    _gd(point="Counters in a chart: an empty ones column still needs a 0.", say="“How many columns? What is in the ones column?”", student="“Tiny is wrong. The number is 1,340.”",
        ell="Frame: “Tiny is not correct because the ones column is ___.”",
        tier2="Count the columns aloud (4), then write one digit under each.",
        watch="Agreeing with Tiny (reading only the counters, not the columns). Response: “4 columns, so 4 digits.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Build a number from words, with an empty hundreds column.", say="“One thousand and twenty-five. How many hundreds?” (0)",
        ell="Partners say the number together, then build it.",
        tier2="Build with real counters on a chart, then draw.",
        watch="Putting 2 counters in hundreds (writing 1,205). Response: “Twenty-five is tens and ones. Hundreds: none.”"),
    _gd(point="A grey counter's value comes from its column.", say="“Which column is it in? That is its value.”", student="“This counter is worth 1,000 because it is in the thousands column.”",
        ell="Point to each column heading and say its value as you touch a counter.",
        tier2="Write the column value on a sticky note beside each column.",
        watch="Reading all grey counters as 1 (writing 16). Response: “The column tells you the value.”"),
    _gd(point="Empty tens column: 2,304.", say="“The tens column is empty. So we write…?”",
        ell="Cold call the stem: “There are ___ thousands, ___ hundreds, no tens and ___ ones.”",
        tier2="Cover all but one column; read one column at a time.",
        watch="Writing 234. Response: “Count the digits. Do you have 4?”",
        stuck="Cover all but one column; read one column at a time."),
    _gd(point="Write a number from its parts: one digit per column.", say="“4 thousands: write 4. 2 hundreds: write 2.”",
        ell="Partners read each number aloud with the comma: “four thousand, two hundred and seventy-one.”",
        tier2="Draw a Th | H | T | O chart and write one digit in each box first.",
        watch="Writing 4000200701 (each part in full). Response: “Just the digit in each column.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read base-10 in the chart.",
        steps="1. Count the thousands: 1. 2. Count the hundreds: 6. 3. Count the tens: 5. 4. Count the ones: 2. Write 1,652.",
        tell="“Go left to right. One digit for each column. Put the comma after the thousands.”",
        ell="Say the stem first: “There are 1 thousand, 6 hundreds, 5 tens and 2 ones.”",
        tier2="Count each column with a finger, left to right.",
        watch="Writing 14 (counting all the pieces). Response: “Count one column at a time.”"),
    _gd(point="Read labelled counters in the chart.",
        steps="1. Thousands column: 2. 2. Hundreds: 3. 3. Tens: 6. 4. Ones: 5. Write 2,365.",
        tell="“Count the counters in each column separately. Do not add them all up.”",
        ell="Point to each column and say its name before counting.",
        tier2="Cover the other columns with a card while you count one.",
        watch="Adding the counters (writing 16). Response: “Count each column on its own. What is in the thousands?”"),
    _gd(point="Draw counters to show a number.",
        steps="1. Read 3,142. 2. Draw 3 counters in thousands. 3. Draw 1 in hundreds, 4 in tens. 4. Draw 2 in ones.",
        tell="“Say each digit and its column before you draw.”",
        ell="Frame: “3,142 has ___ thousands, ___ hundred, ___ tens and ___ ones.”",
        tier2="Say the number, then one column at a time.",
        watch="Drawing 3 counters in ones (digits in the wrong column). Response: “The 3 is in the thousands. Which column is that?”"),
    _gd(point="★★ Empty hundreds column: 5,016.",
        steps="1. Thousands: 5. 2. Hundreds: none, write 0. 3. Tens: 1. 4. Ones: 6. Write 5,016.",
        tell="“Look out for an empty column. It needs a 0.”",
        ell="Students point to the empty column and say “no hundreds” before writing.",
        tier2="Put a 0 card in the empty column first.",
        watch="Writing 516. Response: “Count the digits. Do you have 4? What goes in the empty column?”", reveals="Uses 0 as a place holder."),
    _gd(point="★★ Mo's error: counters in the wrong column.", student="“Mo is wrong. Mo made 3,205. The 5 should be in the tens.”",
        steps="1. Read Mo's chart column by column. 2. Write what Mo made: 3,205. 3. Compare with 3,250. 4. Say which column is wrong.",
        tell="“Read what Mo actually made. Then compare it with 3,250.”",
        ell="Frame: “Mo is not correct. Mo made ___. The 5 should be in the ___ column.”",
        tier2="Write 3,250 in a chart under Mo's chart; compare one column at a time.",
        watch="Saying Yes because the digits match. Response: “Is the 5 in the tens or the ones?”",
        reveals="Value depends on the column."),
    _gd(point="★★ Missing columns: 6,037 and 9,050.",
        steps="1. Draw Th | H | T | O. 2. Write each digit given in its column. 3. Put 0 in any empty column. 4. Read the number.",
        tell="“The second one skips hundreds and ones. Those columns still need a 0.”",
        ell="Read each line aloud, pointing to “thousands”, “hundreds”, “tens”, “ones”.",
        tier2="Give a blank 4-column chart to fill before writing the number.",
        watch="Writing 637 or 95. Response: “Is 637 bigger than 1,000? Put a 0 in each empty column.”", reveals="Holds two empty columns with zeros."),
    _gd(point="★★★ Gattegno chart: one cell from each row.",
        steps="1. Find the shaded thousands: 3,000. 2. Hundreds: 600. 3. Tens: 40. 4. Ones: 2. Put them together: 3,642.",
        tell="“Each row is a different place. Find the one shaded cell in each row.”",
        ell="Frame: “3,000 and 600 and 40 and 2 make ___.”",
        tier2="Read the rows from the top: 3,000 + 600 + 40 + 2.",
        watch="Writing 3000600402. Response: “One digit for each row.”",
        reveals="Same number, a new representation. Skip if overloaded."),
    _gd(point="★★★ Make numbers from digit cards.",
        steps="1. Choose a first card that is not 0. 2. Place the other three cards. 3. Write the number with a comma. 4. Change the order for a second number.",
        tell="“A 4-digit number cannot start with 0. Use every card once.”",
        ell="Frame: “I made ___ and ___.” Read each number aloud.",
        tier2="Give real digit cards to move on a Th | H | T | O chart.",
        watch="Putting 0 first (0,253 is not a 4-digit number). Response: “Read it. Does 0,253 have any thousands?”", reveals="Reasons about place value systematically."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Represent with a zero place holder: 3,042.",
        ell="Read the task aloud once; point to each column word.",
        tier2="A blank chart may be on the desk; no adult prompting.",
        watch="Writing 342. Note who drops the place holder.",
        reveals="Zero place holder. Students who write 342 need the chart model again tomorrow."),
    _gd(point="Value depends on the column: the 6 in 4,672 is worth 600.",
        ell="Read it aloud once; point to “value” on the word wall.",
        tier2="No adult prompting.",
        watch="Writing 6. Note who gives the digit, not its value.",
        reveals="Digit versus value. Students who write 6 read the digit, not its value."),
]): p["guide"] = g
