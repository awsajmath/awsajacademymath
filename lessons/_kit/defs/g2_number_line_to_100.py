"""G2 · Number line to 100.
Sources: WRM Y3 Autumn Block 1 Step 3 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Number lines are redrawn big and clean for SPED/ELL, with blue
span brackets (whole and one interval), write-in boxes and orange arrows (defs/_g2_numberline.py)."""
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._g2_numberline import nl, frame

STEPS = (frame(f'The start is {BOX} The end is {BOX}')
         + frame(f'There are {BOX} intervals. Each interval is worth {BOX}'))
EACH = frame(f'Each interval is worth {BOX}')
EST = frame(f'It is between {BOX} and {BOX}. It is closer to {BOX}')

L = dict(
    id="G2_Number_line_to_100", warm_h=30, check_h=48,
    tools=["numberline", "hundred", "rod", "cube"],
    grade="Grade 2",
    title="Number line to 100",
    ican="I can read numbers on a number line to 100.",
    ccss="2.MD.B.6, 2.NBT.A.1",
    wrm="WRM Year 3 · Autumn Block 1 · Step 3",
    warm_domains=["Fractions", "Shapes", "Multiply", "Time"],
    warm=[
        dict(low=dict(q=f'2 quarters = {SBOX} half', a="1", slide="2 quarters = ___ half"),
             high=dict(q=f'Half of 14 = {SBOX}', a="7", slide="Half of 14 = ___")),
        dict(low=dict(q=f'A shape with 4 sides is a…{choices(["triangle", "quadrilateral"])}', a="quadrilateral", slide="A shape with 4 sides is a triangle or a quadrilateral?"),
             high=dict(q=f'A sphere has {SBOX} flat faces.', a="0", slide="A sphere has ___ flat faces.")),
        dict(low=dict(q=f'<p class="big">2 × 5 = {SBOX}</p>', a="10", slide="2 × 5 = ___"),
             high=dict(q=f'<p class="big">4 × 6 = {SBOX}</p>', a="24", slide="4 × 6 = ___")),
        dict(low=dict(q=f'<p class="big">1 week = {SBOX} days</p>', a="7", slide="1 week = ___ days"),
             high=dict(q=f'Quarter to 4 is 3:{SBOX}', a="45", slide="Quarter to 4 is 3:___")),
    ],
    prereq=[
        dict(q=f'Count in 10s.<p class="big">50, 60, {SBOX}</p>', a="70", slide="Count in 10s: 50, 60, ___"),
        dict(q=f'<p class="big">100 ÷ 10 = {SBOX}</p>', a="10", slide="100 ÷ 10 = ___", calc=False),
        dict(q=f'Count the <b>intervals</b> (spaces).<div class="vis">{nl(0, 20, 4, W=250, fs=24)}</div><p class="frame">{BOX} intervals</p>', a="4", slide="How many intervals (spaces) from 0 to 20?"),
    ],
    intro=dict(
        vocab=[("interval", "the space between two marks"), ("mark", "a line on the number line"), ("estimate", "a close, sensible guess")],
        svg=nl(0, 40, 4, labels="all", spans=[(0, 10, "10"), (0, 40, "40")]),
        rule="Read the start and the end. Count the intervals (spaces, not marks). Find what each interval is worth. Then count up.",
        stem="The start is ___. The end is ___. There are ___ intervals. Each interval is worth ___.",
    ),
    ido=[
        dict(wide=True, prompt="What are the missing numbers?", svg=nl(0, 20, 10, labels=[0, 20], boxes=[2 * i for i in range(1, 10)]),
             work=EACH, a="Start 0, end 20 · 10 intervals · 20 ÷ 10 = 2 each: 2, 4, 6, 8, 10, 12, 14, 16, 18",
             notes="SAY: 'The start is 0. The end is 20.' Point to each SPACE and count: 1, 2 … 10. SAY: 'There are 10 intervals. 20 ÷ 10 = 2. Each interval is worth 2. The line counts up in 2s.' Count up and write 2, 4 … 18."),
        dict(wide=True, prompt="What are the missing numbers?", svg=nl(20, 40, 4, labels=[20, 40], boxes=[25, 30, 35]),
             work=EACH, a="Start 20, end 40 · 4 intervals · 20 ÷ 4 = 5 each: 25, 30, 35",
             notes="THINK ALOUD: 'This line does not start at 0. Start 20, end 40. The difference is 20.' Count the 4 spaces. SAY: '20 ÷ 4 = 5. Each interval is worth 5.' Count up from 20: 25, 30, 35."),
        dict(wide=True, prompt="What number is the arrow pointing to?", svg=nl(0, 100, 10, labels="all", arrows=[(65, None)]),
             work=frame(f'It is halfway between {BOX} and {BOX}') + frame(f'Half of 10 is {BOX}. The number is {BOX}'),
             a="65 (halfway between 60 and 70, half of 10 is 5)",
             notes="ASK: 'Is the arrow on a mark?' (No.) 'Which two marks is it between?' (60 and 70.) SAY: 'It is halfway. Half of 10 is 5. 60 + 5 = 65.'"),
    ],
    wedo=[
        dict(wide=True, prompt="What are the missing numbers?", svg=nl(0, 60, 6, labels=[0, 60], boxes=[10, 20, 30, 40, 50]),
             work=EACH, a="Start 0, end 60 · 6 intervals · 60 ÷ 6 = 10 each: 10, 20, 30, 40, 50",
             notes="ASK: 'What is the start? The end?' Partners point to each space and count: 6 intervals. 'So each interval is worth…?' (10). Count up together and fill the boxes."),
        dict(wide=True, prompt="Rami says: “This number line counts up in 5s.” Show that Rami is right.", svg=nl(0, 50, 10, labels=[0, 50], boxes=[5, 10, 15, 20, 25, 30, 35, 40, 45]),
             work=frame(f'50 ÷ 10 = {BOX}. It counts up in {BOX}s.'), a="50 ÷ 10 = 5. It counts up in 5s: 5, 10, 15 … 45",
             notes="ASK: 'How many intervals?' (10, not 11 marks.) '50 ÷ 10?' (5). Partners count up in 5s and fill every box. SAY: 'Rami is right. Each interval is worth 5.'"),
        dict(prompt="Draw an arrow to show where 30 and 80 belong.", svg=nl(0, 100, 10, labels=[0, 100], draw=True, W=400, fs=26, room=40),
             work=EACH, a="Each interval is worth 10. 30 is on the 3rd mark after 0. 80 is on the 8th mark (2 marks before 100).",
             notes="SAY: 'First find what each interval is worth: 100 ÷ 10 = 10.' Touch the marks: 10, 20, 30. Draw the arrow. ASK: 'Is it quicker to count back from 100 for 80?' (100, 90, 80)."),
        dict(prompt="Estimate the number the arrow is pointing to.", svg=nl(0, 50, 5, labels="all", arrows=[(28, None)], W=400, fs=26, abw=62),
             work=EST, a="about 28 (between 20 and 30, closer to 30)",
             notes="ASK: 'Is the arrow on a mark?' (No.) SAY: 'So we estimate.' 'Between which marks?' (20 and 30.) 'Halfway is 25. Is it before or after halfway?' (After, closer to 30.) Accept 27, 28 or 29."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Complete the number line.", svg=nl(0, 100, 10, labels=[0, 10, 20, 50, 60, 80, 100], boxes=[30, 40, 70, 90]),
             work="", a="30 · 40 · 70 · 90"),
        dict(stars=1, wide=True, prompt="Complete the number line.", svg=nl(20, 30, 10, labels=[20, 22, 24, 26, 27, 29, 30], boxes=[21, 23, 25, 28]),
             work="", a="21 · 23 · 25 · 28 (each interval is worth 1)"),
        dict(stars=1, prompt="What numbers are the arrows pointing to?", svg=nl(0, 100, 10, labels=[0, 100], arrows=[(20, None), (60, None), (90, None)], W=400, fs=26, abw=62),
             work=EACH, a="20 · 60 · 90 (each interval is worth 10)"),
        dict(stars=2, prompt="What numbers are the arrows pointing to?", svg=nl(60, 70, 10, labels=[60, 70], arrows=[(63, None), (66, None), (69, None)], W=400, fs=26, abw=62),
             work=EACH, a="63 · 66 · 69 (each interval is worth 1)"),
        dict(stars=2, prompt="Draw an arrow to show where 10, 35 and 45 belong.", svg=nl(0, 50, 10, labels=[0, 25, 50], draw=True, W=400, fs=26, room=40),
             work=EACH, a="Each interval is worth 5. 10 is the 2nd mark · 35 is the 7th mark · 45 is the 9th mark (one before 50)."),
        dict(stars=2, prompt="Complete the number line.", svg=nl(0, 100, 5, labels=[0, 100], boxes=[20, 40, 60, 80], W=400, fs=26, abw=62),
             work=EACH, a="Each interval is worth 20: 20 · 40 · 60 · 80"),
        dict(stars=3, prompt="Estimate the numbers the arrows are pointing to.", svg=nl(0, 100, 10, labels=[0, 50, 100], arrows=[(15, None), (45, None), (85, None)], W=400, fs=26, abw=62),
             work="", a="about 15 · about 45 · about 85 (each is halfway between two marks)"),
        dict(stars=3, prompt="Estimate where 27, 48 and 79 belong. Draw arrows.", svg=nl(0, 100, 10, labels=[0, 20, 40, 60, 80, 100], draw=True, W=400, fs=26, room=40),
             work=frame(f'27 is between 20 and 30. It is closer to {BOX}'), a="27: a little before halfway between 20 and 30 (closer to 30) · 48: just before 50 · 79: just before 80"),
    ],
    exit=[
        dict(wide=True, prompt="This line goes from 0 to 50 with 5 intervals. What is each interval worth?", svg=nl(0, 50, 5, labels=[0, 50], boxes=[10, 20, 30, 40], W=420, fs=24),
             work=frame(f'Each interval is worth {BOX}') + frame(f'It counts up in {BOX}s.'), a="10. The line counts up in 10s: 10, 20, 30, 40"),
        dict(wide=True, prompt="Draw an arrow to estimate where 75 belongs.", svg=nl(0, 100, 10, labels=[0, 20, 40, 60, 80, 100], draw=True, W=420, fs=24, room=40),
             work=frame(f'75 is between {BOX} and {BOX}'), a="Halfway between 70 and 80. It is an estimate because 75 is not on a mark."),
    ],
)

# ---------- Guide D (Y3 Aut B1 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 1 · Step 3 · Number line to 100"
L["guide_url"] = "https://drive.google.com/file/d/1x2flj2MMypwUUigxeARcNBJ8NR0LZ2CZ/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A number line is split into equal intervals, and each interval is worth the whole ÷ the number of intervals: “The start is ___. The end is ___. There are ___ intervals. Each interval is worth ___.”</p>
<div class="dnm"><b>Do not miss:</b> work out what each interval is worth first, then everything else follows. Count the intervals (spaces), not the marks.</div>
<h4>Key model</h4><p>A big number line with the marks labeled in color; count the spaces, not the marks.</p>
<h4>Avoid</h4><p>Only showing 0 to 100 lines in 10s. Accepting a placed number without asking “Is it on a mark or between marks?”</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, shapes, multiply, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in 10s: 50, 60, 70.</li><li>Divide the whole by the intervals: 100 ÷ 10 = 10.</li><li>Count intervals, not marks: 0 to 20 has 4 spaces.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot count in 10s or 5s, or cannot answer 100 ÷ 10 and 50 ÷ 5, they cannot find the interval value. Stop and run the instructional assistant pre-teach: counting stick, count forwards and back in 10s, then divide the line.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>interval</b> = the space between two marks</li><li><b>mark</b> (WRM: division) = a line on the number line</li><li><b>estimate</b> = a close, sensible guess</li></ul>
<h4>Teacher words</h4><ul><li>“What is the start point? What is the end point?”</li><li>“How many intervals? What is each interval worth?”</li><li>“What is the line counting up in? How do you know?”</li><li>“Why can you only estimate this one? Is it on a mark?”</li></ul>
<h4>Routine</h4><p>Read the ends, count the intervals, divide, label, then place or estimate. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read the start and the end.</li><li>Count the intervals (spaces, not marks).</li><li>Each interval = range ÷ intervals.</li><li>Say what the line counts up in; label the marks.</li><li>For an arrow between marks: find the two marks, then halfway.</li></ol>
<h4>Watch for</h4><ul><li><b>Assumes it counts in 1s or 10s:</b> “Read the ends. Divide by the intervals. What is each worth?”</li><li><b>Counts marks, not intervals:</b> “Count the spaces between the marks.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to each space and counts; partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Treats an estimate as exact:</b> “Is it on a mark? No, so we estimate.”</li><li><b>Miscounts intervals, so wrong labels:</b> re-count, re-divide, label each mark.</li></ul>
<h4>If stuck</h4><p>Forced choice first: “Before or after halfway? Closer to which end?” then the number.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a big labeled 0 to 100 line on the board.</p>
<h4>Skip if overloaded</h4><p>Protect: read the line, find the interval value, place exact numbers. Leave the ★★★ estimating until reading marks is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>0 to 50, 5 intervals: each is worth 10, counting up in 10s. Shows: interval value = range ÷ intervals.</li><li>Estimate 75 on a 0 to 100 line in 10s: halfway between 70 and 80. Shows: estimating within an interval.</li></ul>
<h4>Show call</h4><p>Show a 0 to 100 line in 10s with an arrow at 55. “What number? On a mark or between? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“The start is ___. The end is ___. There are ___ intervals. Each interval is worth ___.”</p><h4>Support</h4><p>Keep a large 0 to 100 number line visible, and 10 rods to show each interval is 10.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have a paper square cut into quarters, 14 counters, a ball and a clock on the table.")
for p, g in zip(L["prereq"], [
    _gd(point="Count on in 10s.", say="“50, 60… what comes next?”", ell="Choral count in 10s with a hand jump for each ten.",
        tier2="Count along 10 rods, touching each one.", watch="Saying 61 (counting in 1s). Response: “Jump a whole ten: 60, 70.”",
        stuck="Gate: if counting in 10s is not secure, run the instructional assistant pre-teach with the counting stick."),
    _gd(point="Divide 100 into 10 equal parts.", say="“10 groups of 10 make 100. So 100 ÷ 10 is…?”", ell="Frame: “100 shared into 10 is ___.”",
        tier2="Show 10 rods making 100; share them into 10 piles.", watch="Answering 90 (subtracting). Response: “÷ means share into equal groups.”"),
    _gd(point="Count intervals (spaces), not marks.", say="“Point to each space. How many spaces?”", ell="Teach: “interval = space”. Students point and say “space” for each one.",
        tier2="Shade each space in a different color, then count the colors.", watch="Counting 5 marks instead of 4 spaces. Response: “Count the spaces, not the lines.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Each interval is worth the whole ÷ the number of intervals.", ell="Pre-teach 3 words only: interval, mark, estimate. Point to a space, a mark and a between-point as you say each word.",
                       student="“The start is ___. The end is ___. There are ___ intervals. Each interval is worth ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: label every mark in color on a big line before any reading. Keep the labeled line up all lesson.")
for p, g in zip(L["ido"], [
    _gd(point="Read the ends, count 10 intervals, divide: 20 ÷ 10 = 2.", steps="1. Read the start and end. 2. Count the spaces. 3. Divide. 4. Count up and write.",
        say="“The start is 0. The end is 20. There are 10 intervals. Each interval is worth 2.”", student="Students echo the full stem.",
        ell="Point to each space as the class counts aloud; then chorus the stem.", tier2="Hop a finger along the line saying 2, 4, 6.",
        watch="Writing 1, 2, 3 (assumes it counts in 1s). Response: “Read the ends. 20 ÷ 10. What is each worth?”"),
    _gd(point="A line that does not start at 0: the range is 40 − 20 = 20, so 20 ÷ 4 = 5.", say="“Start 20, end 40. How far is that? How many intervals?”",
        student="“Each interval is worth 5. The line counts up in 5s.”", ell="Gesture the range: one hand on 20, one on 40, “the difference is 20.”",
        tier2="Cover the 20 with a sticky note showing 0 and 20, then reveal: same jumps, start at 20.", watch="Writing 21, 22, 23 or 30, 40, 50. Response: “Find the difference first, then divide.”"),
    _gd(point="An arrow between marks: find the two marks, then halfway (half of 10 is 5).", say="“Is it on a mark? Which two marks is it between?”",
        student="“It is halfway between 60 and 70. It is 65.”", ell="Point and say: “between”, “halfway”. Students repeat with the gesture.",
        tier2="Zoom in: draw 60 to 70 on the board with 10 small marks and find the middle.", watch="Saying 60 or 70 (snapping to a mark). Response: “Is it on the mark? No. It is between.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Same routine: 60 ÷ 6 = 10 each.", say="“What is the start? The end? How many intervals?”", ell="Partners say the stem together, then one alone.",
        tier2="Give a 6-space paper strip to fold and count.", watch="Writing 1, 2, 3 (assumes it counts in 1s), or dividing by the 7 marks. Response: “Count the spaces: 6. 60 ÷ 6.”"),
    _gd(point="Rami is right: 10 intervals, 50 ÷ 10 = 5.", say="“How many intervals? So what does each interval count up in?”", student="“Rami is right. Each interval is worth 5.”",
        ell="Frame: “Rami is right because ___.”", tier2="Count up in 5s on fingers, touching each box.",
        watch="Counting 11 marks and saying it cannot be 5s. Response: “Count the spaces, not the marks.”"),
    _gd(point="Place exact numbers on marks: first find each interval (10), then count to the mark.", say="“What is each interval worth? Count the marks: 10, 20, 30.”",
        ell="Students point and say “30 is here, on a mark.”", tier2="Lightly write 10, 20 … 90 under the marks first, then draw the arrows.",
        watch="Drawing 30 on the 4th mark (counting 0 as 1). Response: “0 is the start. The first jump lands on 10.”"),
    _gd(point="Between marks we can only estimate: before or after halfway, closer to which mark.", say="“Is it on a mark? Before or after halfway?”",
        student="“It is between 20 and 30. It is closer to 30. It is about 28.”", ell="Pair “closer to” with “nearer to” and point.",
        tier2="Forced choice: “Is it nearer 20 or 30?” then the number.", watch="Writing exactly 25 for every between-point. Response: “Is it at halfway, or past it?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Fill missing tens on a 0 to 100 line.", steps="1. Each interval is worth 10. 2. Count up from the last number. 3. Write it in the box.",
        tell="“Look at the numbers already there. What does the line count up in?”", ell="Count aloud in 10s while writing.",
        tier2="Use the hundred square column 10, 20, 30 next to the line.", watch="Writing 35 after 20 (guessing halfway). Response: “Count up one interval: 20, 30.”"),
    _gd(point="A zoomed line from 20 to 30: each interval is worth 1.", steps="1. Start 20, end 30. 2. Count the spaces: 10. 3. 10 ÷ 10 = 1. 4. Count up in 1s.",
        tell="“This line counts in 1s, not 10s. Look at 22 and 24.”", ell="Frame: “After 20 comes ___.”", tier2="Lay 10 cubes along the line, one per space.",
        watch="Writing 30, 40 (assumes 10s). Response: “Read the ends: 20 to 30. Count the spaces.”"),
    _gd(point="Read arrows on marks: each interval is worth 10.", steps="1. Find what each interval is worth. 2. Hop from 0 to the arrow. 3. Write the number.",
        tell="“Count the jumps, not the marks. Start counting after 0.”", ell="Say each answer: “The arrow points to ___.”",
        tier2="Draw small jump arcs from 0 and count them.", watch="Writing 2, 6, 9 (counting marks, not values). Response: “Each jump is worth 10.”"),
    _gd(point="★★ 60 to 70: each interval is worth 1.", steps="1. Range 70 − 60 = 10. 2. 10 intervals, so 1 each. 3. Count up from 60.",
        tell="“The line starts at 60, not 0.”", ell="Frame: “The arrow points to ___.”", tier2="Write 61 to 69 lightly under the marks first.",
        watch="Writing 3, 6, 9 or 30, 60, 90. Response: “Start at 60. Count on.”"),
    _gd(point="★★ Place numbers on a line counting in 5s (only 0, 25, 50 shown).", steps="1. 50 ÷ 10 = 5. 2. Count in 5s to each number. 3. Draw the arrow on that mark.",
        tell="“Use 25 to help: 35 is two jumps after 25.”", ell="Students say “35 is 2 jumps after 25.”", tier2="Write the 5s under the marks first.",
        watch="Putting 10 on the 10th mark (counting in 1s). Response: “Each interval is worth 5.”"),
    _gd(point="★★ 5 intervals on 0 to 100: 100 ÷ 5 = 20 each.", steps="1. Count the spaces: 5. 2. 100 ÷ 5 = 20. 3. Count in 20s.",
        tell="“It is not 10s this time. Count the spaces.”", ell="Frame: “Each interval is worth ___.”", tier2="Fold a paper strip into 5 equal parts.",
        watch="Writing 10, 20, 30, 40 (assumes 10s). Response: “5 spaces for 100. 100 ÷ 5?”"),
    _gd(point="★★★ Estimate arrows between marks: each sits halfway.", steps="1. Find the two marks. 2. Is it halfway? 3. Write about ___.",
        tell="“Look out: the arrows are between marks. Find halfway.”", ell="Frame: “It is halfway between ___ and ___.”",
        tier2="Label the tens lightly first.", watch="Writing 20, 40, 80 (snapping to a mark). Response: “Is it on the mark?”", reveals="Estimating within an interval. Skip if overloaded."),
    _gd(point="★★★ Estimate positions: closer to which ten?", steps="1. Find the two tens. 2. Before or after halfway? 3. Draw the arrow.",
        tell="“48 is very close to 50. 79 is very close to 80.”", ell="Frame: “___ is closer to ___.”", tier2="Forced choice: “Is 79 nearer 70 or 80?”",
        watch="Putting 27 at 25 (everything at halfway). Response: “More or less than halfway? Which end is nearer?”", reveals="Closer-to reasoning."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Interval value = range ÷ intervals: 50 ÷ 5 = 10.", ell="Read the prompt aloud; point to the 5 spaces.", tier2="Allow a 5-part paper strip.",
        watch="Writing 5 (the number of intervals). Response: “5 is how many spaces. What is each worth?”", reveals="Interval value. Students who write 5 need the instructional assistant pre-teach tomorrow."),
    _gd(point="Estimate 75 within an interval: halfway between 70 and 80.", ell="Frame: “75 is between 70 and 80.”", tier2="Forced choice: “Is it on 70, on 80, or between?”",
        watch="Arrow on 70 or 80. Response: “Is 75 on a mark? No, so it goes between.”", reveals="Estimating within an interval and why it is an estimate."),
]): p["guide"] = g

# ---------- Year build upgrade (yb12, 24 Nov rules): spaced 4-box warm-up, student line, Introduce / How to do it /
# Tools on every note. The notes above stay; upgrade() adds the new parts in the _gd format.
import svg
from lessons import coins_svg
from defs._yb12 import upgrade_all, polygon


def _nl(lo, hi, step, marks=(), labels=None):
    d = {"k": "numberline", "from": lo, "to": hi, "step": step, "labels": labels or "all"}
    if marks: d["marks"] = list(marks)
    return [d]


L["warm_domains"] = ["Add and subtract", "Shapes", "Money", "Time"]
L["warm4"] = [
    dict(q='<p class="big">48 + 30 =</p>', a="78", slide="48 + 30 = ___", strand="Add and subtract", when="fluency", calc=True),
    dict(q=f'Circle the shape with 4 sides.{choices(["triangle", "square", "pentagon"])}', a="square",
         slide="Which shape has 4 sides: triangle, square or pentagon?", strand="Geometry", when="last term", calc=False),
    dict(q=f'Count the money.<div class="vis">{coins_svg([25, 10, 5, 5], grade="Grade 2")}</div><p class="frame">{BOX} dirhams</p>', a="45 dirhams",
         slide="Count the money: 25 dh, 10 dh, 5 dh, 5 dh. ___ dirhams", strand="Money", when="last month", calc=False),
    dict(q=f'Write the time.<div class="vis">{svg.clock(3, 45, r=56)}</div><p class="frame">{BOX} : {BOX}</p>', a="3:45 (quarter to 4)",
         slide="Write the time.", strand="Time", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will find what each interval is worth. We will read and place numbers on a number line to 100."
L["guide"]["Warm-up"] = "<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, shapes, money, time.</p>"
L["guide"]["Sheet"] = L["guide"]["Sheet"].replace("warm-up (one side)", "warm-up (4 boxes)")
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have shape cards, play dirham coins and a clock ready.")
L["learn_guide"] = L["learn_guide"].replace("<h4>Teaching point</h4>", "<h4>Introduce</h4><p>In this part we learn to find what each interval is worth.</p><h4>Teaching point</h4>", 1)
SI = ["Read the start and the end.", "Count the intervals (spaces, not marks).", "Divide to find what each interval is worth.", "Count up and write the numbers."]
SA = ["Find what each interval is worth.", "Count the jumps from the start to the arrow.", "Write the number."]
SE = ["Find the 2 marks it is between.", "Is it before or after halfway?", "Write about ___."]
upgrade_all(L, "prereq", [
    ("In this problem we count in 10s.", ["Read 50, 60.", "Add 1 ten.", "Write 70."], [{"k": "hundred", "multiples": 10}]),
    ("In this problem we divide 100 into 10 equal parts.", ["10 groups of 10 make 100.", "So 100 ÷ 10 = 10.", "Write 10."], [{"k": "bundles", "tens": 10, "ones": 0}]),
    ("In this problem we count the intervals.", ["Point to each space.", "Count the spaces: 4.", "Write 4."], _nl(0, 20, 5)),
])
upgrade_all(L, "ido", [
    ("In this problem we find what each interval is worth on a 0 to 20 line.", None, _nl(0, 20, 2, labels=[0, 20])),
    ("In this problem the line starts at 20, not 0.", SI, _nl(20, 40, 5, labels=[20, 40])),
    ("In this problem we read an arrow between 2 marks.", ["Find the 2 marks: 60 and 70.", "The arrow is halfway.", "Half of 10 is 5: 60 + 5 = 65."], _nl(0, 100, 10, [65])),
])
upgrade_all(L, "wedo", [
    ("In this problem we find the missing numbers on a 0 to 60 line.", SI, _nl(0, 60, 10, labels=[0, 60])),
    ("In this problem we check Rami. Rami says the line counts in 5s.", ["Count the intervals: 10.", "50 ÷ 10 = 5.", "Count up in 5s and fill the boxes."], _nl(0, 50, 5, labels=[0, 50])),
    ("In this problem we draw arrows to 30 and 80.", ["Each interval is worth 10.", "Count the jumps: 10, 20, 30.", "Draw the arrows on the marks."], _nl(0, 100, 10, [30, 80], labels=[0, 100])),
    ("In this problem we estimate where the arrow points.", SE, _nl(0, 50, 10, [28])),
])
upgrade_all(L, "youdo", [
    ("In this problem we fill the missing tens.", None, _nl(0, 100, 10)),
    ("In this problem the line counts in 1s from 20 to 30.", None, _nl(20, 30, 1)),
    ("In this problem we read 3 arrows on a line in 10s.", None, _nl(0, 100, 10, [20, 60, 90], labels=[0, 100])),
    ("In this problem we read arrows on a 60 to 70 line.", None, _nl(60, 70, 1, [63, 66, 69], labels=[60, 70])),
    ("In this problem we draw arrows to 10, 35 and 45.", None, _nl(0, 50, 5, [10, 35, 45], labels=[0, 25, 50])),
    ("In this problem 5 intervals make 100.", None, _nl(0, 100, 20, labels=[0, 100])),
    ("In this problem we estimate 3 arrows between marks.", None, _nl(0, 100, 10, [15, 45, 85], labels=[0, 50, 100])),
    ("In this problem we estimate where 27, 48 and 79 belong.", None, _nl(0, 100, 10, [27, 48, 79], labels=[0, 20, 40, 60, 80, 100])),
])
upgrade_all(L, "exit", [
    ("In this problem we find what each interval is worth.", ["Count the intervals: 5.", "50 ÷ 5 = 10.", "Write 10. The line counts in 10s."], _nl(0, 50, 10, labels=[0, 50])),
    ("In this problem we estimate where 75 belongs.", SE, _nl(0, 100, 10, [75], labels=[0, 20, 40, 60, 80, 100])),
])

# ---------- qw3 (27 Nov): visual / concrete support card on every problem, warm-up guides, tools preloaded ----------
from lessons import _gd as _g0  # noqa: E402


def _S(c, v, s, *t, i=None):
    d = dict(concrete=c, visual=v, say=s, tools=list(t))
    if i: d["ideas"] = i
    return d


def _sup(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = getattr(p.get("guide"), "kw", None)
            if kw is not None:
                kw = dict(kw); kw.setdefault("tools", s["tools"])
                p["guide"] = _g0(**{**kw, "support": s})
            else:
                p["guide"] = p.get("guide", "") + _g0(support=s)


def _iv(lo, hi, n, marks=()):
    """support card: find what each of n intervals from lo to hi is worth"""
    w = (hi - lo) // n
    return _S([f"Lay a paper strip from {lo} to {hi}. Fold it into {n} equal parts.", f"Share {hi - lo} cubes (or {(hi - lo) // 10} rods) onto the {n} parts: {w} each." if hi - lo >= 10 else f"Put {w} cube on each part.",
               f"Count up in {w}s from {lo}."],
              [f"Draw the line. Draw a jump over each interval.", f"Write +{w} on each jump. Write the number at each mark."],
              f"“{n} equal intervals share {hi - lo}. Each interval is worth {w}.”",
              {"k": "numberline", "from": lo, "to": hi, "step": w, "labels": [lo, hi], "jumps": [[lo + i * w, lo + (i + 1) * w, f"+{w}"] for i in range(n)], **({"marks": list(marks)} if marks else {})})


def _est(lo, hi, step, nums):
    return _S(["Lay a meter stick or 10 rods along the line: each rod is 10.", "Find the 2 marks the number is between.", "Put a cube at halfway. Before or after it?"],
              ["Zoom in: draw the 2 marks with 10 small steps between them.", "Mark halfway. Place the number."],
              "“It is not on a mark, so we estimate: between which marks, and closer to which one?”",
              {"k": "numberline", "from": lo, "to": hi, "step": step, "labels": "all", "marks": list(nums)})


_sup(L, {
    "prereq": [_S(["Lay 5 rods, then 6 rods. Add 1 more rod.", "Count the rods in 10s."], ["Draw jumps of 10 from 50."], "“Each jump is 1 ten.”", {"k": "numberline", "from": 40, "to": 80, "step": 10, "labels": "all", "jumps": [[50, 60, "+10"], [60, 70, "+10"]]}),
               _S(["Make 100 with 10 rods.", "Share the rods into 10 groups: 1 rod each."], ["Draw a bar of 100 in 10 equal parts.", "Write 10 in each part."], "“100 shared into 10 equal parts is 10 each.”",
                  {"k": "barmodel", "mode": "share", "total": 100, "groups": 10, "each": "?", "answer": 10}),
               _S(["Put a cube in each space between the marks.", "Count the cubes: 4."], ["Color each space a different color. Count the colors."], "“We count the spaces, not the lines.”",
                  {"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": [0, 20]})],
    "ido": [_iv(0, 20, 10), _iv(20, 40, 4), _est(60, 70, 1, [65])],
    "wedo": [_iv(0, 60, 6), _iv(0, 50, 10), _iv(0, 100, 10, [30, 80]), _est(20, 30, 1, [28])],
    "youdo": [_iv(0, 100, 10, [30, 40, 70, 90]), _iv(20, 30, 10, [21, 23, 25, 28]), _iv(0, 100, 10, [20, 60, 90]), _iv(60, 70, 10, [63, 66, 69]),
              _iv(0, 50, 10, [10, 35, 45]), _iv(0, 100, 5, [20, 40, 60, 80]), _est(0, 100, 5, [15, 45, 85]), _est(0, 100, 5, [27, 48, 79])],
    "exit": [_iv(0, 50, 5), _est(70, 80, 1, [75])],
})

L["warm4_guides"] = [
    _g0(intro="We add 3 tens to 48.", steps=["48 is 4 tens and 8 ones.", "Add 3 tens: 7 tens.", "7 tens and 8 ones is 78."],
        point="Adding tens changes only the tens digit; the ones stay 8.", ell="Frame: “48 and 3 tens is ___.”", tier2="Use a 100 square: go down 3 rows from 48.",
        watch="Writing 51 (added 3 ones). Response: “30 is 3 tens.”", tools=[{"k": "hundred", "shade": [48, 58, 68, 78]}],
        support=_S(["Build 48: 4 rods, 8 cubes.", "Add 3 rods. Count: 78."], ["Draw jumps of +10 from 48: 58, 68, 78."], "“3 more tens. The ones stay the same.”", {"k": "bundles", "tens": 7, "ones": 8})),
    _g0(intro="We find the shape with 4 sides.", steps=["Count the sides of each shape.", "Triangle 3, square 4, pentagon 5.", "Circle square."],
        point="Shapes are named by their sides: a square has 4 straight sides.", ell="Frame: “A ___ has ___ sides.”", tier2="Run a finger along each side and count.",
        watch="Circling pentagon. Response: “Count the sides one at a time.”", tools=[{"k": "shapes2d", "shapes": ["triangle", "square", "pentagon"], "show": ["sides"]}],
        support=_S(["Hold a triangle, a square and a pentagon block.", "Put a straw on each side. Count the straws."], ["Draw each shape. Number the sides."], "“Count each side once. 4 sides: square.”",
                   {"k": "shapes2d", "shapes": ["triangle", "square", "pentagon"], "show": ["sides"]})),
    _g0(intro="We count the money.", steps=["Start with 25.", "Count on 10: 35.", "Count on 5, 5: 40, 45."],
        point="We count the value of each coin, biggest first.", ell="Frame: “There are ___ dirhams.”", tier2="Touch each coin and say the total so far.",
        watch="Writing 4 (counted coins). Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [25, 10, 5, 5]}],
        support=_S(["Lay out 25 dh, 10 dh, 5 dh, 5 dh.", "Count on from 25: 35, 40, 45."], ["Draw a number line from 25. Jump +10, +5, +5."], "“We add the values: 45 dirhams.”",
                   {"k": "numberline", "from": 25, "to": 50, "step": 5, "labels": "all", "jumps": [[25, 35, "+10"], [35, 40, "+5"], [40, 45, "+5"]]})),
    _g0(intro="We read the clock.", steps=["The short hand is just before 4: the hour is 3.", "The long hand is on 9: 45 minutes.", "Write 3:45."],
        point="The long hand counts minutes in 5s; on the 9 it is 9 fives, 45 minutes, a quarter to 4.", ell="Frame: “It is ___ : ___.”", tier2="Count in 5s around the clock to the 9.",
        watch="Writing 4:45 or 9:3. Response: “The short hand has not reached 4 yet.”", tools=[{"k": "clock", "time": "3:45"}],
        support=_S(["Set a clock to 3:45.", "Move the long hand from 12 to 9, counting in 5s: 45."], ["Draw the clock. Write 5, 10, 15 ... at each number."], "“The short hand shows the hour, the long hand the minutes.”",
                   {"k": "clock", "time": "3:45"})),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The number line first, then the estimate line (only the ends labelled), then the 100 square.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "hundred", "shade": [48, 58, 68, 78]}, {"k": "bundles", "tens": 7, "ones": 8}, {"k": "base10", "a": 48, "b": 30, "op": "+"}],
        [{"k": "shapes2d", "shapes": ["triangle", "square", "pentagon"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]], [[0, 0], [3, 0], [3, 3], [0, 3]], [[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "coins", "coins": [25, 10, 5, 5]}, {"k": "numberline", "from": 25, "to": 50, "step": 5, "labels": "all", "jumps": [[25, 35, "+10"], [35, 40, "+5"], [40, 45, "+5"]]}],
        [{"k": "clock", "time": "3:45"}, {"k": "fractioncircles", "den": 4, "shaded": 3}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 40, "to": 80, "step": 10, "labels": "all", "jumps": [[50, 60, "+10"], [60, 70, "+10"]]}, {"k": "hundred", "multiples": 10}],
        [{"k": "bundles", "tens": 10, "ones": 0}, {"k": "barmodel", "mode": "share", "total": 100, "groups": 10, "each": "?", "answer": 10}],
        [{"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all"}, {"k": "hundred", "multiples": 5, "window": [1, 20]}],
    ],
    "ido": [
        [{"k": "numberline", "from": 0, "to": 20, "step": 2, "labels": [0, 20]}, {"k": "hundred", "multiples": 2, "window": [1, 20]}],
        [{"k": "numberline", "from": 20, "to": 40, "step": 5, "labels": [20, 40]}, {"k": "hundred", "multiples": 5, "window": [1, 40]}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [65]}, {"k": "estimateline", "from": 0, "to": 100, "n": 65, "half": True, "ticks": "none"}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": [0, 60]}, {"k": "hundred", "multiples": 10}],
        [{"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": [0, 50]}, {"k": "hundred", "multiples": 5, "window": [1, 50]}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "marks": [30, 80]}, {"k": "estimateline", "from": 0, "to": 100, "n": 30, "half": True, "ticks": "none"}],
        [{"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all", "marks": [28]}, {"k": "estimateline", "from": 0, "to": 50, "n": 28, "half": True, "ticks": "none"}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all"}, {"k": "estimateline", "from": 0, "to": 100, "n": 30, "half": True, "ticks": "none"}, {"k": "hundred", "multiples": 10}],
        [{"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": "all"}, {"k": "estimateline", "from": 20, "to": 30, "n": 21, "half": True, "ticks": "none"}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "marks": [20, 60, 90]}, {"k": "estimateline", "from": 0, "to": 100, "n": 20, "half": True, "ticks": "none"}],
        [{"k": "numberline", "from": 60, "to": 70, "step": 1, "labels": [60, 70], "marks": [63, 66, 69]}, {"k": "estimateline", "from": 60, "to": 70, "n": 63, "half": True, "ticks": "none"}],
        [{"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": [0, 25, 50], "marks": [10, 35, 45]}, {"k": "estimateline", "from": 0, "to": 50, "n": 10, "half": True, "ticks": "none"}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 20, "labels": [0, 100]}, {"k": "estimateline", "from": 0, "to": 100, "n": 20, "half": True, "ticks": "none"}, {"k": "hundred", "multiples": 20}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [15, 45, 85]}, {"k": "estimateline", "from": 0, "to": 100, "n": 15, "half": True, "ticks": "none"}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 20, 40, 60, 80, 100], "marks": [27, 48, 79]}, {"k": "estimateline", "from": 0, "to": 100, "n": 27, "half": True, "ticks": "none"}],
    ],
    "exit": [
        [{"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": [0, 50]}, {"k": "hundred", "multiples": 10, "window": [1, 50]}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 20, 40, 60, 80, 100], "marks": [75]}, {"k": "estimateline", "from": 0, "to": 100, "n": 75, "half": True, "ticks": "none"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 48, "b": 30, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 8}], {"k": "numberline", "from": 40, "to": 80, "step": 1, "labels": [48, 58, 68, 78], "jumps": [[48, 58, "+10"], [58, 68, "+10"], [68, 78, "+10"]]}),
        ({"k": "shapes2d", "shapes": ["triangle", "square", "pentagon"], "show": ["sides"]}, [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]], [[0, 0], [3, 0], [3, 3], [0, 3]], [[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["triangle", "square", "pentagon"], "show": ["sides"]}]),
        ({"k": "coins", "coins": [25, 10, 5, 5]}, {"k": "numberline", "from": 25, "to": 50, "step": 5, "labels": "all", "jumps": [[25, 35, "+10"], [35, 40, "+5"], [40, 45, "+5"]]}),
        ({"k": "clock", "time": "3:45"}, {"k": "fractioncircles", "den": 4, "shaded": 3}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 40, "to": 80, "step": 10, "labels": "all", "jumps": [[50, 60, "+10"], [60, 70, "+10"]]}, {"k": "hundred", "multiples": 10}),
        ({"k": "bundles", "tens": 10, "ones": 0}, {"k": "barmodel", "mode": "share", "total": 100, "groups": 10, "each": "?", "answer": 10}),
        ({"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": [0, 20]}, {"k": "hundred", "multiples": 5, "window": [1, 20]}),
    ],
    "ido": [
        ({"k": "numberline", "from": 0, "to": 20, "step": 2, "labels": [0, 20], "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"], [16, 18, "+2"], [18, 20, "+2"]]}, {"k": "hundred", "multiples": 2, "window": [1, 20]}),
        ({"k": "numberline", "from": 20, "to": 40, "step": 5, "labels": [20, 40], "jumps": [[20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"]]}, {"k": "hundred", "multiples": 5, "window": [1, 40]}),
        ({"k": "numberline", "from": 60, "to": 70, "step": 1, "labels": "all", "marks": [65]}, [{"k": "estimateline", "from": 0, "to": 100, "n": 65, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [65]}]),
    ],
    "wedo": [
        ({"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": [0, 60], "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"]]}, {"k": "hundred", "multiples": 10}),
        ({"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": [0, 50], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]]}, {"k": "hundred", "multiples": 5, "window": [1, 50]}),
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"], [80, 90, "+10"], [90, 100, "+10"]], "marks": [30, 80]}, [{"k": "estimateline", "from": 0, "to": 100, "n": 30, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "marks": [30, 80]}]),
        ({"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": "all", "marks": [28]}, [{"k": "estimateline", "from": 0, "to": 50, "n": 28, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all", "marks": [28]}]),
    ],
    "youdo": [
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"], [80, 90, "+10"], [90, 100, "+10"]], "marks": [30, 40, 70, 90]}, [{"k": "estimateline", "from": 0, "to": 100, "n": 30, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all"}]),
        ({"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": [20, 30], "jumps": [[20, 21, "+1"], [21, 22, "+1"], [22, 23, "+1"], [23, 24, "+1"], [24, 25, "+1"], [25, 26, "+1"], [26, 27, "+1"], [27, 28, "+1"], [28, 29, "+1"], [29, 30, "+1"]], "marks": [21, 23, 25, 28]}, [{"k": "estimateline", "from": 20, "to": 30, "n": 21, "half": True, "ticks": "none"}, {"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": "all"}]),
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"], [80, 90, "+10"], [90, 100, "+10"]], "marks": [20, 60, 90]}, [{"k": "estimateline", "from": 0, "to": 100, "n": 20, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 100], "marks": [20, 60, 90]}]),
        ({"k": "numberline", "from": 60, "to": 70, "step": 1, "labels": [60, 70], "jumps": [[60, 61, "+1"], [61, 62, "+1"], [62, 63, "+1"], [63, 64, "+1"], [64, 65, "+1"], [65, 66, "+1"], [66, 67, "+1"], [67, 68, "+1"], [68, 69, "+1"], [69, 70, "+1"]], "marks": [63, 66, 69]}, [{"k": "estimateline", "from": 60, "to": 70, "n": 63, "half": True, "ticks": "none"}, {"k": "numberline", "from": 60, "to": 70, "step": 1, "labels": [60, 70], "marks": [63, 66, 69]}]),
        ({"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": [0, 50], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]], "marks": [10, 35, 45]}, [{"k": "estimateline", "from": 0, "to": 50, "n": 10, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 50, "step": 5, "labels": [0, 25, 50], "marks": [10, 35, 45]}]),
        ({"k": "numberline", "from": 0, "to": 100, "step": 20, "labels": [0, 100], "jumps": [[0, 20, "+20"], [20, 40, "+20"], [40, 60, "+20"], [60, 80, "+20"], [80, 100, "+20"]], "marks": [20, 40, 60, 80]}, [{"k": "estimateline", "from": 0, "to": 100, "n": 20, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 100, "step": 20, "labels": [0, 100]}]),
        ({"k": "numberline", "from": 0, "to": 100, "step": 5, "labels": "all", "marks": [15, 45, 85]}, [{"k": "estimateline", "from": 0, "to": 100, "n": 15, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [15, 45, 85]}]),
        ({"k": "numberline", "from": 0, "to": 100, "step": 5, "labels": "all", "marks": [27, 48, 79]}, [{"k": "estimateline", "from": 0, "to": 100, "n": 27, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 20, 40, 60, 80, 100], "marks": [27, 48, 79]}]),
    ],
    "exit": [
        ({"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": [0, 50], "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}, {"k": "hundred", "multiples": 10, "window": [1, 50]}),
        ({"k": "numberline", "from": 70, "to": 80, "step": 1, "labels": "all", "marks": [75]}, [{"k": "estimateline", "from": 0, "to": 100, "n": 75, "half": True, "ticks": "none"}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 20, 40, 60, 80, 100], "marks": [75]}]),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 48 + 30 with your number cards.', choices=[77, 78, 79], answer=78, correct_when='Shows 78 (the number cards): 78', tool={'k': 'hundred', 'shade': [48, 58, 68, 78]}),
        dict(mode='hold_up', card='word', prompt='Show the card: triangle, square or pentagon?', choices=['triangle', 'square', 'pentagon'], answer='square', correct_when='Shows square: square', tool={'k': 'shapes2d', 'shapes': ['triangle', 'square', 'pentagon'], 'show': ['sides']}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['35 dirhams', '45 dirhams', '55 dirhams'], answer='45 dirhams', correct_when='Points to or taps 45 dirhams: 45 dirhams', tool={'k': 'coins', 'coins': [25, 10, 5, 5]}),
        dict(mode='tap', card='word', prompt='Point to the clock that shows the time.', choices=['3:40', '3:45', '3:50'], answer='3:45', correct_when='Points to or taps 3:45: 3:45 (quarter to 4)', tool={'k': 'clock', 'time': '3:45'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'numberline', 'from': 40, 'to': 80, 'step': 10, 'labels': 'all', 'jumps': [[50, 60, '+10'], [60, 70, '+10']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 100 ÷ 10 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'bundles', 'tens': 10, 'ones': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 5, 'labels': 'all'}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me your answer.', frame='Start 0, end ___.', correct_when='Says it (or points while the adult says it): Start 0, end 20 · 10 intervals · 20 ÷ 10 = 2 each: 2, 4, 6, 8, 10, 12, 14, 16, 18', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 2, 'labels': [0, 20]}),
        dict(mode='say', prompt='Tell me your answer.', frame='Each interval is worth 5. The line counts up in ___s.', correct_when='Says it (or points while the adult says it): Start 20, end 40 · 4 intervals · 20 ÷ 4 = 5 each: 25, 30, 35', tool={'k': 'numberline', 'from': 20, 'to': 40, 'step': 5, 'labels': [20, 40]}),
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[64, 65, 66], answer=65, correct_when='Points to or taps 65: 65 (halfway between 60 and 70, half of 10 is 5)', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'marks': [65]}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me your answer.', frame='Start 0, end ___.', correct_when='Says it (or points while the adult says it): Start 0, end 60 · 6 intervals · 60 ÷ 6 = 10 each: 10, 20, 30, 40, 50', tool={'k': 'numberline', 'from': 0, 'to': 60, 'step': 10, 'labels': [0, 60]}),
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 50 ÷ 10 = 5. It counts up in 5s: 5, 10, 15 … 45', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 5, 'labels': [0, 50]}),
        dict(mode='build', prompt='Use the number line to show where 30 and 80 belong.', correct_when='Builds it: Each interval is worth 10. 30 is on the 3rd mark after 0. 80 is on the 8th mark (2 marks ...', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 100], 'marks': [30, 80]}),
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[27, 28, 29], answer=28, correct_when='Points to or taps 28: 28 (between 20 and 30, closer to 30)', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'labels': 'all', 'marks': [28]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ and ... and ... and ....', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': '30 and ___ and ... and ....', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': '30 and 40 and ___ and ....', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}, {'prompt': '30 and 40 and 70 and ___.', 'choices': [89, 90, 91], 'answer': 90, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 30 · 40 · 70 · 90', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[20, 21, 22], answer=21, correct_when='Points to or taps 21: 21 · 23 · 25 · 28 (each interval is worth 1)', tool={'k': 'numberline', 'from': 20, 'to': 30, 'step': 1, 'labels': 'all'}),
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[10, 20, 30], answer=20, correct_when='Points to or taps 20: 20 · 60 · 90 (each interval is worth 10)', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 100], 'marks': [20, 60, 90]}),
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[62, 63, 64], answer=63, correct_when='Points to or taps 63: 63 · 66 · 69 (each interval is worth 1)', tool={'k': 'numberline', 'from': 60, 'to': 70, 'step': 1, 'labels': [60, 70], 'marks': [63, 66, 69]}),
        dict(mode='build', prompt='Use the number line to show where 10, 35 and 45 belong.', correct_when='Builds it: Each interval is worth 5. 10 is the 2nd mark · 35 is the 7th mark · 45 is the 9th mark ...', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 5, 'labels': [0, 25, 50], 'marks': [10, 35, 45]}),
        dict(mode='tap', card='number', prompt='Point to the missing number.', choices=[60, 80, 100], answer=80, correct_when='Points to or taps 80: Each interval is worth 20: 20 · 40 · 60 · 80', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 20, 'labels': [0, 100]}),
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[14, 15, 16], answer=15, correct_when='Points to or taps 15: 15 · about 45 · about 85 (each is halfway between two marks)', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 50, 100], 'marks': [15, 45, 85]}),
        dict(mode='build', prompt='Use the number line to show arrows.', correct_when='Builds it: 27: a little before halfway between 20 and 30 (closer to 30) · 48: just before 50 · 79 ...', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 20, 40, 60, 80, 100], 'marks': [27, 48, 79]}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10. The line counts up in 10s: 10, 20, 30, 40', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'labels': [0, 50]}),
        dict(mode='build', prompt='Use the number line to show where 75 belongs.', correct_when='Builds it: Halfway between 70 and 80. It is an estimate because 75 is not on a mark.', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 20, 40, 60, 80, 100], 'marks': [75]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402
# decision 7: a partly worked We Do 1 (the I Do 1 type): the start, end and interval value are worked; students fill the boxes
add_problem(L, "wedo", dict(wide=True, prompt="What are the missing numbers?", svg=nl(0, 40, 4, labels=[0, 40], boxes=[10, 20, 30]),
                            work=frame("Start 0. End 40. There are 4 intervals.") + frame("40 ÷ 4 = 10. Each interval is worth 10."), a="10 · 20 · 30",
                            notes="Partly worked: the interval value is found. Students count up in 10s and fill the boxes."),
            dict(intro="In this problem we finish the last step.", point="The steps are done: 4 intervals share 40, so each is worth 10. Students count up in 10s: 10, 20, 30.",
                 steps=["Read the 2 lines together.", "Each interval is worth 10.", "Count up in 10s and write 10, 20, 30 in the boxes."],
                 say="“Each interval is worth 10. Count up with me: 0, 10 ... Write the numbers.”", student="“The line counts up in 10s.”",
                 ell="Frame: “Each interval is worth ___.”", tier2="Touch each jump and count in 10s.", watch="Writing 1, 2, 3. Response: “Each interval is worth 10, not 1.”",
                 stuck="Reteach the prerequisite: count in 10s on a counting stick. Then put the numbers on the line.",
                 tools=[{"k": "numberline", "from": 0, "to": 40, "step": 10, "labels": [0, 40], "marks": [10, 20, 30]}]),
            _iv(0, 40, 4, [10, 20, 30]),
            best=[{"k": "numberline", "from": 0, "to": 40, "step": 10, "labels": [0, 40], "marks": [10, 20, 30]}],
            tools=({"k": "numberline", "from": 0, "to": 40, "step": 10, "labels": "all"}, {"k": "numberline", "from": 0, "to": 40, "step": 10, "labels": [0, 40], "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"]]}),
            nopencil=dict(mode='hold_up', card='number', prompt='Show the first missing number with your number cards.', choices=[1, 10, 20], answer=10, correct_when='Shows 10: 10 · 20 · 30', tool={'k': 'numberline', 'from': 0, 'to': 40, 'step': 10, 'labels': [0, 40]}),
            at=0)
# decision 7: 3 ★ "Complete the number line." in a row; the arrows problem follows as ★★
move(L, "youdo", 5, 2)
set_stars(L["youdo"][2], 1); set_stars(L["youdo"][3], 2)
_I = "Reteach the prerequisite: count the intervals (the spaces, not the marks), then share the whole: 100 ÷ 10 = 10."
_C = "Reteach the prerequisite: count in 10s, 5s and 2s on a counting stick."
_E = "Reteach the prerequisite: find halfway between 2 marks. Fold a paper strip in half."
fill_teacher(L, {
    "prereq": [(None, None), (None, _C), (None, _I)],
    "ido": [(None, _I), (None, _I), (None, _E)],
    "wedo": [(None, None), (None, _I), (None, _I), (None, _I), (None, _E)],
    "youdo": [(None, _C), (None, _I), (None, _I), (None, _I), (None, _I), (None, _I), (None, _E), (None, _E)],
    "exit": [("“Read it yourself. How many intervals?”", _I), ("“Read it yourself. Between which marks?”", _E)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Complete the number line." problems
for _p in L["wedo"][1:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits
