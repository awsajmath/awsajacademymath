"""G3 · Find 1, 10, 100, 1,000 more or less.
Sources: WRM Y4 Autumn Block 1 Step 8 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: the Thousands | Hundreds | Tens | Ones chart
with place value counters (defs/_g3_place_value.py) and a more or less table (defs/_g3_rounding.py)."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g3_place_value import pv4, write
from defs._pic_size import paper
PVB = lambda *a, **k: paper(pv4(*a, **k), 46, 150)   # picture fixes G3: counters big enough to count on paper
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
    prereq=[
        dict(q=f'Write the <b>hundreds</b> digit of 3,615.<p class="frame">{BOX}</p>', a="6", slide="What is the hundreds digit of 3,615?"),
        dict(q=f'Find 10 more than 132.<p class="frame">{BOX}</p>', a="142", slide="10 more than 132 = ___"),
        dict(q=f'Ten tens make one…{choices(["ten", "hundred"])}', a="hundred", slide="Ten tens make one ten or one hundred?"),
    ],
    intro=dict(
        vocab=[("place", "where a digit is: Th, H, T or O"), ("more / less", "add / take away 1 counter"), ("exchange", "swap 10 for 1 in the next place")],
        svg=PVB(3, 6, 1, 5, foot=["1,000", "100", "10", "1"]),
        rule="Find the place. More: add 1 counter. Less: take 1 counter away. Only that place changes, unless it makes 10.",
        stem="___ more than ___ is ___. The ___ place changed.",
    ),
    ido=[
        dict(wide=True, prompt="Find 1,000, 100, 10 and 1 more and less than 3,615.",
             svg=write(svg.side_by_side(pv4(3, 6, 1, 5), svg.stack(ml_vtable(["1,000 more", "100 more", "10 more", "1 more"], hw=136, bw=112),
                                  ml_vtable(["1,000 less", "100 less", "10 less", "1 less"], hw=136, bw=112), gap=14), gap=30)),
             work="", a="more: 4,615 · 3,715 · 3,625 · 3,616 · less: 2,615 · 3,515 · 3,605 · 3,614",
             notes="SAY: '1,000 lives in the thousands place. 1,000 more: add one counter there. 4 thousands: 4,615.' Do 100, 10 and 1 more the same way. Then: 'Less means take one counter away.' 2,615, 3,515, 3,605, 3,614. After each one ASK: 'Which place changed? Which places stayed the same?'"),
        dict(prompt="What is 100 more than 4,907?", svg=write(PVB(4, 9, 0, 7)),
             work=f'<p class="frame">100 more than 4,907 is {BOX}</p>',
             a="10 hundreds = 1 thousand. 100 more than 4,907 is 5,007.",
             notes="THINK ALOUD: 'Add one hundred counter. Now there are 10 hundreds. 10 hundreds make 1 thousand, so I exchange.' Move one counter to the thousands. 'Now 5 thousands, 0 hundreds, 0 tens, 7 ones: 5,007.' SAY: 'The 0s hold the empty places. Two places changed.'"),
    ],
    wedo=[
        dict(prompt="What is 1 more than 1,239?", svg=write(PVB(1, 2, 3, 9)),
             work=f'<p class="frame">1 more than 1,239 is {BOX}</p>', a="1,240 (10 ones make 1 ten)",
             notes="ASK: 'Which place does 1 live in?' (ones). 'Add one. How many ones now?' (10). 'Do we need to exchange?' Partners exchange 10 ones for 1 ten: 1,240."),
        dict(prompt="What is 10 less than 1,302?", svg=write(PVB(1, 3, 0, 2)),
             work=f'<p class="frame">10 less than 1,302 is {BOX}</p>', a="1,292 (exchange 1 hundred for 10 tens)",
             notes="Jassim says: 'Impossible! There are no tens.' ASK: 'Is Jassim right?' Exchange 1 hundred for 10 tens together. Take 1 ten away: 9 tens. 'Now 1 thousand, 2 hundreds, 9 tens, 2 ones: 1,292.'"),
        dict(wide=True, prompt="Complete the table.", svg=ml_table(3567), work="",
             a="3,467 · 3,557 · 3,567 · 3,577 · 3,667",
             notes="Point to each heading. ASK: 'Which place changes for 10 less?' (tens). Partner A says it, partner B writes it, then swap. Check the hundreds place for the 100 more and 100 less boxes."),
        dict(prompt="3,562 is 1,000 more than ___. Wafa says 4,562. Is Wafa correct?",
             work=yes_no() + f'<p class="frame">The number is {BOX}</p>', a="No. The missing number is 1,000 less: 2,562.",
             notes="ASK: 'Which number is bigger, 3,562 or the missing number?' (3,562). 'So the missing number is 1,000 LESS.' Take one thousand counter away: 2,562. Partners say: 'Wafa added. Wafa should take away.'"),
    ],
    youdo=[
        dict(stars=1, prompt="What number is shown? Find 100 more.", svg=PVB(2, 4, 3, 6), work=fr("The number is", "100 more is"), a="2,436 · 2,536"),
        dict(stars=1, prompt="What number is shown? Find 10 less.", svg=PVB(3, 2, 5, 1), work=fr("The number is", "10 less is"), a="3,251 · 3,241"),
        dict(stars=1, prompt="Find 1,000 more and 1,000 less than 4,523.", work=f'<p class="frame">1,000 more than 4,523 is {BOX}</p><p class="frame">1,000 less than 4,523 is {BOX}</p>',
             a="5,523 · 3,523"),
        dict(stars=2, prompt="What is 100 more than 2,942?", svg=PVB(2, 9, 4, 2), work=f'<p class="frame">100 more than 2,942 is {BOX}</p>',
             a="3,042 (10 hundreds make 1 thousand)"),
        dict(stars=2, prompt="Find 10 less than 5,813 and 100 less than 9,101.", work=f'<p class="frame">10 less than 5,813 is {BOX}</p><p class="frame">100 less than 9,101 is {BOX}</p>',
             a="5,803 · 9,001"),
        dict(stars=2, wide=True, prompt="Complete the table.", svg=ml_table(2906), work="", a="2,806 · 2,896 · 2,906 · 2,916 · 3,006"),
        dict(stars=3, prompt="Reem says 100 more than 8,950 is 8,1050. Is Reem correct?", work=yes_no() + f'<p class="frame">100 more than 8,950 is {BOX}</p>',
             a="No. 10 hundreds make 1 thousand: 9,050."),
        dict(stars=3, prompt="Dana adds one more counter to 1,314. Circle the numbers Dana could make.",
             work=choices(["2,314", "1,404", "1,324", "1,315", "1,415"]), a="2,314 · 1,324 · 1,315 (not 1,404 or 1,415)"),
    ],
    exit=[
        dict(wide=True, prompt="What is 100 more than 3,904?", svg=PVB(3, 9, 0, 4),
             work=f'<p class="frame">100 more than 3,904 is {BOX}</p>', a="4,004. The hundreds and thousands changed (exchange)."),
        dict(wide=True, prompt="1,000 more than Rashid's number is 3,942. What is Rashid's number?",
             work=f'<p class="frame">Rashid\'s number is {BOX}</p>', a="2,942 (1,000 less than 3,942)"),
    ],
)

# ---------- Guide D (Y4 Aut B1 Step 8), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 1 · Step 8 · Find 1, 10, 100, 1,000 more or less"
L["guide_url"] = "https://drive.google.com/file/d/1Y70JzUkAyUwsgBCbIdkFw8Qze0BnIU2N/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Finding 1, 10, 100 or 1,000 more or less changes only the matching place, unless that place passes 9, when an exchange changes the next place too: “___ more than ___ is ___. The ___ place changed.”</p>
<div class="dnm"><b>Do not miss:</b> change only the matching place, and watch for an exchange when the place is 9 (or 0 for less).</div>
<h4>Key model</h4><p>The Th | H | T | O place value chart with counters: add or take away one counter in the matching place.</p>
<h4>Avoid</h4><p>Teaching it as written column addition or subtraction. Never give the rule “only one digit ever changes”: it fails on 100 more than 4,907 = 5,007.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply, divide, subtract, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read a 4-digit number in a chart: 3,615 has 6 hundreds.</li><li>10 more or less to 1,000: 10 more than 132 is 142.</li><li>Exchange: ten tens make one hundred.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot say how many hundreds or tens are in a 4-digit number, stay here. Run the WR instructional assistant Pre-teach and build the number in the chart before finding more or less.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>place</b> = where a digit is: thousands, hundreds, tens or ones</li><li><b>more / less</b> = add / take away one counter</li><li><b>exchange</b> = swap 10 for 1 in the next place</li></ul>
<h4>Teacher words</h4><ul><li>“Which place does 100 live in?”</li><li>“More or less? Add or take away one counter.”</li><li>“Which place changed? Which stayed the same?”</li><li>“This place has ten: do we need to exchange?”</li></ul>
<h4>Routine</h4><p>Read it, find the place, change one counter, say which place changed, write it. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name the place the amount lives in.</li><li>More: add a counter. Less: take one away.</li><li>Read the new number; say which place changed.</li><li>Say which places stayed the same and why.</li><li>Only then cross a boundary (9 in the place: exchange).</li></ol>
<h4>Watch for</h4><ul><li><b>“Only one place ever changes”:</b> “What if the place already has 9? Show me on the chart.”</li><li><b>Dropping the 0 placeholder</b> (5,7 for 5,007): “The tens are empty. What holds that place?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to the place and says more or less; partner B moves the counter and says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Inverse reversed:</b> “3,562 is 1,000 more than 4,562.” Response: “3,562 is the bigger one, so the other is 1,000 LESS.”</li><li><b>No tens to take away:</b> exchange 1 hundred for 10 tens first.</li></ul>
<h4>If stuck</h4><p>Forced choice: “Does this place reach ten: yes or no?” before asking for the exchange.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a place value chart and counters on every table.</p>
<h4>Skip if overloaded</h4><p>Protect: more and less with no exchange, saying which place changed, and the more or less table. Leave the ★★★ reasoning (Reem, Dana) until the chart method is secure. Keep the inverse: the exit ticket checks it.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>100 more than 3,904 = 4,004: hundreds and thousands changed. Shows: crossing a boundary and the 0 placeholder.</li><li>1,000 more than Rashid's number is 3,942: Rashid's number is 2,942. Shows: the inverse.</li></ul>
<h4>Show call</h4><p>Display 7,960. “Find 100 more. Which places change, and why do we write a 0?” (8,060)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ more than ___ is ___. The ___ place changed.”</p><h4>Support</h4><p>A Th | H | T | O chart and place value counters on every table.</p>""",
}
L["warm_guide"] = _gd(intro='In this warm-up we practice 4 skills from before.', steps=['Read each box aloud.', 'Students do box 1 and box 2.', 'Then box 3 and box 4.', 'Check the answers together.'], point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.", tier2="Read the boxes aloud. Have a multiplication chart, base 10 blocks and a clock face.")
for p, g in zip(L["prereq"], [
    _gd(intro='In this problem we find the hundreds digit.', steps=['Say the places: thousands, hundreds, tens, ones.', 'Point to the hundreds.', 'Write 6.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 3615}], point="Read a 4-digit number: the hundreds digit of 3,615 is 6.", say="“Which digit of 3,615 is in the hundreds place?”", ell="Point to each digit and say its place name: “thousands, hundreds, tens, ones”.", tier2="Build 3,615 with counters on a chart, place by place.", watch="Answering 600 or 36. Response: “We want 1 digit. Point to the hundreds place: 6.”", stuck="Gate: if this is not secure, run the instructional assistant pre-teach and build numbers in the chart before more or less."),
    _gd(intro='In this problem we find 10 more than 132.', steps=['10 lives in the tens.', 'Add 1 ten: 3 tens become 4.', 'Write 142.'], tools=[{'k': 'pvchart', 'digits': 132}, {'k': 'numberline', 'from': 130, 'to': 145, 'jumps': [[132, 142, '+10']]}], point="10 more to 1,000 (Y3).", say="“10 more: which place changes?”", ell="Frame: “10 more than ___ is ___.”", tier2="Base 10: add one rod to 1 flat, 3 rods, 2 cubes.", watch="Writing 133 (changing the ones). Response: “10 lives in the tens place.”"),
    _gd(intro='In this problem we exchange 10 tens.', steps=['Count 10 tens: 10, 20 … 100.', '10 tens make 1 hundred.', 'Circle hundred.'], tools=[{'k': 'pvchart', 'digits': 100}, {'k': 'bundles', 'tens': 10, 'ones': 0}], point="Exchange: ten tens make one hundred.", say="“Ten tens make one…?”", ell="Teach “exchange = swap”. Gesture: hand over 10, take back 1.", tier2="Lay 10 rods next to 1 flat: they are the same size.", watch="Saying “ten” or “one thousand”. Response: “Count the rods in 10s: 10, 20 … 100.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro='In this lesson we will find 1, 10, 100 and 1,000 more or less than a number.', point="Only the matching place changes, unless it makes 10 (or goes below 0): then exchange.", ell="Pre-teach 3 words only: place, more / less, exchange. Point to the chart as you say each one.", student="“___ more than ___ is ___. The ___ place changed.” Rehearse: choral, partner, on your own.", tier2="Model before procedure: move a real counter on a big chart before any writing. Keep the chart visible while students write the new number.")
for p, g in zip(L["ido"], [
    _gd(intro='In this problem we find 1,000, 100, 10 and 1 more and less than 3,615.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 3615}], point="More: add one counter in the matching place. Less: take one away. No exchange here.", say="“1,000 lives in the thousands place. Add one counter: 4,615.”",
        steps="1. Name the place the amount lives in. 2. More: add 1 counter. Less: take 1 away. 3. Read the new number. 4. Say which place changed.",
        student="“100 more than 3,615 is 3,715. The hundreds place changed.”",
        ell="Point to the place, then say “more” or “less”, then the number. Gesture for less: lift a counter off the chart.",
        tier2="Real counters on a big chart: change one counter, read, put it back. Do the 4 more boxes first, then the 4 less boxes.",
        watch="Changing the wrong place (3,616 for 100 more). Response: “Which place does 100 live in?”"),
    _gd(intro='In this problem we find 100 more than 4,907.', steps=['100 lives in the hundreds.', 'Add 1 hundred: 10 hundreds.', 'Exchange 10 hundreds for 1 thousand.', 'Write 5,007.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 4907}, {'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 5007}], point="Crossing a boundary: 10 hundreds = 1 thousand, so 4,907 + 100 = 5,007.", say="“Ten hundreds. Do we need to exchange? Yes. 5 thousands, 0 hundreds.”",
        student="“Ten hundreds is one thousand, so I exchange. I write 0 to hold the empty place.”", ell="Pre-teach “placeholder = a 0 that holds an empty place”.",
        tier2="Physically swap 10 hundred counters for 1 thousand counter.", watch="Writing 4,1007 or 5,7. Response: “Only one digit per place. The empty places get a 0.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro='In this problem we find 1 more than 1,239.', steps=['1 lives in the ones.', 'Add 1: 10 ones.', 'Exchange 10 ones for 1 ten.', 'Write 1,240.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 1239}], point="1 more than 1,239: 10 ones make 1 ten, so 1,240.", say="“How many ones now? Do we exchange?”", ell="Forced choice: “Does the ones place reach ten: yes or no?”",
        tier2="Give 10 one counters and 1 ten counter to swap.", watch="Writing 1,2310. Response: “Can a place hold 10? Exchange.”"),
    _gd(intro='In this problem we find 10 less than 1,302.', steps=['10 lives in the tens: 0 tens.', 'Exchange 1 hundred for 10 tens.', 'Take 1 ten away: 9 tens.', 'Write 1,292.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 1302}], point="10 less than 1,302: no tens, so exchange 1 hundred for 10 tens first.", say="“Is Jassim right that it is impossible?”", student="“I exchange 1 hundred for 10 tens.”",
        ell="Partner frame: “There are no ___, so I exchange 1 ___.”", tier2="Counters on the chart; the instructional assistant swaps the hundred for 10 tens with the student.",
        watch="Taking from the ones (1,301) or saying impossible. Response: “Exchange 1 hundred for 10 tens. Now take 1 ten.”"),
    _gd(intro='In this problem we complete a more or less table.', steps=['Read each heading.', 'Find the place that changes.', 'Add or take away 1 in that place.', 'Write the number.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 3567}], point="The more or less table: one place changes for each heading.", say="“10 less: which place?”", ell="Partner A says it, partner B writes it, then swap. Read the headings together first.",
        tier2="Give a chart with counters to move for each box; do one box at a time.", watch="Mixing up more and less boxes. Response: “Blue is less, green is more. Point to the heading.”"),
    _gd(intro='In this problem we check Wafa. 3,562 is 1,000 more than a number.', steps=['The missing number is smaller.', 'Take 1,000 away from 3,562.', 'Write 2,562.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 3562}, {'k': 'numberline', 'from': 2000, 'to': 4000, 'step': 1000, 'labels': 'all', 'marks': [2562, 3562]}], point="The inverse: ___ is 1,000 more than ? Work backwards: take 1,000 away.", say="“Which number is bigger? So the missing number is 1,000 less.”",
        ell="Partners say: “3,562 is the bigger number. The missing number is 1,000 less.”", tier2="Build 3,562; remove one thousand counter to find the answer.",
        watch="Wafa's 4,562 (adding instead of subtracting). Response: “If 3,562 is bigger, the other is 1,000 LESS.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro='In this problem we read the number. Then we find 100 more.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 2436}], steps="1. Count each place. 2. Write the number. 3. 100 lives in the hundreds: add 1 counter there. 4. Write the new number.", tell="“Read the number first. Then change only the hundreds.”",
        point="Read the chart, then 100 more: add a hundred counter.", ell="Frame: “The number is ___. 100 more is ___.”", tier2="Build it with counters first.",
        watch="Changing the thousands (3,436). Response: “100 lives in the hundreds place.”"),
    _gd(intro='In this problem we read the number. Then we find 10 less.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 3251}], steps="1. Count each place and write the number. 2. 10 lives in the tens: take 1 counter away. 3. Write the new number.", tell="“Less means take away. Look at the tens place.”",
        point="10 less: take a ten away.", ell="Point to the tens place and say “10 less”.", tier2="Cover one ten counter with a finger.",
        watch="Taking away from the ones (3,250). Response: “10 is in the tens place.”"),
    _gd(intro='In this problem we find 1,000 more and 1,000 less than 4,523.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 4523}], steps="1. 1,000 lives in the thousands place. 2. More: add 1 to the thousands digit. 3. Less: take 1 away. 4. Copy the other digits.", tell="“Only the first digit changes. The other digits stay the same.”",
        point="1,000 more and less: only the thousands change.", ell="Read both sentences aloud with a partner first.", tier2="Write 4,523 in a Th | H | T | O chart and change the first digit.",
        watch="Changing the hundreds (4,623). Response: “1,000 lives in the thousands place.”"),
    _gd(intro='In this problem we find 100 more than 2,942.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 2942}], steps="1. Add 1 hundred counter. 2. Count the hundreds: 10? 3. Exchange 10 hundreds for 1 thousand. 4. Write 0 in the hundreds.", tell="“Look out: the hundreds place has 9. Ten hundreds make one thousand.”",
        point="★★ Exchange: 9 hundreds + 1 = 10 hundreds, so 3,042.", ell="Frame: “Ten hundreds is one thousand, so I exchange.”", tier2="Counters on the chart: physically exchange.",
        watch="Writing 2,1042. Response: “One digit per place. Exchange the 10 hundreds.”"),
    _gd(intro='In this problem we find 10 less and 100 less.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 5813}, {'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 9101}], steps="1. Find the place. 2. Is it 0? Exchange 1 from the next place. 3. Take 1 away. 4. Write a 0 in any empty place.", tell="“Check the place. If it is 0, exchange first.”",
        point="★★ Less with a 0: 10 less than 5,813 and 100 less than 9,101.", ell="Point to the place before writing.", tier2="Build 9,101 with counters; take one hundred away.",
        watch="Writing 9,1 or 911. Response: “The hundreds are empty. Write 0 to hold the place.”"),
    _gd(intro='In this problem we complete a more or less table for 2,906.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 2906}], steps="1. Read the heading. 2. Find the place (10 or 100). 3. Add or take away 1 there. 4. Write the number in the box.", tell="“Blue boxes are less. Green boxes are more. Watch for 9s and 0s.”",
        point="★★ The more or less table for 2,906.", ell="Read each heading aloud, then write.", tier2="Do the two easy boxes (10 more, 100 less) first.",
        watch="For 10 less, writing 2,996 or saying “impossible” (no tens). Response: “No tens? Exchange 1 hundred for 10 tens first: 2,896.”", reveals="Whether the student can handle both exchanges."),
    _gd(intro='In this problem we check Reem. Reem says 8,1050.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 8950}, {'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 9050}], steps="1. Build 8,950. 2. Add 1 hundred: 10 hundreds. 3. Exchange for 1 thousand. 4. Write the number with 4 digits.", tell="“A 4-digit number has only 4 digits. Is 8,1050 a real number?”",
        point="★★★ Spot the error: 8,1050 is not a number; 10 hundreds make 1 thousand.", student="“Reem is wrong. Ten hundreds is one thousand, so it is 9,050.”",
        ell="Frame: “Reem is wrong because ___.”", tier2="Build 8,950 with counters and add one hundred.", watch="Agreeing with Reem. Response: “Can one place hold 10?”",
        reveals="Understands exchange, not just a rule."),
    _gd(intro='In this problem Dana adds 1 counter to 1,314.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 1314}], steps="1. Add a 1,000 counter: write the number. 2. Do the same for 100, 10 and 1. 3. Circle the numbers you made.", tell="“One counter changes one place only.”",
        point="★★★ One more counter in any place: 1,000, 100, 10 or 1 more.", ell="Frame: “If Dana adds a ___ counter, Dana makes ___.”", tier2="Give 1,314 in counters and one spare counter to place.",
        watch="Circling 1,404 (two places changed). Response: “One counter changes one place.”", reveals="Can reason about all four places. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro='In this problem we find 100 more than 3,904.', steps=['100 lives in the hundreds: 9 hundreds.', 'Add 1: 10 hundreds.', 'Exchange for 1 thousand.', 'Write 4,004.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 3904}], point="100 more than 3,904 is 4,004: hundreds and thousands changed.", ell="Read the question aloud; students point to the hundreds place.", tier2="Allow counters and a chart.",
        watch="Writing 3,1004. Response: “Ten hundreds is one thousand.”", reveals="Crossing a boundary and the 0 placeholder. Students who write 3,1004 need the instructional assistant pre-teach tomorrow."),
    _gd(intro="In this problem we find Rashid's number.", steps=["Rashid's number is 1,000 less.", 'Take 1 thousand from 3,942.', 'Write 2,942.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 3942}], point="Inverse: Rashid's number is 2,942.", ell="Say: “Rashid's number is the smaller number.”", tier2="Allow counters: build 3,942 and take one thousand away.",
        watch="Writing 4,942 (adding). Response: “3,942 is bigger, so Rashid's number is 1,000 less.”", reveals="Works backwards."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov).
L["warm4"] = [
    dict(q='<p class="big">9 × 4 =</p>', a="36", slide="9 × 4 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'Complete.<p class="frame">4 × {BOX} = 28</p>', a="7", slide="4 × ___ = 28", strand="Divide", when="last month"),
    dict(q='<p class="big">73 − 28 =</p>', a="45", slide="73 − 28 = ___", strand="Subtract", when="last week", calc=True),
    dict(q=f'Write the time.<div class="vis">{svg.clock(3, 25, r=60)}</div><p class="frame">{BOX} : {BOX}</p>', a="3:25",
         slide="What time does the clock show?", strand="Time", when="last term"),
]
L["student_intro"] = "In this lesson we will find 1, 10, 100 and 1,000 more or less than a number."

# Visual / concrete support card for every problem (27 Nov): appended to each problem's note.
PV = lambda n: {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": n}
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
ONE = lambda n, amt, more, res, ex=None: S(
    [f"Build {n:,} with place value counters on a Th H T O chart.", f"{'Add' if more else 'Take away'} one {amt:,} counter." + (f" {ex}" if ex else ""), f"Read the new number: {res:,}."],
    [f"Draw the chart with dots for {n:,}.", f"{'Draw' if more else 'Cross out'} one dot in the {({1: 'ones', 10: 'tens', 100: 'hundreds', 1000: 'thousands'})[amt]}.", "Write the new number."],
    f"“{amt:,} lives in the {({1: 'ones', 10: 'tens', 100: 'hundreds', 1000: 'thousands'})[amt]} place. Change one counter there.”",
    "Use a number line: jump " + ("on " if more else "back ") + f"{amt:,} from {n:,}.", [PV(n), PV(res)])
_SUP = {
    "prereq": [
        S(["Build 3,615 with counters: 3 thousands, 6 hundreds, 1 ten, 5 ones.", "Count the hundred counters: 6."], ["Write 3,615 in a Th H T O chart.", "Circle the digit under H."], "“Find the hundreds place. Read the digit there.”", "Say the places left to right first.", [PV(3615)]),
        ONE(132, 10, True, 142),
        S(["Count out 10 ten rods.", "Lay them next to 1 hundred flat: same size."], ["Draw 10 tens in a row.", "Ring them all: 1 hundred."], "“10 tens make 1 hundred.”", "Count in 10s to 100.", [{"k": "bundles", "tens": 10, "ones": 0}]),
    ],
    "ido": [
        S(["Build 3,615 with counters.", "Add one counter in a place, read the number, take it off again.", "Do the same taking one counter away."], ["Write 3,615 in the chart.", "Change one digit at a time by 1.", "Circle the digit that changed."],
          "“Only the place we change goes up or down by 1.”", "Do the 4 more boxes first, then the 4 less boxes.", [PV(3615)]),
        ONE(4907, 100, True, 5007, "Now 10 hundreds: exchange them for 1 thousand."),
    ],
    "wedo": [
        ONE(1239, 1, True, 1240, "Now 10 ones: exchange them for 1 ten."),
        ONE(1302, 10, False, 1292, "No tens: first exchange 1 hundred for 10 tens."),
        S(["Build 3,567 with counters.", "For each box, change one counter, read the number, put it back."], ["Write 3,567 in the chart.", "Change the tens or hundreds digit by 1 for each box."],
          "“10 more or less: the tens. 100 more or less: the hundreds.”", "Do 10 more and 10 less first.", [PV(3567)]),
        S(["Build 3,562 with counters.", "Take one thousand counter away: 2,562.", "Add it back: 3,562 again."], ["Draw a number line 2,000 to 4,000.", "Mark 3,562. Jump back 1,000."],
          "“3,562 is bigger, so the missing number is 1,000 less.”", "Check: 1,000 more than 2,562 is 3,562.", [PV(3562), {"k": "numberline", "from": 2000, "to": 4000, "step": 1000, "labels": "all", "marks": [2562, 3562], "jumps": [[3562, 2562, "− 1,000"]]}]),
    ],
    "youdo": [
        ONE(2436, 100, True, 2536),
        ONE(3251, 10, False, 3241),
        S(["Build 4,523 with counters.", "Add a thousand counter: 5,523. Take it off.", "Take a thousand counter away: 3,523."], ["Write 4,523 in the chart.", "Change only the thousands digit."],
          "“1,000 lives in the thousands place.”", "Cover the other digits with a finger.", [PV(4523), PV(5523), PV(3523)]),
        ONE(2942, 100, True, 3042, "Now 10 hundreds: exchange them for 1 thousand."),
        S(["Build 5,813. Take one ten away: 5,803.", "Build 9,101. Take one hundred away: 9,001."], ["Write each number in the chart.", "Change the tens, then the hundreds digit."],
          "“The empty place gets a 0.”", "Read each new number aloud with the 0.", [PV(5813), PV(9101)]),
        S(["Build 2,906 with counters.", "10 less: no tens, so exchange 1 hundred for 10 tens first.", "100 more: 10 hundreds, so exchange for 1 thousand."], ["Write 2,906 in the chart.", "Change one digit for each box.", "Look out for the 9 and the 0."],
          "“Watch for 9s and 0s: they need an exchange.”", "Do 10 more and 100 less first: no exchange.", [PV(2906)]),
        ONE(8950, 100, True, 9050, "Now 10 hundreds: exchange them for 1 thousand."),
        S(["Build 1,314 with counters.", "Add one counter in each place, one at a time.", "Write each number you make."], ["Write 1,314 in the chart 4 times.", "Change a different digit each time."],
          "“One counter changes one place.”", "Check each choice: which digit changed?", [PV(1314)]),
    ],
    "exit": [
        S(["Build 3,904. Add one hundred: 10 hundreds.", "Exchange for 1 thousand."], ["Draw the chart.", "Change the hundreds, then exchange."], "“10 hundreds make 1 thousand.”", "Exit ticket: support only after the student tries alone.", [PV(3904)]),
        S(["Build 3,942. Take one thousand away."], ["Draw a number line. Jump back 1,000 from 3,942."], "“Rashid's number is the smaller number.”", "Exit ticket: support only after the student tries alone.", [PV(3942)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = _p["guide"] + _gd(support=_s)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we multiply by 4.", steps=["Read 9 × 4.", "Double 9: 18. Double 18: 36.", "Write 36."],
        point="× 4 is double, then double again.", ell="Frame: “9 × 4 = ___.”", tier2="Give a multiplication chart.",
        watch="Writing 13 (9 + 4). Response: “9 groups of 4.”", tools=[{"k": "multchart", "hit": [9, 4]}, {"k": "array", "rows": 9, "cols": 4, "showTotal": True}],
        support=S(["Make 9 rows of 4 counters.", "Count in 4s: 36."], ["Draw 9 rows of 4 dots.", "Count 10 rows of 4 (40), take 4 away."], "“9 × 4 is 1 four less than 10 × 4.”", "10 × 4 = 40 first.",
                  [{"k": "array", "rows": 9, "cols": 4, "showTotal": True}])),
    _gd(intro="In this box we find the missing number.", steps=["Read 4 × ___ = 28.", "Count in 4s to 28: 7 jumps.", "Write 7."],
        point="The missing number makes both sides equal: 4 × 7 = 28, so 28 ÷ 4 = 7.", ell="Frame: “4 × ___ = 28.”", tier2="Give 28 counters to share into 4 rows.",
        watch="Writing 24 (28 − 4). Response: “4 times what makes 28?”", tools=[{"k": "multchart", "col": 4}, {"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?", "answer": 7}],
        support=S(["Take 28 counters.", "Share them into 4 rows.", "Count 1 row: 7."], ["Draw a number line.", "Jump in 4s from 0 to 28.", "Count the jumps: 7."], "“Use the inverse: 28 ÷ 4.”", "Say the 4s: 4, 8, 12 ...",
                  [{"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?", "answer": 7}])),
    _gd(intro="In this box we subtract.", steps=["Write 73 − 28 in columns.", "Ones: 3 − 8? Exchange 1 ten: 13 − 8 = 5.", "Tens: 6 − 2 = 4.", "Write 45."],
        point="We exchange a ten when there are not enough ones.", ell="Frame: “73 − 28 = ___.”", tier2="Give base 10 blocks.",
        watch="Writing 55 (8 − 3). Response: “Top number first: 3 − 8. Exchange.”", tools=[{"k": "column", "op": "-", "a": 73, "b": 28, "mode": "steps"}],
        support=S(["Make 73 with 7 tens and 3 ones.", "Exchange 1 ten for 10 ones.", "Take away 2 tens and 8 ones: 45."], ["Draw a number line.", "Jump back 20 from 73 to 53, then 8 to 45."],
                  "“Not enough ones, so we exchange a ten.”", "Check: 45 + 28 = 73.", [{"k": "numberline", "from": 40, "to": 75, "step": 5, "marks": [73], "jumps": [[73, 53, "− 20"], [53, 45, "− 8"]]}])),
    _gd(intro="In this box we read the time.", steps=["Short hand: just past 3.", "Long hand on 5: count in 5s to 25.", "Write 3:25."],
        point="The long hand counts minutes in 5s; the short hand shows the hour.", ell="Frame: “The time is ___.”", tier2="Give a geared clock.",
        watch="Writing 5:15. Response: “Short hand: hour. Long hand: minutes.”", tools=[{"k": "clock", "time": "3:25"}],
        support=S(["Set a geared clock to 3:25.", "Count the minutes in 5s."], ["Draw the clock.", "Color the hour hand red, the minute hand blue."], "“Count in 5s for the minutes.”", "Count 5, 10, 15, 20, 25 on the numbers 1 to 5.",
                  [{"k": "clock", "time": "3:25"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: 1,000 more or less with 4-digit numbers is Grade 4 (4.NBT.A.1-2); Grade 3 place value is within 1,000."

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
