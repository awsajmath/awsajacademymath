"""G3 · Thousands.
Sources: WRM Y4 Autumn Block 1 Step 4 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_g3_place_value.py): thousand cubes,
jars of 1,000, ten frames of 100-counters and number tracks, uncluttered for SPED/ELL."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._w09_g3g4 import fbars, R, C1
from defs._g3_place_value import thousands, chain, jars, frames100, ntrack, counters_row, options, write

NUMWORD = f'<p class="frame">{BOX} sweets</p><p class="frame">{BOX} thousand</p>'

L = dict(
    id="G3_Thousands", warm_h=30, check_h=48,
    tools=["pv100", "flat", "tenframe", "pvchart", "numberline"],
    grade="Grade 3",
    title="Thousands",
    ican="I can count in 1,000s and say how many hundreds make a thousand.",
    ccss="4.NBT.A.1, 4.NBT.A.2",
    wrm="WRM Year 4 · Autumn Block 1 · Step 4",
    warm_domains=["Fractions", "Time", "Times", "Shapes"],
    warm=[
        dict(low=dict(q=f'<p class="big">1/4 + 2/4 = {SBOX}</p>', a="3/4", slide="1/4 + 2/4 = ___"),
             high=dict(q=f'<p class="big">2 − 1/3 = {SBOX}</p>', a="1 2/3", slide="2 − 1/3 = ___")),
        dict(low=dict(q=f'Half past 11.<p class="big">11:{SBOX}</p>', a="30", slide="Half past 11 = 11:___"),
             high=dict(q=f'The minute hand points to 4. It is<p class="big">6:{SBOX}</p>', a="20", slide="The minute hand points to 4. It is 6:___")),
        dict(low=dict(q=f'<p class="big">5 × 6 = {SBOX}</p>', a="30", slide="5 × 6 = ___"),
             high=dict(q=f'<p class="big">9 × 7 = {SBOX}</p>', a="63", slide="9 × 7 = ___")),
        dict(low=dict(q=f'How many edges does a cube have?<p class="big">{SBOX}</p>', a="12", slide="How many edges does a cube have?"),
             high=dict(q=f'How many sides in all: 1 triangle and 2 hexagons?<p class="big">{SBOX}</p>', a="15", slide="How many sides in all: 1 triangle and 2 hexagons?")),
    ],
    prereq=[
        dict(q=f'How many tens make 100?<div class="vis">{counters_row("t", 10, r=16, gap=4, cols=5)}</div><p class="frame">{BOX} tens</p>', a="10", slide="How many tens make 100?"),
        dict(q=f'Count in 100s.<p class="frame">700, 800, {BOX}</p>', a="900", slide="Count in 100s: 700, 800, ___"),
        dict(q=f'How many hundreds?<div class="vis">{svg.base10_hto(4, 0, 0, s=6)}</div><p class="frame">{BOX}</p>', a="4 (400)", slide="How many hundreds in 400?"),
    ],
    intro=dict(
        vocab=[("thousand", "10 hundreds · 1,000"), ("multiple", "1,000, 2,000, 3,000 … are multiples of 1,000"), ("comma", "1,000: the comma sits after the thousands")],
        svg=chain(),
        rule="10 hundreds make 1 thousand. Count in thousands: 1,000, 2,000, 3,000 …",
        stem="1 thousand = 10 hundreds, so ___ thousands = ___ hundreds.",
    ),
    ido=[
        dict(prompt="Each jar holds 1,000 sweets. How many sweets are there?", svg=jars(7, per_row=4), work=NUMWORD,
             a="7,000 sweets · seven thousand",
             notes="DO: Touch each jar. SAY: '1,000, 2,000, 3,000 … 7,000.' Write 7,000. SAY: 'The comma comes after the thousands.' Then the word: seven thousand. ASK: 'Are we counting in 1s or in 1,000s?'"),
        dict(prompt="Each cube is 1,000. What number is shown?", svg=thousands(5, per_row=3),
             work=f'<p class="frame">{BOX} = {BOX} thousand</p><p class="frame">The next multiple of 1,000 is {BOX}</p>',
             a="5,000 = five thousand · next is 6,000",
             notes="SAY: 'One cube is 1,000. It is 10 hundreds.' Count the cubes in thousands. Write 5,000 and five thousand. ASK: 'What is one more thousand?' (6,000)."),
        dict(prompt="Count the 100-counters. Complete.", svg=frames100(1, cell=38),
             work=f'<p class="frame">There are {BOX} hundreds.</p><p class="frame">10 hundreds = {BOX} thousand</p>',
             a="10 hundreds · 10 hundreds = 1 thousand",
             notes="DO: Point and count: 100, 200, 300 … 1,000. SAY: 'There are 10 hundreds. 10 hundreds is one thousand.' Place a thousand cube next to the frame: 'Same value.'"),
    ],
    wedo=[
        dict(prompt="Count in 1,000s. Complete the number track.", svg=ntrack(["1,000", "2,000", "", "4,000", ""], w=84),
             work="", a="3,000 · 5,000",
             notes="Choral count in 1,000s with fingers. ASK: 'What comes after 2,000?' Partners fill the track and read it aloud."),
        dict(prompt="Count back in 1,000s. Complete the number track.", svg=ntrack(["7,000", "6,000", "", "", "3,000"], w=84),
             work="", a="5,000 · 4,000",
             notes="Tiny counted back 6,000, 5,900. ASK: 'Is each jump 1,000 or 100?' SAY: 'Each jump is 1,000: 6,000, 5,000, 4,000.'"),
        dict(prompt="Count the hundreds. Complete.", svg=frames100(4, cell=24),
             work=f'<p class="frame">{BOX} hundreds = {BOX} thousands</p>', a="40 hundreds = 4 thousands",
             notes="ASK: 'How many hundreds in one frame?' (10). Count frames in tens of hundreds: 10, 20, 30, 40. SAY: '40 hundreds = 4 thousands.' Partners say the stem."),
        dict(prompt="Which pictures show 4,000? Circle them.", svg=options(counters_row("h", 4, r=22, cols=2), thousands(4, per_row=2, s=34), counters_row("th", 4, r=24, cols=2), gap=30),
             work="", a="B and C (A is only 400)",
             notes="ASK: 'What is each one worth?' A: 4 hundreds = 400. B: 4 thousand cubes = 4,000. C: 4 thousand counters = 4,000. Same value, different pictures."),
    ],
    youdo=[
        dict(stars=1, prompt="Each cube is 1,000. What number is shown?", svg=thousands(3), work=f'<p class="frame">{BOX}</p>', a="3,000"),
        dict(stars=1, prompt="Each jar holds 1,000 beads. How many beads?", svg=jars(6, per_row=3),
             work=f'<p class="frame">{BOX} beads</p><p class="frame">{BOX} thousand</p>', a="6,000 · six thousand"),
        dict(stars=1, prompt="Count in 1,000s. Complete the number track.", svg=ntrack(["2,000", "3,000", "", "", "6,000"], w=84), work="", a="4,000 · 5,000"),
        dict(stars=2, prompt="Count back in 1,000s. Complete the number track.", svg=ntrack(["10,000", "", "8,000", "", "6,000"], w=84), work="", a="9,000 · 7,000"),
        dict(stars=2, prompt="How many thousands?", svg=frames100(3, cell=24),
             work=f'<p class="frame">30 hundreds = {BOX} thousands</p><p class="frame">The number is {BOX}</p>', a="3 thousands · 3,000"),
        dict(stars=2, prompt="Complete.", work=f'<p class="frame">There are {BOX} hundreds in 6,000.</p><p class="frame">8,000 = {BOX} hundreds</p><p class="frame">{BOX} = 50 hundreds</p>',
             a="60 · 80 · 5,000"),
        dict(stars=3, prompt="Rosie counts in thousands from 0. Is Rosie correct?", svg=svg.speech("Rosie", "I always say|an even number.", 210),
             work=yes_no() + f'<p class="frame">I know because {lines(1)}</p>', a="Yes. Every multiple of 1,000 ends in 0, so it is even."),
        dict(stars=3, prompt="Each sticker is worth 1,000 points.", work=f'<p class="frame">Dexter has 9 stickers. Dexter has {BOX} points.</p><p class="frame">Amir has 4 fewer stickers. Amir has {BOX} points.</p>',
             a="9,000 points · 5,000 points"),
    ],
    exit=[
        dict(wide=True, prompt="Count back in 1,000s.", svg=ntrack(["8,000", "", "", ""], w=96), work="", a="7,000 · 6,000 · 5,000"),
        dict(wide=True, prompt="Complete.", work=f'<p class="frame">There are {BOX} hundreds in 7,000.</p>', a="70"),
    ],
)

# ---------- Guide D (Y4 Aut B1 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 1 · Step 4 · Thousands"
L["guide_url"] = "https://drive.google.com/file/d/1evcIhC2cpbgwiMUSZYprRCoXXCI2FkGV/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>1,000 is ten hundreds. We count in 1,000s and say: “1 thousand is equal to 10 hundreds, so ___ thousands is equal to ___ hundreds.”</p>
<div class="dnm"><b>Do not miss:</b> 1,000 = 10 hundreds. Count in 1,000s, not 100s (from 8,000 the next is 7,000, not 7,900). Thousands need three zeros and a comma: 3,000.</div>
<h4>Key model</h4><p>The base-10 thousand cube, and a ten frame of 100-counters beside it.</p>
<h4>Avoid</h4><p>Partitioning 4-digit or 5-digit numbers. They are later steps.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply, place value, fractions, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>10 tens = 1 hundred.</li><li>Count in 100s: 700, 800, 900.</li><li>Hundreds in 400: 4.</li></ul>
<div class="dnm"><b>Gate:</b> if 10 tens = 1 hundred is not secure, stay here: hundreds cannot be bundled into thousands first. Run the TA pre-teach: “Make 400 using hundreds. How many hundreds are in 400?”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>thousand</b> = 10 hundreds</li><li><b>multiple</b> = 1,000, 2,000, 3,000 … are multiples of 1,000</li><li><b>comma</b> = it sits after the thousands: 1,000</li></ul>
<h4>Teacher words</h4><ul><li>“How many thousands? Count them in 1,000s.”</li><li>“How many hundreds make one thousand?”</li><li>“So how many hundreds are in 4,000?”</li><li>“Are you counting in 1,000s or 100s? Check.”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count in 1,000s with jars, forwards then back.</li><li>Write each as a numeral and a word (mind the comma).</li><li>Build 1,000 as one cube: 1, 10, 100, 1,000.</li><li>Fill a ten frame: 10 hundreds = 1 thousand.</li></ol>
<h4>Watch for</h4><ul><li><b>Writing 3,00 or 30:</b> “Thousands need three zeros: 3,000.”</li><li><b>1,000 ≠ 10 × 100:</b> fill the ten frame. “Count the hundreds: ten of them.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points and counts in 1,000s; partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Counting back in 100s (6,000, 5,900):</b> “Each jump is 1,000. 6,000, 5,000, 4,000.”</li><li><b>“4,000 has 4 hundreds”:</b> “Each thousand is 10 hundreds, so 40 hundreds.”</li></ul>
<h4>If stuck</h4><p>Use 2 frames first (20 hundreds = 2 thousands), then 4.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a thousand cube and a ten frame of 100-counters on show.</p>
<h4>Skip if overloaded</h4><p>Protect: count in 1,000s, 10 hundreds = 1 thousand, hundreds in a multiple. Leave the ★★★ “even thousands” reasoning until the ten frame model is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Count back from 8,000: 7,000, 6,000, 5,000. Shows: counting back in 1,000s (not 100s).</li><li>There are 70 hundreds in 7,000. Shows: unitizing hundreds into thousands.</li></ul>
<h4>Show call</h4><p>Show two ten frames of 100-counters beside two thousand cubes. “Why are these equal? How many hundreds in 2,000?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“1 thousand = 10 hundreds, so ___ thousands = ___ hundreds.”</p><h4>Support</h4><p>Keep 100 place value counters, ten frames and a thousand cube on the tables.</p>""",
}
L["warm_guide"] = _gd(intro='In this warm-up we practice 4 skills from before.', steps=['Read each box aloud.', 'Students do box 1 and box 2.', 'Then box 3 and box 4.', 'Check the answers together.'], point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.", tier2="Read the boxes aloud. Have a multiplication chart, base 10 blocks, fraction strips and a clock.")
L["learn_guide"] = _gd(intro='In this lesson we will count in thousands. We will see that 10 hundreds make 1 thousand.', point="1,000 is 10 hundreds. A thousand cube is 10 times bigger than a hundred flat.", ell="Pre-teach 3 words only: thousand, multiple, comma. Say each word, students repeat, point to the cube.",
                       student="“1 thousand = 10 hundreds, so ___ thousands = ___ hundreds.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: fill a ten frame with ten 100-counters and put a thousand cube beside it. Keep both visible all lesson.")
for p, g in zip(L["prereq"], [
    _gd(intro='In this problem we count how many tens make 100.', steps=['Touch each 10 counter.', 'Count in 10s: 10, 20 … 100.', 'Count the counters: 10 tens.'], tools=[{'k': 'pv10'}, {'k': 'tenframe', 'count': 10}], point="10 tens make 1 hundred.", say="“How many tens? Count them: 10, 20 … 100.”",
        ell="Choral count in 10s with a finger for each ten. Frame: “___ tens make 100.”",
        tier2="Fill a ten frame with real 10-counters.",
        watch="Writing 100 (the total, not the number of tens). Response: “How many counters? Each one is a ten.”",
        stuck="Gate: if this is not secure, stay here. Run the TA pre-teach before the main lesson."),
    _gd(intro='In this problem we count on in 100s.', steps=['Read 700, 800.', 'Each jump is 100.', '800 + 100 = 900.'], tools=[{'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'labels': 'all'}], point="Count in 100s.", say="“700, 800… keep going.”",
        ell="Choral count in 100s with a clap. Frame: “After 800 comes ___.”",
        tier2="Count along a 100s number track.",
        watch="Saying 810 (counting in 10s). Response: “We add a whole hundred each time.”"),
    _gd(intro='In this problem we count the hundreds in 400.', steps=['Touch each hundred flat.', 'Count: 1, 2, 3, 4 hundreds.', 'Write 4.'], tools=[{'k': 'flat'}, {'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 400}], point="Hundreds in a number: 400 is 4 hundreds.", say="“How many hundreds are in 400?”",
        ell="Forced choice: “4 or 40?”",
        tier2="Touch each flat in the picture and count: 1 hundred, 2 hundreds…",
        watch="Writing 400 (the value, not the count of hundreds). Response: “Count the flats. How many?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro='In this problem we count jars of 1,000 sweets.', steps=['Each jar is 1,000.', 'Count in 1,000s: 1,000 … 7,000.', 'Write 7,000.', 'Write the word: seven thousand.'], tools=[{'k': 'numberline', 'from': 0, 'to': 10000, 'step': 1000, 'labels': 'all'}, {'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 7000}], point="Count groups of 1,000; write the numeral and the word.", say="“1,000, 2,000 … 7,000. Seven thousand.”", student="“There are 7,000 sweets.”",
        ell="Chorus “seven thousand = 7,000” while pointing to the comma.",
        tier2="Touch each jar as you count; hold up one finger per thousand.",
        watch="Writing 7000 with no comma, or 700. Response: “Three zeros after the 7, and a comma after the thousands.”"),
    _gd(intro='In this problem we count thousand cubes. Then we find the next multiple of 1,000.', steps=['Each cube is 1,000.', 'Count: 1,000 … 5,000.', 'Write 5,000 and five thousand.', 'One more thousand: 6,000.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 5000}, {'k': 'numberline', 'from': 0, 'to': 10000, 'step': 1000, 'labels': 'all'}], point="A thousand cube is 1,000. Find the next multiple of 1,000.", say="“5,000. One more thousand is…?”", student="“The next multiple of 1,000 is 6,000.”",
        ell="Pre-teach “next multiple” = one more jump of 1,000. Students say “5,000, 6,000”.",
        tier2="Add one more real (or paper) thousand cube to the row and count again.",
        watch="Saying 5,001 or 5,100 for the next multiple. Response: “One more thousand, not one more one.”"),
    _gd(intro='In this problem we count 10 hundreds.', steps=['Count the 100 counters: 100, 200 … 1,000.', 'There are 10 hundreds.', '10 hundreds = 1 thousand.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 1000}, {'k': 'tenframe', 'count': 10}], point="10 hundreds = 1 thousand.", say="“Count the hundreds: 100, 200 … 1,000. Ten hundreds is one thousand.”", student="“10 hundreds are equal to one thousand.”",
        ell="Teach “equal to” with a balance gesture. Students echo the stem.",
        tier2="Students point to each 100-counter as they count.",
        watch="Thinking 1,000 is 100 hundreds. Response: “Count the counters: there are 10.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro='In this problem we count on in 1,000s on a number track.', steps=['Read 1,000, 2,000.', 'Each jump is 1,000.', 'Write 3,000 and 5,000.'], tools=[{'k': 'numbertrack', 'from': 1000, 'to': 5000, 'hide': [3000, 5000]}], point="Count forwards in 1,000s.", say="“What comes after 2,000?”",
        ell="Partners read the track aloud together.",
        tier2="Count on fingers in thousands, one finger per box.",
        watch="Writing 2,100 (counting in 100s). Response: “Look at the jump from 1,000 to 2,000. Keep that jump.”"),
    _gd(intro='In this problem we count back in 1,000s.', steps=['Read 7,000, 6,000.', 'Each jump back is 1,000.', 'Write 5,000 and 4,000.'], tools=[{'k': 'numbertrack', 'from': 7000, 'to': 3000, 'hide': [5000, 4000]}], point="Count back in 1,000s.", say="“Each jump is 1,000. 7,000, 6,000…”",
        ell="Teach “count back” with a hand stepping down. Choral: “7,000, 6,000, 5,000.”",
        tier2="Use a 0 to 10,000 number line and jump back.",
        watch="Tiny's error: 6,000, 5,900 (counting back in 100s). Response: “Is each jump 1,000 or 100?”"),
    _gd(intro='In this problem we count hundreds in 4 frames.', steps=['1 frame is 10 hundreds.', 'Count the frames in 10s: 10, 20, 30, 40.', '40 hundreds = 4 thousands.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 4000}, {'k': 'tenframe', 'count': 10, 'frames': 2}], point="Unitize: 40 hundreds = 4 thousands.", say="“How many hundreds in one frame? So in 4 frames?”", student="“40 hundreds are equal to 4 thousands.”",
        ell="Frame: “1 frame is 10 hundreds. 4 frames are ___ hundreds.”",
        tier2="Cover all but one frame and count it, then uncover one frame at a time: 10, 20, 30, 40.",
        stuck="Use 2 frames first: 20 hundreds = 2 thousands.", watch="“4,000 has 4 hundreds.” Response: “Each thousand is 10 hundreds.”"),
    _gd(intro='In this problem we find the pictures that show 4,000.', steps=['Read the value on each counter or cube.', 'A: 4 hundreds = 400.', 'B and C: 4 thousands = 4,000.', 'Circle B and C.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 4000}, {'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 400}], point="Same value, different pictures.", say="“What is each picture worth?”",
        ell="Point to each and say: “This is 400” or “This is 4,000.”",
        tier2="Forced choice for each picture: “400 or 4,000?”",
        watch="Choosing A because it has 4 counters (400, not 4,000). Response: “Read the counter. Is it 100 or 1,000?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro='In this problem we count thousand cubes.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 3000}], point="Count thousand cubes.",
        steps="1. “Each cube is 1,000.” 2. Touch each cube: 1,000, 2,000, 3,000. 3. Write the last number. 4. Check the comma: 3,000.",
        tell="“Count in thousands, not in ones.”",
        ell="Frame: “There are ___ thousands. The number is ___.”",
        tier2="Touch each cube and say “1,000, 2,000, 3,000.”",
        watch="Writing 3 or 300. Response: “Each cube is 1,000. Say it: 1,000, 2,000, 3,000.”"),
    _gd(intro='In this problem we count jars of 1,000 beads.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 6000}, {'k': 'numberline', 'from': 0, 'to': 10000, 'step': 1000, 'labels': 'all'}], point="Count jars in 1,000s; numeral and word.",
        steps="1. Each jar is 1,000. 2. Count the jars in thousands: 1,000 … 6,000. 3. Write 6,000. 4. Write the word: six thousand.",
        tell="“Write the number and the word. A thousand number has three zeros.”",
        ell="Say “six thousand” with a partner before writing it.",
        tier2="Point to each jar with a pencil as you count.",
        watch="Writing 6,00 (missing a zero). Response: “Count the zeros in 1,000.”"),
    _gd(intro='In this problem we count on in 1,000s.', tools=[{'k': 'numbertrack', 'from': 2000, 'to': 6000, 'hide': [4000, 5000]}], point="Count forwards in 1,000s.",
        steps="1. Read the track: 2,000, 3,000. 2. Each jump is 1,000. 3. Count on: 4,000, 5,000. 4. Check: the last box is 6,000.",
        tell="“Use the last number to check you counted right.”",
        ell="Choral count with a partner, pointing to each box.",
        tier2="Count on fingers from 2 to 6 thousand.",
        watch="Skipping a cell. Response: “Point to each box as you say a number.”"),
    _gd(intro='In this problem we count back in 1,000s from 10,000.', tools=[{'k': 'numbertrack', 'from': 10000, 'to': 6000, 'hide': [9000, 7000]}], point="★★ Count back in 1,000s from 10,000.",
        steps="1. Start at 10,000. 2. Count back 1,000: 9,000. 3. Check 8,000 is next. 4. Count back: 7,000, then 6,000.",
        tell="“You are counting back. The numbers get smaller by 1,000 each time.”",
        ell="Frame: “1,000 less than ___ is ___.”",
        tier2="Use a 0 to 10,000 number line and jump back with a finger.",
        watch="9,900 (counting back in 100s). Response: “Is each jump 1,000 or 100? Look at 8,000.”", reveals="Counts back in 1,000s, not 100s."),
    _gd(intro='In this problem we change 30 hundreds into thousands.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 3000}], point="★★ 30 hundreds = 3 thousands = 3,000.",
        steps="1. Each frame is 10 hundreds. 2. Count the frames: 3. 3. “30 hundreds = 3 thousands.” 4. Write 3,000.",
        tell="“One full frame of 100-counters is 1 thousand.”",
        ell="Frame: “30 hundreds are equal to ___ thousands.”",
        tier2="Cover all but one frame: “10 hundreds is 1 thousand.”",
        watch="Writing 300 or 30,000. Response: “How many frames? Each is 1,000.”"),
    _gd(intro='In this problem we find the hundreds in thousands.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 6000}, {'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 8000}], point="★★ Hundreds in a multiple of 1,000.",
        steps="1. Each thousand is 10 hundreds. 2. 6 thousands = 60 hundreds. 3. 8 thousands = 80 hundreds. 4. 50 hundreds = 5 thousands = 5,000.",
        tell="“Look out: the last one goes the other way. Hundreds back to thousands.”",
        ell="Frame: “1 thousand = 10 hundreds, so ___ thousands = ___ hundreds.”",
        tier2="Give ten frames of 100-counters; build 6,000 with 6 frames and count the hundreds.",
        watch="6 hundreds in 6,000. Response: “Each thousand is 10 hundreds. 6 thousands is how many hundreds?”", reveals="Unitizing both ways (6,000 → 60 hundreds, 50 hundreds → 5,000)."),
    _gd(intro='In this problem we check Rosie. Rosie says multiples of 1,000 are even.', tools=[{'k': 'numberline', 'from': 0, 'to': 10000, 'step': 1000, 'labels': 'all'}], point="★★★ Every multiple of 1,000 is even.", student="“Rosie is correct. They all end in 0.”",
        steps="1. Count in thousands: 1,000, 2,000, 3,000. 2. Look at the ones digit of each. 3. They all end in 0. 4. A number ending in 0 is even.",
        tell="“Look at the last digit of each number you say.”",
        ell="Pre-teach “even” (ends in 0, 2, 4, 6, 8). Frame: “Rosie is correct because ___.”",
        tier2="Write 1,000 to 5,000 in a column and circle each ones digit.",
        watch="Saying No because 1 and 3 are odd. Response: “Is 1,000 odd or even? Look at the ones digit.”",
        reveals="Reasoning about multiples. Skip if overloaded."),
    _gd(intro='In this problem we count points in 1,000s.', tools=[{'k': 'numberline', 'from': 0, 'to': 10000, 'step': 1000, 'labels': 'all'}, {'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Dexter', 'value': 9}, {'label': 'Amir', 'value': 5}], 'diff': 4}], point="★★★ Count stickers in 1,000s, then 4 fewer.",
        steps="1. Dexter: 9 stickers = 9,000 points. 2. Amir: 9 − 4 = 5 stickers. 3. 5 stickers = 5,000 points. 4. Write both answers.",
        tell="“Find how many stickers first. Then change stickers into points.”",
        ell="Pre-teach “fewer” = less. Frame: “Amir has ___ stickers, so Amir has ___ points.”",
        tier2="Draw 9 circles; cross out 4.",
        watch="Writing 4,000 for Amir or 9,000 − 4 = 8,996. Response: “4 fewer stickers, not 4 fewer points.”",
        reveals="Applies counting in 1,000s to a story."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro='In this problem we count back in 1,000s from 8,000.', steps=['Start at 8,000.', 'Count back 1,000 each time.', 'Write 7,000, 6,000, 5,000.'], tools=[{'k': 'numbertrack', 'from': 8000, 'to': 5000, 'hide': [7000, 6000, 5000]}], point="Count back in 1,000s from 8,000.",
        ell="Read “count back” aloud once with the hand-down gesture.",
        tier2="No number line; no adult prompting.",
        watch="Writing 7,900, 7,800. Note who slips to 100s.",
        reveals="Counting back in 1,000s. Students who write 7,900 slipped to 100s."),
    _gd(intro='In this problem we find the hundreds in 7,000.', steps=['Each thousand is 10 hundreds.', '7 thousands = 70 hundreds.', 'Write 70.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 7000}], point="There are 70 hundreds in 7,000.",
        ell="Read the sentence aloud once; point to “hundreds”.",
        tier2="No ten frames; no adult prompting.",
        watch="Writing 7 or 700. Note who does not unitize.",
        reveals="Unitizing. Students who write 7 need the ten frame model again tomorrow."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov).
L["warm4"] = [
    dict(q='<p class="big">6 × 8 =</p>', a="48", slide="6 × 8 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'Write 400 + 60 + 3 as one number.<p class="frame">{BOX}</p>', a="463", slide="400 + 60 + 3 = ___", strand="Place value", when="last week"),
    dict(q=f'Write the fraction shaded.<div class="vis">{fbars([R(5, 3, nb=1, lab="box")], unit=150, h=40, write=True)}</div>', a="3/5",
         slide="What fraction of the bar is shaded?", strand="Fractions", when="last month"),
    dict(q=f'Write the time.<div class="vis">{svg.clock(7, 40, r=60)}</div><p class="frame">{BOX} : {BOX}</p>', a="7:40",
         slide="What time does the clock show?", strand="Time", when="last term"),
]
L["student_intro"] = "In this lesson we will count in thousands. We will see that 10 hundreds make 1 thousand."
