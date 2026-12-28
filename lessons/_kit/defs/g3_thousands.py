"""G3 · Thousands.
Sources: WRM Y4 Autumn Block 1 Step 4 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_g3_place_value.py): thousand cubes,
jars of 1,000, ten frames of 100-counters and number tracks, uncluttered for SPED/ELL."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._w09_g3g4 import fbars, R, C1
from defs._g3_place_value import thousands, chain, jars, frames100, ntrack, counters_row, options, write

def NLK(a, b, step, labels, hidden, jumps=None):
    """a number line pre-loaded with the problem: labelled values and "?" boxes for the missing ones."""
    d = {"k": "numberline", "from": a, "to": b, "step": step, "labels": labels, "marks": [{"at": v, "show": "?"} for v in hidden]}
    if jumps: d["jumps"] = jumps
    return d


NUMWORD = f'<p class="frame">{BOX} candies</p><p class="frame">{BOX} thousand</p>'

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
        dict(prompt="Each jar holds 1,000 candies. How many candies are there?", svg=jars(7, per_row=4), work=NUMWORD,
             a="7,000 candies · seven thousand",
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
             notes="Dawood counted back 6,000, 5,900. ASK: 'Is each jump 1,000 or 100?' SAY: 'Each jump is 1,000: 6,000, 5,000, 4,000.'"),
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
        dict(stars=3, prompt="Reem counts in thousands from 0. Is Reem correct?", svg=svg.speech("Reem", "I always say|an even number.", 210),
             work=yes_no() + f'<p class="frame">I know because {lines(1)}</p>', a="Yes. Every multiple of 1,000 ends in 0, so it is even."),
        dict(stars=3, prompt="Each sticker is worth 1,000 points.", work=f'<p class="frame">Dhiyab has 9 stickers. Dhiyab has {BOX} points.</p><p class="frame">Amir has 4 fewer stickers. Amir has {BOX} points.</p>',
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
<h4>Avoid</h4><p>Breaking apart 4-digit or 5-digit numbers. They are later steps.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply (fluency), money (last year), fractions (last month), time (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>10 tens = 1 hundred.</li><li>Count in 100s: 700, 800, 900.</li><li>Hundreds in 400: 4.</li></ul>
<div class="dnm"><b>Gate:</b> if 10 tens = 1 hundred is not secure, stay here: hundreds cannot be bundled into thousands first. Run the instructional assistant pre-teach: “Make 400 using hundreds. How many hundreds are in 400?”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>thousand</b> = 10 hundreds</li><li><b>multiple</b> = 1,000, 2,000, 3,000 … are multiples of 1,000</li><li><b>comma</b> = it sits after the thousands: 1,000</li></ul>
<h4>Teacher words</h4><ul><li>“How many thousands? Count them in 1,000s.”</li><li>“How many hundreds make one thousand?”</li><li>“So how many hundreds are in 4,000?”</li><li>“Are you counting in 1,000s or 100s? Check.”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count in 1,000s with jars, forward then back.</li><li>Write each as a numeral and a word (mind the comma).</li><li>Build 1,000 as one cube: 1, 10, 100, 1,000.</li><li>Fill a ten frame: 10 hundreds = 1 thousand.</li></ol>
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
L["warm_guide"] = _gd(intro='In this warm-up we practice 4 skills from before.', steps=['Read each box aloud.', 'Students do box 1 and box 2.', 'Then box 3 and box 4.', 'Check the answers together.'], point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.", tier2="Read the boxes aloud. Have a multiplication chart, coins and notes, fraction strips and a clock.")
L["learn_guide"] = _gd(intro='In this lesson we will count in thousands. We will see that 10 hundreds make 1 thousand.', point="1,000 is 10 hundreds. A thousand cube is 10 times bigger than a hundred flat.", ell="Pre-teach 3 words only: thousand, multiple, comma. Say each word, students repeat, point to the cube.",
                       student="“1 thousand = 10 hundreds, so ___ thousands = ___ hundreds.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: fill a ten frame with ten 100-counters and put a thousand cube beside it. Keep both visible all lesson.")
for p, g in zip(L["prereq"], [
    _gd(intro='In this problem we count how many tens make 100.', steps=['Touch each 10 counter.', 'Count in 10s: 10, 20 … 100.', 'Count the counters: 10 tens.'], tools=[{'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': 100}, {'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all'}], point="10 tens make 1 hundred.", say="“How many tens? Count them: 10, 20 … 100.”",
        ell="Choral count in 10s with a finger for each ten. Frame: “___ tens make 100.”",
        tier2="Fill a ten frame with real 10-counters.",
        watch="Writing 100 (the total, not the number of tens). Response: “How many counters? Each one is a ten.”",
        stuck="Gate: if this is not secure, stay here. Run the instructional assistant pre-teach before the main lesson."),
    _gd(intro='In this problem we count on in 100s.', steps=['Read 700, 800.', 'Each jump is 100.', '800 + 100 = 900.'], tools=[NLK(0, 1000, 100, [700, 800], [900], jumps=[[700, 800, '+100'], [800, 900, '+100']])], point="Count in 100s.", say="“700, 800… keep going.”",
        ell="Choral count in 100s with a clap. Frame: “After 800 comes ___.”",
        tier2="Count along a 100s number track.",
        watch="Saying 810 (counting in 10s). Response: “We add a whole hundred each time.”"),
    _gd(intro='In this problem we count the hundreds in 400.', steps=['Touch each hundred flat.', 'Count: 1, 2, 3, 4 hundreds.', 'Write 4.'], tools=[{'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': 400}, {'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'labels': 'all', 'marks': [400]}], point="Hundreds in a number: 400 is 4 hundreds.", say="“How many hundreds are in 400?”",
        ell="Forced choice: “4 or 40?”",
        tier2="Touch each flat in the picture and count: 1 hundred, 2 hundreds…",
        watch="Writing 400 (the value, not the count of hundreds). Response: “Count the flats. How many?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro='In this problem we count jars of 1,000 candies.', steps=['Each jar is 1,000.', 'Count in 1,000s: 1,000 … 7,000.', 'Write 7,000.', 'Write the word: seven thousand.'], tools=[{'k': 'numberline', 'from': 0, 'to': 10000, 'step': 1000, 'labels': 'all', 'jumps': [[1000 * i, 1000 * i + 1000, '+1,000'] for i in range(7)]}, {'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 7000}], point="Count groups of 1,000; write the numeral and the word.", say="“1,000, 2,000 … 7,000. Seven thousand.”", student="“There are 7,000 candies.”",
        ell="Chorus “seven thousand = 7,000” while pointing to the comma.",
        tier2="Touch each jar as you count; hold up one finger per thousand.",
        watch="Writing 7000 with no comma, or 700. Response: “Three zeros after the 7, and a comma after the thousands.”"),
    _gd(intro='In this problem we count thousand cubes. Then we find the next multiple of 1,000.', steps=['Each cube is 1,000.', 'Count: 1,000 … 5,000.', 'Write 5,000 and five thousand.', 'One more thousand: 6,000.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 5000}, NLK(0, 10000, 1000, [0, 5000], [6000], jumps=[[5000, 6000, '+1,000']])], point="A thousand cube is 1,000. Find the next multiple of 1,000.", say="“5,000. One more thousand is…?”", student="“The next multiple of 1,000 is 6,000.”",
        ell="Pre-teach “next multiple” = one more jump of 1,000. Students say “5,000, 6,000”.",
        tier2="Add one more real (or paper) thousand cube to the row and count again.",
        watch="Saying 5,001 or 5,100 for the next multiple. Response: “One more thousand, not one more one.”"),
    _gd(intro='In this problem we count 10 hundreds.', steps=['Count the 100 counters: 100, 200 … 1,000.', 'There are 10 hundreds.', '10 hundreds = 1 thousand.'], tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 1000}, {'k': 'tenframe', 'count': 10}], point="10 hundreds = 1 thousand.", say="“Count the hundreds: 100, 200 … 1,000. Ten hundreds is one thousand.”", student="“10 hundreds are equal to one thousand.”",
        ell="Teach “equal to” with a balance gesture. Students echo the stem.",
        tier2="Students point to each 100-counter as they count.",
        watch="Thinking 1,000 is 100 hundreds. Response: “Count the counters: there are 10.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro='In this problem we count on in 1,000s on a number track.', steps=['Read 1,000, 2,000.', 'Each jump is 1,000.', 'Write 3,000 and 5,000.'], tools=[NLK(1000, 5000, 1000, [1000, 2000, 4000], [3000, 5000])], point="Count forward in 1,000s.", say="“What comes after 2,000?”",
        ell="Partners read the track aloud together.",
        tier2="Count on fingers in thousands, one finger per box.",
        watch="Writing 2,100 (counting in 100s). Response: “Look at the jump from 1,000 to 2,000. Keep that jump.”"),
    _gd(intro='In this problem we count back in 1,000s.', steps=['Read 7,000, 6,000.', 'Each jump back is 1,000.', 'Write 5,000 and 4,000.'], tools=[NLK(3000, 7000, 1000, [7000, 6000, 3000], [5000, 4000])], point="Count back in 1,000s.", say="“Each jump is 1,000. 7,000, 6,000…”",
        ell="Teach “count back” with a hand stepping down. Choral: “7,000, 6,000, 5,000.”",
        tier2="Use a 0 to 10,000 number line and jump back.",
        watch="Dawood's error: 6,000, 5,900 (counting back in 100s). Response: “Is each jump 1,000 or 100?”"),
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
    _gd(intro='In this problem we count jars of 1,000 beads.', tools=[{'k': 'pvchart', 'cols': ['Th', 'H', 'T', 'O'], 'digits': 6000}, {'k': 'numberline', 'from': 0, 'to': 10000, 'step': 1000, 'labels': 'all', 'jumps': [[1000 * i, 1000 * i + 1000, '+1,000'] for i in range(6)]}], point="Count jars in 1,000s; numeral and word.",
        steps="1. Each jar is 1,000. 2. Count the jars in thousands: 1,000 … 6,000. 3. Write 6,000. 4. Write the word: six thousand.",
        tell="“Write the number and the word. A thousand number has three zeros.”",
        ell="Say “six thousand” with a partner before writing it.",
        tier2="Point to each jar with a pencil as you count.",
        watch="Writing 6,00 (missing a zero). Response: “Count the zeros in 1,000.”"),
    _gd(intro='In this problem we count on in 1,000s.', tools=[NLK(2000, 6000, 1000, [2000, 3000, 6000], [4000, 5000])], point="Count forward in 1,000s.",
        steps="1. Read the track: 2,000, 3,000. 2. Each jump is 1,000. 3. Count on: 4,000, 5,000. 4. Check: the last box is 6,000.",
        tell="“Use the last number to check you counted right.”",
        ell="Choral count with a partner, pointing to each box.",
        tier2="Count on fingers from 2 to 6 thousand.",
        watch="Skipping a cell. Response: “Point to each box as you say a number.”"),
    _gd(intro='In this problem we count back in 1,000s from 10,000.', tools=[NLK(6000, 10000, 1000, [10000, 8000, 6000], [9000, 7000])], point="★★ Count back in 1,000s from 10,000.",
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
    _gd(intro='In this problem we check Reem. Reem says multiples of 1,000 are even.', tools=[{'k': 'numberline', 'from': 0, 'to': 10000, 'step': 1000, 'labels': 'all', 'marks': [1000 * i for i in range(11)]}], point="★★★ Every multiple of 1,000 is even.", student="“Reem is correct. They all end in 0.”",
        steps="1. Count in thousands: 1,000, 2,000, 3,000. 2. Look at the ones digit of each. 3. They all end in 0. 4. A number ending in 0 is even.",
        tell="“Look at the last digit of each number you say.”",
        ell="Pre-teach “even” (ends in 0, 2, 4, 6, 8). Frame: “Reem is correct because ___.”",
        tier2="Write 1,000 to 5,000 in a column and circle each ones digit.",
        watch="Saying No because 1 and 3 are odd. Response: “Is 1,000 odd or even? Look at the ones digit.”",
        reveals="Reasoning about multiples. Skip if overloaded."),
    _gd(intro='In this problem we count points in 1,000s.', tools=[{'k': 'numberline', 'from': 0, 'to': 10000, 'step': 1000, 'labels': 'all', 'marks': [5000, 9000]}, {'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'Dhiyab', 'value': 9}, {'label': 'Amir', 'value': 5}], 'diff': 4}], point="★★★ Count stickers in 1,000s, then 4 fewer.",
        steps="1. Dhiyab: 9 stickers = 9,000 points. 2. Amir: 9 − 4 = 5 stickers. 3. 5 stickers = 5,000 points. 4. Write both answers.",
        tell="“Find how many stickers first. Then change stickers into points.”",
        ell="Pre-teach “fewer” = less. Frame: “Amir has ___ stickers, so Amir has ___ points.”",
        tier2="Draw 9 circles; cross out 4.",
        watch="Writing 4,000 for Amir or 9,000 − 4 = 8,996. Response: “4 fewer stickers, not 4 fewer points.”",
        reveals="Applies counting in 1,000s to a story."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro='In this problem we count back in 1,000s from 8,000.', steps=['Start at 8,000.', 'Count back 1,000 each time.', 'Write 7,000, 6,000, 5,000.'], tools=[NLK(4000, 8000, 1000, [8000], [7000, 6000, 5000])], point="Count back in 1,000s from 8,000.",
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
    dict(q='<p class="big">425 dh + 250 dh =</p>', a="675 dh", slide="425 dh + 250 dh = ___ dh", strand="Money", when="last year", calc=True),
    dict(q=f'Write the fraction shaded.<div class="vis">{fbars([R(5, 3, nb=1, lab="box")], unit=150, h=40, write=True)}</div>', a="3/5",
         slide="What fraction of the bar is shaded?", strand="Fractions", when="last month"),
    dict(q=f'Write the time.<div class="vis">{svg.clock(7, 40, r=60)}</div><p class="frame">{BOX} : {BOX}</p>', a="7:40",
         slide="What time does the clock show?", strand="Time", when="last term"),
]
L["student_intro"] = "In this lesson we will count in thousands. We will see that 10 hundreds make 1 thousand."

# ---------- Visual / concrete support card for every problem (26 Nov) ----------
PV = lambda n, cols=("Th", "H", "T", "O"): {"k": "pvchart", "cols": list(cols), "digits": n}
SP = lambda concrete, visual, say, ideas, tools: _gd(support=dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools))
SUPPORT = {
    "prereq": [
        SP(["Make 100 with 10 ten rods.", "Touch each rod and count: 10, 20 … 100.", "Count the rods: 10."],
           ["Draw 10 tens as sticks.", "Write 10, 20 … 100 under them.", "Count the sticks: 10 tens."],
           "“1 ten is 10 ones. 10 tens is 100.”", "Swap 10 ten rods for 1 hundred flat: same value.",
           [PV(100, ("H", "T", "O")), {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all"}]),
        SP(["Lay out 7 hundred flats: 700.", "Add 1 flat: 800. Add 1 more: 900."],
           ["Draw a number line in 100s.", "Jump 100 from 700 to 800, then to 900."],
           "“Each jump is 1 hundred, so the hundreds digit goes up by 1.”", "Count in 1s first: 7, 8, 9. Then 700, 800, 900.",
           [NLK(0, 1000, 100, [700, 800], [900], jumps=[[700, 800, '+100'], [800, 900, '+100']])]),
        SP(["Make 400 with hundred flats.", "Touch and count the flats: 4."],
           ["Draw 4 squares for 4 hundreds.", "Write 100 in each: 100, 200, 300, 400."],
           "“400 is 4 hundreds: the 4 is in the hundreds place.”", "Make 200, then 400.", [PV(400, ("H", "T", "O"))]),
    ],
    "ido": [
        SP(["Put 7 cups in a row; each cup holds a card “1,000”.", "Touch each cup and count: 1,000 … 7,000.", "Write 7,000 and seven thousand."],
           ["Draw 7 jars and write 1,000 on each.", "Count in 1,000s under the jars.", "Write 7,000 with a comma."],
           "“We count jars, and each jar is 1,000. 7 jars is 7 thousands.”", "Count 7 jars in 1s first, then in 1,000s.",
           [PV(7000), {"k": "numberline", "from": 0, "to": 10000, "step": 1000, "labels": "all", "jumps": [[1000 * i, 1000 * i + 1000, "+1,000"] for i in range(7)]}]),
        SP(["Put out 5 thousand cubes.", "Count: 1,000, 2,000 … 5,000.", "Add 1 more cube: 6,000."],
           ["Draw 5 cubes and write 1,000 on each.", "Draw 1 more cube: the next multiple is 6,000."],
           "“1 more thousand makes the next multiple: 5,000, then 6,000.”", "Count on a 0 to 10,000 number line.",
           [PV(5000), NLK(0, 10000, 1000, [0, 5000], [6000], jumps=[[5000, 6000, "+1,000"]])]),
        SP(["Fill a ten frame with 10 hundred counters.", "Count: 100, 200 … 1,000.", "Put a thousand cube next to it: same value."],
           ["Draw a ten frame and write 100 in each box.", "Count in 100s to 1,000."],
           "“10 hundreds make 1 thousand, just like 10 ones make 1 ten.”", "Exchange the 10 hundred counters for 1 thousand counter.",
           [PV(1000), {"k": "tenframe", "count": 10}]),
    ],
    "wedo": [
        SP(["Lay 5 cards in a row.", "Put 1 thousand cube on card 1, 2 on card 2 … 5 on card 5.", "Count: 3,000 and 5,000."],
           ["Draw a number line in 1,000s.", "Jump 1,000 each time from 1,000 to 5,000."],
           "“Each step adds 1 thousand, so the thousands digit goes up by 1.”", "Count 1, 2, 3, 4, 5 first, then say thousand after each.",
           [NLK(1000, 5000, 1000, [1000, 2000, 4000], [3000, 5000])]),
        SP(["Put out 7 thousand cubes.", "Take away 1 cube at a time.", "Say: 6,000, 5,000, 4,000, 3,000."],
           ["Draw a number line from 3,000 to 7,000.", "Jump back 1,000 each time."],
           "“Counting back, each jump takes away 1 thousand, not 1 hundred.”", "Count back 7, 6, 5, 4, 3 first.",
           [NLK(3000, 7000, 1000, [7000, 6000, 3000], [5000, 4000], jumps=[[7000, 6000, "−1,000"], [6000, 5000, "−1,000"], [5000, 4000, "−1,000"], [4000, 3000, "−1,000"]])]),
        SP(["Make 4 ten frames of hundred counters.", "Each full frame is 10 hundreds: 10, 20, 30, 40.", "Swap each frame for 1 thousand cube: 4."],
           ["Draw 4 frames.", "Write 10 hundreds under each frame.", "40 hundreds = 4 thousands."],
           "“Every 10 hundreds is 1 thousand, so 40 hundreds is 4 thousands.”", "Use 2 frames first: 20 hundreds = 2 thousands.",
           [PV(4000)]),
        SP(["Make A with 4 hundred counters, B with 4 thousand cubes, C with 4 thousand counters.", "Put each in a place value chart.", "Which are in the thousands place? B and C."],
           ["Write the value under each picture: 400, 4,000, 4,000.", "Circle the ones that say 4,000."],
           "“The same number of counters can have a different value. Read what each counter is worth.”", "Compare 4 hundreds with 4 thousands side by side.",
           [PV(4000), PV(400)]),
    ],
    "youdo": [
        SP(["Put out 3 thousand cubes.", "Touch and count: 1,000, 2,000, 3,000."],
           ["Draw 3 cubes and write 1,000 on each.", "Write 3,000."],
           "“Each cube is 1 thousand, so 3 cubes is 3,000.”", "Put a 1,000 counter on each cube.", [PV(3000)]),
        SP(["Put 6 cups in a row, each with a card “1,000”.", "Count: 1,000 … 6,000.", "Write 6,000 and six thousand."],
           ["Draw 6 jars with 1,000 on each.", "Count in 1,000s under the jars."],
           "“6 jars of 1,000 is 6 thousands: 6,000.”", "Say the word with a partner before writing it.",
           [PV(6000), {"k": "numberline", "from": 0, "to": 10000, "step": 1000, "labels": "all", "jumps": [[1000 * i, 1000 * i + 1000, "+1,000"] for i in range(6)]}]),
        SP(["Make 2,000 with 2 thousand cubes.", "Add 1 cube at a time: 3,000, 4,000, 5,000, 6,000."],
           ["Draw a number line from 2,000 to 6,000.", "Jump 1,000 each time and write 4,000 and 5,000."],
           "“Each box is 1 thousand more than the box before.”", "Count 2, 3, 4, 5, 6 first.",
           [NLK(2000, 6000, 1000, [2000, 3000, 6000], [4000, 5000])]),
        SP(["Put out 10 thousand cubes.", "Take away 1 cube at a time: 9,000, 8,000, 7,000, 6,000."],
           ["Draw a number line from 6,000 to 10,000.", "Jump back 1,000 each time."],
           "“10,000 is 10 thousands. 1 thousand less is 9,000.”", "Count back 10, 9, 8, 7, 6 first.",
           [NLK(6000, 10000, 1000, [10000, 8000, 6000], [9000, 7000], jumps=[[10000, 9000, "−1,000"], [9000, 8000, "−1,000"], [8000, 7000, "−1,000"], [7000, 6000, "−1,000"]])]),
        SP(["Make 3 ten frames of hundred counters.", "Swap each full frame for 1 thousand cube: 3 cubes."],
           ["Draw 3 frames and write 10 hundreds under each.", "10, 20, 30 hundreds = 3 thousands = 3,000."],
           "“10 hundreds is 1 thousand, so 30 hundreds is 3 thousands.”", "Do 1 frame first: 10 hundreds = 1,000.",
           [PV(3000)]),
        SP(["Make 6,000 with 6 frames of hundred counters.", "Count the hundreds: 10, 20 … 60.", "For 50 hundreds, make 5 frames: 5,000."],
           ["Draw a thousand as a box of 10 hundreds.", "6 boxes: 60 hundreds. 8 boxes: 80 hundreds.", "50 hundreds: 5 boxes, 5,000."],
           "“Each thousand is 10 hundreds, so we count the hundreds in 10s.”", "Do 2,000 = 20 hundreds first.",
           [PV(6000), PV(8000), PV(5000)]),
        SP(["Count in thousands with cubes: 1,000, 2,000, 3,000.", "Write each number on a card.", "Point to each ones digit: 0."],
           ["Write 1,000 to 5,000 in a column.", "Circle each ones digit: all 0.", "A number ending in 0 is even."],
           "“Every multiple of 1,000 ends in 0, so it is even.”", "Share 2,000 counters into 2 equal groups.",
           [{"k": "numberline", "from": 0, "to": 10000, "step": 1000, "labels": "all", "marks": [1000 * i for i in range(11)]}]),
        SP(["Put out 9 stickers; each is 1,000 points.", "Take away 4 stickers: 5 left.", "Count the points: 9,000 and 5,000."],
           ["Draw a bar of 9 stickers and a bar of 5 stickers.", "Write 1,000 on each sticker.", "Count in 1,000s."],
           "“First find the stickers. Then each sticker is 1,000 points.”", "Act it out with sticky notes.",
           [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Dhiyab", "value": 9}, {"label": "Amir", "value": 5}], "diff": 4, "unit": "stickers"}, PV(9000)]),
    ],
    "exit": [
        SP(["Put out 8 thousand cubes.", "Take away 1 cube at a time: 7,000, 6,000, 5,000."],
           ["Draw a number line from 5,000 to 8,000.", "Jump back 1,000 three times."],
           "“Counting back in thousands, the thousands digit goes down by 1.”", "After the exit ticket, count back 8, 7, 6, 5 together.",
           [NLK(4000, 8000, 1000, [8000], [7000, 6000, 5000])]),
        SP(["Make 7 ten frames of hundred counters.", "Count the hundreds in 10s: 10 … 70."],
           ["Draw 7 boxes of 10 hundreds.", "Count: 10, 20 … 70 hundreds."],
           "“Each thousand is 10 hundreds, so 7 thousands is 70 hundreds.”", "Start with 1,000 = 10 hundreds.", [PV(7000)]),
    ],
}
for _sec, _cards in SUPPORT.items():
    assert len(_cards) == len(L[_sec]), _sec
    for _p, _c in zip(L[_sec], _cards): _p["guide"] += _c

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 6 × 8.", point="6 × 8 is 6 groups of 8: 48.",
        steps=["Find column 6 on the multiplication chart.", "Read down to row 8: 48."], ell="Frame: “6 times 8 is 48.”",
        tier2="Count in 8s: 8, 16, 24, 32, 40, 48.", watch="Writing 46 or 54. Response: “Count in 8s six times.”",
        tools=[{"k": "multchart", "col": 6, "row": 8, "hit": [8, 6]}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}],
        support=dict(concrete=["Make 6 rows of 8 counters.", "Count in 8s: 8, 16, 24, 32, 40, 48."],
                     visual=["Draw 6 rows of 8 dots.", "Ring 5 rows: 40. 1 more row: 48."],
                     say="“5 eights are 40. 1 more eight is 48.”", ideas="Start from 5 × 8 = 40.",
                     tools=[{"k": "array", "rows": 6, "cols": 8, "split": 5, "showTotal": True}])),
    _gd(intro="In this box we add 2 amounts of money in dirhams.", point="Add the tens and ones, then the hundreds: 75 dh and 600 dh is 675 dh.",
        steps=["Add the tens and ones: 25 + 50 = 75.", "Add the hundreds: 400 + 200 = 600.", "Write 675 dh."], ell="Frame: “The total is 675 dh.”",
        tier2="Give notes and coins: QR 4 and a 25 dh coin, then QR 2 and a 50 dh coin. Each QR 1 note is 100 dh.", watch="Writing 657 dh or 6,075 dh. Response: “Add the tens, then the hundreds and ones.”",
        tools=[{"k": "coins", "bills": [1, 1, 1, 1, 1, 1], "coins": [50, 25], "price": "675 dh", "grade": 3}],
        support=dict(concrete=["Put out 425 dh: 4 notes of QR 1 and a 25 dh coin.", "Put out 250 dh: 2 notes and a 50 dh coin.", "Count the notes: 600 dh. The coins: 75 dh."],
                     visual=["Draw the notes and coins.", "Ring the notes, then the coins.", "Write 675 dh."],
                     say="“Each QR 1 note is 100 dirhams. Add the notes, then the coins.”", ideas="First add 400 + 200.",
                     tools=[{"k": "coins", "bills": [1, 1, 1, 1, 1, 1], "coins": [50, 25], "price": "675 dh", "grade": 3}])),
    _gd(intro="In this box we name the shaded fraction.", point="The bar has 5 equal parts and 3 are shaded: 3 fifths.",
        steps=["Count all the equal parts: 5. Write 5 at the bottom.", "Count the shaded parts: 3. Write 3 at the top."],
        ell="Frame: “3 of the 5 equal parts are shaded.”", tier2="Give a fraction strip of fifths; color 3 parts.",
        watch="Writing 3 over 2 (shaded over not shaded). Response: “The bottom number is all the equal parts.”",
        tools=[{"k": "fractionbar", "den": 5, "shaded": 3, "labelParts": True}],
        support=dict(concrete=["Take a strip of 5 equal parts.", "Color 3 parts.", "Say: 3 fifths."],
                     visual=["Draw a bar with 5 equal parts.", "Shade 3.", "Write 3 over 5."],
                     say="“The denominator is how many equal parts make the whole. The numerator is how many are shaded.”",
                     ideas="First show 1 fifth, then 2, then 3.", tools=[{"k": "fractionbar", "den": 5, "shaded": 3, "labelParts": True}])),
    _gd(intro="In this box we read the time on a clock.", point="The hour hand is past 7. The minute hand points to 8: 8 fives are 40 minutes. 7:40.",
        steps=["Read the hour hand: past 7.", "Count the minute hand in 5s: 5, 10 … 40.", "Write 7:40."], ell="Frame: “It is 7:40.”",
        tier2="Count in 5s around a clock face with a finger.", watch="Writing 8:40 (the hour hand is near 8). Response: “Has the hour hand reached 8 yet?”",
        tools=[{"k": "clock", "time": "7:40"}],
        support=dict(concrete=["Set a clock to 7:00.", "Move the minute hand in 5s to 40.", "See the hour hand move toward 8."],
                     visual=["Draw a clock face.", "Write 5, 10 … 40 by the numbers.", "Write 7:40."],
                     say="“The hour hand has passed 7 but not reached 8, so the hour is 7.”", ideas="First read 7:00 and 7:30.",
                     tools=[{"k": "clock", "time": "7:40"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Numbers to 10,000 are Grade 4 (4.NBT.A.2); Grade 3 place value is within 1,000 (3.NBT)."

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
