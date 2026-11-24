"""G3 · Find 1, 10, 100, 1,000 more or less.
Sources: WRM Y4 Autumn Block 1 Step 8 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: the Thousands | Hundreds | Tens | Ones chart
with place value counters (defs/_g3_place_value.py) and a more or less table (defs/_g3_rounding.py)."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g3_place_value import pv4, write
from defs._g3_rounding import ml_table, ml_vtable


def fr(*labels):
    return "".join(f'<p class="frame">{t} {BOX}</p>' for t in labels)


L = dict(
    id="G3_Find_1_10_100_1000_more_or_less", warm_h=30, check_h=48,
    tools=["pvchart", "pv100", "pv10", "pv1", "numberline"],
    grade="Grade 3",
    title="Find 1, 10, 100, 1,000 more or less",
    ican="I can find 1, 10, 100 or 1,000 more or less than a number.",
    ccss="2.NBT.B.8, 4.NBT.A.1",
    wrm="WRM Year 4 · Autumn Block 1 · Step 8",
    warm_domains=["Fractions", "Data", "Times", "Time"],
    warm=[
        dict(low=dict(q=f'<p class="big">5/7 − 2/7 = {SBOX}</p>', a="3/7", slide="5/7 − 2/7 = ___"),
             high=dict(q=f'<p class="big">1 − 5/8 = {SBOX}</p>', a="3/8", slide="1 − 5/8 = ___")),
        dict(low=dict(q=f'Class vote: lions 13, camels 8. How many more chose lions?<p class="big">{SBOX}</p>', a="5", slide="Class vote: lions 13, camels 8. How many more chose lions?"),
             high=dict(q=f'Class vote: lions 13, camels 8, falcons 11. How many votes in all?<p class="big">{SBOX}</p>', a="32", slide="Class vote: lions 13, camels 8, falcons 11. How many votes in all?")),
        dict(low=dict(q=f'<p class="big">3 × 7 = {SBOX}</p>', a="21", slide="3 × 7 = ___"),
             high=dict(q=f'<p class="big">8 × 8 = {SBOX}</p>', a="64", slide="8 × 8 = ___")),
        dict(low=dict(q=f'Quarter past 2.<p class="big">2:{SBOX}</p>', a="15", slide="Quarter past 2 = 2:___"),
             high=dict(q=f'The minute hand points to 11. It is<p class="big">9:{SBOX}</p>', a="55", slide="The minute hand points to 11. It is 9:___")),
    ],
    prereq=[
        dict(q=f'How many <b>hundreds</b> are in 3,615?<p class="big">{SBOX}</p>', a="6", slide="How many hundreds are in 3,615?"),
        dict(q=f'<p class="big">10 more than 132 = {SBOX}</p>', a="142", slide="10 more than 132 = ___"),
        dict(q=f'Ten tens make one…{choices(["ten", "hundred"])}', a="hundred", slide="Ten tens make one ten or one hundred?"),
    ],
    intro=dict(
        vocab=[("column", "a place: Th, H, T or O"), ("more / less", "add / take away 1 counter"), ("exchange", "swap 10 for 1 in the next column")],
        svg=pv4(3, 6, 1, 5, foot=["1,000", "100", "10", "1"]),
        rule="Find the column. More: add 1 counter. Less: take 1 counter away. Only that column changes, unless it makes 10.",
        stem="___ more than ___ is ___. The ___ column changed.",
    ),
    ido=[
        dict(wide=True, prompt="Find 1,000, 100, 10 and 1 more and less than 3,615.",
             svg=write(svg.side_by_side(pv4(3, 6, 1, 5), ml_vtable(["1,000 more", "100 more", "10 more", "1 more"], hw=136, bw=112),
                                  ml_vtable(["1,000 less", "100 less", "10 less", "1 less"], hw=136, bw=112), gap=26)),
             work="", a="more: 4,615 · 3,715 · 3,625 · 3,616 · less: 2,615 · 3,515 · 3,605 · 3,614",
             notes="SAY: '1,000 lives in the thousands column. 1,000 more: add one counter there. 4 thousands: 4,615.' Do 100, 10 and 1 more the same way. Then: 'Less means take one counter away.' 2,615, 3,515, 3,605, 3,614. After each one ASK: 'Which column changed? Which columns stayed the same?'"),
        dict(prompt="What is 100 more than 4,907?", svg=write(pv4(4, 9, 0, 7)),
             work=f'<p class="frame">100 more than 4,907 is {BOX}</p>',
             a="10 hundreds = 1 thousand. 100 more than 4,907 is 5,007.",
             notes="THINK ALOUD: 'Add one hundred counter. Now there are 10 hundreds. 10 hundreds make 1 thousand, so I exchange.' Move one counter to the thousands. 'Now 5 thousands, 0 hundreds, 0 tens, 7 ones: 5,007.' SAY: 'The 0s hold the empty columns. Two columns changed.'"),
    ],
    wedo=[
        dict(prompt="What is 1 more than 1,239?", svg=write(pv4(1, 2, 3, 9)),
             work=f'<p class="frame">1 more than 1,239 is {BOX}</p>', a="1,240 (10 ones make 1 ten)",
             notes="ASK: 'Which column does 1 live in?' (ones). 'Add one. How many ones now?' (10). 'Do we need to exchange?' Partners exchange 10 ones for 1 ten: 1,240."),
        dict(prompt="What is 10 less than 1,302?", svg=write(pv4(1, 3, 0, 2)),
             work=f'<p class="frame">10 less than 1,302 is {BOX}</p>', a="1,292 (exchange 1 hundred for 10 tens)",
             notes="Tiny says: 'Impossible! There are no tens.' ASK: 'Is Tiny right?' Exchange 1 hundred for 10 tens together. Take 1 ten away: 9 tens. 'Now 1 thousand, 2 hundreds, 9 tens, 2 ones: 1,292.'"),
        dict(wide=True, prompt="Complete the table.", svg=ml_table(3567), work="",
             a="3,467 · 3,557 · 3,567 · 3,577 · 3,667",
             notes="Point to each heading. ASK: 'Which column changes for 10 less?' (tens). Partner A says it, partner B writes it, then swap. Check the hundreds column for the 100 more and 100 less boxes."),
        dict(prompt="3,562 is 1,000 more than ___. Tiny says 4,562. Is Tiny correct?",
             work=f'<p class="frame">Tiny is wrong. The number is {BOX}</p>', a="No. The missing number is 1,000 less: 2,562.",
             notes="ASK: 'Which number is bigger, 3,562 or the missing number?' (3,562). 'So the missing number is 1,000 LESS.' Take one thousand counter away: 2,562. Partners say: 'Tiny added. Tiny should take away.'"),
    ],
    youdo=[
        dict(stars=1, prompt="What number is shown? Find 100 more.", svg=pv4(2, 4, 3, 6), work=fr("The number is", "100 more is"), a="2,436 · 2,536"),
        dict(stars=1, prompt="What number is shown? Find 10 less.", svg=pv4(3, 2, 5, 1), work=fr("The number is", "10 less is"), a="3,251 · 3,241"),
        dict(stars=1, prompt="Find 1,000 more and 1,000 less than 4,523.", work=f'<p class="frame">1,000 more than 4,523 is {BOX}</p><p class="frame">1,000 less than 4,523 is {BOX}</p>',
             a="5,523 · 3,523"),
        dict(stars=2, prompt="What is 100 more than 2,942?", svg=pv4(2, 9, 4, 2), work=f'<p class="frame">100 more than 2,942 is {BOX}</p>',
             a="3,042 (10 hundreds make 1 thousand)"),
        dict(stars=2, prompt="Find 10 less than 5,813 and 100 less than 9,101.", work=f'<p class="frame">10 less than 5,813 is {BOX}</p><p class="frame">100 less than 9,101 is {BOX}</p>',
             a="5,803 · 9,001"),
        dict(stars=2, wide=True, prompt="Complete the table.", svg=ml_table(2906), work="", a="2,806 · 2,896 · 2,906 · 2,916 · 3,006"),
        dict(stars=3, prompt="Rosie says 100 more than 8,950 is 8,1050. Is Rosie correct?", work=yes_no() + f'<p class="frame">100 more than 8,950 is {BOX}</p>',
             a="No. 10 hundreds make 1 thousand: 9,050."),
        dict(stars=3, prompt="Dora adds one more counter to 1,314. Circle the numbers Dora could make.",
             work=choices(["2,314", "1,404", "1,324", "1,315", "1,415"]), a="2,314 · 1,324 · 1,315 (not 1,404 or 1,415)"),
    ],
    exit=[
        dict(wide=True, prompt="What is 100 more than 3,904? Which columns changed?", svg=pv4(3, 9, 0, 4),
             work=f'<p class="frame">100 more than 3,904 is {BOX}</p>', a="4,004. The hundreds and thousands changed (exchange)."),
        dict(wide=True, prompt="1,000 more than Ron's number is 3,942. What is Ron's number?",
             work=f'<p class="frame">Ron\'s number is {BOX}</p>', a="2,942 (1,000 less than 3,942)"),
    ],
)

# ---------- Guide D (Y4 Aut B1 Step 8), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 1 · Step 8 · Find 1, 10, 100, 1,000 more or less"
L["guide_url"] = "https://drive.google.com/file/d/1Y70JzUkAyUwsgBCbIdkFw8Qze0BnIU2N/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Finding 1, 10, 100 or 1,000 more or less changes only the matching column, unless that column passes 9, when an exchange changes the next column too: “___ more than ___ is ___. The ___ column changed.”</p>
<div class="dnm"><b>Do not miss:</b> change only the matching column, and watch for an exchange when the column is 9 (or 0 for less).</div>
<h4>Key model</h4><p>The Th | H | T | O place value chart with counters: add or take away one counter in the matching column.</p>
<h4>Avoid</h4><p>Teaching it as written column addition or subtraction. Never give the rule “only one digit ever changes”: it fails on 100 more than 4,907 = 5,007.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, data, times, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read a 4-digit number in a chart: 3,615 has 6 hundreds.</li><li>10 more or less to 1,000: 10 more than 132 is 142.</li><li>Exchange: ten tens make one hundred.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot say how many hundreds or tens are in a 4-digit number, stay here. Run the WR TA Pre-teach and build the number in the chart before finding more or less.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>column</b> = a place: thousands, hundreds, tens or ones</li><li><b>more / less</b> = add / take away one counter</li><li><b>exchange</b> = swap 10 for 1 in the next column</li></ul>
<h4>Teacher words</h4><ul><li>“Which column does 100 live in?”</li><li>“More or less? Add or take away one counter.”</li><li>“Which column changed? Which stayed the same?”</li><li>“This column has ten: do we need to exchange?”</li></ul>
<h4>Routine</h4><p>Read it, find the column, change one counter, say which column changed, write it. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name the column the amount lives in.</li><li>More: add a counter. Less: take one away.</li><li>Read the new number; say which column changed.</li><li>Say which columns stayed the same and why.</li><li>Only then cross a boundary (9 in the column: exchange).</li></ol>
<h4>Watch for</h4><ul><li><b>“Only one column ever changes”:</b> “What if the column already has 9? Show me on the chart.”</li><li><b>Dropping the 0 placeholder</b> (5,7 for 5,007): “The tens are empty. What holds that column?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to the column and says more or less; partner B moves the counter and says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Inverse reversed:</b> “3,562 is 1,000 more than 4,562.” Response: “3,562 is the bigger one, so the other is 1,000 LESS.”</li><li><b>No tens to take away:</b> exchange 1 hundred for 10 tens first.</li></ul>
<h4>If stuck</h4><p>Forced choice: “Does this column reach ten: yes or no?” before asking for the exchange.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a place value chart and counters on every table.</p>
<h4>Skip if overloaded</h4><p>Protect: more and less with no exchange, saying which column changed, and the more or less table. Leave the ★★★ reasoning (Rosie, Dora) until the chart method is secure. Keep the inverse: the exit ticket checks it.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>100 more than 3,904 = 4,004: hundreds and thousands changed. Shows: crossing a boundary and the 0 placeholder.</li><li>1,000 more than Ron's number is 3,942: Ron's number is 2,942. Shows: the inverse.</li></ul>
<h4>Show call</h4><p>Display 7,960. “Find 100 more. Which columns change, and why do we write a 0?” (8,060)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ more than ___ is ___. The ___ column changed.”</p><h4>Support</h4><p>A Th | H | T | O chart and place value counters on every table.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have fraction strips and a clock face.")
for p, g in zip(L["prereq"], [
    _gd(point="Read a 4-digit number: 3,615 has 6 hundreds.", say="“How many thousands, hundreds, tens and ones in 3,615?”",
        ell="Point to each digit and say its column name: “thousands, hundreds, tens, ones”.", tier2="Build 3,615 with counters on a chart, column by column.",
        watch="Answering 600 or 36. Response: “How many hundred counters? Just count them: 6.”",
        stuck="Gate: if this is not secure, run the TA pre-teach and build numbers in the chart before more or less."),
    _gd(point="10 more to 1,000 (Y3).", say="“10 more: which column changes?”", ell="Frame: “10 more than ___ is ___.”",
        tier2="Base 10: add one rod to 1 flat, 3 rods, 2 cubes.", watch="Writing 133 (changing the ones). Response: “10 lives in the tens column.”"),
    _gd(point="Exchange: ten tens make one hundred.", say="“Ten tens make one…?”", ell="Teach “exchange = swap”. Gesture: hand over 10, take back 1.",
        tier2="Lay 10 rods next to 1 flat: they are the same size.", watch="Saying “ten” or “one thousand”. Response: “Count the rods in 10s: 10, 20 … 100.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Only the matching column changes, unless it makes 10 (or goes below 0): then exchange.",
                       ell="Pre-teach 3 words only: column, more / less, exchange. Point to the chart as you say each one.",
                       student="“___ more than ___ is ___. The ___ column changed.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: move a real counter on a big chart before any writing. Keep the chart visible while students write the new number.")
for p, g in zip(L["ido"], [
    _gd(point="More: add one counter in the matching column. Less: take one away. No exchange here.", say="“1,000 lives in the thousands column. Add one counter: 4,615.”",
        steps="1. Name the column the amount lives in. 2. More: add 1 counter. Less: take 1 away. 3. Read the new number. 4. Say which column changed.",
        student="“100 more than 3,615 is 3,715. The hundreds column changed.”",
        ell="Point to the column, then say “more” or “less”, then the number. Gesture for less: lift a counter off the chart.",
        tier2="Real counters on a big chart: change one counter, read, put it back. Do the 4 more boxes first, then the 4 less boxes.",
        watch="Changing the wrong column (3,616 for 100 more). Response: “Which column does 100 live in?”"),
    _gd(point="Crossing a boundary: 10 hundreds = 1 thousand, so 4,907 + 100 = 5,007.", say="“Ten hundreds. Do we need to exchange? Yes. 5 thousands, 0 hundreds.”",
        student="“Ten hundreds is one thousand, so I exchange. I write 0 to hold the empty column.”", ell="Pre-teach “placeholder = a 0 that holds an empty column”.",
        tier2="Physically swap 10 hundred counters for 1 thousand counter.", watch="Writing 4,1007 or 5,7. Response: “Only one digit per column. The empty columns get a 0.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="1 more than 1,239: 10 ones make 1 ten, so 1,240.", say="“How many ones now? Do we exchange?”", ell="Forced choice: “Does the ones column reach ten: yes or no?”",
        tier2="Give 10 one counters and 1 ten counter to swap.", watch="Writing 1,2310. Response: “Can a column hold 10? Exchange.”"),
    _gd(point="10 less than 1,302: no tens, so exchange 1 hundred for 10 tens first.", say="“Is Tiny right that it is impossible?”", student="“I exchange 1 hundred for 10 tens.”",
        ell="Partner frame: “There are no ___, so I exchange 1 ___.”", tier2="Counters on the chart; the TA swaps the hundred for 10 tens with the student.",
        watch="Taking from the ones (1,301) or saying impossible. Response: “Exchange 1 hundred for 10 tens. Now take 1 ten.”"),
    _gd(point="The more or less table: one column changes for each heading.", say="“10 less: which column?”", ell="Partner A says it, partner B writes it, then swap. Read the headings together first.",
        tier2="Give a chart with counters to move for each box; do one box at a time.", watch="Mixing up more and less boxes. Response: “Blue is less, green is more. Point to the heading.”"),
    _gd(point="The inverse: ___ is 1,000 more than ? Work backwards: take 1,000 away.", say="“Which number is bigger? So the missing number is 1,000 less.”",
        ell="Partners say: “3,562 is the bigger number. The missing number is 1,000 less.”", tier2="Build 3,562; remove one thousand counter to find the answer.",
        watch="Tiny's 4,562 (adding instead of subtracting). Response: “If 3,562 is bigger, the other is 1,000 LESS.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(steps="1. Count each column. 2. Write the number. 3. 100 lives in the hundreds: add 1 counter there. 4. Write the new number.", tell="“Read the number first. Then change only the hundreds.”",
        point="Read the chart, then 100 more: add a hundred counter.", ell="Frame: “The number is ___. 100 more is ___.”", tier2="Build it with counters first.",
        watch="Changing the thousands (3,436). Response: “100 lives in the hundreds column.”"),
    _gd(steps="1. Count each column and write the number. 2. 10 lives in the tens: take 1 counter away. 3. Write the new number.", tell="“Less means take away. Look at the tens column.”",
        point="10 less: take a ten away.", ell="Point to the tens column and say “10 less”.", tier2="Cover one ten counter with a finger.",
        watch="Taking away from the ones (3,250). Response: “10 is in the tens column.”"),
    _gd(steps="1. 1,000 lives in the thousands column. 2. More: add 1 to the thousands digit. 3. Less: take 1 away. 4. Copy the other digits.", tell="“Only the first digit changes. The other digits stay the same.”",
        point="1,000 more and less: only the thousands change.", ell="Read both sentences aloud with a partner first.", tier2="Write 4,523 in a Th | H | T | O chart and change the first digit.",
        watch="Changing the hundreds (4,623). Response: “1,000 lives in the thousands column.”"),
    _gd(steps="1. Add 1 hundred counter. 2. Count the hundreds: 10? 3. Exchange 10 hundreds for 1 thousand. 4. Write 0 in the hundreds.", tell="“Look out: the hundreds column has 9. Ten hundreds make one thousand.”",
        point="★★ Exchange: 9 hundreds + 1 = 10 hundreds, so 3,042.", ell="Frame: “Ten hundreds is one thousand, so I exchange.”", tier2="Counters on the chart: physically exchange.",
        watch="Writing 2,1042. Response: “One digit per column. Exchange the 10 hundreds.”"),
    _gd(steps="1. Find the column. 2. Is it 0? Exchange 1 from the next column. 3. Take 1 away. 4. Write a 0 in any empty column.", tell="“Check the column. If it is 0, exchange first.”",
        point="★★ Less with a 0: 10 less than 5,813 and 100 less than 9,101.", ell="Point to the column before writing.", tier2="Build 9,101 with counters; take one hundred away.",
        watch="Writing 9,1 or 911. Response: “The hundreds are empty. Write 0 to hold the column.”"),
    _gd(steps="1. Read the heading. 2. Find the column (10 or 100). 3. Add or take away 1 there. 4. Write the number in the box.", tell="“Blue boxes are less. Green boxes are more. Watch for 9s and 0s.”",
        point="★★ The more or less table for 2,906.", ell="Read each heading aloud, then write.", tier2="Do the two easy boxes (10 more, 100 less) first.",
        watch="For 10 less, writing 2,996 or saying “impossible” (no tens). Response: “No tens? Exchange 1 hundred for 10 tens first: 2,896.”", reveals="Whether the student can handle both exchanges."),
    _gd(steps="1. Build 8,950. 2. Add 1 hundred: 10 hundreds. 3. Exchange for 1 thousand. 4. Write the number with 4 digits.", tell="“A 4-digit number has only 4 digits. Is 8,1050 a real number?”",
        point="★★★ Spot the error: 8,1050 is not a number; 10 hundreds make 1 thousand.", student="“Rosie is wrong. Ten hundreds is one thousand, so it is 9,050.”",
        ell="Frame: “Rosie is wrong because ___.”", tier2="Build 8,950 with counters and add one hundred.", watch="Agreeing with Rosie. Response: “Can one column hold 10?”",
        reveals="Understands exchange, not just a rule."),
    _gd(steps="1. Add a 1,000 counter: write the number. 2. Do the same for 100, 10 and 1. 3. Circle the numbers you made.", tell="“One counter changes one column only.”",
        point="★★★ One more counter in any column: 1,000, 100, 10 or 1 more.", ell="Frame: “If Dora adds a ___ counter, Dora makes ___.”", tier2="Give 1,314 in counters and one spare counter to place.",
        watch="Circling 1,404 (two columns changed). Response: “One counter changes one column.”", reveals="Can reason about all four columns. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="100 more than 3,904 is 4,004: hundreds and thousands changed.", ell="Read the question aloud; students point to the hundreds column.", tier2="Allow counters and a chart.",
        watch="Writing 3,1004. Response: “Ten hundreds is one thousand.”", reveals="Crossing a boundary and the 0 placeholder. Students who write 3,1004 need the TA pre-teach tomorrow."),
    _gd(point="Inverse: Ron's number is 2,942.", ell="Say: “Ron's number is the smaller number.”", tier2="Allow counters: build 3,942 and take one thousand away.",
        watch="Writing 4,942 (adding). Response: “3,942 is bigger, so Ron's number is 1,000 less.”", reveals="Works backwards."),
]): p["guide"] = g
