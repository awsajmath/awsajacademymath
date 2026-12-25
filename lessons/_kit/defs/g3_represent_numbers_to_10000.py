"""G3 · Represent numbers to 10,000.
Sources: WRM Y4 Autumn Block 1 Step 5 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_g3_place_value.py): the
Thousands | Hundreds | Tens | Ones chart with base-10, place value counters or gray counters, and a Gattegno chart."""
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
    prereq=[
        dict(q=f'How many hundreds make 1,000?<p class="frame">{BOX}</p>', a="10", slide="How many hundreds make 1,000?"),
        dict(q=f'What number is shown?<div class="vis">{svg.pv_chart(4, 1, 3, r=10, cw=96)}</div><p class="frame">{BOX}</p>', a="413", slide="What number is shown in the place value chart?"),
        dict(q=f'What digit is in the <b>tens</b> place of 807?<p class="frame">{BOX}</p>', a="0", slide="What digit is in the tens place of 807?"),
    ],
    intro=dict(
        vocab=[("digit", "one figure, 0 to 9"), ("value", "what a digit is worth"), ("placeholder", "a 0 for an empty place")],
        svg=pv4(3, 2, 3, 5, "base10", foot=["3,000", "200", "30", "5"]),
        rule="Read the chart left to right: thousands, hundreds, tens, ones. An empty place gets a 0.",
        stem="There are ___ thousands, ___ hundreds, ___ tens and ___ ones. The number is ___.",
    ),
    ido=[
        dict(prompt="What number is shown?", svg=pv4(3, 2, 3, 5, "base10"), work=NUM, a="3 thousands, 2 hundreds, 3 tens, 5 ones. The number is 3,235.",
             notes="DO: Point to each place, left to right. SAY: '3 thousands, 2 hundreds, 3 tens, 5 ones.' Write one digit per place: 3,235. SAY: 'The comma comes after the thousands.' Read it: 'three thousand, two hundred and thirty-five.'"),
        dict(prompt="What number is shown?", svg=pv4(2, 0, 6, 4, "base10"), work=NUM, a="2 thousands, 0 hundreds, 6 tens, 4 ones. The number is 2,064.",
             notes="THINK ALOUD: '2 thousands. Hundreds: the place is empty. 0 hundreds. 6 tens, 4 ones.' SAY: 'The 0 is a placeholder. Without it, 264 is a different number.' Write 2,064."),
        dict(prompt="Badr says this number is 134. Badr is wrong. What is the number?", svg=pv4(1, 3, 4, 0),
             work=NUM, a="1 thousand, 3 hundreds, 4 tens, 0 ones. The number is 1,340.",
             notes="ASK: 'How many places are there?' (4). 'What is in the ones place?' (nothing, so 0). SAY: 'Badr forgot the empty place. The number is 1,340.' Point to each counter: 'Its place tells you its value.'"),
    ],
    wedo=[
        dict(prompt="Draw counters to show 1,025.", svg=pv4(0, 0, 0, 0, "blank", body=128),
             work=f'<p class="frame">one thousand and twenty-five</p>', a="1 counter in thousands, 0 in hundreds, 2 in tens, 5 in ones",
             notes="SAY: 'One thousand and twenty-five.' ASK: 'How many thousands? Hundreds? Tens? Ones?' Partners build it with counters on a chart first, then draw. Check the empty hundreds place."),
        dict(wide=True, prompt="The counters are all gray. What number is shown?", svg=pv4(5, 7, 4, 0, "grey"), work=NUM, a="5,740",
             notes="ASK: 'Are these counters worth 1?' (No.) 'The place tells us. Thousands place: 5 thousands.' Count each place, then read: 5,740. The ones place is empty, so 0."),
        dict(wide=True, prompt="What number is shown?", svg=pv4(2, 3, 0, 4, "grey"), work=NUM, a="2,304",
             notes="Cold call: 'What is in the tens place?' (nothing). 'So we write…?' (0). Students write, then show. Watch for 234."),
        dict(prompt="Write the number.", work=f'<p class="frame">4 thousands, 2 hundreds, 7 tens, 1 one = {BOX}</p><p class="frame">6 thousands, 9 hundreds, 5 tens, 2 ones = {BOX}</p>',
             a="4,271 · 6,952",
             notes="SAY: 'One digit for each place.' Watch for 4000200701. Partners read each number aloud with the comma."),
    ],
    youdo=[
        dict(stars=1, prompt="What number is shown?", svg=pv4(1, 6, 5, 2, "base10"), work=NUM, a="1,652"),
        dict(stars=1, prompt="What number is shown?", svg=pv4(2, 3, 6, 5), work=NUM, a="2,365"),
        dict(stars=1, prompt="Draw counters to show 3,142.", svg=pv4(0, 0, 0, 0, "blank", body=128), work="", a="3 thousands, 1 hundred, 4 tens, 2 ones"),
        dict(stars=2, prompt="What number is shown?", svg=pv4(5, 0, 1, 6, "base10"), work=NUM, a="5,016"),
        dict(stars=2, prompt="Mo wants to make 3,250. Is Mo correct?", svg=pv4(3, 2, 0, 5, "grey"), work=yes_no() + f'<p class="frame">Mo made {BOX}</p>',
             a="No. Mo made 3,205. The 5 should be in the tens place."),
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
<div class="dnm"><b>Do not miss:</b> a digit's value depends on its place (Th H T O). An empty place needs a 0: 3,042, not 342.</div>
<h4>Key model</h4><p>The Thousands | Hundreds | Tens | Ones chart with base-10 or place value counters.</p>
<h4>Avoid</h4><p>Breaking apart, comparing or rounding. They are later steps.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, fractions, multiply, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Thousands: 10 hundreds make 1,000.</li><li>Read a 3-digit chart: 413.</li><li>Zero as a placeholder: the tens digit of 807 is 0.</li></ul>
<div class="dnm"><b>Gate:</b> if the Th H T O places are not secure, stay here. Run the instructional assistant pre-teach: on a counting stick, count in thousands to 10,000 and in hundreds through 2,000, cover a number and ask “What number is missing? How do you know?”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>digit</b> = one figure, 0 to 9</li><li><b>value</b> = what a digit is worth</li><li><b>placeholder</b> = a 0 that holds an empty place</li></ul>
<h4>Teacher words</h4><ul><li>“What number is shown? What is the value of each digit?”</li><li>“Which place? So what is this counter worth?”</li><li>“This place is empty. What do we write?”</li><li>“Why is the thousands counter worth more than the ones?”</li></ul>
<h4>Routine</h4><p>Read it, place counters by place, say each value, write the number. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name the Th H T O places and each place's value.</li><li>Read a number from base-10 in the chart (3,235).</li><li>Make the zero placeholder explicit (2,064).</li><li>Swap to counters: count each place, then read the number.</li></ol>
<h4>Watch for</h4><ul><li><b>2,342 written as 2000300402:</b> “One digit per place. Th H T O: 2,342.”</li><li><b>Forgetting the 0 (3,42):</b> “Hundreds is empty: write 0. 3,042.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points place by place, left to right; partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Reading a gray counter as 1:</b> “Which place is it in? That is its value.”</li><li><b>Counters in the wrong place (Mo: 3,205):</b> “5 tens or 5 ones? Move it to the tens place.”</li></ul>
<h4>If stuck</h4><p>Use a 3-digit number first, then add the thousands place. Fill one place at a time.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a labeled Th | H | T | O chart and counters on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read and represent a 4-digit number in the chart, with the zero placeholder. Leave the ★★★ Gattegno chart and digit cards until the chart model is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3 thousands, 0 hundreds, 4 tens, 2 ones = 3,042. Shows: representing with a zero placeholder.</li><li>The 6 in 4,672 is worth 600. Shows: value depends on the place.</li></ul>
<h4>Show call</h4><p>Show counters in a chart with an empty hundreds place (7,083). “What number is this? Why do we need the zero?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“There are ___ thousands, ___ hundreds, ___ tens and ___ ones. The number is ___.”</p><h4>Support</h4><p>Keep a Th | H | T | O chart, base-10 and place value counters on the tables.</p>""",
}
L["warm_guide"] = _gd(intro='In this warm-up we practice 4 skills from before.', steps=['Read each box aloud.', 'Students do box 1 and box 2.', 'Then box 3 and box 4.', 'Check the answers together.'], point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.", tier2="Read the boxes aloud. Have 16 counters to share, a multiplication chart and play QR notes and dirham coins.")
L["learn_guide"] = _gd(intro='In this lesson we will show 4-digit numbers on a place value chart and read them.', point="A digit's value comes from its place: thousands, hundreds, tens, ones.", ell="Pre-teach 3 words only: digit, value, placeholder. Point to the chart places left to right and chorus the four names.",
                       student="“There are ___ thousands, ___ hundreds, ___ tens and ___ ones. The number is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: place counters into a labeled Th | H | T | O chart, never loose counters. Keep the chart visible.")
_K = lambda **k: k  # note fields; the guide html is built at the end with the support card
for p, g in zip(L["prereq"], [
    _K(intro='In this problem we count the hundreds in 1,000.', steps=['Count in 100s to 1,000.', 'Count the jumps: 10.', 'Write 10.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 1000}, {'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'labels': 'all'}], point="10 hundreds make 1,000 (yesterday's lesson).", say="“How many hundreds make one thousand?”",
        ell="Choral count in 100s to 1,000 with a finger for each hundred. Frame: “___ hundreds make 1,000.”",
        tier2="Show the ten frame of ten 100-counters.",
        watch="Answering 100. Response: “Count the hundreds: 100, 200 … 1,000. How many fingers?”",
        stuck="Gate: if this is not secure, recap the ten frame model before the lesson."),
    _K(intro='In this problem we read a 3-digit number on a chart.', steps=['Count the hundreds: 4.', 'Count the tens: 1.', 'Count the ones: 3.', 'Write 413.'], tools=[{'k': 'pvchart', 'digits': 413}], point="Read a 3-digit chart: count each place.", say="“How many hundreds? Tens? Ones?”",
        ell="Point and chorus: hundreds, tens, ones.",
        tier2="Cover all but one place; count it, then uncover the next.",
        watch="Writing 8 (counting all the counters). Response: “Count each place on its own.”"),
    _K(intro='In this problem we find the tens digit of 807.', steps=['Write 807 in a chart.', 'Find the tens place.', 'It is empty: the digit is 0.'], tools=[{'k': 'pvchart', 'digits': 807}], point="Zero as a placeholder.", say="“What digit is in the tens place of 807?”",
        ell="Forced choice: “0 or 8?”",
        tier2="Write 807 in an H | T | O chart and point to the middle box.",
        watch="Answering 8 or 7. Response: “Which place is the tens? Put your finger on it.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _K(intro='In this problem we read a number made with base 10.', steps=['Thousands: 3.', 'Hundreds: 2.', 'Tens: 3. Ones: 5.', 'Write 3,235.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 3235}], point="Read base-10 in the chart: one digit per place.", say="“3 thousands, 2 hundreds, 3 tens, 5 ones. The number is 3,235.”", student="Students echo the full stem.",
        ell="Point to each place before you say its name.",
        tier2="Build 3,235 with real base-10 (thousand cubes or pictures) in a labeled chart.",
        watch="Writing 3000200305. Response: “One digit per place.”"),
    _K(intro='In this problem the hundreds place is empty.', steps=['Thousands: 2.', 'Hundreds: empty, write 0.', 'Tens: 6. Ones: 4.', 'Write 2,064.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 2064}], point="Empty place = 0 placeholder: 2,064.", say="“The hundreds place is empty. What do we write?”", student="“The empty place has zero, so I write 0.”",
        ell="Pre-teach “empty” with an open-hands gesture over the place. Students say “empty, write 0”.",
        tier2="Put a 0 card in the empty hundreds place before reading.",
        watch="Writing 264 (dropping the placeholder). Response: “Is 264 bigger than 1,000? Where did the thousands go?”"),
    _K(intro='In this problem we check Badr. Badr says the number is 134.', steps=['Count the places: 4.', 'Thousands 1, hundreds 3, tens 4.', 'Ones: empty, write 0.', 'Write 1,340.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 1340}], point="Counters in a chart: an empty ones place still needs a 0.", say="“How many places? What is in the ones place?”", student="“Badr is wrong. The number is 1,340.”",
        ell="Frame: “Badr is not correct because the ones place is ___.”",
        tier2="Count the places aloud (4), then write one digit under each.",
        watch="Agreeing with Badr (reading only the counters, not the places). Response: “4 places, so 4 digits.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _K(intro='In this problem we draw counters for 1,025.', steps=['1 thousand: 1 counter.', '0 hundreds: leave it empty.', '2 tens, 5 ones.', 'Check: 1,025.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 1025}], point="Build a number from words, with an empty hundreds place.", say="“One thousand and twenty-five. How many hundreds?” (0)",
        ell="Partners say the number together, then build it.",
        tier2="Build with real counters on a chart, then draw.",
        watch="Putting 2 counters in hundreds (writing 1,205). Response: “Twenty-five is tens and ones. Hundreds: none.”"),
    _K(intro='In this problem the counters are gray. The place gives the value.', steps=['Thousands: 5.', 'Hundreds: 7.', 'Tens: 4. Ones: 0.', 'Write 5,740.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 5740}], point="A gray counter's value comes from its place.", say="“Which place is it in? That is its value.”", student="“This counter is worth 1,000 because it is in the thousands place.”",
        ell="Point to each place heading and say its value as you touch a counter.",
        tier2="Write the place value on a sticky note beside each place.",
        watch="Reading all gray counters as 1 (writing 16). Response: “The place tells you the value.”"),
    _K(intro='In this problem the tens place is empty.', steps=['Thousands: 2.', 'Hundreds: 3.', 'Tens: 0. Ones: 4.', 'Write 2,304.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 2304}], point="Empty tens place: 2,304.", say="“The tens place is empty. So we write…?”",
        ell="Cold call the stem: “There are ___ thousands, ___ hundreds, no tens and ___ ones.”",
        tier2="Cover all but one place; read one place at a time.",
        watch="Writing 234. Response: “Count the digits. Do you have 4?”",
        stuck="Cover all but one place; read one place at a time."),
    _K(intro='In this problem we write numbers from their parts.', steps=['Write one digit for each place.', '4, 2, 7, 1: 4,271.', '6, 9, 5, 2: 6,952.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 4271}, {'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 6952}], point="Write a number from its parts: one digit per place.", say="“4 thousands: write 4. 2 hundreds: write 2.”",
        ell="Partners read each number aloud with the comma: “four thousand, two hundred and seventy-one.”",
        tier2="Draw a Th | H | T | O chart and write one digit in each box first.",
        watch="Writing 4000200701 (each part in full). Response: “Just the digit in each place.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _K(intro='In this problem we read base 10 on a chart.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 1652}], point="Read base-10 in the chart.",
        steps="1. Count the thousands: 1. 2. Count the hundreds: 6. 3. Count the tens: 5. 4. Count the ones: 2. Write 1,652.",
        tell="“Go left to right. One digit for each place. Put the comma after the thousands.”",
        ell="Say the stem first: “There are 1 thousand, 6 hundreds, 5 tens and 2 ones.”",
        tier2="Count each place with a finger, left to right.",
        watch="Writing 14 (counting all the pieces). Response: “Count one place at a time.”"),
    _K(intro='In this problem we read counters on a chart.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 2365}], point="Read labeled counters in the chart.",
        steps="1. Thousands place: 2. 2. Hundreds: 3. 3. Tens: 6. 4. Ones: 5. Write 2,365.",
        tell="“Count the counters in each place separately. Do not add them all up.”",
        ell="Point to each place and say its name before counting.",
        tier2="Cover the other places with a card while you count one.",
        watch="Adding the counters (writing 16). Response: “Count each place on its own. What is in the thousands?”"),
    _K(intro='In this problem we draw counters for 3,142.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 3142}], point="Draw counters to show a number.",
        steps="1. Read 3,142. 2. Draw 3 counters in thousands. 3. Draw 1 in hundreds, 4 in tens. 4. Draw 2 in ones.",
        tell="“Say each digit and its place before you draw.”",
        ell="Frame: “3,142 has ___ thousands, ___ hundred, ___ tens and ___ ones.”",
        tier2="Say the number, then one place at a time.",
        watch="Drawing 3 counters in ones (digits in the wrong place). Response: “The 3 is in the thousands. Which place is that?”"),
    _K(intro='In this problem the hundreds place is empty.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 5016}], point="★★ Empty hundreds place: 5,016.",
        steps="1. Thousands: 5. 2. Hundreds: none, write 0. 3. Tens: 1. 4. Ones: 6. Write 5,016.",
        tell="“Look out for an empty place. It needs a 0.”",
        ell="Students point to the empty place and say “no hundreds” before writing.",
        tier2="Put a 0 card in the empty place first.",
        watch="Writing 516. Response: “Count the digits. Do you have 4? What goes in the empty place?”", reveals="Uses 0 as a placeholder."),
    _K(intro='In this problem we check Mo. Mo wants to make 3,250.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 3205}, {'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 3250}], point="★★ Mo's error: counters in the wrong place.", student="“Mo is wrong. Mo made 3,205. The 5 should be in the tens.”",
        steps="1. Read Mo's chart place by place. 2. Write what Mo made: 3,205. 3. Compare with 3,250. 4. Say which place is wrong.",
        tell="“Read what Mo actually made. Then compare it with 3,250.”",
        ell="Frame: “Mo is not correct. Mo made ___. The 5 should be in the ___ place.”",
        tier2="Write 3,250 in a chart under Mo's chart; compare one place at a time.",
        watch="Saying Yes because the digits match. Response: “Is the 5 in the tens or the ones?”",
        reveals="Value depends on the place."),
    _K(intro='In this problem we write numbers from their parts.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 6037}, {'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 9050}], point="★★ Missing places: 6,037 and 9,050.",
        steps="1. Draw Th | H | T | O. 2. Write each digit given in its place. 3. Put 0 in any empty place. 4. Read the number.",
        tell="“The second one skips hundreds and ones. Those places still need a 0.”",
        ell="Read each line aloud, pointing to “thousands”, “hundreds”, “tens”, “ones”.",
        tier2="Give a blank 4-place chart to fill before writing the number.",
        watch="Writing 637 or 95. Response: “Is 637 bigger than 1,000? Put a 0 in each empty place.”", reveals="Holds two empty places with zeros."),
    _K(intro='In this problem we read a Gattegno chart.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 3642}], point="★★★ Gattegno chart: one cell from each row.",
        steps="1. Find the shaded thousands: 3,000. 2. Hundreds: 600. 3. Tens: 40. 4. Ones: 2. Put them together: 3,642.",
        tell="“Each row is a different place. Find the one shaded cell in each row.”",
        ell="Frame: “3,000 and 600 and 40 and 2 make ___.”",
        tier2="Read the rows from the top: 3,000 + 600 + 40 + 2.",
        watch="Writing 3000600402. Response: “One digit for each row.”",
        reveals="Same number, a new representation. Skip if overloaded."),
    _K(intro='In this problem we make 4-digit numbers with 4 cards.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 2053}, {'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 5320}], point="★★★ Make numbers from digit cards.",
        steps="1. Choose a first card that is not 0. 2. Place the other three cards. 3. Write the number with a comma. 4. Change the order for a second number.",
        tell="“A 4-digit number cannot start with 0. Use every card once.”",
        ell="Frame: “I made ___ and ___.” Read each number aloud.",
        tier2="Give real digit cards to move on a Th | H | T | O chart.",
        watch="Putting 0 first (0,253 is not a 4-digit number). Response: “Read it. Does 0,253 have any thousands?”", reveals="Reasons about place value systematically."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _K(intro='In this problem we write a number with an empty hundreds place.', steps=['3 thousands: 3.', '0 hundreds: 0.', '4 tens, 2 ones.', 'Write 3,042.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 3042}], point="Represent with a zero placeholder: 3,042.",
        ell="Read the task aloud once; point to each place word.",
        tier2="A blank chart may be on the desk; no adult prompting.",
        watch="Writing 342. Note who drops the placeholder.",
        reveals="Zero placeholder. Students who write 342 need the chart model again tomorrow."),
    _K(intro='In this problem we find the value of the 6 in 4,672.', steps=['Find the place of the 6.', 'It is in the hundreds.', '6 hundreds = 600.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 4672}], point="Value depends on the place: the 6 in 4,672 is worth 600.",
        ell="Read it aloud once; point to “value” on the word wall.",
        tier2="No adult prompting.",
        watch="Writing 6. Note who gives the digit, not its value.",
        reveals="Digit versus value. Students who write 6 read the digit, not its value."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov).
L["warm4"] = [
    dict(q='<p class="big">58 + 37 =</p>', a="95", slide="58 + 37 = ___", strand="Add and subtract", when="fluency", calc=True),
    dict(q=f'Find half of 16.<p class="frame">Half of 16 = {BOX}</p>', a="8", slide="Half of 16 = ___", strand="Fractions", when="last week"),
    dict(q='<p class="big">6 × 3 =</p>', a="18", slide="6 × 3 = ___", strand="Multiply", when="last month", calc=True),
    dict(q=f'A pen costs 75 dh. Pay with QR 2. Find the change.<p class="frame">QR {BOX} and {BOX} dh</p>', a="QR 1 and 25 dh",
         slide="A pen costs 75 dh. Pay with QR 2. Find the change.", strand="Money", when="last term"),
]
L["student_intro"] = "In this lesson we will show 4-digit numbers on a place value chart and read them."


# Visual / concrete support card for every problem (26 Nov), in the order of the lists above.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
PV = lambda d: {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": d}
EX = "Exit ticket: support only after the student tries alone."
MAT = "Use a Th | H | T | O mat with real place value counters."
_SUP = {
    "prereq": [
        S(["Stack 10 hundred flats.", "They make 1 thousand cube."], ["Count in 100s on a number line to 1,000.", "Count the jumps: 10."], "“10 hundreds make 1,000.”", "Count in 100s on fingers.", [PV(1000)]),
        S(["Put 4 hundreds, 1 ten and 3 ones counters on a mat.", "Read each place: 413."], ["Write one digit under each place."], "“Count each place on its own.”", MAT, [{"k": "pvchart", "digits": 413}]),
        S(["Build 807 with counters.", "The tens place is empty."], ["Write 8, 0, 7 in an H | T | O chart.", "Circle the tens box."], "“An empty place has the digit 0.”", "Point to the middle box: tens.", [{"k": "pvchart", "digits": 807}]),
    ],
    "ido": [
        S(["Build 3,235 with base 10: 3 cubes, 2 flats, 3 rods, 5 ones.", "Read place by place."], ["Write one digit under each place.", "Put the comma after the thousands."], "“One digit for each place.”", MAT, [PV(3235)]),
        S(["Build 2,064 with base 10.", "Put a 0 card in the empty hundreds place."], ["Write 2, 0, 6, 4 under the places."], "“The 0 holds the empty place.”", "Compare 264 and 2,064 on 2 mats.", [PV(2064)]),
        S(["Build Badr's counters on a mat.", "Put a 0 card in the empty ones place.", "Read: 1,340."], ["Write one digit under each of the 4 places."], "“4 places, so 4 digits.”", MAT, [PV(1340)]),
    ],
    "wedo": [
        S(["Say “one thousand and twenty-five”.", "Put 1 thousand, 0 hundreds, 2 tens, 5 ones on a mat.", "Draw the counters."], ["Write 1, 0, 2, 5 above the places first."], "“Twenty-five is tens and ones. No hundreds.”", MAT, [PV(1025)]),
        S(["Put gray counters on a labeled mat.", "Say the value of each place as you count."], ["Write the place value on a sticky note in each column."], "“The place gives the value.”", MAT, [PV(5740)]),
        S(["Build 2,304 with counters.", "Put a 0 card in the empty tens place."], ["Write 2, 3, 0, 4 under the places."], "“No tens: write 0.”", "Cover all but one place; read it.", [PV(2304)]),
        S(["Build 4,271 on a mat, then 6,952."], ["Draw a Th | H | T | O chart.", "Write one digit in each box."], "“Just the digit in each place.”", MAT, [PV(4271), PV(6952)]),
    ],
    "youdo": [
        S(["Build 1,652 with base 10.", "Read place by place."], ["Write one digit under each place."], "“Left to right: thousands, hundreds, tens, ones.”", MAT, [PV(1652)]),
        S(["Copy the counters onto a mat.", "Count each place on its own."], ["Write one digit under each place."], "“Do not add all the counters.”", "Cover the other places with a card.", [PV(2365)]),
        S(["Build 3,142 with counters on a mat.", "Copy them into the chart."], ["Write 3, 1, 4, 2 above the places first."], "“Say each digit and its place.”", MAT, [PV(3142)]),
        S(["Build 5,016 with base 10.", "Put a 0 card in the empty hundreds place."], ["Write 5, 0, 1, 6 under the places."], "“An empty place needs a 0.”", "Count the digits: 4.", [PV(5016)]),
        S(["Build Mo's counters: 3,205.", "Build 3,250 on a second mat.", "Find the place that is different."], ["Write both numbers in charts, one under the other."], "“The 5 is in the ones. It should be in the tens.”", MAT, [PV(3205), PV(3250)]),
        S(["Build 6,037 and 9,050 on a mat.", "Put 0 cards in the empty places."], ["Draw a chart. Write each digit. Fill empty places with 0."], "“Every empty place needs a 0.”", MAT, [PV(6037), PV(9050)]),
        S(["Build 3,000, 600, 40 and 2 with arrow cards.", "Lay the cards on top of each other: 3,642."], ["Write 3,000 + 600 + 40 + 2.", "Write the digits in a chart."], "“One shaded cell in each row.”", "Use place value arrow cards.", [PV(3642)]),
        S(["Use real digit cards 2, 0, 5, 3 on a mat.", "Do not put 0 first.", "Move the cards to make a new number."], ["Write each number in a chart."], "“Use every card once. 0 cannot go first.”", "Start with the biggest digit first.", [PV(2053), PV(5320)]),
    ],
    "exit": [
        S(["Build 3 thousands, 4 tens, 2 ones on a mat.", "Put a 0 card in the hundreds."], ["Write one digit under each place."], "“The empty hundreds needs a 0.”", EX, [PV(3042)]),
        S(["Build 4,672 on a mat.", "Find the 6 counters: they are hundreds.", "6 hundreds is 600."], ["Write 4,672 in a chart.", "Read the 6's column."], "“The place gives the value.”", EX, [PV(4672)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = _gd(**dict(_p["guide"], support=_s))

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we add.", steps=["Add the tens: 50 + 30 = 80.", "Add the ones: 8 + 7 = 15.", "80 + 15 = 95."], point="15 ones is 1 ten and 5 ones.",
        ell="Frame: “58 + 37 = ___.”", tier2="Give base 10 blocks.", watch="Writing 85 (forgets the ten). Response: “8 + 7 = 15: 1 more ten.”",
        tools=[{"k": "column", "op": "+", "a": 58, "b": 37}, {"k": "numberline", "from": 55, "to": 100, "step": 5, "jumps": [[58, 88, "+30"], [88, 95, "+7"]]}],
        support=S(["Make 58 and 37 with base 10.", "Exchange 10 ones for 1 ten.", "Count: 95."], ["Draw a number line.", "Jump 30 from 58, then 7."], "“10 ones make 1 ten.”", "Try 58 + 40 − 3.",
                  [{"k": "column", "op": "+", "a": 58, "b": 37}])),
    _gd(intro="In this box we find half.", steps=["Half means 2 equal parts.", "Share 16 into 2 groups.", "Write 8."], point="Half of 16 is one of 2 equal parts: 8 + 8 = 16.",
        ell="Frame: “Half of 16 is ___.”", tier2="Give 16 counters to share.", watch="Writing 32 (double). Response: “Half is smaller. Share into 2.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 16, "groups": 2, "each": "?", "answer": 8}, {"k": "counters", "n": 16}],
        support=S(["Take 16 counters.", "Share them into 2 groups, 1 at a time.", "Count 1 group: 8."], ["Draw a bar for 16.", "Split it into 2 equal parts."], "“8 and 8 make 16.”", "Use doubles: double 8 is 16.",
                  [{"k": "barmodel", "mode": "share", "total": 16, "groups": 2, "each": "?", "answer": 8}])),
    _gd(intro="In this box we multiply.", steps=["Read 6 × 3.", "Count in 3s 6 times.", "Write 18."], point="6 × 3 is 6 groups of 3.",
        ell="Frame: “6 × 3 = ___.”", tier2="Give a multiplication chart.", watch="Writing 9 (6 + 3). Response: “6 groups of 3.”",
        tools=[{"k": "multchart", "col": 3, "hit": [6, 3]}, {"k": "equalgroups", "groups": 6, "each": 3, "total": 18}],
        support=S(["Make 6 groups of 3 counters.", "Count in 3s: 18."], ["Draw 6 circles with 3 dots each."], "“6 groups of 3 is 18.”", "Count in 3s on fingers.", [{"k": "equalgroups", "groups": 6, "each": 3, "total": 18}])),
    _gd(intro="In this box we find change.", steps=["QR 2 is 200 dh.", "Count on from 75 dh to 100 dh: 25 dh.", "Then 100 dh to 200 dh: QR 1.", "Change: QR 1 and 25 dh."],
        point="Change is the difference: count on from the price to the money paid.", ell="Frame: “The change is QR ___ and ___ dh.”", tier2="Give play coins and notes.",
        watch="Writing QR 1 and 75 dh (subtracts the wrong way). Response: “Count on from 75 dh.”",
        tools=[{"k": "coins", "bills": [1, 1], "price": "75 dh"}, {"k": "numberline", "from": 75, "to": 200, "step": 25, "jumps": [[75, 100, "+25"], [100, 200, "+100"]]}],
        support=S(["Put out 2 QR 1 notes.", "Pay 75 dh: swap 1 note for coins, give 75 dh.", "Count what is left: QR 1 and 25 dh."], ["Draw a number line from 75 to 200.", "Jump to 100, then to 200."],
                  "“Count on from the price.”", "Use real play money.", [{"k": "coins", "bills": [1, 1], "price": "75 dh"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Numbers to 10,000 are Grade 4 (4.NBT.A.2)."
