"""G3 · Represent numbers to 1,000.
Sources: WRM Y4 Autumn Block 1 Step 1 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (svg.py and defs/_g3_place_value.py):
jars of 100 and 10, base 10 in place value order or jumbled, place value counters and an empty H | T | O chart."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._yb04 import eqs
from defs._yb04 import gd as _gd, upgrade, W, vis, fr, big  # noqa: E402  (24 Nov design: intro, steps and tools added below)
from defs._g3_place_value import objects_hto, base10_jumble, pv3_blank, counters_row

HTO = eqs("[] hundreds [] tens [] ones", fs=30, bw=60, bh=46, split=False)
NUM = f'<p class="frame">The number is {BOX}</p>'

L = dict(
    id="G3_Represent_numbers_to_1000", warm_h=30, check_h=48,
    tools=["pvchart", "pv100", "pv10", "pv1", "flat", "rod", "cube"],
    grade="Grade 3",
    title="Represent numbers to 1,000",
    ican="I can show a 3-digit number with base 10 and counters and write the number.",
    ccss="2.NBT.A.1, 2.NBT.A.3",
    wrm="WRM Year 4 · Autumn Block 1 · Step 1",
    prereq=[
        dict(q=f'Circle what a flat is worth.{vis(svg.base10_hto(1, 0, 0, s=6))}{choices([10, 100])}', a="100", slide="What is one flat worth? 10 or 100?"),
        dict(q=f'Count in 100s.{big(f"4 hundreds = {BOX}")}', a="400", slide="4 hundreds = ___"),
        dict(q=f'Write the number.{vis(svg.pv_counters(0, 3, 5, r=14))}{big(BOX)}', a="35", slide="What number is shown?"),
    ],
    intro=dict(
        vocab=[("value", "how much it is worth"), ("place value", "the column tells the value"), ("place holder", "a 0 for an empty column")],
        svg=svg.base10_hto(2, 5, 8, s=9),
        rule="Count the hundreds, then the tens, then the ones. An empty column gets a 0.",
        stem="There are ___ hundreds, ___ tens and ___ ones. The number is ___.",
    ),
    ido=[
        dict(prompt="Count the candies.", svg=objects_hto(3, 6, 4), work=HTO + NUM, a="3 hundreds, 6 tens, 4 ones. 364 candies.",
             notes="DO: Touch each jar of 100: 100, 200, 300. Then the jars of 10: 310, 320 … 360. Then the loose candies: 361 … 364. SAY the stem: 'There are 3 hundreds, 6 tens and 4 ones. The number is 364.'"),
        dict(prompt="Write the number shown.", svg=svg.base10_hto(2, 5, 8, s=9), work=NUM, a="2 hundreds, 5 tens, 8 ones. 258.",
             notes="SAY: 'A flat is worth 100, a rod 10, a cube 1.' Count each kind. Write one digit for each: 258. ASK: 'What is the 5 worth?' (50)."),
        dict(prompt="There are no tens. Write the number shown.", svg=svg.base10_hto(2, 0, 4, s=9), work=NUM, a="2 hundreds, 0 tens, 4 ones. 204.",
             notes="THINK ALOUD: '2 hundreds. Tens? None. 4 ones.' SAY: 'When there are no tens, we write 0 as a place holder.' Write 204. ASK: 'What if I wrote 24?' (a different number)."),
    ],
    wedo=[
        dict(wide=True, prompt="The pieces are mixed up. Write the number shown.", svg=base10_jumble(3, 4, 7, s=9, maxw=620), work=HTO + NUM, a="3 hundreds, 4 tens, 7 ones. 347.",
             notes="ASK: 'Which pieces are hundreds?' Partners sort the pieces (or point and check): flats first, then rods, then cubes. Then the stem."),
        dict(prompt="Count the candies.", svg=objects_hto(6, 5, 0), work=NUM, a="6 hundreds, 5 tens, 0 ones. 650.",
             notes="ASK: 'Are there any loose candies?' (No.) 'So how many ones?' (0). SAY: 'There are no ones, so we use 0 as a place holder: 650.'"),
        dict(prompt="Write the number shown.", svg=svg.pv_counters(5, 2, 3, r=19), work=NUM, a="5 hundreds, 2 tens, 3 ones. 523.",
             notes="SAY: 'Read the value on each counter, not how big it is.' Count the 100s, 10s, 1s. Cold call the stem."),
        dict(prompt="Draw base 10 to show 340.", svg=pv3_blank(), work="", a="3 flats (squares), 4 rods (lines), 0 cubes",
             notes="Students draw a square for 100, a line for 10, a dot for 1. ASK: 'How many ones in 340?' (0, so the ones column stays empty)."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the candies.", svg=objects_hto(2, 4, 3), work=NUM, a="243"),
        dict(stars=1, prompt="Write the number shown.", svg=svg.base10_hto(2, 3, 6, s=9), work=NUM, a="2 hundreds, 3 tens, 6 ones. 236."),
        dict(stars=1, prompt="Write the number shown.", svg=svg.pv_counters(4, 1, 7, r=19), work=NUM, a="417"),
        dict(stars=2, prompt="Write the number shown.", svg=svg.base10_hto(3, 1, 0, s=9), work=NUM, a="3 hundreds, 1 ten, 0 ones. 310."),
        dict(stars=2, prompt="The counters are mixed up. Write the number shown.", svg=svg.pv_counters(5, 0, 8, r=19, jumble=True), work=NUM, a="508"),
        dict(stars=2, prompt="Draw counters to show 606.", svg=pv3_blank(), work="", a="6 hundred-counters, 0 ten-counters, 6 one-counters"),
        dict(stars=3, prompt="Mona says 64. Amir says 406. Noor says 460. Who is right?", svg=svg.pv_counters(4, 0, 6, r=19),
             work=f'{choices(["Mona", "Amir", "Noor"])}', a="Amir. 4 hundreds, 0 tens, 6 ones = 406."),
        dict(stars=3, multistep=False, prompt="Aisha wants to make 452. She has these counters. What counters are missing?", svg=svg.pv_counters(2, 5, 1, r=19),
             work=eqs("[] hundreds [] tens [] ones", fs=30, bw=60, bh=46, split=False), a="2 hundreds, 0 tens, 1 one are missing."),
    ],
    exit=[
        dict(wide=True, prompt="3 hundred-counters, 0 ten-counters, 6 one-counters. Write the number.", work=NUM, a="306"),
        dict(wide=True, multistep=False, prompt="Rami wants to make 634. He has 3 hundreds, 1 ten and 3 ones. What counters are missing?",
             work=eqs("[] hundreds [] tens [] one", fs=30, bw=60, bh=46, split=False), a="3 hundreds, 2 tens, 1 one"),
    ],
)

# ---------- Guide D (Y4 Aut B1 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 1 · Step 1 · Represent numbers to 1,000"
L["guide_url"] = "https://drive.google.com/file/d/1g1BmrtUXMJK8xUDlxeAJrubMUjXv7_E_/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A number to 1,000 is built from hundreds, tens and ones, and each part's value depends on its column: “There are ___ hundreds, ___ tens and ___ ones. The number is ___.”</p>
<div class="dnm"><b>Do not miss:</b> read the VALUE of each piece or counter, not how many there are. An empty column gets a 0 place holder: 204, 650.</div>
<h4>Key model</h4><p>Base 10 and place value counters, sorted into hundreds, tens and ones, then the stem sentence.</p>
<h4>Avoid</h4><p>Comparing, ordering and the number line. They are later steps.</p>""",
    "Warm-up": "",  # set by upgrade() below
    "Check": """<h4>Prerequisite check</h4><ul><li>Value of a base 10 piece: a flat is 100.</li><li>Count in 100s: 100 + 100 + 100 + 100 = 400.</li><li>Read counters: 3 tens and 5 ones = 35.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot say what a flat, rod and cube are worth (100, 10, 1) or cannot count on in 10s and 100s, stop: they cannot count the columns. Run the instructional assistant pre-teach first (name each piece, then build 427 and 305).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>value</b> = how much it is worth</li><li><b>place value</b> = the column tells the value</li><li><b>place holder</b> = a 0 for an empty column</li></ul>
<h4>Teacher words</h4><ul><li>“What is each part worth? Count the hundreds first.”</li><li>“How many hundreds? How many tens? How many ones?”</li><li>“There are no tens. What do we write to hold the place?”</li><li>“Is it the value or the number of counters that matters?”</li></ul>
<h4>Routine</h4><p>Read the value, sort into columns, say the stem, write it, check. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Recap the value of 100, 10 and 1.</li><li>Count hundreds, then tens, then ones; say the stem; write and check.</li><li>Introduce the place holder 0 (no tens).</li></ol>
<h4>Watch for</h4><ul><li><b>204 written as 24:</b> “No tens: write 0 to hold the tens place.”</li><li><b>421 written as 400201:</b> “One digit in each column: 421.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A sorts or points, partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Miscounting jumbled pieces:</b> move or check off the pieces into columns first, then count.</li><li><b>Counting counters, not values:</b> “Read the value on each counter. 100 or 1?”</li></ul>
<h4>If stuck</h4><p>Start with ordered pieces before jumbled ones, or a smaller number, then return.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10, counters and an H | T | O chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read, say the stem and write from base 10 and counters, with the place holder 0. Leave the ★★★ reasoning until the first models are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3 hundreds, 0 tens, 6 ones = 306. Shows: reading value and the place holder 0.</li><li>Rami's 634: missing 3 hundreds, 2 tens, 1 one. Shows: combining columns into the whole number.</li></ul>
<h4>Show call</h4><p>Hamad's base 10 and Salma's counters both make 434. “Same number? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“There are ___ hundreds, ___ tens and ___ ones. The number is ___.”</p><h4>Support</h4><p>Base 10, place value counters and an H | T | O chart on the tables.</p>""",
}
L["learn_guide"] = _gd(point="Each part's value depends on its column: hundreds, tens, ones.", ell="Pre-teach 3 words only: value, place value, place holder. Point to each column and say its value.",
                       student="“There are ___ hundreds, ___ tens and ___ ones. The number is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: put base 10 into H | T | O columns before reading. Keep the chart visible.")
for p, g in zip(L["prereq"], [
    _gd(point="A flat is worth 100.", say="“What is this piece worth?”",
        ell="Forced choice: “10 or 100?”",
        tier2="Lay 10 rods on top of a flat so students see it covers 100.",
        watch="Choosing 10 (confusing flat and rod). Response: “A rod is a line of 10. A flat is 10 rods.”",
        stuck="Gate: if students cannot name flat, rod and cube values, run the instructional assistant pre-teach first."),
    _gd(point="Count in 100s.", say="“100, 200, 300, 400.”",
        ell="Choral count in 100s with one clap per hundred. Frame: “4 hundreds is ___.”",
        tier2="Touch a flat for each hundred.",
        watch="Writing 4 or 1004. Response: “Count them: 100, 200, 300 … What did you stop on?”"),
    _gd(point="Read counters by value: 3 tens and 5 ones.", say="“What is a yellow counter worth?”",
        ell="Point to the number on each counter and say it aloud: “ten, ten, ten, one…”.",
        tier2="Move the counters into a T | O chart before counting.",
        watch="Writing 8 (counting the counters). Response: “Read each counter. What is it worth?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Count grouped objects: jars of 100, jars of 10, then loose ones.", say="“100, 200, 300 … 310, 320 … 364.”", student="“There are 3 hundreds, 6 tens and 4 ones. The number is 364.”",
        ell="Point to each jar as the class counts aloud.",
        tier2="Cover the 10 jars and loose candies; count the 100 jars first, then uncover each group.",
        watch="Counting each jar as 1. Response: “The jar says 100. Count it as 100.”"),
    _gd(point="Base 10: flat 100, rod 10, cube 1.", say="“How many hundreds? Tens? Ones?”",
        ell="Teach “flat, rod, cube” with hand shapes: flat palm, one finger, a fist. Students echo.",
        tier2="Students build 258 with real base 10.",
        watch="Writing 200508 (each value in full). Response: “One digit in each column: H, T, O.”"),
    _gd(point="Place holder 0: no tens.", say="“There are no tens. What do we write?”", student="“There are no tens, so we use 0 as a place holder.”",
        ell="Pre-teach “place holder”: point to the empty tens column and say “nothing here, write 0”.",
        tier2="Place a 0 card in the empty tens column of an H | T | O chart.",
        watch="Writing 24. Response: “Is 24 the same as 2 hundreds and 4? Where did the hundreds go?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Jumbled pieces: sort by value first.", say="“Which pieces are hundreds? Check off them.”",
        ell="Teach “sort”. Partners say: “These are hundreds. These are tens. These are ones.”",
        tier2="Students sort real base 10 into a chart.",
        watch="Missing a rod or cube when counting. Response: “Check off each piece as you count it.”"),
    _gd(point="No ones: 650.", say="“Any loose candies? So the ones digit is…?”", student="“There are no ones, so I write 0.”",
        ell="Frame: “There are ___ hundreds, ___ tens and no ones. The number is ___.”",
        tier2="Point to the empty ones column on an H | T | O chart before writing.",
        watch="Writing 65. Response: “Is that 6 hundreds? What holds the ones place?”"),
    _gd(point="Counters: read the value printed on each one.", say="“Is this counter worth 1 or 100?”",
        ell="Point to each counter and say its value aloud.",
        tier2="Move each counter into its column before counting.",
        watch="Writing 10 (counting counters). Response: “Read the number on the counter, not how many.”"),
    _gd(point="Make a number: draw the pieces in the right columns.", say="“How many hundreds in 340? Tens? Ones?”",
        ell="Frame: “340 has ___ hundreds, ___ tens and ___ ones.” Say it, then draw.",
        tier2="Build it with real base 10 first, then draw.",
        watch="Drawing 3 cubes and 4 rods (swapping columns). Response: “Which column is the 3 in?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Count grouped objects.",
        steps="1. Count the jars of 100: 100, 200. 2. Count on the jars of 10: 210 … 240. 3. Count on the loose candies: 241 … 243. 4. Write 243.",
        tell="“Look at what is written on each jar. Count the big jars first.”",
        ell="Frame: “There are ___ hundreds, ___ tens and ___ ones.”",
        tier2="Count the 100 jars first, then the 10 jars.",
        watch="Counting each jar as 1 (writing 9). Response: “What does the jar say?”"),
    _gd(point="Base 10 to number.",
        steps="1. Count the flats: 2 hundreds. 2. Count the rods: 3 tens. 3. Count the cubes: 6 ones. 4. Write one digit in each place: 236.",
        tell="“Count each kind of piece separately: flats, then rods, then cubes.”",
        ell="Say the stem out loud before writing: “There are 2 hundreds, 3 tens and 6 ones.”",
        tier2="Real base 10 on the table to build it first.",
        watch="Writing 11 (counting every piece). Response: “What is a flat worth?”"),
    _gd(point="Counters to number.",
        steps="1. Find the 100 counters: 4. 2. Find the 10 counters: 1. 3. Find the 1 counters: 7. 4. Write 417.",
        tell="“Read the number on each counter. That is what it is worth.”",
        ell="Point and say each counter's value: “hundred, hundred…”.",
        tier2="Check off each counter as you count it into a column.",
        watch="Writing 12 (the number of counters). Response: “Read the number on each counter. What is it worth?”"),
    _gd(point="★★ No ones: 310.",
        steps="1. Count the flats: 3. 2. Count the rods: 1. 3. Count the cubes: none, so 0. 4. Write 310.",
        tell="“Look out for an empty column. It still needs a 0.”",
        ell="Students say “no ones” and point to the empty space before writing.",
        tier2="Put a 0 card in the ones column of an H | T | O chart.",
        watch="Writing 31. Response: “There are no ones. What do we write to hold the ones place?”", reveals="Uses the place holder 0 in the ones column."),
    _gd(point="★★ Jumbled counters with no tens: 508.",
        steps="1. Sort the counters: 100s, 10s, 1s. 2. Count the 100s: 5. 3. 10s: none, write 0. 4. 1s: 8. Write 508.",
        tell="“The counters are mixed up. Sort them first, then check for an empty column.”",
        ell="Frame: “There are 5 hundreds, no tens and 8 ones. The number is ___.”",
        tier2="Check off each counter in a color for its column: hundreds one color, ones another.",
        watch="Writing 58 or 85. Response: “Are there any tens? What holds the tens place?”", reveals="Sorts by value and uses the place holder."),
    _gd(point="★★ Draw 606: the tens column stays empty.",
        steps="1. Read 606: 6 hundreds, 0 tens, 6 ones. 2. Draw 6 hundred counters. 3. Leave the tens column empty. 4. Draw 6 one counters.",
        tell="“There are two 6s, but they are worth different amounts. Watch the columns.”",
        ell="Frame: “The first 6 is worth ___. The last 6 is worth ___.”",
        tier2="Build 606 with real counters on the chart first, then copy the drawing.",
        watch="Drawing 6 tens instead of 6 ones. Response: “Which column has the 0?”"),
    _gd(point="★★★ Mona counts digits, Noor puts ones as tens. Amir is right.", student="“Amir is right. It is 406. The value of the counters is what counts.”",
        steps="1. Count the 100s: 4. 2. Count the 10s: 0. 3. Count the 1s: 6. 4. Compare 406 with each child's answer.",
        tell="“Work out the number yourself first. Then check who matches.”",
        ell="Frame: “___ is correct because there are ___ hundreds, ___ tens and ___ ones.”",
        tier2="Forced choice between Amir and Noor only: “406 or 460?”",
        watch="Choosing Noor (460). Response: “Are there any tens counters?”",
        reveals="Value versus number of counters."),
    _gd(point="★★★ Find the missing counters.",
        steps="1. 452 needs 4 hundreds, 5 tens, 2 ones. 2. Aisha has 2 hundreds, 5 tens, 1 one. 3. Subtract each column. 4. Missing: 2 hundreds, 0 tens, 1 one.",
        tell="“Compare one column at a time: what Aisha needs and what Aisha has.”",
        ell="Pre-teach “missing” = not there yet. Frame: “Aisha needs ___ more hundreds.”",
        tier2="Build 452 next to what Aisha has; compare each column.",
        watch="Writing 452 or 251 (the numbers, not the gap). Response: “How many more does Aisha need?”",
        reveals="Compares column by column. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Read counter values and use the place holder 0.",
        ell="Read the sentence aloud once; point to “hundred”, “ten”, “one”.",
        tier2="H | T | O chart allowed; no adult prompting.",
        watch="Writing 36. Note who drops the place holder.",
        reveals="Students who write 36 need the place holder routine again tomorrow."),
    _gd(point="Missing counters: compare column by column.",
        ell="Read it aloud once; point to “missing”.",
        tier2="No adult prompting; an H | T | O chart may be on the desk.",
        watch="Writing 634 or 313. Note who does not compare columns.",
        reveals="Combines columns into the whole number: 3 hundreds, 2 tens, 1 one."),
]): p["guide"] = g


# ---------- 24 Nov design (year batch yb04): spaced 4-box warm-up, student line, intro, steps and tools on every note ----------
PV = lambda n: {"k": "pvchart", "digits": n}
B10 = lambda n: {"k": "bundles", "tens": n // 10, "ones": n % 10}
upgrade(L, warm4=[
    W(big("48 + 35 ="), "83", "48 + 35 = ___", "Add and subtract", "fluency", calc=True),
    W(f'Count in 5s.{big(f"35, 40, 45, {BOX}")}', "50", "35, 40, 45, ___", "Counting", "last week"),
    W(f'Write the time.{vis(svg.clock(6, 30, r=70))}{fr(f"{BOX} : {BOX}")}', "6:30", "What time is it?", "Time", "last month"),
    W(f'Circle the heavier mass.{choices(["800 g", "1 kg"])}', "1 kg", "Circle the heavier mass: 800 g or 1 kg.", "Measurement", "last term"),
], student_intro="In this lesson we will show 3-digit numbers with base 10 and counters, and write the number.",
   warm_tier2="Read the boxes aloud. Have base 10 blocks, a 100 square, a clock and a 1 kg bag.",
   learn=dict(intro="In this lesson we will represent numbers to 1,000."),
   extra={
    "prereq": [
        dict(intro="In this problem we find what a flat is worth.", steps=["Count the rods in a flat: 10.", "10 tens = 100.", "Circle 100."], tools=[PV(100)]),
        dict(intro="In this problem we find 4 hundreds.", steps=["Count in 100s: 100, 200, 300, 400.", "Write 400."], tools=[PV(400)]),
        dict(intro="In this problem we read 3 tens and 5 ones.", steps=["Count the 10 counters: 10, 20, 30.", "Count on the 1 counters: 31 … 35.", "Write 35."], tools=[PV(35)]),
    ],
    "ido": [
        dict(intro="In this problem we count the candies in jars.", steps=["Count the jars of 100: 3 hundreds.", "Count the jars of 10: 6 tens.", "Count the loose candies: 4 ones.", "Write 364."], tools=[PV(364)]),
        dict(intro="In this problem we read base 10.", steps=["Flats: 2 hundreds.", "Rods: 5 tens.", "Cubes: 8 ones.", "Write 258."], tools=[PV(258), B10(258)]),
        dict(intro="In this problem we read base 10 with no tens.", steps=["2 hundreds.", "No tens: write 0.", "4 ones.", "Write 204."], tools=[PV(204)]),
    ],
    "wedo": [
        dict(intro="In this problem we sort mixed-up base 10.", steps=["Sort: flats, rods, cubes.", "Count each: 3, 4, 7.", "Write 347."], tools=[PV(347)]),
        dict(intro="In this problem we count candies with no loose ones.", steps=["6 jars: 6 hundreds.", "5 bags: 5 tens.", "No loose candies: 0 ones.", "Write 650."], tools=[PV(650)]),
        dict(intro="In this problem we read place value counters.", steps=["Read the value on each counter.", "100s: 5. 10s: 2. 1s: 3.", "Write 523."], tools=[PV(523)]),
        dict(intro="In this problem we draw base 10 for 340.", steps=["Draw 3 squares for 3 hundreds.", "Draw 4 lines for 4 tens.", "0 ones: draw nothing."], tools=[PV(340)]),
    ],
    "youdo": [
        dict(intro="In this problem we count the candies.", tools=[PV(243)]),
        dict(intro="In this problem we read base 10.", tools=[PV(236)]),
        dict(intro="In this problem we read place value counters.", tools=[PV(417)]),
        dict(intro="In this problem we read base 10 with no ones.", tools=[PV(310)]),
        dict(intro="In this problem we read mixed-up counters with no tens.", tools=[PV(508)]),
        dict(intro="In this problem we draw counters for 606.", tools=[PV(606)]),
        dict(intro="In this problem we check who is correct: 64, 406 or 460.", tools=[PV(406)]),
        dict(intro="In this problem we find the counters Aisha still needs for 452.", tools=[PV(251), PV(452)]),
    ],
    "exit": [
        dict(intro="In this problem we write the number from counters.", steps=["3 hundreds, 0 tens, 6 ones.", "Write 306."], tools=[PV(306)]),
        dict(intro="In this problem we find the counters Rami still needs.", steps=["634 is 6 hundreds, 3 tens, 4 ones.", "Rami has 3, 1, 3.", "Missing: 3 hundreds, 2 tens, 1 one."], tools=[PV(313), PV(634)]),
    ],
})

# Visual / concrete support card for every problem (27 Nov): appended to each problem's note.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
def REP(n, what="base 10"):
    h, t, o = n // 100, n // 10 % 10, n % 10
    return S([f"Build {n} with {what} on an H T O mat.", f"Put {h} hundreds, {t} tens and {o} ones in their columns.", "Count: hundreds first, then tens, then ones."],
             ["Draw the H T O chart.", f"Write {h}, {t}, {o} under H, T, O." + (" Write 0 in the empty column." if 0 in (t, o) else "")],
             f"“There are {h} hundreds, {t} tens and {o} ones. The number is {n}.”", "Count on: 100, 200 ... then in 10s, then in 1s.", [PV(n), B10(n)])
def MISS(want, have):
    w = [want // 100, want // 10 % 10, want % 10]; h = [have // 100, have // 10 % 10, have % 10]
    return S([f"Build {want} on one mat and {have} on another.", "Compare each column.", "Count what is missing in each column."],
             ["Draw 2 H T O charts.", "Write what is needed and what is there.", "Subtract each column."],
             "“Compare one column at a time.”", f"Missing: {w[0] - h[0]} hundreds, {w[1] - h[1]} tens, {w[2] - h[2]} ones.", [PV(have), PV(want)])
_SUP = {
    "prereq": [
        S(["Lay 10 rods on a flat.", "They cover it: 10 tens = 100."], ["Draw a flat as a big square.", "Draw 10 lines inside."], "“A flat is 10 tens: 100.”", "Count the rods in 10s: 10, 20 ... 100.", [PV(100)]),
        S(["Put out 4 flats.", "Count in 100s: 100, 200, 300, 400."], ["Draw 4 squares.", "Write 100 in each. Count in 100s."], "“4 hundreds = 400.”", "Count in 1s first: 1, 2, 3, 4 hundreds.", [PV(400)]),
        REP(35, "place value counters"),
    ],
    "ido": [REP(364, "jars of candies or base 10"), REP(258), REP(204)],
    "wedo": [REP(347), REP(650, "jars of candies or base 10"), REP(523, "place value counters"), REP(340)],
    "youdo": [REP(243, "jars of candies or base 10"), REP(236), REP(417, "place value counters"), REP(310), REP(508, "place value counters"), REP(606, "place value counters"),
              S(["Build 406 with counters: 4 hundreds, 0 tens, 6 ones.", "Build 64 and 460 too. Which looks like the picture?"], ["Write 406, 64 and 460 in H T O charts.", "Compare with the counters."],
                "“The value of the counters counts, not how many there are.”", "Forced choice: “406 or 460?”", [PV(406), PV(460)]),
              MISS(452, 251)],
    "exit": [REP(306, "place value counters"), MISS(634, 313)],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = _p["guide"] + _gd(support=_s)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we add.", steps=["Write 48 + 35 in columns.", "Ones: 8 + 5 = 13. Write 3, exchange 10 ones for 1 ten.", "Tens: 4 + 3 + 1 = 8.", "Write 83."],
        point="13 ones is 1 ten and 3 ones, so we exchange.", ell="Frame: “48 + 35 = ___.”", tier2="Give base 10 blocks.",
        watch="Writing 713. Response: “13 ones: make a ten.”", tools=[{"k": "column", "op": "+", "a": 48, "b": 35, "mode": "steps"}],
        support=S(["Make 48 and 35 with tens and ones.", "Swap 10 ones for 1 ten.", "Count: 83."], ["Draw a number line.", "Jump 30 from 48 to 78, then 5 to 83."], "“10 ones make 1 ten.”", "Add 48 + 30 first.",
                  [{"k": "numberline", "from": 45, "to": 85, "step": 5, "marks": [48], "jumps": [[48, 78, "+30"], [78, 83, "+5"]]}])),
    _gd(intro="In this box we count in 5s.", steps=["Read 35, 40, 45.", "Each number is 5 more.", "45 + 5 = 50."],
        point="Counting in 5s adds 5 each time.", ell="Frame: “After 45 comes ___.”", tier2="Give a 100 square.",
        watch="Writing 46. Response: “We count in 5s, not 1s.”", tools=[{"k": "hundred", "multiples": 5}, {"k": "numberline", "from": 30, "to": 55, "step": 5, "jumps": [[45, 50, "+5"]]}],
        support=S(["Use hands of 5 fingers.", "Count on 1 more hand from 45."], ["Shade the 5s on a 100 square.", "Find 45. The next shaded number is 50."], "“+ 5 each time.”", "Count in 5s from 0 together.",
                  [{"k": "hundred", "multiples": 5}])),
    _gd(intro="In this box we read the time.", steps=["The short hand is between 6 and 7.", "The long hand is on 6: 30 minutes.", "Write 6:30."],
        point="The long hand on 6 is half past: 30 minutes.", ell="Frame: “The time is ___.”", tier2="Give a geared clock.",
        watch="Writing 7:30 or 6:6. Response: “The short hand has not reached 7. The long hand on 6 is 30.”", tools=[{"k": "clock", "time": "6:30"}],
        support=S(["Set a geared clock to 6:30.", "Count the minutes in 5s to the 6: 30."], ["Draw the clock.", "Color half of it."], "“Long hand on 6: half past.”", "Count 5, 10 ... 30.", [{"k": "clock", "time": "6:30"}])),
    _gd(intro="In this box we compare masses.", steps=["1 kg = 1,000 g.", "Compare 800 g and 1,000 g.", "Circle 1 kg."],
        point="1 kg is 1,000 g, which is more than 800 g.", ell="Frame: “___ is heavier.”", tier2="Give a 1 kg bag to hold.",
        watch="Circling 800 g (800 is bigger than 1). Response: “1 kg is 1,000 g.”", tools=[{"k": "convert", "pair": "kg-g", "rows": [1]}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "marks": [800, 1000]}],
        support=S(["Hold a 1 kg bag and an 800 g bag.", "Which pulls down more?"], ["Draw a number line from 0 to 1,000 g.", "Mark 800 and 1,000."], "“Change kg to g, then compare.”", "Write both in grams first.",
                  [{"k": "convert", "pair": "kg-g", "rows": [1]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "base10", "a": 48, "b": 35, "op": "+", "cols": ["T", "O"]}, {"k": "column", "op": "+", "a": 48, "b": 35, "mode": "steps"}, {"k": "numberline", "from": 45, "to": 85, "step": 5, "marks": [48], "jumps": [[48, 78, "+30"], [78, 83, "+5"]]}],
        [{"k": "countingstick", "step": 5}, {"k": "hundred", "multiples": 5}, {"k": "numberline", "from": 30, "to": 55, "step": 5, "jumps": [[45, 50, "+5"]]}],
        [{"k": "clock", "time": "6:30"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 30, "show": "?", "answer": 30}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [6]}],
        [{"k": "convert", "pair": "kg-g", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "kg"}, "bottom": {"from": 0, "to": 3000, "step": 1000, "label": "g"}}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 800}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": 100}, {"k": "base10", "a": 100, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 100, "split": True}],
        [{"k": "pvchart", "digits": 400}, {"k": "base10", "a": 400, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 400, "split": True}],
        [{"k": "pvchart", "digits": 35}, {"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "arrowcards", "n": 35, "split": True}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": 364}, {"k": "base10", "a": 364, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 364, "split": True}],
        [{"k": "pvchart", "digits": 258}, {"k": "base10", "a": 258, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 258, "split": True}],
        [{"k": "pvchart", "digits": 204}, {"k": "base10", "a": 204, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 204, "split": True}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": 347}, {"k": "base10", "a": 347, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 347, "split": True}],
        [{"k": "pvchart", "digits": 650}, {"k": "base10", "a": 650, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 650, "split": True}],
        [{"k": "pvchart", "digits": 523}, {"k": "base10", "a": 523, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 523, "split": True}],
        [{"k": "pvchart", "digits": 340}, {"k": "base10", "a": 340, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 340, "split": True}],
    ],
    "youdo": [
        [{"k": "pvchart", "digits": 243}, {"k": "base10", "a": 243, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 243, "split": True}],
        [{"k": "pvchart", "digits": 236}, {"k": "base10", "a": 236, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 236, "split": True}],
        [{"k": "pvchart", "digits": 417}, {"k": "base10", "a": 417, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 417, "split": True}],
        [{"k": "pvchart", "digits": 310}, {"k": "base10", "a": 310, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 310, "split": True}],
        [{"k": "pvchart", "digits": 508}, {"k": "base10", "a": 508, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 508, "split": True}],
        [{"k": "pvchart", "digits": 606}, {"k": "base10", "a": 606, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 606, "split": True}],
        [{"k": "pvchart", "digits": 406}, {"k": "base10", "a": 406, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 406, "split": True}],
        [{"k": "pvchart", "digits": 251}, {"k": "base10", "a": 251, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 251, "split": True}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": 306}, {"k": "base10", "a": 306, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 306, "split": True}],
        [{"k": "pvchart", "digits": 313}, {"k": "base10", "a": 313, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": 313, "split": True}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "numberline", "from": 45, "to": 85, "step": 5, "marks": [48], "jumps": [[48, 78, "+30"], [78, 83, "+5"]]}, {"k": "numberline", "from": 45, "to": 85, "step": 5, "marks": [48], "jumps": [[48, 78, "+30"], [78, 83, "+5"]]}),
        ({"k": "hundred", "multiples": 5}, {"k": "countingstick", "step": 5}),
        ({"k": "clock", "time": "6:30"}, {"k": "clock", "time": "6:30"}),
        ({"k": "convert", "pair": "kg-g", "rows": [1]}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "marks": [800, 1000]}),
    ],
    "prereq": [
        ({"k": "base10", "a": 100, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 100}),
        ({"k": "base10", "a": 400, "op": "show", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 400}),
        ({"k": "pvchart", "digits": 35}, {"k": "pvchart", "digits": 35}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": 364}, {"k": "pvchart", "digits": 364}),
        ({"k": "pvchart", "digits": 258}, {"k": "pvchart", "digits": 258}),
        ({"k": "pvchart", "digits": 204}, {"k": "pvchart", "digits": 204}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": 347}, {"k": "pvchart", "digits": 347}),
        ({"k": "pvchart", "digits": 650}, {"k": "pvchart", "digits": 650}),
        ({"k": "pvchart", "digits": 523}, {"k": "pvchart", "digits": 523}),
        ({"k": "pvchart", "digits": 340}, {"k": "pvchart", "digits": 340}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": 243}, {"k": "pvchart", "digits": 243}),
        ({"k": "pvchart", "digits": 236}, {"k": "pvchart", "digits": 236}),
        ({"k": "pvchart", "digits": 417}, {"k": "pvchart", "digits": 417}),
        ({"k": "pvchart", "digits": 310}, {"k": "pvchart", "digits": 310}),
        ({"k": "pvchart", "digits": 508}, {"k": "pvchart", "digits": 508}),
        ({"k": "pvchart", "digits": 606}, {"k": "pvchart", "digits": 606}),
        ({"k": "pvchart", "digits": 406}, {"k": "pvchart", "digits": 406}),
        ({"k": "pvchart", "digits": 251}, {"k": "pvchart", "digits": 251}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": 306}, {"k": "pvchart", "digits": 306}),
        ({"k": "pvchart", "digits": 313}, {"k": "pvchart", "digits": 313}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
_B = lambda n: [{"k": "pvchart", "digits": n}, {"k": "base10", "a": n, "op": "show", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": n, "split": True}]
# decision 7: a partly worked We Do 1 (the I Do 1 type): the jars are counted; students write the number
add_problem(L, "wedo", dict(prompt="Count the candies.", svg=objects_hto(4, 2, 5), work=fr(f"4 hundreds, 2 tens, 5 ones. The number is {BOX}"), a="425",
                            notes="Partly worked: the hundreds, tens and ones are counted. Students write the number."),
            dict(intro="In this problem we finish the last step.", point="4 hundreds, 2 tens and 5 ones make 425. One digit in each place.",
                 steps=["Read the first line together: 4 hundreds, 2 tens, 5 ones.", "Touch the jars: 100, 200, 300, 400, 410, 420, then 421 to 425.", "Students write 425."],
                 say="“The counting is done. 4 hundreds, 2 tens, 5 ones. What is the number?”", student="“There are 4 hundreds, 2 tens and 5 ones. The number is 425.”",
                 ell="Frame: “The number is ___.”", tier2="Write 4, 2, 5 in an H | T | O chart first.",
                 watch="Writing 400205 (each value in full). Response: “One digit in each place: H, T, O.”",
                 stuck="Reteach the prerequisite: count in 100s, then 10s, then 1s. Count 4 flats, 2 rods and 5 cubes aloud.", tools=[PV(425)]),
            REP(425, "jars of candies or base 10"), best=_B(425), tools=({"k": "pvchart", "digits": 425}, {"k": "pvchart", "digits": 425}), at=0)
# decision 7: 3 ★ problems of one type in a row (count the candies, the I Do 1 type): 243 and new 152 and 327
for _n, _at in ((152, 1), (327, 2)):
    _h, _t, _o = _n // 100, _n // 10 % 10, _n % 10
    add_problem(L, "youdo", dict(stars=1, prompt="Count the candies.", svg=objects_hto(_h, _t, _o), work=NUM, a=str(_n)),
                dict(intro="In this problem we count the candies.", point="★ Count grouped objects: jars of 100, jars of 10, then loose ones.",
                     steps=[f"Count the jars of 100: {_h * 100}.", f"Count on the jars of 10: {_h * 100 + _t * 10}.", f"Count on the loose candies: {_n}.", f"Write {_n}."],
                     tell="“Look at what is written on each jar. Count the big jars first.”", ell="Frame: “There are ___ hundreds, ___ tens and ___ ones.”",
                     tier2="Count the 100 jars first, then the 10 jars.", watch=f"Counting each jar as 1 (writing {_h + _t + _o}). Response: “What does the jar say?”",
                     stuck="Reteach the prerequisite: count in 100s and 10s. Count a jar of 100 as 100: 100, 200, 300.", tools=[PV(_n)]),
                REP(_n, "jars of candies or base 10"), best=_B(_n), tools=({"k": "pvchart", "digits": _n}, {"k": "pvchart", "digits": _n}), at=_at)
_C = "Reteach the prerequisite: count in 100s, then 10s, then 1s. Touch each jar or piece and count on aloud."
_V = "Reteach the prerequisite: the value of a piece. A flat is 100, a rod is 10, a cube is 1. Lay 10 rods on a flat."
_K = "Reteach the prerequisite: read the value on a counter. Sort real counters into 100s, 10s and 1s before counting."
_Z = "Reteach the prerequisite: 0 holds a place. Put a 0 card in the empty column of an H | T | O chart."
fill_teacher(L, {
    "prereq": [(None, None), (None, "Reteach the prerequisite: count in 100s. Touch a flat for each hundred: 100, 200, 300, 400."), (None, _K)],
    "ido": [(None, _C), (None, _V), (None, _Z)],
    "wedo": [(None, None), (None, _V), (None, _Z), (None, _K), (None, _V)],
    "youdo": [(None, _C), (None, None), (None, None), (None, _V), (None, _K), (None, _Z), (None, _Z), (None, _Z), (None, _K),
              (None, "Reteach the prerequisite: compare one column at a time. Build 452 and 251 side by side and count the gap in each column.")],
    "exit": [("“Read it yourself. Look for an empty column.”", _Z), ("“Read it yourself. Compare one column at a time.”", "Reteach the prerequisite: compare one column at a time. Build 634 and 313 side by side.")],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Count the candies" problems

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
